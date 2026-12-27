---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.sound
title: Sound and soundpacks
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- doc/SOUNDPACKS.md
- src/sound_backend.h
- src/sdlsound.h
- src/sounds.h
- tests/sound_backend_test.cpp
source_symbols:
- namespace sounds
source_queries:
- soundpack
source_fingerprint: 59e489c2bde0bae0ad6c494826393cec0491a3ab7acc2ac5e2d4b3d8421725ca
authority: source-and-tests
verified_commit: d32b9cc880a85480840d82cfa05d256c78a16615
verified_at: '2026-08-02'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 2fdbeb17854bd1a16140a2ce7e58ee04b53a81f8c6fc01e91d8a1a2f636e41e2
prerequisites:
- platforms.ui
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
risk_group: resources-sound
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/sound/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/resources/sound/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/resources/sound/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/resources/sound/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/d32b9cc880a85480840d82cfa05d256c78a16615
source_urls:
- path: doc/SOUNDPACKS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/doc/SOUNDPACKS.md
- path: src/sound_backend.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/src/sound_backend.h
- path: src/sdlsound.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/src/sdlsound.h
- path: src/sounds.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/src/sounds.h
- path: tests/sound_backend_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/d32b9cc880a85480840d82cfa05d256c78a16615/tests/sound_backend_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.sound%29%3A+&body=Document+ID%3A+resources.sound%0ALanguage%3A+en%0AVerified+commit%3A+d32b9cc880a85480840d82cfa05d256c78a16615%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Sound and soundpacks

CCB distinguishes gameplay sound events from audible sample playback. The `sounds` namespace
records simulation events for hearing, AI, and markers; the `sfx` and backend layers map IDs and
variants to files, playlists, channels, attenuation, and SDL playback.

## Authoritative paths

- `src/sounds.*` defines gameplay sound categories and event processing.
- `src/legacy_frontends/audio/sound_backend.h` and the sole SDL3 backend (`sound_backend_sdl3.cpp`) define device/sample behavior (`SDL2` has been removed).
- `src/sdlsound.*` coordinates initialization, soundset loading, music, and shutdown.
- `doc/SOUNDPACKS.md` describes pack metadata and JSON; `data/sound/Menu_Sound_Test/` is a small
  checked example/fixture.

## IDs, variants, and ownership

Code/data emit a stable sound ID plus variant and context. A soundpack maps it to licensed audio
files. Gameplay events must still work when `SOUND` is disabled or device initialization fails;
audio playback cannot become simulation authority.

## Contributor workflow

Record original source, creator, license, edits, loop status, format, and attribution for every
sample. Normalize only through a documented process. Update mappings and fallback variants;
never hard-code an absolute local audio path.

## Validation

Validate soundpack JSON and referenced files, exact and fallback variants, playlists, loop/fade,
channel/group behavior, indoor/night/season choices, angle/volume, missing sample diagnostics,
device init failure, SDL3, and a no-sound build. Use the sound backend tests where applicable.

## Performance and packaging

Preload policy, decoded sample size, simultaneous channels, and repeated variant resolution
affect memory and frame time. Package only distributable assets and preserve case-sensitive
paths. Large third-party soundpacks should remain independently distributed unless policy and
license explicitly allow bundling.

## CCB boundary

CCB may share historical IDs with upstream, but its emitted contexts and bundled mappings are
the contract. Validate a port against CCB events rather than assuming an upstream soundpack is
complete.
