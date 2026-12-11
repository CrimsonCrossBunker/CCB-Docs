from __future__ import annotations

import copy
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from generate_catalog import index_payload, load_catalog, public_url  # noqa: E402
from generate_json_eoc_reference import (  # noqa: E402
    GENERATOR_ID,
    SPECS,
    ReferenceError,
    catalog_source_commit,
    render_page,
    split_front_matter,
    validate_inventory,
)


RETIRED_EOC_PREFIX = "eoc/"
RETIRED_IDS = {
    "reference.eoc-conditions",
    "reference.eoc-effects",
    "mods.complete-json-eoc-mod",
    "cpp.avatar",
}


def sample_inventory(types: list[str]) -> dict:
    return {
        "inventory_kind": "json_object_types",
        "summary": {
            "registered_types": len(types),
            "registration_calls": len(types),
        },
        "entries": [
            {
                "type": item,
                "contract_status": "partial",
                "registrations": [
                    {
                        "handler_symbol": f"load_{item.lower()}",
                        "source": {
                            "path": "src/domains/game/init.cpp",
                            "line": index + 1,
                        },
                    }
                ],
                "field_contract": {"status": "unclassified", "fields": []},
                "schema": {"status": "none", "paths": []},
                "instance_evidence": {"examples": [], "occurrences": 0},
                "documentation": {"status": "not_found", "evidence": []},
            }
            for index, item in enumerate(types)
        ],
    }


class JsonReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = load_catalog()

    def test_generated_pages_follow_source_publication_state(self) -> None:
        self.assertEqual([spec.kind for spec in SPECS], ["json_object_types"])
        pages = [
            page
            for page in self.catalog["pages"]
            if page.get("generated_by") == GENERATOR_ID
        ]
        self.assertEqual(len(pages), 2)
        self.assertEqual({page["id"] for page in pages}, {"reference.json-object-types"})
        self.assertEqual({page["language"] for page in pages}, {"zh_CN", "en"})
        for page in pages:
            self.assertTrue(page["generated"])
            self.assertEqual(page["status"], "active")
            self.assertTrue(page["include_in_search"])
            self.assertTrue(page["include_in_ai_index"])

    def test_retired_eoc_and_avatar_pages_are_archived_and_excluded(self) -> None:
        payload = index_payload(self.catalog)
        nav_ids = {
            item["id"] for items in payload["navigation"].values() for item in items
        }
        retired = [
            page
            for page in self.catalog["pages"]
            if page["path"].startswith(RETIRED_EOC_PREFIX) or page["id"] in RETIRED_IDS
        ]
        self.assertTrue(retired)
        for page in retired:
            with self.subTest(id=page["id"], language=page["language"]):
                self.assertEqual(page["status"], "archived")
                self.assertEqual(page["doc_type"], "archive")
                self.assertTrue(page["deprecated"])
                self.assertFalse(page["generated"])
                self.assertIsNone(page["generated_by"])
                self.assertFalse(page["include_in_search"])
                self.assertFalse(page["include_in_ai_index"])
                url = public_url(self.catalog, page)
                self.assertNotIn(url, payload["search_allowlist"])
                self.assertNotIn(url, payload["ai_allowlist"])
                self.assertNotIn(page["id"], nav_ids)

    def test_reference_pages_index_every_inventory_entry_dynamically(self) -> None:
        counts_by_language: dict[str, int] = {}
        for spec in SPECS:
            for language, path in spec.outputs.items():
                _, body = split_front_matter(path.read_text(encoding="utf-8"))
                summary_match = re.search(r"registered_types=(\d+)", body)
                self.assertIsNotNone(summary_match, path)
                summary_count = int(summary_match.group(1))
                markers = re.findall(
                    rf"ccb-contract-entry:{re.escape(spec.kind)}:",
                    body,
                )
                self.assertGreater(len(markers), 0, path)
                self.assertEqual(len(markers), summary_count, path)
                self.assertIn("../api/lua/v1/overview.md", body)
                counts_by_language[language] = len(markers)
        self.assertEqual(counts_by_language["zh_CN"], counts_by_language["en"])

    def test_generated_pages_share_exact_source_commit(self) -> None:
        commit = catalog_source_commit()
        self.assertRegex(commit, r"^[0-9a-f]{40}$")
        for page in self.catalog["pages"]:
            if page.get("generated_by") == GENERATOR_ID:
                self.assertEqual(page["verified_commit"], commit)

    def test_validate_inventory_and_render_page_are_dynamic(self) -> None:
        spec = SPECS[0]
        inventory = sample_inventory(["ITEM", "MONSTER"])
        validate_inventory(inventory, {}, spec)
        for language in ("zh_CN", "en"):
            body = render_page(inventory, language, "a" * 40)
            self.assertIn("registered_types=2, registration_calls=2", body)
            self.assertIn("../api/lua/v1/overview.md", body)
            self.assertIn("ccb-contract-entry:json_object_types:ITEM", body)

        bad_count = copy.deepcopy(inventory)
        bad_count["summary"]["registered_types"] = 1
        with self.assertRaisesRegex(ReferenceError, "registered_types"):
            validate_inventory(bad_count, {}, spec)

        unsorted = sample_inventory(["MONSTER", "ITEM"])
        with self.assertRaisesRegex(ReferenceError, "deterministic key order"):
            validate_inventory(unsorted, {}, spec)

    def test_catalog_source_paths_exclude_local_build_cache(self) -> None:
        for page in self.catalog["pages"]:
            for source_path in page["source_paths"]:
                self.assertNotIn("obj-lua", Path(source_path).parts)


if __name__ == "__main__":
    unittest.main()
