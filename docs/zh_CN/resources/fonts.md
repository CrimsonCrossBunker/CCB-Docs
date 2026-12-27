---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.fonts
title: 字体
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- src/legacy_frontends/sdl/font_loader.cpp
- src/legacy_frontends/sdl/sdl_font.h
source_symbols:
- class Font
source_queries:
- gui_typeface
source_fingerprint: ef4daa0fad716deaea8cab7b7e468a9816bfc1e7bba269f0a3174f698b0127cf
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 615b8ffc5a4106732ba4287e408f8e6db45027fccad4ddd0540b3d97dd19ce01
prerequisites:
- platforms.ui
depends_on:
- resources.translation
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: resources-fonts
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/resources/fonts/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/fonts/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/fonts/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/fonts/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/sdl/font_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/font_loader.cpp
- path: src/legacy_frontends/sdl/sdl_font.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/sdl_font.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.fonts%29%3A+&body=Document+ID%3A+resources.fonts%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 字体

字体配置管的是四类显示位置：终端与原生界面文字（`typeface`）、ImGui 界面文字（`gui_typeface`）、主地图字符（`map_typeface`）以及大地图字符（`overmap_typeface`）。除此之外，它还负责字符覆盖范围、按顺序回退、渲染微调、抗锯齿以及显卡重置后的纹理恢复。

## 中文显示成方块时怎么配回退链

遇到缺字变成方块，通常是因为主字体不包含中文字符，又没有把支持中文的字体放到后面兜底。在用户配置目录的 `fonts.json`（默认模板在 `data/fontdata.json`）里，把首选字体和兜底字体写成有序数组即可：

```json
{
  "typeface": [
    { "path": "data/font/Terminus.ttf", "hinting": "Bitmap" },
    "data/font/unifont.ttf"
  ],
  "gui_typeface": [
    { "path": "data/font/Roboto-Medium.ttf", "hinting": "Light" },
    "data/font/unifont.ttf"
  ]
}
```

- 每个键都接受三种写法：单个路径字符串、单个对象，或者按优先级排列的数组（从上到下依次找字）。
- 对象项里 `path` 必填；`hinting`（微调策略）可选 `"Auto"`、`"NoAuto"`、`"Light"`、`"None"`、`"Bitmap"` 或 `"Default"`；`antialiasing`（抗锯齿）设为 `false` 时切换为单色点阵效果。
- **强制兜底**：`src/legacy_frontends/sdl/font_loader.cpp` 会自动把 `data/font/unifont.ttf` 追加到每个列表末尾，防止玩家漏配导致大片文字变成空白。想换更清晰的中文字体，把你的中文字体放到 `unifont.ttf` 前面即可。

## 权威路径

- 默认模板：`data/fontdata.json`；随仓附带的字体文件位于 `data/font/`（包含 `Terminus.ttf`、`Roboto-Medium.ttf`、`VecTerminus12Medium.otf`、`unifont.ttf` 等）。
- 加载与迁移逻辑：`src/legacy_frontends/sdl/font_loader.cpp`（运行期优先读取用户配置目录下的 `config/fonts.json`，缺失时从默认文件迁移并保存）。
- 运行时缓存与绘制：`src/legacy_frontends/sdl/sdl_font.h` 负责管理字体实例和字形纹理缓存。注：早期文档 `doc/user-guides/FONT_OPTIONS.md` 已不在当前 CCB 源码树中。

## 贡献字体时的检查清单

- **先确认许可证**：新增字体文件前，必须核实它允许随游戏重新分发和嵌入，并记录来源、版本号、作者或字库厂商、许可证、是否裁切过子集以及预期用途。
- **别悄悄替换同名文件**：不要直接覆盖同名旧字体而不检查字宽、字符覆盖率、包体大小和版权署名。
- **不要提交本地缓存**：本地生成的字形缓存或图集不应进仓库。刻意裁剪的字符子集只有连同可复现生成脚本、原始许可证、Unicode 字符范围输入和验证结果才能入库。

## 验证方法

跑字体相关的单元测试（纹理生命周期改动统一在 **SDL3** 上验证，`SDL2` 已移除）：

```sh
# validation: cpp-tests
cmake --preset dev-tests && cmake --build --preset dev-tests
./out/build/dev-tests/cata_test-tiles "[sdl_font]" --rng-seed 20261207
```

人工核对时，请不要只看英文：应同时检查拉丁字母、简繁中文、组合符号、宽字符、制表符、回退切换、窄窗口排版、主地图和大地图对齐、高分屏缩放、不同微调模式以及渲染器重置后的表现。

## 性能与所有权

字体对象持有字形纹理缓存；渲染器恢复时会释放并重建或按需重新填充。如果字形和颜色缓存没有上限，会持续吃掉显存。用户配置里只保存字体路径和显示参数，显卡纹理资源绝不写入存档。
