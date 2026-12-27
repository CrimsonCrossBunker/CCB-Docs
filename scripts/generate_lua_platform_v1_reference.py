#!/usr/bin/env python3
"""Generate bilingual Lua Platform v1 API Dictionary volumes and Hooks Reference.

The CCB source repository remains authoritative.  This generator reads
``data/lua/reference/ccb_platform_api_v1.json``,
``data/lua/types/ccb_platform_v1.d.lua``, ``data/lua/types/ccb_hooks.d.lua``,
and supporting hook/std sources from the pinned commit (or ``--commit``
override) via ``git show`` and writes 7 domain-partitioned bilingual Markdown
volumes under ``docs/{zh_CN,en}/api/lua/v1/reference/`` plus the auto-generated
``docs/{zh_CN,en}/api/lua/v1/hooks-reference.md``.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import jsonschema
import yaml


ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config/lua-platform-v1-reference.yml"
LANGUAGES = ("zh_CN", "en")
SOURCE_BASE_URL = (
    "https://github.com/CrimsonCrossBunker/"
    "Cataclysm-Cleanwater-Bomb/blob"
)

CLASS_RE = re.compile(r"^---@class\s+([^\s:]+)(?:\s*:\s*(.+?))?\s*$")
ALIAS_RE = re.compile(r"^---@alias\s+(\S+)(?:\s+(.*))?$")
FIELD_RE = re.compile(r"^---@field\s+(\S+)\s*(.*)$")
PARAM_RE = re.compile(r"^---@param\s+(\S+)\s*(.*)$")
RETURN_RE = re.compile(r"^---@return\s+(.*)$")
OPERATOR_RE = re.compile(r"^---@operator\s+(.*)$")
FUNC_RE = re.compile(r"^function\s+([A-Za-z0-9_]+)([.:])([A-Za-z0-9_]+)\(([^)]*)\)\s*end\s*$")
TAG_RE = re.compile(r"<([A-Za-z_][A-Za-z0-9_,| ]*)>")

CORE_CLASSES = frozenset(
    {
        "CcbPlatformV1",
        "ModDefinition",
        "ModDefinitionOptions",
        "CcbResult",
        "CcbPlatformResultError",
        "GameHandle",
        "GameId",
        "GameEnum",
        "PointCoord",
        "TripointCoord",
        "TimeDuration",
        "TimePoint",
        "UnitValue",
        "LocalizedText",
        "NullValue",
        "CcbHandlesApi",
        "CcbPlatformBubbleMapSquarePayload",
        "CcbPlatformAbsoluteMapSquarePayload",
    }
)

STATE_TASKS_PRES_CLASSES = frozenset(
    {
        "CcbPlatformState",
        "CcbPlatformStateScope",
        "CcbPlatformStateKeyPage",
        "CcbPlatformTasks",
        "PlatformTaskPayload",
        "PlatformTaskMigration",
        "CcbPlatformTaskSnapshot",
        "CcbPlatformTaskPage",
        "CcbPlatformTaskParticipantDescriptor",
        "CcbPlatformPresentation",
        "PlatformCanvasOptions",
        "PlatformCanvasContext",
        "PlatformChoice",
        "PlatformTextInputOptions",
        "PlatformInteractionTextInputOptions",
        "PlatformInteractionTextInputResult",
        "PlatformInteractionNumberInputResult",
    }
)

CONTENT_EXTRA_CLASSES = frozenset(
    {
        "CcbPlatformContent",
        "ScriptMapgenContext",
        "MapgenPatch",
        "MapgenTransactionError",
        "MapgenTransactionResult",
        "MapgenTransactionFootprint",
        "MapgenUpdateToken",
        "MapTileToken",
        "OvermapTileToken",
        "ZoneToken",
        "StaticWidgetConditions",
    }
)

RUNTIME_EXTRA_CLASSES = frozenset(
    {
        "CcbPlatformRuntime",
        "CcbPlatformNativeEventsApi",
        "CcbPlatformNativeEvent",
        "PlatformNativeEventPayload",
        "PlatformNativeEventParticipant",
        "CcbNativeEventCreature",
        "CcbNativeHookOptions",
        "PlatformCallEocOptions",
        "PlatformAvatarDeathPayload",
        "PlatformCharacterRecurringPayload",
        "ItemUseContext",
        "ComputerAccessContext",
        "CcbTileExamineContext",
        "CcbTrapTriggerContext",
        "CcbMartialArtPhaseContext",
        "CcbNpcDeathContext",
        "CcbNpcShopConditionContext",
        "ActivityPolicyResult",
        "CcbTechniqueTargetSnapshot",
        "CcbTechniquePositionPlan",
        "CcbTechniqueGrapplePlan",
        "CcbTechniqueCombatContext",
        "CcbTechniqueApplicationContext",
    }
)

SERVICE_EXTRA_CLASSES = frozenset(
    {
        "CampBlueprintNeeds",
        "CampBlueprintOptions",
        "CampBlueprintToken",
        "CampExpansionToken",
        "CampMigrationOptions",
        "CampTaskToken",
        "HordeEntityToken",
        "LegacyHordeToken",
        "MissionToken",
        "TradeQuoteToken",
        "CcbBionicsApi",
        "CcbInventoryApi",
        "CcbMartialArtsApi",
        "CcbMoraleApi",
        "CcbRecipesApi",
        "CcbAchievementsApi",
        "CcbRandomApi",
    }
)

TEXT = {
    "zh_CN": {
        "generated": "本页由 CCB Lua Platform v1 契约清单与 LuaLS 声明自动生成，请勿手工编辑。",
        "commit": "验证提交",
        "portal_link": "Mod API 字典首页",
        "cheatsheet_link": "速查表",
        "hooks_link": "Hooks 与事件字典",
        "overview_link": "平台概览",
        "index_link": "完整类、函数与 A–Z 索引",
        "tutorial_label": "配套教程",
        "source_label": "机器来源",
        "nav_title": "字典分卷导航",
        "quick_lookup_title": "速查总览",
        "az_jump_label": "A–Z 跳转",
        "domain_index_title": "静态配置与辅助类型分类索引",
        "domain_index_headers": ("分类", "类型数", "代表类型"),
        "hooks_sdk_index_title": "ccb_hooks.d.lua SDK 索引",
        "hooks_sdk_index_headers": ("符号", "类型", "目标位置"),
        "content_group_headers": ("分组", "方法数", "用途", "代表接口"),
        "runtime_quick_headers": ("方法", "参数", "返回值", "用途"),
        "service_cat_headers": ("领域分类", "子服务（方法数）"),
        "dialogue_quick_title": "对话系统核心入口速查",
        "stp_quick_title": "状态、任务与界面表现速查",
        "entrypoint_title": "入口与运行时约束",
        "root_fields_title": "CcbPlatformV1 顶层命名空间",
        "native_roots_title": "原生 C++ 导出根与注册文件",
        "core_aliases_title": "核心类型别名",
        "core_classes_title": "核心契约与基础类型",
        "services_directory_title": "ccb.services 子服务目录",
        "classes_section_title": "类型与接口参考",
        "aliases_title": "LuaLS 类型别名 (@alias)",
        "volume_summary_title": "分卷覆盖统计",
        "class_index_title": "全部类索引（字母序）",
        "func_index_title": "全部函数索引（字母序）",
        "remaining_classes_title": "其余静态配置与领域辅助类型",
        "fields_heading": "字段",
        "operators_heading": "运算符",
        "methods_heading": "方法与函数",
        "field_headers": ("字段", "类型", "说明"),
        "method_headers": ("函数签名", "参数", "返回值", "说明"),
        "root_headers": ("属性", "类型", "目标分卷"),
        "native_headers": ("Lua 名称", "C++ 类型", "注册器", "源码位置"),
        "service_dir_headers": ("子服务", "类型", "方法数"),
        "vol_sum_headers": ("分卷", "类数量", "函数数量"),
        "alias_headers": ("别名", "定义", "源码行"),
        "cls_idx_headers": ("类名称", "所属分卷", "基类", "字段数", "函数数", "源码行"),
        "fn_idx_headers": ("函数", "所属类", "所属分卷", "返回值", "源码行"),
        "inherits": "继承",
        "source_line": "源码声明",
        "none": "无",
        "optional": "可选",
        "required": "必填",
        "summary_line": (
            "**契约总览:** 全量 {total_classes} 个类、{total_functions} 个函数、"
            "{total_aliases} 个类型别名、{export_roots} 个原生导出根"
            "（{reg_files} 个注册源文件）；本卷收录 {vol_classes} 个类、{vol_functions} 个函数。"
        ),
        "entrypoint_desc": (
            "唯一受支持的模块入口为 `{req}`（根类型 `{root_class}`，`platform_version = 1`）。"
            "平台不注入任何全局表（`global_tables = {globals}`）。"
        ),
        "native_desc": (
            "当前契约共登记 **{export_roots}** 个原生导出根与 **{reg_files}** 个 C++ 注册源文件。"
        ),
        "content_intro": (
            "`ccb.content` 在静态数据阶段（`*.data.lua` 或 `load_with_data` 入口）执行，"
            "用于声明、修补或替换游戏内容，并配套提供过程式地图生成上下文 `ScriptMapgenContext` "
            "与补丁器 `MapgenPatch`。"
        ),
        "runtime_intro": (
            "`ccb.runtime` 管理命名回调注册（`handler`）、生命周期事件（`on`）、"
            "同步钩子（`hook`）、跨 Mod 行为调用（`call_*`）以及各类策略/上下文载荷。"
        ),
        "services_intro": (
            "`ccb.services` 暴露 60+ 领域子服务与 22 个顶层快捷快照/本地化接口。"
            "所有活体实体操作均校验代际安全句柄 `GameHandle`，失败时返回 `CcbResult`。"
        ),
        "dialogue_intro": (
            "`ccb.dialogue` 提供类型化 NPC 对话主题注册（`register_topic`）、"
            "扩展（`extend_topic`）、会话上下文 `PlatformDialogueContext` 与静态对话动作/谓词。"
        ),
        "stp_intro": (
            "本卷覆盖 Mod 作用域持久化存储 `ccb.state`（`world` / `character`）、"
            "回合制持久化定时任务 `ccb.tasks` 与交互式界面/画布表现 `ccb.presentation`。"
        ),
        "index_intro": (
            "本卷提供 `ccb_platform_api_v1.json`、`ccb_platform_v1.d.lua` 与 "
            "`ccb_hooks.d.lua` 的 100% 完整索引（按分类汇总与 A–Z 字母快速跳转），"
            "并收录静态内容子选项表（`Static*`）等其余领域辅助类型。"
        ),
        "services_contract_note": (
            "**返回值契约提醒：** 并非所有 `ccb.services.*` 接口都返回 `CcbResult` 信封；"
            "`nearby` / `visible_monsters` 等混合接口仅在失败时返回 `{ ok = false, error = ... }`，"
            "而目录与坐标接口直接返回裸表/标量。完整约定见 "
            "[领域服务校准与返回值契约](services-contracts.md)。"
        ),
        "services_top_methods_title": "ccb.services 顶层快捷快照与本地化方法",
        "runtime_hooks_note": (
            "跨 Mod 的 `ccb_hooks` SDK 规范、官方 Mod 前缀表、参数 Schema 类型、"
            "全部引擎 `script_hook_specs()` 与 `std.*` 工具模块详见 "
            "[原生 Hooks 与事件字典](../hooks-reference.md) 及 "
            "[原生 Hook 引擎深度参考](native-hooks.md)。"
        ),
        "dialogue_note": (
            "声明式对话（`ccb.content.define_dialogue_topic`）、18 个谓词、24 个动作、"
            "118 个内置动作名与 Widget 条件完整契约见 "
            "[声明式对话与 Widget 参考](declarative-dialogue.md)。"
        ),
    },
    "en": {
        "generated": (
            "Generated from CCB Lua Platform v1 contracts and LuaLS declarations; "
            "do not edit by hand."
        ),
        "commit": "Verified commit",
        "portal_link": "Mod API Dictionary",
        "cheatsheet_link": "Cheatsheet",
        "hooks_link": "Hooks & Events Dictionary",
        "overview_link": "Platform Overview",
        "index_link": "Complete Class, Function & A–Z Index",
        "tutorial_label": "Companion tutorials",
        "source_label": "Machine source",
        "nav_title": "Dictionary Volumes",
        "quick_lookup_title": "Quick Lookup Summary",
        "az_jump_label": "A–Z Jump",
        "domain_index_title": "Static Descriptor & Helper Category Index",
        "domain_index_headers": ("Category", "Types", "Representative Types"),
        "hooks_sdk_index_title": "ccb_hooks.d.lua SDK Index",
        "hooks_sdk_index_headers": ("Symbol", "Kind", "Destination"),
        "content_group_headers": ("Group", "Methods", "Purpose", "Representative APIs"),
        "runtime_quick_headers": ("Method", "Parameters", "Returns", "Purpose"),
        "service_cat_headers": ("Domain Category", "Sub-services (Method Count)"),
        "dialogue_quick_title": "Dialogue Core Entrypoints at a Glance",
        "stp_quick_title": "State, Tasks & Presentation at a Glance",
        "entrypoint_title": "Entrypoint and Runtime Contract",
        "root_fields_title": "CcbPlatformV1 Root Namespaces",
        "native_roots_title": "Native C++ Export Roots & Registration Files",
        "core_aliases_title": "Core Type Aliases",
        "core_classes_title": "Core Contracts and Value Types",
        "services_directory_title": "ccb.services Sub-Service Directory",
        "classes_section_title": "Types and API Reference",
        "aliases_title": "LuaLS Type Aliases (@alias)",
        "volume_summary_title": "Volume Coverage Summary",
        "class_index_title": "All Classes Index (Alphabetical)",
        "func_index_title": "All Functions Index (Alphabetical)",
        "remaining_classes_title": "Remaining Static Descriptor & Domain Helper Types",
        "fields_heading": "Fields",
        "operators_heading": "Operators",
        "methods_heading": "Methods and Functions",
        "field_headers": ("Field", "Type", "Description"),
        "method_headers": ("Signature", "Parameters", "Returns", "Description"),
        "root_headers": ("Field", "Type", "Target Volume"),
        "native_headers": ("Lua Name", "C++ Type", "Installer", "Source"),
        "service_dir_headers": ("Service", "Type", "Functions"),
        "vol_sum_headers": ("Volume", "Classes", "Functions"),
        "alias_headers": ("Alias", "Definition", "Source Line"),
        "cls_idx_headers": ("Class", "Volume", "Base", "Fields", "Functions", "Source Line"),
        "fn_idx_headers": ("Function", "Owner", "Volume", "Returns", "Source Line"),
        "inherits": "Inherits",
        "source_line": "Declaration",
        "none": "none",
        "optional": "optional",
        "required": "required",
        "summary_line": (
            "**Contract summary:** {total_classes} classes, {total_functions} functions, "
            "{total_aliases} type aliases, {export_roots} native export roots "
            "({reg_files} registration files); this volume covers {vol_classes} classes "
            "and {vol_functions} functions."
        ),
        "entrypoint_desc": (
            "The sole supported module entrypoint is `{req}` (root class `{root_class}`, "
            "`platform_version = 1`). No global tables are injected (`global_tables = {globals}`)."
        ),
        "native_desc": (
            "The contract registers **{export_roots}** native export roots across "
            "**{reg_files}** C++ registration source files."
        ),
        "content_intro": (
            "`ccb.content` runs during the static data phase (`*.data.lua` or `load_with_data`) "
            "to define, patch, or upsert game content, alongside procedural mapgen builders "
            "`ScriptMapgenContext` and `MapgenPatch`."
        ),
        "runtime_intro": (
            "`ccb.runtime` manages named handler registration (`handler`), lifecycle events "
            "(`on`), synchronous hooks (`hook`), cross-Mod dispatch (`call_*`), and policy/event "
            "payload contracts."
        ),
        "services_intro": (
            "`ccb.services` exposes 60+ domain sub-services and 22 top-level snapshot/text "
            "helpers. Live entity operations validate generation-checked `GameHandle` values "
            "and fail closed via `CcbResult`."
        ),
        "dialogue_intro": (
            "`ccb.dialogue` provides typed NPC dialogue topic registration (`register_topic`), "
            "topic extensions (`extend_topic`), `PlatformDialogueContext`, and static dialogue "
            "actions/predicates."
        ),
        "stp_intro": (
            "This volume documents Mod-scoped persistent key-value storage `ccb.state` "
            "(`world` / `character`), persistent turn-based tasks `ccb.tasks`, and interactive "
            "UI/canvas APIs under `ccb.presentation`."
        ),
        "index_intro": (
            "This volume provides a 100% complete categorized and A–Z jumpable index of every "
            "class, function, and `@alias` in `ccb_platform_api_v1.json`, "
            "`ccb_platform_v1.d.lua`, and `ccb_hooks.d.lua`, plus full definitions for static "
            "content option tables (`Static*`) and remaining helper types."
        ),
        "services_contract_note": (
            "**Return contract note:** Not every `ccb.services.*` API wraps success in "
            "`CcbResult`. Hybrid queries like `nearby` / `visible_monsters` return a bare "
            "table on success and `{ ok = false, error = ... }` only on error, while catalogs "
            "and coordinate helpers return bare values. See "
            "[Service Contracts & Return Envelopes](services-contracts.md)."
        ),
        "services_top_methods_title": "Top-Level ccb.services Snapshot & Localization Methods",
        "runtime_hooks_note": (
            "For the complete `ccb_hooks` SDK dictionary, official prefix map, parameter schema "
            "types, all engine `script_hook_specs()`, and `std.*` helpers, see "
            "[Native Hooks & Events Dictionary](../hooks-reference.md) and "
            "[Native Hook Engine Deep Dive](native-hooks.md)."
        ),
        "dialogue_note": (
            "For declarative dialogue (`ccb.content.define_dialogue_topic`), 18 predicates, "
            "24 actions, 118 built-in string actions, and widget conditions, see "
            "[Declarative Dialogue & Widget Reference](declarative-dialogue.md)."
        ),
    },
}

CONTENT_GROUP_LABELS = {
    "zh_CN": {
        "constructors": "内容构造函数与构建器",
        "define": "define_* 定义接口",
        "edit": "edit_* 修补接口",
        "upsert": "upsert_* 更新插入接口",
        "other": "其他辅助与行为接口",
    },
    "en": {
        "constructors": "Constructors and Builders",
        "define": "define_* Definition APIs",
        "edit": "edit_* Patch APIs",
        "upsert": "upsert_* Upsert APIs",
        "other": "Other Helpers and Operations",
    },
}


CONTENT_GROUP_DESC = {
    "zh_CN": {
        "constructors": "main.lua 事务化构建器（返回可链式配置对象）",
        "define": "*.data.lua 有序静态定义函数（直写原生数据表）",
        "edit": "非破坏性修补已有内容定义",
        "upsert": "存在则更新、缺失则创建的定义接口",
        "other": "i18n 文本辅助、地图补丁与通用注册接口",
    },
    "en": {
        "constructors": "Transactional builders used in main.lua (chainable objects)",
        "define": "Ordered static definitions for *.data.lua files",
        "edit": "Non-destructive patchers for existing content definitions",
        "upsert": "Insert-or-update definition helpers",
        "other": "i18n text helpers, mapgen patches, and generic registration",
    },
}

TUTORIAL_LINKS: dict[str, list[tuple[str, str, str]]] = {
    "entrypoint-and-core": [
        ("mods/index.md", "Mod 开发学习路线图", "Modding Learning Roadmap"),
        ("mods/quickstart.md", "10 分钟做出第一个 Mod", "10-Minute Quickstart"),
    ],
    "content": [
        ("mods/content-data-lua.md", "声明式内容 (.data.lua)", "Declarative Content (.data.lua)"),
        ("mods/dialogue-and-mapgen.md", "对话与过程式地图生成", "Dialogue & Mapgen"),
    ],
    "runtime-and-events": [
        ("mods/native-hooks-and-events.md", "原生 Hook 与事件驱动", "Native Hooks & Events"),
        ("mods/debugging-and-testing.md", "调试与自动化测试", "Debugging & Testing"),
    ],
    "services": [
        ("mods/scripting-and-services.md", "脚本逻辑与领域服务", "Scripting & Domain Services"),
    ],
    "dialogue": [
        ("mods/dialogue-and-mapgen.md", "对话与过程式地图生成", "Dialogue & Mapgen"),
    ],
    "state-tasks-presentation": [
        ("mods/scripting-and-services.md", "状态、任务与非阻塞 UI", "State, Tasks & Non-blocking UI"),
    ],
    "class-index": [
        ("mods/index.md", "Mod 开发学习路线图", "Modding Learning Roadmap"),
    ],
    "hooks-reference": [
        ("mods/native-hooks-and-events.md", "原生 Hook 与事件驱动", "Native Hooks & Events"),
        ("mods/debugging-and-testing.md", "调试与自动化测试", "Debugging & Testing"),
    ],
}

SERVICE_CATEGORY_DEFS: list[tuple[str, str, tuple[str, ...]]] = [
    (
        "角色、生物与生存",
        "Characters, Creatures & Survival",
        (
            "handles", "characters", "creatures", "monsters", "effects",
            "needs", "wounds", "vitamins", "addictions", "morale",
            "mutations", "bionics", "skills", "proficiencies",
            "activities", "progression", "achievements", "statistics",
        ),
    ),
    (
        "战斗、魔法与武术",
        "Combat, Magic & Martial Arts",
        ("spells", "martial_arts", "targeting"),
    ),
    (
        "物品、背包与制造",
        "Items, Inventory & Crafting",
        ("inventory", "items", "item_categories", "equipment", "crafting", "recipes",
         "requirements", "trade"),
    ),
    (
        "世界、大地图、载具与刷怪",
        "World, Overmap, Vehicles & Spawns",
        ("world", "map", "mapgen", "overmap", "relocation", "vehicles",
         "spawns", "hordes", "weather", "zones", "camps", "gameplay"),
    ),
    (
        "NPC、派系、任务与叙事",
        "NPCs, Factions, Missions & Narrative",
        ("npcs", "factions", "followers", "missions", "interaction", "lore", "snippets"),
    ),
    (
        "空间、环境模型、时间与数值",
        "Space, Environment Models, Time & Math",
        ("space", "environment_models", "time", "coords", "units", "random", "constants"),
    ),
    (
        "平台、注册表、界面与本地化",
        "Platform, Registry, UI & Localization",
        ("registry", "types", "enums", "serde", "options", "mods", "safety",
         "native_events", "messages", "text", "sound", "tileset", "variables"),
    ),
]

STATIC_CATEGORY_DEFS: list[tuple[str, str, Any]] = [
    ("Static* 静态定义子表", "Static* Static Definition Tables",
     lambda n: n.startswith("Static")),
    ("Item* 物品子选项", "Item* Item Sub-options", lambda n: n.startswith("Item")),
    ("Vehicle* 载具与部件", "Vehicle* Vehicles & Parts", lambda n: n.startswith("Vehicle")),
    ("Recipe* 配方选项", "Recipe* Recipe Options", lambda n: n.startswith("Recipe")),
    ("Ammo* 弹药选项", "Ammo* Ammo Options", lambda n: n.startswith("Ammo")),
    ("Effect* 效果选项", "Effect* Effect Options", lambda n: n.startswith("Effect")),
    ("Map* / Overmap* / Region* 地图与区域", "Map* / Overmap* / Region* Worldgen",
     lambda n: n.startswith(("Map", "Overmap", "Region", "Terrain", "Tile", "UpdateMapgen"))),
    ("Monster* / Npc* 实体选项", "Monster* / Npc* Entity Options",
     lambda n: n.startswith(("Monster", "Npc"))),
    ("Weather* / Climate* / Emission* 环境", "Weather* / Climate* / Emission* Environment",
     lambda n: n.startswith(("Weather", "Climate", "Emission"))),
    ("Platform* 平台辅助结构", "Platform* Platform Helpers",
     lambda n: n.startswith("Platform")),
]

HOOKS_TEXT = {
    "zh_CN": {
        "title": "原生 Hooks 与事件字典 (ccb_hooks)",
        "generated": (
            "本页由 CCB `data/lua/types/ccb_hooks.d.lua` 与引擎 Hook 源码自动生成，请勿手工编辑。"
        ),
        "overview_heading": "概览与双轨索引",
        "overview_body": (
            "原生 Hook SDK 通过 `require(\"ccb_hooks\")` 引入，提供加载期注册、"
            "`hooks_frozen` 冻结屏障、确定性依赖解析以及单状态快速闭包 / 跨状态槽位双路径分发。"
            "最大递归深度上限为 `MAX_HOOK_DEPTH = {max_depth}`。\n\n"
            "> 进阶架构说明、L5 设计规则与魔法数值公式处理器请参阅 "
            "[原生 Hook 引擎深度参考](reference/native-hooks.md)；"
            "零基础实战请参阅 [原生 Hook 与事件驱动教程](../../../mods/native-hooks-and-events.md)。"
        ),
        "summary_line": (
            "**Hooks 契约统计:** `{classes}` 个 SDK 类、`{functions}` 个 SDK 函数、"
            "`{param_types}` 个参数 Schema 类型、`{engine_hooks}` 个引擎原生钩子"
            "（{observe_count} `observe` / {intercept_count} `intercept`）、"
            "`{std_modules}` 个 `data/lua/std/*` 工具模块。"
        ),
        "prefix_heading": "官方 Mod ID 与 Hook 前缀映射",
        "prefix_headers": ("小写 Mod ID", "规范 Hook 前缀"),
        "prefix_intro": (
            "所有 Hook ID 须匹配 `^[a-z0-9_]+:[a-z0-9_]+(\\.[a-z0-9_]+)+$`；"
            "未列出的 Mod ID 默认使用小写化后的 `mod_id`。"
        ),
        "schema_heading": "支持的 params Schema 类型令牌",
        "schema_intro": (
            "提取自 `data/lua/ccb_hooks.lua` 的 `TYPE_CHECKS` 表；"
            "支持 `?` 可选后缀与 `a|b` 联合语法。"
        ),
        "classes_heading": "ccb_hooks.d.lua SDK 类与选项表",
        "functions_heading": "ccb_hooks.* SDK 函数签名",
        "engine_hooks_heading": "引擎原生钩子 (ccb.runtime.hook)",
        "engine_hooks_intro": (
            "提取自 `src/scripting/lua_platform/rt_hooks/hook_specs.cpp`；"
            "`observe` 仅观察，`intercept` 支持返回指定结果字段拦截或改写引擎行为。"
        ),
        "engine_headers": ("钩子名称", "模式", "参数字段", "返回结果字段"),
        "payload_heading": "关联 Hook 与 Payload 类型索引",
        "payload_intro": (
            "以下类型来自 `ccb_platform_v1.d.lua`，点击直接跳转到对应字典分卷。"
        ),
        "payload_headers": ("类型名称", "所属分卷", "字段数", "源码行"),
        "std_heading": "纯 Lua 标准库模块 (data/lua/std/*)",
        "std_headers": ("模块", "源码路径", "导出函数"),
        "observe": "observe（观察）",
        "intercept": "intercept（拦截）",
        "none": "无",
    },
    "en": {
        "title": "Native Hooks & Events Dictionary (ccb_hooks)",
        "generated": (
            "Generated from CCB `data/lua/types/ccb_hooks.d.lua` and engine hook sources; "
            "do not edit by hand."
        ),
        "overview_heading": "Overview & Navigation",
        "overview_body": (
            "The Native Hook SDK (`require(\"ccb_hooks\")`) provides load-time registration, "
            "a `hooks_frozen` barrier, deterministic dependency-ordered resolution, and "
            "dual-path dispatch (single-state fast closures vs cross-state slots). "
            "Maximum recursion depth is `MAX_HOOK_DEPTH = {max_depth}`.\n\n"
            "> For architecture deep dives, L5 design rules, and magic formula handlers see "
            "[Native Hook Engine Deep Dive](reference/native-hooks.md). "
            "For step-by-step tutorials see "
            "[Native Hooks & Events Tutorial](../../../mods/native-hooks-and-events.md)."
        ),
        "summary_line": (
            "**Hooks contract summary:** `{classes}` SDK classes, `{functions}` SDK functions, "
            "`{param_types}` parameter schema tokens, `{engine_hooks}` native engine hooks "
            "({observe_count} `observe` / {intercept_count} `intercept`), "
            "`{std_modules}` `data/lua/std/*` modules."
        ),
        "prefix_heading": "Official Mod ID to Hook Prefix Map",
        "prefix_headers": ("Lowercased Mod ID", "Canonical Hook Prefix"),
        "prefix_intro": (
            "Every Hook ID must match `^[a-z0-9_]+:[a-z0-9_]+(\\.[a-z0-9_]+)+$`; "
            "unlisted Mod IDs default to lowercased `mod_id`."
        ),
        "schema_heading": "Supported params Schema Type Tokens",
        "schema_intro": (
            "Extracted from `TYPE_CHECKS` in `data/lua/ccb_hooks.lua`; supports `?` optional "
            "suffix and `a|b` union syntax."
        ),
        "classes_heading": "ccb_hooks.d.lua SDK Classes & Option Tables",
        "functions_heading": "ccb_hooks.* SDK Functions",
        "engine_hooks_heading": "Engine Script Hooks (ccb.runtime.hook)",
        "engine_hooks_intro": (
            "Extracted from `src/scripting/lua_platform/rt_hooks/hook_specs.cpp`; "
            "`observe` hooks are notification-only while `intercept` hooks accept listed "
            "result fields to allow, deny, or transform engine behavior."
        ),
        "engine_headers": ("Hook Name", "Mode", "Payload Fields", "Result Fields"),
        "payload_heading": "Related Hook & Payload Types Index",
        "payload_intro": (
            "Types below are declared in `ccb_platform_v1.d.lua`; click to jump to their "
            "dictionary volume."
        ),
        "payload_headers": ("Type Name", "Volume", "Fields", "Source Line"),
        "std_heading": "Pure-Lua Standard Modules (data/lua/std/*)",
        "std_headers": ("Module", "Source Path", "Exported Functions"),
        "observe": "observe",
        "intercept": "intercept",
        "none": "none",
    },
}


class LuaReferenceError(ValueError):
    """Lua Platform v1 contract or declarations are invalid or inconsistent."""


@dataclass(frozen=True)
class AliasDecl:
    name: str
    definition: str
    doc: str
    line: int


@dataclass(frozen=True)
class FieldDecl:
    name: str
    optional: bool
    type_str: str
    desc: str
    doc: str
    line: int


@dataclass(frozen=True)
class OperatorDecl:
    signature: str
    line: int


@dataclass
class ClassDecl:
    name: str
    bases: list[str]
    doc: str
    line: int
    fields: list[FieldDecl] = field(default_factory=list)
    operators: list[OperatorDecl] = field(default_factory=list)


@dataclass(frozen=True)
class ParamDecl:
    name: str
    optional: bool
    type_str: str
    desc: str


@dataclass(frozen=True)
class ReturnDecl:
    type_str: str
    rest: str


@dataclass(frozen=True)
class FunctionDecl:
    owner: str
    call_sep: str
    name: str
    raw_params: str
    params: list[ParamDecl]
    returns: list[ReturnDecl]
    doc: str
    line: int


@dataclass(frozen=True)
class ParsedDeclarations:
    aliases: dict[str, AliasDecl]
    classes: dict[str, ClassDecl]
    functions: list[FunctionDecl]


@dataclass(frozen=True)
class EngineHookSpec:
    name: str
    mode: str
    args: list[str]
    result_fields: list[str]


@dataclass(frozen=True)
class StdModuleSpec:
    module_name: str
    source_path: str
    functions: list[str]


@dataclass(frozen=True)
class HooksContract:
    parsed: ParsedDeclarations
    param_types: list[str]
    prefix_map: list[tuple[str, str]]
    max_depth: int
    engine_hooks: list[EngineHookSpec]
    std_modules: list[StdModuleSpec]


def run_git(repository: Path, *args: str) -> bytes:
    """Run a read-only git command in the source repository."""
    result = subprocess.run(
        ["git", "-C", str(repository), *args],
        check=False,
        capture_output=True,
    )
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise LuaReferenceError(message or f"git {' '.join(args)} failed")
    return result.stdout


def git_show(repository: Path, commit: str, path: str) -> bytes:
    """Read an exact file blob from git at ``commit:path``."""
    return run_git(repository, "show", f"{commit}:{path}")


def git_show_optional(repository: Path, commit: str, path: str | None) -> str | None:
    """Return UTF-8 text from ``commit:path`` or ``None`` if absent."""
    if not path:
        return None
    result = subprocess.run(
        ["git", "-C", str(repository), "show", f"{commit}:{path}"],
        check=False,
        capture_output=True,
    )
    if result.returncode != 0:
        return None
    return result.stdout.decode("utf-8")


ENGINE_HOOK_SPEC_RE = re.compile(
    r'\{\s*"(on_[a-z0-9_]+)"\s*,\s*script_hook_mode::(observe|intercept)\s*,'
    r'\s*\{([^}]*)\}(?:\s*,\s*\{([^}]*)\})?\s*\}',
    re.S,
)
STD_FUNC_RE = re.compile(r"^function\s+([A-Za-z0-9_.:]+)\(([^)]*)\)", re.M)


def parse_hook_param_types(lua_text: str) -> list[str]:
    """Extract supported param schema tokens from data/lua/ccb_hooks.lua."""
    block = re.search(r"local TYPE_CHECKS\s*=\s*\{(.*?)\n\}", lua_text, re.S)
    if not block:
        return []
    matches = re.findall(
        r'^\s*(?:\["([^"]+)"\]|([A-Za-z_][A-Za-z0-9_]*))\s*=',
        block.group(1),
        re.M,
    )
    return [a or b for a, b in matches]


def parse_prefix_map(cpp_text: str) -> list[tuple[str, str]]:
    """Extract official mod_id -> hook prefix overrides from hook_registry.cpp."""
    block = re.search(
        r"HookRegistry::normalize_prefix\(.*?\)\s*\{(.*?)\n\}",
        cpp_text,
        re.S,
    )
    if not block:
        return []
    return re.findall(
        r'if\(\s*lower\s*==\s*"([^"]+)"\s*\)\s*\{\s*return\s*"([^"]+)";',
        block.group(1),
    )


def parse_max_hook_depth(header_text: str) -> int:
    """Extract max_hook_depth constant from hook_registry.h."""
    match = re.search(r"max_hook_depth\s*=\s*(\d+)", header_text)
    return int(match.group(1)) if match else 64


def parse_engine_hook_specs(cpp_text: str) -> list[EngineHookSpec]:
    """Extract script_hook_specs() entries from hook_specs.cpp."""
    specs: list[EngineHookSpec] = []
    for name, mode, args_raw, res_raw in ENGINE_HOOK_SPEC_RE.findall(cpp_text):
        args = [tok.strip().strip('"') for tok in args_raw.split(",") if tok.strip()]
        res = [tok.strip().strip('"') for tok in res_raw.split(",") if tok.strip()]
        specs.append(EngineHookSpec(name=name, mode=mode, args=args, result_fields=res))
    specs.sort(key=lambda s: s.name)
    return specs


def parse_std_module(source_path: str, lua_text: str) -> StdModuleSpec:
    """Extract exported M.<fn>(...) signatures from a data/lua/std/*.lua module."""
    stem = Path(source_path).stem
    funcs = [
        f"{name.removeprefix('M.')}({params.strip()})"
        for name, params in STD_FUNC_RE.findall(lua_text)
    ]
    return StdModuleSpec(module_name=f"std.{stem}", source_path=source_path, functions=funcs)


def load_hooks_contract(
    repository: Path,
    commit: str,
    config: dict[str, Any],
) -> HooksContract | None:
    """Load ccb_hooks.d.lua and optional engine hook sources at ``commit``."""
    hooks_decl_path = config.get("hooks_declarations_path")
    if not hooks_decl_path:
        return None
    hooks_decl_text = git_show_optional(repository, commit, hooks_decl_path)
    if hooks_decl_text is None:
        return None
    parsed = parse_declarations(hooks_decl_text)

    hooks_lua = git_show_optional(repository, commit, config.get("hooks_source_path"))
    param_types = parse_hook_param_types(hooks_lua) if hooks_lua else []

    reg_cpp = git_show_optional(repository, commit, config.get("hooks_registry_path"))
    prefix_map = parse_prefix_map(reg_cpp) if reg_cpp else []

    reg_hdr = git_show_optional(repository, commit, config.get("hooks_registry_header_path"))
    max_depth = parse_max_hook_depth(reg_hdr) if reg_hdr else 64

    specs_cpp = git_show_optional(repository, commit, config.get("hooks_specs_path"))
    engine_hooks = parse_engine_hook_specs(specs_cpp) if specs_cpp else []

    std_modules: list[StdModuleSpec] = []
    for std_path in config.get("hooks_std_paths", []):
        std_text = git_show_optional(repository, commit, std_path)
        if std_text is not None:
            std_modules.append(parse_std_module(std_path, std_text))

    return HooksContract(
        parsed=parsed,
        param_types=param_types,
        prefix_map=prefix_map,
        max_depth=max_depth,
        engine_hooks=engine_hooks,
        std_modules=std_modules,
    )


def load_config(path: Path = CONFIG_PATH) -> dict[str, Any]:
    """Load and validate config/lua-platform-v1-reference.yml."""
    if not path.is_file():
        raise LuaReferenceError(f"missing config file: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise LuaReferenceError(f"{path} must use schema_version: 1")
    commit = data.get("source_commit")
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise LuaReferenceError(f"{path}: source_commit must be a 40-char lowercase SHA")
    volumes = data.get("volumes")
    if not isinstance(volumes, list) or len(volumes) != 7:
        raise LuaReferenceError(f"{path}: volumes must list exactly 7 reference volumes")
    return data


def resolve_commit(repository: Path | None, config: dict[str, Any], override: str | None) -> str:
    """Resolve pinned or overridden commit to a full 40-char SHA."""
    target = override or config["source_commit"]
    if repository is None:
        if not re.fullmatch(r"[0-9a-f]{40}", target):
            raise LuaReferenceError("--source-repo is required to resolve non-SHA ref")
        return target
    resolved = run_git(repository, "rev-parse", f"{target}^{{commit}}").decode("utf-8").strip()
    if not re.fullmatch(r"[0-9a-f]{40}", resolved):
        raise LuaReferenceError(f"resolved invalid commit SHA: {resolved}")
    return resolved


def split_type_and_rest(text: str) -> tuple[str, str]:
    """Split a LuaLS type expression from trailing prose using balanced delimiters."""
    s = text.strip()
    if not s:
        return "", ""
    paren = angle = brace = bracket = 0
    quote: str | None = None
    i = 0
    n = len(s)
    expect_ret = False
    while i < n:
        ch = s[i]
        if quote is not None:
            if ch == "\\" and i + 1 < n:
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in ("'", '"'):
            quote = ch
            i += 1
            continue
        if ch == "(":
            paren += 1
        elif ch == ")":
            paren = max(0, paren - 1)
            if paren == 0 and angle == 0 and brace == 0 and bracket == 0:
                if i + 1 < n and s[i + 1] == ":":
                    expect_ret = True
        elif ch == "<":
            angle += 1
        elif ch == ">":
            angle = max(0, angle - 1)
        elif ch == "{":
            brace += 1
        elif ch == "}":
            brace = max(0, brace - 1)
        elif ch == "[":
            bracket += 1
        elif ch == "]":
            bracket = max(0, bracket - 1)
        elif ch.isspace() and paren == 0 and angle == 0 and brace == 0 and bracket == 0:
            j = i
            while j < n and s[j].isspace():
                j += 1
            prev_char = s[i - 1] if i > 0 else ""
            next_char = s[j] if j < n else ""
            if expect_ret:
                expect_ret = False
                i = j
                continue
            if prev_char in ("|", "&", ",", ":") or next_char in ("|", "&"):
                i = j
                continue
            return s[:i], s[j:].strip()
        if expect_ret and ch != ")" and not ch.isspace() and ch != ":":
            expect_ret = False
        i += 1
    return s, ""


def parse_declarations(text: str) -> ParsedDeclarations:
    """Parse LuaLS classes, fields, operators, aliases, and functions from .d.lua."""
    aliases: dict[str, AliasDecl] = {}
    classes: dict[str, ClassDecl] = {}
    functions: list[FunctionDecl] = []

    pending_docs: list[str] = []
    pending_params: list[ParamDecl] = []
    pending_returns: list[ReturnDecl] = []
    current_class: ClassDecl | None = None
    active_alias_name: str | None = None
    active_alias_parts: list[str] = []
    active_alias_doc = ""
    active_alias_line = 0

    def flush_alias() -> None:
        nonlocal active_alias_name, active_alias_parts, active_alias_doc, active_alias_line
        if active_alias_name is None:
            return
        parts = [part.strip() for part in active_alias_parts if part.strip()]
        definition = ""
        for part in parts:
            if not definition:
                definition = part
            elif definition.endswith("|") or part.startswith("|"):
                definition = f"{definition} {part}"
            else:
                definition = f"{definition} | {part}"
        aliases[active_alias_name] = AliasDecl(
            name=active_alias_name,
            definition=definition,
            doc=active_alias_doc,
            line=active_alias_line,
        )
        active_alias_name = None
        active_alias_parts = []
        active_alias_doc = ""
        active_alias_line = 0

    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            flush_alias()
            pending_docs.clear()
            pending_params.clear()
            pending_returns.clear()
            continue

        if line.startswith("---|"):
            if active_alias_name is not None:
                active_alias_parts.append(line[4:].strip())
            continue

        if active_alias_name is not None:
            flush_alias()

        if line.startswith("---@meta"):
            pending_docs.clear()
            continue

        if line.startswith("---@alias "):
            match = ALIAS_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @alias declaration: {line}")
            active_alias_name = match.group(1)
            first_part = (match.group(2) or "").strip()
            active_alias_parts = [first_part] if first_part else []
            active_alias_doc = " ".join(pending_docs).strip()
            active_alias_line = lineno
            pending_docs.clear()
            current_class = None
            continue

        if line.startswith("---@class "):
            match = CLASS_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @class declaration: {line}")
            cname = match.group(1)
            bases = (
                [b.strip() for b in match.group(2).split(",") if b.strip()]
                if match.group(2)
                else []
            )
            decl = ClassDecl(
                name=cname,
                bases=bases,
                doc=" ".join(pending_docs).strip(),
                line=lineno,
            )
            classes[cname] = decl
            current_class = decl
            pending_docs.clear()
            pending_params.clear()
            pending_returns.clear()
            continue

        if line.startswith("---@field "):
            if current_class is None:
                raise LuaReferenceError(f"d.lua:{lineno}: @field outside @class: {line}")
            match = FIELD_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @field: {line}")
            raw_name = match.group(1)
            optional = raw_name.endswith("?")
            fname = raw_name[:-1] if optional else raw_name
            type_str, desc = split_type_and_rest(match.group(2))
            current_class.fields.append(
                FieldDecl(
                    name=fname,
                    optional=optional,
                    type_str=type_str or "any",
                    desc=desc,
                    doc=" ".join(pending_docs).strip(),
                    line=lineno,
                )
            )
            pending_docs.clear()
            continue

        if line.startswith("---@operator "):
            if current_class is None:
                raise LuaReferenceError(f"d.lua:{lineno}: @operator outside @class: {line}")
            match = OPERATOR_RE.match(line)
            if match:
                current_class.operators.append(OperatorDecl(match.group(1).strip(), lineno))
            pending_docs.clear()
            continue

        if line.startswith("---@param "):
            match = PARAM_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @param: {line}")
            raw_name = match.group(1)
            optional = raw_name.endswith("?")
            pname = raw_name[:-1] if optional else raw_name
            type_str, desc = split_type_and_rest(match.group(2))
            pending_params.append(
                ParamDecl(
                    name=pname,
                    optional=optional,
                    type_str=type_str or "any",
                    desc=desc,
                )
            )
            continue

        if line.startswith("---@return "):
            match = RETURN_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @return: {line}")
            type_str, rest = split_type_and_rest(match.group(1))
            pending_returns.append(ReturnDecl(type_str=type_str or "any", rest=rest))
            continue

        if line.startswith("---"):
            doc_line = line[3:].strip()
            if doc_line:
                pending_docs.append(doc_line)
            continue

        if line.startswith("--"):
            continue

        fmatch = FUNC_RE.match(line)
        if fmatch:
            functions.append(
                FunctionDecl(
                    owner=fmatch.group(1),
                    call_sep=fmatch.group(2),
                    name=fmatch.group(3),
                    raw_params=fmatch.group(4).strip(),
                    params=list(pending_params),
                    returns=list(pending_returns),
                    doc=" ".join(pending_docs).strip(),
                    line=lineno,
                )
            )
            pending_docs.clear()
            pending_params.clear()
            pending_returns.clear()
            continue

        pending_docs.clear()
        pending_params.clear()
        pending_returns.clear()

    flush_alias()
    return ParsedDeclarations(aliases=aliases, classes=classes, functions=functions)


def load_and_validate_contract(
    repository: Path,
    commit: str,
    config: dict[str, Any],
) -> tuple[dict[str, Any], ParsedDeclarations]:
    """Load JSON contract and LuaLS declarations from git and verify parity."""
    contract_raw = git_show(repository, commit, config["api_contract_path"])
    try:
        contract = json.loads(contract_raw)
    except json.JSONDecodeError as error:
        raise LuaReferenceError(f"{config['api_contract_path']}: invalid JSON: {error}") from error
    if not isinstance(contract, dict):
        raise LuaReferenceError("API contract JSON must be an object")

    schema_path = config.get("api_schema_path")
    if schema_path:
        try:
            schema = json.loads(git_show(repository, commit, schema_path))
            jsonschema.Draft202012Validator(schema).validate(contract)
        except (json.JSONDecodeError, jsonschema.ValidationError) as error:
            raise LuaReferenceError(f"API contract failed schema {schema_path}: {error}") from error

    if contract.get("contract_id") != "ccb_platform_api_v1" or contract.get("schema_version") != 1:
        raise LuaReferenceError("unsupported ccb_platform_api_v1 contract version or id")

    lua_luals = contract.get("lua_luals", {})
    classes = lua_luals.get("classes", [])
    functions = lua_luals.get("functions", [])
    if lua_luals.get("class_count") != len(classes):
        raise LuaReferenceError("lua_luals.class_count mismatch")
    if lua_luals.get("function_count") != len(functions):
        raise LuaReferenceError("lua_luals.function_count mismatch")

    decl_raw = git_show(repository, commit, config["declarations_path"]).decode("utf-8")
    parsed = parse_declarations(decl_raw)

    json_class_names = [item["name"] for item in classes]
    if len(json_class_names) != len(set(json_class_names)):
        raise LuaReferenceError("duplicate class names in lua_luals.classes")
    missing_classes = sorted(set(json_class_names) - set(parsed.classes))
    if missing_classes:
        raise LuaReferenceError(
            "classes in JSON missing from .d.lua: " + ", ".join(missing_classes[:10])
        )

    json_func_keys = {(item["owner"], item["name"]) for item in functions}
    if len(json_func_keys) != len(functions):
        raise LuaReferenceError("duplicate (owner, name) functions in lua_luals.functions")
    parsed_func_keys = {(fn.owner, fn.name) for fn in parsed.functions}
    missing_funcs = sorted(json_func_keys - parsed_func_keys)
    if missing_funcs:
        raise LuaReferenceError(
            "functions in JSON missing from .d.lua: "
            + ", ".join(f"{o}.{n}" for o, n in missing_funcs[:10])
        )
    return contract, parsed


def classify_class(name: str) -> str:
    """Deterministically assign every LuaLS class to one of the 7 volume slugs."""
    if name in CORE_CLASSES:
        return "entrypoint-and-core"
    if name in STATE_TASKS_PRES_CLASSES:
        return "state-tasks-presentation"
    if "Dialogue" in name:
        return "dialogue"
    if (
        name in RUNTIME_EXTRA_CLASSES
        or name == "CcbHooksNative"
        or name.startswith("CcbNativeHook")
        or name.endswith("Hook")
        or name.endswith("Payload")
        or name.startswith("CcbEnchantment")
    ):
        return "runtime-and-events"
    if (
        name in CONTENT_EXTRA_CLASSES
        or name.startswith("Ordered")
        or ((name.endswith("Definition") or name.endswith("DefinitionOptions"))
            and not name.startswith("Ccb"))
    ):
        return "content"
    if name in SERVICE_EXTRA_CLASSES or name.startswith("Ccb"):
        return "services"
    return "class-index"


def partition_contract(
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
) -> tuple[dict[str, list[str]], dict[str, str], dict[str, list[FunctionDecl]]]:
    """Partition all JSON classes and functions across the 7 volumes."""
    json_classes = [item["name"] for item in contract["lua_luals"]["classes"]]
    json_func_set = {(item["owner"], item["name"]) for item in contract["lua_luals"]["functions"]}

    class_volume: dict[str, str] = {}
    volume_classes: dict[str, list[str]] = defaultdict(list)
    for cname in json_classes:
        slug = classify_class(cname)
        class_volume[cname] = slug
        volume_classes[slug].append(cname)

    funcs_by_owner: dict[str, list[FunctionDecl]] = defaultdict(list)
    for fn in parsed.functions:
        if (fn.owner, fn.name) in json_func_set:
            if fn.owner not in class_volume:
                raise LuaReferenceError(f"function {fn.owner}.{fn.name} owner not in classes")
            funcs_by_owner[fn.owner].append(fn)

    for owner in funcs_by_owner:
        funcs_by_owner[owner].sort(key=lambda fn: (fn.name, fn.line))

    ordered_volumes = order_volume_classes(volume_classes, contract)
    covered_classes = sum(len(v) for v in ordered_volumes.values())
    covered_funcs = sum(len(funcs_by_owner.get(c, [])) for v in ordered_volumes.values() for c in v)
    if covered_classes != len(json_classes):
        raise LuaReferenceError(
            f"class coverage mismatch: {covered_classes} != {len(json_classes)}"
        )
    if covered_funcs != len(json_func_set):
        raise LuaReferenceError(
            f"function coverage mismatch: {covered_funcs} != {len(json_func_set)}"
        )
    return ordered_volumes, class_volume, funcs_by_owner


def order_volume_classes(
    volume_classes: dict[str, list[str]],
    contract: dict[str, Any],
) -> dict[str, list[str]]:
    """Order classes ergonomically within each volume."""
    priority: dict[str, list[str]] = {
        "entrypoint-and-core": [
            "CcbPlatformV1",
            "ModDefinition",
            "ModDefinitionOptions",
            "CcbResult",
            "CcbPlatformResultError",
            "GameHandle",
            "CcbHandlesApi",
            "GameId",
            "GameEnum",
            "PointCoord",
            "TripointCoord",
            "TimeDuration",
            "TimePoint",
            "UnitValue",
            "LocalizedText",
            "NullValue",
        ],
        "content": ["CcbPlatformContent", "ScriptMapgenContext", "MapgenPatch"],
        "runtime-and-events": ["CcbPlatformRuntime", "CcbPlatformNativeEventsApi"],
        "services": ["CcbPlatformServices"],
        "dialogue": [
            "CcbPlatformDialogueApi",
            "PlatformDialogueContext",
            "StaticDialogueActions",
            "StaticDialoguePredicates",
        ],
        "state-tasks-presentation": [
            "CcbPlatformState",
            "CcbPlatformStateScope",
            "CcbPlatformStateKeyPage",
            "CcbPlatformTasks",
            "PlatformTaskPayload",
            "PlatformTaskMigration",
            "CcbPlatformTaskSnapshot",
            "CcbPlatformTaskPage",
            "CcbPlatformTaskParticipantDescriptor",
            "CcbPlatformPresentation",
            "PlatformCanvasOptions",
            "PlatformCanvasContext",
            "PlatformChoice",
            "PlatformTextInputOptions",
        ],
        "class-index": [],
    }
    ordered: dict[str, list[str]] = {}
    for slug in (
        "entrypoint-and-core",
        "content",
        "runtime-and-events",
        "services",
        "dialogue",
        "state-tasks-presentation",
        "class-index",
    ):
        items = set(volume_classes.get(slug, []))
        head = [name for name in priority.get(slug, []) if name in items]
        tail = sorted(items - set(head))
        ordered[slug] = head + tail
    return ordered


def code(value: object) -> str:
    """Format an inline code value safely as HTML <code>."""
    return f"<code>{html.escape(str(value), quote=True)}</code>"


def escape_prose(text: str) -> str:
    """Escape raw angle-bracket generics and Markdown table pipes in docstrings."""
    if not text:
        return ""
    parts = re.split(r"(`[^`]*`)", text.replace("\n", " "))
    out: list[str] = []
    for index, part in enumerate(parts):
        if index % 2 == 1:
            out.append(part.replace("|", "&#124;"))
        else:
            escaped = TAG_RE.sub(lambda m: f"&lt;{m.group(1)}&gt;", part)
            out.append(escaped.replace("|", "&#124;"))
    return " ".join("".join(out).split())


def cell(value: object) -> str:
    """Sanitize a Markdown table cell string."""
    return str(value).replace("|", "&#124;").replace("\n", " ")


def d_lua_link(commit: str, decl_path: str, line: int) -> str:
    """Return a GitHub permalink to a specific line in ccb_platform_v1.d.lua."""
    url = f"{SOURCE_BASE_URL}/{commit}/{decl_path}#L{line}"
    return f"[{code(f'{decl_path}:{line}')}]({url})"


def class_link(cname: str, class_volume: dict[str, str], current_slug: str) -> str:
    """Return a relative Markdown link to a class heading across volumes."""
    target_slug = class_volume.get(cname)
    if not target_slug:
        return code(cname)
    anchor = cname.lower()
    if target_slug == current_slug:
        return f"[{code(cname)}](#{anchor})"
    return f"[{code(cname)}]({target_slug}.md#{anchor})"


def format_param_cell(fn: FunctionDecl, language: str) -> str:
    """Format function parameters concisely for a Markdown table cell."""
    if not fn.params:
        return code(fn.raw_params) if fn.raw_params else TEXT[language]["none"]
    items: list[str] = []
    for param in fn.params:
        opt = "?" if param.optional else ""
        entry = f"{code(param.name + opt)}: {code(param.type_str)}"
        if param.desc:
            entry += f" — {escape_prose(param.desc)}"
        items.append(entry)
    return "<br>".join(items)


def format_return_cell(fn: FunctionDecl, language: str) -> str:
    """Format function return annotations concisely for a Markdown table cell."""
    if not fn.returns:
        return code("nil")
    items: list[str] = []
    for ret in fn.returns:
        entry = code(ret.type_str)
        if ret.rest:
            entry += f" — {escape_prose(ret.rest)}"
        items.append(entry)
    return "<br>".join(items)


def content_method_group(name: str) -> str:
    """Group CcbPlatformContent methods for readable chunking."""
    if name[:1].isupper():
        return "constructors"
    if name.startswith("define_"):
        return "define"
    if name.startswith("edit_"):
        return "edit"
    if name.startswith("upsert_"):
        return "upsert"
    return "other"


def render_function_table(
    funcs: list[FunctionDecl],
    owner: str,
    language: str,
) -> list[str]:
    """Render a list of FunctionDecl records as a Markdown table."""
    headers = TEXT[language]["method_headers"]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for fn in funcs:
        marker = f"<!-- ccb-lua-function:{owner}.{fn.name} -->"
        sig = f"{fn.owner}{fn.call_sep}{fn.name}({fn.raw_params})"
        desc = escape_prose(fn.doc) if fn.doc else TEXT[language]["none"]
        lines.append(
            "| "
            + " | ".join(
                cell(v)
                for v in (
                    marker + code(sig),
                    format_param_cell(fn, language),
                    format_return_cell(fn, language),
                    desc,
                )
            )
            + " |"
        )
    return lines


def render_class_section(
    decl: ClassDecl,
    funcs: list[FunctionDecl],
    class_volume: dict[str, str],
    current_slug: str,
    language: str,
    commit: str,
    decl_path: str,
) -> list[str]:
    """Render a complete class section (heading, metadata, fields, operators, functions)."""
    strings = TEXT[language]
    lines = [
        f"### {decl.name}",
        "",
        f"<!-- ccb-lua-class:{decl.name} -->",
    ]
    meta_parts = [f"**{strings['source_line']}:** {d_lua_link(commit, decl_path, decl.line)}"]
    if decl.bases:
        base_links = ", ".join(
            class_link(base, class_volume, current_slug) for base in decl.bases
        )
        meta_parts.append(f"**{strings['inherits']}:** {base_links}")
    lines.append(" · ".join(meta_parts))
    lines.append("")
    if decl.doc:
        lines.append(escape_prose(decl.doc))
        lines.append("")

    if decl.fields:
        headers = strings["field_headers"]
        lines.extend(
            [
                f"**{strings['fields_heading']} ({len(decl.fields)}):**",
                "",
                "| " + " | ".join(headers) + " |",
                "| " + " | ".join("---" for _ in headers) + " |",
            ]
        )
        for fld in decl.fields:
            fname = fld.name + ("?" if fld.optional else "")
            desc_parts = [p for p in (fld.doc, fld.desc) if p]
            desc = escape_prose(" ".join(desc_parts)) if desc_parts else strings["none"]
            lines.append(
                "| "
                + " | ".join(cell(v) for v in (code(fname), code(fld.type_str), desc))
                + " |"
            )
        lines.append("")

    if decl.operators:
        ops = ", ".join(code(op.signature) for op in decl.operators)
        lines.append(f"**{strings['operators_heading']}:** {ops}")
        lines.append("")

    if funcs:
        if decl.name == "CcbPlatformContent" and len(funcs) > 25:
            grouped: dict[str, list[FunctionDecl]] = defaultdict(list)
            for fn in funcs:
                grouped[content_method_group(fn.name)].append(fn)
            for group_key in ("constructors", "define", "edit", "upsert", "other"):
                group_funcs = grouped.get(group_key)
                if not group_funcs:
                    continue
                label = CONTENT_GROUP_LABELS[language][group_key]
                lines.append(f"#### {label} ({len(group_funcs)})")
                lines.append("")
                lines.extend(render_function_table(group_funcs, decl.name, language))
                lines.append("")
        else:
            lines.append(f"**{strings['methods_heading']} ({len(funcs)}):**")
            lines.append("")
            lines.extend(render_function_table(funcs, decl.name, language))
            lines.append("")
    return lines


def render_tutorial_links(slug: str, language: str, prefix: str) -> str:
    """Return formatted companion tutorial links for a volume or hooks page."""
    entries = TUTORIAL_LINKS.get(slug, [])
    if not entries:
        return ""
    idx = 1 if language == "zh_CN" else 2
    return " · ".join(f"[{entry[idx]}]({prefix}{entry[0]})" for entry in entries)


def render_volume_header(
    volume: dict[str, Any],
    all_volumes: list[dict[str, Any]],
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    vol_class_count: int,
    vol_func_count: int,
    language: str,
    commit: str,
    config: dict[str, Any],
) -> list[str]:
    """Render shared top banner, metadata summary, tutorial links, and volume nav strip."""
    strings = TEXT[language]
    title = volume["title"][language]
    slug = volume["slug"]
    total_classes = contract["lua_luals"]["class_count"]
    total_functions = contract["lua_luals"]["function_count"]
    export_roots = len(contract.get("native", {}).get("export_roots", []))
    reg_files = len(contract.get("native", {}).get("registration_files", []))

    nav_links = []
    for item in all_volumes:
        item_title = item["title"][language]
        if item["slug"] == slug:
            nav_links.append(f"**{item_title}**")
        else:
            nav_links.append(f"[{item_title}]({item['slug']}.md)")

    quick_nav = " · ".join(
        [
            f"[{strings['portal_link']}](../index.md)",
            f"[{strings['cheatsheet_link']}](../cheatsheet.md)",
            f"[{strings['hooks_link']}](../hooks-reference.md)",
            f"[{strings['overview_link']}](../overview.md)",
            f"[{strings['index_link']}](class-index.md)",
        ]
    )
    tut_links = render_tutorial_links(slug, language, "../../../../")

    lines = [
        f"# {title}",
        "",
        f"> {strings['generated']}",
        f"> {strings['commit']}: `{commit}` · {quick_nav}",
    ]
    if tut_links:
        lines.append(f"> **{strings['tutorial_label']}:** {tut_links}")
    lines.extend(
        [
            "",
            (
                f"<!-- ccb-lua-api-v1-summary: total_classes={total_classes} "
                f"total_functions={total_functions} volume_classes={vol_class_count} "
                f"volume_functions={vol_func_count} -->"
            ),
            (
                f"**{strings['source_label']}:** `{config['api_contract_path']}`, "
                f"`{config['declarations_path']}`"
            ),
            "",
            strings["summary_line"].format(
                total_classes=total_classes,
                total_functions=total_functions,
                total_aliases=len(parsed.aliases),
                export_roots=export_roots,
                reg_files=reg_files,
                vol_classes=vol_class_count,
                vol_functions=vol_func_count,
            ),
            "",
            f"**{strings['nav_title']}:** " + " · ".join(nav_links),
            "",
        ]
    )
    return lines


def render_entrypoint_extras(
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    class_volume: dict[str, str],
    language: str,
    commit: str,
) -> list[str]:
    """Render entrypoint contract, root namespace table, and native export summary."""
    strings = TEXT[language]
    entry = contract["entrypoint"]
    public_root = contract["public_root"]
    native = contract.get("native", {})
    export_roots = native.get("export_roots", [])
    reg_files = native.get("registration_files", [])

    lines = [
        f"## {strings['entrypoint_title']}",
        "",
        strings["entrypoint_desc"].format(
            req=entry["require_expression"],
            root_class=entry["root_class"],
            globals=entry["global_tables"],
        ),
        "",
        f"## {strings['root_fields_title']}",
        "",
        "| " + " | ".join(strings["root_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["root_headers"]) + " |",
    ]
    root_decl = parsed.classes.get(public_root["name"])
    root_types = {f.name: f.type_str for f in root_decl.fields} if root_decl else {}
    for item in public_root.get("fields", []):
        fname = item["name"]
        ftype = root_types.get(fname, item["type"])
        target_name = ftype if ftype in class_volume else fname
        target = class_link(target_name, class_volume, "entrypoint-and-core")
        if target_name not in class_volume:
            target = code(ftype)
        lines.append(
            "| " + " | ".join(cell(v) for v in (code(fname), code(ftype), target)) + " |"
        )
    lines.extend(
        [
            "",
            f"## {strings['native_roots_title']}",
            "",
            strings["native_desc"].format(
                export_roots=len(export_roots),
                reg_files=len(reg_files),
            ),
            "",
        ]
    )
    if export_roots:
        lines.extend(
            [
                "| " + " | ".join(strings["native_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["native_headers"]) + " |",
            ]
        )
        for root_item in sorted(export_roots, key=lambda r: r.get("lua_name", r["id"])):
            reg = root_item.get("registration", {})
            path = reg.get("path", "")
            rline = reg.get("line", 1)
            src_url = f"{SOURCE_BASE_URL}/{commit}/{path}#L{rline}"
            src_link = f"[{code(f'{path}:{rline}')}]({src_url})" if path else strings["none"]
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (
                        code(root_item.get("lua_name", root_item["id"])),
                        code(root_item.get("cpp_type", "")),
                        code(reg.get("installer", "")),
                        src_link,
                    )
                )
                + " |"
            )
        lines.append("")
    return lines


def render_content_quick_lookup(
    funcs_by_owner: dict[str, list[FunctionDecl]],
    language: str,
) -> list[str]:
    """Render Ren'Py-style summary table of CcbPlatformContent groups."""
    strings = TEXT[language]
    cfns = funcs_by_owner.get("CcbPlatformContent", [])
    grouped: dict[str, list[FunctionDecl]] = defaultdict(list)
    for fn in cfns:
        grouped[content_method_group(fn.name)].append(fn)
    lines = [
        f"## {strings['quick_lookup_title']}",
        "",
        "| " + " | ".join(strings["content_group_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["content_group_headers"]) + " |",
    ]
    for group_key in ("constructors", "define", "edit", "upsert", "other"):
        items = grouped.get(group_key, [])
        if not items:
            continue
        label = CONTENT_GROUP_LABELS[language][group_key]
        desc = CONTENT_GROUP_DESC[language][group_key]
        samples = ", ".join(code(fn.name) for fn in items[:5])
        lines.append(
            "| " + " | ".join(cell(v) for v in (label, len(items), desc, samples)) + " |"
        )
    lines.append("")
    return lines


def render_runtime_quick_lookup(
    funcs_by_owner: dict[str, list[FunctionDecl]],
    language: str,
) -> list[str]:
    """Render quick-lookup table for CcbPlatformRuntime methods and hooks pointer."""
    strings = TEXT[language]
    rfns = funcs_by_owner.get("CcbPlatformRuntime", [])
    lines = [
        f"> {strings['runtime_hooks_note']}",
        "",
        f"## {strings['quick_lookup_title']}: `ccb.runtime`",
        "",
        "| " + " | ".join(strings["runtime_quick_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["runtime_quick_headers"]) + " |",
    ]
    for fn in rfns:
        sig = f"ccb.runtime.{fn.name}({fn.raw_params})"
        ret = code(" | ".join(r.type_str for r in fn.returns)) if fn.returns else code("nil")
        desc = escape_prose(fn.doc.split(".")[0]) if fn.doc else strings["none"]
        lines.append(
            "| "
            + " | ".join(cell(v) for v in (code(sig), format_param_cell(fn, language), ret, desc))
            + " |"
        )
    lines.append("")
    return lines


def render_dialogue_quick_lookup(
    funcs_by_owner: dict[str, list[FunctionDecl]],
    class_volume: dict[str, str],
    language: str,
) -> list[str]:
    """Render quick-lookup summary for dialogue core APIs."""
    strings = TEXT[language]
    lines = [
        f"> {strings['dialogue_note']}",
        "",
        f"## {strings['dialogue_quick_title']}",
        "",
        "| " + " | ".join(strings["service_dir_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["service_dir_headers"]) + " |",
    ]
    for label, owner in (
        ("ccb.dialogue", "CcbPlatformDialogueApi"),
        ("ccb.content.dialogue_predicates", "StaticDialoguePredicates"),
        ("ccb.content.dialogue_actions", "StaticDialogueActions"),
        ("PlatformDialogueContext", "PlatformDialogueContext"),
    ):
        cnt = len(funcs_by_owner.get(owner, []))
        target = class_link(owner, class_volume, "dialogue")
        lines.append("| " + " | ".join(cell(v) for v in (code(label), target, cnt)) + " |")
    lines.append("")
    return lines


def render_stp_quick_lookup(
    funcs_by_owner: dict[str, list[FunctionDecl]],
    class_volume: dict[str, str],
    language: str,
) -> list[str]:
    """Render quick-lookup summary for state, tasks, and presentation APIs."""
    strings = TEXT[language]
    lines = [
        f"## {strings['stp_quick_title']}",
        "",
        "| " + " | ".join(strings["service_dir_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["service_dir_headers"]) + " |",
    ]
    for label, owner in (
        ("ccb.state.world / character", "CcbPlatformStateScope"),
        ("ccb.tasks", "CcbPlatformTasks"),
        ("ccb.presentation", "CcbPlatformPresentation"),
        ("PlatformCanvasContext", "PlatformCanvasContext"),
    ):
        cnt = len(funcs_by_owner.get(owner, []))
        target = class_link(owner, class_volume, "state-tasks-presentation")
        lines.append("| " + " | ".join(cell(v) for v in (code(label), target, cnt)) + " |")
    lines.append("")
    return lines


def render_services_directory(
    parsed: ParsedDeclarations,
    funcs_by_owner: dict[str, list[FunctionDecl]],
    class_volume: dict[str, str],
    language: str,
) -> list[str]:
    """Render categorized quick-jump directory and full table for ccb.services."""
    strings = TEXT[language]
    svc_decl = parsed.classes.get("CcbPlatformServices")
    if svc_decl is None:
        return []
    fields_by_name = {fld.name: fld for fld in svc_decl.fields}
    assigned: set[str] = set()
    lines = [
        f"> {strings['services_contract_note']}",
        "",
        f"## {strings['quick_lookup_title']}",
        "",
        "| " + " | ".join(strings["service_cat_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["service_cat_headers"]) + " |",
    ]

    def service_href(type_name: str) -> str:
        target_slug = class_volume.get(type_name, "services")
        anchor = type_name.lower()
        if target_slug == "services":
            return f"#{anchor}"
        return f"{target_slug}.md#{anchor}"

    idx = 0 if language == "zh_CN" else 1
    for zh_cat, en_cat, members in SERVICE_CATEGORY_DEFS:
        links: list[str] = []
        for name in members:
            fld = fields_by_name.get(name)
            if fld is None:
                continue
            assigned.add(name)
            cnt = len(funcs_by_owner.get(fld.type_str, []))
            links.append(f"[{code(name)}]({service_href(fld.type_str)}) ({cnt})")
        if links:
            cat_label = zh_cat if idx == 0 else en_cat
            lines.append("| " + " | ".join(cell(v) for v in (cat_label, ", ".join(links))) + " |")
    leftover = sorted(set(fields_by_name) - assigned)
    if leftover:
        links = [
            f"[{code(name)}]({service_href(fields_by_name[name].type_str)}) "
            f"({len(funcs_by_owner.get(fields_by_name[name].type_str, []))})"
            for name in leftover
        ]
        other_label = "其他" if idx == 0 else "Other"
        lines.append("| " + " | ".join(cell(v) for v in (other_label, ", ".join(links))) + " |")
    lines.extend(
        [
            "",
            f"## {strings['services_directory_title']} ({len(svc_decl.fields)})",
            "",
            "| " + " | ".join(strings["service_dir_headers"]) + " |",
            "| " + " | ".join("---" for _ in strings["service_dir_headers"]) + " |",
        ]
    )
    for fld in svc_decl.fields:
        fn_count = len(funcs_by_owner.get(fld.type_str, []))
        target = class_link(fld.type_str, class_volume, "services")
        lines.append(
            "| "
            + " | ".join(cell(v) for v in (code(f"ccb.services.{fld.name}"), target, fn_count))
            + " |"
        )
    top_funcs = funcs_by_owner.get("CcbPlatformServices", [])
    if top_funcs:
        lines.extend(
            [
                "",
                f"## {strings['services_top_methods_title']} ({len(top_funcs)})",
                "",
                ", ".join(code(f"ccb.services.{fn.name}") for fn in top_funcs),
            ]
        )
    lines.append("")
    return lines


def render_az_jump_bar(letters: list[str], anchor_prefix: str, label: str) -> str:
    """Render an A–Z jump bar linking to letter anchors."""
    links = [f"[{letter}](#{anchor_prefix}-{letter})" for letter in letters]
    return f"**{label}:** " + " · ".join(links)


def classify_static_helper(name: str) -> tuple[str, str]:
    """Classify a class-index static/helper class into a domain category."""
    for zh_label, en_label, predicate in STATIC_CATEGORY_DEFS:
        if predicate(name):
            return zh_label, en_label
    return "其他领域辅助类型", "Other Domain Helper Types"


def render_class_index_tables(
    all_volumes: list[dict[str, Any]],
    ordered_volumes: dict[str, list[str]],
    class_volume: dict[str, str],
    funcs_by_owner: dict[str, list[FunctionDecl]],
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    language: str,
    hooks_contract: HooksContract | None = None,
) -> list[str]:
    """Render volume stats, domain categories, aliases, A–Z class/func and hooks indices."""
    strings = TEXT[language]
    vol_titles = {v["slug"]: v["title"][language] for v in all_volumes}
    lines = [
        f"## {strings['volume_summary_title']}",
        "",
        "| " + " | ".join(strings["vol_sum_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["vol_sum_headers"]) + " |",
    ]
    for vol in all_volumes:
        slug = vol["slug"]
        cnames = ordered_volumes.get(slug, [])
        fcnt = sum(len(funcs_by_owner.get(c, [])) for c in cnames)
        lines.append(
            "| "
            + " | ".join(
                cell(v)
                for v in (f"[{vol['title'][language]}]({slug}.md)", len(cnames), fcnt)
            )
            + " |"
        )
    if hooks_contract is not None:
        hooks_title = HOOKS_TEXT[language]["title"]
        lines.append(
            "| "
            + " | ".join(
                cell(v)
                for v in (
                    f"[{hooks_title}](../hooks-reference.md)",
                    len(hooks_contract.parsed.classes),
                    len(hooks_contract.parsed.functions),
                )
            )
            + " |"
        )
    lines.append("")

    remaining = ordered_volumes.get("class-index", [])
    if remaining:
        cat_buckets: dict[tuple[str, str], list[str]] = defaultdict(list)
        for cname in remaining:
            cat_buckets[classify_static_helper(cname)].append(cname)
        idx_pos = 0 if language == "zh_CN" else 1
        lines.extend(
            [
                f"## {strings['domain_index_title']}",
                "",
                "| " + " | ".join(strings["domain_index_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["domain_index_headers"]) + " |",
            ]
        )
        for key in sorted(cat_buckets, key=lambda item: (-len(cat_buckets[item]), item[idx_pos])):
            items = cat_buckets[key]
            samples = ", ".join(f"[{code(c)}](#{c.lower()})" for c in items[:5])
            lines.append(
                "| " + " | ".join(cell(v) for v in (key[idx_pos], len(items), samples)) + " |"
            )
        lines.append("")

    if hooks_contract is not None:
        lines.extend(
            [
                f"## {strings['hooks_sdk_index_title']}",
                "",
                "| " + " | ".join(strings["hooks_sdk_index_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["hooks_sdk_index_headers"]) + " |",
            ]
        )
        for cname in sorted(hooks_contract.parsed.classes):
            marker = f"<!-- ccb-hook-class-index:{cname} -->"
            dest = f"[`hooks-reference.md#{cname.lower()}`](../hooks-reference.md#{cname.lower()})"
            lines.append(
                "| " + " | ".join(cell(v) for v in (marker + code(cname), "class", dest)) + " |"
            )
        for fn in sorted(hooks_contract.parsed.functions, key=lambda item: item.name):
            marker = f"<!-- ccb-hook-func-index:{fn.owner}.{fn.name} -->"
            sig = f"{fn.owner}.{fn.name}({fn.raw_params})"
            dest = "[`hooks-reference.md#sdk-functions`](../hooks-reference.md#sdk-functions)"
            lines.append(
                "| " + " | ".join(cell(v) for v in (marker + code(sig), "function", dest)) + " |"
            )
        lines.append("")

    if parsed.aliases:
        lines.extend(
            [
                f"## {strings['aliases_title']} ({len(parsed.aliases)})",
                "",
                "| " + " | ".join(strings["alias_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["alias_headers"]) + " |",
            ]
        )
        for name in sorted(parsed.aliases):
            alias = parsed.aliases[name]
            marker = f"<!-- ccb-lua-alias:{alias.name} -->"
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (
                        marker + code(alias.name),
                        code(alias.definition),
                        code(f"L{alias.line}"),
                    )
                )
                + " |"
            )
        lines.append("")

    all_classes = sorted(item["name"] for item in contract["lua_luals"]["classes"])
    cls_by_letter: dict[str, list[str]] = defaultdict(list)
    for cname in all_classes:
        cls_by_letter[cname[0].upper()].append(cname)
    cls_letters = sorted(cls_by_letter)
    lines.extend(
        [
            f"## {strings['class_index_title']} ({len(all_classes)})",
            "",
            render_az_jump_bar(cls_letters, "class-az", strings["az_jump_label"]),
            "",
        ]
    )
    for letter in cls_letters:
        lines.extend(
            [
                f'<a id="class-az-{letter}"></a>',
                "",
                f"### {letter} ({len(cls_by_letter[letter])})",
                "",
                "| " + " | ".join(strings["cls_idx_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["cls_idx_headers"]) + " |",
            ]
        )
        for cname in cls_by_letter[letter]:
            decl = parsed.classes[cname]
            slug = class_volume[cname]
            marker = f"<!-- ccb-lua-class-index:{cname} -->"
            link = f"[{code(cname)}]({slug}.md#{cname.lower()})"
            bases = ", ".join(code(b) for b in decl.bases) if decl.bases else strings["none"]
            fcnt = len(funcs_by_owner.get(cname, []))
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (
                        marker + link,
                        f"[{vol_titles[slug]}]({slug}.md)",
                        bases,
                        len(decl.fields),
                        fcnt,
                        code(f"L{decl.line}"),
                    )
                )
                + " |"
            )
        lines.append("")

    all_funcs = sorted(
        (fn for owner in funcs_by_owner for fn in funcs_by_owner[owner]),
        key=lambda fn: (fn.owner, fn.name, fn.line),
    )
    fn_by_letter: dict[str, list[FunctionDecl]] = defaultdict(list)
    for fn in all_funcs:
        fn_by_letter[fn.owner[0].upper()].append(fn)
    fn_letters = sorted(fn_by_letter)
    lines.extend(
        [
            f"## {strings['func_index_title']} ({len(all_funcs)})",
            "",
            render_az_jump_bar(fn_letters, "func-az", strings["az_jump_label"]),
            "",
        ]
    )
    for letter in fn_letters:
        lines.extend(
            [
                f'<a id="func-az-{letter}"></a>',
                "",
                f"### {letter} ({len(fn_by_letter[letter])})",
                "",
                "| " + " | ".join(strings["fn_idx_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["fn_idx_headers"]) + " |",
            ]
        )
        for fn in fn_by_letter[letter]:
            slug = class_volume[fn.owner]
            marker = f"<!-- ccb-lua-func-index:{fn.owner}.{fn.name} -->"
            sig = f"{fn.owner}{fn.call_sep}{fn.name}({fn.raw_params})"
            owner_link = f"[{code(fn.owner)}]({slug}.md#{fn.owner.lower()})"
            ret = code(" | ".join(r.type_str for r in fn.returns)) if fn.returns else code("nil")
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (
                        marker + code(sig),
                        owner_link,
                        f"[{vol_titles[slug]}]({slug}.md)",
                        ret,
                        code(f"L{fn.line}"),
                    )
                )
                + " |"
            )
        lines.append("")
    return lines


def render_hooks_reference(
    hooks_contract: HooksContract,
    class_volume: dict[str, str],
    all_volumes: list[dict[str, Any]],
    parsed: ParsedDeclarations,
    language: str,
    commit: str,
    config: dict[str, Any],
) -> str:
    """Render bilingual docs/{lang}/api/lua/v1/hooks-reference.md."""
    hstr = HOOKS_TEXT[language]
    strings = TEXT[language]
    vol_titles = {v["slug"]: v["title"][language] for v in all_volumes}
    h_parsed = hooks_contract.parsed
    h_decl_path = config["hooks_declarations_path"]
    observe_cnt = sum(1 for h in hooks_contract.engine_hooks if h.mode == "observe")
    intercept_cnt = sum(1 for h in hooks_contract.engine_hooks if h.mode == "intercept")
    tut_links = render_tutorial_links("hooks-reference", language, "../../../")
    quick_nav = " · ".join(
        [
            f"[{strings['portal_link']}](index.md)",
            f"[{strings['cheatsheet_link']}](cheatsheet.md)",
            f"[{strings['index_link']}](reference/class-index.md)",
        ]
    )

    lines = [
        f"# {hstr['title']}",
        "",
        f"> {hstr['generated']}",
        f"> {strings['commit']}: `{commit}` · {quick_nav}",
    ]
    if tut_links:
        lines.append(f"> **{strings['tutorial_label']}:** {tut_links}")
    lines.extend(
        [
            "",
            (
                f"<!-- ccb-hooks-summary: classes={len(h_parsed.classes)} "
                f"functions={len(h_parsed.functions)} "
                f"engine_hooks={len(hooks_contract.engine_hooks)} -->"
            ),
            hstr["summary_line"].format(
                classes=len(h_parsed.classes),
                functions=len(h_parsed.functions),
                param_types=len(hooks_contract.param_types),
                engine_hooks=len(hooks_contract.engine_hooks),
                observe_count=observe_cnt,
                intercept_count=intercept_cnt,
                std_modules=len(hooks_contract.std_modules),
            ),
            "",
            '<a id="hook-sdk-overview"></a>',
            "",
            f"## {hstr['overview_heading']}",
            "",
            hstr["overview_body"].format(max_depth=hooks_contract.max_depth),
            "",
        ]
    )

    if hooks_contract.prefix_map:
        lines.extend(
            [
                '<a id="official-prefix-map"></a>',
                "",
                f"## {hstr['prefix_heading']}",
                "",
                hstr["prefix_intro"],
                "",
                "| " + " | ".join(hstr["prefix_headers"]) + " |",
                "| " + " | ".join("---" for _ in hstr["prefix_headers"]) + " |",
            ]
        )
        for mod_id, prefix in hooks_contract.prefix_map:
            lines.append("| " + " | ".join((code(mod_id), code(prefix))) + " |")
        lines.append("")

    if hooks_contract.param_types:
        lines.extend(
            [
                '<a id="param-schema-types"></a>',
                "",
                f"## {hstr['schema_heading']}",
                "",
                hstr["schema_intro"],
                "",
                ", ".join(code(tok) for tok in hooks_contract.param_types),
                "",
            ]
        )

    lines.extend(
        [
            '<a id="sdk-classes-and-types"></a>',
            "",
            f"## {hstr['classes_heading']}",
            "",
        ]
    )
    h_funcs_by_owner: dict[str, list[FunctionDecl]] = defaultdict(list)
    for fn in h_parsed.functions:
        h_funcs_by_owner[fn.owner].append(fn)

    for cname in sorted(h_parsed.classes):
        decl = h_parsed.classes[cname]
        lines.extend(
            [
                f"### {decl.name}",
                "",
                f"<!-- ccb-hook-class:{decl.name} -->",
                f"**{strings['source_line']}:** {d_lua_link(commit, h_decl_path, decl.line)}",
                "",
            ]
        )
        if decl.doc:
            lines.extend([escape_prose(decl.doc), ""])
        if decl.fields:
            headers = strings["field_headers"]
            lines.extend(
                [
                    "| " + " | ".join(headers) + " |",
                    "| " + " | ".join("---" for _ in headers) + " |",
                ]
            )
            for fld in decl.fields:
                fname = fld.name + ("?" if fld.optional else "")
                desc_parts = [p for p in (fld.doc, fld.desc) if p]
                desc = escape_prose(" ".join(desc_parts)) if desc_parts else hstr["none"]
                lines.append(
                    "| "
                    + " | ".join(cell(v) for v in (code(fname), code(fld.type_str), desc))
                    + " |"
                )
            lines.append("")

    lines.extend(
        [
            '<a id="sdk-functions"></a>',
            "",
            f"## {hstr['functions_heading']}",
            "",
        ]
    )
    headers = strings["method_headers"]
    lines.extend(
        [
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
        ]
    )
    for fn in h_parsed.functions:
        marker = f"<!-- ccb-hook-function:{fn.owner}.{fn.name} -->"
        sig = f"{fn.owner}{fn.call_sep}{fn.name}({fn.raw_params})"
        desc = escape_prose(fn.doc) if fn.doc else hstr["none"]
        lines.append(
            "| "
            + " | ".join(
                cell(v)
                for v in (
                    marker + code(sig),
                    format_param_cell(fn, language),
                    format_return_cell(fn, language),
                    desc,
                )
            )
            + " |"
        )
    lines.append("")

    if hooks_contract.engine_hooks:
        lines.extend(
            [
                '<a id="engine-script-hooks"></a>',
                "",
                f"## {hstr['engine_hooks_heading']} ({len(hooks_contract.engine_hooks)})",
                "",
                hstr["engine_hooks_intro"],
                "",
                "| " + " | ".join(hstr["engine_headers"]) + " |",
                "| " + " | ".join("---" for _ in hstr["engine_headers"]) + " |",
            ]
        )
        for spec in hooks_contract.engine_hooks:
            marker = f"<!-- ccb-native-hook:{spec.name} -->"
            mode_label = hstr["observe"] if spec.mode == "observe" else hstr["intercept"]
            args_str = ", ".join(code(a) for a in spec.args) if spec.args else hstr["none"]
            res_str = (
                ", ".join(code(r) for r in spec.result_fields)
                if spec.result_fields
                else hstr["none"]
            )
            row = (marker + code(spec.name), mode_label, args_str, res_str)
            lines.append("| " + " | ".join(cell(v) for v in row) + " |")
        lines.append("")

    hook_payloads = sorted(
        cname for cname in parsed.classes if "Hook" in cname or cname.endswith("Payload")
    )
    if hook_payloads:
        lines.extend(
            [
                '<a id="hook-payload-types"></a>',
                "",
                f"## {hstr['payload_heading']} ({len(hook_payloads)})",
                "",
                hstr["payload_intro"],
                "",
                "| " + " | ".join(hstr["payload_headers"]) + " |",
                "| " + " | ".join("---" for _ in hstr["payload_headers"]) + " |",
            ]
        )
        for cname in hook_payloads:
            decl = parsed.classes[cname]
            slug = class_volume.get(cname, "runtime-and-events")
            target = f"[`{cname}`](reference/{slug}.md#{cname.lower()})"
            vol_link = f"[{vol_titles[slug]}](reference/{slug}.md)"
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (target, vol_link, len(decl.fields), code(f"L{decl.line}"))
                )
                + " |"
            )
        lines.append("")

    if hooks_contract.std_modules:
        lines.extend(
            [
                '<a id="std-modules"></a>',
                "",
                f"## {hstr['std_heading']}",
                "",
                "| " + " | ".join(hstr["std_headers"]) + " |",
                "| " + " | ".join("---" for _ in hstr["std_headers"]) + " |",
            ]
        )
        for mod in hooks_contract.std_modules:
            fn_list = ", ".join(code(f) for f in mod.functions) if mod.functions else hstr["none"]
            src_url = f"{SOURCE_BASE_URL}/{commit}/{mod.source_path}"
            src_link = f"[{code(mod.source_path)}]({src_url})"
            lines.append(
                "| "
                + " | ".join(cell(v) for v in (code(mod.module_name), src_link, fn_list))
                + " |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_volume(
    volume: dict[str, Any],
    all_volumes: list[dict[str, Any]],
    ordered_volumes: dict[str, list[str]],
    class_volume: dict[str, str],
    funcs_by_owner: dict[str, list[FunctionDecl]],
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    language: str,
    commit: str,
    config: dict[str, Any],
    hooks_contract: HooksContract | None = None,
) -> str:
    """Render one complete reference Markdown body for the given volume and language."""
    slug = volume["slug"]
    strings = TEXT[language]
    cnames = ordered_volumes.get(slug, [])
    vol_func_count = sum(len(funcs_by_owner.get(c, [])) for c in cnames)

    lines = render_volume_header(
        volume,
        all_volumes,
        contract,
        parsed,
        len(cnames),
        vol_func_count,
        language,
        commit,
        config,
    )

    intro_keys = {
        "content": "content_intro",
        "runtime-and-events": "runtime_intro",
        "services": "services_intro",
        "dialogue": "dialogue_intro",
        "state-tasks-presentation": "stp_intro",
        "class-index": "index_intro",
    }
    if slug in intro_keys:
        lines.extend([strings[intro_keys[slug]], ""])

    if slug == "entrypoint-and-core":
        lines.extend(render_entrypoint_extras(contract, parsed, class_volume, language, commit))
    elif slug == "content":
        lines.extend(render_content_quick_lookup(funcs_by_owner, language))
    elif slug == "runtime-and-events":
        lines.extend(render_runtime_quick_lookup(funcs_by_owner, language))
    elif slug == "services":
        lines.extend(render_services_directory(parsed, funcs_by_owner, class_volume, language))
    elif slug == "dialogue":
        lines.extend(render_dialogue_quick_lookup(funcs_by_owner, class_volume, language))
    elif slug == "state-tasks-presentation":
        lines.extend(render_stp_quick_lookup(funcs_by_owner, class_volume, language))
    elif slug == "class-index":
        lines.extend(
            render_class_index_tables(
                all_volumes,
                ordered_volumes,
                class_volume,
                funcs_by_owner,
                contract,
                parsed,
                language,
                hooks_contract=hooks_contract,
            )
        )

    section_heading = {
        "entrypoint-and-core": strings["core_classes_title"],
        "class-index": strings["remaining_classes_title"],
    }.get(slug, strings["classes_section_title"])
    lines.extend([f"## {section_heading}", ""])

    decl_path = config["declarations_path"]
    for cname in cnames:
        decl = parsed.classes[cname]
        funcs = funcs_by_owner.get(cname, [])
        lines.extend(
            render_class_section(
                decl,
                funcs,
                class_volume,
                slug,
                language,
                commit,
                decl_path,
            )
        )

    return "\n".join(lines).rstrip() + "\n"


def render_all_volumes(
    repository: Path,
    commit: str,
    config: dict[str, Any],
    output_root: Path = ROOT,
) -> tuple[dict[Path, str], dict[str, Any], ParsedDeclarations]:
    """Render all bilingual reference volumes plus hooks-reference.md."""
    contract, parsed = load_and_validate_contract(repository, commit, config)
    hooks_contract = load_hooks_contract(repository, commit, config)
    ordered_volumes, class_volume, funcs_by_owner = partition_contract(contract, parsed)
    volumes = config["volumes"]
    outputs: dict[Path, str] = {}
    for volume in volumes:
        for language in LANGUAGES:
            out_path = output_root / "docs" / language / volume["path"]
            outputs[out_path] = render_volume(
                volume,
                volumes,
                ordered_volumes,
                class_volume,
                funcs_by_owner,
                contract,
                parsed,
                language,
                commit,
                config,
                hooks_contract=hooks_contract,
            )
    hooks_page = config.get("hooks_page")
    if hooks_contract is not None and isinstance(hooks_page, dict):
        for language in LANGUAGES:
            out_path = output_root / "docs" / language / hooks_page["path"]
            outputs[out_path] = render_hooks_reference(
                hooks_contract,
                class_volume,
                volumes,
                parsed,
                language,
                commit,
                config,
            )
    return outputs, contract, parsed


def split_front_matter(content: str) -> tuple[str, str]:
    """Preserve any existing YAML front matter when reading or updating pages."""
    if not content.startswith("---\n"):
        return "", content.lstrip("\n")
    end = content.find("\n---\n", 4)
    if end < 0:
        raise LuaReferenceError("unterminated generated front matter")
    boundary = end + len("\n---\n")
    return content[:boundary] + "\n", content[boundary:].lstrip("\n")


def write_outputs(outputs: dict[Path, str], check: bool, root: Path = ROOT) -> int:
    """Write or verify generated Markdown bodies while preserving front matter."""
    stale: list[Path] = []
    for path, expected_body in outputs.items():
        existing = path.read_text(encoding="utf-8") if path.exists() else ""
        front_matter, actual_body = split_front_matter(existing)
        if existing and actual_body == expected_body:
            continue
        stale.append(path)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(front_matter + expected_body, encoding="utf-8")
    if check and stale:
        for path in stale:
            try:
                rel = path.relative_to(root)
            except ValueError:
                rel = path
            print(f"stale Lua Platform v1 reference: {rel}", file=sys.stderr)
        return 1
    action = "checked" if check else "generated"
    print(f"{action} {len(outputs)} bilingual Lua Platform v1 reference pages")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments for Lua Platform v1 reference generation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-repo",
        type=Path,
        default=Path(os.environ["CCB_SOURCE_REPO"])
        if "CCB_SOURCE_REPO" in os.environ
        else None,
    )
    parser.add_argument("--commit", default=None)
    parser.add_argument("--config", type=Path, default=CONFIG_PATH)
    parser.add_argument("--output-root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--print-source-commit", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Entrypoint for Lua Platform v1 API reference generator."""
    args = parse_args(argv)
    try:
        config = load_config(args.config)
        if args.print_source_commit:
            repository = args.source_repo.resolve() if args.source_repo else None
            print(resolve_commit(repository, config, args.commit))
            return 0
        if args.source_repo is None:
            raise LuaReferenceError("--source-repo or CCB_SOURCE_REPO is required")
        repository = args.source_repo.resolve()
        commit = resolve_commit(repository, config, args.commit)
        outputs, _, _ = render_all_volumes(
            repository,
            commit,
            config,
            output_root=args.output_root.resolve(),
        )
        return write_outputs(outputs, args.check, root=args.output_root.resolve())
    except (OSError, LuaReferenceError, yaml.YAMLError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
