---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.mod-loading
title: Mod 加载子系统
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
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/systems/mod_manager.h
- src/domains/systems/mod_manager.cpp
- src/domains/systems/mod_id_compat.h
- src/legacy_frontends/worldfactory.cpp
- src/scripting/lua_platform/lua_platform_loader.h
- tests/worldfactory_test.cpp
- src/domains/systems/mod_manager_lua_io.cpp
source_symbols:
- class mod_manager
- class ordered_data_session
source_queries: []
source_fingerprint: 62ed416cd008da95ae87c9fc699ef7fb74fb62afc77b1d0bc1b0c97beec886bc
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 2b30d0698807c09ed0945e778c03409bab3453979faf2b09b9e05b27fc013ff5
prerequisites: []
depends_on:
- cpp.save
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
- lua-contract
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: mod-loading
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mod-loading/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mod-loading/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mod-loading/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mod-loading/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/systems/mod_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mod_manager.h
- path: src/domains/systems/mod_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mod_manager.cpp
- path: src/domains/systems/mod_id_compat.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mod_id_compat.h
- path: src/legacy_frontends/worldfactory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/worldfactory.cpp
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.h
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/worldfactory_test.cpp
- path: src/domains/systems/mod_manager_lua_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mod_manager_lua_io.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mod-loading%29%3A+&body=Document+ID%3A+cpp.mod-loading%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod 加载子系统

## 它负责什么（3 句话看懂）

`mod_manager` 是 CCB 的“Mod 发现与排班管家”：游戏启动时，它扫描 `data/mods/` 和用户 Mod 目录，搞清楚有哪些 Mod、谁依赖谁、加载顺序怎么排。对外部新建的 Lua Mod，只要子目录里放着 `main.lua` 或 `mod.lua` 就能自动被找到，**不需要写 `modinfo.json`**。排查“为什么我的 Mod 没出现在列表里”或“为什么依赖顺序报错”，从这里查起。

## 最常用的场景与源码入口

| 你想做什么 / 排查什么 | 先看哪个文件 |
| --- | --- |
| 核对目录扫描深度、跳过目录和发现条件 | `src/domains/systems/mod_manager.cpp`（`collect_mod_dirs`） |
| 核对 `mod.lua` 字段校验、入口解析与无 `main.lua` 纯数据 Mod 规则 | `src/domains/systems/mod_manager_lua_io.cpp`（`resolve_lua_mod_entry`、`load_lua_platform_mod`） |
| 查看核心包 ID `ccb` 与旧别名 `dda` 怎么兼容 | `src/domains/systems/mod_id_compat.h` |
| 查看启动期的 Lua 执行风险提示与世界绑定 | `src/legacy_frontends/worldfactory.cpp` |
| 查看两阶段加载与 `ordered_data_session` | `src/scripting/lua_platform/lua_platform_loader.{h,cpp}` |

### 真实的 Mod 发现规则（以源码为准）

1. **新 Lua Mod 无需 `modinfo.json`**：`collect_mod_dirs()` 会递归扫描深度 **`1..6`** 的子目录；只要目录内存在 **`main.lua` 或 `mod.lua`**，就会作为 Lua Mod 被自动收集（遇到以下 13 个目录名会跳过：`.git`、`.hg`、`.svn`、`gfx`、`sound`、`sounds`、`fonts`、`lang`、`locale`、`locales`、`node_modules`、`__pycache__`、`obj-lua`）。
2. **纯数据 Lua Mod 甚至可以省略 `main.lua`**：根据 `mod_manager_lua_io.cpp` 的 `resolve_lua_mod_entry()`，如果在 `mod.lua` 中开启了 `ordered_data_files = true`（或声明了 `world_options` / `interaction_world_options`），并且**没有**显式指定 `entry` 且目录里没有 `main.lua`，加载器会直接放行（仅加载 `*.data.lua` 等静态定义）。
3. **`modinfo.json` 的定位**：只用于内置数据包和旧式兼容路径（也支持混合目录下的过渡校验）。新建 Mod 请统一使用 `mod.lua` 返回 `ccb.ModDefinition`。

## 核心规则与避坑点

- **执行风险提示必须先弹**：在读取可能执行任意代码的 `mod.lua` 之前，必须先触发 `lua_execution_notice()`（每个加载流程触发一次）。
- **入口路径不能越界**：`mod.lua` 中的 `entry` 必须是非空相对路径（≤ 4096 字节、不含空字符），解析后的真实文件必须位于 Mod 根目录内部。
- **核心包 ID 统一为 `ccb`**：历史存档或依赖里写的 `dda` 会在加载时通过 `mod_id_compat.h` 规范化为 `ccb` 并自动去重，保存 `mods.json` 时输出 `ccb`。
- **ID 唯一且依赖无环**：`mod_id` 长度限 `1..256` 字节，禁止自依赖；同一目录若存在多个旧 `MOD_INFO` 会被直接拒绝并记录诊断条目。
- **两阶段加载与失败回滚**：先用共享有序虚拟机执行 `*.data.lua`（`ordered_data_session`）与被动 JSON，再为每个启用 Mod 创建独立 `lua_State`；准备阶段一旦出错，整批候选状态原子丢弃。EOC 加载路径已全部移除。

## 完整工程细节（持久化 / 性能 / 验证）

- **持久化**：世界目录的 `mods.json` 按依赖顺序记录当前世界启用的规范 Mod ID 列表；发现结果与依赖图在每次启动时重建。
- **所有权**：`mod_manager` 拥有 `MOD_INFORMATION` 元数据与依赖图；静态 `ContentDatabase` 和各 Mod 的独立 `lua_State` 各自拥有装载后的定义与脚本状态。
- **性能**：大合集加载主要耗在启动和 `--check-mods`；`ordered_data_session` 复用同一个 Lua 虚拟机，并通过 `flush_bytecode_cache` / `flush_static_fb_cache` 落盘字节码与静态 FlexBuffer 缓存以缩短二次启动时间。
- **验证命令**：

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mod_manager]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check

# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```
