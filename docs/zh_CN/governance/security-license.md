---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: governance.security-license
title: 安全、许可证与来源
language: zh_CN
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- SECURITY.md
- CONTRIBUTING.md
- LICENSE.txt
- OWNERSHIP.md
source_symbols: []
source_queries: []
source_fingerprint: cb8e9d5b06c6b17b1c1b0e99ffeb5d87e218bdc3a006891448860a2a01f83817
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 100ac91295c996420b9eeb29ed02619988fad8c3680277f3493f8325caf4d248
prerequisites:
- contributing.responsible-human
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/governance/security-license/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/governance/security-license/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/governance/security-license/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/governance/security-license/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: SECURITY.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/SECURITY.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: LICENSE.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/LICENSE.txt
- path: OWNERSHIP.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/OWNERSHIP.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28governance.security-license%29%3A+&body=Document+ID%3A+governance.security-license%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 安全报告、许可证与代码来源

如果某个问题可能泄露玩家数据、让不可信代码被执行、破坏构建或发布流程、暴露密钥凭据，或者能被实际利用来发起攻击，**请走私密漏洞上报渠道，不要直接发到公开 Issue**。

## 发现安全漏洞怎么报

请直接打开 GitHub 私密漏洞报告入口（依据 `SECURITY.md`）：

<https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/security/advisories/new>

提交时尽量写清以下信息，并删掉所有敏感内容：

- 受影响的 CCB 版本、提交哈希和运行平台。
- 风险场景、触发前提、可能造成的影响以及最小复现步骤。
- 已打码脱敏的相关日志或堆栈，该问题是否已在别处公开，以及安全联系方式。

不要在报告里附带真实密钥；只要凭据可能已经泄露，就应立刻作废并更换新凭据，光从 Git 历史里删掉是不够的。没有安全影响的普通闪退和玩法缺陷，请照常提交公开缺陷单；第三方 Mod 和非官方包的问题通常应报给对应作者，但涉及 CCB 集成边界时请在说明里讲清楚。

## 搬运代码、图片或音效前先核对许可证

CCB 本体遵循 `CC-BY-SA-3.0` 协议（具体资源及第三方库的附加协议见主仓库 `LICENSE.txt`）。往仓库里加任何东西前，都要先完成下面四项检查：

- **确认许可证兼容**：复制代码、文档、图片、音效、字体、贴图或生成数据前，先查清原作品允许什么用途；网上的公开链接不等于授权，用 AI 生成的内容也不免除输入来源的版权义务。
- **记齐出处和改动**：写明来源仓库或网址、准确提交或版本号、原作者、做过的修改以及必须保留的版权与归属声明。
- **保留原作者署名**：在提交记录和文件头部保留兼容的版权声明。
- **人工复核异常作者名**：如果脚本自动解析 Git 历史时扫出了奇怪或疑似异常的账号字符串，先单独留出来交给维护者人工确认，不要直接发到公开页面上。

新增独立文件或搬运片段时，可参考下面这样的简短许可证标头：

```text
// SPDX-License-Identifier: CC-BY-SA-3.0
// Copyright (c) <年份> <原作者或项目名>
// 来源：<原仓库 URL> @ <提交哈希>（已按 CCB 规范改写/拆分）
// 修改说明：<一句话概括本地改动>
```

每个 PR 指定的人类责任人（`Responsible human`，规则见 `OWNERSHIP.md` 与 `CONTRIBUTING.md`）对最终提交的来源和许可证声明负责。

## 高权限修改要走人工审批

修改工作流权限、发布签名、文档站点部署、安全设置和分支保护规则时，必须遵循最小权限原则并经过人工审阅。自动化机器人不能批准自己的改动；**把配置文件合入主干，也不代表对应的 GitHub 仓库设置已经自动生效**。
