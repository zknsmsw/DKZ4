# FUTUREPLAN.md — 北京地铁基础设施模组规划

> **进度更新**　第三轨铁路已随 S410 实现，配置见 [bj_dkz4_third_rail.lua](res/config/track/bj_dkz4_third_rail.lua)。第 3 节保留早期方案。实际版本复用原版混凝土轨枕和走行轨，在短段和急弯用单枕模型承载第三轨，车站保留电气化模块。独立地铁车站和电车道路仍在规划中。
> 本文档是 [DKZ4 车辆模组](README.md) 的姊妹项目：DKZ4 提供"车"，本模组提供"路和站"。

---

## 1. 为什么需要这个模组

[DKZ4 模组](README.md) 只解决"车"的问题。但 DKZ4 是**第三轨供电的地铁车辆**，直接放进原版 TF2 会有三个观感落差：

| 问题 | 原版 TF2 的现状 |
| --- | --- |
| **供电方式看不见** | TF2 的电气化 = **架空接触网**。第三轨完全不模拟。玩家铺了电气化铁轨，看到的是电线杆和接触网，不是第三轨 |
| **没有地铁车站** | 原版只有铁路车站和有轨电车站，没有"地铁"这种带封闭站台、屏蔽门风格的车站 |
| **有轨电车轨道是"画在马路上的"** | TF2 的 tram 轨道是**道路的叠加材质**——必须依附在一条马路上，会带车道标线、人行道。做不出"专用混凝土路基 + 嵌入式轨道"的地铁地面线 |

**本模组就是补齐这三块。**

---

## 2. 交付项总览

| # | 交付项 | 类型 | 资源位置 | 优先级 |
| --- | --- | --- | --- | --- |
| 1 | **第三轨铁路轨道** | 轨道类型 | `res/config/track/` | 高 |
| 2 | **地铁车站 ×4 款式** | 建造物 | `res/construction/station/` | 中 |
| 3 | **第三轨电车道路** | 街道类型 | `res/config/street/` | 中 |

依赖关系：**1 和 3 互相独立**，都优先于 2（车站要放在轨道/道路上）。建议顺序 **1 → 3 → 2**。

---

## 3. 交付项 1：第三轨铁路轨道

### 3.1 目标

一条**外观是第三轨、没有接触网**的铁路轨道。玩家铺上去看到的是钢轨 + 旁边一条第三轨，看不到电线杆和架空线。

### 3.2 实现思路（关键）

TF2 的**电气化判定唯一依赖接触网**——没有合法的接触网定义，电力车就跑不动。

所以做法是**把接触网做成视觉上不可见，但数据结构上完全合法**：

| 部分 | 做法 |
| --- | --- |
| `catenaryBase` / `catenaryHeight` / `catenaryPoleDistance` 等参数 | **必须完整定义且数值合理**（否则判定未电气化或崩溃） |
| `catenaryPoleModel` / `catenaryMultiPoleModel` / `catenaryMultiGirderModel` / `catenaryMultiInnerPoleModel` | 指向**隐形模型**（极小或透明的 `.mdl`） |
| `catenaryMaterial` | 指向不可见材质 |
| **第三轨外观** | 烘焙进 `trackStraightModel`（2m/4m/8m/16m 四种轨道段模型），在旁边加一条第三轨 |

> 🔴 **绝对不能省略 `catenary` 块。**
> 社区模组的原话：*"Even if you disable poles you have to define a proper catenary block … otherwise the game may crash."*
> 正确顺序是：**先让接触网合法可用，再把它藏起来。**

### 3.3 需要产出的资源

