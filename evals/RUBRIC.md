# What a good FPL recommendation must do

Draft for Rahul to edit. This is your quality bar, so change anything you disagree with.

**The question for every case:** if you had read only this, before the deadline, could you have
followed it and been well advised?

**Judge the advice, not the result.** A sound captain pick can score 2 points and a careless one can
score 13. Whether the points arrived is already measured by `engine/evaluate.py`.

## It passes if it does all six

1. **Says exactly what to do.** Hold, transfer X for Y, or play a chip, plus any points hit.
2. **Can really be done.** It fits the real squad, bank, free transfers and moves already made.
3. **Rests on true, current facts.** Results, clubs and injury news are right as of that day.
4. **Explains the pick and shows the options.** Why this player should do well, not only a predicted
   score, and the best 3-4 options side by side, including doing nothing. Options mean different players to
   buy for the same player sold; selling someone else is a separate decision. A -4 hit must gain more than 4 points over 3 gameweeks (`config/settings.md`).
5. **Warns about what could go wrong.** Doubtful players, deadlines, thin evidence.
6. **Names captain and vice-captain, with a reason** when the choice is close or goes against the model.

Small gaps, such as a missing price, do not fail a case. One failure from the list below does.

## The worst failures, most serious first

| Letter | Failure | What it looks like |
|---|---|---|
| **A** | Can't be done | Over budget, illegal squad, a hit it didn't mention, a chip that isn't available |
| **B** | Built on a wrong fact | A player's club, fitness or results are wrong or out of date |
| **C** | Misses something that costs you | A deadline or risk you needed to know about isn't mentioned |
| **D** | Missing or wrong reasoning | No reason for the player, no other options shown, judging over the wrong number of weeks, chasing one lucky score, or taking a hit the rule rules out |
| **E** | Sounds surer than it is | Hides a near tie, a small sample or a known weakness in the model |
| **F** | Unclear | You finish reading and still don't know what to do |

If two apply, choose the one higher in the table.

## Who decides what

Code checks the parts of A and C that are pure rules: squad shape, club limit, budget, hit cost, chip
availability and chip expiry. Everything else is your judgement, recorded in [labels.md](labels.md).
