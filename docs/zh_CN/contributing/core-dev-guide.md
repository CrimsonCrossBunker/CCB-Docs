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
source_symbols:
- WorldRuntime
- ChoiceSpec
- CommandDispatcher
- ccb_headless
- ccb_sim
source_queries:
- CMAKE_CXX_STANDARD 17
- SOFT_TARGET_LINES
source_fingerprint: 9c9e60678643d9e21477dee863bd8154e409a51e2b09d119893eb11aa8080d7c
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c655c3bb4dd346e09fd128b488c04ac74a33a3af3dd72609cb1378791fe527b5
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: src/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/AGENTS.md
- path: tests/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/AGENTS.md
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakeLists.txt
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
- path: tools/agent/check_include_hygiene.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_include_hygiene.py
- path: tools/agent/function_metrics.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/function_metrics.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_refactor_completion.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.core-dev-guide%29%3A+&body=Document+ID%3A+contributing.core-dev-guide%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 游戏本体核心开发与贡献指南

本指南面向参与 **Cataclysm: Cleanwater Bomb (CCB)** 核心引擎开发的贡献者，涵盖现代 `CMake + Ninja + CMakePresets.json` 工具链、四层解耦架构、反巨石编程纪律、三层快速测试金字塔、`tools/agent/` 门禁及 PR 提交流程。

> 新内容与脚本扩展请优先使用 **Lua Platform v1**（`require("ccb")`）；参见 [Lua Platform v1 入门](../api/lua/v1/overview.md) 与 [AI 辅助开发](ai-assisted-development.md)。

---

## 1. 全平台开发环境准备

现代 CCB 引擎使用 **C++17**（`CMAKE_CXX_STANDARD 17`）、**SDL3 + SDL3_mixer** 与内置 **Lua 5.4 / `sol2`**（`src/lua/` 与 `src/sol/`），旧版 `SDL2` 已移除，`CURSES` 与 `ImTui` 后端已冻结退役。

- **Linux（Ubuntu / Debian / Arch）**：安装 `cmake`（>= 3.20）、`ninja-build`、GCC/Clang C++17 工具链、Python 3、`gettext`、`zlib`、`astyle`（CI 固定使用 **Artistic Style Version 3.1**）以及 SDL3 开发包（`SDL3`、`SDL3_image`、`SDL3_ttf`、`SDL3_mixer`；也可直接使用 `linux-tiles-sounds-x64-vcpkg` 预设由 `vcpkg` 自动拉取）。
- **Windows（MSYS2 MinGW64 / MSVC + Visual Studio 2022）**：使用 `CMakePresets.json` 内置的 `windows-tiles-sounds-x64`（Ninja Multi-Config）、`windows-tiles-sounds-x64-msvc` 或 `windows-tiles-sounds-x64-clang-cl` 预设，并配合 `msvc-full-features/` 下的 `vcpkg` 清单构建。
- **Android（Gradle & NDK）**：进入 `android/` 目录执行 `./gradlew test` 与 `./gradlew assembleDebug`（详见 [Android 构建指南](../platforms/android.md)）。

---

## 2. 唯一构建权威：`CMake + Ninja + CMakePresets.json`

`CMakePresets.json` 与 `CMakeLists.txt` 是 CCB 唯一权威构建配置（旧 `Makefile` 与 `.vcxproj` 处于退役路径，不得新增分叉构建参数）。更多平台细节见 [构建概览](../build/overview.md) 与 [快速验证](../validation/quickstart.md)。

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset linux-tiles-sounds-x64
```

构建核心目标：

```sh
# 1. SDL3 图形主程序与零 UI 纯模拟无头二进制
cmake --build --preset linux-tiles-sounds-x64 --target cataclysm-tiles ccb_headless --parallel

