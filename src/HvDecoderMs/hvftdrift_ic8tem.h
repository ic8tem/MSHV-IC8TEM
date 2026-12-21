/* MSHV-IC8TEM: FT8/FT4 drift recovery.
 *
 * Method of MadModem by Lucian-Ioan Papadopol, IZ6NNH (GPLv3,
 * https://github.com/l-papadopol/MM, modems/ft8/Ft8RxDecoder.cpp,
 * recoverDriftingSignal), written again for the MSHV decoders. Thanks to
 * IZ6NNH for sharing the idea.
 *
 * When the expected station is not decoded, its sync tones are looked for
 * along straight lines in time-frequency (start, frequency, linear drift up to
 * +/- maxRate Hz/s) near the RX frequency; for the best lines the audio is
 * multiplied by a quadratic phase that removes that drift exactly, and the
 * corrected audio goes to the normal decoder (LDPC and CRC). Nothing is shown
 * that the normal decoder does not validate.
 *
 * Header only, no Qt: used by decoderft8.cpp.
 */
#ifndef HVFTDRIFT_IC8TEM_H
#define HVFTDRIFT_IC8TEM_H

// MSHV defines `complex` as the C99 _Complex keyword; std::complex is used here.
#pragma push_macro("complex")
#undef complex
#include <algorithm>
#include <atomic>
#include <cmath>
#include <complex>
#include <mutex>
#include <string>
#include <vector>