```
res/
├── config/track/
│   └── third_rail_1435.lua           # 轨道类型定义
├── models/
│   ├── model/railroad/
│   │   ├── tracks/                   # 带第三轨的轨道段模型
│   │   │   ├── third_2m.mdl
│   │   │   ├── third_4m.mdl
│   │   │   ├── third_8m.mdl
│   │   │   └── third_16m.mdl
│   │   ├── third_rail_single.mdl     # 道岔/交叉用的单段第三轨
│   │   ├── catenary_pole_invisible.mdl   # 隐形电线杆
│   │   └── bumper.mdl
│   ├── mesh/…
│   └── material/track/
│       ├── third_rail.mtl            # 第三轨金属材质
│       └── catenary_invisible.mtl    # 全透明材质
└── textures/tracks/                  # 钢轨/轨枕/第三轨贴图
```

### 3.4 轨道类型定义要点

```lua
function data()
  local t = { }
  t.name = _("第三轨铁路")
  t.desc = _("DC 750V 第三轨供电，无架空接触网")
  t.categories = { "1435mm" }
  t.yearFrom = 1969          -- 北京地铁一期工程通车年
  t.yearTo = 0

  -- 几何
  t.shapeWidth = 4.0
  t.shapeStep = 4.0
  t.shapeSleeperStep = 8.0 / 13.0
  t.railTrackWidth = 1.435
  t.railBase = ...
  t.railHeight = 0.15
  t.railWidth = 0.07

  -- 接触网：参数合法 + 模型隐形
  t.catenaryBase = 5.917 + t.railBase + t.railHeight
  t.catenaryHeight = 1.35
  t.catenaryPoleDistance = 25.0
  t.catenaryPoleModel = "railroad/catenary_pole_invisible.mdl"
  t.catenaryMaterial = "track/catenary_invisible.mtl"

  -- 第三轨外观：烘焙在轨道段模型里
  t.railModel = "railroad/tracks/third_rail_single.mdl"
  t.trackStraightModel = {
    "railroad/tracks/third_2m.mdl",
    "railroad/tracks/third_4m.mdl",
    "railroad/tracks/third_8m.mdl",
    "railroad/tracks/third_16m.mdl",
  }

  t.speedLimit = 80.0 / 3.6     -- ⚠️ m/s，不是 km/h
  t.cost = 80.0
  t.maintenanceCost = 25.0
  return t
end
```

> ⚠️ **单位陷阱**：轨道 `speedLimit` 是 **m/s**，而街道 `speed` 是 **km/h**。

### 3.5 必须处理的坑

| 坑 | 处理 |
| --- | --- |
| **游戏会为非原版轨道类型自动生成车站模块** | 在 `mod.lua` 的 `postRunFn` 里遍历 `api.res.moduleRep.getAll()`，把自动生成的 `trainstation_<轨道名>.lua` 等模块 `setVisible(index-1, false)` |
| **改 `railWidth` 会破坏存档兼容** | 该字段一旦发布不要改 |
| **`trackDistance` 非 5 m 会导致道床与电线杆门架生成问题** | 保持 5.0 |
| **隐形模型仍要合法** | 电线杆模型不能为空引用；用极小的实心网格或全透明材质 |

---

## 4. 交付项 2：地铁车站（4 款式）

### 4.1 款式矩阵

| # | 轨道类型 | 站台形式 | 说明 |
| --- | --- | --- | --- |
| 1 | **Train 轨道** | **侧式站台** | 两条轨道分居两侧，中间是站台？不——侧式是**站台在轨道外侧**，两线之间无站台 |
| 2 | **Train 轨道** | **岛式站台** | 一个站台夹在两条轨道之间 |
| 3 | **Tram 轨道** | **侧式站台** | 同上，但车道类型是 tram |
| 4 | **Tram 轨道** | **岛式站台** | 同上 |

> ⚠️ 上表第 1 行的描述需要确认：侧式站台的标准定义是**每条轨道各自有一个外侧站台**（乘客不能在两线之间横穿）。请在实现前与用户确认具体布局意图。

### 4.2 关键技术点：车道要声明交通方式

车站模型里，车辆行驶的车道定义在 `transportNetworkProvider.laneLists`，其中 `transportModes` 决定**哪种车能停**：

