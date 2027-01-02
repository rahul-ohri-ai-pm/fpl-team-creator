---
name: fpl-weekly-review
description: Weekly FPL squad check-in - fetches live data, scores players, runs the transfer optimizer, cross-checks qualitative context via the fpl MCP server, and logs the decision to records/. Use before a gameweek deadline, or whenever asked to check, update, or review the FPL team.
---

# FPL Weekly Review

Run this from the repo root. Read `config/settings.md` first for the team ID, risk profile, hit
tolerance, and favourite club / loyalty mode - don't hardcode any of these.

## Steps

1. **Confirm the deadline.** Use the `fpl` MCP server's gameweek/deadline tool or resource to get
   the next gameweek's real deadline. If running within ~2 hours of it, warn the user up front -
   don't silently proceed as if there's plenty of time.

2. **Evaluate last gameweek before deciding anything.** This runs *first*, so the week's
   recommendation is made in light of how the last one actually did - not after the fact.
   ```python
   from engine.fetch import get_event_live
   from engine.evaluate import evaluate_gameweek, load_predictions, calibration
   result = evaluate_gameweek(last_gw, get_event_live(last_gw))
   ```
   `evaluate_gameweek` returns `None` if nothing was recorded for that gameweek (a first run, or
   one that was skipped) - say so plainly rather than inventing a review. Otherwise report
   `predicted_total` vs `actual_total`, the signed `error`, and the two or three players in
   `per_player` with the largest errors. `bias > 0` means the model is under-predicting.
   Re-run `calibration(...)` over all evaluated gameweeks to see whether the error is systematic;
   if it is, that's evidence for changing `engine/score.py`'s weights, and the reasoning goes in
   `records/gameweek_reviews.md`.