namespace ic8tem_drift
{
typedef std::complex<double> cplx;
static const double kPi = 3.14159265358979323846;

// Shared by every decoder thread: on/off (Decode menu) and the dial frequency
// (kept in kHz in an int: no 64 bit atomics on the 32 bit systems).
inline std::atomic<bool> &Enabled() { static std::atomic<bool> v(true); return v; }
inline std::atomic<int> &DialKhz() { static std::atomic<int> v(0); return v; }
inline long long DialHz() { return (long long)DialKhz().load() * 1000LL; }
inline void SetDialHz(long long hz) { DialKhz() = (int)std::max(0LL, std::min(hz / 1000LL, 2000000000LL)); }

// What all the decoder threads of one mode showed in the current period, so that
// the recovery runs once per period and only when the station was not decoded.
struct PeriodLog
{
    std::mutex mx;
    std::string time;
    std::vector<std::string> msgs;
    std::vector<double> freqs;
    std::string claimed;
};
inline PeriodLog &Ft8Log() { static PeriodLog l; return l; }
inline PeriodLog &Ft4Log() { static PeriodLog l; return l; }
inline void ResetIfNew(PeriodLog &l, const std::string &time)
{
    if (l.time == time) return;
    l.time = time;
    l.msgs.clear();
    l.freqs.clear();
}
inline bool HasCall(const std::string &msg, const std::string &call);
inline void LogShown(PeriodLog &l, const std::string &time, const std::string &msg, double f)
{
    std::lock_guard<std::mutex> lk(l.mx);
    ResetIfNew(l, time);
    l.msgs.push_back(msg);
    l.freqs.push_back(f);
}
inline bool Shown(PeriodLog &l, const std::string &time, const std::string &msg)
{
    std::lock_guard<std::mutex> lk(l.mx);
    ResetIfNew(l, time);
    return std::find(l.msgs.begin(), l.msgs.end(), msg) != l.msgs.end();
}
// 0: run the recovery now (claimed for this period); 1: the station (his call, or with no
// call anything within `near` Hz of the marker) was already decoded, its frequency in dxFreq;
// 2: already run in this period.
inline int Claim(PeriodLog &l, const std::string &time, const std::string &his, double marker,
                 double near, double &dxFreq)
{
    std::lock_guard<std::mutex> lk(l.mx);
    ResetIfNew(l, time);
    for (size_t i = 0; i < l.msgs.size(); ++i)
    {
        if (!his.empty() ? HasCall(l.msgs[i], his) : std::fabs(l.freqs[i] - marker) <= near)
        {
            dxFreq = l.freqs[i];
            return 1;
        }
    }
    if (l.claimed == time) return 2;
    l.claimed = time;
    return 0;
}

struct Hyp
{
    double start;     // seconds from the start of the buffer (nominal 0.5 s)
    double freq;      // frequency of tone 0 at the middle of the transmission (Hz)
    double drift;     // Hz per second
    double score;
};

struct Mode
{
    bool ft4;
    int symbols;          // symbols of a transmission
    int sps;              // samples per symbol at 12000 Hz
    double symbolSec;
    double duration;
    double spacing;       // tone spacing (Hz)
    int tones;
    int blockCount;       // sync blocks
    int blockLength;      // symbols per sync block
    int positions[4];
    int pattern[4][7];
    double startLow;
    double startStep;
    int startCount;
    double driftStep;     // Hz/s between drift hypotheses
    double minScore;
};

inline Mode Ft8Mode()
{
    Mode m;
    m.ft4 = false;
    m.symbols = 79;
    m.sps = 1920;
    m.symbolSec = m.sps / 12000.0;
    m.duration = m.symbols * m.symbolSec;
    m.spacing = 1.0 / m.symbolSec;
    m.tones = 8;
    m.blockCount = 3;
    m.blockLength = 7;
    const int pos[4] = {0, 36, 72, 0};
    const int costas[7] = {3, 1, 4, 0, 6, 5, 2};
    for (int b = 0; b < 4; ++b)
    {
        m.positions[b] = pos[b];
        for (int k = 0; k < 7; ++k) m.pattern[b][k] = costas[k];
    }
    m.startLow = 0.10;
    m.startStep = 0.04;
    m.startCount = 26;
    m.driftStep = 0.25;
    m.minScore = 1.15;
    return m;
}

inline Mode Ft4Mode()
{
    Mode m;
    m.ft4 = true;
    m.symbols = 103;
    m.sps = 576;
    m.symbolSec = m.sps / 12000.0;
    m.duration = m.symbols * m.symbolSec;
    m.spacing = 1.0 / m.symbolSec;
    m.tones = 4;
    m.blockCount = 4;
    m.blockLength = 4;
    const int pos[4] = {0, 33, 66, 99};
    const int sync[4][4] = {{0, 1, 3, 2}, {1, 0, 2, 3}, {2, 3, 1, 0}, {3, 2, 0, 1}};
    for (int b = 0; b < 4; ++b)
    {
        m.positions[b] = pos[b];
        for (int k = 0; k < 7; ++k) m.pattern[b][k] = (k < 4) ? sync[b][k] : 0;
    }
    m.startLow = 0.0;
    m.startStep = 0.024;
    m.startCount = 35;
    m.driftStep = 0.5;
    m.minScore = 1.0;
    return m;
}

// Windowed-sinc low pass (Hamming), unity gain at DC.
inline std::vector<double> Lowpass(int tapCount, double cutoffHz, double sampleRate)
{
    if ((tapCount & 1) == 0) ++tapCount;
    tapCount = std::max(9, tapCount);
    const int half = tapCount / 2;
    const double fc = std::max(1.0, std::min(cutoffHz, sampleRate * 0.49)) / sampleRate;
    std::vector<double> taps(tapCount, 0.0);
    double sum = 0.0;
    for (int i = -half; i <= half; ++i)
    {
        const double sinc = (i == 0) ? (2.0 * fc) : (std::sin(2.0 * kPi * fc * i) / (kPi * i));
        const double w = 0.54 + 0.46 * std::cos(kPi * (double)i / (double)(half + 1));
        taps[i + half] = sinc * w;
        sum += taps[i + half];
    }
    if (std::fabs(sum) < 1.0e-12) sum = 1.0;
    for (size_t i = 0; i < taps.size(); ++i) taps[i] /= sum;
    return taps;
}

// Complex baseband: x mixed down by mixHz, low passed and decimated.
inline bool Baseband(const double *x, int n, int decimation, double mixHz,
                     const std::vector<double> &taps, std::vector<cplx> &out)
{
    const int count = n / decimation;
    if (count <= 0 || taps.empty()) return false;
    const int half = (int)taps.size() / 2;
    out.assign(count, cplx(0.0, 0.0));
    const double omega = -2.0 * kPi * mixHz / 12000.0;
    std::vector<cplx> mixed(taps.size());
    for (int k = -half; k <= half; ++k)
    {
        const double ph = omega * k;
        mixed[k + half] = taps[k + half] * cplx(std::cos(ph), std::sin(ph));
    }
    cplx osc(1.0, 0.0);
    const double stepPh = omega * decimation;
    const cplx step(std::cos(stepPh), std::sin(stepPh));
    for (int m = 0; m < count; ++m)
    {
        const int center = m * decimation;
        cplx sum(0.0, 0.0);
        const int k0 = std::max(-half, -center);
        const int k1 = std::min(half, n - 1 - center);
        for (int k = k0; k <= k1; ++k) sum += x[center + k] * mixed[k + half];
        out[m] = sum * osc;
        osc *= step;
        if ((m & 255) == 255)
        {
            const double mag = std::abs(osc);
            if (mag > 0.0) osc /= mag;
        }
    }
    return true;
}

// Best hypotheses (at most 12, best first) for a station near `marker` Hz.
inline std::vector<Hyp> Search(const double *x, int n, const Mode &m, double marker, double maxRate)
{
    std::vector<Hyp> best;
    if (n < (int)((m.startLow + m.startStep * (m.startCount - 1) + m.duration) * 12000.0) - 12000) return best;
    const int decimation = 12;
    const double rate = 1000.0;
    const double mixHz = marker + (m.tones - 1) * m.spacing * 0.5;
    static const std::vector<double> taps = Lowpass(321, 330.0, 12000.0);
    std::vector<cplx> bb;
    if (!Baseband(x, n, decimation, mixHz, taps, bb)) return best;

    const double fStep = m.spacing / 4.0;
    const double fLow = marker - 35.0 - maxRate * m.duration * 0.5;
    const int fCount = (int)std::ceil((70.0 + maxRate * m.duration) / fStep) + 1;
    const int symbolN = m.sps / decimation;
    const int driftSteps = std::max(1, (int)std::ceil(maxRate / m.driftStep));
    const int syncs = m.blockCount * m.blockLength;

    // Normalized matched-filter energy of every sync tone, for every start and frequency.
    std::vector<double> grid((size_t)m.startCount * syncs * fCount, -1e9);
    for (int ti = 0; ti < m.startCount; ++ti)
    {
        const double start = m.startLow + ti * m.startStep;
        for (int b = 0; b < m.blockCount; ++b)
        {
            for (int k = 0; k < m.blockLength; ++k)
            {
                const int first = (int)std::floor((start + (m.positions[b] + k) * m.symbolSec) * rate + 0.5);
                double *out = &grid[((size_t)ti * syncs + b * m.blockLength + k) * fCount];
                if (first < 0 || first + symbolN > (int)bb.size()) continue;
                double power = 0.0;
                for (int s = 0; s < symbolN; ++s) power += std::norm(bb[first + s]);
                for (int fi = 0; fi < fCount; ++fi)
                {
                    const double f = fLow + fi * fStep + m.pattern[b][k] * m.spacing - mixHz;
                    const double om = -2.0 * kPi * f / rate;
                    const cplx st(std::cos(om), std::sin(om));
                    cplx osc(1.0, 0.0), sum(0.0, 0.0);
                    for (int s = 0; s < symbolN; ++s)
                    {
                        sum += bb[first + s] * osc;
                        osc *= st;
                    }
                    out[fi] = std::log1p(std::norm(sum) / (power + 1e-18));
                }
            }
        }
    }

    // Start times nearest the nominal 0.5 s first.
    std::vector<int> order(m.startCount);
    for (int i = 0; i < m.startCount; ++i) order[i] = i;
    std::stable_sort(order.begin(), order.end(), [&](int a, int b) {
        return std::fabs(m.startLow + a * m.startStep - 0.5) < std::fabs(m.startLow + b * m.startStep - 0.5);
    });
    auto retain = [&](const Hyp &h) {
        for (size_t i = 0; i < best.size(); ++i)
        {
            Hyp &o = best[i];
            if (std::fabs(o.start - h.start) < 0.075 && std::fabs(o.freq - h.freq) < m.spacing * 0.6 &&
                std::fabs(o.drift - h.drift) < (m.ft4 ? 1.0 : 0.5))
            {
                if (h.score > o.score) o = h;
                return;
            }
        }
        best.push_back(h);
        std::sort(best.begin(), best.end(), [](const Hyp &a, const Hyp &b) { return a.score > b.score; });
        if (best.size() > 12) best.resize(12);
    };
    const int midBins = (int)std::ceil(50.0 / fStep);
    for (size_t oi = 0; oi < order.size(); ++oi)
    {
        const int ti = order[oi];
        const double start = m.startLow + ti * m.startStep;
        const double *scores = &grid[(size_t)ti * syncs * fCount];
        auto symbolScore = [&](int b, int k, double frequency) {
            const double bin = (frequency - fLow) / fStep;
            const int i = (int)std::floor(bin);
            if (i < 0 || i + 1 >= fCount) return -1e9;
            const double fr = bin - i;
            const double *row = scores + (size_t)(b * m.blockLength + k) * fCount;
            return row[i] * (1.0 - fr) + row[i + 1] * fr;
        };
        for (int fi = 0; fi <= midBins; ++fi)
        {
            const double mid = marker - 25.0 + fi * 50.0 / midBins;
            double zero = 0.0;
            for (int b = 0; b < m.blockCount; ++b)
                for (int k = 0; k < m.blockLength; ++k) zero += symbolScore(b, k, mid);
            zero /= syncs;
            for (int di = -driftSteps; di <= driftSteps; ++di)
            {
                const double drift = di * maxRate / driftSteps;
                if (std::fabs(drift) * m.duration < m.spacing * 0.35) continue; // no drift to recover
                double score = 0.0, weakest = 1e9;
                for (int b = 0; b < m.blockCount; ++b)
                {
                    double value = 0.0;
                    for (int k = 0; k < m.blockLength; ++k)
                    {
                        const double t = (m.positions[b] + k + 0.5) * m.symbolSec - m.duration * 0.5;
                        value += symbolScore(b, k, mid + drift * t);
                    }
                    value /= m.blockLength;
                    score += value;
                    weakest = std::min(weakest, value);
                }
                score /= m.blockCount;
                if (score < m.minScore || weakest < 0.80 || score < zero + 0.04) continue;
                Hyp h;
                h.start = start;
                h.freq = mid;
                h.drift = drift;
                h.score = score;
                retain(h);
            }
        }
    }
    return best;
}

// Search around the predicted frequency of a followed station and, when the prediction
// moved more than 20 Hz away, also around where it was last decoded (a drift inside the
// transmission does not always go on between transmissions). Best first, at most 12.
inline std::vector<Hyp> SearchTracked(const double *x, int n, const Mode &m, double predicted,
                                      double last, bool tracked, double maxRate)
{
    std::vector<Hyp> best = Search(x, n, m, predicted, maxRate);
    if (!tracked || std::fabs(predicted - last) <= 20.0) return best;
    std::vector<Hyp> more = Search(x, n, m, last, maxRate);
    for (size_t i = 0; i < more.size(); ++i)
    {
        bool same = false;
        for (size_t j = 0; j < best.size(); ++j)
        {
            if (std::fabs(best[j].start - more[i].start) < 0.075 && std::fabs(best[j].freq - more[i].freq) < m.spacing * 0.6 &&
                std::fabs(best[j].drift - more[i].drift) < (m.ft4 ? 1.0 : 0.5))
            {
                if (more[i].score > best[j].score) best[j] = more[i];
                same = true;
                break;
            }
        }
        if (!same) best.push_back(more[i]);
    }
    std::sort(best.begin(), best.end(), [](const Hyp &a, const Hyp &b) { return a.score > b.score; });
    if (best.size() > 12) best.resize(12);
    return best;
}

// In place radix-2 FFT (size power of two). inverse: e^{+i}, no scaling.
inline void Fft(std::vector<cplx> &a, bool inverse)
{
    const size_t n = a.size();
    for (size_t i = 1, j = 0; i < n; ++i)
    {
        size_t bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) std::swap(a[i], a[j]);
    }
    for (size_t len = 2; len <= n; len <<= 1)
    {
        const double ang = 2.0 * kPi / (double)len * (inverse ? 1.0 : -1.0);
        const cplx wl(std::cos(ang), std::sin(ang));
        for (size_t i = 0; i < n; i += len)
        {
            cplx w(1.0, 0.0);
            for (size_t j = 0; j < len / 2; ++j)
            {
                const cplx u = a[i + j];
                const cplx v = a[i + j + len / 2] * w;
                a[i + j] = u + v;
                a[i + j + len / 2] = u - v;
                w *= wl;
            }
        }
    }
}

