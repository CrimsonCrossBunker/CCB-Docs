# CCB-Docs

CCB 的正式双语开发者解释、教程、架构与导航站。运行时行为、API 契约、构建
和治理仍分别以 CCB 主仓库的源码/测试、Schema/LuaLS/注册清单、构建文件和
治理文件为准。

The formal bilingual developer explanation, tutorial, architecture, and
navigation site for CCB. Runtime behaviour and project contracts remain
authoritative in the CCB source repository.

## Local validation / 本地验证

```sh
uv sync --frozen
uv run python scripts/generate_lua_platform_v1_reference.py --source-repo /path/to/CCB --check
uv run python scripts/generate_catalog.py --check
uv run python scripts/check_catalog.py --source-repo /path/to/CCB
uv run python scripts/check_examples.py
uv run python -m unittest discover -s tests -p 'test_*.py'
uv run python scripts/check_maintenance_workflows.py
uv run flake8 --max-line-length=100 scripts tests
uv run python scripts/build_site.py --strict --include-drafts \
  --offline-archive artifacts/ccb-docs-offline.zip
uv run python scripts/check_links.py --site-dir site --critical
uv run python scripts/check_site_quality.py --site-dir site
uv run python scripts/check_search.py --site-dir site
```

Site browser QA is pinned by `package-lock.json` and runs on Node.js 22 in CI.
After building `site/`, a machine with loopback networking can run:

```sh
npm ci
npm audit --audit-level=high
npx playwright install chromium
npm run qa:browser
npm run qa:lighthouse
```

The browser suite covers same-page language switching, canonical and hreflang
metadata, bilingual search, axe accessibility checks, migration-aware 404s,
and reviewed visual snapshots. Lighthouse enforces performance,
accessibility, best-practice, and SEO budgets. CI and Pages publish the
deterministic `ccb-docs-offline.zip`; extract it and run its bundled
`python3 serve.py` instead of opening pages directly through `file://`.

## One-way source sync / 单向源码同步

CCB-Docs uses a simplified one-way sync model after changes merge in `Cataclysm-Cleanwater-Bomb` (no coupled cross-repo Draft PR lock):

```sh
uv run python scripts/sync_from_ccb_source.py \
  --source-repo /path/to/Cataclysm-Cleanwater-Bomb \
  --commit <merged-ccb-sha>
```

The sync script updates `config/lua-platform-v1-reference.yml` and generated entries in `docs-catalog.yml`, regenerates the bilingual Lua Platform v1 API dictionary pages via `scripts/generate_lua_platform_v1_reference.py`, rebuilds `docs-catalog.yml` derived outputs via `scripts/generate_catalog.py`, and verifies parity with `--check` (also supports `--dry-run` and `--check`).

`docs-catalog.yml` v2 is the only checked-in machine-readable document
directory. The catalog generates page front matter, navigation, `llms.txt`,
`llms-full.txt`, JSON and JSONL indexes, bilingual mappings, search/AI
allowlists, archive exclusions, redirects, and sitemap metadata. Files under
`docs/ai/` and generated page front matter must not be edited by hand.

## Long-term maintenance / 长期维护

Scheduled workflows collect evidence without approving or merging changes:

- weekly link, translation-debt, and source-path drift checks;
- monthly documentation coverage and public API contract diffs;
- quarterly Agent benchmark readiness, permissions, and archive audits;
- monthly and validated CCB-release-dispatch snapshots with restore tests;
- monthly Dependabot updates for pinned Actions, npm, and uv lock data.

All schedules also support `workflow_dispatch`, use marker-deduplicated Issues,
publish artifacts and a Job Summary, and have explicit concurrency, timeouts,
and permissions. The source-drift workflow has two no-empty-change guards and
only creates a draft PR; it never auto-merges. Desired Ruleset and security
settings remain declarative in `repository-settings.target.yml` until the
recorded human and organization-policy blockers are resolved.

Reproduce the reports locally with an existing CCB checkout:

```sh
uv run python scripts/generate_maintenance_reports.py docs-coverage \
  --source-repo /path/to/Cataclysm-Cleanwater-Bomb \
  --target-ref HEAD \
  --json-output /tmp/ccb-docs-coverage.json
uv run python scripts/generate_maintenance_reports.py api-diff \
  --source-repo /path/to/Cataclysm-Cleanwater-Bomb \
  --json-output /tmp/ccb-api-diff.json
uv run python scripts/generate_maintenance_reports.py agent-benchmark \
  --source-repo /path/to/Cataclysm-Cleanwater-Bomb \
  --run-source-benchmark \
  --json-output /tmp/ccb-agent-benchmark.json
uv run python scripts/generate_maintenance_reports.py permissions \
  --github-repository CrimsonCrossBunker/CCB-Docs \
  --github-organization CrimsonCrossBunker \
  --github-token-env GITHUB_TOKEN \
  --json-output /tmp/ccb-permissions.json
uv run python scripts/generate_maintenance_reports.py archive \
  --json-output /tmp/ccb-archive.json
```

`config/api-contract-baseline.yml` is intentionally human-reviewed. Scheduled
automation reports missing or changed fingerprints but never rewrites that
baseline. Snapshot ZIPs, reports, and benchmark observation bundles are
artifacts, not source files.

The bilingual Lua Platform v1 API dictionary pages under
`docs/*/api/lua/v1/` are generated from `ccb_platform_api_v1.json`,
`ccb_platform_v1.d.lua`, and `ccb_hooks.d.lua` at the commit pinned in
`config/lua-platform-v1-reference.yml` by
`scripts/generate_lua_platform_v1_reference.py`. Legacy EOC
(`effect_on_condition`), Lua API v5, static JSON-EOC reference, and migration
stub pages have been purged from the active documentation tree.

Chinese source lives in `docs/zh_CN/` and is published at the site root.
English source lives in `docs/en/` and is published under `/en/`.

中文位于 `docs/zh_CN/` 并发布在站点根路径；英文位于 `docs/en/` 并发布到
`/en/`。
