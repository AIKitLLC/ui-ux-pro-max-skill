# UI/UX Pro Max — Multi-Level Skill Taxonomy

This document organizes **every search domain (18 domains)** and **every technology stack (23 stacks)** in UI/UX Pro Max into a four-level hierarchy backed by the machine-readable catalog at [`src/ui-ux-pro-max/data/taxonomy.json`](../src/ui-ux-pro-max/data/taxonomy.json).

## Hierarchy Levels

- **Level 0 — Master Workflow Stage**: Which stage of the end-to-end product/UI/game/3D delivery lifecycle a skill supports (`stage-1-strategy` → `stage-6-engineering`).
- **Level 1 — Skill Category**: 6 top-level groups queryable directly via `search.py --category <id>` (`product-strategy`, `visual-design`, `ux-accessibility`, `motion-3d`, `game-design`, `engineering-stacks`).
- **Level 2 — Search Domain or Technology Stack**: All 18 `--domain <name>` catalogs (12 upstream + `tactics`, `psychology`, `economy`, `polish`, `maps`, `3d`) and all 23 `--stack <name>` catalogs.
- **Level 3 — Entry Groups & Tags**: Cohesive sub-topics, clusters, and ecosystem groupings inside each domain or stack.

## CLI Discovery & Category Search

```bash
# List the full multi-level taxonomy (Level 0 -> Level 3)
python3 src/ui-ux-pro-max/scripts/search.py --list-categories
python3 src/ui-ux-pro-max/scripts/search.py --list-categories --json

# Browse one Level 1 category (Level 0 stages, Level 2 domains/stacks, Level 3 groups)
python3 src/ui-ux-pro-max/scripts/search.py --category game-design
python3 src/ui-ux-pro-max/scripts/search.py --category motion-3d --json

# Search across every Level 2 domain inside a Level 1 category
python3 src/ui-ux-pro-max/scripts/search.py "retention streak" --category game-design
python3 src/ui-ux-pro-max/scripts/search.py "webgpu lighting shadows" --category motion-3d
python3 src/ui-ux-pro-max/scripts/search.py "contrast palette tokens" --category visual-design -n 2
```

---

## Multi-Level Taxonomy Tree

