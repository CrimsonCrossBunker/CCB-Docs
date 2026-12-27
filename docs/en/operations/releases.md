---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.releases
title: Release operations
language: en
status: active
doc_type: how-to
audiences:
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 60
last_human_reviewer: Pending human review
source_paths:
- .github/workflows/release.yml
- .github/workflows/release-android-bundle.yaml
- build-scripts/generate-release-notes.js
source_symbols: []
source_queries:
- workflow_dispatch
source_fingerprint: f6493023d5b9b72bc226f1eba8dd2b8000a74bef09091168a4622f596702c993
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3a455b87acbc8bdcd81934278963c069a3202ee55f7b5f151e15222db858d599
prerequisites:
- operations.packaging
depends_on:
- maintenance.releases
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: release
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/releases/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/releases/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/releases/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/releases/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release.yml
- path: .github/workflows/release-android-bundle.yaml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release-android-bundle.yaml
- path: build-scripts/generate-release-notes.js
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/generate-release-notes.js
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.releases%29%3A+&body=Document+ID%3A+operations.releases%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Release-day runbook

This page is the **step-by-step execution checklist** for actually cutting a release. For maintainer policy—versioning, approval authority, branch freezes, and stable vs experimental rules—see [Release maintenance policy](../maintenance/releases.md).

## Authoritative workflows

Releases are defined by `.github/workflows/release.yml` (triggered by relevant pushes to `master` for experimental builds, or manual `workflow_dispatch` for `experimental`, `candidate`, and `stable`) and `.github/workflows/release-android-bundle.yaml` (manual dispatch for experimental Android AAB bundles). The legacy `doc/RELEASE_PROCESS.md` file is no longer present in the CCB source tree, so always check the workflow files at the target commit before running a release.

## Step-by-step execution

1. **Verify target commit and CI**: Confirm the exact release commit SHA and confirm default-branch CI is green.
2. **Verify prerequisite asset jobs**: Check `compile-shaders`, `compose-tilesets`, and `build-translations`. Missing shaders or empty translation outputs must halt packaging before upload.
3. **Trigger only the intended channel**: For manual dispatch, double-check `channel` and `version` (`version` is required for `candidate` and `stable`). Do not rerun unrelated old commits.
4. **Monitor downstream jobs and release notes**:
   - The `release` job calls `node build-scripts/generate-release-notes.js` to build notes from the previous tag to the target commit, then creates the GitHub Release (`--latest` for `stable`, `--prerelease` for `experimental` and `candidate`).
   - `publish-translations` packs the `translations` artifact into `ccb-translations-<timestamp>.tar.gz` and uploads it to the created tag.
   - Track every platform entry in `builds` (Windows, Linux, macOS, Android) and keep run URLs and logs.
5. **Final pre-announcement check**: Compare the target SHA, notes range, tag, checksums, complete artifact list, signing state, and smoke-test results before announcing.

## Failure handling and rollback

- **A created GitHub Release does not mean every artifact succeeded**: If any platform job fails, state plainly which packages are missing or affected. Fix the workflow or input through a PR and rerun deliberately—never upload a local stopgap binary under a trusted release name.
- **Prefer a superseding release over silent replacement**: Do not silently swap artifacts under an existing tag. Keep the failed run ID, checksums, rollback rationale, and Responsible human record, then publish a corrected release.

## Permissions and secrets

- Keep release tokens and Android signing files inside GitHub secrets or protected environments—never in repository files or logs.
- Require human review for any change to workflows, permissions, signing, or publish destinations. Until repository settings and workflow scopes are verified as tightened, do not claim least privilege has been achieved.

## Post-release verification and archiving

Download the published artifacts and run clean smoke tests per platform (data, mods, Lua, translations, graphics/audio, save/load, and upgrade). Archive matching debug symbols plus the docs/API snapshot matching that exact release commit.
