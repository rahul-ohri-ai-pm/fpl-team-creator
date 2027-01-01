# Decisions Log

Append-only log of every transfer decision (including "held, no transfer") and the reasoning behind it.

<!--
Template for each new entry:

## GW{N} — {YYYY-MM-DD}

- **Decision:** {Held / Transferred X for Y / Used chip Z}
- **Hit taken:** {0 / -4 / -8}
- **Reasoning:** {form, fixtures, injury news, optimizer's predicted point delta}
- **Optimizer net score (post-hit):** {value}
-->

## Pre-season — 2026-07-29

- **Decision:** Initial squad draft (no existing GW picks to transfer from yet - season hasn't
  started). See `team_history.md` for the full squad.
- **Hit taken:** n/a
- **Reasoning:** `form` (last-30-days average) is 0 for every player right now since no PL match
  has been played in that window - so the scoring model fell back to last season's
  `points_per_game`, adjusted for upcoming fixture ease and a minutes-reliability discount (risk
  profile: safe, so ownership% gets a small positive weight). This is a weaker signal than in-season
  form and should be treated as a starting point, not a confident pick - revisit once real
  gameweek data starts coming in.
- **Bug fixed during this run:** a backup goalkeeper (90 total minutes last season, one big game)
  was initially ranked above his actual quality because the reliability discount only checked
  *this season's* games-played count, which is 0 pre-season. Fixed to fall back to a full-season
  reference (see `engine/score.py` history).
- **Optimizer net score:** 78.02 (sum of predicted scores across the 15-man squad, no hit).

## Pre-season (re-run) — 2026-07-29

- **Decision:** Redraft of the initial squad. Supersedes the earlier 2026-07-29 entry above (that
  entry stays as written — this log is append-only). Five changes vs. that draft:
  **out** Roefs, Kelleher, Van Hecke, Stach, Igor Thiago → **in** Raya, Dubravka, Mitchell,
  Semenyo, Richarlison.
- **Hit taken:** n/a — pre-season, unlimited changes until the GW1 deadline.
- **Reasoning:** the changes are almost entirely a consequence of fixing the optimizer's objective
  (see below), not of new information about the players. Correcting it freed money that had been
  parked on the bench and moved it into the XI — most visibly Semenyo (£8.5m, 202 pts and 17 goals
  last season, now at Man City) coming into midfield and Raya (£6.0m, 19 clean sheets) replacing a
  £5.0m keeper, paid for by dropping to a genuine budget bench.
- **Bug fixed during this run:** `engine/optimize.py` maximized the summed score of all 15 players.
  Only the XI scores in a normal gameweek, so this bought bench players with real budget and let
  bench upgrades justify -4 hits. Replaced with a joint squad+lineup MILP maximizing
  `XI + BENCH_WEIGHT * bench` (`BENCH_WEIGHT = 0.15`). Weight 0 was rejected: it produced four
  £4.0m players who never take the pitch, which loses points to auto-subs. `recommend_transfers`
  now scores options on that same quantity, so its net figure is comparable to the -4 hit in real
  points. Added `tests/test_optimize.py` (quotas, budget, club limit, formation legality,
  captain/vice, objective behaviour, hit thresholds) — the optimizer previously had no tests.
- **Optimizer net score:** 63.854 (XI 61.611 + 0.15 x bench 14.954), no hit. Not comparable to the
  78.02 in the entry above: that was the old all-15 sum. On the same measure this squad's XI is
  61.611 vs 60.305 for the previous draft, ~+1.3 pts/GW.
- **Caveat:** `form` is 0.0 for every player until real matches are played, so this is last
  season's points-per-game adjusted for fixture ease and minutes reliability. Treat as a starting
  point and re-run nearer 2026-08-21 — prices, transfers and pre-season injury news will all move.

## Pre-season (pre-season data layer) — 2026-07-29

- **Decision:** No squad change. The 15 in `team_history.md` from the re-run entry above still
  stands after adding pre-season data to the model.
- **Hit taken:** n/a — pre-season, unlimited changes until the GW1 deadline.
- **Reasoning / what changed in the model:** confirmed the FPL API carries *no* pre-season data by
  design — `/fixtures/` returns exactly 380 league games with the earliest kickoff on the GW1 date,
  `form` is 0.0 for all 564 players, and none of the 105 element fields reference friendlies. Added
  `data/preseason.json` + `engine/preseason.py` to carry what the API can't:
  - **Price-implied baseline.** 164 of 564 players had `points_per_game` 0 (new signings, returning
    loanees, seasons missed injured) and were scored ~0, so they could never be selected regardless
    of FPL's valuation — Rashford £7.0m, Kulusevski £6.5m, N.Jackson £6.5m among them. Now fitted
    from the live pool: ppg ~ price per position, correlation 0.73-0.83. Fitted per run so it
    recalibrates as prices drift rather than being hardcoded.
  - **Pre-season minutes** blended into reliability at weight 0.4 (blend, not replace — a handful of
    friendlies shouldn't outvote a full season). Left null for now: player-level minutes are
    paywalled behind Fantasy Football Scout's Chief Scout tier, and inventing them would corrupt
    every downstream score. Team-level friendly results (28 played) are recorded from the free
    premierleague.com listing.
  - **Availability flags** for fitness risk FPL hasn't flagged yet. The 2026 World Cup ended ~33
    days before GW1, so deep-run players may only rejoin club training around 10-12 August. Saka and
    Rice flagged at 0.75 on that basis — an editorial risk flag, not a confirmed absence, and FPL's
    own `chance_of_playing_next_round` overrides it once set. Consistent with the `safe` risk
    profile in `config/settings.md`.
- **Bug caught by a test during this run:** the pre-season minutes blend was applied *before* the
  unknown-player reliability fallback, so a player with a perfect pre-season minutes record scored
  **lower** (2.15) than an identical player with no data at all (2.90) — recording good data
  penalised the player. Reordered so the fallback lands first.
- **Effect on the squad:** none of the 164 newly-selectable players earned a place, so the price
  baseline widened the search without degrading the pick. The availability flag did bite: Rice drops
  out of contention (5.300 -> 4.056), as does Saka (5.133 -> 3.890).
- **Optimizer net score:** 63.854 (XI 61.611 + 0.15 x bench 14.954), unchanged — the squad is stable
  under the richer model, which is mild evidence for it rather than against.

## Pre-season (ownership as tiebreak + prediction tracking) — 2026-07-29

- **Decision:** Squad adjusted by three players as a direct consequence of the scoring fix below.
  **out** Szoboszlai, Muñoz, Dúbravka → **in** Stach, Senesi, Verbruggen. Captain/vice unchanged
  (Fernandes / Gabriel).
- **Hit taken:** n/a — pre-season, unlimited changes until the GW1 deadline.
- **Why the squad moved:** ownership is no longer added to `score`. It was worth up to +0.79 points
  per player, which is not a small nudge — Szoboszlai (47.3% owned) was carrying +0.71 of padding
  and ranked above Stach on 4.62 vs 4.82 of *actual* predicted points. Stripping the padding
  reversed that. Ownership now lives in a separate `tiebreak` field applied by the optimizer at
  epsilon 0.02, i.e. at most 0.02 points of influence, so it can only separate players who are
  otherwise near-identical. That is what a tiebreak should mean.
- **What this fixes beyond the squad:** the reported total is now genuinely predicted points.
  Previous runs reported 69.21 for a squad whose honest expectation was ~63.8; the gap was 4.29 of
  ownership padding plus fixture-ease gains, and it made the headline number uncomparable to
  anything the team could actually score. New predicted total: **64.50** (XI 57.64 + captain 6.87).
  Independent check: a separate optimizer run on raw last-season ppg put the *theoretical ceiling*
  for any £100m squad at 64.80, so 64.50 now lands where it should instead of above it.
- **Prediction tracking added.** `records/predictions.jsonl` (append-only, one JSON line per run)
  stores the recommended XI/bench, captain and predicted points. `engine/evaluate.py` replays a
  gameweek's real FPL points against it — applying auto-substitutions and the vice-captain armband,
  so a blanked starter isn't scored as a zero the real team never took — and reports predicted vs
  actual, per-player error, MAE and signed bias. The weekly skill now runs this *first*, before any
  recommendation, so each week's call is made in light of the last week's measured result.
- **GW1 prediction recorded:** predicted_total 64.504. First measurable entry; nothing to evaluate
  against yet since no gameweek has been played.
- **Test note:** a test caught my own arithmetic error rather than a code bug (XI total with a
  captain double). 57 tests now pass, covering the optimizer, pre-season layer and evaluation.

## Pre-season (fixture weighting + managerial change) — 2026-07-29

- **Decision:** Five changes. **out** Semenyo, Guéhi, Harry Wilson, Richarlison, Verbruggen →
  **in** Gibbs-White, Igor Thiago, Dewsbury-Hall, Ballard, Dúbravka. Captain/vice unchanged
  (Fernandes / Gabriel). Formation moves 4-5-1 → 3-5-2.
- **Hit taken:** n/a — pre-season, unlimited changes until the GW1 deadline.
- **Prompted by:** a direct question about whether the Leeds/Chelsea away openers and Man City's
  new manager were being accounted for. Answer was: venue partially, managerial change not at all.
- **Fix 1 — fixture weighting.** `fixture_ease` took a *flat* mean of the next four fixtures, so
  the imminent game carried only 25% of the weight. Leeds' away opener at Forest was being
  out-voted by their easier GW2-4 run, leaving them on a 1.025 multiplier — a net *boost* going
  into an away trip. Now decayed at 0.5 (weights ~53/27/13/7), so next gameweek dominates while
  keeping some lookahead, which matters because only ~1 free transfer a week is available.
  Effect: LEE 1.025 → 1.007, NFO 0.975 → 1.020, SUN 1.025 → 1.073.
  - Note for future runs: home/away needs no separate term. FPL's FDR already rates the two sides
    of a fixture differently (Leeds away at Forest is 3, Forest at home is 2), so venue was always
    present — it just wasn't being *weighted* onto the right gameweek. Adding an explicit
    home/away multiplier on top would double-count.
- **Fix 2 — club-level uncertainty.** Nothing in the model represented a managerial change. Enzo
  Maresca replaced Pep Guardiola at Man City on a three-year deal, ending a decade under one
  manager, so last season's minutes are a weak guide to this season's XI. Added a `clubs` section
  to `data/preseason.json` applying a club-wide availability multiplier, compounding with any
  per-player flag and applying even to players FPL rates fully fit — a fitness rating says nothing
  about whether a new manager picks someone. MCI set to 0.90.
  - **This 0.90 is a judgment call, not a measurement.** It is sized to break a tie against an
    equivalent player at a settled club without excluding a genuinely better one. It was enough to
    drop both City players: Semenyo 5.54 → 4.98, Guéhi 5.13 → 4.62.
  - **Incomplete by design:** eight clubs changed manager in summer 2026 and only Man City is
    flagged, being the one asked about. The others should be added as their pre-season XIs become
    readable, or the flag quietly advantages them.
- **Predicted GW total:** 65.08 (XI 57.89 + captain 7.19). Higher than the 64.80 "ceiling" quoted
  in the previous entry, and not a contradiction: that ceiling was computed on raw points-per-game
  with no fixture adjustment at all, whereas `ease_mult` can exceed 1.0 for a favourable run.
  The two numbers measure different things.
- **Correction to a working note made during this run:** an interim table reported Harry Wilson as
  a Brentford player scoring 1.58. That was a name-collision in throwaway analysis code — the pool
  holds three players with `web_name` "Wilson" and it matched Callum Wilson (BRE, 0 minutes).
  Harry Wilson (LEE, id 260) is the squad player. The squad selection itself was never affected;
  only that diagnostic line was wrong.

## Pre-season (position-aware opponent matchup) — 2026-07-29

- **Decision:** No squad change. The 15 in the entry above stand; predicted total still 65.08.
- **Hit taken:** n/a — pre-season.
- **What was added and why:** FDR compresses an opponent into a single integer that is identical
  for a goalkeeper and a striker. That is wrong in an obvious direction — a clean sheet depends on
  how well the opponent *attacks*, an attacking return on how badly they *defend* — and it was the
  model's crudest remaining assumption. `engine/score.py` now derives a position-aware matchup from
  FPL's own `strength_attack_*` / `strength_defence_*` fields, weighted per position
  (GK 1.0/0.0, DEF 0.7/0.3, MID 0.3/0.7, FWD 0.0/1.0 on opponent attack/defence), decayed across
  the fixture run exactly like FDR, and blended at `MATCHUP_WEIGHT = 0.5` so FDR still anchors the
  estimate and continues to carry venue.
  - Opponent venue is read as the mirror of ours: facing a side away from home uses their *away*
    attack and defence, since teams attack and defend differently by venue.
  - Strengths are min-max normalised within the league, so the code is indifferent to whether FPL
    publishes a 1-5 or a 1000-1400 scale.
- **Currently dormant, deliberately.** `strength_attack_*` and `strength_defence_*` are 0 for every
  club pre-season and `strength` is null, so `_normalized_strengths` returns None and scoring falls
  back to FDR alone. That is why the squad and the 65.08 are unchanged. The layer starts
  contributing once FPL populates the fields after real matches are played. Verified against a
  simulated in-season dataset: Leeds' four positions then draw four different multipliers
  (GK 0.997, DEF 0.983, MID 0.963, FWD 0.949) off the same fixture run — the separation FDR cannot
  express. 13 new tests cover it, including the flat-field fallback.
- **Head-to-head history was considered and rejected.** The request that prompted this was whether
  past meetings between two clubs are accounted for. They are not, and shouldn't be:
  - The FPL API carries no history at all — `/fixtures/` is current-season only, 0 fixtures with
    scores. It would need an external source and a scraper to maintain.
  - Predictive value is weak and this season is a bad case for it: both Chelsea and Man City
    changed manager (Maresca left one for the other), Leeds have moved between divisions, and
    squads have turned over. Five meetings spread across years is mostly noise.
  - FDR is already an opponent-strength rating, so H2H would largely re-express it while adding
    variance. The position-aware matchup above targets the same instinct — "the opponent should
    matter more specifically" — using first-party data and without the double-count.

## Pre-season (favourite club priced, new-signing audit) — 2026-08-02

- **Decision:** No squad change, and **no club floor switched on**. Chelsea recorded as the
  favourite club in `config/settings.md` with loyalty mode `report`, per the user's choice to see
  the price before committing to a constraint.
- **Hit taken:** n/a — pre-season.
- **What forcing Chelsea players would cost** (`optimize.loyalty_cost`, live pool, £100.0m budget,
  measured in predicted points per gameweek against the unconstrained optimum of 60.10):
  - **1 player: 0.00** — João Pedro (FWD, £7.5m, 5.13) is already picked on merit, so the floor
    binds on nothing.
  - **2 players: 0.18** — adds Robert Sánchez (GK, £5.0m, 3.22), who sits on the bench.
  - **3 players: 0.38** — Chalobah (DEF, £5.5m, 4.03) and Emegha (FWD, £5.0m, 1.08) alongside
    João Pedro; only João Pedro starts.
  - Under a tenth of a point per forced player. The intuition that supporting your club is expensive
    is wrong on this pool, and the only way to know that was to measure it. Worth revisiting after
    GW1, when `form` goes live and the gaps between players widen.
- **Implementation note:** the floor is `optimize.min_from_team`, a hard constraint next to the
  quota/budget/3-per-club rules — deliberately *not* a bonus on `score`. Adding it to `score` would
  repeat the ownership mistake of 2026-07-29: inflating the predicted total until it no longer
  matches what the squad actually banks.
- **Bug found while adding it:** `recommend_transfers` raised on the first infeasible transfer
  count. A floor of 2 against a squad holding none of the club made k=0 and k=1 infeasible and
  killed the whole search, when the correct answer was "this takes 2 transfers". Infeasible counts
  are now skipped; only an all-infeasible search raises.

### New signings: are they in the recommendation? Audited, and the answer is no.

- 164 of the 564 players in the pool have zero Premier League minutes (new signings, returning
  loanees, players who missed last season). All 164 *are* scoreable — the price-implied baseline
  added on 2026-07-29 exists precisely so they aren't invisible — and all 164 are eligible for
  selection. None of them are chosen.
- The best-scoring new arrival is **Marcus Rashford (MUN, £7.0m) at 2.29, ranked #165** in the pool.
  Every player in the recommended 15 outranks him. The next best are Palestra (CHE, 2.11),
  V. Muñoz (LIV, 1.98), Tzolis (ARS, 1.97), N. Jackson (CHE, 1.83).
- **Cause, and it's structural, not a bug.** A player with no record is scored
  `baseline_ppg(price) × ease × UNKNOWN_RELIABILITY (0.55)`. The baseline regresses them onto the
  league's price/points line — average for their cost by construction, never exceptional — and the
  0.55 then removes 45% on top. The product cannot reach the ~5.0 the top of the squad scores.
  So no new signing can enter the squad at any price, on any fixture run.
- **Deliberately not retuned.** Per `CLAUDE.md`, weights change off measured error, not intuition,
  and there is zero measured data so far (GW1 is 2026-08-21). Raising `UNKNOWN_RELIABILITY` to make
  Rashford selectable today would be exactly the intuition-driven change the project rules forbid.
  Flagged as an open question for the first post-GW1 calibration, when real minutes for these
  players exist to measure against.
- **The honest mitigation is already specified and blocked on access:** `data/preseason.json`
  player-level friendly minutes. That's the one signal that legitimately separates a new signing the
  manager intends to start from one who won't play, and it's paywalled (FFS Chief Scout). Guessing
  the numbers is worse than leaving them null.

## GW1 pre-season re-run — 2026-08-02

- **Decision:** **Hold.** The optimizer rebuilds the identical 15 from scratch on today's pool —
  same XI (3-5-2), same captain and vice as the 2026-07-29 entry.
  No transfer is recommended and none is needed: pre-season, the squad can be changed freely until
  the deadline, so "hold" here means "the from-scratch optimum has not moved".
- **Hit taken:** n/a — unlimited changes until the GW1 deadline (2026-08-21 17:30 UTC).
- **Predicted GW1 total:** 65.081 (XI 57.890 + captain 7.191). Squad cost exactly £100.0m.
- **Captain: Bruno Fernandes (7.19), Vice: Gabriel Magalhães (6.59).**
  - The `fpl` MCP's captain tool disagreed, returning five Arsenal players and ranking Gabriel
    first on "great home fixture vs COV (diff 2)". Not adopted, and the reason is concrete: it is a
    fixture-only heuristic — every suggestion is one club, `form` is 0.0 for all of them so it is
    ranking on ppg and a single fixture. Man Utd's opener is Hull away at difficulty **2**, the same
    rating as Arsenal–Coventry, and the four-game run behind it is easier (2,2,3,4 vs 2,4,4,3),
    while Bruno's ppg is higher. The MCP's pick is already the vice, so the disagreement is narrow.
- **Club spread:** ARS 2, LEE 2, SUN 2, TOT 2, BRE/CHE/CRY/EVE/MUN/NEW/NFO 1 each. No club at the
  3-player limit.
- **Chelsea loyalty (mode `report`, floor OFF):** forcing 1 costs **0.00** (João Pedro already
  starts on merit), 2 costs **0.18** (adds Sánchez to the bench), 3 costs **0.38** (Chalobah +
  Emegha, neither starting). Reported, not applied, per `config/settings.md`.
- **Squad state:** all 15 flagged `status=a` with empty `news` in live bootstrap data, so the
  availability check is live data rather than missing data.
- **Recorded** to `records/predictions.jsonl` as the GW1 prediction, superseding the identical
  2026-07-29 line.

## Assessment of the user's actual GW1 draft — 2026-08-02

The user shared their real app draft (snapshot in `team_history.md`). Scored against the same
model, no new pipeline logic.

- **2.83 predicted points are free — no transfer required, only a re-arrangement.** This is the
  headline and it is worth more than any single transfer on the ladder below.
  - **Start Igor Thiago (£8.0m, 4.86), bench Pedro Porro (£5.5m, 3.49)** → the XI becomes 3-4-3.
    An £8.0m forward was on the bench behind a £5.5m defender: +1.37.
  - **Captain Gabriel (6.59), not João Pedro (5.13):** +1.46. Same reasoning as this week's own
    captaincy note — Gabriel's ppg is the highest in their squad and Arsenal host COV at
    difficulty 2.
  - Result: 57.43 → **60.25** with the identical 15.
- **Then the transfer ladder** (pre-season, so changes are free until the deadline):
  | Changes | Predicted GW1 | Move |
  |---|---|---|
  | 0 (re-arrange only) | 60.25 | as above |
  | 1 | 61.14 | Rice → Guimarães |
  | 2 | 61.73 | + Cunha → Gibbs-White |
  | 3 | 63.53 | Rogers/Cunha/Rice → **Bruno Fernandes** + Stach + Sangaré |
  | 4 | 64.03 | + Mbeumo/Milenković → Senesi |
  | from scratch | 65.08 | the engine's own 15 |
- **The structural problem is bench spend.** £23.0m sits on the bench (Petrović 4.5, Milenković
  5.5, Rice 7.5, plus Porro 5.5 after the re-arrangement) against £15.5m in the engine's squad.
  **Declan Rice at £7.5m scoring 3.88 from the bench is the single worst allocation in the squad**
  — he is the first thing every rung of the ladder sells.
- **No Bruno Fernandes (7.19), the model's top-rated player.** Two £8.0m Man Utd midfielders
  (Mbeumo 4.83, Cunha 4.62) occupy £16.0m instead, and duplicate one fixture.
- **Not a criticism the model can support:** Mbeumo, Cunha and Rogers are all defensible real-world
  picks. The model prefers Bruno on last season's points-per-game, which pre-season is all it has —
  `form` is 0.0 league-wide. These gaps are real but they are not certainties.
- **Worth noting for the new-signings question:** Morgan Rogers (now CHE) is scored properly at
  4.63 because he moved *within* the Premier League and kept his record (3280 min, 4.6 ppg). It is
  only arrivals from outside the league that hit the price-baseline floor.
- **Chips:** nothing to play at GW1. Bench Boost with a £23.0m bench would be poor value, and
  Triple Captain is best held for a double gameweek.

## Multi-gameweek horizon added, and what it did *not* change — 2026-08-02

Prompted by a correct observation: the engine optimised for GW1 while only one free transfer
arrives per week, so a squad that needs four repairs cannot have them. `score`'s fixture decay
(53% on the imminent game) is right for "what do I bank next week" and wrong for "which 15 survives
the opening run".

- **Built `engine/score.horizon_scores`** — predicted points summed over the next N gameweeks,
  built per-gameweek rather than as a decayed average. That distinction matters beyond weighting:
  a decayed run-average walks the next n *fixtures* wherever they fall, so **a blank gameweek looks
  like a normal week that borrowed next week's game**. Per-gameweek, a blank contributes nothing and
  a double contributes twice, which is what a multi-week plan has to see. Dormant in effect right
  now — all 380 fixtures are one-per-club-per-week until postponements create blanks.
- **Kept strictly out of `score` and out of `predictions.jsonl`.** `score` is compared against a
  single gameweek's real points; a horizon total in that field would be measured against the wrong
  quantity and would corrupt every calibration number. Same rule as ownership and club loyalty:
  the squad is chosen on the horizon, the XI and armband on `score`, and only `score` is recorded.
- **The honest result: on this season's fixture list it barely matters.** Rebuilding the 15 on a
  6-gameweek horizon instead of GW1 scores **356.0 vs 355.0** over those six gameweeks — a gain of
  **1.0 point across six weeks** — while giving up 0.26 in GW1 and buying a £22.0m bench against
  £15.5m. **The recommendation is therefore unchanged.** The horizon view is a check that confirmed
  the squad, not one that overturned it.
- **Why the effect is so small:** the six-gameweek FDR spread is flat. Every club sits between 2.83
  (EVE, LIV, MUN, NEW) and 3.67 (BOU) average difficulty, and no club has a blank or a double. There
  is no fixture-swing to exploit yet. This is a fact about the 2026/27 opening fixtures, not a
  property of the method — the same code will move the squad meaningfully in a run containing a
  blank, a double, or a genuine fixture swing, and should be re-run when one appears.
- **Transfer priority order is unchanged by the horizon too.** From the user's draft the ladder is
  Rice → Guimarães, then Cunha → Gibbs-White, then Bruno Fernandes, whether ranked on GW1 or on six
  gameweeks. The gap is player quality, not fixtures.
- **Where the one-free-transfer constraint genuinely bites:** the user's draft scores 328.0 over six
  gameweeks against the engine's 356.0. That 28-point gap needs roughly four transfers to close, and
  at one per week it would not be closed until GW5 — by which point most of it has already been
  lost. Pre-season is the only moment those changes are free. That, not fixture-swing, is the real
  argument for fixing the squad now.

## GW1 revised — underlying numbers blended in — 2026-08-02

- **Decision:** squad changed. **Mbeumo in** (the point the user raised), along with Muñoz, Enzo
  Fernández and Obi; Dewsbury-Hall, Stach, Igor Thiago and Mitchell out. Captain stays Bruno
  Fernandes, now 7.45.
- **Trigger:** a user challenge the model had no answer to — some midfielders finished last season
  strongly and others faded, and `score` used a flat season-long `points_per_game` with `form` at
  0.0 pre-season, so it carried no recency or luck adjustment whatsoever.
- **Full reasoning, backtest table and the near-miss defect are in `gameweek_reviews.md`.** In
  short: run-in form is genuinely unavailable (per-gameweek history is wiped at rollover), but
  last season's xGI/90 is already in `bootstrap-static`, and a two-season backtest over 170 players
  shows it beats banked points for MID and FWD while losing for GK and DEF. Blend applied only
  where it won, capped at half, and rescaled to preserve each position's mean and spread.
- **Effect on the players in question:** Mbeumo +0.48 (largest riser — xGI/90 0.585, second only to
  Bruno, against mid-pack banked points), Bruno +0.26, Cunha −0.04, Gibbs-White −0.14,
  Guimarães −0.20. The user's read holds for Mbeumo, Gibbs-White and Guimarães; the Cunha half of
  it is not supported by the underlying numbers.
- **Predicted GW1 65.215** against 65.081 before — level intentionally preserved, ordering changed.
- **Reproducible:** `python engine/backtest.py` re-runs the evidence.

## Pre-season file refreshed — World Cup lay-offs, and a name-collision bug — 2026-08-02

Prompted by the user asking whether current friendlies were being checked. They were not. The
`data/preseason.json` layer was wired in but effectively empty and four days stale, during the most
informative stretch of the calendar.

- **State before:** `updated` 2026-07-29, friendlies through 2026-07-29, **zero players with
  friendly minutes**, two availability flags (Saka, Rice), one club flag (MCI). It was moving
  almost nothing.
- **Player-level friendly minutes remain unavailable.** Re-checked directly: Fantasy Football
  Scout's tracker is Premium-only, and the premierleague.com page hosting it points back to the
  same paywall. `minutes` stays null, per the _README. Never guessed.
- **What was free and is now recorded — two lay-offs that hit the squad directly:**
  - **Bruno Fernandes (MUN)** — had not rejoined pre-season training in late July, still on the
    extended post-World Cup break, with United granting their Portuguese players a further week
    beyond the standard extension. `availability` 0.70. **7.45 → 5.21, and he lost the captaincy.**
  - **Daniel Muñoz (CRY)** — listed among Palace's post-World Cup absentees still to be integrated.
    `availability` 0.70. 4.61 → 3.22, dropped out of the squad.
  - Neither is flagged by FPL — both read `status=a`, `chance_of_playing_next_round` null, empty
    `news`. That is precisely the gap this file exists to cover, and FPL's rating wins the moment
    it sets one.
- **Recorded but deliberately scoring nothing:** João Pedro's nine-minute hat-trick and Mbeumo's
  brace against Atlético. Friendly *output* is a weak predictor and the _README rules it out; only
  minutes and fitness may move a number. Also logged: the "Fernandes" rested with calf fatigue on
  2026-07-30 was **Mateus** Fernandes (TOT), not Bruno.
- **Bug found and fixed mid-change, the second of its kind here.** The Muñoz flag was first written
  keyed on `"Munoz"` — which is **Victor Munoz (LIV)**, a different player at a different club in a
  a different position. It silently moved his score instead. `web_name` is not unique; the pool has
  **14 collisions** (three Wilsons, two Martinez, two Henderson…). The 2026-07-29 entry hit the same
  trap with Wilson and recorded it as a one-off working-note error; it was not a one-off.
  - **Durable fix:** entries may now carry `element_id`, which is unique and wins over `web_name`;
    `Preseason.validate(bootstrap)` reports every entry matching no player or several; and a
    name-keyed entry can no longer leak onto a different player who shares the name. The weekly
    skill now runs the validation as a step. All four existing entries are pinned by id.
- **Net effect on GW1:** 65.215 → **62.624**. A fall of 2.6 points that is not a model regression —
  it is two genuine availability risks the model previously could not see, and it is exactly the
  kind of correction that only happens if someone refreshes the file.

## GW1 week-2 check — 2026-08-05

- **Decision:** Two changes recommended against the user's actual GW1 draft, plus a free
  lineup/armband fix that is worth more than either transfer.
  **out** Rice, Rogers → **in** Bruno Guimarães, Gibbs-White.
- **Hit taken:** none — pre-season, transfers are unlimited and free until the 21 Aug deadline.
- **Baseline correction:** this run initially reported "hold, nothing changed" against the
  *engine's own* hypothetical squad. That was the wrong baseline — the user has a real GW1 draft
  recorded in `team_history.md`, and it is what changes must be measured against. It was also
  computed on superseded code: six commits (multi-gameweek horizon, xGI blend, loyalty pricing,
  `web_name` collision fix, pre-season refresh) landed while this run was in progress, so the
  earlier conclusion was recomputed from scratch on the merged model rather than pushed.
- **Where the user's draft stands under today's model:**

  | | Predicted GW1 |
  |---|---|
  | As picked (own XI, João Pedro captain) | 56.71 |
  | Same 15, best XI + armband (free) | 59.78 (+3.07) |
  | \+ 1 transfer (Rice → Bruno G.) | 60.50 |
  | \+ 2 transfers (also Rogers → Gibbs-White) | 61.17 |
  | Engine's from-scratch optimum (8 changes) | 62.62 |

- **The armband is the single biggest item and costs nothing.** Captaining Gabriel (6.59) rather
  than João Pedro (4.81) is worth +1.78 on its own. The rest of the free +3.07 is starting
  Igor Thiago ahead of Pedro Porro, moving the shape to 3-4-3.
- **Why Rice goes first:** he carries the World Cup lay-off flag (`availability` 0.75, deep
  tournament run, expected back in club training only around 10-12 Aug). This is the one squad
  member with a live flag, and the swap is free.
- **Chelsea loyalty (settings: favourite=Chelsea, mode=`report`):** essentially free. Forcing a
  second Chelsea player costs **0.019** predicted points, a third costs **0.066**. The draft
  already holds two (Rogers, João Pedro); the recommendation above drops Rogers, leaving one. At
  these prices the preference is affordable at any level — if you want three Chelsea players, take
  them, it costs a rounding error.
- **Friendlies:** 9 new results added (2-5 Aug), file now at 40, `updated` moved to 2026-08-05,
  `validate()` clean. Recorded but **not scored** — this project scores friendly minutes, not
  goals, and minutes stay paywalled. So Bournemouth 1-10 Genoa and Liverpool 2-4 Leeds move
  nothing by design.
- **Market check:** 0 price changes (FPL freezes prices pre-season), 17 status changes across the
  pool with only Rice's pre-existing flag touching the draft, and 4 club moves (Lacroix CRY→CHE the
  most-owned) none of which involve the draft.
- **Flagged for the next run:** the informative friendlies are still ahead (Leeds v Man Utd 12 Aug,
  the 15 Aug round); World Cup returnees rejoin ~10-12 Aug, which should replace the editorial
  0.75 flags with real FPL `chance_of_playing` values; and Man City v Arsenal (Community Shield,
  16 Aug) is a competitive fixture five days before the deadline with Raya and Gabriel held —
  Gabriel is now the recommended captain, so a knock there is the highest-impact single risk.

## GW1 week-3 check — 2026-08-08

- **Decision:** **Unchanged.** The same two changes recommended on 5 Aug still stand —
  **out** Rice, Rogers → **in** Bruno Guimarães, Gibbs-White — plus the free XI/armband fix
  (captain Gabriel, not João Pedro; Igor Thiago starts ahead of Pedro Porro).
- **Hit taken:** none — pre-season, transfers unlimited and free until the 21 Aug deadline
  (13 days out).
- **Friendlies refreshed:** +19 results (5 Aug Arsenal 1-3 Real Betis, and the whole 8 Aug round
  of 18), file now at **59**, `updated` → 2026-08-08, `validate()` clean. Notable for our players:
  Chelsea 3-0 AC Milan, Leeds 2-0 RB Leipzig, PSG 1-1 Man Utd, Valencia 1-2 Newcastle,
  Stuttgart 3-1 Everton, both Forest games lost 1-0. **None of it is scored** — this project
  scores friendly minutes, not goals, and minutes remain behind Fantasy Football Scout's
  Chief Scout paywall. Recording them keeps the audit trail honest about what was known when.
- **Transfers / market:** **0 price changes** (FPL still has prices frozen pre-season, so waiting
  continues to cost nothing). 10 status changes across the pool, **none touching either squad** —
  Baleba (ankle, back 23 Aug), Gudmundsson (hamstring, 30 Aug) and Butland (arm) out; Wharton,
  Murillo, Hudson-Odoi and Abraham all returned to full fitness. 2 club moves: Trafford MCI→LEE
  and Nørgaard ARS→EVE, neither owned by us.
- **Model output: identical to 5 Aug, to the decimal.** as-picked 56.71 → free XI/armband 59.78 →
  2 transfers 61.17, against a from-scratch optimum of 62.62. Last week's recommended XV re-scores
  at 61.17 today (recorded 61.165).
- **Why nothing moved:** every input the model consumes is still frozen. `form` stays 0.0 until
  GW1 is played, `points_per_game` is last season's and static, fixtures are unchanged, prices are
  frozen, and no player in either squad picked up a flag. Three weekly runs have now produced the
  same answer, which is a property of the pre-season data, not a stuck pipeline.
- **Chelsea loyalty (mode `report`):** unchanged and still nearly free — 2nd Chelsea player costs
  **0.019**, 3rd costs **0.066** predicted points.
- **Next run is the one that matters.** World Cup returnees rejoin club training 10-12 Aug, which
  should let FPL publish real `chance_of_playing` values and automatically retire the editorial
  0.75/0.7 flags on Saka, Rice, B.Fernandes and Muñoz — Rice is the sole reason he is the first
  player out. The final friendlies (Leeds v Man Utd 12 Aug, the 15 Aug round) and the Community
  Shield on 16 Aug come before the deadline; Gabriel is the recommended captain and an Arsenal
  knock there is the single highest-impact risk to this plan.

## GW1 week-3 CORRECTION — Bruno Guimarães is an Arsenal player — 2026-08-08

- **Decision:** Corrected. **out** Rice, Rogers → **in** Enzo Fernández, Gibbs-White.
  Supersedes the recommendation logged an hour earlier, which had Bruno Guimarães coming in as a
  *Newcastle* midfielder. He isn't one.
- **What was wrong:** Arsenal agreed a fee with Newcastle (reported ~$100m) and Bruno Guimarães
  left the Newcastle pre-season camp for a medical. FPL has **not** ingested the move — the pool
  still reads `NEW` with a Newcastle price — so the engine scored him on Newcastle's fixture run
  and counted him against Newcastle's three-player limit. Both wrong.
- **Why the market diff didn't catch it:** the weekly check compares this week's bootstrap against
  last week's and reports players whose `team` changed. That only ever surfaces transfers **FPL has
  already processed**. A real-world move FPL hasn't ingested produces *no diff at all* — the field
  is equally stale on both sides — so the check was structurally blind to exactly the case that
  matters most during an open window. Reported by the user, not by the pipeline.
- **Fix:** `data/preseason.json` player entries gain `moved_to`, a club short_name that overrides
  the pool's club. `engine/preseason.py` exposes `club_override(...)`; `engine/score.py` resolves
  the effective club **before** anything reads it, so the fixture run, the opponent matchup, any
  club-level flag, the club limit, and the multi-gameweek horizon all follow the new club. Six
  tests cover it, including that a moved player counts against the *new* club's three-player cap —
  the failure mode here is a silently illegal squad, not just a mis-scored one.
- **Effect on his score:** 4.82 → **3.87**. Two causes: Arsenal's opening fixture run is harder
  than Newcastle's, and he now carries `availability` 0.75 for joining a new club under two weeks
  before the deadline. That is a judgement call, and it is the reason he drops out rather than
  merely being re-rated. His £7.0m is also stale — FPL will re-price him when it processes the move.
- **Replacement:** Enzo Fernández (CHE, £7.0m, 4.80) instead of Bruno Guimarães. Predicted total
  **61.15**, against 61.17 for the superseded (wrong) version — the level barely moves, but the
  squad is now legal and correctly scored, which is the point.
- **Side benefit:** Enzo takes Chelsea to two players alongside João Pedro, so the favourite-club
  preference is now satisfied at **zero** cost (levels 1 and 2 both cost 0.000; a third would cost
  0.046).
- **Standing change to the weekly process:** the pool's `team` field cannot be trusted during a
  transfer window. Check the window for completed-but-not-yet-ingested moves each run and record
  them with `moved_to`, rather than relying on the week-over-week club diff.

## GW1 — transfer-lag audit — 2026-08-08

- **Decision:** No further change. The corrected recommendation stands: **out** Rice, Rogers →
  **in** Enzo Fernández, Gibbs-White, predicted **61.15**.
- **What was checked:** every reported 2026 summer Premier League move cross-checked against the
  live FPL pool, prompted by the Bruno Guimarães miss. **FPL is up to date on all of them except
  Bruno Guimarães.** Verified correct: Morgan Rogers, Lacroix, Welbeck and Jordan Henderson
  (all → CHE), Elliot Anderson (→ MCI), Barco/Quenda/Emegha/Palestra (→ CHE), Manzambi, João Gomes
  and Garnacho (→ AVL), Victor Muñoz (→ LIV), Mamadou Sangaré (→ BRE), Trafford (→ LEE),
  Nørgaard (→ EVE, no longer an FPL asset), Horníček (→ NEW), and the Spurs intake — Tonali,
  Mateus Fernandes, van Hecke, Robertson, Senesi, Dúbravka.
- **The mirror failure was checked too:** players who have left the league but linger in the pool
  and could be scored despite never playing. Seven carry `status=u` (Burstow, Bassette, Cartwright,
  Watson, J.Henderson, Uche, Harrison — loans and departures) and **all are correctly zeroed by
  `chance_of_playing=0`**, so none is selectable. No player in the top 40 by ownership carries any
  news at all.
- **Method note for future runs:** surname substring matching produces false positives that look
  alarming and are not. Ibrahim Sangaré (NFO) and Mamadou Sangaré (BRE), Daniel Muñoz (CRY) and
  Victor Muñoz (LIV), Dean Henderson (CRY) and Jordan Henderson (CHE), Beto (EVE) and João Gomes
  (AVL) are all different footballers, and a "Rodri" search matches every Rodrigues in the pool.
  Confirm on `element_id` before recording a `moved_to`.
- **Residual risk, stated plainly:** this audit is only as complete as the transfer reporting it
  was built from. A deal agreed in the last few hours, or one not covered by the sources checked,
  would not appear. The check is worth repeating close to the deadline rather than treated as
  settled — the window does not close until 1 September, after GW1.

## GW1 week-4 — full injury / availability sweep — 2026-08-11

- **Decision:** Revised. **out** Rice, Milenković → **in** Enzo Fernández, Senesi. Captain Gabriel,
  vice Mbeumo. Predicted **60.26**, down from 61.15 on 8 Aug — the drop is an injury, not a
  worse plan.
- **Hit taken:** none — pre-season, transfers free until the 21 Aug deadline (10 days out).
- **Injury sweep (whole pool + both squads):** pool now reads 514 available / 35 injured /
  14 doubtful / 11 unavailable / 3 suspended. Only **two** flagged players are owned by ≥3%:
  - **Mukiele (SUN) — `d`, 75%, "Knock"**. He was a *starter* in the previous recommendation. FPL's
    75% now feeds the model directly (it outranks any editorial flag), dropping him 5.04 → 3.78.
    The optimizer benches rather than sells him: at £5.5m he is still useful cover and a knock at
    75% ten days out is not worth a transfer.
  - Kroupi Jr (BOU) — `i`, foot, not owned.
  - Also new: J.Timber (ARS) groin, unknown return; Chalobah, Digne, Bayindir, Buonanotte and Burns
    have all left the league (`u`), all correctly zeroed.
- **Transfers:** FPL has now **ingested the Bruno Guimarães move** — the pool reads ARS. His
  `moved_to` override is therefore retired as redundant; the mechanism stays for the next lag. One
  further move: Lukić FUL→IPS, not owned. **0 price changes**, still.
- **World Cup returnees — unresolved and now the main soft spot.** The 10-12 Aug return window is
  open, but FPL has published **no** ratings: Saka, Rice, Merino, B.Fernandes, Muñoz and Bruno G.
  all still read `status=a` with `chance_of_playing` null. Our editorial 0.7/0.75 flags are still
  carrying that judgement alone, which is the weakest evidence in the model right now. Re-check
  daily — a single FPL rating on any of them will move the squad.
- **Friendlies:** +3 (9 Aug — Arsenal 2-3 Dortmund, Liverpool 2-3 Monaco, Man City 3-1 Atlético),
  file at **62**, validate clean. Still recorded, still not scored: minutes remain paywalled.
- **Selection probability, stated honestly:** with pre-season minutes unavailable, "will he start"
  is proxied by last season's minutes reliability plus flags. Every player in the final 15 has
  reliability 1.00 on last season's minutes, so the only real differentiator inside the squad is
  Mukiele's 75%. That is a genuine weakness of this squad build, not a strength — the model cannot
  currently distinguish a nailed starter from a player who has lost his place over the summer.
- **Chelsea loyalty:** now **free at all three levels** (0.000/0.000/0.000). The recommended squad
  holds three Chelsea players — Enzo, João Pedro, Rogers — so the preference is fully satisfied at
  no cost.
- **Test note:** `test_checked_in_file_records_the_bruno_g_move` failed once the override was
  retired, correctly — it pinned transient data. Replaced with an invariant test: any `moved_to` on
  file must name a real club code, which survives the file being cleaned up.

## GW1 week-5 full re-scan — 2026-08-16 (5 days out)

- **Decision:** **Unchanged.** OUT Rice, Milenković → IN Enzo Fernández, Senesi. Captain Gabriel,
  vice Mbeumo. Predicted **60.26**, identical to the 11 Aug re-scan.
- **Injuries:** pool has deteriorated as expected approaching the season — 496 available /
  45 injured / 24 doubtful / 19 departed / 3 suspended, from 514/35/14/11/3 five days ago.
  31 status changes since 11 Aug. **Only one touches our squad, and it is unchanged:**
  Mukiele (SUN) still `d` 75% with a knock, still benched rather than sold. Of the flagged players
  owned by ≥2%, the other two are Kroupi Jr (BOU, out) and Šeško (MUN, 75% shin) — neither owned.
  Notable elsewhere: Minteh (BHA) out until 28 Nov, Manzambi and João Gomes (AVL) both out,
  Mount (MUN) 50%, Schär (NEW) 75%.
- **Transfers:** 3 club moves (Guessand AVL→CRY, Johnson CRY→EVE, McNeil EVE→CRY), none owned;
  10 new players in the pool. **0 price changes — still zero across the entire pre-season**, so
  nothing has been lost by not committing earlier.
- **Friendlies:** +18 (12 and 15 Aug rounds), file now at **80**, validate clean. These were the
  final warm-ups and therefore the most first-choice XIs of the summer — Brentford 7-0 Frankfurt,
  Chelsea 3-1 Real Sociedad, Man Utd 2-4 Milan, Spurs 3-0 Hoffenheim, Man Utd 1-1 Leeds.
  **Still not scored, and this is now the model's biggest single gap:** the matches that best
  reveal a manager's intended XI are exactly the ones we cannot read, because player minutes stay
  behind the Chief Scout paywall. Recording the scores is an audit trail, not a signal.
- **World Cup returnee flags — still unresolved, now with 5 days left.** Saka, Rice, Merino,
  B.Fernandes, Muñoz and Bruno G. all read `status=a` with `chance_of_playing` null. Our editorial
  0.7/0.75 haircuts have carried that judgement for two weeks without confirmation. This is the
  weakest input in the model and it is directly responsible for Rice being the first player out.
- **FA Community Shield (Arsenal v Man City) is TODAY and unplayed at time of writing.** Competitive
  football five days before the deadline. We hold Raya and Gabriel, and Gabriel is the recommended
  captain — a knock there is the single highest-impact risk to this plan and would want re-checking
  before the deadline.
- **Chelsea loyalty:** free at all three levels (0.000/0.000/0.000); the squad holds three.
- **Verdict:** five weekly scans have now produced a stable answer. Every input the model consumes
  is still frozen — `form` 0.0, `points_per_game` last season's, prices unmoved — so stability here
  is a property of pre-season data rather than evidence the squad is right. The first real
  information arrives when GW1 is played and `evaluate.py` measures this prediction.

## GW1 captaincy question — João Pedro vs Gabriel — 2026-08-16

- **Question:** should João Pedro take the armband on pre-season form?
- **Answer:** the model says Gabriel by **1.78** predicted points, and I'd keep Gabriel — but the
  case for João Pedro is legitimate and rests on something the model deliberately cannot express.
- **The hat-trick is not the evidence.** João Pedro's nine-minute hat-trick came off the bench
  against Western Sydney Wanderers (A-League) in a 6-4 friendly. This project's standing rule is to
  score friendly *minutes*, not friendly *goals*, precisely because of games like that one.
- **What is real evidence for him:** 15 goals and 9 assists last season with 49% of his points from
  attacking returns, xGI/90 of **0.57** against Gabriel's 0.16, 20 goals in all competitions,
  Chelsea's player of the season — and, materially for this gameweek, **he was left out of Brazil's
  World Cup squad**, so he is fully rested with a complete pre-season while Saka, Rice, Merino,
  B.Fernandes and Muñoz are all carrying lay-off flags.
- **What is against him:** Gabriel is on 6.5 ppg to his 5.1, and the fixtures diverge — Arsenal are
  **home to Coventry (FDR 2)**, a promoted side, while Chelsea are **away at Fulham (FDR 3)**.
  Arsenal at home to a promoted club is a prime clean-sheet spot, and 34% of Gabriel's points come
  from clean sheets with another 30 from bonus.
- **On expected points the answer is unambiguous:** captaining doubles a player's score, so the
  right captain is simply the highest expected scorer. Variance does not change an expectation.
  On that criterion Gabriel wins by 1.78 and it is not close.
- **The genuine argument for João Pedro is about rank, not expectation.** He is owned by **57.0%**
  against Gabriel's 27.4%, so captaining him is the *template* move and captaining Gabriel is the
  *differential*. If João Pedro hauls and we captained Gabriel, we lose ground to well over half the
  field. The `safe` risk profile in `config/settings.md` explicitly favours exactly that kind of
  protection — and since ownership was reduced to a 0.02 tiebreak, **the model has no way to say
  so**. That is a real cost of a design choice made earlier this month, showing up for the first
  time on a decision that matters.
- **Inconsistency found while checking this:** Man City carry a 0.90 club flag for Maresca
  replacing Guardiola, but **Chelsea carry none despite appointing Xabi Alonso this summer** — the
  same category of change. Eight clubs changed manager and only one is flagged. Deliberately not
  fixed in this run: it would lower João Pedro, Enzo and Rogers while the captaincy question was
  live, and quietly moving the numbers mid-question is the wrong way to answer one. It should be
  settled on its own terms next run.
- **Recorded decision:** captain remains **Gabriel**; no squad change. Overriding to João Pedro is
  a defensible risk-preference call rather than a modelling error, and it is the manager's to make.

## GW1 — Community Shield read + element_id bug — 2026-08-17 (4 days out)

- **Decision:** Revised. **out** Rice, Milenković → **in** Bruno Guimarães, Senesi.
  Captain Gabriel, vice Mbeumo. Predicted **60.62**.
- **The Community Shield is the best selection evidence of the entire pre-season** — the first
  competitive XIs of the season, four days before the deadline. It is worth more than all 80
  friendlies combined, because friendlies are experimental and this was a trophy.
  - **Arsenal XI:** Raya; White, Mosquera, Gabriel, Calafiori; Ødegaard, Lewis-Skelly, Guimarães;
    Madueke, Havertz, Tzolis. **Subs:** Kepa, Hincapié, Zubimendi, Merino, Rice, Eze, Dowman,
    Saka, Gyökeres. Won 3-0.
  - **Man City XI:** Donnarumma; Khusanov, Dias, Gvardiol, O'Reilly; Kovacic, Anderson, Semenyo;
    Foden, Haaland, Doku. **Subs:** Rulli, Guéhi, Marmoush, Cherki, González, Grealish, Nouri,
    Lewis, Reis. Maresca confirmed in charge, so the MCI 0.90 flag stands.
- **What it changed:**
  - **Bruno Guimarães started** — flag retired (3.87 → 5.16) and he now comes *into* the squad in
    place of Enzo Fernández. A £75m signing starting a competitive final is about as clear an
    integration signal as exists.
  - **Rice, Saka and Merino were all on the bench.** Their flags are kept and are now *observation*
    rather than speculation. Note the important distinction: being named in a competitive squad
    means they are **fit**; not starting means the concern is now selection, not fitness. Rice
    leaving the squad is directly justified by this.
  - **Raya and Gabriel both started and kept a clean sheet in a 3-0 win**, which supports the
    Gabriel captaincy that was questioned yesterday.
  - Caveat recorded: a manager may rest returnees for a Shield and start them in GW1. Strong
    evidence, not proof.
- **Data bug found and fixed — the entry labelled `Saka` carried `element_id` 17, which is
  Merino.** Consequences: **Saka was going completely unflagged** while **Merino silently absorbed
  the haircut meant for Saka** (which is why Merino scored an implausible 1.20). Fixed to Saka=12
  and Merino given his own entry at 17.
- **`validate()` had a hole and has been closed.** It only checked that an `element_id` *existed*
  in the pool. A transposed id points at a *real* player — just the wrong one — so the check
  passed while every flag landed on someone else. It now compares the name behind the id too, with
  two tests. This is the second time a name/id mix-up has hit this project (after the three
  "Wilson"s), and it is exactly what the id mechanism was introduced to prevent.
- **Post-Shield injuries:** 6 changes overnight, **none in our squad and no Arsenal or City player
  hurt in the match**. Arsenal's flagged players (J.Timber, Saliba) were already out beforehand.
  Matheus N. (MCI) picked up a knock at 75%, Joelinton (NEW) now out.
- **Club spread note:** the squad now holds **3 Arsenal** (Raya, Gabriel, Bruno G.) — at the limit,
  legal. Chelsea drops to 2, so a third Chelsea player would now cost 0.358 rather than 0.

## GW1 — deadline-eve final build — 2026-08-20 (deadline 21 Aug 17:30 UTC)

- **Decision:** Full rebuild from scratch, not an incremental transfer from the prior draft — this
  is the deadline-eve call and the user asked for FDR to dominate given only one free transfer
  arrives per week from GW2 onward. Squad **selected on a 6-gameweek horizon score** (FDR/opponent
  matchup weighted and decayed exactly as `engine/score.py` does for a single week, just summed
  over six), so the pick already accounts for fixture runs rather than just GW1. Lineup and captain
  still use the single-gameweek score, per `horizon_scores`' own docstring — a 6-week total isn't
  comparable to one gameweek's real points and must never be what gets recorded as `score`.
- **out (from the previous recommendation):** Bruno Guimarães, Cunha, Rogers, Pedro Porro,
  Milenković, Petrović → **in:** Virgil van Dijk, Stach, Roefs, Tarkowski (bench), Calvert-Lewin
  moves to bench, others reshuffled. Predicted GW1: **61.54** (XI 54.95 + captain 6.59).
- **Bruno Guimarães excluded.** Came off at half-time in the Community Shield with ice on his
  thigh; Arteta declined to confirm him for the Coventry opener ("wasn't fit, maybe"). FPL has now
  rated him `d`, 75% — a harder source than any editorial guess, confirmed independently by press
  coverage. He was the previous recommendation's headline addition eleven days ago; he is out now
  on hard evidence, not a reversal of judgement.
- **World Cup returnee flags remain unresolved by FPL even on deadline eve.** Saka, Rice, Merino,
  B.Fernandes and Muñoz all still read `status=a`, `chance_of_playing` null. All five stay excluded
  on the two-week-old 0.7/0.75 editorial haircut, which has never been confirmed or denied by FPL.
  This is now the single largest source of uncertainty left in the squad, and it will not resolve
  before the deadline — it is still the manager's judgement call, not the model's.
- **Chelsea: 2 of 15** (Enzo Fernández, João Pedro), both selected purely on merit by the
  unconstrained optimizer — the config's `report` loyalty mode was not invoked, no floor was
  applied, and no Chelsea player was added or kept for loyalty. Rogers dropped out of the horizon
  build on the numbers alone.
- **Injury/status sweep:** 40 pool-wide changes since 17 Aug, zero landing on the final XI or
  bench. Mukiele's earlier knock fully resolved (`d`→`a`, chance 75→100). Pedro Porro is reported
  to have played no minutes all summer after a deep World Cup run ("expected available", no FPL
  flag) — excluded by the horizon optimizer on current numbers rather than by any injury flag.
  Bournemouth carry the league's longest injury list (11 out/doubtful); none of it is in our pool.
- **Transfers:** 0 price changes (still zero across the entire pre-season). 2 further club moves
  (Gelhardt LEE→HUL, Awoniyi NFO→COV), neither owned.
- **Friendlies:** +4 final results (16 Aug: Liverpool 0-0 Como, Spurs 2-2 Hoffenheim, Forest 2-0
  Brest, Newcastle 1-1 Strasbourg). File now at **85**, validate clean. No results found for
  18-20 Aug — the friendly programme is over; season starts tomorrow.
- **This is the deadline-eve squad.** No further pre-season run is planned; the next evaluation
  happens after GW1 is played, against this recorded prediction.

## GW1 — Virgil van Dijk question (Newcastle/Forest H2H) — 2026-08-20

- **Question:** Liverpool haven't fared well historically against Newcastle and Forest — is Virgil
  still right?
- **Fact-checked, and the premise only half holds.** Vs Newcastle, Liverpool are actually strongly
  dominant (23W-5L-7D all-time; won 4 of the last 5, most recently 4-1 in Jan 2026). Vs Forest the
  record is genuinely mixed — 2W-1D-2L in the last 5, including a 0-3 home defeat in Nov 2025 in
  which Gibbs-White (now in our own XI) scored. So the Forest concern is real; the Newcastle one
  is not borne out by the record.
- **This project deliberately does not model head-to-head** — a decision made earlier this project
  at explicit request. FPL's API carries no historical results at all (`/fixtures/` is
  current-season only), H2H is weakly predictive generally, and this season specifically several
  clubs changed manager, which further ages out old results. So this concern sits entirely outside
  what the model checks, by design — flagging it here rather than silently overriding a stated
  decision.
