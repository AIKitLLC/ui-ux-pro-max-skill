# Game Economy Mechanics

Search domain: `economy`

This catalog holds 10 game economy mechanics ("Game Economy Field Notes", 01–10). They come from game design economy systems, and they apply to games and non-game products alike: SaaS, consumer apps, creator tools, e-commerce, and playable ads.

Source: [@Jessica74087045](https://x.com/Jessica74087045/status/2138790991289028750) ("10 AAA+ game economy mechanics in 2027").

## Slide Transcription vs. Synthesis

Each row keeps slide content strictly separate from added synthesis:

- **Transcribed directly from the slides**: `Mechanic Name`, `Slide`, `Slide Summary` (`THE IDEA`), `Slide Framing` (banner labels, idea, build steps, example, common mistake), `Slide Example` (`EXAMPLE`), `How To Build`, and `Common Mistake`. Note that none of the 10 slides name a commercial game title; each slide presents a concrete numerical gameplay scenario instead. No external statistics or commercial titles were fabricated.
- **Added synthesis (marked `(Synthesis)` in the CSV)**: `Why It Works (Synthesis)`, `Product Application (Synthesis)` (covering SaaS, apps, creator tools, e-commerce, and playable ads), `UI/UX Hints (Synthesis)`, `Ethical Guardrail (Synthesis)`, and cross-links (`Related Game Tactics` and `Related Psychology Principles`).

The ethical guardrails explicitly reject dark patterns, pay-to-win progression walls, deceptive scarcity or odds, and predatory loot boxes or spending pressure targeting minors.

Data file: `src/ui-ux-pro-max/data/game-economy-mechanics.csv`

Companion catalogs:
- [Product & Game Tactics](product-game-tactics.md), searched with `--domain tactics`
- [Product Psychology Principles](product-psychology-principles.md), searched with `--domain psychology`
- [Game Polish / Premium Feel](game-polish-feel.md), searched with `--domain polish`
- [Game Design Maps](game-design-maps.md), searched with `--domain maps`
- [Realistic 3D Studio Prompting](3d-studio-prompting.md), searched with `--domain 3d`
- [Skill Taxonomy](SKILL-TAXONOMY.md), browsed with `--list-categories` / `--category <name>`

The catalogs stay separate so each source remains distinguishable.

## Search

```bash
python3 src/ui-ux-pro-max/scripts/search.py "gold sinks" --domain economy
python3 src/ui-ux-pro-max/scripts/search.py "dynamic pricing" --domain economy
python3 src/ui-ux-pro-max/scripts/search.py "inflation control" --domain economy
```

## Mechanics

| No | Mechanic | Slide Scenario Example | Related Tactics (Synthesis) | Related Psychology Principles (Synthesis) |
|----|----------|------------------------|-----------------------------|-------------------------------------------|
| 1 | Gold Sinks | A run pays 120 gold. Spend 40 on repairs and bank 80. A 400-gold sword now takes five runs. | Risk and Reward; Stop Them Early | The Framing Effect; Loss Aversion |
| 2 | Dynamic Pricing | Buying the last three apples costs 5 + 8 + 8. The next delivery brings the price back down. | Gone Tomorrow; Come Back Later | Price Anchoring; Scarcity & Urgency; Cognitive Fluency |
| 3 | Resource Scarcity | With one lump of coal left, the player can forge a steel blade or save it for a reinforced pick. | Pick One of Three; The Empty Slot | Scarcity & Urgency; The Paradox of Choice |
| 4 | Currency Faucets | A courier earns 60 coins per trip and sells 30 coins of loot. Three trips put a 270-coin mount within reach. | Come Back Later; The Prize Behind Glass | The Goal-Gradient Effect; Price Anchoring |
| 5 | Item Durability | A player spots a deep vein with six hits left. They can use a repair kit now or mark the cave for later. | Stop Them Early; So Close | Loss Aversion; The Endowment Effect; Cognitive Fluency |
| 6 | Crafting Loops | Three spare swords yield two shards each. Six shards buy a sharper edge for the sword the player kept. | Synergy; The Empty Slot | The IKEA Effect; The Endowment Effect; The Goal-Gradient Effect |
| 7 | Merchant Restocking | A player buys two bottles at dusk. The shop has one left overnight and three again at dawn. | Come Back Later; Gone Tomorrow; The Daily Streak | Scarcity & Urgency; The Zeigarnik Effect |
| 8 | Inflation Control | Potion prices double while ore and food stay flat. Check herb spawns before cutting quest payouts. | The Prize Behind Glass; Gone Tomorrow | Price Anchoring; Cognitive Fluency |
| 9 | Risk vs. Reward | Leave with 100 or risk it for 250 total. At a 50% win rate the gamble averages 125 before time costs. | Risk and Reward; The Win Streak; Instant Retry | Loss Aversion; The Framing Effect; The Peak-End Rule |
| 10 | Endgame Economy | A veteran spends 50 spare dragon scales on a guild banner. The next hunt funds matching armor trim. | The Empty Slot; The Name Above You; The Prize Behind Glass | The Goal-Gradient Effect; The Endowment Effect; The Zeigarnik Effect |
