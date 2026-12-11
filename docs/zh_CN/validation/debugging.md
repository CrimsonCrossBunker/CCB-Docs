---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: validation.debugging
title: 调试与故障定位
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
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- CONTRIBUTING.md
- tests/standalone/README.md
- src/session/headless_main.cpp
- tools/lua_api/inspect_state.py
- tools/agent/check_arch_boundaries.py
source_symbols:
- execute_headless_simulation
source_queries: []
source_fingerprint: 21fd3cb6c989092329140ff24cf9dc6bfa71be08c8224a681bd4590d0adffe3b
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a12834366f9abebcbe8dcc42c403bbf17231f907af94714051fd22f9de021742
prerequisites:
- validation.testing
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: testing
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/validation/debugging/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/validation/debugging/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/debugging/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/validation/debugging/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: tests/standalone/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/README.md
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
- path: tools/lua_api/inspect_state.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/inspect_state.py
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.debugging%29%3A+&body=Document+ID%3A+validation.debugging%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 调试与故障定位

高质量调试先固定可复现场景与架构层级，再选择对应工具，不要只凭最后一行日志猜测修复。

## 1. 建立最小可复现上下文

定位问题前先记录以下信息：

- CCB commit、`CMakePresets.json` preset、编译器与构建选项；
- 复现所需的世界/存档副本、启用 Mod 列表，以及能否在 `./ccb_headless --seed <seed> --turns <n>` 下稳定重现；
- `debug.log` 中的首个错误、`ChoiceSpec` 挂起记录或 `WorldMutationLog` 事件序列；
- 测试过滤器、RNG seed 与复现次数。

在干净配置下先复现，再逐个叠加 Mod 或资源包；永远在存档副本上调试迁移或恢复，不要删除用户原存档。

## 2. 按阶段与层级定位

| 失败阶段 | 首选检查工具与入口 | 关键证据 |
| --- | --- | --- |
| **CMake 配置** | `cmake --preset <name>`、检查 `CATA_ENABLE_LUA_PLATFORM=ON` 与 vcpkg/系统依赖 | 完整配置命令与首个 CMake 错误 |
| **架构与链接墙** | `python3 tools/agent/check_arch_boundaries.py --check --strict-target`、`check_sim_link_wall.py` | 违规 `#include`、超标行数或 `B0` 未解析前端符号 |
| **编译 / ABI 链接** | 核对 `src/lua/*.c` 是否为 `LANGUAGE C`、禁止 `SOL_USE_CXX_LUA` | 首个失败翻译单元与完整链接器诊断 |
| **Mod / 数据加载** | `cataclysm-tiles --check-mods`、`./ccb_headless --verify-only`、`tools/lua_api/inspect_state.py` | 首个加载失败 Mod/阶段、LuaLS 诊断与状态快照 |
| **纯模拟 / 回合逻辑** | **Tier 1** `tests/standalone/`（开启 ASan/UBSan）与 **Tier 2** `ccb_headless` | `WorldMutationLog` 事件、`ChoiceSession` 重入轨迹与堆栈 |
| **交互与前端渲染** | `ui_prompt_hook`、`live_sim_session`、`SDL3` backend 日志；Android 保留 `logcat` | 阻塞审计 `check_ui_blocking.py` 与前端消息栈 |
| **存档 / 编解码** | `component_codec_test`、`refactor_save_roundtrip_test`、`schema_version` | 存档版本号、字段默认值与迁移前后差异 |

## 3. 实用调试工具

- **静态检查与状态检视**：
  - 使用 `rg` 从报错文本、事件 ID 或断言快速定位 `src/domains/<domain>/`、`src/sim/` 与 `src/scripting/lua_platform/`（严禁扫描 `obj-lua/`）。
  - 使用 `python3 tools/lua_api/inspect_state.py <world>/lua_platform_world.json --mod <ID> [--task <N>]` 只读检查持久 Lua 状态与计划任务。
- **内存与未定义行为检查**：在 `tests/standalone/` 使用 `-DCMAKE_CXX_FLAGS="-fsanitize=address,undefined -fno-omit-frame-pointer"` 复现越界或悬垂句柄，耗时远低于全游戏重编。
- **性能剖析**：按[性能剖析](../operations/performance-profiling.md)先固定 workload 与 Release 构建，勿将大型 profile 或编译数据库提交仓库。

## 4. 常见误区

- 后续海量错误往往是首个静态定义加载失败的连锁反应，务必修首个根因。
- 严禁用放大超时或插入阻塞休眠掩盖死锁与零移动点死循环。
- 上游 PR 已修复不代表可直接 cherry-pick，必须检查四层隔离、同构 `Character`、`ChoiceSpec` 与 Lua Platform v1 契约边界。

修复后将最小重现固化到对应层级的回归测试中，按[三层测试金字塔](testing.md)完成验证并如实报告。
