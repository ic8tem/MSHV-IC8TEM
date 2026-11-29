// mkjt65clean: writes the JT65B waveform of each message (12000 Hz, float32, peak 1) made with the MSHV
// generator, one file per message. usage: mkjt65clean outdir "msg" ...
#include <QtCore>
#include <cmath>
#include "HvMsPlayer/libsound/HvGen65/gen65.h"
int main(int argc, char **argv)
{
    QCoreApplication app(argc, argv);
    if (argc < 3) return 1;
    Gen65 g65;
    int *w48 = new int[130*48000];
    for (int a = 2; a < argc; ++a)
    {
        QString msg = argv[a];
        char cmsg[512];
        memset(cmsg, ' ', sizeof cmsg); cmsg[sizeof cmsg - 1] = 0;
        memcpy(cmsg, msg.toLatin1().constData(), msg.size());
        int n = g65.gen65(cmsg, 2, 1, 1.0, 48000.0, w48);
        double pk = 1.0;
        for (int j = 0; j < n; ++j) if (abs(w48[j]) > pk) pk = abs(w48[j]);
        std::vector<float> o(n/4);
        for (int i = 0; i < n/4; ++i) o[i] = (float)(w48[4*i]/pk);
        QString fn = QString("%1/%2.f32").arg(argv[1]).arg(QString(msg).replace(' ', '_'));
        QFile f(fn); f.open(QIODevice::WriteOnly); f.write((const char*)o.data(), o.size()*4);
        printf("%s %d\n", qPrintable(fn), (int)o.size());
    }
    return 0;
}
