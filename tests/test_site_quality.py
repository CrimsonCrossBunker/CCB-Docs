from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_site_quality import (  # noqa: E402
    check_contrast,
    check_lua_code_comments,
    check_markdown_alt_text,
    check_toc_headings,
    check_writing_quality,
    contrast_ratio,
)
from generate_catalog import load_catalog  # noqa: E402


class SiteQualityTests(unittest.TestCase):
    def test_wcag_contrast_formula(self) -> None:
        self.assertAlmostEqual(contrast_ratio("#000000", "#ffffff"), 21.0)

    def test_site_color_tokens_meet_wcag_aa(self) -> None:
        self.assertEqual(check_contrast(), [])

    def test_catalog_markdown_images_have_alt_text(self) -> None:
        self.assertEqual(check_markdown_alt_text(load_catalog()), [])

    def test_writing_quality_rules_pass_and_catch_regressions(self) -> None:
        self.assertEqual(check_writing_quality(load_catalog()), [])
        bad_catalog = {
            "pages": [
                {
                    "id": "bad.nav",
                    "language": "zh_CN",
                    "path": "nonexistent-test-page.md",
                    "status": "active",
                    "title": "Cookbook：领域服务 (ccb.services)",
                }
            ]
        }
        errs = check_writing_quality(bad_catalog)
        self.assertTrue(any("parentheses" in e for e in errs))
        self.assertTrue(any("Cookbook" in e for e in errs))
        self.assertTrue(any("领域服务" in e for e in errs))
        self.assertTrue(any("exceeds" in e for e in errs))

        toc_errs = check_toc_headings(
            "docs/zh_CN/api/lua/v1/cookbook/items-and-recipes.md",
            "## 1. 先做新物品\n### 逐项看懂它\n### 口袋（Pocket）\n",
            "zh_CN",
        )
        self.assertEqual(len(toc_errs), 3)

        uncommented = "```lua\nlocal ccb = require(\"ccb\")\nlocal a = 1\nlocal b = 2\n```\n"
        commented = "```lua\n-- Load platform\nlocal ccb = require(\"ccb\")\nlocal a = 1\n```\n"
        self.assertEqual(len(check_lua_code_comments("sample.md", uncommented)), 1)
        self.assertEqual(check_lua_code_comments("sample.md", commented), [])


if __name__ == "__main__":
    unittest.main()
