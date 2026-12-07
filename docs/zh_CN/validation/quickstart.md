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
source_fingerprint: d5b6a7c5cca01a573b3fb9f8345083ab6616ea049108f0ccfb55f25609151ab1
authority: build-config
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3fd79983aadb84aac83efc4b971b1cb74109cf652470f8f1439b265013779720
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
- path: android/gradlew
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/android/gradlew
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.quickstart%29%3A+&body=Document+ID%3A+validation.quickstart%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 验证快速入门

验证命令以 CCB 主仓库的 `CMakeLists.txt`、`CMakePresets.json`、`ai/test-matrix.yml`、`tools/agent/`、`tools/lua_api/` 与 CI workflow 为唯一权威。本页提供**由窄到宽、从快到慢**的选择入口。

## 先选最小充分检查

| 修改区域 | 首选检查（Tier / Gate） | 典型耗时与说明 |
| --- | --- | --- |
| 架构分层 / 头文件 / 元数据 | `check_arch_boundaries.py`、`check_ui_blocking.py`、`check_project_metadata.py` | `< 3s`；校验 L0–L3 单向依赖、零弹窗、文件行数与元数据 |
| L0/L1 纯模拟与协议规则 | **Tier 1**：`tests/standalone/`（`ctest --test-dir out/standalone`） | `< 3s`、`< 50 MB` RAM；无需链接 SDL3 或 Lua |
| Lua Mod / 无头确定性重放 | **Tier 2**：`./ccb_headless --seed 424242 --turns 20` 与 `mod_sdk.py check` | Lua 改动 **`0s` C++ 重编** |
| Lua Platform v1 公共契约 | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` | `< 5s`；校验 LuaLS 声明、原生清单、ABI 与覆盖率 |
| 底层 JSON 配置 / 静态兼容数据 | `python3 tools/json_api/generate_contracts.py --check` | 验证注册清单与 Schema 奇偶性 |
| 全引擎核心集成行为 | **Tier 3**：`cata_test-tiles "<focused filter>"` | 仅限跨域/集成回归，配合 `--rng-seed` |
| CMake Preset / Android | `cmake --preset linux-tiles-sounds-x64` / `cd android && ./gradlew test` | 平台/打包配置改动时运行 |

## 常用验证命令片段

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'

# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check

# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure

# validation: json-load
python3 tools/json_api/generate_contracts.py --check

# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 记录验证结果

在 PR 描述中如实分栏记录：

1. 实际执行的完整命令与 CMake preset；
2. 测试目标（`tests/standalone`、`ccb_headless` 或 `cata_test-tiles` 过滤器）与 RNG seed；
3. 实际结果（Passed / Failed）；
4. 未运行的平台检查及客观原因（严禁以 Linux 成功代替 Windows/Android 验收）；
5. 指定具名 `Responsible human`。

详细金字塔策略见[三层测试金字塔与验证策略](testing.md)，定位失败见[调试与故障定位](debugging.md)。
