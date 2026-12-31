"""Multi-gameweek planner and chip calendar (engine.planner).

Synthetic pools only - no network. As in test_optimize, the right answer is
obvious by construction so a wrong constraint shows up as a wrong plan.
"""
import datetime as dt

from engine.optimize import optimal_squad
from engine.planner import (
    chip_calendar, chips_available, schedule_expiring_chips, fixture_structure, gameweek_scores,
    plan_transfers, return_date,
)


def make_pool(n_per_pos=8, n_clubs=20):
    players, pid = {}, 1
    for pos in ("GK", "DEF", "MID", "FWD"):
        for i in range(n_per_pos):
            players[pid] = {"score": 1.0 + i * 0.5, "pos": pos, "team": pid % n_clubs,
                            "cost": 40 + i * 5, "name": f"{pos} {i}"}
            pid += 1
    return players


def setup(weeks=3):
    players = make_pool()
    squad = optimal_squad(players, budget=800)
    budget = sum(players[p]["cost"] for p in squad)
    scores = {t: {p: v["score"] for p, v in players.items()} for t in range(1, weeks + 1)}
    return players, squad, budget, scores


def starters_by_score(squad, players):
    return sorted(squad, key=lambda p: players[p]["score"], reverse=True)


def test_holds_and_rolls_free_transfers_when_nothing_is_better():
    players, squad, _, scores = setup()
    plan = plan_transfers(scores, players, squad, bank=0, free_transfers=1)
    assert all(not wk["in"] for wk in plan["weeks"])
    assert [wk["free_transfers"] for wk in plan["weeks"]] == [1, 2, 3]
    assert plan["total"] == plan["hold_total"]


def test_an_injured_starter_is_replaced_with_the_free_transfer_not_a_hit():
    players, squad, _, scores = setup()
    out = starters_by_score(squad, players)[0]
    for week in scores.values():
        week[out] = 0.0
    plan = plan_transfers(scores, players, squad, bank=0, free_transfers=1)
    first = plan["weeks"][0]
    assert first["out"] == [out] and len(first["in"]) == 1
    assert sum(wk["hits"] for wk in plan["weeks"]) == 0


def test_hits_are_charged_only_beyond_the_free_transfers():
    """Two big losses, one free transfer: two moves in week one cost exactly one hit,
    and the solver can't pay an extra -4 to bank a free transfer for later."""
    players, squad, _, scores = setup()
    a, b = starters_by_score(squad, players)[:2]
    for week in scores.values():
        week[a] = week[b] = 0.0
    plan = plan_transfers(scores, players, squad, bank=0, free_transfers=1, hit_margin=0)
    first = plan["weeks"][0]
    assert set(first["out"]) == {a, b}
    assert first["hits"] == 1
    assert plan["weeks"][1]["free_transfers"] == 1


def test_no_hits_mode_never_charges():
    players, squad, _, scores = setup()
    for p in starters_by_score(squad, players)[:3]:
        for week in scores.values():
            week[p] = 0.0
    plan = plan_transfers(scores, players, squad, bank=0, free_transfers=1, allow_hits=False)
    assert all(wk["hits"] == 0 for wk in plan["weeks"])


def test_plan_respects_squad_rules_every_week():
    players, squad, budget, scores = setup()
    for week in scores.values():
        week[starters_by_score(squad, players)[0]] = 0.0
    for wk in plan_transfers(scores, players, squad, bank=0, free_transfers=2)["weeks"]:
        assert len(wk["squad"]) == 15 and len(wk["starters"]) == 11
        assert sum(players[p]["cost"] for p in wk["squad"]) <= budget


def test_return_date_parses_and_rolls_the_year():
    today = dt.date(2026, 10, 23)
    assert return_date("Hamstring injury - Expected back 1 Nov", today) == dt.date(2026, 11, 1)
    assert return_date("Expected back 5 Jan", dt.date(2026, 12, 20)) == dt.date(2027, 1, 5)
    assert return_date("Thigh injury - Unknown return date", today) is None


def test_fixture_structure_finds_doubles_and_blanks():
    fx = [{"event": 9, "team_h": 1, "team_a": 2}, {"event": 9, "team_h": 1, "team_a": 3},
          {"event": None, "team_h": 4, "team_a": 5, "finished": False}]
    s = fixture_structure(fx, 9, n_teams=4)
    assert s[9]["doubles"] == [1] and s[9]["blanks"] == [4]
    assert s["unscheduled"] == 1


def test_chips_available_tracks_wildcard_halves():
    hist = {"chips": [{"name": "wildcard", "event": 4}, {"name": "bboost", "event": 6}]}
    assert chips_available(hist, 8) == ["wildcard (GW20+)", "freehit", "3xc"]
    # The second half opens a fresh set of every chip.
    assert chips_available(hist, 21) == ["wildcard", "freehit", "bboost", "3xc"]


def test_chip_calendar_holds_chips_in_a_flat_week():
    players, squad, budget, scores = setup(weeks=1)
    plan = plan_transfers(scores, players, squad, bank=0, free_transfers=1)
    rows = chip_calendar(plan, scores, players, budget, ["bboost", "3xc", "freehit"])
    assert {r["chip"] for r in rows} == {"bboost", "3xc", "freehit"}
    # Gameweek 1 is in the first half, so these chips expire at GW19: one chip per
    # gameweek, so the single week on the table is given to the best of them.
    assert sum(r["use"] for r in rows) == 1
    assert all(r["expires"] == 19 for r in rows)


