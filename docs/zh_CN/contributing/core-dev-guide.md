---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.core-dev-guide
title: 游戏本体核心开发与贡献指南
language: zh_CN
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- src/AGENTS.md
- tests/AGENTS.md
- CMakeLists.txt
- CMakePresets.json
- src/CMakeLists.txt
- tests/CMakeLists.txt
- tests/standalone/CMakeLists.txt
- tools/agent/check_arch_boundaries.py
- tools/agent/check_sim_link_wall.py
- tools/agent/check_ui_blocking.py
- tools/agent/check_include_hygiene.py
- tools/agent/function_metrics.py
- tools/agent/check_refactor_completion.py
- tools/agent/check_docs_impact.py
- tools/agent/check_fast_gate.py
source_symbols:
- WorldRuntime
- ChoiceSpec
- CommandDispatcher
- ccb_headless
- ccb_sim
source_queries:
- CMAKE_CXX_STANDARD 17
- SOFT_TARGET_LINES
source_fingerprint: cc3583eeada4e9eb175487b29744bf6f3e0cc32ce79592dc87d940b8841c9ed8
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4491dcf2da026af716de00bf9a70d295ec2254f1a424f5dd9ccb4b62a35a4d11
prerequisites:
- architecture.overview
depends_on:
- contributing.ai-assisted-development
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- cpp-format
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: governance
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/core-dev-guide/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/core-dev-guide/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/core-dev-guide/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/core-dev-guide/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: src/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/AGENTS.md
- path: tests/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/AGENTS.md
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
- path: tools/agent/check_include_hygiene.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_include_hygiene.py
- path: tools/agent/function_metrics.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/function_metrics.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_refactor_completion.py
- path: tools/agent/check_docs_impact.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_docs_impact.py
- path: tools/agent/check_fast_gate.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_fast_gate.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.core-dev-guide%29%3A+&body=Document+ID%3A+contributing.core-dev-guide%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 游戏本体核心开发与贡献指南

本指南面向参与 **Cataclysm: Cleanwater Bomb（CCB）** 核心引擎开发的贡献者，涵盖主构建工具链（`CMake + Ninja + CMakePresets.json`）、四层架构隔离墙（`L0–L3`）、反巨石与预拆分铁律、三层测试金字塔、快速预提交门禁、`Docs Impact` 以及上游移植规范。

> 新增玩法内容与脚本扩展请统一使用 **Lua Platform v1**（`require("ccb")`）；参见 [Mod 教程](../mods/index.md) 与 [Mod API 字典](../api/lua/v1/overview.md)。

---

## 1. 开发环境与构建工具链

CCB 引擎采用 **C++17**（`CMAKE_CXX_STANDARD 17`）、**SDL3 + SDL3_mixer** 与内置 **Lua 5.4 / `sol2`**（`src/lua/` 与 `src/sol/`）。`SDL2` 已移除，终端 `CURSES` 与 `ImTui` 前端已冻结退役。

- **主构建入口**：`CMake + Ninja + CMakePresets.json` 是本地、无头与 Android 的主构建权威。
  - Linux：`dev-fast`（图形客户端）、`dev-headless`（纯模拟 + `tests/standalone`）、`dev-tests`（`cata_test-tiles`）、`linux-tiles-sounds-x64`（CI 对齐）。
  - macOS / Windows：`macos-dev-fast`、`windows-dev-fast`、`windows-tiles-sounds-x64`（MSYS2）、`windows-tiles-sounds-x64-msvc` / `windows-tiles-sounds-x64-clang-cl`（MSVC + `vcpkg`）。
- **辅助 CI 构建文件**：传统 `Makefile` 仅保留用于既有 Linux/macOS/MSYS2 CI 矩阵（`matrix.yml`）；修改 CMake 源文件列表时，使用 `python3 tools/agent/sync_msvc_vcxproj.py` 同步 Windows MSVC 工程（`msvc-full-features.yml`）。
- **Android**：在 `android/` 目录运行 `./gradlew test`（详见 [Android 指南](../platforms/android.md)）。

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

更多细节参见 [构建概览](../build/overview.md) 与 [验证快速入门](../validation/quickstart.md)。

---

## 2. 四层架构隔离墙（`L0–L3`）

依赖严格单向向下（`L3 -> L2 -> L1 -> L0`，详见 [架构概览](../architecture/overview.md) 与 [设计原则](../architecture/design-principles.md)）：

| 层级 | 目录 | 职责与核心抽象 | 硬性禁止 |
| --- | --- | --- | --- |
| `L0` | `src/core/`、`src/protocol/` | 强句柄、`ChoiceSpec`、`ChoiceAnswer`、`DomainCommand`、`component_schema` | 零游戏全局状态、零 UI、零线程 |
| `L1` | `src/sim/`、`src/domains/*/`、`src/activities/` | `WorldRuntime&`、`ContentDatabase&`、`CommandDispatcher`、`ChoiceSession`、`IScriptHookRegistry`、`component_codec` | 零 `g->`、`get_map()`、`get_avatar()`、零阻塞 UI（`U1=U2=U3=U5=0`）、零 `std::thread`/UI 头文件 |
| `L2` | `src/scripting/`、`src/session/` | Lua Platform v1 `sol2` 绑定、`WorldSession`、回放、MP/Zeus/`dev_bridge` | `domains/` 不得反向 `#include "scripting/..."` |
| `L3` | `src/legacy_frontends/` | 受隔离的 SDL3/ImGui/音频壳（`CURSES`/`ImTui` 已冻结退役） | 严禁把新业务逻辑塞入 `legacy_frontends/` |

