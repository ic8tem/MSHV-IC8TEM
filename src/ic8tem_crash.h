/* MSHV-IC8TEM crash report (2.76.7-ic8tem.41), header only, included by main.cpp only.
 *
 * When MSHV closes because of a crash, a report is written in <data folder>/CrashReports:
 *  - Windows: crash_<time>.dmp (minidump, for the debugger) and crash_<time>.txt
 *  - Linux, macOS, FreeBSD: crash_<time>.txt with the signal and the call stack (when the system has it)
 * Both carry the version and the last operations of the program (Ic8temTools::Trail).
 * At the next start MSHV says where the report is (Ic8temTools::NoticePreviousCrash).
 */
#ifndef IC8TEM_CRASH_H
#define IC8TEM_CRASH_H

#include "ic8tem_station_tools.h"
#include <QCoreApplication>
#include <QSysInfo>
#include <cstdio>
#include <cstring>
#include <csignal>

#if defined _WIN32_
#ifndef WIN32_LEAN_AND_MEAN
#define WIN32_LEAN_AND_MEAN
#endif
#include <windows.h>
#include <dbghelp.h>
#else
#include <fcntl.h>
#include <unistd.h>
#if defined(__GLIBC__) || defined(__APPLE__)
#include <execinfo.h>
#define IC8TEM_HAVE_BACKTRACE 1
#endif
#endif

