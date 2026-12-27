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
- gfx/tile_config_template.json
- src/legacy_frontends/sdl/sdltiles.h
- .github/workflows/compose-tilesets.yml
source_symbols:
- void load_tileset()
source_queries:
- tile_info
source_fingerprint: 59f77d2cbdaaf2a8a50b7280ed25fef84bd5ed952b61a08ea69f7ca23c10311e
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: afc5ff5351fe944167f76f1dc75ea5a26bacb38ebb2e4c39c58980f4e5b3ec34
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: gfx/tile_config_template.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/gfx/tile_config_template.json
- path: src/legacy_frontends/sdl/sdltiles.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/sdltiles.h
- path: .github/workflows/compose-tilesets.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/compose-tilesets.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.tiles%29%3A+&body=Document+ID%3A+resources.tiles%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 图块集（Tileset）

图块集负责把游戏里的物品、地形、怪物等编号（ID）和变体对应到具体的贴图上。不管是新加贴图、改写旧贴图，还是打包分发整套图集，都要同时照顾加载规则、图集拼接、编号回退、朝向旋转、多格连接、叠加层和许可证署名。

## 怎么给新物品绑上一张贴图

最简单的图块配置由 `tile_info`（单格尺寸）和 `tiles-new`（图集文件与条目列表）组成，下面是一个最小示例：

```json
{
  "tile_info": [{ "width": 32, "height": 32 }],
  "tiles-new": [{
    "file": "tiles.png",
    "tiles": [
      { "id": "my_charm", "fg": 0, "rotates": false }
    ]
  }]
}
```

- `width` / `height`（必填，整数）：单个网格的像素宽和高。
- `file`（必填，字符串）：相对于图块目录的图集图片路径。
- `id`（必填，字符串或字符串数组）：要绑定贴图的游戏对象编号，须与游戏定义里的编号一致。
- `fg`（整数或对象）：前景贴图在图集里的编号（从 `0` 开始）；也可用 `bg` 叠加背景层。
- `rotates`（可选，布尔值）：是否允许贴图随方向旋转；常见形状模板可参考 `gfx/tile_config_template.json`。

> 如果重命名了游戏里的对象编号，却没同步更新图块条目，即使 JSON 检查能通过，游戏里也会悄悄退回默认占位贴图。

## 图集合成流程与权威文件

正式发布的图块集通过 `.github/workflows/compose-tilesets.yml` 统一准备和打包，分成两个步骤：

1. 编译 `json_formatter` 工具，并连同 `tools/gfx_tools` 一起打包为构建工具压缩包。
2. 对源图仓库调用 `python3 tools/gfx_tools/compose.py` 生成最终的 `tile_config.json`、图集图片以及 `tileset.txt`（可选含 `fallback.png` 和 `layering.json`）；像 `MSX++UndeadPeopleEdition` 这类预合成图块集则直接拉取发布包拷贝进 `gfx/`。

维护规则以当前源码为准：

- `gfx/` 存放随仓分发的图块元数据与资源，`gfx/tile_config_template.json` 只作为条目字段起始参考，不能代替真实加载检查。
- `src/legacy_frontends/sdl/sdltiles.h` 与图块加载器定义了运行时加载行为（旧说明文件 `doc/TILESET.md` 已不在当前 CCB 源码树中）。
- **不要直接手改自动合成出来的图集大图**：源图、条目 JSON、元数据和授权说明应放在一起维护，改完后重新走合成流程。

## 验证方法

先跑 JSON 契约校验，确认配置没有格式或字段错误：

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

若需要完整核对游戏内加载情况，请用开启图形界面的版本启动，重点抽查：缺失或重复编号、贴图裁切边界、回退贴图、旋转与多格连接、叠加层、缩放比例、主地图和大地图视图，以及干净打包目录能否正常读取。合成工具不报错，不代表游戏里看起来就一定对。

## 性能、打包与许可证

图集总尺寸、纹理数量、回退链长度和重复变体查找都会影响启动耗时、内存占用与重绘速度。体积较大的合成产物建议作为 CI 或发布阶段的构建产物分发，不要混进源码提交。

每张导入贴图都必须具备兼容许可证和清楚的来源说明。只写“来自上游图块集”是不够的，应写明来源仓库与路径、原作者（如有）、许可证名称以及做过哪些修改。

## 亚格载具（1/8 网格）与渲染层级

启用 `"grid_scale": 8` 的载具会以 `1/8` 格为局部单位安装部件，并按连续角度和亚格枢轴偏移进行绘制：

- **贴图查找顺序**：先依次查找 `vp_subtile_<id>_<variant>` -> 从右向左截断变体后缀 -> `vp_subtile_<id>`，再查找标准 `vp_<id>*`，最后沿 `looks_like` 链重复。带有 `VEHICLE_SHELL` 标记的外壳不会退回通用 `roof` 方块，只有存在显式 `vp_subtile_<id>` 或 `vp_<id>` 时才会绘制。
- **朝向与自动缩放**：基础贴图（索引 `0`）必须**朝北（`0°` 向上）**，数组按 `[N, E, S, W]` 或 `[N/S, E/W]` 排列；前景 `fg` 与单张背景 `bg` 会随车体连续旋转。已按 `1/8` 格比例画好的贴图可设置 `"subtile_scale": false`；否则默认按 `vehicle::effective_sub_size` 自动缩放旧的 `1x1` 贴图。
- **绘制层级（`vehicle_z_order`）**：按 `(vehicle_z_order, screen_y)` 升序绘制（默认车架 `50`、车轮 `60`、座椅与货舱 `70`、引擎盖与前备箱 `71`、障碍门 `72`、翼子板与车壁车窗 `73`、车灯 `74`），开关与损坏状态通过 `additional_tiles` 读取。

## 色彩分级遮罩与冰冻僵尸变体

物品、怪物、地形和家具都支持可选的 `color_grading_mask` 配置（例如 `{ "color": "#64A0EB", "intensity": 0.35, "opacity": 0.8 }`；地形和家具的 `opacity` 只能省略或填 `1`），该遮罩会在光照、夜视和记忆着色之前应用到二维与实验性三维渲染器上。

- 在 `copy-from` 继承中，省略表示沿用父级、`{}` 表示无变色遮罩、`null` 表示清除继承。在 Lua（`ccb.content.Item`/`Monster`/`Terrain`/`Furniture`）里可直接传 `color_grading_mask` 表；运行时可通过 `ccb.services.items` 和 `ccb.services.creatures` 的 `get_color_grading_mask` / `set_color_grading_mask` 读写实例覆写。
- 被天气冻住的肉体僵尸会优先查找 `frozen` 变体（如 `mon_zombie_var_frozen`，骑乘时为 `rid_<monster_id>_var_frozen`）；如果图集里没有专门的冰冻贴图，渲染器会自动叠加 `#64A0EB`（强度 `0.35`）的冷色遮罩作为回退。
