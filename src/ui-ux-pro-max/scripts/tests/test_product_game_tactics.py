#!/usr/bin/env python3
"""Product & Game Tactics domain returns the transcribed catalog rows."""

import csv
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SCRIPTS_DIR.parent / "data"
sys.path.insert(0, str(SCRIPTS_DIR))

from core import CSV_CONFIG, search  # noqa: E402

SOURCE_URL = "https://x.com/jacobrodri_/status/2138278370404094235"
EXPECTED_NAMES = [
    "Risk and Reward",
    "So Close",
    "The Surprise Reward",
    "The Win Streak",
    "Stop Them Early",
    "Come Back Later",
    "The Daily Streak",
    "Revenge",
    "The Guaranteed Prize",
    "The Empty Slot",
    "Gone Tomorrow",
    "The Prize Behind Glass",
    "Instant Retry",
    "The Combo",
    "Pick One of Three",
    "Synergy",
    "Don't Let Them Down",
    "The Name Above You",
    "The Power Spike",
    "The Guilt Trip",
]


class ProductGameTacticsTest(unittest.TestCase):
    def test_domain_is_registered(self):
        self.assertIn("tactics", CSV_CONFIG)
        self.assertEqual(CSV_CONFIG["tactics"]["file"], "product-game-tactics.csv")

    def test_catalog_has_twenty_sourced_tactics(self):
        with (DATA_DIR / "product-game-tactics.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual([row["Tactic Name"] for row in rows], EXPECTED_NAMES)
        for row in rows:
            self.assertIn("@jacobrodri_", row["Source"])
            self.assertIn(SOURCE_URL, row["Source"])
            self.assertTrue(row["Game Framing"])
            self.assertTrue(row["Product Application"])
            self.assertTrue(row["UI/UX Hints"])
            self.assertTrue(row["Ethical Guardrail"])

    def test_streak_onboarding_and_retention_queries_return_rows(self):
        for query in ("streak", "onboarding", "retention"):
            with self.subTest(query=query):
                result = search(query, domain="tactics", max_results=3)
                self.assertGreater(result["count"], 0, query)
                self.assertEqual(result["domain"], "tactics")

    def test_win_streak_query_ranks_the_win_streak_tactic(self):
        result = search("win streak", domain="tactics", max_results=1)
        self.assertEqual(result["results"][0]["Tactic Name"], "The Win Streak")
        self.assertEqual(result["results"][0]["Example Game"], "Royal Match")


if __name__ == "__main__":
    unittest.main()
