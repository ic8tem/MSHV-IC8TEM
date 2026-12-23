# Changes by IC8TEM to MSHV 2.76.7

Base: MSHV 2.76.7 full source code by LZ2HV. Modifications started November 2026.
All modified lines carry the comment `IC8TEM mod`. A unified diff against the original is in `DOPPLER_IC8TEM.patch`.

## 2026-11-03 — Doppler tracking
* `src/HvTxW/HvAstroDataW/hvastrodataw.*` — Doppler tracking panel, sked frequency, Tx Shift (±999.999 MHz), Echo Mode box (disabled).
  * Full Doppler: RX = Sked + D, TX = Sked − D (D = Me→Moon→DX one-way Doppler)
  * Own Echo: RX = Sked + E, TX = Sked (E = own echo Doppler)
  * CFOM: RX = Sked + E/2, TX = Sked − E/2
  * On DX Echo: RX = Sked + D, TX = Sked + DX echo Doppler (frozen at start) − D
  * Call DX: Sked = current RX − D, then as On DX Echo
  * Fix: `xdop[]` in `astro()` made `static` (was read uninitialized).
* `src/HvRigControl/hvrigcontrol.*` — CAT: TX frequency before PTT on, RX frequency after PTT off (resent after 350 ms), updates during TX; Static TX suspended while tracking.
* `src/HvTxW/hvtxw.*`, `src/main_ms.cpp` — wiring and settings (`def_doppler_track`).

## 2026-11-04 — LoTW, log, Multi Answer
* `src/HvTxW/HvRadioNetW/hvlotwusers.*` (new) — LoTW users list (Page 3 of Network Configuration), settings in `settings/ms_lotw`.
* `src/HvDecodeList/decodelist.cpp` — black dot for LoTW users.
* `src/HvTxW/HvLogW/hvlogw.*` — Fictitious log reset (`def_log_fict_reset`).
* `src/HvTxW/hvmultianswermodw.*` — TX Slots unlock.

## 2026-11-05 — Defaults, filters
* `src/main_ms.cpp`, `bin/settings/ms_settings` — default mode switcher buttons FT8, FT4, Q65B, Q65C, Q65A, MSK144, JT65B (visible).
* `src/HvDecodeList/decodelist.cpp` — LoTW dot aligned to the right edge of the message column.
* `src/HvDecodeList/hvfilterdialog.*`, `decodelist.*` — filter "Show LoTW Users Only".

