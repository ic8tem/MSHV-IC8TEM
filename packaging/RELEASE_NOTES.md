**MSHV-IC8TEM** — modified version of MSHV 2.76.7 by LZ2HV, with additions by IC8TEM.
Not the official MSHV: please report problems with this version to IC8TEM.

**ic8tem.38:** **Suspicious decodes in JT65 with Deep Search**: an **orange circle with a question mark** at the right of the message, in both decode lists, marks a decode that may be false (the decode is kept; hover over the message for the reason) · the mark appears when the Deep Search quality is below 5 (the usual `?` of the Flags column, hidden with two decode lists) or when a **small neural network** computed inside MSHV judges the decode false · final test on simulated recordings never seen by the network: false decodes marked 81/84 (96%; with the `?` alone 76/84, 90%), true decodes marked 9/133, as with the `?` alone · Decode › **Mark Suspicious Decodes (Neural Network)** (on by default) · decodes identical to .37 in every mode · FT8 and Q65 unchanged: in the tests their false decodes were very rare and already marked.

**ic8tem.37:** **Mouse wheel on the frequency box** of the main window: a notch up or down changes the frequency by 1 kHz (the Hz stay), anywhere on the box, also over the mode and **F** · the number changes at once and the radio gets a single command 150 ms after the last notch (three quick notches = one command) · nothing happens while transmitting; with no radio only the frequency of the program changes; a frequency being typed is dropped · with Doppler tracking on, the wheel moves the sked frequency, like a frequency typed in the box.

**ic8tem.36:** **Q65 decoding as in WSJT-X 3.3.0-beta8**: the symbol spectra cover the whole T/R period, so the last symbols of a delayed signal (EME delay) are no longer lost (Q65-60A with 2.5–3.5 s delay at −31 dB: 4/12 decodes, .35: 1/12) · **signals early by 0.8 s or more** (Q65-30) are decoded again: 12/12 at −22 dB (.35: none, every symbol was moved by one place) · **Q65 Pileup**: **50 callers** (were 40), when the list is full the caller heard least recently leaves it, a priori list up to 511 messages · with a DX call ending in **/R or /P** the a priori list also has the messages with the call in brackets (`<IC8TEM> DL3WDG/R RR73`: 3/3, .35: 1/3) · fix: since .34 the a priori list of the DX call held 205 copies of the same message · **faster decoders, same decodes**: the Windows 64-bit build is compiled with more optimization (-O3): FT8 decoding about a quarter faster, Q65 and MSK144 5–10%; after Q65 about 68 MB less RAM · FT8, FT4, MSK144 and JT65B decodes identical to .35.

**ic8tem.35:** Rig Control: after trying a network or Hamlib radio, the normal serial radio (e.g. **Icom IC-9700**) starts clean: the red message of the previous radio (e.g. "Hamlib: COM3 115200: Access denied") no longer stays, the PTT test follows the port, and MSHV reopens the port shown in Port by itself (before, choosing the same port again did not reopen it) · the **Txing** bar is **grey while receiving** and red only while transmitting (green looked like a transmission); the rest of the bar has the colour of the buttons again (it was black).

**ic8tem.34:** **Q65 Pileup** (WSJT-X 2.7 / 3.2) for EME pileups with many weak callers: Mode › Q65 › **Q65 Pileup**, or **right-click on a Q65 mode button** · window **Q65 Pileup - Callers** with the last 40 callers (24 hours): frequency, call, locator, **Moon elevation** at the caller's locator, age; **click = answer with Tx3** (call, your call, R, locator), Ctrl+click = remove · the list feeds the a priori decoding; callers with the Moon more than 5° below the horizon and stations already logged leave it · **`#`** (WSJT-X 3.2): a decode marked `Q0#` comes from a station that copied your previous transmission; in the Pileup activity MSHV sends the same mark to the station you are working when it decoded it in the period just ended · flagged messages are now decoded also with the callers list (8/8 down to −28 dB in the tests, MSHV .33: 0/8 at −28 dB).

