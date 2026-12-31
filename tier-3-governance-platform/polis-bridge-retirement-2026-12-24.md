# Retiring polis-bridge: was the decision sound, and what replaced it?

**Tier 3 research · Governance platform · Who gets counted, and how**  
**Filed:** 2026-12-24 · **Author:** Jodson Graves  
**Base:** NTARI-RAND/polis-bridge `main` at `306b9fc` · NTARI-RAND/bylaws `main` at `8509186`, P1-001 Bootstrap Board v1.0 (section numbers, §, refer to it) · compdemocracy/polis at `d3d38cec`

## Summary

polis-bridge would have let members move from NTARI's Slack into a self-hosted [Pol.is](https://github.com/compdemocracy/polis) conversation and vote there under a pseudonym. On 2026-12-23 it was retired because, used as a mechanism in the bylaws, it would be open to a Sybil attack: one person posing as many.

**The decision holds for the bridge as it was designed.** Three findings support it:

1. The bridge checked accounts, and nothing in it could check people.
2. The bylaws let in members whom nobody at the Institute knows, so no one could keep its list of voters honest by hand.
3. Pol.is magnifies duplicate accounts. In a test on its own code, one person with 3 accounts among 50 people cut the consensus score of statements that nearly everyone supported by more than half.

**Three limits go with it:**

1. The weakness is in how voters were admitted. Pol.is behind a sound check of personhood would not have it.
2. The replacement is adopted as a rule but isn't running. No ceremony is on record.
3. The replacement covers voting. Nothing yet replaces the opinion map, which was the reason to want Pol.is.

The author of this file also made the decision it tests, so the evidence against it is set out in full below.

## Why the decision holds

### The bridge checked accounts, not people

A voter would be admitted because their Slack account was on a federation's list ([Gate 1 draft, §5](https://github.com/NTARI-RAND/polis-bridge/blob/306b9fc/docs/decisions/001-gate-1.md)). The closing audit would show that every vote came from an admitted pseudonym. The plan says that this "does not prove the check itself was correct" ([PLAN.md, §3](https://github.com/NTARI-RAND/polis-bridge/blob/306b9fc/PLAN.md)).

Duplicates would also be impossible to find afterward. Pseudonyms changed every round, and the Gate 1 draft recommended destroying each round's key at close. That protects privacy, but it means a duplicate has to be stopped before the vote or not at all.

