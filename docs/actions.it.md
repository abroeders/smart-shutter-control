<!-- source: d6cc6f77f60b -->
# Azioni {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

Blocca una o più tapparelle: il controller le tiene ferme, oppure le forza completamente aperte o completamente chiuse, per un certo tempo o finché non termini il blocco. Come si colloca un blocco tra le regole, e come finisce, è spiegato in [Come funziona](how-it-works.md#locks).

![L'azione set_lock negli Strumenti per sviluppatori](images/ha-action-set-lock.png)

Il selettore *Blocco* nella pagina del dispositivo di ogni tapparella (vedi [Entità](entities.md#each-shutter)) imposta le stesse modalità, senza durata.

| Campo | Obbligatorio | Significato |
|---|---|---|
| target | sì | uno o più dispositivi tapparella dell'integrazione (i dispositivi delle tapparelle, non il controller base) |
| `mode` | sì | `none` termina il blocco; `hold`: il controller non muove la tapparella; `force_open`: completamente aperta (100 %, anche oltre la *Posizione massima*); `force_closed`: completamente chiusa (0 %, anche sotto la *Posizione minima*) |
| `duration` | no | per quanto tempo dura il blocco. Senza di essa il blocco dura finché non viene terminato |

Un nuovo blocco su una tapparella già bloccata sostituisce quello precedente. Un dispositivo che non è una tapparella dell'integrazione genera un errore, e in quel caso nessuna tapparella viene bloccata. Il selettore *Blocco* di ogni tapparella mostra il blocco e ne imposta uno senza durata (vedi [Entità](entities.md#each-shutter)).

La `duration` è un tempo come `"02:00:00"` (due ore) o `"00:30:00"` (mezz'ora). Esempio: un `hold` di `"01:00:00"` impostato alle 13:00 tiene `cover.living_room` dov'è fino alle 14:00; poi si sposta dove vogliono le regole in quel momento. Le durate dei blocchi sopravvivono a un riavvio.

### Allerta grandine: chiudere per due ore {#hail-warning-close-for-two-hours}

```yaml
automation:
  - alias: "Shutters closed on a hail warning"
    triggers:
      - trigger: state
        entity_id: binary_sensor.hail_warning
        to: "on"
    actions:
      - action: smart_shutter_control.set_lock
        target:
          device_id:
            - 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Living room shutter
            - 9f8e7d6c5b4a39281706f5e4d3c2b1a0 # Bedroom shutter
        data:
          mode: force_closed
          duration: "02:00:00"
```

### Lavare i vetri: aperte finché non hai finito {#washing-windows-open-until-you-are-done}

```yaml
script:
  windows_open:
    alias: "Shutters open for washing windows"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Living room shutter
        data:
          mode: force_open

  windows_done:
    alias: "Washing windows done"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9
        data:
          mode: none
```

Usa il selettore di destinazione nell'editor delle automazioni per scegliere i dispositivi; propone solo tapparelle di questa integrazione. Gli id dei dispositivi qui sopra sono inventati. La tapparella di `cover.living_room` può anche essere bloccata con `select.select_option` sulla sua entità *Blocco*, con `force_open` e, per terminare il blocco, `none`.
