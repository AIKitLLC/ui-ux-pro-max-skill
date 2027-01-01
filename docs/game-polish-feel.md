# Game Polish / Premium Feel

Search domain: `polish`

This catalog holds 12 game polish and premium-feel tricks ("Why AI Games Look Cheap", 01–12). They target the visual, tactile, audio, onboarding, scoping, and playtesting habits that make AI-built games feel intentional instead of cheap, and they adapt cleanly to web and app UIs as well.

Source: [@leolee_log](https://x.com/leolee_log/status/2138579163963633759) — Chinese X post `"十二招让你AI游戏不再看起来廉价"` (12 tricks so your AI-made game no longer looks cheap). The 12 attached slides themselves are authored in English under the series title *"Why AI Games Look Cheap"* (`@leolee_log`, *"Save this. Feed it to your AI."*) and carry no per-slide Chinese titles.

## Slide Transcription vs. Synthesis

Each row keeps slide content strictly separate from added synthesis:

- **Transcribed directly from the slides**: `Trick Name`, `Slide`, `Seen In`, `Slide Summary` (`Abstract`), `Slide Framing` (series/post context, abstract, figure caption & diagram description, build steps a/b/c, seen in, common mistake), `AI Prompt` (verbatim `Listing. Paste this into your AI`), `How To Build`, and `Common Mistake`. No per-slide Chinese titles or external statistics were invented.
- **Added synthesis (marked `(Synthesis)` in the CSV)**: `Implementation Recipe (Synthesis)` (concrete CSS/JS, Web Audio, Canvas/engine, and accessibility/reduced-motion implementation guidance grounded in the slide's stated timings and parameters), `Web & App UI Adaptation (Synthesis)` (applying each trick to SaaS, consumer apps, and web interfaces), and cross-links (`Related Game Tactics`, `Related Psychology Principles`, `Related Economy Mechanics`).

Data file: `src/ui-ux-pro-max/data/game-polish-feel.csv`

Companion catalogs:
- [Product & Game Tactics](product-game-tactics.md), searched with `--domain tactics`
- [Product Psychology Principles](product-psychology-principles.md), searched with `--domain psychology`
- [Game Economy Mechanics](game-economy-mechanics.md), searched with `--domain economy`
- [Game Design Maps](game-design-maps.md), searched with `--domain maps`
- [Realistic 3D Studio Prompting](3d-studio-prompting.md), searched with `--domain 3d`
- [Skill Taxonomy](SKILL-TAXONOMY.md), browsed with `--list-categories` / `--category <name>`

The catalogs stay separate so each source remains distinguishable.

## Search

```bash
python3 src/ui-ux-pro-max/scripts/search.py "buttons with weight" --domain polish
python3 src/ui-ux-pro-max/scripts/search.py "kill the purple gradient" --domain polish
python3 src/ui-ux-pro-max/scripts/search.py "animate the reward" --domain polish
```

## The 12 Tricks

| No | Trick | Seen In (Slide) | Ready-to-Paste AI Prompt (Slide) | Related Tactics (Synthesis) | Related Psychology (Synthesis) | Related Economy (Synthesis) |
|----|-------|-----------------|----------------------------------|-----------------------------|--------------------------------|-----------------------------|
| 1 | One Style Everywhere | Monument Valley; Alto's Odyssey; GRIS | `Audit every screen against this style bible: [palette, line weight, radius, lighting]. Regenerate only the assets that break it. Show before/after thumbnails side by side; do not change gameplay.` | The Empty Slot; Synergy | Cognitive Fluency; The Von Restorff Effect | Endgame Economy |
| 2 | Kill the Purple Gradient | Into the Breach; Papers, Please; Mini Metro | `Remove every purple-blue gradient, neon glow, and glassmorphism panel. Rebuild the UI in flat [colour A] and [colour B] with [accent] reserved for actions. Keep layout and text unchanged.` | The Prize Behind Glass | Cognitive Fluency; The Von Restorff Effect | Dynamic Pricing; Gold Sinks |
| 3 | Buttons With Weight | Balatro; Vampire Survivors; Threes! | `Add press weight to every button: scale 0.94 on touch-down, shadow collapses, click plays within 80 ms, spring back with 4% overshoot. No button may change state silently.` | Instant Retry; The Combo | The Peak-End Rule; Cognitive Fluency | Risk vs. Reward; Gold Sinks |
| 4 | Sound Before Polish | Vampire Survivors; Suika Game; Peggle | `List every player action with no sound. Add a short effect for each — tap, collect, hit, win, lose first — with ±5% pitch variation on repeats. Report any action still silent.` | The Combo; The Power Spike; The Name Above You | The Peak-End Rule; The Goal-Gradient Effect | Currency Faucets; Crafting Loops |
| 5 | Real Fonts | Hades; Persona 5; Slay the Spire | `Replace every default font in this game. Pick one display font for titles and one readable font for UI. Set a strict size scale, embed the files, and list any screen still using a fallback.` | The Daily Streak; The Name Above You | Cognitive Fluency; The Framing Effect | Dynamic Pricing; Currency Faucets |
| 6 | Empty Space | Monument Valley; Alto's Odyssey; Gris | `Audit every screen for empty space. Remove decoration that carries no information, enforce consistent margins, and leave one focal point per screen. Show before and after.` | Pick One of Three; Instant Retry | Hick's Law; Cognitive Fluency; Progressive Disclosure | Risk vs. Reward; Gold Sinks |
| 7 | One Hero Color | Mirror's Edge; Persona 5; Journey | `Rebuild this game's palette around one hero colour using a 60/30/10 split. Reserve the hero for interactive and important elements only, remove competing gradients, and check every screen in grayscale.` | The Combo; The Power Spike | The Von Restorff Effect; Cognitive Fluency | Item Durability; Resource Scarcity |
| 8 | Shadows Ground It | Celeste; Super Mario 3D World; Hades | `Add contact shadows under every character and object in this game. Scale and fade each shadow with jump height, keep one consistent light direction, and remove any drop shadows that contradict it.` | The Name Above You; Instant Retry | Cognitive Fluency | Item Durability |
| 9 | Animate the Reward | Vampire Survivors; Candy Crush; Balatro | `Animate every reward: fly currency to the counter, count the total up over 400 ms, add a scale pop and rising pitch. Never update a number silently.` | The Surprise Reward; The Combo; The Guaranteed Prize | The Peak-End Rule; The Goal-Gradient Effect | Currency Faucets; Crafting Loops; Endgame Economy |
| 10 | Teach in 3 Seconds | Crossy Road; Suika Game; Vampire Survivors | `Redesign the first 3 seconds: one verb, a ghost-finger hint, no text walls, no failure state. Teach the second mechanic only after the first success.` | Stop Them Early; Instant Retry | The Foot-in-the-Door; Progressive Disclosure; Hick's Law; Reciprocity | Resource Scarcity; Currency Faucets |
| 11 | Cut Half the Features | Flappy Bird; Suika Game; Vampire Survivors | `Audit my feature list against the core loop. Rank every feature by how much it feeds the loop, then cut the bottom half and explain each cut in one line.` | Pick One of Three; Instant Retry | Hick's Law; The Paradox of Choice; Progressive Disclosure | Inflation Control; Currency Faucets |
| 12 | Strangers Playtest | Portal; Hades; Celeste | `Turn these playtest notes into fixes: group every stall and wrong tap, rank by frequency, and propose the smallest change that removes the top confusion.` | So Close; Instant Retry | Cognitive Fluency; Progressive Disclosure; Default Bias | Inflation Control; Item Durability |
