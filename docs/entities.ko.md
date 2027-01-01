<!-- source: 6a158f7affca -->
# 엔티티 {#entities}

이름은 통합 구성요소의 *언어* 설정(또는 Home Assistant의 시스템 언어)을 따릅니다.

## 기본 컨트롤러 {#base-controller}

![기본 컨트롤러의 기기 페이지와 엔티티](images/ha-device-base.png)

| 엔티티 | 보여 주거나 하는 일 |
|---|---|
| 센서 *태양 계수* | 태양의 현재 위치에 대해 학습한 맑은 날 값 대비 PV 발전량 또는 조도의 비율(%). 속성: `source`(`learned`, `pv_peak`, `pv_peak_weather`, `lux_learned`, `lux_limit`, `weather`, `geometry`), `sun_source`, `weather`, `cloud_coverage`(%, 날씨 엔티티 기준, 카드용), `lux`, `sun_azimuth`, `sun_elevation`, `learned_days`(태양의 현재 위치에 대한 데이터가 있는 일수), `learned_days_needed`(7: 이때부터 `source`가 `learned`가 됩니다) |
| 센서 *예보 최고 기온* | 날씨 엔티티의 일별 예보에서 가져온 오늘의 최고 기온. 속성 `date` |
| binary_sensor *맑음* | 태양 계수가 기준을 넘음(히스테리시스 적용) |
| binary_sensor *무더운 날* | 오늘의 예보 최고 기온이 기본 무더운 날 기준에 도달함. 속성 `forecast_max`, `limit` |
| binary_sensor *주말 또는 공휴일* | 오늘 주말 시각을 사용함. 속성 `holiday`(공휴일 이름) |
| binary_sensor *폭풍* | 폭풍([작동 원리](how-it-works.md#storm) 참고). 속성 `source`(풍속 또는 돌풍), `value`, `since`, `until`, `wind`, `gust`(km/h) |
| binary_sensor *서리* | 서리: 자동 동작 없음. 속성 `since` |
| binary_sensor *겨울* | 겨울 모드 활성. 속성 `mean_24h`, `mode` |
| binary_sensor *외출* | 집이 외출 상태로 간주되는 동안 켜짐: *외출 판정까지* 시간 동안 집에 아무도 없었거나 휴가 중. 속성 `since`(외출 상태가 된 시각이며, 집에 있으면 비어 있음). 기기 클래스는 없습니다. *재실*은 반대 의미가 되기 때문입니다 |
| switch *휴가* | 켜짐: 휴가 모드. 집이 즉시 외출 상태로 간주되고 일정 시각이 날마다 무작위로 달라집니다. 사용자나 자동화만 켤 수 있으며 통합 구성요소가 직접 켜지는 않습니다. 재시작 후에도 유지됩니다 |
| select *겨울 모드* | *자동*(24시간 평균 기준), *켜짐*, *꺼짐* |
| switch *늦잠(모든 셔터)* | 모든 셔터의 늦잠을 켜거나 끕니다 |
| switch *자동 제어(모든 셔터)* | 꺼짐: 어떤 셔터도 스스로 움직이지 않으며 **폭풍이 와도 마찬가지입니다**. 수동 조작은 계속 가능합니다. 다시 켜면 모든 셔터가 즉시 원하는 위치로 이동합니다. 각 셔터의 *자동 제어* 스위치는 상태를 그대로 유지합니다 |

## 각 셔터 {#each-shutter}

![셔터의 기기 페이지와 엔티티](images/ha-device.png)

| 엔티티 | 보여 주거나 하는 일 |
|---|---|
| cover *셔터*(베네시안 블라인드: *블라인드*) | 실제(보정된) 위치. 열기, 닫기, 정지, 위치 설정은 수동 조작으로 처리됩니다. 움직이는 동안에는 *열리는 중*/*닫히는 중*으로 표시됩니다. 속성 `module_position`, `direction`, `calibrated`, `slit`, `physical_cover`(움직이는 커버의 엔티티 ID). 베네시안 블라인드의 기기 클래스는 *blind*이며, 커버가 기울기 위치를 보고하면 이를 표시합니다 |
| number *열린 정도* | 실제 열린 정도(%). 값을 설정하면 셔터가 그 위치로 이동합니다(수동이며 최대 위치를 무시함) |
| number *최대 위치* | 자동 제어가 셔터를 이보다 더 열지 않습니다 |
| number *최소 위치* | 자동 제어가 셔터를 이보다 더 닫지 않습니다 |
| number *열 차단 위치* | 열 차단 중의 위치 |
| number *눈부심 방지 위치* | 눈부심 방지 중의 위치 |
| number *눈부심 기준* | 눈부심 방지에서 태양을 밝다고 보는 태양 계수(%) 기준 |
| switch *자동 제어* | 꺼짐: 통합 구성요소가 이 셔터를 움직이지 않습니다. 켜짐: 즉시 원하는 위치로 이동합니다 |
| switch *열 차단* | 이 셔터의 열 차단 |
| switch *눈부심 방지* | 이 셔터의 눈부심 방지(기본값은 꺼짐) |
| switch *늦잠* | 앞으로 오는 틈새 및 낮 단계 동안 닫힌 채로 유지됩니다. 수동 조작을 하거나 *늦잠 해제 시각*이 되면 끝납니다. 오늘 그 시각이 지난 뒤에 켜면 내일에 적용됩니다. 재시작 후에도 유지됩니다 |
| binary_sensor *걸림*(진단) | 이동이 전달되지 않았을 때 켜지며, 두 번째 시도에도 전달되지 않은 경우도 포함합니다. 속성 `target`, `position`(모듈 위치). 수리 항목에도 같은 내용이 표시되며, 둘 다 다음에 전달되는 이동 때 사라집니다([작동 원리](how-it-works.md#did-the-move-arrive) 참고) |
| select *잠금* | *없음*, *유지*, *강제 열기*, *강제 닫기*: 셔터의 잠금을 보여 주고 종료 시각 없이 잠금을 설정합니다. 속성 `until`(지속 시간을 지정해 건 잠금의 종료 시각이며, 그렇지 않으면 비어 있음). [잠금](how-it-works.md#locks)과 [동작](actions.md) 참고 |
| button *자동 제어 재개* | 수동 일시 중지와 잠금을 끝내고 셔터를 원하는 위치로 이동합니다 |
| button *태양이 창문을 벗어남* | 지금 태양이 창문을 벗어나는 위치를 창문의 [지평선](how-it-works.md#sun-on-the-window) 한 지점으로 기록합니다 |
| sensor *이유* | 셔터가 현재 위치에 있는 이유: 대기, 자동 제어 꺼짐, 자동 제어 일시 중지됨(모든 셔터), 수동, 보정 중, 햇빛, 일정, 늦잠, 폭풍, 서리, 열 한계, 추위 한계, 겨울, 눈부심, 잠금됨, 잠김 방지, 환기. 속성 `target_position`, `max_position`, `min_position`, `moves_since_end`, `reference_run`(기준 이동이 진행 중), `slat_step`(베네시안 블라인드: `pending`, `done` 또는 `none`), `language`, `decision`(모든 규칙이 무엇이라고 했는지, [작동 원리](how-it-works.md#rules-and-priorities) 참고) |
| sensor *다음 동작* | 다음 단계 전환 시각. 속성 `phase`, `position`, `following`(그다음 두 개), `overrides`, 그리고 조도 센서가 있으면 `light_gate`(`off`, `waiting`, `passed`, `fallback`), `light_level`, `light_released`([일광 게이트](configuration.md#daylight-gate)) |
| sensor *단계* | 밤, 틈새, 낮 또는 해질녘 |
| sensor *상태* | 닫힘, 틈새(틈이 열려 있고 바가 창턱에 있음), 일부 열림, 열림. 속성 `opening`, `module_position` |
| sensor *보정*(진단) | 보정됨 또는 보정 안 됨. 방향별 지점, 모델, 적합도 |
| binary_sensor *창문에 햇빛* | 태양이 창문 앞에 있고 가려지지 않음(기하만 고려). 속성 `phase`와 `glare_phase`(열 차단과 눈부심 방지의 상태: `open`, `pending`, `shading` 또는 `leaving`), `window_azimuth`, `window_tilt`, `incidence`, `shading_from_depth`(실내 필드가 있는 경우), `horizon`(태양의 현재 방향에서 가장 낮은 고도이며, 지평선이 있는 경우). 외벽 조도 센서가 있으면 `sunny`, `sun_factor`, `lux`, `source`도 있습니다 |
| binary_sensor *수동 일시 중지* | 수동 조작 후 자동 제어가 일시 중지됨. 속성 `since`, `until`, `source` |

열림 또는 기울임 접점이 잠김 방지 또는 환기 하한을 적용하는 동안과, 닫힌 후 1분 동안 유지하는 동안에는 결정
추적에 *contacts* 줄이 포함됩니다.

**설정과 엔티티.** *최대 위치*, *최소 위치*, *열 차단 위치*, *눈부심 방지 위치*, *눈부심 기준*과 스위치 *열 차단*,
*눈부심 방지*는 셔터의 *설정*에 있는 값으로 시작합니다(*자동 제어*는 켜짐으로 시작합니다). 엔티티를 변경하면 그
값이 유지되며, 나중에 *설정*의 필드를 바꿔도 덮어쓰지 않습니다. 예: *설정*에서 *최대 위치*가 100 %이고
number를 80 %로 설정했다면, 이후 *설정*을 90 %로 바꿔도 number는 80 %로 남습니다. 엔티티에서 설정하세요.