- **What the model does check (FDR) already rates both games moderate, not friendly:** GW1 away at
  Newcastle FDR 3, GW2 home to Forest FDR 3. Neither reads as an easy opener.
- **Checked whether an alternative defender buys a materially safer opening run — it doesn't.**
  Tarkowski's (EVE) GW1-3 includes a trip to Man Utd at FDR 4, the hardest fixture any of these
  players face in that window; Guéhi's (MCI) is FDR 3/3/2. Nobody in the pool opens on an easy
  run this season; FDR 3 is close to the field median for GW1-2. On the 6-gameweek horizon score
  Virgil (28.06), Tarkowski (28.06) and Guéhi (27.54) are essentially tied.
- **Virgil's own reliability is as strong as it gets:** 3420/3420 minutes last season (100%), no
  status flag, no rotation risk on the data available.
- **Verdict: kept Virgil.** The Forest history is a legitimate soft spot worth remembering — not
  as a reason to bench him now, since swapping buys no easier fixture run, but as a real note for
  GW2 team selection specifically. No squad change from this question.

## GW1 — Tzolis re-check (Community Shield: 2 assists, started) — 2026-08-20

- **Question:** Tzolis started the Shield and assisted twice — does that change the exclusion?
- **Verified, and it's stronger than first presented.** Not just "started": Sofascore has him at
  **5 pre-season appearances, 304 minutes, 1 goal, 4 assists, 7.72 average rating**, and in the
  Shield specifically he set up both the Havertz and Ødegaard goals — first Arsenal player with
  multiple assists on debut since Willian in 2020, ahead of Saka in the XI. That's a real, sourced
  signal, not the friendly-hat-trick-off-the-bench case this project already ruled out for
  João Pedro.
