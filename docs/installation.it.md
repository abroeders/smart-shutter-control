<!-- source: a0b4bfb5f3ce -->
# Installazione {#installation}

## Requisiti {#requirements}

- Home Assistant 2026.3 o successivo.
- Tapparelle come entità `cover` che possono essere **impostate su una posizione** (per esempio moduli per tapparelle Z-Wave, Zigbee o Shelly). L'integrazione non comunica direttamente con l'hardware: muove queste cover.
- Un sensore di temperatura esterna.
- Consigliati: uno o più sensori di potenza FV o sensori di luce esterni (lux), usati per capire se il sole splende davvero (un solo tipo, non entrambi; vedi [Configurazione](configuration.md)), un sensore di vento o di raffiche (tempesta) e un sensore di potenza su ogni modulo della tapparella (calibrazione e rilevamento dell'azionamento manuale). Facoltativo: un sensore di luce su una finestra, che decide solo per quella tapparella se c'è il sole.

## Installare dal Marketplace (Home Assistant 2026.11 e successivi) {#install-from-the-marketplace-home-assistant-202611-and-later}

Smart Shutter Control si trova nel catalogo del Marketplace.

1. *Impostazioni → Marketplace*, cerca **Smart Shutter Control**.
2. Aprilo e seleziona **Installa**, controlla la versione, poi **Installa**.
3. Riavvia Home Assistant.

Il Marketplace richiede un account GitHub collegato (lo chiede la prima volta).

## Installare con HACS (Home Assistant da 2026.3 a 2026.10) {#install-with-hacs-home-assistant-20263-to-202610}

1. HACS → cerca **Smart Shutter Control** (categoria *Integrazione*), *Scarica*.
2. Riavvia Home Assistant.

Installazione manuale: copia `custom_components/smart_shutter_control` in `config/custom_components/` e riavvia.

## Aggiungere il controller base {#add-the-base-controller}

*Impostazioni → Dispositivi e servizi → Aggiungi integrazione → Smart Shutter Control.*

![Smart Shutter Control nella ricerca di Aggiungi integrazione](images/ha-install-search.png)

1. **Nome**, per esempio *Casa*.

    ![Assegnare un nome al controller base](images/ha-install-name.png)

2. **Sorgenti** (vedi [Configurazione](configuration.md#sources)): temperatura esterna (obbligatoria), meteo, sensori di velocità del vento e di raffiche e la sorgente del sole: *Potenza FV* (sensori di potenza FV, potenza di picco FV), *Sensori di luce (lux)* (sensori di luce, il limite «Soleggiato da») oppure *Nessuna*. Una seconda pagina mostra solo i campi della sorgente del sole scelta.

    ![Modulo delle sorgenti del controller base](images/ha-install-sources.png)

Il controller base è un dispositivo a sé. Contiene le impostazioni condivise da tutte le tapparelle.

## Aggiungere le tapparelle {#add-the-shutters}

Nella pagina dell'integrazione: **Aggiungi tapparella o veneziana** (una volta per tapparella).

![Modulo Aggiungi tapparella o veneziana](images/ha-install-shutter.png)

1. **Tapparella**: l'entità cover esistente; deve supportare l'impostazione di una posizione. Ogni cover può avere un solo controller.
2. **Orientamento della finestra** in gradi: 0 = nord, 90 = est, 180 = sud, 270 = ovest. Un'app bussola tenuta contro il vetro, rivolta verso l'esterno, lo indica con un'approssimazione di pochi gradi. Una finestra rivolta a sud-ovest ha 225°, una leggermente a ovest del sud 200° (altri esempi in [Configurazione](configuration.md#window-direction-tilt-and-sun-elevations)).
3. Gli altri campi hanno valori predefiniti ragionevoli; vedi [Configurazione](configuration.md#a-shutter).

Ogni tapparella diventa un dispositivo sotto il controller base, con le proprie entità, tra cui una nuova entità cover. Usa questa nei dashboard e nelle automazioni: mostra e accetta posizioni reali (calibrate) e i suoi comandi contano subito come manuali. Vengono riconosciuti anche i movimenti fatti con un interruttore a muro o con l'app del modulo.

## Dopo l'installazione {#then}

- [Calibra](calibration.md) ogni tapparella, in modo che le posizioni siano posizioni reali.
- Controlla il [programma base](configuration.md#schedule) (orari del mattino e della sera).
- Aggiungi la [card](card.md) a un dashboard.
- Disattiva le automazioni che già muovono queste tapparelle, altrimenti si ostacoleranno a vicenda. Passi una tapparella alla volta? Disattiva *Controllo automatico* per le tapparelle che le tue automazioni muovono ancora.
- Aspettati un **periodo di apprendimento**: nelle prime settimane l'integrazione impara quanto sole vedono i tuoi pannelli FV o i tuoi sensori di luce con il cielo sereno (vedi [Apprendimento](how-it-works.md#learning-the-first-weeks)). Fino ad allora stima in base alla *Potenza di picco FV* e al meteo, quindi inserisci correttamente la potenza di picco dei pannelli.

## Aggiornare e rimuovere {#update-and-remove}

- Aggiornare: il Marketplace (o HACS) mostra la nuova versione in *Impostazioni → Aggiornamenti*; installala e riavvia. Dopo un aggiornamento, ricarica il browser per usare la nuova card.
- Rimuovere: *Impostazioni → Dispositivi e servizi → Smart Shutter Control → ⋮ → Elimina*. Le tue cover restano come sono.
