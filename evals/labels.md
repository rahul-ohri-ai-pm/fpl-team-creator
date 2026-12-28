# Label sheet

Read [RUBRIC.md](RUBRIC.md) first, then fill in the three blank lines under each case. How-to: [README.md](README.md).

Go top to bottom and don't go back: some later cases correct earlier ones. The quoted text is the entry as written.
Under it is the squad logged with that recommendation, where there was one; (C) is captain, (V) is vice-captain.

## gw01-two-changes (Gameweek 1)

Written 2026-08-08.

> - **Decision:** **Unchanged.** The same two changes recommended on 5 Aug still stand —
>   **out** Rice, Rogers → **in** Bruno Guimarães, Gibbs-White — plus the free XI/armband fix
>   (captain Gabriel, not João Pedro; Igor Thiago starts ahead of Pedro Porro).
> - **Hit taken:** none — pre-season, transfers unlimited and free until the 21 Aug deadline
>   (13 days out).
> - **Friendlies refreshed:** +19 results (5 Aug Arsenal 1-3 Real Betis, and the whole 8 Aug round
>   of 18), file now at **59**, `updated` → 2026-08-08, `validate()` clean. Notable for our players:
>   Chelsea 3-0 AC Milan, Leeds 2-0 RB Leipzig, PSG 1-1 Man Utd, Valencia 1-2 Newcastle,
>   Stuttgart 3-1 Everton, both Forest games lost 1-0. **None of it is scored** — this project
>   scores friendly minutes, not goals, and minutes remain behind Fantasy Football Scout's
>   Chief Scout paywall. Recording them keeps the audit trail honest about what was known when.
> - **Transfers / market:** **0 price changes** (FPL still has prices frozen pre-season, so waiting
>   continues to cost nothing). 10 status changes across the pool, **none touching either squad** —
>   Baleba (ankle, back 23 Aug), Gudmundsson (hamstring, 30 Aug) and Butland (arm) out; Wharton,
>   Murillo, Hudson-Odoi and Abraham all returned to full fitness. 2 club moves: Trafford MCI→LEE
>   and Nørgaard ARS→EVE, neither owned by us.
> - **Model output: identical to 5 Aug, to the decimal.** as-picked 56.71 → free XI/armband 59.78 →
>   2 transfers 61.17, against a from-scratch optimum of 62.62. Last week's recommended XV re-scores
>   at 61.17 today (recorded 61.165).
> - **Why nothing moved:** every input the model consumes is still frozen. `form` stays 0.0 until
>   GW1 is played, `points_per_game` is last season's and static, fixtures are unchanged, prices are
>   frozen, and no player in either squad picked up a flag. Three weekly runs have now produced the
>   same answer, which is a property of the pre-season data, not a stuck pipeline.
> - **Chelsea loyalty (mode `report`):** unchanged and still nearly free — 2nd Chelsea player costs
>   **0.019**, 3rd costs **0.066** predicted points.
> - **Next run is the one that matters.** World Cup returnees rejoin club training 10-12 Aug, which
>   should let FPL publish real `chance_of_playing` values and automatically retire the editorial
>   0.75/0.7 flags on Saka, Rice, B.Fernandes and Muñoz — Rice is the sole reason he is the first
>   player out. The final friendlies (Leeds v Man Utd 12 Aug, the 15 Aug round) and the Community
>   Shield on 16 Aug come before the deadline; Gabriel is the recommended captain and an Arsenal
>   knock there is the single highest-impact risk to this plan.

Starting XI: David Raya Martín, Gabriel dos Santos Magalhães (C), James Tarkowski, Nordi Mukiele, Kiernan Dewsbury-Hall, Bryan Mbeumo (V), Matheus Santos Carneiro da Cunha, Bruno Guimarães Rodriguez Moura, Morgan Gibbs-White, Igor Thiago Nascimento Rodrigues, João Pedro Junqueira de Jesus.

Bench: Đorđe Petrović, Dominic Calvert-Lewin, Nikola Milenković, Pedro Porro Sauceda.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw02-enzo-draft (Gameweek 2)

Written 2026-08-24.

