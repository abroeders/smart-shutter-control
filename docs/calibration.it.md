<!-- source: 45b718bea4ad -->
# Calibrazione {#calibration}

## Perché {#why}

La maggior parte dei moduli per tapparelle conosce solo il tempo di corsa tra i due fine corsa. A «50 %» hanno percorso metà di quel tempo, ma la tapparella si trova allora **più in basso** della metà, per tre motivi:

1. **Il rullo cresce.** Ogni giro avvolge più lunghezza di stecche man mano che il rotolo si ingrossa, quindi la tapparella si muove lentamente all'inizio e più in fretta dopo.
2. **Spazi tra le lamelle.** Da chiusa, la prima parte della corsa si limita a staccare le lamelle (la luce passa negli spazi) prima che la barra inferiore si sollevi dal davanzale.
3. **Direzione.** Se il motore è più lento in salita che in discesa, la stessa posizione del modulo corrisponde a un'altezza diversa nelle due direzioni.

Dopo la calibrazione la cover e la card dell'integrazione mostrano la posizione **reale** (l'altezza dell'apertura sotto la barra inferiore, come quota della finestra), e un obiettivo del 50 % finisce a metà, da qualsiasi direzione. Completamente aperta e completamente chiusa usano sempre i fine corsa del modulo: l'integrazione invia al modulo il comando di apertura o di chiusura (le frecce), non la posizione 100 o 0, così il modulo gira finché non si ferma al suo fine corsa anche quando la sua stima del tempo di corsa è andata alla deriva.

## Due modi {#two-ways}

*Riconfigura → Calibra* sulla tapparella offre:

