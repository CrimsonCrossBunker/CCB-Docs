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
source_fingerprint: 32b6b6982b1585acd254ab9c127ae44a72b31314ef1f097aa7af34b800132644
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1b6ceb35dbacd49304bb82c541683f89ca719978b930db9e447d6e63dcfbedb5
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
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.experienced-index%29%3A+&body=Document+ID%3A+getting-started.experienced-index%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 老贡献者快速索引

本页面向已经熟悉 Cataclysm 系列代码库的贡献者，集中列出 CCB 在架构、脚本、构建与工具门禁上的核心分歧与直接入口。

## 五条 CCB 与上游的核心分歧

1. **EOC 已 100% 移除**：引擎已删除 `effect_on_condition`（`DynamicDataLoader` 未注册、JSON 注册表中已无 EOC 对象）。所有动态行为与新内容均使用 **Lua Platform v1**（`require("ccb")`、`*.data.lua` + `main.lua`）。
2. **四层单向依赖架构（`L0–L3`）**：`src/` 根目录已冻结（仅保留 `main.cpp`、`item.h`、`version.cpp` 等极少数入口）；所有游戏逻辑拆分在 `src/domains/<domain>/`、`src/sim/` 与 `src/activities/` 中。不再允许 `g->` 全局指针、全局 `class avatar` 单例或仿真层阻塞式 `uilist`/`popup`。
3. **`CMake + Ninja + CMakePresets.json` 是唯一权威构建体系**：统一构建 `cataclysm-tiles`（SDL3 + ImGui）、`ccb_headless`（零 UI 纯仿真 `ccb_sim` 可执行文件）与 `tests/standalone/`。传统 `Makefile` 与 `CURSES`/`ImTui` 不再作为并行扩建目标。
4. **3 层测试金字塔**：`tests/standalone/`（`< 3s` 极速单元测试）→ `ccb_headless`（`--seed` 确定性回放与 Lua 测试）→ `cata_test`（核心集成探测）。
5. **静态 JSON 退居底层兼容**：JSON 仅用于 UI/字体/配色/键位/原始地理配置和遗留静态数据兼容；契约由源码加载器与 `data/reference/json/ccb_json_object_types.json` 决定，不由上游文档推论覆盖。

## 按任务直接定位

| 任务领域 | 权威源码 / 配置路径 | 最小验证门禁 |
| --- | --- | --- |
| Lua Platform v1 API / 绑定 | `data/lua/types/ccb_platform_v1.d.lua`、`src/scripting/lua_platform/` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| 领域仿真逻辑与组件编解码 | `src/domains/<domain>/`、`src/sim/`、`src/protocol/` | `ctest --test-dir out/standalone`、`tools/agent/check_arch_boundaries.py --check` |
| 非阻塞交互与 UI 预算 | `src/protocol/`、`src/session/live_dialogue_session.*`、`ai/ui-blocking-budget.json` | `tools/agent/check_ui_blocking.py --check` |
| 静态 `.data.lua` 与基础 Mod | `data/mods/dda/`、`data/mods/Lua_First_Example/` | `cataclysm-tiles --check-mods <mod>`、`ccb_headless --verify-only` |
| 遗留静态 JSON 兼容 | `data/json/`、`src/domains/game/init.cpp`、`tools/json_api/` | `tools/json_api/generate_contracts.py --check`、`make -j2 json-check` |
| Android 平台集成 | `android/` | `./gradlew test`（构建时注明 ABI 与 variant） |
| CI / 构建预设 / 着色器 | `CMakePresets.json`、`build-scripts/`、`.github/workflows/` | `cmake --list-presets`、`tools/agent/test_shader_cmake_graph.py` |
| Agent 元数据与防巨石柱门禁 | `ai/project-map.yml`、`ai/test-matrix.yml`、`tools/agent/` | `tools/agent/check_project_metadata.py`、`tools/agent/check_refactor_completion.py` |

机器可读路由见 `ai/project-map.yml`，验证矩阵见 `ai/test-matrix.yml`，生成文件清单见 `ai/generated-files.yml`（登记为生成输出的文件严禁手改）。

## 上游移植铁律（反巨石柱）

移植上游特性前，先记录来源 commit/PR、原作者、许可证、CCB 冲突与有意分歧，并严格检查存档兼容、稳定 ID、Lua Platform v1、Co-op 会话与桌面/Android 差异。**禁止一次性合并数千行的上游巨石柱文件**：必须先按职责拆分为 `< 800` 行的 `src/domains/` 模块文件并通过 `check_arch_boundaries.py` 与 `check_ui_blocking.py`。

## 提交前检查

- 指定真实人类 GitHub 账号作为 `Responsible human`。
- 分开列出实际执行的命令、平台、结果与未运行项（不得虚报）。
- 填写 `Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs` 与 `Generated reference impact`。
- 确认 diff 中无 `obj-lua/`、无本地构建缓存、无凭据或本机路径。
