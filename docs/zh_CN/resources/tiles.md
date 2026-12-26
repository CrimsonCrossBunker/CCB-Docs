---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.tiles
title: Tileset
language: zh_CN
status: active
doc_type: reference
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- doc/TILESET.md
- gfx/tile_config_template.json
- src/sdltiles.h
- .github/workflows/compose-tilesets.yml
source_symbols:
- void load_tileset()
source_queries:
- TILESETS
source_fingerprint: adba921f888965b61f7bca7ba55c952001bc463bf0d695c2acb80c6f9630b049
authority: source-and-tests
verified_commit: d32b9cc880a85480840d82cfa05d256c78a16615
verified_at: '2026-08-02'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: cba8c0001c36e3ccf40f5dfd1552a1cd1b63161337d33826010ccc7f04434311
prerequisites:
- platforms.ui
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: resources-tiles
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/resources/tiles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/tiles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/tiles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/tiles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/d32b9cc880a85480840d82cfa05d256c78a16615
source_urls:
- path: doc/TILESET.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/doc/TILESET.md
- path: gfx/tile_config_template.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/gfx/tile_config_template.json
- path: src/sdltiles.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/src/sdltiles.h
- path: .github/workflows/compose-tilesets.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/.github/workflows/compose-tilesets.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.tiles%29%3A+&body=Document+ID%3A+resources.tiles%0ALanguage%3A+zh_CN%0AVerified+commit%3A+d32b9cc880a85480840d82cfa05d256c78a16615%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Tileset

tileset 把游戏 ID/variant 映射到 sprite/tilesheet。运行时加载、composition、package
metadata、ID fallback、rotation、multitile/connect rule、overlay 与许可证都属于契约。

## 权威路径

- `doc/TILESET.md` 解释受支持 tile JSON 概念与 composition 模型；
- `gfx/` 包含 bundled tileset metadata/asset，`gfx/tile_config_template.json` 是起始形状，
  不能替代真实 load；
- `src/sdltiles.*` 与 tile loader 定义运行时行为；
- `.github/workflows/compose-tilesets.yml` 定义受检查 composition 与可分发 asset。

## 所有权与 ID

游戏 JSON 拥有 entity ID；tile entry 引用 ID，并可增加 variant、rotation、multitile、
seasonal/gender form、overlay 或 fallback。重命名游戏 ID 未同步 tile 时，即使 JSON 加载
成功也可能静默退回 fallback art。

## 贡献流程

source sprite、tile entry JSON、tilesheet metadata 与 license/attribution 放在一起。使用
仓库 workflow/tool compose，审查 warning，再在 tiles build 启动结果。若 compositing
source 才是维护输入，不要手改 generated tilesheet。

## 验证

验证 JSON/composition、缺失/重复 ID、sprite bound、fallback、rotation/connection、overlay、
zoom/scaling、map/overmap view 与干净 package load。在游戏中抽查变化 ID；composition
成功不能证明视觉正确。

## 性能与打包

atlas 尺寸、texture 数、fallback chain 与重复 variant lookup 会影响启动、内存与 redraw。
明确 generated sheet 与 source art 的角色；仓库 workflow 视作 generated 时，大型输出可
作为 release/CI artifact。

## 许可证

每个导入 sprite 都需要兼容 license/attribution。“来自上游 tileset”不是充分来源；记录
source repository/path、可得作者、license 与转换。

## 亚格载具（1/8 网格）与渲染层级（Z-Ordering）

`"grid_scale": 8` 载具以 `1/8` 格局部坐标安装部件，并按连续旋转角与亚格枢轴偏移渲染：

