#!/usr/bin/env python3
"""Game Polish / Premium Feel domain returns the transcribed catalog rows."""

import csv
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SCRIPTS_DIR.parent / "data"
sys.path.insert(0, str(SCRIPTS_DIR))

from core import CSV_CONFIG, search  # noqa: E402

SOURCE_URL = "https://x.com/leolee_log/status/2138579163963633759"
EXPECTED_NAMES = [
    "One Style Everywhere",
    "Kill the Purple Gradient",
    "Buttons With Weight",
    "Sound Before Polish",
    "Real Fonts",
    "Empty Space",
    "One Hero Color",
    "Shadows Ground It",
    "Animate the Reward",
    "Teach in 3 Seconds",
    "Cut Half the Features",
    "Strangers Playtest",
]


class GamePolishFeelTest(unittest.TestCase):
    def test_domain_is_registered(self):
        self.assertIn("polish", CSV_CONFIG)
        self.assertEqual(CSV_CONFIG["polish"]["file"], "game-polish-feel.csv")
        self.assertEqual(CSV_CONFIG["tactics"]["file"], "product-game-tactics.csv")
        self.assertEqual(CSV_CONFIG["psychology"]["file"], "product-psychology-principles.csv")
        self.assertEqual(CSV_CONFIG["economy"]["file"], "game-economy-mechanics.csv")

    def test_catalog_has_twelve_sourced_tricks(self):
        with (DATA_DIR / "game-polish-feel.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        with (DATA_DIR / "product-game-tactics.csv").open(encoding="utf-8", newline="") as handle:
            valid_tactics = {row["Tactic Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "product-psychology-principles.csv").open(encoding="utf-8", newline="") as handle:
            valid_psychology = {row["Principle Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "game-economy-mechanics.csv").open(encoding="utf-8", newline="") as handle:
            valid_economy = {row["Mechanic Name"] for row in csv.DictReader(handle)}

        self.assertEqual([row["Trick Name"] for row in rows], EXPECTED_NAMES)
        for row in rows:
            self.assertIn("@leolee_log", row["Source"])
            self.assertIn(SOURCE_URL, row["Source"])
            self.assertTrue(row["Seen In"])
            self.assertTrue(row["Slide Summary"])
            self.assertTrue(row["Slide Framing"])
            self.assertTrue(row["AI Prompt"])
            self.assertTrue(row["How To Build"])
            self.assertTrue(row["Common Mistake"])
            self.assertTrue(row["Implementation Recipe (Synthesis)"].startswith("Synthesis:"))
            self.assertTrue(row["Web & App UI Adaptation (Synthesis)"].startswith("Synthesis:"))

            tactic_links = [item.strip() for item in row["Related Game Tactics"].split(";") if item.strip()]
            self.assertTrue(tactic_links, f"Missing tactic cross-links on {row['Trick Name']}")
            for link in tactic_links:
                self.assertIn(link, valid_tactics, f"Unknown tactic cross-link {link!r}")

            psych_links = [item.strip() for item in row["Related Psychology Principles"].split(";") if item.strip()]
            self.assertTrue(psych_links, f"Missing psychology cross-links on {row['Trick Name']}")
            for link in psych_links:
                self.assertIn(link, valid_psychology, f"Unknown psychology cross-link {link!r}")

            economy_links = [item.strip() for item in row["Related Economy Mechanics"].split(";") if item.strip()]
            self.assertTrue(economy_links, f"Missing economy cross-links on {row['Trick Name']}")
            for link in economy_links:
                self.assertIn(link, valid_economy, f"Unknown economy cross-link {link!r}")

    def test_polish_queries_return_rows(self):
        for query in (
            "buttons with weight",
            "kill the purple gradient",
            "contact shadows",
            "animate the reward",
            "strangers playtest",
        ):
            with self.subTest(query=query):
                result = search(query, domain="polish", max_results=3)
                self.assertGreater(result["count"], 0, query)
                self.assertEqual(result["domain"], "polish")

    def test_buttons_with_weight_query_ranks_first(self):
        result = search("buttons with weight touch-down overshoot", domain="polish", max_results=1)
        self.assertEqual(result["results"][0]["Trick Name"], "Buttons With Weight")

    def test_animate_reward_query_ranks_first(self):
        result = search("animate reward flying coins count-up 400 ms", domain="polish", max_results=1)
        self.assertEqual(result["results"][0]["Trick Name"], "Animate the Reward")

    def test_purple_gradient_query_ranks_first(self):
        result = search("kill purple gradient neon glow glassmorphism", domain="polish", max_results=1)
        self.assertEqual(result["results"][0]["Trick Name"], "Kill the Purple Gradient")

    def test_sources_stay_distinct_from_companion_domains(self):
        polish = search("buttons with weight", domain="polish", max_results=1)
        economy = search("gold sinks", domain="economy", max_results=1)
        tactics = search("win streak", domain="tactics", max_results=1)
        psychology = search("social proof", domain="psychology", max_results=1)
        self.assertIn("@leolee_log", polish["results"][0]["Source"])
        self.assertIn("@Jessica74087045", economy["results"][0]["Source"])
        self.assertIn("@jacobrodri_", tactics["results"][0]["Source"])
        self.assertIn("@Abdraza33602160", psychology["results"][0]["Source"])
        self.assertNotIn("Mechanic Name", polish["results"][0])
        self.assertNotIn("Tactic Name", polish["results"][0])
        self.assertNotIn("Principle Name", polish["results"][0])


if __name__ == "__main__":
    unittest.main()
