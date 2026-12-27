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
translation_source_fingerprint: 259a1fc3fb3759aea614133c40add5874461bd14176078b058ffc5f83f00ebed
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

# 谁对 PR 负责（`Responsible human`）

在 CCB，你可以用 AI 帮忙写代码，也可以让自动化工具帮你开 PR，**不强制披露用了什么模型或提示词**。但有一条底线不变：**每个 PR 都必须写上一个真实人类的 GitHub 账号作为 `Responsible human`**。

原因很简单：AI 写错了代码不会出来修 Bug，也不懂许可证风险。最终合并进仓库的每一行改动，都需要有真人在后面兜底。

---

## 1. 10 秒填对 PR 描述（直接照抄）

```markdown
Summary: Bugfixes "修复净水片在某些情况下未消耗次数的问题"
Responsible human: @your-github-handle
Testing:
- Passed: ctest --test-dir out/standalone --output-on-failure
- Not run: Android Gradle build (no SDK in this environment)
Documentation impact: none
```

## 2. 负责人要做到哪 5 件事？

- **看懂改动**：明白为什么要改、会影响哪几层架构、会不会破坏旧存档或 Mod。
- **亲自审完 diff**：逐行检查最终 `git diff`（包括自动生成的文件），不能只扫一眼摘要。
- **对测试结论负责**：PR 里说“已通过”的命令必须是真跑过的。
- **核对版权与署名**：复制、改写或移植外部代码时，确认许可证兼容并保留原作者署名。
- **跟进审阅**：回答维护者的问题，直到 PR 合并或关闭。

## 3. 常见被退回的原因

- 把 `Responsible human` 填成了 bot、agent 账号、`AI` 或留空。
- 贴了没跑过的测试结果，或者把失败/跳过写成通过。
- 改了 `ai/docs-impact.yml` 里标记为必须更新文档的路径，却把 `Documentation impact` 填成 `None`、`N/A` 或 `TBD`。
- 一个 PR 里混进了无关格式化噪声或手改了生成文件。

## 4. 审阅与合入流程

1. 从 `master` 拉出新分支，一次 PR 只解决一个连贯问题。
2. 填好 PR 模板里的 `Summary`、`Responsible human`、`Testing` 和四个文档影响字段（`Documentation impact`、`Related CCB-Docs PR`、`Affected documentation IDs`、`Generated reference impact`）。
3. CCB 只需一名 `Responsible human`；当前确认维护者为 `LYHGLYTX`。唯一维护者自建 PR 时不强制第二人批准，且不启用自动合并。机器人永远不能批准自己的 PR，也不能自动合并漂移更新 PR。

## 相关指南

- [游戏本体核心开发指南](core-dev-guide.md)
- [AI 辅助开发](ai-assisted-development.md)
- [文档政策](documentation-policy.md)
- [本地化与 Crowdin 指南](localization.md)
