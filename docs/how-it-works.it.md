<!-- source: 913369877a87 -->
# Come funziona {#how-it-works}

Ogni minuto, e ogni volta che cambia un ingresso, l'integrazione decide per ogni tapparella dove dovrebbe trovarsi e la muove solo quando questo cambia.

## Regole e priorità {#rules-and-priorities}

Ogni regola può proporre una posizione. Vince la prima proposta in ordine di priorità; i *limiti* possono abbassarla; una proposta *finale* non viene modificata dalle regole successive.

| Priorità | Regola | Propone |
|---|---|---|
| 10 | tempesta | completamente aperta o completamente chiusa (finale) |
| 11 | gelo | non muovere (finale) |
| 12 | blocco | mantieni, completamente aperta o completamente chiusa, come impostato da un'automazione (finale) |
| 15 | limiti di temperatura | chiusa sopra *Chiudi sopra* o sotto *Chiudi sotto* (finale) |
| 20 | pausa manuale | lascia la tapparella dove è stata messa (finale) |
| 30 | dormire di più | chiusa durante le fasi di fessura e di giorno |
| 40 | protezione dal caldo | al massimo la posizione di ombreggiatura (limite) |
| 41 | protezione dall'abbagliamento | al massimo la posizione antiabbagliamento (limite) |
| 50 | inverno | chiusa tutto il giorno con freddo intenso; al crepuscolo, non alzare mai una tapparella chiusa (limite) |
| 60 | programma | la posizione della fase attuale |

Con l'interruttore *Controllo automatico (tutte le tapparelle)* spento, non viene interpellata alcuna regola (tempesta compresa): il *Motivo* è *in pausa* e nulla si muove da solo.

Poi la **posizione massima** limita ogni obiettivo automatico (tranne la chiusura completa). Il sensor *Motivo* dice quale regola ha deciso; il suo attributo `decision` elenca cosa ha detto **ogni** regola, in ordine di priorità: la posizione proposta (`target`, `cap` o `final`), se quella ha deciso (`applied`), oppure perché non ha proposto nulla (`why` con `values`), per esempio:

```yaml
- {rule: heat, priority: 40, result: none, why: too_cold, values: {outdoor: 9.5, limit: 22}}
- {rule: glare, priority: 41, result: cap, position: 40, applied: true, why: bright,
   values: {factor: 100, limit: 55}}
```

Codici: `off`, `night`, `below_horizon`, `above_overhang`, `not_facing` (il sole non è davanti alla finestra), `not_sunny`, `too_cold`, `waiting` / `leaving` (secondi fino alla fine del ritardo), `bright` / `not_bright` (fattore sole rispetto a *Abbagliamento da*), `not_day`, `phase`, `calm`, `no_frost`, `within_limits`, `no_pause`, `not_cold`, `locked` / `unlocked` (la regola del blocco) e, per i limiti minimi delle porte (elencati come `contacts`, prima di tutte le regole), `opened`, `opened_hold`, `tilted`, `tilted_hold` e `contacts_closed`. La card mostra l'elenco sotto **Perché?**. L'attributo non viene registrato nella cronologia (cambia a ogni valutazione).

