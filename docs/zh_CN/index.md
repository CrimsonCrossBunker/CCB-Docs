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
translation_source_fingerprint: 37ada2aec32efb44be5c87b41c1f2419d718e0354aba1c805797a56da0a7cec3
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

<section class="ccb-hero" aria-label="文档中心简介" markdown="1">

Cataclysm: Cleanwater Bomb · Lua Platform v1
{ .ccb-hero__eyebrow }

# CCB 开发者文档中心 { .ccb-hero__title }

面向 Mod 创作者、引擎贡献者与本地化协作者的双轨文档站。**Lua Platform v1**（`require("ccb")`、`mod.lua` + `*.data.lua` + `main.lua`）是 CCB 唯一受支持的脚本与内容扩展契约；C++ 引擎遵循严格的 `L0–L3` 四层架构与 `CMake + Ninja + CMakePresets.json` 构建体系。
{ .ccb-hero__lead }

<div class="ccb-hero__actions" markdown="1">
[开始 Mod 教程](mods/index.md){ .ccb-btn .ccb-btn--primary }
[查阅 API 字典](api/lua/v1/index.md){ .ccb-btn .ccb-btn--secondary }
[新手入门](getting-started/index.md){ .ccb-btn .ccb-btn--secondary }
</div>

</section>

## 选择你的学习轨道

<div class="ccb-track-grid" markdown="1">

<div class="ccb-track-card ccb-track-card--tutorial" markdown="1">
<span class="ccb-track-badge">轨道一 · 渐进式教程</span>

### 从零上手与实战开发

按步骤从运行环境、最小 Lua Mod、声明式内容与运行时逻辑，一路进阶到原生 Hook、对话树、调试测试与社区贡献。

- [新手入门：概览、安装与三层测试](getting-started/index.md)
- [安装、运行与常见问题排错](getting-started/install-and-run.md)
- [Mod 开发学习路线图](mods/index.md)
- [10 分钟做出第一个 Mod](mods/quickstart.md)
- [`.data.lua` 声明式内容与多语言文本](mods/content-data-lua.md)
- [脚本逻辑、持久化与交互界面](mods/scripting-and-services.md)
- [原生 Hook 与事件驱动开发](mods/native-hooks-and-events.md)
- [贡献流程与 `Responsible human` 政策](contributing/responsible-human.md)
- [Crowdin 与 `CCB-Translations` 本地化指南](contributing/localization.md)

</div>

<div class="ccb-track-card ccb-track-card--reference" markdown="1">
<span class="ccb-track-badge">轨道二 · 完整参考字典</span>

### 精确签名、Hook 与引擎参考

由 CCB 契约文件（`ccb_platform_api_v1.json`、`ccb_platform_v1.d.lua`、`ccb_hooks.d.lua`）生成的速查字典，适合写代码时随时检索。

- [Mod API 字典总入口](api/lua/v1/index.md)
- [常用模式与签名速查表（Cheatsheet）](api/lua/v1/cheatsheet.md)
- [原生 Hook 与事件字典](api/lua/v1/hooks-reference.md)
- [领域服务参考（`ccb.services`）](api/lua/v1/reference/services.md)
- [原生内容构建器参考（`ccb.content`）](api/lua/v1/reference/content.md)
- [完整类、别名与函数索引](api/lua/v1/reference/class-index.md)
- [四层 C++ 引擎项目地图](architecture/project-map.md)

</div>

</div>

## 按角色快速入口

<div class="ccb-role-grid" markdown="1">

<div class="ccb-role-card" markdown="1">
玩家 / 新手
{ .ccb-role-card__tag }

### 我是玩家 / 新手

快速了解 CCB 项目结构、运行与排错方式，以及首次参与贡献的最短路径。

[新手入门](getting-started/index.md) · [安装与运行](getting-started/install-and-run.md)
</div>

<div class="ccb-role-card" markdown="1">
Lua Mod 作者
{ .ccb-role-card__tag }

### 我想做 Mod

无需编译 C++：用 `mod.lua`、`*.data.lua` 和 `main.lua` 打造内容，配合 LuaLS 与无头测试快速迭代。

[快速开始](mods/quickstart.md) · [调试与测试](mods/debugging-and-testing.md)
</div>

<div class="ccb-role-card" markdown="1">
API 查阅者
{ .ccb-role-card__tag }

### 我想查 API

按任务直达 `require("ccb")` 签名、`GameHandle`、`CcbResult`、原生 Hook 载荷与类型定义。

[速查表](api/lua/v1/cheatsheet.md) · [Hook 字典](api/lua/v1/hooks-reference.md)
</div>

<div class="ccb-role-card" markdown="1">
引擎 / 本地化贡献者
{ .ccb-role-card__tag }

### 我想贡献代码 / 翻译

遵循 `L0–L3` 架构边界、快速门禁与 Crowdin / `CCB-Translations` 翻译协作流程。

[核心开发指南](contributing/core-dev-guide.md) · [本地化指南](contributing/localization.md)
</div>

</div>

## 引擎、构建与生态

<div class="ccb-section-grid" markdown="1">

<div class="ccb-mini-card" markdown="1">

### 架构与子系统

- [CCB 项目架构总览](architecture/overview.md)
- [设计原则与扩展契约](architecture/design-principles.md)
- [子系统地图](architecture/subsystem-map.md)
- [角色与生物](subsystems/character.md) · [物品与容器](subsystems/items.md)
- [地图与 Mapgen](subsystems/map.md) · [战斗与伤害](subsystems/combat.md)
- [有限水体](subsystems/water.md) · [车辆与部件](subsystems/vehicles.md)

</div>

<div class="ccb-mini-card" markdown="1">

### 构建与验证

- [CMakePresets 构建总览](build/overview.md)
- [验证快速入口](validation/quickstart.md)
- [三层测试策略](validation/testing.md)
- [调试指南](validation/debugging.md)
- [平台支持矩阵](platforms/matrix.md)

</div>

<div class="ccb-mini-card" markdown="1">

### 运维与资源

- [Crowdin 与本地化流程](resources/translation.md)
- [Tileset](resources/tiles.md) · [音频与 Soundpack](resources/sound.md)
- [字体](resources/fonts.md) · [SDL3 着色器](resources/shaders.md)
- [打包](operations/packaging.md) · [发布流程](operations/releases.md)
- [安全与许可证](governance/security-license.md)

</div>

</div>

<div class="ccb-home-note" markdown="1">
**快捷键提示**：按 `/` 聚焦全站搜索（支持中英文检索），按 `Alt+L` 切换中英文对应页面，按 `Alt+I` 报告当前页面问题。
</div>
