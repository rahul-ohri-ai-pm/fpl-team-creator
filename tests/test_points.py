"""evals/points.py: points gained must follow FPL's own rules, without the network."""
import json

from engine.evaluate import load_predictions
from evals import points

POS = {i: p for i, p in enumerate(["GK", "DEF", "DEF", "DEF", "DEF", "MID", "MID", "MID", "MID", "FWD", "FWD",
                                   "GK", "DEF", "MID", "FWD", "FWD", "MID"])}
LINE = {"starters": list(range(11)), "bench": [11, 12, 13, 14], "captain": 9, "vice_captain": 5}


def live(scores, absent=()):
    return {"elements": [{"id": i, "stats": {"total_points": 0 if i in absent else scores.get(i, 2),
                                             "minutes": 0 if i in absent else 90}} for i in POS]}


def test_team_points_double_the_captain_and_use_the_bench():
    team = points.swap(LINE, [], POS)
    assert points.team_points(team, live({9: 10})) == 10 * 2 + 10 * 2
    assert points.team_points(team, live({9: 10}), armband=False) == 10 * 2 + 10
    # Captain absent: the first legal bench player comes on, and the vice is doubled.
    assert points.team_points(team, live({5: 6, 12: 8}, absent=[9])) == 9 * 2 + 6 + 8 + 6


def test_swap_moves_the_armband_when_the_captain_is_sold():
    team = points.swap(LINE, [(9, 15)], POS)
    assert (team["captain"], team["vice_captain"]) == (5, 15)
    assert 15 in team["starters"] and 9 not in team["starters"] + team["bench"]


def test_gain_is_against_doing_nothing_after_the_hit():
    move = {"gw": 1, "line": 1, "swaps": [[16, 5]], "hit": 4,
            "options": [{"label": "bench", "swaps": [[13, 7]], "hit": 0}, {"label": "fwd", "swaps": [[10, 15]], "hit": 0}]}
    weeks = {1: live({5: 9, 16: 3, 15: 7}), 2: live({5: 1, 16: 3})}
    got = points.score_move(move, [LINE], weeks, POS)
    assert got["weeks"] == [1, 2]
    assert got["gain"] == [9 - 3 - 4, 1 - 3]
    assert [o["gain"] for o in got["options"]] == [None, [5, 0]]


def test_free_hit_week_is_skipped_for_transfers():
    assert points.weeks_for({"gw": 16}, 30) == [16, 18, 19]
    assert points.weeks_for({"gw": 17, "weeks": [17]}, 30) == [17]


def test_moves_match_the_logged_teams():
    with open(points.MOVES_PATH, encoding="utf-8") as fh:
        moves = json.load(fh)
    predictions = load_predictions()
    last = [m["gw"] for m in moves if m["last"]]
    assert last == sorted(set(last))  # one counted piece of advice per gameweek
    for m in moves:
        if m["line"]:
            pred = predictions[m["line"] - 1]
            assert pred["event"] == m["gw"]
            assert {into for _, into in m["swaps"]} <= set(pred["starters"] + pred["bench"])
    cases = {c["id"] for c in json.load(open(points.MOVES_PATH.replace("moves", "cases"), encoding="utf-8"))}
    assert cases == {m["case"] for m in moves if "case" in m}


def test_triple_captain_against_vice_best_and_holding():
    picks = {"picks": [{"element": i, "is_captain": i == 9, "is_vice_captain": i == 5,
                        "multiplier": 3 if i == 9 else int(i < 11)} for i in range(15)]}
    weeks = {1: live({9: 3, 5: 8, 6: 10, 13: 20}), 2: live({9: 7})}
    got = points.triple_captain(1, picks, weeks)
    assert (got["extra"], got["vice"], got["best"], got["best_id"], got["held"]) == (3, 10, 14, 6, 7)
    assert points.triple_captain(2, picks, weeks)["held"] is None
    weeks[1] = live({5: 8}, absent=[9])  # captain did not play: the vice is tripled
    assert points.triple_captain(1, picks, weeks)["extra"] == 8