- **贴图查找优先级**：依次查找 `vp_subtile_<id>_<variant>` -> 从右向左截断 variant -> `vp_subtile_<id>`，再查找标准 `vp_<id>*`，并沿 `looks_like` 链重复；带 `VEHICLE_SHELL` 标志的外壳不会退回通用 `roof` 方块，仅当存在显式 `vp_subtile_<id>` 或 `vp_<id>` 时绘制。
- **朝向与自动缩放**：基础/索引 `0` 贴图必须**朝北（`0°` 向上）**（数组按 `[N, E, S, W]` 或 `[N/S, E/W]` 排列），`fg` 与单张 `bg` 随车体连续旋转。已按 `1/8` 比例绘制的贴图可设 `"subtile_scale": false`；否则默认依据 `vehicle::effective_sub_size` 自动缩放传统 `1x1` 贴图。
- **语义子层（`vehicle_z_order`）**：按 `(vehicle_z_order, screen_y)` 升序绘制（默认车架 `50`、车轮 `60`、座椅/货舱 `70`、引擎盖/前备箱 `71`、障碍门 `72`、翼子板/车壁/车窗 `73`、车灯 `74`），开关/损坏状态通过 `additional_tiles` 读取。

## 色彩分级遮罩（`color_grading_mask`）与冰冻僵尸变体

物品、怪物、地形与家具定义均支持可选 `color_grading_mask`（如 `{ "color": "#64A0EB", "intensity": 0.35, "opacity": 0.8 }`；地形与家具的 `opacity` 仅可省略或设为 `1`），在 2D 与实验性 3D 渲染器中于光照/夜视/记忆着色之前应用。

- 在 `copy-from` 中，省略即继承、`{}` 为恒等遮罩、`null` 清除继承。在 Lua（`ccb.content.Item`/`Monster`/`Terrain`/`Furniture`）中可传入 `color_grading_mask` 表；运行时可通过 `ccb.services.items` 与 `ccb.services.creatures` 的 `get_color_grading_mask` / `set_color_grading_mask` 读写实例覆写。
- 天气冰冻的肉体僵尸优先请求 `frozen` 变体（如 `mon_zombie_var_frozen`，骑乘时为 `rid_<monster_id>_var_frozen`）；若图集未提供专用冰冻贴图，渲染器自动叠加 `#64A0EB`（强度 `0.35`）冷色遮罩作为回退。

## 状态修饰器（State Modifiers / UV 像素偏移）