```text
UI/UX Pro Max (18 Search Domains + 23 Technology Stacks)
│
├── L0 · Stage 1: Discover & Scope ─────────────────────────────┐
├── L0 · Stage 2: Visual Direction & Tokens ────────────────────┤
├── L0 · Stage 3: Structure, UX & Data ─────────────────────────┤ Maps onto the
├── L0 · Stage 4: Behavior, Economy & Systems ──────────────────┤ 6 Level 1 Categories
├── L0 · Stage 5: Motion, 3D & Polish ──────────────────────────┤
└── L0 · Stage 6: Implement & Verify ───────────────────────────┘
│
├── [L1] Product & Strategy (`--category product-strategy`)  [L0: Stage 1, Stage 4]
│   ├── [L2] product (194 rows + 194 reasoning profiles)
│   │   └── [L3] Tech & SaaS | Fintech | Healthcare | E-commerce | Local Services | Creative | Emerging Tech | RTL Survivability
│   ├── [L2] landing (34 rows)
│   │   └── [L3] Hero & Above-the-Fold | Social Proof | Pricing & Comparison | Product Demo | Lead Capture & Funnels
│   └── [L2] psychology (20 rows)
│       └── [L3] Choice Architecture | Trust & Framing | Momentum & Ownership | Loss, Scarcity & Payoff
│
├── [L1] Visual Design (`--category visual-design`)  [L0: Stage 2]
│   ├── [L2] style (80 searchable: 51 active, 29 supplemental; 9 deprecated redirects)
│   │   └── [L3] General Visual Families | Mobile Styles | Official Platform Systems | Platform Materials | BI & Analytics | RTL Styles
│   ├── [L2] color (194 rows)
│   │   └── [L3] Semantic Surface & Brand Tokens | Light & Dark Contrast Pairs | Industry Mood Palettes | Destructive & Ring Roles
│   ├── [L2] typography (74 rows)
│   │   └── [L3] Sans+Sans | Serif+Sans | Display+Sans | Serif+Serif | Mono Pairings | Editorial & CJK/Multilingual
│   ├── [L2] google-fonts (1,934 approved families)
│   │   └── [L3] Sans Serif (715) | Display (467) | Handwriting (352) | Serif (349) | Monospace (51) | Variable Axes & Subsets
│   └── [L2] icons (105 curated rows + 1,512 upstream Phosphor manifest)
│       └── [L3] Action | Navigation | Status | Media & Files | Commerce | Contextual A11y Semantics
│
├── [L1] UX & Accessibility (`--category ux-accessibility`)  [L0: Stage 3]
│   ├── [L2] ux (141 rows)
│   │   └── [L3] WCAG 2.2 A11y | Forms & Error Recovery | Resilient Text & Layout | Navigation & Interaction | Web Maps | Motion & Perf
│   ├── [L2] web (32 rows)
│   │   └── [L3] Mobile/Native A11y | Touch Targets & Safe Areas | Mobile Forms | Native Navigation & Gestures | Feedback & Perf
│   └── [L2] chart (25 rows)
│       └── [L3] Trends | Comparisons | Part-to-Whole | Correlation & Heatmaps | Geospatial & Funnels | A11y & Table Fallbacks
│
├── [L1] Motion & 3D (`--category motion-3d`)  [L0: Stage 5]
│   ├── [L2] gsap (20 rows)
│   │   └── [L3] Hover | Scroll Reveal | Stagger | Page Transitions | Ambient & Parallax | Loading (Subtle/Standard/Complex)
│   ├── [L2] 3d (12 rows: 9 roadmap steps + 3 prompt-pack techniques)
│   │   └── [L3] Studio Setup & Engine Choice | Render-Look-Fix Harness | Location Briefs & Subagents | Persistent Clock & Critic | Blender/Asset/Unreal/C++ Pipelines | Photoreal GI, Scale/Light & Replay Ship
│   └── [L2 stack] threejs (53 rows — also in Engineering Stacks)
│       └── [L3] Setup | Geometry | Raycasting | Animation | Camera | Lighting
│
├── [L1] Game Design (`--category game-design`)  [L0: Stage 1, Stage 4, Stage 5]
│   ├── [L2] tactics (20 rows)
│   │   └── [L3] Core Loop & Risk | Streaks & Return Hooks | Collection & Progression | Social & Cooperative Hooks
│   ├── [L2] economy (10 rows)
│   │   └── [L3] Sources & Drains (Faucets/Sinks/Inflation) | Pricing & Scarcity | Loops & Stakes (Durability/Crafting/Endgame)
│   ├── [L2] polish (12 rows)
│   │   └── [L3] Visual Cohesion | Tactile & Audio Feel | Onboarding, Scope & Playtest Validation
│   └── [L2] maps (19 rows)
│       └── [L3] System Indexing & Architecture | Flows, Screens & Levels | Progression & Economy Maps | Matrices & Cold-Read QA
│
└── [L1] Engineering Stacks (`--category engineering-stacks`)  [L0: Stage 6]
    ├── [L2] react (44 perf rules)
    │   └── [L3] Async Waterfalls | Bundle Size | Rerender & Memo | Rendering & Content Visibility | Server/Client | JS Perf
    └── [L2 stacks] 23 Version-Aware Technology Stacks (1,355 rows total)
        ├── [L3] Web Core & Styling: html-tailwind (59), shadcn (68)
        ├── [L3] React Ecosystem: react (66), nextjs (60)
        ├── [L3] Vue Ecosystem: vue (49), nuxtjs (67), nuxt-ui (92)
        ├── [L3] Other Web Frameworks: svelte (55), astro (53), angular (50), laravel (50)
        ├── [L3] 3D & WebGL/WebGPU: threejs (53)
        ├── [L3] Mobile Native & Cross-Platform: swiftui (50), jetpack-compose (52), react-native (51), flutter (52)
        └── [L3] Desktop & Cross-Platform Native: javafx (75), wpf (56), winui (59), avalonia (56), uno (59), uwp (55, legacy), pyside6-qss (68)
```

---

## Level 0 — Master Workflow Stages

| Stage | ID | Master Prompt Steps | Primary Domains | Purpose |
|---:|---|---|---|---|
| 1 | `stage-1-strategy` | Steps 1–2 | `product`, `landing`, `maps` | Define JTBD, audience, core loop, landing intent, and one-page system index |
| 2 | `stage-2-visual` | Step 3 | `style`, `color`, `typography`, `google-fonts`, `icons` | Lock style bible, semantic 60/30/10 light/dark tokens, fonts, and vector icons |
| 3 | `stage-3-ux` | Step 4 | `ux`, `web`, `chart` | Build WCAG 2.2 accessible layouts, forms, resilient text, native touch ergonomics, charts/maps |
| 4 | `stage-4-behavior` | Steps 5–6 | `psychology`, `tactics`, `economy`, `maps` | Design ethical behavioral loops, balanced currencies/quotas, and interaction matrices |
| 5 | `stage-5-motion-3d` | Step 7 | `gsap`, `3d`, `polish` | Choreograph purposeful motion, build realistic 3D scenes via render-look-fix loops, strip cheap AI tells |
| 6 | `stage-6-engineering` | Step 8 | `react` + 23 `--stack` catalogs | Implement version-aware framework idioms, eliminate perf bottlenecks, run pre-delivery QA |

