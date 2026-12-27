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
translation_source_fingerprint: bd271b8c27a876f690405471a2349eacd2aee252af3a8808dc9c2c7a4d341cf8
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

# 文档政策

`CCB-Docs` 是 CCB 的正式教程、解释、架构、API 参考与导航站，但它不与游戏主仓库平分权威。

## 权威模型

| 主题 | 权威来源 |
| --- | --- |
| 运行时行为 | `Cataclysm-Cleanwater-Bomb` 源码与测试 |
| Lua Platform v1 契约 | `data/lua/types/ccb_platform_v1.d.lua`、原生注册与 `data/lua/reference/` 清单 |
| 构建与验证 | CI、`CMakePresets.json`、`CMakeLists.txt`、`Makefile`、Gradle 与仓库验证器 |
| 贡献与治理 | 主仓库 `AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md` |
| 教程、解释与导航 | `CCB-Docs`（并按上述权威核验） |

正文与源码契约冲突时，必须将页面标为 `stale`、移出 AI 索引并按源码修复；不得为了迁就文档而修改运行时行为。

## 单向同步模型

`CCB-Docs` 采用**主仓库自闭环合并 + 文档仓单向拉取刷新**：

1. **主仓库独立合并**：`Cataclysm-Cleanwater-Bomb` 的源码与契约 PR 只需通过自身仓库的独立校验（例如 `lua-contract` 与本地 `tools/agent/` 门禁）即可合并，不与未合并的文档 Draft PR 互锁。
2. **文档仓单向刷新**：主仓库合入后，`CCB-Docs` 从目标合并 commit 单向刷新派生参考与目录：
   - 运行 `scripts/generate_lua_platform_v1_reference.py --source-repo <CCB>` 刷新 Lua Platform v1 API 字典；
   - 运行 `scripts/generate_catalog.py` 重新生成 front matter、`docs/llms*.txt` 与 `docs/ai/` 索引；
   - 运行 `scripts/check_catalog.py` 校验双语配对、覆盖率与派生输出一致性。
3. **主仓 `doc/` 边界**：不要在主仓库 `doc/` 新增说明散文；目前主仓 `doc/` 仅保留 `doc/cataclysm-tiles.6` 与 `doc/CHANGELOG_GUIDELINES.md`。

## 双语发布与翻译债务

所有 `active` 页面必须同时提供 `zh_CN`（主语言）与 `en`（英文配对）。中文更新后，英文最多可标记 `translation-stale` 30 天并由维护工作流创建跟踪 Issue；逾期仅阻塞修改该双语对或同一高风险 `risk_group` 的 PR。未完成双语的页面保持 `draft`，不进入正式导航、搜索与 AI 索引。

## 源码漂移与生成文件

每页在 `docs-catalog.yml` 中声明精确的 `source_paths`、`verified_commit`、`verified_at` 与 `source_fingerprint`。仅声明路径变化才构成漂移；无实际变化不创建 PR，漂移更新始终由 `Responsible human` 审阅且绝不自动合并。

`docs-catalog.yml` 是唯一手工维护的机器目录；严禁手改生成的 YAML front matter、`docs/llms*.txt`、`docs/ai/*` 或 `generate_lua_platform_v1_reference.py` 生成的参考页。

## 精简与退役策略

本站已全面转向当前 **Lua Platform v1** 时代，不再保留 EOC、Lua v5 或旧迁移台账的过时文档正文。少数需要兼容历史外链的已退役架构概念（如 `cpp/avatar.md`）可通过 `status: archived`、`doc_type: archive` 保留重定向/说明桩，但必须从导航、搜索与 AI 索引中排除。
