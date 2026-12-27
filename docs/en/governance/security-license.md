---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: governance.security-license
title: Security, licensing, and provenance
language: en
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- SECURITY.md
- CONTRIBUTING.md
- LICENSE.txt
- OWNERSHIP.md
source_symbols: []
source_queries: []
source_fingerprint: cb8e9d5b06c6b17b1c1b0e99ffeb5d87e218bdc3a006891448860a2a01f83817
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 100ac91295c996420b9eeb29ed02619988fad8c3680277f3493f8325caf4d248
prerequisites:
- contributing.responsible-human
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: governance
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/governance/security-license/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/governance/security-license/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/governance/security-license/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/governance/security-license/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: SECURITY.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/SECURITY.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: LICENSE.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/LICENSE.txt
- path: OWNERSHIP.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/OWNERSHIP.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28governance.security-license%29%3A+&body=Document+ID%3A+governance.security-license%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Security, licensing, and provenance

If an issue could leak player data, run untrusted code, disrupt build or release infrastructure, expose credentials, or be turned into a working exploit, **report it privately—never open a public issue**.

## Reporting a security vulnerability

Use GitHub's private vulnerability reporting form (from `SECURITY.md`):

<https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/security/advisories/new>

Include the essentials and scrub any secrets:

- Affected CCB version, commit SHA, and platform.
- Scenario, prerequisites, impact, and minimal reproduction steps.
- Redacted logs or stack traces, whether the issue is already public elsewhere, and a safe contact method.

Never send live credentials. If a credential may have been exposed, rotate it immediately—deleting it from Git history alone is not enough. Ordinary crashes and gameplay bugs without security impact belong in the regular bug form; report third-party mods and unofficial packages to their owners, noting any CCB integration boundary.

## Checking licenses and attribution before copying anything

CCB itself is licensed under `CC-BY-SA-3.0` (bundled third-party libraries and fonts carry their own terms listed in `LICENSE.txt`). Before adding external material, complete all four checks:

- **Verify compatibility first**: Confirm the license of any code, prose, art, sound, font, tile, or generated dataset before copying it. A public URL is not a license, and AI-generated text does not erase source provenance obligations.
- **Record source and edits**: Note the source repository/URL, exact commit or version, original authors, modifications, and required license notices.
- **Preserve notices and attribution**: Keep compatible notices in commit messages and file headers.
- **Review odd contributor strings manually**: If automated Git-history parsing produces unusual or suspicious contributor strings, set them aside for human review instead of publishing them straight to the site.

For a new or adapted source file, a short license header like this is enough:

```text
// SPDX-License-Identifier: CC-BY-SA-3.0
// Copyright (c) <year> <original author or project>
// Source: <repository URL> @ <commit SHA> (adapted/split for CCB)
// Local changes: <one-line summary>
```

Each PR's named Responsible human (see `OWNERSHIP.md` and `CONTRIBUTING.md`) owns the final provenance and license declaration.

## Privileged changes require human review

Changes to workflow permissions, release signing, Pages deployment, security settings, and branch protection rules must follow least privilege and receive human review. Bots cannot approve their own changes, and **merging a target YAML file does not mean the matching GitHub setting is active yet**.
