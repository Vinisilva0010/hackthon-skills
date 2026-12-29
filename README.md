# hackathon-winner

An agent skill for planning, building and submitting hackathon projects. It covers the whole path: rules, track choice, idea, proof, build, security, video, submission and interview.

It does not guarantee a prize. It improves the parts a builder controls, and it says plainly when an idea or a track is weak.

## Install

For Claude Code, on every project:

```sh
npx skills add Vinisilva0010/hackthon-skills -g -a claude-code
```

Or copy `skills/hackathon-winner` into `~/.claude/skills/`. Start a new session afterwards.

## Use

Paste the hackathon link and state your budget, your background and any idea you have:

> Here is the hackathon: https://... I work alone, my budget is zero, and I know Rust and Next.js. Find the best track and idea.

You can also ask for one piece: "review my idea", "write the pitch", "check my repository before I submit".

## How it works

| Phase | Result | Moves on when |
|---|---|---|
| 0 Rules and odds | Rules with sources, tracks compared | Eligibility and track are confirmed |
| 1 Field | Past winners, judges, sponsor gaps | Each finding has a consequence |
| 2 Idea | One idea chosen from tested candidates | It passes nine elimination tests |
| 3 Proof | Evidence and a test of the hardest part | Both are real |
| 4 Build | Main path first, then layers of depth | A stranger can use it, and security was attacked |
| 5 Story | Pitch, demo, README | It is understood in 30 seconds |
| 6 Submit | Judge panel and automatic check | No failure remains |
| 7 After | Interview preparation and post-mortem | The next step is decided |

## Scripts

Python 3.11 or later and git, with no other dependency. Run them from `skills/hackathon-winner`.

```sh
python3 scripts/track_odds.py assets/tracks.json
python3 scripts/score_ideas.py assets/ideas.json
python3 scripts/preflight.py /path/to/project --submission submission.json --start 2026-09-14 --end 2026-10-12 --check-links
```

`preflight.py` looks for common secret formats in files and history, missing or placeholder text, field and video limits, commits outside the event dates, unpushed work and broken links. It never prints a secret value. A clean result does not prove that a repository is safe.

## Tests

```sh
python3 -m unittest discover -s tests
```

`skills/hackathon-winner/evals` holds three written scenarios for checking the skill's behaviour with an agent.

## Sources and freshness

The main dataset is Colosseum's [Crypto World's Fair Ecosystem Report](https://colosseum.com/reports/worlds-fair) (December 2026), with winner announcements, organiser guides and articles by judges linked in each reference file. The snapshot was read on 2026-12-29. The skill tells the agent to read the live rules every time.
