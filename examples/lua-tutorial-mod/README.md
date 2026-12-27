# Lua Platform v1 Tutorial Mod / Lua Platform v1 教程示例 Mod

A minimal, manifest-free companion Mod for the progressive tutorials under
`docs/zh_CN/mods/` and `docs/en/mods/`.

配合 `docs/zh_CN/mods/` 与 `docs/en/mods/` 渐进式教程使用的最小纯 Lua（无 manifest）示例 Mod。

## Layout / 目录结构

```text
lua-tutorial-mod/
├── mod.lua                 -- Optional ModDefinition metadata (ordered_data_files = true)
├── main.lua                -- Entry point: handlers, events, hooks, recipe & dialogue wiring
├── content/
│   └── items.data.lua      -- Ordered static definition via ccb.content.define_item
└── runtime/
    └── behaviour.lua       -- Handle checks, CcbResult, state persistence & scheduled task
```

## Verify / 验证

Copy this directory to `<userdir>/mods/ccb_docs_tutorial_mod` and run:

```sh
ccb_headless --check-mods ccb_docs_tutorial_mod --datadir data --user-dir <userdir>
ccb_headless --verify-only --datadir data --user-dir <userdir>
```

The mod defines no `modinfo.json`, no JSON files, and no retired APIs.
本示例不包含 `modinfo.json`、JSON 定义或任何已淘汰接口。