**ic8tem.33:** **Calls that heard me (PSKReporter) on every band**, 135 kHz to 248 GHz (HF, VHF, UHF, microwaves): fix — on 70 MHz (the band MSHV starts with) the underline did not start after a restart until a band change · a report without frequency, or with a frequency in no band (programs that send it in 4 bytes cannot go above 4.29 GHz: 5.7, 10, 24 GHz…), counts for the band you were transmitting on at that time · a report on a transverter IF (28, 144, 432, 1296, 2320 MHz) while you transmit on another band counts for both · the answers are added together (PSKReporter gives only the last 100 records), so on a busy HF band nobody is lost before 35 minutes.

**ic8tem.32:** **Calls that heard me (PSKReporter)**: in the decode lists the calls of the stations that received you on the band in use in the last 30 minutes, according to PSKReporter, are **underlined in fluorescent yellow** · Options → Text Highlight → *PSKReporter*: on/off (on by default), underline color, status (how many stations, time of the last update) · PSKReporter is asked about one minute after the start, then every 5 minutes only while you transmit · idea from WsjtxUtils.Searchlight by KC3PIB.

**ic8tem.31:** **Automatic update with several installations** (for example one per radio): every installation now updates **its own folder** — before, the Windows installer always updated `C:\MSHV-IC8TEM-NEW`, so a second installation in another folder was never updated · MSHV starts again with the same command line (`--inst-name=` kept) · two installations running together no longer share the download folder · the installer gives the shortcuts of a second folder their own name ("MSHV-IC8TEM (folder)") and never copies the settings of one installation into another. **Up to ic8tem.30 a second installation outside `C:\MSHV-IC8TEM-NEW` must be brought to ic8tem.31 by hand once.**

**ic8tem.30:** **Icom IC-7300 / IC-7610 / IC-9700 (Hamlib)**: fix — on a PC without Hamlib installed the radio stayed at "Hamlib: cannot load libhamlib-4.dll ... The specified module could not be found" (Windows did not find `libusb-1.0.dll`, which is next to `libhamlib-4.dll` in the `hamlib` folder); every Windows build now checks that its Hamlib library loads.

**ic8tem.29:** **Power & SWR with the MSHV CAT (no Hamlib)**: fix — the Yaesu, Kenwood and Elecraft radios of the list were never recognised (the name was compared with the maker in front, and the Elecraft rig type was not set), so the window stayed "not available" · new: Yaesu **FT-450, FT-450D, FTDX-9000**; Kenwood **TS-890S** (power, Po in W, SWR, ALC), **TS-990S** (power, SWR, ALC), **TS-870S** (power, SWR or ALC), **TS-850, TS-690S, TS-450S** (SWR or ALC); **PowerSDR** and **Thetis** (power, Po, SWR); to be tried: BG2FX FX-4CR, Hilberling PT-8000A, SDR Console · Po is read while transmitting also with PTT on RTS/DTR.

**ic8tem.28:** **Locator lookup** — when the call in TO RADIO is neither in the clicked message nor in the MSHV database, the locator comes from the decodes of the last 20 periods (what the station itself sent), then from **CALL3.TXT** (WSJT-X Improved), **CALL3.TXT EME** (W7GJ) and **grid_data.bin** (JTDX), downloaded and refreshed every 14 days, then **online** (G7VRD); the label next to LOCATOR shows the source (`RX:FM05`, `C3:`, `EME:`, `JTDX:`, `WEB:`), its tooltip every source; settings in Network Configuration › Page 4 · **TO RADIO Call Decoded Again Sets Auto Is On** (Decode Lists Options, off by default): TX starts again when the station in TO RADIO is decoded again (at most 3 times per call, not with the SWR block) · **IC-7610 and IC-9700**: Power & SWR checked with the MSHV CAT (USB and LAN), new **Icom IC-7610 (Hamlib)** and **Icom IC-9700 (Hamlib)** in Rig Control (Windows); IC-9700 full scale by band (100/75/10 W).

**ic8tem.27:** **Decode list**: the columns can be made narrower or wider by dragging their border in the header (double click on the border: fit to the text) — useful with big fonts; the widths are saved, follow the font size and are the same in both lists; *Default Column Widths* in the decode list menu restores the automatic ones · a **dashed line** with the UTC time for each period decoded with no decodes (all modes, also MSK144 real-time decoding); *Dashed Line For Periods With No Decodes* turns it off.

