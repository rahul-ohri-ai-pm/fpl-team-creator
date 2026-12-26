"""The eval set in evals/: its cases must trace back to records/, and its checks must bite."""
import copy
import os
import re

import pytest

from engine.evaluate import load_predictions
from evals import run

CASES = run.load_cases()
PREDICTIONS = load_predictions()


def flat(text):
    return " ".join(text.split())


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_case_traces_to_records_and_fails_only_where_expected(case):
    sources = case["evidence"] + case["known_mistakes"]
    for s in sources:
        assert flat(s["quote"]) in flat(run.record_section(s["file"], s["heading"]))
    quotes = " ".join(s["quote"] for s in case["evidence"])
    budget = case.get("budget", {})
    for tenths in (case.get("bank_after"), *case.get("deal", {}).values(),
                   budget.get("spend"), budget.get("limit")):
        assert tenths is None or f"£{tenths / 10}m" in quotes
    if "prediction_line" in case:
        pred = PREDICTIONS[case["prediction_line"] - 1]
        assert (pred["event"], pred["predicted_total"]) == (case["event"], case["predicted_total"])
    results = run.run_case(case, PREDICTIONS)
    assert {n for n, (ok, _) in results.items() if ok is False} == set(case["expected_failures"])
    if case["expected_failures"]:
        assert case["known_mistakes"], "an expected failure needs a record that admits it"


def test_label_sheet_shows_every_case_word_for_word():
    with open(run.LABELS_PATH, encoding="utf-8") as fh:
        sheet = fh.read()
    assert list(run.read_labels(sheet)) == [c["id"] for c in CASES]
    unquoted = flat("\n".join(line.removeprefix(">").strip() for line in sheet.splitlines()))
    for case in CASES:
        assert flat(run.record_section("decisions_log.md", case["entry"])) in unquoted
        if "prediction_line" in case:
            pred = PREDICTIONS[case["prediction_line"] - 1]
            block = sheet.split(f"\n## {case['id']} ")[1].split("\n## ")[0]
            assert all(name in block for name in pred["names"].values())
            assert f"{pred['names'][str(pred['captain'])]} (C)" in block


def test_followed_is_worked_out_from_the_move_and_the_captain():
    taken = lambda move, captain: {"taken": {"move": move, "captain": captain}}
    assert run.followed(taken(True, True)) == "followed"
    assert run.followed(taken(True, False)) == run.followed(taken(False, True)) == "partly"
    assert run.followed(taken(False, False)) == run.followed(taken(False, None)) == "no"
    assert all(run.followed(c) and c["taken"]["did"] for c in CASES)


def test_labels_reject_anything_but_pass_or_fail():
    sheet = "## a (Gameweek 1)\n- **Verdict (pass or fail):** {}\n"
    assert run.read_labels(sheet.format("Pass")) == {"a": "pass"}
    assert run.read_labels(sheet.format("")) == {"a": ""}
    with pytest.raises(SystemExit):
        run.read_labels(sheet.format("maybe"))


def test_checks_catch_a_broken_squad_and_captain():
    case = next(c for c in CASES if c["id"] == "gw04-wildcard")
    pred = PREDICTIONS[case["prediction_line"] - 1]
    keeper = next(p for p in pred["bench"] if pred["positions"][str(p)] == "GK")

    two_keepers = copy.deepcopy(pred)
    out = next(p for p in pred["starters"] if pred["positions"][str(p)] == "MID")
    two_keepers["starters"][two_keepers["starters"].index(out)] = keeper
    two_keepers["bench"][two_keepers["bench"].index(keeper)] = out
    assert run.check_squad(case, two_keepers, "")[0] is False

    duplicate = copy.deepcopy(pred)
    duplicate["bench"][0] = duplicate["starters"][0]
    assert run.check_squad(case, duplicate, "")[0] is False

    assert run.check_captain(case, dict(pred, captain=keeper), "")[0] is False


