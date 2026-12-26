---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.lua-bridge
title: 原生 Lua 桥接层
language: zh_CN
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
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
- src/CMakeLists.txt
- src/lua/CMakeLists.txt
- src/sol/config.hpp
- src/sim/scripting/script_hook_registry.h
- src/sim/scripting/domain_script_port.h
- src/scripting/lua_platform/lua_platform_loader.h
- src/scripting/lua_platform/lua_platform_runtime.h
- src/scripting/lua_platform/lua_platform_handle.h
- src/scripting/lua_platform/lua_script_hook_adapter.h
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- tools/lua_api/check_cmake_contract.py
source_symbols:
- platform_version = 1
- class IScriptHookRegistry
- class LuaScriptHookAdapter
- configure_lua_platform
- validate_cmake_contract
source_queries:
- PROPERTIES LANGUAGE C
- '#define SOL_BUILD_CXX_MODE 1'
source_fingerprint: a0d01438bd9421c37cc31054c4efcc50ffe5162bfffab98b175799c2d290c7c3
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8908ada6c29a624692e40e9cd8ef1547598b8c4f9a789c5cbc1f9189b97d92bd
prerequisites:
- cpp.mod-loading
depends_on:
- cpp.native-binding-guide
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/lua-bridge/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/lua-bridge/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/lua-bridge/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/lua-bridge/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: src/lua/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/lua/CMakeLists.txt
- path: src/sol/config.hpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sol/config.hpp
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/script_hook_registry.h
- path: src/sim/scripting/domain_script_port.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/scripting/domain_script_port.h
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_loader.h
- path: src/scripting/lua_platform/lua_platform_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_runtime.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_handle.h
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_script_hook_adapter.h
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: tools/lua_api/check_cmake_contract.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/check_cmake_contract.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.lua-bridge%29%3A+&body=Document+ID%3A+cpp.lua-bridge%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 原生 Lua 桥接层

**Lua Platform v1（`require("ccb")`）** 是 CCB 唯一支持的脚本运行时、装载器、状态模型与扩展边界。EOC（`effect_on_condition`）与旧 v5 接口已彻底移除。原生桥接代码隔离在四层架构的 **L2（`src/scripting/lua_platform/`）**，并通过 **L1 回调反转端口（`IScriptHookRegistry` 与 `IDomainScriptPort`）** 与纯模拟核心解耦。

---

## 1. L1 → L2 回调反转边界

为了让 L1 `ccb_sim` 与 Tier 1 `tests/standalone/` 可以在不链接 Lua 或 `sol2` 的情况下独立编译与测试，核心层与脚本层严格遵守依赖反转：

- **L1 抽象端口（`src/sim/scripting/`）**：
  - `IScriptHookRegistry` 与 `NullScriptHookRegistry`（`script_hook_registry.{h,cpp}`）：定义 `has_hook`、`invoke_item_use`、`invoke_mapgen_hook`、`invoke_event_hook` 与 `dispatch_script_event_hook`。
  - `IDomainScriptPort`（`domain_script_port.{h,cpp}`）：向各游戏领域提供物品使用、法术、对话条件/动作/文本与任务回调的纯 C++ 值接口。
- **L2 适配器（`src/scripting/lua_platform/`）**：
  - `LuaScriptHookAdapter` 与 `LuaDomainScriptPortAdapter`（`lua_script_hook_adapter.{h,cpp}`、`lua_script_hook_adapter_ext.cpp`）实现上述接口。
  - 进程启动或无头运行初始化 `WorldRuntime` 时调用 `mount_lua_script_hook_registry(&rt)` 挂载，退出时调用 `unmount_lua_script_hook_registry(&rt)` 与 `lua_platform::shutdown()` 清理。
  - 静态同步钩子规格表已拆分为 `src/scripting/lua_platform/rt_hooks/hook_specs.cpp`，并新增只读观察钩子 **`on_monster_upgraded`**（在 `monster::try_upgrade()` 原地变形后触发，携带 `monster`、`from_type`、`to_type`、`position` 与 `reason` 字段，且原生 `services.variables` 会完整保留）。

### 怪物实例级养殖/育种扩展（API 与钩子）

- **L1 → L2 养殖钩子适配器**：
  - L1 纯值计划结构定义于 `src/sim/scripting/domain_script_husbandry_types.h`（`MonsterDropEntry`、`MonsterRefillUddersPlan`、`MonsterShearPlan`、`ButcheryHarvestPlan`、`MonsterBeforeReproducePlan`），并在 `IDomainScriptPortExt`（`src/sim/scripting/domain_script_port_husbandry.cpp`）提供默认无操作实现，保持无 Lua 核心构建解耦。
  - L2 适配器实现位于 `src/scripting/lua_platform/lua_script_hook_adapter_husbandry.cpp`、`src/scripting/lua_platform/rt_hooks/husbandry_handlers.cpp` 与 `src/scripting/lua_platform/creatures/creatures_husbandry.cpp`（在 `CATA_ENABLE_LUA_PLATFORM=OFF` 下回退到基类默认实现以保证虚表链接完整）。
