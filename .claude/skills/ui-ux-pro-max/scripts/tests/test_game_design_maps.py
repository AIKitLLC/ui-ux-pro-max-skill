#!/usr/bin/env python3
"""Game Design Maps domain returns the 19 transcribed one-page mapping guides."""

import csv
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SCRIPTS_DIR.parent / "data"
sys.path.insert(0, str(SCRIPTS_DIR))

from core import CSV_CONFIG, search  # noqa: E402

SOURCE_URL = "https://x.com/1DavidNorman/status/2138721824376512559"
EXPECTED_NAMES = [
    "Index the Game Systems",
    "Anatomy of a Game One-Pager",
    "How to Map Player Progression",
    "Which Picture Fits the Question?",
    "From a Paper Sketch to a Screen",
    "Show a Loop That Changes",
    "Route Every Entrance and Exit",
    "Put the Mission on the Map",
    "Put Time Under the Terrain",
    "Compare Two Possible Futures",
    "Storyboard the Change in Play",
    "Draw a Fair Attack",
    "Follow One Resource to Its Limit",
    "Plan a Roster with a Matrix",
    "Find Missing Interaction Rules",
    "Show Thresholds and Branches",
    "When a Grid Gets Too Big",
    "Give Each System Its Own Page",
    "Test the Page Without Narrating It",
]


class GameDesignMapsTest(unittest.TestCase):
    def test_domain_is_registered(self):
        self.assertIn("maps", CSV_CONFIG)
        self.assertEqual(CSV_CONFIG["maps"]["file"], "game-design-maps.csv")
        self.assertEqual(CSV_CONFIG["tactics"]["file"], "product-game-tactics.csv")
        self.assertEqual(CSV_CONFIG["psychology"]["file"], "product-psychology-principles.csv")
        self.assertEqual(CSV_CONFIG["economy"]["file"], "game-economy-mechanics.csv")
        self.assertEqual(CSV_CONFIG["polish"]["file"], "game-polish-feel.csv")

    def test_catalog_has_nineteen_sourced_maps(self):
        with (DATA_DIR / "game-design-maps.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        with (DATA_DIR / "product-game-tactics.csv").open(encoding="utf-8", newline="") as handle:
            valid_tactics = {row["Tactic Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "product-psychology-principles.csv").open(encoding="utf-8", newline="") as handle:
            valid_psychology = {row["Principle Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "game-economy-mechanics.csv").open(encoding="utf-8", newline="") as handle:
            valid_economy = {row["Mechanic Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "game-polish-feel.csv").open(encoding="utf-8", newline="") as handle:
            valid_polish = {row["Trick Name"] for row in csv.DictReader(handle)}

        self.assertEqual([row["Map Name"] for row in rows], EXPECTED_NAMES)
        for row in rows:
            self.assertIn("@1DavidNorman", row["Source"])
            self.assertIn("Stone Librande", row["Source"])
            self.assertIn(SOURCE_URL, row["Source"])
            self.assertTrue(row["Guide"])
            self.assertTrue(row["Maps What"])
            self.assertTrue(row["Guide Summary"])
            self.assertTrue(row["One-Page Layout"])
            self.assertTrue(row["How To Fill It In"])
            self.assertTrue(row["Questions & Surprises"])
            self.assertTrue(row["AI Prompt"])
            self.assertTrue(row["Common Mistake"])
            self.assertTrue(row["Product Application (Synthesis)"].startswith("Synthesis:"))

            tactic_links = [item.strip() for item in row["Related Game Tactics"].split(";") if item.strip()]
            self.assertTrue(tactic_links, f"Missing tactic cross-links on {row['Map Name']}")
            for link in tactic_links:
                self.assertIn(link, valid_tactics, f"Unknown tactic cross-link {link!r}")

            psych_links = [item.strip() for item in row["Related Psychology Principles"].split(";") if item.strip()]
            self.assertTrue(psych_links, f"Missing psychology cross-links on {row['Map Name']}")
            for link in psych_links:
                self.assertIn(link, valid_psychology, f"Unknown psychology cross-link {link!r}")

            economy_links = [item.strip() for item in row["Related Economy Mechanics"].split(";") if item.strip()]
            self.assertTrue(economy_links, f"Missing economy cross-links on {row['Map Name']}")
            for link in economy_links:
                self.assertIn(link, valid_economy, f"Unknown economy cross-link {link!r}")

            polish_links = [item.strip() for item in row["Related Polish Tricks"].split(";") if item.strip()]
            self.assertTrue(polish_links, f"Missing polish cross-links on {row['Map Name']}")
            for link in polish_links:
                self.assertIn(link, valid_polish, f"Unknown polish cross-link {link!r}")

    def test_maps_queries_return_rows(self):
        for query in (
            "index the game systems",
            "branching timeline player progression",
            "interaction matrix missing rules",
            "production chain depot bottleneck",
            "test page without narrating cold read",
        ):
            with self.subTest(query=query):
                result = search(query, domain="maps", max_results=3)
                self.assertGreater(result["count"], 0, query)
                self.assertEqual(result["domain"], "maps")

    def test_system_index_query_ranks_first(self):
        result = search("index game systems rule owner ask which ids", domain="maps", max_results=1)
        self.assertEqual(result["results"][0]["Map Name"], "Index the Game Systems")

    def test_interaction_matrix_query_ranks_first(self):
        result = search("find missing interaction rules action against target reverse pair", domain="maps", max_results=1)
        self.assertEqual(result["results"][0]["Map Name"], "Find Missing Interaction Rules")

    def test_production_chain_query_ranks_first(self):
        result = search("follow one resource production chain depot storage limit bottleneck", domain="maps", max_results=1)
        self.assertEqual(result["results"][0]["Map Name"], "Follow One Resource to Its Limit")

    def test_cold_read_query_ranks_first(self):
        result = search("test page without narrating cold read first hesitation", domain="maps", max_results=1)
        self.assertEqual(result["results"][0]["Map Name"], "Test the Page Without Narrating It")

    def test_sources_stay_distinct_from_companion_domains(self):
        maps = search("index game systems", domain="maps", max_results=1)
        polish = search("buttons with weight", domain="polish", max_results=1)
        economy = search("gold sinks", domain="economy", max_results=1)
        tactics = search("win streak", domain="tactics", max_results=1)
        psychology = search("social proof", domain="psychology", max_results=1)
        self.assertIn("@1DavidNorman", maps["results"][0]["Source"])
        self.assertIn("@leolee_log", polish["results"][0]["Source"])
        self.assertIn("@Jessica74087045", economy["results"][0]["Source"])
        self.assertIn("@jacobrodri_", tactics["results"][0]["Source"])
        self.assertIn("@Abdraza33602160", psychology["results"][0]["Source"])
        self.assertNotIn("Trick Name", maps["results"][0])
        self.assertNotIn("Mechanic Name", maps["results"][0])
        self.assertNotIn("Tactic Name", maps["results"][0])
        self.assertNotIn("Principle Name", maps["results"][0])


if __name__ == "__main__":
    unittest.main()
