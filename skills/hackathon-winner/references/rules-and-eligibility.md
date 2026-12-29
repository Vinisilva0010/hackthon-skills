# Rules and eligibility

Do this before proposing ideas. Every item needs a source link or "not found". Read the actual submission form, because some requirements appear only there. If the form is behind a login, ask the user for screenshots.

## Can disqualify the entry

- **Who:** country, age, student status, company or individual, sanctions, employees of sponsors.
- **Team:** minimum and maximum size, one project per person, membership in more than one team.
- **Entries:** projects per builder, side track that requires main entry, cross-posting to other events.
- **Dates:** registration deadline, build period, submission deadline with time zone, late edits, video deadline.
- **Prior work:** start fresh or continuation allowed, how to document what existed, reuse of own libraries.
- **Code:** public repository required, licence required, commit history expected, open source during or after judging.
- **AI tools:** allowed or limited, disclosure required, prompts or specs to include.
- **Technology:** required SDK, chain, network (devnet or mainnet), minimum integration, store publication.
- **Media:** video length, minimum as well as maximum, language, face or voice requirement, hosting.
- **After winning:** identity checks, tax forms, publication or launch duties, claim deadline, payment form.

## Terms that need the user's decision

Point these out in plain words. You are not a lawyer.

- Assignment of intellectual property, or an exclusive licence, to the organiser.
- An obligation to accept investment, incorporate or sign further contracts.
- Payment to take part, a deposit, or a wallet signature that is unrelated to registration.
- Prizes in an illiquid token, credits, or with vesting. Do not count them at face value.
- Personal data beyond what paying a prize needs.

## Is the event real?

Check that the organiser's own domain links to the event, that sponsors mention it, and that earlier winners say they were paid. Treat these as danger signs: requests for a seed phrase or private key, software to install in order to register, an entry fee paid in crypto, or a contact who moves the conversation to private messages. Never ask the user to use a wallet with real funds for a contest; use a separate, empty one.

## Choosing a track

Copy `assets/tracks.json`, fill it in and run:

```sh
python3 scripts/track_odds.py tracks.json
```

The result is a base rate, as if every entry were equal. Use it to compare tracks, not as the chance of winning. Then consider:

- Does the product truly need this sponsor's technology?
- Are the entries strong? Fifty serious teams can be harder than five hundred abandoned ones.
- Does the builder have an advantage in this subject?
- Can one project enter several tracks without distorting it?

## One precise question

When a rule is unclear, write one message for the organisers that quotes the rule, describes the case and asks a yes or no question. Record the answer with its date and link. Continue only with work that is useful under either answer.
