<!-- source: cd4496938a6e -->
# Aktionen {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

Sperrt einen oder mehrere Rollläden: Der Controller hält sie an ihrer Position oder erzwingt ganz offen oder ganz geschlossen, für eine Weile
oder bis du die Sperre beendest. Wie eine Sperre in der Rangfolge der Regeln steht und wie sie endet, steht in
[Funktionsweise](how-it-works.md#locks).

![Die Aktion set_lock in Entwicklerwerkzeuge](images/ha-action-set-lock.png)

Die Auswahl *Sperre* auf der Geräteseite jedes Rollladens (siehe [Entitäten](entities.md#each-shutter)) stellt dieselben Modi
ohne Dauer ein.

| Feld | Erforderlich | Bedeutung |
|---|---|---|
| target | ja | ein oder mehrere Rollladengeräte der Integration (die Geräte der Rollläden, nicht der Basis-Controller) |
| `mode` | ja | `none` beendet die Sperre; `hold`: die Steuerung bewegt den Rollladen nicht; `force_open`: ganz offen (100 %, auch über der *Maximale Position*); `force_closed`: ganz geschlossen (0 %, auch unter der *Minimalen Position*) |
| `duration` | nein | wie lange die Sperre gilt. Ohne Angabe gilt die Sperre, bis sie beendet wird |

Eine neue Sperre für einen gesperrten Rollladen ersetzt die alte. Ein Gerät, das kein Rollladen der Integration ist, gibt
einen Fehler aus, und es wird kein Rollladen gesperrt. Die Auswahl *Sperre* jedes Rollladens zeigt die Sperre an und setzt eine Sperre
ohne Dauer (siehe [Entitäten](entities.md#each-shutter)).

`duration` ist eine Zeitangabe wie `"02:00:00"` (zwei Stunden) oder `"00:30:00"` (eine halbe Stunde). Beispiel: Ein `hold` von
`"01:00:00"`, eingestellt um 13:00 Uhr, hält `cover.living_room` bis 14:00 Uhr dort, wo er steht; danach fährt er dorthin, was die Regeln
zu diesem Zeitpunkt vorgeben. Die Dauer einer Sperre bleibt bei einem Neustart erhalten.

### Hagelwarnung: zwei Stunden schließen {#hail-warning-close-for-two-hours}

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
            - 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Rollladen Wohnzimmer
            - 9f8e7d6c5b4a39281706f5e4d3c2b1a0 # Rollladen Schlafzimmer
        data:
          mode: force_closed
          duration: "02:00:00"
```

### Fenster putzen: offen, bis du fertig bist {#washing-windows-open-until-you-are-done}

```yaml
script:
  windows_open:
    alias: "Shutters open for washing windows"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Rollladen Wohnzimmer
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

Verwende die Zielauswahl im Automatisierungs-Editor, um die Geräte auszuwählen; sie bietet nur Rollläden dieser
Integration an. Die oben genannten Geräte-IDs sind frei erfunden. Der Rollladen von `cover.living_room` kann auch über
`select.select_option` auf seiner Entität *Sperre* gesperrt werden, mit `force_open` und zum Beenden mit `none`.
