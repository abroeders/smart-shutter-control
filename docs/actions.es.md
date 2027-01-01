<!-- source: d6cc6f77f60b -->
# Acciones {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

Bloquea una o más persianas: el controlador las mantiene, o las fuerza totalmente abiertas o totalmente cerradas, durante un tiempo
o hasta que termines el bloqueo. Cómo se sitúa un bloqueo entre las reglas, y cómo termina, se explica en
[Cómo funciona](how-it-works.md#locks).

![La acción set_lock en Herramientas para desarrolladores](images/ha-action-set-lock.png)

El selector *Bloqueo* en la página del dispositivo de cada persiana (consulta [Entidades](entities.md#each-shutter)) establece los mismos modos
sin duración.

| Campo | Obligatorio | Significado |
|---|---|---|
| target | sí | uno o más dispositivos de persiana de la integración (los dispositivos de las persianas, no el controlador base) |
| `mode` | sí | `none` termina el bloqueo; `hold`: el controlador no mueve la persiana; `force_open`: totalmente abierta (100 %, también por encima de la *Posición máxima*); `force_closed`: totalmente cerrada (0 %, también por debajo de la *Posición mínima*) |
| `duration` | no | cuánto dura el bloqueo. Sin ella, el bloqueo dura hasta que se termine |

Un nuevo bloqueo en una persiana bloqueada sustituye al anterior. Un dispositivo que no sea una persiana de la integración produce
un error y entonces no se bloquea ninguna persiana. El selector *Bloqueo* de cada persiana muestra el bloqueo y establece uno
sin duración (consulta [Entidades](entities.md#each-shutter)).

La `duration` es un tiempo como `"02:00:00"` (dos horas) o `"00:30:00"` (media hora). Ejemplo: un `hold` de
`"01:00:00"` establecido a las 13:00 mantiene `cover.living_room` donde está hasta las 14:00; después se mueve a lo que las reglas
quieran en ese momento. La duración del bloqueo se conserva tras un reinicio.

### Aviso de granizo: cerrar durante dos horas {#hail-warning-close-for-two-hours}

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
            - 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Persiana del salón
            - 9f8e7d6c5b4a39281706f5e4d3c2b1a0 # Persiana del dormitorio
        data:
          mode: force_closed
          duration: "02:00:00"
```

### Limpiar ventanas: abrir hasta terminar {#washing-windows-open-until-you-are-done}

```yaml
script:
  windows_open:
    alias: "Shutters open for washing windows"
    sequence:
      - action: smart_shutter_control.set_lock
        target:
          device_id: 0a1b2c3d4e5f60718293a4b5c6d7e8f9 # Persiana del salón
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

Usa el selector de objetivos en el editor de automatizaciones para elegir los dispositivos; solo ofrece persianas de esta
integración. Los ID de dispositivo anteriores son ficticios. La persiana de `cover.living_room` también se puede bloquear con
`select.select_option` en su entidad *Bloqueo*, con `force_open` y, para terminarlo, `none`.