> 来源与署名：本机制移植自 Cataclysm-BN PR [#7929](https://github.com/cataclysmbn/Cataclysm-BN/pull/7929)（原作者 **AzmodiusX / Jarreth Weiler**，提交范围 `9fbc54523b6318cf485cee9123a7f319cae4801c..3fb764cee73080a1ddde054400d3eaa69856532c`，许可证 `CC-BY-SA-3.0`），并已适配 CCB 的 SDL3 渲染管线与解耦的 `character_state_snapshot` 渲染快照。

状态修饰器允许 tileset 或 `mod_tileset` 通过 **UV 映射图** 在运行时按角色状态（蹲伏、倒地、躺下、活动、体型等）动态变形角色贴图与叠加层，无需为每个状态单独绘制整套美术资源。

### UV 映射模式

每张修饰图的红通道（R）控制水平采样（X），绿通道（G）控制垂直采样（Y），蓝通道（B）被忽略，`alpha = 0` 表示该像素透明：

- **偏移模式（`"use_offset": true`，默认）**：以 `(127, 127)` 为中性零位移；`0` 表示 `-127` 像素，`255` 表示 `+128` 像素。多个修饰器叠加时位移相加。适合局部小范围调整，避免归一化舍入误差。
- **归一化模式（`"use_offset": false`）**：R/G 编码修饰图自身坐标系内的归一化坐标（`(0, 0)` 为左下角，`(255, 255)` 为右上角）。旋转或缩放 UV 图即可直接旋转或缩放目标角色，多个修饰器通过重采样串联。

### `tiles-new` JSON 结构

在 `tile_config.json` 或 `mod_tileset.json` 的 `tiles-new` 条目中与 `tiles` 并列声明 `state-modifiers`（以及可选的全局过滤列表 `global-warp-whitelist`、`global-warp-blacklist`）：

```json
{
  "type": "mod_tileset",
  "compatibility": [ "UNDEAD_PEOPLE_BASE", "UNDEAD_PEOPLE", "MSX++DEAD_PEOPLE" ],
  "tiles-new": [
    {
      "file": "uv-tiles-ex.png",
      "sprite_width": 64,
      "sprite_height": 96,
      "sprite_offset_x": -16,
      "sprite_offset_y": -48,
      "tiles": [],
      "state-modifiers": [
        {
          "id": "movement_mode",
          "override": false,
          "use_offset": false,
          "blacklist": [ "wielded_" ],
          "tiles": [
            { "id": "walk", "fg": null },
            { "id": "crouch", "fg": 2 },
            { "id": "run", "fg": null }
          ]
        }
      ]
    }
  ]
}
```

#### 修饰器组字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 修饰器组 ID，须为下方受支持分组之一。 |
| `override` | bool | 为 `true` 且当前状态存在非空 `fg` 修饰图时，跳过后续低优先级分组。默认 `false`。 |
| `use_offset` | bool | `true` 为偏移模式，`false` 为归一化 UV 模式。默认 `true`。 |
| `tiles` | array | 状态 ID 到贴图索引的映射列表（必填）。 |
| `whitelist` | array | 可选。仅对匹配前缀的叠加层生效。 |
| `blacklist` | array | 可选。排除匹配前缀的叠加层。 |

#### `tiles` 条目字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 分组内的状态标识。 |
| `fg` | int / null | 当前图集表内的局部 sprite 索引；`null` 或省略表示恒等（不修改像素）。 |
| `offset_x` | int | 可选。覆盖图集默认的 `sprite_offset_x`（用于超大修饰图）。 |
| `offset_y` | int | 可选。覆盖图集默认的 `sprite_offset_y`（用于超大修饰图）。 |

#### `tiles-new` 全局过滤字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `global-warp-whitelist` | array | 当修饰器组本身未指定 `whitelist`/`blacklist` 时使用的默认白名单前缀。 |
| `global-warp-blacklist` | array | 当修饰器组本身未指定 `whitelist`/`blacklist` 时使用的默认黑名单前缀。 |

### 支持的修饰器分组

| 分组 ID | 状态值 | 说明 |
| --- | --- | --- |
| `movement_mode` | `walk`、`run`、`crouch`、`prone` | 角色移动姿态（CCB 俯卧为 `prone` 移动模式） |
| `downed` | `normal`、`downed` | 角色是否处于倒地效果（`downed`） |
| `lying_down` | `normal`、`lying` | 角色是否躺下（`lying_down`，如睡眠） |
| `activity` | `none` 或活动 ID | 当前活动（如 `ACT_CRAFT`、`ACT_READ`） |
| `body_size` | `tiny`、`small`、`medium`、`large`、`huge` | 角色体型（随突变变化） |

### 优先级、覆盖与叠加层过滤

- 修饰器按数组顺序处理（索引 `0` 优先级最高）。当高优先级组设置了 `"override": true` 且当前状态命中有效的非空 `fg` 修饰图时，后续分组将被跳过。
- 当 `mod_tileset` 定义了与基础 tileset 具有相同 `(id, whitelist, blacklist)`（过滤列表排序去重后比较）的组时，会替换原有定义。
- 过滤按叠加层 ID 前缀匹配（如 `"wielded_"` 匹配 `"wielded_katana"`，常见前缀还有 `worn_`、`mutation_`、`effect_`、`bionic_`）。若某组指定了任意过滤数组，则覆盖全局过滤。
- **基础贴图行为**：角色基础贴图（皮肤/五官/头发）不是叠加层，不带前缀。因此带 `whitelist` 的组不会作用于基础贴图；仅带 `blacklist` 或无过滤器的组会正常作用于基础贴图。建议将同 ID 的互斥过滤组拆分（一组 `blacklist: ["wielded_"]`，一组 `whitelist: ["wielded_"]`），避免重叠冲突。

### 专用状态贴图覆写接口（`<id>_<state>`）

当 `STATE_MODIFIERS` 开启时，渲染器会先按优先级检查基础角色或叠加层是否存在专用状态贴图（精确 tile ID 查找），**存在则直接使用专用贴图并跳过该层的 UV 变形**；不存在时再回退到原贴图与 UV 修饰器。该接口独立于 `Dynamic_Character` 模组，任意 tileset 或 `mod_tileset` 都可直接使用：

1. `_downed`（倒地效果 `downed`）
2. `_lying`（躺下效果 `lying_down`）
3. `_<movement_mode>`（非 `walk` 时，如 `_prone`、`_crouch`、`_run`）
4. `_<activity>`（非 `none` 时，如 `_ACT_CRAFT`、`_ACT_READ`）
5. `_<body_size>`（非 `medium` 时，如 `_tiny`、`_small`、`_large`、`_huge`）

示例：`player_male_prone`、`player_female_prone`、`npc_male_prone`、`worn_jeans_prone`、`wielded_katana_prone`。头顶状态图标（`effect_*` 与移动姿态角标如 `crouch`、`run`、`prone`）不会被状态贴图覆写或 UV 旋转变形。

### 制作归一化 UV 修饰图示例（`use_offset = false`）

1. 从恒等 UV 图开始：

![UV 恒等映射图](img/uv_identity.png){ width="128" height="128" }

2. 对该图执行平移、旋转或缩放，使相应效果映射到角色贴图上。以下为参考效果：

<details markdown="1"><summary>站立（Standing）</summary>

未修改的恒等 UV 图：

![UV 恒等映射图](img/uv_identity.png){ width="256" height="256" }
![站立渲染结果](img/uv_identity_result.png){ width="256" height="256" }

</details>

<details markdown="1"><summary>蹲伏（Crouching）</summary>

将大部分像素的 UV 下移，并裁切最顶部像素：

![蹲伏 UV 图](img/uv_crouch.png){ width="256" height="256" }
![蹲伏渲染结果](img/uv_crouch_result.png){ width="256" height="256" }

</details>

<details markdown="1"><summary>躺下（Lying Down）</summary>

旋转整张 UV 图并略微下移：

![躺下 UV 图](img/uv_lying_down.png){ width="256" height="256" }
![躺下渲染结果](img/uv_lying_down_result.png){ width="256" height="256" }

</details>

### 尺寸、边界与性能说明

- 修饰图仅影响其 `sprite_width × sprite_height`（叠加 `sprite_offset_x/y`）覆盖的区域，区域外的源像素保持不变。示例模组 `data/mods/Dynamic_Character/` 使用 `64×96` 与 `(-16, -48)` 偏移以覆盖手持武器等超出单格的叠加层。
- 若修饰后像素**向下**延伸进入下一行地形，由于地块按从上到下逐行绘制，下一行地形会覆盖该部分；向上、向左、向右延伸不受影响。
- 图像选项 `STATE_MODIFIERS`（*Character state modifiers*，默认开启，依赖 `USE_TILES`）可随时开关该功能。CCB 仅对 `state-modifiers` 实际引用的局部贴图保留 CPU 表面，并按 `(源贴图, 复合修饰哈希, sprite_offset)` 缓存 GPU 结果。
- 随仓库提供的示例模组位于 `data/mods/Dynamic_Character/`（使用 CCB Lua-first `mod.lua` + `main.lua` + `tileset.lua`，`id = "sample-uv-mod"`，`category = "graphical"`，`dependencies = { "ccb" }`，通过 `ccb.services.tileset.register` 声明 `state_modifiers`）。
- 在 Lua-first `ccb.services.tileset.register` 中，图集表同样接受 `state_modifiers`、`global_warp_whitelist` 与 `global_warp_blacklist`（字段使用蛇形命名，状态 `fg` 为 `integer | nil`；允许仅含 `state_modifiers` 的图集，`tiles = {}`）。