```lua
transportNetworkProvider = {
  laneLists = {
    {
      linkable = false,
      nodes = {
        { { 0, -60, -1.1 }, { 0, 120, 0 }, 120 },   -- 起点
        { { 0,  60, -1.1 }, { 0, 120, 0 }, 120 },   -- 终点
      },
      speedLimit = 20,
      transportModes = { "TRAIN", "ELECTRIC_TRAIN" },   -- ← 火车版
      -- transportModes = { "TRAM", "ELECTRIC_TRAM" },  -- ← 电车版
    },
  },
  terminals = {
    { order = 0, personEdges = { … }, personNodes = { … }, vehicleNode = 0 },
  },
}
```

**可用值**：`PERSON` / `CARGO` / `CAR` / `BUS` / `TRUCK` / `TRAM` / `ELECTRIC_TRAM` / `TRAIN` / `ELECTRIC_TRAIN` / `AIRCRAFT` / `SHIP` / `SMALL_AIRCRAFT` / `SMALL_SHIP`

> 🔴 **这是 tram 版与 train 版车站唯一的本质区别**，其余造型可以完全共用。
> 因为我们的车有内燃版和电力版两种，**两种模式都要写进去**（`"TRAIN"` + `"ELECTRIC_TRAIN"`），否则内燃版停不进去。

### 4.3 `laneLists` 的两个致命细节

> 🔴 **节点切向量长度必须等于边长。**
> 官方原文：*"the length of the vector must be equal to the length of the edge. Otherwise negative side effects like compression and stretching of vehicles may occur."*
> （向量长度 ≠ 边长 → 车辆会被压缩或拉伸变形）

> 🔴 **每两个节点构成一条边。** 节点 0+1 = 边 0，节点 2+3 = 边 1，依此类推。

**其他校验项**（游戏模型编辑器的 VALIDATE 会报）：
- `laneLists: node N ends at its start position` → 车道长度为 0
- `laneLists: ... connects the same nodes as ...` → 重复车道

### 4.4 `terminals` 参数

| 参数 | 含义 |
| --- | --- |
| `order` | 站台编号（0 起），决定 UI 里的站台序号 |
| `personEdges` | 乘客/货物的**等待区**边（长度与宽度参与容量计算） |
| `personNodes` | 乘客**下车后的出生点**（必须在 `PERSON` 边上） |
| `vehicleNode` | **车辆停车点**（必须在支持车辆模式的边上）。车头还是车中停在此点取决于车型 |

### 4.5 需要产出的资源

```
res/
├── construction/station/
│   ├── metro_train_side.con        # 火车 · 侧式
│   ├── metro_train_island.con      # 火车 · 岛式
│   ├── metro_tram_side.con         # 电车 · 侧式
│   └── metro_tram_island.con       # 电车 · 岛式
├── models/model/station/metro/     # 站台、雨棚、出入口、屏蔽门
└── textures/models/station/metro/
```

### 4.6 可选增强

- **模块化建造（modular constructions）**：用 `res/scripts/modules/` 让站台长度可调，像原版车站那样拉伸。复杂度高，建议二期再做。
- **屏蔽门**：北京地铁多数车站有屏蔽门，可作为站台模型的一部分（不必做可动）。
- **站名显示**：用 `labelList` + `type = "STATION_NAME"`。

---

## 5. 交付项 3：第三轨电车道路（tram 轨道）

### 5.1 背景：为什么必须做成"道路"

> 🔴 **TF2 里"电车轨道"不是一个轨道类型，而是街道的一种叠加材质。**
> 官方原文：*"Although trams are defined with a `railVehicle` metadata block, they run on **streets (with tram tracks)** instead of train tracks."*

这带来两个后果：

1. **电车轨必须依附在一条街道类型上**——所以要做"专用路基"，实际是做一个**特殊的街道类型**。
2. **铁路轨道配置（`res/config/track/*.lua`）根本没有 `transportModes` 字段**，所以**无法**通过自定义轨道类型让电车跑上铁轨。这条路彻底堵死。