def test_second_half_chips_do_not_expire_and_stay_threshold_gated():
    players, squad, budget, scores = setup(weeks=1)
    scores = {21: scores[1]}
    plan = plan_transfers(scores, players, squad, bank=0, free_transfers=1)
    rows = chip_calendar(plan, scores, players, budget, ["bboost", "3xc", "freehit"])
    assert not any(r["use"] for r in rows) and all(r["expires"] is None for r in rows)


def test_first_half_chips_are_scheduled_before_gw19_expiry():
    rows = [{"event": g, "chip": c, "gain": v, "use": False}
            for g, (b, t, f) in {16: (14, 6, 6), 17: (14.4, 5.7, 5), 18: (13, 6, 3), 19: (13, 6.2, 1.6)}.items()
            for c, v in (("bboost", b), ("3xc", t), ("freehit", f))]
    best = schedule_expiring_chips(rows)
    assert best == {"bboost": 17, "freehit": 16, "3xc": 19}
    assert sorted((r["chip"], r["event"]) for r in rows if r["use"]) == sorted(best.items())


# --- gameweek_scores: every planned week is priced on its own fixtures ----

def league(fixtures, **overrides):
    """GW17 is next; player 1's club has `fixtures` = [(event, difficulty), ...]."""
    b = {
        "events": [{"id": i, "finished": i < 17, "deadline_time": f"2026-12-{i + 9:02d}T11:00:00Z"}
                   for i in range(1, 22)],
        "teams": [{"id": i, "short_name": f"T{i}"} for i in (1, 2)],
        "elements": [dict({"id": 1, "web_name": "P1", "first_name": "F", "second_name": "L1",
                           "element_type": 3, "team": 1, "now_cost": 60, "points_per_game": "5.0",
                           "form": "5.0", "minutes": 1440, "chance_of_playing_next_round": None,
                           "selected_by_percent": "5.0", "news": ""}, **overrides)],
    }
    fx = [{"event": gw, "team_h": 1, "team_a": 2, "team_h_difficulty": d, "team_a_difficulty": 3}
          for gw, d in fixtures]
    return b, fx


def week_scores(fixtures, **overrides):
    scores, players = gameweek_scores(*league(fixtures, **overrides), 17, horizon=3,
                                      today=dt.date(2026, 12, 20))
    return [scores[gw][1] for gw in (17, 18, 19)], players[1]


def test_first_week_ignores_later_fixtures():
    easy_run, _ = week_scores([(17, 2), (18, 1), (19, 1)])
    hard_run, _ = week_scores([(17, 2), (18, 5), (19, 5)])
    assert easy_run[0] == hard_run[0]


def test_same_fixture_scores_the_same_in_any_week():
    """Same basis every week, SCORE_CALIBRATION included exactly once (via `base`)."""
    (first, middle, last), p = week_scores([(17, 2), (18, 5), (19, 2)])
    assert first == last > middle
    assert first == round(p["base"] * (0.8 + 0.75 * 0.4), 3)  # FDR 2 -> ease 0.75


def test_first_week_blank_scores_zero_and_double_scores_twice():
    blank, _ = week_scores([(18, 3), (19, 3)])
    assert blank[0] == 0 and blank[1] > 0
    double, _ = week_scores([(17, 3), (17, 3), (18, 3), (19, 3)])
    assert abs(double[0] - 2 * double[1]) <= 0.001


def test_first_week_keeps_the_injury_flag_even_when_a_return_date_has_passed():
    """FPL's chance_of_playing is about the next round, so it beats the news text there."""
    scores, _ = week_scores([(17, 3), (18, 3), (19, 3)], chance_of_playing_next_round=0,
                            news="Knock - Expected back 21 Dec")
    assert scores[0] == 0 and scores[1] > 0


def test_triple_captain_gain_does_not_depend_on_which_week_the_fixture_falls_in():
    b, fx = league([(17, 1), (18, 5), (19, 1)])
    scores, players = gameweek_scores(b, fx, 17, horizon=3)
    pool = make_pool()
    squad = optimal_squad(pool, budget=800)
    # Everyone in the pool plays for club 1's fixtures; only the week differs.
    week = {gw: {p: scores[gw][1] for p in pool} for gw in scores}
    plan = {"weeks": [{"event": gw, "squad": squad} for gw in sorted(week)]}
    gain = {r["event"]: r["gain"] for r in chip_calendar(plan, week, pool, 800, ["3xc"])}
    assert gain[17] == gain[19] > gain[18]


def test_free_hit_gain_does_not_depend_on_which_week_the_fixtures_fall_in():
    """GW17 and GW19 have identical fixtures and GW18 reverses them, so a squad built
    for GW18 gains the same from a Free Hit in 17 as in 19, and nothing in 18."""
    b, _ = league([])
    template = b["elements"][0]
    b["teams"] = [{"id": i, "short_name": f"T{i}"} for i in range(1, 21)]
    b["elements"] = [dict(template, id=i, web_name=f"P{i}", element_type=1 + i % 4,
                          team=1 + (i // 4) % 20, form=str(3 + i % 7 * 0.5))
                     for i in range(160)]
    fx = [{"event": gw, "team_h": home, "team_a": home + 10,
           "team_h_difficulty": h, "team_a_difficulty": 6 - h}
          for gw, h in ((17, 1), (18, 5), (19, 1)) for home in range(1, 11)]
    scores, players = gameweek_scores(b, fx, 17, horizon=3)
    squad = optimal_squad({p: dict(v, score=scores[18][p]) for p, v in players.items()},
                          1000, bench_weight=0.0)
    plan = {"weeks": [{"event": gw, "squad": squad} for gw in (17, 18, 19)]}
    gain = {r["event"]: r["gain"] for r in chip_calendar(plan, scores, players, 1000, ["freehit"])}
    assert gain[17] == gain[19] > 0
    assert gain[18] == 0
