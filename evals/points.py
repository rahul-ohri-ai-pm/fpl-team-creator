"""Scores past advice on the one thing that matters: real FPL points gained.

    python -m evals.points

moves.json lists each piece of advice, the options recorded beside it, and what Rahul did
instead. Every squad is the one logged before the deadline; only the points are looked up
afterwards. Needs the public FPL API, and costs nothing.
"""
from __future__ import annotations

import json
import os
from concurrent.futures import ThreadPoolExecutor
from statistics import mean, stdev

from engine.evaluate import actual_minutes, actual_points, apply_auto_subs, load_predictions
from engine.fetch import get_bootstrap, get_entry_history, get_entry_picks, get_event_live

TEAM = 1669770
HAALAND = 411  # the simplest captain rule to beat
FREE_HIT_WEEK = 17  # the permanent squad didn't play, so transfers earned nothing that week
MOVES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "moves.json")


def swap(team: dict, swaps, positions: dict) -> dict:
    """Each bought player takes the sold player's place. If the captain is sold, the vice gets the armband."""
    new = {out: into for out, into in swaps}
    missing = set(new) - set(team["starters"] + team["bench"])
    if missing:
        raise ValueError(f"not in the squad: {missing}")
    captain, vice = team["captain"], team["vice_captain"]
    if captain in new:
        captain, vice = vice, captain
    captain, vice = new.get(captain, captain), new.get(vice, vice)
    out = {"starters": [new.get(p, p) for p in team["starters"]], "bench": [new.get(p, p) for p in team["bench"]],
           "captain": captain, "vice_captain": vice}
    return {**out, "positions": {str(p): positions[p] for p in out["starters"] + out["bench"]}}


def team_points(team: dict, live: dict, armband: bool = True) -> int:
    """Real points of a team, with FPL's automatic substitutions and captain rule."""
    points, minutes = actual_points(live), actual_minutes(live)
    xi, _ = apply_auto_subs(team, minutes)
    captain = team["captain"] if minutes.get(team["captain"]) else team["vice_captain"]
    return sum(points.get(p, 0) for p in xi) + (points.get(captain, 0) if armband else 0)


def weeks_for(move: dict, last_week: int) -> list[int]:
    """The next three gameweeks the squad really played, fewer if they haven't happened yet."""
    weeks = move.get("weeks") or [g for g in range(move["gw"], move["gw"] + 4) if g != FREE_HIT_WEEK][:3]
    return [g for g in weeks if g <= last_week]


def undo(swaps):
    return [(into, out) for out, into in swaps]


def score_move(move: dict, predictions: list[dict], live: dict, positions: dict) -> dict:
    """Points gained over doing nothing, by gameweek, for the advice and each recorded option.

    Transfers are scored without the captain's bonus, so a transfer and an armband are never
    mixed up (main() compares captains separately). Chips replace the whole team, so they keep it.
    An option gains None when it sells a benched player: the records don't say if the new one would start.
    """
    if "hold_line" in move:
        hold = swap(predictions[move["hold_line"] - 1], undo(move.get("hold_undo", [])), positions)
    if move["line"] is None:
        advised = swap(hold, move["swaps"], positions)
    else:
        advised = swap(predictions[move["line"] - 1], [], positions)
        if "hold_line" not in move:
            hold = swap(advised, undo(move["swaps"]), positions)
    armband = not move["swaps"]
    weeks = weeks_for(move, max(live))
    base = [team_points(hold, live[g], armband) for g in weeks]

    def gain(team, hit):
        out = [team_points(team, live[g], armband) - b for g, b in zip(weeks, base)]
        return [out[0] - hit] + out[1:]

    options = [{**o, "gain": None if {out for out, _ in o["swaps"]} & set(hold["bench"])
                else gain(swap(hold, o["swaps"], positions), o["hit"])} for o in move["options"]]
    return {"weeks": weeks, "gain": gain(advised, move["hit"]), "options": options}


def triple_captain(gw: int, picks: dict, live: dict) -> dict:
    """What a played Triple Captain was worth, in points on the gameweek score.

    `extra` is the gain over a normal armband on the same player. `vice` and `best` are the gain from
    tripling the vice-captain or the best starter instead (the played captain then counts once).
    `held` is the extra from the same player a gameweek later, None until that gameweek is final.
    """
    points, minutes = actual_points(live[gw]), actual_minutes(live[gw])
    cap = next(p["element"] for p in picks["picks"] if p["is_captain"])
    vice = next(p["element"] for p in picks["picks"] if p["is_vice_captain"])
    tripled = cap if minutes.get(cap) else vice
    best = max((p["element"] for p in picks["picks"] if p["multiplier"]), key=lambda p: points.get(p, 0))
    extra = points.get(tripled, 0)
    return {"captain": tripled, "extra": extra,
            "vice": 2 * (points.get(vice, 0) - extra), "vice_id": vice,
            "best": 2 * (points.get(best, 0) - extra), "best_id": best,
            "held": actual_points(live[gw + 1]).get(tripled, 0) if gw + 1 in live else None}