![La card di una tapparella con l'elenco della decisione aperto: la protezione dal caldo limita il 100 % del giorno al 30 %](images/card-why.png)

**Si muove solo ai cambiamenti.** L'obiettivo del programma viene inviato quando inizia una fase, quando cambia un'impostazione o quando termina una regola di priorità più alta. Una tapparella spostata a metà di una fase viene lasciata lì fino alla fase successiva.

### Quale regola vince (esempi) {#which-rule-wins-examples}

Le regole vengono interpellate dall'alto; la prima con un obiettivo decide, i limiti possono solo abbassarlo. `cover.living_room` ha *Posizione massima* 100 %, *Posizione di protezione dal caldo* 30 %, *Posizione antiabbagliamento* 40 %. La sera alle 22:00 è notte (obiettivo 0 %), la fase di giorno vuole 100 %.

| Situazione | Proposte | Risultato | *Motivo* |
|---|---|---|---|
| Giorno, sole e 30 °C, sole sulla finestra | caldo: limite 30 %, programma: 100 % | 30 % | protezione dal caldo |
| Stesso, e sole forte (abbagliamento 40 %) | limite caldo 30 %, limite abbagliamento 40 % | 30 %: il limite più basso | protezione dal caldo |
| Stesso, e una tempesta (modalità *Estremo più vicino*) | tempesta (finale): gli altri vogliono 30 %, sotto 50 → fine corsa chiuso | 0 % | tempesta |
| Tempesta, e gli altri vogliono 100 % (nessun sole) | tempesta: 100 è almeno 50 → fine corsa aperto | 100 % | tempesta |
| Premi l'interruttore a muro alle 10:00 in mezzo a una fase di caldo | pausa manuale (finale) | resta dove l'hai messa fino alla fase successiva | manuale |
| 10:00, blocco *Forza apertura* impostato da un'automazione, sole e caldo | blocco (finale) | 100 % | bloccata |
| Stesso blocco, e gelo | gelo (finale, viene prima) | non si muove | gelo |
| Chiudi sotto 5 °C, esterno 3 °C, apri la tapparella a mano | limiti di temperatura (15) prima del manuale (20) | richiusa entro pochi secondi | limiti di temperatura |
| Giorno, nessun sole, 15 °C, dormire di più attivo | dormire di più 0 % | 0 % fino all'ora di «dormire di più» | dormire di più |
| Giorno, limite caldo 30 %, *Posizione massima* 80 % | limite caldo 30 %; il massimo limita solo verso l'alto | 30 % | protezione dal caldo |
| Il giorno vuole 100 %, *Posizione massima* 80 % | programma 100 % | 80 % | programma |
| Notte, *Posizione minima* 25 % | programma 0 % | 25 %, dopo aver chiuso prima completamente | programma |
| *Chiudi sopra* raggiunto, *Caldo: chiuso significa* = *Fessura* | limite di temperatura (finale), fessura | la fessura | limite di caldo |
| Porta aperta, *Posizione anti-chiusura fuori* 100 %, limite caldo 30 % | limite minimo dopo le regole | 100 % | protezione anti-chiusura fuori |
| Finestra a vasistas, *Posizione di ventilazione* 50 %, limite caldo 30 % | il limite minimo dopo le regole alza da 30 a 50 | 50 % | ventilazione |

Un limite minimo da un contatto può solo **alzare**: con la tapparella al 30 % e una posizione di ventilazione del 20 %, nulla si muove. Un limite massimo può solo abbassare: una tapparella già al 20 % non viene alzata al 30 % dalla protezione dal caldo.

```mermaid
flowchart LR
  I["ingressi: ora, sole, FV o lux, temperature, vento"] --> R["regole per priorità"]
  R --> L["posizione minima e massima"]
  L --> C["calibrazione: posizione reale → posizione del modulo"]
  C --> M["cover.set_cover_position, solo quando l'obiettivo cambia;<br/>completamente aperta/chiusa tramite cover.open_cover / close_cover"]
```

## La giornata di una tapparella {#the-day-of-a-shutter}

```mermaid
stateDiagram-v2
    [*] --> Notte
    Notte --> Fessura: ora della fessura (giorno feriale o fine settimana)
    Fessura --> Giorno: ora di apertura
    Notte --> Giorno: ora di apertura (nessuna fase di fessura)
    Giorno --> Crepuscolo: tramonto + minuti del crepuscolo
    Crepuscolo --> Notte: tramonto + minuti di chiusura, entro non prima / non dopo
    Giorno --> Notte: (nessuna fase di crepuscolo)
```

I giorni del fine settimana e le festività usano gli orari del fine settimana. Con *Non prima dell'alba* il mattino aspetta il sole. Alba e tramonto sono calcolati in base alla posizione impostata in Home Assistant.

### Soglia di luce del giorno {#daylight-gate}

Con la [soglia di luce del giorno](configuration.md#daylight-gate) i cambi del mattino, del crepuscolo e della notte aspettano il livello di luce di un sensore esterno. L'ora prevista è il momento più vicino possibile; il cambio avviene quando il livello ha retto per il tempo richiesto, e al più tardi a *Apri non dopo* o *Chiudi non dopo*.

```mermaid
stateDiagram-v2
    [*] --> Attesa: ora prevista raggiunta
    Attesa --> Rilasciato: il livello ha retto per il tempo richiesto
    Attesa --> Ripiego: ora limite raggiunta
    Rilasciato --> [*]: giorno successivo
    Ripiego --> [*]: giorno successivo
```

Una volta rilasciato, un cambio resta rilasciato per quel giorno: il livello di luce non viene più considerato. Senza un sensore di luce, con un sensore illeggibile all'ora limite o con la soglia spenta, il programma funziona come ha sempre fatto.

### Posizione notturna e corsa di riferimento {#night-position-and-reference-run}

La fase notturna va alla *Posizione notturna* (0 % = chiusa), alla fessura con *Fessura notturna*, oppure alla *Posizione minima* quando è più alta. Sopra lo 0 % la tapparella prima si chiude completamente (*prima chiusa*), così il modulo corregge la sua stima della posizione ogni notte.

Un modulo esegue le posizioni intermedie in base alla propria stima del tempo di corsa e la corregge solo a un fine corsa. L'integrazione conta i comandi di posizione dall'ultima volta che la tapparella ha raggiunto un fine corsa (anche a mano, o con i pulsanti del modulo stesso). Dopo *Corsa di riferimento dopo* movimenti (4 per impostazione predefinita), il movimento automatico successivo va prima a un fine corsa e poi alla sua posizione. Il fine corsa è quello con il percorso più breve; quello aperto viene escluso sotto una *Posizione massima* del 100 % (qualcosa potrebbe bloccare la tapparella), quello chiuso mentre un contatto di porta o di finestra a vasistas la tiene sollevata. Non durante il gelo, una pausa manuale, un blocco `hold` o la calibrazione; una tempesta va comunque a un fine corsa. Il sensor *Motivo* della card mostra `reference_run` mentre ne è in corso una. Vedi [Tapparelle che non raggiungono mai un fine corsa](calibration.md#shutters-that-never-reach-an-end).

## Sole sulla finestra {#sun-on-the-window}

L'integrazione calcola la posizione del sole (algoritmo NOAA, circa 0,1°) e l'angolo di incidenza `i` tra il sole e la normale della finestra verso l'esterno:

```
cos i = sin α · cos β + cos α · sin β · cos(γ − A)
```

con elevazione del sole `α`, azimut del sole `γ`, orientamento della finestra `A` e inclinazione della finestra `β`. Il sole è **sulla finestra** quando è sopra l'orizzonte, tra l'elevazione minima e massima del sole della tapparella, e `i` è sotto il massimo angolo di incidenza (85°).

**Orizzonte.** Edifici e alberi schermano un sole basso a altezze diverse in direzioni diverse. Premi il pulsante *Il sole ha lasciato la finestra* (sul dispositivo della tapparella, o nella card mentre la protezione dal caldo o dall'abbagliamento ha abbassato la tapparella) nel momento in cui il sole scompare dietro qualcosa: la direzione e l'elevazione attuali del sole diventano un punto dell'orizzonte della finestra, e il sole è subito fuori dalla finestra. Un punto entro 3° di direzione sostituisce uno più vecchio. Tra i punti l'orizzonte è interpolato; i punti più esterni valgono per altri 15°; altrove si applica solo *Elevazione minima del sole*. Conta il più alto dei due. Visualizza e modifica i punti in *Riconfigura → Orizzonte*.

## C'è il sole? {#is-it-sunny}

Il controller base usa **una** sola sorgente del sole: potenza FV o sensori di luce (lux), mai entrambe.

Entrambe sono una misura diretta dell'irraggiamento solare, ma il loro valore a cielo sereno dipende dai pannelli o da dove si trova il sensore. L'integrazione lo **impara**: il cielo è diviso in celle di posizione del sole (10° × 5°) e per ciascuna cella conserva il valore giornaliero alto (95º percentile) degli ultimi 30 giorni. Il **fattore sole** è il valore attuale come quota di quel riferimento. Soleggiato da 60 %, non più soleggiato sotto il 45 %.

Finché una cella non ha 7 giorni di storico:

| Sorgente del sole | Allora |
|---|---|
| Potenza FV | una curva approssimativa a cielo sereno ricavata dalla potenza di picco FV, se impostata |
| Sensori di luce | soleggiato da un limite fisso (30 000 lx), non soleggiato sotto l'80 % di esso |

La curva FV approssimativa usa l'angolo di incidenza del sole sui pannelli (*Inclinazione dei pannelli* e *Orientamento dei pannelli*), quindi con un sole basso d'inverno su pannelli inclinati ci si aspetta molto più che su pannelli piani. Modella solo la luce solare diretta; con il sole basso la maggior parte della potenza FV è luce diffusa, quindi la curva non scende mai sotto il suo valore per pannelli piani con il sole a **10°**. Finché il riferimento è giovane, partecipa la condizione dell'entità meteo: sotto i 10° decide (`sunny` o `partlycloudy`: soleggiato), e da 10° un cielo non soleggiato (`cloudy`, `rainy`, `fog`, …) pone il veto al sole forte. Il fattore viene comunque mostrato; `source` è allora `pv_peak_weather`. Una giornata grigia non conta quindi come sole forte. Gli attributi `learned_days` e `learned_days_needed` del fattore sole mostrano a che punto è l'apprendimento della cella attuale.

Senza valori (o senza una sorgente del sole) usa la condizione dell'entità meteo e, in mancanza, solo la geometria.

### Apprendimento (le prime settimane) {#learning-the-first-weeks}

L'integrazione si **addestra da sola** sul tuo impianto: non sa in anticipo quanta potenza FV o quanta luce danno i tuoi sensori con il cielo sereno. Lo impara dai valori che vede, per cella di cielo.

- Una cella è considerata affidabile dopo **7 giorni** con dati. Una cella riceve dati solo mentre il sole è al suo interno, quindi le celle di mezzogiorno si imparano per prime, quelle del primo mattino e della tarda sera più tardi e le posizioni del sole di un'altra stagione solo in quella stagione: l'apprendimento prosegue durante l'anno.
- Ogni cella conserva gli **ultimi 30 giorni**, quindi il riferimento segue le stagioni, pannelli sporchi o puliti, un albero cresciuto o tagliato, o pannelli aggiuntivi.
- Finché una cella non è appresa, l'integrazione usa la curva approssimativa ricavata dalla *Potenza di picco FV* (o il limite fisso in lux) e, da 10° in su, la condizione dell'entità meteo (vedi sopra). Il sensor *Fattore sole* mostra quale: l'attributo `source` è `pv_peak` o `pv_peak_weather` (sensori di luce: `lux_limit`) durante l'apprendimento, `learned` (sensori di luce: `lux_learned`) dopo; `learned_days` e `learned_days_needed` mostrano a che punto è la cella attuale.
- La temperatura esterna media su 24 ore della modalità inverno parte all'installazione: nel primo giorno copre le ore trascorse da allora.

Cosa fare durante l'apprendimento:

- Inserisci la *Potenza di picco FV* dei pannelli (vedi [Configurazione](configuration.md#sources)), l'*Inclinazione dei pannelli* e l'*Orientamento dei pannelli*, e un'entità meteo: meglio è la curva approssimativa, meglio vanno le prime settimane.
- Non regolare *Soleggiato da* o *Abbagliamento da* in base a ciò che accade nella prima settimana: riguarda quando `source` è `learned` per le ore del giorno che contano.
- Nulla si perde con un aggiornamento o un riavvio: i valori appresi sono memorizzati. Rimuovere il controller base fa ricominciare l'apprendimento.

Esempio: installata il 1° marzo, `cover.living_room` è rivolta a sud. Le celle intorno a mezzogiorno hanno i loro 7 giorni verso l'8 marzo. Anche una cella del mattino che il sole attraversa per mezz'ora al giorno nei giorni sereni ha allora 7 giorni di dati. L'integrazione conta i giorni con dati, non i giorni di sole: i giorni grigi abbassano a malapena il riferimento, perché è il valore alto (95º percentile) dei giorni. Una cella appresa in una settimana senza alcun cielo sereno parte troppo bassa e si corregge nei successivi giorni sereni. Il sole sale ogni settimana in primavera, quindi a maggio il sole di mezzogiorno si trova in celle in cui non è mai stato a marzo: quelle apprendono a maggio.

**Sensori di luce:** conta il più alto dei sensori del controller base. Una tapparella può avere un proprio **sensore di luce della facciata**; quel sensore decide allora per quella tapparella, con un proprio riferimento appreso. Molti sensori di movimento misurano solo fino a qualche migliaio di lux e non distinguono il sole da una nuvola luminosa: la pagina delle sorgenti mostra il valore più alto di ogni sensore negli ultimi 30 giorni.

### Fattore sole e soglia di abbagliamento: esempi {#sun-factor-and-glare-threshold-examples}

**Riferimento appreso (FV).** `sensor.pv_power` ha raggiunto 4 000 W nei giorni più sereni intorno a questa posizione del sole (il riferimento). Allora:

| `sensor.pv_power` | Fattore sole | Soleggiato? |
|---|---|---|
| 1 600 W | 40 % | no |
| 2 400 W | 60 % | sì, da qui |
| 2 000 W | 50 % | ancora sì (lo stato di soleggiato viene mantenuto fino al 45 %) |
| 1 700 W | 42 % | no, sotto il 45 % (1 800 W) |
| 2 800 W | 70 % | sì; con *Abbagliamento da* 70 % parte la protezione antiabbagliamento |
| 2 200 W | 55 % | ancora abbagliamento (tiene fino a 15 punti sotto *Abbagliamento da*) |
| 2 000 W | 50 % | l'abbagliamento termina |

**Riferimento giovane, potenza di picco FV.** Con 5 kWp, pannelli a 35° rivolti a sud e il sole a elevazione 55° esattamente a sud, il sole è dritto sui pannelli: la curva approssimativa prevede 0,8 × 5 000 W = 4 000 W. Soleggiato da 2 400 W. Un cielo grigio segnalato dall'entità meteo pone comunque il veto da 10° di elevazione in su.

**Riferimento giovane, sensore di luce.** Il limite fisso di 30 000 lx corrisponde a un riferimento di 50 000 lx. 35 000 lx è il 70 %, quindi raggiunge appena *Abbagliamento da* 70 %; soleggiato da 30 000 lx, non soleggiato sotto i 24 000 lx.

Aumenta *Abbagliamento da* (80 %) se la tapparella si abbassa per una luce che non ti dà fastidio; abbassalo (50 %) per reagire prima.

## Protezione dal caldo {#heat-protection}

Quando il sole è sulla finestra, c'è il sole e fa caldo (temperatura esterna o della stanza pari o superiore al limite), la tapparella scende alla sua posizione di protezione dal caldo dopo 5 minuti. Risale 20 minuti dopo che una di queste condizioni cessa, o subito quando il sole ha superato la finestra. Le nuvole di passaggio non la fanno salire e scendere.

La protezione dal caldo parte anche quando non è disponibile né una temperatura esterna né una della stanza (conta come caldo). Dopo un riavvio, una tapparella le cui condizioni sono già soddisfatte va subito alla posizione di protezione dal caldo, senza i 5 minuti. Pausa manuale, dormire di più e blocco sopravvivono a un riavvio.

**Giornata calda.** Con un'entità meteo, l'integrazione legge la massima di oggi dalla sua previsione giornaliera all'avvio (anche quando l'entità meteo è disponibile) e ogni 30 minuti. Quando raggiunge *Giornata calda da (previsione)* (28 °C; una tapparella può usare un proprio valore), la protezione dal caldo non aspetta più la temperatura esterna o della stanza: in una giornata così la tapparella scende non appena il sole è sulla finestra e c'è il sole, dopo gli stessi 5 minuti, anche in una mattina fresca. Vuoto nelle opzioni base disattiva questa funzione; senza un'entità meteo o una previsione giornaliera non cambia nulla.

**Posizione di ombreggiatura dal sole.** Con *Parte inferiore della finestra sopra il pavimento*, *Altezza della finestra* (o quella della calibrazione) e *Sole nella stanza* impostate, la protezione dal caldo e dall'abbagliamento abbassano la tapparella solo quanto serve per tenere il sole diretto entro quella profondità sul pavimento. Per una finestra verticale, con elevazione del sole `e` e `γ` l'angolo orizzontale del sole rispetto alla normale della finestra, l'angolo di profilo è `tan φ = tan e / cos γ`; la luce attraverso la parte alta di un'apertura `o` sopra il bordo inferiore del vetro `s` arriva a `(s + o) / tan φ` dentro la stanza, quindi

```
o = depth · tan φ − s          position = 100 · o / window height
```

La posizione è arrotondata per difetto a 10 %, mai sotto la *Posizione di protezione dal caldo* / *Posizione antiabbagliamento* fissa, e cambia al massimo una volta ogni 15 minuti. Un sole alto d'estate lascia quindi aperta la maggior parte della finestra; un sole basso la chiude fino alla posizione fissa. Una finestra inclinata mantiene la posizione fissa. *Sole sulla finestra* mostra la posizione calcolata come `shading_from_depth`.

## Protezione dall'abbagliamento {#glare-protection}

La protezione dal caldo richiede calore; un sole basso d'inverno può abbagliare in una giornata fredda. La **protezione dall'abbagliamento** (interruttore per tapparella, spento per impostazione predefinita) abbassa la tapparella alla sua **posizione antiabbagliamento** dopo 5 minuti quando:

- il sole è su **questa finestra** (stessi orientamento, inclinazione, massimo angolo di incidenza ed elevazioni del sole della protezione dal caldo), quindi una finestra a nord non reagisce mai a un sole a sud;
- il sole è **forte**: il fattore sole (potenza FV o luce come quota del suo valore a cielo sereno, oppure il fattore proprio del sensore di luce della facciata) è pari o superiore a *Abbagliamento da* (70 %). Senza un fattore sole decide *Soleggiato*;
- è la fase di **giorno** del programma (non fessura, crepuscolo o notte).

Non guarda la temperatura e agisce anche in inverno. Una volta abbassata resta giù finché il fattore sole non è 15 punti sotto *Abbagliamento da*; risale 20 minuti dopo che una condizione viene meno, subito quando il sole lascia la finestra o la fase di giorno termina. Con anche la protezione dal caldo attiva, vince la posizione più bassa.

## Azionamento manuale {#manual-operation}

Un cambio di posizione che l'integrazione non ha inviato è **manuale**: un interruttore a muro, un telecomando, l'app del modulo, oppure la cover e le entità *Apertura* dell'integrazione. Con un sensore di potenza del motore un movimento manuale viene visto entro un secondo. Vale anche mentre è l'integrazione stessa a muovere la tapparella: premere l'interruttore contro la direzione di un movimento automatico, o fermarla a metà (con un sensore di potenza), conta come manuale e l'integrazione non invia di nuovo la sua posizione. Allora:

| Dopo un'azione manuale | Effetto |
|---|---|
| pausa fino alla fase successiva (predefinito) | il controllo automatico lascia stare la tapparella fino al prossimo cambio di fase |
| pausa per un po' | … per *Pausa dopo un'azione manuale* (120 min) |
| ignora | nessuna pausa |

Il controllo automatico **riprende**:
- quando la pausa termina (la tapparella si sposta allora alla posizione voluta);
- con il pulsante *Riprendi il controllo automatico*, o accendendo *Controllo automatico*: la tapparella si muove subito;
- quando sposti la tapparella a mano alla posizione che il controllo automatico vuole comunque.

Un'azione manuale termina anche «dormire di più». La tempesta agisce comunque durante una pausa, come i limiti di temperatura (vengono prima della pausa).

**Esempi** per `cover.living_room`, con la *pausa fino alla fase successiva* predefinita. La fase di giorno inizia alle 07:00, il crepuscolo alle 20:00:

| Ora | Cosa succede | Risultato |
|---|---|---|
| 09:00 | chiudi la tapparella con l'interruttore a muro | in pausa; protezione dal caldo e programma la lasciano stare |
| 15:00 | ancora in pausa, il sole è sulla finestra e ci sono 30 °C | resta chiusa; nessun movimento per il caldo |
| 20:00 | inizia la fase di crepuscolo | pausa finita; la tapparella si sposta alla posizione del crepuscolo |

Con *pausa per un po'* (120 min), lo stesso interruttore alle 09:00 restituisce il controllo alle 11:00: la tapparella si sposta allora a ciò che è voluto. Con *ignora* non c'è alcuna pausa: la valutazione successiva (entro pochi secondi) invia di nuovo la posizione voluta, quindi la tapparella torna indietro quasi subito. Usalo se vuoi che l'interruttore a muro dia solo una spinta, non una sostituzione.

Se alle 09:00 la posizione voluta è 100 % e apri la tapparella al 100 % a mano, la pausa termina subito (hai fatto ciò che il controllo automatico vuole).

## Blocchi {#locks}

Un'automazione può bloccare una tapparella con l'[azione](actions.md) `smart_shutter_control.set_lock`, oppure puoi impostare il select *Blocco* della tapparella. Il blocco è una regola a sé e, finché è attivo, decide per tutto ciò che viene dopo. Le modalità:

| Modalità | La tapparella |
|---|---|
| *Mantieni* | non viene mossa dall'integrazione; resta dov'è |
| *Forza apertura* | va completamente aperta (100 %), anche oltre la *Posizione massima*: un ordine esplicito, come l'azionamento manuale |
| *Forza chiusura* | va completamente chiusa (0 %) |
| *Nessuno* | non è bloccata |

**Ordine.** Prima viene la tempesta, poi il gelo, poi il blocco: in una tempesta la tapparella va alla posizione di tempesta e con il gelo non viene mossa, qualunque cosa dica il blocco; il blocco si applica di nuovo quando terminano. Limiti di temperatura, pausa manuale, dormire di più, protezione dal caldo e dall'abbagliamento, inverno e programma non vengono usati finché il blocco è attivo.

**Limiti minimi delle porte.** I limiti minimi di anti-chiusura fuori e di ventilazione si applicano dopo le regole (vedi sotto): una tapparella su *Forza chiusura* viene comunque alzata alla sua posizione di anti-chiusura fuori o di ventilazione mentre la porta è aperta o la finestra è a vasistas, e poi torna chiusa. Il *Motivo* è allora *protezione anti-chiusura fuori* o *ventilazione*.

**Come termina un blocco.**

- La sua durata è trascorsa (un blocco impostato senza durata dura finché non viene terminato).
- L'azione con modalità *Nessuno*, oppure il select impostato su *Nessuno*.
- Qualsiasi azione manuale su quella tapparella (interruttore a muro, telecomando, app, o la cover o l'entità di apertura dell'integrazione): il blocco termina e segue la consueta [gestione manuale](#manual-operation).
- Il pulsante *Riprendi il controllo automatico*, che termina anche una pausa manuale.

Quando un blocco termina, la tapparella si sposta a ciò che vuole il controllo automatico. Un nuovo blocco sostituisce quello attivo, con la sua modalità e l'ora di fine. Con l'interruttore *Controllo automatico* della tapparella spento, o *Controllo automatico (tutte le tapparelle)* spento, nulla si muove; il blocco viene conservato e si applica di nuovo quando il controllo è di nuovo attivo, a meno che sia scaduto. Un blocco e la sua ora di fine sopravvivono a un riavvio. Mentre l'assistente di calibrazione è in esecuzione, il blocco attende.

Il sensor *Motivo* mostra *bloccata* e la traccia della decisione dice quale modalità.

**Esempi.** `cover.living_room` ha un programma giornaliero e la protezione dal caldo:

| L'automazione imposta | Alle 14:00, sole e 30 °C | Risultato |
|---|---|---|
| `hold`, 120 minuti, alle 13:00 | la protezione dal caldo vuole 30 % | la tapparella resta dov'è fino alle 15:00; poi si sposta al 30 % |
| `force_open`, nessuna durata | scenderebbe | 100 % finché il blocco non viene impostato su `none` |
| `force_closed` per 60 minuti (film) | – | 0 % finché l'ora non è finita; poi ciò che vogliono le regole |
| `hold`, poi premi l'interruttore a muro | – | il blocco termina; segue la consueta pausa manuale |
| `hold` mentre il vento supera il limite | decide la tempesta | la tapparella va alla posizione di tempesta; il blocco `hold` si applica di nuovo dopo la tempesta |

## Anti-chiusura fuori e ventilazione {#lockout-and-ventilation}

Un contatto aperto alza subito la tapparella alla sua posizione anti-chiusura fuori e la tiene lì finché la porta o la finestra è aperta. Una pausa manuale in corso termina, ma un movimento manuale mentre è aperto viene rispettato. In una tempesta il limite minimo di anti-chiusura fuori significa completamente aperta e può superare la posizione massima. Aperto e a vasistas insieme usano il limite minimo di anti-chiusura fuori.

Un contatto a vasistas tiene la tapparella alla posizione di ventilazione, o alla fessura quando *Posizione di ventilazione* è vuota. La ventilazione è comfort: la posizione massima e la tempesta si applicano comunque.

Nulla si muove durante il gelo (la tapparella potrebbe essere congelata), durante la calibrazione, con l'interruttore *Automatico* della tapparella spento o con l'intera integrazione in pausa. Un contatto non disponibile mantiene il suo ultimo stato.

Quando un contatto si chiude, il limite minimo continua per un minuto, così una breve entrata o uscita non muove la tapparella. Dopo il mantenimento, la tapparella va alla posizione voluta dalle regole. Il *Motivo* è *protezione anti-chiusura fuori* o *ventilazione* mentre il contatto la alza o la tiene.

**Esempi.** `cover.living_room` ha *Posizione anti-chiusura fuori* 100 %, *Posizione di ventilazione* 30 %, *Posizione massima* 80 %, e il programma l'ha chiusa (0 %) per la notte. `binary_sensor.terrace_door` è il contatto aperto, `binary_sensor.kitchen_window` quello a vasistas:

| Momento | Risultato |
|---|---|
| 22:00 la porta della terrazza si apre | la tapparella va al 100 % (sopra il massimo: prima la sicurezza) |
| 22:05 la porta si chiude | resta al 100 % per 60 s, poi va allo 0 % |
| 22:10 la porta è chiusa e la finestra è a vasistas (la tapparella della finestra della cucina funziona allo stesso modo) | la tapparella va al 30 % e vi resta |
| 22:15 entrambe aperte e a vasistas | 100 %: vince l'aperto |
| in una tempesta con la porta della terrazza aperta | 100 %: il limite minimo di anti-chiusura fuori significa completamente aperta |
| gelo, porta aperta | non si muove: la tapparella potrebbe essere congelata |
| *Posizione di ventilazione* vuota | la tapparella va alla fessura, lo spiraglio più piccolo sopra la chiusura |

## Il movimento è arrivato? {#did-the-move-arrive}

Dopo ogni posizione che l'integrazione invia (automatica, o tramite le sue entità), controlla che la tapparella ci sia arrivata: con un sensore di potenza del motore quando il motore si è fermato (al più presto dopo 10 s, così viene notato anche un comando che non ha mai avviato il motore), senza dopo 1,5 × il tempo di corsa + 30 s (180 s quando il tempo di corsa non è noto). Chiede al modulo la sua posizione e accetta ±2 %. Se la tapparella non è lì, lo stesso comando viene inviato **ancora una volta**. Se nemmeno questo arriva, il binary sensor *Bloccata* si accende e compare una segnalazione di riparazione in *Impostazioni → Riparazioni*; entrambi scompaiono al movimento successivo che arriva. Un movimento manuale nel frattempo (interruttore a muro, telecomando) annulla il controllo. Lo annulla anche **Ferma** sull'entità cover propria dell'integrazione: un movimento che hai fermato non viene inviato di nuovo. Il controllo automatico prosegue come al solito: essere bloccata non impedisce la decisione successiva.

## Tempesta {#storm}

Tempesta finché la velocità del vento o le raffiche sono pari o superiori al loro limite, fino a 15 minuti dopo l'ultimo valore sopra di esso. Durante una tempesta una tapparella con controllo automatico è **solo completamente aperta o completamente chiusa**, mai a metà (le lamelle semiaperte prendono vento):

- *Estremo più vicino* (predefinito): il fine corsa più vicino a ciò che le altre regole vogliono ora. Una tapparella bloccata aperta di giorno si chiude quando inizia la sera.
- *Completamente aperta* o *Completamente chiusa*: sempre quel fine corsa.
- Una tapparella la cui posizione massima è sotto il 100 % si chiude.

Un movimento manuale a una posizione intermedia viene riportato a un fine corsa entro pochi secondi; il trascinamento nella card si aggancia a un fine corsa.

Una veneziana ignora *Posizione di tempesta* e la posizione massima: sale sempre completamente.

| Situazione | Tapparella | Veneziana |
|---|---|---|
| tempesta, *Estremo più vicino*, massimo 100 % | fine corsa più vicino | 100 % |
| tempesta, massimo 80 % | 0 % | 100 % |
| tempesta, *Completamente chiusa* | 0 % | 100 % |

### Calma più lunga al buio {#longer-calm-in-the-dark}

Una tapparella o una veneziana che riscende di notte è rumorosa, quindi il rilascio può essere più severo mentre il sole è sotto l'orizzonte. I limiti al buio non avviano mai una tempesta, impediscono solo che una in corso termini. Un esempio con *Tempesta: velocità del vento da* 22 km/h, *La tempesta termina dopo* 10 min, *Al buio: la tempesta termina dopo* 70 min e *Al buio: calma sotto (vento)* 14 km/h:

| Ora | Vento | Risultato |
|---|---|---|
| 23:00 | 25 km/h | tempesta, completamente su |
| 23:10 | 18 km/h | sotto il limite di tempesta ma non calma: l'attesa riparte |
| 23:30 | 8 km/h | calma, l'ultima agitazione era alle 23:10 |
| 00:20 | 8 km/h | 70 minuti dopo le 23:10: la tempesta termina, si applica di nuovo la posizione notturna |

Di giorno lo stesso vento di 18 km/h non ritarderebbe nulla: la tempesta termina 10 minuti dopo l'ultimo valore di 22 km/h o più. L'attributo `until` del sensore di tempesta mostra la fine prevista.

## Veneziane: le lamelle {#venetian-blinds-the-slats}

(Sperimentale.) Ogni situazione ha la propria apertura delle lamelle: dopo la protezione solare, una mattina buia (la soglia di luce del giorno è in attesa), il giorno, il crepuscolo e la notte (vedi [Veneziane](configuration.md#venetian-blinds)). Quando la veneziana si trova dove dovrebbe e la situazione vuole un'apertura diversa da quella che hanno le lamelle, il controller la imposta: con la posizione di inclinazione, o con una breve salita. Una tempesta, il gelo, un blocco, i contatti delle finestre e una pausa manuale non danno alcun passo delle lamelle. Dopo una breve salita la veneziana si trova qualche punto percentuale più in alto del suo obiettivo; il controller lo ricorda e non la rimanda giù, il che chiuderebbe le lamelle. Le segnalazioni durante il movimento non vengono scambiate per azionamento manuale; un movimento verso il basso durante il passo sì.

## Gelo {#frost}

A o sotto il limite di gelo le tapparelle non si muovono automaticamente: potrebbero essere congelate al telaio. Il gelo termina 60 minuti dopo che la temperatura è salita sopra il limite. La tempesta agisce comunque durante il gelo.

## Inverno {#winter}

La modalità inverno è attiva finché la temperatura esterna media, pesata nel tempo, delle ultime 24 ore è sotto i 12 °C (o quando il select *Modalità inverno* è su *Acceso*). In inverno:

- a −5 °C o sotto una tapparella resta **chiusa tutto il giorno** come isolamento (un'azione manuale la sostituisce);
- la sera una tapparella aperta va alla posizione del crepuscolo e poi si chiude come al solito, ma una tapparella già chiusa **resta chiusa**;
- con il sole sulla finestra durante il giorno il programma la apre per il calore solare gratuito (la protezione dal caldo non agisce con il freddo).

## Assenza e vacanza {#away-and-holiday}

La casa è considerata **vuota** quando l'entità di presenza (una zona, persona, device tracker, gruppo o binary sensor, impostata in *Assenza e vacanza*) ha indicato per *Assente dopo* (15 minuti) senza interruzioni che nessuno è in casa, oppure quando l'interruttore *Vacanza* è acceso. Il rientro conta subito. Uno stato `unknown` o `unavailable` conta come presenza in casa, quindi nulla cambia se un sensore si interrompe. Dopo un riavvio con nessuno in casa la casa è considerata di nuovo vuota *Assente dopo* dall'avvio. Senza un'entità di presenza la casa non è mai vuota, a meno che sia vacanza. Il binary sensor *Assente* la mostra.

Mentre si è assenti:

- La **protezione dal caldo** parte a temperature più basse: entrambi i limiti sono inferiori di *Assente: protezione dal caldo più bassa di* (3 °C), per ogni tapparella, anche per una con limiti propri. La posizione di ombreggiatura, il sole, il controllo di soleggiato e il limite di previsione di giornata calda restano come sono. Esempio: con i valori predefiniti una tapparella ombreggia a una temperatura esterna di 22 °C o a una temperatura della stanza di 24 °C; durante l'assenza ombreggia a **19 °C o 21 °C**.
- La **protezione dall'abbagliamento** non fa nulla. Una tapparella abbassata per l'abbagliamento risale con il consueto ritardo di apertura.
- Tutto il resto (programma, inverno, tempesta, gelo, blocchi, azionamento manuale, porte e finestre) resta invariato. Con tempo fresco non c'è ombreggiatura aggiuntiva: il guadagno solare invernale resta.

Quando qualcuno rientra, i consueti limiti si applicano di nuovo alla valutazione successiva. La protezione dal caldo termina allora con il consueto ritardo di apertura, così una tapparella non salta su nel momento in cui si apre la porta.

### Vacanza: una casa che sembra abitata {#holiday-a-lived-in-house}

In vacanza ogni orario del programma si sposta un po', così le tapparelle non si aprono e non si chiudono ogni giorno esattamente allo stesso minuto. Il mattino (fessura e apertura) si sposta di un numero casuale di minuti, la sera (crepuscolo e chiusura) di un altro, ciascuno tra −*Vacanza: spostamento orario fino a* e +*Vacanza: spostamento orario fino a* (30 minuti per impostazione predefinita). L'ordine fessura → apertura e crepuscolo → chiusura viene mantenuto.

- Gli spostamenti differiscono per giorno e per tapparella, ma non per riavvio: derivano da un numero casuale generato una volta e memorizzato, dalla data e dalla tapparella, quindi un riavvio o un ricaricamento dà gli stessi orari per lo stesso giorno.
- Lo spostamento viene **dopo** i consueti limiti, quindi in vacanza una tapparella può aprirsi fino a 30 minuti prima dell'alba o chiudersi fino a 30 minuti dopo l'ora di chiusura più tarda.
- Gli orari dei giorni feriali e del fine settimana seguono il calendario come al solito. *Dormire di più* resta invariato.

Esempio: una tapparella che si apre alle 07:30 si apre alle 07:12 in un giorno di vacanza (spostamento del mattino −18) e alle 07:51 in un altro (+21). La sera si sposta in modo indipendente: con una chiusura alle 20:00 e uno spostamento serale di +21 si chiude alle 20:21. La traccia della decisione del programma mostra gli spostamenti di oggi come `shift_morning` e `shift_evening` (minuti). Assenza e vacanza non aggiungono alcun nuovo motivo: una tapparella in protezione dal caldo mostra comunque *Sole*.

L'integrazione non attiva mai *Vacanza* da sola; usa un'automazione (un calendario, una lunga assenza) se lo vuoi.
