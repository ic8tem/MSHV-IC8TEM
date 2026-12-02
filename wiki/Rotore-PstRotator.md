# Rotore d'antenna con PstRotator

Dalla versione .41. **Dove:** *Options* › *Clock, Log Copies, WAV Files And Rotator* › **Antenna Rotator (PstRotator)**.

MSHV manda l'azimut a [PstRotator](https://www.qsl.net/yo3dmu/) (YO3DMU) via UDP. In PstRotator va acceso lo stesso protocollo:

* **N1MM+** (di serie): in PstRotator *Communication › N1MM+ Rotor*, porta UDP **12040**. Il nome del rotore è facoltativo.
* **PstRotator UDP Control**: porta UDP **12000**, pacchetti `<PST><AZIMUTH>85</AZIMUTH></PST>`.

Impostazioni:

* **Use the rotator**: compare il pulsante **TURN** accanto all'azimut nella finestra di trasmissione; un clic gira l'antenna.
* **Turn towards**: azimut del DX (dal suo locatore) oppure **hot spot meteor scatter** (il valore *Hot* mostrato accanto).
* **Extra offset**: gradi da aggiungere (per esempio per puntare un po' fuori asse nel meteor scatter).
* **Turn when transmitting to a new DX**: gira da solo quando inizia la trasmissione verso un DX diverso dal precedente.
* Indirizzo di PstRotator: 127.0.0.1 se è sullo stesso PC.