def test_chip_checks():
    used = {"event": 10, "chip": "freehit", "chips_used": [{"name": "freehit", "event": 3}]}
    assert run.check_chip(used, None, "")[0] is False
    assert run.check_chip(dict(used, event=20), None, "")[0] is True  # a new set opens at GW20
    assert run.check_chip_expiry({"event": 10}, None, "Chips on hold.")[0] is False
    assert run.check_chip_expiry({"event": 10}, None, "Chips on hold until GW18; they expire after GW19.")[0] is True
    assert run.check_chip_expiry({"event": 10}, None, "Hold all chips for a double/blank GW")[0] is False
    assert run.check_chip_expiry({"event": 10}, None, "Holding all four chips. Nothing is lost by waiting past GW19.")[0] is False
    assert run.check_chip_expiry({"event": 25}, None, "Chips on hold.")[0] is None


def test_transfer_counts_match_the_records():
    """Count moves from the squad logged before, and find the free transfers in a quote."""
    counted = 0
    for case in (c for c in CASES if "transfers" in c):
        t = case["transfers"]
        if "squad_before_line" in case:
            before, after = (set(p["starters"] + p["bench"]) for p in
                             (PREDICTIONS[case[k] - 1] for k in ("squad_before_line", "prediction_line")))
            assert len(after - before) == t["made"], case["id"]
            counted += 1
        quotes = " ".join(s["quote"] for s in case["evidence"] + case["known_mistakes"])
        if t["free"] == 0:
            assert "0 FT remaining" in quotes or "1 free transfer already spent" in quotes, case["id"]
        else:
            assert re.search(rf"\b{t['free']} (FT|free transfer|available|of {t['free']} free)", quotes), case["id"]
        assert t["hit_stated"] == 0  # every entry here claims no hit, in its own words
        entry = run.record_section("decisions_log.md", case["entry"])
        assert re.search(r"no hit|0 hit|1 free transfer \(available: 1\)|Hit taken:\*\* 0|finds no hit|\| 0 \|", entry), case["id"]
    assert counted == 13


def test_chips_used_match_the_records():
    for case in (c for c in CASES if "chip" in c):
        quotes = " ".join(s["quote"] for s in case["evidence"])
        for used in case["chips_used"]:
            assert {"wildcard": "Wildcard used GW4", "bboost": "Bench Boost"}[used["name"]] in quotes
        if not case["chips_used"]:
            assert "both still available" in quotes


def test_club_table_traces_to_records():
    names = {pid: name for p in PREDICTIONS for pid, name in p["names"].items()}
    for pid, c in run.CLUBS.items():
        with open(os.path.join(run.RECORDS, c["file"]), encoding="utf-8") as fh:
            assert flat(c["quote"]) in flat(fh.read())
        assert c["player"] == names[pid]
        assert c["club"] in c["quote"] or (c["club"], "Arsenal player") == ("ARS", c["quote"][-14:])


def test_club_limit_check(monkeypatch):
    pred = {"starters": list(range(11)), "bench": list(range(11, 15))}
    clubs = {str(i): {"club": "ARS" if i < 4 else f"C{i}"} for i in range(15)}
    monkeypatch.setattr(run, "CLUBS", clubs)
    assert run.check_clubs({}, pred, "")[0] is False
    clubs["3"]["club"] = "MUN"
    assert run.check_clubs({}, pred, "")[0] is True
    del clubs["3"]
    assert run.check_clubs({}, pred, "")[0] is None


def test_budget_check_does_the_sum():
    deal = {"bank_before": 2, "sold": 98, "bought": 72}
    assert run.check_budget({"deal": deal, "bank_after": 28}, None, "")[0] is True
    assert run.check_budget({"deal": deal, "bank_after": 30}, None, "")[0] is False
    assert run.check_budget({"deal": dict(deal, bought=101)}, None, "")[0] is False
