---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.overview
title: 新手入门与双轨文档导航
language: zh_CN
status: active
doc_type: tutorial
audiences:
- new-contributor
- mod-author
- experienced-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- README.md
- AGENTS.md
- CONTRIBUTING.md
- CMakePresets.json
source_symbols:
- cataclysm-tiles
- ccb_headless
source_queries:
- dev-fast
- dev-headless
source_fingerprint: 7768c1123bfdcbe39b2c22297783cd1b465d0879b7af98b11d5a21eb64d633cb
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9ed98984bc7c43db4a1311b1a74ef3d9a29fac135ae501fb8f13ecfe5a8bde76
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/README.md
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.overview%29%3A+&body=Document+ID%3A+getting-started.overview%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 新手入门与双轨文档导航

欢迎来到 **《大灾变：净化协议》（Cataclysm: Cleanwater Bomb，简称 CCB）** 开发者与创作者文档站。

CCB 是独立维护的 *Cataclysm* 分支，围绕现代工程与创作者体验构建：**四层单向依赖架构（`L0–L3`）**、**`CMake + Ninja + CMakePresets.json` 构建体系**、**SDL3 唯一图形与音频后端**、**`Lua Platform v1`（`require("ccb")`）唯一内容与脚本平台**，以及 **Crowdin + `CCB-Translations` 自动化多语言流水线**。EOC（`effect_on_condition`）、Lua v5/`game.*`、`SDL2` 与终端 `CURSES`/`ImTui` 均已退役或移除。

## 如何阅读本站（Ren'Py 风格双轨结构）

本站借鉴 Ren'Py 文档的**双轨心智模型**，把“带你一步步做出来”和“随时精准查定义”彻底分开：

| 轨道 | 适合什么时候看 | 核心栏目 |
| --- | --- | --- |
| **轨道一：渐进式教程** | 首次接触 CCB、想从零写第一个 Mod、想了解如何提交 PR 或参与翻译 | [新手入门](index.md) · [Mod 教程](../mods/index.md) · [贡献与本地化](../contributing/responsible-human.md) |
| **轨道二：完整参考字典** | 已知概念，只想查函数签名、生命周期、Hooks、架构边界或构建参数 | [Mod API 字典](../api/lua/v1/overview.md) · [架构与子系统](../architecture/overview.md) · [构建与验证](../build/overview.md) · [运维与资源](../resources/tiles.md) |

> **阅读建议**：如果你是第一次做 CCB Mod，先通读 [Mod 教程](../mods/index.md) 写完可运行的最小示例；遇到具体字段或函数签名时，再切到 [Mod API 字典](../api/lua/v1/overview.md) 精确检索。

## 按角色快速直达

| 你的目标 | 推荐起点 | 是否需要编译 C++ |
| --- | --- | --- |
| **玩家 / 测试者**：下载启动、排查闪退或验证 Mod | [安装、运行与排障](install-and-run.md) | 否 |
| **Mod 创作者**：用 Lua 新增物品、配方、怪物、事件或对话 | [Mod 教程总览](../mods/index.md) → [快速上手](../mods/quickstart.md) | 否 |
| **翻译贡献者**：在 Crowdin 上翻译游戏文本 | [本地化与 Crowdin 指南](../contributing/localization.md) | 否 |
| **C++ 引擎贡献者**：修改仿真逻辑、Lua 绑定、前端或提交 PR | [第一次贡献（三轨导航）](first-contribution.md) → [核心开发指南](../contributing/core-dev-guide.md) | 是 |
| **熟悉 CDDA/CBN 的老贡献者**：快速掌握 CCB 核心分歧 | [老贡献者快速索引](experienced-index.md) | 视任务而定 |

## 常用外部入口

- **主游戏仓库**：[CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)
- **版本下载**：[GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases)
- **Crowdin 翻译平台**：[cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **翻译同步仓库**：[CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)
- **官方网站（玩家入口）**：[crimsoncrossbunker.github.io](https://crimsoncrossbunker.github.io/)

> 本站只做解释、教程与索引，**不覆盖源码契约**。若某页与 `Cataclysm-Cleanwater-Bomb` 的源码、测试、Schema 或 `data/lua/types/ccb_platform_v1.d.lua` 冲突，请以主仓库为准并按 [文档政策](../contributing/documentation-policy.md) 修正文档。
