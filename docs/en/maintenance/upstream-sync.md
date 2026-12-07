---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: maintenance.upstream-sync
title: Upstream synchronization
language: en
status: active
doc_type: how-to
audiences:
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- CONTRIBUTING.md
- GOVERNANCE.md
- AGENTS.md
- SYNC_EXCLUDED_PRS.md
- ai/project-map.yml
source_symbols: []
source_queries: []
source_fingerprint: 2e1ae46f7aabfd7e1c782a78e9bc409c0cd8037cbe40c57a12119790b4800179
authority: governance
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4cfe5388fb159aa80d7f1ff9b0147cf47288766e60ba85f88cacc1fbafd60b83
prerequisites:
- getting-started.experienced-index
depends_on:
- compatibility.save
- compatibility.mods
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: upstream
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/maintenance/upstream-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/upstream-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/maintenance/upstream-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/upstream-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/GOVERNANCE.md
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: SYNC_EXCLUDED_PRS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/SYNC_EXCLUDED_PRS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28maintenance.upstream-sync%29%3A+&body=Document+ID%3A+maintenance.upstream-sync%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Upstream synchronization

CCB shares history with other Cataclysm-family repositories but is not a mirror.
An upstream commit is evidence and source material, not authority over CCB
runtime behaviour.

## Record provenance before editing

- source repository, PR or issue, and exact commit range (cross-checking
  `SYNC_EXCLUDED_PRS.md`);
- original authors and applicable license;
- reason for the port and the CCB problem it addresses;
- files and behaviour intentionally omitted or rewritten (for example, upstream
  EOC triggers must be rewritten to `Lua Platform v1` hooks or dropped);
- known CCB divergence and expected conflict areas.

Preserve attribution in commit messages and pull-request notes. Do not collapse
several upstream changes into an untraceable patch.

## Review the CCB boundaries

Compare static JSON registrations, data IDs, serialization, mod loading,
`Lua Platform v1` (`require("ccb")`) public contracts, componentized `Character`
boundaries, UI/input, desktop/Android configuration, and tests. Because CCB
removed EOC and retired Lua v5 APIs—and restructured subsystems under directories
such as `src/domains/` and `src/scripting/lua_platform/`—never port upstream
`avatar` or `effect_on_condition` paths or symbols verbatim. Search for later
upstream fixes to the source change, but evaluate them separately. Passing an
upstream test suite does not establish CCB compatibility.

## Validate and document

Run the smallest CCB test that proves the intended behaviour, then expand for
shared core, save, data, API, or platform risk. Document intentional divergence
in code comments only where it prevents a future incorrect re-port; put the
full explanation in CCB-Docs and link the exact source.

A port is ready only when its source is auditable, the final CCB diff is
understood, compatibility impact is explicit, and a Responsible human owns the
result.
