#!/usr/bin/env python3
"""Product psychology principles domain returns the transcribed catalog rows."""

import csv
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SCRIPTS_DIR.parent / "data"
sys.path.insert(0, str(SCRIPTS_DIR))

from core import CSV_CONFIG, search  # noqa: E402

SOURCE_URL = "https://x.com/Abdraza33602160/status/2138402020180582413"
EXPECTED_NAMES = [
    "Hick's Law",
    "Loss Aversion",
    "The Zeigarnik Effect",
    "Price Anchoring",
    "The Decoy Effect",
    "Social Proof",
    "The Endowment Effect",
    "Progressive Disclosure",
    "The Peak-End Rule",
    "The Paradox of Choice",
    "The Framing Effect",
    "The Labor Illusion",
    "The IKEA Effect",
    "The Von Restorff Effect",
    "Default Bias",
    "Reciprocity",
    "The Goal-Gradient Effect",
    "Cognitive Fluency",
    "Scarcity & Urgency",
    "The Foot-in-the-Door",
]
EXPECTED_PRODUCTS = [
    "Google",
    "Duolingo",
    "LinkedIn",
    "Apple",
    "The Economist",
    "Airbnb",
    "Notion",
    "Stripe",
    "Uber",
    "Spotify",
    "Dropbox",
    "Kayak",
    "Figma",
    "Linear",
    "Calendly",
    "HubSpot",
    "Starbucks",
    "Apple Pay",
    "Booking.com",
    "ChatGPT",
]


class ProductPsychologyPrinciplesTest(unittest.TestCase):
    def test_domain_is_registered(self):
        self.assertIn("psychology", CSV_CONFIG)
        self.assertEqual(CSV_CONFIG["psychology"]["file"], "product-psychology-principles.csv")
        self.assertEqual(CSV_CONFIG["tactics"]["file"], "product-game-tactics.csv")

    def test_catalog_has_twenty_sourced_principles(self):
        with (DATA_DIR / "product-psychology-principles.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual([row["Principle Name"] for row in rows], EXPECTED_NAMES)
        self.assertEqual([row["Example Product"] for row in rows], EXPECTED_PRODUCTS)
        for row in rows:
            self.assertIn("@Abdraza33602160", row["Source"])
            self.assertIn(SOURCE_URL, row["Source"])
            self.assertTrue(row["Product Framing"])
            self.assertTrue(row["Game Application"])
            self.assertTrue(row["Product Application"])
            self.assertTrue(row["UI/UX Hints"])
            self.assertTrue(row["Ethical Guardrail"])

    def test_social_proof_anchoring_and_habit_queries_return_rows(self):
        for query in ("social proof", "anchoring", "habit"):
            with self.subTest(query=query):
                result = search(query, domain="psychology", max_results=3)
                self.assertGreater(result["count"], 0, query)
                self.assertEqual(result["domain"], "psychology")

    def test_social_proof_query_ranks_social_proof(self):
        result = search("social proof", domain="psychology", max_results=1)
        self.assertEqual(result["results"][0]["Principle Name"], "Social Proof")
        self.assertEqual(result["results"][0]["Example Product"], "Airbnb")

    def test_anchoring_query_ranks_price_anchoring(self):
        result = search("anchoring", domain="psychology", max_results=1)
        self.assertEqual(result["results"][0]["Principle Name"], "Price Anchoring")
        self.assertEqual(result["results"][0]["Example Product"], "Apple")

    def test_habit_query_ranks_loss_aversion(self):
        result = search("habit", domain="psychology", max_results=1)
        self.assertEqual(result["results"][0]["Principle Name"], "Loss Aversion")
        self.assertEqual(result["results"][0]["Example Product"], "Duolingo")

    def test_sources_stay_distinct_from_game_tactics(self):
        psychology = search("social proof", domain="psychology", max_results=1)
        tactics = search("win streak", domain="tactics", max_results=1)
        self.assertIn("@Abdraza33602160", psychology["results"][0]["Source"])
        self.assertIn("@jacobrodri_", tactics["results"][0]["Source"])
        self.assertNotIn("Principle Name", tactics["results"][0])
        self.assertNotIn("Tactic Name", psychology["results"][0])


if __name__ == "__main__":
    unittest.main()
