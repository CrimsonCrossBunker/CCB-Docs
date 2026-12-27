---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: validation.quickstart
title: 验证快速入门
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
- CMakePresets.json
- tests/standalone/CMakeLists.txt
- src/session/headless_main.cpp
- android/gradlew
source_symbols:
- sim_link_probe_test
- ccb_headless
source_queries:
- 'kind: test_matrix'
source_fingerprint: 3252ed11899a73fecefd4e215995391df3010ff1ed9950e6dabdd676286cb105
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ddf93a917a0f644b86864fefff3998cf0d32dc4c75c1f68bda786b85076ae284
prerequisites:
- architecture.project-map
depends_on:
- validation.testing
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
risk_group: build
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/validation/quickstart/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/validation/quickstart/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/quickstart/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/validation/quickstart/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
- path: android/gradlew
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/gradlew
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.quickstart%29%3A+&body=Document+ID%3A+validation.quickstart%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 验证快速入门：改了哪里，就跑哪条检查

不用每次改一行代码都重编整个游戏。按“**先快后慢、改哪测哪**”的原则，选下面最贴合你改动的那一组命令即可。所有验证入口都以主仓库的 `CMakePresets.json`、`ai/test-matrix.yml`、`tools/agent/` 和 `tools/lua_api/` 为准。

## 1. 一张表选对最小检查

| 你改了什么 | 先跑哪条检查 | 大约耗时与作用 |
| --- | --- | --- |
| 文档路由、元数据或脚本工具 | `check_project_metadata.py` 与 `tools/agent` 单测 | 几秒内完成，检查元数据是否一致 |
| 头文件、分层边界或弹窗代码 | `check_arch_boundaries.py`、`check_ui_blocking.py` | 不到 3 秒，防止模拟层误用界面代码 |
| 纯核心规则与协议（L0/L1） | 第 1 层独立测试 `tests/standalone/` | 不到 3 秒、内存不到 50 MB，不连图形库 |
| Lua Mod 或无头模拟行为 | `ccb_headless --seed 424242 --turns 20` 与 `mod_sdk.py check` | 改 `.lua` **零秒** C++ 重编 |
| Lua Platform v1 公共声明 | `tools/lua_api` 自动化测试 | 不到 5 秒，核对声明、清单与构建规则 |
| 底层 JSON 配置清单 | `tools/json_api/generate_contracts.py --check` | 检查静态定义与 Schema 是否一致 |
| 跨模块全引擎集成行为 | 第 3 层 `cata_test-tiles "<测试标签>"` | 按需筛选运行，记得传 `--rng-seed` |

## 2. 按改动类型复制命令

### 改了项目元数据或工具脚本

检查项目索引、路由规则和工具自身的单元测试：

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

### 改了 C++ 分层边界或界面调用

确保模拟层没有反向引用图形界面，也没有偷偷加入阻塞式弹窗：

```sh
# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
```

### 改了纯逻辑或协议代码（最快测试层）

只编最小源集并运行 37 个独立测试项，不需要装 SDL3 或等主程序链接：

```sh
# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure
```

### 改了底层 JSON 注册清单

确认生成出来的清单文件与 Schema 没有漂移：

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

### 改了 Lua 平台接口或 `.d.lua` 声明

批量跑一遍 Lua 接口声明、原生清单和构建检查脚本：

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 3. 提交 PR 时怎么写验证记录

如实分条写清楚下面 5 件事即可，**没跑过的平台一定要老实注明原因**（不要拿 Linux 通过代替 Windows 或 Android）：

1. 实际运行过的完整命令和使用的 CMake 预设；
2. 跑了哪一层测试、用了什么筛选条件和随机种子（`--seed` / `--rng-seed`）；
3. 真实退出结果（通过或失败）；
4. 哪些检查没有运行、为什么没跑；
5. 具名的人类负责人（`Responsible human`）。

深入了解三层测试划分请看[三层测试金字塔](testing.md)，遇到崩溃或报错请看[调试与故障定位](debugging.md)。
