---
name: hackathon-winner
description: Plan, build and submit hackathon projects that compete for the top prizes, from reading the rules to the final submission and the judge interview. Use whenever the user mentions a hackathon, sidetrack, bounty contest, Colosseum, Superteam Earn, ETHGlobal, Devpost, MLH, DoraHacks or a buildathon, pastes a link to one, asks for a project idea to win, wants an idea criticised, or needs a pitch, demo video, README or submission form for one, even if they only ask for one piece. Also use for "hackathon", "ideia para ganhar", "roteiro do pitch", "submissao", "jurado". Not for general startup advice or job take-home tests.
---

# Hackathon Winner

Help the builder submit the entry with the best real chance of a prize. No process can guarantee a win: judges have discretion and most entries lose. What can be controlled is choosing a contest and track with reachable odds, solving a problem that can be proven, finishing the product, and making a tired judge understand it at once.

## Why the process looks like this

Coding agents made working demos cheap. In Colosseum's 2026 Crypto World's Fair, 83.9% of 2,973 projects had a live product URL. Having a demo is therefore the entry ticket. Prizes are decided by what is still scarce: a specific user, evidence, a reason the builder is the right one, technical depth that a judge can check, and clear communication. Spend effort there.

Three habits lose contests, and each gate below exists to stop one of them:

- **Finding out too late.** A required form field, a single-project rule or a "start fresh" rule discovered after building makes the work ineligible.
- **Taking the first plausible idea.** The idea an assistant proposes first is the idea it proposes to every other entrant.
- **Stopping at "it works".** One thin flow with no depth loses to an equally clear project that went further.

## Working rules

- **Answer in the user's language.** Write repository files and submission text in the language the event requires, usually English. When you deliver English pitch text to someone who works in another language, add a translation so they know what they are saying.
- **Look things up.** Rules, deadlines, prizes, sponsor SDKs and competitors change. Read the live page before stating any of them, and give the link. The reference files here are dated snapshots.
- **Label claims** as `verified` (with source), `reported by the user` or `assumption`. An assumption that the plan depends on gets tested first.
- **Never invent** users, traction, quotes, partnerships, team members, metrics or results. Judges ask in interviews, a false claim can disqualify the entry, and it damages the builder's name. Weak evidence is presented as what it is.
- **Decide technical questions yourself** and say why. Ask the user only for what only they know: background, budget, constraints, preferences.
- **Do not lower ambition because the builder is alone or time is short.** Order the work instead: one complete path first, then layers of depth, each finished before the next starts.
- **Raise a poor fit once, briefly, with the reason.** If the user still wants to enter, help them enter well.
- **Say so before money is needed.** Ask for the budget at the start. If any step needs the builder's own money, stop and ask before planning around it.

## Start here

If the user asks for one piece only (a pitch, a README, a review), go to that phase. First check the rules that affect that piece, and mention any missing gate that could disqualify them.

| The user has | Start at |
|---|---|
| A link or a contest name | Phase 0 |
| No contest yet | Phase 0, comparing several with `scripts/track_odds.py` |
| An idea | Phase 0 quickly, then Phase 2 to test the idea |
| A half-built project | Phase 0 quickly, then Phase 4 |
| A finished project | Phase 5 |
| Results are out | Phase 7 |

Keep state in one file, `HACKATHON.md`, copied from `assets/HACKATHON.md`. It holds rules, decisions, evidence, risks and gate status, so a later session can continue without repeating the work. Read it first if it exists. If the repository is public, keep strategy notes in a file that is not committed.

## Phase 0: Rules and odds

Read `references/rules-and-eligibility.md` and the matching section of `references/contest-types.md`.

1. Open the rules, the FAQ, the track pages **and the submission form itself**. Forms contain requirements that the rules page omits.
2. Fill in the rules section of `HACKATHON.md`. Write "not found" where the source is silent.
3. Copy the judging criteria and weights exactly. They replace the default weights used later.
4. For each open track, find the number of prizes and the number of entries, or the last edition's, then run `scripts/track_odds.py`. Small tracks with many prizes often beat the famous one.

**Gate 0:** eligibility confirmed, deadline converted to the user's time zone, budget known, track chosen with a reason. Any rule still unclear becomes one precise question to the organisers, and the user is told what depends on it.

## Phase 1: Study the field

Read `references/winner-patterns.md`. For a Colosseum event, also read `references/worlds-fair-2026.md`.

1. List past winners of this event or sponsor, at least two editions if they exist: what each did, for whom, and what was visibly finished.
2. Find who judges. Note what they build, fund and complain about in public. Use only their public professional output.
3. Read the sponsor's docs, changelog and open issues. Look for a capability that recently became possible, and for something users keep asking for.
4. List what is crowded. Colosseum Copilot searches past Colosseum projects; setup is in the World's Fair reference.

