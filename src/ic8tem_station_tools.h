/* MSHV-IC8TEM station tools (2.76.7-ic8tem.41), header only, no Q_OBJECT.
 *
 *  - trail of the last operations, written into the crash report (see ic8tem_crash.h)
 *  - clock check: SNTP at start and every hour (offset of the PC clock)
 *  - daily copy of the log (log/daily/yyyy-MM-dd, the last 14 days)
 *  - cleaning of the old RX WAV files
 *  - export and import of the settings (one file, applied at the next start)
 *
 * Used by main.cpp and main_ms.cpp.
 */
#ifndef IC8TEM_STATION_TOOLS_H
#define IC8TEM_STATION_TOOLS_H

#include <QByteArray>
#include <QCoreApplication>
#include <QDesktopServices>
#include <QMessageBox>
#include <QPushButton>
#include <QUrl>
#include <QWidget>
#include <QDataStream>
#include <QDate>
#include <QDateTime>
#include <QDir>
#include <QDirIterator>
#include <QFile>
#include <QFileInfo>
#include <QList>
#include <QObject>
#include <QPair>
#include <QRegExp>
#include <QSaveFile>
#include <QString>
#include <QStringList>
#include <QTime>
#include <QTimer>
#include <QUdpSocket>
#include <atomic>
#include <cstring>
#include <functional>

