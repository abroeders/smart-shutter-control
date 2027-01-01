<!-- source: a0b4bfb5f3ce -->
# 安装 {#installation}

## 要求 {#requirements}

- Home Assistant 2026.3 或更新版本。
- 卷帘需是可以**设置位置**的 `cover` 实体（例如 Z-Wave、Zigbee 或 Shelly 的卷帘模块）。集成本身不与硬件通信，
  它只是移动这些 cover。
- 一个室外温度传感器。
- 建议：一个或多个光伏功率传感器或室外光照传感器（lux），用来判断太阳是否真的在照射（二选一，不要同时使用；
  参见[配置](configuration.md)）；一个风速或阵风传感器（风暴）；以及每个卷帘模块上的功率传感器（用于校准和手动操作检测）。
  还可以在窗户处安装一个光照传感器，由它单独决定该卷帘是否有阳光。

## 从 Marketplace 安装（Home Assistant 2026.11 及更高版本） {#install-from-the-marketplace-home-assistant-202611-and-later}

Smart Shutter Control 位于 Marketplace 自带的目录中。

1. *设置 → Marketplace*，搜索 **Smart Shutter Control**。
2. 打开它并选择 **安装**，确认版本，再点击 **安装**。
3. 重启 Home Assistant。

Marketplace 需要连接一个 GitHub 账户（首次使用时会要求你连接）。

## 使用 HACS 安装（Home Assistant 2026.3 至 2026.10） {#install-with-hacs-home-assistant-20263-to-202610}

1. HACS → 搜索 **Smart Shutter Control**（类别为*集成*），*下载*。
2. 重启 Home Assistant。

手动安装：将 `custom_components/smart_shutter_control` 复制到你的 `config/custom_components/` 中，然后重启。

## 添加基础控制器 {#add-the-base-controller}

*设置 → 设备与服务 → 添加集成 → Smart Shutter Control。*

![在添加集成的搜索中找到 Smart Shutter Control](images/ha-install-search.png)

1. **名称**，例如*住宅*。

    ![为基础控制器命名](images/ha-install-name.png)

2. **数据源**（参见[配置](configuration.md#sources)）：室外温度（必填）、天气、
   风速和阵风传感器，以及日照来源：*光伏功率*（光伏功率传感器、光伏峰值功率）、*光照传感器（lux）*
   （光照传感器、“有阳光起点”限值）或*无*。第二页只显示所选日照来源对应的字段。

    ![基础控制器数据源表单](images/ha-install-sources.png)

基础控制器本身是一个独立的设备，它保存所有卷帘共用的设置。

## 添加卷帘 {#add-the-shutters}

在集成页面上：**添加卷帘或百叶帘**（每个卷帘一次）。

![添加卷帘或百叶帘表单](images/ha-install-shutter.png)

1. **卷帘**：已有的 cover 实体，它必须支持设置位置。每个 cover 只能有一个控制器。
2. **窗户朝向**，单位为度：0 = 北，90 = 东，180 = 南，270 = 西。把指南针应用贴在玻璃上、朝向室外，
   就能得到误差在几度以内的数值。朝西南的窗户是 225°，
   略偏西的南向窗户是 200°（更多示例见[配置](configuration.md#window-direction-tilt-and-sun-elevations)）。
3. 其他字段都有合理的默认值，参见[配置](configuration.md#a-shutter)。

每个卷帘会成为基础控制器下的一个设备，带有自己的实体，其中包括一个新的 cover
实体。请在仪表盘和自动化中使用这个实体：它显示并接受真实（已校准）的位置，
它收到的命令会立即算作手动操作。通过墙壁开关或模块自带应用进行的移动同样会被识别。

## 之后 {#then}

- [校准](calibration.md)每个卷帘，使位置成为真实位置。
- 检查[基础时间表](configuration.md#schedule)（早晨和晚上的时间）。
- 把[卡片](card.md)添加到仪表盘。
- 关闭所有已经在移动这些卷帘的自动化，否则它们会互相冲突。想一次只切换一个卷帘？
  请对你的自动化仍在控制的卷帘关闭*自动控制*。
- 预计会有一段**学习期**：在最初的几周里，集成会学习你的光伏面板或
  光照传感器在晴空下能接收到多少阳光（参见[学习](how-it-works.md#learning-the-first-weeks)）。在此之前，它
  根据*光伏峰值功率*和天气进行估算，因此请正确填写面板的峰值功率。

## 更新和移除 {#update-and-remove}

- 更新：Marketplace（或 HACS）会在*设置 → 更新*下显示新版本；安装后重启。
  更新之后，请刷新浏览器，以便使用新的卡片。
- 移除：*设置 → 设备与服务 → Smart Shutter Control → ⋮ → 删除*。你的 cover 会保持原样。
