// nnrun: decodes recordings through DecoderMs (a priori decoding and deep search on) and prints every decode.
// usage: nnrun jobs.txt out.txt [dslist.txt]
//   jobs.txt lines: wav|mycall|hiscall|hisgrid|qsoprogress(0-6)|nfqso|hhmmss[|depth[|mode]]  mode: ft8 ft4 msk144 (live decoding, 7168-sample windows every 3583 as MSHV does) msk144f (whole file) jt65b q65a q65b q65c q65a30
// environment: FREQ=dial frequency in Hz (drift recovery from 144 MHz), DRIFT=0 drift recovery off
// out.txt lines: "== wav" then "  time|snr|dt|df|message|type|qual|freq"
#include <QCoreApplication>
#include <QEventLoop>
#include <QTimer>
#include <QFile>
#include <QTextStream>
#include <QStringList>
#include <QElapsedTimer>
#include <cstdio>
#include <vector>
#include <complex.h>
#include "HvDecoderMs/decoderms.h"
#ifdef NN_EXPERIMENT
extern double g_nnx_syncmin;
extern double g_nnx_qmin;
#endif

// 16 bit PCM WAV, any chunk layout (LIST and other chunks before "data" are skipped).
static bool read_wav(const QString &fn, std::vector<int> &out)
{
    QFile f(fn);
    if (!f.open(QIODevice::ReadOnly)) return false;
    QByteArray b = f.readAll();
    if (b.size() < 44 || b.mid(0, 4) != "RIFF" || b.mid(8, 4) != "WAVE") return false;
    int pos = 12, data_at = -1, data_len = 0, bits = 16, chans = 1;
    while (pos + 8 <= b.size())
    {
        const QByteArray id = b.mid(pos, 4);
        const quint32 len = (quint8)b[pos+4] | ((quint8)b[pos+5] << 8) | ((quint8)b[pos+6] << 16) | ((quint32)(quint8)b[pos+7] << 24);
        if (id == "fmt " && pos + 24 <= b.size())
        {
            chans = (quint8)b[pos+10] | ((quint8)b[pos+11] << 8);
            bits = (quint8)b[pos+22] | ((quint8)b[pos+23] << 8);
        }
        if (id == "data")
        {
            data_at = pos + 8;
            data_len = (int)qMin<qint64>(len, b.size() - data_at);
            break;
        }
        pos += 8 + (int)len + (len & 1);
    }
    if (data_at < 0 || bits != 16 || chans < 1) return false;
    const qint16 *p = (const qint16*)(b.constData() + data_at);
    const int n = data_len/2/chans;
    out.assign(n, 0);
    for (int i = 0; i < n; ++i) out[i] = (int)p[i*chans]*256;
    return true;
}
int main(int argc, char **argv)
{
    QCoreApplication app(argc, argv);
    if (argc < 3) return 1;
    QFile fj(argv[1]);
    if (!fj.open(QIODevice::ReadOnly)) return 2;
    QStringList jobs = QString(fj.readAll()).split("\n", QString::SkipEmptyParts);
    QFile fo(argv[2]); fo.open(QIODevice::WriteOnly); QTextStream ts(&fo);
    DecoderMs *dm = new DecoderMs(".");
    QObject::connect(dm, &DecoderMs::EmitDecodetText, &app, [&](QStringList l, bool, bool) { ts << "  " << l.join("|") << "\n"; });
    bool done = false;
    QObject::connect(dm, &DecoderMs::EmitDecode, &app, [&](bool active, int) { if (!active) done = true; });
    dm->SetApDecode(true);
    dm->SetVhfUhfFeatures(true);
    dm->DeepSearchChanged(true);
    dm->AvgDecodeChanged(getenv("AVG") && atoi(getenv("AVG")));
    dm->SetThrLevel(1);
    if (getenv("FREQ")) dm->SetFreqGlobal(QString(getenv("FREQ")));
    if (getenv("DRIFT")) dm->SetDriftRecovery(atoi(getenv("DRIFT")) != 0);
    if (argc > 3) { QFile fd(argv[3]); if (fd.open(QIODevice::ReadOnly)) dm->Set65DeepSearchDb(QString(fd.readAll()).split("\n", QString::SkipEmptyParts)); }
    // ic8tem.42: PAD=n gives the decoder n samples (the WAV with zeros after it): MSHV gives FT8 up to 16 s
    // (192000), the case of the FT8 drift recovery crash of 2026-12-21. CONT=id,type: activity of SetWords()
    // (14,1 = Q65 Pileup, callers list settings/database/tsil.3q of the folder where nnrun runs)
    const int pad = getenv("PAD") ? atoi(getenv("PAD")) : 0;
    int cont_id = 0, cont_type = 0;
    if (getenv("CONT"))
    {
        QStringList c = QString(getenv("CONT")).split(",");
        if (c.count() == 2) { cont_id = c.at(0).toInt(); cont_type = c.at(1).toInt(); }
    }
    QString mode_prev;
    const bool three = getenv("THREESTAGE") && atoi(getenv("THREESTAGE"));
    if (three) dm->Decode3intFt(true);
#ifdef NN_EXPERIMENT
    if (getenv("NNX_SYNCMIN")) g_nnx_syncmin = atof(getenv("NNX_SYNCMIN"));
    if (getenv("NNX_QMIN")) g_nnx_qmin = atof(getenv("NNX_QMIN"));
#endif
    double dec_time = 0.0;
    dm->SetPerodTime(15);
    QElapsedTimer tot; tot.start();
    QString prev_ctx;
    int depth_prev = -1;
    for (const QString &jl : jobs)
    {
        QStringList f = jl.split("|");
        if (f.count() < 7) continue;
        const int depth = (f.count() > 7) ? f.at(7).toInt() : 3;
        const QString mode = (f.count() > 8) ? f.at(8) : QString("ft8");
        if (mode != mode_prev)
        {
            int id = 11, per = 15;
            if (mode == "jt65b") { id = 8; per = 60; }
            else if (mode == "ft4") { id = 13; per = 7; }
            else if (mode == "msk144" || mode == "msk144f") { id = 0; per = 30; }
            else if (mode == "q65a") { id = 14; per = 60; }
            else if (mode == "q65b") { id = 15; per = 60; }
            else if (mode == "q65c") { id = 16; per = 60; }
            else if (mode == "q65a30") { id = 14; per = 30; }
            dm->setMode(id); dm->SetPerodTime(per); mode_prev = mode;
        }
        if (depth != depth_prev) { dm->SetDecoderDeep(depth); depth_prev = depth; }
        QString ctx = f.mid(1, 5).join("|");
        if (ctx != prev_ctx)
        {
            dm->SetWords(QStringList() << f.at(1) << f.at(1) << "CQ", cont_id, cont_type);
            dm->SetCalsHash(QStringList() << f.at(1) << f.at(2) << "" << "" << f.at(3) << f.at(2));
            dm->SetQSOProgress(f.at(4).toInt());
            const double nfqso = f.at(5).toDouble();
            dm->SetRxFreqF0F1(nfqso, 200.0, 3000.0);
            dm->SetTxFreq(nfqso);
            prev_ctx = ctx;
        }
        std::vector<int> raw;
        if (!read_wav(f.at(0), raw)) { ts << "skip " << f.at(0) << "\n"; continue; }
        if (pad > (int)raw.size()) raw.resize((size_t)pad, 0);
        ts << "== " << f.at(0) << "\n";
        if (mode == "msk144")//as MSHV while receiving (DisplayMs::RtdDecode): windows of 7168 samples every 3583
        {
            const int n = (int)raw.size();
            std::vector<int> starts;
            for (int p = 0; p + 7168 <= n; p += 3583) starts.push_back(p);
            if (n >= 7168 && (starts.empty() || starts.back() != n - 7168)) starts.push_back(n - 7168);
            for (size_t k = 0; k < starts.size(); ++k)
            {
                done = false;
                QElapsedTimer et; et.start();
                dm->SetDecode(raw.data() + starts[k], 7168, f.at(6), starts[k], 2, true, k + 1 == starts.size(), false);
                QEventLoop loop;
                QTimer poll; QObject::connect(&poll, &QTimer::timeout, [&]() { if (done) loop.quit(); });
                poll.start(1);
                QTimer::singleShot(60000, &loop, &QEventLoop::quit);
                loop.exec();
                dec_time += et.elapsed()/1000.0;
                if (!done) ts << "  TIMEOUT\n";
            }
            QEventLoop settle; QTimer::singleShot(20, &settle, &QEventLoop::quit); settle.exec();
            ts.flush();
            continue;
        }
        const bool three_m = three && mode == "ft8";
        const int stages = three_m ? 3 : 1;
        const int cnt[3] = {141840, 162720, 174720};
        for (int st = 0; st < stages; ++st)
        {
            done = false;
            QElapsedTimer et; et.start();
            if (three_m) dm->SetDecode(raw.data(), qMin((int)raw.size(), cnt[st]), f.at(6), 0, 4 + st, false, true, false);
            else dm->SetDecode(raw.data(), (int)raw.size(), f.at(6), 0, 0, false, true, false);
            QEventLoop loop;
            QTimer poll; QObject::connect(&poll, &QTimer::timeout, [&]() { if (done) loop.quit(); });
            poll.start(2);
            QTimer::singleShot(300000, &loop, &QEventLoop::quit);
            loop.exec();
            dec_time += et.elapsed()/1000.0;
            if (!done) ts << "  TIMEOUT\n";
            QEventLoop settle; QTimer::singleShot(20, &settle, &QEventLoop::quit); settle.exec();
        }
        ts.flush();
    }
    fprintf(stderr, "jobs=%d time=%.1f s decode=%.1f s\n", jobs.size(), tot.elapsed()/1000.0, dec_time);
    return 0;
}