## 2026-11-12 — Publication
* `src/HvTxW/hvmultianswermodw.*` — TX Slots unlock is now an option ("Unlock TX Slots"), OFF by default; original LZ2HV restrictions restored when OFF.
* `src/config.h` — program name "MSHV-IC8TEM".
* README, CHANGES, build scripts (`compila.bat`, `build_msys.sh`, `.github/workflows/build-windows.yml`).
* `src/HvMsCore/mscore.cpp` — `fft_avg`/`fft_window` set to NULL before first use (fix from VU2CPL's macOS port: freed before allocation).
* `src/HvRigControl/HvRigCat/network/flexpanel.cpp` — Flex tuner Tune/Bypass are no longer default buttons, so Enter in a power box does not key the radio (fix from VU2CPL).
* `src/mshv_ic8tem_path.h` (new), `main_ms.cpp`, `hvcty.cpp`, `decodelist.cpp`, `hvastrodataw.cpp` — writable data folder: `MSHV_DATA_DIR` (Linux/BSD packages, AppImage) or `~/Library/Application Support/MSHV-IC8TEM` (macOS); unchanged on Windows.
* `packaging/`, `.github/workflows/build-all.yml` — packages for Windows x64/x86/ARM64, Linux (AppImage, tar.gz, .deb, .rpm), Raspberry Pi OS, Slackware ARM64, FreeBSD, macOS.
* macOS: the `#if defined _MACOS_` blocks of VU2CPL's macOS port (github.com/vu2cpl/mshv-macos-port, GPLv3) merged into 26 files (PortAudio audio, CPU meter, Flex/TCI socket fix, menus and Control key, fonts, Log menu button), plus `mac_complex_shim.h`, `mshv_thread_helper.h`, `mshv_txtrace.h` (by VU2CPL) and `mshv_app_path.h` (maps his data path to `MshvAppPath()`). His user-defined bands and update check are not included. `hvfontdialog.cpp` taken from his tree (also fixes the saved list-font lookup).
* Explicit `#include <pthread.h>` in four headers (needed by clang on Windows ARM64).
* Bundled Boost config: `clang.hpp` and the clang selection from VU2CPL's port, so clang builds (macOS, FreeBSD, OpenBSD, Windows ARM64) compile. `mac_complex_shim.h` enabled for every libc++ build; `malloc.h` replaced by `stdlib.h` on Apple/BSD.
* OpenBSD: built with the PortAudio (sndio) audio path of the macOS port (`_OPENBSDHV_`), CPU meter via `sysctl(KERN_CPTIME2)`.

## 2026-11-12 — 2.76.7-ic8tem.2
* Windows installers (`…-windows-x64-setup.exe`, `x86`, `arm64`), Inno Setup, per-user install in `%LOCALAPPDATA%\Programs\MSHV-IC8TEM` (no administrator rights); settings and logs are kept on update and uninstall. Italian and English.
* `src/mshv_ic8tem_path.h` — if the program folder is not writable (e.g. copied into Program Files or /opt), data go to `%APPDATA%\MSHV-IC8TEM` or `~/.local/share/MSHV-IC8TEM`, seeded from the program folder.
* Automatic release when `MSHV_VERSION` changes on `main`.

## 2026-11-14 — 2.76.7-ic8tem.3
* `src/HvDecoderMs/decodermsk144.cpp` — MSK144: the ping duration is now measured for every decode (before: only in MSK144ms) and written in the Width field (20 ms steps). Also present in ALL.TXT. Short messages (sh) have no value.
* `src/HvDecodeList/decodelist.*`, `src/main_ms.*` — menu Decode List: **Show/Hide Width (Ping Duration) Column MSK144**, OFF by default, saved in `def_msk_width_col`.

## 2026-11-14 — 2.76.7-ic8tem.4: Icom LAN
* `src/HvRigControl/HvRigCat/icomlan/icomlan.*` (new) — native Icom network protocol (RS-BA1): login, token renewal, CI-V stream, 48 kHz audio stream both ways, retransmissions, reconnection. Runs in its own thread. CAT commands are the existing MSHV Icom driver (`icom.cpp`), carried over UDP.
* `src/HvRigControl/HvRigCat/network/network_def.h` — new rigs `Icom IC-7300MK2 LAN`, `IC-705 LAN`, `IC-9700 LAN`, `IC-7610 LAN`, `IC-905 LAN` (network models 15-19).
* `src/HvRigControl/HvRigCat/hvrigcatw.cpp` — creates the Icom LAN rig.
* `src/HvRigControl/hvrigcontrol.*` — Network box: LAN User and Password fields (saved with the network settings, password base64-encoded, not encrypted).
* `src/SettingsMs/settings_ms.cpp` — sound devices `Icom LAN Input` / `Icom LAN Output`.
* `src/HvMsCore/mscore.cpp` — `Icom LAN Input`: 48 kHz, or 44.1 kHz (resampled in the Icom LAN thread) for the modes that need 11025 Hz (FSK441, FSK315, JTMS, JT6M, ISCAT).
* `src/HvMsPlayer/libsound/rawplayer.cpp`, `genmesage.cpp`, `src/HvRigControl/HvRigCat/network/network.cpp` — TX audio to the Icom LAN stream (44.1 kHz TX resampled to 48 kHz).
* README: credits table for all reused code and protocol references.

## 2026-11-14 — 2.76.7-ic8tem.5
* `src/HvTxW/HvRadioNetW/hvlotwusers.*` — clickable link https://lotw.arrl.org/lotw-user-activity.csv and button **Download from ARRL and Load** (download, check, copy to settings/database, load).
* Where Qt has no OpenSSL (Windows) the download uses the system `curl` (Windows 10/11, macOS, Linux).
* `wiki/` + `.github/workflows/wiki.yml` — Italian wiki with all the new functions, published to the GitHub wiki.

## 2026-11-15 — 2.76.7-ic8tem.6: automatic updates
* `src/HvUpdate/mshv_updater.*` (new) — checks https://api.github.com/repos/ic8tem/MSHV-IC8TEM/releases/latest 90 s after start and every 6 hours (Help › Check for Updates, Help › Check for Updates Automatically). On *Update now*: downloads the package of this installation and `SHA256SUMS.txt`, checks SHA256, starts a helper (PowerShell on Windows, sh elsewhere) that waits for MSHV to close, installs and restarts it. Settings in `settings/ms_update`.
* `src/mshv_ic8tem_version.h` (new) — version compiled in; the build stops if it differs from MSHV_VERSION.
* `src/main_ms.cpp` — Help menu entries.
* Packaging: every package carries `mshv-package.txt` (asset name of its own kind) so the updater picks the right file; Windows installer accepts `/AUTOUPDATE=1` and restarts MSHV after a silent update.

## 2026-11-15 — 2.76.7-ic8tem.7
* macOS: the app did not start on some Macs ("Could not load the Qt platform plugin cocoa": `libbrotlicommon.1.dylib` missing — macdeployqt does not follow `@rpath` dependencies). New `packaging/macos/fix_bundle.sh` copies every missing Homebrew library into the bundle and stops the build if any reference still points outside the app.

## 2026-11-15 — 2.76.7-ic8tem.8
* Icom LAN: one rig entry **Icom LAN** instead of five models; the CI-V address announced by the radio at login selects the Icom model (`Icom::ModelFromCivAddr`). Old names `Icom IC-xxxx LAN` in the settings are mapped to it.
* Icom LAN: **CI-V Port** and **Audio Port** fields in Rig Control (empty = control port + 1 / + 2), saved with the network settings.

## 2026-11-15 — 2.76.7-ic8tem.9: MSK144-WB
* UDP (WSJT-X protocol, "UDP Broadcast Settings"): new message type 64 sent by MSK144-WB (wideband MSK144/FSK441 decoder on SDRangel) on a double click: message, time, SNR, dial frequency, TX flag, mode, his call, his locator.
  * `src/HvTxW/HvRadioNetW/MessageClient.*`, `radionetw.*` — read the message (the last three fields are optional) and pass it on.
  * `src/main_ms.*` — stop a TX in progress, switch to MSK144 or FSK441, then (after the mode change) `HvTxW::SetIc8temSelect()`.
  * `src/HvTxW/hvtxw.*` — `SetIc8temSelect()`: QSY with `SetDefFreqGlobal(3, …)` (transverter offset of Rig Control applied), then the same as a double click in the decode list: MSK144 via `DecListTextAll()` with Auto Seq according to the TX flag; FSK441 his call and locator, TX on with `auto_on()`. For "CQ nnn" the frequency sent by MSK144-WB (MHz of the signal + nnn kHz) is set again after the list's own QRG QSY.

## 2026-11-16 — 2.76.7-ic8tem.10: Power & SWR
* `src/HvPowerSwr/hvpowerswrw.*` (new) — window Options › View Power and SWR: RF power (slider, presets, per-band and optional per-mode memory, read from radio), Po/SWR/ALC meters while transmitting (every 200 ms), tune at the per-band tune power with restore, SWR protection (stop and block TX until Unlock), ALC and low Po warnings. Settings in `settings/ms_pwrswr`.
* `src/HvRigControl/HvRigCat/rigdef.h`, `icom/icom.*` — new CAT commands SET_RFPOWER, GET_RFPOWER, GET_METERS (CI-V 14 0A, 15 11/12/13) and their answers.
* `src/HvRigControl/HvRigCat/hvrigcatw.*`, `src/HvRigControl/hvrigcontrol.*` — commands and answers forwarded; available only with Icom CI-V or Icom LAN and the CAT running.
* `src/main_ms.*` — menu entry, TX state, mode, tune and stop TX connected to the window.
* Translations: `packaging/i18n/ic8tem_strings.py` + `make_qm.py` build `src/HvTranslations/ic8tem_<lang>.qm/.ts` for the 15 MSHV languages; loaded next to the original `mshv_<lang>.qm`.

## 2026-11-16 — 2.76.7-ic8tem.11: more packages
* `.github/workflows/build-all.yml` — rpm also for aarch64 (openSUSE Leap 15.6 on ARM runner); Alpine Linux 3.20 / musl tar.gz for x86_64 and aarch64; macOS zip next to the dmg.
* `packaging/make_release_body.py` + `.github/workflows/release-text.yml` — release page starts with the table "Scarica la versione per il tuo sistema" (system, installer, zip), built from the files really published; rows for Windows 7 SP1/8/8.1 point to the Windows 10/11 files.
* Windows installer: `MinVersion=6.1sp1` (Windows 7 SP1).

## 2026-11-16 — 2.76.7-ic8tem.12
* Power & SWR: tab **CAT Log** with the CI-V frames of power/meters sent and received (hex + decoded; `FA` = NG), *Read now*, *Copy*, *Pause*, *Clear*; status line with rig, connection type and CAT state (`HvRigCat::PwrStatus()`).
* Fix: availability is asked every second (`HvRigControl::AskPwrCapable()`); before, the window stayed "not available" when the CAT had started before it was connected.
* `icom.cpp`: frames 14/15 sent and 14/15/FA received are reported as LOG_TX / LOG_RX.
* Translations of the new strings in the 15 MSHV languages.

## 2026-11-16 — ic8tem.13
* (ic8tem.14) `src/HvTxW/HvLogW/hvlogw.cpp` — no limit on the number of QSOs in the Log (CheckLogCount warning disabled).
* `src/HvTxW/hvmultianswermodw.*` — "Unlock TX Slots" ON by default; settings saved by older versions start unlocked (new "u1" mark marks the saved choice).
* `packaging/make_release_body.py` — no download table; `src/HvUpdate/mshv_updater.cpp` — release page link to github.com.

## 2026-11-16 — ic8tem.15
* `src/HvPowerSwr/hvpwrlink.*` (new) — own connection of the Power & SWR window: Hamlib rigctld (TCP) or Icom CI-V on its own serial port, independent from the MSHV CAT.
* `src/HvPowerSwr/hvpowerswrw.*` — Settings › Connection, meters routed through the chosen connection; translations updated.

## 2026-11-16 — ic8tem.16
* `src/HvRigControl/HvRigCat/hvrigcatw.cpp` — the active rig type is now set also for the Icom CI-V radios (it was never set), so the Power & SWR window works with them.
* `src/HvRigControl/HvRigCat/icom/icom.cpp` — frequency (03) and mode (04/26) answers accepted also when they arrive after the next poll command (Icom LAN latency); CAT Log of every frame.
* `src/HvRigControl/HvRigCat/icomlan/icomlan.*` — TX audio statistics in the CAT Log.

## 2026-11-16 — ic8tem.17
* `src/HvRigControl/HvRigCat/hamlibrig/` (new) — "Icom IC-7300 (Hamlib)": Hamlib library loaded at run time (Windows builds with HAVE_HAMLIB), worker thread, frequency/mode/PTT/RF power/meters.
* `network/network_def.h`, `hvrigcatw.cpp`, `hvrigcontrol.cpp` — new network entry (Server = COM port, Port = baud rate); Icom LAN checks limited to its own entry.
* `.github/workflows/build-all.yml` — Windows x64/x86 download the official Hamlib Windows package and ship its DLLs in `hamlib\`.
* `src/HvDecoderMs/decoderjt65.cpp`, `decoderms.*`, `main_ms.cpp` — JT65 deep search: calls heard in the last 24 h (any decoded mode) first, most recent first, then the database in alphabetical order (limit 15000 calls unchanged).

## 2026-11-17 — ic8tem.18
* CI: HAMLIB_DIR passed to qmake before the project file (with -after the Windows builds had no HAVE_HAMLIB); the build fails if Hamlib was downloaded but not enabled.
* `src/main_ms.*` — "Txing" bar shows the progress of the T/R period (green RX, red TX), updated every 100 ms.

## 2026-11-17 — ic8tem.19
* `hvrigcontrol.*` — Icom IC-7300 (Hamlib) takes Port and Baud Rate from the serial combos (MSHV does not open the port, Hamlib reconnects on change).
* `hamlibrig.*` — no blocking in the GUI thread when the rig is replaced (worker closes and quits by itself), one Hamlib open/close at a time, long messages shortened (full text in the CAT Log).

## 2026-11-17 — ic8tem.20
* `hvrigcatw.*` — Power & SWR for text CAT radios: Yaesu NEWCAT (PC, RM4/5/6), Kenwood TS-2000/TS-590/TS-480 (PC, RM, SM0), Elecraft K3 family (PC, TM, BG, SW); meter scales from Hamlib. Answers parsed in HvRigCat (the drivers ignore them).
* `yaesu.cpp`, `kenwood.cpp`, `elecraft.cpp` — a short answer no longer drops the following answers of the same chunk.
* `elecraft_def.h` — new radio K4 (K3 command set, 4800-115200 baud); `hvrigcatw.cpp` — K4 `TM;` (ALC, CMP, FWD, SWR in one answer), `PCnnnH;`.
* `network.*` — Power & SWR for TCI (drive, tx_power/tx_swr notifications) and FlexRadio 6xxx (rfpower, FWDPWR/SWR meters).
* `packaging/windows/mshv-ic8tem.iss` — install folder C:\MSHV-IC8TEM-NEW (UsePreviousAppDir=no); settings/log/RxWavs/ExportLog/AllTxtMonthly/Screenshots copied once from the previous folder.

## 2026-11-17 — ic8tem.21
* `src/HvTxW/HvLogW/hvlogw.*` — Menu "Find And Delete Duplicate QSOs": same call + band + mode and same start / within N minutes / same UTC day; keeps the most complete QSO of each group, selects the others and uses the Delete Selected confirmation. `HvLogList::DeleteSel` removes consecutive rows in one call.

## 2026-11-17 — ic8tem.22
* `src/HvTextColor/hvtxtcolor.*` — "Worked in the log on other bands or modes" (pink, color 7) and "New grids only"; saved after the calls text in `default_txt_mark` (#30, #31).
* `src/HvDecodeList/hvworked.h` (new), `decodelist.*` — pink calls and new grids painted in the message column.
* `src/HvTxW/HvLogW/hvlogw.*` — QSO B4 lists built with sets (fast with very big logs); every log call kept for the pink highlight.

## 2026-11-18 — ic8tem.23
* `src/HvDecoderMs/hvmsknoise.h` (new) — impulse blanker (approach of WDSP NB2, NR0V, changed so that pings are never blanked), linear prediction blanker (port of `alt_noise_blanking()` by DL2FW, UHSDR, GPLv3) and carrier notch (steady lines in the median-over-time spectrum, not with a continuous MSK signal).
* `decodermsk144.cpp`, `decoderms.*` — `analytic_msk144_2()` applies them in the full-period and real-time MSK144 decoding; `SetMskNoise()`.
* `main_ms.*` — Decode menu: MSK144 Noise Blanker Off / NR0V NB2 / LPC DL2FW, MSK144 Carrier Notch (ZAP); setting `def_msk_nb_zap`.

## 2026-11-18 — ic8tem.24
* `src/HvRigControl/HvRigCat/hamlibrig/hamlibrig.cpp` — fix: reopening the rig emitted "Disconnected" first, so the commands stayed blocked after the following "Connected"; the reopen is now silent and every "Connected" status enables the commands. First frequency reading at once, written in the CAT Log.
* `hamlib_wrap.cpp` — error text from `rigerror2()` (one line; with older Hamlib the last line of `rigerror()`), hints for timeout and IO error; `hamlibrig.*` — no reopen with the same port and speed, 0.4 s pause after closing and one retry.

## 2026-11-18 — ic8tem.25
* `src/HvPowerSwr/hvpowerswrw.*` — window size = size of the open tab. A QTabWidget is as big as its biggest page (Settings), also for minimumSizeHint and heightForWidth: each page now wraps its content and the content of the pages not shown is hidden, so only the open tab counts. `Fit()` sizes the window to the Power and SWR tab when it is shown, when the tab changes, when the "not available" note appears or goes and after Unlock; in the other tabs, and for a new status line or the SWR block message, the window only grows. Kept inside the screen.
* Compact Power and SWR tab: the preset buttons share the row (the style gave each push button 75-80 px), big % font +6 instead of +10 with a fixed width, meters 110 px minimum, protection text `Stop TX if SWR > %1 for %2 s` (new string, 15 translations in `packaging/i18n/ic8tem_strings.py`), CAT status and events wrap (events: 2 lines reserved), SWR block message full width under the boxes. Settings tab: rigctld / CI-V and max power / meter interval on two rows each.

## 2026-11-18 — ic8tem.26
* `src/HvRigControl/HvRigCat/hvrigcatw.*` — new `RestartPolling()`. `set_freq`, `set_mode` and `set_ptt` stop the polling timer, and only `SetWriteCmd` started it again (drivers that write to the MSHV port, and the fictive write of Network/OmniRig). "Icom IC-7300 (Hamlib)" and Icom LAN do not write through MSHV, so after the first band change, F, mode change or TX the frequency and the mode were read no more (the display kept the frequency read at connection).
* `hamlibrig/hamlibrig.*`, `icomlan/icomlan.*` — `EmitCmdSent()` after SET_FREQ / SET_MODE / SET_PTT, connected to `RestartPolling()`. Tested with Hamlib 4.6.5 and its IC-7300 simulator (`simulators/simic7300`): before, no reading after `set_freq`; now the new frequency is shown about one polling interval later.

## 2026-11-18 — ic8tem.27
* `src/HvDecodeList/decodelist.*` — header sections `Interactive` instead of `Fixed` (message column still `Stretch`, minimum section 16 px). A width set by the user is kept in percent of the automatic width (`def_section_sizes` × font factor) per group of modes with the same columns (FT8/FT4/FT2/Q65, MSK144/MSK144ms, JT65, …), applied in `SaveAndCorrSectionSize()`, sent to the other list (`EmitUserColWidth`), saved as `def_dl_colw` (index 112). Menu *Default Column Widths*.
* Dashed line for the periods with no decodes: list 1 gets the decode requests (`EmitDataToDecode`: period time, mouse button, RTD flags) and the end of decoding (`EmitDecode(false,0)`); after the last request of a period (full decode, FT8 stage 6, last RTD chunk) with no decode → a row with the time, drawn as a dashed line in `drawRow()`, not selectable for spot/country, header *Message 0*. A later decode of the same period removes it. Not for mouse decodes of part of the period (buttons 1/3), files, TX periods. Option *Dashed Line For Periods With No Decodes*, `def_nodec_lines` (index 113, default on).
* `packaging/i18n/ic8tem_strings.py` — the 2 new menu texts in 15 languages.

## 2026-11-20 — ic8tem.28
* `src/HvTxW/hvlocsrc.*` (new) — `HvLocSrc`: locator lookup when the call is not in the MSHV database. RX cache fed by the live decodes of list 1 (`ValidateStationInfo`, id 0): `ParseMsg()` takes the grid sent by the station itself (`CQ [mod] CALL GRID`, `CALL1 CALL2 [R] [serial] GRID`, JT65 `OOO`; never `RR73`), kept 20 T/R periods. Lists in `settings/database/locsources`: `CALL3.TXT` of WSJT-X Improved (SourceForge), `CALL3.TXT` EME of W7GJ, `grid_data.bin` of JTDX (`qCompress` + `QDataStream` big endian: `quint32` rows, `QString` call, `QString` grid, as read by Decodium). Read in a thread into a sorted array of 16-byte records (call + grid code), binary search. Downloaded 30 s after start when missing or older than 14 days, checked every 6 h; QNetworkAccessManager (redirects followed) or the system curl when Qt has no OpenSSL; a download is checked before it replaces the old list. Online lookup `api.g7vrd.co.uk/v1/locators/by-callsign/CALL` only when nothing else has the locator, 1.2 s after the last change of the call; answers kept 30 days (not found: 1 day), 15 min pause after HTTP 429, 2 min after other errors. Order RX, C3, EME, JTDX, WEB; a 4-character grid becomes 6 characters if a later source has the same square. Settings `settings/ms_locsrc`; page 4 of Network Configuration (`HvLocSrcW`).
* `src/HvTxW/hvtxw.*` — `Check("call")`: with no MSHV database entry, `LocFromOtherSources()`; label `RX:`, `C3:`, `EME:`, `JTDX:`, `WEB:` (tooltip: every source). `AddToLogMultiAnswerQSO`: local sources after the database. `HvTxW::DecodedMsgText()` picks the message column of each mode.
* TX restart (`CheckAutoRestartTx`): option *TO RADIO Call Decoded Again Sets Auto Is On* (`main_ms.*`, `def_auto_restart_tx`, index 114, default off). AUTO off, call in TO RADIO = sender of a live decode (`MsgSenderCall`: second call, call after CQ/QRZ/DE and modifier, fox call), selected TX message for him and not RR73/73/RRR/CQ, not Multi Answer, not blocked by the SWR protection (`HvPowerSwrW::EmitTxBlocked`) → TX period opposite to the decode (`SetTimePeriod_p(time,1)` when period recognition is on) and `auto_on()`. At most 3 automatic restarts per call; AUTO pressed by the operator resets the count.
* `src/HvRigControl/HvRigCat/network/network_def.h` — Hamlib entries `HAMLIB_FIRST`..: "Icom IC-7300 (Hamlib)" (3073, index 16 as before), "Icom IC-7610 (Hamlib)" (3078), "Icom IC-9700 (Hamlib)" (3081); `IS_HAMLIB()`, `HAMLIB_HL_MODEL()`; `hvrigcatw.cpp`, `hvrigcontrol.cpp`, `hamlibrig.cpp` use them. Tested with Hamlib 4.6.5 simulators `simic7610`/`simic9700` (also answering 15 12 and 15 13): frequency, set_freq, RFPOWER, Po/SWR/ALC; the MSHV CAT (CI-V 98h / A2h) reads 15 11/12/13 as well.
* `src/HvPowerSwr/hvpowerswrw.*` — `AutoMaxW()`: with an IC-9700 on the MSHV CAT the maximum power follows the band (2 m 100 W, 70 cm 75 W, 23 cm 10 W); `EmitTxBlocked(bool)`.
* `src/HvTxW/HvRadioNetW/radionetw.*` — `AddPage()` for page 4.
* `packaging/i18n/ic8tem_strings.py` — 29 new strings in 15 languages.

## 2026-11-20 — ic8tem.29
* `src/HvRigControl/HvRigCat/hvrigcatw.*` — fix: `PwrTextFamily()` compared `get_rig_name()` ("Yaesu FT-991", the list text with the maker) with the bare model names, so no Yaesu/Kenwood/Elecraft radio was ever recognised since ic8tem.20; new `PwrModelName()` takes the name from the family table. The Elecraft branch of `SetRig()` now sets `s_active_model_id`/`s_active_fact_id` (never set before).
* New text CAT families (commands and scales from Hamlib 4.6): Yaesu FT-450/FT-450D (family 1), FTDX-9000 (8: `RM08` Po W, `RM09` SWR, `RM07` ALC, PC 200 W); Kenwood TS-890S/TS-990S (7: `RM11;RM21;RM;` ALC/SWR 0-70, TS-890S `SM;` Po in TX, PC 200 W on the TS-990S), TS-870S/TS-850/TS-690S/TS-450S (6: `RM;` selected meter, SWR = 60/(30-n)-1, ALC n/30; PC only on TS-870S, read only on TS-450S), clones BG2FX FX4 and Hilberling PT-8000A (2), SDR Console (3); PowerSDR/Thetis (9: `ZZPC`, `ZZRM5` Po W, `ZZRM8` SWR, in TX).
* `pwr_tx`: GET_METERS carries "tx" from the Power & SWR window (`hvpowerswrw.cpp`), so Po is asked in TX also with PTT on RTS/DTR (before: only with CAT PTT, `s_f_ptt`).
* Tested with the Hamlib 4.6.5 simulators (FT-991, FT-450, TS-890S, TS-990S, TS-590SG, K3, K4, PowerSDR) and a parser test for every family.

## 2026-11-20 — ic8tem.30
* `src/HvRigControl/HvRigCat/hamlibrig/hamlib_wrap.cpp` — fix: on a PC without Hamlib in PATH the "(Hamlib)" radios stopped at "Hamlib: cannot load libhamlib-4.dll ... The specified module could not be found". `libhamlib-4.dll` imports `libusb-1.0.dll`, shipped next to it in the `hamlib` folder, but `QLibrary` uses `LoadLibrary`, which looks for the imports only in the program folder, the system folders and PATH. The library is now loaded first with `LoadLibraryExW(..., LOAD_WITH_ALTERED_SEARCH_PATH)` (imports from its own folder; `libwinpthread-1.dll`/`libgcc_s_*` already in memory from the program folder), then `QLibrary` takes the module in memory. Only the first error is shown, with a hint when `libusb-1.0.dll` is missing (new string in 15 languages).
* `src/main.cpp` — `--hamlib-check=<file>` (load as the radios do) and `--hamlib-check-plain=<file>` (plain `QLibrary`, as up to ic8tem.29): write the result to `<file>` and quit (Windows builds with Hamlib only).
* `.github/workflows/build-all.yml` — Windows x64/x86: "Hamlib load test" runs the packaged `MSHV-IC8TEM.exe --hamlib-check` with only the Windows folders in PATH (the runner's MinGW, Qt or Hamlib folders could hide a missing DLL); no release when it fails.

## 2026-11-21 — ic8tem.31
* `src/HvUpdate/mshv_updater.cpp` — fix: with two Windows installations made with the installer (for example one per radio, in two folders) only one was ever updated: the updater started `setup.exe /SILENT /AUTOUPDATE=1` without `/DIR`, and with `UsePreviousAppDir=no` the installer always went to its default folder `C:\MSHV-IC8TEM-NEW` (closing and restarting the MSHV running there). Now `/DIR="<folder of this installation>"` and `/AUTOUPDATE=2`; the helper waits for the installer and starts MSHV again from its folder with the same command line (`--inst-name=` kept, also for zip, tar.gz, AppImage, macOS and packages). The temporary folders are per installation (`MSHV-IC8TEM-update-<tag>`, `MSHV-IC8TEM-unzip-<tag>`, tag = 8 hex of SHA-1 of the program folder): two installations running together deleted each other's download. The update window shows the folder of the installation.
* `packaging/windows/mshv-ic8tem.iss` — `/AUTOUPDATE=2`: no start of MSHV by the installer (`/AUTOUPDATE=1` of the older updaters still restarts it); shortcuts untouched by an automatic update; shortcuts of a folder other than `C:\MSHV-IC8TEM-NEW` named "MSHV-IC8TEM (<folder>)", so a second installation does not take those of the first. Fix: settings and logs of the previous folder are copied only into a folder that had no settings yet and never during an automatic update (before, an installation into an existing folder could get the settings of the folder registered last, that is of the other installation).
* `packaging/windows/test_installer.ps1` (new), `.github/workflows/build-all.yml` — Windows x64/x86: installs into `C:\MSHV-IC8TEM-NEW` and `C:\MSHV test 9700`, updates the second one as MSHV does (`/SILENT /AUTOUPDATE=2 /DIR=...`) and checks that only that folder changed, that both keep their settings, that the shortcuts are right and that the installer did not start MSHV; no release when it fails.

## 2026-11-23 — ic8tem.32
* `src/HvTxW/hvpskheard.*` (new) — calls that heard me: about one minute after the start, then every 5 minutes (the limit asked by PSKReporter) while transmitting or within 30 minutes of the last transmission, MSHV reads `https://retrieve.pskreporter.info/query?senderCallsign=<My Call>&flowStartSeconds=-1800&rronly=1&noactive=1&appcontact=...` (Qt network with OpenSSL, otherwise the system `curl`, as the locator lookup). The receivers are kept per band (MSHV band table) with the time of their last report, also under the base call (`IZ0ABC/P` → `IZ0ABC`); a report counts for 35 minutes; an error keeps the data already read and is shown with PSKReporter's own message. Idea from WsjtxUtils.Searchlight by KC3PIB (MIT), no code reused.
* `src/HvDecodeList/decodelist.*` — underline (Text Highlight color 8, fluorescent yellow 230,255,0, with a darker edge on the light theme) under the calls of the stations that received me on the band in use, also when another color already marks the call; both lists repaint when a new answer arrives. Default colors 7 and 8 set in the constructor too.
* `src/HvTextColor/hvtxtcolor.*` — group *PSKReporter*: "Underline calls that heard me (PSKReporter)" (on by default, option 32 of the saved text marks; older settings: on), COLOR button, status line; 9 colors per theme (older color settings keep the default for the new one).
* `src/HvTxW/hvtxw.*`, `src/main_ms.cpp` — My Call (Macros), band and TX state to the PSKReporter lookup; first start: the default options reach the lists.
* `packaging/i18n/ic8tem_strings.py` — 9 new strings in 15 languages.

## 2026-11-23 — ic8tem.33
* `src/HvTxW/hvpskheard.*` — calls that heard me on every MSHV band (135 kHz … 248 GHz). Band of a report from its frequency; when the frequency is missing or in no band (4-byte frequency field: nothing above 4.29 GHz, so 5.7/10/24/47 GHz arrive wrapped) the band I was transmitting on at the time of the report (history of my transmissions with their band; a report counts from 30 s before the start to 150 s after the end of a transmission); when one of the two bands is the usual IF of a transverter (28, 144, 432, 1296, 2320 MHz) and lies below the other, the report counts for both (other station's transverter without offset, or mine). The answers are merged (PSKReporter returns only the last 100 records) and pruned after 35 minutes; an answer cut short keeps the reports already read. A band change during TX splits the transmission. Status count only of the valid reports.
* `src/HvTxW/hvtxw.cpp` — fix: the band reached the lookup only when it changed, so on 70 MHz (the band HvTxW starts with) it stayed unknown after a restart and nothing was underlined; now the band is set at the start and at every band selection.

## 2026-11-26 — ic8tem.34
* **Q65 Pileup** of WSJT-X 2.7.0 and 3.2.0-rc1 (K1JT and the WSJT Development Group, GPLv3), on top of what MSHV 2.72 already had (activity *Pileup*, list `tsil.3q` of the last 40 callers kept 24 hours, a priori decoding `q3` with that list):
  * `src/main_ms.*`, `src/HvButtons/hvmodbtsw.*` — Mode › Q65: **Q65 Pileup** (on: Q65A when not already in Q65, activity *Pileup*, callers window; off: back to the previous activity) and **Q65 Pileup - Callers...**; right click on a Q65 mode button switches it on and off (from another mode always on, since the activity is kept from the last session). Position and visibility of the window saved (`def_q65_pileup_w`).
  * `src/HvTxW/hvq65pileupw.*` (new) — callers window: N, Freq, Call, Grid, El (Moon elevation at the caller's grid), Age (h), `#`; sorted by frequency; click = Tx3 to the caller (`call mycall R grid`) with the RX frequency and the TX period taken from his last decode and Auto as with a double click in the lists; Ctrl+click removes the caller; Refresh; Erase list (with confirmation); the station in TO RADIO in bold; callers with the Moon below the horizon dimmed.
  * `src/HvDecoderMs/decoderq65.*` — WSJT-X 3.2: the spare 78th bit is read back (`iand(dat4(13),1)`) and a decode that carries it gets `#` after its Q code (`Q0#`); the a priori list holds both codewords of every message (bit 0 and 1: up to 411, `MAX_NCW` as in WSJT-X 3.2), so the flagged messages of known callers are decoded with the list too; AP type 3 masks bit 78 only outside the Pileup activity. In the Pileup activity: Moon elevation of every caller (centre of the grid, MSHV `tmoonsub_`, within 0.5° of an ephemeris) and callers with the Moon more than 5° below the horizon dropped at the next decode (as `get_q3list.f90`; not with data from a file); a later decode without `#` clears the mark. The list is read and written under a mutex (decoder threads and window). Fixes: `ReadList()` checks the size of `tsil.3q` (empty or cut file).
  * `src/HvMsPlayer/libsound/HvGenQ65/gen_q65.*`, `q65_subs.cpp`, `genmesage*.cpp`, `mpegsound.h`, `src/HvMsPlayer/msplayerhv.*` — `genq65(..., iflag)`: `dgen(13)=2*dgen(13)+iflag`; `Q65_FULLAPLIST_SIZE` 256 → 411; `q65_check_llh()` sets the likelihood and rejects symbols out of the alphabet before using them (WSJT-X 3.2).
  * `src/HvTxW/hvtxw.*` — in the Pileup activity a transmission carries bit 78 ("I copied your last transmission") when the period just ended decoded the station in TO RADIO as the sender (single use; kept when the message changes during the same transmission; a decode that ends after the start of the transmission sets it when the message is generated again); our TX row in the list shows `#`. QSO logged in the Pileup activity: the call leaves the list (WSJT-X `rm_q3list`).
  * `src/HvDecodeList/decodelist.*` — with two decode lists the *Type* column (Q code and `#`) is shown during the Pileup activity, 50 px wide (with one list it is always there).
  * `src/HvTxW/HvMakros/hvmakros.*` — `SetActivityId()`, the inverse of the activity combo box.
  * `packaging/i18n/ic8tem_strings.py` — 22 new strings in 15 languages.
  * Tests: bit 78 there and back (`Q0#` / `Q0`; MSHV .33 decodes the flagged message as `Q0`); Moon elevation against PyEphem; a priori decoding with the list, flagged message at −26/−27/−28 dB: 8/8 each (MSHV .33: 6/8, 4/8, 0/8), unflagged as in .33; no false decodes on noise with the full list; the whole program under Xvfb (menu, right click, window, decodes with `#`, click = Tx3 sent with `#`, Ctrl+click, removal after logging, back to the previous activity).

## 2026-11-27 — ic8tem.35
* `src/HvRigControl/hvrigcontrol.*` — Rig Control: after a network radio (Icom (Hamlib), Icom LAN, TCI, Hamlib NET rigctl...) a serial radio no longer inherits its state. The Network line goes back to "Disconnected" (the last message, e.g. "Hamlib: COM3 115200: Access denied", stayed in red and looked like an error of the serial radio); the PTT test follows the serial port; with an Icom (Hamlib) entry the port shown in Port had been opened by Hamlib and choosing it again did not reopen it: MSHV now opens it itself (after 1.5 s, up to 5 tries while Hamlib frees the port). A late status of the network radio just removed is ignored: it could stop the polling of the serial radio. From a user report (IC-9700).
* `src/main_ms.cpp` — "Txing" bar: grey while receiving (green, with the moving fill, looked like a transmission), red while transmitting; the rest of the bar takes the button colour of the window (from the second refresh it was black, because the label palette returned the colour of its own gradient).
* Tests: simulated IC-9700 (CI-V A2) on a virtual serial port: the classic "Icom IC-9700" entry reads frequency and mode every second (DIGU 144.174.000) and the CAT Log shows every frame; switch from a network rig showing an error to "Icom IC-9700": line back to "Disconnected", PTT test "NO PORT SELECTED", port chosen, CAT running; Txing bar in the light and dark styles, receiving and transmitting (Tune).

## 2026-11-28 — ic8tem.36
* `MSHV_WIN64.pro` — `CONFIG += optimize_full`: the Windows 64-bit build (MinGW x64 and MSYS2 clang ARM64) is compiled at -O3 instead of -O2. There is no -ffast-math in that build, so the order and the rounding of every floating-point operation stay the same and the decodes are byte-identical to -O2 (FT8 82 decodes; Q65 4, plus 19 with averaging; FT8, FT4, MSK144, JT65B and Q65A/B/C through `DecoderMs` 50 decodes; GCC 13 and GCC 9). Decoding time: FT8 −26% (GCC 13) / −34% (GCC 9), Q65 −3…−7%, MSK144 −5…−10%. Windows 32-bit (x87 registers) and the other builds unchanged.
* `src/HvMsPlayer/libsound/HvGenQ65/q65_subs.cpp` — `pd_norm_tab()`: `1 << c0` instead of `pow(2,c0)` (same value, −2% of the Q65 time).
* `src/HvDecoderMs/decoderq65.*` — `SetClearAvgQ65all()` and `q65_clravg()` clear only the part of the averaging arrays in use (`jz0 × iz0`): `q65_dec0` clears any new part before it is read, so the values read are the same. Writing zeros over the whole 2×800×7000 array (89 MB) when leaving Q65 made all of it resident (RSS after FT8 → Q65A → MSK144: 410 → 354 MB).
* `src/HvDecoderMs/decoderq65.*` — Q65 decoder changes of **WSJT-X 3.3.0-beta8** (K1JT and the WSJT Development Group, GPLv3):
  * `jz` covers every complete symbol FFT window of the T/R period, `(ntrperiod*12000-nsps)/istep+1` (odd: 793 for 15–60 s, 713 for 120 s), so the late symbols of a delayed signal (EME delay) are used; the stage-5 drift correction is scaled on the 85-symbol transmission (`85*NSTEP*df`, with `nint`).
  * Callers: `MAX_CALLERS` 40 → 50; when the list is full the caller heard least recently leaves it (was the first of the list); `q65_set_list2` takes all 50 callers plus the DX call, `MAX_NCW` 411 → 511.
  * `q65_set_list()`: `q65_stdcall()` (a trailing /R or /P keeps a call standard); for such a DX call with a standard MyCall the list keeps the former nonstandard candidates too (207: `CQ <call>`; 208–211: `<MyCall> HisCall` with nothing, RRR, RR73, 73; 212–411: `MyCall <HisCall>` with a report or an R-report).
  * AP type 6 (RR73) uses 32403, the value `genq65` sends (it was the grid value 32373 of FT8).
  * `q65_ccf_85()`: `better` only when the second best codeword is positive (it was divided by 0.001).
* Fixes of the port: `q65_s1_to_s3()` gave a data symbol its slot only when its column existed, so with a missing first column all the following symbols moved by one place (signals early by 0.8 s or more in Q65-30 never decoded); column 0 is valid too. Since .34 `q65_set_list()` used `MAX_NCW`: 411 entries, 205 of them copies of `MyCall HisCall` (now 206 as in WSJT-X; Q65 decoding with a DX call 9% faster). `q65_ccf_85()` read `best[]` up to `MAX_NCW` though only `ncw` values were set (Pileup lists).
* Tests, each Q65 recording decoded in its own process with .35 and .36: early signals (Q65-30A, DT −0.8…−1.0 s, −21…−23 dB) 0/12 → 12/12, at −0.5/−0.7 s 6/6 both; delayed signals (Q65-60A, EME delay on, DT 2.5–3.5 s) 1/12 → 4/12 at −31 dB, same at −29/−30 dB and with DT 0 (control 14/18); `/R` hashed forms 4/6 → 6/6 (the call shown instead of `<...>`); 20 multi-signal recordings Q65A/B/C 30 and 60 s (48 decodes) identical; Pileup list: 55 callers → 50 kept, the least recent dropped, 510 codewords with the DX call, saved and read back; no false decodes; FT8, FT4, MSK144 and JT65B identical to .35; the whole program decoding Q65A-30 under Xvfb.

## 2026-11-29 — ic8tem.37
* `src/HvTxW/hvcustomw.*` (`HvCatDispW`), `src/HvTxW/hvtxw.*` — **mouse wheel on the frequency box** of the main window: a notch up or down = +1 / −1 kHz (the Hz digits stay), anywhere on the box (also over the mode label and **F**). The new frequency is shown at once and sent to the radio 150 ms after the last notch, as a frequency typed in the box (`SetDefFreqGlobal(3, …)`: frequency only, the mode is not sent); for 2 s the frequency read back from the radio does not overwrite the box, so quick notches add up from the new value. Steps of 120 summed (high-resolution wheels and touch pads send smaller parts). Ignored while transmitting (`g_block_set_frq`); a frequency being typed is dropped; with no radio only the frequency of the program changes.
* `src/HvTxW/HvAstroDataW/hvastrodataw.h` — `GetTrackingSkedHz()`: with Doppler tracking active the wheel moves the sked frequency, as a typed frequency does.
* Tests: simulated IC-9700 (CI-V) on a virtual serial port, whole program under Xvfb: 3 quick notches from 144.174.000 → one set-frequency command (144.177.000), 2 slow notches → two commands, down notches the same; no command while transmitting (Tune); no radio: frequency of the program only; typing mode left at the first notch.

## 2026-11-29 — ic8tem.38
* `src/HvDecoderMs/nn_ic8tem.*` (new), `nn_ic8tem_weights.h` (new, written by `tools/nn/export_weights.py`) — small neural networks computed inside MSHV, no external library: multilayer perceptron with standardized inputs, one hidden ReLU layer, logistic output (`NnMlpProb()`); switch `NnSetMarkSuspicious()`.
* `src/HvDecoderMs/decoderjt65.cpp`, `decoderms.*` — **suspicious JT65 Deep Search decodes**: `hint65()` keeps the best and second-best score of the winning list part, the list index and size and the smoothing (`nn_ds_*`), copied right after `decode65a()` (before `avg65()` can run `hint65()` again); `Jt65DsSuspicious()` returns 1 when the Deep Search quality is below 5 (the classic `?` of the Flags column) and 2 when the network (14 inputs: qual, u1, u2, u1/u2, nflip, log10 list size, message with the call in TO RADIO, smoothing, sync, SNR, DT, |DF| from the RX frequency, sync1, log10 sync2; 30 hidden units = 5 networks of 6 merged, mean of the logits) gives a probability above 0.825; the decoder appends U+2048 or U+2047 to the flags field of the decode line (`nft==2`, not averaged decodes). The decode itself is unchanged.
* `src/HvDecodeList/decodelist.cpp` — the marks are removed from the line before anything else (filters, ALL.TXT, PSKReporter, UDP see the same text as before); the message cell gets `Qt::UserRole+38` and a tooltip with the reason; `drawRow()` paints an orange circle with `?` at the right of the message column, left of the LoTW dot, in both decode lists (with two lists the Flags column is hidden).
* `src/main_ms.*` — Decode › **Mark Suspicious Decodes (Neural Network)**, on by default, saved as `def_nn_susp`.
* `packaging/i18n/ic8tem_strings.py`, `src/HvTranslations/ic8tem_*` — 3 new strings in 15 languages.
* `MSHV_*.pro` — `nn_ic8tem.h/.cpp` added to every build.
* `src/HvDecoderMs/decoderft8.cpp`, `decoderjt65.cpp` — test hooks only with `-DNN_EXPERIMENT` (feature log, sync and Deep Search threshold overrides); not compiled in the release builds.
* `tools/nn/` (new) — generators, test harness, training and export scripts, and their description.
* Training: 2450 JT65B recordings (60 s) made with the MSHV generator and gaussian noise, decoded with Deep Search (threshold lowered to 1.0 to collect more decodes, only those with quality ≥ 1.5 — the default level 95 — used): noise only, other stations with calls not in the list, carriers near the RX frequency, list messages from −31 to −24 dB with slow fading, also exactly on the RX frequency with EME delay; lists of 3000, 5000 and 15000 calls; 924 decodes shown (298 false, 626 true). 5-fold cross-validation: false decodes marked 85% → 92%, true decodes marked 4.6% → 4.6% (threshold chosen so that the network adds no mark on a true decode).
* Tests: hold-out set of 460 new recordings (15000 calls): false decodes marked 76/84 → 81/84, true decodes marked 9/133 → 9/133; the C++ decision equals the Python model on all 214 decodes compared; JT65 Deep Search decodes of 58 recordings identical to .37 apart from the mark, with averaging off and on; FT8, FT4, MSK144, JT65B and Q65A/B/C reference recordings through `DecoderMs` identical to .36/.37; the whole program under Xvfb in JT65B with two decode lists: orange mark on a false decode (carrier on the RX frequency) and not on a true EME decode (−28 dB, DT 2.5), tooltip, menu switch saved and read back.
* Studies that did not become features (numbers in `tools/nn/README.md`): FT8 false decodes (none in 382 noise periods with AP; 3 in 100 crowded periods, all already marked `?`), Q65 false decodes (none in 260 noise periods, 240 with averaging), FT8 candidates below the sync threshold in a crowded band (+2 decodes out of 3052 at +71% decoding time).

## 2026-12-02 — ic8tem.39 — common base from the ideas of VU2CPL (approved by IC8TEM on 2026-12-02, groups A, B and D)
Ideas taken from the macOS port of MSHV (<https://github.com/vu2cpl/mshv-macos-port>) and from JTDX-VU (<https://github.com/vu2cpl/jtdx-vu>) by Manoj Kumar R, VU2CPL; the same codes V1-V13 are in the requirements of NBMODES-IC8TEM. Where VU2CPL's own macOS code was already in MSHV-IC8TEM, it now runs on every system.
* V1 `src/mshv_ic8tem_base.h` (new), `src/main_ms.cpp`, `src/HvTxW/HvRadioNetW/radionetw.cpp` — `ms_settings` and `ms_stinfonet` are written keeping the `key=value` lines this version does not write: an older or newer MSHV-IC8TEM (or a test build) no longer erases the options it does not know (idea of VU2CPL, mac6).
* V2 `src/HvUpdate/mshv_updater.cpp` — an automatic check that gets no answer from GitHub is tried again after 1 hour (was 6 hours); release candidates are ordered (`-rc1` < `-rc2` < release; dev < alpha < beta < rc); a version with "dev" never checks by itself; the window opened by the automatic check does not take the keyboard (not modal, shown without activation), Return and Esc are *Later*; after *Update now* a failed download is shown.
* V3 `src/config.h` — `APP_NAME` names the exact build (`MSHV-IC8TEM version 2.76.7-ic8tem.N ...`): window title, Log window, About, Help, ADIF and Cabrillo headers.
* V4 `src/HvTxW/HvRadioNetW/radionetw.*` — on every system (it was macOS only): DX-cluster, PSK Reporter and UDP host/port taken when the field is left, not at every keystroke; Simplified UDP status line (sent hh:mm:ss / not connected — last QSO not sent) and Reconnect button. A UDP error goes on the UDP status line with its UTC time instead of a window to close at every send (idea of VU2CPL, JTDX-VU).
* V5 `src/HvRigControl/HvRigCat/network/network.*` — TCI received audio watchdog: with the TCI audio stream on, 10 s without received audio (not while transmitting) → `audio_stop` + `audio_start` once; still nothing after 10 s more → warning on the Interface Control status line; "TCI audio is back" when it comes back.
* V6 `src/mshv_ic8tem_base.h`, `src/main_ms.cpp` — in the option windows (the dialogs: Settings, Rig Control, colours, filters...; Network Configuration; Macros), a number box or a drop-down list changes with the mouse wheel only after a click on it (no more `Qt::WheelFocus`): scrolling a page never changes a value by mistake. The main window and the working windows (Astronomical Data, Log, Q65 Pileup, Power and SWR) are as before (idea of VU2CPL, JTDX-VU).
* V9 `src/HvTxW/HvLogW/hvlogw.*` — a QSO through QO-100 (narrow band transponder: uplink 2400.000-2400.500 MHz, downlink 10489.500-10490.000 MHz, whatever of the two MSHV shows) is logged as LoTW wants it: BAND 13cm and FREQ = uplink, FREQ_RX = downlink, PROP_MODE SAT, SAT_NAME QO-100 (another satellite chosen by the user is left as it is); the ADIF export writes BAND_RX from FREQ_RX (idea of VU2CPL, JTDX-VU).
* V10 `src/HvDecodeList/hvcty.cpp` — the `cty.dat` entries whose prefix starts with `*` (DARC WAE list only: IT9 Sicily, IG9/IH9 African Italy, GM/s Shetland, TA1 European Turkey, JW/b Bear Island, 4U1V) are skipped, so those calls take the DXCC of their parent (Italy, Scotland, Asiatic Turkey, Svalbard, Austria for 4U1VIC) for "new DXCC", filters and colours; the country shown and the continent filters follow the parent too (IG9 is EU, TA1 is AS) (idea of VU2CPL, JTDX-VU).
* V11 `src/HvTxW/HvLogW/hvlogw.*`, `src/HvTxW/hvtxw.*` — an automatic log (direct log or Multi Answer) of the same call, band and mode with a start or an end within 10 minutes of a QSO already in the log is not repeated (a caller who missed the RR73 and keeps sending R+report); the ADD TO LOG button says **ALREADY IN LOG: call** for 8 s; ADD TO LOG by hand always logs (idea of VU2CPL, JTDX-VU).
* V12 `src/HvRigControl/HvRigCat/network/network.*` — network radios (TCI and TCP): when the link drops without the user asking (SDR program closed or restarted, network drop, program not running yet at start-up), a new try every 5 s with the count on the Interface Control status line, until the link is back; Disconnect or CAT off stops it. VU2CPL's macOS fix of the TCI audio stream latch (no audio after a drop or at start-up until Disconnect / Connect) now on every system (idea of VU2CPL, JTDX-VU and mac12).
* V8 `src/HvTxW/HvRadioNetW/hvclublogdxcc.*` (new), `radionetw.*`, `hvtxw.cpp`, `HvLogW/hvlogw.*`, `src/HvDecodeList/hvcty.*` — **Club Log DXCC status and alerts** (idea of VU2CPL, JTDX-VU; the code is new). Options › Network Configuration, Club Log box › *Club Log DXCC Status And Alerts ...*: the log of the operator is downloaded once a day from Club Log (`getadif.php`, POST of the email, password — better an Application Password — and call of the Club Log upload; saved in `log/clublog_dxcc.adi`, read again at start-up); with the MSHV log (read again when a QSO is logged and every 10 minutes) it gives the DXCC entities worked, by band and by group of modes (CW, Phone, Data). A live decode of a station of a DXCC never worked (ATNO), new on the band or new in the group of modes opens a desktop notification (macOS Notification Center, `notify-send` on Linux/BSD, tray message on Windows) and/or sends a Telegram message (bot token and chat ID of the user), at most once per call, band and group in 5-120 minutes (15 by default) and at most 10 alerts in 5 minutes; QO-100 counts on 13cm; WAE-only areas count as their DXCC (V10). HTTPS with Qt/OpenSSL, or with the `curl` of the system (Windows 10/11) reading the address and the data from its standard input, so a password or a token is never on a command line. `HvCty::FindCountryFast()`: the country of thousands of calls in milliseconds, same answer as `FilndDbPfx()`. Settings in `settings/ms_clublog_dxcc`.
* `MSHV_*.pro` — `hvclublogdxcc.h/.cpp` added to every build.
* `packaging/i18n/ic8tem_strings.py`, `src/HvTranslations/ic8tem_*` — 43 new strings in 15 languages.
* Not in MSHV-IC8TEM: the watchdog of the sound card audio (V5) and the new default rows added once to the user lists (V7) go to NBMODES-IC8TEM (IC8TEM, 2026-12-02).

## 2026-12-02 — ic8tem.40 — RR73 not copied in Multi Answer, uploads without silent loss
* `src/HvTxW/hvmultianswermodw.*` — list of the stations logged automatically in the last 10 periods (cleared on band or mode change). One of them that sends again `R+rpt` or `RRR` (it did not copy the RR73) is put back as a new candidate with id 3 (RR73), passing the dupe filter, the "no queue" limit and the dupe dialog; at the end of that TX it is not logged again. A double click on the call removes it from the list (new QSO wanted by the operator).
* `src/HvTxW/HvRadioNetW/radionetw.*` — Club Log, QRZ Logbook and eQSL upload queues: `MAXUPLOAUD` 10 → 60; when full the queue is compacted (records already sent removed); a QSO that still does not fit is written in `log/mshvlog_<service>_error.adi` with a warning (it was dropped in silence). QRZ and eQSL: QSOs not uploaded (no connection, error, no answer) are written in `mshvlog_qrz_error.adi` / `mshvlog_eqsl_error.adi` (they were lost). Answer timeout 2.5 → 4 s; with no answer the socket is aborted, so a late answer is not taken for the next QSO. Club Log on connection error wrote one empty record more (`cl_pos_ul_writ` → `cl_pos_ul_writ-1`).
* `packaging/i18n/ic8tem_strings.py`, `src/HvTranslations/ic8tem_*` — 1 new string in 15 languages.

## 2026-12-03 — ic8tem.41 — drift recovery, clock, log copies, WAV files, rotator, crash report, settings file, decoder regression
* `src/HvDecoderMs/hvftdrift_ic8tem.h` (new), `decoderft8.cpp`, `decoderft4.cpp`, `decoderms.*` — **FT8/FT4 drift recovery**, method of MadModem by IZ6NNH (`Ft8RxDecoder::recoverDriftingSignal`), written again for MSHV: from 144 MHz, once per period, in the decoder thread that holds the RX frequency, when the DX (or with no DX call any station within 35 Hz of the RX frequency) was not decoded by any thread: 1 kHz complex baseband, normalized matched-filter energy of every sync tone, lines of start × frequency × drift (FT8 26 starts, 0.25 Hz/s steps; FT4 35 starts, 0.5 Hz/s; up to ±2 Hz/s), thresholds 1.15 / 1.0, the weakest block ≥ 0.80, better than no drift; the 3 best lines: analytic signal × exp(−iπ·drift·t²) and the normal decoder (FT8 `ft8b`, FT4 a narrow pass of `ft4_decode`), only LDPC + CRC valid and not shown already; **d** in the AP column; the DX drift is followed for 60 s (also around where it was last decoded). Decode › *FT8 And FT4 Drift Recovery (144 MHz And Up, MadModem Method)*, on by default, `def_ft_drift`. Tests (tools/nn/ft8/mkft8r.cpp now makes drifting FT8/FT4 signals): FT8 −12…−14 dB with −1.5…+1.25 Hz/s decoded only with the recovery, FT4 −14 dB −2 Hz/s too; 200 FT8 recordings at 144 MHz identical with and without (no extra decode), +12 % decoding time; nothing at 50 MHz.
* `src/main_ms.*`, `src/ic8tem_station_tools.h` (new) — Options › **Clock, Log Copies, WAV Files And Rotator**: SNTP clock check (pool.ntp.org, time.google.com, time.cloudflare.com, time.windows.com) at start and every hour (`def_clock_chk`), result next to the CPU meter, warning once beyond ±0.5 s, median DT of the last 60 FT8/FT4 decodes when no NTP server answers; **daily copy of the log** (`log/daily/yyyy-MM-dd`, last 14, `def_log_daily`); **old RX WAV files** deleted after 30/14/7/3 days (never by default, `def_wav_keep`), 60 s after start and every 6 hours.
* `src/HvTxW/HvLogW/hvlogw.cpp` — the full save of the log (`SaveEDI`) goes through `QSaveFile` (temporary file, then replaced): a stop while writing leaves the old log whole; if the replace fails the log is written in place as before; `fsave_busy` released also when the file cannot be opened.
* `src/HvTxW/ic8tem_rotator.h` (new), `hvtxw.*`, `main_ms.cpp` — **antenna rotator through PstRotator**: TURN button next to the azimuth, DX azimuth or meteor scatter hot spot plus an offset, N1MM+ rotor packets (port 12040) or PstRotator UDP Control (port 12000), optionally at the start of TX to a new DX; `settings/ms_rotator.ini`.
* `src/ic8tem_crash.h` (new), `main.cpp` — **crash report** in `CrashReports` (Windows: minidump + text with exception and module offset; Linux/macOS: signal and call stack) with the version and the last 48 operations (TX on/off, mode, file opened, Qt warnings...); at the next start MSHV says where it is (last 10 kept).
* `src/main_ms.cpp`, `src/ic8tem_station_tools.h`, `main.cpp` — File › **Export Settings To A File** / **Import Settings From A File** (`.mshvset`: the `settings` folder without `resources`); the import is staged in `settings_import_pending` and applied at the next start, before the settings are read, the previous ones copied to `settings_backup_<time>`; paths with `..` refused.
* `.github/workflows/build-all.yml`, `tools/regression/` (new), `tools/nn/harness/nnrun.cpp` — **decoder regression** in the Linux x86_64 build: the recordings of ic8tem/MadModem-test-recordings decoded with the decoders just built; fewer decodes than `tools/regression/baseline.txt` (more than 1 %) fail the build, so no release. The harness reads any WAV chunk layout and decodes FT4 and MSK144 too.
* `packaging/i18n/ic8tem_strings.py`, `src/HvTranslations/ic8tem_*` — 53 new strings in 15 languages.

## 2026-12-23 — ic8tem.43 — Slovenian, Arch Linux package
* `src/HvTranslations/mshv_slsi.*`, `ic8tem_slsi.*`, `src/config_str_sk.h`, `src/main_ms.cpp`, `src/main_ms.qrc`, `*.pro`, `packaging/i18n/*` — Slovenian (17th language).
* `packaging/linux/make_arch.sh`, `.github/workflows/build-all.yml` — Arch Linux package (.pkg.tar.zst, x86_64 and aarch64) from the .deb.
* `src/HvUpdate/mshv_updater.cpp` — the updater knows the .pkg.tar.zst (pacman through pkexec).
* `.github/workflows/archivio-apt.yml` — signed APT archive (branch `apt`).

## 2026-12-22 — ic8tem.42 — crash of the FT8 drift recovery, Q65 Pileup list of more than 41 callers
* `src/HvDecoderMs/decoderft8.cpp`, `decoderft4.cpp`, `hvftdrift_ic8tem.h` — fix of the crash 0xC0000005 of ic8tem.41 (two crash reports of 2026-12-21, both just after a mode change, in a decoder thread): MSHV gives the FT8 decoder up to 16 s of audio (192000 samples, `static_dat_max`) and the drift recovery wrote its corrected copy (182600 samples) up to the length given, so up to 9400 samples past its end. Only from 144 MHz with the drift recovery on, in the decoder of the RX frequency, when the DX was not decoded and a drifting candidate was found. The drift pass now uses at most 182600 samples (the period and its margin, as `ft8b()`; the copies of the other decoder threads hold 184000) and `Dechirp()` writes into a vector that it never passes. AddressSanitizer: ic8tem.41 heap-buffer-overflow (WRITE of size 8) in `TryDriftFt8`, ic8tem.42 none; 6 drifting signals (±1.2…2.0 Hz/s, −12…−14 dB) decoded 6/6 with 15 and with 16 s of audio, 0/6 without the drift recovery.
* `src/HvMsPlayer/libsound/HvGenQ65/q65_subs.cpp` — fix: `Q65_FULLAPLIST_SIZE` 411 → 511. ic8tem.36 raised the Pileup list to 50 callers plus the DX call (`MAX_NCW` 511) but left the limit of the a priori list decoder at 411, so with more than 41 callers the whole list (420–510 codewords) was refused (`Q65_DECODE_INVPARAMS`) and no caller was decoded with it, without any message. Weak Q65A-60 signals (−26…−28 dB, with and without bit 78) of a caller in a list of 50: ic8tem.41 3/6 (as with no list), ic8tem.42 6/6; with 40 callers 6/6 both.
* `src/HvTxW/hvlocsrc.*`, `hvtxw.cpp` — locator lookup: the decodes bring the T/R period to the RX cache; with 60 or 120 s periods and no call typed, the calls heard were dropped after 10 minutes instead of 20 periods.
* Checked again, unchanged: locator lookup sources and messages, TX restart when the TO RADIO call is decoded again (.28); Q65 Pileup window, list under mutex, bit 78 (.34); faster Q65 decoders (.36: the symbol windows stay within the audio up to 120 s, averaging arrays).
* `tools/regression/decoder_regression.sh`, `baseline.txt`, `mkq65r.cpp` (new), `tools/nn/harness/nnrun.cpp` (`PAD`, `CONT`) — two sets made in the CI with the MSHV generators (fixed seeds): `ft8_drift144`, 6 drifting FT8 signals decoded at 144 MHz with the drift recovery on and 16 s of audio, with the FT8/FT4 decoders under AddressSanitizer when the compiler and the kernel allow it; `q65_pileup50`, 6 weak Q65A-60 signals of a caller in a Pileup list of 50 callers. A harness that stops is a failure too. Both faults of ic8tem.41 would have stopped its release.
* `.github/workflows/build-all.yml` — macOS Intel without Homebrew: Homebrew made macOS Intel a Tier 3 platform; qt@5, portaudio and fftw still have Intel bottles (Sonoma), but 18 of their dependencies are compiled from source (cmake, python@3.15, openssl@4, glib...) and the job of ic8tem.42 failed after 45 minutes (python@3.15, `brew link`). Now the official Qt 5.15.2 for macOS x86_64 (aqtinstall) and PortAudio 19.7.0 + FFTW 3.3.10 compiled in the job (checksums checked) with `MACOSX_DEPLOYMENT_TARGET=10.13`, in `/usr/local` as before: 6 minutes; the package runs on macOS 10.13 and up (the Homebrew bottles needed macOS 14). Apple Silicon unchanged (Homebrew). The Intel files of ic8tem.42 come from the same sources built by this job alone.
* `.github/workflows/publish-run.yml` — optional `extra_run_id`: the artifacts of a second run are added to the release (same names replace), SHA256SUMS and release text made again.
