<!-- source: d6cc6f77f60b -->
# Ações {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

Bloqueia um ou mais estores: o controlador mantém-nos onde estão, ou força-os a abrir totalmente ou a fechar
totalmente, durante algum tempo ou até terminar o bloqueio. O lugar de um bloqueio entre as regras, e como
termina, está em [Como funciona](how-it-works.md#locks).

![A ação set_lock nas Ferramentas de programador](images/ha-action-set-lock.png)

O seletor *Bloqueio* na página de dispositivo de cada estore (ver [Entidades](entities.md#each-shutter)) define
os mesmos modos, sem duração.

| Campo | Obrigatório | Significado |
|---|---|---|
| target | sim | um ou mais dispositivos de estore da integração (os dispositivos dos estores, não o controlador base) |
| `mode` | sim | `none` termina o bloqueio; `hold`: o controlador não move o estore; `force_open`: totalmente aberto (100 %, também acima da *Posição máxima*); `force_closed`: totalmente fechado (0 %, também abaixo da *Posição mínima*) |
| `duration` | não | quanto tempo dura o bloqueio. Sem ela, o bloqueio dura até ser terminado |

Um novo bloqueio num estore já bloqueado substitui o antigo. Um dispositivo que não seja um estore da
integração dá um erro, e nesse caso nenhum estore é bloqueado. O seletor *Bloqueio* de cada estore mostra o
bloqueio e define um sem duração (ver [Entidades](entities.md#each-shutter)).

A `duration` é um tempo como `"02:00:00"` (duas horas) ou `"00:30:00"` (meia hora). Exemplo: um `hold` de
`"01:00:00"` definido às 13:00 mantém `cover.living_room` onde está até às 14:00; depois move-se para o que as
regras pretenderem nesse momento. As durações dos bloqueios sobrevivem a um reinício.

### Aviso de granizo: fechar durante duas horas {#hail-warning-close-for-two-hours}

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

### Lavar as janelas: aberto até terminar {#washing-windows-open-until-you-are-done}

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

Use o seletor de alvo no editor de automatizações para escolher os dispositivos; só oferece estores desta
integração. Os ids de dispositivo acima são inventados. O estore de `cover.living_room` também pode ser
bloqueado com `select.select_option` na sua entidade *Bloqueio*, com `force_open` e, para terminar, `none`.
