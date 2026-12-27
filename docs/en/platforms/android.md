---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.android
title: Android development
language: en
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- android/AGENTS.md
- android/app/build.gradle
- android/app/jni/CMakeLists.txt
- android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidHudModel.java
- .github/workflows/release-android-bundle.yaml
source_symbols:
- final class AndroidHudModel
source_queries:
- assembleDebug
source_fingerprint: 2c86d8192917156d955978555cd6fafd82c84c20312d5128c11295c76067c7ec
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 6478ca03da14095f3029045c20e85c8081dcaf98af20d3973c01f9dd35f5b46f
prerequisites:
- platforms.matrix
- build.overview
depends_on:
- platforms.ui
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- android-unit
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms-android
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/android/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/android/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/android/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/android/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: android/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/AGENTS.md
- path: android/app/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/build.gradle
- path: android/app/jni/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/jni/CMakeLists.txt
- path: android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidHudModel.java
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidHudModel.java
- path: .github/workflows/release-android-bundle.yaml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release-android-bundle.yaml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.android%29%3A+&body=Document+ID%3A+platforms.android%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Android Development and Packaging Guide

The Android app combines a **Gradle/Java application layer** with a **native CMake/NDK C++ core**, rendering through SDL3 with per-ABI native libraries, bundled game data, and translations.

## 1. Key Repository Files

- `android/gradlew`, `android/app/build.gradle`, `android/app/jni/CMakeLists.txt`: App and native C++ build definitions (defaults such as `-Pj`, `-Plocalize`, and `-Planguages` live in `android/gradle.properties`).
- `android/app/src/main/AndroidManifest.xml` and `android/app/src/main/java/`: Activity lifecycle, storage paths, touch HUD, and dialog bridges.
- `.github/workflows/matrix.yml`: Current Android `arm64-v8a` build-only CI job.
- `.github/workflows/release-android-bundle.yaml`: Manual signed `.aab` bundle release workflow.

## 2. Run Unit Tests and Build a Debug APK

From `android/`, start with the fast JVM tests before invoking the full native APK build:

```sh
# validation: android-unit
cd android && ./gradlew test
./gradlew assembleDebug
```

- **`./gradlew test`**: Runs pure JVM unit tests covering the HUD model, geometry, and layout schema—no NDK needed.
- **`./gradlew assembleDebug`**: Requires SDK/NDK, compiles native C++ code, and copies game assets into the debug APK.
- Report variant (debug/release, or `-new-ui`), ABI (e.g., `arm64-v8a`), SDK/NDK, Gradle/Java, SDL3 version, device/API level, and install result.

## 3. Java vs Native Boundaries

- **Java owns**: Activity lifecycle, storage paths, touch HUD, dialogs, and editor screens, calling into native code through a defined bridge.
- **Native C++ owns**: Game runtime and SDL3 rendering. Keep pause/resume, renderer recreation, text input, touch coordinates, storage permissions, and desktop parity intact.

## 4. Packaging Hygiene and Crash Evidence

- **Never commit**: `local.properties`, local SDK paths, keystores, passwords, signed APKs/AABs, Gradle state, or generated native libraries. Release signing uses CI secrets only; a working debug install does not verify release signing or store delivery.
- **Collect on failure**: Commit, variant/ABI, device/API level, exact Gradle task, first Gradle/CMake error, and a focused `logcat` excerpt (distinguishing Java exceptions, native tombstones, renderer recovery, asset copy, signature, or storage errors).
