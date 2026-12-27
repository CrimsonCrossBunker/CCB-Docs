---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.overview
title: Lua Platform v1：从零到运行
language: zh_CN
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/templates/minimal/main.lua
- data/lua/templates/complete/main.lua
- data/mods/Lua_First_Example/mod.lua
- data/mods/Lua_First_Example/main.lua
- tools/create_lua_mod.py
- tools/lua_api/mod_sdk.py
source_symbols:
- ModDefinition
- ccb.runtime.handler
- ccb.runtime.on
source_queries:
- require("ccb")
- world_ready
source_fingerprint: 57eda5a687705fc6e6e8e404869e1f9eb88665ee4f09b8ca4dc095f04f40a005
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9f06f540b926188e4c8d386bab431e979c469d0fe150db7ad411e1da1a9e512e
prerequisites: []
depends_on: []
redirect_from: []
supersedes:
- api.lua.v1.overview
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-mod-load
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/templates/minimal/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/templates/minimal/main.lua
- path: data/lua/templates/complete/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/templates/complete/main.lua
- path: data/mods/Lua_First_Example/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/mod.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/main.lua
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/mod_sdk.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.overview%29%3A+&body=Document+ID%3A+api.lua.platform-v1.overview%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Lua Platform v1：从零到运行

CCB 当前只支持 **Lua Platform v1**（`require("ccb")`）。旧的 Lua API v5、`game.*` 全局表、能力权限清单、JSON Manifest（`modinfo.json`）与 EOC（`effect_on_condition`）已全部移除，请勿照旧教程编写新 Mod。

> 查签名请进 **[Mod API 字典首页](index.md)** · **[快速速查表](cheatsheet.md)** · **[原生 Hooks 与事件字典](hooks-reference.md)**；从零上手请进 **[Mod 开发学习路线图](../../../mods/index.md)**。

---

## 最小 Mod

新建一个目录，仅放置根目录 `main.lua`：

```lua
local ccb = require("ccb")
assert(ccb.platform_version == 1,
    "需要 CCB Lua Platform v1，当前为 " .. tostring(ccb.platform_version))

ccb.runtime.handler("welcome", function()
    ccb.services.message("我的第一个 CCB Lua Platform v1 Mod 已运行")
end, 1)

ccb.runtime.on("world_ready", "welcome")
```

可选的根目录 `mod.lua` 返回 `ccb.ModDefinition` 声明名称、版本、依赖或有序静态数据路径：

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("My First Mod"),
    version = "0.1.0",
    dependencies = { "dda" },
}
```

目录结构示例：

```text
my_first_mod/
├── main.lua
└── mod.lua        # 可选
```

不需要 `modinfo.json`、`manifest.json` 或 `lua/` 子目录；`content/`、`runtime/` 等子目录仅按作者需要自由拆分，通过常规 Lua `require("content.xxx")` 加载。

---

## 脚手架与 VS Code / LuaLS 智能补全

使用 CCB 主仓库提供的脚手架工具可直接生成标准目录与编辑器配置（`.luarc.json` + `.ccb-sdk/ccb.lua`）：

```sh
python3 tools/create_lua_mod.py /path/to/my_first_mod --template complete
```

对已有 Mod 目录补充 LuaLS 声明快照并运行静态诊断：

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_first_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_first_mod
```

`.luarc.json` 和 `.ccb-sdk/` 仅服务于编辑器类型检查，不是运行时必需文件；打包发布 Mod 时可保留或排除。

---

## 安装与运行时检查

将 Mod 目录放入 CCB 用户目录下的 `mods/`，随后运行加载验证：

```sh
mkdir -p /tmp/ccb-mod-check/config /tmp/ccb-mod-check/mods
# 将 my_first_mod 放入 /tmp/ccb-mod-check/mods/
# validation: lua-mod-load
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_first_mod
```

看到正常退出（退出码 `0`）表示 Mod 已被发现且静态定义/脚本注册通过事务验证。也可以通过纯净无界面仿真程序 `ccb_headless` 验证数据加载与多回合确定性运行：

```sh
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

此外，还可使用 `python3 tools/lua_api/inspect_state.py` 在不启动游戏的情况下离线检查存档中的 `lua_platform_world.json` 或角色侧车状态。

---

## 深入阅读：生命周期、实战 Cookbook 与 7 卷 API 参考

### 架构与实战 Cookbook

- [两阶段生命周期与架构](lifecycle-and-architecture.md)：`*.data.lua` 共享有序静态 VM、每 Mod 隔离运行时 `lua_State`、可信代码标准库、`GameHandle`、`ccb.state` 与 `ccb.tasks`。
- [物品、武器、护甲、多 Pocket 容器、配方与建造](cookbook/items-and-recipes.md)
- [主动物品、Buff、突变、CBM、法术与持久任务](cookbook/active-items-buffs-and-tasks.md)
- [怪物、特殊攻击、物品组、Mapgen 与脚本刷怪](cookbook/monsters-and-mapgen.md)
- [类型化 NPC 对话树、派系、营地与任务](cookbook/dialogue-and-missions.md)
- [事件钩子、行为拦截、状态持久化与多人 Co-op 所有权规则](cookbook/hooks-state-and-coop.md)
- [CDDA JSON + EOC 到 CCB Lua Platform v1 迁移速查表](cookbook/cdda-eoc-migration.md)

### 7 卷生成式 API 参考

1. [入口与核心类型](reference/entrypoint-and-core.md)
2. [内容构建与静态定义 (`ccb.content`)](reference/content.md)
3. [运行时回调、生命周期事件与钩子 (`ccb.runtime`)](reference/runtime-and-events.md)
4. [领域服务大全 (`ccb.services`)](reference/services.md)
5. [类型化 NPC 对话系统 (`ccb.dialogue`)](reference/dialogue.md)
6. [持久化状态、定时任务与交互界面 (`ccb.state` / `ccb.tasks` / `ccb.presentation`)](reference/state-tasks-presentation.md)
7. [完整类与函数索引](reference/class-index.md)

### 主仓库权威契约

- `data/lua/types/ccb_platform_v1.d.lua` — 完整 LuaLS 类型声明（权威接口真相）
- `data/lua/reference/ccb_platform_api_v1.json` — 机器可读公开 API 契约
- `data/lua/LUA_FIRST_PLATFORM.md` — 平台设计与不变量规范
- `data/mods/Lua_First_Example/` — 仓库内置完整纯 Lua 示例 Mod

---

## 版本与稳定性规则

- Mod 应检查 `ccb.platform_version` 整数主版本，当前固定为 `1`；
- CCB RC 发布后冻结影响 Mod 的公开 Platform v1 接口；
- 同一 Stable 周期内不删除或破坏性重命名公开 API；
- 仅在必须打破兼容性时才将主版本升级到 Platform v2。
