#!/usr/bin/env python3
"""Validate rendered metadata, accessibility basics, and color contrast."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

from generate_catalog import ROOT, load_catalog, public_url


HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
MARKDOWN_IMAGE = re.compile(r"!\[([^\]]*)\]\([^\n)]+\)")
BANNED_NAV_WORDS_ZH = (
    "Cookbook",
    "Cheatsheet",
    "Lua Platform v1：",
    "两阶段生命周期",
    "领域服务",
    "谓词动作",
    "事件载荷",
    "运行时架构",
)
BANNED_PROSE_PHRASES_ZH = (
    "字段：设置或读取「",
    "字段：「",
    "数值配置：「",
    "临时引用编号（`GameHandle`）：「",
    "：字段。",
    "文本或 ID：「",
    "布尔开关：「",
    "强类型游戏 ID：「",
    "选项取值：「",
    "列表数组：「",
    "映射配置表：「",
    "字段（可选）：",
    "武术 arts",
    "环境 models",
    "「relocation」",
    "「targeting」",
    "「gameplay」",
    "执行「",
)
MAX_ZH_NAV_TITLE_LEN = 16
HEADING_RE = re.compile(r"^(#{2,3})\s+(.+?)\s*$", re.MULTILINE)
NUMBERED_HEADING_RE = re.compile(r"^\d+(?:\.\d+)*\s*[.、）)]")
LUA_FENCE_RE = re.compile(r"^[ \t]*```lua[^\n]*\n(.*?)^[ \t]*```\s*$", re.MULTILINE | re.DOTALL)


def strip_front_matter(text: str) -> str:
    """Remove leading YAML front matter while keeping code blocks intact."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end >= 0:
            return text[end + len("\n---\n"):]
    return text


def check_lua_code_comments(rel_path: str, raw_text: str) -> list[str]:
    """Require explanatory '--' comments in every >=3-line Lua code example."""
    errors: list[str] = []
    body = strip_front_matter(raw_text)
    for idx, match in enumerate(LUA_FENCE_RE.finditer(body), 1):
        block = match.group(1)
        non_empty = [ln for ln in block.splitlines() if ln.strip()]
        if len(non_empty) >= 3 and "--" not in block:
            errors.append(
                f"{rel_path}: Lua code block #{idx} ({len(non_empty)} lines) must include "
                "explanatory '--' comments"
            )
    return errors


def check_toc_headings(rel_path: str, prose: str, language: str) -> list[str]:
    """Enforce Ren'Py-clean right-hand TOC headings on non-generated Mod & API pages."""
    errors: list[str] = []
    for match in HEADING_RE.finditer(prose):
        raw = re.sub(r"\s*\{#[a-z0-9_-]+\}\s*$", "", match.group(2)).strip()
        if NUMBERED_HEADING_RE.match(raw):
            errors.append(f"{rel_path}: numbered H2/H3 heading forbidden in right TOC: {raw}")
        if any(ch in raw for ch in ("(", ")", "（", "）")):
            errors.append(f"{rel_path}: parentheses forbidden in H2/H3 right TOC heading: {raw}")
        if language == "zh_CN" and "逐项看懂" in raw:
            errors.append(f"{rel_path}: filler heading '逐项看懂' forbidden in right TOC: {raw}")
    return errors


def strip_front_matter_and_fences(text: str) -> str:
    """Remove YAML front matter and fenced code blocks before prose scanning."""
    body = text
    if body.startswith("---\n"):
        end = body.find("\n---\n", 4)
        if end >= 0:
            body = body[end + len("\n---\n"):]
    lines = []
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append(line)
    return "\n".join(lines)


