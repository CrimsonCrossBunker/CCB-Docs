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

# Documentation Policy & 3-Step Update Flow

`CCB-Docs` is CCB's official tutorial and API dictionary site, but **game source code always wins**. If prose conflicts with code, mark the page `stale` and fix the prose—never bend runtime behavior to match stale docs.

---

## 1. Who Is the Authority?

| Topic | Source of truth |
| --- | --- |
| Runtime behavior | `Cataclysm-Cleanwater-Bomb` source and tests |
| Lua Platform v1 contract | `data/lua/types/ccb_platform_v1.d.lua`, C++ bindings, and `data/lua/reference/` |
| Build & checks | CI, `CMakePresets.json`, `CMakeLists.txt`, `Makefile`, Gradle |
| Governance & rules | Main-repo `AGENTS.md`, `CONTRIBUTING.md`, `GOVERNANCE.md` |
| Tutorials, prose & nav | `CCB-Docs` (verified against the sources above) |

## 2. Changed Game Code? Update Docs in 3 Steps

Main-repo PRs merge independently once their own checks pass. Afterward, refresh `CCB-Docs` in one direction:

1. **Edit prose or regenerate dictionary**: for Lua contract changes, run `scripts/generate_lua_platform_v1_reference.py --source-repo <CCB>`; for tutorials/guides, **update both `docs/zh_CN/` and `docs/en/`**.
2. **Refresh catalog & indexes**: update `verified_commit`, `verified_at`, and fingerprints in `docs-catalog.yml`, then run `scripts/generate_catalog.py`.
3. **Verify before opening a PR**: run `scripts/check_catalog.py`, `scripts/check_examples.py`, and `scripts/build_site.py --strict` to catch broken links or missing markers.

> **No new prose in main-repo `doc/`**: only `doc/cataclysm-tiles.6` and `doc/CHANGELOG_GUIDELINES.md` remain active there.

## 3. Writing Style & Bilingual Parity

- **Short and plain**: lead with what a feature does and when to use it; target **5–15 lines** per snippet (**hard cap `<= 20` lines**, standalone ASCII maps excepted); explain required/optional fields, defaults, returns, and pitfalls.
- **Bilingual parity**: `zh_CN` is the canonical source, and every `active` page needs a paired `en` page. After a Chinese edit, English may stay `translation-stale` for up to 30 days; past that, PRs touching the pair or same high-risk group are blocked. Incomplete pages stay `draft` (excluded from nav, search, and AI indexes).
- **Never hand-edit generated files**: `docs-catalog.yml` is the only hand-edited directory. Generated front matter, `docs/llms*.txt`, `docs/ai/*`, and generated API dictionary pages are always rebuilt by script.

## 4. Source Drift & Retired Pages

Each page records exact `source_paths`, `verified_commit`, `verified_at`, and `source_fingerprint` in `docs-catalog.yml`. Only changes to declared paths count as drift; drift PRs are reviewed by a `Responsible human` and never auto-merged.

This site focuses strictly on **Lua Platform v1**—obsolete EOC, Lua v5, and legacy migration prose have been removed. A few stubs (like `cpp/avatar.md`) stay `archived` to catch old inbound links while staying out of nav, search, and AI indexes.
