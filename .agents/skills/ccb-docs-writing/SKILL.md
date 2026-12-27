---
name: ccb-docs-writing
description: Write, edit, or review CCB-Docs Markdown pages, API reference generators, and docs-catalog.yml navigation entries following Ren'Py Chinese docs (doc.renpy.cn), Diataxis, Google Plain Language, and Chinese technical writing guidelines. Use whenever editing docs/, config/lua-platform-v1-reference.yml, config/lua-api-zh-glossary.yml, docs-catalog.yml, or scripts/generate_lua_platform_v1_reference.py.
---

# CCB-Docs 写作规范

本规范以 [Ren'Py 中文文档](https://doc.renpy.cn/zh-CN/) 为直接样板，结合 Diátaxis 四象限分层、Google Developer Documentation Style Guide 与阮一峰《中文技术文档的写作规范》，确保所有面向人类读者的文档都能“看一眼懂、抄一段跑、查函数快”。

## 1. 导航栏与标题铁律

1. **禁止括号**：所有正式（`active` / `stale`）页面的 `title` 不得出现 `()` 或 `（）`。具体模块名（如 `ccb.content`、`ccb.services`、`ccb_hooks`）放在正文首段或表格中，不要塞进侧边栏。
2. **短标题、按玩家/作者想干什么起名**：
   - 中文侧边栏标题控制在 **2–10 个字**（硬上限 **16 个字符**）。
   - 英文侧边栏标题控制在 **2–5 个词**。
   - 使用动宾或直白名词（如 `做物品、护甲和配方`、`角色与属性`、`加载顺序与存档规则`、`快速入门`），避免学术腔和内部工程词。
3. **中文标题禁用词**：
   - `Cookbook` / `Cookbook：`
   - `Cheatsheet`
   - `Lua Platform v1：`
   - `两阶段生命周期`
   - `领域服务`
   - `谓词动作`
   - `事件载荷`
   - `运行时架构`
4. **两级分组导航（仿 Ren'Py）**：在 `docs-catalog.yml` 中用 `nav.group` 把同层页面按主题分组（例如 `入门与速查`、`常见功能做法`、`游戏脚本 API`、`内容与事件字典`、`旧版迁移与索引`），不要把 20+ 条链接平铺成一长串。
5. **隐藏普通页面的 `ⓘ` 状态图标**：普通 `active` 页面不显示状态徽章（由 `docs/stylesheets/extra.css` 中的 `.md-status--active { display: none; }` 控制），只对 `draft`、`stale`、`archived` 保留明显提示。

## 2. 页面结构（按 Ren'Py 方式写）

### 教程与功能做法页（Tutorial / How-To）
1. **1–2 句大白话开头**：直接说明这页能做出什么效果。
2. **短小可运行的代码**：单段代码块尽量 **≤ 20 行**，复制就能跑。
3. **用读者脑子里的问题当小标题**：例如“什么内容会被存档”、“什么内容不会被存档”、“改完需要重启游戏吗”，像 `doc.renpy.cn` 一样按使用场景拆解。
4. **紧跟代码逐项解释**：用短句解释刚出现的关键函数和参数，不要让读者在教程和字典之间反复跳转。

### API 参考页（Reference）
1. **按游戏功能拆成适中主题页**：不要把 60+ 子模块塞进同一页（如拆分 `ccb.services` 为总览 + 角色与属性、战斗/怪物/法术、物品/背包/交易、世界/地图/载具、NPC/派系/任务、时间/弹窗/工具）。
2. **页头清爽，绝不复读**：每页只放一段白话简介、一行跳转链接、一张模块速查表和 1 个简短示例。不要在页头把同一批子模块名单重复贴 2–3 遍，也不要在每页重复打印全部侧边栏分卷列表。
3. **规律一致的批量函数打包写**（仿 Ren'Py `screen_actions.html` 数据行为）：
   - 对 `CcbPlatformContent` 的链式构建器、`define_*`、`edit_*`、`upsert_*` 这类高度一致的方法族，在每组开头讲清通用规则 + 给 1 个短例子，下面用紧凑的 3 列表格列出全部函数（保留 HTML 锚点与标记注释）。
   - 对用法各异的工具函数（如 `add`、`text`、`plural_text`、`add_nested_mapgen`），使用完整的函数卡片。

## 3. 函数卡片写法与反机器废话规则

标准函数卡片（仿 Ren'Py）：

```markdown
#### `ccb.services.effects.add(creature, effect, duration, body_part)` {#ccbeffectsapi-add}

给指定角色或怪物添加一个状态效果。持续时间为 0 或负数时也会先挂上，等下次引擎结算时自然过期。

- **参数**
    - `creature`（`GameHandle`）— 目标角色或怪物的句柄（例如 `ccb.services.handles.avatar()`）。
    - `effect`（`GameId`）— 状态效果 ID，如 `"bleed"`、`"stim"`。
    - `duration`（`TimeDuration`）— 持续时长（回合数）。
    - `body_part`（`GameId`，可选）— 指定作用的身体部位，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok`，成功读 `value`，失败看 `error`。
```

### 严禁出现的机器填空模板与半吊子翻译
编写 `scripts/generate_lua_platform_v1_reference.py`、`config/lua-api-zh-glossary.yml` 和正文时，**绝对禁止**输出以下句式：
- `字段：设置或读取「`
- `字段：「`
- `字段（可选）：`
- `：字段。`
- `数值配置：「`
- `临时引用编号（`GameHandle`）：「`
- `文本或 ID：「`
- `布尔开关：「`
- `强类型游戏 ID：「`
- `选项取值：「`
- `列表数组：「`
- `映射配置表：「`
- `执行「`
- `武术 arts`、`环境 models`、`「relocation」`、`「targeting」`、`「gameplay」`

### 中文短句与排版（阮一峰规范）
- 尽量使用主动语态和短句（分句尽量 20 字内），少用长定语和被动句。
- 中文与英文、数字之间保留半角空格（代码与标识符保持原样）。
- 优先把 CCB 源码 `.d.lua` 中已有的英文注释自然译成地道中文；参数类型和返回类型为 `*Options` / `*Descriptor` / `*Definition` 等结构时，直接附上可点击锚点链接。

## 4. 改完必跑的生成与校验命令

在仓库根目录执行（`CCB_REPO` 指向本地 CCB 源码目录）：

```sh
python3 scripts/generate_lua_platform_v1_reference.py --source-repo "$CCB_REPO"
python3 scripts/generate_catalog.py
python3 scripts/generate_lua_platform_v1_reference.py --source-repo "$CCB_REPO" --check
python3 scripts/generate_catalog.py --check
python3 scripts/check_catalog.py
python3 scripts/check_source_drift.py --source-repo "$CCB_REPO" --fail-on-drift
python3 scripts/check_examples.py
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/check_maintenance_workflows.py
flake8 --max-line-length=100 scripts tests
python3 scripts/build_site.py --strict --include-drafts --offline-archive artifacts/ccb-docs-offline.zip
python3 scripts/check_links.py --site-dir site --critical
python3 scripts/check_site_quality.py --site-dir site
python3 scripts/check_search.py --site-dir site
```

`scripts/check_site_quality.py` 会自动检查侧边栏标题禁括号/禁用词/字数上限、禁用机器模板废话以及 `.md-status--active` 隐藏规则。
