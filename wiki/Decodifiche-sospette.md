# Decodifiche sospette (rete neurale)

Dalla **2.76.7-ic8tem.38**, in **JT65 con Deep Search**, le decodifiche che potrebbero essere false hanno un **pallino arancione con il punto interrogativo** a destra del messaggio, in tutte e due le liste delle decodifiche. Passando il mouse sul messaggio compare il motivo:

* *Suspicious decode (low Deep Search quality): it may be false*: la qualità Deep Search è sotto 5. È lo stesso criterio del `?` che MSHV mette da sempre nella colonna *Flags* (per esempio `d13?`), ma quella colonna è nascosta quando si usano due liste delle decodifiche.
* *Suspicious decode (neural network): it may be false*: la qualità è 5 o più, ma una piccola rete neurale giudica la decodifica falsa.

La decodifica **non viene tolta**: resta nella lista, in ALL.TXT, nel log e dove andava prima. Il segno è solo un avviso.

Si accende e si spegne da **Decode › Mark Suspicious Decodes (Neural Network)** (acceso di serie). Il segno viene messo al momento della decodifica: cambiando l'impostazione, le righe già presenti restano come sono.

## Cosa guarda la rete

La rete è calcolata dentro MSHV, senza librerie esterne: 14 ingressi, 30 neuroni nascosti, un'uscita (probabilità che la decodifica sia falsa). Gli ingressi sono:

* la qualità Deep Search e i due punteggi migliori dell'elenco (il messaggio scelto e il secondo);
* il sincronismo del candidato, anche quando è il candidato "forzato" sulla frequenza RX, senza sincronismo;
* SNR, DT, distanza dalla frequenza RX;
* la dimensione dell'elenco Deep Search, lo smoothing usato, se il messaggio contiene il nominativo in *TO RADIO*, se il segnale è invertito (OOO).

Nelle prove la rete ha imparato soprattutto questo: una decodifica di qualità 5-9 dal candidato forzato, in particolare con DT negativo, di solito è falsa. Un DT negativo può però venire anche dall'orologio del PC indietro: in quel caso il segno può comparire su decodifiche vere.

## Come è stata addestrata

Con registrazioni JT65B di 60 secondi fatte con il generatore di MSHV e rumore gaussiano, decodificate dal motore di MSHV con Deep Search e aggressività di serie (95):

* solo rumore;
* altre stazioni con nominativi che non sono nell'elenco;
* portanti (birdie) vicino alla frequenza RX;
* messaggi dell'elenco (`IC8TEM nominativo locatore`, `CQ nominativo locatore`, messaggi con il nominativo in *TO RADIO*) da −31 a −24 dB, con fading lento, anche esattamente sulla frequenza RX e con il ritardo EME (DT +2,5 s);
* elenchi Deep Search da 3000, 5000 e 15000 nominativi.

In tutto 2450 registrazioni e 924 decodifiche Deep Search visibili (298 false, 626 vere). La soglia della rete è scelta in validazione incrociata in modo che la rete **non aggiunga segni sulle decodifiche vere**. I programmi usati sono nella cartella [`tools/nn`](https://github.com/ic8tem/MSHV-IC8TEM/tree/main/tools/nn) del repository.

## Risultati

Prova finale su registrazioni nuove, mai usate per l'addestramento (460 registrazioni, elenco da 15000 nominativi):

| | Decodifiche false segnalate | Decodifiche vere segnalate |
|---|---|---|
| `?` di MSHV (qualità sotto 5) | 76 su 84 (90%) | 9 su 133 (6,8%) |
| Pallino arancione (qualità sotto 5 **o** rete) | **81 su 84 (96%)** | 9 su 133 (6,8%) |

Le decodifiche sono le stesse della .37: cambia solo il segno.

## Perché solo JT65 Deep Search

Nelle stesse prove le decodifiche false negli altri modi erano rarissime e già segnalate:

* **FT8**: nessuna decodifica falsa in 382 periodi di solo rumore con l'AP acceso; in 100 periodi con 25-45 segnali ciascuno, 3 false, tutte già con il `?`.
* **Q65**: nessuna decodifica falsa in 260 periodi di solo rumore, 240 dei quali con l'averaging acceso.

Non c'era quindi niente da insegnare a una rete.

### FT8 in banda affollata

È stata provata anche una rete per trovare più segnali FT8 in banda affollata. Le misure hanno mostrato che il decodificatore li trova già: provando molte più posizioni (soglia di sincronismo da 1,33 a 1,15) le decodifiche passano da 3052 a 3054 su 3508 segnali, con il 71% di tempo in più; con 55-80 segnali, fading e portanti, 2184 contro 2183. I segnali persi sono sotto i −20 dB o coperti da una stazione più forte entro 25 Hz. Per questo quella rete non è stata inserita.