**Output:** five to ten findings, each with a source and a consequence ("so we should..."). Drop a finding that has no consequence.

## Phase 2: Choose the idea

Read `references/idea-selection.md`. It has the sources of ideas, the elimination tests and the scoring anchors.

1. Write down the ten ideas any assistant would give for this brief. Those are excluded unless there is a specific, provable advantage.
2. Generate at least eight candidates from evidence: complaints, open issues, new capabilities, regional gaps, the builder's own work.
3. Run the elimination tests. Most candidates should die here.
4. Score the survivors in a copy of `assets/ideas.json` and run `scripts/score_ideas.py`. A score without evidence is capped at 2, so confident wording cannot win.
5. Attack the leader: search for the closest competitor, the strongest reason it fails, and why it has not been done.
6. Recommend **one** idea, with the runner-up and what would make you switch.

**Gate 2:** the project is one sentence with a specific user, their problem and the result, and it passed every elimination test. The user agreed to it.

## Phase 3: Prove the risky parts

Before the full build, settle two questions separately.

- **Does the problem exist?** Collect public evidence: numbers, incident reports, forum threads, on-chain data, official statistics. Conversations with users are stronger. If the builder has nobody to ask, public evidence is acceptable; do not make the plan depend on interviews that will not happen.
- **Does the hard part work?** Write the smallest program that exercises the riskiest dependency against the real service or network, with the real limits of the free tier.

**Gate 3:** real evidence recorded, and the riskiest dependency has returned a real result. If either fails, return to Phase 2 with what was learned. That is cheaper now than later.

## Phase 4: Build

Read `references/build-and-security.md`.

1. Write a short spec: user, main path, data model, trust boundaries, what is out of scope, how each judging criterion will be visible.
2. Create the repository and its remote at the start. Commit in small, honest steps. Several events treat one large commit as grounds for disqualification.
3. Finish **layer 1**, the main path from first screen to result, on the real network or service and publicly deployed, by the halfway point.
4. Add depth in layers, each tested and deployed before the next. Choose the layer that most raises the event's criteria, not the easiest one.
5. Do the security pass, always, when the project touches wallets, funds, keys, authentication, external APIs or personal data.

**Gate 4:** a stranger can open the public URL and complete the main path without help. Privileged actions were tried from an ordinary account and refused. Tests pass from a clean clone.

## Phase 5: Tell it

Read `references/pitch-and-demo.md`, then start from `assets/PITCH_SCRIPT.md` and `assets/DEMO_SCRIPT.md`.

The pitch says why this matters and who it is for. The technical demo says how it works and why it was built that way. When an event asks for both, they are two different videos.

**Gate 5:** someone who has not seen the project, or a fresh review using only the first 30 seconds, can say what it does and for whom.

## Phase 6: Review and submit

1. Run the judge panel in `references/judge-panel.md`, using only what a judge will see. Fix the highest-impact problem first and stop when new findings no longer change a score.
2. Fill in `assets/submission.json` with the form's real fields and limits.
3. Run `python3 scripts/preflight.py <repo> --submission submission.json --start <date> --end <date> --check-links`. Resolve every FAIL. Explain every WARN that stays.
4. Open every link in a private window, signed out.
5. Submit early, then improve until the deadline if the event allows edits. Save proof of submission.

Submitting, publishing, sending messages and spending are the user's decisions. Prepare everything and let them press the button unless they ask you to do it.

**Gate 6:** preflight has no FAIL, confirmation is saved, and optional fields are filled in.

## Phase 7: After

Read `references/after-the-deadline.md`. Keep the demo online during judging, prepare for interviews, and complete `assets/POSTMORTEM.md` whatever the result. Two Colosseum grand champions reached the top only after earlier attempts, so a lost entry with a sound problem is a candidate for the next edition, where the rules allow it.

## How to reply

Start with the conclusion in one to three sentences, then the reasons. Be direct about weak ideas and name the exact weakness and the change that would fix it. Do not praise by default. At the end of each phase give the gate result, passed or not and why, plus the next action.

## Visual gate (non-negotiable)

A correct mechanism behind a generic screen loses. Judges read the interface before the README.

- Every build gets an explicit art direction before code: material/metaphor, palette with a job, heavy readable type, one signature visual mechanism, and a ban list (generic dark dashboard, neon, dark punk, plain cards).
- The first screen must explain the product in 3 seconds: the tool itself first, a drawing/diagram that shows the mechanism, minimal text. If a stranger needs the pitch to understand the screen, the screen failed.
- Before declaring done: open the real interface in a browser, screenshot desktop and mobile, look at them, fix layout. No screenshot reviewed, no "done".
- One-command run on the builder's machine, never opening on an error screen.

## Gold loop

Read `references/gold.md` before Phase 2. After every contest, add gold and change the rule it implies, in the same PR. Searched advice is the floor; gold is the edge.
