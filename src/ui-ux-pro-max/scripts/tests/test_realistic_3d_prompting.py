#!/usr/bin/env python3
"""Realistic 3D Studio Prompting domain returns the 9 roadmap steps + 3 prompt-pack rows."""

import csv
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SCRIPTS_DIR.parent / "data"
sys.path.insert(0, str(SCRIPTS_DIR))

from core import CSV_CONFIG, search  # noqa: E402

SOURCE_URL = "https://x.com/0xMovez/status/2133949526553567667"
EXPECTED_NAMES = [
    "Install the 3D Studio & Render Kit",
    "Choose Engine per Shot (Three.js, Blender, Unreal, C++)",
    "Render-Look-Fix Harness & Deterministic Clock",
    "Location-Scout Scene Brief & Subagent Team Split",
    "Time-Boxed Persistent Mode, Director Notes & Second-Model Critic",
    "Blender 5.2 Procedural Python Scripts over MCP",
    "AI Asset Desk (fal, Higgsfield, Tripo) for Characters, Props & VFX",
    "Unreal Engine 5.9 Open Worlds with Unreal MCP",
    "Engine-Free C++ Renderer & Style Library",
    "Photoreal Browser GI & Walkable Bodycam Scenes",
    "Camera, Scale, Lighting & Material Discipline",
    "Deterministic Replay Testing & Browser Packaging",
]


