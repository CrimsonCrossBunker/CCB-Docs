---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: home
title: CCB 开发文档
language: zh_CN
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 180
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- GOVERNANCE.md
- ai/project-map.yml
- data/lua/LUA_FIRST_PLATFORM.md
source_symbols:
- require("ccb")
source_queries:
- Sources of truth
- Authority model
- Platform v1
source_fingerprint: f6dc4193cc7378a32cc3d0b71c6a663227057ae5adff2509ccd8e824322b195c
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c73140757b3f1e985d380ecc0bc89d3809a3b3be74bc77fe496f0cbf1f514216
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/GOVERNANCE.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28home%29%3A+&body=Document+ID%3A+home%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# CCB 开发者文档

欢迎来到 **Cataclysm: Cleanwater Bomb (CCB)** 官方开发者文档、API 参考与引擎架构中心。

在 CCB 当前架构中：**Lua Platform v1**（`require("ccb")`、`*.data.lua` + `main.lua`）是唯一受支持的原生内容与脚本语言；传统 EOC（`effect_on_condition`）、Lua v5 与全局 `game.*` 表已完全移除；JSON 仅保留用于底层引擎配置（UI、字体、配色、键位与原始地理信息）及遗留静态内容兼容；C++ 引擎采用严格的 `L0–L3` 四层单向依赖架构与 `CMake + Ninja + CMakePresets.json` 构建体系。

---

## 四轨导航（4-Track Navigation）

### 🧭 1. 新手 3 赛道分流 (Newcomer 3-Track Router)

根据你的贡献方向选择最短路径：

- **赛道 A：Lua Mod 创作者（零 C++ 编译）** — 使用 `tools/create_lua_mod.py` 或根级 `main.lua` + 可选 `mod.lua` 创建纯 Lua Mod，配合 VS Code / LuaLS `.d.lua` 自动补全和 `--check-mods` / `ccb_headless` 验证。从[第一次贡献指南（3 赛道入口）](getting-started/first-contribution.md)或 [Lua Platform v1：从零到运行](api/lua/v1/overview.md)开始。
- **赛道 B：C++ 引擎贡献者** — 使用 `CMakePresets.json` + Ninja 构建 `cataclysm-tiles`、`ccb_headless` 与 `tests/standalone/`，遵守 `L0–L3` 四层隔离墙与 `Responsible human` 流程。见[常见贡献任务](getting-started/common-tasks.md)、[老贡献者快速索引](getting-started/experienced-index.md)和[核心开发指南](contributing/core-dev-guide.md)。
- **赛道 C：美术、音频、着色器与本地化** — 制作 Tileset、Soundpack、字体、Gettext `.po` 翻译与 SDL3/SDL_GPU 着色器。见 [Tileset](resources/tiles.md)、[Sound 与 soundpack](resources/sound.md)、[字体](resources/fonts.md)、[SDL3 shader](resources/shaders.md) 与 [翻译流程](resources/translation.md)。

---

### 🌙 2. Lua Platform v1 Modding 与实战 Cookbook

- [Lua Platform v1：从零到运行](api/lua/v1/overview.md)：最小 Mod、可选 `mod.lua`（`ccb.ModDefinition`）、SDK 补全与 `--check-mods` / `ccb_headless` 检查。
- [两阶段生命周期与架构](api/lua/v1/lifecycle-and-architecture.md)：`*.data.lua` 共享有序静态 VM 与每 Mod 隔离运行时 `lua_State`、可信代码标准库、代际安全 `GameHandle`、`ccb.state` 与 `ccb.tasks`。

#### 实战 Cookbook（6 篇专题指南）

- [物品、武器、护甲、多 Pocket 容器、配方与建造](api/lua/v1/cookbook/items-and-recipes.md)
- [主动物品、Buff、突变、CBM、法术与持久任务](api/lua/v1/cookbook/active-items-buffs-and-tasks.md)
- [怪物、特殊攻击、物品组、Mapgen 与脚本刷怪](api/lua/v1/cookbook/monsters-and-mapgen.md)
- [类型化 NPC 对话树、派系、营地与任务](api/lua/v1/cookbook/dialogue-and-missions.md)
- [事件钩子、行为拦截、状态持久化与多人 Co-op 所有权规则](api/lua/v1/cookbook/hooks-state-and-coop.md)
- [CDDA JSON + EOC 到 CCB Lua Platform v1 迁移速查表](api/lua/v1/cookbook/cdda-eoc-migration.md)

---

### 📚 3. Lua Platform v1 7 卷 API 参考 (7-Volume API Reference)

直接从主仓库 `ccb_platform_api_v1.json` 与 `ccb_platform_v1.d.lua` 自动生成：

1. [入口与核心基础类型 (`require("ccb")`, `ModDefinition`, `GameHandle`)](api/lua/v1/reference/entrypoint-and-core.md)
2. [原生内容构建与静态定义 (`ccb.content`)](api/lua/v1/reference/content.md)
3. [运行时回调、生命周期事件与同步钩子 (`ccb.runtime`)](api/lua/v1/reference/runtime-and-events.md)
4. [领域服务大全 (`ccb.services`)](api/lua/v1/reference/services.md)
5. [类型化 NPC 对话系统 (`ccb.dialogue`)](api/lua/v1/reference/dialogue.md)
6. [持久化状态、定时任务与交互界面 (`ccb.state` / `ccb.tasks` / `ccb.presentation`)](api/lua/v1/reference/state-tasks-presentation.md)
7. [完整类与函数字母索引](api/lua/v1/reference/class-index.md)

---

### ⚙️ 4. 四层 C++ 引擎架构、子系统、构建与治理

- **四层架构与核心契约**：[CCB 项目架构](architecture/overview.md)、[项目地图](architecture/project-map.md)、[设计原则与扩展契约](architecture/design-principles.md)、[引擎生命周期](architecture/core-engine-lifecycle.md)、[子系统地图](architecture/subsystem-map.md)、[子系统深潜](architecture/subsystems-deep-dive.md)。
- **游戏核心子系统手册**：[角色与生物](subsystems/character.md)、[物品与容器](subsystems/items.md)、[地图与 Mapgen](subsystems/map.md)、[战斗与伤害](subsystems/combat.md)、[有限水体与气象](subsystems/water.md)、[车辆与部件](subsystems/vehicles.md)。
- **构建、3 层测试与底层 JSON 兼容**：[快速构建与 CMakePresets](build/overview.md)、[验证快速入口](validation/quickstart.md)、[测试策略](validation/testing.md)、[JSON 契约总览](json/overview.md)（底层配置与遗留兼容）、[JSON 对象类型注册表](reference/json-object-types.md)。
- **治理与 AI 辅助开发**：[Responsible human 与贡献责任](contributing/responsible-human.md)、[AI 辅助开发与防巨石柱治理](contributing/ai-assisted-development.md)、[文档策略](contributing/documentation-policy.md)。
