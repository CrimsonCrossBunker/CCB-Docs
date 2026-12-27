---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.index
title: Mod 教程目录
language: zh_CN
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/mods/Lua_First_Example/README.md
- data/mods/Lua_First_Example/main.lua
source_symbols:
- require("ccb")
- ccb.ModDefinition
source_queries: []
source_fingerprint: ce9b0ad8b4de05dc1872fc4e1678abc682ea8a80b95d3d0da951368d83f33fcf
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9aaa4ca8b67cc29ed50e72af949fc67977b462ad5640a27fa7f6fb770d29175b
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/mods/Lua_First_Example/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/README.md
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.index%29%3A+&body=Document+ID%3A+mods.index%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod 开发学习路线图

想给《大灾变：净化协议》加一件自己设计的小玩意、一套多层战术护甲、一段有分支奖励的 NPC 对话，甚至一座荒野中继站或近地轨道舱？你不需要编译 C++，也不用写 `modinfo.json` 或旧式 JSON 事件链——只要一点点 Lua 5.4，就能用游戏内置的 `require("ccb")` 直接开工。

本栏目按仿照 Ren'Py 官方文档的节奏组织：**先讲清系统在引擎里的工作规则与边界，再给一段带中文注释的可运行短代码，紧接着列出完整参数、精确默认值与排错要点**。全套教程共分 **5 大分组、20 篇专题章节**，把静态内容构建器与全部 68 个运行时玩法服务模块完整串成体系。

## 三条推荐阅读路线

不必一次性从头读到尾，按你此刻最想做的目标挑一条路线就能最快看到成果：

- **零基础 30 分钟上手**：[10 分钟做出第一个 Mod](quickstart.md) → [Mod 目录与加载规则](layout-and-loading.md) → [调试、热重载、补全与测试](debugging-and-testing.md)。半小时内跑通建目录、写欢迎语、做自定义物品与免重启热重载。
- **纯内容/装备/地图作者**：[10 分钟做出第一个 Mod](quickstart.md) → [修改原版与多语言](editing-vanilla-and-i18n.md) → [普通物品、工具与批量配置](content-data-lua.md) → [武器、枪械与弹药弹匣](weapons-guns-and-ammo.md) · [护甲穿戴与多口袋容器](armor-and-pockets.md) · [合成配方、拆解与建造](recipes-and-construction.md) → [怪物、掉落表与大地图尸潮](monsters-loot-and-hordes.md) → [局部地图、坐标与建筑生成](local-map-and-mapgen.md) · [大地图、功能区与天气气候](overmap-zones-and-weather.md)。专注用 `.data.lua` 批量扩展装备、配方、怪物和地图建筑。
- **深度玩法脚本与 UI 作者**：[10 分钟做出第一个 Mod](quickstart.md) → [Mod 目录与加载规则](layout-and-loading.md) → [角色属性、技能与日常活动](scripting-and-services.md) → [状态效果、突变与仿生插件](effects-mutations-and-bionics.md) · [法术系统、附魔与武术流派](spells-and-martial-arts.md) → [NPC、队友、派系与营地](npcs-factions-and-camps.md) · [对话树、动态台词与任务链](dialogue-and-mapgen.md) → [弹窗菜单、画布与音效贴图](ui-canvas-and-media.md) → [事件钩子、存档迁移与联机](native-hooks-and-events.md) → [调试、热重载、补全与测试](debugging-and-testing.md)。深入掌握动态逻辑、自定义画布窗口、跨 Mod 钩子与确定性自动化测试。

## 全套二十章教程总览

### 起步与基础

| 教程章节 | 读完本章你将亲手做出 | 配套速查字典 |
| --- | --- | --- |
| [10 分钟做出第一个 Mod](quickstart.md) | 做出开新档欢迎语、带跨存档祈愿计数的幸运净水吊坠，以及开局就能搓出来的合成配方。 | [入口与基础类型](../api/lua/v1/reference/entrypoint-and-core.md) · [常用写法速查](../api/lua/v1/cheatsheet.md) |
| [Mod 目录与加载规则](layout-and-loading.md) | 搭好模块化多文件 Mod 目录，配置 `mod.lua` 依赖与互斥关系，分清加载期注册与运行期回调的边界。 | [入口与基础类型](../api/lua/v1/reference/entrypoint-and-core.md) · [事件回调与数据](../api/lua/v1/reference/runtime-and-events.md) |
| [修改原版与多语言](editing-vanilla-and-i18n.md) | 用 `copy_from` 与增量继承无损微调原版设定，提取多语言翻译词条并在运行时动态拼接本地化文本。 | [定义游戏内容](../api/lua/v1/reference/content.md) · [时间、弹窗与工具](../api/lua/v1/reference/services-utility.md) |

### 物品、装备与制造

