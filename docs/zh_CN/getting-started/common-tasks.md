---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.common-tasks
title: 常见开发与 Mod 任务速查
language: zh_CN
status: active
doc_type: reference
audiences:
- new-contributor
- experienced-contributor
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/project-map.yml
- ai/test-matrix.yml
- CMakePresets.json
- src/CMakeLists.txt
- tools/agent/check_arch_boundaries.py
- tools/agent/check_ui_blocking.py
source_symbols:
- cataclysm-tiles
- ccb_headless
- check_arch_boundaries
source_queries:
- src/domains/
- CMakePresets.json
source_fingerprint: f34e5dec0121562c74e45d5b390c89b3fbfd17d4a4f54c1d15a37faa9794d458
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4a0c7c0d4abc9577cf7597509d86bc5fa63e763c63807a00c125cc66e4198145
prerequisites:
- getting-started.first-contribution
depends_on:
- architecture.project-map
- validation.quickstart
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/common-tasks/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/common-tasks/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/common-tasks/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/common-tasks/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.common-tasks%29%3A+&body=Document+ID%3A+getting-started.common-tasks%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 我想做某件事，该去哪找？（任务速查）

不用背目录结构。下面按常见场景把“改哪里、先看哪篇文档、第一条验证命令是什么”整理成了 4 张白话速查卡。

> 动手改代码前，顺手读一下目标目录上最近的 `AGENTS.md`，避免踩到子系统的局部规则。

## 1. 我想加新物品、事件或修改 Lua 接口

- **写普通 Lua Mod**：先查 `data/lua/types/ccb_platform_v1.d.lua` 和 [Mod 教程](../mods/index.md)。
  - 第一条检查：`mod_sdk.py check` → `cataclysm-tiles --check-mods <mod>` → `ccb_headless --verify-only`。
- **改游戏本体的 `*.data.lua` 静态数据**：去看 `data/json/*.data.lua` 和 `data/mods/dda/mod.lua`。
  - 第一条检查：`--check-mods` 和 `ccb_headless --verify-only`。
- **给 Lua 加新的 C++ 函数绑定**：改 `src/scripting/lua_platform/` 并同步更新 `data/lua/types/ccb_platform_v1.d.lua`。
  - 第一条检查：`python3 -m unittest discover -s tools/lua_api -p 'test_*.py'`。

## 2. 我想改角色、地图或界面代码

- **改游戏规则 / 模拟逻辑**：代码在 `src/domains/<domain>/` 和 `src/sim/`，先跑独立单测 `ctest --test-dir out/standalone` 和 `check_arch_boundaries.py --check`。
- **改桌面图形窗口（SDL3 / ImGui）**：代码在 `src/legacy_frontends/`（参考 [UI 平台矩阵](../platforms/ui.md)），用 `cmake --build --preset dev-fast --target cataclysm-tiles` 编出验证。
- **从上游（CDDA / CBN）移植功能**：先把数千行的大文件拆成 `< 800` 行的小模块，去掉 `g->` / `avatar` / 阻塞弹窗 / EOC，再跑边界检查和对应测试。

## 3. 我想查编译报错或加测试

- **编译报错不知所措**：先打开 `CMakePresets.json` 确认预设没选错，再单独重跑报错的那个目标（不要一上来就全量重编）。
- **验证逻辑改动**：纯基础逻辑放 `tests/standalone/`（不到 3 秒跑完）；游戏内流程优先用 `ccb_headless` 跑固定种子或 `.lua` 测试。详见 [测试策略](../validation/testing.md)。

## 4. 我想改翻译、贴图音效或文档

- **改贴图、字体、音效或着色器**：去看 `data/shaders/`、`data/font/` 和 [贴图集指南](../resources/tiles.md)；改了着色器记得跑 `tools/build_shaders.py`。
- **翻译游戏文本**：直接去 [本地化与 Crowdin 指南](../contributing/localization.md)；改了提取脚本则跑 `tools/lua_api/extract_translations.py` 和 `lang/validate_pot.py`。
- **改文档站本身**：改 `docs-catalog.yml` 和对应双语页面，然后跑 `scripts/generate_catalog.py --check` 和 `scripts/build_site.py --strict`。

> **别走老路**：EOC（`effect_on_condition`）、Lua v5 / `game.*`、SDL2 和 Transifex 都已经停用，不要照着旧教程新增这些配置或代码。

## 提 PR 前 30 秒自查

1. Diff 里没有顺手改到的无关文件、没有手改生成文件、没有本地凭据，也没碰 `obj-lua/`。
2. 填了真实的 `Responsible human`（人类 GitHub 账号）和一句清晰的更新摘要。
3. 测试结果老实分成 **Passed / Failed / Not run**，附上实际跑的命令和预设。
4. 填好 `Documentation impact` 等文档影响字段；新增了可翻译文字时遵守 [PR 翻译规则](../contributing/localization.md)（别手改 `lang/po/*.po`）。

继续阅读：[老贡献者快速索引](experienced-index.md) · [项目地图](../architecture/project-map.md) · [验证快速入门](../validation/quickstart.md)。
