<!-- source: d6cc6f77f60b -->
# 동작 {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

셔터 하나 이상을 잠급니다. 컨트롤러가 셔터를 그대로 두거나, 완전히 열거나 완전히 닫은 상태로 유지하며,
잠금은 일정 시간 동안 또는 사용자가 해제할 때까지 이어집니다. 잠금이 규칙 사이에서 어떤 우선순위를 갖는지,
그리고 어떻게 끝나는지는 [작동 원리](how-it-works.md#locks)에 있습니다.

![개발자 도구의 set_lock 동작](images/ha-action-set-lock.png)

각 셔터의 기기 페이지에 있는 *잠금* 선택 항목([엔티티](entities.md#each-shutter) 참고)은 지속 시간 없이
같은 모드를 설정합니다.

| 필드 | 필수 | 의미 |
|---|---|---|
| target | 예 | 통합 구성요소의 셔터 기기 하나 이상(셔터의 기기이며, 기본 컨트롤러가 아님) |
| `mode` | 예 | `none`은 잠금을 해제합니다. `hold`: 컨트롤러가 셔터를 움직이지 않습니다. `force_open`: 완전히 열림(100 %, *최대 위치*를 넘는 경우에도). `force_closed`: 완전히 닫힘(0 %, *최소 위치* 아래인 경우에도) |
| `duration` | 아니요 | 잠금이 지속되는 시간. 없으면 잠금이 해제될 때까지 유지됩니다 |

이미 잠긴 셔터에 새 잠금을 걸면 이전 잠금을 대체합니다. 통합 구성요소의 셔터가 아닌 기기를 지정하면
오류가 발생하며, 이 경우 어떤 셔터도 잠기지 않습니다. 각 셔터의 *잠금* 선택 항목은 잠금 상태를 보여 주고
지속 시간 없이 잠금을 설정합니다([엔티티](entities.md#each-shutter) 참고).

`duration`은 `"02:00:00"`(두 시간)이나 `"00:30:00"`(30분) 같은 시간입니다. 예를 들어 13:00에 설정한
`"01:00:00"`의 `hold`는 14:00까지 `cover.living_room`을 현재 위치에 유지하며, 그 후 그 시점에 규칙이
요구하는 위치로 움직입니다. 잠금 지속 시간은 재시작 후에도 유지됩니다.

### 우박 경보: 두 시간 동안 닫기 {#hail-warning-close-for-two-hours}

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

### 창문 닦기: 끝날 때까지 열어 두기 {#washing-windows-open-until-you-are-done}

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

기기는 자동화 편집기의 대상 선택기로 고르세요. 선택기에는 이 통합 구성요소의 셔터만 나타납니다. 위의 기기
ID는 임의로 만든 것입니다. `cover.living_room`의 셔터는 해당 *잠금* 엔티티에 `select.select_option`으로
`force_open`을 지정해 잠글 수도 있으며, 해제하려면 `none`을 지정합니다.