| 教程章节 | 读完本章你将亲手做出 | 配套速查字典 |
| --- | --- | --- |
| [普通物品、工具与批量配置](content-data-lua.md) | 用有序 `.data.lua` 批量注册零件、电池充能工具与物品分类，并在脚本中精确换算质量、体积与能量单位。 | [定义游戏内容](../api/lua/v1/reference/content.md) · [物品、背包与交易](../api/lua/v1/reference/services-items.md) |
| [武器、枪械与弹药弹匣](weapons-guns-and-ammo.md) | 设计带隔格长柄与战技的近战利刃，打造支持可拆卸弹匣、多射击模式、改装配件槽与定制弹药的远程枪械。 | [定义游戏内容](../api/lua/v1/reference/content.md) · [战斗、怪物与法术](../api/lua/v1/reference/services-combat.md) |
| [护甲穿戴与多口袋容器](armor-and-pockets.md) | 制作分部位多层材质防弹背心、硬壳防水密封水壶、快拔刀鞘枪套与随装填量平滑计算累赘的战术背包。 | [定义游戏内容](../api/lua/v1/reference/content.md) · [物品、背包与交易](../api/lua/v1/reference/services-items.md) |
| [合成配方、拆解与建造](recipes-and-construction.md) | 编写带工具品质、制造专长与配方书解锁的合成与专属拆解表，并注册可实地分步施工的墙体与家具建造工程。 | [定义游戏内容](../api/lua/v1/reference/content.md) · [物品、背包与交易](../api/lua/v1/reference/services-items.md) |

### 角色、生存与超凡能力

| 教程章节 | 读完本章你将亲手做出 | 配套速查字典 |
| --- | --- | --- |
| [角色属性、技能与日常活动](scripting-and-services.md) | 读写角色四维属性、技能等级经验与心情士气，安全发放背包装备、安排回合定时任务并调度角色持续活动。 | [角色与属性](../api/lua/v1/reference/services-characters.md) · [接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md) |
| [食物医药、生理与伤口医疗](food-medicine-and-wounds.md) | 制作含热量、维生素、保质期与成瘾机制的口粮药剂，调节饥渴疲劳状态并处理肢体流血、感染与伤口包扎。 | [角色与属性](../api/lua/v1/reference/services-characters.md) · [物品、背包与交易](../api/lua/v1/reference/services-items.md) |
| [状态效果、突变与仿生插件](effects-mutations-and-bionics.md) | 给生物挂载限时增益与减益状态，编写进化突变树与主动开关异能，并安装消耗千焦电量的仿生插件系统。 | [角色与属性](../api/lua/v1/reference/services-characters.md) · [战斗、怪物与法术](../api/lua/v1/reference/services-combat.md) |
| [法术系统、附魔与武术流派](spells-and-martial-arts.md) | 设计随等级成长的范围法术与逐格命中回调，配置常驻属性加成的装备附魔，以及带连招招式的自定义武术流派。 | [战斗、怪物与法术](../api/lua/v1/reference/services-combat.md) · [定义游戏内容](../api/lua/v1/reference/content.md) |

### 世界、怪物、载具与特殊环境

| 教程章节 | 读完本章你将亲手做出 | 配套速查字典 |
| --- | --- | --- |
| [怪物、掉落表与大地图尸潮](monsters-loot-and-hordes.md) | 创建带脚本化特殊攻击与效用行为树的新怪物，无损扩展原版战利品掉落池，并在大地图上生成与引导移动尸潮。 | [战斗、怪物与法术](../api/lua/v1/reference/services-combat.md) · [世界、地图与载具](../api/lua/v1/reference/services-world.md) |
| [局部地图、坐标与建筑生成](local-map-and-mapgen.md) | 在现实气泡与全局地图坐标之间安全转换，实时读写地形、家具与场地气体，并用脚本绘制自定义建筑与房间补丁。 | [世界、地图与载具](../api/lua/v1/reference/services-world.md) · [定义游戏内容](../api/lua/v1/reference/content.md) |
| [大地图、功能区与天气气候](overmap-zones-and-weather.md) | 注册野外特殊地点与大地图揭雾检索逻辑，管理玩家物资分拣功能区，并实时读取或覆写天气、温湿度与风力。 | [世界、地图与载具](../api/lua/v1/reference/services-world.md) · [时间、弹窗与工具](../api/lua/v1/reference/services-utility.md) |
| [载具改装与近地轨道太空](vehicles-and-space.md) | 拼装自定义载具零件与整车原型，在脚本中检查油电动力与货舱物资，并计算近地轨道、地月位置、辐射与大气环境。 | [世界、地图与载具](../api/lua/v1/reference/services-world.md) · [定义游戏内容](../api/lua/v1/reference/content.md) |

### NPC、界面与工程进阶

