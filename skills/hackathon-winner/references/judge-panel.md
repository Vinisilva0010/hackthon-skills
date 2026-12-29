# Judge panel

A review by someone who knows the reasoning behind the project finds little. Give each reviewer only what the real judge gets: video or script, form text, README, public URL, repository. If separate agents are available and the user accepts the cost, use one fresh agent per role. Otherwise do one pass per role, finish it before the next, and quote the material for each criticism.

## Roles

1. **Skimmer.** Sees 30 seconds and the first two lines. Writes what the product does and for whom. If that is wrong, nothing else matters yet.
2. **Sponsor engineer.** Opens the code. Is the integration real, needed and correct? Which line proves it?
3. **Investor or operator.** Who pays, why now, why this builder, how do the first ten users arrive, what happens if a larger company copies it?
4. **Attacker.** Uses the public product without permission, tries to break value rules, looks for keys and for claims the code does not support.
5. **Rival.** Has a similar project. Names what they do better and which claim here is exaggerated.

For a weekend event, replace role 3 with someone who judges design and completion. For a benchmark contest, skip the panel.

## Each review returns

- A score for every official criterion, with the evidence seen.
- The sentence this judge would repeat to another judge.
- The strongest reason to reject.
- One change that would raise the score most.

Scores: 1 absent, 2 claimed but not shown, 3 works, 4 better than most entries seen, 5 would defend it in the final discussion. Start at 2 and move up only for things that can be seen.

## Using the result

1. Merge duplicates. Order by effect on the score, not by ease.
2. Fix the top item, then ask only the affected role again.
3. If the same problem returns, redesign that part. Do not keep patching it.
4. Stop when no remaining finding would change a score, or only cosmetic ones are left.

These scores find weaknesses. They are not a forecast, so do not tell the user that a high panel score means a prize.