- **Fix applied, and it's the right kind of fix.** Per the project's own rule, the assists
  themselves stay unscored — only *minutes* are informative pre-season, and 304/450 is legitimate,
  sourced minutes data (Sofascore), not an invented number. Added to `data/preseason.json` and
  blended into his reliability at the standard `PRESEASON_MINUTES_WEIGHT`. This is the **first
  entry in the file to use real minutes data** rather than an availability-discount flag — closer
  to what the mechanism was originally built for.
- **Effect: small, and the reason why matters.** Score moves 1.97 → **2.15** (6-GW horizon:
  → 12.72, rank 73/262 MID). Nowhere near the ~28-30 horizon tier that actually made this squad.
  The bottleneck was never reliability — it's that his baseline (3.53 ppg) is fitted from **price**,
  because `points_per_game`/xGI are Premier League-only fields in FPL's data and his real form
  (51 goal contributions in 52 games at Club Brugge) has no field to land in at all. That is a
  structural gap in the model, not a data-entry problem, and fixing it properly (a
  non-PL-league production input) is out of scope 19 hours before deadline — flagged for next
  season rather than patched under time pressure.
- **Squad unchanged**, confirmed by rebuilding from scratch on the same 6-GW horizon methodology
  used for the deadline-eve squad and diffing against the recorded prediction: identical.