- **新增 11 个 `ccb.services.monsters.*` 实例 API**：
  - 弹药/奶量：`get_ammo(monster, item_id)`、`set_ammo(monster, item_id, amount)`、`get_all_ammo(monster)`
  - 宠物化：`make_pet(monster, actor?)`（封装 `monster::make_pet()` / `make_pet(Character&)`，含永久 `pet` 效果、友好状态与可选追踪及 `on_monster_tame` 触发）
  - 繁殖控制：`get_reproduction(monster)`、`set_baby_timer(monster, time?)`、`set_reproduces(monster, reproduces)`
  - 成长/升级控制：`get_upgrade_state(monster)`、`set_upgrade_time(monster, day)`、`set_upgrade_in_days(monster, days)`、`try_upgrade(monster, pin_time?)`
- **新增 7 个运行时钩子与 `on_mon_death` 载荷增强**：
  - 观察钩子（`observe`）：`on_monster_milk`（挤奶完成，`character`、`monster`、`item`、`amount`、`remaining`）、`on_monster_reproduce`（繁殖后，`monster`、`offspring`、`eggs`、`position`、`due_time`）、`on_egg_hatch`（孵化后，`egg`、`offspring`、`position`）。
  - 拦截钩子（`intercept`）：`on_monster_refill_udders`（覆盖 `allow` / `amount` / `cooldown_turns`）、`on_monster_shear`（覆盖 `allow` / `drops` / `cooldown_turns`）、`on_butchery_harvest`（读取尸体句柄与 `action` / `monster_type`，覆盖 `allow` / `products`）、`on_monster_before_reproduce`（覆盖 `allow` / `count` / `next_interval_turns`）。
  - `on_mon_death` 新增 `corpse`（生成尸体时的存活物品句柄）与 `monster_vars`（最多 256 项原生变量快照副本），便于将血统变量从死亡怪物迁移到尸体。

---

## 2. 两阶段装载与隔离虚拟机模型

1. **静态有序数据阶段（`ordered_data_session`）**：
   `src/scripting/lua_platform/lua_platform_loader.cpp` 通过 `load_core_content()` 与 `ordered_data_session` 在共享有序 Lua 5.4 VM 中执行 `*.data.lua`，调用 `ccb.content.*` 向原生注册表写入不可变定义；支持字节码缓存（`flush_bytecode_cache`）与静态 FlexBuffer 缓存（`flush_static_fb_cache`）。
2. **每 Mod 独立运行时 `lua_State`**：
   `prepare_mods` / `commit_prepared_mods` 为每个已启用 Mod 分配独立 `lua_State`，注入包局部 `package.loaded["ccb"]` 表并开放完整标准库及受信任原生库搜索（不再设置旧 v5 capability 沙箱，也**不创建全局 `game` 表**）。加载异常触发事务回滚。
3. **热重载与控制台边界**：
   `src/scripting/lua_platform/loader/mod_lifecycle.cpp` 支持在不重编译 C++ 的前提下替换脚本注册表（静态定义变更仍需重启），拒绝回调重入。
   - **控制台与运行期体检**：`src/scripting/lua_platform/loader/mod_console.cpp` 的 `execute_console()` 捕获执行期间的原始 `print(...)` 输出（上限 64 KiB，作用域退出恢复；脚本报错时保持 `output` 为空并在 `error` 中附上 `print` 输出与 traceback）并以无元方法调用的方式安全展开非循环嵌套表（深度 ≤ 2、每表最多 20 字段）。`lua_platform_loader.h` 提供只读统计 `collect_runtime_stats()`（内存占用、Handler/Hook 数、挂起持久化任务数）与受执行栈守卫的 `run_lua_gc()`。
   - **常开 Lua 错误记录与可见提示**：`src/scripting/lua_platform/lua_error_reporter.{h,cpp}` 通过 `call_protected_with_traceback` / `report_lua_error` 将加载期、Hook、对话、任务与 `rt_hooks/` 的回调及契约错误统一写入默认常开、线程安全的 `debug_menu::lua_error_log`（归属 `debug_capture`）并附带去重计数与完整 Lua traceback；`debug_capture::hook_trace_entry` 同步记录 `error` 字段并可选写入 JSONL。提示模式由 `LUA_ERROR_NOTIFY`（`popup` / `notice` / `silent`）控制，在无头、`test_mode`、捕获模式与工作线程上永不阻塞弹窗。

---

## 3. 代际安全句柄（`game_handle`）与有界值传递

