---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: maintenance.releases
title: Release maintenance
language: en
status: active
doc_type: how-to
audiences:
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- CONTRIBUTING.md
- .github/workflows/release.yml
- .github/workflows/release-android-bundle.yaml
source_symbols: []
source_queries: []
source_fingerprint: 89da7f9720692cc84c3d5f9bdcee07cd2f93831a3973450f9c8d6112516399b5
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 063bb177f907be9bd2392a30e66d60564dfabc558387e0ca3aa51b765970c43d
prerequisites:
- platforms.matrix
- validation.testing
depends_on:
- governance.security-license
redirect_from: []
supersedes:
- legacy.doc-release-diff
- legacy.doc-release-process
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/maintenance/releases/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/releases/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/maintenance/releases/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/maintenance/releases/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release.yml
- path: .github/workflows/release-android-bundle.yaml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release-android-bundle.yaml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28maintenance.releases%29%3A+&body=Document+ID%3A+maintenance.releases%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Release maintenance policy

This page defines CCB's **release policy and approval boundaries**—who approves a release, how channels differ, when changes freeze, and which risks require sign-off. For the **day-of execution checklist**, go directly to the [Release-day runbook](../operations/releases.md).

Actual release behavior is governed by `.github/workflows/release.yml`, `release-android-bundle.yaml`, and CCB governance files—never by outdated upstream checklists. Treat historical release prose as audit input until every command is re-confirmed.

## Release channels

| Channel | Trigger and tag format | Audience and status |
| --- | --- | --- |
| Experimental (`experimental`) | Relevant pushes to `master` or manual dispatch; timestamp tag | Tracks current mainline commits; marked as prerelease for early testing |
| Candidate (`candidate`) | Manual dispatch with base version; `<version>-Candidate-<timestamp>` | Feature-frozen test release; still prerelease; critical fixes only |
| Stable (`stable`) | Manual dispatch with base version; `<version>` | Recommended player release; marked as latest |

## Approval authority and branch freeze

- **Human accountability**: Every release and any privileged workflow change must be reviewed and owned by a named Responsible human recorded in `OWNERSHIP.md`. Bots and automation cannot replace human approval.
- **Branch freeze**: Once a candidate or stable release enters stabilization, freeze the target commit and version identity—accept only verified crash, save-corruption, or security fixes.
- **Protected credentials**: Keep signing keys and publishing tokens inside protected environments, never in tracked files or logs.

## Pre-release risk review

Before approving a candidate or stable release, confirm:

- Default-branch checks for the intended platforms and feature sets are green and stable.
- Save compatibility, game data, public Lua API, mod loading, translations, packaging, and security impacts are reviewed.
- Third-party licenses, attributions, and release-note provenance are verified.
- Documentation and API snapshots are generated from the **exact same source commit** as the release.

## Artifact tracking and post-release duties

Record platform, architecture/ABI, build type, feature flags, source commit, workflow run, checksums, and signing status for every asset. Validate Android, Windows, and Linux packages independently—one passing platform does not vouch for another.

Keep large Doxygen output, compile databases, indexes, profiles, and symbol databases as CI/release artifacts rather than tracked source. Backup and retention plans must include a real **restore test**, not merely a green upload.

After publishing, share release notes, API changelog, known compatibility issues, the matching docs snapshot, and rollback/hotfix guidance. Record partial or failed releases explicitly; **never silently replace an asset under the same release tag**.