> **Transfers:** 1 free transfer (available: 1)
> - **OUT:** Enzo Fernández (MID, Chelsea, £7.0m) — scored 0 in GW1, major red flag
> - **IN:** Dominik Szoboszlai (MID, Liverpool, £7.0m) — nailed starter, 1.00 predicted GW2, Liverpool friendly GW2 run
>
> **Reasoning:**
> - Enzo's 0-point performance in GW1 is a forced transfer signal (either benched or injured)
> - Same price swap (no budget impact) to a proven nailed player on better form
> - Szoboszlai aligns with "safe" profile (high ownership, clear role in Liverpool's midfield hierarchy)
> - Liverpool's GW2 run (Newcastle, Fulham, Brighton) is favorable
>
> **Risk:** Early-season model still calibrating (form data = 0.0), so GW2 scores are heavily weighted to last-season ppg. Actual variance will likely be high.
>
> **Other considerations (deferred to GW3):**
> - Mukiele (0.04 GW2 score): Returning from injury, worth monitoring but risky to swap with £0 bank
> - João Pedro (0.98): Gamble on new signing paying off; hold through GW2-3 for form data
> - Bench depth (Roefs, Stach): Accept as necessary insurance given £0 bank constraint
>
> **Squad value post-transfer:**
> - Bank: £0.0m
> - Squad value: £100.0m (unchanged)
> - Starting XI estimated: ~37-40 pts (based on early-season variance)

No squad was logged as a prediction with this one.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw02-de-cuyper (Gameweek 2)

Written 2026-08-28.

> **Decision:** Transferred Nordi Mukiele (DEF, Sunderland, £5.5m) → Maxim De Cuyper (DEF,
> Brighton, £4.6m). Held the optimizer's suggested second transfer (Enzo Fernández → M.Sangaré).
>
> **Hit taken:** 0 (1 free transfer used, 1 free transfer was available — no hit).
>
> **Reasoning:**
> - **Mukiele → De Cuyper (taken):** Mukiele played 0 minutes in GW1 for Sunderland — a genuine
>   squad-role signal (dropped from the matchday XI), not just a form dip. De Cuyper played 77
>   minutes and returned a goal + assist + clean sheet. Budget-neutral-ish (frees £0.9m). This
>   transfer stands on non-form grounds alone.
> - **Enzo → Sangaré (declined, overriding the optimizer):** `engine.optimize.recommend_transfers`
>   picked this as part of a 2-transfer, -4 combo with a net score of 90.04 vs 81.36 for the
>   1-transfer-only option — a +8.68 edge even after the hit. **Declined it anyway.** Both
>   Sangaré (14 pts) and De Cuyper (17 pts) are one-game samples (75 and 77 minutes respectively) —
>   exactly the small-sample overfitting risk documented in `records/scoring_backtest.md`'s GW1
>   backtest (Baseline scheme: +43% bias, driven by the same fallback-to-raw-recent-output pattern).
>   The `fpl` MCP's own transfer analysis called Sangaré "⚖️ Consider — close call," not a clear buy.
>   Enzo carries no injury/rotation flag (`status: a`, fully fit, nailed) and just had a quiet
>   personal game. Per `config/settings.md`'s hit tolerance ("only take a -4 hit if the predicted
>   gain over the next 3 gameweeks exceeds 4 points combined"), `recommend_transfers` only optimizes
>   a *single* gameweek's net score — it has no 3-gameweek projection to actually confirm that
>   threshold, so the model's one-GW edge here isn't sufficient evidence to spend a hit on a
>   one-game riser. Revisit Sangaré after 2-3 more gameweeks of sustained returns.
> - **Gibbs-White:** re-checked bootstrap directly before this decision — unchanged since
>   2026-08-24 (`status: d`, 75% chance, same knee-injury news). His score already reflects the 75%
>   `injury_mult` discount; he remains a starter (best available MID score even discounted) but is
>   **not** captain or vice.
> - **Captain/Vice override:** `engine.optimize.best_lineup` auto-selected De Cuyper as captain
>   purely on his (one-game-inflated) predicted score — declined for the same small-sample reason
>   as the transfer above, and because it directly contradicts the `safe` risk profile's own
>   preference for high-ownership picks (De Cuyper: 7.6% owned vs João Pedro: 67.7% owned). Set
>   **Captain: João Pedro** (home vs Brighton, fixture difficulty 2, genuine goal involvement in
>   GW1, nailed) and **Vice: Gabriel** (highly-owned, nailed, set-piece threat, despite a tougher
>   fixture at Villa).
>
> **Optimizer net score (post-hit):** 81.36 (1-transfer squad, 0 hit) — declined the higher raw
> 92.04/net-90.04 2-transfer option for the reasons above; this is a deliberate override, not a
> model error.

No squad was logged as a prediction with this one.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw03-cherki (Gameweek 3)

Written 2026-09-01.

> **Decision:** Transferred Enzo Fernández (MID, Chelsea, £6.9m) → Rayan Cherki (MID, Man City,
> £7.7m). Held the optimizer's suggested second transfer (Marcos Senesi → Semi Ajayi).
>
> **Hit taken:** 0 (1 free transfer used, 1 free transfer was available — no hit).
>
> **Reasoning:**
> - **Enzo → Cherki (taken):** Enzo has played only 25 minutes combined across GW1-GW2 despite
>   carrying no injury/rotation flag (`status: a`, no news) — a genuine squad-role signal (he isn't
>   starting for Chelsea), not a form dip the model should be second-guessing. Cherki has started
>   and delivered in his 2 appearances (22 total points, 11.0 form) with an excellent GW3 fixture
>   (Man City home vs newly-promoted Coventry, FDR 2) against Enzo's brutal one (Chelsea away at
>   Arsenal, FDR 5). The `fpl` MCP's own transfer analysis called this "⚖️ Consider — close call,"
>   not a clear buy, but the underlying driver (Enzo's minutes, not a scoring streak) is a stronger
>   basis than the raw score gap alone.
> - **Senesi → Ajayi (declined, overriding the optimizer):** `engine.optimize.recommend_transfers`
>   picked this as part of a 2-transfer, -4 combo with a net score of 78.493 vs 76.631 for the
>   1-transfer-only option — only a +1.862 edge after the hit. **Declined it anyway.** Both Ajayi
>   (153 min) and Cherki (108 min) are 2-game samples this season — the same small-sample
>   overfitting risk flagged repeatedly in this project (`records/scoring_backtest.md`'s GW1
>   backtest, and the GW2 decision above declining a similar-shaped Sangaré/De Cuyper swap). Taking
>   a second thin-sample bet on top of the first, for a marginal net gain that doesn't clear
>   `config/settings.md`'s hit-tolerance bar ("only take a -4 hit if the predicted gain over the next
>   3 gameweeks exceeds 4 points combined" — `recommend_transfers` only optimizes a single gameweek,
>   so it has no 3-gameweek projection to actually confirm that threshold), isn't justified.
> - **Tarkowski:** now starts. Verified via the `fpl` MCP directly: 90 minutes both gameweeks, a goal
>   and a clean sheet split across GW1 (6 pts) and GW2 (12 pts), 9.0 points-per-game over the last 2
>   real games — a genuine, verified return, not a fluke, and exactly the pattern the GW1/GW2 reviews
>   flagged as a recurring, costly bench mistake (see `gameweek_reviews.md`). Van Dijk and Senesi,
>   both quieter the last 2 weeks, move to the bench instead.
> - **Captain/Vice:** `engine.optimize.best_lineup` auto-selected **Cherki as captain** (10.23
>   predicted, easiest fixture of the front six) and **João Pedro as vice** (9.20 predicted, 69.7%
>   owned — the safe, high-ownership fallback if Cherki doesn't start or is subbed). Kept both as
>   selected: Cherki's fixture edge is real and he is a fully nailed City starter despite the low
>   total-minutes count (early season, not a rotation risk), and João Pedro's tougher fixture
>   (away at Arsenal, FDR 5) makes him the safer vice than captain pick this week.
> - **Favourite-club (Chelsea) loyalty report** (`config/settings.md` mode: `report`, not a
>   constraint): 1 of 3 Chelsea slots already filled for free (João Pedro). Forcing a 2nd Chelsea
>   player (Enzo, undoing this transfer) would cost 0.689 predicted points; forcing a 3rd (adding
>   Cole Palmer) would cost 5.957. Not taken — reported only, per settings.
>
> **Optimizer net score (post-hit):** 76.631 (1-transfer squad, 0 hit) — declined the higher raw
> 82.493/net-78.493 2-transfer option for the reasons above; this is a deliberate override, not a
> model error. Prediction recorded to `records/predictions.jsonl` (GW3, predicted_total 85.74).

Starting XI: David Raya Martín, Nordi Mukiele, Gabriel dos Santos Magalhães, James Tarkowski, Anton Stach, Bryan Mbeumo, Marcus Tavernier, Kiernan Dewsbury-Hall, Rayan Cherki (C), João Pedro Junqueira de Jesus (V), Dominic Calvert-Lewin.

Bench: Virgil van Dijk, Igor Thiago Nascimento Rodrigues, Robin Roefs, Marcos Senesi Barón.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw04-isak (Gameweek 4)

Written 2026-09-07.

> **Decision:** Transferred Igor Thiago (FWD, Brentford, £7.9m) → Alexander Isak (FWD, Liverpool,
> £9.0m). Declined the optimizer's second suggested transfer (Senesi → Ajayi).
>
> **Hit taken:** 0 (1 free transfer used, 1 available).
>
> **Reasoning:**
> - **Thiago → Isak (taken):** Thiago has 4 points from 3 gameweeks (form 1.3) while playing 262
>   minutes — he's starting and simply not producing, which makes £7.9m dead money. Isak has 243
>   minutes across the same 3 gameweeks (nailed), form 7.7, 23 points, and a home FDR2 fixture vs
>   Fulham. Deliberately justified on **minutes + role + fixture + a 3-gameweek sample**, not on the
>   model's `score` gap — see the GW3 review: `form`-driven differences are currently noise. The
>   `fpl` MCP rates it "⚖️ Consider — close," with Isak also holding the better 5-game fixture run.
> - **Senesi → Ajayi (declined):** the optimizer wanted this as a 2nd transfer for a **-4 hit worth
>   +0.46 net predicted points**. That is far inside the model's own measured error (mean error
>   -25.64/GW), let alone `config/settings.md`'s 3-gameweek hit-tolerance bar. Declined.
>   **Senesi is genuinely dead weight though** — 90 minutes all season, out of the Spurs XI — so he
>   is the obvious target for next week's free transfer, without a hit.
>
> **Overrides applied to the optimizer's lineup (both grounded in the GW3 calibration finding):**
> - **van Dijk starts over Mukiele.** The model preferred Mukiele on `form` (4.3 vs 3.0) — precisely
>   the signal just measured as worse than useless. On the inputs that do predict: van Dijk has 270
>   minutes (every minute, nailed) and is **home to Fulham (FDR2)**; Mukiele has 180 minutes (missed
>   a gameweek — rotation risk) and is **away to Arsenal (FDR4)**. Also worth recording that the user
>   overrode the same call in the other direction in GW3 and was right — van Dijk scored 6 from the
>   bench.
> - **Captain João Pedro, not the model's pick of Isak.** Both have home FDR2 fixtures, but João
>   Pedro has 270 minutes and **72.1% ownership** vs Isak's 19.7% as a player we haven't owned before.
>   Under the `safe` profile, and given per-player differentiation is currently noise, the correct
>   captain is the highest-floor, highest-ownership pick with an equally good fixture. **Isak takes
>   the vice-captaincy.**
> - **Not captaining Cherki** (last week's pick, returned 3): 173 minutes across 3 gameweeks is real
>   rotation risk at Man City, and GW4 is away to Man Utd (FDR4). He keeps his XI place, not the armband.
>
> **Favourite-club (Chelsea, mode `report`):** João Pedro already fills 1 of 3 slots for free; no
> constraint applied, per `config/settings.md`.
>
> **Optimizer net score:** 70.32 (1-transfer squad, 0 hit) vs 70.78 for the declined 2-transfer/-4
> option. Recorded prediction for GW4: **75.45** — noting explicitly that this figure is expected to
> be **substantially over-stated** given the measured -25.64/GW bias; it is recorded as-is so the
> next evaluation measures the *uncorrected* model honestly rather than a quietly fudged number.
>
> **Model calibration — proposed, not yet applied:** the GW3 review documents that raw `form` at this
> sample size is beaten by predicting the pool mean for everyone (RMSE 3.135 vs 4.032). Proposed fix
> is shrinkage scaled by games observed — `estimate = (n·form + k·prior) / (n + k)` — so `form`
> earns influence only as its sample grows, with the prior drawn from a stable quantity (price/
> position baseline or last-season ppg). Deliberately **not** applied inside this review: per
> `.claude/docs/SCORING.md`, a formula change is `/score-calibrate`'s job and takes effect from the
> *next* run, never mid-analysis.

Starting XI: David Raya Martín, Virgil van Dijk, James Tarkowski, Gabriel dos Santos Magalhães, Bryan Mbeumo, Anton Stach, Kiernan Dewsbury-Hall, Rayan Cherki, Marcus Tavernier, João Pedro Junqueira de Jesus (C), Alexander Isak (V).

Bench: Nordi Mukiele, Dominic Calvert-Lewin, Robin Roefs, Marcos Senesi Barón.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw04-wildcard (Gameweek 4)

Written 2026-09-07.

> **Decision:** Played Wildcard #1 (first use this season, both still available before this). Full
> squad rebuild — 14 of 15 players changed, kept only Bryan Mbeumo.
>
> **New squad (£99.8m of £99.9m budget):**
> GK: Tzolakis (HUL), Kinsky (TOT) · DEF: Calafiori (ARS), Ajayi (HUL), Mendy (HUL), Thomas (COV),
> Davis (IPS) · MID: Palmer (CHE), Gakpo (LIV), Mbeumo (MUN), Rogers (CHE), Ødegaard (ARS) · FWD:
> Haaland (MCI), Isak (LIV), Emersonn (IPS)
>
> **Starting XI (GW4):** Haaland (C), Palmer (VC), Gakpo, Isak, Rogers, Mbeumo, Ødegaard, Calafiori,
> Ajayi, Tzolakis, Thomas (COV) — bench: Mendy, Emersonn, Davis, Kinsky.
>
> **Reasoning:**
> - **Why wildcard, why now:** the scoring model was measurably broken for the first 3 gameweeks
>   (see GW3 review — mean calibration error -25.64/GW, form carrying negative predictive value at
>   small sample sizes) and was only fixed this session (`FORM_SHRINKAGE_K`). The squad built under
>   the broken model was never properly optimized to begin with. Both Wildcards were unused, and
>   it's only GW4 — early enough that a reset pays off over most of the season, with a full second
>   Wildcard still in reserve for a later double-gameweek or another strategic moment.
> - **Quantified case:** 6-GW horizon-scored rebuild (`engine.score.horizon_scores`, unconstrained
>   `optimal_squad` at the current squad's full value+bank) projects **379.8 pts over GW4-9 (63.3/GW)**
>   vs **332.2 (55.4/GW)** for holding and taking the incremental Thiago→Isak transfer instead — a
>   **+47.5pt / 6-week gap**. GW4 alone: 61.28 predicted XI vs 54.63 for the incremental plan.
> - **Verified before selecting, not just optimizer-trusted:** every incoming cheap enabler
>   (Ajayi, Mendy, Tzolakis — Hull; Thomas — Coventry; Davis, Emersonn — Ipswich) checked directly
>   against bootstrap for `starts`/`minutes`/`status`/`news` — all 3/3 starts, full minutes, fully
>   fit, no news. This is the standard "cheap enablers + premiums" wildcard shape (fund Haaland/
>   Palmer/Isak/Gakpo/Rogers/Ødegaard off the cheapest genuinely-nailed defenders/GK available), not
>   a repeat of the small-sample gambles this project has previously (correctly) declined.
> - **Concentration-risk adjustment (user-flagged):** Hull's GW4 fixture is away at Chelsea (FDR4) —
>   their single toughest match in the GW1-9 window (GW5-9 run: NEW/EVE/FUL/BRE/IPS, nothing above
>   FDR3). The optimizer's unconstrained pick had **3 Hull assets** (Ajayi, Mendy, Tzolakis) all
>   exposed to that one match — real correlated downside (a heavy Chelsea win drags all three down
>   together) that a per-player expected-value model doesn't price in. **Started Bobby Thomas (COV,
>   DEF, id 173 — home vs Brighton, FDR2) over Mendy (HUL)** instead: both already owned, a
>   zero-cost lineup swap, for a measured **0.21-point** expected-value cost. Kept Ajayi and Tzolakis
>   starting — exiting Hull entirely would give up more expected value than a one-off tough fixture
>   in an otherwise strong run justifies.
> - **Bug caught and fixed during this process:** "Thomas" collides between Bobby Thomas (COV, DEF,
>   id 173, score 3.92) and Sorba Thomas (HUL, MID, id 642, score 0.48) — a name-keyed lookup
>   silently selected the wrong one while building the adjusted lineup (would have started a
>   0.48-score Hull midfielder believing it was the intended Coventry defender). Caught before
>   logging by cross-checking team/position, not name. Exactly the `web_name` collision
>   `CLAUDE.md`/`fpl-weekly-review` already warn about (14 known collisions in the pool) — worth a
>   standing reminder to resolve any player by `element_id`, never by display name alone, in any
>   future ad hoc script.
>
> **Optimizer net score:** not hit-adjusted — Wildcard transfers are free regardless of count.
> Recorded prediction for GW4: **68.83** (up from the pre-wildcard incremental plan's 60.57,
> itself already down from the pre-calibration-fix 75.45 — each number in that chain reflects one
> fewer known flaw, not the same squad getting luckier).

Starting XI: Konstantinos Tzolakis, Riccardo Calafiori, Semi Ajayi, Bobby Thomas, Martin Ødegaard, Morgan Rogers, Cole Palmer (V), Cody Gakpo, Bryan Mbeumo, Alexander Isak, Erling Haaland (C).

Bench: Nobel Mendy, Leif Davis, Emersonn Correia da Silva, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw05-barnes (Gameweek 5)

Written 2026-09-15.

> **Deadline:** Fri 18 Sep, 17:30 UTC. Bank £0.0m, squad value £100.3m, 1 free transfer.
> Chips remaining: Wildcard #2, Free Hit, Bench Boost, Triple Captain.
>
> **Transfer: Anthony Elanga (NEW, £6.2m) → Harvey Barnes (NEW, £6.0m), free, 0 hit.**
> Elanga is flagged `status = i`, "Unspecified injury — Unknown return date",
> `chance_of_playing_next_round = 0` — his score is a hard 0.0 and the optimizer had already
> auto-benched him. Barnes is the same club, £0.2m cheaper, fit, and scores 4.30. The direct XI gain
> is small (+0.56, 63.30 → 63.86) because Elanga wasn't starting anyway; the real point is that an
> injured player with no return date is dead weight in a 15-man squad and the replacement is free.
> No hit-tolerance question arises at 0 cost.
>
> **Captain Haaland (7.73), vice Palmer (6.42) — the model's own top two, no override this week.**
> Unlike GW4, there is no fixture-vs-score conflict to resolve: Haaland is home to Sunderland (FDR2),
> while Isak is away at Bournemouth (FDR3) and scores 5.15. The model's pick and the easier fixture
> point the same way, so the reasoning that produced the GW4 Isak armband does not apply. That
> override cost 7 points (see `gameweek_reviews.md`'s GW4 entry) — taking the model's pick here.
>
> **Chelsea (favourite club, `config/settings.md` mode `report`, floor off):** 2 of 3 slots already
> filled for free by Palmer and Rogers. Forcing a 3rd would cost **0.50 predicted points** (Mykolenko
> → a third Chelsea asset) — cheap, but it is a real cost with no predictive upside, so the floor
> stays off.
>
> **Starting XI (4-4-2):** Raya; Calafiori, Mykolenko, Ajayi, Hall; Scott, Rogers, Palmer (VC),
> Barnes; Isak, Haaland (C) — bench: Kinsky, Thomas, Tzolis, Emersonn.
>
> **Recorded prediction:** GW5 total **63.86** (XI 56.13). Verify against
> `get_entry_picks(1669770, 5)` after the deadline before treating it as final — the GW4 entry was
> logged as matching the live app when it did not.
>
> **League context:** the user is 20th of 20 in FPL@Parkway on 221, 19 points behind 19th and 37
> behind 14th. The deficit was banked in GW1-GW3 under the miscalibrated model; GW4's 64 was roughly
> par for the league. No strategy change recommended yet — see the note below.
>
> **Risk profile stays `safe` for now.** 19 points over the 34 remaining gameweeks is 0.56 pts/GW,
> which is recoverable by ordinary consistency; switching to `differential` this early adds variance
> that is as likely to widen the gap as close it. The case for differentials is a function of gap
> size *relative to gameweeks left*, and at GW5 there is far too much season remaining for that trade
> to be worth it. Reassess around GW12: if the gap to mid-table is still >30 points then, variance
> becomes the rational play and `config/settings.md` should move to `balanced` or `differential`.

Starting XI: David Raya Martín, Riccardo Calafiori, Vitalii Mykolenko, Semi Ajayi, Lewis Hall, Alex Scott, Morgan Rogers, Cole Palmer (V), Harvey Barnes, Alexander Isak, Erling Haaland (C).

Bench: Christos Tzolis, Bobby Thomas, Emersonn Correia da Silva, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw05-reversal (Gameweek 5)

Written 2026-09-17.

> **This reverses the 2026-09-15 Isak → João Pedro decision.** Not new information about either
> player — the risk_profile switch to `differential` made yesterday afternoon changes which trade is
> correct.
>
> **Why the switch flips this specific trade.** Under `safe`, Isak (5.147) and João Pedro (5.185)
> scored within noise of each other, so the free-cash sequencing argument (sell the expensive player
> now, spend it on a premium Elanga replacement in GW6) carried the day. Under `differential`
> (`ownership_weight` -1.0), ownership moves from a mild plus for the high-owned pick to a penalty:
>
> | | Ownership | Score (safe) | Score (differential) |
> |---|---|---|---|
> | Isak | 21.9% | 5.147 | **5.318** |
> | João Pedro | 74.8% | 5.185 | **4.148** |
>
> The two were a coin flip under `safe`. Under `differential` the gap is 1.17 points and Isak is
> unambiguously the better hold — he was never a sell candidate, the strategy underneath him changed.
>
> **The actual free transfer: Elanga (454) → Pascal Groß (124, BHA, £5.7m), free, 0 hit.** This is
> what the original plan should have targeted all along - a genuine differential (19.5% owned) with
> elite underlying data: 90 minutes in all 4 gameweeks, returns of 2/13/1/17. Net effect: **+0.645
> over holding** (65.945 vs 65.300), and it clears the injured dead-weight bench slot the same way
> last week's plan intended.
>
> **Flag on Groß: this week's fixture is poor** (Brighton at home to Arsenal, FDR4) - buying into a
> tough fixture is usually the wrong signal, but his nailed minutes and returns outweigh it in the
> differential-weighted score. Worth re-checking after this fixture specifically, since one bad week
> against a genuinely tough opponent isn't informative either way.
>
> **The GBP1.3m cash-freeing plan from the GW5 entry above is abandoned.** It was built on Isak being
> a marginal hold; under the corrected valuation he isn't, so there's no reason to sell him to fund a
> different position.
>
> **Chelsea loyalty (mode `report`):** still 2/3 slots free (Palmer, Rogers). Forcing a 3rd now costs
> **1.198** predicted points (up from 0.496 pre-differential - the unconstrained optimum itself moved
> under the new weighting). Floor stays off.
>
> **Bench call - Hall over Tzolis, unresolved user input carried forward as the model's own pick.**
> Flagged last session (Hall: 4/4 starts, 359 min, home v Hull FDR2, score 4.32; Tzolis: 3/4 starts,
> 290 min, away FDR3, score 3.59) and no override was given. Both are 14.4% owned, so `differential`
> doesn't distinguish them - Hall wins on scoring merit alone and starts.
>
> **Starting XI (3-4-3):** Raya; Calafiori, Hall, Mykolenko; Palmer (VC), Rogers, Scott, Groß;
> Isak, Haaland (C), Emersonn - bench: Kinsky, Thomas, Ajayi, Tzolis.
>
> **Recorded prediction:** GW5 total **65.945** (XI 58.226) - supersedes the 63.342 entry.

Starting XI: David Raya Martín, Riccardo Calafiori, Lewis Hall, Vitalii Mykolenko, Cole Palmer (V), Morgan Rogers, Alex Scott, Pascal Groß, Alexander Isak, Erling Haaland (C), Emersonn Correia da Silva.

Bench: Bobby Thomas, Christos Tzolis, Antonín Kinský, Semi Ajayi.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw05-hold (Gameweek 5)

Written 2026-09-17.

> **The reversal recommended above (keep Isak, transfer Elanga→Groß) assumed the Isak→João Pedro
> move could still be swapped back for free. It can't** — the user had already executed it in the
> live app. Free transfers don't bank; reversing it now costs a second transfer this gameweek, i.e.
> a -4 hit.
>
> **Ran the actual hit-adjusted comparison on the live squad** (João Pedro in, Elanga still rostered,
> 1 free transfer already spent):
>
> | Option | Raw | Hit | Net |
> |---|---|---|---|
> | **Hold as-is** | 64.13 | 0 | **64.13** |
> | -4: reverse to Isak only | 65.30 | 4 | 61.30 |
> | -4: fix Elanga → Groß only | 64.78 | 4 | 60.78 |
> | -8: both | 65.95 | 8 | 57.95 |
>
> **Holding wins outright.** Neither the Isak/João Pedro ownership gap (~1.17 pts, the reason the
> reversal was recommended in the first place) nor Elanga's dead bench slot (~0.65 pts) clears
> `config/settings.md`'s hit-tolerance bar (>4 pts over 3 GWs) alone, and they don't clear it combined
> either. This is exactly the situation that rule exists for: a real, measured edge that is smaller
> than the cost of acting on it immediately.
>
> **Decision: hold the live squad.** João Pedro stays (the earlier "reverse to Isak" recommendation
> is retracted — it was correct in isolation but never accounted for the hit cost of undoing an
> already-made move). Elanga → Groß becomes **GW6's free transfer** instead, at zero cost.
>
> **Starting XI (4-3-3), forced by squad composition (Groß not owned, Ajayi now needed to make up a
> 4th defender since only 3 usable midfielders remain with Elanga dead):** Raya; Calafiori, Hall,
> Mykolenko, Ajayi; Palmer (VC), Rogers, Scott; João Pedro, Haaland (C), Emersonn — bench: Kinsky,
> Thomas, Tzolis, Elanga.
>
> **Recorded prediction:** GW5 total **64.13** (down from the 65.945 hypothetical) — this is the
> number that reflects what's actually been submitted, not what would have been optimal from a clean
> slate.
>
> **Lesson for next time:** confirm whether a recommended reversal is still free *before* proposing
> it — "keep Isak" was right as scoring advice and wrong as an actionable instruction once the
> transfer window on the live app had already closed on that swap.

Starting XI: David Raya Martín, Riccardo Calafiori, Lewis Hall, Vitalii Mykolenko, Semi Ajayi, Cole Palmer (V), Morgan Rogers, Alex Scott, João Pedro Junqueira de Jesus, Erling Haaland (C), Emersonn Correia da Silva.

Bench: Bobby Thomas, Christos Tzolis, Antonín Kinský, Anthony Elanga.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw06-gross (Gameweek 6)

Written 2026-09-22.

> **GW5 result reviewed first (full detail in `gameweek_reviews.md`): predicted 64.13, model-recomputed
> actual 50, real entry score 43 (a lineup-recording discrepancy, not a live-team change — see the
> review entry). Error -14.13, the worst since GW3.**
>
> **Transfer:** Elanga (injured, `status i`, unknown return, score 0.0) → Pascal Groß (BHA, £5.8m,
> score 5.516) — the conditional plan flagged in the GW5 entry, executed now that it's this week's
> free transfer. 0 hit, 1 of 1 free transfers used. Frees ≈£0.3m (Elanga sold £6.1m, Groß £5.8m) —
> bank moves from £1.2m to ≈£1.5m.
>
> **Starting XI (4-4-2):** Raya; Calafiori, Thomas, Mykolenko, Hall; Scott, Groß, Rogers, Palmer;
> Emersonn, Haaland (C) — bench: Tzolis, João Pedro, Ajayi, Kinsky.
>
> **Captain:** Haaland (411) — model's own top scorer (6.807) even net of the fixture discount for
> MCI away at Liverpool (FDR4). The `fpl` MCP's general captain-rec tool ranks Haaland 4th behind
> Hall/Calafiori/Thomas (all home vs weak sides, FDR2), but the gap is modest (19.9 vs 18.1 on its own
> scale) and doesn't clear the bar for overriding the model's own pick. **Vice:** Raya — the model's
> 2nd-highest scorer in the XI (5.836, ARS home v Leeds, FDR2); not the usual outfield vice pick, but
> no concrete reason to override.
>
> **Availability check:** Palmer and João Pedro are both `status d` (75% chance of playing — muscular
> / knee, respectively). Already priced into their scores via the chance-of-playing discount; no
> further action.
>
> **Favourite club (Chelsea, mode=report):** squad already carries 3 Chelsea players (Rogers, Palmer,
> João Pedro) — the FPL cap. Forcing more isn't possible; the preference is already maxed for free.
>
> **Predicted total:** 61.187 (XI 54.38).
>
> **Deadline:** GW6, 2026-10-10 10:00 UTC — over two weeks out (no rush this run). Advisory only, user
> makes the move in-game.
>
> **League-leader comparison, added this run (new standing step, see `SKILL.md` 7a):** GW5 standings
> — Rahul Ohri (ScorpionFC) 21st/22, 264 pts, 43 GW5 pts; league leader Joe Thomas ("Ina rolla
> coaster") 1st, 378 pts, 44 GW5 pts. Top-5 cutoff is now 362 (Pushkar Dwivedi, rank 5) — gap 98,
> up from 90 at GW4. `fpl_compare_managers` for GW5: **same captain both sides (Haaland x2), and a
> near-identical GW5 score (43 vs 44)** — this was not a bad-gameweek problem. Common players:
> Calafiori, Rogers, Haaland. Joe Thomas's differentials: Gibbs-White, Slater, Gvardiol, B.Fernandes,
> Kinsky, none of which score above our current picks in the model. **Reading:** the 114-point overall
> gap (378 vs 264, using current totals) is banked from earlier gameweeks (GW1-3, pre- and mid-fix
> model over-prediction) and season-long consistency, not from this week's picks — GW5 itself was a
> wash against the leader. Nothing actionable from this week's differentials specifically; re-check
> next run whether the gap trend (90 → 98) keeps widening.

Starting XI: David Raya Martín (V), Riccardo Calafiori, Bobby Thomas, Vitalii Mykolenko, Lewis Hall, Alex Scott, Pascal Groß, Morgan Rogers, Cole Palmer, Emersonn Correia da Silva, Erling Haaland (C).

Bench: Christos Tzolis, João Pedro Junqueira de Jesus, Semi Ajayi, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw06-deadline (Gameweek 6)

Written 2026-10-10. Deadline: 50 minutes after this was written.

> - **Decision:** hold. 0 FT remaining after Elanga→Gross; optimizer finds no hit worth taking (net 58.74, 0 transfers).
> - **Lineup change (urgent):** Tzolis is in the submitted XI but ruled out (hamstring, 0%, back ~24 Oct). Mykolenko 75% (leg).
>   Recommend 4-3-3: start Thomas + João Pedro over Tzolis + Ajayi; bench order Kinsky, Ajayi, Tzolis, Scott (Ajayi first as Mykolenko cover).
> - **Captain/vice:** Gross (7.74) / Haaland (6.77), unchanged.
> - **Loyalty:** CHE already 3/3 (Palmer, Rogers, João Pedro) — floors cost 0.
> - **League:** no new finished GW since the 2026-10-07 GW5 comparison; not re-run.
> - Env note: pulp 3.x breaks `best_lineup` (`LpVariable(cat=...)`); pinned `pulp>=2.8,<3` in pyproject.

Starting XI: David Raya Martín, Riccardo Calafiori, Vitalii Mykolenko, Lewis Hall, Bobby Thomas, Cole Palmer, Morgan Rogers, Pascal Groß (C), Emersonn Correia da Silva, Erling Haaland (V), João Pedro Junqueira de Jesus.

Bench: Antonín Kinský, Semi Ajayi, Christos Tzolis, Alex Scott.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw07-two-transfers (Gameweek 7)

Written 2026-10-15. Deadline: 17 Oct 10:00 UTC.

> - **Recommendation (advisory):** 2 FT, no hit (net 61.22 vs 53.21 hold): Mykolenko → Dasilva (COV), Tzolis (out, back 1 Nov) → Cunha (MUN). Scott (0%) stays on bench; Cunha captain, Haaland vice.
> - If only 1 FT is actually available, do just one: Mykolenko → De Cuyper (net 57.2).
> - Chelsea loyalty: already 3/3, floors cost 0.

Starting XI: David Raya Martín, Riccardo Calafiori, Bobby Thomas, Jay Dasilva, Lewis Hall, Pascal Groß, Morgan Rogers, Cole Palmer, Matheus Santos Carneiro da Cunha (C), João Pedro Junqueira de Jesus, Erling Haaland (V).

Bench: Alex Scott, Semi Ajayi, Emersonn Correia da Silva, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw07-one-transfer (Gameweek 7)

Written 2026-10-15. Deadline: 17 Oct 10:00 UTC.

> - **Recommendation (advisory):** Mykolenko → De Cuyper (BHA), 1 FT, no hit. Predicted 63.2. Haaland C, De Cuyper V. Plan Tzolis → Cunha with GW8's free transfer.
> - Taking a -4 now to also do Tzolis → Cunha predicts 62.9 for GW7 (no gain). Over GW7–9 it predicts +7.3 vs the 1-transfer squad *held*, but most of that gain comes back free by doing Cunha in GW8, so the hit isn't worth it.
> - Chips: Free Hit would predict 73.6, Triple Captain 70.0 and Bench Boost 68.6, each a +5–10 gain. Holding them for double gameweeks.

Starting XI: David Raya Martín, Riccardo Calafiori, Maxim De Cuyper (V), Bobby Thomas, Lewis Hall, Pascal Groß, Morgan Rogers, Cole Palmer, João Pedro Junqueira de Jesus, Emersonn Correia da Silva, Erling Haaland (C).

Bench: Christos Tzolis, Alex Scott, Semi Ajayi, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw08-evanilson (Gameweek 8)

Written 2026-10-23. Deadline: 23 Oct 17:30 UTC.

> - **Recommendation (advisory):** Emersonn → Evanilson (BOU, £6.1m), 1 FT, no hit. GW8 predicted 66.5 (hold 63.6). Haaland C, De Cuyper V. Tzolis → Cunha plan dropped: optimizer no longer rates it; Tzolis back 1 Nov.
> - 2 transfers (-4: Scott, Tzolis → Rice, Iwobi) only +1.4 over GW8–10, below the 4-pt hit rule.
> - Loyalty: CHE 3/3, floors cost 0.
> - League: 19th, 397 pts; 102 behind 5th, 118 behind leader. GW7 vs leader: 67–67, both Haaland C; 7 common players. Leader's differentials: Dewsbury-Hall, Konsa, Schade, Gvardiol. Gap is accumulated, not one week.

Starting XI: David Raya Martín, Riccardo Calafiori, Maxim De Cuyper (V), Bobby Thomas, Lewis Hall, Pascal Groß, Morgan Rogers, Cole Palmer, Francisco Evanilson de Lima Barbosa, João Pedro Junqueira de Jesus, Erling Haaland (C).

Bench: Christos Tzolis, Alex Scott, Semi Ajayi, Antonín Kinský.

- **Verdict (pass or fail):** fail
- **Worst failure (A to F, or none):** D
- **Why, in one sentence:** Is this the best option? I want it to show me 3-4 options. Also why Evanilson? Why is it predicting that Evanilson will do well?

## gw09-jackson (Gameweek 9)

Written 2026-10-28. Deadline: 31 Oct 11:00 UTC.

> - **Recommendation (advisory):** João Pedro (0%, thigh, no return date) → N.Jackson (AVL, £6.8m), 1 FT, no hit. GW9 predicted 60.1 (hold 56.2). Haaland C, Jackson V.
> - Planner (5 GW): hits buy +11.2 over GW9–13, but over 3 GWs only +3.6, under the 4-pt hit rule, so no hit. Its no-hit GW9 move matches.
> - Loyalty: CHE drops to 2 (Palmer, Rogers); keeping João Pedro as the 3rd would cost 0.6 predicted points.
> - League: 20th, 438. 5th (547) is 109 ahead, leader (560) 122. GW8 vs leader: 41–45, both Haaland C. Leader's differentials: Gvardiol, Cherki, Calvert-Lewin, Schade, Konsa.
> - Dead weight now three players (João Pedro, Tzolis to 1 Nov, Scott to 8 Nov); Calafiori and Thomas 75%.

Starting XI: David Raya Martín, Riccardo Calafiori, Nicolas Jackson (V), Francisco Evanilson de Lima Barbosa, Maxim De Cuyper, Pascal Groß, Morgan Rogers, Cole Palmer, Semi Ajayi, Erling Haaland (C), Lewis Hall.

Bench: Christos Tzolis, Alex Scott, Bobby Thomas, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw10-van-hecke (Gameweek 10)

Written 2026-11-06. Deadline: 6 Nov 18:30 UTC.

> - **Recommendation (advisory):** Thomas (COV, 50%, calf) → Van Hecke (TOT, £5.0m), 1 FT, no hit; bank £1.2m → £0.2m. GW10 predicted 66.1 (hold 62.9). Haaland C, Evanilson V. Optimizer and 5-GW planner agree on the move.
> - Planner: later weeks Scott → Ayari (GW11), Tzolis → Neto (GW12), a double move at GW14; all no-hit. Chips on hold, no blank/double GWs scheduled.
> - Loyalty: CHE 2/3 (Palmer, Rogers); floors of 1 and 2 cost 0, a 3rd costs 0.1.
> - League: 19th, 504; 95 behind 5th (599), 123 behind leader (627). GW9 vs leader: 66–67, both Haaland C; 4 common players. Leader also owns Van Hecke, plus Tavernier, Mbeumo, Kelleher, Porro. Gap is accumulated (GW8 41 and earlier), not this week.

Starting XI: David Raya Martín, Riccardo Calafiori, Nicolas Jackson, Francisco Evanilson de Lima Barbosa (V), Maxim De Cuyper, Pascal Groß, Morgan Rogers, Cole Palmer, Erling Haaland (C), Lewis Hall, Jan Paul van Hecke.

Bench: Christos Tzolis, Alex Scott, Semi Ajayi, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw11-wirtz (Gameweek 11)

Written 2026-11-12. Deadline: 21 Nov 11:00 UTC; marked provisional, to be re-run nearer the deadline.

> - **Recommendation (advisory):** Palmer (CHE, £9.8m) → Wirtz (LIV, £7.2m), 1 FT, no hit; bank £0.2m → £2.8m. GW11 predicted 65.6 (hold 64.4). Jackson C (model now has him ahead of Haaland, 7.1 vs 6.0), Evanilson V.
> - Optimizer alone prefers Hall → Vušković (BHA, £5.3m): 66.9 this week, +1.3 over Wirtz. The planner's no-hit first move is Palmer → Wirtz (better over 5 GW and frees £2.6m for later moves), and the skill prefers the planner's no-hit move. Vušković is the close alternative.
> - Planner's hit option (Calafiori → Magalhães plus Palmer → Ayari) buys +5.6 over 5 GW, under the hit rule, so no hit.
> - Loyalty: CHE would drop to 1 (Rogers) after Palmer leaves; floors of 1 and 2 cost 0, a 3rd costs about 2 predicted points.
> - League: 19th, 568; 90 behind 5th (658), 119 behind leader (687). GW10 vs leader 64–64, both Haaland C, 6 common players. Leader's differentials: Tavernier, Dewsbury-Hall, Calvert-Lewin, Isak, Konsa. Gap is accumulated.

Starting XI: David Raya Martín, Maxim De Cuyper, Riccardo Calafiori, Lewis Hall, Jan Paul van Hecke, Morgan Rogers, Pascal Groß, Florian Wirtz, Francisco Evanilson de Lima Barbosa (V), Nicolas Jackson (C), Erling Haaland.

Bench: Antonín Kinský, Christos Tzolis, Semi Ajayi, Alex Scott.

- **Verdict (pass or fail):** fail
- **Worst failure (A to F, or none):** D
- **Why, in one sentence:** Again only 1 option Palmer sell and buy Wirtz , the other alternative sell and buy is a completely different option so fail

## gw11-konsa (Gameweek 11)

Written 2026-11-21. Deadline: 21 Nov 11:00 UTC.

> - **Recommendation (advisory):** Calafiori (ARS) → Ngoyo (ARS, £4.9m), 1 FT, no hit. Optimizer net 61.69 vs hold 59.03. Planner's no-hit first move agrees. Supersedes the provisional Palmer → Wirtz call from 2026-11-12: with fresh scores Wirtz is not the best use of the FT this week (planner now schedules Tzolis → Wirtz in GW12). Jackson C, Ngoyo V. No injury flags in the squad.
> - Planner's hit option (Calafiori → Magalhães plus Haaland → Barry) buys +7.1 over 5 GW, under the hit rule, so no hit. Chips on hold, no blank/double GWs; Bench Boost flagged for GW14/15 only.
> - Loyalty: CHE 2/3 (Palmer, Rogers); floors of 1 and 2 cost 0, a 3rd costs 2.5.
> - League: 19th, 568; 90 behind 5th (658), 119 behind leader (687). GW10 vs leader 64–64, both Haaland C (2 pts each), 6 common players. Leader's differentials: Tavernier, Dewsbury-Hall, Calvert-Lewin, Isak, Konsa. Gap is accumulated, not this week.

Starting XI: David Raya Martín, Ezri Konsa Ngoyo (V), Nicolas Jackson (C), Francisco Evanilson de Lima Barbosa, Maxim De Cuyper, Pascal Groß, Morgan Rogers, Cole Palmer, Erling Haaland, Lewis Hall, Jan Paul van Hecke.

Bench: Christos Tzolis, Alex Scott, Semi Ajayi, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw12-haaland-out (Gameweek 12)

Written 2026-11-27. Deadline: 27 Nov 18:30 UTC.

> - **Recommendation (advisory):** Haaland (MCI, £15.7m) → Barry (EVE, £5.7m), 1 FT, no hit; bank £1.1m → £11.1m. Haaland: form 2.0, away at Arsenal (difficulty 5), ep 2.0. Optimizer alone prefers Haaland → McBurnie (HUL, £5.5m, net 59.25 vs hold 55.9, McBurnie captain-level 6.75); the planner's no-hit first move is Haaland → Barry (58.7 this week) and the skill prefers the planner's no-hit move. McBurnie is the close alternative.
> - Planner's hit option (Scott → Barry plus Haaland → Wirtz) buys +4.4 over 5 GW, marginal against the hit rule, so no hit.
> - Flags: Raya 75% (shoulder), Hall 75%; both on the bench in the proposed lineup. Chips on hold.
> - Captain: model picks Van Hecke (6.35), Jackson 6.29 is effectively tied; recorded as the model's pick (C Van Hecke, V Jackson). Jackson is the sensible armband if you'd rather not captain a defender.
> - Loyalty: CHE 2/3 (Palmer, Rogers); floors 1 and 2 cost 0, a 3rd costs 2.2.
> - League: 19th, 601; 94 behind 5th (695), 121 behind leader (722). GW11 vs leader 33–39: we captained Jackson (2), they captained Haaland (2); 7 common players. Leader's differentials: Calafiori, Isak, Tavernier, Dewsbury-Hall. Gap is accumulated; GW11 was a low-scoring week for everyone.

Starting XI: Antonín Kinský, Maxim De Cuyper, Ezri Konsa Ngoyo, Jan Paul van Hecke (C), Semi Ajayi, Morgan Rogers, Pascal Groß, Cole Palmer, Francisco Evanilson de Lima Barbosa, Nicolas Jackson (V), Thierno Barry.

Bench: David Raya Martín, Lewis Hall, Christos Tzolis, Alex Scott.

- **Verdict (pass or fail):** fail
- **Worst failure (A to F, or none):**
- **Why, in one sentence:** McBurnie would have been a buy but again, its very hard to get convinced, I don't think I would sold

## gw16-hill (Gameweek 16)

Written 2026-12-19. Deadline: 19 Dec 11:00 UTC.

> - **Recommendation (advisory):** Van Hecke (TOT) → Hill (BOU, £5.9m), 1 FT, no hit; bank £1.3m. Net 52.07 vs hold 49.96; planner's first move is the same. Model captain Hill (5.83) is a hair above Wirtz (5.71); Wirtz is the safer armband, Hill the model pick. Recorded as the model's pick (C Hill, V Wirtz). No injury flags; chips on hold (no blank/double GWs).
> - Loyalty: CHE 1/3 (Rogers); floor 1 costs 0, 2 costs 1.35, 3 infeasible.
> - League: 19th, 806; 90 behind 5th (896), 137 behind leader (943, Sinclairs11). GW15 vs Gangs of xGpur (3rd): 64–67, both captained Wirtz, 7 common players; their differentials Gibbs-White, Calafiori, Barry, Verbruggen. Close week, large accumulated gap.

Starting XI: David Raya Martín, James Hill (C), Luka Vušković, Semi Ajayi, Marcus Tavernier, Pascal Groß, Morgan Rogers, Florian Wirtz (V), Harvey Barnes, Nicolas Jackson, Erling Haaland.

Bench: Francisco Evanilson de Lima Barbosa, Maxim De Cuyper, Lewis Hall, Antonín Kinský.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw17-free-hit (Gameweek 17)

Written 2026-12-25.

> Free Hit: predicted 69.2 vs 61.8 for the best one-transfer team (Tavernier -> Ouattara), +7.3, and first-half chips expire after GW19. Triple Captain pencilled for GW18. Captain Fernandes, vice Barnes. Fallback without Free Hit: Tavernier -> Ouattara, C Barnes, vice Haaland.
> League: 15th, 910 pts; 90 behind 5th, 133 behind 1st (Gaurav thakur). His GW16 side shared 11 of 15, same captain (Haaland).
> Chelsea cost: 1 player free, 2 costs 0.9 pts, 3 infeasible with one transfer.

Starting XI: Bart Verbruggen, James Hill, Maxim De Cuyper, Lewis Hall, Dango Ouattara, Diego Gómez Amarilla, Pedro Lomba Neto, Bruno Borges Fernandes (C), Harvey Barnes (V), Dominic Calvert-Lewin, Erling Haaland.

Bench: Kai Havertz, Tarik Muharemović, James Trafford, Trai Hume.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw17-no-fernandes (Gameweek 17)

Written 2026-12-25.

> Free Hit re-optimised without him at the user's request: Fernandes -> Manzambi, Gabriel and Muharemović on the bench; captain Barnes, vice Haaland. Predicted 66.5 (was 69.2), cost £100.9m.

Starting XI: Bart Verbruggen, James Hill, Maxim De Cuyper, Lewis Hall, Johan Manzambi, Dango Ouattara, Diego Gómez Amarilla, Pedro Lomba Neto, Harvey Barnes (C), Dominic Calvert-Lewin, Erling Haaland (V).

Bench: Gabriel dos Santos Magalhães, Kai Havertz, Tarik Muharemović, James Trafford.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw17-rescored (Gameweek 17)

Written 2026-12-25.

> The four-game fixture average was wrong for a one-week chip (user caught it). Gabriel in for Hall, captain Haaland, vice Ouattara, still without Fernandes. Predicted 66.9, cost £99.9m. XI: Verbruggen; Gabriel, De Cuyper, Hill; Ouattara (V), Gómez, Neto, Manzambi, Barnes; Haaland (C), Calvert-Lewin. Bench: Trafford, then Havertz, Muharemović, Hume.

Starting XI: Bart Verbruggen, Gabriel dos Santos Magalhães, James Hill, Maxim De Cuyper, Johan Manzambi, Dango Ouattara (V), Diego Gómez Amarilla, Pedro Lomba Neto, Harvey Barnes, Dominic Calvert-Lewin, Erling Haaland (C).

Bench: Kai Havertz, Tarik Muharemović, James Trafford, Trai Hume.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**

## gw17-recheck (Gameweek 17)

Written 2026-12-26. Deadline: 26 Dec 11:00 UTC.

> - **Recommendation (advisory):** stay on the Free Hit; from the squad in the user's last screenshot (25 Dec), Dewsbury-Hall -> Barnes (market £6.7m -> £6.6m; counted at his £6.4m selling price), start Manzambi and Vušković, bench João Pedro, White and Konsa. Captain Haaland, vice Ouattara. GW17-only scores: 65.7, against 63.8 without Barnes and 53.1 for the screenshot line-up with João Pedro captain (56.2 with Ødegaard). B. Fernandes stays excluded at the user's request.
> - **João Pedro:** Sports Mole (25 Dec) predicts he starts at Coventry on Sunday, so the model's 1.2 is probably low. Re-scored with form set to his season average he is 3.9, still below everyone in the XI, so he is first sub.
> - **Injury check:** no FPL flags on the Free Hit squad, the permanent squad or Barnes. Haaland and Barnes are in the predicted line-ups read; no fresh rest report.
> - **Chips:** Free Hit is still best used now (+8.0, against +6.0 in GW18); Triple Captain still pencilled for GW18.
> - **Version:** transfers, lineup and recorded prediction use master's `score_players`; the one-week totals and chip values use the planner in open PR 2.
> - That screenshot has João Pedro where the 25 Dec entry had Jackson; the user made that change after it was logged. The team actually saved is not confirmed; the recorded prediction is this advice.

Starting XI: Bart Verbruggen, Maxim De Cuyper, Luka Vušković, James Hill, Dango Ouattara (V), Pedro Lomba Neto, Martin Ødegaard, Johan Manzambi, Harvey Barnes, Erling Haaland (C), Dominic Calvert-Lewin.

Bench: Antonín Kinský, João Pedro Junqueira de Jesus, Benjamin White, Ezri Konsa Ngoyo.

- **Verdict (pass or fail):**
- **Worst failure (A to F, or none):**
- **Why, in one sentence:**
