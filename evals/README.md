# Evals for the weekly recommendation

An eval is a fixed set of examples plus a way to say which ones are good. This one has 20 real
recommendations from `records/decisions_log.md`, from GW1 to GW17. Nothing in it is made up.

| File | What it is |
|---|---|
| [RUBRIC.md](RUBRIC.md) | One page: what a good recommendation must do, and the worst failures |
| [labels.md](labels.md) | The 20 recommendations as written, with blanks for you to fill in |
| [cases.json](cases.json) | Facts for the code checks, with quotes from the records. Has the answers, so read it last |
| `run.py` | Runs the checks |

## Step 1: label the 20 cases

Do this first. Step 2, `cases.json` and the end of this page give away some answers.

1. Read [RUBRIC.md](RUBRIC.md). Change anything you disagree with.
2. Open [labels.md](labels.md) and click the pencil icon to edit it on GitHub.
3. Read the first case as if the deadline were tonight. Don't look up what happened next.
4. After **Verdict**, type only `pass` or `fail`. If you are torn, choose one and say why below.
5. After **Worst failure**, type the letter from the rubric, or `none`.
6. After **Why**, write one plain sentence. This matters most, because it shows what you care about.
7. Go top to bottom without going back. Some later cases correct earlier ones.
8. Do five, then stop and check that the rubric still says what you mean. Fix it, then do the rest.
9. Click **Commit changes** to save. You can stop and come back at any point.

A filled-in case looks like this (an invented example, not one of the 20):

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

- Squads come straight from `predictions.jsonl`. Transfer counts, bank and budget were copied by hand from
  the records, so those checks are only as good as what was logged. Before 25 December the engine budgeted
  at current prices, not selling prices, so an older "bank" figure may be too high.
- Club limits are checked only for the 4 cases where the records list every player's club.
- The original GW17 Free Hit's exact cost was never logged. Its check compares the budget it was built to
  (£103.5m) with the real one (£101.2m).
- The chip-expiry check looks for the phrases used in these records, so new wording may need adding.
- Twenty cases, chosen to include known mistakes, show kinds of failure. They don't give a failure rate.
