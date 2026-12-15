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
source_fingerprint: 12fdd02f2a392ec68a4306760ffb5426d19ffbe23ec24ad1fe893d31ae5e6b90
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 2e5a5a5f046e4140bce7a272fb5ee0b94d3d700aa3a5a8e59151a50923934fbe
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/script_hook_registry.h
- path: src/sim/scripting/domain_script_port.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/domain_script_port.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_handle.h
- path: src/scripting/lua_platform/lua_platform_values.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_values.h
- path: src/scripting/lua_platform/lua_platform_runtime_services.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_runtime_services.cpp
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_script_hook_adapter.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: tools/lua_api/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/README.md
- path: tools/lua_api/generate_platform_native_inventory.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/generate_platform_native_inventory.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.native-binding-guide%29%3A+&body=Document+ID%3A+cpp.native-binding-guide%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# C++ 引擎底层 Native 绑定与 Lua 导出指南

本指南面向 CCB 引擎开发者，说明如何向 **Lua Platform v1（`require("ccb")`）** 安全导出新的 C++ 原生能力或回调挂点，同时严格遵守四层单向依赖墙与契约覆盖率门禁。

> **已退休提示**：旧版 `ccb_api_v5.d.lua`、`catalua_*`、`require_capability` 与 `game.*` 命名空间已完全删除；唯一合法导出入口为 L2 `src/scripting/lua_platform/` 与 `data/lua/types/ccb_platform_v1.d.lua`。

---

## 1. 四大导出铁律

1. **严守 L1/L2 依赖反转**：
   - 若游戏模拟（L1 `src/sim/`、`src/domains/`）需要主动回调 Lua，只能在 L1 `src/sim/scripting/`（`IScriptHookRegistry` / `IDomainScriptPort`）新增纯虚方法与值类型，再由 L2 `src/scripting/lua_platform/lua_script_hook_adapter.{h,cpp}` 实现；**L1 严禁 `#include` `sol` 或 `lua.hpp`**。
2. **代际安全句柄（`game_handle`）与 `CcbResult` 信封**：
   - 严禁向 Lua 返回裸 C++ 指针（`Character*`、`item*`、`vehicle*`、`monster*`）。
   - 必须通过 `resolve_exact_character` / `resolve_exact_item_for_character` 等校验 `runtime_generation`、`world_generation` 与实体代数，并使用 `make_game_value_result` / `make_game_error_result` 包装结果。
3. **零 JSON 中转，内存值/快照拷贝**：
   - 使用 `sol2` 栈调用与 `src/scripting/lua_platform/lua_platform_values.h`（如 `script_value_map`、`read_optional_table`）传递有界结构化数据，禁止把内部容器裸引用暴露给 Lua 修改。
4. **源码注册、LuaLS 声明与生成清单 100% 同步**：
   - 每一个导出到 `ccb` 的表、函数与 `usertype` 必须同时在 `data/lua/types/ccb_platform_v1.d.lua` 完整注解，并更新生成清单与覆盖率。

---

## 2. 步骤一：在 `src/scripting/lua_platform/` 编写绑定

按领域把实现放到 `src/scripting/lua_platform/<domain>/`（遵循 `<= 800` 行软上限），并在 `install_runtime_api` 或对应领域安装器中注册到 `ccb.services` / `ccb.content`：

```cpp
// 示例：在 src/scripting/lua_platform/<domain>/... 注册代际安全服务方法
#include "scripting/lua_platform/lua_platform_handle.h"
#include "scripting/lua_platform/lua_platform_sol.h"

namespace cata::lua_platform
{

sol::table get_example_metric(
    sol::this_state ts,
    const game_handle &target_handle,
    const std::function<game_handle_runtime()> &current_runtime,
    const std::function<std::size_t()> &current_world_gen )
{
    sol::state_view lua( ts );
    std::optional<game_handle_error> err;
    Character *actor = resolve_exact_character(
        target_handle, current_runtime(), current_world_gen(), err );
    if( actor == nullptr ) {
        return make_game_error_result( lua, *err );
    }
    return make_game_value_result( lua, sol::make_object( lua, actor->get_moves() ) );
}

} // namespace cata::lua_platform
```

注意事项：
- 若需要修改模拟世界状态，通过 `WorldRuntime` / `WorldMutationLog` 协调，不要越过权限或写入阶段校验（`require_read` / `require_write`）。
- 遵守 CMake `src/CMakeLists.txt` 中的 `CATA_ENABLE_LUA_PLATFORM` 条件开关与 `lua_platform_disabled.cpp` 空实现契约。

---

## 3. 步骤二：编写 `ccb_platform_v1.d.lua` LuaLS 声明

在 `data/lua/types/ccb_platform_v1.d.lua` 补充类型注解（不要写旧版 `game.*`）：

```lua
---@param character GameHandle Exact live Character handle.
---@return CcbResult result `value` is the actor's current move budget.
function CcbCharactersApi.example_metric(character) end
```

---

## 4. 步骤三：重新生成契约清单并运行全部门禁

在 CCB 主仓库根目录执行契约生成与全套单元测试：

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

最后再按三层测试金字塔运行受影响的 Tier 2（`ccb_headless`）与 Tier 3（`CATA_TEST_SUITE=lua`）C++ 回归测试，并在完成提交后从 `CCB-Docs` 执行一键单向同步。
