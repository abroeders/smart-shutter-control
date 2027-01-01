<!-- source: d6cc6f77f60b -->
# 操作 {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

锁定一个或多个卷帘：控制器会让它们保持不动，或者强制它们完全打开或完全关闭，持续一段时间
或直到你结束锁定。锁定在各规则中的优先级以及它如何结束，请参见
[工作原理](how-it-works.md#locks)。

![开发者工具中的 set_lock 操作](images/ha-action-set-lock.png)

每个卷帘设备页面上的选择项*锁定*（参见[实体](entities.md#each-shutter)）可以设置同样的模式，
但不带持续时间。

| 字段 | 必填 | 含义 |
|---|---|---|
| target | 是 | 集成的一个或多个卷帘设备（是卷帘的设备，而不是基础控制器） |
| `mode` | 是 | `none` 结束锁定；`hold`：控制器不移动该卷帘；`force_open`：完全打开（100 %，即使高于*最大位置*）；`force_closed`：完全关闭（0 %，即使低于*最小位置*） |
| `duration` | 否 | 锁定持续多久。不填则锁定一直持续到被结束 |

对已锁定的卷帘再次锁定，会替换旧的锁定。如果某个设备不是该集成的卷帘，会报错，
并且不会锁定任何卷帘。每个卷帘的选择项*锁定*会显示当前锁定，也可以设置一个
不带持续时间的锁定（参见[实体](entities.md#each-shutter)）。

`duration` 是一个时间，例如 `"02:00:00"`（两小时）或 `"00:30:00"`（半小时）。示例：在 13:00 设置
`"01:00:00"` 的 `hold`，会让 `cover.living_room` 停在原位直到 14:00；之后它会移动到此刻
规则所要求的位置。锁定持续时间在重启后仍然有效。

### 冰雹预警：关闭两小时 {#hail-warning-close-for-two-hours}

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

### 擦窗：保持打开直到完成 {#washing-windows-open-until-you-are-done}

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

请使用自动化编辑器中的目标选择器来选择设备；它只会提供此集成的卷帘。上面的设备 ID 是虚构的。
`cover.living_room` 这个卷帘也可以通过其*锁定*实体上的
`select.select_option` 来锁定，使用 `force_open`，要结束时使用 `none`。