### 非阻塞交互与可回放性

- 所有联机与回放可达的模拟路径（`U4_mp_reachable = 0`）**必须**使用可回放的 `ChoiceSpec` / `ChoiceAnswer` 与 `CommandDispatcher`（`CommandResult::need_choice`）。
- 遗留单人复杂菜单（`ccb::sim::prompts::*`）仅作为在 `ai/refactor/ratchet.json` 中单调递减的过渡桥，禁止新增调用。

### 文件、函数与反巨石红线

1. **`src/` 根目录冻结（`S1 <= 5`）**：禁止向 `src/` 根目录新增玩法、UI 或 Lua 源码文件。
2. **文件与函数上限**：模块化 `.cpp <= 800` 行（建议 `300–600`）、`.h <= 600` 行；单函数 `<= 120` 行、嵌套深度 `<= 4`。
3. **预拆分铁律**：修改超过 `650` 行的 `.cpp` 或超过 `90` 行的函数前，**必须先**拆分高内聚子职责到 helper 或新 `<domain>_*.cpp` 文件。
4. **组合优于头文件膨胀**：禁止向 `character.h`、`item.h`、`map.h`、`vehicle.h`、`npc.h` 堆砌新方法；`class avatar` 已退役（`T1=T2=0`），玩家会话状态放在 `PlayerSessionState`。
5. **格式检查**：C++17 代码按 **AStyle 3.1** 格式化：

```sh
# validation: cpp-format
make astyle-check
```

---

## 3. 三层快速测试金字塔（`ai/test-matrix.yml`）

按“先窄后宽、由快到慢”选择验证层级（详见 [测试策略](../validation/testing.md) 与 [存档子系统](../cpp/save.md)）：

1. **Tier 1 — `tests/standalone/`（`< 3s`，零游戏数据加载）**：纯 `L0`/`L1` 逻辑、`ChoiceSpec`、`component_codec`、`sim_link_probe`。
2. **Tier 2 — `ccb_headless` 与 `.lua` 测试（Lua 改动 `0s` C++ 重编）**：`--seed` / `--turns` / `--verify-only`、回放脚本 `tests/headless_cli_test.py`、`CATA_TEST_SUITE=lua`。
3. **Tier 3 — `cata_test` / `cata_test-tiles`**：仅限核心跨域集成探针与存档往返（单测试文件 `<= 600` 行；禁止脆弱的 ASCII 空白排版断言）。

---

## 4. 快速预提交门禁（Fast Pre-Commit Gates）

提交前运行以下门禁（全部位于 `tools/agent/`）：

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

其他常用定向门禁：

- `python3 tools/agent/check_fast_gate.py` — 仅针对改动文件的 `<3s` 模块化快检。
- `python3 tools/agent/check_sim_link_wall.py --link-probe` — 验证 `ccb_sim` 零前端符号泄漏（`B0 = 0`）。
- `python3 tools/agent/check_docs_impact.py --changed-file <path>` — 校验 `ai/docs-impact.yml` 分级文档影响要求。
- `python3 tools/agent/sync_msvc_vcxproj.py --check` — 校验 MSVC `.vcxproj` 与 CMake 源文件同步。

> **禁区路径**：严禁扫描、读取、索引、修改、暂存、提交 `obj-lua/` 或 `tests/obj-lua/`。

---

## 5. `Docs Impact` 与上游移植规范

### `Docs Impact`（`ai/docs-impact.yml`）

每个 PR 必须填写模板中的四个字段：

- `Documentation impact`
- `Related CCB-Docs PR`
- `Affected documentation IDs`
- `Generated reference impact`

`required` 路径映射禁止填写 `None`、`N/A` 或 `TBD`。日常说明性文档维护在 `CCB-Docs`（参见 [文档政策](documentation-policy.md)），**不要**在主仓 `doc/` 下新增说明散文（仅 `doc/cataclysm-tiles.6` 与 `doc/CHANGELOG_GUIDELINES.md` 保持活跃）。

### 上游移植规范（`CDDA` / `CBN`）

- **禁止整块合并数千行上游巨石文件**：必须先拆分为 `< 800L` 领域模块。
- **剥离不兼容依赖**：移除 `g->`、`get_map()`、`avatar`、阻塞 `uilist`/`popup` 与 EOC 钩子，改用 `WorldRuntime&`、`ChoiceSpec` 与 `Lua Platform v1`。
- **保留归属与溯源**：保留原作者署名（Git author 或 `Co-authored-by`），并在 PR 中记录来源仓库、精确 commit 范围、许可证与 CCB 有意分歧。

### 提交前核对

1. 从 `master` 切出原子分支，无手改生成文件（见 `ai/generated-files.yml`）。
2. 指定真实人类 `Responsible human`（见 [Responsible human 政策](responsible-human.md)）。
3. 若修改了可翻译文案，遵循 [本地化与 Crowdin 指南](localization.md) 中的 PR 规则。
4. 仅报告实际运行过的命令、退出码与未运行范围。
