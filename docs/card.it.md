<!-- source: 6161fc708e6a -->
# Card di Lovelace {#lovelace-card}

L'integrazione include una card e la aggiunge a ogni dashboard: nessuna risorsa da aggiungere. Scegli **Smart Shutter** nel selettore delle card, oppure aggiungila in YAML.

![Una tapparella](images/card-light.png)

## Una tapparella {#one-shutter}

```yaml
type: custom:smart-shutter-card
device_id: <the shutter's device>
```

Per usare la card in YAML, copia il *dispositivo* della tapparella dall'indirizzo della pagina del dispositivo oppure sceglilo nell'editor della card.

- **Disegno:** la tapparella nella sua posizione reale (calibrata). Trascina la maniglia blu sulla barra inferiore in su o in giù: una barra d'ombra mostra l'obiettivo e, al rilascio, la tapparella si sposta lì. Solo la maniglia muove la tapparella, quindi scorrere sul disegno con il telefono non fa nulla. Conta come azione manuale, perciò il controllo automatico va in pausa (vedi *Azionamento manuale*). Durante una tempesta l'obiettivo si aggancia a completamente aperta o completamente chiusa.
- **Tastiera:** metti a fuoco il disegno; ↑/↓ 5 %, Pag↑/Pag↓ 25 %, Home aperta, Fine chiusa, Invio per muovere, Esc per annullare.
- **Lamelle:** la luce filtra tra le lamelle ogni volta che la tapparella non è completamente chiusa, anche nella posizione a fessura (barra sul davanzale, spazi aperti); solo a tapparella completamente chiusa le lamelle sono premute l'una contro l'altra.

    ![La posizione a fessura](images/card-slit.png)

- **La vista dalla finestra:** un paesaggio a fumetto dietro la tapparella con la luce reale (notte con stelle, crepuscolo, giorno), il meteo (nuvole, pioggia, neve, nebbia, fulmini), il sole e la luna (con la sua fase) al loro posto come si vedono da questa finestra, le foglie della stagione e alberi che ondeggiano con il vento (più forte in una tempesta). A tapparella completamente chiusa non si vede nulla; altrimenti la vista si vede attraverso le fessure e sotto la barra inferiore. Con il movimento ridotto tutto resta fermo.
    - **Per finestra:** ogni orientamento della finestra ha il suo paesaggio, il cielo è più chiaro e più caldo dal lato del sole e un arco tratteggiato mostra il percorso del sole di oggi da est a ovest, per quanto lo vede questa finestra (una finestra a nord d'inverno non ne vede nessuno).
    - **Nuvole coerenti con la luce:** la quantità di nuvole segue la copertura nuvolosa. Di giorno la luce misurata (potenza FV o sensori di luce, oppure il sensore di luce della facciata della finestra) conta tre volte più dell'entità meteo, che riporta i dati per un'area ampia. Un sole visibile ma non luminoso ha davanti una nuvola grigia; quando il sole rompe le nuvole per un po', la nuvola si sposta di lato.

| Giornata estiva | Tempesta autunnale | Luna piena | Neve |
|---|---|---|---|
| ![Estate](images/card-view-summer.png) | ![Tempesta](images/card-view-storm.png) | ![Notte](images/card-view-night.png) | ![Neve](images/card-view-snow.png) |

- **Posizione massima:** un segno arancione a sinistra della finestra quando è inferiore al 100 %.
- **Posizione minima:** un segno arancione a sinistra della finestra quando è superiore allo 0 %.

    ![La posizione minima](images/card-minimum.png)

- **Pulsanti:** apri, stop, chiudi.
- **Stato:** la posizione, perché la tapparella si trova dov'è (sole, programma, dormire di più, manuale fino a …, tempesta, gelo, inverno, porta aperta, finestra a vasistas) e le due azioni successive del programma. **Perché?** mostra cosa ha detto ogni regola, con quella decisiva in grassetto: *Protezione dall'abbagliamento: al massimo 40 % (fattore solare 100 % ≥ 55 %)*, *Protezione dal caldo: non caldo (9.5 °C < 22 °C)* (temperature nel tuo sistema di unità, per esempio *49.1 °F < 71.6 °F*), *Contatti di finestre e porte: almeno 100 % (aperta)*.
- **Interruttori:** *Automatico* e *Dormire di più*; *Riprendi* durante una pausa manuale; *Il sole ha lasciato la finestra* mentre il sole ha abbassato la tapparella, per protezione dal caldo o dall'abbagliamento (registra un punto dell'orizzonte della finestra).

Sotto i 360 px di larghezza lo stato si sposta sotto il disegno.

![Trascinamento](images/card-drag.png) ![Stretta, in olandese](images/card-narrow.png)

## Veneziane {#venetian-blinds}

Una veneziana (sperimentale) è disegnata con lamelle separate, aperte o chiuse: dalla posizione di inclinazione quando la cover ne ha una, altrimenti aperte dopo il breve movimento che le apre. La card mostra le lamelle; non le comanda.

| Lamelle aperte | Lamelle chiuse |
|---|---|
| ![Lamelle aperte](images/card-blind-open.png) | ![Lamelle chiuse](images/card-blind-closed.png) |

## Tutte le tapparelle {#all-shutters}

Scegli come dispositivo il **controller base**: un riquadro per tapparella con un piccolo disegno, la sua posizione e il motivo, e apri/stop/chiudi. Toccando un riquadro si apre la finestra di dialogo della tapparella. *Dormire di più (tutte)* e gli avvisi di tempesta e gelo sono in alto.

```yaml
type: custom:smart-shutter-card
device_id: <the base controller's device>
```

![Tutte le tapparelle](images/card-overview.png)

## Lingua {#language}

| Opzione | Significato |
|---|---|
| card `language: en`, `nl`, `de`, `fr`, `es`, `pt`, `it`, `zh-Hans`, `ko`, `ja` o `th` | questa card in quella lingua |
| nessuna | *Configura → Lingua* dell'integrazione; con *Lingua di sistema*, la lingua del tuo profilo |

```yaml
type: custom:smart-shutter-card
device_id: <the shutter's device>
language: nl
```

Una variante regionale usa l'insieme più vicino (`pt-BR` → portoghese, `zh-Hant` → cinese semplificato, `de-CH` → tedesco); qualsiasi altra lingua mostra l'inglese.

L'impostazione della lingua dell'integrazione dà un nome anche alle sue entità. Le schermate delle impostazioni e i valori di stato nelle card di Home Assistant seguono sempre la lingua del tuo profilo.

## Tema scuro {#dark-theme}

![Scuro](images/card-dark.png)
