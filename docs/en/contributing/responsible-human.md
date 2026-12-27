---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.responsible-human
title: Responsible human and AI-assisted contributions
language: en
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/responsible-human/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.responsible-human%29%3A+&body=Document+ID%3A+contributing.responsible-human%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Responsible human and AI-assisted contributions

CCB permits AI-assisted development and bot-authored pull requests. Disclosing the tool, model, prompt, or conversation log is optional, but **every PR must name one real `Responsible human` (`@github-handle`)**.

## Responsibilities

The `Responsible human` must:

- understand the purpose, implementation, four-layer architecture impact, and compatibility boundaries;
- review the final `git diff` (including generated files), not only a summary or generation log;
- own every build, test, and gate result reported in the PR;
- verify licenses and authorship attribution for copied, adapted, or ported material, recording verifiable sources;
- answer review questions and follow the PR through merge or closure.

These duties belong to the named person, never to the tool that produced the diff. AI output neither proves correctness nor waives license and attribution requirements. If you cannot explain a change or reproduce its validation, investigate further rather than deferring to the tool.

## PR Workflow & Review Rules

1. **Branch from `master`**: Keep each PR focused on one coherent change. Never develop directly on `master` or mix in unrelated formatting or generated churn.
2. **Complete required PR template sections**:
   - `Summary`: one-line changelog entry (e.g., `Bugfixes "fix ..."`, or `None`; see `doc/CHANGELOG_GUIDELINES.md` in the main repo).
   - `Responsible human`: real human GitHub handle (`@username`).
   - `Testing`: accurately separate executed commands, toolchain, results, and skipped checks.
   - `Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, `Generated reference impact`: follow `ai/docs-impact.yml` (`required` mappings reject `None`/`N/A`/`TBD`).
3. **Review and merge boundary**: One `Responsible human` is sufficient; `LYHGLYTX` is the currently confirmed maintainer. When the sole maintainer opens a PR, no second approval is required (target Ruleset approval count stays `0`, and auto-merge remains disabled). Bots may neither replace the `Responsible human`, approve their own PRs, nor auto-merge drift PRs.

## Related Guides

- [Core Development Guide (4-Layer Wall, Pre-Commit Gates & Upstream Ports)](core-dev-guide.md)
- [AI-Assisted Development (3-Level Context & Anti-Monolith Rules)](ai-assisted-development.md)
- [Documentation Policy (One-Way Sync & Bilingual Publishing)](documentation-policy.md)
- [Localization & Crowdin Guide](localization.md)
