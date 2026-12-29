# Crypto World's Fair 2026: what the data says

Source: Colosseum, "Crypto World's Fair Ecosystem Report", December 2026, https://colosseum.com/reports/worlds-fair. Prize structure and winners: https://solanacompass.com/news/colosseum-names-crypto-worlds-fair-winners-nora-finance-takes-top-prize-from-2973-projects. Read on 2026-12-29. Lines marked *derived* are calculated here from those numbers.

Contents: headline numbers, solo and teams, categories, tracks, developer experience, open areas, limits of the data, Copilot setup.

## Headline numbers

- 2,973 projects, 108 countries, 11,647 registered builders, 8 ecosystems.
- 185 teams interviewed (6.2%, *derived*).
- 83 prizes: 1 grand champion ($30,000), 20 at $15,000, 60 track prizes at $5,000 or $10,000, 2 special awards at $5,000.
- Grand champion plus Top 20 is 21 of 2,973, or 0.7% (*derived*). All prizes together: 2.8% (*derived*).

| Signal | All | Interviewed | Winners (top 21) |
|---|---|---|---|
| Live product URL | 83.9% | 92.4% | 95.2% |
| Incorporated* | 27.2% | 57.6% | 66.7% |
| Prior angel investment* | 7.8% | 30.2% | 55.6% |

*Only among the 1,369 accelerator applicants.

**Consequences.** Not having a live URL hurts; having one does not distinguish. At the very top, many opponents are already funded companies. An early project should look for a track with better odds and show progress that a funded team would also be proud of.

## Solo and teams

- Solo entries: 72% of submissions, up from about 40% in the first three hackathons.
- Interview rate: teams 12.8%, solo 3.6%.
- Teams of two or more took 52% of the top 21, so about 10 of the 21 were solo (*derived*).
- *Derived* rate of reaching the top 21: teams about 1.3%, solo about 0.5%.

**Consequences.** Solo is a handicap, not a barrier. The report shows a correlation, not that adding a person causes a win. A solo builder should remove the doubts behind it: show relevant experience in the first seconds, prove that the product can reach users, and show a complete product. Never claim teammates who do not exist.

## Categories (accelerator and interview data)

| Category | Interview rate | Reports traction | Angel funded |
|---|---|---|---|
| Real-world assets | 10.3% | 44.1% | 17.6% |
| DeFi | 9.9% | 35.3% | 12.3% |
| FinTech | 9.8% | 35.1% | 13.5% |
| Markets and exchanges | 9.2% | 32.5% | 0.0% |
| Consumer apps | 7.7% | 31.0% | 7.9% |
| AI platforms and agents | 6.5% | 25.9% | 6.5% |
| Payments and remittance | 4.5% | 18.2% | 2.0% |
| Gaming | 2.1% | 23.9% | 5.6% |

Volume trends since early 2024: stablecoins and payments 8% to 30%; AI agents 2% to 21%; prediction markets 0.2% to 4.5%; NFTs 18% to 4%; gaming 16% to 7%.

**Consequences.** Popular is not the same as rewarded. Stablecoins and payments appeared in 893 projects, and the payments category had a low interview rate. Even so, the grand champion was a payments infrastructure project, for one currency, already live with four neobanks. A generic entry in a crowded category does badly; a narrow one with real integration can win it.

## Tracks and chains

| Track | Prizes | Projects using the chain | Prizes per project |
|---|---|---|---|
| Solana | 10 x $10,000 | 2,511 | about 0.4% (*derived*) |
| Base | 5 x $5,000 | 481 | about 1.0% (*derived*) |
| Tempo | 10 x $10,000 | about 200, *derived* from "Base drew 2.4 times Tempo" | about 5% (*derived*) |

The other tracks were Hyperliquid and Zcash (10 x $10,000 each) and Arbitrum, Ethereum L1 and Robinhood Chain (5 x $5,000 each).

**Consequences.** This is the most useful finding for choosing where to enter. A large prize on a less familiar chain drew far fewer entries. The rates are rough: a project can use several chains, and use of a chain is not the same as entry in its track. Before switching, check that the product really benefits from that chain, since a forced integration is visible.

- 26% of projects were multichain. The report describes winning teams as using extra chains to reach specific users, not to collect prizes.
- Teams that chose a chain only for prizes had the lowest intention to stay (19%), from a small group of 36.

## Developer experience

- Rated easy: Arbitrum 67%, Base 66%, Solana 40%, Zcash 27% (37% called Zcash difficult).
- Main obstacles in difficult builds: debugging and testing 26%, SDKs and tools 18%, documentation 10%.
- Deploying a standard contract is easy. Chain-specific features are where teams got stuck, so test those first.

## Needs after the event

78% of teams named users and distribution as a top need, 65% fundraising, 24% technical help. A credible answer to "how do the first users arrive?" is scarce, and therefore valuable.

## Areas the report describes as less crowded or early

- Regional payment rails outside the main corridors.
- Security tooling: 94 projects, 3.2% interview rate, no applicant with prior angel money. Few competitors, but also weak results so far, so it needs strong evidence of a paying user.
- AI payments inside an existing business process, rather than a general "agent economy".
- Very early: compute markets, robotics, physical goods with NFC, post-quantum signatures.

These are leads to investigate, not recommendations. Other entrants read the same report.

## Limits of the data

- The earlier five events were Solana-only, so raw comparisons between chains are skewed.
- Categories come from keyword matching.
- Traction and intention to stay are self-reported.
- Some groups are tiny (4 gaming interviews).
- It describes one organiser that is looking for companies to fund. Do not apply it to a weekend student hackathon.

## Colosseum Copilot

A free skill that searches 11,259 past Colosseum projects. It needs Node.js 20+, a Colosseum account and an agent that runs on the user's computer. Check the current steps at https://docs.colosseum.com/copilot/getting-started first; tokens from before October 28, 2026 no longer work.

```sh
npx skills add ColosseumOrg/colosseum-copilot -g -a claude-code
npx @colosseum-org/copilot-connect@0.2.3 login
```

Useful questions: which projects already did this, which won, what the closest three lacked, how crowded this problem is. The user approves the sign-in personally.