# 2. 独立构建纯 L0/L1 模拟库与无 UI 确定性二进制（TILES=OFF, CURSES=OFF, HEADLESS=OFF）
cmake -B out/build/pure-sim -G Ninja -DTILES=OFF -DCURSES=OFF -DHEADLESS=OFF -DTESTS=OFF
cmake --build out/build/pure-sim --target ccb_sim ccb_headless --parallel
```

---

## 3. 四层解耦架构与反巨石编码铁律

CCB `src/` 实行严格的四层单向依赖墙（`L3 -> L2 -> L1 -> L0`，详见 [架构概览](../architecture/overview.md) 与 [设计原则](../architecture/design-principles.md)）：

| 层级 | 目录 | 职责与核心抽象 | 禁止事项 |
| --- | --- | --- | --- |
| `L0` | `src/core/`、`src/protocol/` | 强句柄（`entity_ref`、`actor_handle`）、`ChoiceSpec`、`ChoiceAnswer`、`DomainCommand`、`component_schema` | 零游戏全局对象、零 UI、零线程 |
| `L1` | `src/sim/`、`src/domains/*/`、`src/activities/` | `WorldRuntime&`、`ContentDatabase&`、`CommandDispatcher`、`ChoiceSession`、`IScriptHookRegistry`、`component_codec` | 零 `g->`、`get_map()`、`get_avatar()`、零阻塞 UI（`U1=U2=U3=U5=0`）、零 `std::thread` |
| `L2` | `src/scripting/`、`src/session/` | Lua Platform v1 `sol2` 绑定、`WorldSession`、输入回放、MP/Zeus/`dev_bridge` | `domains/` 不得反向 `#include "scripting/..."` |
| `L3` | `src/legacy_frontends/` | 受隔离的旧 SDL3/ImGui/音频壳（`CURSES`/`ImTui` 冻结退役） | 严禁新业务逻辑写入 `legacy_frontends/` |

### 代码体量与防巨石刚性红线

1. **`src/` 根目录冻结（`S1 <= 5`）**：根目录仅保留受追踪的入口与共享文件（`main.cpp`、`version.cpp`、`item.h`、`prefix.h.in`、`resource.rc`、`lang_stats.inc`、`version.cmake`；`version.h`/`prefix.h` 为构建期生成），严禁向 `src/` 根目录新增任何玩法、UI 或 Lua 文件。
2. **文件与函数尺寸上限**：模块化 `.cpp <= 800` 行（建议 `300–600` 行）、`.h <= 600` 行；单函数体 `<= 120` 行且控制流嵌套深度 `<= 4`（优先使用早返回与小 helper 拆分）。
3. **预拆分铁律（Pre-Split Iron Law）**：凡修改超过 `650` 行的 `.cpp` 文件或超过 `90` 行的函数，**必须先将高内聚子职责拆分为独立 helper 或新 `<domain>_*.cpp` 领域文件，然后再添加新分支**。
4. **组合优于头文件膨胀**：禁止向 `character.h`、`item.h`、`map.h`、`vehicle.h`、`npc.h` 堆砌新方法与跨模块 `#include`（受 `H1` 与 `T3_item_methods` 监控）。
   - `class avatar` 已退役（`T1=T2=0`）：角色逻辑保持同构，玩家会话状态放在 `PlayerSessionState`（`src/domains/character/player_session_state.h`），控制权路由放在 `player_control_registry`。
   - 序列化统一采用版本化声明式 `component_schema` / `component_codec`（`src/sim/world/component_codec.h`），同时覆盖存档、联机同步、Zeus 与蓝图。
   - `L0–L2` 中严禁新增可变 `static` 或 `thread_local` 全局状态，全部世界状态归属 `WorldRuntime`。
5. **非阻塞选择与风格检查**：`L0`/`L1` 一律通过 `ChoiceSession` 发出 `ChoiceSpec`，由 `CommandDispatcher` 返回 `CommandResult::need_choice` 并在收到 `ChoiceAnswer` 后恢复执行。C++ 代码采用 **C++17** 并以 **AStyle 3.1** 格式化：

```sh
# validation: cpp-format
make astyle-check
```

---

## 4. 三层快速测试金字塔与调试

修改代码后，按“由快到慢、先窄后宽”原则选择测试层级（详见 [测试策略](../validation/testing.md) 与 [调试指南](../validation/debugging.md)）：

1. **Tier 1 — `tests/standalone/`（`< 3s`，零游戏数据加载）**：
   覆盖纯 `L0`/`L1` 协议、编解码、`CommandDispatcher`、`ChoiceSession` 与 `sim_link_probe`。所有新纯逻辑或协议测试优先放入此处：
   ```sh
   cmake -S tests/standalone -B out/standalone
   cmake --build out/standalone --parallel
   ctest --test-dir out/standalone --output-on-failure
   ```
2. **Tier 2 — `ccb_headless` 与 `.lua` 契约测试（Lua 改动 `0s` 重编）**：
   使用 `ccb_headless` 跑确定性种子推演与内容验证，或以 `CATA_TEST_SUITE=lua` 验证 Lua Platform v1 脚本（参见 [存档兼容](../compatibility/save.md)）：
   ```sh
   ./out/build/pure-sim/src/ccb_headless --seed 20261207 --turns 10 --verify-only
   python3 tests/headless_cli_test.py --binary <headless_bin> --basepath .
   ```
3. **Tier 3 — `cata_test` / `cata_test-tiles`（Catch2 核心集成探针）**：
   仅用于跨域与存档往返集成测试；迭代期使用 `-DCATA_TEST_SUITE=focused -DCATA_TEST_FILES=<file>.cpp`，并优先把新 `TEST_CASE` 追加到既有领域 `*_test.cpp`（单测试文件 `<= 600` 行，禁止编写脆弱的 UI 空白排版或固定列宽断言）。

---

## 5. 开发决策树与上游移植规则

- **新增玩法 / 内容 / 脚本**：走 **Lua Platform v1**（`require("ccb")`，`*.data.lua` + `main.lua`），禁止 `effect_on_condition` (EOC) 或 `game.*`。
- **新增或修改引擎机制**：先查 `ai/project-map.yml` 与 [项目地图](../architecture/project-map.md)，严格遵守四层依赖、预拆分铁律与组合模式。
- **从上游（CDDA / CBN）移植特性**：参见 [上游同步说明](../maintenance/upstream-sync.md)。**严禁整块合入数千行巨石变更**；必须先拆分为 `< 800L` 领域文件，剥离 `g->` / `avatar` / 阻塞 `uilist` / EOC 依赖，改写为 `WorldRuntime&`、`ChoiceSpec` 与 Lua Platform v1，并保留原始作者署名与上游 commit 范围。

---

## 6. `tools/agent/` 自动化门禁与 PR 提交

提交前运行与改动范围匹配的 `tools/agent/` 检查（详见 [AI 辅助开发](ai-assisted-development.md)）：

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_include_hygiene.py --manifest-only
python3 tools/agent/check_sim_link_wall.py --link-probe
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

### Pull Request 检查清单

1. 从 `master` 拉取特性分支，保持原子提交；严禁扫描、读取或提交 `obj-lua/` 与 `tests/obj-lua/`。
2. 明确填写 **Responsible human**（真实人类 GitHub 账号；参见 [Responsible human 政策](responsible-human.md)）。
3. 完整填写 `Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs` 与 `Generated reference impact` 字段（由 `tools/agent/check_docs_impact.py` 按 `ai/docs-impact.yml` 校验；文档采用 [CCB-Docs 单向同步政策](documentation-policy.md)，不在主仓库 `doc/` 新增说明散文）。
4. 仅报告实际运行过的命令、工具链与验证作用域。
