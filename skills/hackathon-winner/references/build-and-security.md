# Build and security

## Stack

Use what the builder already knows, plus the sponsor's required technology. Unknown tools go in only when they are the point of the project. Check current versions in official docs before pinning them, adapt to the machine's existing toolchain, and do not change global installations. Prefer services that need no payment card when the budget is zero, and confirm their sleep and rate limits, because judges may arrive weeks later.

## Layers

| Layer | Content | Done when |
|---|---|---|
| 0 | Repository, remote, CI, public deployment of an empty page | The public URL loads |
| 1 | Main path from first screen to result, with the real sponsor integration | A stranger completes it |
| 2 | Depth in the mechanism: hard cases, verification, failure handling | A specialist would respect it |
| 3 | Evidence: measured results, comparison with the present way | Every number can be reproduced |
| 4 | Reach: second user role, SDK, API or integration | It works end to end, or it is not shown |

Finish layer 1 by the halfway point. Then keep going: a judge should not be able to say that the project could have explored more. Within each layer, finish fewer things completely, because one broken button costs more trust than a missing feature. Remove or hide anything unfinished before recording.

Before each layer, name the judging criterion it raises.

## Tests

- Unit tests for every rule that moves value or decides a result.
- For programs and contracts: wrong signer, wrong account, repeated call, zero, maximum, overflow, expired, closed account, and invariants such as "money in equals money out plus fees".
- One end-to-end test of the main path against the deployed version.
- For data or AI: a labelled set with real positives and negatives, reporting both error types. Check the method against known cases before trusting new findings.
- A clean clone and the README commands, on a machine that has never run the project.

## Security pass

List assets, who may do what, and every place where outside data enters. Then try to break it.

**Access.** Open the public deployment as a new visitor and attempt each privileged action, including calling the API directly. A demo in which anyone can sign up as an administrator is a common and embarrassing failure. If judges need an admin view, give them an isolated demo role.

**Keys.** Keep them out of the repository, the client bundle, logs and error messages. Error handlers must not print environment values. If a key was ever committed, revoke it; deleting the file is not enough. Use separate wallets without real funds.

**Programs and contracts.** Check owner, signer, address derivation, account type, arithmetic, reinitialisation, upgrade authority and oracle age. State who can upgrade or pause, and say plainly that it has not been audited.

**Transactions.** Show the user what they are signing, simulate first, set limits, and make retries safe.

**External data and APIs.** Validate, set timeouts, limit rates and cache. When data is incomplete, report "unknown" or the cautious result, never "safe".

**AI agents.** Treat fetched content as data, not instructions. Enforce limits outside the model, in code or on chain, and require confirmation before moving value.

**Personal data.** Collect little. Use synthetic data in demos and label it as synthetic.

Do not deploy an unaudited product to mainnet with other people's money to impress judges.

Record the result in `SECURITY.md`: what is protected, what is not, known limits. Judges trust a stated limit more than silence.

## Demo reliability

- Seed the data that the main path needs, with a reset command.
- Provide a public, read-only path that needs no wallet, plus the wallet path.
- Prepare a fallback for each external service. If it replays saved data, label it.
- Watch for free hosting that sleeps, faucets that run dry, expiring keys and exhausted quotas.
- Record a clean run as soon as layer 1 works.
