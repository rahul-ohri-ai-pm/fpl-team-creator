# Evals for the weekly recommendation

An eval is a fixed set of examples plus a way to say which ones are good. This one has 24 real
recommendations from `records/decisions_log.md`, from GW1 to GW17. Nothing in it is made up.

| File | What it is |
|---|---|
| [RUBRIC.md](RUBRIC.md) | One page: what a good recommendation must do, and the worst failures |
| [labels.md](labels.md) | The 24 recommendations as written, with blanks for you to fill in |
| [cases.json](cases.json) | Facts for the code checks, with quotes from the records. Has the answers, so read it last |
| [clubs.json](clubs.json) | Each player's club, with the quote from the records that says so |
| `run.py` | Runs the checks |
| `points.py`, [moves.json](moves.json) | The main measure: real FPL points the advice gained |

## The main measure: points

The goal is the team that scores the most points, so that is what the advice is judged on. The pass or fail
labels below are side notes that explain *why* advice was or wasn't convincing; you don't have to fill them in.

```
python -m evals.points
```

It needs the internet for FPL's public results, and costs nothing. It prints three things:

1. **Transfers and chips**: points gained over doing nothing, after any hit, for the next gameweek and the next three.
   The captain's bonus is left out of transfers, so the two don't get mixed up.
2. **Whole team**: the team advised each week, against the one you played and the FPL average. Your own Bench Boost
   and Triple Captain points are left out of the comparison.
3. **Captain**: the advised captain, against always picking Haaland.
4. **Triple Captain**: what the chip added when it was played, against tripling your vice-captain or the best
   starter instead, and against holding it one more gameweek.

How to read it:

- Teams are the ones logged before each deadline. Only the points are looked up afterwards.
- "Doing nothing" keeps the sold player in the bought player's place, with FPL's automatic substitutions. The
  line-up is frozen for all three weeks, and transfers skip GW17 because the Free Hit team played instead.
- Totals count one piece of advice per week, marked `*`: the last one given before you overruled it. Later advice
  built around your own choice is listed but not counted. Corrections to a fact, like having one free
  transfer and not two, aren't overrules.
- Doing nothing is a low bar when the sold player is injured. Beating it doesn't prove the best player was bought.
- An option that sells a benched player shows "can't tell", because nobody logged whether the new player would start.
- GW16 and GW18 have fewer than three gameweeks so far. Three-week windows also overlap, so the three-week total isn't the same as points on the season score.
- One gameweek is mostly luck. Look at the totals and patterns, not a single row.

After each week's advice, add a line to `moves.json`: the gameweek, the line number in `records/predictions.jsonl`,
the players swapped (out, in), any hit, and the other options you were shown.

## Which ones to label, if you want to

Start with the eight you followed, because that is the
advice you acted on: GW3, GW5 (hold), GW6 (deadline), GW7 (one transfer), GW8, GW9, GW10 and GW11 (Konsa).

`cases.json` records what you did after each one, and `run.py` prints it in a **followed** column:

- **followed**: you made the main move (the transfer, chip or hold) and picked the advised captain.
- **partly**: you did one of the two.
- **no**: you did neither.

Line-up changes don't count against "followed". On the GW17 Free Hit, the chip counts as the main move, even though
your 15 players differed. In GW4 the Wildcard replaced the single Isak transfer, so that one counts as "no". All this comes from FPL's record of
your transfers and teams, checked on 26 December 2026. For GW3 the records don't show whether the advice or
the transfer came first.

Followed is not the same as pass. You followed GW8 and still failed it. Good advice can be turned down, and
bad advice can be followed.

## Step 1: label

Do this first. Step 2, `cases.json` and the end of this page give away some answers.

1. Read [RUBRIC.md](RUBRIC.md). Change anything you disagree with.
2. Open [labels.md](labels.md) and click the pencil icon to edit it on GitHub.
3. Read the first case as if the deadline were tonight. Don't look up what happened next.
4. After **Verdict**, type only `pass` or `fail`. If you are torn, choose one and say why below.
5. After **Worst failure**, type the letter from the rubric, or `none`.
6. After **Why**, write one plain sentence. This matters most, because it shows what you care about.
7. Go top to bottom without going back. Some later cases correct earlier ones.
8. Do five, then stop and check that the rubric still says what you mean. Fix it, then do the rest of the ones you followed.
9. Click **Commit changes** to save. You can stop and come back at any point.

A filled-in case looks like this (an invented example, not one of the 24):

> - **Verdict (pass or fail):** fail
> - **Worst failure (A to F, or none):** F
> - **Why, in one sentence:** It lists three possible transfers and never says which one to make.

You won't always see prices, bank or free transfers, because the entries didn't always state them. Judge
what is there. If the gap would have stopped you following the advice, that is a reason to fail it.

## Step 2: run the checks

Ask Claude to run it, or do it yourself from an up-to-date copy of the repo:

```
git pull
pip install -e .
python -m evals.run
```

It uses no network and no AI model, so it costs nothing. `FAIL` marks a real past mistake, and `-` means
the check doesn't apply or the records never logged the data. It then counts your labels and lists any case
you passed where a later entry admits a mistake. You may still be right: the point is to look at the
disagreement.

The last line says OK when the checks flag exactly the failures listed in `cases.json`. That tells you the
checks still work. It doesn't prove that there are no other mistakes.

## What this can't tell you (read after labelling)

- Squads come straight from `predictions.jsonl`. Transfer counts, prices and budgets were copied by hand,
  then tested against quotes from the records. For 13 cases the number of transfers is also counted from
  the squad logged before.
- Before 25 December the engine budgeted at current prices, not selling prices, so an older "bank" figure
  may be too high. Five cases log enough prices to redo the sum. Six (GW6 deadline, GW8, GW9, GW10, GW11 Konsa, GW16) only show
  that the logged bank was not negative. Seven have no usable cost: GW3 and GW4 (Isak) because the logged
  bank doesn't add up from the logged prices, GW6 (Groß) because two entries disagree, and both later
  GW5 cases and both GW7 cases because nothing was logged.
- Club limits are checked for 18 cases. GW2 logged no squad to check, and the records don't give the club of
  several GW17 Free Hit players.
- The original GW17 Free Hit's exact cost was never logged. Its check compares the budget it was built to
  (£103.5m) with the real one (£101.2m).
- The chip-expiry check looks for the phrases used in these records, so new wording may need adding.
- Cases marked in chat from GW12 on show Rahul's score for that week before he marks, at his request. Knowing the
  result can sway a mark, so judge whether the advice was sound, not whether the week went well. For GW11 the
  score was behind a tap, and GW8 didn't show it.
- Twenty-four cases, chosen to include known mistakes, show kinds of failure. They don't give a failure rate.
