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
source_fingerprint: 30bed79b9bb9ec047a4bbc65de72cc09da96366261198d1ce715fe191cd00edc
authority: build-config
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7d6e5a8e85f8b6eedc9742f498cb3ba56279b9f97b238a117de78332cbdc1651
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_refactor_completion.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.testing%29%3A+&body=Document+ID%3A+validation.testing%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 三层测试金字塔与验证策略

CCB 采用**三层快速测试金字塔 + 静态架构门禁**验证系统正确性，核心目标是把绝大多数日常回归收敛在秒级、低内存的隔离测试中，而把昂贵的全游戏链接测试限制在真正的跨层集成探针上。

---

## 1. 三层测试金字塔（3-Tier Testing Pyramid）

```mermaid
flowchart BT
    T1["Tier 1: tests/standalone/ (< 3s, < 50 MB RAM, 31 个纯 L0/L1 CTest + sim_link_probe)"] --> T2
    T2["Tier 2: ccb_headless 确定性种子重放 & Lua Platform v1 契约/Mod 检查 (Lua 改动 0s C++ 重编)"] --> T3
    T3["Tier 3: cata_test / cata_test-tiles 核心集成回归 (CATA_TEST_SUITE=lua|focused|all)"]
```

### Tier 1：纯 L0/L1 独立单元测试（`tests/standalone/`）

- **定位**：测试 `src/core/`、`src/protocol/`、`src/sim/` 核心原语、非阻塞 `ChoiceSpec`/`CommandDispatcher`、双世界 `WorldRuntime` 隔离、声明式 `component_codec`、`TurnScheduler` 与链接墙探针（`sim_link_probe_test`）。
- **优势**：仅编译最小源集，不链接 SDL3、ImGui、curses 或 Lua；配置加运行通常 **`< 3s`、内存 `< 50 MB`**，并可独立开启 `-fsanitize=address,undefined` 检测内存错误。
- **扩展选项**：传入 `-DCCB_STANDALONE_FULL_SIM_PROBE=ON` 可额外编译 `sim_full_link_probe` 检查全部 `domains/` + `activities/` 的零前端链接性。

### Tier 2：`ccb_headless` 确定性重放与 Lua Platform v1 契约

- **定位**：验证完整世界装配、多回合推进、双世界一致性与 Mod 脚本运行时行为，同时**不依赖任何图形窗口或终端 UI**。
- **典型入口**：
  - 确定性种子步进：`./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb_run`（比较两次运行输出的 `calendar_turn` 与 `pos` 是否比特级一致）；
  - 启动与 Mod 校验：`./ccb_headless --verify-only` 或 `cataclysm-tiles --check-mods`；
  - Lua 静态契约与 Mod SDK：`python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` 与 `python3 tools/lua_api/mod_sdk.py check <mod_dir>`（修改 `.lua` 行为时 **`0s` C++ 重编**）。

### Tier 3：Catch2 核心集成测试（`cata_test` / `cata_test-tiles`）

- **定位**：需要完整静态数据加载、全领域交互或图形/存档集成的回归测试。
- **聚焦原则**：使用 `-DCATA_TEST_SUITE=lua`（仅编译 `tests/lua_platform*.cpp`）或 `-DCATA_TEST_SUITE=focused -DCATA_TEST_FILES=<file>.cpp`，并始终显式指定 tag 过滤器（如 `"[playable_mvp]"`、`"[refactor_safety]"`）与 `--rng-seed`。

---

## 2. 静态架构与反巨石门禁（`tools/agent/`）

每次修改 `src/` 代码边界或公共契约时，应先运行秒级静态门禁（禁止扫描 `obj-lua/`）：

| 门禁脚本 | 检查内容 |
| --- | --- |
| `check_arch_boundaries.py --check --strict-target` | 四层单向包含、`<= 800L` 软上限 / `<= 1000L` 硬上限、根目录冻结 `<= 5` 文件、禁止 `g->`/`get_map()`/`avatar` |
| `check_ui_blocking.py --check` | 核心/领域/活动代码 `U1=U2=U3=U5=0`（禁止未登记阻塞弹窗）、全局 5 处 `ui_prompt_hook` 挂点 |
| `check_sim_link_wall.py` | `ccb_sim` 对象存档对 `legacy_frontends` 及 SDL/ImGui/curses 符号未解析引用 `B0 = 0` |
| `check_include_hygiene.py` | 头文件包含卫生与冗余头检查 |
| `check_refactor_completion.py --wp` | 全仓指标棘轮（globals、headers、function lines、link wall、Lua coverage） |

---

## 3. 验证命令参考

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'

# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp

# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure

# validation: json-load
python3 tools/json_api/generate_contracts.py --check

# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 4. 回归测试编写原则

- **断言高信号契约**：断言可观察世界状态、返回值、`WorldMutationLog` 事件或 `ChoiceSpec` 字段；严禁编写脆弱的 UI 字符空格/行数排版测试。
- **确定性与可复现**：显式传入 `SeededRandomSource` 或 `--rng-seed`，失败时保留 filter、seed 与 `debug.log`。
- **单文件上限**：单个测试文件保持 `<= 600` 行，新增案例优先并入对应领域测试文件。

继续阅读[验证快速入门](quickstart.md)与[调试与故障定位](debugging.md)。
