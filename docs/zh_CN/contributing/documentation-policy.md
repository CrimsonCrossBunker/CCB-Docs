---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.documentation-policy
title: 文档政策
language: zh_CN
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- GOVERNANCE.md
- ai/docs-impact.yml
- ai/generated-files.yml
source_symbols: []
source_queries:
- CCB-Docs
source_fingerprint: 904c700c423404635581a8bb5b915cdc878bbf552cbabc15f42d2a994be1d229
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 18b90bc5d3201664d454f73e86d45103515abdd08e801524ba112bdf25f398fb
prerequisites:
- home
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: documentation-policy
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/documentation-policy/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/documentation-policy/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/documentation-policy/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/documentation-policy/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/GOVERNANCE.md
- path: ai/docs-impact.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/docs-impact.yml
- path: ai/generated-files.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/generated-files.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.documentation-policy%29%3A+&body=Document+ID%3A+contributing.documentation-policy%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 文档政策与改文档 3 步走

`CCB-Docs` 是 CCB 的正式教程和 API 字典站，但**游戏代码永远比文档更权威**。正文如果和源码对不上，先把页面标成过期（`stale`），再按源码修好——不要为了迁就文档去改游戏行为。

---

## 1. 什么事听谁的？

| 主题 | 以哪里为准 |
| --- | --- |
| 游戏实际行为 | `Cataclysm-Cleanwater-Bomb` 源码和测试 |
| Lua Platform v1 接口 | `data/lua/types/ccb_platform_v1.d.lua`、C++ 注册与 `data/lua/reference/` 清单 |
| 编译与检查规则 | CI、`CMakePresets.json`、`CMakeLists.txt`、`Makefile`、Gradle |
| 贡献与治理政策 | 主仓库 `AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md` |
| 教程、解释与导航 | `CCB-Docs`（按上面几项核验） |

## 2. 改了游戏源码，在文档仓要做哪 3 步？

主仓 PR 自己过完测试就能独立合并，不用等文档 PR 互锁。合入之后，在 `CCB-Docs` 按这 3 步单向刷新：

1. **改内容或重新生成字典**：如果改了 Lua 接口，先跑 `scripts/generate_lua_platform_v1_reference.py --source-repo <CCB>`；如果是教程或指南，**同时更新 `docs/zh_CN/` 和 `docs/en/` 两份文件**。
2. **刷新目录与索引**：改 `docs-catalog.yml` 里的 `verified_commit`、`verified_at` 与摘要指纹，然后跑 `scripts/generate_catalog.py`。
3. **跑一遍门禁再提交**：跑 `scripts/check_catalog.py`、`scripts/check_examples.py` 和 `scripts/build_site.py --strict`，确认零死链、零缺失标记。

> **别在主仓 `doc/` 加新散文**：主仓库 `doc/` 现在只保留 `doc/cataclysm-tiles.6` 和 `doc/CHANGELOG_GUIDELINES.md`。

## 3. 本站写作与双语规矩

- **短小好懂**：先用人话讲清“干嘛用 / 什么时候用”；每个代码块尽量 **5–15 行**，**硬上限不超过 20 行**（单独的地图字符画除外）；讲清必填/可选、默认值、返回值和常见坑。
- **双语同步**：`zh_CN` 是主语言，所有正式（`active`）页面都要有配对的 `en` 页面。中文改完后英文最多允许标 `translation-stale` 30 天，逾期会挡住改动该页面或同高风险分组的 PR。未补齐双语的页面保持 `draft`，不进导航、搜索和 AI 索引。
- **不要手改生成文件**：`docs-catalog.yml` 是唯一手工维护的目录。生成的 YAML front matter、`docs/llms*.txt`、`docs/ai/*` 以及生成器输出的 API 参考页，一律靠脚本重新生成。

## 4. 源码漂移与退役页面

每页在 `docs-catalog.yml` 里登记精确的 `source_paths`、`verified_commit`、`verified_at` 和 `source_fingerprint`。只有登记过的源文件真的变了才算漂移，漂移 PR 必须由 `Responsible human` 审阅，绝不自动合并。

本站已彻底转向 **Lua Platform v1**，不再保留 EOC、Lua v5 或旧迁移台账正文。少数需要留着接住历史外链的页面（如 `cpp/avatar.md`）标记为 `archived`，并排除出导航、搜索和 AI 索引。
