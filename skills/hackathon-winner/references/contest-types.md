# Contest types

Identify the type first, because the winning behaviour differs. An event can combine types. The event's own current page overrides everything here.

Contents: startup competition, sponsor or side track, listing-based contest, finalist showcase, student or weekend event, AI product contest, benchmark contest.

## 1. Startup competition (Colosseum)

- **Rewards:** a company that could exist. Colosseum's guidance favours builders who intend to continue full time with a viable business model.
- **First thing seen:** the pitch video, at most 3 minutes. It usually decides whether a project is looked at more closely.
- **Also requested:** a technical demo of 2 to 3 minutes on implementation choices.
- **Do:** team background and why you, early validation, how the first users arrive, a real integration, all optional fields filled in, regular public updates.
- **Avoid:** a feature tour as the pitch, buzzwords, an unexplained chain integration.
- **Check:** one project per builder, what counts as work done during the event, and how prior work must be described.

Sources: https://blog.colosseum.com/perfecting-your-hackathon-submission/ and https://blog.colosseum.com/how-to-win-a-colosseum-hackathon/

## 2. Sponsor track or side track

- **Rewards:** a use of the sponsor's product that the sponsor would show to its customers.
- **Judge:** often an engineer or developer-relations person who knows the product deeply and spots a decorative integration.
- **Do:** use a capability particular to this sponsor; name the file and line where it happens; report honestly what was hard in their SDK; show what becomes impossible without it.
- **Check first:** whether the side track requires entry to the main event, whether that conflicts with a one-project rule, and regional limits. Regional tracks on Superteam Earn have required both.
- A smaller track with a clear sponsor need often has better odds than the main prize. Calculate it.

## 3. Listing-based contest (Superteam Earn, bounties)

- **Rewards:** exact delivery of the brief, chosen by the sponsor.
- **Do:** turn each sentence of the brief into a checklist item; match format and length; look at who won the sponsor's earlier listings and what they delivered.
- **Assess before investing:** number of submissions, number of prizes, published criteria, whether past winners were announced. When the criteria are absent or past results cannot be found, tell the user that the outcome is hard to predict, and limit the effort or reuse work that already exists.

## 4. Finalist showcase (ETHGlobal)

- **Published criteria seen for one event:** technicality, originality, practicality, usability and wow factor. Asynchronous events screen first and usually send about the top 20% to live judging.
- **Video:** 2 to 4 minutes, at least 720p, real narration, not sped up, not filmed on a phone, no synthetic voice.
- **Rules seen:** start fresh in the classic track, document AI use, keep real commit history, at most three partner prizes.
- **Do:** choose the three partner prizes before the architecture, so that each integration is needed.

Source: https://ethglobal.com/events/lfgho/info/details. Confirm on the page of the current event.

## 5. Student or weekend event (MLH, Devpost)

- **MLH standard criteria:** technology, design, completion and learning, equally weighted.
- **Common Devpost structure:** stage one is pass or fail on theme fit and required API use; stage two scores the stated criteria.
- **Do:** make the theme fit explicit in the first paragraph; have one complete, pleasant flow; say what was new to you and what you learned; credit tools and AI use. MLH guidance treats uncredited AI use as grounds for disqualification.
- Company traction matters little here. Clarity and completion matter more.

Sources: https://guide.mlh.io/general-information/judging-and-submissions/rules-for-your-hackathon and https://github.com/MLH/mlh-policies/blob/main/standard-hackathon-rules.md

## 6. AI product contest

- **Rewards:** something that was impractical before this model or tool, used on a real task.
- **Do:** bring domain knowledge; show an evaluation with real cases, including failures; show what the system does when the model is wrong; keep a person in control of consequential actions.
- **Avoid:** a renamed chat interface, or a multi-agent diagram without a measured benefit over one call.
- **Check:** cost per run on the available budget, and whether judges can use it without your key running out.

## 7. Benchmark or optimisation contest

A pitch is irrelevant here. The score is a number.

1. Reproduce the official baseline and measure its variation before changing anything.
2. Read the scorer and its resource limits. Find which part of the workload dominates the score.
3. Test configuration and flags **before** writing new code. Large gains are often there.
4. Change one thing per run and log the run, the change, the score and the decision.
5. Protect scarce official runs: check locally first and never submit an identical entry.
6. Study what participants publish during the event, where the rules permit, and respect licences.
7. If the median is far above your best result after the cheap levers, look for a different approach instead of polishing.

Do not exploit scorer bugs or overfit to leaked data. Report a bug to the organisers.
