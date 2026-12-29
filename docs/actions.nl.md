<!-- source: d6cc6f77f60b -->
# Acties {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

Vergrendelt een of meer rolluiken: de controller houdt ze vast, of dwingt ze helemaal open of helemaal dicht, voor een tijd
of tot je de vergrendeling opheft. Hoe een vergrendeling tussen de regels staat en hoe deze eindigt, staat in
[Hoe het werkt](how-it-works.md#locks).

![De actie set_lock in Ontwikkelaarshulpmiddelen](images/ha-action-set-lock.png)

De keuzelijst *Vergrendeling* op de apparaatpagina van elk rolluik (zie [Entiteiten](entities.md#each-shutter)) stelt dezelfde modi
in zonder duur.

| Veld | Verplicht | Betekenis |
|---|---|---|
| target | ja | één of meer rolluikapparaten van de integratie (de apparaten van de rolluiken, niet de basiscontroller) |
| `mode` | ja | `none` heft de vergrendeling op; `hold`: de regeling beweegt het rolluik niet; `force_open`: helemaal open (100 %, ook boven de *Maximale stand*); `force_closed`: helemaal dicht (0 %, ook onder de *Minimale stand*) |
| `duration` | nee | hoe lang de vergrendeling duurt. Zonder duurt de vergrendeling tot deze wordt opgeheven |

Een nieuwe vergrendeling op een vergrendeld rolluik vervangt de oude. Een apparaat dat geen rolluik van de integratie is geeft
een foutmelding, en dan wordt er geen enkel rolluik vergrendeld. De keuzelijst *Vergrendeling* van elk rolluik toont de vergrendeling en stelt er een
in zonder duur (zie [Entiteiten](entities.md#each-shutter)).

De `duration` is een tijd zoals `"02:00:00"` (twee uur) of `"00:30:00"` (een halfuur). Voorbeeld: een `hold` van
`"01:00:00"` ingesteld om 13:00 houdt `cover.living_room` waar hij staat tot 14:00; daarna beweegt hij naar wat de regels
op dat moment willen. De duur van een vergrendeling blijft bewaard bij een herstart.

### Waarschuwing voor hagel: twee uur sluiten {#hail-warning-close-for-two-hours}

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
            - 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Rolluik woonkamer
            - 9f8e7d6c5b4a39281706f5e4d3c2b1a0 # Rolluik slaapkamer
        data:
          mode: force_closed
          duration: "02:00:00"
```

### Ramen lappen: open tot je klaar bent {#washing-windows-open-until-you-are-done}

```yaml
script:
  windows_open:
    alias: "Shutters open for washing windows"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Rolluik woonkamer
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

Gebruik de doelselector in de automatisering-editor om de apparaten te kiezen; deze biedt alleen rolluiken van deze
integratie aan. De bovenstaande apparaat-id's zijn verzonnen. Het rolluik van `cover.living_room` kan ook worden vergrendeld met
`select.select_option` op zijn *Vergrendeling*-entiteit, met `force_open` en, om hem op te heffen, `none`.
