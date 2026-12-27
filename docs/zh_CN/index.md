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
- 4-Layer Architecture Wall
- Authority model
- Platform v1
source_fingerprint: 7f1e6b92068944be46c3b750bd0eaf5324012200529a4d8d1431e66d050acc12
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 75f14159d784e9736c5b20327a537f854526d34a431d9b78c2f1c50cd2f619e4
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/GOVERNANCE.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28home%29%3A+&body=Document+ID%3A+home%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

<section class="ccb-hero" aria-label="文档简介" markdown="1">

大灾变：净化协议 · 官方文档
{ .ccb-hero__eyebrow }

# 《大灾变：净化协议》（CCB）文档 { .ccb-hero__title }

想玩游戏、做自己的 Mod，或者写代码时查 API？从这里选一条路直接开始。
{ .ccb-hero__lead }

<div class="ccb-hero__actions" markdown="1">
[开始做 Mod](mods/index.md){ .ccb-btn .ccb-btn--primary }
[查 API 字典](api/lua/v1/index.md){ .ccb-btn .ccb-btn--secondary }
[新手入门](getting-started/index.md){ .ccb-btn .ccb-btn--secondary }
</div>

</section>

## 先选一种读法

<div class="ccb-track-grid" markdown="1">

<div class="ccb-track-card ccb-track-card--tutorial" markdown="1">
<span class="ccb-track-badge">边做边学</span>

### 边做边学（教程）

从下载启动到做出第一件物品、写使用效果、加对话和翻译，跟着短例子一步步做就行。

- [新手入门：认识游戏与文档怎么用](getting-started/index.md)
- [下载、启动游戏与装 Mod](getting-started/install-and-run.md)
- [Mod 教程路线图：每章能做出什么](mods/index.md)
- [快速上手：20 行代码做出第一件物品](mods/quickstart.md)
- [用 `.data.lua` 加食物、武器、配方与怪物](mods/content-data-lua.md)
- [用 `main.lua` 写使用效果、存档数据与选项框](mods/scripting-and-services.md)
- [在游戏事件里插代码（事件钩子）](mods/native-hooks-and-events.md)
- [帮游戏做多语言翻译（Crowdin）](contributing/localization.md)

</div>

<div class="ccb-track-card ccb-track-card--reference" markdown="1">
<span class="ccb-track-badge">写代码速查</span>

### 写代码速查（API 字典）

已经知道自己想做什么，只缺函数名、参数或返回值？直接按玩法功能来查。

- [API 字典首页：按玩法功能直接找](api/lua/v1/index.md)
- [实用小例子（Cookbook）：按场景抄短代码](api/lua/v1/cookbook/items-and-recipes.md)
- [常用代码速查表（复制即改）](api/lua/v1/cheatsheet.md)
- [游戏事件钩子大全](api/lua/v1/hooks-reference.md)
- [角色、物品、地图等常用功能](api/lua/v1/reference/services.md)
- [添加物品、配方、怪物的配置工具](api/lua/v1/reference/content.md)
- [全部类与函数索引（A–Z）](api/lua/v1/reference/class-index.md)

</div>

</div>

## 按身份直接进

<div class="ccb-role-grid" markdown="1">

<div class="ccb-role-card" markdown="1">
玩家与新手
{ .ccb-role-card__tag }

### 玩家与新手

第一次玩 CCB？看怎么下载、启动、装 Mod，以及遇到闪退或报错时怎么解决。

[新手入门](getting-started/index.md) · [安装与运行](getting-started/install-and-run.md)
</div>

<div class="ccb-role-card" markdown="1">
Mod 作者
{ .ccb-role-card__tag }

### Mod 作者

不用编译 C++。用 Lua 写静态配置和动态效果，做出自己的物品、任务、对话和小房间。

[快速上手](mods/quickstart.md) · [调试与热重载](mods/debugging-and-testing.md)
</div>

<div class="ccb-role-card" markdown="1">
翻译与代码贡献者
{ .ccb-role-card__tag }

### 翻译与代码贡献者

不会写代码也能帮忙翻文本；想改游戏本体的话，也能在这里找到开发和提交流程。

[翻译指南](contributing/localization.md) · [参与开发](contributing/core-dev-guide.md)
</div>

</div>

## 参与开发与更多资源

<div class="ccb-section-grid" markdown="1">

<div class="ccb-mini-card" markdown="1">

### 代码结构与游戏系统

- [项目结构总览](architecture/overview.md)
- [设计原则与扩展方式](architecture/design-principles.md)
- [各系统入口](architecture/subsystem-map.md)
- [角色与生物](subsystems/character.md) · [物品与容器](subsystems/items.md)
- [地图与生成](subsystems/map.md) · [战斗与伤害](subsystems/combat.md)
- [有限水体](subsystems/water.md) · [车辆与部件](subsystems/vehicles.md)

</div>

<div class="ccb-mini-card" markdown="1">

### 编译与测试

- [自己编译游戏](build/overview.md)
- [测试快速上手](validation/quickstart.md)
- [测试怎么分层](validation/testing.md)
- [调试排错指南](validation/debugging.md)
- [支持哪些平台](platforms/matrix.md)

</div>

<div class="ccb-mini-card" markdown="1">

### 翻译、美术与发布

- [翻译同步流程](resources/translation.md)
- [贴图集](resources/tiles.md) · [音频与音效包](resources/sound.md)
- [字体](resources/fonts.md) · [着色器](resources/shaders.md)
- [打包](operations/packaging.md) · [发布流程](operations/releases.md)
- [安全与许可证](governance/security-license.md)

</div>

</div>

<div class="ccb-home-note" markdown="1">
**小贴士**：按 `/` 搜索中英文内容，按 `Alt+L` 切换中英文页面，按 `Alt+I` 反馈本页问题。
</div>