namespace Ic8temCrash
{
static char g_version[96];
static char g_header[400];

static void AppendTrail(char *out, size_t cap)
{
    Ic8temTools::TrailBuf &t = Ic8temTools::Trail();
    const unsigned next = t.next.load();
    const unsigned first = next > 48 ? next - 48 : 0;
    strncat(out, "\nLast operations (UTC):\n", cap - strlen(out) - 1);
    for (unsigned i = first; i < next; ++i)
    {
        const char *l = t.line[i % 48];
        if (!l[0]) continue;
        strncat(out, "  ", cap - strlen(out) - 1);
        strncat(out, l, cap - strlen(out) - 1);
        strncat(out, "\n", cap - strlen(out) - 1);
    }
}

#if defined _WIN32_
static wchar_t g_dir[1024];
static LONG WINAPI Unhandled(EXCEPTION_POINTERS *ep)
{
    static volatile LONG once = 0;
    if (InterlockedExchange(&once, 1) != 0) return EXCEPTION_CONTINUE_SEARCH;
    SYSTEMTIME st;
    GetSystemTime(&st);
    wchar_t stamp[64];
    _snwprintf(stamp, 63, L"%04d%02d%02d_%02d%02d%02d", st.wYear, st.wMonth, st.wDay, st.wHour, st.wMinute, st.wSecond);
    stamp[63] = 0;
    wchar_t dmp[1200], txt[1200];
    _snwprintf(dmp, 1199, L"%ls\\crash_%ls.dmp", g_dir, stamp);
    _snwprintf(txt, 1199, L"%ls\\crash_%ls.txt", g_dir, stamp);
    dmp[1199] = 0;
    txt[1199] = 0;
    CreateDirectoryW(g_dir, NULL);
    HMODULE dbg = LoadLibraryW(L"dbghelp.dll");
    if (dbg)
    {
        typedef BOOL (WINAPI *MiniDumpWriteDumpFn)(HANDLE, DWORD, HANDLE, MINIDUMP_TYPE, PMINIDUMP_EXCEPTION_INFORMATION,
                                                   PMINIDUMP_USER_STREAM_INFORMATION, PMINIDUMP_CALLBACK_INFORMATION);
        MiniDumpWriteDumpFn fn = (MiniDumpWriteDumpFn)(void *)GetProcAddress(dbg, "MiniDumpWriteDump");
        HANDLE h = CreateFileW(dmp, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL);
        if (fn && h != INVALID_HANDLE_VALUE)
        {
            MINIDUMP_EXCEPTION_INFORMATION mei;
            mei.ThreadId = GetCurrentThreadId();
            mei.ExceptionPointers = ep;
            mei.ClientPointers = FALSE;
            fn(GetCurrentProcess(), GetCurrentProcessId(), h,
               (MINIDUMP_TYPE)(MiniDumpWithIndirectlyReferencedMemory | MiniDumpScanMemory), &mei, NULL, NULL);
        }
        if (h != INVALID_HANDLE_VALUE) CloseHandle(h);
    }
    static char out[16384];
    out[0] = 0;
    strncat(out, g_header, sizeof(out) - 1);
    char line[600];
    const DWORD code = ep && ep->ExceptionRecord ? ep->ExceptionRecord->ExceptionCode : 0;
    void *addr = ep && ep->ExceptionRecord ? ep->ExceptionRecord->ExceptionAddress : 0;
    HMODULE mod = 0;
    char modname[MAX_PATH] = "?";
    if (GetModuleHandleExA(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
                           (LPCSTR)addr, &mod) && mod)
        GetModuleFileNameA(mod, modname, MAX_PATH);
    const unsigned long long off = mod ? (unsigned long long)((const char *)addr - (const char *)mod) : 0ULL;
    _snprintf(line, sizeof(line) - 1, "Exception 0x%08lX at %p (%s + 0x%llX), thread %lu\nMinidump: crash_%ls.dmp\n",
              (unsigned long)code, addr, modname, off, (unsigned long)GetCurrentThreadId(), stamp);
    line[sizeof(line) - 1] = 0;
    strncat(out, line, sizeof(out) - strlen(out) - 1);
    AppendTrail(out, sizeof(out));
    HANDLE ht = CreateFileW(txt, GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL);
    if (ht != INVALID_HANDLE_VALUE)
    {
        DWORD w = 0;
        WriteFile(ht, out, (DWORD)strlen(out), &w, NULL);
        CloseHandle(ht);
    }
    return EXCEPTION_CONTINUE_SEARCH;
}
#else
static char g_txt[1200];
static void OnSignal(int sig)
{
    static volatile sig_atomic_t once = 0;
    if (!once)
    {
        once = 1;
        const int fd = open(g_txt, O_WRONLY | O_CREAT | O_TRUNC, 0644);
        if (fd >= 0)
        {
            static char out[16384];
            out[0] = 0;
            strncat(out, g_header, sizeof(out) - 1);
            const char *name = sig == SIGSEGV ? "SIGSEGV" : sig == SIGABRT ? "SIGABRT" : sig == SIGFPE ? "SIGFPE" :
                               sig == SIGILL ? "SIGILL" :
#ifdef SIGBUS
                               sig == SIGBUS ? "SIGBUS" :
#endif
                               "signal";
            strncat(out, "Signal: ", sizeof(out) - strlen(out) - 1);
            strncat(out, name, sizeof(out) - strlen(out) - 1);
            strncat(out, "\n", sizeof(out) - strlen(out) - 1);
            AppendTrail(out, sizeof(out));
            strncat(out, "\nCall stack:\n", sizeof(out) - strlen(out) - 1);
            ssize_t r = write(fd, out, strlen(out));
            (void)r;
#ifdef IC8TEM_HAVE_BACKTRACE
            void *frames[64];
            const int n = backtrace(frames, 64);
            backtrace_symbols_fd(frames, n, fd);
#endif
            close(fd);
        }
    }
    signal(sig, SIG_DFL);
    raise(sig);
}
#endif

static QtMessageHandler g_prev_handler = 0;
static void QtMessages(QtMsgType type, const QMessageLogContext &ctx, const QString &msg)
{
    if (type == QtWarningMsg || type == QtCriticalMsg || type == QtFatalMsg)
        Ic8temTools::Note(QString(type == QtWarningMsg ? "Qt warning: " : "Qt error: ") + msg.left(100));
    if (g_prev_handler) g_prev_handler(type, ctx, msg);
}

// Call once, after QApplication exists.
inline void Install(const QString &app_path, const QString &version)
{
    g_prev_handler = qInstallMessageHandler(QtMessages);
    const QString dir = Ic8temTools::CrashDir(app_path);
    QDir().mkpath(dir);
    snprintf(g_version, sizeof(g_version), "%s", version.toUtf8().constData());
    const QString start = QDateTime::currentDateTimeUtc().toString("yyyy-MM-dd HH:mm:ss");
    const QString os = QSysInfo::prettyProductName() + " " + QSysInfo::currentCpuArchitecture();
    snprintf(g_header, sizeof(g_header), "MSHV-IC8TEM crash report\nVersion: %s\nSystem: %s\nStarted (UTC): %s\n",
             g_version, os.toUtf8().constData(), start.toUtf8().constData());
#if defined _WIN32_
    const QString wdir = QDir::toNativeSeparators(dir);
    const int len = qMin(wdir.length(), 1000);
    wdir.left(len).toWCharArray(g_dir);
    g_dir[len] = 0;
    SetUnhandledExceptionFilter(Unhandled);
#else
    const QString txt = dir + "/crash_" + QDateTime::currentDateTimeUtc().toString("yyyyMMdd_HHmmss") +
                        QString("_pid%1.txt").arg(QCoreApplication::applicationPid());
    snprintf(g_txt, sizeof(g_txt), "%s", QFile::encodeName(txt).constData());
    struct sigaction sa;
    memset(&sa, 0, sizeof(sa));
    sa.sa_handler = OnSignal;
    sigemptyset(&sa.sa_mask);
    sigaction(SIGSEGV, &sa, NULL);
    sigaction(SIGABRT, &sa, NULL);
    sigaction(SIGFPE, &sa, NULL);
    sigaction(SIGILL, &sa, NULL);
#ifdef SIGBUS
    sigaction(SIGBUS, &sa, NULL);
#endif
#endif
    Ic8temTools::Note("start " + version);
}

} // namespace Ic8temCrash

#endif