def check_writing_quality(catalog: dict) -> list[str]:
    """Enforce Ren'Py-style clean nav titles, anti-slop prose, and hidden active badges."""
    errors: list[str] = []
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    if ".md-status--active" not in css or "display: none" not in css:
        errors.append("docs/stylesheets/extra.css must hide .md-status--active badges")
    for page in catalog["pages"]:
        if page["status"] not in {"active", "stale"}:
            continue
        title = page["title"]
        pid = page["id"]
        lang = page["language"]
        if any(ch in title for ch in ("(", ")", "（", "）")):
            errors.append(f"{pid} ({lang}): nav title must not contain parentheses: {title}")
        source = ROOT / "docs" / lang / page["path"]
        raw_text = source.read_text(encoding="utf-8") if source.is_file() else ""
        prose = strip_front_matter_and_fences(raw_text) if raw_text else ""
        if raw_text:
            errors.extend(check_lua_code_comments(str(source.relative_to(ROOT)), raw_text))
        if not page.get("generated") and page["id"].startswith(("mods.", "api.lua.")):
            if prose:
                errors.extend(
                    check_toc_headings(str(source.relative_to(ROOT)), prose, lang)
                )
        if lang == "zh_CN":
            if len(title) > MAX_ZH_NAV_TITLE_LEN:
                errors.append(
                    f"{pid} (zh_CN): nav title exceeds {MAX_ZH_NAV_TITLE_LEN} chars: {title}"
                )
            for word in BANNED_NAV_WORDS_ZH:
                if word in title:
                    errors.append(f"{pid} (zh_CN): banned word '{word}' in nav title: {title}")
            if prose:
                for phrase in BANNED_PROSE_PHRASES_ZH:
                    if phrase in prose:
                        errors.append(
                            f"{source.relative_to(ROOT)}: banned robotic phrase '{phrase}'"
                        )
    return errors


def html_path(site_dir: Path, page: dict) -> Path:
    prefix = Path("en") if page["language"] == "en" else Path()
    path = page["path"]
    if path == "index.md":
        return site_dir / prefix / "index.html"
    if path.endswith("/index.md"):
        return site_dir / prefix / path[:-len("index.md")] / "index.html"
    return site_dir / prefix / path[:-3] / "index.html"


def relative_luminance(color: str) -> float:
    if not HEX_COLOR.match(color):
        raise ValueError(f"unsupported color: {color}")
    channels = [
        int(color[index:index + 2], 16) / 255
        for index in (1, 3, 5)
    ]

    def linear(channel: float) -> float:
        if channel <= 0.04045:
            return channel / 12.92
        return ((channel + 0.055) / 1.055) ** 2.4

    red, green, blue = (linear(channel) for channel in channels)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast_ratio(first: str, second: str) -> float:
    bright, dark = sorted(
        (relative_luminance(first), relative_luminance(second)),
        reverse=True,
    )
    return (bright + 0.05) / (dark + 0.05)


def css_variables(css: str, selector: str) -> dict[str, str]:
    pattern = re.compile(rf"{re.escape(selector)}\s*\{{(.*?)\}}", re.DOTALL)
    match = pattern.search(css)
    if not match:
        return {}
    return dict(
        re.findall(
            r"(--[a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{6})\s*;",
            match.group(1),
        )
    )


def check_contrast() -> list[str]:
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    light = css_variables(css, ":root")
    dark = css_variables(css, "[data-md-color-scheme='slate']")
    pairs = [
        (
            "light text",
            light.get("--md-default-fg-color"),
            light.get("--md-default-bg-color"),
        ),
        (
            "light primary",
            light.get("--md-primary-fg-color"),
            light.get("--md-default-bg-color"),
        ),
        (
            "light accent",
            light.get("--md-accent-fg-color"),
            light.get("--md-default-bg-color"),
        ),
        (
            "dark text",
            dark.get("--md-default-fg-color"),
            dark.get("--md-default-bg-color"),
        ),
        (
            "dark link",
            dark.get("--md-typeset-a-color"),
            dark.get("--md-default-bg-color"),
        ),
    ]
    errors = []
    for label, foreground, background in pairs:
        if not foreground or not background:
            errors.append(f"missing contrast token for {label}")
        elif contrast_ratio(foreground, background) < 4.5:
            errors.append(f"{label} contrast is below WCAG AA")
    return errors


