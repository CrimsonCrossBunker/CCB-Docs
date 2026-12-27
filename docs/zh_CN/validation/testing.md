---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: validation.testing
title: 三层测试金字塔与验证策略
language: zh_CN
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/test-matrix.yml
- tests/CMakeLists.txt
- tests/standalone/CMakeLists.txt
- src/session/headless_main.cpp
- tools/agent/check_arch_boundaries.py
- tools/agent/check_ui_blocking.py
- tools/agent/check_sim_link_wall.py
- tools/agent/check_refactor_completion.py
source_symbols:
- sim_link_probe_test
- CATA_TEST_SUITE
source_queries:
- 'kind: test_matrix'
source_fingerprint: eb23fd46ec44a906e322f3fc1fda58a40edc347e566455370124eb20e651b6b3
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 82312a0e0feb77b6b853477f0779e8a49b0c2b7b61016367f5684982ecc5aded
prerequisites:
- validation.quickstart
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
- cpp-format
- cpp-tests
- json-load
- lua-contract
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: testing
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/validation/testing/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/validation/testing/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/testing/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/validation/testing/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_refactor_completion.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.testing%29%3A+&body=Document+ID%3A+validation.testing%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 三层测试金字塔：怎么用最快的速度守住质量

CCB 把测试分成**三层由小到大的金字塔**，再加上一组几秒跑完的静态检查。这样做的好处很直接：90% 的小改动都能在几秒内验证完，不用每次动辄等待全游戏重编和漫长集成测试。

## 1. 一眼看懂三层怎么分工

```mermaid
flowchart BT
    T1["第 1 层: tests/standalone (3 秒内, 37 个独立测试)"] --> T2
    T2["第 2 层: ccb_headless 无头模拟 & Lua 自动化检查 (改 Lua 零重编)"] --> T3
    T3["第 3 层: cata_test-tiles 核心集成测试 (按标签筛选)"]
```

### 第 1 层：纯逻辑独立测试（`tests/standalone/`）

- **测什么**：基础类型、命令协议、非阻塞选择框（`ChoiceSpec`）、双世界隔离、存档编解码、回合调度器，以及模拟层链接隔离检查（`sim_link_probe`）。
- **为什么快**：完全不链接 SDL3、ImGui、终端界面或 Lua；37 个测试项通常 **不到 3 秒、内存不到 50 MB** 就能跑完，还可以单独打开内存错误检测器（ASan/UBSan）。
- **全量隔离检查**：加上 `-DCCB_STANDALONE_FULL_SIM_PROBE=ON` 后，还会编出 `sim_full_link_probe`，确保整个 `domains/` 和 `activities/` 都没有误连界面库。

### 第 2 层：无头模拟与 Lua 检查（`ccb_headless`）

- **测什么**：完整世界加载、多回合推进、固定种子复现，以及 Lua Mod 和平台脚本接口，全程不弹任何窗口。
- **常用命令**：
  - 跑固定种子和回合数：`./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb_run`（比较两次输出的回合号和坐标是否完全一致）；
  - 快速检查启动和 Mod：`./ccb_headless --verify-only` 或 `./ccb_headless --check-mods <mod名>`；
  - 静态检查 Mod：用 `python3 tools/lua_api/mod_sdk.py check <mod目录>`，改 `.lua` 文件完全不需要重编 C++。

### 第 3 层：全引擎集成测试（`cata_test` / `cata_test-tiles`）

- **测什么**：必须加载完整游戏数据、跨多个子系统联动或涉及存档/图形接口的回归测试。
- **怎么缩小范围**：配合 `-DCATA_TEST_SUITE=lua`（只编 Lua 测试）或 `-DCATA_TEST_SUITE=focused -DCATA_TEST_FILES=<文件名>.cpp`，再加 Catch2 标签（如 `"[playable_mvp]"`）和 `--rng-seed`，避免每次全量跑。

## 2. 静态结构与隔离检查（几秒跑完）

改了 `src/` 的头文件、分层位置或弹窗代码时，先用下面这几条静态脚本把明显违规拦在编译前（注意：脚本与日常排查均禁止扫描 `obj-lua/`）：

| 检查脚本 | 它在防什么问题 |
| --- | --- |
| `check_arch_boundaries.py --check --strict-target` | 防止低层反过来依赖高层；限制单文件不超过 800 行软目标 / 1000 行硬上限；防止 `src/` 根目录继续堆新文件；禁止在模拟层写死全局 `g->` / `get_map()` / `avatar` |
| `check_ui_blocking.py --check` | 防止模拟层直接弹出阻塞式窗口（联机和回放路径必须走可回放的 `ChoiceSpec`）；检查受控提示挂点数量 |
| `check_sim_link_wall.py` | 防止纯模拟静态库 `ccb_sim` 偷偷引用图形库、ImGui、终端库或旧前端符号 |
| `check_include_hygiene.py` | 检查头文件是否干净、有没有多余包含 |
| `check_refactor_completion.py --wp` | 对比仓库历史基线，确保全局变量、超长函数和依赖越界只降不升 |

<details>
<summary>给维护者：静态门禁对应的内部指标代号说明</summary>

- `check_ui_blocking.py` 维护模拟层未登记阻塞弹窗清零（`U1=U2=U3=U5=0`）与联机可达路径清零（`U4_mp_reachable=0`）。
- `check_sim_link_wall.py` 守护 `ccb_sim` 零前端未解析符号泄漏（`B0=0`）。
- `check_arch_boundaries.py` 约束 `src/` 根目录冻结配额（`S1 <= 5`）及禁用 `avatar` 单例（`T1=T2=0`）。

</details>

## 3. 分场景直接复制运行

### 场景 A：检查元数据与工具脚本

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

### 场景 B：检查架构边界、弹窗与基线棘轮

```sh
# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
```

### 场景 C：构建并跑第 1 层独立测试

```sh
# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure
```

### 场景 D：核对 JSON 注册清单

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

### 场景 E：全面检查 Lua 平台接口声明与构建规则

```sh
# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 4. 写新测试时注意什么

- **断言结果，不断言排版**：检查游戏世界状态、返回值、变更日志或 `ChoiceSpec` 字段；不要写死容易碎掉的界面空格和换行排版。
- **确保可复现**：显式传入固定种子（`SeededRandomSource` 或 `--rng-seed`），不要依赖“恰好这台电脑跑得过”。
- **把慢测试往上推**：纯逻辑放第 1 层，不要为了测一个算术或协议规则去拉起整个游戏世界。

## 5. 按需加跑额外检查

- 改了 `CMakePresets.json` 或跨平台构建脚本：运行 `cmake --list-presets` 并按受影响平台复测（见[平台矩阵](../platforms/matrix.md)）。
- 改了 `android/`：进入 `android/` 运行 `./gradlew test` 与（配置好 SDK/NDK 时）`./gradlew assembleDebug`。
- 改了多端界面或图形后端：分别在桌面 SDL3 和受影响端核对窗口缩放、输入焦点与文字显示。
- 报告结果时必须把“跑过的”和“没跑的”分开写清。

遇错排查见[调试与故障定位](debugging.md)。
