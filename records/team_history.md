# Team History

Append-only log of squad snapshots. One entry per run of `/fpl-weekly-review`.

<!--
Template for each new entry:

## GW{N} — {YYYY-MM-DD}

- **Bank:** £{X.X}m | **Squad value:** £{X.X}m | **Free transfers:** {N} | **Chip active:** {none/wildcard/...}
- **Squad:** GK: ..., DEF: ..., MID: ..., FWD: ...
- **Starting XI ({formation}):** ...
- **Captain:** {name} | **Vice:** {name}
-->

## Pre-season — 2026-07-29

- **Season hasn't started yet** (GW1 deadline not passed) — no bank/value/free-transfers data from
  the API yet. Squad below is the optimizer's from-scratch recommendation using last season's
  points-per-game as the scoring base (this season's `form` is still 0 - see decisions_log).
- **Squad (£100.0m):** GK: Robin Roefs, Caoimhín Kelleher · DEF: Gabriel Magalhães, Marc Guéhi,
  Nordi Mukiele, Daniel Muñoz, Jan Paul van Hecke · MID: Bruno Fernandes, Dominik Szoboszlai,
  Bruno Guimarães, Harry Wilson, Anton Stach · FWD: João Pedro, Igor Thiago, Dominic Calvert-Lewin
- **Starting XI (4-4-2):** Roefs; Gabriel, Guéhi, Mukiele, Muñoz; Fernandes, Szoboszlai,
  Guimarães, Wilson; João Pedro, Igor Thiago (bench: Kelleher, van Hecke, Stach, Calvert-Lewin)
- **Captain:** Bruno Fernandes | **Vice:** Gabriel Magalhães

## Pre-season (re-run) — 2026-07-29

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Season still hasn't started**, so the API returns no bank/value/picks for the entry. Squad below
  is the optimizer's from-scratch draft after the objective fix logged in `decisions_log.md`;
  it supersedes the earlier 2026-07-29 snapshot above.
- **Squad (£100.0m):** GK: David Raya, Martin Dúbravka · DEF: Gabriel Magalhães, Marc Guéhi,
  Nordi Mukiele, Daniel Muñoz, Tyrick Mitchell · MID: Bruno Fernandes, Antoine Semenyo,
  Dominik Szoboszlai, Bruno Guimarães, Harry Wilson · FWD: João Pedro, Dominic Calvert-Lewin,
  Richarlison
- **Starting XI (4-5-1):** Raya; Gabriel, Guéhi, Mukiele, Muñoz; Fernandes, Semenyo, Szoboszlai,
  Guimarães, Wilson; João Pedro
- **Bench (auto-sub order):** Calvert-Lewin, Mitchell, Richarlison, Dúbravka
- **Captain:** Bruno Fernandes | **Vice:** Gabriel Magalhães
- All 15 flagged `status=a` (available) with no news at time of writing; 24 injured / 19 doubtful /
  3 suspended elsewhere in the pool, so the flags are live data, not missing data.

## Pre-season (unchanged, pre-season data layer applied) — 2026-07-29

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **No change** to the 15 in the entry above; re-confirmed after adding the pre-season layer
  (`data/preseason.json`, `engine/preseason.py`). Recorded here so the snapshot history stays
  continuous rather than implying the squad went unreviewed.
- **Starting XI (4-5-1):** Raya; Gabriel, Guéhi, Mukiele, Muñoz; Fernandes, Semenyo, Szoboszlai,
  Guimarães, Wilson; João Pedro
- **Bench (auto-sub order):** Calvert-Lewin, Mitchell, Richarlison, Dúbravka
- **Captain:** Bruno Fernandes | **Vice:** Gabriel Magalhães
- 0 of the 15 have zero Premier League minutes, i.e. no unproven players entered the squad once
  the price baseline made 164 of them selectable.

## Pre-season (post ownership-tiebreak fix) — 2026-07-29

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Predicted GW total:** 64.50 (XI 57.64 + captain 6.87). This is now pure predicted points —
  earlier entries' higher totals included an ownership term that was never points.
- **Squad (£100.0m):** GK: David Raya, Bart Verbruggen · DEF: Gabriel Magalhães, Marc Guéhi,
  Marcos Senesi, Nordi Mukiele, Tyrick Mitchell · MID: Bruno Fernandes, Antoine Semenyo,
  Bruno Guimarães, Harry Wilson, Anton Stach · FWD: João Pedro, Dominic Calvert-Lewin, Richarlison
- **Starting XI (4-5-1):** Raya; Gabriel, Guéhi, Senesi, Mukiele; Fernandes, Semenyo, Guimarães,
  Wilson, Stach; João Pedro
- **Bench (auto-sub order):** Calvert-Lewin, Richarlison, Mitchell, Verbruggen
- **Captain:** Bruno Fernandes | **Vice:** Gabriel Magalhães
- Recorded to `records/predictions.jsonl` as the GW1 prediction for measurement after the gameweek.

## Pre-season (fixture weighting + Man City managerial change) — 2026-07-29

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Predicted GW total:** 65.08 (XI 57.89 + captain 7.19)
- **Squad (£100.0m):** GK: David Raya, Martin Dúbravka · DEF: Gabriel Magalhães, Nordi Mukiele,
  Marcos Senesi, Daniel Ballard, Tyrick Mitchell · MID: Bruno Fernandes, Morgan Gibbs-White,
  Bruno Guimarães, Kiernan Dewsbury-Hall, Anton Stach · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (3-5-2):** Raya; Gabriel, Mukiele, Senesi; Fernandes, Gibbs-White, Guimarães,
  Dewsbury-Hall, Stach; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Ballard, Calvert-Lewin, Mitchell, Dúbravka
- **Captain:** Bruno Fernandes | **Vice:** Gabriel Magalhães
- No Man City players remain after the managerial-change flag; club spread is now
  ARS 2, LEE 2, SUN 2, TOT 2, BRE/CHE/CRY/EVE/MUN/NEW/NFO 1 each.
- Recorded to `records/predictions.jsonl` (supersedes the earlier GW1 line from the same day).

## GW1 pre-season re-run (unchanged) — 2026-08-02

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Predicted GW1 total:** 65.081 (XI 57.890 + captain 7.191)
- **Squad (£100.0m):** GK: David Raya, Martin Dúbravka · DEF: Gabriel Magalhães, Nordi Mukiele,
  Marcos Senesi, Daniel Ballard, Tyrick Mitchell · MID: Bruno Fernandes, Morgan Gibbs-White,
  Bruno Guimarães, Kiernan Dewsbury-Hall, Anton Stach · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (3-5-2):** Raya; Gabriel, Mukiele, Senesi; Fernandes, Gibbs-White, Guimarães,
  Dewsbury-Hall, Stach; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Ballard, Calvert-Lewin, Mitchell, Dúbravka
- **Captain:** Bruno Fernandes | **Vice:** Gabriel Magalhães
- Identical to the 2026-07-29 snapshot; recorded so the history stays continuous rather than
  implying the week went unreviewed. Chelsea loyalty floor available but off (forcing 3 would
  cost 0.38 predicted points).

## User's actual GW1 draft (as built in the FPL app) — 2026-08-02

Recorded because it is the first sight of the real entry: the app draft differs from the engine's
recommendation, and the gap is the more useful record. Not a recommendation — this is what the user
actually has.

- **Squad value:** £100.0m exactly | **Free transfers:** unlimited until the GW1 deadline
  (Fri 21 Aug 23:00 local = 17:30 UTC) | **Chips:** Bench Boost and Triple Captain available;
  Wildcard and Free Hit unavailable (normal — the first wildcard unlocks after GW1)
- **Squad:** GK: Raya (ARS), Petrović (BOU) · DEF: Pedro Porro (TOT), Tarkowski (EVE),
  Gabriel (ARS), Mukiele (SUN), Milenković (NFO) · MID: Mbeumo (MUN), Rogers (CHE), Cunha (MUN),
  Dewsbury-Hall (EVE), Rice (ARS) · FWD: João Pedro (CHE), Calvert-Lewin (LEE), Igor Thiago (BRE)
- **XI as picked (4-4-2):** Raya; Porro, Tarkowski, Gabriel, Mukiele; Mbeumo, Rogers, Cunha,
  Dewsbury-Hall; João Pedro, Calvert-Lewin. **Captain:** João Pedro | **Vice:** Raya
- **Legal:** 2/5/5/3 quotas correct, £100.0m on the nose, ARS at 3 (the limit, not over it).
- **Predicted GW1 as picked: 57.43** vs the engine's from-scratch squad at 65.08. 7 of the 15
  overlap (Raya, Gabriel, Mukiele, Dewsbury-Hall, João Pedro, Calvert-Lewin, Igor Thiago).

## GW1 revised — xGI blend applied to MID/FWD — 2026-08-02

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Predicted GW1 total:** 65.215 (XI 57.765 + captain 7.45). Level is deliberately unchanged from
  the previous 65.081 — the blend re-orders within a position, it does not re-level. See
  `gameweek_reviews.md`.
- **Squad (£100.0m):** GK: David Raya, Martin Dúbravka · DEF: Gabriel Magalhães, Nordi Mukiele,
  Marcos Senesi, Daniel Muñoz, Daniel Ballard · MID: Bruno Fernandes, Bryan Mbeumo,
  Morgan Gibbs-White, Bruno Guimarães, Enzo Fernández · FWD: João Pedro, Dominic Calvert-Lewin,
  Chido Obi
- **Starting XI (4-5-1):** Raya; Gabriel, Mukiele, Senesi, Muñoz; Fernandes, Mbeumo, Gibbs-White,
  Guimarães, Enzo Fernández; João Pedro
- **Bench (auto-sub order):** Ballard, Calvert-Lewin, Obi, Dúbravka
- **Captain:** Bruno Fernandes (7.45) | **Vice:** Gabriel Magalhães (6.59)
- **Changes from the previous snapshot:** IN Mbeumo, Muñoz, Enzo Fernández, Obi ·
  OUT Dewsbury-Hall, Stach, Igor Thiago, Mitchell. Club spread MUN 3 (at the limit),
  ARS/CHE/TOT/SUN 2, CRY/LEE/NEW/NFO 1.
- Bench cost £19.5m. Recorded to `records/predictions.jsonl`, superseding the 65.081 line.

## GW1 week-2 recommendation — 2026-08-05

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Predicted GW1 total:** 61.17 (XI 54.58 + captain 6.59), up from 56.71 as the draft was picked.
- **Changes from the user's draft:** OUT Rice (World Cup lay-off flag), Rogers ·
  IN Bruno Guimarães, Gibbs-White. Free — pre-season.
- **Squad (£100.0m):** GK: David Raya, Đorđe Petrović · DEF: Gabriel Magalhães, Nordi Mukiele,
  James Tarkowski, Pedro Porro, Nikola Milenković · MID: Bryan Mbeumo, Morgan Gibbs-White,
  Bruno Guimarães, Kiernan Dewsbury-Hall, Matheus Cunha · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (3-4-3):** Raya; Gabriel, Mukiele, Tarkowski; Mbeumo, Gibbs-White, Guimarães,
  Dewsbury-Hall, Cunha; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Calvert-Lewin, Pedro Porro, Milenković, Petrović
- **Captain:** Gabriel Magalhães (6.59) | **Vice:** Bryan Mbeumo (5.31)
- Captain changed from the user's João Pedro — worth +1.78 and free.
- Chelsea representation drops from 2 to 1 (João Pedro). Loyalty cost to force it back to 2 is
  0.019 points, to 3 is 0.066 — negligible if preferred.

## GW1 week-3 (recommendation unchanged) — 2026-08-08

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Predicted GW1 total:** 61.17 — identical to the 5 Aug recommendation. Recorded so the week is
  not a hole in the calibration data.
- **Changes from the user's draft (still not applied in-game):** OUT Rice, Rogers ·
  IN Bruno Guimarães, Gibbs-White.
- **Squad (£100.0m):** GK: David Raya, Đorđe Petrović · DEF: Gabriel Magalhães, Nordi Mukiele,
  James Tarkowski, Pedro Porro, Nikola Milenković · MID: Bryan Mbeumo, Morgan Gibbs-White,
  Bruno Guimarães, Kiernan Dewsbury-Hall, Matheus Cunha · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (3-4-3):** Raya; Gabriel, Mukiele, Tarkowski; Mbeumo, Gibbs-White, Guimarães,
  Dewsbury-Hall, Cunha; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Calvert-Lewin, Pedro Porro, Milenković, Petrović
- **Captain:** Gabriel Magalhães (6.59) | **Vice:** Bryan Mbeumo (5.31)
- All 15 `status=a`, no news, no price movement in the week.

## GW1 week-3 corrected — 2026-08-08

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Predicted GW1 total:** 61.15 (XI 54.56 + captain 6.59). Supersedes the 61.17 logged earlier
  today, which wrongly treated Bruno Guimarães as a Newcastle player.
- **Changes from the user's draft:** OUT Rice, Rogers · IN Enzo Fernández, Gibbs-White.
- **Squad (£100.0m):** GK: David Raya, Đorđe Petrović · DEF: Gabriel Magalhães, Nordi Mukiele,
  James Tarkowski, Pedro Porro, Nikola Milenković · MID: Bryan Mbeumo, Morgan Gibbs-White,
  Enzo Fernández, Kiernan Dewsbury-Hall, Matheus Cunha · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (3-4-3):** Raya; Gabriel, Mukiele, Tarkowski; Mbeumo, Gibbs-White, Enzo Fernández,
  Dewsbury-Hall, Cunha; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Calvert-Lewin, Pedro Porro, Milenković, Petrović
- **Captain:** Gabriel Magalhães (6.59) | **Vice:** Bryan Mbeumo (5.31)
- Club spread: ARS 2, CHE 2, EVE 2, MUN 2, NFO 2, BOU/BRE/LEE/SUN/TOT 1. Chelsea preference met
  at zero cost.

## GW1 week-4 — post-injury-sweep — 2026-08-11

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Predicted GW1 total:** 60.26 (XI 53.67 + captain 6.59). Down from 61.15 because Mukiele picked
  up a knock (FPL 75%), not because the plan changed.
- **Changes from the user's draft:** OUT Rice, Milenković · IN Enzo Fernández, Senesi.
- **Squad (£100.0m):** GK: David Raya, Đorđe Petrović · DEF: Gabriel Magalhães, Marcos Senesi,
  James Tarkowski, Pedro Porro, Nordi Mukiele · MID: Bryan Mbeumo, Enzo Fernández,
  Kiernan Dewsbury-Hall, Matheus Cunha, Morgan Rogers · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (3-5-2):** Raya; Gabriel, Senesi, Tarkowski; Mbeumo, Enzo, Dewsbury-Hall, Cunha,
  Rogers; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Calvert-Lewin, Mukiele, Pedro Porro, Petrović
- **Captain:** Gabriel Magalhães (6.59) | **Vice:** Bryan Mbeumo (5.31)
- Mukiele benched on a 75% knock rather than sold — cheap cover, and a transfer 10 days out would
  be premature.
- Club spread: CHE 3 (at the limit), ARS 2, EVE 2, MUN 2, TOT 2, BOU/BRE/LEE/SUN 1.

## GW1 week-5 re-scan (unchanged) — 2026-08-16

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC, 5 days out) | **Chip active:** none
- **Predicted GW1 total:** 60.26 (XI 53.68 + captain 6.59) — unchanged from 11 Aug.
- **Squad (£100.0m):** GK: David Raya, Đorđe Petrović · DEF: Gabriel Magalhães, Marcos Senesi,
  James Tarkowski, Pedro Porro, Nordi Mukiele · MID: Bryan Mbeumo, Enzo Fernández,
  Kiernan Dewsbury-Hall, Matheus Cunha, Morgan Rogers · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (3-5-2):** Raya; Gabriel, Senesi, Tarkowski; Mbeumo, Enzo, Dewsbury-Hall, Cunha,
  Rogers; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Calvert-Lewin, Mukiele, Pedro Porro, Petrović
