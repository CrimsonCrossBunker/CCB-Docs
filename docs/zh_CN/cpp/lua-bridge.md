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
source_fingerprint: e88a62d2c048550b00730a4268177d039909b8d919783aaa7b32779cb9d59907
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: cb4d8dca255650f87e27809643399b381196ab24de93824b4d0e912481df403e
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: src/lua/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/lua/CMakeLists.txt
- path: src/sol/config.hpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sol/config.hpp
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/script_hook_registry.h
- path: src/sim/scripting/domain_script_port.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/domain_script_port.h
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.h
- path: src/scripting/lua_platform/lua_platform_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_runtime.h
- path: src/scripting/lua_platform/lua_platform_handle.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_handle.h
- path: src/scripting/lua_platform/lua_script_hook_adapter.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_script_hook_adapter.h
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: tools/lua_api/check_cmake_contract.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/check_cmake_contract.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.lua-bridge%29%3A+&body=Document+ID%3A+cpp.lua-bridge%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 原生 Lua 桥接层

## 它负责什么（3 句话看懂）

这层代码是 CCB 的 C++ 模拟引擎和 **Lua Platform v1（`require("ccb")`）** 之间的“转接头”。它让游戏逻辑本身完全不依赖 Lua 头文件，也能在需要时安全地把物品使用、地图生成和游戏事件转交给 Mod 脚本执行。如果你只是用 Lua 写 Mod，不需要改这里；如果你想排查脚本崩溃、热重载或新增底层绑定，这里就是总入口。

> 旧版 `game.*`、v5 脚本接口与 EOC（条件效果系统）都已彻底移除，目前唯一支持的脚本运行时是 `require("ccb")`。

## 最常用的场景与源码入口

这层桥接按 **5 个步骤**把 C++ 和 Lua 串起来，排障或扩展时按对应步骤找文件即可：

| 步骤 | 你要排查什么 | 先看哪两个文件 |
| --- | --- | --- |
| 1. 模拟层抽象接口 | 纯 C++ 模拟层怎么定义“我可能需要回调脚本” | `src/sim/scripting/script_hook_registry.h`、`src/sim/scripting/domain_script_port.h` |
| 2. 脚本层适配器挂载 | 启动和退出时怎么把 Lua 实现插上/拔下 | `src/scripting/lua_platform/lua_script_hook_adapter.{h,cpp}`、`lua_script_hook_adapter_ext.cpp` |
| 3. 两阶段加载与独立虚拟机 | 静态数据与运行时脚本各在哪执行、如何热重载 | `src/scripting/lua_platform/lua_platform_loader.{h,cpp}`、`loader/mod_lifecycle.cpp` |
| 4. 安全句柄与数据拷贝 | Lua 怎么安全操作角色/物品而不拿到野指针 | `src/scripting/lua_platform/lua_platform_handle.{h,cpp}`、`lua_platform_values.{h,cpp}` |
| 5. 统一 C 接口与构建契约 | 桌面端、无头端与安卓端怎么统一编译链接 Lua | `src/lua/CMakeLists.txt`、`src/sol/config.hpp`、`src/CMakeLists.txt` |

### 1）模拟层抽象接口（不依赖 Lua）
- `IScriptHookRegistry` 与空实现 `NullScriptHookRegistry`（`src/sim/scripting/script_hook_registry.h`）：定义 `has_hook`、`invoke_item_use`、`invoke_mapgen_hook`、`invoke_event_hook` 和 `dispatch_script_event_hook`。
- `IDomainScriptPort`（`src/sim/scripting/domain_script_port.h`）：用纯 C++ 数据类型转发物品使用、法术、对话条件/动作/文本与任务回调，让底层模拟库和独立测试不需要链接 Lua 就能编译。

### 2）脚本层适配器挂载
- `LuaScriptHookAdapter` 与 `LuaDomainScriptPortAdapter` 实现上述接口。
- 初始化 `WorldRuntime`（世界运行时）时调用 `mount_lua_script_hook_registry(&rt)` 挂载适配器，退出时调用 `unmount_lua_script_hook_registry(&rt)` 与 `lua_platform::shutdown()` 清理。
- 静态同步钩子规格表位于 `src/scripting/lua_platform/rt_hooks/hook_specs.cpp`，其中包含观察钩子 `on_monster_upgraded`（在 `monster::try_upgrade()` 完成变形后触发，携带 `monster`、`from_type`、`to_type`、`position` 与 `reason`，保留原有变量）。

### 3）两阶段加载与独立虚拟机
- **第一阶段（静态数据）**：`load_core_content()` 和 `ordered_data_session` 在共享的有序 Lua 5.4 虚拟机里依次跑 `*.data.lua`，把定义写进原生注册表，支持字节码缓存（`flush_bytecode_cache`）与静态 FlexBuffer 缓存（`flush_static_fb_cache`）。
- **第二阶段（运行期脚本）**：`prepare_mods` / `commit_prepared_mods` 为每个启用的 Mod 分配独立的 `lua_State`，只向 `package.loaded["ccb"]` 注入平台接口（不创建全局 `game` 表）。任何加载错误都会触发整批回滚。
- **热重载与控制台**：`loader/mod_lifecycle.cpp` 的 `reload_active_mods()` 只在静态数据指纹未变且当前没有正在执行的 Lua 调用栈时允许重载。`loader/mod_console.cpp` 的 `execute_console()` 最多捕获 `64 KiB` 的 `print(...)` 输出，并以不触发元方法的方式安全展开嵌套表（深度 ≤ 2、每表 ≤ 20 字段）。
- **运行状态与错误日志**：`collect_runtime_stats()` 返回各 Mod 的内存占用、处理器数、钩子数与挂起任务数；`run_lua_gc()` 在无活跃调用栈时执行垃圾回收；`lua_error_reporter.{h,cpp}` 把回调报错统一写入线程安全的 `debug_menu::lua_error_log`，并附带去重计数与调用堆栈。

