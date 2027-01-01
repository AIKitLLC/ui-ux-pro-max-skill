# Game Design Maps

Search domain: `maps`

This catalog holds 19 illustrated one-page game design mapping guides (`Start` + `01/18`–`18/18`) showing how to index and map a game's systems, mechanics, progression, pacing, combat timing, economy, roster, interaction rules, and cold-read review on a single page — designed for both human designers and AI coding agents.

Source: [@1DavidNorman](https://x.com/1DavidNorman/status/2138721824376512559) (*"19 illustrated guides on how to map your game's systems, mechanics, progression and/or economy on a single page... send these to your agent and see if you find any surprises"*). Every guide credits **David Norman · Method by Stone Librande** under the workflow banner `INDEX SYSTEMS FIRST → ASK ME TO CHOOSE → WAIT FOR IDS`.

## Guide Transcription vs. Synthesis

Each row keeps guide content strictly separate from added synthesis:

- **Transcribed directly from the 19 guides**: `Map Name`, `Guide` (`Start` through `18/18`), `Maps What`, `Guide Summary`, `One-Page Layout` (nodes, axes, arrows, worked example, tables, and sections), `How To Fill It In`, `Questions & Surprises`, `AI Prompt` (verbatim `PROMPT FOR YOUR AI AGENT` box), and `Common Mistake`. No external statistics or unshown details were invented.
- **Added synthesis (marked `(Synthesis)` in the CSV)**: `Product Application (Synthesis)` (applying each one-page map to non-game products: SaaS onboarding, credit economies, creator tools, permissions, workflows, and pricing tiers) and cross-links (`Related Game Tactics`, `Related Psychology Principles`, `Related Economy Mechanics`, `Related Polish Tricks`).

Data file: `src/ui-ux-pro-max/data/game-design-maps.csv`

Companion catalogs:
- [Product & Game Tactics](product-game-tactics.md), searched with `--domain tactics`
- [Product Psychology Principles](product-psychology-principles.md), searched with `--domain psychology`
- [Game Economy Mechanics](game-economy-mechanics.md), searched with `--domain economy`
- [Game Polish / Premium Feel](game-polish-feel.md), searched with `--domain polish`
- [Realistic 3D Studio Prompting](3d-studio-prompting.md), searched with `--domain 3d`
- [Skill Taxonomy](SKILL-TAXONOMY.md), browsed with `--list-categories` / `--category <name>`

The catalogs stay separate so each source remains distinguishable.

## Search

```bash
python3 src/ui-ux-pro-max/scripts/search.py "index the game systems" --domain maps
python3 src/ui-ux-pro-max/scripts/search.py "branching timeline progression" --domain maps
python3 src/ui-ux-pro-max/scripts/search.py "interaction matrix missing rules" --domain maps
```

## The 19 Maps

| No | Guide | Map | Maps What | Ready-to-Paste AI Prompt (Guide) | Related Tactics (Synthesis) | Related Psychology (Synthesis) | Related Economy (Synthesis) | Related Polish (Synthesis) |
|----|-------|-----|-----------|----------------------------------|-----------------------------|--------------------------------|-----------------------------|----------------------------|
| 1 | Start | Index the Game Systems | Systems (Index & Scope) | `Index my game by ID, system, rule, inputs, outputs and page question. Flag gaps. Ask which IDs to draw. Stop and wait for my answer. Then draw only my choices.` | Pick One of Three; Synergy | Progressive Disclosure; Cognitive Fluency | Currency Faucets; Crafting Loops | Cut Half the Features; One Style Everywhere |
| 2 | 01/18 | Anatomy of a Game One-Pager | Systems (One-Pager Fundamentals) | `List my game's systems by ID, job and dependencies. Ask which I want. Wait for my choice. For each chosen ID, draw its question, show two cases and label the links.` | So Close; Stop Them Early | Cognitive Fluency; The Framing Effect | Resource Scarcity; Gold Sinks | Empty Space; Cut Half the Features |
| 3 | 02/18 | How to Map Player Progression | Progression (Branching Timeline) | `Map the chosen progression path. Label elapsed time and link each unlock to its system ID. Flag any prerequisite that arrives too late.` | The Prize Behind Glass; Synergy | The Goal-Gradient Effect; Progressive Disclosure | Crafting Loops; Endgame Economy | Teach in 3 Seconds; Cut Half the Features |
| 4 | 03/18 | Which Picture Fits the Question? | Mechanics & Systems (Diagram Selection) | `Sketch two views for [reader] to answer [question]. Trace one case on each. Keep the clearer view and tell me which question the other one answers better.` | Pick One of Three; Instant Retry | Hick's Law; Cognitive Fluency | Currency Faucets; Risk vs. Reward | Empty Space; Strangers Playtest |
| 5 | 04/18 | From a Paper Sketch to a Screen | Mechanics (Interface Wireframe) | `Draw [screen] before and after [action]. Annotate the trigger, saved value, preview, disabled message and recovery. Test one below, at and above the limit, then repeat the input.` | So Close; Instant Retry | Cognitive Fluency; The Zeigarnik Effect | Resource Scarcity; Gold Sinks | Buttons With Weight; Empty Space |
| 6 | 05/18 | Show a Loop That Changes | Mechanics (Feedback Loop) | `Draw a loop for [mechanic]. Label each choice with the value it reads. Trace two turns from [start]. Show both final values and flag any state with no way back.` | The Guilt Trip; Stop Them Early; The Daily Streak | The Goal-Gradient Effect; Loss Aversion | Item Durability; Currency Faucets | Sound Before Polish; Animate the Reward |
| 7 | 06/18 | Route Every Entrance and Exit | Systems & Navigation (Game Modes) | `List every entry to [activity] and every exit. Draw shared steps once. For each combination, give the return screen, restored state and reward. Test a replay and a preview.` | Instant Retry; The Guaranteed Prize | The Peak-End Rule; Cognitive Fluency | Currency Faucets; Risk vs. Reward | Strangers Playtest; Empty Space |
| 8 | 07/18 | Put the Mission on the Map | Mechanics & Levels (Mission Map) | `Map [mission] with matching place and act numbers. Show the path out and back. Track keys, locks and optional stops. Flag any objective that requires itself.` | So Close; The Empty Slot | The Zeigarnik Effect; Cognitive Fluency | Resource Scarcity; Item Durability | Teach in 3 Seconds; Strangers Playtest |
| 9 | 08/18 | Put Time Under the Terrain | Pacing & Levels (Time and Space) | `Align a map of [level] with one time row per path. Mark tools gained and required. Sum each route, stop at missing requirements and try one repair.` | Stop Them Early; Risk and Reward | The Peak-End Rule; Loss Aversion | Risk vs. Reward; Resource Scarcity | Teach in 3 Seconds; Cut Half the Features |
| 10 | 09/18 | Compare Two Possible Futures | Strategy & Economy (Two Possible Futures) | `Compare two strategies from [same start] at three matching times. Keep scale and constraints fixed. Mark the first difference, calculate each shortage and show one feasible trade.` | Pick One of Three; Synergy | The Framing Effect; Price Anchoring | Dynamic Pricing; Resource Scarcity; Inflation Control | One Style Everywhere; Cut Half the Features |
| 11 | 10/18 | Storyboard the Change in Play | Onboarding & Mechanics (Tutorial Storyboard) | `Storyboard [skill] in six beats. Under each frame write the input, visible result and estimated seconds. Add a second use without the hint. Name one behavior to watch.` | Stop Them Early; Instant Retry | The Foot-in-the-Door; Progressive Disclosure; Cognitive Fluency | Currency Faucets; Resource Scarcity | Teach in 3 Seconds; Animate the Reward; Strangers Playtest |
| 12 | 11/18 | Draw a Fair Attack | Mechanics & Combat (Attack Timing) | `Draw [attack] to scale with a frame strip. Label the hit rule, speed, delay and frame rate. Calculate clearance, test exact contact and list what a playtest must verify.` | Instant Retry; The Power Spike | The Peak-End Rule; Cognitive Fluency | Risk vs. Reward; Item Durability | Buttons With Weight; Shadows Ground It; Strangers Playtest |
| 13 | 12/18 | Follow One Resource to Its Limit | Economy (Production Chain) | `Draw [resource] from source to use. Label rates, limits, conversions and side effects. Switch off one link. Calculate time to capacity and output with each alternate route.` | Come Back Later; Stop Them Early | The Labor Illusion; Cognitive Fluency | Currency Faucets; Gold Sinks; Resource Scarcity; Inflation Control | Cut Half the Features; Animate the Reward |
| 14 | 13/18 | Plan a Roster with a Matrix | Content Planning (Roster Matrix) | `Cross [places] with [roles]. Put a verb and one silhouette in each assigned cell. Mark deliberate gaps separately from missing designs. Flag repeated behaviors and draft one missing brief.` | The Empty Slot; Pick One of Three | The Paradox of Choice; Cognitive Fluency; Progressive Disclosure | Endgame Economy; Resource Scarcity | One Style Everywhere; Empty Space; Cut Half the Features |
| 15 | 14/18 | Find Missing Interaction Rules | Mechanics & Rules (Interaction Matrix) | `Cross [actions] with [targets]. Write the resulting state in each cell. Check same-type and reversed pairs. Distinguish invalid, unchanged and undecided cases. Turn confirmed cells into tests.` | Synergy; The Combo | Cognitive Fluency; Default Bias | Crafting Loops; Item Durability | Strangers Playtest; Cut Half the Features |
| 16 | 15/18 | Show Thresholds and Branches | Progression (Thresholds & Branches) | `Diagram [upgrade] with an owner, earning event, thresholds and carryover rule. Compare branches at equal cost. Test below, at and above each threshold and check for duplicate grants.` | The Prize Behind Glass; Pick One of Three; The Guaranteed Prize | The Goal-Gradient Effect; Price Anchoring; The Decoy Effect | Endgame Economy; Currency Faucets; Gold Sinks | Animate the Reward; Empty Space |
| 17 | 16/18 | When a Grid Gets Too Big | Rules & Recipes (Compact Alternatives) | `List every ordered recipe for [system]. Group identical outcomes. Compare stored effects and legal next actions before merging. Draw a compact view and keep a lookup for exceptions.` | Synergy; The Empty Slot | The Paradox of Choice; Hick's Law; Cognitive Fluency | Crafting Loops; Dynamic Pricing | One Style Everywhere; Cut Half the Features |
| 18 | 17/18 | Give Each System Its Own Page | Systems (Multi-Page Architecture) | `Draw only the selected IDs. Give each rule one owner. Label the values and units crossing each link, including links to unselected systems. Change one input and trace its effects.` | Synergy; Risk and Reward | Progressive Disclosure; Cognitive Fluency | Inflation Control; Currency Faucets; Crafting Loops | One Style Everywhere; Cut Half the Features |
| 19 | 18/18 | Test the Page Without Narrating It | Review & QA (Cold-Read Audit) | `Read only this page. Answer [question] step by step. Cite the label or arrow for each step. Stop at the first missing rule. Separate drawing fixes from gameplay changes.` | So Close; Instant Retry | Cognitive Fluency; Default Bias; Progressive Disclosure | Inflation Control; Item Durability | Strangers Playtest; Empty Space |