---

## Level 1 — Skill Categories & When to Use

| Level 1 Category | CLI Flag | Level 0 Stages | Level 2 Domains | Level 2 Stacks | When to Use |
|---|---|---|---|---|---|
| **Product & Strategy** | `--category product-strategy` | Stage 1, Stage 4 | `product`, `landing`, `psychology` | — | Starting a new product/page, selecting conversion layout, checking industry anti-patterns/RTL, or structuring ethical onboarding and pricing |
| **Visual Design** | `--category visual-design` | Stage 2 | `style`, `color`, `typography`, `google-fonts`, `icons` | — | Locking one visual family, generating semantic color tokens, pairing fonts, verifying open-licensed Google Fonts, or selecting accessible SVG icons |
| **UX & Accessibility** | `--category ux-accessibility` | Stage 3 | `ux`, `web`, `chart` | — | Auditing WCAG 2.2 contrast/focus/forms/IME/reflow, mobile safe areas and touch targets, or accessible charts and web maps |
| **Motion & 3D** | `--category motion-3d` | Stage 5 | `gsap`, `3d` | `threejs` | Choreographing GSAP micro-interactions/scroll reveals, running realistic AI 3D studio loops (Three.js/Blender/Unreal/C++), or coding Three.js scenes |
| **Game Design** | `--category game-design` | Stage 1, Stage 4, Stage 5 | `tactics`, `economy`, `polish`, `maps` | — | Designing retention loops, credit/currency economies, one-page game system maps, or running a 12-trick anti-cheap-AI polish pass |
| **Engineering Stacks** | `--category engineering-stacks` | Stage 6 | `react` | All 23 stacks | Implementing UI in the detected web, 3D, mobile, or desktop framework with current version idioms and React/Next.js performance patterns |

---

## Level 2 → Level 3 Detailed Reference

### All 18 Search Domains

| Level 1 Category | Domain (`--domain`) | Rows | Data File | Level 3 Entry Groups |
|---|---|---:|---|---|
| Product & Strategy | `product` | 194 | `products.csv` | Tech & SaaS; Fintech & Banking; Healthcare & Wellness; E-commerce & Marketplace; Local Services & Hospitality; Creative, Media & Lifestyle; Emerging Tech; RTL Survivability |
| Product & Strategy | `landing` | 34 | `landing.csv` | Hero & Above-the-Fold; Social Proof & Trust; Pricing & Comparison; Product Demo & Interactive; Lead Capture & Funnels |
| Product & Strategy | `psychology` | 20 | `product-psychology-principles.csv` | Choice Architecture; Trust & Framing; Momentum & Ownership; Loss, Scarcity & Payoff |
| Visual Design | `style` | 89 (80 searchable) | `styles.csv` | General Visual Families; Mobile Styles; Official Platform Systems; Platform Materials; BI & Analytics; RTL-Compatible Styles |
| Visual Design | `color` | 194 | `colors.csv` | Semantic Surface & Brand Tokens; Light & Dark Mode Contrast Pairs; Industry Mood Palettes; Destructive & Focus Ring Roles |
| Visual Design | `typography` | 74 | `typography.csv` | Sans + Sans; Serif + Sans; Display + Sans; Serif + Serif; Mono Pairings; Editorial & Multilingual/CJK |
| Visual Design | `google-fonts` | 1,934 | `google-fonts.csv` | Sans Serif; Display; Handwriting; Serif; Monospace; Variable Axes & Subsets |
| Visual Design | `icons` | 105 | `icons.csv` | Action & Controls; Navigation & Structure; Status & Alerts; Media & Files; Commerce & Communication; Contextual A11y Semantics |
| UX & Accessibility | `ux` | 141 | `ux-guidelines.csv` | Accessibility & WCAG 2.2; Forms & Error Recovery; Layout & Resilient Text; Navigation & Interaction; Web Maps & Geo A11y; Animation & Performance |
| UX & Accessibility | `web` | 32 | `app-interface.csv` | Mobile & Native Accessibility; Touch Targets & Safe Areas; Mobile Forms; Native Navigation & Gestures; Feedback, Haptics & Performance |
| UX & Accessibility | `chart` | 25 | `charts.csv` | Trends & Time Series; Category Comparisons; Part-to-Whole; Correlation & Heatmaps; Geospatial & Funnels; Chart Accessibility & Table Fallbacks |
| Motion & 3D | `gsap` | 20 | `motion.csv` | Hover Micro-interactions; Scroll Reveal; Stagger Lists; Page Transitions; Ambient & Parallax; Loading States |
| Motion & 3D | `3d` | 12 | `realistic-3d-prompting.csv` | Studio Setup & Engine Choice (01–02); Render-Look-Fix Harness (03); Location Briefs & Subagents (04); Persistent Clock & Critic (05); Blender/Asset/Unreal/C++ Pipelines (06–09); Photoreal GI, Scale/Light & Replay Ship (10–12) |
| Game Design | `tactics` | 20 | `product-game-tactics.csv` | Core Loop & Risk; Streaks & Return Hooks; Collection & Progression; Social & Cooperative Hooks |
| Game Design | `economy` | 10 | `game-economy-mechanics.csv` | Sources & Drains; Pricing & Scarcity; Loops & Stakes |
| Game Design | `polish` | 12 | `game-polish-feel.csv` | Visual Cohesion; Tactile & Audio Feel; Onboarding, Scope & Playtest Validation |
| Game Design | `maps` | 19 | `game-design-maps.csv` | System Indexing & Architecture; Flows, Screens & Levels; Progression & Economy Maps; Matrices & Cold-Read QA |
| Engineering Stacks | `react` | 44 | `react-performance.csv` | Async Waterfalls; Bundle Size; Rerender & Memoization; Rendering & Content Visibility; Server/Client Serialization; JS Performance |