### 4）安全句柄与值传递
- 所有动态对象（生物、角色、NPC、怪物、物品、载具、营地）都包在 `game_handle` 中，绝不向 Lua 暴露裸 C++ 指针。每次访问都核对三项代数：运行时世代、世界世代，以及对象自身的身份代数（如物品 `item_identity_generation_`、载具 `vehicle_identity_generation_`、NPC 存活标记 `npc_lifetime`）。对象销毁或原地变形后，立刻调用 `retire_*_handle_identity` 让旧句柄失效。
- 返回结果统一用 `make_game_value_result` / `make_game_error_result` 包装为 `CcbResult`（标准结果表）；结构化表在 `lua_platform_values.{h,cpp}` 中拷贝，自动检查循环引用和大小上限。
- 近期已修复/对齐的关键行为：
  - **失效物品对话主体**：`rt_hooks/event_bridge.cpp` 的 `platform_talker_to_lua()` 遇到非空 `item_location *` 但 `location->get_item() == nullptr` 时直接返回 `nil`，不再解引用空指针。
  - **只读大地图查询**：`overmap/overmap_queries.cpp` 的 `overmap_matches_location_near()` 和 `overmap_is_camp()` 改用 `overmapbuffer::ter_existing()`，不会因为查询未生成区块而触发同步地图生成。
  - **角色脚本状态序列化**：`lua_platform_state.cpp` 改用 `JsonOut::write_raw_value()` 写入编码后的状态数据。
  - **画布帧率与输入**：`ccb.presentation.canvas` 支持 `options.fps`（整数 `15..120`，默认 `60`），并提供 `key_down(key)`、`key_pressed(key)` 与 `mouse()` 逐帧输入快照。
  - **类型声明同步**：`GameHandle:locator()`、`UnitValue:value(unit)`、`UnitValue:is_integral()` 与 `TimeDuration:value(unit)` 在 `ccb_platform_v1.d.lua` 中统一为方法调用签名。

### 5）统一 C 接口与 CMake 构建契约
- 桌面端、无头端与安卓端（`android/app/jni/CMakeLists.txt`）统一编译 `src/lua/*.c`，严格保持 C 语言 ABI：
  - `src/lua/CMakeLists.txt` 对 `LUA_SOURCES` 强制设置 `PROPERTIES LANGUAGE C`，并配置 `LUA_BUILD_AS_DLL` / `LUA_USE_DLOPEN`。
  - `src/sol/config.hpp` 定义 `#define SOL_BUILD_CXX_MODE 1`，以 `extern "C"` 链接 `liblua`。
  - `src/CMakeLists.txt` 通过 `configure_lua_platform(TARGET)` 统一传递 `CATA_ENABLE_LUA_PLATFORM` 与 `libsol`。

## 核心规则与避坑点

- **严禁在 `src/lua/*.c` 使用 `LANGUAGE CXX` 或定义 `SOL_USE_CXX_LUA`**：否则不同平台链接的符号与异常处理约定会立刻不一致，`check_cmake_contract.py` 会直接拦截。
- **报错提示不要阻塞模拟线程**：提示方式由选项 `LUA_ERROR_NOTIFY`（`popup` / `notice` / `silent`）控制；在无头模式、`test_mode`、捕获模式与后台线程上永不弹窗。
- **热重载不能替代静态数据重载**：如果改动了 `*.data.lua` 的定义，`reload_active_mods()` 会返回 `requires_full_data_reload`，必须重新加载世界或重启。

## 完整工程细节（持久化 / 性能 / 验证）

- **配套工具**：
  - 脚手架与编辑器工具包：`tools/create_lua_mod.py`、`tools/lua_api/mod_sdk.py`（支持 `init` / `check` / `compare`）。
  - 只读查看世界存档中的 Mod 状态：`tools/lua_api/inspect_state.py <world>/lua_platform_world.json --mod <ID> [--task <N>]`。
  - 翻译文本提取：`tools/lua_api/extract_translations.py` 与 `extract_translations_rules.py`（用词法扫描提取静态定义与受支持的运行时文案，不执行 Lua 代码，并跳过 `text_without_extraction` 与纯 `<...>` 标签串）。
- **验证命令**：每次修改桥接代码、类型声明或 CMake 配置后，运行以下接口检查：

```sh
# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

下一步可阅读 [C++ 原生绑定与 Lua 导出指南](native-binding-guide.md) 与 [Lua Platform v1 生命周期与架构](../api/lua/v1/lifecycle-and-architecture.md)。
