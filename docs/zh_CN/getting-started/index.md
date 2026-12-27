---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.overview
title: 欢迎与入门指南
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
translation_source_fingerprint: 0fb0d87a2a31e31749e541bade30501ca6112779983f0736a7aa359349af9262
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

# 欢迎来到《大灾变：净化协议》文档

**《大灾变：净化协议》（Cataclysm: Cleanwater Bomb，简称 CCB）** 是一款开放世界末日生存游戏，基于 *Cataclysm* 独立维护，重点把画面、Mod 开发和多语言翻译做得更省心、更好上手。

不管你是想**马上开玩**、**自己做个 Mod**，还是**顺手帮游戏翻几句中文**，这里都能找到最短的路径。

## 选一条路直接开始

| 你想做什么 | 从这里开始 | 需要懂 C++ 或编译吗 |
| --- | --- | --- |
| **下载、开玩、装 Mod 或修报错** | [安装、运行与排障](install-and-run.md) | 不需要 |
| **用 Lua 做自己的物品、怪物、剧情和事件** | [Mod 教程](../mods/index.md) → [快速上手](../mods/quickstart.md) | 不需要 |
| **写 Mod 时查函数怎么调用、参数是什么** | [Mod API 字典](../api/lua/v1/index.md) · [速查手册](../api/lua/v1/cheatsheet.md) | 不需要 |
| **在 Crowdin 上帮游戏翻译（零代码）** | [本地化与 Crowdin 指南](../contributing/localization.md) | 不需要 |

## 这个网站怎么用？

本站分成两半，按你的当下需要切换就行：

| 栏目 | 适合什么时候打开 | 里面有什么 |
| --- | --- | --- |
| **教程（一步步学）** | 第一次接触 CCB、想照着做出第一个 Mod，或者想学怎么参与翻译 | [新手入门](index.md) · [Mod 教程](../mods/index.md) · [本地化指南](../contributing/localization.md) |
| **字典（写代码随时查）** | 已经知道自己想做什么，只想快速查某个函数名、参数或游戏事件怎么写 | [Mod API 字典](../api/lua/v1/index.md) · [常用速查](../api/lua/v1/cheatsheet.md) · [游戏事件钩子](../api/lua/v1/hooks-reference.md) |

> **小建议**：第一次写 Mod 时，先跟着 [Mod 教程](../mods/index.md) 敲完一个能跑的小例子；写到具体功能想不起来函数名时，再切去 [Mod API 字典](../api/lua/v1/index.md) 搜索。

## 常用传送门

- **下载游戏**：[GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases)
- **玩家官网**：[crimsoncrossbunker.github.io](https://crimsoncrossbunker.github.io/)
- **主游戏仓库**：[CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)
- **在线翻译（Crowdin）**：[cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **翻译同步仓库**：[CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)

## 想参与改源码？

如果你打算自己编译游戏、改 C++ 引擎代码，或者以前就熟悉 CDDA/CBN 想看看 CCB 改了哪些地方，可以从下面这些开发文档继续：

- **第一次提交代码 / 本地编译**：[第一次贡献](first-contribution.md) → [核心开发指南](../contributing/core-dev-guide.md)
- **老玩家 / 老开发者看重点差异**：[老贡献者快速索引](experienced-index.md)
- **深入查代码结构与打包流程**：[架构概览](../architecture/overview.md) · [构建说明](../build/overview.md) · [贴图与资源](../resources/tiles.md) · [贡献与负责人说明](../contributing/responsible-human.md)

> 如果某篇文档写的内容和实际游戏代码对不上，以 [主游戏仓库](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb) 的代码为准；欢迎按 [文档维护说明](../contributing/documentation-policy.md) 提 Issue 或帮我们顺手修好它。
