# Recupero del drift FT8 e FT4

Dalla versione .41. Metodo di **Lucian-Ioan Papadopol, IZ6NNH**, nel suo [MadModem](https://gh.hhj520.top/l-papadopol/MM), riscritto per i decodificatori di MSHV. Grazie a IZ6NNH per l'idea.

**Dove:** menu *Decode* › **FT8 And FT4 Drift Recovery (144 MHz And Up, MadModem Method)**, acceso di serie.

## A cosa serve

In VHF e oltre capita che una stazione trasmetta con la frequenza che scivola durante la trasmissione (oscillatore che si scalda, transverter senza riferimento): il segnale disegna una riga inclinata sul waterfall e il decodificatore normale, che si aspetta toni fermi, non lo decodifica anche se è forte.

## Come funziona

* Lavora solo **da 144 MHz in su** (frequenza letta dal CAT o della banda scelta) e una volta per periodo, dopo la decodifica normale.
* Parte solo se il **DX** (il nominativo in TO RADIO) **non è stato decodificato**; senza un DX, se non è stata decodificata nessuna stazione entro 35 Hz dalla frequenza di ricezione.
* Cerca i toni di sincronismo lungo righe inclinate (inizio, frequenza, deriva fino a ±2 Hz/s) attorno alla frequenza di ricezione, corregge l'audio per le 3 righe migliori e lo ridà al **decodificatore normale**: viene mostrato solo quello che supera LDPC e CRC, come ogni altra decodifica.
* Una decodifica trovata così ha la lettera **d** nella colonna AP (per esempio `0d`).
* Se il DX è stato recuperato, per 60 secondi la ricerca segue la sua frequenza e la sua deriva.

## Prove

Con segnali simulati: FT8 da −12 a −14 dB con deriva da −1,5 a +1,25 Hz/s decodificati solo con il recupero; FT4 a −14 dB con −2 Hz/s anche. Su 200 registrazioni FT8 senza deriva nessuna decodifica in più (nessuna falsa) e il tempo di decodifica cresce del 12% circa. Sotto i 144 MHz non fa niente.