**ic8tem.26:** fix: **Icom IC-7300 (Hamlib)** and **Icom LAN** — after the first command to the radio (band button, **F**, mode change or TX) MSHV stopped reading the frequency and the mode, so it kept showing the frequency read at connection while the radio was elsewhere. Now they are read all the time, as with the other radios, and MSHV follows the changes made on the radio.

**ic8tem.25:** **Power & SWR** window much smaller: it takes the size of the open tab — the Power and SWR tab is only as big as its content (before, it was as big as the Settings tab); Settings and CAT Log enlarge it when opened, and back on the first tab it shrinks again · shorter protection text (*Stop TX if SWR > 2.5 for 1.0 s*) · the red SWR block message spans the full width under the two boxes.

**ic8tem.24:** Icom IC-7300 (Hamlib) fixed: after the port was reopened (at start, or changing Port or Baud Rate) the status was green but every CAT command was dropped (no frequency reading, band buttons and **F** did not tune the radio, no Power & SWR). The frequency is now read at once on connection and written in the CAT Log. When the port cannot be opened, the red status shows the real Hamlib error in one line (not the truncated debug history) and what to check; no reopen when Port and Baud Rate did not change, one retry.

**ic8tem.23:** MSK144 (Decode menu, off by default): **Noise Blanker** for impulsive noise — NR0V NB2 style (recommended) or DL2FW linear prediction; pings are never blanked — and **Carrier Notch (ZAP)** for steady carriers and birdies (10 Hz notches, never on a continuous MSK signal).

**ic8tem.22:** Text Highlight — new **pink** color for calls already in the log but worked on other bands or modes · **New grids only** (ON): the grid color marks the grids not yet worked instead of the worked ones · faster QSO B4 lists with very big logs.

**ic8tem.21:** Log › Menu › **Find And Delete Duplicate QSOs**: same callsign, band and mode, with the same start time, within N minutes or on the same UTC day; the most complete QSO of each group is kept, the others are selected and deleted after confirmation · faster deletion of many QSOs.

**ic8tem.20:** Windows installer: new folder **C:\MSHV-IC8TEM-NEW** (settings and logs copied from the old one) ·  Power & SWR also with the MSHV CAT of **Yaesu** (FT-991/991A, FT-DX10, FT-710, FT-DX101, FT-891, FT-DX1200, FT-DX3000, FT-DX5000, FT-950, FT-2000, FTX-1), **Kenwood** (TS-2000, TS-590S, TS-590SG, TS-480) and **Elecraft K3/K3S/KX3/KX2** (rig "K3/KX3"): RF power and Po/SWR/ALC; commands and meter scales as in Hamlib · new radio **Elecraft K4** (K4/K4D/K4HD): Po, SWR and ALC in one reading (`TM;`) · **TCI** (drive; tx_power and tx_swr sent by the radio) and **FlexRadio 6xxx** (rfpower, FWDPWR/SWR meters) in the Power & SWR window.

**ic8tem.19:** Icom IC-7300 (Hamlib): uses the normal **Port** and **Baud Rate** of Rig Control (Hamlib opens the COM port itself and reconnects when they change); MSHV no longer freezes while Hamlib waits for the radio; long Hamlib errors go to the CAT Log.

**ic8tem.18:** fix: the radio **Icom IC-7300 (Hamlib)** was missing from the Rig Control list in the Windows packages of ic8tem.17 · the "Txing" bar fills from left to right as the T/R period goes by (green receiving, red transmitting).

**ic8tem.17:** new radio **Icom IC-7300 (Hamlib)** (Windows): the IC-7300 driven by the Hamlib library — frequency, mode, PTT, RF power and Po/SWR/ALC in the Power & SWR window. Rig Control › Network: Server = COM port, Port = baud rate. · JT65 Deep Search: the calls heard in the last 24 hours (any mode) come first in the list of 15000 calls taken from the database (CALL3.TXT).

