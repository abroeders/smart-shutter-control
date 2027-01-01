<!-- source: 56ddeee7bd0c -->
# FAQ e risoluzione dei problemi {#faq-and-troubleshooting}

### Posso ricevere una notifica in caso di tempesta? {#can-i-get-a-notification-in-a-storm}

L'integrazione non invia messaggi da sé. Usa il sensore di tempesta del controller base in un'automazione (la tua entità e la tua azione notify possono avere altri nomi):

```yaml
triggers:
  - trigger: state
    entity_id: binary_sensor.smart_shutter_control_storm
    from: "off"
    to: "on"
    id: storm
  - trigger: state
    entity_id: binary_sensor.smart_shutter_control_storm
    from: "on"
    to: "off"
    id: calm
actions:
  - action: notify.mobile_app_my_phone
    data:
      message: "{{ 'Storm: shutters and blinds go up' if trigger.id == 'storm' else 'The storm is over' }}"
```

## FAQ {#faq}

**Sostituisce il controllo proprio dei moduli delle mie tapparelle?**
No. Muove le tue entità cover esistenti. Interruttori a muro e telecomandi continuano a funzionare; l'integrazione se ne accorge e va in pausa (vedi [azionamento manuale](how-it-works.md#manual-operation)).

**Servono i pannelli FV?**
No. Scegli invece i sensori di luce (lux) come sorgente del sole, oppure nessuna: allora l'integrazione usa l'entità meteo e, in mancanza, solo la geometria (la protezione dal caldo agisce quindi ogni volta che il sole è sulla finestra e fa caldo).

**Quale sensore di luce funziona?**
Uno che misura il sole diretto: 50 000–100 000 lx. Molti sensori di movimento si fermano a qualche migliaio di lux; la pagina delle sorgenti mostra il valore più alto di ogni sensore negli ultimi 30 giorni e avvisa quando probabilmente satura.

**Devo calibrare?**
No, ma senza calibrazione il 50 % significa metà del tempo di corsa, che di solito è ben sotto la metà, e la fessura usa una posizione fissa del modulo (20 %).

**Una tapparella può avere orari diversi?**
Sì: *Riconfigura → Sostituzioni del programma*. Tutto ciò che lasci su *Eredita* segue il programma base.

**Come impedisco all'integrazione di muovere una tapparella?**
Disattiva il suo interruttore *Controllo automatico*.

**Posso usarla nelle automazioni?**
Sì. Usa l'entità cover dell'integrazione per la tapparella (i suoi movimenti contano come manuali), gli interruttori *Controllo automatico* e *Dormire di più* e il pulsante *Riprendi il controllo automatico*.

**Come chiudo tutte le tapparelle per un'allerta grandine, o le lascio ferme mentre lavo i vetri?**
Bloccale da un'automazione con l'azione `smart_shutter_control.set_lock`: *Forza chiusura* per un po', *Forza apertura*, oppure *Mantieni* per tenerle dove sono. Tempesta e gelo hanno comunque la precedenza, e una porta aperta solleva comunque una tapparella chiusa. Vedi [Azioni](actions.md).

**Come trovo l'orientamento della mia finestra?**
Tieni un'app bussola appoggiata al vetro con il bordo superiore rivolto verso l'esterno della finestra: la lettura è l'orientamento. Il sud è 180°, l'ovest 270°. Una finestra rivolta 20° a ovest del sud è 200°. Con un valore sbagliato il sole è sulla finestra all'ora sbagliata del giorno: controlla il binary sensor *Sole sulla finestra* a mezzogiorno (sud) o la sera (ovest). Altro in [Configurazione](configuration.md#window-direction-tilt-and-sun-elevations).

