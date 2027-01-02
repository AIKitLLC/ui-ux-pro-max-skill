# Red Team Review Style

How to run an adversarial review of a product, a catalog, or a body of work —
and how to write it so the result is a decision, not an opinion.

This is a reusable review discipline, not a report template for one project.
Any review run under this style must be re-runnable: same evidence in,
same verdict out.

---

## 1. Core principles

1. **Name is contract, text is evidence, everything else is noise.**
   A feature is what its name claims. A report is evidence of what it
   measured — and of nothing else. Anything not backed by a measurement,
   a test name, a file, a commit, or a recorded outcome is *unverified*,
   and unverified counts as zero.

2. **Score outcomes that happened, never infrastructure that was installed.**
   "Snippet deployed to 88/88 pages" is an input. "Events recorded" is an
   outcome. Installed, packaged, ready, and in-progress earn **no** points.
   The single most common scoring fraud in self-reviews is paying points
   for plumbing.

3. **The verdict is deterministic and machine-readable.**
   Every scored item ends in exactly one of `pass | warn | block`
   (Section 2). No LLM judge, no prose verdicts, no "mostly fine".
   The reviewer may draft; the verdict follows the evidence rules below.

4. **Every claim maps to evidence, or it is marked unverified.**
   Numbers come from a live check, a file, a count, or a run — never from
   a previous report's summary of a summary. When a count is a heuristic
   (regex, static scan), say so and state which stronger check would
   override it.

5. **Determinism.** Pin versions, SHAs, dates, and counting methods, so a
   second reviewer re-running the review gets the same numbers.

## 2. The verdict scale

| Verdict | Meaning | Use when |
|---|---|---|
| `pass` | The claim is true **and** proven by outcome evidence | Measured result meets the stated bar; no core criterion in the item is "no data" |
| `warn` | Partially true, or true by a weaker standard than claimed | Progress is real but below the claim; some criteria measured, some not; risks are named and bounded |
| `block` | The claim is false, unproven at its core, or the evidence contradicts it | A core criterion has zero outcome evidence; the standard being met was set by the claimant themselves; the headline feature does not work on the majority of the surface it claims to cover |

Hard rules:

- **An item with a core criterion at "no data" cannot `pass`**, no matter
  how high its numeric score. A self-review that passes such an item has
  broken its own rules — call that out by name.
- **Meeting a self-invented standard is not a result.** If the bar was set
  by the same team being reviewed ("has X or Y or Z counts as done") and
  was never validated against a user or a market, the ceiling is `warn`,
  and usually `block` for the claim as worded.
- Scores are /100 per item, weighted where a rubric already exists.
  Always publish the **delta** against the most recent self-score.

## 3. Re-scoring a self-score

Self-scores drift generous in predictable places. Hunt these first:

1. **Intent scored as system.** Points given for something deployed but
   never observed working (analytics that recorded 0 events, a pipeline
   that never ran). Re-score to the value of what it has *done*: usually
   near zero.
2. **"Theoretically possible" scored as evidence.** "The page is public,
   so it could have visitors" is not a visitor. Unverified = 0.
3. **Checklist quality scored as user reaction.** Hook quality, fun,
   clarity, feel — these are claims about strangers. With zero strangers
   measured, cap them (a working ceiling is 40/100) and say why.
4. **Self-set standards scored as achievement.** "87/87 meet our 30-day
   standard" where the standard was defined to be meetable by the thing
   already built. Re-score against the outcome the standard was *for*
   (e.g. measured D1 retention), not against the definition.
5. **Cost decisions scored too lightly.** A ×4 file-size increase, a
   migration, a rewrite — weigh it against the audience that actually
   exists today, not the audience hoped for.
6. **Averages hiding zeros.** A strong axis average that contains a core
   criterion at zero is a `warn` at best. Publish the zero.

For each downgraded item, the review must name: the item, the self-score,
the red-team score, and the one-line evidence reason. No silent edits.

## 4. Standard lines of attack

Run these against any body of work before inventing new ones. Each attack
must land on specific evidence or be dropped.

1. **Asset or exercise?** Apply the minimum asset test: does this thing
   produce measured value for someone other than its maker? Count outcomes
   (users, plays, revenue, citations) — not units produced. A production
   line optimised for output cadence produces exercises on schedule.
2. **Instrumentation blind spots.** Find where the measurement layer
   cannot see the thing it claims to measure (e.g. a score-reading layer
   that reads the DOM while half the product draws its score on canvas).
   Quantify the blind share. A flagship feature dead on >50% of the
   surface is a `block`, not a footnote.
3. **Economy with zero real transactions.** Any faucet/sink "balance" that
   no real user has ever flowed through is algebra, not balance. Check for
   degenerate strategies computable from the published numbers themselves
   (e.g. a daily claim cap equal to a perfect-run faucet cap makes
   claim-and-bounce the optimal strategy). Check whether headline effort
   curves ("~10 days to the top item") silently assume the instrumented
   half of the surface.
4. **Motion vs. outcome.** Count the period's outputs (commits, lines
   inserted, markers on pages, review rounds) and its outcomes (new users,
   recorded sessions, listings, playtests) side by side. Then find the
   period's most valuable discovery and ask whether it was found by the
   process or *by accident* — an accidental find on a core flow is
   evidence the flow was never systematically exercised.