def main() -> None:
    boot = get_bootstrap()
    done = [e["id"] for e in boot["events"] if e["finished"] and e["data_checked"]]
    average = {e["id"]: e["average_entry_score"] for e in boot["events"]}
    kinds = {t["id"]: t["singular_name_short"] for t in boot["element_types"]}
    positions = {p["id"]: {"GKP": "GK"}.get(kinds[p["element_type"]], kinds[p["element_type"]]) for p in boot["elements"]}
    names = {p["id"]: p["web_name"] for p in boot["elements"]}
    with ThreadPoolExecutor(6) as pool:
        live = dict(zip(done, pool.map(get_event_live, done)))
        picks = dict(zip(done, pool.map(lambda g: get_entry_picks(TEAM, g), done)))
    history = {w["event"]: w for w in get_entry_history(TEAM)["current"]}
    predictions = load_predictions()
    with open(MOVES_PATH, encoding="utf-8") as fh:
        moves = [m for m in json.load(fh) if m["gw"] in live]

    print("1. TRANSFERS AND CHIPS: points gained over doing nothing, after any hit")
    print(f"{'':4}{'advice (* = counted in the totals)':44}{'next GW':>8}{'3 GWs':>7}  by week")
    final = []
    for m in moves:
        r = score_move(m, predictions, live, positions)
        star = "*" if m["last"] else " "
        print(f"GW{m['gw']:<3}{star} {m['advice']:42}{r['gain'][0]:>+7}{sum(r['gain']):>+7}  {r['weeks']} {r['gain']}")
        for o in r["options"]:
            who = "you: " if o.get("rahul") else "or: "
            got = f"{o['gain'][0]:>+7}{sum(o['gain']):>+7}" if o["gain"] else "  can't tell: the sold player was benched"
            print(f"{'':10}{who + o['label']:38}{got}")
        if m["last"]:
            final.append((m, r))
    swaps = [(r["gain"][0], sum(r["gain"])) for m, r in final if m["swaps"]]
    one, three = zip(*swaps)
    print(f"\n{len(swaps)} final transfers: next GW {sum(one):+}, up to three GWs {sum(three):+}, "
          f"average {mean(three):+.1f}, spread {stdev(three):.1f}, positive {sum(x > 0 for x in three)}")

    print("\n2. WHOLE TEAM AND CAPTAIN: the advised team against the team you played. Both leave out Bench Boost "
          "and Triple Captain points; the FPL average and your official score include them.")
    print(f"{'GW':4}{'advised':>8}{'you':>5}{'FPL avg':>9}{'official':>9}   captain advised / yours")
    total = [0] * 6
    captains = []  # advised, always Haaland, best starter; only weeks he was in the advised team
    for m, _ in final:
        if m["line"] is None:
            continue  # GW2 logged no team
        g, pred = m["gw"], predictions[m.get("team_line", m["line"]) - 1]
        mine = picks[g]["picks"]
        points, minutes = actual_points(live[g]), actual_minutes(live[g])
        played = [p["element"] for p in mine if p["position"] <= 11]
        cap = next(p["element"] for p in mine if p["is_captain"])
        vice = next(p["element"] for p in mine if p["is_vice_captain"])
        armband = lambda c, v: points.get(c, 0) if minutes.get(c) else points.get(v, 0)
        you_c, adv_c = armband(cap, vice), armband(pred["captain"], pred["vice_captain"])
        you = sum(points.get(p, 0) for p in played) + you_c - history[g]["event_transfers_cost"]
        advised = team_points(pred, live[g])
        row = [advised, you, average[g], history[g]["points"], adv_c, you_c]
        total = [a + b for a, b in zip(total, row)]
        print(f"{g:<4}{advised:>8}{you:>5}{average[g]:>9}{history[g]['points']:>9}   "
              f"{names[pred['captain']]} {adv_c} / {names[cap]} {you_c}")
        if HAALAND in pred["starters"]:
            captains.append((adv_c, armband(HAALAND, pred["vice_captain"]),
                             max(points.get(p, 0) for p in pred["starters"])))
    print("sum ", *total)
    advised_c, haaland, best = map(sum, zip(*captains))
    print(f"\n3. CAPTAIN over {len(captains)} GWs (points before doubling): advised {advised_c}, "
          f"always Haaland {haaland}, best starter with hindsight {best}")

    print("\n4. TRIPLE CAPTAIN: points the chip added to the gameweek score")
    for g in done:
        if picks[g]["active_chip"] == "3xc":
            t = triple_captain(g, picks[g], live)
            print(f"GW{g} {names[t['captain']]}: {t['extra']:+} over a normal armband. Tripling instead: vice "
                  f"{names[t['vice_id']]} {t['vice']:+}, best with hindsight {names[t['best_id']]} {t['best']:+}. "
                  f"Held for GW{g + 1}: {'not final yet' if t['held'] is None else format(t['held'], '+')}")


if __name__ == "__main__":
    main()