---

## — Parallel analysis from branch `claude/fpl-b5nn0b` (independent of the timeline above, not a continuation of it) —

This branch diverged from an earlier commit and was not aware of the entries above at the time it
was written. Everything below is preserved for reference but describes a parallel walkthrough of
the same real gameweeks, not the actual decisions that were made (see the timeline above for that).

# Decisions Log

Append-only log of every transfer decision (including "held, no transfer") and the reasoning behind it.

<!--
Template for each new entry:

## GW{N} — {YYYY-MM-DD}

- **Decision:** {Held / Transferred X for Y / Used chip Z}
- **Hit taken:** {0 / -4 / -8}
- **Reasoning:** {form, fixtures, injury news, optimizer's predicted point delta}
- **Optimizer net score (post-hit):** {value}
-->

## Pre-season — 2026-07-29

- **Decision:** Initial squad draft (no existing GW picks to transfer from yet - season hasn't
  started). See `team_history.md` for the full squad.
- **Hit taken:** n/a
- **Reasoning:** `form` (last-30-days average) is 0 for every player right now since no PL match
  has been played in that window - so the scoring model fell back to last season's
  `points_per_game`, adjusted for upcoming fixture ease and a minutes-reliability discount (risk
  profile: safe, so ownership% gets a small positive weight). This is a weaker signal than in-season
  form and should be treated as a starting point, not a confident pick - revisit once real
  gameweek data starts coming in.
- **Bug fixed during this run:** a backup goalkeeper (90 total minutes last season, one big game)
  was initially ranked above his actual quality because the reliability discount only checked
  *this season's* games-played count, which is 0 pre-season. Fixed to fall back to a full-season
  reference (see `engine/score.py` history).
- **Optimizer net score:** 78.02 (sum of predicted scores across the 15-man squad, no hit).

## Pre-season (re-run) — 2026-07-29

- **Decision:** Redraft of the initial squad. Supersedes the earlier 2026-07-29 entry above (that
  entry stays as written — this log is append-only). Five changes vs. that draft:
  **out** Roefs, Kelleher, Van Hecke, Stach, Igor Thiago → **in** Raya, Dubravka, Mitchell,
  Semenyo, Richarlison.
- **Hit taken:** n/a — pre-season, unlimited changes until the GW1 deadline.
- **Reasoning:** the changes are almost entirely a consequence of fixing the optimizer's objective
  (see below), not of new information about the players. Correcting it freed money that had been
  parked on the bench and moved it into the XI — most visibly Semenyo (£8.5m, 202 pts and 17 goals
  last season, now at Man City) coming into midfield and Raya (£6.0m, 19 clean sheets) replacing a
  £5.0m keeper, paid for by dropping to a genuine budget bench.
- **Bug fixed during this run:** `engine/optimize.py` maximized the summed score of all 15 players.
  Only the XI scores in a normal gameweek, so this bought bench players with real budget and let
  bench upgrades justify -4 hits. Replaced with a joint squad+lineup MILP maximizing
  `XI + BENCH_WEIGHT * bench` (`BENCH_WEIGHT = 0.15`). Weight 0 was rejected: it produced four
  £4.0m players who never take the pitch, which loses points to auto-subs. `recommend_transfers`
  now scores options on that same quantity, so its net figure is comparable to the -4 hit in real
  points. Added `tests/test_optimize.py` (quotas, budget, club limit, formation legality,
  captain/vice, objective behaviour, hit thresholds) — the optimizer previously had no tests.
- **Optimizer net score:** 63.854 (XI 61.611 + 0.15 x bench 14.954), no hit. Not comparable to the
  78.02 in the entry above: that was the old all-15 sum. On the same measure this squad's XI is
  61.611 vs 60.305 for the previous draft, ~+1.3 pts/GW.
- **Caveat:** `form` is 0.0 for every player until real matches are played, so this is last
  season's points-per-game adjusted for fixture ease and minutes reliability. Treat as a starting
  point and re-run nearer 2026-08-21 — prices, transfers and pre-season injury news will all move.

## GW2 Decision (draft) — 2026-08-24 — SUPERSEDED, see correction below

**Transfers:** 1 free transfer (available: 1)
- **OUT:** Enzo Fernández (MID, Chelsea, £7.0m) — scored 0 in GW1, major red flag
- **IN:** Dominik Szoboszlai (MID, Liverpool, £7.0m) — nailed starter, 1.00 predicted GW2, Liverpool friendly GW2 run

**Reasoning:**
- Enzo's 0-point performance in GW1 is a forced transfer signal (either benched or injured)
- Same price swap (no budget impact) to a proven nailed player on better form
- Szoboszlai aligns with "safe" profile (high ownership, clear role in Liverpool's midfield hierarchy)
- Liverpool's GW2 run (Newcastle, Fulham, Brighton) is favorable

**Risk:** Early-season model still calibrating (form data = 0.0), so GW2 scores are heavily weighted to last-season ppg. Actual variance will likely be high.

**Other considerations (deferred to GW3):**
- Mukiele (0.04 GW2 score): Returning from injury, worth monitoring but risky to swap with £0 bank
- João Pedro (0.98): Gamble on new signing paying off; hold through GW2-3 for form data
- Bench depth (Roefs, Stach): Accept as necessary insurance given £0 bank constraint

**Squad value post-transfer:**
- Bank: £0.0m
- Squad value: £100.0m (unchanged)
- Starting XI estimated: ~37-40 pts (based on early-season variance)

## Correction — 2026-08-24 (same day)

**This draft was premature and is superseded.** Two things were wrong when it was written:

1. **GW1 was not finished.** `bootstrap['events'][0]['finished']` was `False` and Chelsea's
   fixture (Fulham vs Chelsea) had not kicked off yet at review time — it kicked off at
   2026-08-24T19:00Z, after this entry was drafted. The "37 pts, Enzo scored 0" read was
   provisional, not final. Enzo's 0 was "match not yet played," not a benching.
2. **Enzo has no injury/rotation flag.** Direct bootstrap check: `status: a`,
   `chance_of_playing_next_round: None`, `news: ''`. There was no fitness reason to transfer him
   out — the draft above treated a live-match zero as a red flag.

**No transfer has actually been made** — the user confirmed the free transfer is still unused,
which is the correct call. **Real flag found instead:** Morgan Gibbs-White (MID, Nott'm Forest) —
`status: d`, knee injury, 75% chance of playing, news posted 2026-08-24T15:30Z.

**Revised decision: HOLD.** GW2 deadline is 2026-08-28T17:30Z — 4 days out, no need to decide now.
- Do not transfer Enzo — he's fully fit; his GW1 zero will resolve once tonight's Chelsea match
  finishes.
- Watch Gibbs-White's status over the next few days; re-check nearer the deadline before deciding
  whether a -4 hit (0 free transfers would remain if used) is justified. Per `config/settings.md`
  hit tolerance, only take it if the swap's predicted gain over 3 GWs exceeds 4 points combined.
- Do not captain/vice Gibbs-White while he's doubtful.

**Lesson:** the weekly-review skill should check `event['finished']` and each live fixture's
`started`/`finished_provisional` status before treating a gameweek's points as final, and should
pull `status`/`news`/`chance_of_playing_next_round` from bootstrap directly for every squad player
rather than inferring injury/rotation risk from a raw points total.

## GW2 — 2026-08-28

**Decision:** Transferred Nordi Mukiele (DEF, Sunderland, £5.5m) → Maxim De Cuyper (DEF,
Brighton, £4.6m). Held the optimizer's suggested second transfer (Enzo Fernández → M.Sangaré).

**Hit taken:** 0 (1 free transfer used, 1 free transfer was available — no hit).

**Reasoning:**
- **Mukiele → De Cuyper (taken):** Mukiele played 0 minutes in GW1 for Sunderland — a genuine
  squad-role signal (dropped from the matchday XI), not just a form dip. De Cuyper played 77
  minutes and returned a goal + assist + clean sheet. Budget-neutral-ish (frees £0.9m). This
  transfer stands on non-form grounds alone.
- **Enzo → Sangaré (declined, overriding the optimizer):** `engine.optimize.recommend_transfers`
  picked this as part of a 2-transfer, -4 combo with a net score of 90.04 vs 81.36 for the
  1-transfer-only option — a +8.68 edge even after the hit. **Declined it anyway.** Both
  Sangaré (14 pts) and De Cuyper (17 pts) are one-game samples (75 and 77 minutes respectively) —
  exactly the small-sample overfitting risk documented in `records/scoring_backtest.md`'s GW1
  backtest (Baseline scheme: +43% bias, driven by the same fallback-to-raw-recent-output pattern).
  The `fpl` MCP's own transfer analysis called Sangaré "⚖️ Consider — close call," not a clear buy.
  Enzo carries no injury/rotation flag (`status: a`, fully fit, nailed) and just had a quiet
  personal game. Per `config/settings.md`'s hit tolerance ("only take a -4 hit if the predicted
  gain over the next 3 gameweeks exceeds 4 points combined"), `recommend_transfers` only optimizes
  a *single* gameweek's net score — it has no 3-gameweek projection to actually confirm that
  threshold, so the model's one-GW edge here isn't sufficient evidence to spend a hit on a
  one-game riser. Revisit Sangaré after 2-3 more gameweeks of sustained returns.
- **Gibbs-White:** re-checked bootstrap directly before this decision — unchanged since
  2026-08-24 (`status: d`, 75% chance, same knee-injury news). His score already reflects the 75%
  `injury_mult` discount; he remains a starter (best available MID score even discounted) but is
  **not** captain or vice.
- **Captain/Vice override:** `engine.optimize.best_lineup` auto-selected De Cuyper as captain
  purely on his (one-game-inflated) predicted score — declined for the same small-sample reason
  as the transfer above, and because it directly contradicts the `safe` risk profile's own
  preference for high-ownership picks (De Cuyper: 7.6% owned vs João Pedro: 67.7% owned). Set
  **Captain: João Pedro** (home vs Brighton, fixture difficulty 2, genuine goal involvement in
  GW1, nailed) and **Vice: Gabriel** (highly-owned, nailed, set-piece threat, despite a tougher
  fixture at Villa).

**Optimizer net score (post-hit):** 81.36 (1-transfer squad, 0 hit) — declined the higher raw
92.04/net-90.04 2-transfer option for the reasons above; this is a deliberate override, not a
model error.

## Model calibration — 2026-08-28

**Decision:** Applied 3 bug fixes surfaced by a `code-reviewer` subagent pass over the scoring/
transfer workflow, rather than a weight-scheme swap. All three were correctness bugs, not
calibration choices, so no `/score-calibrate` run was needed to justify them.

1. **`engine/fetch.py`'s `free_transfers()`** — the weekly `+1` roll-over was applying even on a
   Wildcard/Free Hit gameweek, inflating the derived free-transfer count by 1 every time a chip
   was played (and compounding forward through later weeks). Real FPL rule: a chip week leaves the
   count unchanged. Fixed; `tests/test_free_transfers.py`'s two chip-week cases (previously pinned
   to the buggy incremented value) now assert the correct kept value.
2. **`engine/score.py`'s `form == 0` fallback** — fired any time `form` was exactly 0, not just
   pre-season, so a genuine mid-season scoring slump got silently overridden by a stale season-long
   `points_per_game` average. Gated on `finished == 0` (season stage) instead. New
   `tests/test_score.py` added — this project had no dedicated scoring-formula test file before.
3. **`engine/score.py` + `engine/weight_scheme_backtest.py`'s ownership term** — added after `injury_mult` had
   already been applied, so a confirmed-out player (`chance_of_playing_next_round == 0`) still
   carried a positive score from ownership alone. Now the whole prediction (including ownership) is
   scaled by `injury_mult`. See `records/scoring_backtest.md`'s "Formula correction" entry for the
   before/after GW1 backtest numbers — only Conservative's metrics moved (RMSE 4.30→4.24, bias
   +0.97→+0.40), recommendation unchanged.

**Not applied in this pass** (subagent attempts hit an environment issue — worktree isolation
branched from an unrelated `master` fork instead of this session's branch, so 3 of 5 planned fixes
were re-derived and applied directly instead of merged): two documentation fixes remain queued —
adding a verification-loop step to `.claude/skills/fpl-weekly-review/SKILL.md` and pointing
`.claude/skills/gw-backtest/SKILL.md` at `engine/weight_scheme_backtest.py` instead of describing
hand-computation.

**Test status:** `pytest tests/ -q` — 42 passed (was 38; +4 from the new `tests/test_score.py`).

**Superseded note (added during the `master` reconciliation):** by the time this branch merged into
`master`, item 2 above had already been independently and more thoroughly fixed there (ownership
was moved out of `score` entirely into a separate `tiebreak` field, never re-added) — so item 2's
fix did not carry forward into the merged `engine/score.py`. Item 1 (the `form == 0` gate) was
still a live bug on `master` and was ported forward as-is.


## GW3 — 2026-09-01

**Decision:** Transferred Enzo Fernández (MID, Chelsea, £6.9m) → Rayan Cherki (MID, Man City,
£7.7m). Held the optimizer's suggested second transfer (Marcos Senesi → Semi Ajayi).

**Hit taken:** 0 (1 free transfer used, 1 free transfer was available — no hit).

**Reasoning:**
- **Enzo → Cherki (taken):** Enzo has played only 25 minutes combined across GW1-GW2 despite
  carrying no injury/rotation flag (`status: a`, no news) — a genuine squad-role signal (he isn't
  starting for Chelsea), not a form dip the model should be second-guessing. Cherki has started
  and delivered in his 2 appearances (22 total points, 11.0 form) with an excellent GW3 fixture
  (Man City home vs newly-promoted Coventry, FDR 2) against Enzo's brutal one (Chelsea away at
  Arsenal, FDR 5). The `fpl` MCP's own transfer analysis called this "⚖️ Consider — close call,"
  not a clear buy, but the underlying driver (Enzo's minutes, not a scoring streak) is a stronger
  basis than the raw score gap alone.
- **Senesi → Ajayi (declined, overriding the optimizer):** `engine.optimize.recommend_transfers`
  picked this as part of a 2-transfer, -4 combo with a net score of 78.493 vs 76.631 for the
  1-transfer-only option — only a +1.862 edge after the hit. **Declined it anyway.** Both Ajayi
  (153 min) and Cherki (108 min) are 2-game samples this season — the same small-sample
  overfitting risk flagged repeatedly in this project (`records/scoring_backtest.md`'s GW1
  backtest, and the GW2 decision above declining a similar-shaped Sangaré/De Cuyper swap). Taking
  a second thin-sample bet on top of the first, for a marginal net gain that doesn't clear
  `config/settings.md`'s hit-tolerance bar ("only take a -4 hit if the predicted gain over the next
  3 gameweeks exceeds 4 points combined" — `recommend_transfers` only optimizes a single gameweek,
  so it has no 3-gameweek projection to actually confirm that threshold), isn't justified.
