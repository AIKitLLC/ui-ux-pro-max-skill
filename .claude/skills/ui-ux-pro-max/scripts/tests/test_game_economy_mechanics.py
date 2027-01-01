#!/usr/bin/env python3
"""Game Economy Mechanics domain returns the transcribed catalog rows."""

import csv
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SCRIPTS_DIR.parent / "data"
sys.path.insert(0, str(SCRIPTS_DIR))

from core import CSV_CONFIG, search  # noqa: E402

SOURCE_URL = "https://x.com/Jessica74087045/status/2138790991289028750"
EXPECTED_NAMES = [
    "Gold Sinks",
    "Dynamic Pricing",
    "Resource Scarcity",
    "Currency Faucets",
    "Item Durability",
    "Crafting Loops",
    "Merchant Restocking",
    "Inflation Control",
    "Risk vs. Reward",
    "Endgame Economy",
]


class GameEconomyMechanicsTest(unittest.TestCase):
    def test_domain_is_registered(self):
        self.assertIn("economy", CSV_CONFIG)
        self.assertEqual(CSV_CONFIG["economy"]["file"], "game-economy-mechanics.csv")
        self.assertEqual(CSV_CONFIG["tactics"]["file"], "product-game-tactics.csv")
        self.assertEqual(CSV_CONFIG["psychology"]["file"], "product-psychology-principles.csv")

    def test_catalog_has_ten_sourced_mechanics(self):
        with (DATA_DIR / "game-economy-mechanics.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        with (DATA_DIR / "product-game-tactics.csv").open(encoding="utf-8", newline="") as handle:
            valid_tactics = {row["Tactic Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "product-psychology-principles.csv").open(encoding="utf-8", newline="") as handle:
            valid_psychology = {row["Principle Name"] for row in csv.DictReader(handle)}

        self.assertEqual([row["Mechanic Name"] for row in rows], EXPECTED_NAMES)
        for row in rows:
            self.assertIn("@Jessica74087045", row["Source"])
            self.assertIn(SOURCE_URL, row["Source"])
            self.assertTrue(row["Slide Summary"])
            self.assertTrue(row["Slide Framing"])
            self.assertTrue(row["Slide Example"])
            self.assertTrue(row["Why It Works (Synthesis)"])
            self.assertTrue(row["Product Application (Synthesis)"])
            self.assertTrue(row["UI/UX Hints (Synthesis)"])
            self.assertTrue(row["Ethical Guardrail (Synthesis)"])
            self.assertTrue(row["How To Build"])
            self.assertTrue(row["Common Mistake"])

            tactic_links = [item.strip() for item in row["Related Game Tactics"].split(";") if item.strip()]
            self.assertTrue(tactic_links, f"Missing tactic cross-links on {row['Mechanic Name']}")
            for link in tactic_links:
                self.assertIn(link, valid_tactics, f"Unknown tactic cross-link {link!r}")

            psych_links = [item.strip() for item in row["Related Psychology Principles"].split(";") if item.strip()]
            self.assertTrue(psych_links, f"Missing psychology cross-links on {row['Mechanic Name']}")
            for link in psych_links:
                self.assertIn(link, valid_psychology, f"Unknown psychology cross-link {link!r}")

    def test_economy_queries_return_rows(self):
        for query in ("gold sinks", "dynamic pricing", "inflation control", "crafting loops"):
            with self.subTest(query=query):
                result = search(query, domain="economy", max_results=3)
                self.assertGreater(result["count"], 0, query)
                self.assertEqual(result["domain"], "economy")

    def test_gold_sinks_query_ranks_gold_sinks(self):
        result = search("gold sinks repair", domain="economy", max_results=1)
        self.assertEqual(result["results"][0]["Mechanic Name"], "Gold Sinks")

    def test_dynamic_pricing_query_ranks_dynamic_pricing(self):
        result = search("dynamic pricing shortage", domain="economy", max_results=1)
        self.assertEqual(result["results"][0]["Mechanic Name"], "Dynamic Pricing")

    def test_inflation_control_query_ranks_inflation_control(self):
        result = search("inflation control basket", domain="economy", max_results=1)
        self.assertEqual(result["results"][0]["Mechanic Name"], "Inflation Control")

    def test_sources_stay_distinct_from_tactics_and_psychology(self):
        economy = search("gold sinks", domain="economy", max_results=1)
        tactics = search("win streak", domain="tactics", max_results=1)
        psychology = search("social proof", domain="psychology", max_results=1)
        self.assertIn("@Jessica74087045", economy["results"][0]["Source"])
        self.assertIn("@jacobrodri_", tactics["results"][0]["Source"])
        self.assertIn("@Abdraza33602160", psychology["results"][0]["Source"])
        self.assertNotIn("Tactic Name", economy["results"][0])
        self.assertNotIn("Principle Name", economy["results"][0])


if __name__ == "__main__":
    unittest.main()
