# Realistic 3D Studio Prompting

Search domain: `3d` | Level 1 category: `motion-3d`

This catalog holds the 9-step Realistic 3D Studio prompting roadmap (`01/09`–`09/09`) plus 3 cross-cutting prompt-pack & delivery techniques (`10`–`12`) spanning **Three.js + WebGPU + TSL**, **Blender 5.2 LTS (MCP)**, **Unreal Engine 5.9 (Unreal MCP)**, **fal / Higgsfield / Tripo**, and **engine-free C++17 path tracing**.

Source: [@0xMovez](https://x.com/0xMovez/status/2133949526553567667) — X Article *"GPT-6.3 Astra: how to build a realistic 3D Studio (full prompting course)"*.

## Article Transcription vs. Synthesis

Each row separates sourced article content from added synthesis:

- **Sourced directly from `@0xMovez`'s article**: `Step Name`, `Roadmap Stage`, `Stack`, `What It Does`, `Tool Choice & Rules`, `Verbatim Prompt Template` (exact prompts and CLI setup commands from the article, preserving placeholders), `Improvement Loop`, and `Common Mistake`. No external statistics or benchmark numbers were invented.
- **Added synthesis (marked `(Synthesis)` in the CSV)**: `Workflow Adaptation (Synthesis)` (adapting each 3D studio step to web product showcases, interactive 3D landing heroes, indie web games, and PR review pipelines) and cross-links (`Related Polish Tricks`, `Related Game Maps`, `Related Economy Mechanics`, `Related Game Tactics`).

Data file: `src/ui-ux-pro-max/data/realistic-3d-prompting.csv`

Companion catalogs:
- [Skill Taxonomy](SKILL-TAXONOMY.md), browsed with `--list-categories` or `--category <name>`
- [Product & Game Tactics](product-game-tactics.md), searched with `--domain tactics`
- [Product Psychology Principles](product-psychology-principles.md), searched with `--domain psychology`
- [Game Economy Mechanics](game-economy-mechanics.md), searched with `--domain economy`
- [Game Polish / Premium Feel](game-polish-feel.md), searched with `--domain polish`
- [Game Design Maps](game-design-maps.md), searched with `--domain maps`

## Search

```bash
python3 src/ui-ux-pro-max/scripts/search.py "45-second 4k webgpu continuous shot" --domain 3d
python3 src/ui-ux-pro-max/scripts/search.py "abandoned swimming pool global illumination" --domain 3d
python3 src/ui-ux-pro-max/scripts/search.py "unreal-mcp setup nanite metahuman" --domain 3d
python3 src/ui-ux-pro-max/scripts/search.py "render harness deterministic clock" --domain 3d
python3 src/ui-ux-pro-max/scripts/search.py "cg giveaway harsh critic" --category motion-3d
```

## Studio & Engine Choice Matrix (Step 02)

Rule of thumb from `@0xMovez`: **start in Three.js; move to Blender when geometry gets heavy; move to Unreal when you need humans that move like humans; drop to pure C++ when rendering offline films or zero-license procedural worlds.**

| Stack | Tools | Best For | Key Guardrail |
|---|---|---|---|
| **Stack 1 · Pure Three.js (1 HTML file)** | Three.js r187 + WebGPU + TSL | Browser games & walkable scenes anyone can open | Keep deterministic clock `t` and single-file package `< 15 MB` |
| **Stack 2 · Three.js Plumbing + Custom Engine** | Three.js + C++ offline GI baker + custom GLSL | Photoreal browser worlds with multi-bounce HDR GI | Start with one room; prove bounce light and 360-degree view |
| **Stack 3 · Blender Film** | Blender 5.2 LTS (`bpy` scripts + MCP) + Eevee/Cycles | Heavy-geometry cinematics, turntable loops, hero GLBs | Re-runnable scripts from empty file; clay sign-off before materials |
| **Stack 4 · Unreal Engine 5.9** | Unreal MCP (`127.0.0.1:8000/mcp`), Nanite, Lumen, MetaHuman + GASP, PCG, Sequencer | Open worlds with realistic moving humans | Simple-mesh blockout first; check viewport stills + `stat unit` every pass |
| **Stack 5 · Engine-Free C++ / Agent-Native** | C++17 BVH path tracer (`cpp-3d-styles` or custom Metal) / Rust (Talos) | Offline films, zero external licenses, deterministic agent loops | Wireframe → clay → final checkpoints; independent picture + sound critic |

## The 9-Step Roadmap + 3 Prompt-Pack Techniques

| No | Stage | Step / Technique | Primary Stack | Core Improvement Loop | Related Polish / Maps (Synthesis) |
|---|---|---|---|---|---|
| 1 | Step 01/09 | Install the 3D Studio & Render Kit | Codex Persistent; Node + Playwright + FFmpeg; Blender 5.2 MCP; Unreal 5.9 MCP; fal; Higgsfield | Run `npm run doctor` & test-cube 3-pass capture (`wire`/`clay`/`final`) before scene art | One Style Everywhere / Index the Game Systems |
| 2 | Step 02/09 | Choose Engine per Shot (Three.js, Blender, Unreal, C++) | Three.js + WebGPU + TSL; C++; Blender 5.2; Unreal 5.9; Rust | Share blockout stills as soon as scene runs → multi-timestamp 4K stills → harsh CG critique → repeat | Cut Half the Features / Which Picture Fits the Question? |
| 3 | Step 03/09 | Render-Look-Fix Harness & Deterministic Clock | Three.js + WebGPU; Playwright Chromium; FFmpeg | Step one clock `t` at 6 fixed timestamps (`0, 5, 12, 20, 30, 40s`) → compare passes → roll back regressions | Strangers Playtest / Show a Loop That Changes |
| 4 | Step 04/09 | Location-Scout Scene Brief & Subagent Team Split | Three.js + WebGPU + TSL; Lead + 6–7 Subagents + Read-Only QA | Agree on dimensions/material slots/pivots → file-owned subagents return `/proof/` stills → merge every 30m → QA logs `/proof/qa.md` | One Style Everywhere / Give Each System Its Own Page |
| 5 | Step 05/09 | Time-Boxed Persistent Mode, Director Notes & Second-Model Critic | Codex Persistent Mode + Second-Model Critic (Gemini) | Check in at 15–20m blockout & pre-export 4K → rank top 10 CG tells (no code jargon) → fix top 5 → before/after side by side | Strangers Playtest / Test the Page Without Narrating It |
| 6 | Step 06/09 | Blender 5.2 Procedural Python Scripts over MCP | Blender 5.2 (`bpy` + MCP); Eevee; Cycles; GLB | Modular `/blender/` layer scripts → 3 Eevee 960px views → approve clay before texturing → wireframe + clay + final → GLB/Cycles | Shadows Ground It / Anatomy of a Game One-Pager |
| 7 | Step 07/09 | AI Asset Desk (fal, Higgsfield, Tripo) for Characters, Props & VFX | fal MCP; Higgsfield MCP; Tripo H3.5 + Smart Mesh P2.0; Blender | Clean reference → 3D mesh → reject melted/holed/baked-lit meshes → Blender real-scale clay + final 960px → credit cap approval | One Style Everywhere / Plan a Roster with a Matrix |
| 8 | Step 08/09 | Unreal Engine 5.9 Open Worlds with Unreal MCP | Unreal Engine 5.9 (Unreal MCP, Nanite, Lumen, MetaHuman GASP, PCG, Sequencer) | Simple-mesh blockout → 3 viewport stills → wait for notes → Nanite/MetaHuman/PCG/Sequencer → stills + `stat unit` every pass | Cut Half the Features / Put the Mission on the Map |
| 9 | Step 09/09 | Engine-Free C++ Renderer & Style Library | C++17 BVH Path Tracer; Metal; FFmpeg; `cpp-3d-styles` | Wireframe → clay sign-off → final → FFmpeg encode → frame-by-frame picture + sound critic → re-render only failing shots | Sound Before Polish / Storyboard the Change in Play |
| 10 | Technique 10 | Photoreal Browser GI & Walkable Bodycam Scenes | Three.js; WebGL 2; WebGPU HDR; Custom GLSL; Offline C++ GI Baker | Study real photos → build one walkable room → inspect 360 degrees (close-up, feet, reverse angle) → verify bounce light & wet/dry roughness | Kill the Purple Gradient / Put the Mission on the Map |
| 11 | Technique 11 | Camera, Scale, Lighting & Material Discipline | Three.js; Blender; Unreal 5.9; C++ | Request 3 human-height (1.6 m) framings before touching materials → run fixed-exposure floor-color GI swap test → single-asset refinement pass | Shadows Ground It / Test the Page Without Narrating It |
| 12 | Technique 12 | Deterministic Replay Testing & Browser Packaging | Three.js; WebGPU; Playwright; FFmpeg; Offline HTML | Record 120 Hz inputs/seed → replay daylight vs. rainy night paused on same contact tick → `ffprobe`-verified 60 fps MP4 → measure real 1080p FPS | Sound Before Polish / Draw a Fair Attack |

## Key Verbatim Prompt Templates (from `@0xMovez`)

### 1. Time-Boxed 45-Second 4K Three.js + WebGPU + TSL Scene (Step 02)

```text
Build a 45-second native 4K continuous-shot 3D scene in Three.js + WebGPU +
TSL, pure procedural code, no imported models. [2–3 sentences: exact place,
time of day, where the camera person stands, the physical event and its
aftermath, in real domain vocabulary.] Everything lives in true meter-scale
3D driven by deterministic time t, with stereo sound synthesized from the
scene's motion. Research references, model, light, render multi-timestamp
stills, harshly critique anything that looks CG, fix it, repeat. You have 3
hours in Persistent mode. Share blockout stills as soon as the scene runs.
```

### 2. Photoreal Browser GI — Abandoned Swimming Pool (Technique 10)

```text
Build me the most photorealistic first-person experience you can get
running in a browser. I want to see how far we can push a custom global
illumination system with HDR in a custom made engine that run in the
browser.

I'm imagining an abandoned municipal swimming pool. It's been empty for
years. Broken tiles, graffiti, a little water left in the deep end, traces
of people who've been living there. It's filthy. But outside it's a
beautiful sunny day, late in the afternoon. Low sunlight comes through the
broken windows and holes in the roof. I want to see it hit the wet tiles
and light up a wall the sun never touches.

I want to feel like I'm walking through this place with a body camera. Let
me walk right up to things, look down at my feet and turn around. The view
back into the room should be just as convincing as the opening shot.

Study real photos for scale, materials and light. Build the scene in code.
Work out what you can bake ahead of time and what needs to react as I move.

Start with one room. Give me a local link as soon as I can walk around.
```

### 3. CG-Tell Hunt / Critique Loop (Step 05)

```text
Pause new features. Render the 6 proof stills at 4K and list every CG
giveaway you can find: floating objects, repeating textures, perfect edges,
uniform roughness, light with no second bounce, scale errors. Rank them by
how much they break the illusion, fix the top five, re-render the same
frames and show me before and after side by side.
```

### 4. Unreal Engine 5.9 MCP Setup Commands (Step 08)

```bash
# Unreal console
ModelContextProtocol.GenerateClientConfig Codex
# writes [mcp_servers.unreal-mcp] to .codex/config.toml (write-once)

# or add it by hand from your terminal
codex mcp add unreal-mcp --url http://127.0.0.1:8000/mcp
```

## Community references

- **"[Share] File Prompt nâng cấp đồ họa game AI lên chuẩn AAA"** — Facebook group *Vibe Code kiếm cơm* ([post](https://www.facebook.com/groups/1385451906420187/posts/1725365999095441/)). Shared prompt file for upgrading AI-vibe-coded game visuals (Three.js, Unity, Godot) that look "plastic" / lack depth to AAA quality. The file itself is behind the group login and was not ingested; this domain (`--domain 3d`) plus `--domain polish` already cover the same problem.
  - Keywords: `AAA graphics`, `plastic look`, `nhựa`, `thiếu chiều sâu`, `depth`, `Three.js`, `Unity`, `Godot`, `vibe-code game`, `visual upgrade`.
  - Related entries: `3d` → Camera, Scale, Lighting & Material Discipline; Render-Look-Fix Harness. `polish` → Shadows Ground It, One Style Everywhere, Real Fonts.