- **Tarkowski:** now starts. Verified via the `fpl` MCP directly: 90 minutes both gameweeks, a goal
  and a clean sheet split across GW1 (6 pts) and GW2 (12 pts), 9.0 points-per-game over the last 2
  real games — a genuine, verified return, not a fluke, and exactly the pattern the GW1/GW2 reviews
  flagged as a recurring, costly bench mistake (see `gameweek_reviews.md`). Van Dijk and Senesi,
  both quieter the last 2 weeks, move to the bench instead.
- **Captain/Vice:** `engine.optimize.best_lineup` auto-selected **Cherki as captain** (10.23
  predicted, easiest fixture of the front six) and **João Pedro as vice** (9.20 predicted, 69.7%
  owned — the safe, high-ownership fallback if Cherki doesn't start or is subbed). Kept both as
  selected: Cherki's fixture edge is real and he is a fully nailed City starter despite the low
  total-minutes count (early season, not a rotation risk), and João Pedro's tougher fixture
  (away at Arsenal, FDR 5) makes him the safer vice than captain pick this week.
- **Favourite-club (Chelsea) loyalty report** (`config/settings.md` mode: `report`, not a
  constraint): 1 of 3 Chelsea slots already filled for free (João Pedro). Forcing a 2nd Chelsea
  player (Enzo, undoing this transfer) would cost 0.689 predicted points; forcing a 3rd (adding
  Cole Palmer) would cost 5.957. Not taken — reported only, per settings.

**Optimizer net score (post-hit):** 76.631 (1-transfer squad, 0 hit) — declined the higher raw
82.493/net-78.493 2-transfer option for the reasons above; this is a deliberate override, not a
model error. Prediction recorded to `records/predictions.jsonl` (GW3, predicted_total 85.74).

## GW4 — 2026-09-07

**Decision:** Transferred Igor Thiago (FWD, Brentford, £7.9m) → Alexander Isak (FWD, Liverpool,
£9.0m). Declined the optimizer's second suggested transfer (Senesi → Ajayi).

**Hit taken:** 0 (1 free transfer used, 1 available).

**Reasoning:**
- **Thiago → Isak (taken):** Thiago has 4 points from 3 gameweeks (form 1.3) while playing 262
  minutes — he's starting and simply not producing, which makes £7.9m dead money. Isak has 243
  minutes across the same 3 gameweeks (nailed), form 7.7, 23 points, and a home FDR2 fixture vs
  Fulham. Deliberately justified on **minutes + role + fixture + a 3-gameweek sample**, not on the
  model's `score` gap — see the GW3 review: `form`-driven differences are currently noise. The
  `fpl` MCP rates it "⚖️ Consider — close," with Isak also holding the better 5-game fixture run.
- **Senesi → Ajayi (declined):** the optimizer wanted this as a 2nd transfer for a **-4 hit worth
  +0.46 net predicted points**. That is far inside the model's own measured error (mean error
  -25.64/GW), let alone `config/settings.md`'s 3-gameweek hit-tolerance bar. Declined.
  **Senesi is genuinely dead weight though** — 90 minutes all season, out of the Spurs XI — so he
  is the obvious target for next week's free transfer, without a hit.

**Overrides applied to the optimizer's lineup (both grounded in the GW3 calibration finding):**
- **van Dijk starts over Mukiele.** The model preferred Mukiele on `form` (4.3 vs 3.0) — precisely
  the signal just measured as worse than useless. On the inputs that do predict: van Dijk has 270
  minutes (every minute, nailed) and is **home to Fulham (FDR2)**; Mukiele has 180 minutes (missed
  a gameweek — rotation risk) and is **away to Arsenal (FDR4)**. Also worth recording that the user
  overrode the same call in the other direction in GW3 and was right — van Dijk scored 6 from the
  bench.
- **Captain João Pedro, not the model's pick of Isak.** Both have home FDR2 fixtures, but João
  Pedro has 270 minutes and **72.1% ownership** vs Isak's 19.7% as a player we haven't owned before.
  Under the `safe` profile, and given per-player differentiation is currently noise, the correct
  captain is the highest-floor, highest-ownership pick with an equally good fixture. **Isak takes
  the vice-captaincy.**
- **Not captaining Cherki** (last week's pick, returned 3): 173 minutes across 3 gameweeks is real
  rotation risk at Man City, and GW4 is away to Man Utd (FDR4). He keeps his XI place, not the armband.

**Favourite-club (Chelsea, mode `report`):** João Pedro already fills 1 of 3 slots for free; no
constraint applied, per `config/settings.md`.

**Optimizer net score:** 70.32 (1-transfer squad, 0 hit) vs 70.78 for the declined 2-transfer/-4
option. Recorded prediction for GW4: **75.45** — noting explicitly that this figure is expected to
be **substantially over-stated** given the measured -25.64/GW bias; it is recorded as-is so the
next evaluation measures the *uncorrected* model honestly rather than a quietly fudged number.

**Model calibration — proposed, not yet applied:** the GW3 review documents that raw `form` at this
sample size is beaten by predicting the pool mean for everyone (RMSE 3.135 vs 4.032). Proposed fix
is shrinkage scaled by games observed — `estimate = (n·form + k·prior) / (n + k)` — so `form`
earns influence only as its sample grows, with the prior drawn from a stable quantity (price/
position baseline or last-season ppg). Deliberately **not** applied inside this review: per
`.claude/docs/SCORING.md`, a formula change is `/score-calibrate`'s job and takes effect from the
*next* run, never mid-analysis.

## Model calibration — form shrinkage — 2026-09-07

**Decision:** Applied `FORM_SHRINKAGE_K` to `engine/score.py` — `form` is now shrunk toward a
price-implied prior, weighted by games played, instead of used raw.

**Evidence cited:** GW3 review (`records/gameweek_reviews.md`) measured a systematic -25.64/GW
calibration error across the 2 evaluated gameweeks, traced to `form` carrying no usable signal at
2-3 games' sample size — raw form (RMSE 4.032) scored worse than a naive price+position prior
(3.266), which itself lost to a flat pool-mean (3.135). This is a single backtest transition
(GW1-2 → GW3 predictions), so per `.claude/docs/SCORING.md`'s own precedent (the GW1 weight-scheme
backtest's explicit re-confirm caveat), **treated as a first data point, not fully proven** — but
the direction (raw form is currently harmful, not just weak) was unambiguous enough, and the cost
of leaving a measured -25.64/GW bias unaddressed for another week was judged higher than the risk
of a K value that needs revisiting.

**Change:** `form = (finished*raw_form + K*price_prior) / (finished + K)`, `K = 10`. Re-validated
end-to-end (not just the isolated backtest) by rebuilding the exact `price_baselines`/`baseline_ppg`
code path against real GW1-3 data: RMSE 4.032 → 3.274. `preseason.price_baselines` gained an
optional `min_minutes` parameter (default 900 unchanged) so `score.py` can fit an in-season prior
at a games-scaled threshold instead of waiting for a full season's minutes.

**Expected impact, projected against GW1-3:** the fix is corrective, not scheme-swapping — it
doesn't change *what* the formula optimizes for, only how much weight noisy early-season form
gets before it's earned that weight. GW4's recommendation was re-run under the corrected formula:
the same transfer (Thiago → Isak) held, the 2-transfer/-4 option that looked marginally attractive
under the old formula (+0.46 net) is now clearly rejected (net 53.54 vs 56.40 for 1 transfer), and
**van Dijk now starts on the model's own merit** — matching the manual override applied by hand in
GW3/GW4 review without needing one. That convergence is itself a useful sanity check on the fix.

**Takes effect:** immediately for this GW4 recommendation (re-recorded to `records/predictions.jsonl`,
superseding the pre-fix GW4 prediction of 75.45) — not retroactively re-scored against GW1-3's
already-logged results, which stay exactly as recorded.

**Tests:** `tests/test_score.py` (3 new: shrinks toward the prior, fades as `finished` grows, no
shrinkage when a position's prior can't be fit) and `tests/test_preseason.py` (1 new: the
`min_minutes` override). Full suite: 149 passed (was 145).

## GW4 — WILDCARD PLAYED — 2026-09-07

**Decision:** Played Wildcard #1 (first use this season, both still available before this). Full
squad rebuild — 14 of 15 players changed, kept only Bryan Mbeumo.

**New squad (£99.8m of £99.9m budget):**
GK: Tzolakis (HUL), Kinsky (TOT) · DEF: Calafiori (ARS), Ajayi (HUL), Mendy (HUL), Thomas (COV),
Davis (IPS) · MID: Palmer (CHE), Gakpo (LIV), Mbeumo (MUN), Rogers (CHE), Ødegaard (ARS) · FWD:
Haaland (MCI), Isak (LIV), Emersonn (IPS)

**Starting XI (GW4):** Haaland (C), Palmer (VC), Gakpo, Isak, Rogers, Mbeumo, Ødegaard, Calafiori,
Ajayi, Tzolakis, Thomas (COV) — bench: Mendy, Emersonn, Davis, Kinsky.

**Reasoning:**
- **Why wildcard, why now:** the scoring model was measurably broken for the first 3 gameweeks
  (see GW3 review — mean calibration error -25.64/GW, form carrying negative predictive value at
  small sample sizes) and was only fixed this session (`FORM_SHRINKAGE_K`). The squad built under
  the broken model was never properly optimized to begin with. Both Wildcards were unused, and
  it's only GW4 — early enough that a reset pays off over most of the season, with a full second
  Wildcard still in reserve for a later double-gameweek or another strategic moment.
- **Quantified case:** 6-GW horizon-scored rebuild (`engine.score.horizon_scores`, unconstrained
  `optimal_squad` at the current squad's full value+bank) projects **379.8 pts over GW4-9 (63.3/GW)**
  vs **332.2 (55.4/GW)** for holding and taking the incremental Thiago→Isak transfer instead — a
  **+47.5pt / 6-week gap**. GW4 alone: 61.28 predicted XI vs 54.63 for the incremental plan.
- **Verified before selecting, not just optimizer-trusted:** every incoming cheap enabler
  (Ajayi, Mendy, Tzolakis — Hull; Thomas — Coventry; Davis, Emersonn — Ipswich) checked directly
  against bootstrap for `starts`/`minutes`/`status`/`news` — all 3/3 starts, full minutes, fully
  fit, no news. This is the standard "cheap enablers + premiums" wildcard shape (fund Haaland/
  Palmer/Isak/Gakpo/Rogers/Ødegaard off the cheapest genuinely-nailed defenders/GK available), not
  a repeat of the small-sample gambles this project has previously (correctly) declined.
- **Concentration-risk adjustment (user-flagged):** Hull's GW4 fixture is away at Chelsea (FDR4) —
  their single toughest match in the GW1-9 window (GW5-9 run: NEW/EVE/FUL/BRE/IPS, nothing above
  FDR3). The optimizer's unconstrained pick had **3 Hull assets** (Ajayi, Mendy, Tzolakis) all
  exposed to that one match — real correlated downside (a heavy Chelsea win drags all three down
  together) that a per-player expected-value model doesn't price in. **Started Bobby Thomas (COV,
  DEF, id 173 — home vs Brighton, FDR2) over Mendy (HUL)** instead: both already owned, a
  zero-cost lineup swap, for a measured **0.21-point** expected-value cost. Kept Ajayi and Tzolakis
  starting — exiting Hull entirely would give up more expected value than a one-off tough fixture
  in an otherwise strong run justifies.
- **Bug caught and fixed during this process:** "Thomas" collides between Bobby Thomas (COV, DEF,
  id 173, score 3.92) and Sorba Thomas (HUL, MID, id 642, score 0.48) — a name-keyed lookup
  silently selected the wrong one while building the adjusted lineup (would have started a
  0.48-score Hull midfielder believing it was the intended Coventry defender). Caught before
  logging by cross-checking team/position, not name. Exactly the `web_name` collision
  `CLAUDE.md`/`fpl-weekly-review` already warn about (14 known collisions in the pool) — worth a
  standing reminder to resolve any player by `element_id`, never by display name alone, in any
  future ad hoc script.

**Optimizer net score:** not hit-adjusted — Wildcard transfers are free regardless of count.
Recorded prediction for GW4: **68.83** (up from the pre-wildcard incremental plan's 60.57,
itself already down from the pre-calibration-fix 75.45 — each number in that chain reflects one
fewer known flaw, not the same squad getting luckier).

## GW4 — Wildcard finalized — 2026-09-10

**Decision:** Confirmed the wildcard lineup discussed over the past several turns, with one
change from the user's app squad: **Saka → Palmer** (£9.5m → £9.6m, same-price swap, no
defensive changes required). Elanga, Hall, and the rest of the defense kept as the user set them.

**Reasoning for Saka → Palmer:** consistently the better pick across every measure this session —
+2.44 pts this week's XI (58.19 vs 55.75), +12.7 pts over the 6-GW horizon (365.4 vs 352.7),
£0.1m within the existing bank. Saka's case (elite underlying threat=147, penalty duty) was real
but didn't close the gap even generously computed; see the prior turn's dig-in for the full
comparison against Ødegaard/Mbeumo too.

**Champions League check (this week's UEFA fixtures, per user's request):** re-verified all 15
squad players fresh against bootstrap `status`/`chance_of_playing_next_round`/`news` rather than
assuming rotation risk from the European-competition list alone. Result: **Gakpo (LIV) has a
fresh thigh injury — status `d`, 75% chance of playing** — the only flag found across the squad.
Arsenal (Raya, Calafiori) and Man City (Haaland, Ndiaye) — both in this week's Champions League —
came back clean (status `a`, no news). Gakpo's `score` already
reflects the 75% discount (4.73, down from ~6.3 undiscounted) and still clears the bench
alternatives (Ndiaye, Davis, Emersonn), so he stays in the XI — no forced change, but worth a
final check closer to Saturday's deadline in case his chance drops further.

**Favourite-club (Chelsea, mode `report`):** 2 of 3 slots now filled for free (Rogers, Palmer) —
no constraint applied, per `config/settings.md`.

**Recorded prediction:** GW4 total 65.75 (XI 58.19), captain Haaland, vice Palmer.

## GW4 — Final confirmation, matches live app — 2026-09-11

**Decision:** Squad now matches the live app exactly, confirmed against the screenshot the user
shared. **Captain: Isak** (user's explicit final call, overriding the model's own pick of Haaland).

**Captaincy reasoning (both sides considered):** Isak has FDR2 (home vs Fulham); Haaland has FDR4
(away at Man Utd — the joint-hardest fixture in the squad, alongside Ajayi's Hull-at-Chelsea trip).
The model's `score` already prices in that gap (Haaland 7.55 vs Isak 5.98 — `ease_mult` is built
directly from FDR) and still ranks Haaland's captaincy 1.57 points ahead net of the fixture
discount, because his standalone scoring level clears the gap. **This is not the model missing a
signal — it's a real, informed tradeoff between expected value (Haaland) and a safer floor (Isak),
and the user chose the floor.** Logged as the user's deliberate call, not a correction.

