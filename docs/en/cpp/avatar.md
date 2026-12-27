---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.avatar
title: Avatar subsystem
language: en
status: archived
doc_type: archive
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
- src/domains/character/character.h
- src/domains/character/character.cpp
- src/domains/character/character_components.h
- src/domains/character/player_session_state.h
- src/domains/character/player_session_ops_core.cpp
source_symbols:
- 'class Character : public Creature, public visitable'
- struct PlayerSessionState
source_queries: []
source_fingerprint: 0acc6391e13f9471fe5c8724ce35f9e1d965b3ac4a9e2f0ec5c83f7e321efed9
authority: historical
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b23538d1c7d06c293d0f51542594b253e001ca9ea5b8e45a65f89df67ca9c48d
prerequisites:
- cpp.character
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; archived after avatar retirement at the verified commit.
example_validation_ids: []
api_version: null
deprecated: true
deprecation_replacement: cpp.character
risk_group: cpp-avatar
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/avatar/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/avatar/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/avatar/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/avatar/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.h
- path: src/domains/character/character.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.cpp
- path: src/domains/character/character_components.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character_components.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: src/domains/character/player_session_ops_core.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_ops_core.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.avatar%29%3A+&body=Document+ID%3A+cpp.avatar%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Avatar Subsystem (Archived)

> This page is kept solely as a redirect stub so older links and bookmarks do not return 404.

The legacy `class avatar` (player-only character class) has been removed from CCB. Players and NPCs now share a single `Character` class, while player-session-only data (such as map memory, points of interest, and follower IDs) lives in `PlayerSessionState`.

See the [Character Subsystem](character.md) page for the current implementation (`src/domains/character/character.h` and `src/domains/character/player_session_state.h`).
