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
translation_source_fingerprint: 5659901117749860f171409f653635e1e2229e3a1caebb77f9d5190f5546485d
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

# 常见开发与 Mod 任务速查

先读取目标路径上的根 `AGENTS.md` 与最近的嵌套 `AGENTS.md`。下表按赛道列出权威入口与首个验证命令；所有路径和符号以你当前检出的主仓库 commit 为准。

| 赛道 | 目标 | 首先检查 | 首个验证 |
| --- | --- | --- | --- |
| A | 编写或修改 Lua Mod 内容与逻辑 | `data/lua/types/ccb_platform_v1.d.lua`、[Mod 教程](../mods/index.md) | `mod_sdk.py check`、`--check-mods`、`ccb_headless --verify-only` |
| A | 修改核心 `.data.lua` 静态数据 | `data/json/*.data.lua`、`data/mods/dda/mod.lua` | `--check-mods`、`ccb_headless --verify-only` |
| A | 更新 Lua Platform v1 C++ 绑定/声明 | `src/scripting/lua_platform/`、`data/lua/types/ccb_platform_v1.d.lua` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| B | 修复或扩展领域仿真逻辑 | `src/domains/<domain>/`、`src/sim/`、`tests/standalone/` | `ctest --test-dir out/standalone`、`check_arch_boundaries.py --check` |
| B | 修改 SDL3/ImGui 遗留前端外壳 | `src/legacy_frontends/`、[UI 平台矩阵](../platforms/ui.md) | `cmake --build --preset dev-fast --target cataclysm-tiles` |
| B | 定位构建失败 | `CMakePresets.json`、具体 preset 与首个报错目标 | 重跑最窄 `cmake --build` / `ctest` 目标 |
| B | 上游功能移植（CDDA/CBN） | 来源 commit/PR、四层架构分歧与 `<800L` 文件上限 | 先拆分为领域模块文件，再跑 `check_arch_boundaries.py` 与对应测试 |
| C | 贴图、字体、音效与 SDL3 着色器 | `data/shaders/`、`data/font/`、[资源参考](../resources/tiles.md) | `tools/build_shaders.py`、`cataclysm-tiles` 实测 |
| C | 翻译词条提取与本地化贡献 | [本地化与 Crowdin 指南](../contributing/localization.md)、`lang/update_pot.sh` | `tools/lua_api/extract_translations.py`、`lang/validate_pot.py` |
| Docs | 修改 CCB-Docs 文档站 | `docs-catalog.yml` 与对应 `source_paths` | `generate_catalog.py --check`、`build_site.py --strict` |

> **重要**：EOC（`effect_on_condition`）、Lua v5/`game.*`、`SDL2` 与 Transifex 均已废弃或移除；不要按旧教程新增对应定义、配置或测试。

## 创建 PR 前自查清单

- 确认最终 diff 无无关改动、无手改生成文件、无本机路径/凭据，且未触碰 `obj-lua/` 或 `tests/obj-lua/`。
- 指定真实的 `Responsible human`（人类 GitHub 账号），并填写符合规范的 `Summary`。
- 将验证结果明确拆分为 **Passed**、**Failed** 与 **Not run**，附带平台、Preset 与准确命令。
- 如实填写 `Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs` 与 `Generated reference impact`。
- 若新增了 C++/Lua 可翻译字符串，遵守 [PR 随附翻译与 CI 规则](../contributing/localization.md)（不要擅自手改自动生成的 `lang/po/*.po`）。
- 涉及存档、稳定 ID、Mod 兼容、Lua Platform v1 公开 API 或 Android/桌面平台差异时，在 PR 中显式说明。

继续阅读[老贡献者快速索引](experienced-index.md)、[项目地图](../architecture/project-map.md)与[验证快速入门](../validation/quickstart.md)。
