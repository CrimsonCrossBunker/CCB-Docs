---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.experienced-index
title: 老贡献者快速索引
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
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/project-map.yml
- ai/test-matrix.yml
- CMakePresets.json
- src/CMakeLists.txt
- src/session/headless_main.cpp
source_symbols:
- --verify-only
- ccb_sim
source_queries:
- check_arch_boundaries.py
- check_ui_blocking.py
source_fingerprint: f26b1a212c3c64ed23512dac2bdf89b98613154f34dfd177af7bc7dcb6534688
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3c0c05ee43c16d1c8611a84a46db1db4bef445cab2b9dde0e4c23ba94e6036d2
prerequisites:
- home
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/experienced-index/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/experienced-index/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/experienced-index/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/experienced-index/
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
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.experienced-index%29%3A+&body=Document+ID%3A+getting-started.experienced-index%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 老贡献者快速索引

本页面向已经熟悉 *Cataclysm* 系列代码库的贡献者，集中列出 CCB 在架构、脚本、构建、测试与本地化上的核心分歧与直接入口。

## 六条 CCB 与上游的核心分歧

1. **EOC 与 Lua v5 已彻底移除**：引擎已删除 `effect_on_condition` 与 `game.*` 全局接口。所有动态行为与新内容均使用 **Lua Platform v1**（`require("ccb")`、`*.data.lua` + `main.lua`）。
2. **四层单向依赖架构（`L0–L3`）**：`src/` 根目录已冻结（仅保留极少数入口与共享文件）；游戏逻辑拆分在 `src/domains/<domain>/`、`src/sim/` 与 `src/activities/`。禁止 `g->` 全局指针、`class avatar` 单例或仿真层阻塞式 `uilist`/`popup`。
3. **`CMake + Ninja + CMakePresets.json` 是主构建权威**：统一构建 `cataclysm-tiles`（SDL3 + ImGui）、`ccb_headless`（零 UI 纯模拟）与 `tests/standalone/`。传统 `Makefile` 仅维持现有 `matrix.yml` CI 矩阵；`.vcxproj` 通过 `tools/agent/sync_msvc_vcxproj.py` 同步；`SDL2` 已移除，`CURSES`/`ImTui` 已冻结退役。
4. **3 层测试金字塔**：`tests/standalone/`（`< 3s` 极速单元测试）→ `ccb_headless`（`--seed` 确定性回放与 Lua 测试）→ `cata_test` / `cata_test-tiles`（仅核心跨域集成探测）。
5. **Crowdin + `CCB-Translations` 21 文件拆分流水线**：旧 Transifex 已完全废弃；所有译文通过 [Crowdin](https://crowdin.com/project/cataclysm-cleanwater-bomb) 与 `CrimsonCrossBunker/CCB-Translations` 自动同步，主仓构建无需任何 Secret。
6. **JSON 仅作底层配置与夹具**：UI/字体/配色/键位/地理配置及 `TEST_DATA` 夹具仍使用 JSON，新玩法数据一律采用 Lua Platform v1。

## 按任务直接定位

| 任务领域 | 权威源码 / 配置路径 | 最小验证门禁 |
| --- | --- | --- |
| Lua Platform v1 API / 绑定 | `data/lua/types/ccb_platform_v1.d.lua`、`src/scripting/lua_platform/` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| 领域仿真逻辑与组件编解码 | `src/domains/<domain>/`、`src/sim/`、`src/protocol/` | `ctest --test-dir out/standalone`、`tools/agent/check_arch_boundaries.py --check` |
| 非阻塞交互与 UI 预算 | `src/protocol/`、`src/session/live_dialogue_session.*`、`ai/ui-blocking-budget.json` | `tools/agent/check_ui_blocking.py --check` |
| 静态 `.data.lua` 与内置 Mod | `data/mods/dda/`、`data/mods/Lua_First_Example/` | `cataclysm-tiles --check-mods <mod>`、`ccb_headless --verify-only` |
| 多语言提取与拆分验证 | `lang/update_pot.sh`、`lang/validate_pot.py`、`lang/split_pot.py` | `python3 lang/validate_pot.py`、`tools/lua_api/extract_translations.py` |
| Android 平台集成 | `android/` | `./gradlew test`（构建时注明 ABI 与 variant） |
| CI / 构建预设 / 着色器 | `CMakePresets.json`、`build-scripts/`、`.github/workflows/` | `cmake --list-presets`、`tools/agent/test_shader_cmake_graph.py` |
| Agent 元数据与防巨石门禁 | `ai/project-map.yml`、`ai/test-matrix.yml`、`tools/agent/` | `tools/agent/check_project_metadata.py`、`tools/agent/check_refactor_completion.py --wp` |

机器可读路由见 `ai/project-map.yml`，验证矩阵见 `ai/test-matrix.yml`，生成文件清单见 `ai/generated-files.yml`（登记为生成输出的文件严禁手改）。

## 上游移植铁律（反巨石柱）

移植上游（CDDA/CBN）特性前，先记录来源 commit/PR、原作者、许可证、CCB 冲突与有意分歧，并检查存档兼容、稳定 ID、Lua Platform v1、联机会话与桌面/Android 差异。**禁止一次性合并数千行的上游巨石柱文件**：必须先按职责拆分为 `< 800` 行的 `src/domains/` 模块文件，剥离 `g->`/`avatar`/`uilist`/EOC，再通过 `check_arch_boundaries.py` 与 `check_ui_blocking.py`。

## 提交前检查

- 指定真实人类 GitHub 账号作为 `Responsible human`。
- 分开列出实际执行的命令、平台、结果与未运行项（不得虚报）。
- 填写 `Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs` 与 `Generated reference impact`。
- 确认 diff 中无 `obj-lua/`、无本地构建缓存、无凭据或本机路径。
