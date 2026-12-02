/* MSHV-IC8TEM  V8: Club Log DXCC status and alerts for needed DXCC (see hvclublogdxcc.h)
 * May be used under the terms of the GNU General Public License (GPL)
 */
#include "hvclublogdxcc.h"
#include "../../HvDecodeList/hvcty.h"
#include "../../mshv_ic8tem_version.h"
#include "../../mshv_ic8tem_base.h"
#define _BANDS_H_
#define _LAMBDA_H_
#include "../../config_band_all.h"

#include <QApplication>
#include <QCheckBox>
#include <QDialog>
#include <QDialogButtonBox>
#include <QDir>
#include <QFile>
#include <QFileInfo>
#include <QFormLayout>
#include <QGroupBox>
#include <QHBoxLayout>
#include <QIcon>
#include <QJsonDocument>
#include <QJsonObject>
#include <QLabel>
#include <QLineEdit>
#include <QMessageBox>
#include <QNetworkAccessManager>
#include <QNetworkReply>
#include <QNetworkRequest>
#include <QProcess>
#include <QPushButton>
#include <QSpinBox>
#include <QSslSocket>
#include <QStandardPaths>
#include <QSystemTrayIcon>
#include <QTextStream>
#include <QTimer>
#include <QUrl>
#include <QVBoxLayout>

#define CL_STALE_HOURS   24
#define CL_LOCAL_REBUILD (10*60)    // the MSHV log is read again at most every 10 minutes (or when it changes)
#define CL_FLOOD_N       10         // at most 10 alerts ...
#define CL_FLOOD_S       (5*60)     // ... in 5 minutes

