# docs/05-ModelEditor 导入步骤.md — FBX → `.msh` / `.msh.blob`

> 本文是**操作手册**，不是需求书。需求在 [MODEL.md](../MODEL.md)（已冻结），
> 工具链背景在 [docs/01-架构.md](01-架构.md)。
>
> 为什么这一步绕不过去：AGENTS.md §2.2 硬约束 ——
> **禁止手写或以脚本合成 `.msh.blob`，必须经 Model Editor 的 FBX 导入产出。**

---

## 0. 先弄清楚 Model Editor 是什么

它不只是查看器，是**查看器 + FBX 导入器**。证据（都在本机可查）：

| 证据 | 位置 |
| --- | --- |
| 自带 Autodesk FBX SDK + FBX 导入插件 + DDS 压缩库 | `model_editor\libfbxsdk.dll`（8.4 MB）、`FbxImportPlugin.dll`、`nvtt.dll` |
| exe 里有 `selectedExportModId` / `importFbxPath` / `Set current mod:` / `CreateImportPlugin` | `model_editor\ModelEditor.exe` 的字符串表 |
| SAVE 按钮的下拉项含 `MESH`（保存 `.msh` + `.msh.blob`）、`ANIMATION`（保存 `.ani`） | [官方 wiki · Model Editor](https://wiki.transportfever2.com/doku.php?id=modding:modeleditor) |

程序位置：`<游戏安装目录>\ModelEditor.bat` → 启动 `model_editor\ModelEditor.exe`。

---

## 1. 前置条件

### 1.1 配置文件

`model_editor_settings.lua` 必须放在：

```
%APPDATA%\Transport Fever 2\model_editor_settings.lua
```

（Windows 是 `%APPDATA%`，**不是**用户数据目录 `…/1066780/`。官方 wiki 明确写了这一点。）

内容（**路径只能用正斜杠**）：

```lua
function data()
return {
	importFbxPath = "F:/workspace/DKZ4/source/fbx/import/",
	installPath = "",
	userDataPath = "C:/Program Files/Steam/userdata/<SteamID>/1066780/local/",
}
end
```

* `installPath` 留空 —— Model Editor 就在安装目录里，能自己找到 `res/`。
* `userDataPath` 必须是**含有 `staging_area/` 与 `mods/` 的那一层**，
  也就是 `…/1066780/local/`。它靠这个找 staging area。

### 1.2 模组必须在 `staging_area` 里

官方 wiki：模组下拉框「lists all mods that are located in the `staging_area` folder」。
所以导出前先把模组放过去：

```bash
python tools/build.py --deploy staging
```

🔴 **不能同时留在 `local/mods`** —— 游戏两处都会扫，同一个模组 id 被挂载两遍会出问题
（2026-10-03 崩溃日志里 `Found 381 mods` 却 `Loaded 382 descriptions` 就是这个）。
`build.py` 已经做了互斥：投一处自动删另一处。

---

## 2. 操作步骤

1. 双击 `<游戏安装目录>\ModelEditor.bat` → 会开**两个**窗口：
   一个黑底控制台、一个界面窗口。**控制台里的报错不要忽略。**

2. 顶栏最左边（工具栏第 1 组）的**模组下拉框** → 选 `dsh_dkz4_1`。

   * 没选模组、没载入模型之前，大部分按钮是灰的（官方 wiki 原话）。
   * 若下拉是空的，或弹出 `Please set the userdata path…` /
     `Please add a mod in '…/staging_area/'` → 说明 §1 的前置没对，先把提示原文记下来。

3. 点 **IMPORT**，或直接把**文件夹**拖进窗口。推荐拖文件夹，且用这两个：

   ```
   F:\workspace\DKZ4\source\fbx\import\vehicle-dkz4-dkz4_head\
   F:\workspace\DKZ4\source\fbx\import\vehicle-dkz4-dkz4_car\
   ```

   🔴 **文件夹名决定资源路径**：Model Editor 用**连字符表示目录层级**。
   `vehicle-dkz4-dkz4_head` → `vehicle/dkz4/dkz4_head`，
   正好对上 `data/dkz4.yaml` 里 `mesh_source.logical` 的声明。
   如果用 MODEL.md §11.1 里建模师那套原始文件夹名（`dkz4-vehicle-dkz4_head`），
   会得到 `dkz4/vehicle/dkz4_head` —— 能用，但多一层无意义的 `dkz4/` 前缀。
   （`source/fbx/import/` 下这两份就是为此准备的副本，原始交付件没动。）

4. **先看视口，再决定要不要 SAVE。** 用鼠标：左键拖动旋转、滚轮缩放、右键平移；
   按住 Ctrl + 左键可以转太阳方向。

   要确认三件事：

   | 看什么 | 正常 | 异常说明 |
   | --- | --- | --- |
   | 模型有没有出来 | 有车体 + 门叶 | ⚠️ 出不来优先怀疑**缺 `bbox\|bounding_box` 定位器** —— 官方 wiki 明说"Models without bounding box may not load in the Model Editor" |
   | 是否站直（Z 轴朝上） | 车顶朝上 | 躺着 → 导出轴/单位问题，别急着存 |
   | 长度量级 | 约 19 m | 差 100 倍 → 单位问题 |

   模型树窗口（工具栏第 4 组的 **MODEL** 按钮）能看到节点层级与 **mesh id 编号**，
   这个编号就是 `.mdl` 里 `configs`/`seatProvider` 引用的序号。

5. 点 **SAVE**。旁边下拉里：

   | 勾选 | 说明 |
   | --- | --- |
   | ✅ **MESH** | **必需** —— 产出 `.msh` + `.msh.blob` |
   | ✅ **MODEL** | 建议勾上 —— 产出 `.mdl`，我们拿它当**节点树骨架**（ADR-0001），不会直接进模组 |
   | ⬜ MATERIAL | 这次不需要（FBX 里只有一个占位纯色材质） |
   | ⬜ ANIMATION | 这次没有（FBX 里没有 AnimationStack） |

   ⚠️ SAVE 是**直接覆盖、没有二次确认**的（官方 wiki 原话）。

6. 对第二份 FBX（车厢）重复第 3–5 步。

7. 关掉 Model Editor。

---

## 3. 导完之后：**先把产物捞回仓库**

```bash
python tools/adopt_meshes.py            # 预演，只报告发现了什么
python tools/adopt_meshes.py --apply    # 真正拷回仓库
```

它做两件事：

| 来源（staging_area 里） | 去向 |
| --- | --- |
| `res/models/{mesh,material,animation}/**` | `mod/dsh_dkz4_1/res/models/…`（进模组包） |
| `res/models/model/**/*.mdl` | `reference/modeleditor/**`（**只当模板，不进模组**） |

🔴 **捞回之前不要跑 `tools/build.py`** —— 它每次投放都会**先清空** `staging_area/<mod_id>/`，
Model Editor 刚导出的东西会被整份覆盖掉。这就是 `adopt_meshes.py` 存在的唯一理由。

---

## 4. 捞回之后（由 AI 执行，你只需要知道会发生什么）

1. `data/dkz4.yaml`：`mesh_source.mode: own`，`templates` 指向 `reference/modeleditor/` 下的 `.mdl`。
2. `python tools/build.py`：重新生成 16 份 `.mdl` → 校验 → 组装 → 投放。
3. 重新跑 `docs/03-验证清单.md` §6 的 A/B/C 隔离测试。

⚠️ **已知后果**：目前这份 FBX **没有车轴/车轮对象**，所以 Model Editor 导出的 `.mdl`
里不会有 `configs.axles`，`tools/gen_mdl.py` 会补一个**空骨架**并给出 WARN。
后果是**车辆在弯道上不会随曲线转折**（像一根直棍）。这不是 bug，是缺件，
等建模师补车轴对象后才能填 `configs[*].axles`。

---

## 5. 预期会遇到的已知缺陷

来源：`python tools/check_fbx.py`（报告在 `build/check_fbx.log`）。

| 缺陷 | 会在 Model Editor 里怎么表现 |
| --- | --- |
| **缺 `bbox\|bounding_box` 定位器** | 🔴 模型可能**根本加载不出来**（wiki 明确警告） |
| **车体对象名含中文**（`车头_outside` / `车厢_outside`） | 会生成中文文件名的 `.msh` → 违反 AGENTS §5，**Linux 玩家崩溃**。需要建模师改成 `head_outside` / `car_outside` |
| **8 个门对象里 4 个（`*_in_*`）没有面** | 对应 4 个 `.msh` 会是空的、进游戏不可见 |
| **没有任何 AnimationStack** | `ANIMATION` 那项无可保存；开门动画缺失 |
| **缺车轴/转向架/集电靴/空调/灯光对象** | 无法配 `configs.axles`；头尾灯无法自动切换 |

这些是**建模交付的问题**，不是 Model Editor 的问题。报告请转交建模师。

### 5.1 已作废的绕法：用 `#` 前缀改名（**别再试**）

2026-10-03 试过一条"不改几何、不改偏移"的旁路：把 4 个坏门对象的**名字**等长改写成
`#left_door_head_in_lef`（`#` 开头按 MODEL.md §5.1 应当表示"忽略该元素及其子级"）。
等长改写本身是可靠的（176 字节改动、文件长度不变），但**导入器不认这套**：

```
Mesh: _lod0.msh:                              ← 名字被清空，而不是被忽略
Converting mesh: _lod0.msh
 - Mesh has control point normals  uv0...
model_util.cpp:211 CalcBoundingBox: Assertion `found' failed.
```

导入器把 `#` 之后的全部内容当注释剥掉，对象本身照旧参与导入，
于是崩溃点一模一样。**结论：坏对象只能真正删掉，那必须回 Blender 改后重新导出。**
工具 `tools/patch_fbx_names.py` 里的 `--ignore` 因此标注为"实测无效"。

### 5.2 导入前先跑这个，别再白跑一次

```bash
python tools/check_fbx.py     # 报告在 build/check_fbx.log
```

它会在"导入可行性判定"里直接列出**会让 Model Editor 崩溃的阻塞项**
（有顶点没面的对象、缺 `bbox|bounding_box`），拿到 FBX 先跑这个，
比导一次崩一次省时间。

---

## 6. 一句话流程

```
build.py --deploy staging → 启动 ModelEditor.bat → 选模组 → 拖文件夹 IMPORT
  → 看视口确认朝向/尺寸 → SAVE（勾 MESH + MODEL）
  → adopt_meshes.py --apply → 改 yaml 为 own → build.py → 实机验证
```
