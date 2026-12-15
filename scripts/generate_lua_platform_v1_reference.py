#!/usr/bin/env python3
"""Generate 7 bilingual Lua Platform v1 API reference volumes from CCB contracts.

The CCB source repository remains authoritative.  This generator reads
``data/lua/reference/ccb_platform_api_v1.json`` and
``data/lua/types/ccb_platform_v1.d.lua`` from the pinned commit (or
``--commit`` override) via ``git show`` and writes 7 domain-partitioned
bilingual Markdown volumes under ``docs/zh_CN/api/lua/v1/reference/`` and
``docs/en/api/lua/v1/reference/``.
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
        "overview_link": "Lua Platform v1 总览",
        "index_link": "完整类与函数索引",
        "source_label": "机器来源",
        "nav_title": "参考分卷导航",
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
            "本卷提供 `ccb_platform_api_v1.json` 与 `ccb_platform_v1.d.lua` 的 100% 完整索引"
            "（全部类、函数与 `@alias`），并收录静态内容子选项表（`Static*`）等其余领域辅助类型。"
        ),
    },
    "en": {
        "generated": (
            "Generated from CCB Lua Platform v1 contracts and LuaLS declarations; "
            "do not edit by hand."
        ),
        "commit": "Verified commit",
        "overview_link": "Lua Platform v1 Overview",
        "index_link": "Complete Class & Function Index",
        "source_label": "Machine source",
        "nav_title": "Reference Volumes",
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
            "This volume provides a 100% complete searchable alphabetical index of every class, "
            "function, and `@alias` in `ccb_platform_api_v1.json` and `ccb_platform_v1.d.lua`, "
            "plus full definitions for static content option tables (`Static*`) and remaining "
            "helper types."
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
    """Render shared top banner, metadata summary, and 7-volume nav strip."""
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

    lines = [
        f"# {title}",
        "",
        f"> {strings['generated']}",
        (
            f"> {strings['commit']}: `{commit}` · "
            f"[{strings['overview_link']}](../overview.md) · "
            f"[{strings['index_link']}](class-index.md)"
        ),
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


def render_services_directory(
    parsed: ParsedDeclarations,
    funcs_by_owner: dict[str, list[FunctionDecl]],
    class_volume: dict[str, str],
    language: str,
) -> list[str]:
    """Render quick-jump directory table for all ccb.services sub-APIs."""
    strings = TEXT[language]
    svc_decl = parsed.classes.get("CcbPlatformServices")
    if svc_decl is None:
        return []
    lines = [
        f"## {strings['services_directory_title']}",
        "",
        "| " + " | ".join(strings["service_dir_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["service_dir_headers"]) + " |",
    ]
    for fld in svc_decl.fields:
        fn_count = len(funcs_by_owner.get(fld.type_str, []))
        target = class_link(fld.type_str, class_volume, "services")
        lines.append(
            "| "
            + " | ".join(cell(v) for v in (code(f"ccb.services.{fld.name}"), target, fn_count))
            + " |"
        )
    lines.append("")
    return lines


def render_class_index_tables(
    all_volumes: list[dict[str, Any]],
    ordered_volumes: dict[str, list[str]],
    class_volume: dict[str, str],
    funcs_by_owner: dict[str, list[FunctionDecl]],
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    language: str,
) -> list[str]:
    """Render volume stats, aliases, full class index, and full function index."""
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
    lines.append("")

    if parsed.aliases:
        lines.extend(
            [
                f"## {strings['aliases_title']}",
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
    lines.extend(
        [
            f"## {strings['class_index_title']}",
            "",
            "| " + " | ".join(strings["cls_idx_headers"]) + " |",
            "| " + " | ".join("---" for _ in strings["cls_idx_headers"]) + " |",
        ]
    )
    for cname in all_classes:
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
        (
            fn
            for owner in funcs_by_owner
            for fn in funcs_by_owner[owner]
        ),
        key=lambda fn: (fn.owner, fn.name, fn.line),
    )
    lines.extend(
        [
            f"## {strings['func_index_title']}",
            "",
            "| " + " | ".join(strings["fn_idx_headers"]) + " |",
            "| " + " | ".join("---" for _ in strings["fn_idx_headers"]) + " |",
        ]
    )
    for fn in all_funcs:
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
    elif slug == "services":
        lines.extend(render_services_directory(parsed, funcs_by_owner, class_volume, language))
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
    """Render all 14 bilingual Markdown bodies keyed by destination path."""
    contract, parsed = load_and_validate_contract(repository, commit, config)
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
