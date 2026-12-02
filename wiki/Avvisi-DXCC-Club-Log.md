# Avvisi DXCC con Club Log

Dalla versione successiva alla .38. Idea di VU2CPL (Manoj Kumar R) nel suo JTDX-VU; il codice di MSHV-IC8TEM è nuovo.

**Dove:** *Options › Network Configuration*, riquadro **Club Log**, pulsante **Club Log DXCC Status And Alerts ...**

## Stato DXCC da Club Log

Con **Download my Club Log log every day** MSHV-IC8TEM scarica una volta al giorno il vostro log da Club Log (tutti i QSO che ci avete caricato, anche quelli fatti con altri programmi) e lo tiene in `log/clublog_dxcc.adi`, che rilegge all'avvio anche senza rete. **Download Now** lo scarica subito.

Usa l'email, la password e il nominativo già scritti per il caricamento in tempo reale su Club Log, nello stesso riquadro. Come password conviene una **Application Password** di Club Log (*Settings › App Passwords* sul sito di Club Log), che vale solo per i programmi e non per entrare nel sito.

Ai QSO di Club Log si aggiungono quelli del log di MSHV-IC8TEM, che vengono riletti a ogni QSO registrato e ogni 10 minuti.

## Avvisi

Una stazione decodificata in diretta fa scattare un avviso se il suo DXCC è:

* **ATNO**: mai collegato;
* **New band**: collegato, ma non su questa banda;
* **New mode**: mai collegato in questo gruppo di modi su nessuna banda: CW, fonia o dati (FT8, FT4, MSK144, JT65, Q65 e gli altri modi digitali sono tutti "dati").

Gli avvisi possono arrivare:

* come **notifica sul desktop** (Centro notifiche su macOS, `notify-send` su Linux, messaggio dall'area di notifica su Windows);
* come messaggio **Telegram**: serve un vostro bot (lo crea @BotFather, che vi dà il *bot token*) e l'ID della vostra chat con il bot (*Chat ID*). Il token resta nella cartella delle impostazioni di MSHV-IC8TEM (`settings/ms_clublog_dxcc`).

**Send test** manda una prova. Lo stesso nominativo sulla stessa banda e nello stesso gruppo di modi non viene ripetuto prima del tempo scelto (15 minuti di serie), e non partono più di 10 avvisi in 5 minuti, per esempio quando si comincia con un log vuoto.

Per QO-100 conta la banda di salita (13cm), come nel log ([[LoTW]]). La Sicilia (IT9), le isole africane italiane (IG9, IH9) e le altre zone che valgono solo per il WAE (per esempio le Shetland, GM/s) contano come il loro DXCC (Italia, Scozia). La Sardegna (IS0) resta un DXCC a sé, come per l'ARRL.
