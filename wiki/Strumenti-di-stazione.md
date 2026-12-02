# Orologio, copie del log, file WAV, impostazioni su file, rapporto degli arresti

Dalla versione .41. **Dove:** *Options* › **Clock, Log Copies, WAV Files And Rotator** e menu *File*.

## Controllo dell'orologio

* **Check The Clock (NTP) At Start And Every Hour** (acceso di serie): all'avvio e ogni ora l'orologio del PC viene confrontato con un server NTP (pool.ntp.org, time.google.com, time.cloudflare.com, time.windows.com).
* Il risultato è accanto al misuratore della CPU: per esempio *Clock +0.12 s* (il PC è avanti di 0,12 s). **Verde** entro 0,2 s, **arancione** entro 0,5 s, **rosso** oltre, con un avviso una volta sola: FT8, FT4, MSK144 e Q65 vogliono l'orologio giusto entro mezzo secondo.
* Se nessun server risponde (porta UDP 123 chiusa) compare *no NTP* e, come indizio, la **mediana del DT** delle ultime decodifiche FT8/FT4.
* Un clic sulla scritta, o **Check The Clock Now**, ripete il controllo. Su Windows *Options › Time Synchronization* apre la sincronizzazione di Windows.

## Log al sicuro

* Il salvataggio completo del log passa per un file temporaneo che sostituisce il log solo quando è scritto tutto: se il programma o il PC si fermano a metà, il log resta quello di prima.
* **Daily Copy Of The Log (Last 14 Days)** (acceso di serie): una copia al giorno di `mshvlog.edim` e `mshvlog.adi` in `log/daily/aaaa-mm-gg`, si tengono le ultime 14. Il backup a mano del menu del log resta come prima.

## File WAV di ricezione

**Delete The RX WAV Files Older Than**: mai (di serie), 30, 14, 7 o 3 giorni. La pulizia della cartella `RxWavs` avviene un minuto dopo l'avvio e poi ogni 6 ore.

## Impostazioni su file (nuovo PC, altra installazione)

* *File* › **Export Settings To A File**: un file `.mshvset` con tutta la cartella `settings` (il log no: si copia la cartella `log` o si esporta in ADIF).
* *File* › **Import Settings From A File**: le impostazioni vengono usate **al prossimo avvio** di MSHV; quelle di prima restano nella cartella `settings_backup_<data_ora>`.

## Rapporto degli arresti

Se MSHV si chiude per un errore, nella cartella **CrashReports** resta un rapporto con la versione, il sistema e le ultime operazioni (TX, modo, file aperti, avvisi di Qt); su Windows anche un *minidump* per il debugger. Al successivo avvio MSHV dice dove si trova: si può mandare a IC8TEM con due parole su cosa si stava facendo. Si tengono gli ultimi 10.
