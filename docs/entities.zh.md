<!-- source: 6a158f7affca -->
# 实体 {#entities}

名称遵循集成的*语言*设置（或 Home Assistant 的系统语言）。

## 基础控制器 {#base-controller}

![基础控制器的设备页面和实体](images/ha-device-base.png)

| 实体 | 显示或执行的内容 |
|---|---|
| sensor *太阳系数* | 光伏功率或照度，以该太阳位置下已学习的晴空值的百分比表示；属性 `source`（`learned`、`pv_peak`、`pv_peak_weather`、`lux_learned`、`lux_limit`、`weather`、`geometry`）、`sun_source`、`weather`、`cloud_coverage`（%，来自天气实体，供卡片使用）、`lux`、`sun_azimuth`、`sun_elevation`、`learned_days`（在当前太阳位置下有数据的天数）和 `learned_days_needed`（7：从这时起 `source` 为 `learned`） |
| sensor *预报最高温* | 来自天气实体每日预报的今日最高温度；属性 `date` |
| binary_sensor *有阳光* | 太阳系数高于阈值（带滞回） |
| binary_sensor *高温日* | 今日预报最高温达到基础高温日限值；属性 `forecast_max`、`limit` |
| binary_sensor *周末或节假日* | 今天使用周末时间；属性 `holiday`（其名称） |
| binary_sensor *风暴* | 风暴（参见[工作原理](how-it-works.md#storm)）；属性 `source`（风速或阵风）、`value`、`since`、`until`、`wind`、`gust`（km/h） |
| binary_sensor *霜冻* | 霜冻：不自动移动；属性 `since` |
| binary_sensor *冬季* | 冬季模式已启用；属性 `mean_24h`、`mode` |
| binary_sensor *离家* | 房屋被视为离家时为开：在*离家延迟*时间内无人在家，或处于假期；属性 `since`（何时变为离家；在家时为空）。没有设备类别，因为 *Presence* 会表示相反的含义 |
| switch *假期* | 开：假期模式。房屋立即被视为离家，并且时间表中的时间每天随机偏移。只有你或自动化才能把它打开，集成从不会自己打开。重启后保持 |
| select *冬季模式* | *自动*（按 24 小时平均值）、*开*、*关* |
| switch *赖床（所有卷帘）* | 为每个卷帘打开或关闭赖床 |
| switch *自动控制（所有卷帘）* | 关：没有卷帘会自行移动，**风暴时也不会**；手动操作仍然有效。再次打开：每个卷帘立即移动到其应处的位置。各卷帘自己的*自动控制*开关保持其状态 |

## 每个卷帘 {#each-shutter}

![卷帘的设备页面和实体](images/ha-device.png)

| 实体 | 显示或执行的内容 |
|---|---|
| cover *卷帘*（百叶帘：*百叶帘*） | 真实（已校准）位置；打开、关闭、停止和设置位置都算作手动操作。移动时为*正在打开*/*正在关闭*。属性 `module_position`、`direction`、`calibrated`、`slit`、`physical_cover`（它所移动的 cover 的实体 ID）。百叶帘的设备类别为 *blind*，并且在其 cover 报告倾斜位置时显示该倾斜位置 |
| number *开口* | 以 % 表示的真实开口；设置它会把卷帘移动到该处（手动，忽略最大位置） |
| number *最大位置* | 自动控制绝不会把卷帘打开得比这更多 |
| number *最小位置* | 自动控制绝不会把卷帘关得比这更多 |
| number *防热保护位置* | 防热保护期间的位置 |
| number *防眩光位置* | 防眩光保护期间的位置 |
| number *防眩光起点* | 太阳系数（%）达到多少时，太阳被视为足够明亮而触发防眩光保护 |
| switch *自动控制* | 关：集成不会移动这个卷帘；开：它立即移动到应处的位置 |
| switch *防热保护* | 该卷帘的防热保护 |
| switch *防眩光保护* | 该卷帘的防眩光保护（默认关闭） |
| switch *赖床* | 在接下来的缝隙和白天阶段保持关闭；手动操作或到达*赖床至*的时间时结束。如果在今天该时间已过之后打开，则对明天生效。重启后保持 |
| binary_sensor *卡住*（诊断） | 当一次移动没有到位，第二次尝试后仍未到位时为开；属性 `target`、`position`（模块位置）。修复问题会给出同样的提示；二者都会在下一次成功到位的移动时清除（参见[工作原理](how-it-works.md#did-the-move-arrive)） |
| select *锁定* | *无*、*保持*、*强制打开*或*强制关闭*：显示卷帘的锁定状态，并可设置一个没有结束时间的锁定；属性 `until`（带持续时间的锁定的结束时间，否则为空）。参见[锁定](how-it-works.md#locks)和[操作](actions.md) |
| button *恢复自动控制* | 结束手动暂停和锁定，并把卷帘移动到应处的位置 |
| button *太阳已离开窗户* | 把太阳此刻离开窗户的位置记录为其[地平线](how-it-works.md#sun-on-the-window)的一个点 |
| sensor *原因* | 卷帘处于当前位置的原因：空闲、自动控制已关闭、自动控制已暂停（所有卷帘）、手动、正在校准、日照、时间表、赖床、风暴、霜冻、高温限值、低温限值、冬季、眩光、已锁定、防锁保护、通风。属性 `target_position`、`max_position`、`min_position`、`moves_since_end`、`reference_run`（正在进行参考行程）、`slat_step`（百叶帘：`pending`、`done` 或 `none`）、`language`、`decision`（每条规则的结论，参见[工作原理](how-it-works.md#rules-and-priorities)） |
| sensor *下一个动作* | 下一次阶段变化的时间；属性 `phase`、`position`、`following`（其后的两个）、`overrides`，以及有光照传感器时的 `light_gate`（`off`、`waiting`、`passed`、`fallback`）、`light_level` 和 `light_released`（[日光门控](configuration.md#daylight-gate)） |
| sensor *阶段* | 夜间、缝隙、白天或黄昏 |
| sensor *状态* | 已关闭、缝隙（缝隙张开，底杆在窗台上）、部分打开、已打开；属性 `opening`、`module_position` |
| sensor *校准*（诊断） | 已校准或未校准；各个点、模型以及每个方向的拟合度 |
| binary_sensor *阳光照在窗户上* | 太阳在窗户前方且未被遮挡（仅按几何关系）；属性 `phase` 和 `glare_phase`（防热和防眩光保护的状态：`open`、`pending`、`shading` 或 `leaving`）、`window_azimuth`、`window_tilt`、`incidence`、`shading_from_depth`（在填写了房间字段时）、`horizon`（太阳当前方向上的最低高度角，在设置了地平线时）；有外墙光照传感器时还有 `sunny`、`sun_factor`、`lux`、`source` |
| binary_sensor *手动暂停* | 手动操作后自动控制被暂停；属性 `since`、`until`、`source` |

当打开或倾斜的触点施加防锁或通风下限，以及关闭后保持一分钟期间，决策记录中会包含一行 *contacts*。

**设置与实体。** *最大位置*、*最小位置*、*防热保护位置*、*防眩光位置*、*防眩光起点*以及
开关*防热保护*和*防眩光保护*，起始值取自该卷帘的*设置*
（*自动控制*起始为开）。在你更改实体之后，它的值会被保留；之后再更改*设置*中的字段，
不会覆盖它。示例：*设置*中的*最大位置*为 100 %；你把该 number 设为 80 %；之后在
*设置*中改为 90 %，number 仍保持 80 %。请在实体上设置。
