// mkft8r: FT8 test recording (15 s, 12000 Hz, 16 bit mono) made with the MSHV-IC8TEM generator,
// gaussian noise, signals with their own start time, optional carriers and slow fading.
// usage: mkft8r out.wav seed spec.txt   (spec lines: "msg|f0|snr|dt[|fade_hz[|drift_hz_s[|ft4]]]" or "CW|f0|snr")
// drift: linear frequency drift in Hz/s, f0 being the frequency at the middle of the transmission.
// ft4: 1 for an FT4 signal (7.5 s recording when every signal is FT4).
#include <QtCore>
#include <complex.h>
#include <random>
#include <cmath>
#include "HvMsPlayer/libsound/HvGenFt8/gen_ft8.h"
#include "HvMsPlayer/libsound/HvGenFt4/gen_ft4.h"
#include "HvDecoderMs/hvftdrift_ic8tem.h"

static void put32(QByteArray &b, quint32 v) { for (int i = 0; i < 4; ++i) b.append(char((v >> (8*i)) & 0xff)); }
static void put16(QByteArray &b, quint16 v) { b.append(char(v & 0xff)); b.append(char(v >> 8)); }

int main(int argc, char **argv)
{
    QCoreApplication app(argc, argv);
    if (argc < 4) { printf("usage\n"); return 1; }
    QFile fs(argv[3]);
    if (!fs.open(QIODevice::ReadOnly)) return 3;
    QStringList lines = QString(fs.readAll()).split("\n", QString::SkipEmptyParts);
    bool all_ft4 = !lines.isEmpty();
    for (const QString &ln : lines)
    {
        QStringList f = ln.split("|");
        if (f.at(0) == "CW" || f.count() < 7 || f.at(6).toInt() != 1) all_ft4 = false;
    }
    const int N = all_ft4 ? 90000 : 15*12000;
    std::vector<double> w(N, 0.0);
    std::mt19937 rng(atoi(argv[2]));
    std::normal_distribution<double> nd(0.0, 1.0);
    std::uniform_real_distribution<double> ud(0.0, 1.0);
    const double sigma = 1000.0;
    for (int i = 0; i < N; ++i) w[i] = sigma*nd(rng);
    GenFt8 gen(false);
    GenFt4 gen4(false);
    int *w48 = new int[15*48000 + 96000];
    for (const QString &ln : lines)
    {
        QStringList f = ln.split("|");
        if (f.count() < 3) continue;
        const double f0 = f.at(1).toDouble(), snr = f.at(2).toDouble();
        const double A = sigma*sqrt(2.0*pow(10.0, snr/10.0)*2500.0/6000.0);
        if (f.at(0) == "CW")
        {
            const double ph = 2.0*M_PI*ud(rng);
            for (int i = 0; i < N; ++i) w[i] += A*sin(2.0*M_PI*f0*i/12000.0 + ph);
            continue;
        }
        const double dt = (f.count() > 3) ? f.at(3).toDouble() : 0.0;
        const double fade = (f.count() > 4) ? f.at(4).toDouble() : 0.0;
        const double drift = (f.count() > 5) ? f.at(5).toDouble() : 0.0;
        const bool ft4 = (f.count() > 6) && f.at(6).toInt() == 1;
        int n = ft4 ? gen4.genft4(f.at(0), w48, 48000.0, f0) : gen.genft8(f.at(0), w48, 48000.0, f0, "0#0#0#0#0#0#0", "0#0");
        double pk = 1.0;
        for (int j = 0; j < n; ++j) if (abs(w48[j]) > pk) pk = abs(w48[j]);
        const int start = (int)lrint((0.5 + dt)*12000.0);
        // slow fading: sum of a few sinusoids, unit mean power
        double fa[4], fp[4];
        for (int k = 0; k < 4; ++k) { fa[k] = fade*(0.5 + ud(rng)); fp[k] = 2.0*M_PI*ud(rng); }
        std::vector<double> sig(N, 0.0);
        for (int i = 0; i < N; ++i)
        {
            const int s = i - start;
            if (s < 0) continue;
            long j = (long)s*4;
            if (j >= n) break;
            double g = 1.0;
            if (fade > 0.0)
            {
                double c = 0.0;
                for (int k = 0; k < 4; ++k) c += cos(2.0*M_PI*fa[k]*i/12000.0 + fp[k]);
                g = fabs(c)/sqrt(2.0);
            }
            sig[i] = g*A*(w48[j]/pk);
        }
        if (drift != 0.0)
        {
            // linear drift around the middle of the transmission (quadratic phase on the analytic signal)
            const double mid = start/12000.0 + (ft4 ? 103*576 : 79*1920)/12000.0*0.5;
            std::vector<ic8tem_drift::cplx> an;
            ic8tem_drift::Analytic(sig.data(), N, an);
            for (int i = 0; i < N; ++i)
            {
                const double t = i/12000.0 - mid;
                const double ph = M_PI*drift*t*t;
                sig[i] = (an[i]*ic8tem_drift::cplx(cos(ph), sin(ph))).real();
            }
        }
        for (int i = 0; i < N; ++i) w[i] += sig[i];
    }
    QByteArray d;
    for (int i = 0; i < N; ++i)
    {
        double v = w[i];
        if (v > 32767) v = 32767; if (v < -32768) v = -32768;
        put16(d, (quint16)(qint16)lrint(v));
    }
    QByteArray h;
    h.append("RIFF"); put32(h, 36 + d.size()); h.append("WAVE");
    h.append("fmt "); put32(h, 16); put16(h, 1); put16(h, 1); put32(h, 12000); put32(h, 24000); put16(h, 2); put16(h, 16);
    h.append("data"); put32(h, d.size());
    QFile fo(argv[1]);
    if (!fo.open(QIODevice::WriteOnly)) return 2;
    fo.write(h); fo.write(d);
    return 0;
}
