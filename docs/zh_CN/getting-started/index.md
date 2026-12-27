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
translation_source_fingerprint: 9ba7588c534d8ef8b85a47f9e3d39fb6c9282665c4875493f5b1ddb4762f552e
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

不管你是想**马上开玩**、**自己做个 Mod**，还是**顺手帮游戏翻几句中文**，花 5 分钟就能选对入口。

## 选一张卡片直接开始

| 你想做什么 | 从这里开始 | 需要懂 C++ 或编译吗 |
| --- | --- | --- |
| **我是玩家：下载、开玩、装 Mod、修报错** | [安装、运行与排障](install-and-run.md) | 不需要 |
| **我是 Mod 作者：用 Lua 做物品、怪物和剧情** | [Mod 教程](../mods/index.md) → [快速上手](../mods/quickstart.md) | 不需要 |
| **我是翻译者：在 Crowdin 帮游戏润色中文** | [本地化与 Crowdin 指南](../contributing/localization.md) | 不需要 |
| **我想改游戏源码：编译 C++ 或提 PR** | [第一次贡献](first-contribution.md) | 需要基础开发工具 |

## 这个网站分成两半

| 栏目 | 适合什么时候打开 | 里面有什么 |
| --- | --- | --- |
| **教程（一步步学）** | 第一次接触 CCB、想照着做出第一个 Mod，或想了解怎么翻译 | [新手入门](index.md) · [Mod 教程](../mods/index.md) · [本地化指南](../contributing/localization.md) |
| **字典（写代码随时查）** | 已经知道想做什么，只想查某个函数名、参数或游戏事件 | [Mod API 字典](../api/lua/v1/index.md) · [常用速查](../api/lua/v1/cheatsheet.md) · [游戏事件钩子](../api/lua/v1/hooks-reference.md) |

> **小建议**：第一次写 Mod 先跟着 [Mod 教程](../mods/index.md) 跑通小例子；写到具体功能忘了参数，再切到 [Mod API 字典](../api/lua/v1/index.md) 搜索。

## 常用传送门

- **下载游戏**：[GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases)
- **玩家官网**：[crimsoncrossbunker.github.io](https://crimsoncrossbunker.github.io/)
- **主游戏仓库**：[CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)
- **在线翻译（Crowdin）**：[cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **翻译同步仓库**：[CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)

> 如果你以前熟悉 CDDA/CBN，想直接看 CCB 改了哪些核心规矩，可以直接跳去 [老贡献者快速索引](experienced-index.md)。若发现某篇文档和当前源码不一致，以 [主游戏仓库](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb) 为准，欢迎按 [文档政策](../contributing/documentation-policy.md) 提 Issue 或帮我们顺手修正。
