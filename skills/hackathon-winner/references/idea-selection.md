# Choosing the idea

Contents: where ideas come from, elimination tests, scoring, attack, one-sentence form.

## Exclude the default answers first

Write the ten ideas an assistant would give anyone who pasted this brief. Many entrants will build exactly those. One of them may return only with an advantage that others cannot copy during the event: data, access, domain knowledge, or a result already obtained.

## Where better ideas come from

Look for evidence first and let the idea follow.

1. **Repeated complaints.** Issue trackers, forums, support channels, app reviews. Note the date and how many people say it.
2. **Money or time already spent.** Manual work, spreadsheets, paid intermediaries, a bot someone maintains badly.
3. **New capability.** A feature released recently that makes something possible. Ask what could not be built six months ago.
4. **Sponsor gaps.** What the docs promise and nobody demonstrates; what the sponsor asks builders for.
5. **Regional gaps.** A local rail, rule, language or habit that global teams ignore.
6. **The builder's own history.** Past jobs, tools they built for themselves, industries they know. This is the hardest advantage to copy.
7. **Earlier failures.** Someone tried, and the reason it failed no longer applies. Name the reason and what changed.
8. **Loss events.** Hacks, fraud, errors and disputes with a known cost.

Judge each candidate against the whole market. An example the user gave illustrates a direction and is not a boundary.

## Elimination tests

One failure removes the candidate, or forces a change that passes.

| Test | Question | Fails when |
|---|---|---|
| Rules | Is it allowed for this builder in this event? | Any disqualifying rule applies |
| Budget | Can it be built, deployed and judged within the stated budget? | It needs money the user has not approved |
| Person | Who exactly has this problem, and when did it last happen? | The answer is "users", "traders", "companies" |
| Today | What do they do now, and why is that bad enough to change? | The present way is good enough |
| Removal | If the sponsor's technology is removed, what gets worse? | Nothing a judge would notice |
| Demo | Can the key result be seen within 90 seconds? | It needs a long explanation, or data that takes days |
| Reality | Will the demo use real data or a real network action? | The central result has to be faked |
| Retell | Can a judge repeat it to another judge in one sentence? | The sentence needs "and also" |
| Harm | Can it cause loss, or need a licence, if used as intended? | The risk cannot be contained in the demo |

For the budget and reality tests, look for a design where a test network is honest. A product whose liquidity comes from its own participants works truthfully on devnet. A swap app with no liquidity does not.

## Scoring

Score survivors from 1 to 5 in `assets/ideas.json`. If the event publishes criteria, replace the default weights with them and keep evidence for each score.

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Problem evidence | Opinion | Several independent public sources | Measured cost, or users already paying to solve it |
| Specific user | Broad group | A clear role | A role, place and moment, and a way to reach them |
| Technology needed | Decorative | Useful | The product depends on a distinctive capability |
| Difference | Same as existing | Better in one real way | A mechanism or asset competitors lack |
| Visible result | Explained in words | Seen in a normal flow | Understood at once, and checkable by the judge |
| Builder advantage | None | Relevant skill | Rare knowledge, access or earlier work |
| First users | "Social media" | A named channel | Commitments, integrations or existing users |

Rules the script enforces: no evidence caps a score at 2; a failed elimination test removes the idea; results within 5 points of each other are a tie.

In a tie, prefer the idea whose riskiest assumption can be tested soonest.

**Feasibility is not in the score on purpose.** It would reward small ideas. Handle difficulty by testing the hard part first in Phase 3 and by building in layers.

## Attack the leader

- Search for the closest five products, including closed companies and entries from past events. Record the difference in one line each.
- An existing competitor does not kill an idea. It shows demand. A missing answer to "why would someone choose this one?" does.
- Write the harshest honest rejection a judge could give, then change the idea until that sentence is no longer true.
- State what new fact would make you drop it.

## One-sentence form

> [Product] lets [specific user] [do the thing] without [present cost or risk], by [the mechanism].

Good: "Tally shows carbon-credit buyers when the same project was credited in two registries, by matching the public records of six registries."

Weak: "An AI-powered platform changing the future of climate finance."
