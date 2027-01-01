#!/usr/bin/env python3
"""Tests for the multi-level skill taxonomy (taxonomy.json) and --category / --list-categories CLI."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
SEARCH = SCRIPTS_DIR / "search.py"
sys.path.insert(0, str(SCRIPTS_DIR))

from core import (  # noqa: E402
    AVAILABLE_CATEGORIES,
    CSV_CONFIG,
    STACK_CONFIG,
    get_category,
    list_categories,
    load_taxonomy,
    search_category,
)


class SkillTaxonomyDataTest(unittest.TestCase):
    def test_taxonomy_covers_every_domain_and_stack(self):
        taxonomy = load_taxonomy()
        self.assertEqual(taxonomy["schemaVersion"], 1)

        stage_ids = {stage["id"] for stage in taxonomy["workflow_stages"]}
        self.assertGreaterEqual(len(stage_ids), 6)

        seen_domains = []
        seen_stacks = set()
        for category in taxonomy["categories"]:
            self.assertTrue(category["id"])
            self.assertTrue(category["name"])
            self.assertTrue(category["when_to_use"])
            self.assertTrue(category["workflow_stages"])
            for stage_id in category["workflow_stages"]:
                self.assertIn(stage_id, stage_ids)
            for domain in category["domains"]:
                self.assertIn(domain["id"], CSV_CONFIG, f"Unknown domain in taxonomy: {domain['id']}")
                self.assertEqual(domain["file"], CSV_CONFIG[domain["id"]]["file"])
                self.assertIn(domain["workflow_stage"], stage_ids)
                self.assertTrue(domain["entry_groups"], f"Missing Level 3 groups for {domain['id']}")
                self.assertTrue(domain["tags"], f"Missing tags for {domain['id']}")
                seen_domains.append(domain["id"])
            for stack in category["stacks"]:
                self.assertIn(stack["id"], STACK_CONFIG, f"Unknown stack in taxonomy: {stack['id']}")
                self.assertEqual(stack["file"], STACK_CONFIG[stack["id"]]["file"])
                self.assertTrue(stack["ecosystem"])
                self.assertTrue(stack["entry_groups"])
                seen_stacks.add(stack["id"])

        # Every domain appears once as a primary Level 2 entry; every stack is categorized.
        self.assertEqual(len(seen_domains), len(set(seen_domains)), "Duplicate domain across Level 1 categories")
        self.assertEqual(set(seen_domains), set(CSV_CONFIG.keys()))
        self.assertEqual(seen_stacks, set(STACK_CONFIG.keys()))

    def test_list_categories_and_get_category(self):
        payload = list_categories()
        self.assertNotIn("error", payload)
        self.assertEqual(payload["domain_count"], len(CSV_CONFIG))
        self.assertEqual(payload["stack_count"], len(STACK_CONFIG))
        self.assertEqual(len(payload["categories"]), 6)
        self.assertEqual(
            AVAILABLE_CATEGORIES,
            [
                "product-strategy",
                "visual-design",
                "ux-accessibility",
                "motion-3d",
                "game-design",
                "engineering-stacks",
            ],
        )

        info = get_category("motion-3d")
        self.assertEqual(info["category"], "motion-3d")
        self.assertEqual([d["id"] for d in info["domains"]], ["gsap", "3d"])
        self.assertEqual([s["id"] for s in info["stacks"]], ["threejs"])

        unknown = get_category("nonexistent-category")
        self.assertIn("error", unknown)

    def test_search_category_returns_domain_scoped_hits(self):
        res = search_category("webgpu render harness", "motion-3d", max_results=2)
        self.assertEqual(res["mode"], "category_search")
        self.assertEqual(res["category"], "motion-3d")
        self.assertEqual(res["domains_searched"], ["gsap", "3d"])
        self.assertGreater(res["count"], 0)
        three_d = next(item for item in res["domain_results"] if item["domain"] == "3d")
        self.assertGreater(three_d["count"], 0)

        game_res = search_category("gold sinks", "game-design", max_results=2)
        self.assertEqual(game_res["domains_searched"], ["tactics", "economy", "polish", "maps"])
        self.assertGreater(game_res["count"], 0)


class SkillTaxonomyCliTest(unittest.TestCase):
    def run_search(self, *args):
        return subprocess.run(
            [sys.executable, str(SEARCH), *map(str, args)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )

    def test_list_categories_cli_text_and_json(self):
        text_proc = self.run_search("--list-categories")
        self.assertEqual(text_proc.returncode, 0, text_proc.stderr)
        self.assertIn("UI Pro Max Skill Taxonomy", text_proc.stdout)
        self.assertIn("motion-3d", text_proc.stdout)
        self.assertIn("game-design", text_proc.stdout)

        json_proc = self.run_search("--list-categories", "--json")
        self.assertEqual(json_proc.returncode, 0, json_proc.stderr)
        payload = json.loads(json_proc.stdout)
        self.assertEqual(payload["domain_count"], len(CSV_CONFIG))
        self.assertEqual(payload["stack_count"], len(STACK_CONFIG))

    def test_category_browse_and_search_cli(self):
        browse = self.run_search("--category", "game-design", "--json")
        self.assertEqual(browse.returncode, 0, browse.stderr)
        browse_data = json.loads(browse.stdout)
        self.assertEqual(browse_data["mode"], "category_info")
        self.assertEqual([d["id"] for d in browse_data["domains"]], ["tactics", "economy", "polish", "maps"])

        search_proc = self.run_search("abandoned swimming pool global illumination", "--category", "motion-3d", "--json")
        self.assertEqual(search_proc.returncode, 0, search_proc.stderr)
        search_data = json.loads(search_proc.stdout)
        self.assertEqual(search_data["mode"], "category_search")
        self.assertGreater(search_data["count"], 0)

        text_search = self.run_search("buttons with weight", "--category", "game-design", "-n", "1")
        self.assertEqual(text_search.returncode, 0, text_search.stderr)
        self.assertIn("UI Pro Max Category Search Results", text_search.stdout)
        self.assertIn("Buttons With Weight", text_search.stdout)

    def test_invalid_taxonomy_cli_combinations_fail_cleanly(self):
        # Bare invocation with no query still exits 2 requiring query
        bare = self.run_search()
        self.assertEqual(bare.returncode, 2)
        self.assertIn("query", bare.stderr)

        invalid_cases = [
            ("--list-categories", "some query"),
            ("--list-categories", "--domain", "style"),
            ("--list-categories", "--category", "visual-design"),
            ("query", "--category", "visual-design", "--domain", "style"),
            ("query", "--category", "visual-design", "--stack", "react"),
            ("query", "--category", "visual-design", "--design-system"),
            ("query", "--category", "visual-design", "--rtl=full"),
        ]
        for args in invalid_cases:
            with self.subTest(args=args):
                proc = self.run_search(*args)
                self.assertEqual(proc.returncode, 2, proc.stdout)


if __name__ == "__main__":
    unittest.main()