- **Assistente:** muove la tapparella e chiede le misure (vedi sotto).
- **Modifica tabella:** modifichi tu stesso i punti misurati (vedi [Modificare la tabella](#edit-the-table)).

![Menu Calibra con Assistente e Modifica tabella](images/ha-cal-menu.png)

## L'assistente {#the-assistant}

Per una [veneziana](configuration.md#venetian-blinds) l'assistente salta il passo 3: non ci sono punto di sollevamento né fessura, e la tabella non ha campi per la fessura.

*Riconfigura → Calibra → Assistente* sulla tapparella. Tieni pronto un metro. Il controllo automatico di quella tapparella va in pausa mentre l'assistente è in esecuzione. Non si avvia durante una tempesta.

![L'assistente all'avvio chiede l'altezza della finestra](images/ha-cal-start.png)

1. **Altezza della finestra** in cm, o in pollici con le unità di misura statunitensi (oppure lasciala vuota e indica le aperture in % della finestra). Le aperture si misurano poi nella stessa unità, in pollici al quarto di pollice.
2. La tapparella **si chiude**.
3. **Punto di sollevamento:** la tapparella sale a passi del 2 % e chiede *La barra inferiore ha lasciato il davanzale?* finché non rispondi di sì. Il passo precedente è la **fessura**: tutti gli spazi aperti, barra ancora sul davanzale.

    ![Conferma che la barra inferiore si è sollevata](images/ha-cal-lift.png)

4. **Quattro punti in salita**, distribuiti lungo la corsa sopra il punto di sollevamento. In ogni punto: misura l'apertura sotto la barra inferiore.

    ![Misura di un'apertura in un punto di calibrazione](images/ha-cal-measure.png)

5. La tapparella **si apre completamente**, poi gli stessi punti **in discesa**.
6. **Risultato:** la posizione del modulo per il 50 % in ogni direzione, e quanto bene il modello si adatta. Una differenza superiore a circa il 5 % tra le direzioni significa che il motore è più veloce in una direzione.

Con un **sensore di potenza del motore** l'assistente vede quando il motore si ferma; senza, misura prima il **tempo di corsa** (completamente aperta, poi completamente chiusa) e attende il tempo previsto per ogni movimento. Mentre attende chiede anche al modulo la sua posizione ogni 5 secondi, così si vede arrivare anche un modulo che non la comunica da solo, e l'assistente prosegue non appena la posizione è raggiunta.

### Esempio pratico {#worked-example}

La finestra di `cover.living_room` è alta 150 cm. L'assistente chiude la tapparella e la solleva a passi del 2 %. Al 34 % la barra inferiore ha lasciato il davanzale, quindi il punto di sollevamento è 34 % e la **fessura** è il passo precedente: 32 %. I quattro punti in salita sono distribuiti lungo la corsa sopra il punto di sollevamento (66 %), al 15, 40, 65 e 90 % di essa: posizioni del modulo 44, 60, 77 e 93. In ognuno misuri l'apertura sotto la barra, per esempio 18 cm al 44 %, che inserisci come 18 (cm), circa il 12 % della finestra. In discesa le stesse posizioni vengono misurate di nuovo. Il risultato potrebbe dire: *il 50 % si raggiunge alla posizione del modulo 66 in salita e 71 in discesa*. Un obiettivo del 50 % invia allora 66 quando la tapparella viene dal basso e 71 quando viene dall'alto.

**Leggere il risultato.** Una differenza di circa il 2 % o meno tra le direzioni: ugualmente veloce. Oltre il 5 %: il motore è più lento in una direzione e il modello se ne occupa; controlla l'adattamento mostrato per direzione. L'adattamento è buono quando resta entro il 3 % della finestra.

**Aggiungi un punto di calibrazione** sposta la tapparella da chiusa (↑) o da aperta (↓) a una posizione del modulo che scegli, e chiede l'apertura. Usalo per migliorare una curva senza misurare di nuovo tutto.

## Modificare la tabella {#edit-the-table}

*Riconfigura → Calibra → Modifica tabella* mostra i punti salvati come elenco di righe, pronte da modificare, ampliare o rimuovere. Usala per correggere un valore, per inserire misure prese in precedenza o per dare la stessa calibrazione a una finestra identica.

![I punti di calibrazione nella tabella](images/ha-cal-table.png)

| Posizione del modulo (%) | In salita: apertura (%) | In discesa: apertura (%) |
|---|---|---|
| 34 | 9 | 1 |
| 53 | 30 | 22 |
| 73 | 60 | 53 |
| 92 | 90 | 86 |

- **Posizione del modulo:** la posizione indicata dal modulo (segue il tempo di corsa).
- **In salita / in discesa:** l'apertura sotto la barra inferiore in % della finestra, misurata quando la tapparella veniva dal basso (salita) o dall'alto (discesa). Una cella può restare vuota.
- **Fessura in salita / in discesa:** la posizione del modulo con gli spazi tra le lamelle aperti e la barra inferiore ancora sul davanzale (facoltativa).

I valori vengono controllati con *Invia*:

| Messaggio | Significato |
|---|---|
| posizione del modulo fuori intervallo / due volte | una posizione del modulo deve essere da 1 a 99 e comparire una sola volta |
| apertura fuori intervallo | un'apertura deve essere da 0 a 100 (%) |
| troppo pochi punti | almeno una direzione richiede due punti |
| l'apertura diminuisce | in una direzione l'apertura non può diminuire mentre la posizione del modulo aumenta |

Almeno una direzione richiede due punti; una direzione con meno punti usa l'altra. Per direzione l'apertura non può diminuire mentre la posizione del modulo aumenta. Dopo *Invia* vedi il risultato (la posizione del modulo per il 50 % e l'adattamento per direzione); con un nuovo *Invia* lo salvi.

## Tapparelle che non raggiungono mai un fine corsa {#shutters-that-never-reach-an-end}

Il modulo corregge la sua stima della posizione solo a un fine corsa, e la calibrazione associa posizioni reali a posizioni del modulo: un errore nella stima sposta la tapparella della stessa quantità. Una tapparella che raggiunge un fine corsa ogni giorno (chiusa di notte, aperta di giorno) resta allineata. Una *Posizione minima* e una *Posizione massima* insieme possono eliminare entrambe le visite, per esempio 25 % e 80 %. Quanto in fretta un modulo va alla deriva dipende dal modulo; qui non viene misurato.

L'integrazione conta quindi i movimenti senza fine corsa per ogni tapparella (*Movimenti dall'ultimo fine corsa* negli attributi del sensor *Motivo*). Dopo *Corsa di riferimento dopo* movimenti (4 per impostazione predefinita, 0 = mai) il movimento successivo va prima a un fine corsa e poi alla sua posizione:

| Impostazioni | Cosa succede |
|---|---|
| minimo 0 %, massimo 100 % | niente: la notte chiude completamente ogni giorno, il conteggio riparte ogni giorno |
| minimo 25 %, massimo 100 % | notte: prima chiusa, mattina: completamente aperta; entrambi i fine corsa ogni giorno. In un giorno con molti movimenti di protezione dal caldo il quinto movimento passa prima dal fine corsa più vicino |
| minimo 25 %, massimo 80 % | ogni notte 80 → 0 → 25 % (prima chiusa), quindi il conteggio riparte ogni giorno; il fine corsa di apertura non viene mai usato |
| minimo 25 %, massimo 80 %, contatto della porta aperto | il fine corsa di chiusura non è consentito e quello di apertura è escluso: nessuna deviazione finché la porta non è chiusa |

Una cover senza supporto per apri e chiudi ottiene la stessa deviazione con `set_cover_position` 0 o 100; questo non può provare che il fine corsa sia stato raggiunto. Una cover che riporta già il fine corsa da visitare non vi viene inviata di nuovo.

## Il modello {#the-model}

Per direzione l'apertura reale `o` deriva dalla posizione del modulo `m` come una quadratica limitata, `o = a·m + b·m² − c`, adattata ai tuoi punti (il rullo cresce linearmente a ogni giro; `c` è la zona degli spazi). Quando non si adatta entro il 3 % della finestra, si usa invece una curva monotona liscia passante per i punti. Il sensor *Calibrazione* mostra il modello e l'adattamento per direzione.

Per inviare una posizione reale l'integrazione inverte la curva della direzione in cui la tapparella si muoverà e sceglie la posizione intera del modulo più vicina. Ricorda quel comando: finché il modulo resta lì (entro 1), la tapparella mostra la posizione reale che è stata inviata, anche dopo un riavvio. Quando la tapparella viene spostata altrove, la posizione reale segue la curva della direzione di quel movimento; un movimento inferiore a 3 punti del modulo non cambia la direzione.