### 5.2 目标

一条**没有地面标线的混凝土道路 + 嵌入式电车轨 + 第三轨**，视觉上像地铁的地面线/车辆段，而不是城市马路。

### 5.3 实现思路

利用官方机制：**街道材质不定义 = 该部分不渲染。**

```lua
materials = {
  -- ✅ 只定义这些
  streetPaving = { name = "street/metro_concrete.mtl", size = { 8.0, 8.0 } },
  streetTram       = { name = "street/metro_tram_base.mtl",  size = { 2.0, 2.0 } },
  streetTramTrack  = { name = "street/metro_tram_track.mtl", size = { 2.0, 2.0 } },
  crossingTram      = { name = "street/metro_crossing_tram.mtl",       size = { 2.0, 2.0 } },
  crossingTramTrack = { name = "street/metro_crossing_tram_track.mtl", size = { 2.0, 2.0 } },

  -- ❌ 故意不定义 → 游戏中不渲染（这正是我们要的）
  -- streetLane / streetStripe / streetStripeMedian / streetArrow / streetBorder
}
```

**第三轨**：烘焙进 `streetTramTrack` / `crossingTramTrack` 的叠加材质里（在轨道旁边画一条第三轨）。

### 5.4 关键参数

```lua
numLanes = 2                    -- 或 laneConfig（至少 3 项！）
streetWidth = 8.0
sidewalkWidth = 1.0             -- 🔴 必须 ≠ 0
transportModesStreet = { "BUS" }  -- 🔴 故意不写 CAR / TRUCK → 禁止汽车上路
busAndTramRight = true          -- 最外侧车道只允许公交与电车
speed = 40.0                    -- ⚠️ km/h（与轨道 speedLimit 的 m/s 不同）
categories = { "tram" }
```

### 5.5 必须处理的坑

| 坑 | 说明 |
| --- | --- |
| 🔴 `sidewalkWidth` 不能为 0 | 官方明确："`sidewalkWidth` … Must not be 0" |
| 🔴 `laneConfig` 至少 3 项 | 官方明确："at least 3 entries are required, less entries lead to a crash"。第 1 项与最后 1 项是人行道 |
| 🔴 电车轨材质要**四个一起定义** | `streetTram` / `streetTramTrack` / `crossingTram` / `crossingTramTrack`，缺一个显示不全 |
| **电车供电仍需接触网** | 电车版车站/道路若要跑**电力**电车，`catenary` 块必须合法。同第三轨铁路，做法是"参数合法 + 模型隐形" |
| **行人会走在电车道上** | 因为人行道强制存在。可用 `transportModesSidewalk` 限制，但无法完全消除 |
| **汽车可能违规进入** | `transportModesStreet` 限制**不是硬墙**，社区反馈"no way to completely restrict other vehicles using the street"。属已知局限 |

### 5.6 与交付项 1 的关系

两者独立，但**第三轨的视觉语言应当统一**（同样的材质、同样的离轨距离），否则铁路线和地面线看起来不像同一个系统。建议**先做交付项 1，把第三轨材质定稿，交付项 3 直接复用**。

---

## 6. 风险与开放问题

| # | 问题 | 影响 | 处理 |
| --- | --- | --- | --- |
| 1 | **隐形接触网是否真的完全不可见** | 若模型极小但仍渲染，会出现闪烁的小点 | 原型阶段优先验证；备选是给接触网材质做全透明 |
| 2 | **侧式站台的具体布局未确认** | 影响车站建模 | 实现前与用户确认 |
| 3 | **汽车能否被完全挡在电车专用道外** | 社区反馈无法完全限制 | 接受为已知局限，或用 `busAndTramRight` 缓解 |
| 4 | **非原版轨道类型的车站模块自动生成** | 会出现重复/多余的车站模块 | `postRunFn` 里 `setVisible(false)` |
| 5 | **第三轨铁路是否兼容其他铁路模组** | 可能与常见的轨道模组冲突 | 不改原版文件；轨道类型独立命名 |
| 6 | **电车轨距** | 北京地铁 1435 mm，与原版电车一致 | 无需特殊处理 |

