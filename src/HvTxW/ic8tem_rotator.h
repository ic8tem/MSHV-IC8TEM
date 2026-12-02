/* MSHV-IC8TEM: antenna rotator through PstRotator (2.76.7-ic8tem.41), header only, no Q_OBJECT.
 *
 * Sends the azimuth of the DX (or of the meteor scatter hot spot) to PstRotator by UDP:
 *  - "N1MM+" protocol (PstRotator: Communication > N1MM+ Rotor, UDP port 12040 by default):
 *      <N1MMRotor><rotor>name</rotor><goazi>85.0</goazi><offset>0.0</offset><bidirectional>0</bidirectional><freqband>144</freqband></N1MMRotor>
 *  - "UDP Control" protocol of PstRotator (UDP port 12000 by default):
 *      <PST><AZIMUTH>85</AZIMUTH></PST>
 * Settings in settings/ms_rotator.ini. Used by hvtxw.cpp only.
 */
#ifndef IC8TEM_ROTATOR_H
#define IC8TEM_ROTATOR_H

#include <QCheckBox>
#include <QComboBox>
#include <QCoreApplication>
#include <QDialog>
#include <QDialogButtonBox>
#include <QFormLayout>
#include <QHostAddress>
#include <QHostInfo>
#include <QLabel>
#include <QLineEdit>
#include <QPushButton>
#include <QSettings>
#include <QSpinBox>
#include <QUdpSocket>
#include <QVBoxLayout>
#include <cmath>

class Ic8temRotator
{
public:
    struct Cfg
    {
        bool enabled = false;
        int protocol = 0;          // 0 N1MM+ (PstRotator port 12040), 1 PstRotator UDP Control (port 12000)
        QString host = "127.0.0.1";
        int port = 12040;
        QString rotor = "";
        int target = 0;            // 0 azimuth of the DX, 1 meteor scatter hot spot
        int offset = 0;            // degrees added to the azimuth
        bool auto_tx = false;      // turn when transmitting to a new DX
    };
    Cfg cfg;
    QString last_auto_call;

    explicit Ic8temRotator(const QString &app_path) : path_(app_path + "/settings/ms_rotator.ini"), sock_(0) { Load(); }
    ~Ic8temRotator() { delete sock_; }

    static QString T(const char *s) { return QCoreApplication::translate("HvTxW", s); }

    void Load()
    {
        QSettings st(path_, QSettings::IniFormat);
        cfg.enabled = st.value("enabled", false).toBool();
        cfg.protocol = qBound(0, st.value("protocol", 0).toInt(), 1);
        cfg.host = st.value("host", "127.0.0.1").toString().trimmed();
        if (cfg.host.isEmpty()) cfg.host = "127.0.0.1";
        cfg.port = qBound(1, st.value("port", cfg.protocol == 0 ? 12040 : 12000).toInt(), 65535);
        cfg.rotor = st.value("rotor", "").toString();
        cfg.target = qBound(0, st.value("target", 0).toInt(), 1);
        cfg.offset = qBound(-180, st.value("offset", 0).toInt(), 180);
        cfg.auto_tx = st.value("auto_tx", false).toBool();
    }
    void Save()
    {
        QSettings st(path_, QSettings::IniFormat);
        st.setValue("enabled", cfg.enabled);
        st.setValue("protocol", cfg.protocol);
        st.setValue("host", cfg.host);
        st.setValue("port", cfg.port);
        st.setValue("rotor", cfg.rotor);
        st.setValue("target", cfg.target);
        st.setValue("offset", cfg.offset);
        st.setValue("auto_tx", cfg.auto_tx);
        st.sync();
    }
    static int Normalize(int az)
    {
        az %= 360;
        if (az < 0) az += 360;
        return az;
    }
    static QString Band(long long hz)
    {
        static const long long edges[] = {1800000, 3500000, 5300000, 7000000, 10100000, 14000000, 18068000, 21000000,
                                          24890000, 28000000, 50000000, 70000000, 144000000, 222000000, 420000000,
                                          902000000, 1240000000LL, 2300000000LL, 3300000000LL, 5650000000LL, 10000000000LL};
        long long b = 0;
        for (unsigned i = 0; i < sizeof(edges) / sizeof(edges[0]); ++i) if (hz >= edges[i] - 200000) b = edges[i];
        if (b == 0) return "0";
        if (b < 10000000) return QString::number(b / 1000000.0, 'f', 1);
        return QString::number(b / 1000000);
    }
    // Sends the azimuth; false with err when the packet could not be sent.
    bool Send(int az, long long dial_hz, QString &err)
    {
        az = Normalize(az + cfg.offset);
        QHostAddress addr(cfg.host);
        if (addr.isNull())
        {
            const QHostInfo hi = QHostInfo::fromName(cfg.host);
            if (hi.addresses().isEmpty())
            {
                err = T("Unknown host") + ": " + cfg.host;
                return false;
            }
            addr = hi.addresses().first();
        }
        QByteArray msg;
        if (cfg.protocol == 0)
        {
            msg = "<?xml version=\"1.0\" encoding=\"utf-8\"?>\r\n<N1MMRotor>\r\n<rotor>" + cfg.rotor.toHtmlEscaped().toUtf8() +
                  "</rotor>\r\n<goazi>" + QByteArray::number(az) + ".0</goazi>\r\n<offset>0.0</offset>\r\n"
                  "<bidirectional>0</bidirectional>\r\n<freqband>" + Band(dial_hz).toUtf8() + "</freqband>\r\n</N1MMRotor>\r\n";
        }
        else msg = "<PST><AZIMUTH>" + QByteArray::number(az) + "</AZIMUTH></PST>";
        if (!sock_) sock_ = new QUdpSocket();
        if (sock_->writeDatagram(msg, addr, (quint16)cfg.port) != msg.size())
        {
            err = sock_->errorString();
            return false;
        }
        last_az_ = az;
        return true;
    }
    int LastAz() const { return last_az_; }