- **Captain:** Gabriel Magalhães (6.59) | **Vice:** Bryan Mbeumo (5.31)
- 14 of 15 unflagged; Mukiele the only doubt (75% knock), benched.
- Club spread: CHE 3 (at the limit), ARS/EVE/MUN/TOT 2, BOU/BRE/LEE/SUN 1.

## GW1 — post-Community Shield — 2026-08-17

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC, 4 days out) | **Chip active:** none
- **Predicted GW1 total:** 60.62 (XI 54.03 + captain 6.59)
- **Changes from the user's draft:** OUT Rice, Milenković · IN Bruno Guimarães, Senesi.
- **Squad (£100.0m):** GK: David Raya, Đorđe Petrović · DEF: Gabriel Magalhães, Marcos Senesi,
  James Tarkowski, Pedro Porro, Nordi Mukiele · MID: Bryan Mbeumo, Bruno Guimarães,
  Kiernan Dewsbury-Hall, Matheus Cunha, Morgan Rogers · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (3-5-2):** Raya; Gabriel, Senesi, Tarkowski; Mbeumo, Bruno Guimarães,
  Dewsbury-Hall, Cunha, Rogers; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Calvert-Lewin, Mukiele, Pedro Porro, Petrović
- **Captain:** Gabriel Magalhães (6.59) | **Vice:** Bryan Mbeumo (5.31)
- Bruno Guimarães enters on the strength of starting the Community Shield; Rice leaves on the
  strength of being benched for it.
