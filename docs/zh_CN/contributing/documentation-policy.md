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
- doc/migration/markdown-inventory.schema.json
source_symbols: []
source_queries: []
source_fingerprint: e56630bbc1ad946866b6b59d51215489a53688881831d3b732d530f5ebff7979
authority: governance
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 684bf612a1677620bc3ac82d406f92498db294e19eed91c1276ae97acd43885d
prerequisites:
- home
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/GOVERNANCE.md
- path: ai/docs-impact.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/docs-impact.yml
- path: ai/generated-files.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/generated-files.yml
- path: doc/migration/markdown-inventory.schema.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/doc/migration/markdown-inventory.schema.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.documentation-policy%29%3A+&body=Document+ID%3A+contributing.documentation-policy%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 文档政策

CCB-Docs 是正式的教程、解释、架构、参考与导航站，但它不与游戏仓库平分权威。

## 权威模型

| 主题 | 权威来源 |
| --- | --- |
| 运行时行为 | CCB 源码与测试 |
| Lua 与 JSON API 契约 | `ccb_platform_v1.d.lua`、LuaLS 声明、生成清单与 Schema |
| 构建与验证 | CI、CMake、Makefile、Gradle、仓库验证器 |
| 贡献与治理 | CCB `AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md` |
| 解释与导航 | CCB-Docs，并按上述来源核验 |

正文与源码契约冲突时，必须将页面标为 `stale`、移出 AI 索引并修复。不得为了匹配文档而改变运行时行为。

## 单向同步模型（废除跨仓库 Draft PR 流程）

CCB-Docs 废除早期“源码 PR 与跨仓库文档 Draft PR 双向互锁（`pending_source_pr` / `bilingual_draft`）”流程，改用**主仓库自闭环合并 + CCB-Docs 单向拉取刷新**：

1. **主仓库独立合并**：`Cataclysm-Cleanwater-Bomb` 的源码与契约 PR 只需通过自身仓库的独立校验（特别是自包含的 `lua-contract` 检查与本地 `AGENTS.md`/Schema 检查）即可合并，不再等待或绑定未合并的 `CCB-Docs` Draft PR。
2. **文档仓库单向同步**：主仓库合入后，`CCB-Docs` 直接从目标合并 commit 单向拉取权威源码信息，更新对应条目的 `verified_commit`、`verified_at`、`source_paths`、`source_fingerprint` 与正文，然后用一条命令流刷新并校验派生参考页与目录：
   - 运行 `scripts/generate_json_eoc_reference.py --source-repo <CCB>` 刷新 JSON 对象类型注册表；
   - 运行 `scripts/generate_catalog.py` 重新生成 front matter 与站点索引；
   - 运行 `scripts/check_catalog.py --source-repo <CCB>` 一次性核验指纹、符号、双语配对与目录一致性。
3. **不保留互锁挂起状态**：日常同步中的 `pending_source_pr` 保持 `null`，避免跨仓库相互阻塞。

## 双语发布与翻译债务

新 `active` 页面首次发布必须同时包含中文与英文。中文更新后，英文可标记 `translation-stale` 最多 30 天并由维护工作流建立跟踪 Issue。逾期只阻止修改该双语对或同一高风险 `risk_group` 的 PR，不阻止无关修复。未完成双语的页面保持 `draft`，不进入正式导航、搜索与 AI 索引。

## 源码漂移与生成内容

每页在 `docs-catalog.yml` 中声明精确的 `source_paths`、核验 commit/日期和 `source_fingerprint`。只有这些路径变化才构成漂移；主仓库的无关 commit 不会令全部页面失效。无实际变化不得创建 Bot PR；漂移更新合并为一个 PR，经 Responsible human 审阅，绝不自动合并。

`docs-catalog.yml` 是唯一手工维护的机器目录，并生成导航、双语映射、搜索/AI/归档策略、redirect、sitemap 元数据、`llms.txt` 与 JSON 索引。应修改 catalog 或生成器，不得手改派生文件。

## 归档与旧路径

已停用特性（如 Lua API v5、EOC 体系、`class avatar`）与旧迁移路径通过 `status: archived`、`doc_type: archive` 保留原有 URL 以避免 404，同时从导航、搜索与 AI 索引中彻底排除，并在正文提供指向替代页面（如 `Lua Platform v1` 或 `Character`）的迁移提示。
