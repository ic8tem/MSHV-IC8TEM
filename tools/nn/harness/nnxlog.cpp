// feature log for the test builds (NN_EXPERIMENT): one line per event, "tag|x0,x1,...|text"
#include <QString>
#include <QMutex>
#include <cstdio>
#include <cstdlib>
static QMutex s_mx;
static FILE *s_f = 0;
static bool s_init = false;
void NnxLog(const char *tag, const float *x, int n, const QString &text)
{
    QMutexLocker lk(&s_mx);
    if (!s_init)
    {
        s_init = true;
        const char *p = getenv("NNX_LOG");
        if (p) s_f = fopen(p, "a");
    }
    if (!s_f) return;
    fprintf(s_f, "%s|", tag);
    for (int i = 0; i < n; ++i) fprintf(s_f, i ? ",%.6g" : "%.6g", x[i]);
    fprintf(s_f, "|%s\n", text.toLatin1().constData());
    fflush(s_f);
}