| 教程章节 | 读完本章你将亲手做出 | 配套速查字典 |
| --- | --- | --- |
| [NPC、队友、派系与营地](npcs-factions-and-camps.md) | 生成带专属职业、出生装备与商店货架的 NPC，招募并指挥随行队友，管理派系外交关系与幸存者营地运作。 | [NPC、派系与任务](../api/lua/v1/reference/services-npcs.md) · [物品、背包与交易](../api/lua/v1/reference/services-items.md) |
| [对话树、动态台词与任务链](dialogue-and-mapgen.md) | 搭建带口才检定与分支奖励的 NPC 对话树，注入随机背景传闻片段，并串联带地图目标指引的多阶段任务链。 | [NPC 对话接口](../api/lua/v1/reference/dialogue.md) · [对话条件与动作列表](../api/lua/v1/reference/declarative-dialogue.md) |
| [弹窗菜单、画布与音效贴图](ui-canvas-and-media.md) | 弹出录像与联机安全的选择菜单和文本输入框，用自定义画布绘制状态面板，并播放方位音效、设置物品染色与查询贴图。 | [存档、定时与弹窗](../api/lua/v1/reference/state-tasks-presentation.md) · [时间、弹窗与工具](../api/lua/v1/reference/services-utility.md) |
| [事件钩子、存档迁移与联机](native-hooks-and-events.md) | 监听引擎原生事件、用 `ccb_hooks` 开放多 Mod 协作钩子链，安全升级旧版存档数据并编写联机确定性脚本。 | [游戏事件列表](../api/lua/v1/hooks-reference.md) · [钩子进阶与工具库](../api/lua/v1/reference/native-hooks.md) |
| [调试、热重载、补全与测试](debugging-and-testing.md) | 配好编辑器类型补全、游戏内 Lua 控制台与免重启热重载，并用 `ccb_headless` 编写无人值守回归检查与录像验证。 | [常用写法速查](../api/lua/v1/cheatsheet.md) · [游戏接口总览](../api/lua/v1/reference/services.md) |

## 开工前先记住四条铁律

1. **顶部写一句 `local ccb = require("ccb")`**：这是访问全部静态构建器与运行时服务的唯一总入口。每个 Mod 都运行在各自隔离的 Lua 5.4 沙盒中，变量与模块名不会与其他 Mod 冲突；需要跨 Mod 暴露或挂载钩子链时，再加一句 `require("ccb_hooks")`。
2. **一个 `main.lua` 即可成包**：CCB 原生识别文件夹下的 `main.lua` 与可选的 `mod.lua`，不再使用 `modinfo.json`、`game.*` 全局表或 EOC 事件链。
3. **静态设定放 `.data.lua`，动态交互放 `main.lua`**：数量庞大的材料、枪械、护甲、怪物与地形推荐开启 `ordered_data_files = true` 写进 `.data.lua`，直接享受引擎二进制缓存加速；事件回调、物品主动使用逻辑、定时任务与弹窗菜单则注册在 `main.lua` 中。任何字段拼错都会在加载时清晰报错并完整回滚。
4. **先验句柄有效性，再看返回结果 `res.ok`**：活体角色、怪物与具体物品实例都用带代数校验的 `GameHandle` 表示，操作前先判断 `handle:is_valid()`，且绝不把句柄写进存档表。绝大多数修改游戏状态的服务调用都会返回 `CcbResult`，养成 `if not res.ok then return end` 的习惯最省心。

## 教程、常见做法与 API 字典如何配合

- **Mod 教程**：本栏目的 20 章系统课程，适合边学原理边把完整功能亲手搭出来。
- **常见功能做法**：已经熟悉基础规则、想按具体玩法场景直接找 10 行短代码参考时，可查阅 [Mod API 首页](../api/lua/v1/index.md#companion-guides) 下的专题示例与旧版迁移说明。
- **Mod API 字典**：由 CCB 源码类型声明自动生成并校对，涵盖[游戏接口总览](../api/lua/v1/reference/services.md)、[定义游戏内容](../api/lua/v1/reference/content.md)、[游戏事件列表](../api/lua/v1/hooks-reference.md)与[全部类与函数索引](../api/lua/v1/reference/class-index.md)。写代码忘掉某个字段名或单位时随时按 `/` 搜索。

## 可直接对照的完整示例工程

- **极简双文件示例**：文档仓库 `examples/complete-lua-mod/`（仅含 `mod.lua` 与 `main.lua`）。
- **教程配套分层工程**：文档仓库 `examples/lua-tutorial-mod/`（包含 `mod.lua`、`*.data.lua`、自定义物品与配方、存档计数、定时任务和选项弹窗）。
- **游戏源码全功能范例**：CCB 仓库 `data/mods/Lua_First_Example/`。

准备好了吗？打开你的编辑器，直接进入第一站：**[10 分钟做出第一个 Mod](quickstart.md)**！
