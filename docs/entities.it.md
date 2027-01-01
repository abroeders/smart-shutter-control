<!-- source: 6a158f7affca -->
# Entità {#entities}

I nomi seguono l'impostazione *Lingua* dell'integrazione (o la lingua di sistema di Home Assistant).

## Controller base {#base-controller}

![La pagina del dispositivo del controller base e le sue entità](images/ha-device-base.png)

| Entità | Cosa mostra o fa |
|---|---|
| sensor *Fattore sole* | potenza FV o illuminamento in % del suo valore appreso a cielo sereno per questa posizione del sole; attributi `source` (`learned`, `pv_peak`, `pv_peak_weather`, `lux_learned`, `lux_limit`, `weather`, `geometry`), `sun_source`, `weather`, `cloud_coverage` (%, dall'entità meteo, per la card), `lux`, `sun_azimuth`, `sun_elevation`, `learned_days` (giorni con dati per la posizione attuale del sole) e `learned_days_needed` (7: da quel momento `source` è `learned`) |
| sensor *Massimo previsto* | temperatura massima di oggi dalla previsione giornaliera dell'entità meteo; attributo `date` |
| binary_sensor *Soleggiato* | fattore sole sopra la soglia (con isteresi) |
| binary_sensor *Giornata calda* | la massima prevista di oggi raggiunge il limite base di giornata calda; attributi `forecast_max`, `limit` |
| binary_sensor *Fine settimana o festività* | oggi valgono gli orari del fine settimana; attributo `holiday` (il suo nome) |
| binary_sensor *Tempesta* | tempesta (vedi [Come funziona](how-it-works.md#storm)); attributi `source` (vento o raffica), `value`, `since`, `until`, `wind`, `gust` (km/h) |
| binary_sensor *Gelo* | gelo: nessun movimento automatico; attributo `since` |
| binary_sensor *Inverno* | modalità inverno attiva; attributi `mean_24h`, `mode` |
| binary_sensor *Assente* | acceso finché la casa è considerata vuota: nessuno in casa per il tempo *Assente dopo*, oppure vacanza; attributo `since` (da quando è assente; vuoto quando qualcuno è in casa). Nessuna classe di dispositivo, perché *Presenza* significherebbe il contrario |
| switch *Vacanza* | acceso: modalità vacanza. La casa è considerata vuota subito e gli orari del programma si spostano a caso ogni giorno. Solo tu o un'automazione lo accendete; l'integrazione non lo fa mai. Conservato dopo i riavvii |
| select *Modalità inverno* | *Auto* (secondo la media su 24 ore), *Acceso*, *Spento* |
| switch *Dormire di più (tutte le tapparelle)* | attiva o disattiva «dormire di più» per ogni tapparella |
| switch *Controllo automatico (tutte le tapparelle)* | spento: nessuna tapparella si muove da sola, **nemmeno in caso di tempesta**; l'azionamento manuale funziona ancora. Riacceso: ogni tapparella va subito alla posizione voluta. Gli interruttori *Automatico* delle singole tapparelle mantengono il loro stato |

## Ogni tapparella {#each-shutter}

![La pagina del dispositivo di una tapparella e le sue entità](images/ha-device.png)

| Entità | Cosa mostra o fa |
|---|---|
| cover *Tapparella* (una veneziana: *Veneziana*) | la posizione reale (calibrata); apri, chiudi, stop e imposta posizione agiscono come azione manuale. *In apertura*/*in chiusura* durante il movimento. Attributi `module_position`, `direction`, `calibrated`, `slit`, `physical_cover` (l'id entità della cover che muove). Una veneziana ha la classe di dispositivo *blind* e mostra la posizione di inclinazione quando la sua cover ne riporta una |
| number *Apertura* | l'apertura reale in %; impostandola la tapparella si sposta lì (manuale, ignora la posizione massima) |
| number *Posizione massima* | il controllo automatico non apre mai la tapparella oltre questo valore |
| number *Posizione minima* | il controllo automatico non chiude mai la tapparella oltre questo valore |
| number *Posizione di protezione dal caldo* | posizione durante la protezione dal caldo |
| number *Posizione antiabbagliamento* | posizione durante la protezione antiabbagliamento |
| number *Abbagliamento da* | fattore sole (%) da cui il sole è considerato forte per la protezione antiabbagliamento |
| switch *Controllo automatico* | spento: l'integrazione non muove questa tapparella; acceso: va subito alla posizione voluta |
| switch *Protezione dal caldo* | protezione dal caldo per questa tapparella |
| switch *Protezione antiabbagliamento* | protezione antiabbagliamento per questa tapparella (spenta per impostazione predefinita) |
| switch *Dormire di più* | resta chiusa nelle prossime fasi di fessura e di giorno; termina con un'azione manuale o a *Dormire di più fino a*. Se acceso dopo che quell'ora è passata oggi, vale per domani. Sopravvive a un riavvio |
| binary_sensor *Bloccata* (diagnostica) | acceso quando un movimento non è arrivato, nemmeno al secondo tentativo; attributi `target`, `position` (posizioni del modulo). Una segnalazione di riparazione dice lo stesso; entrambe scompaiono al movimento successivo che arriva (vedi [Come funziona](how-it-works.md#did-the-move-arrive)) |
| select *Blocco* | *Nessuno*, *Mantieni*, *Forza apertura* o *Forza chiusura*: mostra il blocco della tapparella e ne imposta uno senza ora di fine; attributo `until` (l'ora di fine di un blocco impostato con una durata, altrimenti vuoto). Vedi [Blocchi](how-it-works.md#locks) e l'[azione](actions.md) |
| button *Riprendi il controllo automatico* | termina una pausa manuale e un blocco, e sposta la tapparella alla posizione voluta |
| button *Il sole ha lasciato la finestra* | registra il punto in cui il sole lascia ora la finestra come punto del suo [orizzonte](how-it-works.md#sun-on-the-window) |
| sensor *Motivo* | perché la tapparella si trova dov'è: inattiva, controllo automatico spento, controllo automatico in pausa (tutte le tapparelle), manuale, calibrazione in corso, sole, programma, dormire di più, tempesta, gelo, limite di caldo, limite di freddo, inverno, abbagliamento, bloccata, protezione anti-chiusura fuori, ventilazione. Attributi `target_position`, `max_position`, `min_position`, `moves_since_end`, `reference_run` (è in corso una corsa di riferimento), `slat_step` (veneziana: `pending`, `done` o `none`), `language`, `decision` (cosa ha detto ogni regola, vedi [Come funziona](how-it-works.md#rules-and-priorities)) |
| sensor *Prossima azione* | ora del prossimo cambio di fase; attributi `phase`, `position`, `following` (le due successive), `overrides` e, con un sensore di luce, `light_gate` (`off`, `waiting`, `passed`, `fallback`), `light_level` e `light_released` (la [soglia di luce del giorno](configuration.md#daylight-gate)) |
| sensor *Fase* | notte, fessura, giorno o crepuscolo |
| sensor *Stato* | chiusa, fessura (spazi aperti, barra sul davanzale), parzialmente aperta, aperta; attributi `opening`, `module_position` |
| sensor *Calibrazione* (diagnostica) | calibrata o no; i punti, il modello e l'adattamento per direzione |
| binary_sensor *Sole sulla finestra* | il sole è davanti alla finestra e non è schermato (solo geometria); attributi `phase` e `glare_phase` (lo stato della protezione dal caldo e dall'abbagliamento: `open`, `pending`, `shading` o `leaving`), `window_azimuth`, `window_tilt`, `incidence`, `shading_from_depth` (con i campi della stanza), `horizon` (l'elevazione più bassa nella direzione attuale del sole, con un orizzonte); con un sensore di luce della facciata anche `sunny`, `sun_factor`, `lux`, `source` |
| binary_sensor *Pausa manuale* | il controllo automatico è in pausa dopo un'azione manuale; attributi `since`, `until`, `source` |

La traccia della decisione comprende una riga *contacts* mentre un contatto aperto o a vasistas applica un limite di anti-chiusura fuori o di ventilazione, e mentre lo mantiene per un minuto dopo la chiusura.

**Impostazioni ed entità.** *Posizione massima*, *Posizione minima*, *Posizione di protezione dal caldo*, *Posizione antiabbagliamento*, *Abbagliamento da* e gli interruttori *Protezione dal caldo* e *Protezione antiabbagliamento* partono dal valore delle *Impostazioni* della tapparella (*Controllo automatico* parte acceso). Dopo che modifichi l'entità, il suo valore viene conservato; cambiare in seguito il campo nelle *Impostazioni* non lo sovrascrive. Esempio: *Posizione massima* è 100 % nelle *Impostazioni*; imposti il number su 80 %; una successiva modifica a 90 % nelle *Impostazioni* lascia il number a 80 %. Impostalo sull'entità.
