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
source_fingerprint: 96512f0a6aa435da8283f78229c63cac9b8d12f72b5622331e8ca95a9a2bc427
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5020453daaafbbaacea38c18351967f23e2cbc5c06aa7338069d1e2db8a419bf
prerequisites:
- getting-started.experienced-index
depends_on: []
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/GOVERNANCE.md
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: SYNC_EXCLUDED_PRS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/SYNC_EXCLUDED_PRS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28maintenance.upstream-sync%29%3A+&body=Document+ID%3A+maintenance.upstream-sync%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Upstream synchronization: 5-step checklist

CCB shares history with other Cataclysm-family repositories, but it is **not** a mirror. Upstream commits are reference material and evidence, never authority over CCB's architecture or runtime behavior.

## 1. Check the exclusion list first

Before porting anything, check `SYNC_EXCLUDED_PRS.md` to confirm the PR was not deliberately excluded or reverted—for example, upstream de-charge PRs that conflict with CCB's charges-and-container model, `SDL2` toggle changes, or conflicting `Limb_WIP` structures.

## 2. Record provenance before editing

In the PR description and commit messages, capture:

- Source repository, PR or issue number, and exact commit range.
- Original authors, applicable license, and the CCB problem the port solves.
- Files or behavior intentionally omitted or rewritten, plus known divergence and conflict zones.

Never squash multiple unrelated upstream changes into an untraceable patch.

## 3. Split large files and strip banned patterns

- **Keep modules under 800 lines**: Do not drop multi-thousand-line upstream monoliths in whole. Split changes by domain under `src/domains/`, `src/scripting/lua_platform/`, and matching subsystem directories.
- **Strip banned dependencies**: Remove `g->`, `get_map()`, `get_avatar()`, and blocking `uilist`/`popup` calls from simulation layers. Drop or rewrite upstream EOC triggers (`effect_on_condition`) and retired Lua v5 APIs onto `require("ccb")` (Lua Platform v1). Multiplayer/replay-reachable paths must use replayable `ChoiceSpec`.
- **Audit shared boundaries**: Review static JSON registration, data IDs, serialization, mod loading, UI/input layers, and desktop/Android builds. Also check whether upstream shipped follow-up fixes after the source commit.

## 4. Validate in CCB—not by upstream CI

Passing tests upstream does not prove compatibility in CCB. Start with JSON contract validation and the smallest CCB test covering your change, then expand for shared core, save, API, or platform risk:

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

```sh
# validation: cpp-tests
ctest --test-dir out/build/dev-headless --output-on-failure
./out/build/dev-tests/cata_test-tiles "<affected-tag>" --rng-seed 20261207
```

## 5. Preserve attribution and hand off to a Responsible human

- Keep original author attribution and source links in commit history and PR notes.
- Add code comments only where needed to prevent an incorrect future re-port; put full divergence explanations in CCB-Docs with exact source links.
- A port is ready only when provenance is auditable, the final diff is understood, compatibility impact is stated plainly, and a named Responsible human owns the change.