### All 23 Technology Stacks (`--stack`)

| Ecosystem (Level 3 Group) | Stacks (`--stack <name>`) | Total Guidelines | Notes |
|---|---|---:|---|
| **Web Core & Styling** | `html-tailwind` (59), `shadcn` (68) | 127 | Default web baseline; `shadcn` supports Radix, Base UI, and React Aria queries |
| **React Ecosystem** | `react` (66), `nextjs` (60) | 126 | Pair with `--domain react` for perf waterfalls and RSC serialization |
| **Vue Ecosystem** | `vue` (49), `nuxtjs` (67), `nuxt-ui` (92) | 208 | Version-aware Vue 3 / Nuxt 4 / Nuxt UI 4 idioms |
| **Other Web Frameworks** | `svelte` (55), `astro` (53), `angular` (50), `laravel` (50) | 208 | Current majors (Svelte 5, Astro 7, Angular 22, Laravel 13) + explicit legacy queries |
| **3D & WebGL/WebGPU** | `threejs` (53) | 53 | Cross-listed under **Motion & 3D**; pair with `--domain 3d` for prompting & render loops |
| **Mobile Native & Cross-Platform** | `swiftui` (50), `jetpack-compose` (52), `react-native` (51), `flutter` (52) | 205 | Pair with `--domain web` for 44pt/48dp touch targets and safe areas |
| **Desktop & Cross-Platform Native** | `javafx` (75), `wpf` (56), `winui` (59), `avalonia` (56), `uno` (59), `uwp` (55), `pyside6-qss` (68) | 428 | `uwp` is legacy-only (routes new-app queries to WinUI 3 / Windows App SDK) |

### Companion Sub-Skills in `.claude/skills/`

Beyond the core `ui-ux-pro-max` orchestrator skill (which hosts the 18 domains and 23 stacks above), the repository bundles 6 specialized sub-skills installed alongside it by `uipro init`:

- `ui-styling` → maps to **Visual Design** & **Engineering Stacks** (`shadcn/ui`, Tailwind CSS, dark mode, canvas visuals)
- `design-system` → maps to **Visual Design** (3-layer token architecture, CSS variables, component specs)
- `brand` → maps to **Product & Strategy** & **Visual Design** (brand voice, identity, style compliance)
- `banner-design` → maps to **Visual Design** (marketing heroes, social/display/print banners)
- `slides` → maps to **Product & Strategy** & **Visual Design** (HTML + Chart.js pitch decks)
- `design` → cross-cutting creative generation (logos, CIP mockups, SVG icons, social assets)

## Community keyword index

| Keyword cluster | Level 1 category | Domains |
|---|---|---|
| AAA game graphics upgrade, "plastic"/"nhựa" look, lack of depth, Three.js / Unity / Godot visuals | `motion-3d`, `game-design` | `3d`, `polish` |

Source: Facebook group *Vibe Code kiếm cơm* — "[Share] File Prompt nâng cấp đồ họa game AI lên chuẩn AAA" ([post](https://www.facebook.com/groups/1385451906420187/posts/1725365999095441/)).