namespace Ic8temTools
{

// ------------------------------------------------------------ trail of the last operations
struct TrailBuf
{
    char line[48][128];
    std::atomic<unsigned> next;
};
inline TrailBuf &Trail()
{
    static TrailBuf t;
    return t;
}
inline void Note(const QString &what)
{
    TrailBuf &t = Trail();
    const unsigned i = t.next.fetch_add(1) % 48;
    QByteArray b = (QDateTime::currentDateTimeUtc().toString("HH:mm:ss.zzz") + " " + what).toUtf8().left(126);
    t.line[i][0] = 0;
    memcpy(t.line[i], b.constData(), (size_t)b.size());
    t.line[i][b.size()] = 0;
}
inline QString CrashDir(const QString &app_path)
{
    return app_path + "/CrashReports";
}

// ------------------------------------------------------------ clock check (SNTP)
class ClockCheck
{
public:
    // ok, offset of the PC clock in seconds (positive: the PC is behind), server, round trip in ms
    std::function<void(bool, double, const QString &, int)> done;
    bool Busy() const { return busy_; }
    void Start(QObject *parent)
    {
        if (busy_) return;
        busy_ = true;
        servers_ = QStringList() << "pool.ntp.org" << "time.google.com" << "time.cloudflare.com" << "time.windows.com";
        idx_ = 0;
        if (!sock_)
        {
            sock_ = new QUdpSocket(parent);
            timer_ = new QTimer(parent);
            timer_->setSingleShot(true);
            QObject::connect(sock_, &QUdpSocket::connected, [this]() { Send(); });
            QObject::connect(sock_, &QUdpSocket::readyRead, [this]() { Read(); });
            QObject::connect(timer_, &QTimer::timeout, [this]() { ++idx_; Try(); });
        }
        Try();
    }
private:
    QUdpSocket *sock_ = nullptr;
    QTimer *timer_ = nullptr;
    QStringList servers_;
    int idx_ = 0;
    bool busy_ = false;
    qint64 t1_ = 0;
    QByteArray sent_ts_;
    static void PutTs(QByteArray &b, int at, qint64 ms)
    {
        const quint64 sec = (quint64)(ms / 1000) + 2208988800ULL;
        const quint64 frac = (quint64)((ms % 1000) * 4294967296.0 / 1000.0);
        for (int i = 0; i < 4; ++i) b[at + i] = (char)((sec >> (24 - 8 * i)) & 0xff);
        for (int i = 0; i < 4; ++i) b[at + 4 + i] = (char)((frac >> (24 - 8 * i)) & 0xff);
    }
    static double GetTsMs(const QByteArray &b, int at)
    {
        quint64 sec = 0, frac = 0;
        for (int i = 0; i < 4; ++i) sec = (sec << 8) | (quint8)b[at + i];
        for (int i = 0; i < 4; ++i) frac = (frac << 8) | (quint8)b[at + 4 + i];
        if (sec < 0x80000000ULL) sec += 4294967296ULL; // NTP era 1 (from 2036)
        return ((double)sec - 2208988800.0) * 1000.0 + (double)frac * 1000.0 / 4294967296.0;
    }
    void Finish(bool ok, double off_s, const QString &srv, int rtt)
    {
        timer_->stop();
        sock_->abort();
        busy_ = false;
        if (done) done(ok, off_s, srv, rtt);
    }
    void Try()
    {
        sock_->abort();
        if (idx_ >= servers_.count())
        {
            Finish(false, 0.0, QString(), 0);
            return;
        }
        timer_->start(3000);
        sock_->connectToHost(servers_.at(idx_), 123);
    }
    void Send()
    {
        QByteArray req(48, 0);
        req[0] = 0x23; // LI 0, version 4, client
        t1_ = QDateTime::currentMSecsSinceEpoch();
        PutTs(req, 40, t1_);
        sent_ts_ = req.mid(40, 8);
        sock_->write(req);
    }
    void Read()
    {
        while (sock_->hasPendingDatagrams())
        {
            QByteArray b(qMax<qint64>(48, sock_->pendingDatagramSize()), 0);
            const qint64 n = sock_->readDatagram(b.data(), b.size());
            const qint64 t4 = QDateTime::currentMSecsSinceEpoch();
            if (n < 48 || !busy_) continue;
            if (((quint8)b[0] & 7) != 4 || (quint8)b[1] == 0) continue; // server reply, no kiss-o'-death
            if (b.mid(24, 8) != sent_ts_) continue;                       // reply to our request
            const double t2 = GetTsMs(b, 32), t3 = GetTsMs(b, 40);
            const double off = ((t2 - (double)t1_) + (t3 - (double)t4)) / 2.0;
            const double rtt = ((double)t4 - (double)t1_) - (t3 - t2);
            if (rtt < 0.0 || rtt > 2000.0)
            {
                ++idx_;
                Try();
                return;
            }
            Finish(true, off / 1000.0, servers_.at(idx_), (int)(rtt + 0.5));
            return;
        }
    }
};

// ------------------------------------------------------------ daily copy of the log
inline void DailyLogCopy(const QString &app_path, int keep = 14)
{
    const QString log = app_path + "/log";
    const QString day = QDate::currentDate().toString("yyyy-MM-dd");
    const QString dst = log + "/daily/" + day;
    if (QDir(dst).exists()) return;
    const QStringList files = QStringList() << "mshvlog.edim" << "mshvlog.adi";
    bool any = false;
    for (int i = 0; i < files.count(); ++i) if (QFile::exists(log + "/" + files.at(i))) any = true;
    if (!any) return;
    if (!QDir().mkpath(dst)) return;
    for (int i = 0; i < files.count(); ++i)
    {
        const QString src = log + "/" + files.at(i);
        if (QFile::exists(src)) QFile::copy(src, dst + "/" + files.at(i));
    }
    QDir dd(log + "/daily");
    QStringList days = dd.entryList(QDir::Dirs | QDir::NoDotAndDotDot, QDir::Name);
    QStringList dated;
    QRegExp rx("\\d{4}-\\d{2}-\\d{2}");
    for (int i = 0; i < days.count(); ++i) if (rx.exactMatch(days.at(i))) dated << days.at(i);
    while (dated.count() > keep) QDir(dd.filePath(dated.takeFirst())).removeRecursively();
    Note("daily copy of the log " + day);
}

// ------------------------------------------------------------ old RX WAV files
inline int CleanOldWavs(const QString &dir, int days, int max_files = 3000)
{
    if (days <= 0) return 0;
    const QDateTime limit = QDateTime::currentDateTime().addDays(-days);
    int n = 0;
    QDirIterator it(dir, QDir::Files, QDirIterator::Subdirectories);
    while (it.hasNext() && n < max_files)
    {
        it.next();
        const QFileInfo fi = it.fileInfo();
        if (fi.suffix().toLower() != "wav") continue;
        if (fi.lastModified() >= limit) continue;
        if (QFile::remove(fi.filePath())) ++n;
    }
    if (n > 0) Note(QString("deleted %1 RX WAV files older than %2 days").arg(n).arg(days));
    return n;
}

// ------------------------------------------------------------ export and import of the settings
// File: "MSHV-IC8TEM-SETTINGS", format 1, version, UTC time, count, (relative path, compressed bytes)...
inline bool SafeRelPath(const QString &rel)
{
    if (rel.isEmpty() || rel.contains('\\') || rel.contains(':') || rel.startsWith('/')) return false;
    const QStringList parts = rel.split('/');
    for (int i = 0; i < parts.count(); ++i)
        if (parts.at(i).isEmpty() || parts.at(i) == "." || parts.at(i) == "..") return false;
    return true;
}
inline bool SkipInBundle(const QString &rel)
{
    return rel.startsWith("resources/");
}
inline bool ExportSettings(const QString &app_path, const QString &file, const QString &version, int &count, QString &err)
{
    const QDir sd(app_path + "/settings");
    QList<QPair<QString, QByteArray> > items;
    QDirIterator it(sd.absolutePath(), QDir::Files | QDir::Hidden, QDirIterator::Subdirectories);
    while (it.hasNext())
    {
        it.next();
        const QString rel = sd.relativeFilePath(it.filePath());
        if (SkipInBundle(rel) || !SafeRelPath(rel)) continue;
        QFile f(it.filePath());
        if (!f.open(QIODevice::ReadOnly)) continue;
        items << qMakePair(rel, f.readAll());
    }
    QSaveFile out(file);
    if (!out.open(QIODevice::WriteOnly))
    {
        err = out.errorString();
        return false;
    }
    QDataStream ds(&out);
    ds.setVersion(QDataStream::Qt_5_0);
    ds << QByteArray("MSHV-IC8TEM-SETTINGS") << (quint32)1 << version << QDateTime::currentDateTimeUtc() << (quint32)items.count();
    for (int i = 0; i < items.count(); ++i) ds << items.at(i).first << qCompress(items.at(i).second, 9);
    if (ds.status() != QDataStream::Ok || !out.commit())
    {
        err = out.errorString();
        return false;
    }
    count = items.count();
    Note(QString("settings exported (%1 files)").arg(count));
    return true;
}
inline QString PendingDir(const QString &app_path)
{
    return app_path + "/settings_import_pending";
}
// Reads a bundle into settings_import_pending; it is applied at the next start.
inline bool StageImport(const QString &app_path, const QString &file, QString &version, QDateTime &made, int &count, QString &err)
{
    QFile in(file);
    if (!in.open(QIODevice::ReadOnly))
    {
        err = in.errorString();
        return false;
    }
    QDataStream ds(&in);
    ds.setVersion(QDataStream::Qt_5_0);
    QByteArray magic;
    quint32 fmt = 0, n = 0;
    ds >> magic >> fmt;
    if (magic != QByteArray("MSHV-IC8TEM-SETTINGS") || fmt != 1)
    {
        err = "not an MSHV-IC8TEM settings file";
        return false;
    }
    ds >> version >> made >> n;
    if (ds.status() != QDataStream::Ok || n > 5000)
    {
        err = "damaged settings file";
        return false;
    }
    QList<QPair<QString, QByteArray> > items;
    for (quint32 i = 0; i < n; ++i)
    {
        QString rel;
        QByteArray z;
        ds >> rel >> z;
        if (ds.status() != QDataStream::Ok)
        {
            err = "damaged settings file";
            return false;
        }
        if (!SafeRelPath(rel) || SkipInBundle(rel)) continue;
        const QByteArray data = qUncompress(z);
        quint32 expected = 0;
        for (int k = 0; k < 4 && k < z.size(); ++k) expected = (expected << 8) | (quint8)z.at(k);
        if (data.isEmpty() && expected > 0)
        {
            err = "damaged settings file";
            return false;
        }
        items << qMakePair(rel, data);
    }
    if (items.isEmpty())
    {
        err = "no settings in the file";
        return false;
    }
    const QString pend = PendingDir(app_path);
    QDir(pend).removeRecursively();
    for (int i = 0; i < items.count(); ++i)
    {
        const QString dst = pend + "/" + items.at(i).first;
        QDir().mkpath(QFileInfo(dst).absolutePath());
        QFile f(dst);
        if (!f.open(QIODevice::WriteOnly) || f.write(items.at(i).second) != items.at(i).second.size())
        {
            err = f.errorString();
            QDir(pend).removeRecursively();
            return false;
        }
    }
    QFile ready(pend + "/.ready");
    if (!ready.open(QIODevice::WriteOnly))
    {
        err = ready.errorString();
        QDir(pend).removeRecursively();
        return false;
    }
    ready.write(file.toUtf8());
    ready.close();
    count = items.count();
    Note(QString("settings staged for import (%1 files)").arg(count));
    return true;
}
inline QString &ImportReport()
{
    static QString s;
    return s;
}
inline void CopyTree(const QString &from, const QString &to, bool skip_resources)
{
    QDir src(from);
    QDirIterator it(from, QDir::Files | QDir::Hidden, QDirIterator::Subdirectories);
    while (it.hasNext())
    {
        it.next();
        const QString rel = src.relativeFilePath(it.filePath());
        if (skip_resources && SkipInBundle(rel)) continue;
        const QString dst = to + "/" + rel;
        QDir().mkpath(QFileInfo(dst).absolutePath());
        QFile::remove(dst);
        QFile::copy(it.filePath(), dst);
    }
}
// Called by main() before the settings are read: applies a staged import, keeping a backup.
inline void ApplyStagedImport(const QString &app_path)
{
    const QString pend = PendingDir(app_path);
    QFile ready(pend + "/.ready");
    if (!ready.exists()) return;
    QString from;
    if (ready.open(QIODevice::ReadOnly)) from = QString::fromUtf8(ready.readAll());
    ready.close();
    const QString backup = app_path + "/settings_backup_" + QDateTime::currentDateTime().toString("yyyyMMdd_HHmmss");
    CopyTree(app_path + "/settings", backup, true);
    QFile::remove(pend + "/.ready");
    CopyTree(pend, app_path + "/settings", true);
    QDir(pend).removeRecursively();
    ImportReport() = from + "\n" + backup;
    Note("settings imported, backup in " + backup);
}

// At start: tells where the report of a crash of the previous session is (once per report).
inline void NoticePreviousCrash(QWidget *parent, const QString &app_path)
{
    const QString dir = Ic8temTools::CrashDir(app_path);
    QDir d(dir);
    const QFileInfoList l = d.entryInfoList(QStringList() << "crash_*.txt", QDir::Files, QDir::Time);
    if (l.isEmpty()) return;
    QFile seen(dir + "/last_seen");
    QString last;
    if (seen.open(QIODevice::ReadOnly)) last = QString::fromUtf8(seen.readAll()).trimmed();
    seen.close();
    for (int i = 10; i < l.count(); ++i) // keep the last 10 reports
    {
        QFile::remove(l.at(i).absoluteFilePath());
        QFile::remove(l.at(i).absolutePath() + "/" + l.at(i).completeBaseName() + ".dmp");
    }
    const QFileInfo newest = l.first();
    if (newest.fileName() == last) return;
    if (seen.open(QIODevice::WriteOnly)) seen.write(newest.fileName().toUtf8());
    seen.close();
    QMessageBox mb(parent);
    mb.setIcon(QMessageBox::Warning);
    mb.setWindowTitle("MSHV");
    mb.setText(QCoreApplication::translate("Main_Ms", "MSHV closed unexpectedly the last time it was used.") + "\n\n" +
               QCoreApplication::translate("Main_Ms", "A report was saved in:") + "\n" + QDir::toNativeSeparators(newest.absoluteFilePath()) + "\n\n" +
               QCoreApplication::translate("Main_Ms", "You can send it to IC8TEM with a few words on what you were doing."));
    QPushButton *open = mb.addButton(QCoreApplication::translate("Main_Ms", "Open The Folder"), QMessageBox::ActionRole);
    mb.addButton(QMessageBox::Close);
    mb.exec();
    if (mb.clickedButton() == open) QDesktopServices::openUrl(QUrl::fromLocalFile(dir));
}
} // namespace Ic8temTools

#endif
