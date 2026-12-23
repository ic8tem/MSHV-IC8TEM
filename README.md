# MSHV-IC8TEM

Modified version of **MSHV 2.76.7** by Hrisimir Hristov, LZ2HV, with additions by **Costantino, IC8TEM**.

> This is **not** the official MSHV. Please report problems with this version to IC8TEM, not to LZ2HV.
> Official MSHV: <https://sourceforge.net/projects/mshv/>

## What is added

| Area | Addition |
|---|---|
| Astronomical Data | **Doppler tracking** panel like WSJT-X: Full Doppler to DX Grid, Own Echo, **Constant Frequency on Moon (CFOM)**, On DX Echo, Call DX, None. Sked frequency, Set kHz, live Rx/Tx frequencies, **Tx Shift up to ±999.999 MHz**. Frequencies are sent to the rig via CAT (TX frequency set before PTT, RX frequency after PTT off). |
| LoTW | Options → Network Configuration → **Page 3**: **Download from ARRL and Load** button, or the link <https://lotw.arrl.org/lotw-user-activity.csv> and *Load*; choose the minimum last-upload date. A **black dot** at the right edge of the message column marks decodes from LoTW users. |
| Decode List Filters | New **Show LoTW Users Only** option (messages addressed to you are always shown). |
| Log | **Fictitious log reset YYYYMMDDHHmmSS (UTC)**: QSOs before that time are ignored for worked-before calls/locators (new squares) and dupe check. The log is not modified. |
| Multi Answer | Optional **Unlock TX Slots** checkbox, **ON by default** since ic8tem.13 (untick it for the original LZ2HV limits). |
| **Icom LAN** | Native network connection to Icom radios with a LAN port — **IC-7300MK2**, IC-705, IC-9700, IC-7610, IC-905 — with **CAT and audio (RX and TX) over the network**, no USB cable, no RS-BA1, no wfview. Rig Control → `Icom LAN` (one entry, model detected from the CI-V address; address, ports 50001/50002/50003 editable, user, password); Sound → `Icom LAN Input` / `Icom LAN Output`. 48 kHz audio, resampled to 44.1 kHz for FSK441, JTMS, JT6M, ISCAT. See [docs/ICOM_LAN.md](docs/ICOM_LAN.md). |
| Power & SWR | Options → **View Power and SWR**: RF power (slider, presets, per-band and per-mode memory), Po / SWR / ALC meters while transmitting, tune at reduced power, SWR protection that stops and blocks TX. Through the MSHV CAT (Icom CI-V on USB, Icom LAN, Icom IC-7300 / IC-7610 / IC-9700 (Hamlib); Yaesu NEWCAT incl. FT-450/450D and FTDX-9000; Kenwood TS-2000, TS-480, TS-590, TS-890S, TS-990S, TS-870S, TS-850, TS-690S, TS-450S; Elecraft K3/KX3, K4; PowerSDR, Thetis; TCI, FlexRadio) or its own connection, also without the MSHV CAT: Hamlib rigctld (any radio) or Icom CI-V on its own serial port. IC-9700: full scale of the band (100/75/10 W) set by itself. Translated in the MSHV languages. |
| Calls that heard me | Options → Text Highlight → **PSKReporter**: in both decode lists the calls of the stations that received you on the band in use in the last 30 minutes, according to PSKReporter, are **underlined in fluorescent yellow** (color can be changed; also on top of the other highlight colors). Every MSHV band, 135 kHz to 248 GHz: a report without a usable frequency (missing, or above 4.29 GHz from programs that send it in 4 bytes) counts for the band you were transmitting on; a report on a transverter IF (28, 144, 432, 1296, 2320 MHz) counts also for the band you were transmitting on. Asked about one minute after the start, then every 5 minutes (PSKReporter's limit) only while you transmit. Idea from WsjtxUtils.Searchlight by KC3PIB. |
| Q65 Pileup | Mode → Q65 → **Q65 Pileup**, or **right-click on a Q65 mode button** (WSJT-X 2.7 / 3.2 / 3.3, for EME pileups with many weak callers): window **Q65 Pileup - Callers** with the last 50 callers (24 hours) — frequency, call, locator, **Moon elevation** at the caller's locator, age; **click = answer with Tx3** (call, my call, R, locator), Ctrl+click = remove. The list feeds the a priori decoding; callers with the Moon more than 5° below the horizon and stations just logged leave it. **`#`** (WSJT-X 3.2): a decode marked `Q0#` comes from a station that copied your previous transmission; in the Pileup activity MSHV sends the same mark to the station in TO RADIO when it decoded it in the period just ended. Flagged messages are decoded with the callers list too. |
| Locator lookup | When the call in TO RADIO is neither in the clicked message nor in the MSHV database: the locator sent by the station in the **decodes of the last 20 periods**, then **CALL3.TXT** (WSJT-X Improved, terrestrial), **CALL3.TXT EME** (W7GJ) and **grid_data.bin** (JTDX), downloaded and refreshed every 14 days by MSHV, then **online** (G7VRD, beta). The label next to LOCATOR shows the source (`DB:`, `RX:`, `C3:`, `EME:`, `JTDX:`, `WEB:`); its tooltip shows every source. Options → Network Configuration → **Page 4**. |
| TX restart | Decode Lists Options → **TO RADIO Call Decoded Again Sets Auto Is On** (off by default): when TX has stopped and the call in TO RADIO is decoded again as the sender, AUTO goes on again in the right period (selected message for him and not the end of the QSO; at most 3 times per call; not with the SWR block). |
| Automatic updates | Every 6 hours (and Help → **Check for Updates**) MSHV asks GitHub for a newer release; **Update now** downloads the right package, checks its SHA256, closes, installs and restarts. Settings and logs are kept. Every installation updates its own folder (several installations side by side, e.g. one per radio). Windows installer/zip, macOS, AppImage, tar.gz; .deb/.rpm/.txz through the system password (pkexec). Can be turned off. |
| MSK144 noise | Decode menu (MSK144): **Noise Blanker** — impulses (QRN, sparks, switching supplies) blanked on the audio after the radio, pings never touched; two methods: NR0V NB2 style (recommended) or DL2FW linear prediction — and **Carrier Notch (ZAP)**: steady carriers/birdies removed with 10 Hz notches, never on a continuous MSK signal. Off by default. |
| MSK144 ping duration | Decode List menu → **Show/Hide Width (Ping Duration) Column MSK144**: duration of each ping in ms (20 ms steps), as in MSK144ms. FSK441, JTMS and JT6M already have the Width column. |
| Mode switcher | Default mode buttons: FT8, FT4, Q65B, Q65C, Q65A, MSK144, JT65B. |
| Suspicious decodes | JT65 with Deep Search: an **orange circle with `?`** at the right of the message, in both decode lists, marks a decode that may be false (kept in the list): Deep Search quality below 5 (the usual `?` of the Flags column, hidden with two lists) or a small **neural network** computed inside MSHV (14 inputs: scores of the list, sync, SNR, DT, DF...). Final test on new simulated recordings: false decodes marked 96% (90% with the `?` alone), true decodes marked as with the `?` alone. Decode → **Mark Suspicious Decodes (Neural Network)**. Training scripts in [tools/nn](tools/nn). |
| Frequency box | **Mouse wheel** on the frequency box of the main window: a notch = ±1 kHz (the Hz stay), shown at once, one CAT command 150 ms after the last notch; nothing while transmitting; with Doppler tracking it moves the sked frequency. |
| Club Log DXCC alerts | Options → Network Configuration → Club Log box → **Club Log DXCC Status And Alerts**: your Club Log log downloaded once a day and, with the MSHV log, alerts for **ATNO**, **new band** and **new mode group** (CW, Phone, Data) on the **desktop** and/or on **Telegram** (ideas of VU2CPL, JTDX-VU). |
| QO-100 and DXCC | QO-100 QSOs logged as LoTW wants them (BAND 13cm with the uplink FREQ, FREQ_RX and BAND_RX of the downlink, PROP_MODE SAT, SAT_NAME QO-100); WAE-only areas of cty.dat (IT9, IG9, IH9...) count as their DXCC. |
| Automatic log | The same call, band and mode within 10 minutes is not logged again automatically (ADD TO LOG says *ALREADY IN LOG*). |
| TCI and network radios | Reconnection every 5 s when the link drops or the SDR program starts later; TCI audio no longer off after a drop; warning when no TCI audio arrives. |
| Common base | Exact version in the title, settings of other versions kept, update check retried after 1 hour without taking the keyboard, Simplified UDP status and Reconnect on every system, UDP errors on the status line, mouse wheel only after a click in the option windows (ideas of VU2CPL). |
| FT8/FT4 drift recovery | Decode → **FT8 And FT4 Drift Recovery (144 MHz And Up, MadModem Method)** (on by default, from 144 MHz): when the DX (or, with no DX call, any station within 35 Hz of the RX frequency) is not decoded, its sync tones are searched along drifting lines (up to ±2 Hz/s), the audio is corrected for the best lines and decoded again by the normal decoder (LDPC + CRC). A decode found this way has **d** in the AP column. Method of **IZ6NNH** (MadModem). |
| Clock check | Options → **Clock, Log Copies, WAV Files And Rotator**: the PC clock is compared with an NTP server at start and every hour; the result is next to the CPU meter (green within 0.2 s, orange within 0.5 s, red beyond, with a warning once); with no NTP answer the median DT of the last FT8/FT4 decodes is shown. Click it to check now. |
| Log safety | The full save of the log goes to a temporary file that replaces the log only when complete; a **daily copy** of the log (`log/daily/yyyy-MM-dd`, last 14 days) besides the manual backup. |
| RX WAV files | Options → Clock, Log Copies, WAV Files And Rotator → **Delete The RX WAV Files Older Than** never (default), 30, 14, 7 or 3 days. |
| Antenna rotator | Options → Clock, Log Copies, WAV Files And Rotator → **Antenna Rotator (PstRotator)**: **TURN** button next to the azimuth sends the azimuth of the DX (or of the meteor scatter hot spot, plus an offset) to **PstRotator** by UDP, protocol N1MM+ (port 12040) or PstRotator UDP Control (port 12000); optionally when transmitting to a new DX. |
| Crash report | If MSHV closes because of a crash, a report (Windows: also a minidump) with the version and the last operations is written in `CrashReports`; at the next start MSHV says where it is. |
| Settings file | File → **Export Settings To A File** / **Import Settings From A File** (`.mshvset`, for a new PC or another installation); the import is used at the next start, the previous settings are kept in `settings_backup_<time>`. |
| Decoder regression | Every build decodes the recordings of [MadModem-test-recordings](https://github.com/ic8tem/MadModem-test-recordings) (FT8/FT4 40 m, FT8 pile-up, MSK144); fewer decodes than `tools/regression/baseline.txt` stop the release. |
| Fix | `astro()` used a non-initialized local array for the DX Doppler (`xdop[2]`); now `static`. |

Documentation (Italian): **[Wiki](../../wiki)** — the pages are also in the [wiki/](wiki/) folder.

Every change in the source is marked with the comment `IC8TEM mod`. The full list is in [CHANGES_IC8TEM.md](CHANGES_IC8TEM.md).

## Downloads

Ready-made packages for Windows (x64, x86, ARM64), Linux (AppImage, tar.gz, .deb, .rpm, Arch .pkg.tar.zst; x86_64, i686, aarch64, armhf/armv7l), Raspberry Pi OS 32/64 bit, Slackware ARM64, FreeBSD and macOS are on the [Releases](../../releases) page.

## Building

* **GitHub Actions**: changing `MSHV_VERSION` in `.github/workflows/build-all.yml` on `main` builds every package and publishes the release `v<MSHV_VERSION>` automatically. *Actions* → *Build all distributions* → *Run workflow* only builds (no release).
* **Windows, local**: run `compila.bat` (installs MSYS2 + Qt5 in `C:\msys64` the first time, then builds into `bin\`).
* **Linux / BSD, local**: install Qt5 (widgets, network, websockets), ALSA, PulseAudio, FFTW3 development packages, then `sh packaging/linux/build_unix.sh MSHV_x86_64.pro`.
* Original instructions by LZ2HV: `README_HOW_TO_COMPILE.txt`.

## License

MSHV is free software released under the **GNU General Public License v3** (see [COPYING.txt](COPYING.txt)); this modified version is distributed under the same license.

* MSHV — Copyright © Hrisimir Hristov, LZ2HV.
* JT6M, JT9, JT65, JTMS, QRA64, ISCAT, MSK144, FT8, FT4, Q65 algorithms and code — Copyright © 2001-2025 Joseph Taylor, K1JT, and the WSJT Development Group (GPLv3).
* macOS support (PortAudio audio, Mac menus/keys, CPU meter, fixes) — code from the macOS port by Manoj Kumar R, VU2CPL (<https://github.com/vu2cpl/mshv-macos-port>, GPLv3); its FFT-pointer and Flex-tuner fixes are also used on every platform.
* FFTW — GPL; qextserialport — MIT; Qt — LGPLv3 (dynamically linked); PortAudio — MIT.
* Modifications — Copyright © 2026 Costantino, IC8TEM, released under GPLv3.

## Credits — code and knowledge reused

| What | From | License | How it is used here |
|---|---|---|---|
| MSHV, the whole program | Hrisimir Hristov, LZ2HV — <https://sourceforge.net/projects/mshv/> | GPLv3 | base of this version |
| Decoders/encoders (JT6M, JT65, JTMS, ISCAT, MSK144, FT8, FT4, Q65, QRA64) and `astro()` used by Doppler tracking | Joe Taylor K1JT and the WSJT Development Group — <https://wsjt.sourceforge.io> | GPLv3 | already in MSHV |
| Q65 Pileup: callers list with Moon elevation (`get_q3list.f90`), list of codewords with both values of the spare bit 78 (`q65_set_list2`), `#` marks and the bit sent to the station being worked (WSJT-X 3.2.0-rc1); a priori list decoding fixes in `q65_check_llh()` | Joe Taylor K1JT and the WSJT Development Group — WSJT-X 2.7.0 and 3.2.0-rc1 — <https://wsjt.sourceforge.io> | GPLv3 | ported to C++ on top of the Pileup activity ported by LZ2HV in MSHV 2.72; callers window, Moon elevation from MSHV's own Moon routine, menu and right click are new |
| Q65 decoder changes of WSJT-X 3.3.0-beta8: symbol spectra over the whole T/R period, drift over the 85-symbol transmission, 50 callers with the least recent dropped and a 511-codeword a priori list, `q65_stdcall` and the extra candidates for /R and /P calls, RR73 AP bits, `better` guard in `q65_ccf_85` | Joe Taylor K1JT and the WSJT Development Group — WSJT-X 3.3.0-beta8 — <https://github.com/WSJTX/wsjtx> | GPLv3 | ported to C++ in `decoderq65.*` (MSHV-IC8TEM .36) |
| TCI client | Expert Electronics, modified by LZ2HV | MIT | already in MSHV |
| FlexRadio native VITA-49 backend | Manoj Kumar R, VU2CPL | GPLv3 | already in MSHV 2.76.7 |
| macOS port: PortAudio audio, menus/keys, CPU meter, fonts, `mac_complex_shim.h`, `mshv_thread_helper.h`, `mshv_txtrace.h`, Boost `clang.hpp`; fixes for FFT pointers and Flex tuner | Manoj Kumar R, VU2CPL — <https://github.com/vu2cpl/mshv-macos-port> | GPLv3 (Boost files: Boost Software License 1.0) | code merged |
| Common base V1-V12 (settings that keep unknown keys, update checks, exact version in the title, network status and reconnection, TCI audio watchdog, mouse wheel only after a click in the option windows, Club Log DXCC status with alerts on the desktop and on Telegram, QO-100 logged for LoTW, WAE-only areas counted as their DXCC, no repeated automatic log): ideas, and his macOS network and TCI fixes now on every system | Manoj Kumar R, VU2CPL — macOS port of MSHV <https://github.com/vu2cpl/mshv-macos-port> and JTDX-VU <https://github.com/vu2cpl/jtdx-vu> | GPLv3 (macOS port of MSHV); from JTDX-VU ideas only | ideas; the code in `src/mshv_ic8tem_base.h`, `hvclublogdxcc.*` and the other V1-V12 changes is new, apart from his macOS code that was already merged |
| Icom LAN (RS-BA1) protocol: packet layout, login, token, CI-V and audio streams | wfview — Elliott Liggett W6EL, Phil Taylor M0VSE and contributors — <https://gitlab.com/eliggett/wfview> | GPLv3 | protocol reference; the C++ code in `src/HvRigControl/HvRigCat/icomlan/` is new |
| Icom LAN protocol (first open implementation) | kappanhang — Norbert Varga, HA2NON — <https://github.com/nonoo/kappanhang> | MIT | protocol reference |
| Icom LAN packet primitives | AetherSDR contributors — <https://github.com/aethersdr/AetherSDR> | GPLv3 | protocol reference (credential table, packet sizes) |
| IC-7300MK2 LAN behaviour (48 kHz LPCM only, big-endian inner sequence for token renewal) and a synthetic MK2 used to test this code | Simon S53ZO — IC7300MK2_Lan_Splitter <https://github.com/s53zo/IC7300MK2_Lan_Splitter> and PiRO <https://github.com/s53zo/piro> | AGPLv3 / GPLv3 | reference and local test only; no code included |
| Hamlib library (`libhamlib-4.dll`, Windows packages) for "Icom IC-7300 / IC-7610 / IC-9700 (Hamlib)" | The Hamlib Group — <https://hamlib.github.io> | LGPL v2.1 or later | DLL shipped unchanged in the `hamlib` folder, loaded at run time; licence file next to it |
| MSK144 impulse blanker (menu Decode › MSK144 Noise Blanker (NR0V NB2)) | approach of the "NB2" noise blanker of WDSP — Warren Pratt, NR0V — <https://github.com/TAPR/OpenHPSDR-wdsp> | GPL v2 or later | method reused (detection against the average level, advance/hang time, raised-cosine slews); the C++ code in `src/HvDecoderMs/hvmsknoise.h` is new, changed for meteor scatter (pings never blanked) |
| MSK144 linear prediction blanker (menu Decode › MSK144 Noise Blanker LPC (DL2FW)) | `alt_noise_blanking()` — Michael Wild, DL2FW — UHSDR firmware <https://github.com/df8oe/UHSDR> | GPLv3 | ported to double precision and plain C++ in `src/HvDecoderMs/hvmsknoise.h`, robust threshold for digital signals |
| LoTW user activity list (`lotw-user-activity.csv`) | ARRL — <https://lotw.arrl.org> | data file, downloaded by the user | read at run time |
| Terrestrial `CALL3.TXT` for the locator lookup | WSJT-X Improved — Uwe Risse, DG2YCB — <https://sourceforge.net/projects/wsjt-x-improved/> | data file | downloaded at run time (every 14 days), read only |
| EME `CALL3.TXT` for the locator lookup | Lance Collister, W7GJ — <https://www.bigskyspaces.com/w7gj/> | data file | downloaded at run time (every 14 days), read only |
| `grid_data.bin` (call → locator) for the locator lookup | JTDX team — <https://sourceforge.net/projects/jtdx/> | data file | downloaded at run time (every 14 days), read only; format as read by Decodium `UsStateDataManager` (GPLv3) |
| Online locator lookup | G7VRD public APIs — <https://g7vrd.co.uk/public-apis> | free hobby service (beta) | asked only when no other source has the locator; answers kept 30 days |
| "Calls that heard me" (underline of the stations that received you) | idea from WsjtxUtils.Searchlight — KC3PIB — <https://github.com/KC3PIB/WsjtxUtils.Searchlight> | MIT | idea only; the C++ code in `src/HvTxW/hvpskheard.*` is new |
| Reception reports for "Calls that heard me" | PSKReporter — Philip Gladstone, N1DQ — <https://pskreporter.info> | free service | asked at run time (`retrieve.pskreporter.info`), at most every 5 minutes and only while transmitting |
| FT8/FT4 drift recovery: search of the sync tones along drifting lines, quadratic phase correction, thresholds, tracking of the DX | MadModem — Lucian-Ioan Papadopol, IZ6NNH — <https://github.com/l-papadopol/MM> (`modems/ft8/Ft8RxDecoder.cpp`, `recoverDriftingSignal`) | GPLv3 | method written again for the MSHV decoders (`src/HvDecoderMs/hvftdrift_ic8tem.h`) |
| Test recordings of the decoder regression | Costantino Cerrotta, IC8TEM — <https://github.com/ic8tem/MadModem-test-recordings> | free use | downloaded by the build |
| Rotator control protocols | PstRotator — Codrut Buda, YO3DMU — <https://www.qsl.net/yo3dmu/> (UDP Control); N1MM Logger+ rotor packets — <https://n1mmwp.hamdocs.com> | protocol references | UDP packets sent to PstRotator |
| Windows installer | Inno Setup — Jordan Russell and Martijn Laan | Inno Setup License | build tool |
| AppImage | linuxdeploy and Qt plugin — <https://github.com/linuxdeploy> | MIT | build tool |

Original notices are kept in every file. If you see your work here without the right credit, please tell IC8TEM and it will be fixed.

This program is distributed in the hope that it will be useful, but **WITHOUT ANY WARRANTY**; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

Contact: IC8TEM — <https://www.qrz.com/db/ic8tem>
