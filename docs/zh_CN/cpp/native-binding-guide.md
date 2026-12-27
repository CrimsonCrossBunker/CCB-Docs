---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.native-binding-guide
title: C++ 引擎底层 Native 绑定与 Lua 导出指南
language: zh_CN
status: active
doc_type: how-to
audiences:
- experienced-contributor
- maintainer
- api-user
owners:
- CCB maintainers
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/sim/scripting/script_hook_registry.h
- src/sim/scripting/domain_script_port.h
- src/scripting/lua_platform/lua_platform_handle.h
- src/scripting/lua_platform/lua_platform_values.h
- src/scripting/lua_platform/lua_platform_runtime_services.cpp
- src/scripting/lua_platform/lua_script_hook_adapter.h
- data/lua/types/ccb_platform_v1.d.lua
- tools/lua_api/README.md
- tools/lua_api/generate_platform_native_inventory.py
source_symbols:
- resolve_exact_character
- make_game_value_result
- install_runtime_api
- class IScriptHookRegistry
source_queries: []
source_fingerprint: 8b856757ead69a228f665a09c7133aca2fc6a2f5a51d0a11d20a7242a36da46e
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f520c038cf013e971096399c4d58025deab86e068df7fdd505c68be9f48f244c
prerequisites:
- architecture.overview
- cpp.lua-bridge
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-contract
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/native-binding-guide/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/native-binding-guide/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/native-binding-guide/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/native-binding-guide/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/script_hook_registry.h
- path: src/sim/scripting/domain_script_port.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/domain_script_port.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_handle.h
- path: src/scripting/lua_platform/lua_platform_values.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_values.h
- path: src/scripting/lua_platform/lua_platform_runtime_services.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime_services.cpp
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_script_hook_adapter.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: tools/lua_api/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/README.md
- path: tools/lua_api/generate_platform_native_inventory.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/generate_platform_native_inventory.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.native-binding-guide%29%3A+&body=Document+ID%3A+cpp.native-binding-guide%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# C++ 原生绑定与 Lua 导出指南

## 它负责什么（3 句话看懂）

当你想给 **Lua Platform v1（`require("ccb")`）** 加一个新的 C++ 函数，让 Mod 脚本能安全读写游戏数据时，按这份手册做就行。整个流程拆成了 **4 个固定步骤**：写 C++ 绑定、挂到 API 表、补类型注释、重跑清单与检查。旧版 `ccb_api_v5.d.lua`、`catalua_*` 和 `game.*` 都已删除，不要再往旧入口加东西。

## 最常用的场景与源码入口

按下面 **4 步**操作，每步只动自己的小文件（单文件尽量控制在 800 行以内）：

### 第 1 步：写代际安全的 C++ 绑定函数（不要返回裸指针）

在 `src/scripting/lua_platform/<领域>/` 下新建或编辑实现文件，用 `resolve_exact_character` 校验句柄有效性，再把返回值包成 `CcbResult`（标准结果表）：

```cpp
// src/scripting/lua_platform/<domain>/example_binding.cpp
sol::table get_example_moves(
    sol::this_state ts, const game_handle &target,
    const std::function<game_handle_runtime()> &cur_rt,
    const std::function<std::size_t()> &cur_gen )
{
    sol::state_view lua( ts );
    std::optional<game_handle_error> err;
    Character *actor = resolve_exact_character( target, cur_rt(), cur_gen(), err );
    if( actor == nullptr ) {
        return make_game_error_result( lua, *err );
    }
    return make_game_value_result( lua, sol::make_object( lua, actor->get_moves() ) );
}
```

- `resolve_exact_character`：同时校验运行时世代、世界世代和对象身份，句柄过期时直接填充 `err`。
- `make_game_error_result` / `make_game_value_result`：统一生成 `{ ok = false, ... }` 或 `{ ok = true, value = ... }` 结果表。

### 第 2 步：把函数挂进领域安装器（路由注册）

在对应的安装器（或 `src/scripting/lua_platform/lua_platform_runtime_services.cpp` 的 `install_runtime_api`）里把函数挂到 `ccb.services` 子表上：

```cpp
// 在 install_runtime_api 或对应领域安装器中注册
characters_api.set_function(
    "example_moves",
    [current_runtime, current_world_gen]( sol::this_state ts, const game_handle &target ) {
        return get_example_moves( ts, target, current_runtime, current_world_gen );
    } );
```

- 如果模拟层（`src/sim/`、`src/domains/`）需要**反过来**主动调用 Lua，不要在模拟层 `#include` Lua 头文件，而是先在 `src/sim/scripting/`（`IScriptHookRegistry` / `IDomainScriptPort`）加纯虚方法，再去 `lua_script_hook_adapter.{h,cpp}` 实现它。
- 记得保留 `CATA_ENABLE_LUA_PLATFORM` 关闭时的空实现（`lua_platform_disabled.cpp`），以免无脚本构建断掉。

### 第 3 步：补齐 `ccb_platform_v1.d.lua` 类型注释

在 `data/lua/types/ccb_platform_v1.d.lua` 对应的 API 类下写出参数和返回值类型（示例）：

```lua
---@param character GameHandle 当前存活角色的句柄。
---@return CcbResult result 成功时 `value` 为该角色当前的行动点。
function CcbCharactersApi.example_moves(character) end
```

- 如果绑定的是对象方法（如 `GameHandle:locator()`），要用冒号签名，和 `sol2` 注册方式保持一致。

### 第 4 步：重新生成清单并跑完检查命令

在 CCB 主仓根目录依次更新原生注册清单、公开描述文件和覆盖率报告，再运行全套自动检查：

```sh
# 1. 重新扫描 C++ 原生注册清单
python3 tools/lua_api/generate_platform_native_inventory.py

# 2. 重新生成 Platform v1 公开契约与同步覆盖率
python3 tools/lua_api/generate_platform_contract.py
python3 tools/lua_api/generate_platform_coverage.py

# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 核心规则与避坑点

- **绝不向 Lua 暴露裸指针或内部容器引用**：`Character*`、`item*`、`vehicle*`、`monster*` 一律包成 `game_handle`；结构化数据通过 `src/scripting/lua_platform/lua_platform_values.h`（如 `script_value_map`、`read_optional_table`）做有界拷贝。
- **读写权限不要越界**：修改世界状态时走 `WorldRuntime` / `WorldMutationLog` 并遵守 `require_read` / `require_write` 阶段校验。
- **清单与声明必须同步**：只要漏掉 `ccb_platform_v1.d.lua` 注解或忘记重新生成清单，第 4 步的检查就会报错拦截。

## 完整工程细节（持久化 / 性能 / 验证）

- **参考文件**：
  - `src/scripting/lua_platform/lua_platform_handle.h`（句柄解析与 `CcbResult` 构造）
  - `src/scripting/lua_platform/lua_platform_values.h`（值转换与大小限制）
  - `src/scripting/lua_platform/lua_platform_runtime_services.cpp`（`install_runtime_api` 挂载入口）
  - `tools/lua_api/README.md` 与 `tools/lua_api/generate_platform_native_inventory.py`
- **性能与内存**：避免在频繁调用的绑定里拼接大段 JSON；直接用 `sol2` 栈调用和内存值拷贝，减少额外分配。
- **后续测试**：上述脚本门禁全部通过后，再按测试分层运行受影响的 `ccb_headless` 冒烟验证和 Lua 集成测试（如 `CATA_TEST_SUITE=lua`）。