def check_markdown_alt_text(catalog: dict) -> list[str]:
    errors = []
    for page in catalog["pages"]:
        source = ROOT / "docs" / page["language"] / page["path"]
        content = source.read_text(encoding="utf-8")
        for match in MARKDOWN_IMAGE.finditer(content):
            if not match.group(1).strip():
                errors.append(
                    f"{source.relative_to(ROOT)} has an image without alt text"
                )
        soup = BeautifulSoup(content, "html.parser")
        for image in soup.find_all("img"):
            missing_alt = not image.get("alt", "").strip()
            if missing_alt and image.get("role") != "presentation":
                errors.append(
                    f"{source.relative_to(ROOT)} has an HTML image without alt text"
                )
    return errors


def check_rendered_page(catalog: dict, site_dir: Path, page: dict) -> list[str]:
    path = html_path(site_dir, page)
    if page["status"] == "draft" and not path.is_file():
        return []
    if not path.is_file():
        return [f"missing rendered page: {path}"]
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    errors = []
    expected = public_url(catalog, page)
    canonical = soup.select('link[rel="canonical"]')
    if len(canonical) != 1 or canonical[0].get("href") != expected:
        errors.append(f"{path}: canonical URL mismatch")
    alternates = {
        item.get("hreflang"): item.get("href")
        for item in soup.select('link[rel="alternate"][hreflang]')
    }
    if set(alternates) != {"zh", "en", "x-default"}:
        errors.append(f"{path}: incomplete hreflang mapping")
    for property_name in (
        "og:title",
        "og:description",
        "og:url",
        "og:locale",
    ):
        if not soup.select_one(f'meta[property="{property_name}"]'):
            errors.append(f"{path}: missing {property_name}")
    structured = soup.select_one('script[type="application/ld+json"]')
    try:
        payload = (
            json.loads(structured.string)
            if structured and structured.string
            else {}
        )
    except json.JSONDecodeError:
        payload = {}
    if payload.get("@type") != "TechArticle" or payload.get("url") != expected:
        errors.append(f"{path}: invalid TechArticle JSON-LD")
    if not soup.select_one(".ccb-page-provenance"):
        errors.append(f"{path}: missing source/commit provenance")
    if not soup.select_one("[data-ccb-issue-link]"):
        errors.append(f"{path}: missing page issue link")
    for image in soup.find_all("img"):
        missing_alt = not image.get("alt", "").strip()
        if missing_alt and image.get("role") != "presentation":
            errors.append(f"{path}: rendered image has no alt text")
    if page["status"] in {"draft", "stale", "archived"}:
        if not soup.select_one(f".ccb-page-banner--{page['status']}"):
            errors.append(f"{path}: missing {page['status']} banner")
    if page["generated"] and not soup.select_one(".ccb-page-banner--generated"):
        errors.append(f"{path}: missing generated banner")
    return errors


def check_site(catalog: dict, site_dir: Path) -> list[str]:
    errors = (
        check_contrast()
        + check_markdown_alt_text(catalog)
        + check_writing_quality(catalog)
    )
    for page in catalog["pages"]:
        if page["status"] in {"active", "stale", "archived", "draft"}:
            errors.extend(check_rendered_page(catalog, site_dir, page))
    sitemap = site_dir / "sitemap.xml"
    if not sitemap.is_file():
        errors.append("bilingual sitemap is missing")
    for language in ("zh_CN", "en"):
        relative = "en/404.html" if language == "en" else "404.html"
        if not (site_dir / relative).is_file():
            errors.append(f"missing {language} 404 page")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--site-dir", type=Path, default=ROOT / "site")
    args = parser.parse_args()
    try:
        errors = check_site(load_catalog(), args.site_dir.resolve())
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("rendered metadata, alt text, and contrast checks passed")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
