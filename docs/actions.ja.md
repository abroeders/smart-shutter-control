<!-- source: d6cc6f77f60b -->
# アクション {#actions}

## `smart_shutter_control.set_lock` {#smart_shutter_controlset_lock}

1 つ以上のシャッターをロックします。コントローラーがシャッターを保持するか、全開または全閉に強制し、しばらくの間、またはロックを解除するまで続きます。ロックがルールの中でどの優先順位になるか、そしてどのように終了するかは、[仕組み](how-it-works.md#locks)に記載しています。

![開発者ツールのアクション set_lock](images/ha-action-set-lock.png)

各シャッターのデバイスページにある選択項目 *ロック*（[エンティティ](entities.md#each-shutter)を参照）でも、期間なしで同じモードを設定できます。

| フィールド | 必須 | 意味 |
|---|---|---|
| target | はい | この統合の 1 つ以上のシャッターデバイス（ベースコントローラーではなく、シャッターのデバイス） |
| `mode` | はい | `none` はロックを解除します。`hold`: コントローラーはシャッターを動かしません。`force_open`: 全開（100 %。*最大位置* を超える場合も）。`force_closed`: 全閉（0 %。*最小位置* を下回る場合も） |
| `duration` | いいえ | ロックが続く時間。指定しない場合、解除されるまでロックが続きます |

ロック中のシャッターに新しいロックをかけると、古いロックが置き換えられます。この統合のシャッターではないデバイスを指定するとエラーになり、どのシャッターもロックされません。各シャッターの選択項目 *ロック* は、ロックの状態を表示し、期間なしでロックを設定します（[エンティティ](entities.md#each-shutter)を参照）。

`duration` は `"02:00:00"`（2 時間）や `"00:30:00"`（30 分）のような時間です。例: 13:00 に `"01:00:00"` の `hold` を設定すると、`cover.living_room` は 14:00 までそのままの位置に保たれ、その後、その時点のルールが求める位置へ動きます。ロックの期間は再起動後も保持されます。

### 雹の警報: 2 時間閉じる {#hail-warning-close-for-two-hours}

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

### 窓掃除: 終わるまで開けておく {#washing-windows-open-until-you-are-done}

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

デバイスの選択には、オートメーションエディターのターゲットピッカーを使ってください。この統合のシャッターだけが表示されます。上のデバイス ID は架空のものです。`cover.living_room` のシャッターは、その *ロック* エンティティに対する `select.select_option` でもロックでき、`force_open` を指定します。解除するには `none` を指定します。
