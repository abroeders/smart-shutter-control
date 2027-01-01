<!-- source: c257ec2625ee -->
# Configurazione {#configuration}

Il **controller base** contiene le impostazioni per tutte le tapparelle. Ogni **tapparella** ha le proprie impostazioni e può sostituire qualsiasi impostazione del programma base.

| Dove | Come aprirlo |
|---|---|
| Sorgenti | *Smart Shutter Control → ⋮ → Riconfigura* |
| Impostazioni base | *Smart Shutter Control → Configura* (menu) |
| Una tapparella | la riga della tapparella nella pagina dell'integrazione → *Riconfigura* (menu) |

## Sorgenti {#sources}

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Temperatura esterna | obbligatoria | gelo, protezione dal caldo, limiti di temperatura, modalità inverno |
| Meteo | – | alternativa per «c'è il sole?» senza una sorgente del sole, o senza i suoi valori |
| Sorgente del sole | Potenza FV | *Potenza FV*, *Sensori di luce (lux)* o *Nessuna*: ciò che dice se il sole splende (vedi [Come funziona](how-it-works.md#is-it-sunny)). Mai entrambe; una seconda pagina mostra solo i campi della sorgente scelta |
| Sensore della velocità del vento | – | rilevamento della tempesta |
| Sensore delle raffiche di vento | – | rilevamento della tempesta |

I sensori possono riportare in qualsiasi unità nota a Home Assistant: le temperature (esterna, della stanza, la previsione meteo) vengono convertite in °C e le velocità del vento in km/h alla lettura, quindi funziona anche un sensore in °F o mph. Un valore senza unità vale come °C o km/h. Le impostazioni vengono mostrate e inserite nel tuo sistema di unità: in °C e km/h con le unità metriche, in °F e mph con le unità statunitensi (sono salvate in °C e km/h, quindi cambiare sistema di unità le mantiene). Anche le impostazioni di lunghezza sono mostrate nel tuo sistema di unità: in cm e m con le unità metriche, in pollici e piedi con le unità statunitensi (sono salvate in cm e m). I valori predefiniti qui sotto sono indicati in °C e km/h.

Cambiando la sorgente del sole con *Riconfigura* i campi dell'altra sorgente vengono eliminati: un controller base non tiene mai insieme sensori FV e sensori di luce. Scegli la sorgente, poi compila la sua pagina.

Sorgente del sole *Potenza FV*:

!!! tip "Potenza di picco FV: conta i pannelli, non l'inverter"
    20 pannelli da 400 Wp sono **8 kWp**, anche quando l'inverter ha una potenza di 6 kW. Con due impianti i cui sensori vengono sommati (un tetto della casa e un tetto del garage), inserisci i pannelli di entrambi. Un valore troppo basso rende troppo bassa la potenza attesa, quindi il fattore sole raggiunge il 100 % in una giornata velata e la protezione dal caldo o dall'abbagliamento parte troppo facilmente mentre l'integrazione sta ancora imparando.

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Sensori di potenza FV | obbligatori | uno o più, sommati |
| Potenza di picco FV (kWp) | – | la potenza di picco totale **dei pannelli** dietro i sensori di potenza FV: la somma delle loro potenze nominali in Wp, non la potenza nominale dell'inverter. Usata per una curva approssimativa a cielo sereno finché il riferimento appreso è giovane (vedi [Apprendimento](how-it-works.md#learning-the-first-weeks)) |
| Inclinazione dei pannelli | 35° | gradi dall'orizzontale (0 = piatto, 90 = verticale), per quella curva |
| Orientamento dei pannelli | 180° | dove sono rivolti i pannelli (0 = nord, 90 = est, 180 = sud, 270 = ovest), per quella curva |

Sorgente del sole *Sensori di luce (lux)*:

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Sensori di luce | obbligatori | uno o più sensori di illuminamento; conta il valore più alto. La pagina mostra il valore più alto di ogni sensore negli ultimi 30 giorni e avvisa una volta quando uno resta sotto i 10 000 lx (probabilmente satura) |
| Soleggiato da (finché non impara) | 30 000 lx | soleggiato da questo valore finché il riferimento appreso è giovane (isteresi del 20 %) |

## Impostazioni base (*Configura*) {#base-settings-configure}

### Programma {#schedule}

Il programma base: ogni tapparella lo segue a meno che non sostituisca un'impostazione (vedi [Sostituzioni del programma](#schedule-overrides)).

![Opzioni del programma del controller base](images/ha-config-schedule.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Fessura nei giorni feriali | 08:00 | inizio della fase di fessura nei giorni lavorativi |
| Apertura nei giorni feriali | 08:30 | inizio della fase di giorno nei giorni lavorativi |
| Fessura nei fine settimana e nelle festività | 10:00 | lo stesso nei giorni del fine settimana e nelle festività |
| Apertura nei fine settimana e nelle festività | 10:30 | lo stesso nei giorni del fine settimana e nelle festività |
| Fase della fessura | acceso | spento: nessuna fase di fessura, si passa direttamente dalla notte al giorno |
| Non prima dell'alba | spento | acceso: fessura e apertura aspettano l'alba (+ minuti dopo l'alba) quando è più tardi |
| Minuti dopo l'alba | 0 | solo con *Non prima dell'alba*; da −120 a 120 |
| Fase del crepuscolo | acceso | spento: nessuna fase di crepuscolo, si passa direttamente dal giorno alla notte |
| Crepuscolo: minuti dopo il tramonto | 0 | inizio della fase di crepuscolo; da −120 a 120. Un crepuscolo che inizierebbe all'ora di chiusura o dopo viene omesso |
| Posizione del crepuscolo | 35 % | posizione durante il crepuscolo |
| Chiusura: minuti dopo il tramonto | 15 | inizio della notte; da −120 a 180 |
| Chiudi non prima di | – | la notte non inizia mai prima di questa ora |
| Chiudi non dopo | – | la notte non inizia mai dopo questa ora. Usata anche al posto del tramonto dove il sole non tramonta (giorno o notte polare); senza, le 21:00 |
| Posizione aperta | 100 % | posizione durante il giorno (mai sopra la posizione massima della tapparella) |
| Posizione notturna | 0 % | posizione durante la fase notturna; 0 = chiusa. Quando è sopra lo 0 % (o lo è la *Posizione minima*), la tapparella prima si chiude completamente e poi va lì (vedi [esempi](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Fessura notturna | spento | acceso: la notte va alla fessura invece che alla *Posizione notturna* |
| Fessura (posizione del modulo, non calibrata) | 20 % | la fessura per le tapparelle non calibrate; una tapparella calibrata usa il suo punto di sollevamento misurato (vedi [Calibrazione](calibration.md#the-assistant)) |
| Dormire di più fino a | 12:00 | «dormire di più» termina al più tardi a quest'ora. Un «dormire di più» attivato oggi dopo quest'ora vale per domani mattina |
| Dopo un'azione manuale | pausa fino alla fase successiva | *Pausa fino alla fase successiva*, *Pausa per un po'* o *Ignora* (vedi [azionamento manuale](how-it-works.md#manual-operation)) |
| Pausa dopo un'azione manuale | 120 min | solo per *Pausa per un po'* |
| Posizione di tempesta | più vicina | *Estremo più vicino*, sempre *Completamente aperta* o sempre *Completamente chiusa* durante una tempesta |
| Modalità inverno | acceso | spento: la modalità inverno non si applica |
| Inverno: chiusa tutto il giorno a o sotto | −5 °C | in inverno la tapparella resta chiusa tutto il giorno a questa temperatura esterna o sotto; vuoto: disattivato |

**Esempi** (predefiniti: fessura 08:00, apertura 08:30, crepuscolo 0 min e chiusura 15 min dopo il tramonto):

| Situazione | Risultato |
|---|---|
| Giorno feriale d'estate, tramonto 21:40 | notte fino alle 08:00, fessura 08:00, giorno 08:30, crepuscolo 21:40 (35 %), notte 21:55 |
| *Chiudi non dopo* 21:30, stessa sera | l'ora di chiusura 21:55 diventa 21:30, che è prima dell'ora del crepuscolo 21:40: nessuna fase di crepuscolo, il giorno passa direttamente alla notte alle 21:30 |
| Giorno feriale d'inverno, tramonto 16:30, *Chiudi non prima di* 18:00 | giorno fino al crepuscolo alle 16:30 (35 %), notte alle 18:00 invece che alle 16:45 |
| *Non prima dell'alba* acceso, alba 08:10, 0 minuti | fessura 08:10 (non 08:00), giorno 08:30 |
| Stesso, alba 08:40 | la fessura inizierebbe alle 08:40, insieme al giorno: la fessura viene saltata, la notte passa direttamente al giorno alle 08:40 |
| Domenica | gli orari del fine settimana: fessura 10:00, giorno 10:30 |

### Soglia di luce del giorno {#daylight-gate}

Apre al mattino e chiude alla sera in base a quanto è chiaro fuori, non solo all'orologio. La soglia **ritarda** soltanto un cambio del [programma](#schedule); non lo anticipa mai. Richiede un sensore di luce esterno (lux). Ha due pagine:

![Pagina del sensore di luce del giorno](images/ha-config-daylight-sensor.png)

![Pagina dei livelli di luce del giorno](images/ha-config-daylight.png)

1. **Sensore di luce**: un sensore di illuminamento esterno. Vuoto: si usano i sensori di luce della sorgente del sole (conta il valore più alto). Senza alcun sensore di luce la seconda pagina non viene offerta e il programma funziona come prima.
2. **Luce del giorno** (solo con un sensore di luce):

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Usa la luce del giorno | spento | spento: il programma usa solo l'orologio e il sole |
| Apri da | 400 lx | mattina: la tapparella si apre quando la luce è almeno a questo livello, **non prima** dell'ora di apertura del programma |
| Posizione crepuscolo a o sotto | – | la posizione del crepuscolo inizia quando la luce scende a questo livello invece che al tramonto; vuoto: tramonto come prima |
| Chiudi a o sotto | 200 lx | sera: la tapparella si chiude quando la luce scende a questo livello, **non prima** di *Chiudi non prima di* |
| Il livello deve durare | 10 min | il livello deve reggere per questo tempo, così una nuvola di passaggio non muove la tapparella |
| Apri non dopo | – | la tapparella si apre a quest'ora anche se è ancora buio; vuoto: tre ore dopo l'ora di apertura |

*Chiudi non dopo* è l'ora di chiusura più tarda; vuoto: due ore dopo l'ora di chiusura prevista. Quando il livello non è stato raggiunto entro allora, la tapparella si muove comunque.

Ogni cambio viene rilasciato **una volta al giorno**: dopo che la tapparella si è aperta, una nuvola scura a mezzogiorno non la richiude, e un riavvio non ripete l'attesa. La protezione dal caldo e dall'abbagliamento continuano a funzionare sopra il programma.

**Esempio** (*Apri da* 400 lx, durata 10 min, ora di apertura 07:00, *Apri non dopo* 09:30):

| Situazione | Risultato |
|---|---|
| 07:00, 150 lx | la tapparella resta chiusa |
| 07:38 il livello ha raggiunto 400 lx | 07:48: il livello ha retto 10 minuti, la tapparella si apre |
| Una giornata invernale molto buia, mai sopra 400 lx | la tapparella si apre alle 09:30 |
| Sera, *Chiudi a o sotto* 200 lx, *Chiudi non prima di* 17:30, buio alle 16:50 | la tapparella si chiude alle 17:30 |

Il sensor *Prossima azione* mostra la soglia nell'attributo `light_gate` (`off`, `waiting`, `passed` o `fallback`), il livello di luce in `light_level` e gli orari di rilascio in `light_released`.

### Festività {#holidays}

Nei giorni del fine settimana e nelle festività i programmi usano i loro orari del fine settimana. La pagina ha due passi.

![Opzioni Festività del controller base, passo 1](images/ha-config-holidays.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Calendario delle festività | – | un'entità calendario, per esempio dell'integrazione *Festività* di Home Assistant |
| Giorni del fine settimana | sabato, domenica | giorni che usano sempre gli orari del fine settimana |
| Festività del calendario da ignorare | – | caselle con le festività del calendario; quelle selezionate contano come giorni normali ogni anno |
| Festività aggiuntive | – | una per riga: `2026-12-24` (una volta) oppure `12-31` (ogni anno), facoltativamente seguita da un nome |
| Non è una festività | – | date del calendario che contano come giorni normali, stesso formato |

Il calendario viene letto quando Home Assistant è avviato, quando il calendario diventa disponibile e ogni notte.

Esempio: *Festività aggiuntive* con le due righe qui sotto rendono il 24 dicembre 2026 un giorno libero una tantum, e anche il 31 dicembre (ogni anno). *Non è una festività* con `05-05` rende il 5 maggio un normale giorno lavorativo, anche quando il calendario lo elenca.

```
2026-12-24 Christmas Eve
12-31 New Year's Eve
```

Una riga che non può essere letta interrompe la pagina con un errore che indica i numeri di riga.

### Sole {#sun}

![Opzioni Sole del controller base](images/ha-config-sun.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Soleggiato da | 60 % | potenza FV o luce (lux) come quota del suo valore a cielo sereno oltre la quale conta come soleggiato (isteresi −15 %). Con i sensori di luce, il limite fisso in lux *Soleggiato da (finché non impara)* vale finché il valore a cielo sereno non è stato appreso |
| Massimo angolo di incidenza | 85° | un sole con un angolo maggiore rispetto alla finestra non conta come sole che la illumina |
| Protezione dal caldo da (esterno) | 22 °C | la protezione dal caldo agisce solo a questa temperatura esterna o sopra, oppure … |
| Protezione dal caldo da (stanza) | 24 °C | … a questa temperatura della stanza o sopra (tapparelle con un sensore nella stanza) |
| Giornata calda da (previsione) | 28 °C | massima prevista a cui o oltre la quale la protezione dal caldo non aspetta più la temperatura esterna o della stanza; vuoto: disattivato |
| Chiudi dopo | 5 min | il sole deve essere sulla finestra per questo tempo prima che la tapparella scenda |
| Apri dopo | 20 min | nessun sole per questo tempo prima che risalga |

### Tempesta e gelo {#storm-and-frost}

![Opzioni Tempesta e gelo del controller base](images/ha-config-storm.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Tempesta: velocità del vento da | 50 km/h | tempesta a questa velocità del vento o sopra; vuoto: non usato. La pagina mostra il valore più alto degli ultimi 30 giorni |
| Tempesta: raffiche da | 60 km/h | lo stesso per le raffiche |
| La tempesta termina dopo | 15 min | dopo l'ultimo valore sopra un limite |
| Al buio: la tempesta termina dopo | – | tempo di calma quando il sole è sotto l'orizzonte; vuoto: come sopra |
| Al buio: calma sotto (vento) | – | al buio la tempesta non termina finché il vento raggiunge questo valore; vuoto: il limite di tempesta |
| Al buio: calma sotto (raffiche) | – | lo stesso per le raffiche |
| Gelo a o sotto | 0 °C | durante il gelo le tapparelle non si muovono automaticamente |
| Il gelo termina dopo | 60 min | dopo che la temperatura è salita sopra il limite |
| Chiudi sopra | – | temperatura esterna sopra la quale le tapparelle si chiudono, finché non è di nuovo più bassa di 1 °C; vuoto: disattivato |
| Chiudi sotto | – | temperatura esterna sotto la quale le tapparelle si chiudono, finché non è di nuovo più alta di 1 °C; vuoto: disattivato |

*Chiudi sopra* e *Chiudi sotto* vengono prima di una pausa manuale: una tapparella che apri a mano viene richiusa finché il limite si applica (vedi [quale regola vince](how-it-works.md#which-rule-wins-examples)).

### Inverno {#winter}

![Opzioni Inverno del controller base](images/ha-config-winter.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Inverno sotto (media su 24 ore) | 12 °C | la modalità inverno è attiva finché la temperatura esterna media, pesata nel tempo, delle ultime 24 ore è sotto questo valore (isteresi di 1 °C), con il select *Modalità inverno* su *Auto* |

### Assenza e vacanza {#away-and-holiday}

Quando nessuno è in casa si può tenere fuori il caldo prima e l'abbagliamento non conta; in vacanza gli orari del programma si spostano inoltre un po' ogni giorno, così la casa sembra abitata. Vedi [Assenza e vacanza](how-it-works.md#away-and-holiday).

![Opzioni Assenza e vacanza del controller base](images/ha-config-away.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Entità di presenza | nessuna | una `zone.home` (conta le persone nella zona), una `person` o `device_tracker`, un `group` o un `binary_sensor` (acceso: qualcuno è in casa). Vuoto: la casa non è mai vuota, a meno che l'interruttore *Vacanza* sia acceso |
| Assente dopo | 15 min | per quanto tempo nessuno deve essere in casa prima che la casa sia considerata vuota; il rientro conta subito |
| Assente: protezione dal caldo più bassa di | 3 °C | entrambi i limiti di caldo (esterno e stanza) sono inferiori di questo valore durante l'assenza |
| Vacanza: spostamento orario fino a | 30 min | il massimo spostamento casuale degli orari del programma in vacanza; 0: nessuno spostamento |

### Lingua {#language}

![Opzioni Lingua del controller base](images/ha-config-language.png)

Le schermate delle impostazioni, i nomi delle entità, i valori di stato e le riparazioni sono disponibili nelle stesse undici lingue; Home Assistant li mostra nella lingua del tuo profilo. Una variante regionale usa l'insieme più vicino: il portoghese brasiliano (`pt-BR`) mostra il portoghese, il cinese tradizionale (`zh-Hant`) mostra il cinese semplificato, il tedesco svizzero mostra il tedesco. Qualsiasi altra lingua mostra l'inglese.

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Lingua | Lingua di sistema | la lingua della card e dei nomi delle entità: quella di sistema o una delle undici lingue (English, Nederlands, Deutsch, Français, Español, Português, Italiano, 简体中文 (cinese semplificato), 한국어 (coreano), 日本語 (giapponese) e ไทย (thailandese)). Le schermate delle impostazioni e i valori di stato nelle card di Home Assistant seguono sempre la lingua del tuo profilo |

## Una tapparella {#a-shutter}

*Riconfigura* apre un menu: **Impostazioni**, **Sostituzioni del programma**, **Ripristina il programma base**, **Calibra** (l'assistente, o una tabella dei punti misurati; vedi [Calibrazione](calibration.md)), **Luce del giorno (sostituzioni)**, **Aggiungi un punto di calibrazione**, **Orizzonte** e **Contatti di finestre e porte**.

### Impostazioni {#settings}

L'aggiunta di una tapparella e le *Impostazioni* hanno due pagine. La prima chiede quale cover è e il suo **tipo**; la seconda mostra le impostazioni adatte a quel tipo.

![Le Impostazioni di una tapparella](images/ha-config-shutter.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Tipo | Tapparella | *Tapparella* o *Veneziana (sperimentale)* (vedi [Veneziane](#venetian-blinds)) |
| Tapparella | obbligatoria | l'entità cover che muove la tapparella; deve supportare una posizione |
| Nome | il nome della cover | il nome del dispositivo della tapparella |
| Orientamento della finestra | obbligatorio | gradi, 0 = nord, 90 = est, 180 = sud, 270 = ovest: la direzione verso cui è rivolto il vetro (vedi [esempi](#window-direction-tilt-and-sun-elevations)) |
| Inclinazione della finestra | 90° | gradi dall'orizzontale: 90 = verticale, 0 = piatta; meno per una finestra da tetto |
| Elevazione minima del sole | 0° | sotto questo valore il sole è schermato (edifici, alberi); un [orizzonte](#horizon) può alzarla per direzione. Deve essere sotto quella massima |
| Elevazione massima del sole | 90° | sopra questo valore il sole è schermato (una sporgenza, un balcone) |
| Sensore di temperatura della stanza | – | per *Protezione dal caldo da (stanza)* |
| Sensore di potenza del motore | trovato sul dispositivo della cover | indica quando il motore gira: usato dalla calibrazione e per riconoscere subito i movimenti manuali |
| Tempo di corsa | – | secondi da completamente aperta a completamente chiusa; misurato dalla calibrazione quando non c'è un sensore di potenza del motore |
| Posizione massima | 100 % | il controllo automatico non apre mai la tapparella oltre questo valore; a mano sì. Sotto il 100 % la tapparella si chiude in caso di tempesta (vedi [esempi](#maximum-position)) |
| Posizione minima | 0 % | il controllo automatico non chiude mai la tapparella oltre questo valore; a mano sì. Al massimo pari alla *Posizione massima* (vedi [esempi](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Corsa di riferimento dopo | 4 movimenti | dopo questo numero di movimenti senza raggiungere un fine corsa, il movimento successivo va prima a un fine corsa, così la stima della posizione del modulo non va alla deriva; 0 = mai (vedi [Tapparelle che non raggiungono mai un fine corsa](calibration.md#shutters-that-never-reach-an-end)) |
| Protezione dal caldo | acceso | abbassa la tapparella quando il sole illumina la finestra e fa caldo |
| Posizione di protezione dal caldo | 30 % | posizione durante la protezione dal caldo; con i tre campi della stanza qui sotto usa la più bassa |
| Caldo: chiuso significa | Chiusa | *Chiusa* o *Fessura*: dove *Chiudi sopra* e una *Posizione di protezione dal caldo* dello 0 % mandano la tapparella |
| Parte inferiore della finestra sopra il pavimento | – | cm (pollici con le unità statunitensi); insieme a *Altezza della finestra* e *Sole nella stanza*: la [posizione di ombreggiatura segue il sole](how-it-works.md#heat-protection) |
| Altezza della finestra | quella della calibrazione | cm (pollici con le unità statunitensi); l'altezza del vetro |
| Sole nella stanza | – | m (piedi con le unità statunitensi); il sole diretto può arrivare fin qui sul pavimento |
| Protezione dal caldo da (esterno) | il valore base | sostituzione per questa tapparella |
| Protezione dal caldo da (stanza) | il valore base | sostituzione per questa tapparella |
| Giornata calda da (previsione) | il valore base | sostituzione del limite di previsione base; vuoto: il valore base |
| Protezione antiabbagliamento | spento | abbassa la tapparella quando il sole forte illumina la finestra, qualunque sia la temperatura (vedi [Protezione dall'abbagliamento](how-it-works.md#glare-protection)) |
| Posizione antiabbagliamento | 40 % | posizione durante la protezione antiabbagliamento; con i campi della stanza usa la più bassa |
| Abbagliamento da | 70 % | fattore sole da cui il sole è considerato forte |
| Sensore di luce della facciata | – | solo con la sorgente del sole *Sensori di luce*: un sensore di luce su questa finestra che decide per questa tapparella se c'è il sole |

Il modulo rifiuta una cover che non può essere impostata su una posizione, una cover che ha già un controller della tapparella, un'*Elevazione minima del sole* che non sia sotto l'*Elevazione massima del sole* e una *Posizione minima* sopra la *Posizione massima*.

**Impostazioni che sono anche entità.** *Posizione massima*, *Posizione minima*, *Protezione dal caldo*, *Posizione di protezione dal caldo*, *Protezione antiabbagliamento*, *Posizione antiabbagliamento* e *Abbagliamento da* sono anche entità della tapparella (vedi [Entità](entities.md#each-shutter)). Il valore nelle *Impostazioni* è il punto di partenza dell'entità. Dopo che modifichi l'entità (un dashboard, un'automazione), il valore dell'entità viene conservato e il modulo non lo cambia più: da quel momento in poi cambialo tramite l'entità.

### Veneziane {#venetian-blinds}

**Sperimentale.** Il supporto per le veneziane è nuovo e non è stato provato su molte veneziane. Verrà integrato ulteriormente; i [commenti](https://github.com/abroeders/smart-shutter-control/issues) sono benvenuti.

![La seconda pagina per una veneziana](images/ha-config-blind.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Lamelle | acceso | apre le lamelle come impostato per ogni situazione |
| Controllo delle lamelle | ciò che la cover sa fare | *Posizione di inclinazione* (la cover imposta da sé le lamelle; il valore predefinito quando può) oppure *Breve salita* (richiede apri e stop) |
| Apertura dopo la protezione solare | 50 % | con *Posizione di inclinazione*: dopo la protezione dal caldo o dall'abbagliamento e *Chiudi sopra* |
| Durata della salita dopo la protezione solare | 2,5 s | con *Breve salita*: lo stesso, come tempo in cui la veneziana sale, 1–10 s |

Una veneziana non ha *Caldo: chiuso significa*, fessura né *Posizione di tempesta*: in caso di tempesta sale sempre completamente.

Con *Lamelle* acceso, un'ulteriore pagina chiede l'apertura nelle altre situazioni, in % di posizione di inclinazione o in secondi (0–10) della breve salita, come scelto in *Controllo delle lamelle*. 0 significa chiuse: nessun passo delle lamelle.

![La pagina con le aperture delle lamelle](images/ha-config-blind-slats.png)

| Impostazione | Predefinito | Quando |
|---|---|---|
| Mattina buia | 0 | dall'ora del mattino finché la [soglia di luce del giorno](#daylight-gate) raggiunge *Apri da* (o l'ora di apertura più tarda) |
| Aperto | 0 | durante il giorno |
| Crepuscolo | 0 | durante la fase di crepuscolo |
| Notte | 0 | di notte, chiusura notturna in inverno e *Chiudi sotto* |

*Mattina buia* richiede la soglia di luce del giorno e un sensore di luce; senza di essi non fa nulla. Azionamento manuale, blocco, tempesta, gelo e contatti delle finestre non danno mai un passo delle lamelle.

*Esempio con una breve salita:* posizione di protezione dal caldo 30 %, *Durata della salita dopo la protezione solare* 2,5 s. Il sole arriva sulla finestra: la veneziana scende al 30 %, sale per 2,5 s e si ferma, a circa il 33 %. Le lamelle sono aperte. Questo non conta come azionamento manuale e la veneziana non viene rimandata al 30 %. Se le lamelle non si aprono abbastanza, allunga il tempo; se la veneziana sale troppo, accorcialo.

*Esempio di una mattina buia:* ora del mattino 07:00, *Apri da* 400 lx, *Mattina buia* 1,5 s. Alle 07:00 è ancora buio: la veneziana resta giù e sale per 1,5 s, così le lamelle sono un po' aperte. Alle 07:45 il livello viene raggiunto e la veneziana sale come di consueto.

Con una breve salita:

- dopo che la veneziana è salita, il movimento stesso ha aperto le lamelle: non segue alcun passo;
- quando una situazione richiede un'apertura **maggiore** nella stessa posizione, la veneziana sale per la differenza;
- quando ne richiede una **minore**, la posizione viene inviata di nuovo, il che chiude le lamelle, e poi segue il passo.

I valori predefiniti sono un punto di partenza: provali sulla tua veneziana. Una calibrazione misura l'intera corsa (non ci sono punto di sollevamento o fessura da trovare).

### Contatti di finestre e porte {#window-and-door-contacts}

Tutti i campi sono facoltativi. I contatti tengono la tapparella libera da una porta aperta o danno a una finestra a vasistas uno spiraglio.

![Contatti di finestre e porte di una tapparella](images/ha-config-contacts.png)

| Impostazione | Predefinito | Effetto |
|---|---|---|
| Contatto aperto | – | binary sensor; acceso significa che la porta o la finestra è aperta |
| Contatto a vasistas | – | binary sensor; acceso significa che la finestra è a vasistas |
| Posizione anti-chiusura fuori | 100 % | finché è aperto, il controllo automatico tiene la tapparella ad almeno questa altezza |
| Posizione di ventilazione | la fessura | finché è a vasistas, il controllo automatico tiene la tapparella ad almeno questa altezza (%) |

Per una veneziana, imposta tu la *Posizione di ventilazione*: se lasciata vuota usa la posizione di fessura, che una veneziana non ha.

Come si comportano i limiti minimi, con una cronologia, è in [Anti-chiusura fuori e ventilazione](how-it-works.md#lockout-and-ventilation).

### Orizzonte {#horizon}

![La tabella Orizzonte di una tapparella](images/ha-config-horizon.png)

Una tabella con una riga per punto: *Direzione del sole (°)* (da 0 a 360) ed *Elevazione minima (°)* (da 0 a 60). Il pulsante *Il sole ha lasciato la finestra* aggiunge punti; qui puoi correggerli, aggiungerli o rimuoverli. Una direzione può comparire una sola volta. Lascia la tabella vuota per non avere un orizzonte. Vedi [Sole sulla finestra](how-it-works.md#sun-on-the-window) e l'[esempio](#horizon-profile).

### Sostituzioni del programma {#schedule-overrides}

Gli stessi campi del [programma base](#schedule). Ogni campo è vuoto o su *Eredita* per impostazione predefinita: la tapparella segue allora il programma base, il cui valore è mostrato sotto il campo. Inserisci un valore per sostituire quella singola impostazione. *Ripristina il programma base* cancella tutte le sostituzioni della tapparella.

Il sensor *Prossima azione* ha un attributo `overrides` che elenca ciò che la tapparella sostituisce.

### Luce del giorno (sostituzioni) {#daylight-overrides}

![Le sostituzioni della luce del giorno di una tapparella](images/ha-config-shutter-daylight.png)

La [soglia di luce del giorno](#daylight-gate) per tapparella, su due pagine. **Sensore di luce**: un sensore proprio per questa tapparella (per esempio sulla sua finestra); vuoto significa il sensore base. Senza un sensore di luce in nessun punto la seconda pagina non viene offerta. **Luce del giorno (sostituzioni)**: *Usa la luce del giorno* (eredita, acceso o spento) e ogni livello della pagina base. Vuoto o *Eredita* segue le impostazioni base, il cui valore è mostrato sotto il campo.

## Esempi {#examples}

Esempi pratici per le impostazioni più difficili da azzeccare. Le tapparelle sono inventate: `cover.living_room`, `cover.bedroom`.

### Orientamento della finestra, inclinazione ed elevazioni del sole {#window-direction-tilt-and-sun-elevations}

L'**orientamento della finestra** è la direzione verso cui è rivolto il vetro: guarda fuori dalla finestra, la lettura della bussola davanti a te è l'orientamento. Appoggia un'app bussola al vetro, con il bordo superiore rivolto verso l'esterno.

| La finestra di `cover.living_room` è rivolta a | Orientamento della finestra |
|---|---|
| nord-est | 45° |
| sud | 180° |
| un po' a ovest del sud (20°) | 200° |
| sud-ovest | 225° |

Il sole conta come **sulla finestra** quando il suo angolo di incidenza è sotto il *Massimo angolo di incidenza* (85°). Per una finestra a sud (180°) con vetro verticale:

| Azimut del sole | Elevazione del sole | Angolo di incidenza | Sulla finestra? |
|---|---|---|---|
| 150° | 30° | 41° | sì |
| 255° | 20° | 76° | sì |
| 265° | 20° | 85,3° | no, appena oltre il limite |
| 270° (ovest esatto) | 10° | 90° | no: il sole è sul piano del vetro |

Una **finestra da tetto** su una falda a sud con pendenza di 40° ha *Orientamento della finestra* 180° e *Inclinazione della finestra* 40°. Il sole ad azimut 180° ed elevazione 50° illumina allora il vetro di fronte (0°). (Una finestra con un'inclinazione diversa da 90° usa le posizioni fisse di protezione dal caldo e antiabbagliamento: la geometria della stanza qui sotto funziona solo per vetri verticali.)

**Elevazione minima del sole** ed **Elevazione massima del sole** schermano il sole in base all'altezza:

- Il tetto della casa del vicino arriva a 12° sopra l'orizzonte visto dalla finestra: imposta *Elevazione minima del sole* a 12. Un sole sotto i 12° non è sulla finestra, quindi la protezione dal caldo non parte per esso.
- Il balcone sopra la finestra tiene il sole lontano dal vetro quando supera i 55°: imposta *Elevazione massima del sole* a 55.

Per un ostacolo alto in una direzione e basso in un'altra, usa l'[orizzonte](#horizon-profile).

### Posizione massima {#maximum-position}

`cover.bedroom` ha una *Posizione massima* dell'80 %, perché la tapparella viene fermata da una pianta sul davanzale quando è completamente aperta. Allora:

| Cosa richiede una posizione | Risultato |
|---|---|
| il programma, *Posizione aperta* 100 % | 80 % |
| protezione dal caldo, *Posizione di protezione dal caldo* 30 % | 30 % (il massimo limita solo verso l'alto) |
| il programma chiude la tapparella (notte, 0 %) | 0 %: la chiusura non è mai limitata |
| trascini la card o premi apri sulla cover | 100 %: a mano può andare oltre |
| l'azione `set_lock` con `force_open` | 100 %: un ordine esplicito |
| un contatto porta aperto con *Posizione anti-chiusura fuori* 100 % | 100 %: la sicurezza viene prima |
| un contatto finestra a vasistas con *Posizione di ventilazione* 90 % | 80 %: il comfort resta entro il massimo |
| tempesta | 0 %: sotto il 100 % la tapparella si chiude in caso di tempesta, perché non c'è un fine corsa aperto sicuro |

### Posizione minima, posizione notturna e fessura con il caldo {#minimum-position-night-position-and-the-slit-in-the-heat}

Tre modi per impedire a una tapparella di chiudersi completamente. Home Assistant mostra una cover come *chiusa* solo allo 0 %, quindi una tapparella con un minimo non è mai *chiusa* (vedi le [FAQ](faq.md#why-does-the-shutter-never-show-closed)).

**Posizione minima.** `cover.bedroom` ha una *Posizione minima* del 25 %: resta aperto uno spiraglio per un po' di luce e per il gatto sul davanzale.

| Cosa richiede una posizione | Risultato |
|---|---|
| il programma, notte (0 %) | 25 % |
| *Chiudi sopra* raggiunto, o protezione dal caldo con 0 % | 25 % |
| la fessura del mattino | 25 %: il minimo è lo spiraglio reale, invece della fessura del modulo |
| protezione dal caldo, *Posizione di protezione dal caldo* 30 % | 30 %: il minimo limita solo verso il basso |
| un contatto porta con *Posizione anti-chiusura fuori* 100 % | 100 %: la sicurezza viene prima |
| trascini la card o premi chiudi sulla cover | 0 %: a mano può andare oltre |
| l'azione `set_lock` con `force_closed` | 0 %: un ordine esplicito |
| tempesta | 0 % o 100 %: in caso di tempesta solo i fine corsa sono sicuri, il minimo non si applica |
| gelo | non si muove |

Con una *Posizione massima* del 20 % e una *Posizione minima* del 25 %, vince il massimo (20 %). Il modulo rifiuta quella combinazione; abbassare il massimo sotto il minimo tramite la sua entità è accettato e dà lo stesso risultato.

**Posizione notturna.** Il programma di notte va a una posizione invece di chiudere: *Posizione notturna* 25 % (oppure *Fessura notturna* acceso, che va alla fessura; la percentuale viene allora ignorata). La protezione dal caldo di giorno può comunque chiudere completamente la tapparella. La modalità inverno (*chiusa tutto il giorno*) e *Chiudi sotto* restano chiuse. Con una *Posizione minima* la notte va alla più alta delle due.

| Impostazioni | Notte | Protezione dal caldo di giorno |
|---|---|---|
| predefinite | chiusa | come impostato |
| *Posizione notturna* 25 % | prima chiusa, poi 25 % | come impostato, può chiudere completamente |
| *Fessura notturna* acceso | prima chiusa, poi la fessura | come impostato |
| *Posizione minima* 25 % | prima chiusa, poi 25 % | nemmeno sotto il 25 % |

*Prima chiusa:* quando la fase notturna porta una tapparella a una posizione sopra lo 0 %, prima si chiude completamente, aspetta che la cover sia arrivata e poi va alla sua posizione. In questo modo il modulo corregge la sua stima della posizione al fine corsa chiuso ogni notte, quindi la posizione notturna non può far andare alla deriva la calibrazione. Aggiunge solo la distanza dalla posizione al fine corsa e ritorno. La tapparella va direttamente alla sua posizione quando un contatto di porta o finestra la tiene sollevata (anti-chiusura fuori, ventilazione), quando è già lì, e durante il gelo, una pausa manuale o un blocco.

**Fessura con il caldo.** *Caldo: chiuso significa* = *Fessura* manda *Chiudi sopra* e una *Posizione di protezione dal caldo* dello 0 % alla fessura (barra sul davanzale, lamelle separate) invece che completamente chiusa. Una *Posizione di protezione dal caldo* sopra lo 0 %, il limite di freddo, la modalità inverno, la notte e la protezione antiabbagliamento non cambiano. Con una *Posizione minima* sopra 0 la fessura diventa il minimo.

### Profondità di ombreggiatura e geometria della stanza {#shading-depth-and-room-geometry}

La protezione dal caldo e dall'abbagliamento di norma vanno a una posizione fissa (*Posizione di protezione dal caldo*, *Posizione antiabbagliamento*). Con tre misure della stanza scendono solo quanto serve. Il soggiorno: il vetro inizia a 90 cm dal pavimento (*Parte inferiore della finestra sopra il pavimento* 90), è alto 150 cm (*Altezza della finestra* 150) e il sole diretto può arrivare a 2 m dentro la stanza (*Sole nella stanza* 2), per esempio fino al divano. *Posizione di protezione dal caldo* è 30 %. Per una finestra a sud e il sole proprio di fronte:

| Elevazione del sole | Posizione che tiene il sole entro 2 m | Usata (arrotondata per difetto a 10 %, almeno 30 %) |
|---|---|---|
| 25° | 2 % | 30 % |
| 30° | 17 % | 30 % |
| 40° | 52 % | 50 % |
| 45° | 73 % | 70 % |
| 50° | 99 % | 90 % |
| 55° | 100 % | 100 % (la tapparella resta aperta) |

Il sole che entra di lato ha un percorso più lungo verso il pavimento: a elevazione 40° con il sole a 45° di lato la posizione è 98 %, usata 90 %. La posizione cambia al massimo una volta ogni 15 minuti. La formula è in [Come funziona](how-it-works.md#heat-protection).

### Profilo dell'orizzonte {#horizon-profile}

Edifici e alberi schermano un sole basso a altezze diverse per direzione. In una sera serena, quando il sole scompare dietro qualcosa mentre la protezione dal caldo o dall'abbagliamento tiene giù la tapparella, premi il pulsante *Il sole ha lasciato la finestra*. La direzione del sole e la sua elevazione (più 0,1°) diventano un punto. Supponi di registrare due punti in due sere: direzione 200° a elevazione 25,0° (un albero alto) e direzione 230° a 12,0° (un tetto più basso). *Elevazione minima del sole* è 0°:

| Direzione del sole | Orizzonte usato | Perché |
|---|---|---|
| 184° | nessuno (0°) | più di 15° prima del primo punto |
| 185° | 25,0° | il primo punto vale per 15° prima di sé |
| 200° | 25,0° | il punto |
| 215° | 18,5° | a metà tra i due punti: 25 − (25 − 12) × 15 / 30 |
| da 230° a 245° | 12,0° | l'ultimo punto vale per altri 15° |
| 246° | nessuno (0°) | più di 15° dopo l'ultimo punto |

Conta il più alto tra l'orizzonte e l'*Elevazione minima del sole*: con un'*Elevazione minima del sole* di 15°, il sole a direzione 235° richiede più di 15°, non 12°. Un nuovo punto entro 3° di direzione da uno esistente lo sostituisce. *Riconfigura → Orizzonte* mostra la tabella per correggerla.