class Realistic3DPromptingTest(unittest.TestCase):
    def test_domain_is_registered(self):
        self.assertIn("3d", CSV_CONFIG)
        self.assertEqual(CSV_CONFIG["3d"]["file"], "realistic-3d-prompting.csv")
        self.assertEqual(CSV_CONFIG["maps"]["file"], "game-design-maps.csv")
        self.assertEqual(CSV_CONFIG["polish"]["file"], "game-polish-feel.csv")
        self.assertEqual(CSV_CONFIG["economy"]["file"], "game-economy-mechanics.csv")
        self.assertEqual(CSV_CONFIG["tactics"]["file"], "product-game-tactics.csv")

    def test_catalog_has_nine_steps_plus_three_techniques_and_valid_links(self):
        with (DATA_DIR / "realistic-3d-prompting.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        with (DATA_DIR / "game-polish-feel.csv").open(encoding="utf-8", newline="") as handle:
            valid_polish = {row["Trick Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "game-design-maps.csv").open(encoding="utf-8", newline="") as handle:
            valid_maps = {row["Map Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "game-economy-mechanics.csv").open(encoding="utf-8", newline="") as handle:
            valid_economy = {row["Mechanic Name"] for row in csv.DictReader(handle)}
        with (DATA_DIR / "product-game-tactics.csv").open(encoding="utf-8", newline="") as handle:
            valid_tactics = {row["Tactic Name"] for row in csv.DictReader(handle)}

        self.assertEqual([row["Step Name"] for row in rows], EXPECTED_NAMES)
        for index, row in enumerate(rows, start=1):
            self.assertIn("@0xMovez", row["Source"])
            self.assertIn(SOURCE_URL, row["Source"])
            if index <= 9:
                self.assertEqual(row["Roadmap Stage"], f"Step 0{index}/09")
            else:
                self.assertTrue(row["Roadmap Stage"].startswith("Technique"))
            self.assertTrue(row["Stack"])
            self.assertTrue(row["What It Does"])
            self.assertTrue(row["Tool Choice & Rules"])
            self.assertTrue(row["Verbatim Prompt Template"])
            self.assertTrue(row["Improvement Loop"])
            self.assertTrue(row["Common Mistake"])
            self.assertTrue(row["Workflow Adaptation (Synthesis)"].startswith("Synthesis:"))

            for col, valid_set in (
                ("Related Polish Tricks", valid_polish),
                ("Related Game Maps", valid_maps),
                ("Related Economy Mechanics", valid_economy),
                ("Related Game Tactics", valid_tactics),
            ):
                links = [item.strip() for item in row[col].split(";") if item.strip()]
                self.assertTrue(links, f"Missing {col} on {row['Step Name']}")
                for link in links:
                    self.assertIn(link, valid_set, f"Unknown {col} link {link!r} on {row['Step Name']}")

    def test_key_verbatim_prompts_are_preserved(self):
        with (DATA_DIR / "realistic-3d-prompting.csv").open(encoding="utf-8", newline="") as handle:
            by_id = {row["Step ID"]: row for row in csv.DictReader(handle)}

        self.assertIn(
            "Build a 45-second native 4K continuous-shot 3D scene in Three.js + WebGPU + TSL",
            by_id["02-choose-engine-per-shot"]["Verbatim Prompt Template"],
        )
        self.assertIn(
            "abandoned municipal swimming pool",
            by_id["10-photoreal-browser-gi-bodycam"]["Verbatim Prompt Template"],
        )
        self.assertIn(
            "ModelContextProtocol.GenerateClientConfig Codex",
            by_id["08-unreal-5-9-mcp-open-worlds"]["Verbatim Prompt Template"],
        )
        self.assertIn(
            "codex mcp add unreal-mcp --url http://127.0.0.1:8000/mcp",
            by_id["08-unreal-5-9-mcp-open-worlds"]["Verbatim Prompt Template"],
        )
        self.assertIn(
            "Render the 6 proof stills at 4K and list every CG giveaway",
            by_id["05-persistent-clock-director-critic"]["Verbatim Prompt Template"],
        )

    def test_3d_queries_return_expected_top_rows(self):
        cases = (
            ("45-second 4k continuous shot three.js webgpu tsl", "Choose Engine per Shot (Three.js, Blender, Unreal, C++)"),
            ("render harness playwright webgpu deterministic time t", "Render-Look-Fix Harness & Deterministic Clock"),
            ("blender mcp bpy python scripts clay render eevee", "Blender 5.2 Procedural Python Scripts over MCP"),
            ("unreal-mcp nanite metahuman gasp pcg sequencer", "Unreal Engine 5.9 Open Worlds with Unreal MCP"),
            ("c++17 renderer custom path tracer bvh cpp-3d-styles", "Engine-Free C++ Renderer & Style Library"),
            ("abandoned swimming pool photorealistic browser global illumination", "Photoreal Browser GI & Walkable Bodycam Scenes"),
            ("camera over shaders eye height 1.6m bounce light test", "Camera, Scale, Lighting & Material Discipline"),
            ("deterministic replay 120 hz offline html under 15 mb ffprobe", "Deterministic Replay Testing & Browser Packaging"),
        )
        for query, expected_name in cases:
            with self.subTest(query=query):
                result = search(query, domain="3d", max_results=3)
                self.assertGreater(result["count"], 0, query)
                self.assertEqual(result["domain"], "3d")
                self.assertEqual(result["results"][0]["Step Name"], expected_name)

    def test_sources_stay_distinct_from_companion_domains(self):
        three_d = search("unreal-mcp nanite", domain="3d", max_results=1)
        maps = search("index game systems", domain="maps", max_results=1)
        polish = search("buttons with weight", domain="polish", max_results=1)
        economy = search("gold sinks", domain="economy", max_results=1)
        tactics = search("win streak", domain="tactics", max_results=1)
        self.assertIn("@0xMovez", three_d["results"][0]["Source"])
        self.assertIn("@1DavidNorman", maps["results"][0]["Source"])
        self.assertIn("@leolee_log", polish["results"][0]["Source"])
        self.assertIn("@Jessica74087045", economy["results"][0]["Source"])
        self.assertIn("@jacobrodri_", tactics["results"][0]["Source"])
        self.assertNotIn("Map Name", three_d["results"][0])
        self.assertNotIn("Trick Name", three_d["results"][0])


if __name__ == "__main__":
    unittest.main()
