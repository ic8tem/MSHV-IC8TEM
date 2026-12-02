/* MSHV-IC8TEM  common base (approved by IC8TEM on 2026-12-02, groups A and B)
 *
 * Ideas from the macOS port of MSHV and from JTDX-VU by Manoj Kumar R, VU2CPL
 * (https://github.com/vu2cpl/mshv-macos-port, https://github.com/vu2cpl/jtdx-vu);
 * this code is written for MSHV-IC8TEM.
 *
 *  V1  a settings file is rewritten keeping the "key=value" lines this version
 *      does not write (keys of an older or newer version, or of another build)
 *  V6  in the option windows (dialogs, Network Configuration, Macros) a number box
 *      or a drop-down list changes with the mouse wheel only after a click on it:
 *      scrolling a page never changes a value
 *  V9  QO-100 narrow band transponder: uplink and downlink of a frequency
 *
 * May be used under the terms of the GNU General Public License (GPL)
 */
#ifndef MSHV_IC8TEM_BASE_H
#define MSHV_IC8TEM_BASE_H

#include <QAbstractSpinBox>
#include <QComboBox>
#include <QEvent>
#include <QFile>
#include <QPointer>
#include <QSet>
#include <QString>
#include <QStringList>
#include <QTextStream>
#include <QWidget>

// V1: content = the new text of the settings file; returns it with the lines of the
// file on disk whose key the new text does not contain (first copy only)
static inline QString MshvKeepUnknownSettingLines(const QString &path,const QString &content)
{
    QFile f(path);
    if (!f.open(QIODevice::ReadOnly | QIODevice::Text)) return content;
    QStringList old;
    QTextStream in(&f);
    while (!in.atEnd()) old << in.readLine();
    f.close();

    QSet<QString> keys;
    const QStringList nl = content.split('\n');
    for (int i = 0; i < nl.count(); ++i)
    {
        const int p = nl.at(i).indexOf('=');
        if (p > 0) keys.insert(nl.at(i).left(p).trimmed());
    }
    QString extra;
    for (int i = 0; i < old.count(); ++i)
    {
        const QString &l = old.at(i);
        const int p = l.indexOf('=');
        if (p <= 0) continue;                       // only key=value lines (headers and lists are not kept)
        const QString k = l.left(p).trimmed();
        if (k.isEmpty() || keys.contains(k)) continue;
        keys.insert(k);
        extra += l + "\n";
    }
    if (extra.isEmpty()) return content;
    QString r = content;
    if (!r.isEmpty() && !r.endsWith('\n')) r += "\n";
    return r + extra;
}

// V6: installed on the application; the main window is left as it is
class MshvWheelGuard : public QObject
{
public:
    explicit MshvWheelGuard(QWidget *main_window) : QObject(main_window), s_main(main_window) {}
protected:
    bool eventFilter(QObject *o,QEvent *e)
    {
        const QEvent::Type t = e->type();
        if (t != QEvent::Wheel && t != QEvent::Show) return false;
        QWidget *w = qobject_cast<QWidget *>(o);
        if (!w || (!qobject_cast<QAbstractSpinBox *>(w) && !qobject_cast<QComboBox *>(w))) return false;
        if (s_main && w->window() == s_main) return false;
        // only the option windows: dialogs (Settings, Rig Control, colours, filters...), Network Configuration and
        // Macros; the working windows (Astronomical Data, Log, Q65 Pileup, Power and SWR) keep the wheel as it was
        QWidget *win = w->window();
        if (!win || !(win->inherits("QDialog") || win->inherits("RadioAndNetW") || win->inherits("HvMakros"))) return false;
        if (t == QEvent::Show)
        {
            // without Qt::WheelFocus a passing wheel does not give the focus to the box
            if (w->focusPolicy() == Qt::WheelFocus) w->setFocusPolicy(Qt::StrongFocus);
            return false;
        }
        if (w->hasFocus()) return false;
        e->ignore();                                // the page under the box scrolls, the value stays
        return true;
    }
private:
    QPointer<QWidget> s_main;
};

// V9: QO-100 narrow band transponder (uplink 2400.000-2400.500 MHz, downlink 10489.500-10490.000 MHz)
#define MSHV_QO100_SHIFT_MHZ 8089.5
static inline bool MshvQo100Freqs(double f_mhz,double &up_mhz,double &down_mhz)
{
    if (f_mhz >= 10489.5 && f_mhz <= 10490.0)
    {
        down_mhz = f_mhz;
        up_mhz = f_mhz - MSHV_QO100_SHIFT_MHZ;
        return true;
    }
    if (f_mhz >= 2400.0 && f_mhz <= 2400.5)
    {
        up_mhz = f_mhz;
        down_mhz = f_mhz + MSHV_QO100_SHIFT_MHZ;
        return true;
    }
    return false;
}

#endif
