// mkq65r: Q65 test recording (12000 Hz, 16 bit mono) made with the MSHV-IC8TEM generator and gaussian noise.
// usage: mkq65r out.wav seed period submode spec.txt
//   period: 15 30 60 120 (s); submode: 1 = A, 2 = B, 4 = C, 8 = D, 16 = E (tone spacing multiplier)
//   spec lines: "msg|f0|snr|dt[|flag78]"  snr in 2500 Hz, dt from 0.5 s (15/30 s) or 1 s (60/120 s), flag78 0 or 1
//        mkq65r --callers tsil.3q n
//   writes the Q65 callers list of MSHV (settings/database/tsil.3q) with n callers heard in the last hour,
//   the first one K1ABC FN42, the others made up (always the same)
// ic8tem.42: made for the Q65 Pileup regression set (tools/regression/decoder_regression.sh).
#include <QtCore>
#include <random>
#include <cmath>
#include "HvMsPlayer/libsound/HvGenQ65/gen_q65.h"

static void put32(QByteArray &b, quint32 v) { for (int i = 0; i < 4; ++i) b.append(char((v >> (8*i)) & 0xff)); }
static void put16(QByteArray &b, quint16 v) { b.append(char(v & 0xff)); b.append(char(v >> 8)); }

static int WriteCallers(const char *path, int n)
{
    // format of DecoderQ65::SaveList(): 4, n, 4, size of the records (little endian), then 22 bytes a caller:
    // call (6, blanks), grid (4), time (s, UTC), frequency (Hz), Moon elevation
    if (n < 1 || n > 50) return 5;
    std::mt19937 rng(7);
    const char *pre[11] = {"W","K","N","G","F","I","DL","OH","SM","VK","JA"};
    QStringList calls, grids;
    calls << "K1ABC";
    grids << "FN42";
    while (calls.count() < n)
    {
        QString c = pre[rng()%11];
        c += QChar('1' + (int)(rng()%9));
        const int nl = (c.size() == 2) ? 3 : 2;
        for (int k = 0; k < nl; ++k) c += QChar('A' + (int)(rng()%26));
        QString g;
        g += QChar('A' + (int)(rng()%18));
        g += QChar('A' + (int)(rng()%18));
        g += QChar('0' + (int)(rng()%10));
        g += QChar('0' + (int)(rng()%10));
        if (calls.contains(c)) continue;
        calls << c;
        grids << g;
    }
    const quint32 now = QDateTime::currentDateTimeUtc().toTime_t();
    QByteArray rec;
    for (int i = 0; i < n; ++i)
    {
        rec.append(calls.at(i).leftJustified(6, ' ').toLatin1());
        rec.append(grids.at(i).leftJustified(4, ' ').toLatin1());
        put32(rec, now - 60*(quint32)i);
        put32(rec, 1000 + 20*(quint32)i);
        put32(rec, 0);
    }
    QByteArray d;
    put32(d, 4); put32(d, (quint32)n); put32(d, 4); put32(d, (quint32)rec.size());
    d.append(rec);
    QFile fo(path);
    if (!fo.open(QIODevice::WriteOnly)) return 2;
    fo.write(d);
    return 0;
}

int main(int argc, char **argv)
{
    QCoreApplication app(argc, argv);
    if (argc == 4 && QString(argv[1]) == "--callers") return WriteCallers(argv[2], atoi(argv[3]));
    if (argc < 6) { printf("usage: mkq65r out.wav seed period submode spec.txt | mkq65r --callers tsil.3q n\n"); return 1; }
    const int period = atoi(argv[3]);
    const int mq65 = atoi(argv[4]);
    if (period != 15 && period != 30 && period != 60 && period != 120) return 4;
    QFile fs(argv[5]);
    if (!fs.open(QIODevice::ReadOnly)) return 3;
    QStringList lines = QString(fs.readAll()).split("\n", QString::SkipEmptyParts);
    const int N = period*12000;
    std::vector<double> w(N, 0.0);
    std::mt19937 rng(atoi(argv[2]));
    std::normal_distribution<double> nd(0.0, 1.0);
    const double sigma = 1000.0;
    for (int i = 0; i < N; ++i) w[i] = sigma*nd(rng);
    GenQ65 gen(false);
    std::vector<int> w48((size_t)period*48000 + 48000, 0);
    const double t0 = (period >= 60) ? 1.0 : 0.5;
    for (const QString &ln : lines)
    {
        QStringList f = ln.split("|");
        if (f.count() < 3) continue;
        const double f0 = f.at(1).toDouble(), snr = f.at(2).toDouble();
        const double dt = (f.count() > 3) ? f.at(3).toDouble() : 0.0;
        const int flag = (f.count() > 4) ? f.at(4).toInt() : 0;
        const double A = sigma*sqrt(2.0*pow(10.0, snr/10.0)*2500.0/6000.0);
        const int n = gen.genq65(f.at(0), w48.data(), 48000.0, f0, mq65, period, flag);
        double pk = 1.0;
        for (int j = 0; j < n; ++j) if (abs(w48[j]) > pk) pk = abs(w48[j]);
        const int start = (int)lrint((t0 + dt)*12000.0);
        for (int i = 0; i < N; ++i)
        {
            const int s = i - start;
            if (s < 0) continue;
            const long j = (long)s*4;
            if (j >= n) break;
            w[i] += A*(w48[j]/pk);
        }
    }
    QByteArray d;
    for (int i = 0; i < N; ++i)
    {
        double v = w[i];
        if (v > 32767) v = 32767;
        if (v < -32768) v = -32768;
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