    // Settings window; true when saved.
    bool Dialog(QWidget *parent)
    {
        QDialog d(parent);
        d.setWindowTitle(T("Antenna Rotator (PstRotator)"));
        QVBoxLayout *v = new QVBoxLayout(&d);
        QLabel *info = new QLabel(T("MSHV sends the azimuth to PstRotator by UDP. In PstRotator enable the same protocol: "
                                    "N1MM+ (Communication > N1MM+ Rotor, port 12040) or UDP Control (port 12000)."));
        info->setWordWrap(true);
        v->addWidget(info);
        QFormLayout *f = new QFormLayout();
        QCheckBox *en = new QCheckBox(T("Use the rotator"));
        en->setChecked(cfg.enabled);
        QComboBox *proto = new QComboBox();
        proto->addItem("N1MM+ (PstRotator 12040)");
        proto->addItem("PstRotator UDP Control (12000)");
        proto->setCurrentIndex(cfg.protocol);
        QLineEdit *host = new QLineEdit(cfg.host);
        QSpinBox *port = new QSpinBox();
        port->setRange(1, 65535);
        port->setValue(cfg.port);
        QLineEdit *rotor = new QLineEdit(cfg.rotor);
        rotor->setPlaceholderText(T("Optional (N1MM+ protocol)"));
        QComboBox *target = new QComboBox();
        target->addItem(T("Azimuth of the DX"));
        target->addItem(T("Meteor scatter hot spot"));
        target->setCurrentIndex(cfg.target);
        QSpinBox *off = new QSpinBox();
        off->setRange(-180, 180);
        off->setSuffix(QString(QChar(0xB0)));
        off->setValue(cfg.offset);
        QCheckBox *autotx = new QCheckBox(T("Turn when transmitting to a new DX"));
        autotx->setChecked(cfg.auto_tx);
        f->addRow(en);
        f->addRow(T("Protocol") + ":", proto);
        f->addRow(T("PstRotator address") + ":", host);
        f->addRow(T("UDP port") + ":", port);
        f->addRow(T("Rotor name") + ":", rotor);
        f->addRow(T("Turn towards") + ":", target);
        f->addRow(T("Extra offset") + ":", off);
        f->addRow(autotx);
        v->addLayout(f);
        QObject::connect(proto, static_cast<void (QComboBox::*)(int)>(&QComboBox::currentIndexChanged), [port](int i) {
            if (i == 0 && port->value() == 12000) port->setValue(12040);
            if (i == 1 && port->value() == 12040) port->setValue(12000);
        });
        QDialogButtonBox *bb = new QDialogButtonBox(QDialogButtonBox::Ok | QDialogButtonBox::Cancel);
        v->addWidget(bb);
        QObject::connect(bb, &QDialogButtonBox::accepted, &d, &QDialog::accept);
        QObject::connect(bb, &QDialogButtonBox::rejected, &d, &QDialog::reject);
        if (d.exec() != QDialog::Accepted) return false;
        cfg.enabled = en->isChecked();
        cfg.protocol = proto->currentIndex();
        cfg.host = host->text().trimmed().isEmpty() ? QString("127.0.0.1") : host->text().trimmed();
        cfg.port = port->value();
        cfg.rotor = rotor->text().trimmed();
        cfg.target = target->currentIndex();
        cfg.offset = off->value();
        cfg.auto_tx = autotx->isChecked();
        Save();
        return true;
    }
private:
    QString path_;
    QUdpSocket *sock_;
    int last_az_ = -1;
};

#endif