**ic8tem.16:** fix: Power & SWR now works with the Icom radios on USB (IC-7300, IC-7610...) through the MSHV CAT: power setting and Po/SWR/ALC meters (the window said "not available" with CAT ON) · Icom (USB and LAN): frequency and mode answers are no longer lost when they arrive late (MSHV kept showing an old frequency over LAN) · CAT Log shows every CI-V frame (frequency, mode, PTT) and, with Icom LAN, how much TX audio reached the radio.

**ic8tem.15:** Power & SWR — own connection, also without the MSHV CAT: Hamlib rigctld (any radio) or Icom CI-V on its own serial port (Settings › Connection).

**ic8tem.14:** no limit on the number of QSOs in the Log (the 50000 QSOs warning is gone).

**ic8tem.13:** Unlock TX Slots ON by default (older settings start unlocked; untick it for the original limits) · release page without the download table, links only to github.com.

**ic8tem.12:** Power & SWR — CAT Log tab (CI-V frames sent and received, decoded), Read now, rig/CAT status; fix: window could stay "not available" when the CAT started first.

**ic8tem.11:** new packages — rpm ARM64, Alpine Linux (musl) x86_64 and ARM64, macOS zip.

**ic8tem.10: Power & SWR window** (Options › View Power and SWR) — RF power, Po/SWR/ALC meters, per-band memory, SWR protection. Icom USB and LAN.

**ic8tem.9:** MSK144-WB — a double click in the MSK144-WB list (wideband MSK144/FSK441 decoder) sets MSHV: mode, QSY, his call, period and TX. In Network Configuration, UDP Broadcast Settings: server 127.0.0.1, port 2237.

**ic8tem.8:** Icom LAN — one entry for all radios (model detected automatically), CI-V and audio UDP ports can be set.

**ic8tem.7:** macOS start-up fixed (a library was missing from the app).

**ic8tem.6: automatic updates** — every 6 hours MSHV checks GitHub and installs new versions with one click (Help › Check for Updates). From the next version on, updates arrive by themselves.

**ic8tem.5:** LoTW list downloaded directly from ARRL (button, link https://lotw.arrl.org/lotw-user-activity.csv) · Italian wiki.

**ic8tem.4: Icom LAN** — IC-7300MK2 (and IC-705, IC-9700, IC-7610, IC-905) controlled over the network with CAT and audio, no USB cable: Rig Control → *Icom IC-7300MK2 LAN*, Sound → *Icom LAN Input/Output*. Guide: docs/ICOM_LAN.md in the source.

**New:** Doppler tracking in *Astronomical Data* (Full Doppler, Own Echo, **CFOM**, On DX Echo, Call DX; Tx Shift ±999.999 MHz, rig set via CAT) · LoTW users list (*Network Configuration → Page 3*), black dot and *Show LoTW Users Only* filter · *Fictitious log reset* in the Log window · *Unlock TX Slots* (ON by default) · MSK144 Width (ping duration) column, optional · default mode buttons FT8, FT4, Q65B, Q65C, Q65A, MSK144, JT65B · fixes from VU2CPL (FFT pointers crash, Flex tuner keyed by Enter).


The Windows installer needs no administrator rights (it installs in `C:\MSHV-IC8TEM-NEW`; settings and logs of the previous folder `%LOCALAPPDATA%\Programs\MSHV-IC8TEM` are copied there once) and keeps your settings and logs when you update or uninstall; Windows SmartScreen may warn because the installer is not code-signed (*More info → Run anyway*). Installed Linux/macOS packages keep your data in `~/.local/share/MSHV-IC8TEM` (Linux) or `~/Library/Application Support/MSHV-IC8TEM` (macOS). The portable folders (zip / tar.gz) keep it inside the folder.

License: GNU GPL v3. MSHV © LZ2HV; WSJT algorithms © K1JT and the WSJT Development Group; macOS port code © VU2CPL; modifications © 2026 IC8TEM. `SHA256SUMS.txt` lists the checksums.

---
*Italiano:* versione modificata di MSHV 2.76.7 (LZ2HV) con Doppler tracking/CFOM via CAT, lista LoTW con pallino e filtro, annullamento fittizio del log, sblocco TX Slots (attivo di default). Scegli il file per il tuo sistema nella sezione Assets; la guida in italiano è `LEGGIMI_DOPPLER_IC8TEM.txt`.