**Final squad (matches app, £99.1m spent):**
GK: Raya (ARS), Kinsky (TOT) · DEF: Thomas (COV), Calafiori (ARS), Hall (NEW), Mykolenko (EVE),
Ajayi (HUL) · MID: Ndiaye (MCI), Saka (ARS), Rogers (CHE), Elanga (NEW), Scott (BOU) ·
FWD: Isak (LIV, C), Haaland (MCI), Emersonn (IPS)

**Starting XI (3-5-2):** Raya; Thomas, Calafiori, Hall; Ndiaye, Saka, Rogers, Elanga,
Scott; Isak (C), Haaland — bench: Kinsky, Mykolenko, Ajayi, Emersonn (V: Saka).

**Note on bench:** Ajayi (HUL) is benched in favour of Ndiaye starting — the model's own
`best_lineup` from this same 15 would swap them (+0.48 pts) but that re-introduces the Hull/Chelsea
concentration risk already flagged this week. Left as the user set it — a deliberate, not
overlooked, choice.

**Recorded prediction:** GW4 total 61.45 (XI 55.47). This supersedes the earlier GW4 entries in
`predictions.jsonl` (75.45 pre-calibration-fix → 60.57 → 65.39/68.83 wildcard iterations → 65.75
Palmer version → **61.45 final, matching the actual live squad**) — the one that will be measured
against the real result once GW4 finishes.

## GW5 — 2026-09-15 — Elanga out (injured), Barnes in. Free transfer, no hit.

**Deadline:** Fri 18 Sep, 17:30 UTC. Bank £0.0m, squad value £100.3m, 1 free transfer.
Chips remaining: Wildcard #2, Free Hit, Bench Boost, Triple Captain.

**Transfer: Anthony Elanga (NEW, £6.2m) → Harvey Barnes (NEW, £6.0m), free, 0 hit.**
Elanga is flagged `status = i`, "Unspecified injury — Unknown return date",
`chance_of_playing_next_round = 0` — his score is a hard 0.0 and the optimizer had already
auto-benched him. Barnes is the same club, £0.2m cheaper, fit, and scores 4.30. The direct XI gain
is small (+0.56, 63.30 → 63.86) because Elanga wasn't starting anyway; the real point is that an
injured player with no return date is dead weight in a 15-man squad and the replacement is free.
No hit-tolerance question arises at 0 cost.

**Captain Haaland (7.73), vice Palmer (6.42) — the model's own top two, no override this week.**
Unlike GW4, there is no fixture-vs-score conflict to resolve: Haaland is home to Sunderland (FDR2),
while Isak is away at Bournemouth (FDR3) and scores 5.15. The model's pick and the easier fixture
point the same way, so the reasoning that produced the GW4 Isak armband does not apply. That
override cost 7 points (see `gameweek_reviews.md`'s GW4 entry) — taking the model's pick here.

**Chelsea (favourite club, `config/settings.md` mode `report`, floor off):** 2 of 3 slots already
filled for free by Palmer and Rogers. Forcing a 3rd would cost **0.50 predicted points** (Mykolenko
→ a third Chelsea asset) — cheap, but it is a real cost with no predictive upside, so the floor
stays off.

**Starting XI (4-4-2):** Raya; Calafiori, Mykolenko, Ajayi, Hall; Scott, Rogers, Palmer (VC),
Barnes; Isak, Haaland (C) — bench: Kinsky, Thomas, Tzolis, Emersonn.

**Recorded prediction:** GW5 total **63.86** (XI 56.13). Verify against
`get_entry_picks(1669770, 5)` after the deadline before treating it as final — the GW4 entry was
logged as matching the live app when it did not.

**League context:** the user is 20th of 20 in FPL@Parkway on 221, 19 points behind 19th and 37
behind 14th. The deficit was banked in GW1-GW3 under the miscalibrated model; GW4's 64 was roughly
par for the league. No strategy change recommended yet — see the note below.

**Risk profile stays `safe` for now.** 19 points over the 34 remaining gameweeks is 0.56 pts/GW,
which is recoverable by ordinary consistency; switching to `differential` this early adds variance
that is as likely to widen the gap as close it. The case for differentials is a function of gap
size *relative to gameweeks left*, and at GW5 there is far too much season remaining for that trade
to be worth it. Reassess around GW12: if the gap to mid-table is still >30 points then, variance
becomes the rational play and `config/settings.md` should move to `balanced` or `differential`.

### GW5 revision — 2026-09-15 — user's call: Isak → João Pedro instead

**Supersedes the Elanga → Barnes entry above.** User is removing Isak and bringing in João Pedro
(element_id **165**, CHE, FWD, £7.8m — not to be confused with Costinha/João Pedro Loureiro da
Costa, id 119, a BHA defender; a name-keyed lookup would have picked the wrong one).

**The swap is score- and fixture-neutral.** João Pedro 5.185 vs Isak 5.147 — +0.04, inside noise.
Both away, both FDR3 (CHE at Brentford, LIV at Bournemouth). Nothing is gained or lost on the
players themselves.

**The justification is the £1.3m it frees, and the ordering.** Selling the expensive player first
means GW6's *forced* Elanga replacement can be a premium midfielder rather than a £6.0m one:

| Ordering | GW5 | GW6 | End state |
|---|---|---|---|
| Barnes first (model's) | Elanga → Barnes (63.86) | Isak → João Pedro | 63.90, £1.3m idle |
| **User's** | **Isak → João Pedro (63.34)** | **Elanga → Gakpo £7.2m** | **64.70** |

Same two transfers, no hits either way. The user's ordering costs 0.52 this week (Elanga's dead
slot is carried one more gameweek) and returns **+0.80/week** thereafter. Accepted.

**This is conditional on GW6 actually spending the freed cash.** Elanga → Gakpo (5.09) or Ødegaard
(4.96). If the £1.3m sits idle the decision is -0.52 instead of +0.80. Gakpo is `status a` with no
news as of today — his GW4 thigh knock has cleared — but re-check at the GW6 deadline.

**Rejected: doing both this week.** -4 hit → net 59.90, worse than either single move, and it fails
the hit-tolerance rule in `config/settings.md` (needs >4 pts over 3 GWs).

**Recorded reasoning note.** Isak returned 2 pts in GW4 and burned the armband. That is *not* the
basis for this move and is deliberately not logged as such — GW3's analysis measured recent points
as carrying negative predictive value at this sample size, and the model rates the two forwards
level. The move is justified by the cash it unlocks. Keeping this distinction straight matters for
the calibration record.

**Side effect:** ends at **3 ARS** (Raya, Calafiori, Tzolis) and **3 CHE** (Palmer, Rogers, João
Pedro) — both at the FPL club cap, constraining future moves. It does take the favourite-club
preference to its full 3 slots at effectively zero cost, against the 0.50 the loyalty report priced.

**Starting XI (4-3-3):** Raya; Calafiori, Hall, Mykolenko, Ajayi; Palmer (VC), Rogers, Scott;
João Pedro, Haaland (C), Emersonn — bench: Kinsky, Thomas, Tzolis, Elanga.
Emersonn starts ahead of Tzolis because Elanga's 0.0 leaves only four usable midfielders.

**Recorded prediction:** GW5 total **63.34** (XI 55.61). Captain Haaland, vice Palmer — unchanged.

## Strategy change — 2026-09-16 — `risk_profile: safe` → `differential`

**User's actual target is top 5 of FPL@Parkway, not merely climbing off 20th.** Pulled the full
league table (`fpl_get_league_standings`, league 218260, 22 managers) rather than relying on the
partial screenshot from GW4:

| Rank | Total | GW avg |
|---|---|---|
| 1 (Ina rolla coaster) | 334 | 83.5 |
| 5th cutoff (~rank 4-6, tied at 311) | 311 | ~78 |
| **20th (ScorpionFC)** | **221** | **55.25** |

Top-5 cutoff is ~311, not the 240 (19th) used in yesterday's "recoverable by ordinary consistency"
read. **The real gap is 90 points, at a pace deficit of ~24.6 pts/GW** against the current top-5
average (79.8 vs 55.25). Holding pace does not close this gap - it grows it, since the teams ahead
are themselves scoring at a much higher clip than 19th-place-adjacent teams. The earlier GW5 note
("19 points over 34 gameweeks... reassess at GW12") answered the wrong question - it was sized
against 19th, not the user's actual target.

**A `safe` risk profile cannot close a 24.6 pts/GW deficit against the field's own strong pace.**
High-ownership, low-variance picks track the field; they don't overtake it. Closing this gap
requires picks with a higher ceiling than template ownership implies, even at the cost of a higher
floor of bad weeks.

**Changed `config/settings.md`'s `risk_profile` from `safe` to `differential`** —
`ownership_weight` flips from +1.0 to -1.0 in `engine/score.py`'s `tiebreak` term (`score.py`
line 354). This is the only intended lever for this change per `CLAUDE.md`; no other file touched.
`tiebreak` stays outside `score` itself (predicted points), so `predictions.jsonl` calibration
tracking is unaffected by this change - only which near-tied player the optimizer prefers.

**Immediate effect: none this gameweek.** Re-ran `best_lineup` on the already-set GW5 squad under
both profiles - captain (Haaland), vice (Palmer), and bench are identical, because the profile only
resolves near-ties within a fixed squad and this squad has none close enough to flip. The change
will show up in future transfer/optimal-squad recommendations, not retroactively in GW5.

**What this implies going forward, stated plainly so it isn't re-litigated ad hoc each week:**
- Take a -4 hit more readily when net (hit-adjusted) EV is clearly positive - the hit-tolerance
  bar in `config/settings.md` (">4 pts over 3 GWs") stays as the literal rule, but under a top-5
  target the "tolerance" side of that judgment should lean toward taking the hit, not declining it,
  when the swap is close.
