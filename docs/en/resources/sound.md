---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: resources.sound
title: Sound & Soundpacks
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
- src/legacy_frontends/audio/sound_backend.h
- src/legacy_frontends/audio/sdlsound.h
- src/domains/systems/sounds.h
- tests/sound_backend_test.cpp
source_symbols:
- namespace sounds
source_queries:
- sound_backend
source_fingerprint: 65b5cb8de8462b6a979e1070a494c6678b30c37be6492b4ce316686ef7104c37
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4bfe1579f7a2a6825fce3e2b8867b6d1daba7dafda8499e5492fc0888c92a745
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/audio/sound_backend.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/audio/sound_backend.h
- path: src/legacy_frontends/audio/sdlsound.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/audio/sdlsound.h
- path: src/domains/systems/sounds.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/sounds.h
- path: tests/sound_backend_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/sound_backend_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28resources.sound%29%3A+&body=Document+ID%3A+resources.sound%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Sound and soundpacks

CCB separates gameplay sound events from audible sample playback. The `sounds` namespace handles simulation events for hearing, AI, and markers, while the audio backend maps IDs and variants to files, playlists, channels, attenuation, and SDL3 playback.

## Minimal soundpack layout

Based on the checked-in fixture at `data/sound/Menu_Sound_Test/`, a minimal soundpack directory contains `soundpack.txt` (declaring `NAME:` and `VIEW:`), `musicset.json` (playlists), and `soundset.json` (sound mappings). Here is a minimal `soundset.json` excerpt:

```json
[
  {
    "type": "sound_effect",
    "id": "menu_move",
    "volume": 100,
    "files": [ "menu_move.ogg" ]
  }
]
```

- `type`: fixed string `"sound_effect"`.
- `id`: sound event ID matching what game code or data emits.
- `volume`: base volume (`100` in this example).
- `files`: relative paths to audio files inside the soundpack directory; never hard-code local absolute paths.

## Authoritative paths

- Gameplay sound events and categories: `src/domains/systems/sounds.h`.
- Sole audio backend: `src/legacy_frontends/audio/sound_backend.h` and `src/legacy_frontends/audio/sound_backend_sdl3.cpp`, built on `SDL3` and `SDL3_mixer` (`SDL2` has been removed).
- Initialization and soundset loading: `src/legacy_frontends/audio/sdlsound.h`.
- Checked-in fixture: `data/sound/Menu_Sound_Test/`. (Note: the legacy `doc/SOUNDPACKS.md` file is no longer present in the CCB source tree.)

## Rules and provenance

Game code and data emit stable sound IDs, variants, and contexts. Gameplay events must keep working when `SOUND` is disabled or audio device initialization fails; audio playback is never simulation authority.

For every audio sample, record its original source, creator, license, edits, looping status, format, and attribution. Normalize audio only via documented steps, and keep fallback variants updated.

### Character voice and gendered variants

Certain character sound events distinguish male and female characters with `_m` / `_f` variants
(for example, `deal_damage` uses `hurt_m` / `hurt_f`, and `clean_up_at_end` uses `death_m` /
`death_f`). Character coughing follows the same convention:

- **Character coughs**: `ccb::domains::character::cough` emits `id = "misc"` with
  `variant = "cough_m"` for male characters and `variant = "cough_f"` for female characters.
- **Priority and generic fallback**: At playback time (`sounds_gameplay.cpp`), CCB checks
  `has_exact_variant_sound` for `"cough_m"` or `"cough_f"` first. When the matching gendered
  variant exists in the active soundpack, **only that gendered variant plays and the generic
  `"cough"` entry is skipped**. When it is absent, playback falls back to `id = "misc"`,
  `variant = "cough"` (and then to `"misc"` / `"default"` via the normal fallback path if
  `"cough"` is also absent).
- **Monster coughs**: Gender-neutral monster cough events continue emitting `id = "misc"`,
  `variant = "cough"`.

```json
[
  { "type": "sound_effect", "id": "misc", "variant": "cough_m", "files": [ "cough_m.ogg" ] },
  { "type": "sound_effect", "id": "misc", "variant": "cough_f", "files": [ "cough_f.ogg" ] },
  { "type": "sound_effect", "id": "misc", "variant": "cough", "files": [ "cough.ogg" ] }
]
```

## Validation

Run the JSON contract check first, then run the sound backend tests from a build with `SOUND` enabled (note: `dev-tests` defaults to `SOUND=OFF`; use a sound-enabled preset such as `linux-tiles-sounds-x64`):

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[sound_backend]" --rng-seed 20261207
```

Before shipping or merging large updates, also check referenced files, exact and fallback variants, playlists, loop/fade behavior, channel groups, indoor/night/season switching, angle/volume attenuation, missing-sample diagnostics, device init failure, and a no-sound build.

## Performance, packaging, and CCB boundaries

Preload policy, decoded sample size, active channel count, and repeated variant lookup affect memory and frame time. Package only distributable assets and preserve case-sensitive filenames. Keep large third-party soundpacks separate unless policy and licensing explicitly allow bundling.

CCB shares historical sound IDs with upstream, but emitted contexts and bundled mappings are the contract. Validate ported soundpacks against actual CCB events rather than assuming full upstream parity.