- **零裸指针暴露（`src/scripting/lua_platform/lua_platform_handle.{h,cpp}`）**：
  所有动态对象（`Creature`、`Character`、`npc`、`monster`、`item`、`vehicle`、`basecamp`）必须包装为 `game_handle`，同时校验 `runtime_generation`、`world_generation` 与实体专属身份代数（如 `item_identity_generation_`、`npc_lifetime`、`vehicle_identity_generation_`、`camp_handle_identity_state`）。对象销毁、重载或物品原地转换后立即调用 `retire_*_handle_identity` 使旧句柄安全失效。
- **标准返回信封**：使用 `make_game_value_result` / `make_game_error_result` 包装 `CcbResult`；Lua/C++ 结构化值复制经由 `lua_platform_values.{h,cpp}` 执行循环引用与大小边界检查。
- **失效物品对话主体回退**：在 `platform_talker_to_lua()`（`src/scripting/lua_platform/rt_hooks/event_bridge.cpp`）中，当 `talker.get_const_item()` 返回非空 `item_location *` 但 `location->get_item() == nullptr`（例如物品在回调触发前已移位或失效）时，桥接层直接返回 Lua `nil`，避免解引用空指针或退化为伪造的 detached `topic` 快照。
- **只读不触发冷生成的大地图查询（`src/scripting/lua_platform/overmap/overmap_queries.cpp`）**：`overmap_matches_location_near()` 与 `overmap_is_camp()` 改用 `overmapbuffer::ter_existing()` 替代 `ter()`，避免 Lua 大地图查询触发同步冷生成（未生成的 OMT 瓦片按不匹配处理）。
- **角色脚本持久化状态序列化（`src/scripting/lua_platform/lua_platform_state.cpp`）**：`character_script_state::serialize()` 改用 `JsonOut::write_raw_value()` 写入已编码的 Mod 持久化状态，不再直接访问 `JsonOut::get_stream()`。
- **LuaLS 方法签名对齐（`data/lua/types/ccb_platform_v1.d.lua`）**：`GameHandle:locator()`、`UnitValue:value(unit)`、`UnitValue:is_integral()` 与 `TimeDuration:value(unit)` 在类型声明与生成参考 `data/lua/reference/ccb_platform_api_v1.json` 中统一以方法函数签名导出，与原生 `sol2` 绑定保持一致。
- **Canvas 帧率与逐帧输入快照（`ccb.presentation.canvas` / `PlatformCanvasContext`）**：新增 `options.fps`（最高 60 FPS 帧循环）以及逐帧输入查询方法 `key_down(key)`、`key_pressed(key)` 与 `mouse()`（返回 `PlatformCanvasMouseState`），支持交互式原生画布脚本。

---

## 4. 统一的 Bundled Lua C ABI 与 CMake 契约

desktop CMake、headless 与 Android（`android/app/jni/CMakeLists.txt`）统一编译 `src/lua/*.c` 并严格保持 **Lua C ABI**：

- `src/lua/CMakeLists.txt` 对 `LUA_SOURCES` 强制设置 `PROPERTIES LANGUAGE C`，开启 `LUA_BUILD_AS_DLL` / `LUA_USE_DLOPEN` 与符号导出（`--export-dynamic`）。
- `src/sol/config.hpp` 定义 `#define SOL_BUILD_CXX_MODE 1`，以 `extern "C"` 链接 C 编译的 `liblua`；**严禁定义 `SOL_USE_CXX_LUA`**，也**严禁将 `src/lua/*.c` 改为 `LANGUAGE CXX`**。
- `src/CMakeLists.txt` 通过 `configure_lua_platform(TARGET)` 统一传播 `CATA_ENABLE_LUA_PLATFORM` 与 `libsol`。

---

## 5. 开发工具与契约门禁

- **脚手架与编辑器 SDK**：`tools/create_lua_mod.py` 与 `tools/lua_api/mod_sdk.py`（`init` / `check` / `compare`）。
- **只读存档状态检查**：`tools/lua_api/inspect_state.py <world>/lua_platform_world.json --mod <ID> [--task <N>]`。
- **翻译模板提取**：`tools/lua_api/extract_translations.py` 与 `tools/lua_api/extract_translations_rules.py`（基于词法 token 提取 `ccb.content.define_*` / `content.define_*` 静态定义，含 `define_item` / `define_monster` 常规复数、`conditional_names`、`special_attacks`、mapgen 标牌与终端文本，以及原生 Lua 目录如 `dreams`、`statistics`、`native_effects` 纪念日志、`addictions`、`mutation_categories`、`faction_missions`、`end_screens` 等、`actions.set_translated_string`、经筛选的运行时辅助调用与 `/logic/` UI 规格表，同时排除纯 `<...>` 标签串与 `text_without_extraction`）。
- **契约测试入口（`tools/lua_api/`）**：校验 `ccb_platform_v1.d.lua`、原生扫描清单、公开契约、覆盖率与 CMake ABI：

```sh
# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

下一步请阅读 [C++ 引擎底层 Native 绑定与 Lua 导出指南](native-binding-guide.md)与 [Lua Platform v1 生命周期与架构](../api/lua/v1/lifecycle-and-architecture.md)。