- Chips (Wildcard #2, Free Hit, Bench Boost, Triple Captain - all four still available) should be
  timed for maximum swing (double gameweeks, fixture swings), not held as insurance.
- This raises variance in both directions - some weeks will score worse than `safe` would have.
  That is the accepted cost of a top-5 push, not a sign the change was wrong.
- Re-check the actual gap-to-top-5 trend every few gameweeks (not just gap-to-19th) - if
  `differential` isn't closing it by, say, GW10-12, that itself is information worth logging.

## GW5 — 2026-09-17 — reversal: keep Isak, Elanga → Groß instead

**This reverses the 2026-09-15 Isak → João Pedro decision.** Not new information about either
player — the risk_profile switch to `differential` made yesterday afternoon changes which trade is
correct.

**Why the switch flips this specific trade.** Under `safe`, Isak (5.147) and João Pedro (5.185)
scored within noise of each other, so the free-cash sequencing argument (sell the expensive player
now, spend it on a premium Elanga replacement in GW6) carried the day. Under `differential`
(`ownership_weight` -1.0), ownership moves from a mild plus for the high-owned pick to a penalty:

| | Ownership | Score (safe) | Score (differential) |
|---|---|---|---|
| Isak | 21.9% | 5.147 | **5.318** |
| João Pedro | 74.8% | 5.185 | **4.148** |

The two were a coin flip under `safe`. Under `differential` the gap is 1.17 points and Isak is
unambiguously the better hold — he was never a sell candidate, the strategy underneath him changed.

**The actual free transfer: Elanga (454) → Pascal Groß (124, BHA, £5.7m), free, 0 hit.** This is
what the original plan should have targeted all along - a genuine differential (19.5% owned) with
elite underlying data: 90 minutes in all 4 gameweeks, returns of 2/13/1/17. Net effect: **+0.645
over holding** (65.945 vs 65.300), and it clears the injured dead-weight bench slot the same way
last week's plan intended.

**Flag on Groß: this week's fixture is poor** (Brighton at home to Arsenal, FDR4) - buying into a
tough fixture is usually the wrong signal, but his nailed minutes and returns outweigh it in the
differential-weighted score. Worth re-checking after this fixture specifically, since one bad week
against a genuinely tough opponent isn't informative either way.

**The GBP1.3m cash-freeing plan from the GW5 entry above is abandoned.** It was built on Isak being
a marginal hold; under the corrected valuation he isn't, so there's no reason to sell him to fund a
different position.

**Chelsea loyalty (mode `report`):** still 2/3 slots free (Palmer, Rogers). Forcing a 3rd now costs
**1.198** predicted points (up from 0.496 pre-differential - the unconstrained optimum itself moved
under the new weighting). Floor stays off.

**Bench call - Hall over Tzolis, unresolved user input carried forward as the model's own pick.**
Flagged last session (Hall: 4/4 starts, 359 min, home v Hull FDR2, score 4.32; Tzolis: 3/4 starts,
290 min, away FDR3, score 3.59) and no override was given. Both are 14.4% owned, so `differential`
doesn't distinguish them - Hall wins on scoring merit alone and starts.

**Starting XI (3-4-3):** Raya; Calafiori, Hall, Mykolenko; Palmer (VC), Rogers, Scott, Groß;
Isak, Haaland (C), Emersonn - bench: Kinsky, Thomas, Ajayi, Tzolis.

**Recorded prediction:** GW5 total **65.945** (XI 58.226) - supersedes the 63.342 entry.

## GW5 — 2026-09-17 — correction: the Isak→JP transfer was already live, can't be undone for free

**The reversal recommended above (keep Isak, transfer Elanga→Groß) assumed the Isak→João Pedro
move could still be swapped back for free. It can't** — the user had already executed it in the
live app. Free transfers don't bank; reversing it now costs a second transfer this gameweek, i.e.
a -4 hit.

**Ran the actual hit-adjusted comparison on the live squad** (João Pedro in, Elanga still rostered,
1 free transfer already spent):

| Option | Raw | Hit | Net |
|---|---|---|---|
| **Hold as-is** | 64.13 | 0 | **64.13** |
| -4: reverse to Isak only | 65.30 | 4 | 61.30 |
| -4: fix Elanga → Groß only | 64.78 | 4 | 60.78 |
| -8: both | 65.95 | 8 | 57.95 |

**Holding wins outright.** Neither the Isak/João Pedro ownership gap (~1.17 pts, the reason the
reversal was recommended in the first place) nor Elanga's dead bench slot (~0.65 pts) clears
`config/settings.md`'s hit-tolerance bar (>4 pts over 3 GWs) alone, and they don't clear it combined
either. This is exactly the situation that rule exists for: a real, measured edge that is smaller
than the cost of acting on it immediately.

**Decision: hold the live squad.** João Pedro stays (the earlier "reverse to Isak" recommendation
is retracted — it was correct in isolation but never accounted for the hit cost of undoing an
already-made move). Elanga → Groß becomes **GW6's free transfer** instead, at zero cost.

**Starting XI (4-3-3), forced by squad composition (Groß not owned, Ajayi now needed to make up a
4th defender since only 3 usable midfielders remain with Elanga dead):** Raya; Calafiori, Hall,
Mykolenko, Ajayi; Palmer (VC), Rogers, Scott; João Pedro, Haaland (C), Emersonn — bench: Kinsky,
Thomas, Tzolis, Elanga.

**Recorded prediction:** GW5 total **64.13** (down from the 65.945 hypothetical) — this is the
number that reflects what's actually been submitted, not what would have been optimal from a clean
slate.

**Lesson for next time:** confirm whether a recommended reversal is still free *before* proposing
it — "keep Isak" was right as scoring advice and wrong as an actionable instruction once the
transfer window on the live app had already closed on that swap.

## GW6 — Elanga → Groß executed, differential strategy — 2026-09-22

**GW5 result reviewed first (full detail in `gameweek_reviews.md`): predicted 64.13, model-recomputed
actual 50, real entry score 43 (a lineup-recording discrepancy, not a live-team change — see the
review entry). Error -14.13, the worst since GW3.**

**Transfer:** Elanga (injured, `status i`, unknown return, score 0.0) → Pascal Groß (BHA, £5.8m,
score 5.516) — the conditional plan flagged in the GW5 entry, executed now that it's this week's
free transfer. 0 hit, 1 of 1 free transfers used. Frees ≈£0.3m (Elanga sold £6.1m, Groß £5.8m) —
bank moves from £1.2m to ≈£1.5m.

**Starting XI (4-4-2):** Raya; Calafiori, Thomas, Mykolenko, Hall; Scott, Groß, Rogers, Palmer;
Emersonn, Haaland (C) — bench: Tzolis, João Pedro, Ajayi, Kinsky.

**Captain:** Haaland (411) — model's own top scorer (6.807) even net of the fixture discount for
MCI away at Liverpool (FDR4). The `fpl` MCP's general captain-rec tool ranks Haaland 4th behind
Hall/Calafiori/Thomas (all home vs weak sides, FDR2), but the gap is modest (19.9 vs 18.1 on its own
scale) and doesn't clear the bar for overriding the model's own pick. **Vice:** Raya — the model's
2nd-highest scorer in the XI (5.836, ARS home v Leeds, FDR2); not the usual outfield vice pick, but
no concrete reason to override.

**Availability check:** Palmer and João Pedro are both `status d` (75% chance of playing — muscular
/ knee, respectively). Already priced into their scores via the chance-of-playing discount; no
further action.

**Favourite club (Chelsea, mode=report):** squad already carries 3 Chelsea players (Rogers, Palmer,
João Pedro) — the FPL cap. Forcing more isn't possible; the preference is already maxed for free.

**Predicted total:** 61.187 (XI 54.38).

**Deadline:** GW6, 2026-10-10 10:00 UTC — over two weeks out (no rush this run). Advisory only, user
makes the move in-game.

**League-leader comparison, added this run (new standing step, see `SKILL.md` 7a):** GW5 standings
— Rahul Ohri (ScorpionFC) 21st/22, 264 pts, 43 GW5 pts; league leader Joe Thomas ("Ina rolla
coaster") 1st, 378 pts, 44 GW5 pts. Top-5 cutoff is now 362 (Pushkar Dwivedi, rank 5) — gap 98,
up from 90 at GW4. `fpl_compare_managers` for GW5: **same captain both sides (Haaland x2), and a
near-identical GW5 score (43 vs 44)** — this was not a bad-gameweek problem. Common players:
Calafiori, Rogers, Haaland. Joe Thomas's differentials: Gibbs-White, Slater, Gvardiol, B.Fernandes,
Kinsky, none of which score above our current picks in the model. **Reading:** the 114-point overall
gap (378 vs 264, using current totals) is banked from earlier gameweeks (GW1-3, pre- and mid-fix
model over-prediction) and season-long consistency, not from this week's picks — GW5 itself was a
wash against the leader. Nothing actionable from this week's differentials specifically; re-check
next run whether the gap trend (90 → 98) keeps widening.

## /fixture-run — GW6-9 rotation risk — 2026-09-22

Run for the current squad's clubs (post Elanga→Groß). Ease read (`engine.score.fixture_ease`,
GW6-9, decay-weighted):
- **Easy:** Arsenal (Raya, Calafiori, Tzolis) — LEE(H), NFO(A), EVE(H), then a tough LIV(A) closing
  it out. Coventry (Thomas) and Newcastle (Hall) soft throughout.
- **Medium:** Chelsea (Rogers, Palmer, João Pedro), Everton (Mykolenko), Hull (Ajayi), Ipswich
  (Emersonn).
- **Hard:** **Man City (Haaland, current captain)** — LIV(A) this week, AVL(A) in GW8, two of the
  toughest single fixtures in the whole set. Also Brighton (Groß) and Spurs (Kinský, bench).

**Rotation risk (Champions League, via WebSearch since FPL's own fixture data is PL-only):**
Arsenal and Man City are both in the 2026/27 Champions League. Matchday 2 (13/14 Oct) lands 3-4
days before GW7's deadline (17 Oct), and Matchday 3 (20/21 Oct) lands 2-3 days before GW8's
deadline (23 Oct) — both raise rotation risk specifically for Raya/Calafiori/Tzolis and Haaland in
**GW7 and GW8**, on top of the fixture difficulty above. Bournemouth (Scott, Europa League) and
Brighton (Groß, Conference League) carry the same general midweek-fixture cadence through this
window; exact dates not pinned down (not pursued further — ad-hoc per `fixture-run`'s own scope).

**Not acted on this run** — no transfer or captain change made off this alone; flagging for the
GW7/GW8 weekly reviews, particularly if Haaland's minutes look shaky closer to either deadline.

## GW6 re-run — 2026-10-07

- **Decision:** unchanged — Elanga (injured, 0%) → Groß, 1 free transfer, no hit (net 56.66). Still
  advisory; the entry's picks still show Elanga until the user acts.
- **Captain/vice:** re-scored on fresh data: Groß (7.74) captain, Haaland (6.77) vice — a flip from
  the 09-22 record (Haaland C / Raya V). Optimizer top pick followed, no override. Haaland is away
  at LIV (FDR4), so the call is low-regret either way.
- **Flags:** Palmer and João Pedro 75%, Mykolenko 75%, Tzolis 75%, Scott 50% (latter two bench).
- **Chelsea loyalty:** already at the 3-player cap; forcing 1/2/3 costs 0.
- **League (FPL@Parkway):** 21st of 22, 264 pts; 98 behind 5th (362), 114 behind leader (378). GW5
  vs leader: both captained Haaland, 43 vs 44 — a consistency gap, not one bad week. Leader's
  differentials: Gibbs-White, Slater, Gvardiol, B.Fernandes.
- **GW6 predicted total:** 62.92 (re-recorded in predictions.jsonl; latest wins).

## GW6 deadline check — 2026-10-10 (T-50 min)

- **Decision:** hold. 0 FT remaining after Elanga→Gross; optimizer finds no hit worth taking (net 58.74, 0 transfers).
- **Lineup change (urgent):** Tzolis is in the submitted XI but ruled out (hamstring, 0%, back ~24 Oct). Mykolenko 75% (leg).
  Recommend 4-3-3: start Thomas + João Pedro over Tzolis + Ajayi; bench order Kinsky, Ajayi, Tzolis, Scott (Ajayi first as Mykolenko cover).
- **Captain/vice:** Gross (7.74) / Haaland (6.77), unchanged.
- **Loyalty:** CHE already 3/3 (Palmer, Rogers, João Pedro) — floors cost 0.
- **League:** no new finished GW since the 2026-10-07 GW5 comparison; not re-run.
- Env note: pulp 3.x breaks `best_lineup` (`LpVariable(cat=...)`); pinned `pulp>=2.8,<3` in pyproject.

## GW7 scan — 2026-10-15 (deadline 2026-10-17 10:00Z)

- **Recommendation (advisory):** 2 FT, no hit (net 61.22 vs 53.21 hold): Mykolenko → Dasilva (COV), Tzolis (out, back 1 Nov) → Cunha (MUN). Scott (0%) stays on bench; Cunha captain, Haaland vice.
- If only 1 FT is actually available, do just one: Mykolenko → De Cuyper (net 57.2).
- Chelsea loyalty: already 3/3, floors cost 0.

## GW7 correction — 2026-10-15 (user confirms 1 FT, not 2)

- **Recommendation (advisory):** Mykolenko → De Cuyper (BHA), 1 FT, no hit. Predicted 63.2. Haaland C, De Cuyper V. Plan Tzolis → Cunha with GW8's free transfer.
- Taking a -4 now to also do Tzolis → Cunha predicts 62.9 for GW7 (no gain). Over GW7–9 it predicts +7.3 vs the 1-transfer squad *held*, but most of that gain comes back free by doing Cunha in GW8, so the hit isn't worth it.
- Chips: Free Hit would predict 73.6, Triple Captain 70.0 and Bench Boost 68.6, each a +5–10 gain. Holding them for double gameweeks.

## GW7 deadline check — 2026-10-17 (T-68 min)

- No GW7 transfer made yet. Mykolenko down to 50% (leg). Re-score unchanged: Mykolenko → De Cuyper, 1 FT, no hit (predicted 63.3). Haaland C / De Cuyper V. Bench Ajayi first, Tzolis and Scott (both 0%) last.

## GW8 scan — 2026-10-23 (deadline 17:30Z)

- **Recommendation (advisory):** Emersonn → Evanilson (BOU, £6.1m), 1 FT, no hit. GW8 predicted 66.5 (hold 63.6). Haaland C, De Cuyper V. Tzolis → Cunha plan dropped: optimizer no longer rates it; Tzolis back 1 Nov.
- 2 transfers (-4: Scott, Tzolis → Rice, Iwobi) only +1.4 over GW8–10, below the 4-pt hit rule.
- Loyalty: CHE 3/3, floors cost 0.
- League: 19th, 397 pts; 102 behind 5th, 118 behind leader. GW7 vs leader: 67–67, both Haaland C; 7 common players. Leader's differentials: Dewsbury-Hall, Konsa, Schade, Gvardiol. Gap is accumulated, not one week.

## GW9 scan — 2026-10-28 (deadline 31 Oct 11:00Z)

- **Recommendation (advisory):** João Pedro (0%, thigh, no return date) → N.Jackson (AVL, £6.8m), 1 FT, no hit. GW9 predicted 60.1 (hold 56.2). Haaland C, Jackson V.
- Planner (5 GW): hits buy +11.2 over GW9–13, but over 3 GWs only +3.6, under the 4-pt hit rule, so no hit. Its no-hit GW9 move matches.
- Loyalty: CHE drops to 2 (Palmer, Rogers); keeping João Pedro as the 3rd would cost 0.6 predicted points.
- League: 20th, 438. 5th (547) is 109 ahead, leader (560) 122. GW8 vs leader: 41–45, both Haaland C. Leader's differentials: Gvardiol, Cherki, Calvert-Lewin, Schade, Konsa.
- Dead weight now three players (João Pedro, Tzolis to 1 Nov, Scott to 8 Nov); Calafiori and Thomas 75%.

## GW9 re-run — 2026-10-30 (deadline 31 Oct 11:00Z)

- **Recommendation unchanged (advisory):** João Pedro → N.Jackson (AVL, £6.8m), 1 FT, no hit; bank £0.2m. XI sum 52.1 + captain 8.0 = 60.1 predicted (hold 55.5). Haaland C, Jackson V. Prediction already recorded 10-28 with identical XI/bench, so not duplicated.
- Planner: hits buy +12.4 over GW9–13 but its GW9 hit (Tzolis → Jackson plus a second move) is not needed; its no-hit move matches the optimizer. Chips: all hold, no blank/double GWs scheduled.
- Flags: Thomas 50%, Calafiori and Tzolis 75%, Scott out (back 21 Nov). Bench cover thin.
- Loyalty: CHE 2/3 (Palmer, Rogers); floors of 1 and 2 cost 0, a 3rd costs 0.6.
- League: 20th, 438; 109 behind 5th (547), 122 behind leader (560). GW8 vs leader 41–45, both Haaland C; leader's differentials Gvardiol, Cherki, Calvert-Lewin, Schade, Konsa.

## Model calibration — 2026-10-30

Reviewed `/score-calibrate` against the GW1–8 backtest (7 evaluated weeks, mean error -11.88). No change to `engine/score.py`. The proposed availability discount is already in the model (`injury_mult`) and the miss is spread across fit starters (-0.71 per player at 60+ minutes), so it would not have helped. See the calibration check in `records/gameweek_reviews.md`.

## GW10 weekly review — 2026-11-06 (deadline 6 Nov 18:30Z)

- **Recommendation (advisory):** Thomas (COV, 50%, calf) → Van Hecke (TOT, £5.0m), 1 FT, no hit; bank £1.2m → £0.2m. GW10 predicted 66.1 (hold 62.9). Haaland C, Evanilson V. Optimizer and 5-GW planner agree on the move.
- Planner: later weeks Scott → Ayari (GW11), Tzolis → Neto (GW12), a double move at GW14; all no-hit. Chips on hold, no blank/double GWs scheduled.
- Loyalty: CHE 2/3 (Palmer, Rogers); floors of 1 and 2 cost 0, a 3rd costs 0.1.
- League: 19th, 504; 95 behind 5th (599), 123 behind leader (627). GW9 vs leader: 66–67, both Haaland C; 4 common players. Leader also owns Van Hecke, plus Tavernier, Mbeumo, Kelleher, Porro. Gap is accumulated (GW8 41 and earlier), not this week.

## GW11 weekly review — 2026-11-12 (deadline 21 Nov 11:00Z; provisional, re-run nearer the deadline)

- **Recommendation (advisory):** Palmer (CHE, £9.8m) → Wirtz (LIV, £7.2m), 1 FT, no hit; bank £0.2m → £2.8m. GW11 predicted 65.6 (hold 64.4). Jackson C (model now has him ahead of Haaland, 7.1 vs 6.0), Evanilson V.
- Optimizer alone prefers Hall → Vušković (BHA, £5.3m): 66.9 this week, +1.3 over Wirtz. The planner's no-hit first move is Palmer → Wirtz (better over 5 GW and frees £2.6m for later moves), and the skill prefers the planner's no-hit move. Vušković is the close alternative.
- Planner's hit option (Calafiori → Magalhães plus Palmer → Ayari) buys +5.6 over 5 GW, under the hit rule, so no hit.
- Loyalty: CHE would drop to 1 (Rogers) after Palmer leaves; floors of 1 and 2 cost 0, a 3rd costs about 2 predicted points.
- League: 19th, 568; 90 behind 5th (658), 119 behind leader (687). GW10 vs leader 64–64, both Haaland C, 6 common players. Leader's differentials: Tavernier, Dewsbury-Hall, Calvert-Lewin, Isak, Konsa. Gap is accumulated.

## GW11 deadline-day review — 2026-11-21 (deadline 11:00Z)

- **Recommendation (advisory):** Calafiori (ARS) → Ngoyo (ARS, £4.9m), 1 FT, no hit. Optimizer net 61.69 vs hold 59.03. Planner's no-hit first move agrees. Supersedes the provisional Palmer → Wirtz call from 2026-11-12: with fresh scores Wirtz is not the best use of the FT this week (planner now schedules Tzolis → Wirtz in GW12). Jackson C, Ngoyo V. No injury flags in the squad.
- Planner's hit option (Calafiori → Magalhães plus Haaland → Barry) buys +7.1 over 5 GW, under the hit rule, so no hit. Chips on hold, no blank/double GWs; Bench Boost flagged for GW14/15 only.
- Loyalty: CHE 2/3 (Palmer, Rogers); floors of 1 and 2 cost 0, a 3rd costs 2.5.
- League: 19th, 568; 90 behind 5th (658), 119 behind leader (687). GW10 vs leader 64–64, both Haaland C (2 pts each), 6 common players. Leader's differentials: Tavernier, Dewsbury-Hall, Calvert-Lewin, Isak, Konsa. Gap is accumulated, not this week.

## GW12 weekly review — 2026-11-27 (deadline 18:30Z)

- **Recommendation (advisory):** Haaland (MCI, £15.7m) → Barry (EVE, £5.7m), 1 FT, no hit; bank £1.1m → £11.1m. Haaland: form 2.0, away at Arsenal (difficulty 5), ep 2.0. Optimizer alone prefers Haaland → McBurnie (HUL, £5.5m, net 59.25 vs hold 55.9, McBurnie captain-level 6.75); the planner's no-hit first move is Haaland → Barry (58.7 this week) and the skill prefers the planner's no-hit move. McBurnie is the close alternative.
- Planner's hit option (Scott → Barry plus Haaland → Wirtz) buys +4.4 over 5 GW, marginal against the hit rule, so no hit.
- Flags: Raya 75% (shoulder), Hall 75%; both on the bench in the proposed lineup. Chips on hold.
- Captain: model picks Van Hecke (6.35), Jackson 6.29 is effectively tied; recorded as the model's pick (C Van Hecke, V Jackson). Jackson is the sensible armband if you'd rather not captain a defender.
- Loyalty: CHE 2/3 (Palmer, Rogers); floors 1 and 2 cost 0, a 3rd costs 2.2.
- League: 19th, 601; 94 behind 5th (695), 121 behind leader (722). GW11 vs leader 33–39: we captained Jackson (2), they captained Haaland (2); 7 common players. Leader's differentials: Calafiori, Isak, Tavernier, Dewsbury-Hall. Gap is accumulated; GW11 was a low-scoring week for everyone.

### GW12 update — 2026-11-27: user chose Palmer → Wirtz (not Haaland → Barry)

- Palmer (CHE, £9.8m) → Wirtz (LIV, £7.5m), 1 FT, no hit; bank £1.1m → £3.4m. Predicted 64.2 vs 63.7 for Haaland → Barry; the 5-GW planner totals are 344.0 vs 344.6, so effectively equal. Haaland stays; planner's GW13 move is Haaland → Barry. Wirtz C (7.26), Van Hecke V. Chelsea down to 1 (Rogers); floors of 1 cost 0. Supersedes the Haaland → Barry prediction line.
- Captain override (user): Jackson C, Wirtz V, against the model's Wirtz C (7.26 vs Jackson 6.29, about 1 predicted point). Prediction re-recorded with Jackson captain.

### GW12 final, as played — 2026-11-27 (from app screenshot)

User played **Palmer → Tavernier** (BOU, £6.8m), 1 FT, no hit; bank £4.1m; not the recommended Wirtz. XI: Kinský; Konsa, Ajayi, Van Hecke, De Cuyper; Rogers, Groß, Tavernier; Evanilson, Jackson (C), Haaland (V). Bench: Raya, Tzolis, Hall, Scott. Model had this as the weakest of the three options (about -0.6 vs Palmer this week; 5-GW 336.5 after a planned GW13 hit vs 344 for Wirtz); recorded as played. Chelsea down to 1 (Rogers). Prediction re-recorded to match.

## GW13 weekly review — 2026-12-01 (deadline 18:30Z)

- **Recommendation (advisory):** Scott (BOU, £5.9m) → Wirtz (LIV, £7.7m), 1 FT, no hit; bank £4.0m → £2.2m. Optimizer net 56.08 vs hold 52.41; the planner's no-hit first move is the same. Wirtz C (7.09), Evanilson V. No injury flags in the squad.
- Planner's hit option (Scott → Hill plus De Cuyper → Wirtz) buys +3.2 over 5 GW, under the hit rule, so no hit. Chips on hold; Bench Boost flagged for GW14/15 only; no blank or double GWs.
- Loyalty: CHE 1/3 (Rogers); floor 1 costs 0, 2 costs 3.25.
- League: 19th, 657; 85 behind 5th (742), 115 behind leader (772). GW12 vs leader: 56–50, both Jackson C (2 pts), 8 common players. Leader's differentials: Calafiori, Isak, Dewsbury-Hall. Gap is accumulated, not this week.

## Model calibration — 2026-12-04

Applied `SCORE_CALIBRATION = 0.92` in `engine/score.py` (flat multiplier on predicted score, `base` and `base_fit`). Evidence: the GW1-12 backtest in `gameweek_reviews.md` (2026-12-01): GW4-12 starters 5.08 predicted vs 4.66 actual (0.917, n=99), broad not availability-driven. Projected on GW4-12 team totals: mean error +7.96 -> +2.84, MAE 10.77 -> 10.81 (scatter unchanged). Rankings unchanged. Nine post-fix weeks, one fitted number: reasonable, not proven. Took effect with the GW14 run; no past gameweek re-scored. Tests updated (4 expectations scaled by the constant), 158 pass. GW1-13 predictions are on the old scale.

## GW14 weekly review — 2026-12-04 (deadline 2026-12-05 11:00Z)

- **Recommendation (advisory):** Tzolis (ARS, £6.1m) → Barnes (NEW, £6.2m), 1 FT, no hit; bank £2.2m → £2.1m. Net 51.88 vs hold 49.01 on the calibrated scale; optimizer and planner agree. Wirtz C, Barnes V. No injury flags. Chips on hold (no blank/double GWs).
- Loyalty: CHE 1/3 (Rogers); floor 1 costs 0, 2 costs 2.7.
- GW13 is not finished yet (provisional engine total 51 vs 61.2 predicted, uncounted); evaluate it next run.
- League: see standings in the run summary; GW12 comparison vs leader stands (both Jackson C).

## GW15 weekly review — 2026-12-12 (deadline 13:30Z)

- **Recommendation (advisory):** Jackson (AVL) → Calvert-Lewin (LEE, £6.3m), 1 FT, no hit; bank £2.1m. Net 50.99. Planner agrees on the no-hit move; its Groß → Ouattara hit buys +4.1 over 5 GW, not enough to clear the hit rule. Wirtz C, Barnes V. No injury flags. Chips on hold (no blank/double GWs).
- Loyalty: CHE 1/3 (Rogers); floor 1 costs 0, 2 costs 1.7, 3 infeasible.
- League: 19th, 742; 102 behind 5th (844), 130 behind leader (872). GW14 vs leader 38–48: we captained Haaland, they Tavernier; 9 common players; their differentials Barry, Tzolakis; ours Raya, Evanilson. Gap is accumulated.

### GW15 update — 2026-12-12: user keeps Jackson (AVL v Coventry)

User override: Jackson stays (model scores him 2.68, benched). Next-best no-hit move: Groß (BHA) → Ouattara (BRE, £6.2m), +2.3 over hold (hold 48.46); the planner's first move was the same. Prediction re-recorded on that squad (model lineup; if Jackson starts the actual XI differs).

## GW16 weekly review — 2026-12-19 (deadline 11:00Z)

- **Recommendation (advisory):** Van Hecke (TOT) → Hill (BOU, £5.9m), 1 FT, no hit; bank £1.3m. Net 52.07 vs hold 49.96; planner's first move is the same. Model captain Hill (5.83) is a hair above Wirtz (5.71); Wirtz is the safer armband, Hill the model pick. Recorded as the model's pick (C Hill, V Wirtz). No injury flags; chips on hold (no blank/double GWs).
- Loyalty: CHE 1/3 (Rogers); floor 1 costs 0, 2 costs 1.35, 3 infeasible.
- League: 19th, 806; 90 behind 5th (896), 137 behind leader (943, Sinclairs11). GW15 vs Gangs of xGpur (3rd): 64–67, both captained Wirtz, 7 common players; their differentials Gibbs-White, Calafiori, Barry, Verbruggen. Close week, large accumulated gap.

### GW16 update — 2026-12-19: Van Hecke → Hill played; lineup fix

App screenshot showed Van Hecke → Hill made, but Wirtz and Barnes on the bench with Evanilson, Haaland (C) and Rogers (V) starting. Advised XI: Hall in for Ajayi (Hull at Man City; model scores Ajayi 3.88 vs Hall 3.87, so the swap is free), Wirtz and Barnes back in the XI, Evanilson to the bench. Captain: Hill (model 5.83) or Wirtz (5.71), near-tied. Note: the model barely penalises a tough away fixture for a defender, so a fixture-based override like this is a judgement call; worth testing in the next backtest. Prediction re-recorded.

### GW16 final, as played — 2026-12-19 (from app screenshot)

User played **Van Hecke → Hill**, 1 FT, no hit. XI (4-4-2): Raya; Vušković, Hall, De Cuyper, Hill; Tavernier, Rogers (V), Groß, Wirtz; Evanilson, Haaland (C). Bench: Kinský, Barnes, Jackson, Ajayi. Differs from the advised XI: Haaland C (not Hill), Barnes and Jackson benched for De Cuyper and Evanilson, Rogers vice. Prediction re-recorded to match.

### Chip expiry correction — 2026-12-19

Earlier advice to "hold all chips for a double/blank GW" was wrong: bootstrap `chips` shows Free Hit, Bench Boost, Triple Captain (and the first Wildcard) are valid GW1–19 only (stop_event 19; a second set opens GW20). Unused first-half chips are lost after the GW19 deadline (2027-01-01). Remaining: FH, BB, 3xc across GW16–19, one chip per gameweek. Planner chip values (GW16/17/18/19): BB 14.4/14.4/13.9/13.7, TC 5.8/5.7/6.0/6.2, FH 6.0/5.0/3.0/1.6. Best use of the three on those numbers: FH GW16 (its value decays fastest), BB GW17, TC GW19. `engine/planner.py` doesn't model expiry yet (it only knows wildcard #2 opens GW20).

### Planner fix — 2026-12-19

`engine/planner.py` now respects chip expiry: first-half chips (FH, BB, TC) are priced only up to GW19 and `schedule_expiring_chips` picks the best distinct gameweek for each (one chip per GW). `chips_available` also fixed to count chip use per half (a first-half Bench Boost no longer hides the second-half one). GW16 output: FH GW16 (+6.0), BB GW17 (+14.4), TC GW19 (+6.2). User chose Bench Boost for GW16; replanned remainder is FH GW17 (+5.0), TC GW19 (+6.2), 1.0 behind the schedule above.

## GW17 — 2026-12-25 (advisory)

Free Hit: predicted 69.2 vs 61.8 for the best one-transfer team (Tavernier -> Ouattara), +7.3, and first-half chips expire after GW19. Triple Captain pencilled for GW18. Captain Fernandes, vice Barnes. Fallback without Free Hit: Tavernier -> Ouattara, C Barnes, vice Haaland.
League: 15th, 910 pts; 90 behind 5th, 133 behind 1st (Gaurav thakur). His GW16 side shared 11 of 15, same captain (Haaland).
Chelsea cost: 1 player free, 2 costs 0.9 pts, 3 infeasible with one transfer.

### GW17 correction — 2026-12-25
The Free Hit squad logged above was over budget: selling value is £101.2m, not the £103.5m implied by current prices. Muharemović -> Elvedi; bench order Havertz, Hume, Elvedi. Predicted unchanged (69.2). Reviewer agent score 71 before the fix, 91 after. Known gap: recommend_transfers and the planner also budget at current prices.

## GW17 — user excludes B. Fernandes (2026-12-25)

Free Hit re-optimised without him at the user's request: Fernandes -> Manzambi, Gabriel and Muharemović on the bench; captain Barnes, vice Haaland. Predicted 66.5 (was 69.2), cost £100.9m.

## GW17 — Free Hit rescored on GW17 fixtures only (2026-12-25)

The four-game fixture average was wrong for a one-week chip (user caught it). Gabriel in for Hall, captain Haaland, vice Ouattara, still without Fernandes. Predicted 66.9, cost £99.9m. XI: Verbruggen; Gabriel, De Cuyper, Hill; Ouattara (V), Gómez, Neto, Manzambi, Barnes; Haaland (C), Calvert-Lewin. Bench: Trafford, then Havertz, Muharemović, Hume.

## GW17 re-check — 2026-12-26 08:15Z (deadline 11:00Z)

- **Recommendation (advisory):** stay on the Free Hit; from the squad in the user's last screenshot (25 Dec), Dewsbury-Hall -> Barnes (market £6.7m -> £6.6m; counted at his £6.4m selling price), start Manzambi and Vušković, bench João Pedro, White and Konsa. Captain Haaland, vice Ouattara. GW17-only scores: 65.7, against 63.8 without Barnes and 53.1 for the screenshot line-up with João Pedro captain (56.2 with Ødegaard). B. Fernandes stays excluded at the user's request.
- **João Pedro:** Sports Mole (25 Dec) predicts he starts at Coventry on Sunday, so the model's 1.2 is probably low. Re-scored with form set to his season average he is 3.9, still below everyone in the XI, so he is first sub.
- **Injury check:** no FPL flags on the Free Hit squad, the permanent squad or Barnes. Haaland and Barnes are in the predicted line-ups read; no fresh rest report.
- **Chips:** Free Hit is still best used now (+8.0, against +6.0 in GW18); Triple Captain still pencilled for GW18.
- **Version:** transfers, lineup and recorded prediction use master's `score_players`; the one-week totals and chip values use the planner in open PR 2.
- That screenshot has João Pedro where the 25 Dec entry had Jackson; the user made that change after it was logged. The team actually saved is not confirmed; the recorded prediction is this advice.

### GW17 — user limits Brighton defence and wants likely scorers (2026-12-26, advisory)

- User's rules: no full Brighton defence (goalkeeper plus defenders capped at one), and favour the likeliest goalscorers. B. Fernandes stays excluded from before.
- From the screenshot squad: out De Cuyper, Vušković, Konsa, Neto, Ødegaard, Dewsbury-Hall, João Pedro; in Gabriel, Muharemović, Hume, Barnes, Gómez, Gibbs-White, Havertz. Captain Haaland, vice Ouattara. GW17-only score 65.2 against 65.7 for the earlier advice; supersedes it.
- Scoring chances are a one-off estimate (xG per 90 over the season and last six games, recent minutes, opponent xG conceded, home/away), not part of `score`: Haaland 55%, Calvert-Lewin 53%, Gibbs-White 35%, Barnes 32%. Expected number of XI attackers who score: 2.5 against 2.1 before.
- Newcastle v Man City, last five: City won four. Barnes scored three goals across them, Haaland none (he did not play in the March cup tie). Not used in the score.

## GW18 — 2026-12-28 (advisory, deadline 2026-12-29 18:00Z)

- **Transfer:** Tavernier -> Manzambi (£6.3m), 1 FT, no hit, £0.9m left. Team gain over keeping Tavernier: +0.7 in GW18, +3.6 over GW18-20, +8.1 over GW18-22; best single swap over 3 and 5 weeks, and also `recommend_transfers`' pick.
- **Other buys for Tavernier (3-week gain):** Caicedo +1.8, O. Dango +1.5, Neto +1.3.
- **Planner differs:** its first move is Groß -> Manzambi, about 1.1 better over five weeks only if Verbruggen follows (it frees a Brighton place). Overridden: Groß is first on Brighton's penalties and has the better recent chances (expected goals plus assists over the last five), and 1.1 is well inside model error.
- **Chip:** Triple Captain on Haaland now. It expires after GW19; the model has him at 6.9 in both weeks, no doubles. Everton (A) conceded 11 in their last 6 with 1.61 expected goals against per game this season; Spurs (H, GW19) 6 and 1.11.
- **Line-up:** GW18-only scores 67.9 with the chip, 61.0 without. Groß starts over Wirtz, although the model has Wirtz 0.2 higher, because Wirtz played 19 minutes in GW17 and predicted line-ups disagree. Raya over Kinský: level on this week's score, easier opponent. Vice Barnes.
- **Recorded prediction:** blended scores as usual, captain counted twice (60.7).
- **Chelsea cost:** 1 player free (Rogers), 2 costs 0.5, 3 infeasible with one transfer.
- **League:** 13th, 984 points; 85 behind 5th, 146 behind 1st (Sinclairs11, who also captained Haaland in GW16 and GW17). No injury flags on the 15.
- **Brighton rule, clarified:** on 26 Dec the user objected to a full Brighton defence (three players then). The cap of one logged that day was our reading; they played two in GW17. GW18 starts two, with Wirtz for Vušković offered at a 0.2 cost.
- **Review:** separate reviewer agent, 82/100 on the first draft, 95/100 after changes.

### GW18 update after a separate team-news review — 2026-12-28 (advisory)

- **Changed:** hold Triple Captain until GW19 (its last week). Transfer, XI, captain (Haaland, normal armband) and vice (Barnes) unchanged; GW18-only total 61.0. Supersedes the chip line above.
- **Why:** Maresca on 28 Dec: "We need to think about resting players for sure"; he did not name Haaland, but on 23 Dec said he needs a rest. The Standard says Haaland was not seen in Sunday's recovery-session footage (weak evidence, no injury reported). City have three days' rest before Everton and five before Spurs. The model has 6.9 in both weeks, so the rest risk tips it. Waiting also shows whether he was rested before the chip has to be used. Cost: a stronger opponent and injury risk.
- **Other news:** no bans or FPL flags. Wirtz was ill before GW17. De Cuyper and Groß are on four yellows, one from a GW19 ban. Evanilson was left out in GW17 for disciplinary reasons.
- **Process gap:** the first reviewer was not asked to check team news. Future reviews should include it. Scores with news included: 76/100 for the first advice, 91/100 for this one.

### GW18: transfer made — 2026-12-28

- The user has made Tavernier -> Manzambi (0 FT left). Line-up, captain and chip are still open until the deadline.
- **User's rule for future advice:** always give the immediate fixture more weight. They would have picked O. Dango (Coventry away). On GW18 alone the model had the two level (+0.67 against Manzambi's +0.72).

### GW18: user plays Triple Captain — 2026-12-28

- The user has decided to play Triple Captain on Haaland in GW18, over the advice to hold it for GW19. It will be cancelled only on strong news that he is benched or out. Their reason: they expect chips to reset at GW19. FPL's data has the first set usable through GW19 and the new set from GW20; this was explained to them.

### GW18 final team-news check — 2026-12-29 15:35Z

- Keep the plan: Triple Captain on Haaland (the user's decision), vice Barnes, XI unchanged. City posted a photo of him training on Monday, and all four predicted line-ups read (three published on 29 Dec) start him. One site says a rest is likely, and Maresca has not ruled it out, so the risk remains.
- No FPL flags on the 15. Wirtz is expected back in the XI by one report, not confirmed by Iraola; Groß still starts (0.2 apart on the model).

## GW19 — 2026-12-31 (advisory, deadline 2027-01-01 18:30Z)

- **Transfer:** Hill -> Elvedi (£4.5m), 1 FT, no hit, £2.3m left. Team gain: +1.2 this week (+0.8 if Hill is fit), +2.5 over 3, +4.7 over 5. Best single swap for GW19, and the first move of both `recommend_transfers` and the planner. Options were ranked on the next fixture first, the user's standing rule.
- **Other buys for Hill (this week / 3 weeks):** Hume +1.0/+1.5, Silva +1.0/+2.2, Van den Berg +0.6/+0.6.
- **Not chosen:** selling Ajayi instead gains the same this week but frees £1.8m less (5-week plan 1.7 lower). Groß -> Caicedo is higher over 3 weeks (+3.4) but only +0.4 this week. Groß and Kinský -> Caicedo and Verbruggen for -4 loses points this week and makes three Brighton defensive players.
- **Line-up (3-5-2):** Raya; De Cuyper, Vušković, Elvedi; Barnes (V), Wirtz, Rogers, Manzambi, Groß; Haaland (C), Jackson. Bench: Kinský, Ajayi, Hall, Evanilson. GW19-only total 63.3. Captain is close: Haaland 6.2, Barnes 6.1, Wirtz 5.8.
- **News:** Hill has a cut head, "not even a concussion" (Rose), FPL 75%. Maresca on Haaland after GW18: needs a rest "at some point", but four days off gives him time to recover. De Cuyper and Groß are on four yellows; a fifth in GW19 bans them for GW20.
- **Chips:** none left until the new set opens in GW20.
- **Chelsea cost:** Rogers owned; a second costs 0.3.
- **Review:** separate reviewer covering numbers and team news, 89/100 as drafted, about 94 with its fixes, which were applied.

### GW19: Jackson -> João Pedro considered — 2026-12-31 (user's question)

- The live model scores João Pedro 2.6 for GW19 because it counts the months he was injured. That is too low, so he was re-scored as a regular starter with form set to his season average: 6.2.
- **If he starts:** Jackson -> João Pedro gains +1.2 this week, level with Hill -> Elvedi. If his minutes stay as the live model assumes: -1.7. Doing both for -4 loses 1.6 this week even if he starts. It also uses the whole bank (£6.9m sale + £0.9m = £7.8m, his exact price).
- **Plan now advised:** Hill -> Elvedi this week, then Evanilson -> João Pedro in GW20 with the next free transfer, keeping Jackson. If he starts, that is +7.7 over GW19-21, against +5.7 for João Pedro now and Elvedi in GW20. It leaves £0.8m at today's prices.
- **News:** Alonso said the Ipswich benching was caution and "We need him for the next one". A start against Newcastle is not confirmed.

### GW19: transfer made — 2027-01-01

- The user made Jackson -> João Pedro (1 FT used, no hit; £0.0m left at the last prices seen). Line-up, bench order, captain and vice are to be confirmed in the final news check before the deadline.

### GW19: final team-news check — 2027-01-01 16:05Z

- **Line-up (3-5-2):** Raya; De Cuyper, Vušković, Ajayi; Barnes (V), Wirtz, Rogers, Manzambi, Groß; Haaland (C), João Pedro. Bench: Kinský, Hill, Hall, Evanilson. GW19-only total 63.5 with Haaland captain and João Pedro scored as a regular starter (6.3); the recorded prediction keeps the live model's lower score for him.
- **News:** all eleven starters are in the predicted line-ups read. Alonso gave no update on João Pedro on Friday. Hill still needs an assessment (75%); he is first sub because he is skipped if he does not play. Nobody in the XI is flagged by FPL.
- No hit advised.

### GW19: correction to the final line-up — 2027-01-01

- Hill starts and Ajayi is first sub, then Hall and Evanilson. This replaces the entry above, which had them the other way round. Hill is about 3.9 if he plays (his 3.0 already includes the 25% chance he misses out), and Ajayi (3.5) comes on automatically if he plays no minutes, so starting Hill is worth about 0.3 more. Everything else is unchanged.
