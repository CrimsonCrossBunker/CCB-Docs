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
translation_source_fingerprint: 7f57ccbd011e9e00cbbe9404b0b82ae139f29d69c629cc5a553f2844f5d98fd0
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

# 游戏本体核心开发指南

准备改 **Cataclysm: Cleanwater Bomb（CCB）** 的 C++ 引擎代码？这页用大白话讲清四件事：**怎么编、代码该放哪一层、为什么有这些体积/弹窗红线、提交前跑哪几条检查**。

> 如果只是新增物品、怪物、法术或剧情，请用 **Lua Platform v1**（`require("ccb")`），不用改 C++！去 [Mod 教程](../mods/index.md) 开始。

---

## 1. 一分钟编译与工具链

CCB 使用 **C++17**、**SDL3 + SDL3_mixer** 和内置 **Lua 5.4 / `sol2`**。旧版 SDL2 已移除，纯终端 `CURSES` / `ImTui` 已停止维护。

- **主构建入口**：`CMake + Ninja + CMakePresets.json`。
  - Linux：`dev-fast`（带画面）、`dev-headless`（纯模拟 + 独立单测）、`dev-tests`（集成测试）、`linux-tiles-sounds-x64`（对齐 CI）。
  - macOS / Windows：`macos-dev-fast`、`windows-dev-fast`、`windows-tiles-sounds-x64`、`windows-tiles-sounds-x64-msvc` / `clang-cl`。
- **兼容 CI 文件**：传统 `Makefile` 只留给既有 CI 矩阵（`matrix.yml`）；改了 CMake 源文件列表后跑 `python3 tools/agent/sync_msvc_vcxproj.py` 同步 MSVC 工程。
- **Android**：在 `android/` 跑 `./gradlew test`（详见 [Android 指南](../platforms/android.md)）。

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

---

## 2. 四层代码墙：为什么这么分？

依赖**只能从上往下指**（`L3 → L2 → L1 → L0`）。简单记住：越往底层越纯净，这样无头服务器和单元测试才能不连图形库就能编过、跑得飞快。

| 层级 | 目录 | 放什么代码 | 违反了会怎样 |
| --- | --- | --- | --- |
| `L0` | `src/core/`、`src/protocol/` | 强句柄、`ChoiceSpec`、`DomainCommand`、数据结构协议 | 连了全局状态或 UI 会把全仓拉脏，单测跑不起来 |
| `L1` | `src/sim/`、`src/domains/*/`、`src/activities/` | 游戏规则（显式传 `WorldRuntime&`、`ContentDatabase&`、钩子接口） | 写了 `g->`、`get_map()`、`get_avatar()`、阻塞弹窗 `uilist`/`popup` 或 `std::thread`，无头版和门禁会直接报错 |
| `L2` | `src/scripting/`、`src/session/` | Lua 绑定、`WorldSession`、回放、联机桥接 | 领域层不能反向 `#include "scripting/..."`，否则规则层绑死 Lua |
| `L3` | `src/legacy_frontends/` | 受隔离的 SDL3/ImGui/音频外壳 | 别往这里塞新玩法逻辑，否则后续替换 UI 拆不动 |

### 为什么不能在模拟层直接弹窗？

联机和回放路径**必须**返回可回放的 `ChoiceSpec` / `ChoiceAnswer`（经 `CommandDispatcher` 返回 `need_choice`）。如果直接调阻塞的 `uilist` 或 `popup`，无头模式和回放会直接卡死。旧单人菜单桥（`ccb::sim::prompts::*`）只减不增，不要新增调用。

---

## 3. 写小文件、先拆分再改

| 约束 | 原因 | 正确做法 |
| --- | --- | --- |
| **`src/` 根目录不再加新文件** | 避免回到以前几百个文件堆在根目录的混乱状态 | 新代码放进 `src/domains/<domain>/`、`src/sim/` 或 `src/activities/` |
| **`.cpp <= 800` 行、`.h <= 600` 行、函数 `<= 120` 行、嵌套 `<= 4`** | 大文件和大函数极难审查，也容易引发合并冲突 | 改超过 `650` 行的 `.cpp` 或 `90` 行的函数前，**先拆分**再加新逻辑 |
| **别往大头文件塞新方法** | `character.h`、`item.h`、`map.h` 等一改就全仓重编 | 用组合和独立 helper；`class avatar` 已移除，玩家会话态放 `PlayerSessionState` |

格式化使用 **AStyle 3.1**：

```sh
# validation: cpp-format
make astyle-check
```

---

## 4. 三层测试金字塔

按“由快到慢”挑验证方式：

1. **第 1 层 — `tests/standalone/`**（`< 3` 秒，零游戏数据）：测纯基础协议、编解码和模拟层链接边界。
2. **第 2 层 — `ccb_headless` 与 `.lua` 测试**（改 Lua **0 秒重编**）：固定种子自动跑回合、回放脚本（`tests/headless_cli_test.py`）和 `CATA_TEST_SUITE=lua`。
3. **第 3 层 — `cata_test` / `cata_test-tiles`**：只放关键跨系统集成和存档往返（单测试文件 `<= 600` 行，别写脆弱的空格排版断言）。

---

## 5. 提交前必跑的快速门禁

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

按需补充下面几条定向检查：

- `python3 tools/agent/check_fast_gate.py` — 只检查你改过的文件（不到 3 秒）。
- `python3 tools/agent/check_sim_link_wall.py --link-probe` — 检查纯模拟库有没有不小心依赖界面库。
- `python3 tools/agent/check_docs_impact.py --changed-file <path>` — 检查改动的路径要不要同步更新文档。
- `python3 tools/agent/sync_msvc_vcxproj.py --check` — 检查 Windows MSVC 工程文件是否和 CMake 同步。

> **绝对禁区**：永远不要扫描、读取、修改或提交 `obj-lua/` 与 `tests/obj-lua/`。

<details>
<summary>CI 日志对照：门禁脚本里的缩写指标是什么意思？</summary>

- `U1=U2=U3=U5=0`：模拟层、领域层与 Activity 中阻塞式弹窗数量必须为 0。
- `U4_mp_reachable = 0`：联机/回放可达路径上的阻塞式交互必须为 0。
- `S1 <= 5`：`src/` 根目录冻结，不再新增源码文件。
- `T1=T2=0`：`class avatar` 单例引用已清零。
- `B0 = 0`：`ccb_sim` 零前端/UI 未解析符号泄漏。
- `SOFT_TARGET_LINES`：建议拆分前的文件/函数软目标阈值。

</details>

---

## 6. 文档影响与上游（CDDA / CBN）移植

- **文档影响字段**：PR 模板必须填 `Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs` 与 `Generated reference impact`；如果改了 `ai/docs-impact.yml` 要求的路径，不要填 `None`/`N/A`/`TBD`。说明性散文写在 `CCB-Docs`，**不要**写进主仓 `doc/`（主仓只保留 `doc/cataclysm-tiles.6` 和 `doc/CHANGELOG_GUIDELINES.md`）。
- **移植上游特性**：禁止整块合并几千行的上游大文件；先拆成 `< 800` 行领域模块，去掉 `g->`、`get_map()`、`avatar`、阻塞弹窗和 EOC 钩子，保留原作者署名、来源 commit 范围、许可证与有意分歧说明。
- **提交前最后一眼**：确认没手改生成文件（见 `ai/generated-files.yml`）、填了真实 `Responsible human`、改了可翻译文本遵守 [本地化规则](localization.md)，并只汇报实际跑过的命令和退出码。