// Analytic signal of x (n samples): a has a power-of-two size >= n.
inline void Analytic(const double *x, int n, std::vector<cplx> &a)
{
    size_t nfft = 1;
    while (nfft < (size_t)n) nfft <<= 1;
    a.assign(nfft, cplx(0.0, 0.0));
    for (int i = 0; i < n; ++i) a[i] = cplx(x[i], 0.0);
    Fft(a, false);
    for (size_t i = 1; i < nfft / 2; ++i) a[i] *= 2.0;
    for (size_t i = nfft / 2 + 1; i < nfft; ++i) a[i] = cplx(0.0, 0.0);
    Fft(a, true);
    const double sc = 1.0 / (double)nfft;
    for (size_t i = 0; i < nfft; ++i) a[i] *= sc;
}

// Real audio with the linear drift of h removed (frequency kept at h.freq).
// ic8tem.42: out is a vector and is never written past its end (it grows to n when shorter): up to
// ic8tem.41 the FT8 copy had 182600 samples and was written up to the length given to the decoder,
// 192000 at a mode change (crash 0xC0000005 of 2026-12-21); n never goes past the analytic signal.
inline void Dechirp(const std::vector<cplx> &a, int n, const Hyp &h, const Mode &m, std::vector<double> &out)
{
    if (n > (int)a.size()) n = (int)a.size();
    if (n <= 0) return;
    if (out.size() < (size_t)n) out.resize((size_t)n, 0.00000001);
    const double ref = h.start + m.duration * 0.5;
    for (int i = 0; i < n; ++i)
    {
        const double t = i / 12000.0 - ref;
        const double ph = -kPi * h.drift * t * t;
        out[i] = (a[i] * cplx(std::cos(ph), std::sin(ph))).real();
    }
}

// True when the message carries the call (word by word, <> removed).
inline bool MessageHasCall(const std::string &msg, const std::string &call);
inline bool HasCall(const std::string &msg, const std::string &call) { return MessageHasCall(msg, call); }
inline bool MessageHasCall(const std::string &msg, const std::string &call)
{
    if (call.size() < 3) return false;
    size_t i = 0;
    while (i < msg.size())
    {
        while (i < msg.size() && msg[i] == ' ') ++i;
        size_t j = i;
        while (j < msg.size() && msg[j] != ' ') ++j;
        std::string w = msg.substr(i, j - i);
        w.erase(std::remove(w.begin(), w.end(), '<'), w.end());
        w.erase(std::remove(w.begin(), w.end(), '>'), w.end());
        if (!w.empty() && w == call) return true;
        i = j;
    }
    return false;
}
} // namespace ic8tem_drift

#pragma pop_macro("complex")
#endif
