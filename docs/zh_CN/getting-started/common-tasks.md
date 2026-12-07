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
source_fingerprint: a9462625d449dad881f579d9b6818988679f26052aee81a9167b2687020ec21c
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f010bc077827f76be87f3e720196894de858c020ef928a58c873ddc83ec3f445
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.common-tasks%29%3A+&body=Document+ID%3A+getting-started.common-tasks%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 常见贡献任务

先读取目标路径上的根 `AGENTS.md` 与最近的嵌套 `AGENTS.md`。下表按赛道列出入口与最小验证命令；所有路径和符号须以你修改的源码 commit 为准。

| 赛道 | 目标 | 首先检查 | 首个验证 |
| --- | --- | --- | --- |
| A | 编写/修改 Lua Mod 内容与行为 | `data/lua/types/ccb_platform_v1.d.lua`、`data/mods/Lua_First_Example/` | `mod_sdk.py check`、`--check-mods`、`ccb_headless` |
| A | 修改核心 `.data.lua` 静态数据 | `data/json/*.data.lua`、`data/mods/dda/mod.lua` | `--check-mods`、`ccb_headless --verify-only` |
| A | 更新 Lua Platform v1 C++ 绑定/声明 | `src/scripting/lua_platform/`、`data/lua/types/ccb_platform_v1.d.lua` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| B | 修复或扩展领域仿真逻辑 | `src/domains/<domain>/`、`src/sim/`、`tests/standalone/` | `ctest` 跑 `tests/standalone/`、`check_arch_boundaries.py`、`check_ui_blocking.py` |
| B | 修改旧前端 UI 或渲染外壳 | `src/legacy_frontends/`、[UI 平台矩阵](../platforms/ui.md) | `cmake --build ... --target cataclysm-tiles` |
| B | 定位构建失败 | `CMakePresets.json`、精确 preset 与首个失败阶段 | 重跑最窄 `cmake --build` / `ctest` 目标 |
| B | 上游功能移植 | 来源 commit/PR、CCB 四层差异与领域拆文件规则 | 先拆分为 `<800L` 领域文件，再跑对应测试 |
| C | 更新底层配置或遗留静态 JSON | `data/json/`、[JSON 对象类型注册表](../reference/json-object-types.md) | `tools/json_api/generate_contracts.py --check`、`json-check` |
| C | 贴图、音效、着色器与翻译 | `data/shaders/`、`lang/`、[资源文档](../resources/tiles.md) | `tools/build_shaders.py`、`extract_translations.py` |
| Docs | 修改 CCB-Docs 文档 | `docs-catalog.yml` 与页面声明的 `source_paths` | `generate_catalog.py --check`、`build_site.py --strict` |

> **重要**：EOC（`effect_on_condition`）、Lua v5 与 `game.*` 已从引擎完全移除；不要按旧 EOC 或 Lua v5 路径新增内容或测试。

## 创建 PR 前自查清单

- 确认最终 diff 无无关改动、无手改生成文件、无本机路径/凭据，且未触碰 `obj-lua/`。
- 指定真实的 `Responsible human`（人类 GitHub 账号），并填写有效的 Summary。
- 将验证结果明确拆分为 **Passed**、**Failed** 与 **Not run**，附带平台、Preset 与准确命令。
- 如实填写 `Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs` 与 `Generated reference impact`。
- 涉及存档、稳定 ID、Mod 兼容、Lua Platform v1 公开 API 或 Android/桌面平台差异时，在 PR 中显式说明。

继续阅读[老贡献者快速索引](experienced-index.md)、[项目地图](../architecture/project-map.md)与[验证快速入门](../validation/quickstart.md)。