**Qual è la differenza tra *Posizione massima* e *Posizione aperta*?**
*Posizione aperta* è ciò che il programma richiede nella fase di giorno. *Posizione massima* limita ogni obiettivo automatico (non la chiusura). Con una *Posizione aperta* del 100 % e una *Posizione massima* dell'80 %, la tapparella si apre all'80 %; con una *Posizione aperta* del 60 % e un massimo dell'80 %, al 60 %. Vedi [Posizione massima](configuration.md#maximum-position).

**Due regole sono in disaccordo. Quale vince?**
Quella con il numero di priorità più basso, con la differenza che la protezione dal caldo e dall'abbagliamento possono solo abbassare e vince la più bassa. Tempesta, gelo, blocco, limiti di temperatura e pausa manuale vengono per primi. Vedi [Quale regola vince](how-it-works.md#which-rule-wins-examples).

**Ho cambiato un valore nelle Impostazioni della tapparella, ma non cambia nulla.**
La posizione massima, le posizioni di protezione dal caldo e antiabbagliamento, *Abbagliamento da* e gli interruttori *Protezione dal caldo* e *Protezione antiabbagliamento* sono anche entità. Dopo che hai modificato l'entità, il suo valore viene conservato. Cambialo sull'entità (vedi [Entità](entities.md#each-shutter)).

**Dormire di più: cosa fa?**
L'interruttore *Dormire di più* tiene la tapparella chiusa nelle prossime fasi di fessura e di giorno, fino a *Dormire di più fino a* (diciamo le 09:00) o fino a un'azione manuale. Se acceso dopo le 09:00, vale per domani mattina.

**Perché la tapparella non si apre completamente?**
Controlla la *Posizione massima* e la *Posizione aperta* del programma. Il controllo automatico non supera mai la posizione massima; a mano sì.

<a id="why-does-the-shutter-never-show-closed"></a>
**Perché la tapparella non mostra mai *chiusa*?**
Con una *Posizione minima* (o una *Posizione notturna* sopra lo 0 %, o *Fessura notturna*) la tapparella si ferma prima dello 0 %, e Home Assistant mostra una cover come *chiusa* solo allo 0 %. Un'automazione che aspetta *chiusa* non scatta mai; usa invece la posizione, per esempio *la posizione attuale è al massimo 25*.

**Perché la tapparella prima scende fino in fondo e poi risale un po'?**
È il *prima chiusa*: quando la fase notturna porta una tapparella a una posizione sopra lo 0 %, prima si chiude completamente, così il modulo corregge la sua stima della posizione, poi si sposta alla posizione. Dopo *Corsa di riferimento dopo* movimenti senza un fine corsa succede lo stesso per qualsiasi movimento. Imposta *Corsa di riferimento dopo* a 0 per disattivare il conteggio (la notte continua a chiudere prima). Vedi [Tapparelle che non raggiungono mai un fine corsa](calibration.md#shutters-that-never-reach-an-end).

**Le mie tapparelle sono scese per l'abbagliamento in una mattina grigia. Perché?**
Nelle prime settimane l'integrazione non ha ancora appreso la potenza FV a cielo sereno per ogni posizione del sole (attributo del fattore sole `learned_days` sotto `learned_days_needed`) e usa una curva approssimativa ricavata dalla potenza di picco FV. Imposta *Inclinazione dei pannelli* e *Orientamento dei pannelli* dei tuoi pannelli (riconfigura il controller base) in modo che quella curva sia adatta; finché è giovane, un'entità meteo che segnala cielo nuvoloso impedisce anche il sole forte. Senza un'entità meteo, aggiungine una, oppure aumenta *Abbagliamento da* per le prime settimane.

**Ho fermato o invertito la tapparella mentre si muoveva, ed è tornata indietro. Perché?**
Dalla #108 un'inversione durante un movimento automatico viene riconosciuta come manuale. Un arresto a metà viene riconosciuto solo con un sensore di potenza del motore; senza, l'integrazione non distingue un arresto da un modulo lento e invia ancora una volta la sua posizione. Premi di nuovo l'interruttore, oppure usa poi il pulsante *Riprendi il controllo automatico*.

**Perché la mia tapparella si è aperta 20 minuti prima?**
Probabilmente la modalità vacanza: con l'interruttore *Vacanza* acceso (vedi il binary sensor *Assente* e la traccia della decisione del programma, `shift_morning` e `shift_evening`) ogni orario del programma si sposta fino a *Vacanza: spostamento orario fino a* minuti (30 per impostazione predefinita), diversi ogni giorno, così la casa sembra abitata. Spegni *Vacanza*, o imposta lo spostamento a 0, per orari esatti. Vedi [Assenza e vacanza](how-it-works.md#away-and-holiday).

**L'integrazione impara? Quanto ci vuole?**
Sì. Impara il valore a cielo sereno della tua potenza FV o dei tuoi sensori di luce per ogni posizione del sole: circa una settimana per le posizioni che il sole attraversa ogni giorno in questo momento, e le posizioni di un'altra stagione in quella stagione. Fino ad allora stima. Vedi [Apprendimento](how-it-works.md#learning-the-first-weeks).

**Quale potenza di picco FV inserisco: quella dei pannelli o dell'inverter?**
Quella dei pannelli: la somma delle loro potenze nominali in Wp (20 × 400 Wp = 8 kWp), anche quando l'inverter ha una potenza inferiore, e per tutti gli impianti di cui hai aggiunto i sensori FV. Un valore troppo basso fa raggiungere troppo facilmente il 100 % al fattore sole nelle prime settimane. Cambialo in *Riconfigura* del controller base.

**C'è il sole e il sole è sulla finestra, ma la tapparella non scende. Perché?**
La protezione dal caldo richiede anche calore: una temperatura esterna da 22 °C o una temperatura della stanza da 24 °C (o una previsione di giornata calda; quando nessuno è in casa entrambi i limiti sono inferiori di 3 °C). In una giornata soleggiata ma fresca lascia la tapparella aperta di proposito. Per il sole basso e abbagliante di autunno e inverno, attiva *Protezione antiabbagliamento*. L'elenco della decisione (*Perché?* nella card) mostra `too_cold` con i valori.

**Le festività del mio calendario comprendono giorni come la Festa della mamma.**
Un calendario di un'agenda online spesso elenca ricorrenze oltre alle festività ufficiali. *Configura → Festività*, secondo passo: deseleziona i giorni che per te sono lavorativi.

**Il mio sensore di luce sembra fermarsi a qualche migliaio di lux.**
Molti rilevatori di movimento misurano la luce solo fino a qualche migliaio di lux: sono saturi con qualsiasi luce diurna. Quando scegli i sensori di luce, il modulo mostra il valore più alto di ogni sensore negli ultimi 30 giorni e avvisa quando uno resta sotto i 10 000 lx. Usa un sensore esterno che arrivi a 50 000 lx o più, oppure scegli la potenza FV.

**Quale sensore di vento devo usare?**
Un anemometro riparato legge basso. La pagina della tempesta mostra i valori più alti degli ultimi 30 giorni; imposta i limiti in base a quelli. Un valore di raffica di un servizio meteo è spesso più rappresentativo.

**Le tapparelle si aprono o si chiudono più tardi di quanto dice il programma. Perché?**
Con la [soglia di luce del giorno](configuration.md#daylight-gate) attiva, un cambio aspetta il livello di luce. Il sensor *Prossima azione* mostra `light_gate`: `waiting` significa che il livello non è ancora raggiunto. Si muove comunque a *Apri non dopo* o *Chiudi non dopo*.

**Posso usare la soglia senza un sensore di luce?**
No. Le pagine della luce del giorno offrono le loro impostazioni solo con un sensore di luce, quello base o uno della tapparella. Senza, il programma funziona con l'orologio e il sole.

### La veneziana sale un po' dopo la protezione solare {#the-blind-goes-up-a-little-after-sun-protection}

È la *Breve salita* che apre le lamelle di una veneziana. Disattiva *Lamelle* se vuoi che restino chiuse, imposta a 0 il tempo di quella situazione, o scegline uno più breve. Vedi [Veneziane](configuration.md#venetian-blinds).

### Le lamelle non si aprono in una mattina buia {#the-slats-do-not-open-on-a-dark-morning}

*Mattina buia* richiede la soglia di luce del giorno con un sensore di luce, un valore sopra 0 e la veneziana nella posizione della notte. Dopo un'azione manuale il controllo automatico va prima in pausa. Un movimento breve non dà alcun passo dopo che la veneziana è salita.

## Risoluzione dei problemi {#troubleshooting}

| Problema | Cosa controllare |
|---|---|
| La tapparella non si muove | sensor *Motivo*: spento (interruttore *Controllo automatico*), manuale (pulsante *Riprendi*), gelo, oppure la tapparella è già all'obiettivo |
| Torna indietro dopo che l'ho mossa | *Dopo un'azione manuale* è *Ignora*, oppure è attiva una tempesta, oppure si applica un limite di temperatura (*Chiudi sopra* / *Chiudi sotto*): questi vengono prima della pausa manuale |
| Sale e scende con le nuvole | aumenta *Apri dopo*, oppure abbassa *Soleggiato da* |
| Il sole basso d'inverno entra nella stanza | attiva *Protezione antiabbagliamento* per quella tapparella; imposta *Posizione antiabbagliamento* e *Abbagliamento da* |
| La protezione dal caldo non agisce mai | binary sensor *Sole sulla finestra* (orientamento della finestra, elevazioni); sensor *Fattore sole*; i limiti di caldo |
| Mancano le festività | *Configura → Festività*: scegli il calendario, poi il secondo passo ne elenca i giorni. Un calendario che si carica in ritardo viene letto di nuovo quando diventa disponibile |
| La calibrazione si ferma presto o attende a lungo | imposta o controlla il *Sensore di potenza del motore* (a riposo deve leggere circa 0 W), oppure misura il *Tempo di corsa* |
| La tapparella resta *in apertura* o *in chiusura* | il *Sensore di potenza del motore* è bloccato sopra 5 W (la segnalazione di 0 W è andata persa). Smette di contare quando non ha riportato nulla per tempo di corsa × 1,5 + 30 s (180 s senza un tempo di corsa), al più tardi un minuto dopo. Esempio: tempo di corsa 40 s, quindi 90 s dopo l'ultima segnalazione |
| La card non è nel selettore delle card | ricarica il browser (dopo un aggiornamento la vecchia card può essere in cache) |
| Il modulo delle impostazioni rifiuta un valore | il messaggio dice quale: un orientamento deve essere 0–360°, l'elevazione minima del sole sotto quella massima, una posizione di calibrazione 1–99 senza duplicati, una riga di festività come `2026-12-24 name` o `12-31 name` |
| Nomi delle entità nella lingua sbagliata | *Configura → Lingua*; i nomi che hai cambiato tu restano |

**Log:** aggiungi a `configuration.yaml` e riavvia:

```yaml
logger:
  logs:
    custom_components.smart_shutter_control: debug
```

**Diagnostica:** *Impostazioni → Dispositivi e servizi → Smart Shutter Control → ⋮ → Scarica diagnostica* fornisce un unico file JSON per il controller base e ogni tapparella: le impostazioni, i valori di sole e meteo e, per ogni tapparella, la posizione, la fase, il motivo, la decisione di ogni regola, la prossima azione e l'ultimo comando. Le coordinate, il nome della posizione e le entità di persone e device tracker sono sostituiti da `**REDACTED**`. I nomi delle tapparelle e gli altri id delle entità restano nel file, quindi aprilo e controllalo prima di allegarlo a una segnalazione. Anche il sensor *Calibrazione* (attributi) e la cronologia di *Motivo* mostrano cosa ha deciso l'integrazione e perché.
