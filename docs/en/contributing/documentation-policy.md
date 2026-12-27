---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.documentation-policy
title: Documentation policy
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/documentation-policy/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.documentation-policy%29%3A+&body=Document+ID%3A+contributing.documentation-policy%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Documentation policy

`CCB-Docs` is CCB's official tutorial, explanation, architecture, API reference, and navigation site. It never overrides the game repository's authoritative contracts.

## Authority model

| Subject | Authority |
| --- | --- |
| Runtime behaviour | `Cataclysm-Cleanwater-Bomb` source and tests |
| Lua Platform v1 contracts | `data/lua/types/ccb_platform_v1.d.lua`, native registrations, and `data/lua/reference/` inventories |
| Build and validation | CI, `CMakePresets.json`, `CMakeLists.txt`, `Makefile`, Gradle, and repository validators |
| Contribution and governance | Main repo `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md` |
| Tutorials, explanations & nav | `CCB-Docs`, verified against the authorities above |

If prose disagrees with its source contract, mark the page `stale`, exclude it from the AI index, and fix the prose—never alter runtime behaviour merely to match docs.

## One-way sync model

`CCB-Docs` uses **self-contained main-repo merges plus one-way pull and refresh**:

1. **Independent main-repo merge**: PRs in `Cataclysm-Cleanwater-Bomb` merge once their own checks pass (e.g., `lua-contract` and local `tools/agent/` gates), without deadlocking on an unmerged docs draft PR.
2. **One-way docs refresh**: After merge, `CCB-Docs` refreshes derived references and catalog outputs from the target commit:
   - Run `scripts/generate_lua_platform_v1_reference.py --source-repo <CCB>` to refresh the Lua Platform v1 API dictionary;
   - Run `scripts/generate_catalog.py` to regenerate front matter, `docs/llms*.txt`, and `docs/ai/` indexes;
   - Run `scripts/check_catalog.py` to verify bilingual parity, coverage, and generated outputs.
3. **Main-repo `doc/` boundary**: Do not add new prose under main-repo `doc/`; only `doc/cataclysm-tiles.6` and `doc/CHANGELOG_GUIDELINES.md` remain active in-repo.

## Bilingual publication and translation debt

Every `active` page ships in both `zh_CN` (canonical) and `en`. After a Chinese update, English may stay `translation-stale` for up to 30 days with a tracking Issue; overdue debt blocks only PRs touching that bilingual pair or the same high-risk `risk_group`. Incomplete pages remain `draft` outside production navigation, search, and AI indexes.

## Source drift and generated outputs

Each page declares exact `source_paths`, `verified_commit`, `verified_at`, and `source_fingerprint` in `docs-catalog.yml`. Drift is scoped to those paths; no change means no PR, and drift updates are always reviewed by a `Responsible human` and never auto-merged.

`docs-catalog.yml` is the sole hand-maintained catalog. Never hand-edit generated YAML front matter, `docs/llms*.txt`, `docs/ai/*`, or API reference pages owned by `generate_lua_platform_v1_reference.py`.

## Lean active surface & retirement

This site focuses strictly on the current **Lua Platform v1** era and no longer ships legacy EOC, Lua v5, or migration-ledger prose. Any rare retired concept stub kept solely to prevent dead historical links (such as `cpp/avatar.md`) uses `status: archived` and `doc_type: archive`, staying completely excluded from navigation, search, and AI indexes.
