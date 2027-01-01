# DKZ4 for Transport Fever 2

## 当前可安装版本 · DKZ4G S410

本仓库根目录的 `mod.lua` 和 `res/` 对应 2014 年六节电气化铁路编组。安装和方向幕设置见[安装说明](安装说明.txt)。下文的双形态、四变体等内容属于早期规划。

- 1969 年起可选建“北京地铁第三轨 · 80 km/h”。铺轨时开启电气化，车站里选带黄色闪电图标的电气化模块。第三轨外观随轨道类型显示，供电由游戏的电气化开关控制。
- v1.13 恢复“北京地铁第三轨 · 地铁隧道”。1969 年起在铁路轨道栏选拱形图标，开启电气化。地下正线带拱顶、灯具、管线、检修台和弯道搭接衬板。普通第三轨仍为混凝土内壁，已有地下正线可用轨道升级工具换成带拱顶的轨道。地面和道岔区请勿使用带拱顶的轨道。
- 洞门在铺轨时的[隧道菜单](https://wiki.transportfever2.com/modding/bridgestunnels.html#tunnels)单独选择，确认前选红色 M 双拱图标“北京地铁隧道”。单线单拱，5 米间距复线双拱。每孔宽 4.60 米，拱顶距轨道基面 5.36 米，适用于 S410。已建的砖洞门不会自动替换。
- 两种地下站均有 120 米站台，两端各带 12 米拱形隧道。站内使用独立的隧道类型、透明内外壁和隐藏洞门，站台端墙与区间共用拱形轮廓。默认埋深 20 米，可选 25 米或原深度。埋深从放置基面量至轨道基面。加深时用折返楼梯衔接原地面入口。
- 1969 年起可选建“北京地铁 · 八角游乐园式地下侧式站”。埋深可选 10、20、25 米，线间距 5 米。采用改造前的独立侧台布局，两侧入口都要接路。
- 1999 年起可选建“北京地铁 · 国贸式地下岛式站”。埋深可选 15、20、25 米，线间距 15 米。四个出入口通过地下站厅和四组楼梯连接中央岛台。
- 1999 年起可选建“北京地铁 · 四惠式地面岛式站”。参考[四惠站的分层布局](https://zh.wikipedia.org/wiki/四惠站#车站结构)，一座 120 米中央岛台服务两条地面线，楼上为跨线站厅。两线中心相距 15 米，第三轨朝外。接入普通双线时需预留变线距离。
- 2003 年起可选建“北京地铁 · 高架侧式站”。站内双线使用上述电气化第三轨，轨道基面离地 8 米，外侧各有 120 米站台。地面入口在站厅两侧，需接城市道路。站名随存档变化。外形参考[八通线双桥站的白色顶棚、玻璃幕墙和蓝色钢柱](https://news.sina.com.cn/c/2003-11-05/13461061498s.shtml)，按游戏需要调整了平面布局。
- 渡线斜接线使用橙色双短线图标的“北京地铁第三轨 · 道岔断口”，保持电气化。正线反向铺设可让接触轨朝外。已有线路用[铁路升级工具](https://transportfever2.com/wiki/gamemanual/streetstracks.html)按住 Shift 逐段替换斜接线和两侧护罩侵入渡线的短段。
- 车头卤素灯和红色 LED 尾灯随折返切换。每侧原有双圆灯的上灯随门动作闪烁，全开常亮，关严熄灭。客室保留原有门楣布局。
- 开关门使用实拍录音，提示开始 1.75 秒后门扇移动。采样来源见 [Credits](Credits.md)。
- 原版使用 [TF2 的 NEXT_STOP](https://wiki.transportfever2.com/modding/resourcetypes/mdl.html) 显示下一站。启用 [CommonAPI2 的 LINE_DESTINATION](https://www.transportfever.net/lexicon/entry/344-commonapi2-endhaltestellen-anzeige-line-destination/) 并标记终点后，车头显示终点，客室轮播终点和下一站。

仓库已包含生成的资源。维护时可用 Python 3 运行 `python tools/build_s410_lights.py` 重建灯具及屏面，运行 `python tools/build_third_rail.py` 重建第三轨网格和材质贴图。菜单图标使用 `blender -b --factory-startup -P tools/render_third_rail.py` 渲染。

运行 `python tools/build_elevated.py` 和 `python tools/build_ground.py` 分别重建高架站、地面站的网格和共享贴图。安装 Python 包 `lupa` 后，依次运行 `python tools/render_elevated.py` 和 `blender -b --factory-startup -P tools/render_elevated.py` 生成高架站菜单图标和预览图。地面站在这两条渲染命令末尾都追加 ` -- ground`。预览回读车站、接触轨及列车的导出网格，原版走行轨与轨枕用简化几何示意。

运行 `python tools/build_underground.py` 重建两座地下站。渲染时在上述两条渲染命令末尾都追加 ` -- guomao` 或 ` -- bajiao`。地下站与地面站共用材质和候车设施。入口位置同时用于调整地形和楼梯开口，地面不布置整站大小的碰撞盒。

安装 NumPy 后运行 `python tools/build_tunnel.py` 重建站端和区间衬砌，运行 `python tools/build_portal.py` 重建地面洞门和区间混凝土材质。修改断面后也要重建地下站端墙。对上述两条车站渲染命令使用 ` -- portal` 生成隧道菜单图标及单双线洞门预览。使用 ` -- tunnel guomao` 或 ` -- tunnel bajiao` 预览带设备的区间与站端。预览中的光照由 Blender 模拟。

运行 `python tools/check_s410.py "游戏安装目录"` 验证模型、动画、声音和轨道资源。检查会对照本机原版轨道的网格、材质顺序和变换，核对断口与普通第三轨的供电及线路参数，并模拟终点站扩展开关。车站检查会执行建造脚本，核对桥梁、隧道、轨道端点、站台分组、行人路径连通性和三档网格。四种车站的道路连接、接轨、双向停靠与上下客、地下站的地形开口和隧道显示，以及断口效果仍需游戏内验证。

---

### 北京地铁 DKZ4 型电动车组 · 铁路 / 有轨电车 双形态模组

[![Transport Fever 2](https://img.shields.io/badge/Transport%20Fever%202-mod-blue)](https://www.transportfever2.com/)
[![状态](https://img.shields.io/badge/状态-架构设计阶段-orange)](#路线图)

> 把 1999 年上线、跑了 25 年的北京地铁 **DKZ4 型电动车组**（B4000 → DKZ4 → DKZ4G → DKZ4AG）
> 搬进 Transport Fever 2。装上本模组后，**铁路车辆段**和**有轨电车车辆段**都能买到它，
> 并且可以选**内燃动车组**配置——这样就不强制要求接触网。做法见
> [§2 两种形态怎么实现](#2-两种形态怎么实现)。

工程协作规范见 [AGENTS.md](AGENTS.md)。三维模型制作需求见 [MODEL.md](MODEL.md)（给建模师）。

---

## 目录

- [1. 这是什么](#1-这是什么)
- [2. 两种形态怎么实现](#2-两种形态怎么实现)
- [3. 功能特性](#3-功能特性)
- [4. 安装](#4-安装)
- [5. 玩家使用指南](#5-玩家使用指南)
- [6. 架构总览](#6-架构总览)
- [7. 车辆数据基准](#7-车辆数据基准)
- [8. 可选依赖模组](#8-可选依赖模组)
- [9. 开发者：构建与验证](#9-开发者构建与验证)
- [10. 路线图](#10-路线图)
- [11. 许可、致谢与参考](#11-许可致谢与参考)

---

## 1. 这是什么

**DKZ4** 是北京地铁为复八线开通而订购的首款 VVVF 变频控制列车，1998–1999 年由长春客车厂（19 列）与北京地铁车辆厂（12 列）制造，共 31 组 186 辆，1999 年 2 月 8 日投入运营，长期服务 1 号线，2021 年 8 月 29 日起与八通线直通运行，2024 年起逐步退役。

它有三个很适合做模组的特征：

1. **标志性的 GTO-VVVF 音效**——被大量车迷视为"最能代表北京地铁的声音"之一（后因信号改造换成 IGBT-VVVF，成为绝响）。
2. **外形辨识度高**——鼓型耐候钢车体、银灰涂装、每节车厢 4 对电控气动内藏门。
3. **规格干净**——6 辆编组（3M3T）、DC 750V 第三轨供电、轨距 1435 mm、设计时速 80 km/h。数据齐全，便于精确建模。

本模组把它做成一套可在 TF2 中购买、编组、运营的载具：**铁路车辆段**和**有轨电车车辆段**都能买到它，并且可选**内燃动车组**配置，从而不强制要求接触网。

---

## 2. 两种形态怎么实现

需求拆成四条，本模组**全部支持**——即 **2 种承运方式 × 2 种动力类型 = 4 个变体**：

| # | 变体代号 | 车辆段 | 跑在 | 动力 | 需要接触网 |
| --- | --- | --- | --- | --- | --- |
| 1 | `rail_electric` | 铁路车辆段 | 铁轨 | 电力动车组 | ✅ 需要 |
| 2 | `rail_diesel` | 铁路车辆段 | 铁轨 | 内燃动车组 | ❌ 不需要 |
| 3 | `tram_electric` | 有轨电车车辆段 | 电车轨 | 电力动车组 | ✅ 需要 |
| 4 | `tram_diesel` | 有轨电车车辆段 | 电车轨 | 内燃动车组 | ❌ 不需要 |

**四个变体共用同一套三维网格**（建模师只做一遍），区别只在配置：

| 差异点 | 由什么决定 |
| --- | --- |
| 能跑哪种网络、进哪个车库 | `transportVehicle.carrier`（`"RAIL"` / `"TRAM"`） |
| 是否需要接触网 | `engines.type`（`"ELECTRIC"` / `"DIESEL"`） |
| 司机驾照类型 | `seatProvider.drivingLicense` |

实现方式是 **双登记（Dual Registration）**：一套三维资产 + 多份模型定义。下面先说明为什么必须分开定义，再讲具体结构与动力选项。

> 🏗️ **配套基础设施**（第三轨铁路、地铁车站、第三轨电车道路）规划见 [FUTUREPLAN.md](FUTUREPLAN.md)。

### 2.1 为什么必须分开定义

TF2 用 `transportVehicle.carrier` 字段把载具绑定到**唯一**一种承运方式，取值只能是 `"RAIL"` / `"TRAM"` / `"ROAD"` / `"WATER"` / `"AIR"`：

```lua
transportVehicle = {
  carrier = "RAIL",   -- 或 "TRAM"，二选一，没有第三个值
  ...
}
```

有轨电车虽然同样用 `railVehicle` 元数据块描述动力学（转向架、轴、灯光闪烁），但它的 `carrier` 是 `"TRAM"`，跑在**城市街道**的电车轨道上；铁路车的 `carrier` 是 `"RAIL"`，跑在玩家自己铺的铁轨上。**这是两套彼此隔离的交通网络**，站点、车库、线路分配都按 carrier 分开。

社区对此有明确、反复的结论：

> "Das ist in TPF2 nicht vorgesehen und daher nicht möglich. Entweder du hast eine Straßenbahn oder einen Zug."
> （TF2 里没有这个设计，所以不可能。你要么有一辆有轨电车，要么有一列火车。）
> —— Mikal 15，[Transport Fever Community](https://www.transportfever.net/thread/22158-vielleicht-ein-alte-frage-aber/?postID=435935#post435935)

> "Nein, das kannst du nicht wirklich miteinander verbinden, es sind zwei getrennte Systeme."
> （不行，你无法真正把它们连接起来，这是两个分离的系统。）
> —— WernerK，[同串](https://www.transportfever.net/thread/22158-vielleicht-ein-alte-frage-aber/?postID=435936#post435936)

### 2.2 本模组的解法：双登记（Dual Registration）

**一套三维资产 + 两份模型定义。**

```
              ┌──────────────────────────────┐
              │  共享资产层（只有一份）        │
              │  dkz4_head / dkz4_car 网格    │
              │  .msh / .msh.blob / .mtl      │
              │  / 贴图 / 音效                 │
              └──────────────┬───────────────┘
                             │ 被 16 份定义引用
        ┌────────────────────┼────────────────────┐
        ▼                    ▼                    ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ rail_electric │   │ rail_diesel   │   │ tram_electric │  …
│ carrier=RAIL  │   │ carrier=RAIL  │   │ carrier=TRAM  │
│ type=ELECTRIC │   │ type=DIESEL   │   │ type=ELECTRIC │
└───────┬───────┘   └───────┬───────┘   └───────┬───────┘
        ▼                   ▼                   ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ 铁路编组       │   │ 铁路编组       │   │ 电车编组       │
│ 6 辆编组       │   │ 6 辆编组       │   │ 6 辆编组       │
└───────┬───────┘   └───────┬───────┘   └───────┬───────┘
        ▼                   ▼                   ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ 铁路车辆段     │   │ 铁路车辆段     │   │ 电车车辆段     │
│ 电力版         │   │ 内燃版         │   │ 电力版         │
└───────────────┘   └───────────────┘   └───────────────┘
                                    （第 4 个变体 tram_diesel 同理，略）
```

对玩家的体感就是：**打开铁路车辆段，能看到 DKZ4 的"电力版"和"内燃版"；打开电车车辆段，同样能看到这两版。** 四个版本外观、参数、音效完全一致，只有能跑的网络和是否要接触网不同。

### 2.3 社区先例：这条路已经被验证过

双登记是**唯一被大规模验证过**的路线，Steam 创意工坊上有两个订阅量数千的同构模组：

| 模组 | 作者 | 订阅 | 做法 |
| --- | --- | --- | --- |
| [Tram-train Cargotrams](https://steamcommunity.com/sharedfiles/filedetails/?id=2030639567) | ClaudeJ | 5,506 | "creates a train version of each Elli's Cargotrams vehicle, that uses the railroads instead of the tram rails" —— 给每个电车**再生成一份铁路版** |
| [Trams As Trains](https://steamcommunity.com/sharedfiles/filedetails/?id=1622167551) | Mad Hatter | 5,027 | 把原版电车重新登记为铁路载具（TPF1 时代，同样思路） |

ClaudeJ 在模组说明里把原因写得非常直白：

> "they cannot [switch between track types]. It's either on the tram tracks, either on the train tracks. **That is why this mod exists as they have to be a vehicle on their own.**"

（它们无法在两种轨道间切换，要么在电车轨上，要么在铁轨上。**这就是这个模组存在的原因——它们必须各自成为独立载具。**）

也就是说：**5,500 订阅的模组作者、资深模组作者 WernerK、以及官方 wiki 的措辞，三方独立指向同一结论。** 本模组采用同一架构，并把它做完整（含编组、菜单分组、音效、三语）。

### 2.4 其他可选玩法（需要第三方模组，非本模组主线）

| 级别 | 方案 | 能做到 | 代价 / 风险 |
| --- | --- | --- | --- |
| **T0** ✅ 本模组主线 | **双登记**：两份 `.mdl` + 共享资产 | 铁路段跑铁路版，城市段跑电车版；两网各自独立运营 | 需要建两条线；换乘靠车站 |
| **T1** ⚠️ 需要第三方模组 | **视觉共线**：用 [Parallel-Tool](https://www.transportfever.net/filebase/entry/6753-parallel-tool) 把铁轨精确铺在**隐形电车轨**上方，或反过来 | 看上去同一辆车在同一条街上跑 | 只是"看起来像"；操作门槛高；轨道仍是两套 |
| **T2** ✅ 推荐玩法 | **换乘衔接**：铁路线 + 电车线在枢纽站换乘，时刻表对齐 | 玩家层面体验为"一趟门到门旅程" | 需要规划设计，不是载具能力 |
| **T3** ❌ 不做 | Lua 运行时改写 `carrier` | 名义上"一个实体双网" | 破坏线路分配与存档兼容；非官方支持路径；必然出 bug |

> T1 的社区实践可参考 [Advanced Tram System (ATS)](https://www.transportfever.net/filebase/entry/7385-advanced-tram-system)，它提供了自成路权的电车轨道、隧道口与兼容车库。
> WernerK 在同一讨论中确认这条路"是一个很复杂的题目"，目前都是折中方案。

### 2.5 四个变体的完整定义

**carrier 与 engines.type 是两个正交的开关**，组合出 4 个变体。

```lua
-- 变体 1：rail_electric（铁路 · 电力）
transportVehicle = { carrier = "RAIL", … }
railVehicle     = { engines = { { type = "ELECTRIC", power = 720, tractiveEffort = 49 } }, … }
seatProvider    = { drivingLicense = "RAIL", … }

-- 变体 2：rail_diesel（铁路 · 内燃）—— 免接触网
transportVehicle = { carrier = "RAIL", … }
railVehicle     = { engines = { { type = "DIESEL",   power = 720, tractiveEffort = 49 } }, … }
seatProvider    = { drivingLicense = "RAIL", … }

-- 变体 3 / 4：tram_electric / tram_diesel —— 与上面完全相同，只有 carrier 与驾照变成 "TRAM"
```

| 变体 | `carrier` | `engines.type` | `drivingLicense` |
| --- | --- | --- | --- |
| `rail_electric` | `"RAIL"` | `"ELECTRIC"` | `"RAIL"` |
| `rail_diesel` | `"RAIL"` | `"DIESEL"` | `"RAIL"` |
| `tram_electric` | `"TRAM"` | `"ELECTRIC"` | `"TRAM"` |
| `tram_diesel` | `"TRAM"` | `"DIESEL"` | `"TRAM"` |

**为什么电力版也需要集电靴模型**：真车是 **DC 750 V 第三轨供电**，用**上接触型集电靴**，没有受电弓。而 TF2 的电力载具只认接触网。所以本模组的做法是：

- **模型层**：只做**集电靴**（放在车下），**不做受电弓**
- **配置层**：轨道照常设为"带接触网"（`catenary` 块合法），但**接触网在地图上不可见**——玩家看到的只有第三轨

> 🏗️ 让接触网隐形的轨道类型属于配套基础设施，规划见 [FUTUREPLAN.md §3](FUTUREPLAN.md)。在它做好之前，电力版会显示原版接触网——功能正常，只是观感不对。

> ⚠️ `DIESEL` 在 TF2 中按内燃机计算排放，因此内燃变体的运行成本与环境影响高于电力变体——这是**符合预期的平衡后果**，不是 bug。

### 2.6 编组长度

**一律 6 辆固定编组，与真车一致（3M3T）。**

曾经考虑过给电车变体提供 4 辆 / 2 辆短编组（担心 6×19 m = 114 m 在电车站台和急弯上太长），
但为了精简已取消。**四个变体的编组长度完全一致，只有承运方式和动力类型不同。**

> ⚠️ **已知风险**：电车变体在急弯或短站台上可能出现观感问题。若实机发现明显穿模或站台对不上，
> 再回头评估是否需要短编组——目前先按 6 辆做。

---

## 3. 功能特性

- ✅ **四变体**：`rail_electric` / `rail_diesel` / `tram_electric` / `tram_diesel`，**共享同一套网格**（建模只做一遍）
- ✅ **内燃变体免接触网**：不想全线电气化也能跑
- ✅ **6 辆固定编组**：四个变体长度一致，与真车 3M3T 编成 1:1 对应
- ✅ **外观还原**：鼓型车体、银灰涂装、每节 4 对双扇内藏门、车顶空调机组、**车下集电靴**、LCD 动态电子地图
- ✅ **正确的位置相关灯光**：按 `frontForwardParts` / `backForwardParts` 等配置切换头/尾灯光
- ✅ **门动画**：左右侧开门/关门事件（`open_doors_left` / `open_doors_right` …）
- ✅ **可换向运行（reversible）**：不需要在终点站掉头
- ✅ **GTO-VVVF 音效集**：还原出厂时东洋电机制造 RG644-A-M 逆变器的音色
- ✅ **购买菜单分组**：电力版与内燃版归入同一菜单条目
- ✅ **三语本地化**：简体中文 / English / Deutsch
- ⚙️ **第三轨的观感**由配套基础设施模组提供（接触网隐形、地图上只见第三轨），见 [FUTUREPLAN.md](FUTUREPLAN.md)

---

## 4. 安装

### Steam 创意工坊（推荐）
1. 订阅本模组。
2. 启动游戏 → **模组** 菜单中确认已启用。
3. 加载/新建存档 → 在车辆段中即可看到 DKZ4。

### 手动安装
把 `dsh_dkz4_1` 整个文件夹放入**用户数据目录**的手动模组文件夹（推荐）：

```
# Steam (Windows)
<Steam>\userdata\<你的SteamID>\1066780\local\mods\
# 非 Steam（GOG / Epic，Windows）
%APPDATA%\Transport Fever 2\mods\
```

也可以放入安装目录的 `mods\`：

```
<Steam>\steamapps\common\Transport Fever 2\mods\
```

> 模组文件夹名必须保持 `<id>_<major_version>` 格式（如 `dsh_dkz4_1`），不要改名。
> 不要直接往创意工坊目录 `steamapps\workshop\content\1066780` 或 mod.io 目录里放东西。
> 目录说明见 [Game File Locations](https://wiki.transportfever2.com/doku.php?id=gamemanual:gamefilelocations)。

---

## 5. 玩家使用指南

### 5.1 铁路变体
1. 建**铁路车辆段**。
2. 购买 **DKZ4（铁路）**，选择电力版或内燃版。编组固定 6 辆。
   - **内燃版** → 随便铺轨，**不需要电气化**。
   - **电力版** → 需要铺**电气化铁轨**（接触网）。
3. 右键车辆可查看编组构成：`Mc + T + M + T + T + Mc`（即 `先头动车 + 拖车 + 中间动车 + 拖车 + 拖车 + 先头动车`），与真车 1:1 一致。
4. 因车辆可换向（reversible），终点站无需掉头。

### 5.2 电车变体
1. 建**有轨电车车辆段**，在城市街道上铺**电车轨道**（街道面板的"电车轨道"叠加层）。
2. 购买 **DKZ4（有轨电车）**，同样选电力版或内燃版。编组固定 6 辆。
3. 动力类型的选择同上：**内燃**不需要接触网，**电力**需要街道区段已电气化。

### 5.3 想体验"一趟车跑完全程"？
用 **T2 换乘方案**：在两网交界处建一个车站，铁路线在此终到，电车线从此始发，对齐时刻表。玩家出行的实际体验是连续的。

如果一定要"同一辆车"的视觉效果，请先安装 [Parallel-Tool](https://www.transportfever.net/filebase/entry/6753-parallel-tool)，参考 [§2.4](#24-其他可选玩法需要第三方模组非本模组主线) 的 T1 级别说明。

### 5.4 常见问题

| 现象 | 原因 / 解决 |
| --- | --- |
| 铁路车辆段里找不到车 | 确认车库类型是**铁路车辆段**，且当前年份 ≥ 1999（DKZ4 的 `availability.yearFrom`） |
| 车买了但不动 | 用的是**电力**配置但轨道未电气化。要么给轨道加接触网，要么改买**内燃**配置 |
| 电车版在急弯穿模 | 编组固定 6 辆（114 m），电车小半径弯道上可能别扭。目前无短编组可选，属**已知风险**，待实机验证 |
| 与某个模组冲突 | 报告时请附 `stdout.txt`，并列出已启用模组 |
| 存档提示移除模组警告 | `severityRemove = "CRITICAL"` 是预期行为，移除前请把在运营的 DKZ4 全部退役 |

---

## 6. 架构总览

### 6.1 分层设计

本模组在概念上分五层。**关键在于第 2 层被"分叉"成多个变体，而第 1 层保持单一来源。**

| 层 | 名称 | 内容 | 份数 |
| --- | --- | --- | --- |
| L1 | **资产层** | `.msh` + `.msh.blob` 网格、`.mtl` 材质、贴图、音效 | **1 份（4 个变体共享）** |
| L2 | **载具定义层** | `.mdl`：`transportVehicle` + `railVehicle` + `seatProvider` | **16 份** = 4 车种 × 4 变体，+ 2 份菜单占位 |
| L3 | **编组层** | `res/config/multiple_unit/*.lua`：把单车按 `head→trail_a→mid→trail_b→trail_a→head` 拼成 6 辆编组 | **每个变体 1 份，共 4 份** |
| L4 | **本地化 / 元数据层** | `mod.lua`、`strings.lua`、`filesystem.lua` | 各 1 份 |
| L5 | **可选基础设施层** | `res/config/sound_set/*.lua`；第三轨轨道在 [FUTUREPLAN.md](FUTUREPLAN.md) | 按需 |

> **L2 的 16 份全由脚本生成**，内容 95% 相同，只有 `carrier` / `engines.type` / `drivingLicense` / 重量/功率几个字段不同。手写无意义，见 [§6.4](#64-多份定义的核心mdl-骨架)。

### 6.2 目录结构（目标）

```
mod/dsh_dkz4_1/                          # ← 模组根目录，名必须为 <id>_<major_version>
├── mod.lua                              # 模组元数据：名称、作者、标签、severity
├── strings.lua                          # zh_CN / en / de 翻译表
├── filesystem.lua                       # （可选）隐藏不需要的资源
├── image_00.tga                         # 模组列表缩略图，320×180
├── preview.jpg                          # 创意工坊预览图
├── documents/                           # 游戏忽略，放玩家手册
│   └── DKZ4-玩家手册.md
└── res/                                 # 内容全部在这里，等价于覆盖到游戏 res/
    ├── config/
    │   ├── multiple_unit/               # 编组定义（4 份，每变体 1 份，均 6 辆）
    │   │   ├── dkz4_rail_electric_6car.lua    # 铁路·电力（原型编组 3M3T）
    │   │   ├── dkz4_rail_diesel_6car.lua      # 铁路·内燃
    │   │   ├── dkz4_tram_electric_6car.lua    # 电车·电力
    │   │   └── dkz4_tram_diesel_6car.lua      # 电车·内燃
    │   └── sound_set/
    │       └── dkz4_gto_vvvf.lua        # VVVF 音效集（电力变体用）
    ├── models/
    │   ├── model/vehicle/dkz4/          # ★ 多份定义的发生地
    │   │   # 命名：dkz4_<车种>_<承运>_<动力>.mdl
    │   │   #   车种 ∈ head / mid / trail_a / trail_b      （共 4 种）
    │   │   #   承运 ∈ rail / tram                          （共 2 种）
    │   │   #   动力 ∈ electric / diesel                    （共 2 种）
    │   │   # → 共 16 份，全部由 tools/gen_mdl.py 生成
    │   │   ├── dkz4_head_rail_electric.mdl       # Mc / DK28 先头动车 · 铁路 · 电力
    │   │   ├── dkz4_head_rail_diesel.mdl         # 同上 · 内燃
    │   │   ├── dkz4_head_tram_electric.mdl       # 同上 · 电车 · 电力
    │   │   ├── dkz4_head_tram_diesel.mdl
    │   │   ├── dkz4_mid_rail_electric.mdl        # M / DK29 中间动车
    │   │   ├── dkz4_trail_a_rail_electric.mdl    # 拖车 26.9 t
    │   │   ├── dkz4_trail_b_rail_electric.mdl    # 拖车 24.3 t
    │   │   ├── … （其余 8 份同理）
    │   │   ├── dkz4_menu_group_rail.mdl          # 铁路菜单分组占位（multipleUnitOnly = true）
    │   │   └── dkz4_menu_group_tram.mdl          # 电车菜单分组占位
    │   ├── mesh/vehicle/dkz4/           # ★ 只有 2 个网格**来源**，16 份定义共享
    │   │   ├── dkz4_head_*.msh(.blob)   # 车头（带司机室）
    │   │   └── dkz4_car_*.msh(.blob)    # 车厢（mid / trail_a / trail_b 共用）
    │   │   # ⚠️ 口径：TF2 的 .msh 是**每个对象一个文件**（原版一辆车有 92 个），
    │   │   #    「2 个网格」指的是 2 个**来源**，不是磁盘上只有 2 个文件 —— ADR-0012
    │   ├── material/vehicle/dkz4/
    │   └── animation/vehicle/dkz4/
    ├── textures/
    │   ├── models/vehicle/dkz4/
    │   └── ui/models_small/             # 购买菜单分组图
    ├── audio/effects/vehicle/dkz4/
    └── strings/
```

> 🔑 **关键点：`res/models/mesh/` 下只有 2 个网格，但 `res/models/model/` 下有 16 份定义。**
> 这 16 份定义通过 `/` 前缀共享网格引用（见 [§6.4](#64-多份定义的核心mdl-骨架)），**不复制任何几何数据**。

> **为什么仓库根目录不等于模组目录？** 因为模组目录名被 TF2 规定为 `<id>_<major_version>`，而我们还需要放 `docs/`、`tools/`、`data/`、`source/` 这些**不应该进游戏**的东西。所以仓库里用 `mod/dsh_dkz4_1/` 隔离"要发布的部分"。详见 [AGENTS.md §3](AGENTS.md)。

### 6.3 数据流

```
                    ┌─────────────────┐
                    │ docs/02-数据基准 │  ← 人读的唯一数据真源
                    │ data/dkz4.yaml   │  ← 机读的唯一数据真源
                    └────────┬────────┘
                             │ tools/gen_mdl.py
                             ▼
   ┌───────────────────────────────────────────────────────────┐
   │  dkz4_<车种>_<承运>_<动力>.mdl  × 16                       │
   │    车种 ∈ head / mid / trail_a / trail_b                   │
   │    承运 ∈ rail / tram        → carrier                     │
   │    动力 ∈ electric / diesel  → engines.type                │
   │                                                           │
   │  16 份定义全部通过 "/" 前缀引用同一批网格：                  │
   │    /vehicle/dkz4/dkz4_head  （仅 1 份几何数据）             │
   │    /vehicle/dkz4/dkz4_car   （仅 1 份几何数据）             │
   └───────────────────────────┬───────────────────────────────┘
                               │ tools/gen_mu.py
                               ▼
              res/config/multiple_unit/*.lua（4 份编组，均 6 辆）
              （vehicles = { {name=..., forward=...}, ... }）
                               │ tools/build.py
                               ▼
                    mod/dsh_dkz4_1/  ──▶  staging_area  ──▶  Steam Workshop / mod.io
```

三维资产走另一条路，**不能自动化**，而且——**TF2 没有官方 Blender 插件**：

```
source/blender/dkz4.blend
        │  导出 FBX
        ▼
Model Editor（游戏安装目录 ModelEditor.bat）
        │  IMPORT → SAVE（勾选 MESH）
        ▼
res/models/mesh/vehicle/dkz4/*.msh + *.msh.blob
```

> ⚠️ **一个流传很广的误解**：TF2 官方**并不提供** Blender 导出插件。官方主力建模工具是 **Modo**，官方路径是 **FBX → Model Editor**。网上能搜到的 "Blender Import/Export Addon" 是 **TF1 时代**的产物（不兼容 Blender ≥ 2.80），需配合 TPF1→TPF2 转换器两步走。
> `.msh` 索引文件本身是**文本 Lua**，理论上可手改；`.msh.blob` 才是**二进制**且只被粗粒度文档化——**一律走工具链产出，不要手写**。详见 [AGENTS.md §2.2](AGENTS.md)。
>
> 📐 **三维模型的外包需求见 [MODEL.md](MODEL.md)**——那份文档是给建模师看的，包含坐标约定、尺寸基准、命名规范、动画名、贴图规格与交付自检清单，**不需要建模师了解 TF2 模组系统**。

**当前实现状态（2026-10-03，[ADR-0018](docs/09-决策记录.md#adr-0018)）**：
外包已废弃，改为 **AI 用 Blender 无界面脚本参数化生成**。已产出车头 / 车厢 × LOD0/1/2
（`source/fbx/dkz4-vehicle-*`）+ 18 张贴图 + 10 个材质 + 开门动画，交付包在
`build/delivery/DKZ4-模型交付/02-阶段2-完整模型/`。**但 `.msh` / `.msh.blob` 仍需人工用
Model Editor 导入 FBX 产出**，`data/dkz4.yaml` 的 `mesh_source.mode` 目前仍是 `placeholder`，
游戏内行为一次都没有验证过（见 [验证清单 §7](docs/03-验证清单.md)）。
动画位移轴采用 **X（车长）** 而非 MODEL.md §8.2 的「局部 Y」，原因与影响见
[docs/model-补充说明-02.md](docs/model-补充说明-02.md)。

### 6.4 多份定义的核心：`.mdl` 骨架

以下是 **`dkz4_head_rail_electric.mdl`（铁路 · 电力 · 先头动车）** 的**示意骨架**（字段值取自数据基准；完整字段集请对照原版车辆 `.mdl`）：

```lua
-- GENERATED BY tools/gen_mdl.py -- DO NOT EDIT
function data()
return {
  metadata = {
    description = {
      name = _("DKZ4 先头车"),
      description = _("北京地铁 DKZ4 型电动车组 · 铁路 · 电力"),
    },
    availability = { yearFrom = 1999, yearTo = 0 },

    -- ① 承运方式：铁路（4 个变体之一）
    transportVehicle = {
      carrier = "RAIL",
      loadSpeed = 4,
      -- 🔴 部件定义**不设** groupFileName（原版 376 份车辆 .mdl 全部是空串），
      --    分组设在编组 .lua 上，见 §6.6 与 docs/09-决策记录.md ADR-0004
      groupFileName = "",
      multipleUnitOnly = true,       -- 部件自身不出售，只作为编组部件
      reversible = true,             -- 可换向，终点站不调头
      -- ⚠️ 真实结构比这深两层，以原版车辆 .mdl 为准：
      --     compartmentsList[1].loadConfigs[1].cargoEntries[1].capacity
      --     生成物直接看 mod/dsh_dkz4_1/res/models/model/vehicle/dkz4/*.mdl
      compartmentsList = {
        { loadConfigs = { { cargoEntries = { { capacity = 230, seats = { }, type = "PASSENGERS" } }, toHide = { } } } },
      },
    },

    -- ② 动力学：rail 与 tram 共用同一套 railVehicle 结构
    railVehicle = {
      topSpeed = 22.22,              -- m/s（= 80 km/h 设计最高速度）
      weight = 33.5,                 -- t（Mc / DK28 真车值）
      engines = {
        { type = "ELECTRIC", power = 720, tractiveEffort = 49 },
      },
      configs = {
        {
          -- ★ 引用共享网格（"tram" 变体引用的是同一批）
          axles = { "/vehicle/dkz4/dkz4_axle_lod0.msh" },
          frontForwardParts = { 10 },   -- 仅头车且正向行驶时可见
          backForwardParts  = { 11 },
        },
      },
      soundSet = { name = "dkz4_gto_vvvf" },
    },

    -- ③ 司机台：驾照类型必须与 carrier 一致
    seatProvider = {
      drivingLicense = "RAIL",
      seats = {
        { group = 10, crew = true, forward = true,  animation = "driving_upright",
          transf = { 1,0,0,0, 0,1,0,0, 0,0,1,0,  8.5, 0.15, 1.35, 1 } },
        { group = 12, crew = true, forward = false, animation = "driving_upright",
          transf = { 1,0,0,0, 0,1,0,0, 0,0,1,0, -8.5, 0.15, 1.35, 1 } },
      },
    },

    cost        = { price = -1, priceScale = 1 },   -- -1 = 自动定价
    maintenance = { runningCosts = -1, runningCostScale = 1, lifespan = 30 * 730 },
  },

  boundingInfo = { bbMin = { -9.5, -1.4, 0 }, bbMax = { 9.5, 1.4, 3.51 } },
  lods = { { node = { children = {}, transf = { 1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1 } },
             static = false, visibleFrom = 0, visibleTo = 500 } },
  version = 1,
}
end
```

**其余 15 份定义的差异，全部只在这几个字段：**

| 变体 | 与上面骨架的差异 |
| --- | --- |
| `rail_diesel` | `engines.type` → `"DIESEL"`；描述改"内燃"；**其余相同** |
| `tram_electric` | `carrier` → `"TRAM"`；`drivingLicense` → `"TRAM"`；`groupFileName` → `…_tram.mdl`；`topSpeed` → `19.44`；加 `blinkInterval = 500` 与电车转向灯字段；**其余相同** |
| `tram_diesel` | 上面两组改动同时应用 |
| `mid` / `trail_a` / `trail_b` | `weight` 换成对应车种（32.1 / 26.9 / 24.3 t）；拖车 `engines` → **空表**（与原版一致，ADR-0008）；容量换 245 |

```lua
-- 举例：电车 · 电力 · 先头车（dkz4_head_tram_electric.mdl）的差异部分
transportVehicle = {
  carrier = "TRAM",
  groupFileName = "vehicle/dkz4/dkz4_menu_group_tram.mdl",
  …
},
railVehicle = {
  topSpeed = 19.44,                  -- m/s（= 70 km/h，城市限速）
  -- ⚠️ 更正：blinkInterval 并非电车专有——原版巴士与铁路车辆同样带这个字段，
  --    它只是从模板继承的通用字段，不是"电车转向灯"的开关
  blinkInterval = 500,               -- 转向灯闪烁周期（毫秒）
  configs = {
    {
      axles = { "/vehicle/dkz4/dkz4_axle_lod0.msh" },   -- ★ 与铁路版同一个文件
      frontForwardParts = { 10 },
      backForwardParts  = { 11 },
      blinkLightsLeft0  = { 20 }, blinkingLights0 = { 21 },   -- 电车专有
      blinkLightsRight0 = { 22 }, blinkingLights1 = { 23 },
    },
  },
},
seatProvider = { drivingLicense = "TRAM", seats = { /* 同上 */ } },
```

**注意所有 16 份 `.mdl` 指向的是同一批 `.msh` 文件**——这正是"共享资产层"的体现，**绝不各存一份网格**。

### 6.5 编组定义

`res/config/multiple_unit/dkz4_rail_electric_6car.lua`：

```lua
-- GENERATED BY tools/gen_mu.py -- DO NOT EDIT
-- 真实编成：Mc - T - M - T - T - Mc
--           DK28+DK30+DK29+DK31+DK31+DK28
function data()
return {
  vehicles = {
    { name = "vehicle/dkz4/dkz4_head_rail_electric.mdl",    forward = true  },  -- 1  Mc  先头动车（司机室）
    { name = "vehicle/dkz4/dkz4_trail_a_rail_electric.mdl", forward = true  },  -- 2  T   拖车 26.9 t
    { name = "vehicle/dkz4/dkz4_mid_rail_electric.mdl",     forward = true  },  -- 3  M   中间动车
    { name = "vehicle/dkz4/dkz4_trail_b_rail_electric.mdl", forward = true  },  -- 4  T   拖车 24.3 t
    { name = "vehicle/dkz4/dkz4_trail_a_rail_electric.mdl", forward = true  },  -- 5  T   拖车 26.9 t
    { name = "vehicle/dkz4/dkz4_head_rail_electric.mdl",    forward = false },  -- 6  Mc  先头动车（反向）
  },
  name = _("DKZ4_MU_NAME_RAIL_ELECTRIC"),
  desc = _("DKZ4_MU_DESC_RAIL_ELECTRIC"),
  -- ★ 同 carrier 的电力/内燃共用这同一个分组头 → 菜单里合并成一个条目
  groupFileName = "vehicle/dkz4/dkz4_menu_group_rail.mdl",
}
end
```

> 其余 3 份编组只是把文件名的 `<承运>_<动力>` 段换掉（长度一律 6 辆）。
> **全部由 `tools/gen_mu.py` 生成**，真实产物见
> `mod/dsh_dkz4_1/res/config/multiple_unit/`。

**这个顺序不是简化，是 1:1 还原。** 真车编成为 **Mc–T–M–T–T–Mc**（DK28 + DK30 + DK29 + DK31 + DK31 + DK28），UIC 轴式 `Bo′Bo′+2′2′+Bo′Bo′+2′2′+2′2′+Bo′Bo′`，**3 动 3 拖**：第 1、3、6 辆为动车（也正是真车装集电靴的三辆），第 2、4、5 辆为拖车。动力集中在三辆动车上：3 × 720 kW = **2160 kW**。

单车重量序列 **33.5 / 26.9 / 32.1 / 24.3 / 26.9 / 33.5**，合计 **177.2 t**（与真车编组总重精确吻合）。

拖车分两个型号（DK30 / DK31），所以模型层用 `trail_a` / `trail_b` 区分；两者重量不同（见 [§7.2](#72-游戏参数映射)），用单一拖车模型会导致编组总重对不上真车的 177.2 t。

> ⚠️ **所有部件的可用年份区间必须有交集**，否则该编组在游戏中完全不可见。

### 6.6 购买菜单分组

`groupFileName` 把同一家族的不同编组折叠成一个菜单条目。**同一 carrier 的电力版与内燃版共用一个分组头**，所以只需要 2 个占位模型：

| 分组占位模型 | `carrier` | 收纳的变体 |
| --- | --- | --- |
| `dkz4_menu_group_rail.mdl` | `"RAIL"` | `rail_electric` + `rail_diesel`，各 6 辆 |
| `dkz4_menu_group_tram.mdl` | `"TRAM"` | `tram_electric` + `tram_diesel`，各 6 辆 |

分组占位模型的关键点：

- `transportVehicle.multipleUnitOnly = true` → 它自己**不出售**，只在有子变体可用时作为组条目出现
- **不设置** `groupFileName`（否则会自我引用）
- 预览图放 `res/textures/ui/models_small/`

```lua
transportVehicle = {
  carrier = "RAIL",
  multipleUnitOnly = true,   -- 不出售自己，只做分组头
  compartmentsList = { { type = "PASSENGERS", capacity = 230 } },
  loadSpeed = 8,
  reversible = true,
  -- groupFileName 故意不写
},
```

> 🔴 **2026-10-03 实机结果：分组开启时游戏崩溃。**
> **载入存档时**即触发 `VehicleStore.cpp:1744 Assertion \`IsValidMultipleUnit(m_modelRep, mu)' failed.`
> （车辆商店的列表在加载收尾的 UI 构建阶段就被校验，不需要玩家打开购买界面）。
> 排查发现：官方 wiki 虽然写了「编组 `.lua` 也可设 `groupFileName`」，但本机 **384 份**已安装内容里
> **带非空 `groupFileName` 的 `.mdl` 有 0 份、`multiple_unit/*.lua` 出现该键的也是 0 份**，
> 反编译 exe 也只找到 `transportVehicle` 上的这一个 `groupFileName` 字段 —— 这条路没有任何先例。
> 因此**分组默认关闭**（`data/dkz4.yaml` 的 `menu_grouping.enabled = false`），
> 4 个变体各自成为独立菜单条目，**不影响"都能买到"**。
> 完整分析见 [docs/03-验证清单.md §6](docs/03-验证清单.md#6-2026-10-03-崩溃分诊未解决) 与
> [ADR-0013](docs/09-决策记录.md#adr-0013)。等其余验收项实机通过后，再单独开实验恢复分组。
>
> ⚠️ 另外仍未验证：铁路与电车分属不同车库，**跨 carrier** 的菜单分组能否合并展示。

---

## 7. 车辆数据基准

以下数据取自[中文维基百科 · 北京地铁DKZ4型电动车组](https://zh.wikipedia.org/wiki/%E5%8C%97%E4%BA%AC%E5%9C%B0%E9%93%81DKZ4%E5%9E%8B%E7%94%B5%E5%8A%A8%E8%BD%A6%E7%BB%84)。
**完整带来源的数据以 `docs/02-数据基准.md` 为准**，本节为摘要。

### 7.1 真实参数

| 项目 | 数值 |
| --- | --- |
| 车型 | 准 B1 型地铁车辆（鼓型车体） |
| 制造 | 长春客车厂（S401–S419，19 列）、北京地铁车辆厂（S420–S431，12 列） |
| 制造年份 | 1998–1999（多数）；2001（01 030、01 031） |
| 投运 / 退役 | 1999-02-08 / 2024 年起 |
| 产量 | 31 组 186 辆 |
| 型号沿革 | B4000 → DKZ4 → DKZ4G → DKZ4AG |
| 编组 | 6 辆，**3M3T** |
| **编成** | **Mc – T – M – T – T – Mc** |
| **车种 / 型号** | Mc = DK28（先头动车）· T = DK30 / DK31（拖车）· M = DK29（中间动车） |
| **集电靴位置** | 第 1、3、6 辆（即三辆动车） |
| 车体材质 | 耐候钢（涂漆） |
| 车长 × 宽 × 高 | 19 000 × 2 800 × 3 510 mm |
| 轨距 | 1 435 mm |
| 转向架 | 无摇枕式空气弹簧转向架（12 台），CM-2 → CM-4 |
| UIC 轴式 | Bo′Bo′+2′2′+Bo′Bo′+2′2′+2′2′+Bo′Bo′ |
| 车门 | 法维莱双扇电控气动内藏门，每节 4 对 |
| 轮径 / 轴距 | 840 mm / 2 200 mm |
| 营运 / 设计最高速度 | 70 / 80 km/h |
| 单车重量 | Mc 33.5 t · M 32.1 t · 拖车 24.3 t 与 26.9 t |
| 编组重量 | 177.2 t |
| 轴重 | 14 t |
| 牵引电机 | 东洋电机 TDK-6175-A 鼠笼式三相异步 × 12 台 |
| 单机功率 | 180 kW |
| **牵引总功率** | **2 160 kW** |
| 传动比 | 100/13（7.69） |
| 起动加速度 | 0.83 m/s² |
| 常用 / 紧急减速度 | 1.0 / 1.19 m/s² |
| **供电制式** | **DC 750 V 第三轨供电**（上接触型集电靴） |
| 制动 | 再生制动（主）+ 闸瓦式电控空气制动（辅） |
| 编组定员 | 1 410 人（座席 256 人） |
| 先头车 / 中间车定员 | 230 人（座席 36）/ 245 人（座席 46） |
| 超员载客量 | ⚠️ **未证实** —— 中/日文维基均只给「定员」，无超员值。**不要编造**，如需请在游戏中按平衡自行设定并标注 |

> 数据来源：[中文维基](https://zh.wikipedia.org/wiki/%E5%8C%97%E4%BA%AC%E5%9C%B0%E9%93%81DKZ4%E5%9E%8B%E7%94%B5%E5%8A%A8%E8%BD%A6%E7%BB%84)（信息框最完整）· [日文维基](https://ja.wikipedia.org/wiki/%E5%8C%97%E4%BA%AC%E5%9C%B0%E4%B8%8B%E9%89%84DKZ4%E5%9E%8B%E9%9B%BB%E8%BB%8A)（含完整编成表：车号 / 形式 / 集电靴 / 单车重量 / 定员）

### 7.2 游戏参数映射

| TF2 字段 | 值 | 推导 |
| --- | --- | --- |
| `railVehicle.topSpeed`（`carrier = "RAIL"`） | `22.22` m/s | 80 km/h ÷ 3.6 |
| `railVehicle.topSpeed`（`carrier = "TRAM"`） | `19.44` m/s | 70 km/h ÷ 3.6，且受街道限速约束 |
| `railVehicle.weight`（Mc 先头动车 DK28 ×2） | `33.5` t | 真车值 |
| `railVehicle.weight`（M 中间动车 DK29 ×1） | `32.1` t | 真车值 |
| `railVehicle.weight`（`trail_a` 拖车 ×2） | `26.9` t | 真车第 2、5 辆车 |
| `railVehicle.weight`（`trail_b` 拖车 ×1） | `24.3` t | 真车第 4 辆车。⚠️ DK30/DK31 与这两个重量的字母对应关系未核实，故内部一律用 `trail_a` / `trail_b` 指代 |
| **编组总重校验** | **177.2** t | 2×33.5 + 32.1 + 2×26.9 + 24.3 = **177.2** ✓ 精确吻合 |
| `engines.power`（动车） | `720` kW | 1 台逆变器驱动 4 台 × 180 kW |
| `engines.power`（拖车） | **无 `engines` 字段（空表）** | 与原版无动力车辆一致（`compartment_car_v2` / `tgv_middle2_v2` 都是 `engines = { }`），见 [ADR-0008](docs/09-决策记录.md#adr-0008) |
| **编组总功率** | **2 160 kW** | 3 动车 × 720 kW |
| `engines.tractiveEffort`（每动车） | ≈ `49` kN | F = m·a = 177 200 kg × 0.83 m/s² ≈ 147 kN，÷ 3 动车。社区亦有[牵引力计算表](https://www.transportfever.net/filebase/index.php?entry/3711-tabelle-zum-errechnen-der-max-anfahrzugkraft/)可交叉校验 |
| `transportVehicle.loadSpeed` | `4` | 原版带门车辆的取值分布是 1–5（众数 1、常见 2–4），DKZ4 每侧 4 对门属门密度最高的一类，先取 4。⚠️ **仍待实机校准**，见 [docs/02-数据基准.md §5](docs/02-数据基准.md#5-loadspeed-的取值依据) |
| `compartmentsList` 定员（先头车） | `230` | 直接取真车定员 |
| `compartmentsList` 定员（中间车） | `245` | 直接取真车定员 |
| **编组总定员** | **1 440** | 2×230 + 4×245 = 1 440（逐车口径）。⚠️ 公布的编组定员 **1 410** 与逐车相加差 30 人，原因未证实；逐车座席 2×36+4×46 = 256 与公布的总座席精确吻合，故取逐车口径。见 [docs/02-数据基准.md §4](docs/02-数据基准.md#4-已知差异编组定员-1410-vs-1440) 与 [ADR-0003](docs/09-决策记录.md#adr-0003) |
| `maintenance.lifespan` | `30 * 730` | 1999–2024 ≈ 25 年，取 30 年留余量 |
| `availability` | `yearFrom = 1999` | 投运年份 |

### 7.3 供电与动力类型

真车是 **DC 750 V 第三轨供电**（上接触型集电靴），**没有受电弓**，不走接触网。而 TF2 的电力载具**只认接触网**——官方文档明确写 *"Electric do only run on tracks with catenary."*，且 **TF2 不模拟第三轨**作为供电方式。

本模组的处理方式是**分层解耦**：

| 层 | 做法 |
| --- | --- |
| **模型层** | **只做集电靴**（车下，上接触型），**不做受电弓**。所有车都带，见 [MODEL.md](MODEL.md) |
| **配置层** | 提供**电力**与**内燃**两种 `engines.type`，玩家按需选择 |
| **基础设施层** | 轨道照常设为"带接触网"，但**接触网在地图上不可见**，玩家看到的只有第三轨 |

四个变体与接触网需求的关系：

| 变体 | `engines.type` | 是否需要接触网 |
| --- | --- | --- |
| `rail_electric` / `tram_electric` | `"ELECTRIC"` | ✅ 需要 |
| `rail_diesel` / `tram_diesel` | `"DIESEL"` | ❌ 不需要 |

> 🏗️ **让接触网隐形的第三轨轨道不属于本模组**，它是配套基础设施模组的内容，完整方案见 [FUTUREPLAN.md §3](FUTUREPLAN.md)。
> 在它做好之前，电力变体会显示原版接触网——**功能完全正常，只是观感不对**。想立刻得到正确观感就直接用内燃变体。

> ⚠️ 给未来实现者的提醒：TF2 的电气化判定**仍然走接触网逻辑**。只做第三轨的*外观*、不定义 `catenary` 块，会导致轨道被判定为未电气化（电力车跑不动）或游戏直接崩溃。正确做法是**保留完整合法的 `catenary` 块**，再把接触网模型隐藏。

---

## 8. 可选依赖模组

本模组**不强制依赖**任何第三方模组即可运行。以下为可选增强：

| 模组 | 用途 | 链接 |
| --- | --- | --- |
| **Advanced Tram System (ATS)** | 自成路权的电车轨道、隧道口、兼容车库；让电车线路更像真实城市轨道 | [transportfever.net](https://www.transportfever.net/filebase/entry/7385-advanced-tram-system) |
| **Parallel-Tool** | 把铁轨精确叠在隐形电车轨上方，实现"视觉共线"（T1 方案） | [transportfever.net](https://www.transportfever.net/filebase/entry/6753-parallel-tool) |

> 依赖版本兼容性由玩家自行确认。若本模组使用了 ATS 的轨道类型，请一并订阅，否则相关轨道会显示为占位物。

#### 关于 CommonAPI2：本模组**不依赖**它

[CommonAPI2](https://commonapi2.bytetransfer.de/modding/TramTracks.md) 是唯一能真正把电车轨从街道里独立出来的脚本框架（`res/capi_config/tramtrack/*.lua`），看起来很有吸引力。但**它不打通 tram↔rail**——分离的是 **tram↔street**，对本项目的核心需求没有帮助。而且它文档明确警告：存档离开 CommonAPI2 后，新增的 `tramTrackTypes` **不再被识别为电气化**，且 id↔文件名映射不保留。

DKZ4 只需要"两架车、两个车库"，不碰基础设施，**引入这个前置框架得不偿失**。

#### 关于术语"NRT"

搜索引擎会把你引向 **NRT / New Rail Types**——那是 **OpenTTD / Transport Tycoon Deluxe** 的机制（[tt-forums.net](https://www.tt-forums.net/)），**与 Transport Fever 2 毫无关系**，不要混用。

---

## 9. 开发者：构建与验证

### 环境
- Python 3.10+
- **Modo 或 Blender**（用于建模，导出 **FBX**）+ 游戏安装目录下的 **Model Editor**（`ModelEditor.bat`）
  - 首次使用需在用户数据目录创建 `model_editor_settings.lua`（`importFbxPath` / `installPath` / `userDataPath`，路径**只能用正斜杠**）
  - Model Editor 的 **VALIDATE** 会检查 `configs` 数量与 LOD 是否匹配、`axles` 引用的 mesh 是否存在、fakeBogie 的 group 是否越界等——**提交前必跑**
- Lua 5.1（用于静态语法校验）

### 构建

```bash
python tools/gen_mdl.py     # data/dkz4.yaml → 16 份 .mdl
python tools/gen_mu.py      # data/dkz4.yaml → 4 份编组 .lua
python tools/gen_art.py     # 占位 image_00.tga + 预览 PNG
python tools/validate.py    # 静态校验（PR 门禁，全绿才能提交）
python tools/build.py       # 生成 + 校验 + 组装 + 投放（一条命令串起来）
python tools/check_fbx.py   # 按 MODEL.md 核对建模交付的 FBX（M2 起常用）
python tools/triage_log.py  # 分诊 stdout.txt（排查崩溃用）

# ---- 三维资产（Blender 5.x 无界面，ADR-0018）----
F:\Blender\blender.exe --background --factory-startup --python tools\blender_gen_car.py
F:\Blender\blender.exe --background --factory-startup --python tools\blender_gen_head.py
python tools/gen_textures.py      # 18 张 DDS + 10 个 .mtl
python tools/verify_delivery.py   # 6 份 FBX 的动画/结构静态验收
python tools/make_delivery.py     # 组装网盘式交付包 build/delivery/
```

**投放位置**：

| 命令 | 投到哪 | 用途 |
| --- | --- | --- |
| `python tools/build.py` | `<Steam>\userdata\<SteamID>\1066780\local\mods\` | **默认**，开图测试直接读这一份 |
| `python tools/build.py --deploy staging` | `…\local\staging_area\` | 仅发布/上传创意工坊前用 |

> 🔴 **两处互斥**：投一处会自动删掉另一处的副本。
> 同一个模组 id 被挂载两遍会出问题（2026-10-03 崩溃排查中实测到过），见 [ADR-0013](docs/09-决策记录.md#adr-0013)。

### 发布
1. `tools/build.py --deploy staging` 产出模组到 `staging_area`
2. 游戏 → **模组浏览器** → **PUBLISH** 标签
3. 上传到 Steam 创意工坊或 mod.io
4. 首次上传后会生成 `workshop_fileid.txt`，**不要删**，否则无法更新

> 预览图要求：Steam 方形、< 1 MB；mod.io 16:9、512×288、< 8 MB。
> ⚠️ 官方两处文档对预览图**文件名不一致**（`workshop_preview.jpg` vs `<modname>_preview.jpg`）——**两个名字各放一份**以规避风险。

### `mod.lua` 的存档警告等级

```lua
info = {
  severityAdd    = "WARNING",   -- 加进已有存档时的警告
  severityRemove = "CRITICAL",  -- 从已有存档移除时的警告
}
```

`severityRemove` 建议保持 `"CRITICAL"`：移除后缺失模型会被 **dummy cube 永久替换**，且**无法自动还原**。因此本项目应尽量保持**纯资源型**（少用 `runFn` / `postRunFn`）——含脚本的 mod 移除时可能崩溃或损坏存档。

### 验证

静态校验项与游戏内验证清单见 [AGENTS.md §6](AGENTS.md)。

**⚠️ 重要：凡是无法在真实游戏中运行验证的功能，`docs/03-验证清单.md` 必须标注"未验证"，不得凭代码推断声称已通过。**

---

## 10. 路线图

### M0 · 架构设计 ✅
- [x] 调研 TF2 官方模组规范（目录结构、`.mdl`、编组、发布）
- [x] 定案 **4 变体架构**（2 承运 × 2 动力），共享 2 个网格
- [x] 定案模型范围：**只做车头 + 车厢**，都带**集电靴**，不做受电弓
- [x] 收集 DKZ4 真实参数
- [x] 编写 [AGENTS.md](AGENTS.md) / [README.md](README.md) / [MODEL.md](MODEL.md) / [FUTUREPLAN.md](FUTUREPLAN.md)

### M1 · 最小可玩原型（Vertical Slice）
- [x] 用原版车厢网格占位（`m_300_v2` / `tgv_middle2_v2`，见 [ADR-0002](docs/09-决策记录.md#adr-0002)）
- [x] `data/dkz4.yaml`（唯一真源）+ `gen_mdl.py`（18 份 `.mdl`）+ `gen_mu.py`（4 份编组）+ `validate.py`（18 条门禁 + E1–E9）+ `build.py`
- [x] 模组骨架：`mod.lua` / `strings.lua`（中英德）/ `image_00.tga` / 预览图
- [x] 静态校验全绿：`build/validate.log` → **ok=24 fail=0**
- [x] 组装并投放到用户 mod 目录 `local/mods/`（可直接开图测试；staging_area 只在发布时用）
- [ ] **游戏内验证（全部未验证）**：4 个变体都能各自买到并跑起来；内燃变体在未电气化线路上能跑；同 carrier 菜单分组合并；开图存档不报错
  - 👉 逐项清单与操作方法见 [docs/03-验证清单.md §2](docs/03-验证清单.md#2-游戏内验证全部未验证)，**跑完请把结果填回该文件**

> ⚠️ **状态诚实说明**：M1 的代码与静态校验已完成，**但一行都还没在真实游戏里跑过**。
> AGENTS.md §7 明确禁止"声称已验证却未真正运行游戏"，所以上面最后一项保持未勾选。

### M2 · 三维资产（依赖 [MODEL.md](MODEL.md) 交付）
- [ ] **阶段 1**：车厢白模验证坐标/尺寸/命名
- [ ] **阶段 2**：车头 + 完整 LOD0/1/2
- [ ] 鼓型车体、每侧 4 对双扇内藏门、转向架、车顶 4 台空调、**车下 4 个集电靴**
- [ ] 门动画、车轮动画、两端独立的前照灯/尾灯网格
- [ ] 替换 M1 的占位网格

### M3 · 音效与观感
- [ ] GTO-VVVF 音效集（启动、加速、惰行、电制动）—— 电力变体
- [ ] 内燃变体的引擎音效
- [ ] 关门提示音、气动门声
- [ ] LCD 动态电子地图与方向幕（`labelList` + `LINE_NAME` / `NEXT_STOP`）
- [ ] 内饰与司机台

### M4 · 打磨与发布
- [ ] 数据归一化（编组总重 177.2 t / 总定员 1410 / 总功率 2160 kW，±2%）
- [ ] 三语本地化
- [ ] 菜单分组图、`image_00.tga`、`preview.jpg`
- [ ] 创意工坊发布

### M5 · 配套基础设施（独立模组，见 [FUTUREPLAN.md](FUTUREPLAN.md)）
- [ ] **P0** 第三轨铁路（接触网隐形）—— 电力变体的完整体验前置
- [ ] **P1** 第三轨电车道路（无标线混凝土路 + 电车轨 + 第三轨）
- [ ] **P2/P3** 地铁车站 ×4（火车/电车 × 侧式/岛式）

### 待定
- [ ] 是否提供"改造前 / 改造后"两套外观变体（注意编组年份区间必须有交集）
- [ ] 同系车扩展（DKZ4G / DKZ4AG 变体作为菜单分组子项）
- [ ] 内燃变体的音效方案（真车无内燃版本，需虚构）

---

## 11. 许可、致谢与参考

### 许可
- 本模组的**代码与配置**：见仓库 `LICENSE`
- **三维模型 / 贴图 / 音效**：由本项目原创。**禁止在未获授权的情况下转载、二次分发或用于商业用途。**
- 使用 TF2 游戏文件（若有）仅限用于 TF2 模组，**不得**用于其他游戏或项目。依据 [Urban Games 模组发布政策](https://wiki.transportfever2.com/doku.php?id=modding:publishing)。

> ⚠️ **本项目坚持 100% 自制资产，这不是洁癖，是风险控制。**
> [Tram-train Cargotrams](https://steamcommunity.com/sharedfiles/filedetails/?id=2030639567)（5,506 订阅）本身是"基于他人 mod 做衍生"的项目，其页面在**部分 Steam 语言区域显示已被移除**（理由是违反 Steam 内容规则）。
> 另一位作者 Mad Hatter 也明确拒绝把别人的文件纳入自己的 mod："to add other modders files to my mod tends to upset them a bit."
> 结论：**不要向本模组引入任何第三方模型/贴图/音效。** `reference/` 目录下的原版参考文件只读、且**不入发布包**。

### 致谢
- **Urban Games** — Transport Fever 2
- **中车长春轨道客车 / 北京地铁车辆厂** — 原型车辆
- **transportfever.net 社区**（WernerK、Pantograf、eis_os、Mikal 15 等）— 双网络与双登记方案的权威技术确认
- **ClaudeJ / Mad Hatter** — Tram-train Cargotrams 与 Trams As Trains，双登记架构的社区先例
- 所有提供 DKZ4 参数与影像资料的铁路爱好者

### 参考
- [Mod Components](https://wiki.transportfever2.com/doku.php?id=modding:modcomponents) — 模组目录结构与 `mod.lua` / `strings.lua`
- [Vehicle Basics](https://wiki.transportfever2.com/doku.php?id=modding:vehiclebasics) — `transportVehicle` / `carrier`
- [Vehicle Types](https://wiki.transportfever2.com/doku.php?id=modding:vehicletypes) — `railVehicle` / 多媒体编组 / 动画事件
- [Vehicle Advanced Topics](https://wiki.transportfever2.com/doku.php?id=modding:vehicleadvancedtopics) — 可换向 / 菜单分组 / fake bogies
- [Model Definition (.mdl)](https://wiki.transportfever2.com/doku.php?id=modding:resourcetypes:mdl) — `.mdl` 完整字段
- [Tracks and Streets](https://wiki.transportfever2.com/doku.php?id=modding:tracksstreets) — `res/config/track` / `street`，`transportModes`
- [Publish a Mod](https://wiki.transportfever2.com/doku.php?id=modding:publishing) — 创意工坊发布与版权
- [双网络不可行的社区确认](https://www.transportfever.net/thread/22158-vielleicht-ein-alte-frage-aber/?postID=435936#post435936)
- [同线混编不可行的社区确认](https://www.transportfever.net/thread/22620-gibt-es-ein-mod-f%C3%BCr-zwei-fahrzeugarten-auf-einer-linie/?postID=442740#post442740)
- [中文维基百科 · 北京地铁DKZ4型电动车组](https://zh.wikipedia.org/wiki/%E5%8C%97%E4%BA%AC%E5%9C%B0%E9%93%81DKZ4%E5%9E%8B%E7%94%B5%E5%8A%A8%E8%BD%A6%E7%BB%84)

---

<div align="center">

**DKZ4 01 001 — 1999 → 2024，谢谢你这 25 年。**

</div>