Pol.is leaves this problem to whoever runs it. Asked for Sybil resistance in 2022, a maintainer answered that Pol.is works with outside identity systems through its external IDs ([issue 1437](https://github.com/compdemocracy/polis/issues/1437)). The bridge was that outside system, and all it had to offer was the Slack list.

### The bylaws make a hand-kept list unworkable

An admin who knows every member can keep duplicates off a list. The bylaws don't assume that admin:

- A prosumer gains access to governance by doing business through the software (§3.2(c)), not by being introduced to anyone.
- One person may use several instances and hold several accounts (§6.11).
- Public proceedings identify people by reference only (§2.4).

This matches an old result. Douceur showed in 2002 that without a central authority to vouch for identities, Sybil attacks are always possible except under unrealistic conditions ([The Sybil Attack](https://www.microsoft.com/en-us/research/publication/the-sybil-attack/)). An admin with a list is such an authority, and the bylaws are built to do without one.

### Pol.is magnifies duplicates

Pol.is sorts voters into opinion groups, then scores each statement by multiplying the groups' levels of agreement ([group-informed consensus](https://compdemocracy.org/group-informed-consensus/)). One small group that disagrees pulls the whole score down. That is deliberate, and it protects real minorities. It also rewards inventing one.

We tested this with Pol.is's own grouping code and made-up votes. Each community has two honest camps that share some common ground. One extra person then votes against that common ground through several accounts.

| Community | Duplicate accounts needed to halve the consensus score | Plain support, before → after |
|---|---|---|
| 30 people | 2 | 85% → 80% |
| 50 people | 3 | 85% → 80% |
| 100 people | 4 | 85% → 81% |
| 100 people, camps less firm in their views | between 11 and 15 | 74% → 65% (at 15) |
| 200 people | not reached with 20 | 85% → 77% (at 20) |

Averages of 40 runs. "Plain support" is the share of all votes cast on the common-ground statements that agree with them.

A plain count moves only by the number of extra votes. The Pol.is score collapses once the duplicates are sorted into a group of their own. With 3 accounts among 50 people, that happened in 26 of 40 runs: the score averaged 0.14 in those runs and 0.60 in the rest. With one account, which is all a ballot stamp allows, the score barely moves: 0.67 to 0.64 among 50 people.

Small communities are the most exposed, and NTARI's federations will start small: the bylaws' own threshold for leaving the bootstrap is twelve members (§18.1).

## What counts against the decision

- **The weakness isn't built into Pol.is.** It accepts any external ID. If that ID were the ballot stamp of §6.14, one person would get one voice. The decision rules out the bridge as designed, not every future use of Pol.is.
- **A round was never meant to bind.** The plan said a round "informs a decision". The risk depends on the last step, Gate 4, which would have named Pol.is an official deliberation venue.
- **The danger today is small.** The Gate 1 draft asked for exactly one Slack account per member, and NTARI is still small enough for a careful admin to uphold that. The weakness grows as membership opens.
- **Pol.is's makers think gaming is easy to spot.** They write that many attempts would be trivial to detect in the data ([Gaming the system](https://compdemocracy.org/gaming-the-system/)), though they don't say how.
- **Something useful was given up.** The authors of the Idena study cited below name agreement across differing groups as one way to limit collusion. An opinion map is a tool for finding it.

## What replaced it, and where to find it

The replacement is in the bylaws in force, [P1-001 Bootstrap Board v1.0](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md), adopted on 2026-12-10 ([registry Entry 11](https://github.com/NTARI-RAND/governance-registry/blob/main/GOVERNANCE-REGISTRY.md)).

| What the bridge would have done | What does it now | Where | State |
|---|---|---|---|
| Decide who may vote | **Personhood ceremonies:** every quarter, small groups meet in person, everywhere at the same instant. Each person's device makes one secret and shows one public code. Everyone present signs the list. No names are taken. | [§6.12](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md?plain=1#L189), [§6.13](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md?plain=1#L195) | Rule adopted; no ceremony on record |
| Hold each person to one vote, privately | **Ballot stamps:** one secret gives one stamp per ballot, whatever account or instance is used. Stamps are published, so anyone can recount, and no one may tie a stamp to a person. | [§6.11](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md?plain=1#L187), [§6.14](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md?plain=1#L197) | Rule adopted; no code published |
| Host the discussion | **Federation Channels,** in continuous session. For now these are Slack channels, such as #federation-governance. | [§6.3](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md?plain=1#L161), [§6.10](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md?plain=1#L185) | In use |
| Draw the opinion map | Nothing yet. The office of the Workspace Administrator builds the deliberation, ballot and ceremony tools. | [§8.6](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md?plain=1#L225) | Not started, as far as we found |

Two open pull requests here describe the work left to do: [#13](https://github.com/NTARI-RAND/governance-rand/pull/13) maps the ceremony (workflow 24) and the vote (workflow 27), and [#12](https://github.com/NTARI-RAND/governance-rand/pull/12) lists what the bylaws leave undefined about them. The bridge's own research stays readable in [polis-bridge](https://github.com/NTARI-RAND/polis-bridge), with the retirement record in [its #11](https://github.com/NTARI-RAND/polis-bridge/pull/11).

## Is the replacement sound?

**The principle is.** A person can be in only one place at a time, so gathering everyone at once gives each body one code. Douceur's paper requires this timing: if identities aren't checked simultaneously, one attacker can present any number of them (Lemma 2). Ford and Strauss proposed [in-person gatherings](https://pdos.csail.mit.edu/archive/jastr/papers/sybil-socialnets.pdf) for this in 2008, and [Borge and others](https://bford.info/pub/dec/pop.pdf) combined them with anonymous one-per-person tokens in 2017.

**It doesn't stop people from handing over their secret.** This is the most serious evidence against it. Idena, an online network, also relied on simultaneous ceremonies. By May 2022, 23 entities controlled at least about 40% of its accounts by holding the keys of the real people behind them, some of whom were paid to take part ([Ohlhaver, Nikulin and Berman](https://ash.harvard.edu/wp-content/uploads/2024/06/proof-of-personhood_ohlhaver.pdf), pp. 1, 20 and 24). Two things differ here: Idena paid people to take part, which funded the trade, and its ceremonies were online. NTARI's bylaws pay nothing and meet in person. But §6.11 only forbids selling or lending a secret. Because no one may link a stamp to a person, a sale would be hard to detect.

**Until the first ceremony, the old weakness remains.** A vote taken in Slack today counts accounts, just as the bridge would have. Retiring the bridge avoided adding a second system with that flaw. It didn't remove the first.

## Limits of this research

- The test used made-up votes, a single determined attacker and one pass of the grouping code. It shows that the effect exists and roughly how large it can be. It doesn't predict a real round.
- The bridge's summary was to leave out any consensus score (Gate 1 draft, §12). The linked Pol.is report would still have shown the opinion groups, which duplicates distort in the same way.
- "No code published" means that a search of the NTARI-RAND repositories on 2026-12-24 found none.

## Questions for reviewers

1. Should votes held in Slack before the first ceremony carry a notice that they count accounts, not people?
2. How could the ceremony make a secret harder to hand over without recording who anyone is?
3. Once ballot stamps work, is an opinion map worth having again, with the stamp as the way in?

## Run the test yourself

[`polis-duplicate-accounts-test.py`](polis-duplicate-accounts-test.py) needs a checkout of compdemocracy/polis at `d3d38cec` and Python with numpy, pandas, scipy, scikit-learn and PyYAML. The figures above came from Python 3.11.9, numpy 2.2.6, pandas 2.3.3, scipy 1.17.1 and scikit-learn 1.9.1. Pol.is itself asks for Python 3.12 and numpy below 2.0.

```
PYTHONPATH=<polis>/delphi python polis-duplicate-accounts-test.py 40
```
