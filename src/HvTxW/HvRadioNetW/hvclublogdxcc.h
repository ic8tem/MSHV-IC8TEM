/* MSHV-IC8TEM  V8: Club Log DXCC status and alerts for needed DXCC
 *
 * Idea of Manoj Kumar R, VU2CPL (JTDX-VU, https://github.com/vu2cpl/jtdx-vu):
 * the log of the operator is downloaded from Club Log (getadif.php, with the
 * email, the password and the call of the Club Log upload of MSHV) once a day;
 * with the MSHV log it tells which DXCC entities are worked, on which band and
 * in which group of modes (CW, Phone, Data). A live decode of a station of a
 * DXCC never worked (ATNO), new on the band or new in the group of modes opens
 * a desktop notification and/or sends a Telegram message, at most once per
 * call, band and group in the chosen minutes. The code here is new.
 *
 * May be used under the terms of the GNU General Public License (GPL)
 */
#ifndef HVCLUBLOGDXCC_H
#define HVCLUBLOGDXCC_H

#include <QObject>
#include <QString>
#include <QStringList>
#include <QHash>
#include <QSet>
#include <QDateTime>
#include <QList>
#include <QPointer>
#include <functional>

class QLineEdit;
class QLabel;
class QWidget;
class QTimer;
class QNetworkAccessManager;
class QSystemTrayIcon;
class HvCty;

class HvClubLogDxcc : public QObject
{
    Q_OBJECT
public:
    HvClubLogDxcc(const QString &app_path,QLineEdit *mail,QLineEdit *pass,QLabel *call,QWidget *window);
    virtual ~HvClubLogDxcc();
    void SetLocalLogProvider(std::function<QStringList()> f);// "call|band|mode" of every QSO of the MSHV log
    void LocalLogChanged();                                    // the MSHV log is read again at the next check
    bool AlertsOn() const;
    // a live decode: call of the station that transmits, band as in MSHV ("144 MHz"), mode, dial frequency in Hz
    void CheckCall(const QString &call,const QString &band,const QString &mode,const QString &freq_hz);

public slots:
    void ShowSettings();

private slots:
    void HourlyCheck();
    void LoadSavedAdif();

private:
    typedef std::function<void(bool ok,const QByteArray &reply,const QString &err)> PostDone;
    QString s_app_path;
    QString s_set_path;
    QString s_adif_path;
    QPointer<QLineEdit> le_mail;
    QPointer<QLineEdit> le_pass;
    QPointer<QLabel> l_call;
    QWidget *w_window;
    QNetworkAccessManager *nam;
    QTimer *t_hourly;
    HvCty *cty;
    QSystemTrayIcon *tray;
    std::function<QStringList()> local_provider;
    bool local_dirty;
    QDateTime local_built;
    bool busy_dl;
    QString s_status;
    // settings
    bool f_dl;
    bool f_atno;
    bool f_band;
    bool f_mode;
    int cooldown_min;
    bool f_desk;
    bool f_tg;
    QString tg_token;
    QString tg_chat;
    QDateTime last_dl;      // UTC
    int qso_count;
    // worked DXCC (country names of cty.dat): from Club Log and from the MSHV log
    QSet<QString> cl_all, lo_all;
    QHash<QString,QSet<QString> > cl_band, lo_band;   // band key ("2M", "13CM") -> countries
    QHash<QString,QSet<QString> > cl_mode, lo_mode;   // "CW" "PHONE" "DATA" -> countries
    QHash<QString,QDateTime> last_alert;              // call|band|group -> time of the alert
    QList<QDateTime> recent_alerts;                   // flood guard

    void ReadSettings();
    void SaveSettings();
    void Download(QWidget *report_to);
    int ParseAdif(const QByteArray &data);            // fills cl_*, returns the QSOs read
    void BuildLocal();
    QString Country(const QString &call);
    void Notify(int level,const QString &call,const QString &country,const QString &band,const QString &mode);
    void SendDesktop(const QString &title,const QString &body);
    void SendTelegram(const QString &title,const QString &body,QWidget *report_to);
    void HttpsPost(const QString &url,const QByteArray &body,const QString &ctype,PostDone done);
    QString StatusText() const;
    static QString BandKeyMshv(const QString &band);
    static QString ModeGroup(const QString &mode);
signals:
    void StatusChanged(QString);
};

#endif