---

## 7. 建议排期

| 阶段 | 内容 | 产出 |
| --- | --- | --- |
| **P0** | 第三轨铁路轨道 + 隐形接触网 | 能用 DKZ4 电力版在上面跑 |
| **P1** | 第三轨电车道路 | 能用 DKZ4 电车版在上面跑 |
| **P2** | 地铁车站 · Train 版（侧式 + 岛式） | — |
| **P3** | 地铁车站 · Tram 版（侧式 + 岛式） | — |
| **P4** | 模块化站台长度、屏蔽门、站名显示 | 打磨 |

> **P0 实际上是 [DKZ4 模组](README.md) 完整体验的前置条件**——没有它，电力版 DKZ4 只能跑在带接触网的普通铁轨上，看不到第三轨。建议 P0 优先于车站。

---

## 8. 参考来源

- [Tracks and Streets（轨道与街道配置，含 `transportModes` 与材质清单）](https://wiki.transportfever2.com/doku.php?id=modding:tracksstreets)
- [Model Definition (.mdl)（`transportNetworkProvider` / `laneLists` / `terminals`）](https://wiki.transportfever2.com/doku.php?id=modding:resourcetypes:mdl)
- [Vehicle Types（电车为何跑在街道上）](https://wiki.transportfever2.com/doku.php?id=modding:vehicletypes)
- [Construction Types（车站、车库等建造物）](https://wiki.transportfever2.com/doku.php?id=modding:constructiontypes)
- [Modular Constructions（模块化建造）](https://wiki.transportfever2.com/doku.php?id=modding:modularconstructions)
- [Base Config（`trackCatenaryYearFrom` / `tramCatenaryYearFrom` 等基础参数）](https://wiki.transportfever2.com/doku.php?id=modding:baseconfig)
- [CommonAPI2 · TramTracks（把电车轨从街道中独立出来的第三方框架）](https://commonapi2.bytetransfer.de/modding/TramTracks.md)
- [Advanced Tram System（独立路权电车轨道的社区实践）](https://www.transportfever.net/filebase/entry/7385-advanced-tram-system)

### 8.1 关于 CommonAPI2 的取舍

[CommonAPI2](https://commonapi2.bytetransfer.de/modding/TramTracks.md) 能通过 FlexStreets 在 `res/capi_config/tramtrack/*.lua` 定义**真正的独立电车轨道类型**（不再依附街道），是交付项 3 的"更彻底"方案。

**但本项目建议不引入**，理由：

1. 它引入一个**外部前置依赖**，玩家必须额外订阅。
2. 它文档明确警告：**存档离开 CommonAPI2 后**，新增的 `tramTrackTypes` 不再被识别为电气化，且 id↔文件名映射不保留。
3. 它只打通 **tram ↔ street**，**不打通 tram ↔ rail**——对本项目的核心问题没有额外帮助。

先用官方机制做（街道叠加材质），若实机效果不满意再评估。

---

## 9. 与其他项目的关系

| 项目 | 关系 |
| --- | --- |
| [DKZ4 车辆模组](README.md) | **姊妹项目**。DKZ4 提供车，本模组提供路与站。共享第三轨材质 |
| [MODEL.md](MODEL.md) | 车辆建模需求。本模组的第三轨/站台建模需求**另立文档**（未来创建 `MODEL-infra.md`） |
| [AGENTS.md](AGENTS.md) | 工程契约。本模组开工时应**另立仓库或明确子目录边界**，避免与 DKZ4 的写入边界冲突 |

> ⚠️ **写入边界提醒**：本模组与 DKZ4 模组若放在同一仓库，`res/config/track/` 与 `res/config/street/` 目录的所有权需要明确划分。建议**拆成独立仓库/独立模组**，通过共享材质包的方式复用第三轨视觉。
