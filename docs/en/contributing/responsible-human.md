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

# Who Owns a PR (`Responsible human`)

CCB welcomes AI-assisted coding and automated PRs—disclosing models or prompts is optional. One rule never bends: **every PR must name a real human GitHub account as `Responsible human`**.

The reason is simple: an AI tool won't wake up to fix a regression or answer a license question. A real person stands behind every line merged into the repo.

---

## 1. Copy-Paste PR Example (10 Seconds)

```markdown
Summary: Bugfixes "Consume purification tablet charges correctly"
Responsible human: @your-github-handle
Testing:
- Passed: ctest --test-dir out/standalone --output-on-failure
- Not run: Android Gradle build (no SDK in this environment)
Documentation impact: none
```

## 2. Five Things the Responsible Human Owns

- **Understand the change**: why it exists, which architecture layers it touches, and any save/Mod impact.
- **Review the full diff**: inspect the final `git diff` (including generated files), not just a summary.
- **Stand behind test claims**: every command listed as passed must have actually been run.
- **Verify licenses and credit**: keep original attribution and confirm compatible licenses when porting code.
- **Stay engaged**: answer review questions until the PR merges or closes.

## 3. Common Reasons PRs Get Sent Back

- Putting a bot, agent account, `AI`, or blank value in `Responsible human`.
- Listing unrun tests as passed, or hiding failures/skipped scopes.
- Writing `None`, `N/A`, or `TBD` in `Documentation impact` for paths marked required by `ai/docs-impact.yml`.
- Mixing unrelated formatting churn or hand-edited generated files into the diff.

## 4. Review & Merge Workflow

1. Branch from `master` and keep each PR focused on one coherent change.
2. Fill `Summary`, `Responsible human`, `Testing`, and the four docs-impact fields (`Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, `Generated reference impact`).
3. CCB requires one `Responsible human`; the current confirmed maintainer is `LYHGLYTX`. Solo maintainer PRs do not force a second approval, and auto-merge is off. Bots may never approve their own PRs or auto-merge drift PRs.

## Related Guides

- [Core Dev Guide](core-dev-guide.md)
- [AI-Assisted Development](ai-assisted-development.md)
- [Documentation Policy](documentation-policy.md)
- [Localization & Crowdin Guide](localization.md)
