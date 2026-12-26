"""Checks past recommendations for mistakes that code can decide.

    python -m evals.run

Every case in cases.json is a real entry in records/. Whether a recommendation was
*good* is a human call, made in labels.md; prediction accuracy is engine/evaluate.py's job.
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter

from engine.evaluate import PREDICTIONS_PATH, load_predictions
from engine.optimize import CLUB_LIMIT, FORMATION_LIMITS, POSITION_QUOTAS
from engine.planner import FIRST_HALF_LAST, HIT_COST, chips_available

HERE = os.path.dirname(os.path.abspath(__file__))
RECORDS = os.path.dirname(PREDICTIONS_PATH)
CASES_PATH = os.path.join(HERE, "cases.json")
LABELS_PATH = os.path.join(HERE, "labels.md")

with open(os.path.join(HERE, "clubs.json"), encoding="utf-8") as _fh:
    CLUBS = json.load(_fh)  # player id -> club, each with the quote from records/ that says so


def load_cases() -> list[dict]:
    with open(CASES_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def record_section(filename: str, heading: str) -> str:
    """The text under one heading in a records/ file, up to the next heading."""
    with open(os.path.join(RECORDS, filename), encoding="utf-8") as fh:
        parts = re.split(r"^#{2,3} (.+)$", fh.read(), flags=re.M)
    found = [body.strip() for title, body in zip(parts[1::2], parts[2::2]) if title == heading]
    if len(found) != 1:
        raise ValueError(f"{len(found)} sections titled {heading!r} in {filename}")
    return found[0]


# Each check returns (True/False, detail), or (None, why) when the records don't
# hold what it needs. A gap is reported as a gap, never as a pass.

def check_squad(case, pred, text):
    if pred is None:
        return None, "no prediction recorded"
    squad = pred["starters"] + pred["bench"]
    pos = pred["positions"]
    have = Counter(pos[str(p)] for p in squad)
    xi = Counter(pos[str(p)] for p in pred["starters"])
    if len(set(squad)) != 15 or have != Counter(POSITION_QUOTAS):
        return False, f"not a legal 15: {dict(have)}"
    if len(pred["starters"]) != 11 or not all(lo <= xi[k] <= hi for k, (lo, hi) in FORMATION_LIMITS.items()):
        return False, f"not a legal XI: {dict(xi)}"
    return True, "legal 15 and XI"


def check_captain(case, pred, text):
    if pred is None:
        return None, "no prediction recorded"
    c, v = pred["captain"], pred["vice_captain"]
    ok = c != v and {c, v} <= set(pred["starters"])
    return ok, "captain and vice both start" if ok else "captain/vice not two different starters"


def check_clubs(case, pred, text):
    if pred is None:
        return None, "no prediction recorded"
    squad = pred["starters"] + pred["bench"]
    clubs = Counter(CLUBS[str(p)]["club"] for p in squad if str(p) in CLUBS)
    club, n = clubs.most_common(1)[0]
    unknown = len(squad) - sum(clubs.values())
    if n <= CLUB_LIMIT and unknown:
        return None, f"club not recorded for {unknown} players"
    return n <= CLUB_LIMIT, f"most from one club: {n} ({club})"


def check_budget(case, pred, text):
    if "budget" in case:
        spend, limit = case["budget"]["spend"], case["budget"]["limit"]
        what = "built to a budget of" if "note" in case["budget"] else "costs"
        return spend <= limit, f"{what} £{spend / 10}m; the real limit was £{limit / 10}m"
    left = case.get("bank_after")
    if "deal" in case:
        d = case["deal"]
        left = d["bank_before"] + d["sold"] - d["bought"]
        if case.get("bank_after", left) != left:
            return False, f"prices leave £{left / 10}m, entry says £{case['bank_after'] / 10}m"
    if left is None:
        return None, "cost not recorded"
    return left >= 0, f"£{left / 10}m left in the bank"


def check_hit(case, pred, text):
    if "transfers" not in case:
        return None, "transfers unlimited (pre-season or chip)"
    t = case["transfers"]
    due = max(0, t["made"] - t["free"]) * HIT_COST
    return due == t["hit_stated"], (f"{t['made']} transfer(s) with {t['free']} free costs {due} points, "
                                    f"entry says {t['hit_stated']}")


def check_chip(case, pred, text):
    if "chip" not in case:
        return None, "no chip played"
    ok = case["chip"] in chips_available({"chips": case["chips_used"]}, case["event"])
    return ok, f"{case['chip']} {'available' if ok else 'not available'} in GW{case['event']}"


# shortcut: matches the wordings used in these records; extend it when a new case says it differently.
_HOLD = re.compile(r"chips on hold|chips: (?:all )?hold|hold(?:ing)? (?:\w+ ){0,3}chips|holding them for double", re.I)
_EXPIRY = re.compile(rf"(?:expire|lost) (?:after|at|by) (?:the )?GW{FIRST_HALF_LAST}\b", re.I)


def check_chip_expiry(case, pred, text):
    if case["event"] > FIRST_HALF_LAST or not _HOLD.search(text):
        return None, "no advice to hold chips"
    ok = bool(_EXPIRY.search(text))
    return ok, ("says" if ok else "never says") + f" that held chips are lost after GW{FIRST_HALF_LAST}"


CHECKS = {
    "squad": check_squad, "captain": check_captain, "clubs": check_clubs, "budget": check_budget,
    "hit": check_hit, "chip": check_chip, "chip_expiry": check_chip_expiry,
}


def run_case(case: dict, predictions: list[dict]) -> dict:
    line = case.get("prediction_line")
    pred = predictions[line - 1] if line else None
    text = record_section("decisions_log.md", case["entry"])
    return {name: check(case, pred, text) for name, check in CHECKS.items()}


def followed(case: dict) -> str:
    """Did Rahul do it? This says nothing about whether the advice was good."""
    parts = [case["taken"][k] for k in ("move", "captain") if case["taken"][k] is not None]
    return "followed" if all(parts) else "partly" if any(parts) else "no"


def read_labels(text: str) -> dict:
    """{case id: "pass" | "fail" | ""} from labels.md. Anything else stops with a plain message."""
    parts = re.split(r"^## (\S+).*$", text, flags=re.M)
    out = {}
    for cid, body in zip(parts[1::2], parts[2::2]):
        verdict = re.findall(r"^- \*\*Verdict \(pass or fail\):\*\*(.*)$", body, flags=re.M)
        if len(verdict) != 1 or verdict[0].strip().lower() not in ("", "pass", "fail"):
            sys.exit(f"labels.md, case {cid}: after Verdict, type only pass or fail (or leave it blank).")
        out[cid] = verdict[0].strip().lower()
    return out


def main() -> int:
    cases, predictions = load_cases(), load_predictions()
    mark = {True: "ok", False: "FAIL", None: "-"}
    print(f"{'case':<26}" + "".join(f"{n:<12}" for n in CHECKS) + "followed")
    failures, surprises = [], []
    for case in cases:
        results = run_case(case, predictions)
        print(f"{case['id']:<26}" + "".join(f"{mark[ok]:<12}" for ok, _ in results.values()) + followed(case))
        failed = {n for n, (ok, _) in results.items() if ok is False}
        failures += [f"  {case['id']}: {n}: {results[n][1]}" for n in CHECKS if n in failed]
        if failed != set(case["expected_failures"]):
            surprises.append(f"  {case['id']}: expected {case['expected_failures']}, got {sorted(failed)}")

    print("\n- means not applicable, or the records don't hold the data.")
    print(f"\nMistakes found by code ({len(failures)}):", *failures, sep="\n")
    with open(LABELS_PATH, encoding="utf-8") as fh:
        labels = read_labels(fh.read())
    verdicts = Counter(labels.values())
    print(f"\nHuman labels: {verdicts['pass']} pass, {verdicts['fail']} fail, {verdicts['']} still blank.")
    missed = [c["id"] for c in cases if c["known_mistakes"] and labels.get(c["id"]) == "pass"]
    if missed:
        print("You passed these, but a later entry admits a mistake (known_mistakes in cases.json):",
              ", ".join(missed))
    if surprises:
        print("\nPROBLEM: checks differ from expected_failures in cases.json:", *surprises, sep="\n")
        return 1
    print("\nOK: the checks flagged exactly the failures listed in cases.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