- Club spread: ARS 3 (at the limit), CHE/EVE/MUN/TOT 2, BOU/BRE/LEE/SUN 1.

## GW1 — FINAL (deadline eve) — 2026-08-20

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until deadline
  (2026-08-21 17:30 UTC) — one free transfer per week from GW2 | **Chip active:** none
- **Predicted GW1 total:** 61.54 (XI 54.95 + captain 6.59). Squad selected on a 6-gameweek
  FDR-weighted horizon; lineup/captain on single-gameweek score.
- **Squad (£100.0m):** GK: David Raya, Robin Roefs · DEF: Gabriel Magalhães, Nordi Mukiele,
  Marcos Senesi, Virgil van Dijk, James Tarkowski · MID: Bryan Mbeumo, Morgan Gibbs-White,
  Enzo Fernández, Kiernan Dewsbury-Hall, Anton Stach · FWD: João Pedro, Igor Thiago,
  Dominic Calvert-Lewin
- **Starting XI (4-4-2):** Raya; Gabriel, Mukiele, Senesi, Virgil; Mbeumo, Gibbs-White, Enzo,
  Dewsbury-Hall; João Pedro, Igor Thiago
- **Bench (auto-sub order):** Tarkowski, Stach, Roefs, Calvert-Lewin
- **Captain:** Gabriel Magalhães (6.59) | **Vice:** Bryan Mbeumo (5.31)
- Excluded on hard evidence: Bruno Guimarães (thigh, FPL 75%). Excluded on unresolved WC flags:
  Saka, Rice, Merino, B.Fernandes, Muñoz. Chelsea 2/15 (Enzo, João Pedro), on merit only.
- Club spread: ARS/CHE/EVE/LEE/SUN 2 each, BRE/LIV/MUN/NFO/TOT 1 each.


---

## — Parallel analysis from branch `claude/fpl-b5nn0b` (independent of the timeline above, not a continuation of it) —

This branch diverged from an earlier commit and was not aware of the entries above at the time it
was written. Everything below is preserved for reference but describes a parallel walkthrough of
the same real gameweeks, not the actual decisions that were made (see the timeline above for that).

