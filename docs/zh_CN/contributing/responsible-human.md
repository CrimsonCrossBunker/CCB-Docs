---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.responsible-human
title: Responsible human 与 AI 辅助贡献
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
- CONTRIBUTING.md
- GOVERNANCE.md
- .github/pull_request_template.md
source_symbols: []
source_queries:
- Responsible human
source_fingerprint: 924fe20a18ba32ff0793ac5b601faf2f8237bb6bd20e8cdadea64cd81a4b2552
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5cf6532447fc88da8f4eb0dad62f8f40f63daff99c84b598b8fdb0e56f4202ab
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
risk_group: governance
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/responsible-human/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/responsible-human/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/responsible-human/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/responsible-human/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/GOVERNANCE.md
- path: .github/pull_request_template.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/pull_request_template.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.responsible-human%29%3A+&body=Document+ID%3A+contributing.responsible-human%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Responsible human 与贡献责任

CCB 允许 AI 辅助开发，也允许自动化账号创建 PR。是否披露工具、模型、提示词或对话记录均为可选；但**每个 PR 都必须指定一名真实的 `Responsible human`（`@github-handle`）**。

## 责任范围

`Responsible human` 必须：

- 理解修改的目的、实现细节、四层架构影响与兼容边界；
- 亲自审查最终 `git diff`（包括生成文件），而非只看摘要或生成过程；
- 对 PR 中声明的每一条构建、测试与门禁结果负责；
- 核查复制、改写或上游移植材料的许可证与作者署名，记录可验证来源；
- 回答审阅问题，并持续跟进 PR 直至合并或关闭。

上述职责属于被指定的真实人类，不属于产生 diff 的工具。AI 输出不能证明代码正确，也不能免除许可证或署名义务。若无法解释某处改动或无法复现验证结果，应继续排查，而不是把责任归咎给工具。

## PR 工作流与审阅规则

1. **从 `master` 拉取聚焦分支**：保持一个 PR 只解决一个连贯问题，不要直接在 `master` 上开发，也不要夹带无关格式化或生成噪声。
2. **填写 PR 模板必填项**：
   - `Summary`：单行更新日志（如 `Bugfixes "修复某问题"` 或 `None`，分类见主仓 `doc/CHANGELOG_GUIDELINES.md`）。
   - `Responsible human`：真实人类 GitHub 账号（`@username`）。
   - `Testing`：如实拆分实际运行的命令、工具链、结果与未运行项。
   - `Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs`、`Generated reference impact`：按 `ai/docs-impact.yml` 填写（`required` 映射禁止填写 `None`/`N/A`/`TBD`）。
3. **审阅与合入边界**：CCB 只需一名 `Responsible human`；当前确认维护者为 `LYHGLYTX`。唯一维护者自建 PR 时不强制第二人批准（目标 Ruleset 的批准数为 `0`，且不启用自动合并）。机器人不得替代 `Responsible human`、不得批准自身 PR、也不得自动合并漂移更新 PR。

## 相关指南

- [核心开发指南（四层架构、预提交门禁与上游移植）](core-dev-guide.md)
- [AI 辅助开发（三级渐进式上下文与反巨石规范）](ai-assisted-development.md)
- [文档政策（单向同步与双语发布）](documentation-policy.md)
- [本地化与 Crowdin 指南](localization.md)