5. **Fake verification.** Distinguish syntax checking from running the
   thing. `node --check` passing is not a game running; HTTP 200 is not a
   flow completing. If the core flow (start → use → finish) has never been
   run end-to-end by a harness or a human other than the author, say:
   *unverified at runtime*, and treat every downstream quality claim as
   capped.
6. **Claims exceeding evidence.** Diff the marketing sentence against the
   mechanism. "Revive" that restarts and re-adds a score is accounting.
   "Cosmetic" the player cannot see during play is invisible. An
   append-only layer that changes 0 lines of gameplay cannot, by its own
   proud definition, add gameplay depth.
7. **The next project inherits the definition of "done".** Whatever is
   currently being built will repeat the current disease at the exact
   point where the pipeline declares completion. If no gate in the
   pipeline is named "a stranger used it and came back", the new thing is
   the old thing with a bigger scope.

## 5. Mandatory output format

A red team review is not complete without all six parts, in this order:

1. **Headline table.** Total score (self vs. red team, with delta) and a
   single overall verdict. Conclusion first, detail after.
2. **The attacks.** Numbered, each with a one-line verdict of its own.
   Every attack cites its evidence inline (counts, files, lines, dates).
3. **Re-score tables.** Per axis/criterion: self-score, red-team score,
   delta, verdict, one cold line of reason. Include the weakest sub-axes
   separately — that is where the truth usually lives.
4. **Improvement list, weakest first, each with a GATE.** Every item
   states: the problem → the evidence → the concrete fix → the
   **measurable gate** that proves it is done (a number, a threshold, a
   deadline). Order is binding: a later item is meaningless if an earlier
   gate has not passed, and the review must say so.
5. **Stop-doing list.** Work that consumes effort and produces no outcome
   gets named and stopped, with the reason. "Report only activated +
   measured states as progress" is a standing entry.
6. **Owner-pending verdicts.** For each item waiting on the owner, rule:
   **real bottleneck** or **excuse** — and if excuse, name which future
   barrier is being used to cover a present barrier-free action.

## 6. Voice

- Straight and cold. Short sentences. Conclusion first.
- **Every criticism carries its evidence in the same sentence or the one
  after it.** Generic criticism ("quality is low", "needs more polish")
  is banned — if you cannot point at the count, the file, or the missing
  measurement, delete the sentence.
- No softening for effort. Work is not outcome; sympathy is not a score.
- No cruelty either: attack claims, numbers, and processes — never people.
- End with one sentence that names the single missing thing. If the
  review cannot be summarised in one such sentence, it is not finished.

---

## Appendix A — Blank template

```markdown
# RED TEAM REVIEW — <subject> — <date>

Mode: adversarial review. Every claim maps to evidence; unverified = 0.
Verdicts: pass | warn | block.

| Item | Self-score | RED TEAM | Verdict |
|---|---|---|---|
| **Total** | /100 | **/100** | |

Delta: <n>. The whole delta lives in one principle: <principle>.

## 1. Attacks
### Attack 1 — <question the work least wants asked> → <answer>. Verdict: <v>
- Evidence: <count / file / line / date>
- Consequence: <what this makes false>

## 2. Re-score
| Axis | Weight | Self | RED TEAM | Δ | Verdict | One-line reason |
|---|---|---|---|---|---|---|

## 3. Improvements — weakest first, each with a GATE
### Item 1 — <fix>
- Problem: / Evidence: / Fix:
- **GATE:** <number + threshold + deadline>

## 4. Stop-doing list
1. <work> — <why it produces no outcome>

## 5. Owner-pending: bottleneck or excuse?
| Waiting item | Verdict | Reason |
|---|---|---|

**Closing line:** <the single missing thing>.
```

## Appendix B — Worked example (illustration only)

A self-review scored a 87-game web catalog **59/100 (warn)** after a day of
upgrades. The red team re-score was **43/100 (block)**, delta −16, under
one principle: *the self-score paid for infrastructure installed; the red
team pays only for outcomes that happened* — after 91 days the catalog had
0 measured plays, 0 votes, 0 recorded outside players, 0 portal listings,
0 real-user playtests.

Three of the attacks, compressed:

- The flagship loop layer read scores from the DOM, but 45 of 86 games
  draw scores on canvas — its headline feature never appeared on 52% of
  the catalog (Attack: instrumentation blind spots).
- The coin economy's daily claim cap (100/day) equalled the faucet cap of
  one perfect run, making claim-and-bounce the optimal strategy by the
  published numbers themselves; real transactions through the economy: 0
  (Attack: economy with zero real transactions).
- The day produced ~10 commits and 12,900 inserted lines and three
  scoring rounds; outcomes produced: 0. The day's one real discovery — a
  game-over crash — was found by accident, proving no game had ever been
  run to its game-over screen by a harness (Attacks: motion vs. outcome,
  fake verification).

The improvement list opened with the cheapest real bottleneck (activate
the already-deployed analytics; gate: ≥1 non-owner session within 7 days,
or feature work freezes), and the stop-doing list banned further
static-proxy re-scoring and any v3 of the bolt-on layer. Closing line of
that review: *"This catalog does not lack work — it lacks one recorded
player; until that number is not zero, every point above 43 is a point
awarded to itself."*

This example is an illustration of the style. The full review it
summarises is not part of this document and its numbers must not be
reused as benchmarks for other subjects.