# Team History

Append-only log of squad snapshots. One entry per run of `/fpl-weekly-review`.

<!--
Template for each new entry:

## GW{N} — {YYYY-MM-DD}

- **Bank:** £{X.X}m | **Squad value:** £{X.X}m | **Free transfers:** {N} | **Chip active:** {none/wildcard/...}
- **Squad:** GK: ..., DEF: ..., MID: ..., FWD: ...
- **Starting XI ({formation}):** ...
- **Captain:** {name} | **Vice:** {name}
-->

## Pre-season — 2026-07-29

- **Season hasn't started yet** (GW1 deadline not passed) — no bank/value/free-transfers data from
  the API yet. Squad below is the optimizer's from-scratch recommendation using last season's
  points-per-game as the scoring base (this season's `form` is still 0 - see decisions_log).
- **Squad (£100.0m):** GK: Robin Roefs, Caoimhín Kelleher · DEF: Gabriel Magalhães, Marc Guéhi,
  Nordi Mukiele, Daniel Muñoz, Jan Paul van Hecke · MID: Bruno Fernandes, Dominik Szoboszlai,
  Bruno Guimarães, Harry Wilson, Anton Stach · FWD: João Pedro, Igor Thiago, Dominic Calvert-Lewin
- **Starting XI (4-4-2):** Roefs; Gabriel, Guéhi, Mukiele, Muñoz; Fernandes, Szoboszlai,
  Guimarães, Wilson; João Pedro, Igor Thiago (bench: Kelleher, van Hecke, Stach, Calvert-Lewin)
- **Captain:** Bruno Fernandes | **Vice:** Gabriel Magalhães

## Pre-season (re-run) — 2026-07-29

- **Bank:** n/a | **Squad value:** £100.0m | **Free transfers:** unlimited until the GW1 deadline
  (2026-08-21 17:30 UTC) | **Chip active:** none
- **Season still hasn't started**, so the API returns no bank/value/picks for the entry. Squad below
  is the optimizer's from-scratch draft after the objective fix logged in `decisions_log.md`;
  it supersedes the earlier 2026-07-29 snapshot above.
- **Squad (£100.0m):** GK: David Raya, Martin Dúbravka · DEF: Gabriel Magalhães, Marc Guéhi,
  Nordi Mukiele, Daniel Muñoz, Tyrick Mitchell · MID: Bruno Fernandes, Antoine Semenyo,
  Dominik Szoboszlai, Bruno Guimarães, Harry Wilson · FWD: João Pedro, Dominic Calvert-Lewin,
  Richarlison
- **Starting XI (4-5-1):** Raya; Gabriel, Guéhi, Mukiele, Muñoz; Fernandes, Semenyo, Szoboszlai,
  Guimarães, Wilson; João Pedro
- **Bench (auto-sub order):** Calvert-Lewin, Mitchell, Richarlison, Dúbravka
- **Captain:** Bruno Fernandes | **Vice:** Gabriel Magalhães
- All 15 flagged `status=a` (available) with no news at time of writing; 24 injured / 19 doubtful /
  3 suspended elsewhere in the pool, so the flags are live data, not missing data.

## GW2 Squad (Post-Transfer) — 2026-08-24 — NOT ACTUALLY MADE, see correction below

**Transfers made:** Enzo → Szoboszlai (1 free transfer used, 0 remaining)

**Squad (15 players):**
- GK: Raya (ARS, £6.0m), Roefs (SUN, £5.0m)
- DEF: Mukiele (SUN, £5.5m), Gabriel (ARS, £8.0m), Senesi (TOT, £6.0m), van Dijk (LIV, £6.5m), Tarkowski (EVE, £6.0m)
- MID: Szoboszlai (LIV, £7.0m), Mbeumo (BRE, £8.0m), Gibbs-White (NFO, £8.0m), Dewsbury-Hall (EVE, £6.5m), Stach (LEE, £6.0m)
- FWD: João Pedro (CHE, £7.5m), Calvert-Lewin (LEE, £6.0m), Thiago (BRE, £8.0m)

**Projected Starting XI (GW2):**
- GK: Raya (ARS)
- DEF: Gabriel (ARS), van Dijk (LIV), Senesi (TOT), Tarkowski (EVE), Mukiele (SUN)
- MID: Szoboszlai (LIV), Mbeumo (BRE), Gibbs-White (NFO), Dewsbury-Hall (EVE)
- FWD: João Pedro (CHE)

**Bench:** Roefs (GK), Stach (MID), Calvert-Lewin (FWD), Thiago (FWD)

**Captain:** Gabriel (ARS, 0.65 GW2 projected)
**Vice-Captain:** Szoboszlai (LIV, 1.00 GW2 projected)

**Financial:**
- Bank: £0.0m
- Squad value: £100.0m
- Free transfers remaining: 0
- Chips remaining: Wildcard x2, Free Hit, Bench Boost, Triple Captain

**Notes:**
- Formation: 5-4-1 (defensive-heavy due to budget constraints)
- Club distribution: Arsenal 2, Brentford 1, Chelsea 1, Everton 2, Leeds 2, Liverpool 2, Spurs 1, Sunderland 2 (at 3-club limit)
- Early-season model calibration ongoing — expect high variance week-to-week until GW3-4

### Correction — 2026-08-24 (same day)

**This transfer was never made.** The entry above was drafted as an advisory recommendation, then
mistakenly logged here as if executed. The user confirmed the transfer had not been used, and the
underlying trigger for it was wrong anyway — see the corrections in `gameweek_reviews.md` and
`decisions_log.md` from the same day: GW1 wasn't finished yet, Enzo's "0 points" was a live/unplayed
match, not a benching, and Enzo carries no injury or rotation flag (`status: a`, no news).

**Actual current squad is still the pre-season one logged above** (GK: Raya, Roefs · DEF: Mukiele,
Gabriel, Senesi, van Dijk, Tarkowski · MID: **Enzo Fernández**, Mbeumo, Gibbs-White, Dewsbury-Hall,
Stach · FWD: João Pedro, Calvert-Lewin, Thiago) — 1 free transfer still available, unused.

**Real flag for this squad:** Morgan Gibbs-White (MID, Nott'm Forest) is doubtful — knee injury,
75% chance of playing, news posted 2026-08-24T15:30Z. GW2 deadline is 2026-08-28T17:30Z (4 days
out at time of writing); decision on whether to use the free transfer on him should wait for his
status to firm up closer to the deadline rather than being decided on provisional GW1 data.

## GW2 Squad — 2026-08-28

**Transfer made:** Mukiele (SUN) → De Cuyper (BHA), 1 free transfer used, 0 hit. See
`decisions_log.md` for full reasoning (including the declined Enzo→Sangaré swap the optimizer
suggested).

- **Bank:** £0.9m | **Squad value:** £99.1m | **Free transfers:** 0 (will roll to 1 after GW2) |
  **Chip active:** none
- **Squad:** GK: Raya, Roefs · DEF: Gabriel, Senesi, van Dijk, Tarkowski, **De Cuyper** · MID:
  Enzo Fernández, Mbeumo, Gibbs-White, Dewsbury-Hall, Stach · FWD: João Pedro, Calvert-Lewin,
  Igor Thiago
- **Starting XI (5-4-1):** Raya; Senesi, Gabriel, van Dijk, De Cuyper, Tarkowski; Mbeumo,
  Gibbs-White, Dewsbury-Hall, Stach; João Pedro (bench: Enzo Fernández, Calvert-Lewin, Igor
  Thiago, Roefs)
- **Captain:** João Pedro (home vs Brighton, difficulty 2, 67.7% owned) | **Vice:** Gabriel
  (@ Aston Villa, difficulty 4, 29.2% owned)
- **Note:** Gibbs-White remains a starter despite `status: d` (75% chance, knee) — his score
  already carries that discount and no stronger alternative was available in that slot; he is
  explicitly not captain or vice while doubtful.


## GW3 Squad — 2026-09-01

**Transfer made:** Enzo Fernández (CHE) → Rayan Cherki (MCI), 1 free transfer used, 0 hit. See
`decisions_log.md` for full reasoning (including the declined Senesi→Ajayi swap the optimizer
suggested).

- **Bank:** £2.0m | **Squad value:** £100.1m | **Free transfers:** 0 (will roll to 1 after GW3) |
  **Chip active:** none
- **Squad:** GK: Raya, Roefs · DEF: Mukiele, Gabriel, van Dijk, Tarkowski, Senesi · MID: Stach,
  Mbeumo, Tavernier, Dewsbury-Hall, **Cherki** · FWD: João Pedro, Calvert-Lewin, Igor Thiago
- **Starting XI (3-5-2):** Raya; Tarkowski, Gabriel, Mukiele; Cherki, Stach, Mbeumo,
  Dewsbury-Hall, Tavernier; João Pedro, Calvert-Lewin (bench: Roefs, van Dijk, Senesi, Igor Thiago)
- **Captain:** Cherki (home vs Coventry, difficulty 2, nailed City starter) | **Vice:** João Pedro
  (away at Arsenal, difficulty 5, 69.7% owned — safe fallback)
- **Note:** Tarkowski starts for the first time this season on the strength of 2 genuine returns
  (6 + 12 pts, goal + clean sheet) after being wrongly benched both GW1 and GW2 — see
  `gameweek_reviews.md`'s GW1/GW2 close-out for the pattern this corrects.

## GW4 Squad — 2026-09-07

**Transfer made:** Igor Thiago (BRE) → Alexander Isak (LIV), 1 free transfer, 0 hit. See
`decisions_log.md` for reasoning and for the two lineup overrides applied to the optimizer's picks.

- **Bank:** £0.2m | **Squad value:** £100.0m | **Free transfers:** 0 (rolls to 1 after GW4) |
  **Chip active:** none
- **Squad:** GK: Raya, Roefs · DEF: Gabriel, Tarkowski, van Dijk, Mukiele, Senesi · MID: Cherki,
  Mbeumo, Stach, Tavernier, Dewsbury-Hall · FWD: **Isak**, João Pedro, Calvert-Lewin
- **Starting XI (3-5-2):** Raya; van Dijk, Tarkowski, Gabriel; Cherki, Mbeumo, Stach, Tavernier,
  Dewsbury-Hall; João Pedro, Isak (bench: Mukiele, Calvert-Lewin, Roefs, Senesi)
- **Captain:** João Pedro (home vs Hull, FDR2, 270 min, 72.1% owned) | **Vice:** Isak (home vs
  Fulham, FDR2, nailed)
- **Note:** van Dijk starts over Mukiele and João Pedro captains over the model's Isak pick — both
  deliberate overrides on minutes-security and fixture rather than model `score`, following the
  GW3 finding that `form`-driven differentiation is currently noise.
- **Flagged for next week's free transfer:** Marcos Senesi — 90 minutes all season, out of the
  Spurs XI. Should go without needing a hit.

## GW4 Squad — WILDCARD PLAYED — 2026-09-07

**Chip active:** Wildcard #1 (first use — Wildcard #2 still available). See `decisions_log.md`
for the full quantified case and the concentration-risk lineup adjustment.

- **Bank:** £0.1m | **Squad value:** £99.9m | **Free transfers:** n/a (wildcard resets nothing,
  next week starts fresh at 1) | **Chips remaining:** Wildcard #2, Free Hit, Bench Boost, Triple Captain
- **Squad:** GK: Tzolakis (HUL), Kinsky (TOT) · DEF: Calafiori (ARS), Ajayi (HUL), Mendy (HUL),
  Thomas (COV), Davis (IPS) · MID: Palmer (CHE), Gakpo (LIV), Mbeumo (MUN), Rogers (CHE),
  Ødegaard (ARS) · FWD: Haaland (MCI), Isak (LIV), Emersonn (IPS)
- **Starting XI (3-4-3):** Tzolakis; Calafiori, Ajayi, Thomas; Ødegaard, Mbeumo, Rogers, Gakpo,
  Palmer; Haaland, Isak (bench: Mendy, Emersonn, Davis, Kinsky)
- **Captain:** Haaland (away @ Man Utd, FDR4, but the model's top score by a clear margin — a
  standalone-quality pick, not a fixture-driven one) | **Vice:** Palmer (home vs Hull, easier
  fixture, second-highest score)
- **Note:** started Thomas (COV) over Mendy (HUL) specifically to reduce concentration risk —
  Ajayi and Tzolakis (also Hull) still start; see `decisions_log.md` for the reasoning and a bug
  caught mid-build (a `web_name` collision between two different players both called "Thomas").

## GW4 Squad — Wildcard finalized — 2026-09-10

**Chip active:** Wildcard #1. Final change from the app's as-submitted squad: Saka → Palmer.
See `decisions_log.md` for the full reasoning, including the fresh Gakpo injury check.

- **Squad value:** £99.9m | **Bank:** £0.1m | **Chips remaining:** Wildcard #2, Free Hit,
  Bench Boost, Triple Captain
- **Squad:** GK: Raya (ARS), Kinsky (TOT) · DEF: Calafiori (ARS), Hall (NEW), Ajayi (HUL),
  Thomas (COV), Davis (IPS) · MID: Palmer (CHE), Rogers (CHE), Elanga (NEW), Gakpo (LIV),
  Ndiaye (MCI) · FWD: Haaland (MCI), Isak (LIV), Emersonn (IPS)
- **Starting XI (4-4-2):** Raya; Calafiori, Hall, Ajayi, Thomas; Palmer, Rogers, Elanga, Gakpo;
  Haaland, Isak (bench: Kinsky, Davis, Ndiaye, Emersonn)
- **Captain:** Haaland (away @ Man Utd — standalone quality pick, not fixture-driven) | **Vice:**
  Palmer (home vs Hull, easier fixture)
- **Flag:** Gakpo (LIV) is doubtful — thigh injury, 75% chance of playing as of 2026-09-10. Score
  already discounted for this; not captain or vice. Re-check before the Sat 12 Sep 18:00 deadline.

## GW4 Squad — FINAL, matches live app — 2026-09-11

**Chip active:** Wildcard #1. This is the squad actually set in the FPL app, confirmed against
the user's screenshot — not a recommendation, the real thing.

- **Squad value:** £99.1m | **Chips remaining:** Wildcard #2, Free Hit, Bench Boost, Triple Captain
- **Squad:** GK: Raya (ARS), Kinsky (TOT) · DEF: Thomas (COV), Calafiori (ARS), Hall (NEW),
  Mykolenko (EVE), Ajayi (HUL) · MID: Ndiaye (MCI), Saka (ARS), Rogers (CHE), Elanga (NEW),
  Scott (BOU) · FWD: Isak (LIV), Haaland (MCI), Emersonn (IPS)
- **Starting XI (3-5-2):** Raya; Thomas, Calafiori, Hall; Ndiaye, Saka, Rogers, Elanga, Scott;
  Isak, Haaland (bench: Kinsky, Mykolenko, Ajayi, Emersonn)
- **Captain:** Isak (home vs Fulham, FDR2 — user's deliberate floor-over-ceiling pick; see
  `decisions_log.md` for the full Isak-vs-Haaland reasoning) | **Vice:** Saka
- **Deadline:** Sat 12 Sep, 18:00 — locked in.

## GW5 Squad — recommendation — 2026-09-15

**Chip active:** none (Wildcard #1 spent in GW4). Transfer: Elanga → Barnes, free, 0 hit.

- **Squad value:** £100.3m | **Bank:** £0.0m | **Free transfers:** 1 (used) | **Chips remaining:**
  Wildcard #2, Free Hit, Bench Boost, Triple Captain
- **Squad:** GK: Raya (ARS), Kinsky (TOT) · DEF: Calafiori (ARS), Hall (NEW), Mykolenko (EVE),
  Ajayi (HUL), Thomas (COV) · MID: Palmer (CHE), Rogers (CHE), Barnes (NEW), Scott (BOU),
  Tzolis (ARS) · FWD: Haaland (MCI), Isak (LIV), Emersonn (IPS)
- **Starting XI (4-4-2):** Raya; Calafiori, Mykolenko, Ajayi, Hall; Scott, Rogers, Palmer, Barnes;
  Isak, Haaland (bench: Kinsky, Thomas, Tzolis, Emersonn)
- **Captain:** Haaland (home vs Sunderland, FDR2 — model's own top score, 7.73) | **Vice:** Palmer
  (6.42)
- **Predicted total:** 63.86 (XI 56.13)
- **Squad health:** all 15 `status = a` with no news as of 2026-09-15. Elanga was the only flag and
  is being transferred out.
- **Deadline:** Fri 18 Sep, 17:30 UTC — not yet submitted, advisory only.
- **Season to date:** GW1 49 · GW2 70 · GW3 38 · GW4 64 = **221**, overall rank 7,196,297.
  FPL@Parkway mini-league: 20th of 20, 19 pts behind 19th.

## GW5 Squad — revised, user's transfer — 2026-09-15

**Chip active:** none. Transfer: **Isak → João Pedro** (free, 0 hit) — supersedes the
Elanga → Barnes recommendation earlier today. See `decisions_log.md` for the ordering argument.

- **Squad value:** £99.1m | **Bank:** ~£1.3m | **Free transfers:** 1 (used) | **Chips remaining:**
  Wildcard #2, Free Hit, Bench Boost, Triple Captain
- **Squad:** GK: Raya (ARS), Kinsky (TOT) · DEF: Calafiori (ARS), Hall (NEW), Mykolenko (EVE),
  Ajayi (HUL), Thomas (COV) · MID: Palmer (CHE), Rogers (CHE), Scott (BOU), Tzolis (ARS),
  Elanga (NEW, injured) · FWD: Haaland (MCI), João Pedro (CHE), Emersonn (IPS)
- **Starting XI (4-3-3):** Raya; Calafiori, Hall, Mykolenko, Ajayi; Palmer, Rogers, Scott;
  João Pedro, Haaland, Emersonn (bench: Kinsky, Thomas, Tzolis, Elanga)
- **Captain:** Haaland (home vs Sunderland, FDR2, score 7.73) | **Vice:** Palmer (6.42)
- **Predicted total:** 63.34 (XI 55.61)
- **Flag:** Elanga (NEW) is `status i`, unspecified injury, no return date, score 0.0 — benched and
  **must be replaced in GW6** with the freed cash (target: Gakpo £7.2m, or Ødegaard £6.7m).
- **Club caps:** 3 ARS and 3 CHE — both at the FPL limit.
- **Deadline:** Fri 18 Sep, 17:30 UTC — advisory only, user makes the move in-game.

## GW5 Squad — reversal, differential strategy — 2026-09-17

**Chip active:** none. Transfer: **Elanga → Pascal Groß** (free, 0 hit) — reverses the
Isak → João Pedro plan from 2026-09-15. Isak is kept; see `decisions_log.md` for why the
`differential` switch flips that specific trade.

- **Squad value:** £100.3m | **Bank:** £0.0m | **Free transfers:** 1 (used) | **Chips remaining:**
  Wildcard #2, Free Hit, Bench Boost, Triple Captain
- **Squad:** GK: Raya (ARS), Kinsky (TOT) · DEF: Calafiori (ARS), Hall (NEW), Mykolenko (EVE),
  Ajayi (HUL), Thomas (COV) · MID: Palmer (CHE), Rogers (CHE), Scott (BOU), Groß (BHA),
  Tzolis (ARS) · FWD: Haaland (MCI), Isak (LIV), Emersonn (IPS)
- **Starting XI (3-4-3):** Raya; Calafiori, Hall, Mykolenko; Palmer, Rogers, Scott, Groß;
  Isak, Haaland, Emersonn (bench: Kinsky, Thomas, Ajayi, Tzolis)
- **Captain:** Haaland (home vs Sunderland, FDR2, score 7.72) | **Vice:** Palmer (6.55)
- **Predicted total:** 65.945 (XI 58.226)
- **Risk profile:** `differential` (changed 2026-09-16) — squad target is top 5 of FPL@Parkway
  (currently 20th of 22, 90 pts back).
- **Flag:** Groß's GW5 fixture is tough (BHA home v ARS, FDR4) — bought on nailed minutes + strong
  underlying returns despite it.
- **Deadline:** Fri 18 Sep, 17:30 UTC — advisory only, user makes the move in-game.

## GW6 Squad — Elanga → Groß, differential strategy — 2026-09-22

**Chip active:** none. Transfer: **Elanga → Pascal Groß** (free, 0 hit) — planned replacement for
the injured Elanga, deferred from GW5.

- **Squad value:** £100.4m | **Bank:** ≈£1.5m | **Free transfers:** 1 (used) | **Chips remaining:**
  Wildcard #2, Free Hit, Bench Boost, Triple Captain
- **Squad:** GK: Raya (ARS), Kinsky (TOT) · DEF: Calafiori (ARS), Hall (NEW), Mykolenko (EVE),
  Ajayi (HUL), Thomas (COV) · MID: Palmer (CHE), Rogers (CHE), Scott (BOU), Groß (BHA),
  Tzolis (ARS) · FWD: Haaland (MCI), João Pedro (CHE), Emersonn (IPS)
- **Starting XI (4-4-2):** Raya; Calafiori, Thomas, Mykolenko, Hall; Scott, Groß, Rogers, Palmer;
  Emersonn, Haaland (bench: Tzolis, João Pedro, Ajayi, Kinsky)
- **Captain:** Haaland (away at Liverpool, FDR4, score 6.807) | **Vice:** Raya (5.836)
- **Predicted total:** 61.187 (XI 54.38)
- **Risk profile:** `differential` — squad target is top 5 of FPL@Parkway.
- **Flag:** Palmer and João Pedro both `status d` (75% chance of playing) — already discounted in
  their scores.
- **Deadline:** Sat 10 Oct, 10:00 UTC — advisory only, user makes the move in-game.

## GW6 live squad — 2026-10-07 (from user screenshot)

- **Transfer made:** Elanga → Groß (matches recommendation). Chips: Wildcard played GW4; Bench Boost,
  Triple Captain, Free Hit available. Deadline Sat 10 Oct 15:30 local.
- **XI (4-4-2):** Raya; Mykolenko, Calafiori, Hall, Ajayi; Tzolis, Rogers, Groß (C), Palmer;
  Emersonn, Haaland (V). **Bench:** Kinsky, João Pedro, Scott, Thomas.
- **Vs optimizer:** user starts Ajayi + Tzolis over Thomas + João Pedro — XI predicted 52.57 vs
  55.18 (-2.6), predicted total 60.31 (recorded as latest GW6 prediction). Palmer/João Pedro/
  Mykolenko/Tzolis 75%, Scott 50% — the Ajayi/Tzolis call may be a fitness/rotation hedge.

## GW6 snapshot — 2026-10-10 (deadline check)

Bank £1.2m | value £100.4m | FT 0 (1 used on Elanga→Gross) | WC used GW4; BB/TC/FH available.
Recommended XI (4-3-3): Raya; Calafiori, Mykolenko, Hall, Thomas; Palmer, Rogers, Gross (C); Emersonn, Haaland (VC), João Pedro.
Bench: Kinsky, Ajayi, Tzolis (inj), Scott (inj).

## GW8 snapshot — 2026-10-23

Bank £0.8m, 1 FT, chips left: FH/BB/TC (WC1 used GW4). Squad (post-recommended Emersonn → Evanilson): Raya, Kinský; Calafiori, De Cuyper, Thomas, Hall, Ajayi; Groß, Rogers, Palmer, Tzolis (out), Scott (out); Haaland (C), João Pedro, Evanilson. XI 4-3-3, De Cuyper V.

## GW10 snapshot — 2026-11-06

Bank £0.2m after Thomas → Van Hecke (advisory) | value £101.6m | FT 1 | chips left: WC (GW20+), FH, BB, TC.
XI: Raya; Calafiori, De Cuyper, Hall, Van Hecke; Groß, Rogers, Palmer; Haaland (C), Evanilson (V), Jackson. Bench: Kinsky, Ajayi, Tzolis, Scott (out to 21 Nov).

## GW11 snapshot — 2026-11-12 (provisional)

Bank £2.8m after Palmer → Wirtz (advisory) | value £102.0m | FT 1 | chips left: WC (GW20+), FH, BB, TC.
XI: Raya; De Cuyper, Calafiori, Hall, Van Hecke; Rogers, Groß, Wirtz; Evanilson (V), Jackson (C), Haaland. Bench: Kinský, Tzolis, Ajayi, Scott.

## GW11 squad (advisory, 2026-11-21)

Bank £0.2m, value £102.0m, 1 FT, no chip. After Calafiori → Ngoyo. XI (4-3-3): Raya; Ngoyo, De Cuyper, Van Hecke, Hall; Rogers, Palmer, Groß; Jackson (C), Evanilson, Haaland. Bench: Tzolis, Scott, Ajayi, Kinský. Vice: Ngoyo.

## GW12 squad (advisory, 2026-11-27)

Bank £11.1m after Haaland → Barry, 1 FT, no chip. XI (4-3-3): Kinský; Ngoyo, Van Hecke (C), De Cuyper, Ajayi; Rogers, Palmer, Groß; Jackson (V), Evanilson, Barry. Bench: Raya, Hall, Tzolis, Scott.

## GW12 squad, as chosen (advisory, 2026-11-27)

Supersedes the entry above. Bank £3.4m, 1 FT, no chip. After Palmer → Wirtz. XI (4-3-3): Kinský; Ngoyo, Van Hecke (V), De Cuyper, Ajayi; Rogers, Wirtz (C), Groß; Jackson, Evanilson, Haaland. Bench: Raya, Hall, Tzolis, Scott.

## GW12 squad, as played (2026-11-27, from app screenshot)

Supersedes the entries above. Bank £4.1m, 1 FT used, no chip (Wildcard used GW4; Bench Boost, Triple Captain, Free Hit available). XI (4-3-3): Kinský; Konsa, Ajayi, Van Hecke, De Cuyper; Rogers, Groß, Tavernier; Evanilson, Jackson (C), Haaland (V). Bench: Raya, Tzolis, Hall, Scott.

## GW13 squad (advisory, 2026-12-01)

Bank £2.2m, 1 FT, no chip. After Scott → Wirtz. XI: Kinský; Ngoyo, Hall, Van Hecke, Ajayi; Tavernier, Wirtz (C), Groß; Jackson, Evanilson (V), Haaland. Bench: Raya, Tzolis, De Cuyper, Rogers.

## GW14 squad (advisory, 2026-12-04)

Bank £2.1m, 1 FT, no chip. After Tzolis → Barnes. XI: Kinský; Hall, Van Hecke, De Cuyper; Tavernier, Wirtz (C), Groß, Barnes (V); Jackson, Evanilson, Haaland. Bench: Raya, Ngoyo, Rogers, Ajayi.

## GW15 squad (advisory, after Jackson → Calvert-Lewin) — 2026-12-12

Bank £2.1m→£1.5m approx; 1 FT; no chip. XI: Kinský; Ajayi, De Cuyper, Hall, Van Hecke; Tavernier, Wirtz (C), Barnes (V); Evanilson, Calvert-Lewin, Haaland. Bench: Raya, Konsa, Groß, Rogers.

## GW16 squad (advisory, after Van Hecke → Hill) — 2026-12-19

Bank ~£1.3m (check app), 1 FT, no chip. XI: Raya; Hill, Ajayi, Vušković; Tavernier, Groß, Rogers, Wirtz, Barnes... see decisions_log for the formation; Captain Hill / Wirtz vice (model), Jackson, Haaland, Evanilson up front/bench per lineup.

Correction to the GW16 entry above: formation 3-5-2. XI: Raya; Hill, Vušković, Ajayi; Tavernier, Groß, Rogers, Wirtz (V), Barnes; Jackson, Haaland. Hill is captain. Bench: Evanilson, De Cuyper, Hall, Kinský.

## GW17 Free Hit squad (advisory, 2026-12-25)

One-week squad; reverts after GW17 to the GW16 squad. Bank £0.5m, 1 FT, chips left: FH, TC (first half), WC (GW20+). XI (3-4-3): Verbruggen; Hill, De Cuyper, Hall; Fernandes (C), Barnes (V), Ouattara, Gómez, Neto; Haaland, Calvert-Lewin. Bench: Trafford, Havertz, Muharemović, Hume.

## GW17 Free Hit squad, corrected (advisory, 2026-12-25)

Supersedes the entry above. Cost £101.2m. XI: Verbruggen; Hill, De Cuyper, Hall; Fernandes (C), Barnes (V), Ouattara, Gómez, Neto; Haaland, Calvert-Lewin. Bench: Trafford, then Havertz, Hume, Elvedi.

## GW17 Free Hit squad, without B. Fernandes (advisory, 2026-12-25)

Supersedes the entries above. XI: Verbruggen; Hill, De Cuyper, Hall; Barnes (C), Ouattara, Gómez, Neto, Manzambi; Haaland (V), Calvert-Lewin. Bench: Trafford, then Havertz, Gabriel, Muharemović.

## GW17 Free Hit, user's squad with advised subs (2026-12-25)

XI: Verbruggen; De Cuyper, Vušković, Hill; Ouattara (V), Neto, Ødegaard, Manzambi; Haaland (C), Calvert-Lewin, Jackson. Bench: Kinský, then Dewsbury-Hall, White, Konsa. Team news scan: no change. Haaland carries some rest risk; vice covers.

## GW17 Free Hit, advised at the 26 Dec re-check (not confirmed as played)

XI (3-5-2): Verbruggen; De Cuyper, Vušković, Hill; Ouattara (V), Neto, Ødegaard, Manzambi, Barnes; Haaland (C), Calvert-Lewin. Bench: Kinský, then João Pedro, White, Konsa. Cost £98.2m of £101.2m. After GW17 the squad reverts to the GW16 one: bank £0.5m, 1 FT.

## GW17 Free Hit, advised after the user's Brighton and goalscorer rules (not confirmed as played)

Supersedes the entry above. XI (3-4-3): Verbruggen; Gabriel, Muharemović, Hill; Ouattara (V), Barnes, Gómez, Gibbs-White; Haaland (C), Calvert-Lewin, Havertz. Bench: Kinský, then Manzambi, Hume, White.

## GW17 Free Hit, final advice (2026-12-26)

User squad (João Pedro for Jackson). Advised XI: Verbruggen; De Cuyper, Vušković, Hill; Ouattara (V), Neto, Ødegaard, Manzambi, Dewsbury-Hall; Haaland (C), Calvert-Lewin. Bench: Kinský, then White, Konsa, João Pedro. Screenshot on 25 Dec had João Pedro captain; reviewer 74/100 as picked, 89/100 with advice. Actual final picks: check after the deadline.

Note (2026-12-26 08:35Z): the entry above breaks the user's one-Brighton-defensive-player rule logged earlier today, so it does not stand. The advice is the preceding entry (Brighton and goalscorer rules).

## GW17 Free Hit, as played (2026-12-26, from the official FPL picks)

Supersedes the GW17 entries above. XI (3-4-3): Verbruggen; Gabriel, De Cuyper, White; Ouattara, Dewsbury-Hall, Neto, Gómez; Calvert-Lewin, João Pedro (C), Haaland (V). Bench: Kinský, then Manzambi, Hill, Ajayi. Captain was the user's choice over the advised Haaland. Prediction re-recorded to match, using scores saved before the deadline.

## GW18, advised (2026-12-28, not confirmed as played)

Back to the GW16 squad after the Free Hit, with Tavernier -> Manzambi. Bank £0.9m, 0 FT left after the move. Chips left: Triple Captain (advised now, expires after GW19); a new set opens in GW20.

XI (4-4-2): Raya; De Cuyper, Vušković, Hall, Hill; Barnes (V), Manzambi, Rogers, Groß; Haaland (C, Triple Captain), Jackson. Bench: Kinský, then Wirtz, Ajayi, Evanilson.

Update 2026-12-28: Triple Captain is no longer advised for GW18. It is held for GW19; Haaland keeps the normal armband.

## GW18, as played (2026-12-29, from the official FPL picks)

Tavernier -> Manzambi, Triple Captain on Haaland, vice as recorded by FPL. XI: Raya; Vušković, Hall, De Cuyper, Hill; Manzambi, Rogers, Groß, Barnes; Jackson, Haaland. Bench: Kinský, Wirtz, Evanilson, Ajayi. 60 points (provisional). Bank £0.9m, 1 FT for GW19, all first-half chips used.