3. **Refresh the pre-season file (pre-season runs only).** If `data/preseason.json`'s `updated` is
   more than a few days old and GW1 hasn't been played, refresh it before scoring - late-July and
   August friendlies are the most informative of the whole calendar. Team results and manager
   quotes are free (premierleague.com, Sky Sports, Fantasy Football Scout's free articles);
   player-level friendly **minutes** are paywalled, so leave `minutes` null rather than guessing.
   Record fitness/lay-off notes as `availability`, always with a `source`.
   **Always validate afterwards** - a mis-keyed entry silently scores the wrong player:
   ```python
   from engine.preseason import load
   print(load().validate(bootstrap))   # [] means clean
   ```
   `web_name` is not unique (14 collisions in the pool). Pin any colliding name with `element_id`.

4. **Fetch data.**
   ```
   python engine/fetch.py --team <team_id from config/settings.md>
   ```
   This returns the current gameweek, and the entry's bank/value/free-transfers/current picks.
   Also fetch bootstrap-static and fixtures (fetch.py's `get_bootstrap()` / `get_fixtures()`) for
   the full player pool - import and call these directly in a short script if you need the raw
   JSON rather than just the summarized CLI output.

5. **Score and optimize.** Using `engine.score.score_players(bootstrap, fixtures, next_event,
   risk_profile)` and `engine.optimize.recommend_transfers(players, current_squad, bank,
   free_transfers,
   selling=selling)`, where `squad`, `bank` and `selling` come from
   `engine.fetch.owned_squad(team_id, current_gw, bootstrap, history)` - never budget at current
   prices. Get the recommended 0-2 transfers (or "hold"). This
   looks at one gameweek only, and a player whose club has no match scores 0: before selling a
   good player just for a blank, compare with the planner in step 5a. Then run
   `engine.optimize.best_lineup(...)` on the resulting squad for the starting XI, formation,
   captain, and vice-captain.

5a. **Check the multi-week plan and chip calendar.**
   ```
   python -m engine.planner --team <team_id> --risk <risk profile> --horizon 5
   ```
   Plans transfers for the next 5 gameweeks together (free-transfer rollover and hits
   modelled), prints each remaining chip's gain per week against a typical double-gameweek
   payoff, and lists blank/double gameweeks on the schedule. If its first-week move differs
   from `recommend_transfers`, prefer the planner's when it is the no-hit move, and say why in
   the summary. A planned hit has to clear the "Hits buy" line by more than config's hit rule.
   Its later-week scores are planning estimates - never record them.
   One-week chips use that week's fixtures only: `scores, _ = gameweek_scores(...)` from
   `engine.planner`. Free Hit: pick squad, XI and captain on a copy at selling prices,
   `priced = with_selling_prices(players, selling)` then
   `one_week = {p: dict(priced[p], score=scores[gw][p]) for p in priced}`. Triple Captain: choose
   only the captain by `scores[gw]`. Step 9 still records from step 5's `players`.

6. **Price the favourite-club preference.** Read the favourite club and club loyalty mode from
   `config/settings.md`.
   ```python
   from engine.optimize import loyalty_cost
   # players = optimize.with_selling_prices(players, selling); budget = sum(selling.values()) + bank
   report = loyalty_cost(players, budget, team_id=<favourite club's FPL team id>,
                         current_squad=squad, max_transfers_out=<transfers being recommended>)
   ```
   - Mode `report` (the default): don't constrain anything. Add one line to the summary giving the
     cost in predicted points of forcing 1 / 2 / 3 of that club's players, and who they'd be. A
     level costing ~0 means the preference is free and worth taking — say so.
   - Mode `1`/`2`/`3`: pass `min_from_team=(team_id, n)` to `recommend_transfers` so the floor is a
     real constraint, and report what it cost against the unconstrained optimum.
   - Mode `off`: skip this step.
   Never fold club loyalty into `score` — it isn't predicted points, and `predictions.jsonl` has to
   stay comparable to what the squad actually banks.

7. **Cross-check with the `fpl` MCP.** Before finalizing, check its injury/news tools for context
   the raw stats wouldn't catch (e.g. a press-conference knock, a fixture postponement). Adjust the
   recommendation only if there's a concrete reason to override the optimizer - state that reason
   explicitly if you do.

7a. **Compare against the mini-league leader, every run.** Read the league id and manager name from
   `config/settings.md`.
   ```
   fpl_get_league_standings(league_id=<id>)          # current rank, gap to top-5, gap to 1st
   fpl_compare_managers(manager_names=[<our name>, <1st place manager>], league_id=<id>, gameweek=<last finished GW>)
   ```
   Report captain choice (same pick or not), common players, and each side's differentials - this
   is the direct answer to "what does the team actually beating us do differently," not just the
   points gap. A close gameweek score with a large season-total gap (as opposed to a blown-out single
   week) points at consistency/differential-hit-avoidance rather than any one bad pick - say which it
   looks like. Note anything actionable (a differential they own that the optimizer also rates highly
   and we don't, a captain pattern) in `records/decisions_log.md`.

8. **Read the narrative history.** Read the most recent entry in `records/gameweek_reviews.md`
   before finalizing this week's call - step 2 gives the numbers, this gives the reasoning behind
   them and whether it held up.

9. **Record this week's prediction.** Do this every run, including holds - an unrecorded week is a
   permanent hole in the calibration data.
   ```python
   from engine.evaluate import build_prediction, record_prediction
   record_prediction(build_prediction(next_event, lineup, players,
                                      meta={"decision": "hold"}))
   ```
   `predicted_total` counts the captain twice, so it is directly comparable to the entry's real
   gameweek points.

10. **Log to records/** (append, never rewrite past entries):
   - `records/gameweek_reviews.md` - how the *previous* gameweek's held squad actually scored,
     using the step 2 numbers (predicted vs actual, biggest misses, what it implies for scoring).
   - `records/decisions_log.md` - this week's decision (hold, or the specific transfer(s)) with
     the reasoning and the optimizer's net (hit-adjusted) score.
   - `records/team_history.md` - the new squad snapshot: bank, value, free transfers, chip status,
     full squad, starting XI/formation, captain/vice.
   - `evals/moves.json` - one line for this week's advice and the other options shown, so
     `python -m evals.points` can score it on real points later (format: `evals/README.md`).

11. **Report back concisely.** Lead with last gameweek's predicted vs actual, then the final squad
   changes (if any), captain/vice, and a one-line reason each. **Always present the final 15 as a
   table** - one row per player, starting XI and bench separated, with position, club, price and
   predicted score, captain and vice marked. Do not dump the full player pool or raw stats table
   into the chat - that defeats the point of running this as a lean weekly check-in.

## Constraints

- Never attempt to execute a transfer against the live FPL account - this is advisory only.
- If the optimizer errors (e.g. infeasible squad), report the error plainly rather than
  improvising a squad by hand.