HvClubLogDxcc::HvClubLogDxcc(const QString &app_path,QLineEdit *mail,QLineEdit *pass,QLabel *call,QWidget *window)
        : QObject(window)
{
    s_app_path = app_path;
    s_set_path = app_path+"/settings/ms_clublog_dxcc";
    s_adif_path = app_path+"/log/clublog_dxcc.adi";
    le_mail = mail;
    le_pass = pass;
    l_call = call;
    w_window = window;
    nam = new QNetworkAccessManager(this);
    cty = new HvCty(0);                             // the list of cty.dat is read by the decode list
    tray = 0;
    local_dirty = true;
    busy_dl = false;
    f_dl = false;
    f_atno = true;
    f_band = true;
    f_mode = false;
    cooldown_min = 15;
    f_desk = false;
    f_tg = false;
    qso_count = 0;
    ReadSettings();
    s_status = StatusText();

    t_hourly = new QTimer(this);
    connect(t_hourly, SIGNAL(timeout()), this, SLOT(HourlyCheck()));
    t_hourly->start(3600*1000);
    QTimer::singleShot(8000, this, SLOT(LoadSavedAdif()));     // the last download, without network
    QTimer::singleShot(60000, this, SLOT(HourlyCheck()));      // a new download if older than 24 h
}
HvClubLogDxcc::~HvClubLogDxcc()
{
    delete cty;
}
void HvClubLogDxcc::SetLocalLogProvider(std::function<QStringList()> f)
{
    local_provider = f;
    local_dirty = true;
}
void HvClubLogDxcc::LocalLogChanged()
{
    local_dirty = true;
}
bool HvClubLogDxcc::AlertsOn() const
{
    return (f_desk || f_tg) && (f_atno || f_band || f_mode);
}
void HvClubLogDxcc::ReadSettings()
{
    QFile f(s_set_path);
    if (!f.open(QIODevice::ReadOnly | QIODevice::Text)) return;
    QTextStream in(&f);
    while (!in.atEnd())
    {
        const QString l = in.readLine();
        const int p = l.indexOf('=');
        if (p <= 0) continue;
        const QString k = l.left(p).trimmed();
        const QString v = l.mid(p+1);
        if (k=="dl") f_dl = (v=="1");
        else if (k=="atno") f_atno = (v=="1");
        else if (k=="band") f_band = (v=="1");
        else if (k=="mode") f_mode = (v=="1");
        else if (k=="cooldown") cooldown_min = qBound(5,v.toInt(),120);
        else if (k=="desk") f_desk = (v=="1");
        else if (k=="tg") f_tg = (v=="1");
        else if (k=="tg_chat") tg_chat = v.trimmed();
        else if (k=="tg_token") tg_token = v.trimmed();
        else if (k=="last_dl")
        {
            last_dl = QDateTime::fromString(v.trimmed(),Qt::ISODate);
            last_dl.setTimeSpec(Qt::UTC);
        }
        else if (k=="qsos") qso_count = v.toInt();
    }
    f.close();
}
void HvClubLogDxcc::SaveSettings()
{
    QString buf;
    QTextStream out(&buf);
    out << "dl=" << (f_dl ? 1 : 0) << "\n";
    out << "atno=" << (f_atno ? 1 : 0) << "\n";
    out << "band=" << (f_band ? 1 : 0) << "\n";
    out << "mode=" << (f_mode ? 1 : 0) << "\n";
    out << "cooldown=" << cooldown_min << "\n";
    out << "desk=" << (f_desk ? 1 : 0) << "\n";
    out << "tg=" << (f_tg ? 1 : 0) << "\n";
    out << "tg_chat=" << tg_chat << "\n";
    out << "tg_token=" << tg_token << "\n";
    out << "last_dl=" << (last_dl.isValid() ? last_dl.toString(Qt::ISODate) : QString()) << "\n";
    out << "qsos=" << qso_count << "\n";
    out.flush();
    buf = MshvKeepUnknownSettingLines(s_set_path,buf);//V1
    QFile f(s_set_path);
    if (!f.open(QIODevice::WriteOnly | QIODevice::Text)) return;
    QTextStream fo(&f);
    fo << buf;
    fo.flush();
    f.close();
}
QString HvClubLogDxcc::StatusText() const
{
    if (!last_dl.isValid()) return tr("Club Log: not downloaded yet");
    return tr("Club Log: %1 QSOs, downloaded %2 UTC").arg(qso_count).arg(last_dl.toString("yyyy-MM-dd hh:mm"));
}
// "144 MHz" (band list of MSHV) -> "2M"; an ADIF band ("2m") -> "2M"
QString HvClubLogDxcc::BandKeyMshv(const QString &band)
{
    for (int i = 0; i < COUNT_BANDS; ++i)
    {
        if (band == lst_bands[i]) return lst_lambda[i];
    }
    return band.trimmed().toUpper();
}
QString HvClubLogDxcc::ModeGroup(const QString &m0)
{
    const QString m = m0.trimmed().toUpper();
    if (m=="CW") return "CW";
    if (m=="SSB" || m=="USB" || m=="LSB" || m=="AM" || m=="FM" || m=="DIGITALVOICE" || m=="PHONE" ||
            m=="C4FM" || m=="DSTAR" || m=="DMR" || m=="FREEDV") return "PHONE";
    return "DATA";
}
QString HvClubLogDxcc::Country(const QString &call)
{
    QString c;
    if (!cty->FindCountryFast(call.trimmed().toUpper(),c)) return QString();
    if (c.isEmpty() || c=="Unknown") return QString();
    return c;
}
void HvClubLogDxcc::LoadSavedAdif()
{
    QFile f(s_adif_path);
    if (!f.open(QIODevice::ReadOnly)) return;
    const QByteArray d = f.readAll();
    f.close();
    ParseAdif(d);
}
void HvClubLogDxcc::HourlyCheck()
{
    if (!f_dl || busy_dl) return;
    if (last_dl.isValid() && last_dl.secsTo(QDateTime::currentDateTimeUtc()) < CL_STALE_HOURS*3600 &&
            QFile::exists(s_adif_path)) return;
    Download(0);
}
int HvClubLogDxcc::ParseAdif(const QByteArray &d)
{
    cl_all.clear();
    cl_band.clear();
    cl_mode.clear();
    QHash<QString,QString> cache;                   // call -> country, a station worked many times is looked up once
    int n = 0;
    QString call, band, mode;
    int i = 0;
    const int len = d.size();
    int eoh = d.indexOf("<EOH>");
    if (eoh < 0) eoh = d.indexOf("<eoh>");
    if (eoh >= 0) i = eoh + 5;
    while (i < len)
    {
        const int lt = d.indexOf('<',i);
        if (lt < 0) break;
        const int gt = d.indexOf('>',lt+1);
        if (gt < 0) break;
        const QList<QByteArray> parts = d.mid(lt+1,gt-lt-1).split(':');
        const QByteArray name = parts.at(0).trimmed().toUpper();
        if (name == "EOR")
        {
            if (!call.isEmpty())
            {
                QString c;
                QHash<QString,QString>::const_iterator it = cache.constFind(call);
                if (it != cache.constEnd()) c = it.value();
                else
                {
                    c = Country(call);
                    cache.insert(call,c);
                }
                if (!c.isEmpty())
                {
                    cl_all.insert(c);
                    if (!band.isEmpty()) cl_band[band].insert(c);
                    cl_mode[ModeGroup(mode)].insert(c);
                }
                ++n;
            }
            call.clear();
            band.clear();
            mode.clear();
            i = gt + 1;
            continue;
        }
        const int vlen = parts.count() > 1 ? qMax(0,parts.at(1).trimmed().toInt()) : 0;
        const QByteArray val = d.mid(gt+1,vlen);
        if (name == "CALL") call = QString::fromUtf8(val).trimmed().toUpper();
        else if (name == "BAND") band = QString::fromUtf8(val).trimmed().toUpper();
        else if (name == "MODE") mode = QString::fromUtf8(val).trimmed().toUpper();
        i = gt + 1 + vlen;
    }
    return n;
}
void HvClubLogDxcc::BuildLocal()
{
    lo_all.clear();
    lo_band.clear();
    lo_mode.clear();
    local_dirty = false;
    local_built = QDateTime::currentDateTimeUtc();
    if (!local_provider) return;
    const QStringList l = local_provider();
    QHash<QString,QString> cache;
    for (int i = 0; i < l.count(); ++i)
    {
        const QStringList p = l.at(i).split('|');
        if (p.count() < 3) continue;
        const QString call = p.at(0).trimmed().toUpper();
        if (call.isEmpty()) continue;
        QString c;
        QHash<QString,QString>::const_iterator it = cache.constFind(call);
        if (it != cache.constEnd()) c = it.value();
        else
        {
            c = Country(call);
            cache.insert(call,c);
        }
        if (c.isEmpty()) continue;
        lo_all.insert(c);
        lo_band[BandKeyMshv(p.at(1))].insert(c);
        lo_mode[ModeGroup(p.at(2))].insert(c);
    }
}
void HvClubLogDxcc::CheckCall(const QString &call0,const QString &band,const QString &mode,const QString &freq_hz)
{
    if (!AlertsOn()) return;
    const QString call = call0.trimmed().toUpper();
    if (call.isEmpty() || call.contains('<') || call.contains('.')) return;   // hashed or not a call
    if (l_call && call == l_call->text().trimmed().toUpper()) return;
    if (local_dirty || !local_built.isValid() || local_built.secsTo(QDateTime::currentDateTimeUtc()) > CL_LOCAL_REBUILD)
        BuildLocal();
    const QString country = Country(call);
    if (country.isEmpty()) return;
    QString bk = BandKeyMshv(band);
    double up = 0.0, down = 0.0;
    if (MshvQo100Freqs(freq_hz.toDouble()/1000000.0,up,down)) bk = "13CM";   // QO-100 counts on the uplink band (V9)
    const QString mg = ModeGroup(mode);
    int level = -1;
    if (!cl_all.contains(country) && !lo_all.contains(country))
    {
        if (f_atno) level = 0;
    }
    else if (!cl_band.value(bk).contains(country) && !lo_band.value(bk).contains(country))
    {
        if (f_band) level = 1;
    }
    else if (!cl_mode.value(mg).contains(country) && !lo_mode.value(mg).contains(country))
    {
        if (f_mode) level = 2;
    }
    if (level < 0) return;
    const QDateTime now = QDateTime::currentDateTimeUtc();
    const QString key = call+"|"+bk+"|"+mg;
    const QDateTime last = last_alert.value(key);
    if (last.isValid() && last.secsTo(now) < cooldown_min*60) return;
    while (!recent_alerts.isEmpty() && recent_alerts.first().secsTo(now) > CL_FLOOD_S) recent_alerts.removeFirst();
    if (recent_alerts.count() >= CL_FLOOD_N) return;  // a band opening with a new log: no flood of messages
    last_alert.insert(key,now);
    recent_alerts.append(now);
    Notify(level,call,country,bk.toLower(),mode);
}
void HvClubLogDxcc::Notify(int level,const QString &call,const QString &country,const QString &band,const QString &mode)
{
    QString label;
    if (level==0) label = "ATNO";
    else if (level==1) label = tr("New band");
    else label = tr("New mode");
    const QString title = label+": "+call;
    const QString body = country+" \xC2\xB7 "+band+" \xC2\xB7 "+mode;
    if (f_desk) SendDesktop(title,body);
    if (f_tg) SendTelegram(title,body,0);
}
void HvClubLogDxcc::SendDesktop(const QString &title,const QString &body)
{
#if defined Q_OS_MAC
    QString b = body, t = title;
    b.replace("\\","\\\\").replace("\"","\\\"");
    t.replace("\\","\\\\").replace("\"","\\\"");
    QProcess::startDetached("/usr/bin/osascript",QStringList()<<"-e"<<
                            "display notification \""+b+"\" with title \""+t+"\" subtitle \"MSHV-IC8TEM\"");
    return;
#else
#if !defined Q_OS_WIN
    const QString ns = QStandardPaths::findExecutable("notify-send");// Linux and BSD desktops
    if (!ns.isEmpty())
    {
        QProcess::startDetached(ns,QStringList()<<"-a"<<"MSHV-IC8TEM"<<title<<body);
        return;
    }
#endif
    if (!tray && QSystemTrayIcon::isSystemTrayAvailable())
    {
        tray = new QSystemTrayIcon(QIcon(":pic/ms_ico.png"),this);
        tray->setToolTip("MSHV-IC8TEM");
        tray->show();
        QPointer<QSystemTrayIcon> tp = tray;           // a new tray icon may lose its first message
        QTimer::singleShot(1000, this, [tp,title,body]()
        {
            if (tp) tp->showMessage(title,body,QSystemTrayIcon::Information,10000);
        });
        return;
    }
    if (tray) tray->showMessage(title,body,QSystemTrayIcon::Information,10000);
#endif
}
void HvClubLogDxcc::SendTelegram(const QString &title,const QString &body,QWidget *report_to)
{
    QPointer<QWidget> rep = report_to;
    if (tg_token.isEmpty() || tg_chat.isEmpty())
    {
        if (rep) QMessageBox::warning(rep,"MSHV-IC8TEM",tr("Telegram bot token and chat ID are needed."));
        return;
    }
    QJsonObject o;
    o.insert("chat_id",tg_chat);
    o.insert("text","<b>"+title.toHtmlEscaped()+"</b>\n"+body.toHtmlEscaped());
    o.insert("parse_mode",QString("HTML"));
    HttpsPost("https://api.telegram.org/bot"+tg_token+"/sendMessage",QJsonDocument(o).toJson(QJsonDocument::Compact),
              "application/json",[rep](bool ok,const QByteArray &reply,const QString &err)
    {
        const bool good = ok && QJsonDocument::fromJson(reply).object().value("ok").toBool();
        if (!rep) return;
        if (good) QMessageBox::information(rep,"MSHV-IC8TEM",tr("Telegram test message sent."));
        else
        {
            QString why = QJsonDocument::fromJson(reply).object().value("description").toString();
            if (why.isEmpty()) why = err.isEmpty() ? QString::fromUtf8(reply.left(300)) : err;
            QMessageBox::warning(rep,"MSHV-IC8TEM",tr("Telegram send failed: %1").arg(why));
        }
    });
}
// HTTPS POST: with Qt and OpenSSL when they are there, otherwise with the curl of the system (Windows 10/11,
// as the automatic updates). For curl the address and the data go through its standard input (-K -), so a
// password or a token is never on the command line of a process.
void HvClubLogDxcc::HttpsPost(const QString &url,const QByteArray &body,const QString &ctype,PostDone done)
{
    if (QSslSocket::supportsSsl())
    {
        QNetworkRequest req((QUrl(url)));
        req.setHeader(QNetworkRequest::ContentTypeHeader,ctype);
        req.setHeader(QNetworkRequest::UserAgentHeader,"MSHV-IC8TEM/" MSHV_IC8TEM_VERSION);
        req.setAttribute(QNetworkRequest::FollowRedirectsAttribute,true);
        QNetworkReply *r = nam->post(req,body);
        connect(r, &QNetworkReply::finished, this, [r,done]()
        {
            r->deleteLater();
            const QByteArray data = r->readAll();
            const bool ok = (r->error() == QNetworkReply::NoError);
            done(ok,data,ok ? QString() : r->errorString());
        });
        return;
    }
    const QString curl = QStandardPaths::findExecutable("curl");
    if (curl.isEmpty())
    {
        done(false,QByteArray(),tr("HTTPS is not available (no OpenSSL and no curl)"));
        return;
    }
    QString b = QString::fromUtf8(body), u = url;
    b.replace("\\","\\\\").replace("\"","\\\"").replace("\n","\\n").replace("\r","\\r").replace("\t","\\t");
    u.replace("\\","\\\\").replace("\"","\\\"");
    QString cfg;
    cfg += "url = \""+u+"\"\n";
    cfg += "header = \"Content-Type: "+ctype+"\"\n";
    cfg += "user-agent = \"MSHV-IC8TEM/" MSHV_IC8TEM_VERSION "\"\n";
    cfg += "data-binary = \""+b+"\"\n";
    cfg += "silent\nshow-error\nlocation\nmax-time = 300\n";
    QProcess *pr = new QProcess(this);
    connect(pr, static_cast<void (QProcess::*)(int,QProcess::ExitStatus)>(&QProcess::finished), this,
            [pr,done](int code,QProcess::ExitStatus st)
    {
        const QByteArray data = pr->readAllStandardOutput();
        const QString err = QString::fromUtf8(pr->readAllStandardError()).trimmed();
        pr->deleteLater();
        const bool ok = (st == QProcess::NormalExit && code == 0);
        done(ok,data,ok ? QString() : (err.isEmpty() ? "curl "+QString::number(code) : err));
    });
    pr->start(curl,QStringList()<<"-K"<<"-");
    pr->write(cfg.toUtf8());
    pr->closeWriteChannel();
}
void HvClubLogDxcc::Download(QWidget *report_to)
{
    if (busy_dl) return;
    const QString mail = le_mail ? le_mail->text().trimmed() : QString();
    const QString pass = le_pass ? le_pass->text() : QString();
    const QString call = l_call ? l_call->text().trimmed().toUpper() : QString();
    if (mail.isEmpty() || pass.isEmpty() || call.isEmpty() || call=="CALL")
    {
        s_status = tr("Club Log: email, password and call are needed (Club Log upload settings)");
        emit StatusChanged(s_status);
        return;
    }
    busy_dl = true;
    s_status = tr("Club Log: downloading the log of %1 ...").arg(call);
    emit StatusChanged(s_status);
    QByteArray form = "email="+QUrl::toPercentEncoding(mail)+"&password="+QUrl::toPercentEncoding(pass)+
                      "&call="+QUrl::toPercentEncoding(call);
    QPointer<QWidget> rep = report_to;
    HttpsPost("https://clublog.org/getadif.php",form,"application/x-www-form-urlencoded",
              [this,rep](bool ok,const QByteArray &reply,const QString &err)
    {
        busy_dl = false;
        // Club Log answers bad credentials with HTTP 200 and a short text
        if (!ok || reply.size() < 32 || !reply.toUpper().contains("<EOR>"))
        {
            QString why = QString::fromUtf8(reply.left(200)).trimmed();
            if (why.isEmpty()) why = err.isEmpty() ? tr("empty answer") : err;
            s_status = tr("Club Log download failed: %1").arg(why);
            emit StatusChanged(s_status);
            return;
        }
        QDir().mkpath(QFileInfo(s_adif_path).absolutePath());
        QFile f(s_adif_path);
        if (f.open(QIODevice::WriteOnly))
        {
            f.write(reply);
            f.close();
        }
        qso_count = ParseAdif(reply);
        last_dl = QDateTime::currentDateTimeUtc();
        SaveSettings();
        s_status = StatusText();
        emit StatusChanged(s_status);
        Q_UNUSED(rep);
    });
}
void HvClubLogDxcc::ShowSettings()
{
    QDialog dlg(w_window);
    dlg.setWindowTitle("MSHV-IC8TEM - "+tr("Club Log DXCC Status And Alerts"));

    QGroupBox *gb_cl = new QGroupBox(tr("Club Log DXCC status"));
    QCheckBox *cb_dl = new QCheckBox(tr("Download my Club Log log every day (DXCC status for the alerts)"));
    cb_dl->setChecked(f_dl);
    QLabel *l_how = new QLabel(tr("It uses the email, the password (better an Application Password of Club Log) and the call of the Club Log upload."));
    l_how->setWordWrap(true);
    QLabel *l_st = new QLabel(s_status);
    l_st->setWordWrap(true);
    QPushButton *pb_dl = new QPushButton(tr("Download Now"));
    QHBoxLayout *h_st = new QHBoxLayout();
    h_st->addWidget(l_st,1);
    h_st->addWidget(pb_dl);
    QVBoxLayout *v_cl = new QVBoxLayout(gb_cl);
    v_cl->addWidget(cb_dl);
    v_cl->addWidget(l_how);
    v_cl->addLayout(h_st);

    QGroupBox *gb_al = new QGroupBox(tr("Alerts for needed DXCC (Club Log and MSHV log)"));
    QCheckBox *cb_atno = new QCheckBox(tr("ATNO (new DXCC)"));
    cb_atno->setChecked(f_atno);
    QCheckBox *cb_band = new QCheckBox(tr("New band"));
    cb_band->setChecked(f_band);
    QCheckBox *cb_mode = new QCheckBox(tr("New mode (CW, Phone, Data)"));
    cb_mode->setChecked(f_mode);
    cb_mode->setToolTip(tr("A DXCC never worked in this group of modes (CW, Phone or Data) on any band"));
    QHBoxLayout *h_lv = new QHBoxLayout();
    h_lv->addWidget(cb_atno);
    h_lv->addWidget(cb_band);
    h_lv->addWidget(cb_mode);
    h_lv->addStretch();
    QSpinBox *sb_cool = new QSpinBox();
    sb_cool->setRange(5,120);
    sb_cool->setSuffix(" min");
    sb_cool->setValue(cooldown_min);
    QCheckBox *cb_desk = new QCheckBox(tr("Desktop notification"));
    cb_desk->setChecked(f_desk);
    QPushButton *pb_desk = new QPushButton(tr("Send test"));
    QHBoxLayout *h_desk = new QHBoxLayout();
    h_desk->addWidget(cb_desk,1);
    h_desk->addWidget(pb_desk);
    QCheckBox *cb_tg = new QCheckBox("Telegram");
    cb_tg->setChecked(f_tg);
    QPushButton *pb_tg = new QPushButton(tr("Send test"));
    QHBoxLayout *h_tg = new QHBoxLayout();
    h_tg->addWidget(cb_tg,1);
    h_tg->addWidget(pb_tg);
    QLineEdit *le_tok = new QLineEdit(tg_token);
    le_tok->setEchoMode(QLineEdit::Password);
    le_tok->setToolTip(tr("The token is kept in the settings folder of MSHV-IC8TEM"));
    QLineEdit *le_chat = new QLineEdit(tg_chat);
    QFormLayout *f_al = new QFormLayout(gb_al);
    f_al->addRow(h_lv);
    f_al->addRow(tr("Repeat for the same call, band and mode after:"),sb_cool);
    f_al->addRow(h_desk);
    f_al->addRow(h_tg);
    f_al->addRow(tr("Bot token:"),le_tok);
    f_al->addRow(tr("Chat ID:"),le_chat);

    QDialogButtonBox *bb = new QDialogButtonBox(QDialogButtonBox::Ok | QDialogButtonBox::Cancel);
    QVBoxLayout *v = new QVBoxLayout(&dlg);
    v->addWidget(gb_cl);
    v->addWidget(gb_al);
    v->addWidget(bb);
    connect(bb, SIGNAL(accepted()), &dlg, SLOT(accept()));
    connect(bb, SIGNAL(rejected()), &dlg, SLOT(reject()));

    std::function<void()> apply = [&]()
    {
        f_dl = cb_dl->isChecked();
        f_atno = cb_atno->isChecked();
        f_band = cb_band->isChecked();
        f_mode = cb_mode->isChecked();
        cooldown_min = sb_cool->value();
        f_desk = cb_desk->isChecked();
        f_tg = cb_tg->isChecked();
        tg_token = le_tok->text().trimmed();
        tg_chat = le_chat->text().trimmed();
        SaveSettings();
    };
    QMetaObject::Connection c_st = connect(this, SIGNAL(StatusChanged(QString)), l_st, SLOT(setText(QString)));
    connect(pb_dl, &QPushButton::clicked, &dlg, [&]()
    {
        apply();
        Download(&dlg);
    });
    connect(pb_desk, &QPushButton::clicked, &dlg, [&]()
    {
        SendDesktop("ATNO: TEST",tr("Test alert from MSHV-IC8TEM"));
    });
    connect(pb_tg, &QPushButton::clicked, &dlg, [&]()
    {
        apply();
        SendTelegram("ATNO: TEST",tr("Test alert from MSHV-IC8TEM"),&dlg);
    });
    if (dlg.exec() == QDialog::Accepted)
    {
        apply();
        if (f_dl) HourlyCheck();
    }
    disconnect(c_st);
}
