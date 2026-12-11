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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/documentation-policy/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.documentation-policy%29%3A+&body=Document+ID%3A+contributing.documentation-policy%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Documentation policy

CCB-Docs is the formal tutorial, explanation, architecture, reference, and navigation site. It does not share authority equally with the game repository.

## Authority model

| Subject | Authority |
| --- | --- |
| Runtime behaviour | CCB source and tests |
| Lua and JSON API contracts | `ccb_platform_v1.d.lua`, LuaLS declarations, generated inventories, schemas |
| Build and validation | CI, CMake, Makefile, Gradle, repository validators |
| Contribution and governance | CCB `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md` |
| Explanation and navigation | CCB-Docs, checked against the sources above |

If prose conflicts with its source contract, mark the page `stale`, exclude it from the AI index, and repair it. Do not change runtime behaviour merely to match documentation.

## One-way sync model (replacing cross-repo draft PRs)

CCB-Docs abolishes the earlier deadlocked cross-repository workflow that coupled source PRs with dependent `CCB-Docs` draft PRs (`pending_source_pr` / `bilingual_draft`), and replaces it with **self-contained main-repo merges plus one-way pull and refresh in CCB-Docs**:

1. **Independent main-repo merge**: Pull requests in `Cataclysm-Cleanwater-Bomb` merge once their own self-contained checks pass—in particular the `lua-contract` verification suite and local `AGENTS.md`/schema gates—without waiting on or maintaining a pre-merge draft PR in `CCB-Docs`.
2. **One-way pull and refresh in CCB-Docs**: After the source commit merges, `CCB-Docs` pulls from that merged commit, updates `verified_commit`, `verified_at`, `source_paths`, `source_fingerprint`, and prose, and refreshes plus verifies derived outputs in a single command pass:
   - Run `scripts/generate_json_eoc_reference.py --source-repo <CCB>` to refresh the JSON object-type registry;
   - Run `scripts/generate_catalog.py` to regenerate front matter and site/AI indexes;
   - Run `scripts/check_catalog.py --source-repo <CCB>` to verify source fingerprints, symbols, bilingual parity, and catalog consistency.
3. **No coupled pending PR gate**: Normal one-way sync keeps `pending_source_pr` as `null` instead of cross-repository merge locks.

## Bilingual publication and translation debt

New `active` pages publish with both Chinese and English. After a Chinese update, English may remain `translation-stale` for at most 30 days with a tracking issue. An overdue translation blocks only a PR changing that bilingual pair or the same high-risk `risk_group`; unrelated fixes remain mergeable. Incomplete pages stay `draft` and remain out of production navigation, search, and AI indexes.

## Source drift and generated content

Every page declares exact `source_paths`, a verified commit and date, and a `source_fingerprint` in `docs-catalog.yml`. Drift is scoped to those paths; an unrelated commit on the source repository does not mark every page stale. No actual change means no bot PR. Drift updates are aggregated, reviewed by a Responsible human, and never auto-merged.

`docs-catalog.yml` is the sole hand-maintained machine catalog. It generates navigation, bilingual mappings, search/AI/archive policy, redirects, sitemap metadata, `llms.txt`, and JSON indexes. Edit the catalog or generator, never a derived output.

## Archived and legacy paths

Retired subsystems (such as Lua API v5, EOC, and `class avatar`) and legacy migrated paths preserve their original URLs with `status: archived` and `doc_type: archive` to avoid 404 errors while staying completely excluded from navigation, search, and AI indexes, with a retirement notice pointing to the replacement page (such as `Lua Platform v1` or `Character`).
