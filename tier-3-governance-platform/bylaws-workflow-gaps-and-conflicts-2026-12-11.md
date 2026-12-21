# Undefined workflow steps and conflicts in the bylaws

**Tier 3 research · Governance platform · The workflows of the bylaws**  
**Filed:** 2026-12-11 · **Author:** Jodson Graves  
**Base:** NTARI-RAND/bylaws `main` at `8f9a249`, P1-001 Bootstrap Board v1.0 · NTARI-RAND/Janus `main` at `b217c26`, the JFA specification

## Summary

The JFA specification describes the frontend tier of the Governance layer as "Software based on the bylaws’ ontology." Read that way, each process the bylaws give to people is a workflow that the governance platform must carry. §4.10 defines workflows as "Human-executed processes facilitated by governance layer architecture." To build one, the platform needs its steps, who takes each step, and its time limits.

This research lists every workflow that the bylaws and the specification call for, marks how much of each the texts define, and lists the places where two provisions give different answers to the same question.

- **121 workflows, one fully defined.** Only row 23 (§6.11: a prosumer who uses several instances chooses the one portal they vote through) has its steps, actor and deadline all given. The steps are fully given for 10 rows, the actor for 7 and the deadline for 8. For 34 rows the texts give no steps, only the duty or the outcome.
- **17 gaps that cross many workflows,** such as who closes and counts a ballot (G1) and which roll the three-quarters turnout is counted against (G2). Settling one of them fills gaps in many rows at once.
- **Conflicts inside the bylaws (27: 3 confirmed, 24 doubtful).** Two provisions give, or can fairly be read to give, different answers to the same question. Each needs a decision; this document names the options and makes none.
- **Conflicts between the bylaws and the JFA specification (5: 1 confirmed, 4 doubtful).** §17.2 says that the specification controls, so in each case the bylaws are the text that would change.
- **What this is not.** It drafts no amendment and changes nothing. A change to the bylaws goes through Article XVII.

## How this was done

### Texts

- **Bylaws:** `P1-001_Bylaws_Bootstrap-Board_v1.0.md` in [NTARI-RAND/bylaws](https://github.com/NTARI-RAND/bylaws/blob/8f9a249/P1-001_Bylaws_Bootstrap-Board_v1.0.md) at `main` `8f9a249`. Section numbers (§) refer to it.
- **JFA specification:** `janus-facing-architecture.md` in [NTARI-RAND/Janus](https://github.com/NTARI-RAND/Janus/blob/b217c26/janus-facing-architecture.md) at `main` `b217c26`, cited by its Terms, Lines, layers and tiers, which stand under its heading "The Standard"; its Introduction, which comes before that heading, is cited only as context. Its section "An example: two cities" says: "This example is not part of the standard." So that section and every Example paragraph never change a mark and never count as a conflict.
- **Janus open questions:** [`OPEN-QUESTIONS.md`](https://github.com/NTARI-RAND/Janus/blob/b217c26/OPEN-QUESTIONS.md) at the same commit, cited where an entry already raises a point. Its entries cite older drafts of the bylaws, so their section numbers differ from the ones used here.

### What counts as a workflow

A row is a process that people carry out and the governance platform supports (§4.10). Steps that the software takes alone are left out: the draw of witnesses itself (row 101 covers what people do around it), the checks on ballot stamps, the default-rate figure, the suite's count of bound and unbound invariants, keeping copies of the record (§10.17) and keeping the ledger (§10.2(i)). Rows that may not need a workflow of their own are kept and marked "(doubtful)"; unlike a doubtful conflict, a doubtful row carries no best call.

### Marks

- **yes:** the texts state it.
- **part:** the texts state some of it.
- **no:** the texts name only the duty or the outcome.
- **n/a:** no deadline is needed.

A deadline marked "part" often means that only the general rule of §6.5 applies: notice at least one week before the vote closes.

### Checks

1. Rows 1 to 83 were rated on the bylaws alone. Other readers then tried to refute each rating against the text, which changed 12 ratings; a final read changed one more (row 20).
2. A cross-check of the whole list corrected three ratings (rows 6, 74 and 77b), found 14 workflows the list had missed (rows 84 to 99; two other items it found were already covered by rows 72 and 78, so the numbers 85 and 87 are not used), and listed the gaps that cross many rows and the possible conflicts inside the bylaws.
3. Each row was then read against the JFA specification, and each claim was tested by readers who tried to refute it. The specification changed one rating (row 83), narrowed 15 other rows, and named the workflows of rows 100 to 117.
4. Before publication, every gap and conflict was checked again against both texts. A further search looked for conflicts not yet listed, and what it found was checked in turn. Then this document was checked line by line against the texts, and a script matched every quotation to its source.

## The 121 workflows

Each row is one workflow. **Sections** are where the bylaws (or the JFA specification, marked "spec") call for it. **Main gap** is the largest thing the texts leave open; the [questions for each row](#questions-for-each-row) give the rest.

### Membership (Article III)

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 1 | §3.2(b), §3.2(d), §3.2(e) | Operator or orchestrator accepts the prompt to federate, gets a unique identifier, and gains governance access | part | part | part | What act recognizes the new identifier and opens access; who checks the §3.3 conditions first |
| 2 | §3.2(c) | Prosumer proves they are party to one record contributed to the governance registry and gains governance access | part | part | part | How a prosumer proves they are party to a record that holds only hashes; who checks it |
| 3 | §3.3(g) | Instance reports its monthly gross revenue to the office of the Treasurer and pays dues of 1% | part | part | part | The day dues are due, how they are paid and receipted, who checks the reported revenue |
| 4 | §3.3, §3.4 | Standing check against the seven conditions of §3.3; lapse recorded; access to the governance channels removed | part | part | part | How a failed condition is detected; who declares the lapse |
| 5 | §3.4 | Lapsed member is readmitted by the same recognition path as a new member | part | part | no | Whether the instance keeps its identifier; who confirms the failed condition is cured |

### Federation channels (Article V)

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 6 | §5.1, §8.6 | Member joins the Federation Channel of each layer in which it operates | part | part | part | What a member does to join; who checks which layers it operates in |
| 7 | §5.2 | Matter spanning two or more layers: the entire Stack is informed and provides input | part | part | part | Who decides a matter spans layers, how the Stack is told, how long input stays open |
| 8 | §5.3 | Orchestrators and operators keep and syndicate append-only records of their proceedings | part | part | no | What a record must hold, who receives it, how soon it is syndicated |
| 9 | §5.4 | Board designates or changes the venue in force; a proprietary venue is used only as a named interim with a committed exit | part | part | part | What a "committed exit" must contain and its date; who moves the records |
| 10 | §5.5 | Federation decides by simple majority and its delegate casts that decision; the delegate abstains and the abstention is recorded where the federation reaches none | yes | part | part | Who certifies the federation's decision to its delegate; by when the delegate casts |
| 11 | §5.6 | RAND pull request: submitted, tested and developed, then merged or refused by the federation of scientists | part | part | part | Who the "federation of scientists" is, what testing is required, who merges |

### Assemblies and decisions (Article VI)

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 12 | §6.2 | Annual synchronous assembly of the membership to submit official documents to Kentucky and the US federal government | part | part | part | Who convenes it, what it decides, its date, and its force given §6.1 |
| 13 | §6.3 | A member puts a matter before a federation to which it belongs | yes | part | part | Who sets the closing time, counts, and declares the result |
| 14 | §6.5 | Notice of an assembly or ballot is published to the appropriate Federation Channel at least one week before the vote closes | yes | part | part | Who fixes the closing date; how soon notice must follow a matter being put |
| 15 | §6.6(a) | Institute-level vote on a matter concerning two or more federations, cast through delegates | part | part | part | How a matter reaches the Institute, where delegates cast, whether federations or members are counted |
| 16 | §6.6(b) | Ballot within a federation (three quarters of members cast, majority of votes for or against) | yes | part | part | Who checks the three-quarters turnout, against what member count; what follows an invalid ballot |
| 17 | §6.6(c) | Office work: members of a federation and RAND channel pair voluntarily complete work, with logs kept of who completed what | part | part | no | Who defines and offers the work, who confirms it is done, where the logs are kept |
| 18 | §6.6(d) | Query to merge knowledge: the voting option is conveyed to RAND channel members who submitted PRs on the chain, and announced in the sponsoring Federation Channel | part | part | part | Who may raise a merge query, who votes besides the PR submitters, the threshold, who merges |
| 19 | §6.6(e) | A matter given to a channel or federation rather than the Institute is decided by internal majority with no delegate vote | yes | part | part | Who votes when the body is a channel; whether the three-quarters turnout applies |
| 20 | §6.8 | A member reopens a decided matter by query; ninety-day block on the same member after reaffirmation | part | part | part | Which workflow is "the appropriate" one, whether the original body and threshold decide the reopening, how the 90-day block follows one member |
| 21 | §6.9 | Recall of a delegate by the federation that orders the office | yes | part | part | Who declares the recall carried and removes access; how the seat is refilled |
| 22 | §6.10 | A procedure is tuned; a single documented harm reopens discussion of procedures | part | part | part | How a harm is documented and filed; who rules a procedure void |
| 23 | §6.11 | A prosumer who uses several instances chooses one portal to vote through | yes | yes | yes | Nothing for this row: §6.14 completes it (G10 covers telling one voter from another) |
| 24 | §6.12 | Quarterly personhood ceremony: arranging, registration, group assignment, group hash, secrets and public codes, signing the list, notification | part | part | part | How earlier code holders show their status, the date in the quarter, who admits each list |
| 25 | §6.12, §18.1 | First ceremony: participants chosen by bootstrap act stand in for previous code holders | part | part | no | How stand-ins are chosen and marked without recording identity; when the first ceremony is |
| 26 | §6.13 | Ceremony dispute: mark a dispute, group recount, withdrawal, reviewing group recount, replacement list, record | yes | part | no | A time limit for recounts; what happens when no reviewing majority signs |
| 27 | §6.14 | Casting and counting a vote: proof, ballot stamp, last vote within the window counts, stamps published, anyone recounts | yes | part | part | Who verifies proofs and declares the count; whether each vote's choice is published with its stamp |
| 28 | §6.14 | An organization that operates instances chooses the one person through whom it votes | part | part | part | How an organization names its person and is held to one across its instances |

### Board and delegates (Articles VII and VIII)

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 29 | §7.2, §7.3 | Federation selects its delegate and fills a vacancy in its office at least yearly; the five-term limit is tracked | part | part | part | How candidates are put forward and chosen (ballots are for-or-against); how fast a vacancy is filled |
| 30 | §7.3 | A matter brought before a standing delegate is sent to the federation to decide | part | part | part | Who refers the matter to the federation, how soon, how the answer comes back |
| 31 | §7.4 | Board action by written consent under KRS 273.375, recorded under §2.5 | part | part | part | Who drafts and circulates a consent, how many must sign, when it takes effect |
| 32 | §7.4 | In-person Board action: thirty days notice and funding authorized through the office of the Treasurer | part | part | yes | Who decides in-person action is required; how notice travels if networks have failed |
| 33 | §8.3 | Office of the Vice President files query results with the office of the Secretary | part | part | part | What counts as a query result, its form, how soon it is filed |
| 34 | §8.4 | Office of the Secretary issues the notices the bylaws require, and receives and records the notices of Article XIII | part | part | part | Which notices the Secretary issues; how an operator's Article XIII notice reaches the office |
| 35 | §8.4, §10.2(j), §6.11 | Office of the Secretary investigates the capture of prosumer votes | no | part | no | Every step of an investigation; who may report; whether a tainted ballot stands |
| 36 | §8.4 | Office of the Secretary submits records to the authorities of §1.2 where required | part | part | part | Which records go to which authority, who prepares and signs, the due dates |
| 37 | §8.5 | Office of the Treasurer submits reports to the office of the Secretary | no | part | no | What the reports contain, how often, what the Secretary does with them |
| 38 | §8.5, §11.6(a) | Treasurer develops guidelines; the Economy & Information Federation adopts them before they bind | part | part | part | Who puts a guideline to the federation; whether adoption is separate from the RAND merge |
| 39 | §4.6, §11.6 | A specialized federation forms under the Economy & Information Federation | no | part | no | Who may start one, what is submitted, what marks it as formed |

### Stewardship (Article IX)

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 40 | §9.2, §8.3, §8.4 | Amendment of the JFA specification: reasons recorded and merged in Governance RAND, brought by the Governance Federation, majority in each federation, conformance suite passes, merge | part | part | part | When the suite is run and by whom; where the six-month probation of §17.1 falls |
| 41 | §9.3 | An open question enters the open-questions document from a query and stays visible; any member raises staleness as business | part | part | part | Who enters and closes questions; how long before the document is "stale" |
| 42 | §9.4 | A contribution is accepted only under terms consistent with the licensing floor; no agreement is signed that would let a party close what is open | no | part | no | Who checks a contribution's terms, on what evidence; who signs agreements |
| 43 | §9.5, §2.5 | An entry is made in the governance registry for each listed governance act; correction is by annotation only | part | part | no | How each act reaches the Secretary, how soon it is entered, who may request an annotation |
| 44 | §9.6, §9.13, §9.14, §9.15 | The Institute recognizes a claim of conformance | part | part | no | How a claim is submitted, who recognizes it, how long recognition lasts |
| 45 | §9.10(b) | A minus-one rating is given with a justifying comment of five hundred words or fewer; the text is verified against its hash | part | part | no | Who checks the comment against its hash, and when; how long after an exchange a −1 may be given |
| 46 | §9.10(c) | Both parties rate each other; the rated party answers a claim; a dismissal is recorded as a visible annotation | part | part | part | How the rated party is told and answers; who decides a dismissal and writes the annotation |
| 47 | §9.10(e) | A prosumer releases their ratings record to another platform | no | part | no | How the release is made, who sends the record, how the receiving platform checks it |
| 48 | §9.12, §8.4 | A reader is authorized to review accumulated rating records, separately from submitting ratings | no | part | no | Who grants and withdraws read authorization; how a reader shows they qualify |
| 49 | §9.16 | An invariant is added to, retired from, or altered in the registry, with lineage recorded | part | part | part | Who issues a new identifier, and when; who records the lineage |
| 50 | §9.17 | A member proposes a repair to the conformance suite; it is made in the open with no ballot | part | part | no | Who decides a repair is ordinary maintenance; who applies it |
| 51 | §9.18 | A failing suite is entered as business and stands until resolved by repair or amendment | part | part | part | Who enters the failure, who applies the pause on recognition, what act closes it |

### Member duties (Article X)

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 52 | §10.1(b), §10.12(1) | An operator joins or leaves a regional or cultural orchestration or a convening | no | part | no | What acts make up joining or leaving; what "good standing" means |
| 53 | §10.1(c), §10.12(6), §10.12(7) | An orchestrator convenes operators: agenda published before, record kept, lessons published in the RAND channels | part | part | part | How a convening is called, how far ahead the agenda appears, who writes the lessons |
| 54 | §10.2(d), §10.10(a) | An operator adjudicates a covenant breach between prosumers and executes the remedy | part | yes | part | What happens between filing and remedy (notice, answer, evidence, decision); which remedies exist |
| 55 | §10.2(e) | An operator annotates a default on the record by kind: deceased, departed, adjudicated or unknown | no | part | no | When an unpaid balance becomes a default; who decides its kind |
| 56 | §10.2(g) | An operator discloses custody of prosumer funds or collateral in its published rules | no | yes | no | When the disclosure is first published; how a change is published |
| 57 | §10.2(j), §8.6 | A prosumer whose operator withholds the governance function joins and votes directly through the governance platform on proof of a record | part | part | part | Who checks the proof and decides the operator withheld the function, and how fast |
| 58 | §10.5, §8.2 | The users involved rate an adjudicator on covenant conduct | part | part | no | Who counts as "involved"; when the rating opens and closes |
| 59 | §10.7 | Persistent failure of duties moves from a covenant matter to a membership matter or a referral | part | part | part | What makes a failure "persistent"; who moves it to lapse or referral |
| 60 | §10.9, §14.2 | A member reports an apparent copyleft violation; the Vice President audits; the Institute asks for compliance and offers help; legal action is the last resort | part | part | part | Who asks the party to comply, how long it has, who decides on legal action |
| 61 | §10.10, §8.2, §8.4 | A party files a claim of covenant breach through the LBTAS API; the claim goes to the adjudicator set by who brings it and against whom | part | part | part | Who adjudicates where §10.10 says "the covenant", "portability", "these bylaws" or "vote", and for pairs it omits |
| 62 | §10.10 | A crime is reported immediately to local authorities by the legal representation of the operator or orchestrator that identifies it | part | part | yes | Who reports when an operator has no counsel; what record shows the report was made |
| 63 | §10.14 | A witness discloses an interest and stands aside; a platform with fewer than two independent witnesses labels itself unfederated | part | part | part | To whom the interest is disclosed, who decides it conflicts, whether a replacement is drawn |
| 64 | §10.15 | Witnesses adjudicating decide by majority; on a split a third witness is drawn and joins | part | part | part | How witnesses receive the case and issue the result; who calls for the third witness |
| 65 | §10.16 | Witnesses attest delivery within the delivery commitment; release or reversion follows | part | part | yes | How witnesses learn of delivery and submit the attestation; whether both must attest |
| 66 | §10.1(f), §10.2(k) | An orchestrator or operator maintains legal counsel (doubtful) | no | yes | no | What "maintain" requires and how it is shown |
| 67 | §10.6 | An operator sets the default dispute window in its published platform rules (doubtful) | no | yes | no | How the window is published and changed; any shortest or longest length |

### Tools, credit and discipline (Articles XII to XIV)

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 68a | §12.1 | Someone submits a prosumer tool to the tools repository | no | part | no | Who keeps the tools repository and reviews a submission |
| 68b | §12.6 | An operator submits an education PR through a frontend; the frontend presents PRs and invites contributions | part | part | part | Who may contribute; what starts a merge-or-refuse decision on a presented PR |
| 69 | §13.1, §10.2(f) | An operator switches a deployment from escrow to hybrid or full mutual credit: capacity, published authorizations or finding, prosumer ratification vote | part | part | yes | What shows capacity, who runs and counts the in-instance vote, its threshold |
| 70 | §13.1 | A prosumer or orchestrator reports an operator out of compliance with §13.1 to their federation | no | part | no | What a report must contain; what the federation must do with it |
| 71 | §13.2, §8.4 | An operator gives notice of the switch to its prosumers and their federation at least thirty days before it takes effect; the Secretary receives and records it | part | yes | part | How the notice reaches the Secretary; whether it must be recorded before the switch |
| 72 | §13.3, §14.2, §10.9 | Audit: requested by query or challenge, the office of the Vice President sets the period and confirms records and code, the Secretary stores it, the requester receives a copy, next steps follow | part | part | part | How records and code are obtained, any bound on the audit period, who decides next steps |
| 73 | §14.3, §14.4 | Expulsion referral: initiated with evidence, decided by the Governance Federation Channel, recorded by annotation, access removed according to the class of the expelled | part | part | part | Whether the accused is told and heard, who removes access, whether the three-quarters turnout applies |
| 74 | §14.5 | Appeal and readmission petition: submission, one-week consideration, vote, decision, ten-week cooldown, bar | part | part | part | What act reinstates; whether each office's finding of cause for a bar is its federation's vote; how long voting lasts; whether a barred party may resubmit |
| 75 | §14.6 | The office of the Secretary appeals to the territorial authorities in cases of crimes against the Stack (doubtful) | no | part | no | Every step from learning of a crime to filing; who decides to appeal |
| 83 | §13.4 | In a hybrid deployment each prosumer decides whether they accept escrow or mutual credit (doubtful) | part | part | no | How the seller's choice is recorded and applied; whether a buyer can insist on escrow |

### Corporate and transition (Articles XV to XVIII)

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 76 | §15.3 | On dissolution the membership designates a successor steward before dissolution completes | part | part | part | By what vote; who proposes the successor and carries out the transfer |
| 77a | §16.2 | A member inspects the books and records of the Institute on reasonable notice | part | part | part | Who receives the notice, how many days are "reasonable", which records are open |
| 77b | §16.3 | A delegate discloses an interest in a matter before acting and abstains where it conflicts; the Secretary records each disclosure | yes | part | part | Who decides that a disclosed interest conflicts; by when the Secretary records it |
| 77c | §16.3 | The Board adopts a conflict-of-interest policy; the office of the Secretary keeps it | part | part | part | Who drafts the policy; by when the Board must adopt it |
| 78 | §17.1, §8.3, §8.4 | Amendment of the bylaws: RAND documentation or records plus a six-month probationary period, ballot carrying the full text, majority in each federation, merge | part | part | part | Whether the six-month probation comes before the ballot or after adoption; what RAND verification is |
| 79 | §15.1 | Check that anything the Institute holds is replaceable without the network noticing (doubtful) | no | part | no | Who checks, how often, by what test |
| 80 | §16.4 | The Institute compensates staff and contractors reasonably for services rendered (doubtful) | no | part | no | Who engages and approves pay; the test of "reasonably" |
| 81 | §16.5 | The Institute indemnifies a delegate (doubtful) | no | part | no | How a delegate claims, who decides, who pays |
| 82a | §18.1 | Each act of the Bootstrap Board under bootstrap authority is recorded in the governance registry as a bootstrap act (doubtful) | part | part | no | How an act is marked as a bootstrap act, what the entry holds, how soon |
| 82b | §18.1 | It is determined that independent federations have at least twelve members with access and provide E&I and orchestration services (doubtful) | no | part | no | Who counts the twelve members, per federation or in total; who declares the threshold met |
| 82c | §18.2 | The qualified members of each federation assign the task of delivering a letter of relinquishment to the founders (doubtful) | part | part | part | Who "the founders" and "qualified members" are; when dissolution takes effect |
| 82d | §18.4, §18.3 | The bootstrap act record, with the letters of relinquishment, is added to the bylaws as §§18.5 to 18.10 (doubtful) | no | part | no | Whether the addition is an amendment under §17.1; who compiles it |

### Added from the JFA specification: markets, the record and compute

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 100 | spec Witness; §12.4 | A user signs up to the witness pool | part | part | no | Who admits a witness |
| 101 | §10.14; spec Witness | The market draws two witnesses; the operator or orchestrator pays the market, which pays them | part | part | no | What triggers a draw; how long witnesses serve |
| 102 | §9.10(d), §10.1(e), §10.2(d) | Ratings outside trades (adjudicators, operators, orchestrators, information relations; witness uptime folded in) | part | part | no | Who rates whom, when |
| 103 | spec Rating level; §10.3(a) | Parties accept the covenant (doubtful) | no | part | no | Whether acceptance is a recorded act |
| 104 | §4.2; spec Prosumer, Ledger | A user is made a prosumer and gets a ledger account | no | part | no | Who grants it, on what conditions |
| 105 | §13.1, §3.2(b); spec Deployment | An operator starts a deployment for one community, in escrow | part | part | no | What must exist before the first trade |
| 106 | §10.2(g), §10.6, §10.14, §10.16 | Publishing and changing an operator's or orchestrator's rules | no | part | no | Where rules are published; notice of changes |
| 107 | §13.1, §10.16; spec Escrow | Escrow trade: pay in, a third party holds it, witnesses confirm delivery, payment released | part | part | yes | Who releases the payment |
| 108 | §13.1(3), §10.16; spec Faith | A trade on credit within the debt limit | part | part | yes | Who checks the limit and the newcomer's escrow trades |
| 109 | §10.16; spec Line 5 | Trade between two communities: a carry and two linked payments | part | part | yes | Which community's witnesses confirm delivery |
| 110 | §14.4; spec Line 12 | A member moves positions and history to another frontend | no | part | no | Who hands them over |
| 111 | §10.2(g), §14.4; spec Line 12 | An operator quits: records kept, escrow funds recovered | no | part | no | Who takes over the ledger and pays back |
| 112 | §4.5(a), §12.3; spec Substrate | A device owner joins the compute market and offers capacity | part | part | no | Who admits a node and checks its work |
| 113 | §10.4; spec Substrate | An operator or orchestrator buys compute or provides its own | no | part | no | How an order is placed and paid |
| 114 | §12.2(b)–(e) | Keeping the resource catalog and the contract, market and tool modules | no | part | no | Which federation keeps each |
| 115 | §12.2(f), §12.3–§12.5 | Pricing with the cost tools, margin shown by default | part | yes | no | How price and margin are published |
| 116 | §10.1(a)–(b) | An orchestrator forms an orchestration from connection streams the registry proves | no | part | no | What a connection stream is |
| 117 | §4.9, §9.5; spec Public chain | A community studies its exchange records in public (doubtful) | no | part | n/a | Who may query the record, and how |

### Added by the cross-check: governance and office work

| # | Sections | Workflow | Steps | Actor | Deadline | Main gap |
|---|---|---|---|---|---|---|
| 84 | §14.3, §14.5, §9.5 | A platform, orchestrator or federation expels a member without expelling them from the Stack; re-entry is recorded | part | part | no | Who decides, on what grounds |
| 86 | §8.5, §7.4, §16.1 | The Treasurer's office takes in dues, pays out and closes the year | part | part | part | Who approves and makes a payment |
| 88 | §9.15, §9.17 | Running and publishing the conformance suite; outside reproduction | part | part | part | Who must run it |
| 89 | §8.3, §8.6, §11.3(c) | Governance RAND sets the platform pattern; the Workspace Administrator builds to it | part | part | part | Who confirms a build matches |
| 90 | §18.3, §7.2 | A Bootstrap Board seat is filled or replaced and its contract signed | no | part | part | Who appoints and signs |
| 91 | §5.1, §10.6; spec Specialized federation | A federation changes its protocol, such as a dispute window | part | part | part | Whether the federation ballot rules (§6.5, §6.6(b)) apply to specialized federations |
| 92 | §5.1, §6.10, §11.5(b) | Reporting and handling a security problem | no | part | no | How to report without exposing it |
| 93 | §10.1(c), §10.12 | A convening petitions a government within 501(c)(3) limits | part | part | part | Who checks the limits first |
| 94 | §4.5(f), §11.1 | A volunteer joins and gets channel and repository access | no | part | no | Who grants access |
| 95 | §2.4, §2.5, §10.12(3)–(5) | Handling personal data or barred content posted in a channel or record | part | part | part | Hide it or only annotate; by whom |
| 96 | §2.5; spec Line 6 | Forgiving a harm by adding a note | no | part | no | Who may forgive which harm |
| 97 | §1.3 | Appointing or changing the registered office and agent | no | part | no | Which office decides and files |
| 98 | §6.7, §6.14 | The public observes an assembly or a ballot | part | part | no | Through what access point |
| 99 | §16.7 | Inviting people who don't use the internet; honoring abstention (doubtful) | no | no | no | Who invites, by what means |

### Totals

| | Yes | Part | No | n/a |
|---|---|---|---|---|
| Steps | 10 | 77 | 34 | 0 |
| Actor | 7 | 113 | 1 | 0 |
| Deadline | 8 | 60 | 52 | 1 |

The 89 rows from the bylaws (rows 1 to 83, with 68, 77 and 82 split): steps 10 yes, 60 part, 19 no; actor 6 yes, 83 part, 0 no; deadline 5 yes, 53 part, 31 no. The 32 new rows (84 to 117, without 85 and 87): steps 0 yes, 17 part, 15 no; actor 1 yes, 30 part, 1 no; deadline 3 yes, 7 part, 21 no, 1 n/a.

## Gaps that cross many workflows

These questions recur across many rows: answering one of them once would fill gaps in every row it lists. Each was checked against both texts before publication. One is confirmed as unanswered (G13); the texts answer part of the other sixteen, as each entry says. The row lists come from the check of rows 1 to 83; rows 84 to 117 are added only where the link is clear.

**G1. Running a ballot.** No section names who sets a ballot's closing time, closes it, checks the three-quarters turnout, certifies the count or declares the result, and none says outright what a tie yields (G12). The software, the published stamps and the notices are covered; the human acts of certifying and declaring are not.

- *Already in the texts:* §8.6 (the Workspace Administrator builds the ballot tooling); §8.4 (the Secretary issues notices and keeps records); §6.14 (the last vote in the window counts, and every stamp is published so that anyone can recount).
- *Rows:* 7, 9, 10, 11, 13, 14, 15, 16, 18, 19, 20, 21, 27, 29, 30, 38, 40, 49, 73, 74, 76, 77c, 78, 82c

**G2. The roll behind "three quarters of the members".** The base of the turnout rule in §6.6(b) is not fixed. Unstated: whether "members" here means every member with access (the definition of §4.6) or only holders of a code from the latest ceremony, the moment the roll is taken, and whether a member that belongs to two federations (§4.6) counts in full in each.

- *Already in the texts:* §8.4 (the Secretary tracks access under §3.2); §3.4 (a lapse ends governance access at once); §6.11 (one vote however many accounts or instances); §6.14 (an organization votes through one person, and a code from the latest ceremony is required).
- *Rows:* 10, 13, 15, 16, 19, 21, 28, 29, 38, 40, 49, 73, 74, 78, 82b, 82c
- *Janus open question:* entry 8, "Sybil resistance in the governance franchise"

**G3. What a query is.** "Query" has no general definition. Only the reopening query of §6.8 has stated content. Unstated: the form of the other queries (merge, audit, expulsion referral, open questions), who may file a merge or open-questions query, where a §13.3 audit is sought, how a query differs from a matter put under §6.3, and what a "query result" is.

- *Already in the texts:* §6.8 (a reopening query states the decision challenged and the outcome sought, and enters the appropriate Federation Channel); §14.3 (anyone with evidence may refer, and the referral queries the Governance Federation Channel); §13.3 (any member, or any prosumer of the deployment, may challenge the §13.1 conditions by initiating an audit under §14.2); §10.9 (a member reports an apparent license violation to the office of the Vice President, which audits it); §6.6(d) (a merge query offers the vote to those who submitted PRs on its chain and is announced in the sponsoring Federation Channel); §14.2 (the Vice President sets the audit period at its onset).
- *Rows:* 11, 13, 18, 20, 22, 33, 41, 43, 60, 68b, 72, 73

**G4. Notice, and hearing the party acted on.** Notice of a ballot is given by publication to a channel, but nothing says what proves when it was published or received, who confirms that a notice is valid, or what a defective notice does outside §6.6(b). A party that is acted on (lapsed, audited, accused or reported) gets no step to be told or heard, apart from the answer path of §9.10(c) and, for a reported license violation where the Institute holds the copyright, the request to comply of §10.9.

- *Already in the texts:* §6.5 (notice published to the appropriate Federation Channel at least one week before the vote closes); §8.4 (the Secretary issues notices and records the notices of Article XIII); §9.5 (the registry records them); §13.2 (thirty days' notice of a switch to credit).
- *Rows:* 4, 9, 12, 14, 16, 24, 32, 34, 35, 59, 60, 69, 70, 71, 72, 73, 74, 77a

**G5. Counting time.** There is no general rule for counting time. Unstated: the start of most periods, the time zone, whether months and quarters are calendar or rolling, the longest a ballot may stay open, and what "immediately", "reasonable notice", "persistent" and "recent rolling window" mean.

- *Already in the texts:* §16.1 (the fiscal year is the calendar year); §6.5 (notice is counted back from the vote's close); §6.12 (ceremonies are held at one instant across time zones); §14.5(b) (a fixed one-week consideration period).
- *Rows:* 3, 4, 12, 14, 16, 20, 24, 29, 32, 36, 55, 59, 62, 69, 71, 74, 77a, 78

**G6. Who acts for an office.** The work of an office falls to members who volunteer, but nothing says which office acts need a federation ballot and which a volunteer may do through a workflow, given that §7.3 gives a delegate no authority without expressed direction, or who answers when no one volunteers.

- *Already in the texts:* §6.6(c) (office work is done voluntarily by members of the federation and RAND channel pair, with logs of who did what); §10.1(d) and §10.2(c) (operators and orchestrators must take part in ordering their office).
- *Rows:* 4, 17, 24, 30, 32, 33, 34, 35, 36, 37, 38, 43, 48, 60, 72, 73, 74, 75, 77a, 77b

**G7. Carrying a federation's decision to its delegate.** The source of a delegate's mandate is set, but no step carries it. Unstated: who certifies the federation's result, or that there is none; what form "expressed direction" takes and where it is recorded; whether a standing direction is allowed; and where and by when the delegate casts or signs.

- *Already in the texts:* §5.5 (the delegate casts the decision of an official simple-majority vote, and abstains, with the abstention recorded, where there is no decision in the §6.5 window); §6.14 (the ballot record is published).
- *Rows:* 7, 9, 10, 15, 29, 30, 31, 36, 76, 77c

**G8. The Bootstrap Board and the federation rules.** During bootstrap the directors hold federation representation and are responsible for the tasks of the federation (§18.1), but it is unstated which of a federation's ballot, notice, turnout and ceremony rules an act of the directors replaces; whether members who already exist vote before the twelve-member threshold is met; whether one director may act alone for a federation; and whether bootstrap ends one federation at a time.

- *Already in the texts:* §18.3 (the Board acts by a majority of the directors in office, and may use the powers that §7.5 withholds, each use a bootstrap act); §18.1 (Board members hold federation representation and are responsible for the tasks of the federation; each act is recorded as a bootstrap act, open under §2.3); §6.12 (a bootstrap act picks the stand-ins of the first ceremony); §18.2 (a letter from each federation).
- *Rows:* 9, 10, 13, 16, 21, 24, 25, 29, 31, 38, 40, 49, 73, 74, 77c, 78, 82a, 82b, 82c, 82d

**G9. Which record holds each act.** The texts use "governance records", the "governance registry", "the record", "the ballot's record" and the "exportable governance record", and relate them only in passing (§14.2 calls the registry "the record of §9.5"; §16.2 keeps the books "alongside" the registry). They never say how governance records, the ballot's record and the exportable governance record relate to the registry or to one another. Ballot results, the selection and recall of delegates, the adoption of guidelines and acts on the venue have no stated home or entry content. Audits, disclosures, ceremony disputes and bootstrap acts do.

- *Already in the texts:* §4.9 and §9.5 (what the registry holds); §14.2 and §8.4 (the Secretary stores audits); §16.3 (the Secretary records disclosures); §6.13 (the ceremony record states disputes); §6.14 (the ballot record publishes the stamps); §18.1 (bootstrap acts go in the registry).
- *Rows:* 8, 9, 10, 13, 16, 21, 24, 26, 29, 33, 37, 38, 43, 44, 53, 72, 77b, 82a

**G10. Telling one member from another over time.** Ceremony codes and stamps give one vote per member in each ballot. Apart from the unique identifier of an operator's or orchestrator's instance (§3.2(b)), nothing says how the same member or person is recognized across ballots and over time, as the ninety-day block, the five-term limit, the logs of office work, bars on individuals and the twelve-member count all need, while §6.14 forbids linking a voter's stamps across ballots.

- *Already in the texts:* §6.12 (one ceremony at one instant, so no one attends twice); §6.14 (one secret yields one stamp in a ballot, on any instance); §6.11 (one vote however many accounts).
- *Rows:* 1, 5, 16, 17, 20, 23, 28, 29, 35, 73, 74, 77b, 82b
- *Janus open question:* entry 8, "Sybil resistance in the governance franchise"

**G11. Proving one is party to a hashed record.** The parties keep their own copies and the registry keeps the hashes, but no method is stated for a person to prove they are a party to a hashed record, rather than merely holding a copy, or for who checks that proof. Access, direct voting, petitions, audits and inspection all depend on it.

- *Already in the texts:* §10.17 (each party keeps its own copy, and the registry keeps its hashes); §9.10(b) (comment text is verified against its hash); §10.2(j) (a prosumer whose operator withholds, delays or degrades the governance function may join, raise business in and vote in the Governance Federation Channel directly, through the governance platform of §8.6, on proof of being party to a record).
- *Rows:* 2, 45, 47, 57, 72, 74, 77a

**G12. What follows a failure.** Nothing says what follows a ballot short of three-quarters turnout, a missed governance time limit or an office that does not act: a new ballot, the lapse of the matter, or a default result. A tie is only implied to fail. Required acts, such as filling a delegate seat each year, can stall.

- *Already in the texts:* §10.16, outside governance (if the witnesses do not attest delivery within the delivery commitment, every spend reverts); §5.5 (the delegate abstains); §14.5(d) (no votes means the petition is denied); §13.1 (the switch to credit stays closed until all three conditions hold); §9.18 (a failing suite stands as business until resolved); §6.6(b) (a majority is needed).
- *Rows:* 3, 10, 13, 16, 19, 21, 29, 33, 36, 37, 38, 40, 49, 72, 73, 76, 78, 82c

**G13. Published rules.** The published rules of operators carry the custody disclosure (§10.2(g)) and the default dispute window (§10.6), and those of operators and orchestrators carry the witnessing fee (§10.14); a platform's rules also carry the delivery commitment where no orchestrator carries the trade (§10.16). Nothing says where they are published, in what form, how they change, what notice a change needs, or which version governs an exchange already under way.

- *Rows:* 54, 56, 61, 64, 65, 67, 69 (and the new rows 101, 106, 107, 109, 111)

**G14. Which platform each act runs on.** There is one governance platform, which the Workspace Administrator builds, reached through prosumer and backend interfaces. Unstated: whether "the governance platform of the layer" (§6.12) means one platform for each layer, and how the venue the Board designates (§5.4) relates to that platform.

- *Already in the texts:* §8.6 (the Workspace Administrator builds the governance frontend and maintains the backend); §10.2(j) and §13.1(2) ("the governance platform of §8.6"); §3.1 (the interfaces, and the access point at ntari.org); §5.4 (the Board designates the venue); spec, Governance layer, frontend tier.
- *Rows:* 6, 9, 13, 14, 16, 23, 24, 27, 57, 69

**G15. Who classifies a matter.** The member who files picks a federation, and the bylaws assign some matters by name, but no one is named to decide, or to settle a dispute over, whether a matter arose in one layer, spans layers, concerns two or more federations, or belongs to one channel. That choice sets the electorate, the channel for notice and whether delegates vote.

- *Already in the texts:* §6.3 (a member puts a matter before a federation to which it belongs); §5.2 (the appropriate channel); matters assigned by name in §6.6(e), §9.2, §11.6(a), §13.1(3), §14.3 and §14.5.
- *Rows:* 7, 13, 14, 15, 19, 20, 30, 61

**G16. The standing of witnesses, device owners and volunteers.** Witnesses sign up to a pool, people who offer their computers' capacity are prosumers, and volunteers have no official representation. Unstated: which member class a witness is and whether witnesses sit in the Record or the Substrate Federation; their channel, ceremony and voting rights; and how volunteers get access to RAND channels and repositories.

- *Already in the texts:* spec, Terms: Witness (drawn from a pool of users who sign up); spec, Substrate layer, frontend tier ("The user interface for prosuming substrate resources"); §4.5(f) (the Volunteer Federation has no official representation); §10.10(d) (claims that a witness brings go to the Record Federation); §10.10(a) and (b) (claims against a witness are decided by the covenant).
- *Rows:* 6, 11, 17, 18, 24, 61, 63, 64, 65, 68a, 68b (and the new rows 94, 100, 112)
- *Janus open question:* entry 6, "Witness assignment"

**G17. Evidence and findings.** No standard says what is enough as "evidence" for a referral, a "documented harm", "capacity" or a "finding" under §13.1, or a "persistent" failure, or who weighs them outside a vote. Proof of delivery and the method of an audit are stated.

- *Already in the texts:* §10.16 and the spec's Escrow, Trust and Witness terms (only witnesses attest delivery); §14.3 (the Governance Federation decides on the records provided, ratings included); §14.2 (an audit compares the §9.5 record with the parties' records and code).
- *Rows:* 22, 35, 54, 59, 60, 61, 64, 65, 69, 72, 73

## Conflicts inside the bylaws

In each case two provisions of the bylaws give different answers to the same question, so the software cannot follow both. Confirmed conflicts come first, then doubtful ones, each group in the order of the bylaws. A doubtful one can be read so that both provisions hold, but a designer could fairly read them as conflicting; its best call says how to read it. None of the decisions is made here.

### C1. Lapse at once, or only after persistent failure (§3.3(b) and §3.4, against §10.7)

> "it complies with the member duties of Article X" — §3.3(b)

> "Membership lapses if an instance ceases to satisfy the conditions of §3.3. Lapse is immediate" — §3.4

> "Persistent failure of the duties of this Article is a covenant matter first" — §10.7

§3.3(b) makes compliance with the member duties of Article X a condition of membership, and §3.4 makes a lapse immediate. §10.7 makes persistent failure of those duties a covenant matter first, and a membership matter where it amounts to loss of a §3.3 condition or grounds for referral under §14.3. Under §3.3(b), any failed duty is such a loss. After one missed duty, the software must either lapse the member at once or wait.

- *Decision needed:* Whether a failed Article X duty lapses membership at once (§3.4), counts only after persistent failure and a covenant process (§10.7), or whether §3.3(b) covers only some named duties.
- *Rows:* 4, 5, 59

### C2. One person voting for an organization and for themselves (§6.11, against §6.14)

> "A member casts one vote in a ballot, however many accounts it holds or instances it operates." — §6.11

> "An organization that operates instances votes through one person of its choosing, whose stamp the vote carries." — §6.14

> "where a stamp appears more than once, only the last vote cast within the window of §6.5 counts" — §6.14

A stamp comes from a person's one secret, and where a stamp appears twice only the last vote counts. If the person who votes for an organization also votes as a member in the same ballot, both votes carry the same stamp, so one of them is lost. §6.11 gives each member its own vote.

- *Decision needed:* Whether a person who votes for an organization may also cast their own vote in the same ballot, each with its own stamp, or whether the organization must choose someone who does not vote in that ballot.
- *Rows:* 16, 27, 28

### C3. The code of a participant whose dispute fails (§6.13, against itself and §6.14)

> "the reviewing group signs the list of codes it saw, one for each person." — §6.13

> "A participant whose dispute the reviewing group's recount does not support receives no code from that ceremony." — §6.13

> "a proof that the voter's code is on the list of the latest ceremony held before the ballot opened" — §6.14

In a recount each member of the disputed group shows one code, the disputer among them, and the reviewing group signs a list with one code for each person; that list replaces the group's list. Yet a participant whose dispute fails receives no code from that ceremony. No step takes the disputer's code off the list, and §6.14 counts a vote whose code is on it.

- *Decision needed:* Whether the reviewing group leaves the failed disputer's code off its list or the governance platform marks that code void, and who does it; then reword "one for each person" to match.
- *Rows:* 24, 26, 27

### C4. Personal information that reaches an append-only record (§2.4 and §6.12, against §2.5)

> "The shared record of the architecture carries no identities" — §2.4

> "No name, image, identity document, or other personal information may be asked for or recorded." — §6.12

> "no record of a governance act is deleted or rewritten." — §2.5

The shared record carries no identities, published records of proceedings identify parties by no more personal information than the proceeding requires (§2.4), and a ceremony records none (§6.12). Yet no record of a governance act is ever deleted or rewritten (§2.5). If personal information gets into a record by mistake, one rule seems to call for taking it out and the other forbids changing the record. The bylaws say only that records are corrected by annotation (§2.5) and that the breach is grounds for referral (§6.12); an annotation does not take the information out.

- *Decision needed:* What happens when personal information reaches a governance record: annotate it and refer the breach under §14.3 only; keep only a hash of such content, as §9.10(b) does for comments; or withhold it from display while keeping the entry.
- *Doubtful. Best call:* Read §2.4 and §6.12 as rules about what goes in, and §2.5 as the rule for corrections. The specification holds the same pair (Lines 6 and 7), so the bylaws need to name the remedy.
- *Rows:* 8, 24, 26, 43, 74, 77b, 95

### C5. Access on the identifier alone, or only once §3.3 is met (§3.2(d) and (e), against §5.1)

> "Operators may access governance after obtaining a unique identifier." — §3.2(d)

> "Members have access to the Federation Channel of each layer in which they operate an instance in compliance with Article III." — §5.1

§3.2(d) and (e) let operators and orchestrators access governance after they obtain a unique identifier. §5.1 gives channel access only for an instance that complies with Article III, which includes every condition of §3.3. A new instance that has its identifier but not yet its witnesses is let in by one rule and kept out by the other.

- *Decision needed:* Whether access opens on the identifier and closes only on lapse, or opens only once the conditions of §3.3 are met.
- *Doubtful. Best call:* Read the rules together: "after obtaining" sets the earliest moment, not the whole test, and §16.6 makes "the access rules of §3.2 and the conditions of §3.3" the tests of membership. Row 1 already asks this.
- *Rows:* 1, 4, 6

### C6. Device owners in the Substrate Federation without its channel (§4.5(a) and §4.6, against §3.1 and §5.1)

> "Owners of computers, cell phones, smart televisions and computer labs who contribute unused resources to a local compute and storage market" — §4.5(a)

> "Each member belongs to the federation of each layer in which it operates" — §4.6

> "while prosumer user interfaces provide access to the Governance Federation Channel and Governance RAND" — §3.1

People who offer their computers' spare capacity belong to the Substrate Federation (§4.5(a), §4.6); the specification's Substrate frontend tier likewise calls offering that capacity prosuming ("The user interface for prosuming substrate resources"). But §3.1 opens the Substrate channel through backend interfaces for operators and orchestrators, and gives prosumers only the Governance channel, and §5.1 gives channel access only for a layer in which a member operates an instance.

- *Decision needed:* Whether prosumers who offer capacity get the Substrate channel and its votes, or whether §4.5(a) and §4.6 are read so that they are not members of the Substrate Federation.
- *Doubtful. Best call:* Readable together if belonging (§4.6) and channel access (§5.1) are separate: a device owner belongs to the Substrate Federation but reaches no channel there. Then the turnout of §6.6(b) would count members who cannot vote, so the bylaws should say who counts. This is a tension inside the bylaws; the specification says nothing about channels.
- *Rows:* 6, 16, 100, 101, 112

### C7. One ceremony code and several federations (§4.6, against §6.12)

> "Each member belongs to the federation of each layer in which it operates, and every prosumer belongs to the Governance Federation." — §4.6

> "Participants log in to the governance platform of the layer they wish to vote in and register." — §6.12

A member can belong to several federations, but the ceremony is held at one instant and each person registers on the platform of one layer. The texts do not say whether that one code lets the member vote in every federation it belongs to or only in one, while the member still counts toward the three-quarters turnout of each.

- *Decision needed:* Whether a ceremony code admits votes in every federation the member belongs to, or only in the layer where it registered; if only one, decide whether the member still counts toward the other federations' turnout under §6.6(b).
- *Doubtful. Best call:* Read the ceremony list as one list for the whole Stack, since §6.14 checks the list of the latest ceremony; one code then votes in each federation the member belongs to.
- *Rows:* 16, 24, 27, 28, 40, 78

### C8. The uptime rating of witnesses (§4.8, against §9.10(d))

> "are rated on the uptime of their machines and their conduct as adjudicators" — §4.8

> "Trade, adjudication conduct, and verdict satisfaction are the relations of an economic deployment" — §9.10(d)

> "Pooling across relations is the average forbidden by (a)" — §9.10(d)

§4.8 rates witnesses on the uptime of their machines and on their conduct as adjudicators. §9.10(d) types every rating by relation, names trade, adjudication conduct and verdict satisfaction as the relations of an economic deployment, and forbids pooling across relations. Uptime fits none of them by name, so the software must either place uptime ratings under one of them or refuse them.

- *Decision needed:* Whether uptime is rated in the trade relation of the witnessing service, is a relation of its own added to §9.10(d), or is a measured figure outside the covenant.
- *Doubtful. Best call:* Uptime rates the witness's paid service, so it falls under the trade relation, and no new relation or pooling is needed. The specification's Witness term says the same as §4.8, so if the texts change, §9.10(d) is the one to adjust.
- *Rows:* 58, 100, 102

### C9. Who may raise business in the Governance channel (§5.1 and §3.1, against §9.3, §9.17 and §14.3)

> "Members have access to the Federation Channel of each layer in which they operate an instance in compliance with Article III." — §5.1

> "Any member may raise staleness as business in the Governance Federation Channel." — §9.3

> "A referral for expulsion from the Stack may be initiated by anyone with evidence of violations of these bylaws." — §14.3

§5.1 and §6.3 let a member use only the channels of the federations it belongs to, and §3.1 puts the Governance channel on prosumer interfaces. §9.3 and §9.17 let any member raise business there, and §14.3 lets anyone with evidence bring a referral there, so an operator outside the Governance Federation may do so too. Whether an operator's backend must show the Governance channel is unclear.

- *Decision needed:* Whether operators and orchestrators outside the Governance Federation may raise business in its channel (only the matters of §9.3 and §9.17 and the referrals of §14.3, or none), and through which interface.
- *Doubtful. Best call:* Read §9.3, §9.17 and §14.3 as narrow grants that let anyone named there raise those kinds of business in the Governance channel; §3.1 names interfaces, not rights.
- *Rows:* 6, 41, 50, 51, 73

### C10. Who votes on a merge, and with what proof (§5.6 and §6.6(d), against §6.14)

> "merged or refused by the federation of scientists working on the subject" — §5.6

> "must convey the voting option to RAND channel members who submitted PRs on the chain of the PR under consideration" — §6.6(d)

> "A member's vote in a ballot counts only if it carries (a) a proof that the voter's code is on the list of the latest ceremony held before the ballot opened" — §6.14

Under §6.6(d) the voters on a merge are the contributors to the chain of pull requests, volunteers among them (§11.1). §6.14 counts a vote only with proof of a ceremony code, which volunteers may not have. Whether the three-quarters turnout of §6.6(b) applies is also unclear.

- *Decision needed:* Whether a merge vote is a ballot that needs the ceremony proof of §6.14 and the turnout of §6.6(b), or a separate RAND vote open to every contributor on the chain, volunteers included.
- *Doubtful. Best call:* The "federation of scientists" of §5.6 means the contributors of §6.6(d), and §6.6(b) covers federation ballots only. The open point is §6.14: requiring codes would shut volunteers out.
- *Rows:* 11, 18, 68b

### C11. Members or federations: what an Institute vote counts (§6.6(a), against §6.4 and §5.5)

> "is decided by majority vote of the members of the federations cast through their delegates under §5.5" — §6.6(a)

> "A federation's delegate carries the federation's decision under §5.5 and never a member's vote." — §6.4

§6.6(a) speaks of a majority vote of the members, which could mean adding up member votes across federations. §6.4 and §5.5 say that each delegate carries one federation's decision. The software that counts must know whether it counts members or federations.

- *Decision needed:* Whether an Institute vote adds up the votes of members across federations, or counts one decision for each federation, cast by its delegate.
- *Doubtful. Best call:* Read together: members vote inside each federation, and the Institute counts one federation decision per delegate. The wording of §6.6(a) is loose, not contrary.
- *Rows:* 7, 9, 10, 15, 76, 77c

### C12. A petition ballot with low turnout (§6.6(b), against §14.5(d))

> "A federation's ballot is valid when notice under §6.5 was given and at least three quarters of the members cast." — §6.6(b)

> "The petition is denied if the federation votes against it or if no one votes." — §14.5(d)

If a ballot on a petition draws less than three-quarters turnout, §6.6(b) makes it invalid, but §14.5(d) names only two ways a petition is denied. A ballot with low turnout and a majority for the petition could be a grant, a denial that starts the ten-week cooldown, or no decision.

- *Decision needed:* Whether the three-quarters turnout of §6.6(b) applies to the votes of §14.3 and §14.5, and if so, whether an invalid ballot on a petition is a denial that starts the cooldown or no decision.
- *Doubtful. Best call:* No vote at all is plainly a denial under §14.5(d), the more specific rule. Low but nonzero turnout is a gap: nothing is granted, but whether the cooldown starts is unclear.
- *Rows:* 19, 73, 74

### C13. The ninety-day block and a documented harm (§6.8, against §6.10)

> "If the Stack reaffirms its decision without change, the same member may not reopen the same matter for ninety days" — §6.8

> "A procedure that averages harm, or that closes a discussion over a documented harm, is void to that extent." — §6.10

A member whose challenge is reaffirmed may not reopen the matter for ninety days. §6.10 says that a documented harm reopens the discussion of procedures and voids a procedure that closes it. If that member brings a documented harm about a procedure within the ninety days, the two rules disagree.

- *Decision needed:* Whether the ninety-day block yields to a documented harm about a procedure, or stands because other members may still reopen the matter.
- *Doubtful. Best call:* §6.10 says by its own terms which rule wins ("void to that extent"), so a reopening of a procedure over a documented harm is exempt from the block. §6.8 could say so.
- *Rows:* 20, 22

### C14. The quorum for a matter given to the Board (§7.4, against §7.5 and §6.6(a))

> "A majority of the directors in office is considered quorum." — §7.4

> "The vote is valid when at least two federations cast" — §6.6(a)

For a matter the bylaws give to the Board, §7.4 needs a majority of the directors in office, while §7.5 makes each delegate act as their federation's delegate, and §6.6(a) makes such a vote valid when two federations cast. If only two delegates cast and the other three take no part, §6.6(a) is met but the quorum of §7.4 is not, so the result is unclear.

- *Decision needed:* Which threshold governs Board matters: the quorum of §7.4, the two federations casting of §6.6(a), or both, with recorded abstentions counted toward the quorum.
- *Doubtful. Best call:* Readable together if both apply: a majority of the delegates take part (a recorded abstention counts toward the quorum) and at least two federations cast. The bylaws should say so.
- *Rows:* 9, 15, 31, 77c

### C15. Two offices and one inquiry into captured votes (§8.4, against §8.3, §10.11 and §14.1)

> "investigates the capture of prosumer votes under §10.2(j) and §6.11" — §8.4

> "the office of the Vice President audits operations against them under §14.2." — §10.11

Capturing a prosumer's vote breaches §10.2(j), a duty of Article X. §8.4 gives the investigation to the office of the Secretary, while §8.3 and §10.11 have the office of the Vice President audit the duties of Article X, and §14.1 gives that office enforcement. A designer could see two owners for one inquiry.

- *Decision needed:* Which office investigates the capture of votes, or how the steps divide between the two offices.
- *Doubtful. Best call:* Read the steps as a sequence, not as rival owners: the office of the Secretary investigates and records, and the office of the Vice President audits under §14.2 and enforces. The bylaws could state the split.
- *Rows:* 35, 72

### C16. One route or two for amending the JFA specification (§9.2, against §17.1)

> "comes before the federations only from the Governance Federation, and only after Governance RAND has recorded the reasons for it" — §9.2

> "Amendments must be driven by adopted RAND documentation or substantive records produced through §9.5 followed by a six-month probationary period pending RAND verification." — §17.1

> "merges each amendment adopted under §9.2 or §17.1" — §8.4

For an amendment of the specification, §9.2 requires reasons recorded and merged by Governance RAND, and adoption once the conformance suite passes. §17.1 covers the same amendments, accepts records made through §9.5 as their driver as well, and adds a six-month probation that §9.2 does not mention. §8.4 speaks of amendments "adopted under §9.2 or §17.1", as if there were two routes. The software must know which inputs to require and when an amendment takes effect.

- *Decision needed:* Whether §17.1, with its probation, also applies to amendments of the specification, or whether §9.2 alone governs them and §17.1 covers only the bylaws.
- *Doubtful. Best call:* Read both together: for the specification, §9.2 narrows the driver of §17.1 to reasons merged in Governance RAND, and the probation of §17.1 follows adoption. §9.2 could say so.
- *Rows:* 40, 49, 78

### C17. Auditing the duty to vote when stamps cannot be linked (§10.1(d), §10.2(c) and §10.11, against §6.14)

> "Participate in voting activity in the federation channel and the work of ordering the office of their federation." — §10.2(c)

> "no one may link a stamp to a person or to the voter's stamps in other ballots" — §6.14

Operators and orchestrators must take part in voting, the Vice President's office audits that duty, and the Secretary's office investigates votes cast under more than one secret and the capture of votes. But no one may tie a stamp to a person or to other ballots. The texts do not say how anyone shows who took part, or how often, without that link.

- *Decision needed:* How taking part in votes is shown without linking stamps: a separate receipt of participation that is not linked to the vote, an audit of other evidence only, or dropping the duty to vote from the audit of §10.11.
- *Doubtful. Best call:* Read together: §6.14 bars linking stamps, nothing more; taking part and misuse can be shown by other evidence, such as audits of code and reports. The bylaws should say what evidence counts.
- *Rows:* 4, 23, 35, 59, 72

### C18. Who reports a crime for an operator that keeps no counsel (§10.10, against §10.2(k))

> "must be reported immediately to the relevant local authorities by the legal representation of the operator or orchestrator that identifies it" — §10.10

> "When using orchestration across national territories, maintain legal counsel for compliance and in the event crimes are committed across their network." — §10.2(k)

§10.10 sends every report of a crime through the legal representation of the operator or orchestrator. §10.2(k) requires an operator to keep counsel only when it works across national borders. An operator in one country may have no counsel, so it is unclear who reports for it.

- *Decision needed:* Who reports a crime for an operator that keeps no counsel: the operator itself, counsel it must engage once a crime is found, or another named party.
- *Doubtful. Best call:* Not contrary: "legal representation" can mean whoever acts for the operator in law, and §10.2(k) bars nothing. It is still a gap in reporting that a designer would trip on.
- *Rows:* 62, 66

### C19. Who sets the witnessing fee (§10.14, against §12.4(b))

> "It pays the market for witnessing at the fee in its published rules, and the market pays the witnesses, never the party they observe." — §10.14

> "Producers (including witnesses) must be able to set their own price above or below cost, with margins visible by default." — §12.4(b)

§10.14 has the operator or orchestrator pay the market for witnessing at the fee in its own published rules. §12.4(b) lets each witness set its own price. Witnesses are drawn at random, so the payer cannot pick witnesses whose price matches its rules, and nothing says how the witnesses' prices become the one fee in the payer's rules, or who covers a difference.

- *Decision needed:* Who sets the witnessing fee (the market, from the witnesses' prices, or the payer's rules), and who covers any difference between that fee and what the drawn witnesses ask.
- *Doubtful. Best call:* Read together: witnesses price to the market, and the payer's rules disclose the market's fee. How the market sets that fee is a gap rather than a conflict.
- *Rows:* 63, 101, 115

### C20. Whether a barred party may resubmit (§14.5(e), against §14.5(f))

> "A denied petitioner may resubmit after a ten-week cooldown." — §14.5(e)

> "Individuals barred may not participate in the Stack." — §14.5(f)

A party expelled under §14.3 whose petition is voted down is both a denied petitioner, who may resubmit after ten weeks, and barred from the Stack. The text does not say whether a barred party may file again, or whether the bar is permanent.

- *Decision needed:* Whether a barred party may resubmit after the ten-week cooldown, or whether a bar ends only when a member reopens it under §6.8.
- *Doubtful. Best call:* Readable together: a petition is not participation, and no decision is final (§2.3). The bar would last until a later petition succeeds. The bylaws should say so.
- *Rows:* 20, 74

### C21. Readmission after a platform expels a prosumer (§14.5, against §10.12(2) and §10.8)

> "A Stack member expelled from a specific platform, an orchestrator, or a federation may petition the Covenant Federation for readmission" — §14.5

> "Each operator sets its own prices and terms, and decides alone with whom it deals." — §10.12(2)

An operator may expel a prosumer from its own platform, and the bylaws leave the operator's dealings to it. Yet §14.5 lets that prosumer petition the Covenant Federation, and a granted petition reinstates the member. The texts do not say whether reinstatement makes the operator take the prosumer back.

- *Decision needed:* What a granted petition does after an expulsion from a platform: restore the member to that platform over the operator's choice, or only annotate the record and restore standing in the Stack while the operator keeps its choice.
- *Doubtful. Best call:* Read reinstatement after an expulsion from a platform as restoring standing in the Stack and annotating the record, not as forcing the operator. §10.12 governs convenings only, which weakens the clash.
- *Rows:* 74, 84
- *Janus open question:* entry 7, "Readmission after trust suspension"

### C22. The ten-week cooldown and reopening by query (§14.5(e), against §6.8)

> "A denied petitioner may resubmit after a ten-week cooldown." — §14.5(e)

> "If the Stack reaffirms its decision without change, the same member may not reopen the same matter for ninety days; any other member may." — §6.8

§14.5(e) makes a denied petitioner wait ten weeks before resubmitting. Under §2.3 and §6.8 any member may bring a decided matter back at once, and only a reaffirmation blocks the same member, for ninety days. A party expelled from the whole Stack has lost access to governance (§14.4) and cannot use §6.8, but a member expelled only from one platform could reopen the denial at once and so avoid the cooldown.

- *Decision needed:* Whether a petitioner who is still a member may reopen a denied petition under §6.8 during the cooldown, or whether §14.5(e) is the only way back.
- *Doubtful. Best call:* Read the two routes side by side: the petitioner resubmits after ten weeks, and other members may reopen under §6.8. The overlap matters only for petitioners who are still members; §14.5(e) could say whether they may use §6.8. C20 asks whether a barred party may resubmit at all.
- *Rows:* 20, 74
- *Janus open question:* entry 7, "Readmission after trust suspension"

### C23. A delegate with a conflicting interest and a decided vote (§16.3, against §5.5)

> "Every delegate discloses any interest they hold in a matter before acting on it, and abstains where the interest conflicts." — §16.3

> "A delegate casts their federation's vote as the federation decided it in an official, simple-majority vote." — §5.5

§5.5 has a delegate cast the vote their federation decided, and allows an abstention only where the federation reached no decision. §16.3 has a delegate with a conflicting interest abstain. If such a delegate abstains on a matter their federation decided, that decision is not cast, and nothing names anyone to cast it instead.

- *Decision needed:* Whether §16.3 reaches a delegate who only carries a decided vote, and if so, who casts the federation's decision in their place.
- *Doubtful. Best call:* Read §16.3 as an exception to §5.5: the delegate abstains, which is not a ground of recall under §5.5. Who then carries the federation's decision is a gap to fill.
- *Rows:* 10, 15, 77b

### C24. Which federations must each approve an amendment (§17.1 and §9.2, against §4.5 and §4.6)

> "amended only by a majority vote in each federation under §6.6(b)" — §17.1

> "Specialized federations form under the Economy & Information Federation with guidance from the office of the Treasurer and §11.6." — §4.6

An amendment needs a majority in each federation. The bylaws name five federations of the layers, with channels and offices, a Volunteer Federation with no official representation, and specialized federations under Economy & Information. They do not say which of these must each vote, so the number of majorities needed is unclear.

- *Decision needed:* Which federations vote on amendments under §9.2 and §17.1: the five federations of the layers only, those five and the Volunteer Federation, or every specialized federation as well.
- *Doubtful. Best call:* Read "each federation" as the five federations of the layers in §5.1 and §8.1: §4.5(f) gives the Volunteer Federation no official representation, and specialized federations sit inside Economy & Information.
- *Rows:* 15, 39, 40, 49, 78

### C25. What ends a federation's bootstrap representation (§18.1, against §18.2)

> "Until independent federations have at least twelve members with access under §3.2 and provide E&I and orchestration services, members of the Bootstrap Board hold federation representation" — §18.1

> "The Bootstrap Board shall be dissolved as the qualified members of each federation assign the task of delivering a letter of relinquishment to the founders" — §18.2

§18.1 ends the Bootstrap Board's representation of the federations once independent federations have at least twelve members with access and provide E&I and orchestration services. §18.2 dissolves the Board as each federation's qualified members assign a letter of relinquishment. Neither says whether the threshold must come first, or who represents a federation that has passed the threshold but not yet sent its letter.

- *Decision needed:* What ends a federation's bootstrap representation: the threshold of §18.1, the letter of §18.2, or the letter once the threshold is met; and whether it ends one federation at a time or all at once.
- *Doubtful. Best call:* Read the threshold of §18.1 as what makes members "qualified" under §18.2, and the letter as the act that ends that federation's bootstrap seat. The bylaws should say so.
- *Rows:* 25, 82b, 82c, 82d

### C26. Adding the bootstrap record to the bylaws (§18.4, against §17.1)

> "The bootstrap act record, including letters of relinquishment, shall be added to these bylaws as §§18.5–18.10." — §18.4

> "The bylaws and the Janus Facing Architecture specification are amended only by a majority vote in each federation under §6.6(b)" — §17.1

§18.4 orders the bootstrap record and the letters added to the bylaws, but names no one to do it. If the addition is an amendment, §17.1 requires a vote in each federation and a probationary period, and the vote could fail. If it is a clerical step, it strains the word "only" in §17.1.

- *Decision needed:* Whether adding the bootstrap record is a clerical insertion by a named office, such as the Secretary's, a bootstrap act of the Bootstrap Board under §18.3 while it sits, or an amendment voted under §17.1, and whether the probationary period applies to it.
- *Doubtful. Best call:* Treat §18.4 as an instruction already adopted, so that the office of the Secretary appends the records as clerical upkeep under §8.4, not as a new amendment.
- *Rows:* 78, 82d

### C27. Adding the bootstrap record under the lean-instrument rule (§18.4, against §16.8)

> "A provision is added only where it names a power, a duty, or a check that nothing else in the corpus carries" — §16.8

> "The bootstrap act record, including letters of relinquishment, shall be added to these bylaws as §§18.5–18.10." — §18.4

§16.8 adds a provision only where it names a power, a duty or a check that nothing else carries. §18.4 orders the bootstrap record added to the bylaws, though §18.1 already puts every bootstrap act in the governance registry. The letters of relinquishment end the Bootstrap Board, which may count as naming a power, but the rest repeats what the registry holds.

- *Decision needed:* Whether §18.4 is an exception to §16.8, or whether the bylaws cite the registry entries made under §18.1 instead of adding the record.
- *Doubtful. Best call:* Read §18.4 as a specific exception to the general rule of §16.8. By what route the record is added is a separate question (C26).
- *Rows:* 82a, 82d

## Conflicts between the bylaws and the JFA specification

§17.2: "Where these bylaws and the JFA specification disagree, the JFA specification controls." So in each case below the bylaws are the text that would change; the specification is the measure. Only the standard's text counts, never its Examples.

### S1. A fee in ledger credit "held in escrow" (§10.16, against Terms: Escrow and Terms: Faith)

> "An orchestrator's transport fee for a cross-community exchange is held in escrow with the trade from its start and is released with it." — §10.16

> "The collateral comes from outside the ledger, for example national currency that a payment processor holds." — spec, Terms: Escrow

> "No third party holds anything" — spec, Terms: Faith

§10.16 holds the orchestrator's fee "in escrow", although the prosumer pays it from their home ledger in its own unit. The specification defines escrow as trade without credit, with collateral from outside the ledger, and says that in trade on credit no third party holds anything. A fee paid in ledger credit cannot be escrow in that sense.

- *What the bylaws would need to say:* §10.16 drops "held in escrow": the fee is a spend bound to the spends of the trade, which takes effect only when the witnesses attest delivery and otherwise reverts with them. The same for the operator's fee.
- *Rows:* 65, 106, 107, 108, 109

### S2. Who is a member (§4.6, against Terms: Member)

> "A user of JFA software who has access under §3.2." — §4.6

> "A user of JFA software." — spec, Terms: Member

The specification calls every user a member. The bylaws count only users with access under §3.2. Both texts say that each member belongs to the federation of each layer in which it operates, so who is in a federation, and with it the base of the three-quarters turnout of §6.6(b), depends on which definition is used.

- *What the bylaws would need to say:* The bylaws name users with access under §3.2 differently (for example "Institute members"), or say that §4.6 narrows the specification's term for the purposes of the bylaws. Either way, they say who counts toward a federation's turnout.
- *Doubtful. Best call:* Readable together: §1.7 gives the terms of Article IV their meaning "throughout these bylaws", and membership in the Institute is optional (§3.1). The bylaws should still say so.
- *Rows:* 1, 2, 4, 6, 16, 57, 104

### S3. When credit comes into being (§10.16, against Line 1)

> "Every (mutual) credit is an IOU, created at the moment two members trade" — spec, Line 1

> "if the witnesses do not attest delivery within the delivery commitment of the transport offer" — §10.16

The specification says credit is created at the moment two members trade. The bylaws hold every spend until the witnesses attest delivery, and revert all of them if they do not. If "the moment two members trade" is the moment they agree, the two texts create credit at different times.

- *What the bylaws would need to say:* The bylaws say that a spend takes effect when it is released on attested delivery, and that a spend that reverts creates no credit.
- *Doubtful. Best call:* Readable together if "the moment two members trade" is the release on attested delivery. Terms: Spend and Line 5 already make the two spends of a trade between communities take effect together or not at all.
- *Rows:* 65, 108, 109

### S4. Copies of the record that end (§10.17, against Line 6)

> "Nothing is ever deleted from the record." — spec, Line 6, in plain words

> "Each copy lasts only as long as it is kept" — §10.17

The specification says nothing is ever deleted from the record. The bylaws let each holder's copy end when its storage stops being paid, or when the parties or the operator stop keeping it. In the end only the fact of commitment may remain, not the content.

- *What the bylaws would need to say:* The bylaws say that no holder alters or erases an entry in a copy it keeps, and that a copy ending is not an erasure while other copies or the registry's hashes remain.
- *Doubtful. Best call:* Readable together: Line 6 bars erasing entries, not a holder ceasing to keep a copy, and §10.17 says no single copy is the record. Janus entry 11 took this reading, but the standard's text does not state it.
- *Rows:* 43, 45, 55, 96, 110, 111
- *Janus open question:* entry 11, "Record permanence under paid storage"

### S5. Ratings as evidence in an expulsion (§14.3, against Line 9)

> "Reputation decides whether a prosumer trades on trust or faith, nothing else." — spec, Line 9

> "which decides the expulsion with the records provided, including covenant ratings, by a majority of votes cast for or against." — §14.3

The specification says that reading ratings decides one thing only: whether to trade in escrow or on credit. §14.3 has voters read covenant ratings when they decide an expulsion, so ratings feed a second decision. The bylaws' own §9.10(a) repeats the specification's limit.

- *What the bylaws would need to say:* §14.3 limits the rating records to evidence of the violation, such as −1 ratings and the comments that document a harm, and bars the use of a party's rating counts as a whole.
- *Doubtful. Best call:* Leans toward a conflict: voters judging a party from its rating counts is reputation deciding something besides trust or faith. Only −1 comments used as evidence of a named harm fit Line 9.
- *Rows:* 73, 74

## Checked and not counted as conflicts

These were raised as possible conflicts and set aside after checking. They are listed so that no one needs to raise them again.

- **"The Stack" as the forum for a reopened matter (§2.3 and §6.8, and §4.7).** §6.8 names the forum: the matter "enters the appropriate Federation Channel", which §5.2 defines. "The Stack" names that forum; it is not a second deciding body.
- **The lapse of a member that runs several instances (§3.4, and §6.11).** §6.11 only counts votes. Whether a lapse ends the member's access or only that of the failed instance is a gap inside §3.4 (rows 4 and 5); §5.1, which gives access for each layer in which an instance operates, points to the instance.
- **Who keeps the ratings (§4.5(d) and §8.2, and §8.4).** The Covenant Federation collects and maintains ratings (§4.5(d)), the Covenant API serves them (§8.2), and the office of the Secretary keeps their record available (§8.4); none of these provisions says it alone holds them, and several copies of a record are normal (§10.17). Who grants a read under §9.12 is a gap, not a conflict.
- **Who decides a claim between prosumers (§4.8, and §10.10(a)).** §4.8 describes the role of witnesses in general, and §10.10(a) assigns each kind of claim, as the specification's Witness term does.
- **Markdown proofs and pull requests in any medium (§5.6, and §12.6(a)).** §5.6 has stable knowledge published as markdown proofs; it does not bar other media in pull requests, which can accompany a proof or be cited by it.
- **The annual assembly and the Secretary's filings (§6.2, and §8.4).** The assembly is when the filing happens, and the office of the Secretary is who files. What the assembly may decide is a gap (row 12), not a conflict.
- **Signatures on a replacement list of codes (§6.12, and §6.13).** A dispute exists because a participant does not sign, so the all-signatures rule of §6.12 can never be met in that group; §6.13 is the route for that case and works as its exception.
- **When the Board acts in person (§7.4).** The notice sentence sets the procedure for acting in person, and the last sentence sets when the Board meets in person; both can hold. Whether the thirty days' notice applies during a failure of telecommunications is left open (row 32).
- **The Covenant API and the release of ratings (§9.10(a), and §9.10(e)).** The "compliant" rating data that §9.10(a) has the API publish is data that obeys §9.10(e), and §9.12 makes reading an authorized act, so the API serves another platform only after a release.
- **The total on the rating chart (§9.11, and Line 8).** A total is the sum of the counts at each level, not an average or a score, and anyone can work it out from the counts. Line 8 bars a single score, not a count of ratings.
- **What orchestrators do (§10.1(a) to (c), and the Substrate layer's orchestration tier).** "Orchestrators only carry signed spends to the witnesses for a fee, and they never decide if an exchange occurred" sets carrying against deciding; it is not a full list of their duties. Terms: Orchestrator drops "only" and defines orchestrators more broadly.
- **Operators in good standing at a convening (§10.12(1)).** The right that the first sentence gives to operators "in good standing" gives no orchestrator a power to exclude others, and the second sentence bars exclusion outside Article XIV. §3.4 removes only a lapsed operator's access to the governance channels, and "good standing" is not defined, so whether a lapsed operator may join a convening is open.
- **Operators and orchestrators "witness" the logs (§10.16, and the Record layer's protocol tier).** Terms: Witness says that only witnesses attest delivery. In the protocol tier, "witnessed by" means that the logs are seen and kept, which matches "keep their records" in §10.16. Janus entry 10 took the same reading.
- **An orchestrator's expulsion and the network (§14.4, and Line 11).** Line 11 bars any single host, account or vendor whose removal could stop the network. §14.4 removes one orchestrator's carriage for those it serves while the network runs on, and under §10.1(b) any operator may join or leave an orchestration.
- **Who finds cause for a bar (§14.5(f), and §14.3).** Each office is ordered by its federation: the office of the Vice President by the Governance Federation (§8.3), the office of the President by the Covenant Federation (§8.2), and a standing delegate acts only as its federation directs (§7.3). Read so, the expulsion vote of §14.3 and the petition vote of §14.5 are the two findings of cause. Whether the bylaws mean this, and what act reinstates a member, are gaps (row 74), not conflicts.
- **The Bootstrap Board and the routes reserved to the federations (§18.3, and §17.1, §14.3 and §15.3).** §18.3 lets the Bootstrap Board use the powers that §7.5 withholds, each use being a bootstrap act, and §18.1 gives the Board's members the federations' representation during bootstrap. A bootstrap act thus stands in for the federation route and stays open under §2.3. Which routes it replaces is part of gap G8.

## Questions for each row

For rows 1 to 83, the questions come from the rating of the bylaws, with the checks applied; "The texts give" lists what the bylaws already settle, by section. For rows 84 to 117, the main question is the one the rating rests on, and "The texts give" lists what the rating relied on. Where the JFA specification narrows a row, a note says what it adds. "See also" points to the gaps (G) and conflicts (C inside the bylaws, S with the specification) that touch the row.

### Membership (Article III)

**Row 1 · §3.2(b), §3.2(d), §3.2(e).** Operator or orchestrator accepts the prompt to federate, gets a unique identifier, and gains governance access. *Steps part · actor part · deadline part.*

- *Steps:* What act admits the instance's identifier to the Stack and opens channel access, and is §3.3 compliance, required by §5.1, checked before access opens?
- *Actor:* Who or what checks the identifier and the §5.1 compliance condition before access opens: the software alone, or the Secretary's office that tracks access?
- *Deadline:* How soon after the identifier is generated must access open, and can a prompt declined at setup be accepted later?
- *Also open:* Identifier format and how uniqueness is assured; what triggers the §9.5 recognition entry and what it holds; what happens when an identifier is lost, changed or duplicated; whether the operator is told access has opened.
- *The texts give:* §3.2(b) prompt, acceptance, identifier, transmission; §3.2(d)-(e) access. By cross-reference: §3.1 unlocked feature, backend interfaces; §5.1 Article III compliance; §8.4 Secretary tracks access; §9.5 recognitions recorded; §7.6 no Board gate.
- *The JFA specification adds:* Terms, Member: "A user of JFA software." This is wider than §4.6, which adds "who has access under §3.2". Nothing says how access opens.
- *See also:* G10, C5, S2

**Row 2 · §3.2(c).** Prosumer proves they are party to one record contributed to the governance registry and gains governance access. *Steps part · actor part · deadline part.*

- *Steps:* How does a prosumer prove being party to a registry record that holds only hashes, and what step then opens access?
- *Actor:* Who checks the proof of a record: the operator's platform, the governance platform of §8.6, or the office of the Secretary?
- *Deadline:* What measurable limit makes an operator's join function 'delayed', and does a record of any age still qualify?
- *Also open:* What counts as conducting business and as a contributed record; the form of proof; whether a prosumer's access can lapse, or ends when their operator lapses; what happens when proof is refused.
- *The texts give:* §3.2(c) condition. By cross-reference: §10.2(j) operator's join function, never delayed, and direct access on proof through the §8.6 platform; §3.1 prosumer interfaces; §8.4 Secretary tracks access; §9.5 recognitions recorded.
- *The JFA specification adds:* Terms, Spend: "One signed payment, recorded in one community's ledger." Nothing says how a prosumer proves they are party to a record.
- *See also:* G11, S2

**Row 3 · §3.3(g).** Instance reports its monthly gross revenue to the office of the Treasurer and pays dues of 1%. *Steps part · actor part · deadline part.*

- *Steps:* How is the revenue report submitted and the payment made and receipted, and what step follows a missing or disputed report?
- *Actor:* Who checks the reported revenue, who confirms the payment arrived, and who declares a month unpaid?
- *Deadline:* By what day is each month's report and payment due, and which month's revenue does it cover?
- *Also open:* Definition of gross revenue; which exogenous currency and conversion; payment channel; evidence behind the report; whether a zero-revenue month needs a report; where reports and payments are recorded; whether reported figures are published.
- *The texts give:* §3.3(g) monthly frequency, 1% rate, currency, report to the Treasurer's office. By cross-reference: §8.5 Treasurer accounts for finances; §3.4 immediate lapse on failure; §9.7 Institute funds in exogenous currency.
- *See also:* G5, G12

**Row 4 · §3.3, §3.4.** Standing check against the seven conditions of §3.3; lapse recorded; access to the governance channels removed. *Steps part · actor part · deadline part.*

- *Steps:* How is failure of each condition detected and declared: automatically by the platform, on a member's report, or only by audit?
- *Actor:* Who decides a condition has failed, and who removes channel access: the platform, the Secretary's office, or the Vice President's?
- *Deadline:* How often is each condition checked, and at what moment does a late monthly payment count as ceasing to satisfy?
- *Also open:* Evidence required for each condition; measurable tests for (b) and (f); how §10.7 'persistent failure' fits immediate lapse; notice to the lapsed member; how the member contests; whether a standing suite failure under §9.18 lapses every member.
- *The texts give:* §3.3 conditions; §3.4 immediate lapse and its reach. By cross-reference: §9.5 Secretary records lapses, §8.4 tracks access, §14.2 and §10.11 audits, §10.9 reports, §10.14 self-labelling, §9.18 suite failure.
- *The JFA specification adds:* Lines 1 to 12 give the content of condition §3.3(f), each with a sentence in plain words. Nothing says how a failed condition is found or declared.
- *See also:* G4, G5, G6, C1, C5, C17, S2

**Row 5 · §3.4.** Lapsed member is readmitted by the same recognition path as a new member. *Steps part · actor part · deadline no.*

- *Steps:* Is a lapsed instance prompted again and given a new identifier, or does it keep the old one once the failed condition is cured?
- *Actor:* Who starts readmission, and who confirms the failed §3.3 condition is now met before access returns?
- *Deadline:* Is there a waiting period after lapse, and how soon after cure must access be restored?
- *Also open:* Whether a lapsed member facing a pending §14.3 referral may use this path; whether unpaid dues must be settled; how earlier history attaches to a new identifier; whether the §9.5 entry is a recognition or a readmission.
- *The texts give:* §3.4 readmission sentence. Steps and actors come by cross-reference from the recognition path of §3.2(b)-(e); §9.5 records recognitions; Article XIV (§14.5) covers expelled parties.
- *See also:* G10, C1

### Federation channels (Article V)

**Row 6 · §5.1, §8.6.** Member joins the Federation Channel of each layer in which it operates. *Steps part · actor part · deadline part.*

- *Steps:* What does a member do to join, and how is the layer in which it operates determined and checked?
- *Actor:* Who or what checks that the member operates an instance in that layer in compliance with Article III, and admits it?
- *Deadline:* How soon must channel access open for operators and orchestrators, and what measurable limit makes a prosumer's join function 'delayed'?
- *Also open:* Whether joining is automatic or on request; what 'operates in a layer' means for each class; whether joins are recorded; what the stand-alone access point at ntari.org (§3.1) does and who maintains it.
- *The texts give:* §5.1 member's access right; §8.6 Workspace Administrator maintains the joining backend. By cross-reference: §3.1 interfaces, §4.6 federation belonging, §10.2(j) prosumer join function, never delayed.
- *The JFA specification adds:* Terms, Operator: "Operators are the frontend tier of the Economy & Information layer." Terms, Orchestrator points to the Substrate layer, orchestration tier. This bears on the layers in which a member operates. No act of joining is given.
- *See also:* G14, G16, C5, C6, C9, S2

**Row 7 · §5.2.** Matter spanning two or more layers: the entire Stack is informed and provides input. *Steps part · actor part · deadline part.*

- *Steps:* How is a matter found to span layers, by what means is the whole Stack informed, and how is input collected and used?
- *Actor:* Who decides that a matter spans two or more layers, who gathers the Stack's input, and is informing the Stack a Secretary's notice under §8.4?
- *Deadline:* How long does the Stack have to provide input, and does that period run before or inside the §6.5 ballot window?
- *Also open:* Whether input is advisory or the §6.6(a) vote; whether 'spans two or more layers' equals 'concerning two or more federations'; whether 'entire Stack' includes prosumers and volunteers; whether silence on input blocks the matter; where input is recorded.
- *The texts give:* §5.2 inform-and-input rule. By cross-reference: §6.6(a) decision through delegates, §6.5 notice window, §5.5 delegate casting and recorded abstention, §8.4 Secretary issues notices.
- *See also:* G1, G7, G15, C11

**Row 8 · §5.3.** Orchestrators and operators keep and syndicate append-only records of their proceedings. *Steps part · actor part · deadline no.*

- *Steps:* What counts as a proceeding, what must each record contain, and to whom and by what means is it syndicated?
- *Actor:* Who receives the syndicated records, and who checks they are append-only and within the privacy floor?
- *Deadline:* How soon after a proceeding must its record be syndicated, and for how long must it be kept?
- *Also open:* Record format, which §8.4 leaves to Record RAND; how an annotation correction is made; whether hashes of proceedings go to the registry; who detects records not kept or syndicated before any §14.3 referral.
- *The texts give:* §5.3 duty and its performers. By cross-reference: §2.5 correction by annotation, §2.4 privacy floor, §10.12(6)-(7) convening agenda, record and published lessons, §8.4 Record RAND patterns.
- *See also:* G9, C4

**Row 9 · §5.4.** Board designates or changes the venue in force; a proprietary venue is used only as a named interim with a committed exit. *Steps part · actor part · deadline part.*

- *Steps:* How is a venue change carried out once decided, and what must be filed to name an interim and commit its exit?
- *Actor:* Who moves the channels and records to a new venue, and who tracks a proprietary interim's committed exit?
- *Deadline:* By what date must a proprietary interim be exited, and how much notice do members get before a venue change takes effect?
- *Also open:* What makes a venue proprietary; what a 'committed exit' must contain; how existing records move under §2.5; what happens when the exit is missed; whether a Board majority or every federation must agree, given §7.5.
- *The texts give:* §5.4 Board designates; interim rule. By cross-reference: §6.3 any member puts the matter; §7.5 and §5.5 delegates cast federation decisions; §6.5, §6.6; §7.4 and §8.4 record of Board action.
- *See also:* G1, G4, G7, G8, G9, G14, C11, C14

**Row 10 · §5.5.** Federation decides by simple majority and its delegate casts that decision; the delegate abstains and the abstention is recorded where the federation reaches none. *Steps yes · actor part · deadline part.*

- *Actor:* Who counts the federation's ballot and certifies its decision, or lack of one, to the delegate?
- *Deadline:* By when after the window closes must the delegate cast, and who sets the closing date beyond the one-week minimum?
- *Also open:* Ties; whether the three-quarters quorum counts all members or only ceremony code holders; whether §6.6(a) counts federations or members' votes; whether a miscast delegate vote stands until reopened under §6.8; how the delegate learns the result.
- *The texts give:* §5.5 casting, abstention, record. By cross-reference: §6.3 opening, §6.5 notice window, §6.6(a)-(b) quorum and majority, §6.14 casting and published stamps, §6.9 recall, §8.4 Secretary keeps governance records.
- *See also:* G1, G2, G7, G8, G9, G12, C11, C23

**Row 11 · §5.6.** RAND pull request: submitted, tested and developed, then merged or refused by the federation of scientists. *Steps part · actor part · deadline part.*

- *Steps:* What testing must a pull request pass before a merge query is raised, and what happens to a refused request?
- *Actor:* Who makes up the 'federation of scientists' that votes, who raises the merge query, and who performs the merge?
- *Deadline:* How long does a merge query stay open beyond the one-week minimum, and how soon after the vote is the merge made?
- *Also open:* Whether the electorate is the PR-chain submitters of §6.6(d) or the whole sponsoring federation, and the base of its quorum; whether volunteer submitters without a ceremony code vote; what 'tested' means; what happens to a request no one queries.
- *The texts give:* §5.6 submission, testing, merge or refusal. By cross-reference: §6.6(d) merge query with voting option, §6.6(e) internal majority, §6.5 one-week minimum, §11.1 and §12.6 submitters, §6.8 reopening.
- *See also:* G1, G3, G16, C10

### Assemblies and decisions (Article VI)

**Row 12 · §6.2.** Annual synchronous assembly of the membership to submit official documents to Kentucky and the US federal government. *Steps part · actor part · deadline part.*

- *Steps:* How is the assembly convened and conducted, and what does it do with the documents before they are submitted?
- *Actor:* Who convenes the assembly, who prepares the documents, and who confirms they were filed?
- *Deadline:* By what date each year must the assembly be held and the documents submitted?
- *Also open:* Which documents; whether the assembly votes when voting is asynchronous (§6.4), and with what quorum; its force, since §6.1 denies standard force to think tanks and the like, gives it to personhood ceremonies, and does not name the annual assembly; how members meet at once; the record made; the result if none is held.
- *The texts give:* §6.2 duty and yearly frequency. By cross-reference: §6.5 notice, §7.3 delegates sign yearly documents, §8.4 Secretary issues notices and submits records to the authorities.
- *See also:* G4, G5

**Row 13 · §6.3.** A member puts a matter before a federation to which it belongs. *Steps yes · actor part · deadline part.*

- *Actor:* Who sets the vote's closing time, and who counts the votes and declares the result?
- *Deadline:* How soon after a matter is put must notice be published, and how long may the vote stay open?
- *Also open:* What a matter must state; who rules whether it belongs to that federation or the Institute; the result when fewer than three quarters cast or votes tie; whether its result is a 'query result' filed under §8.3; who is told.
- *The texts give:* §6.3 start and sequence. By cross-reference: §6.5 notice, §6.6(b) quorum and majority, §6.14 casting, §8.4 Secretary issues required notices, §8.3 query results filed.
- *See also:* G1, G2, G3, G8, G9, G12, G14, G15

**Row 14 · §6.5.** Notice of an assembly or ballot is published to the appropriate Federation Channel at least one week before the vote closes. *Steps yes · actor part · deadline part.*

- *Actor:* Who fixes the closing date the week is counted from, and who confirms that valid notice was given?
- *Deadline:* For an assembly with no vote, what is the week counted back from, and how soon after a matter is put must notice issue?
- *Also open:* Whether notice must state the closing time; how the entire Stack is informed and gives input on a multi-layer matter (§5.2); the effect of defective notice outside §6.6(b); whether an annotated correction (§2.5) restarts the week.
- *The texts give:* §6.5 content, place and one-week minimum. By cross-reference: §6.3 trigger and opening on notice, §5.2 appropriate channel, §8.4 Secretary issues required notices, §6.6(b) notice as validity condition.
- *See also:* G1, G4, G5, G14, G15

**Row 15 · §6.6(a).** Institute-level vote on a matter concerning two or more federations, cast through delegates. *Steps part · actor part · deadline part.*

- *Steps:* How does a matter come before the Institute, and where and how do delegates cast once their federations have decided?
- *Actor:* Who puts a matter before the Institute, who rules that it concerns two or more federations, and who declares the result?
- *Deadline:* After the federations' window closes, by when must delegates cast, and when does the Institute vote close?
- *Also open:* Whether the majority is counted by federation or by members' votes carried through delegates; ties; whether a recorded abstention counts toward 'two federations cast'; which federations take part; where the result is recorded and who is told.
- *The texts give:* §6.6(a) validity and majority. By cross-reference: §5.5 delegate casts the federation's decision or abstains, §6.4, §6.5 window, §6.6(b) federation ballot, §5.2.
- *See also:* G1, G2, G7, G15, C11, C14, C23, C24

**Row 16 · §6.6(b).** Ballot within a federation (three quarters of members cast, majority of votes for or against). *Steps yes · actor part · deadline part.*

- *Actor:* Who closes the ballot, checks the three-quarters turnout and declares the result?
- *Deadline:* How long may a ballot stay open, and how soon after a matter is put must notice open it?
- *Also open:* What follows an invalid ballot (rerun or lapse); ties; how the member count behind three quarters is fixed when members hold several accounts (§6.11) and no identities are kept (§2.4); whether a blank vote counts as cast.
- *The texts give:* §6.6(b) majority and three-quarters validity. By cross-reference: §6.3 start and opening on notice, §6.5 notice, §6.14 casting and published stamps, §6.11 one vote, §8.4 Secretary issues notices, §4.6 member.
- *The JFA specification adds:* Economy & Information layer, orchestration tier: "Specialized operator federations that govern themselves through the governance layer's frontend tier." This names where such a federation votes, not who closes, checks or counts its ballot.
- *See also:* G1, G2, G4, G5, G8, G9, G10, G12, G14, C2, C6, C7, S2

**Row 17 · §6.6(c).** Office work: members of a federation and RAND channel pair voluntarily complete work, with logs kept of who completed what. *Steps part · actor part · deadline no.*

- *Steps:* How is office work defined, offered, taken up and checked before it is logged as complete?
- *Actor:* Who defines and offers the work, who confirms it is complete, and who keeps the logs?
- *Deadline:* Do tasks carry due dates, and by when must completed work be logged?
- *Also open:* Which workflows exist for each office; what reference names 'who' in the log under §2.4; where logs are kept and who reads them; whether non-member RAND volunteers may do the work; who does unclaimed work after bootstrap (§18.1).
- *The texts give:* §6.6(c) voluntary completion by the federation and RAND pair, and the log. By cross-reference: Article VIII office duties, §11.1 voluntary RAND, §2.4, §2.5, §18.1 bootstrap tasks.
- *See also:* G6, G10, G16

**Row 18 · §6.6(d).** Query to merge knowledge: the voting option is conveyed to RAND channel members who submitted PRs on the chain, and announced in the sponsoring Federation Channel. *Steps part · actor part · deadline part.*

- *Steps:* After the query is announced, how is the vote held and counted, and how is the PR merged or refused?
- *Actor:* Who may raise a merge query, who votes besides the PR-chain submitters, and who performs the merge?
- *Deadline:* How long does the merge vote stay open, and how soon after it closes must the PR be merged or refused?
- *Also open:* The threshold and quorum, and of which body (§5.6 'federation of scientists' is undefined); how 'the chain of the PR' is traced; how non-member RAND contributors vote without ceremony codes (§6.14); whether §6.6(e)'s internal majority applies.
- *The texts give:* §6.6(d) conveying the voting option and announcing. By cross-reference: §5.6 merged or refused by the federation of scientists, §6.6(e) internal majority, §6.5 notice.
- *See also:* G1, G3, G16, C10

**Row 19 · §6.6(e).** A matter given to a channel or federation rather than the Institute is decided by internal majority with no delegate vote. *Steps yes · actor part · deadline part.*

- *Actor:* Who are the voters when the body is a channel, and who closes the ballot and declares its result?
- *Deadline:* How soon after the matter arrives must the ballot open, and how long may it stay open?
- *Also open:* Whether 'the same internal majority' carries the three-quarters turnout rule of §6.6(b), which §14.5(d) seems not to apply; which matters count as given to a channel; ties; where decisions outside §9.5's list are recorded.
- *The texts give:* §6.6(e) decision rule and no delegate vote. By cross-reference: §6.6(b) internal majority, §6.3 and §6.5 notice, §6.14 casting, §8.4 notices; §14.3 and §14.5 as named examples.
- *See also:* G1, G2, G12, G15, C12

**Row 20 · §6.8.** A member reopens a decided matter by query; ninety-day block on the same member after reaffirmation. *Steps part · actor part · deadline part.*

- *Steps:* Which workflow is the appropriate workflow for each kind of decision, and is a reopened matter decided by the channel it enters (§6.8, §5.2) at the original threshold, or by the body that made the original decision?
- *Actor:* Who declares that the matter was reaffirmed, and who rules that a later query is the same matter from the same member?
- *Deadline:* How long does the Stack have to decide a reopening query, and is the ninety days counted from the vote's close?
- *Also open:* Which workflow is 'appropriate' for each matter; how the block follows one member across several accounts (§2.4, §6.11); what counts as the same matter or 'without change'; whether an invalid ballot reaffirms; whether the challenged decision stays in force.
- *The texts give:* §6.8 query content, entry into the channel, ninety-day block. By cross-reference: §2.3; §5.2 appropriate channel; §6.1, §6.3, §6.5, §6.6 decision on notice; §8.3 Vice President files query results.
- *See also:* G1, G3, G5, G10, G15, C13, C20, C22

**Row 21 · §6.9.** Recall of a delegate by the federation that orders the office. *Steps yes · actor part · deadline part.*

- *Actor:* Who declares the recall carried, and who removes the delegate's authority and access when it takes effect?
- *Deadline:* How long may the recall ballot stay open, and how soon after a recall must the seat be filled (§7.3 says only "at least yearly")?
- *Also open:* How a replacement is chosen and who holds the office meanwhile (no election process is stated); whether the recall enters the registry (§9.5 omits it); who is told; whether a Bootstrap Board seat can be recalled (§18.1, §18.3).
- *The texts give:* §6.9 majority, no cause, immediate effect. By cross-reference: §6.3 any member starts, §6.5 notice, §6.6(b) ballot, §6.14 casting, §5.5 grounds, §7.3 vacancy.
- *See also:* G1, G2, G8, G9, G12

**Row 22 · §6.10.** A procedure is tuned; a single documented harm reopens discussion of procedures. *Steps part · actor part · deadline part.*

- *Steps:* How is a harm documented and filed, and how does a reopened discussion proceed before any amendment ballot?
- *Actor:* Who may document a harm, and who rules that a procedure averages harm or wrongly closed a discussion, making it void?
- *Deadline:* How soon after a documented harm must discussion reopen, and how long must it stay open?
- *Also open:* What counts as a documented harm and where it is recorded; whether a documented harm overrides the ninety-day block of §6.8; whether every tuning takes the full §17.1 route, probation included; what follows when a procedure is void.
- *The texts give:* §6.10 harm rule, Vice President maintains bylaws, Workspace Administrator builds software. By cross-reference: §2.3 and §6.8 reopening by query, §17.1 amendment vote and probation, §6.5 notice, §8.6 deliberation tooling.
- *See also:* G3, G17, C13

**Row 23 · §6.11.** A prosumer who uses several instances chooses one portal to vote through. *Steps yes · actor yes · deadline yes.*

- *Also open:* How voting under more than one secret is detected when stamps cannot be linked to a person (§6.14); the Secretary's investigation of captured votes (§8.4) has no process.
- *The texts give:* §6.11 choice of one portal. By cross-reference: §6.14 one secret one stamp, last vote in the §6.5 window counts; §10.2(j) portal function; §8.4 Secretary investigates.
- *See also:* G10, G14, C17

**Row 24 · §6.12.** Quarterly personhood ceremony: arranging, registration, group assignment, group hash, secrets and public codes, signing the list, notification. *Steps part · actor part · deadline part.*

- *Steps:* How does a participant show a code from the previous ceremony, and how are admitted group lists joined into the ceremony's list?
- *Actor:* Who compiles and admits each signed list and sends the notification: the platform or the Vice President's office?
- *Deadline:* When in the quarter is it held, how far ahead are time and places announced, and when does registration close?
- *Also open:* What happens when a group cannot have more prior code holders than newcomers; when someone neither signs nor disputes; group size and places with too few participants; what the notification says; whether one person may register in several layers.
- *The texts give:* §6.12 all three paragraphs. By cross-reference: §3.2(a), §6.1 formal meeting, §6.13 two groups per place, §6.14 use of the list, §8.6 ceremony tooling, §8.4 governance records.
- *See also:* G4, G5, G6, G8, G9, G14, G16, C3, C4, C7

**Row 25 · §6.12, §18.1.** First ceremony: participants chosen by bootstrap act stand in for previous code holders. *Steps part · actor part · deadline no.*

- *Steps:* How are the chosen participants marked in the platform so groups can be composed, when no identity may be recorded?
- *Actor:* Is the choice made by the whole Bootstrap Board by majority, or by one seat such as the Vice President?
- *Deadline:* When is the first ceremony held, and how long before it must the choosing act be recorded?
- *Also open:* By what criteria stand-ins are chosen and whether they must hold §3.2 access; whether the choice is made per layer and meeting place; the result when stand-ins cannot outnumber newcomers in every group.
- *The texts give:* §6.12 stand-in rule and group composition. By cross-reference: §18.1 bootstrap act recorded in the governance registry, §18.3 Bootstrap Board acts by majority, §18.4, §9.5 and §2.4 for the record.
- *See also:* G8, C25

**Row 26 · §6.13.** Ceremony dispute: mark a dispute, group recount, withdrawal, reviewing group recount, replacement list, record. *Steps yes · actor part · deadline no.*

- *Actor:* Who withholds the code from an unsupported disputer, and who writes the ceremony record: the platform or an office?
- *Deadline:* How long may a dispute and its recounts run, and must they finish before the ceremony ends?
- *Also open:* The result when no reviewing majority signs; the test for a recount that 'does not support' a dispute; whether the group may correct its own list after its recount; who checks that a majority of the reviewing group signed.
- *The texts give:* §6.13 states each act, the performer of most of them, and the reviewing majority. By cross-reference: §6.12 signing rule, §2.4 record by group reference, §8.4 Secretary keeps governance records.
- *See also:* G9, C3, C4

**Row 27 · §6.14.** Casting and counting a vote: proof, ballot stamp, last vote within the window counts, stamps published, anyone recounts. *Steps yes · actor part · deadline part.*

- *Actor:* Who verifies the proofs, publishes the stamps and declares the official count that others may recount?
- *Deadline:* Are stamps published as cast or at close, and is there a period for contesting a recount?
- *Also open:* What follows a recount that differs from the published result; whether each vote's choice is published beside its stamp; what a voter whose vote is rejected is told; whether running tallies show before the close (§6.7).
- *The texts give:* §6.14 proof, stamp, last-vote rule, published stamps, open recount. By cross-reference: §6.5 window, §6.6 majority, §6.11 one vote, §6.12 ceremony list, §8.6 tooling, §6.7 open observation.
- *See also:* G1, G14, C2, C3, C7

**Row 28 · §6.14.** An organization that operates instances chooses the one person through whom it votes. *Steps part · actor part · deadline part.*

- *Steps:* How does the organization name its person to the platform, and how is it held to one person across its instances?
- *Actor:* Who within the organization makes the choice, and who confirms the person votes for it?
- *Deadline:* By when must the organization fix its person for a ballot, and may it change that person while a ballot is open?
- *Also open:* Whether the person keeps a vote of their own, since one secret yields one stamp; what happens if the person leaves or votes against instructions; whether an organization in several layers names one person for each federation.
- *The texts give:* §6.14 organization votes through one person whose stamp the vote carries; code from the latest ceremony; §6.5 window. By cross-reference: §6.4 no delegation, §6.11 one vote per member, §6.12 ceremony.
- *See also:* G2, G10, C2, C7

### Board and delegates (Articles VII and VIII)

**Row 29 · §7.2, §7.3.** Federation selects its delegate and fills a vacancy in its office at least yearly; the five-term limit is tracked. *Steps part · actor part · deadline part.*

- *Steps:* How are candidates put forward and chosen among, and what acts mark acceptance, taking office and the end of a term?
- *Actor:* Who declares a vacancy or the end of a term, and who counts each delegate's terms toward the five-term limit?
- *Deadline:* Within how many days of a vacancy, such as after recall, must the seat be filled, and on what date does a term start?
- *Also open:* §6.6(b) decides measures for or against, not a choice among several candidates; who may stand; whether five terms are consecutive or lifetime; whether the selection enters the §9.5 registry; what happens while a seat stays empty.
- *The texts give:* §7.2 terms of up to one year, five-term cap; §7.3 yearly filling by the federation. By cross-reference: §6.3 any member opens the matter; §6.5, §6.6(b) federation ballot; §6.9 recall; §8.2-§8.6 ordering federation.
- *See also:* G1, G2, G5, G7, G8, G9, G10, G12

**Row 30 · §7.3.** A matter brought before a standing delegate is sent to the federation to decide. *Steps part · actor part · deadline part.*

- *Steps:* How does the delegate put the matter before the federation, and how is the decision returned to whoever brought it?
- *Actor:* Who refers the matter to the federation, the delegate or the party bringing it, and who reports the result back?
- *Deadline:* How soon must the delegate refer the matter, and what happens when an outside deadline falls before the one-week window closes?
- *Also open:* What counts as a matter (every routine signature?); the form and record of 'expressed direction'; whether a delegate may put the matter under §6.3 without belonging to the federation; whether standing directions are allowed.
- *The texts give:* §7.3 federation decides; delegate acts only on expressed direction. By cross-reference: §6.3 putting a matter, §6.5 notice, §6.6(b) majority, §5.5 cast or abstain.
- *See also:* G1, G6, G7, G15

**Row 31 · §7.4.** Board action by written consent under KRS 273.375, recorded under §2.5. *Steps part · actor part · deadline part.*

- *Steps:* How is a proposed action drafted, circulated and signed, and at what point does it count as taken?
- *Actor:* Who drafts and circulates a consent for signature, and who declares the action adopted?
- *Deadline:* How long does a written consent stay open for signatures, and when does the action take effect?
- *Also open:* Number of consents needed after bootstrap (§7.4 gives only quorum; §18.3 gives a majority for the Bootstrap Board); form of signature; whether an abstaining delegate counts toward quorum; who is told.
- *The texts give:* §7.4 written consent, majority quorum, record under §2.5. By cross-reference: §7.5 and §5.5 delegates cast federation decisions or abstain (§6.5 window); §8.4 and §16.2 Secretary keeps records; §18.3 bootstrap majority.
- *See also:* G7, G8, C14

**Row 32 · §7.4.** In-person Board action: thirty days notice and funding authorized through the office of the Treasurer. *Steps part · actor part · deadline yes.*

- *Steps:* How is the need to act in person established, how is funding requested and paid, and how is the meeting itself conducted?
- *Actor:* Who determines that in-person action is required, and who requests the funding the Treasurer's office authorizes?
- *Also open:* Test for 'catastrophic failure' and 'required'; how notice travels when internet and telecommunications have failed; what costs funding covers and its ceiling; meeting place; whether the thirty days can be waived.
- *The texts give:* §7.4 thirty days' notice, Institute funding authorized through the Treasurer's office, in-person only on catastrophic failure, record under §2.5. By cross-reference: §8.4 Secretary issues notices.
- *See also:* G4, G5, G6

**Row 33 · §8.3.** Office of the Vice President files query results with the office of the Secretary. *Steps part · actor part · deadline part.*

- *Steps:* What counts as a query result, in what form is it filed, and what does the Secretary do with results that are not audits?
- *Actor:* Who compiles the result of a ballot query, and who sends the requester's copy: the Vice President's office or the Secretary's?
- *Deadline:* How soon after a query or audit ends must its result be filed, and when is the requester's copy due?
- *Also open:* 'Query' covers reopening, audit, expulsion and merge queries without saying which results are filed; which record §14.2 means when the office of the Secretary "stores each audit in the record", the §9.5 registry or other records; what follows a missed filing.
- *The texts give:* §8.3 names filer and recipient. By cross-reference: §14.2 audit period set at onset, Secretary stores each audit, requester receives a copy; §8.4 Secretary keeps records; §2.4 privacy floor covers queries.
- *See also:* G3, G6, G9, G12

**Row 34 · §8.4.** Office of the Secretary issues the notices the bylaws require, and receives and records the notices of Article XIII. *Steps part · actor part · deadline part.*

- *Steps:* How does an operator's Article XIII notice, addressed to its prosumers and their federation, reach the Secretary's office for recording?
- *Actor:* Does the Secretary's office publish each ballot notice once a member puts a matter under §6.3, and who confirms a notice was validly given?
- *Deadline:* How soon after a matter is put must its notice issue, and how soon must a received Article XIII notice be recorded?
- *Also open:* No list of which notices the Secretary's office issues (ballot, ceremony, in-person Board, lapse?); contents of the Article XIII registry entry under the §2.4 floor; proof of the time a notice was published.
- *The texts give:* §8.4 issue, receive, record. By cross-reference: §6.3 and §6.5 ballot notice trigger, content, place, one-week minimum; §13.2 thirty-day notice; §13.1(2) citation; §9.5 registry entry; §13.3 challenge by audit; §10.8 no pre-clearance; §7.4.
- *See also:* G4, G6

**Row 35 · §8.4, §10.2(j), §6.11.** Office of the Secretary investigates the capture of prosumer votes. *Steps no · actor part · deadline no.*

- *Steps:* What acts make up an investigation, from complaint through evidence gathering to a finding, and how does it lead to a §14.3 referral?
- *Actor:* Who may report vote capture to the Secretary, and who decides the finding before any referral under §14.3?
- *Deadline:* Within how many days must an investigation start and finish, and must it finish before the affected ballot closes?
- *Also open:* What 'capture' means; what evidence may be used when §6.14 forbids linking a stamp to a person; whether a tainted ballot stands; where findings are recorded; who is told; overlap with Vice President audits.
- *The texts give:* §8.4 names the Secretary's office as investigator. By cross-reference: §10.2(j) bars an operator from casting or directing prosumers' votes, and §6.11 makes voting under more than one secret, making accounts to multiply votes, or selling or lending a secret grounds for referral under §14.3.
- *See also:* G4, G6, G10, G17, C15, C17

**Row 36 · §8.4.** Office of the Secretary submits records to the authorities of §1.2 where required. *Steps part · actor part · deadline part.*

- *Steps:* Which records go to which authority, and in what order are they prepared, signed, put to the annual assembly and sent?
- *Actor:* Who decides a submission is required, who prepares and approves it, and which delegate signs each document?
- *Deadline:* By what date each year is each submission due, and how far ahead must signatures and the assembly be completed?
- *Also open:* 'Where required' is not defined in the text; what the synchronous annual assembly of §6.2 decides and its quorum; whether the membership (§6.2) or the Secretary's office (§8.4) submits; what follows a missed filing; privacy of submitted records.
- *The texts give:* §8.4 submission duty. By cross-reference: §6.2 yearly assembly to submit official documents, §6.5 assembly notice, §7.3 delegates sign reports yearly, §16.2 books and records, §8.5 Treasurer's reports, §16.1 fiscal year.
- *See also:* G5, G6, G7, G12

**Row 37 · §8.5.** Office of the Treasurer submits reports to the office of the Secretary. *Steps no · actor part · deadline no.*

- *Steps:* What reports are prepared, how are they submitted, and what does the Secretary's office do on receiving one?
- *Actor:* Who reviews or accepts a report after the Secretary's office receives it, and can anyone else request one?
- *Deadline:* How often are reports due, what period does each cover, and by what date?
- *Also open:* Report contents (finances, dues received, guidelines); format; whether reports enter the books of §16.2, which members may inspect, or the registry; what follows a late or missing report.
- *The texts give:* §8.5 names sender and recipient only. By cross-reference: §8.4 and §16.2 Secretary keeps books and records.
- *See also:* G6, G9, G12

**Row 38 · §8.5, §11.6(a).** Treasurer develops guidelines; the Economy & Information Federation adopts them before they bind. *Steps part · actor part · deadline part.*

- *Steps:* Is adoption a separate ballot from the RAND merge of the guideline text, and how are later changes to guidelines re-adopted?
- *Actor:* Who puts a developed guideline before the federation, and who counts the ballot and declares the guideline adopted?
- *Deadline:* How long does the adoption ballot stay open beyond the one-week minimum, and who sets its closing date?
- *Also open:* What prompts a guideline; whether §8.5 exchange and mutual-credit guidelines follow the same §6.6(b) vote as §11.6(a) governance guidelines; where adopted guidelines are published; who tells those bound; what happens to a rejected draft.
- *The texts give:* §8.5 Treasurer's office develops, federation adopts; §11.6(a) adoption under §6.6(b). By cross-reference: §6.3 any member may put the matter, §6.5 one-week minimum, §8.4 notices, §5.6 RAND.
- *The JFA specification adds:* Economy & Information layer, protocol tier: "Guidelines for specialized federation governance issued by a designated authority of the governance layer, protocol tier." Terms, Specialized federation: "The office of the Treasurer develops these guidelines, and they bind only after the Economy & Information Federation adopts them." No ballot step, counter or time.
- *See also:* G1, G2, G6, G8, G9, G12

**Row 39 · §4.6, §11.6.** A specialized federation forms under the Economy & Information Federation. *Steps no · actor part · deadline no.*

- *Steps:* What acts form a specialized federation: who applies, what is submitted, and what marks it as formed?
- *Actor:* Who may start a specialized federation, and who confirms it has formed: the Treasurer's office or the Economy & Information Federation?
- *Deadline:* Is there any time limit for the Treasurer's guidance or for recognizing a proposed specialized federation?
- *Also open:* Minimum membership; whether it gets a channel, RAND, delegate or vote; whether formation is recorded in the registry; what governs before any guidelines are adopted; how it relates to category protocols; how it dissolves.
- *The texts give:* §4.6 formation under the Economy & Information Federation with the Treasurer's guidance. By cross-reference: §11.6(a) and §8.5 guidelines and their adoption; §4.5 protocols emerging from Economy & Information.
- *The JFA specification adds:* Terms, Specialized federation: "A federation of operators who share the same kind of market and the same protocol". "Specialized federations form under the Economy & Information Federation, and they govern themselves through the governance layer's frontend tier." No act of forming, no one who starts it, and no time.
- *See also:* C24

### Stewardship (Article IX)

**Row 40 · §9.2, §8.3, §8.4.** Amendment of the JFA specification: reasons recorded and merged in Governance RAND, brought by the Governance Federation, majority in each federation, conformance suite passes, merge. *Steps part · actor part · deadline part.*

- *Steps:* How does the Governance Federation send an amendment forward, when is the suite run relative to the ballots, and where does §17.1's six-month probation fall?
- *Actor:* Who runs the conformance suite against the amended text, and who confirms the pass before the office of the Secretary merges?
- *Deadline:* How long may the ballots stay open, and how soon after the vote must the suite be run and the Secretary merge?
- *Also open:* Which federations count as 'each federation' (specialized and Volunteer ones too?); whether ballots run together and passed ones stand while one federation re-votes; where the suite result is recorded; what 'RAND verification' requires.
- *The texts give:* §9.2 order and conditions; §8.3 reasons; §8.4 merge; by cross-reference §17.1 full text and probation, §6.5 notice, §6.6(b) majority and turnout, §9.5 registry entry, §11.3(b) drafting.
- *See also:* G1, G2, G8, G12, C7, C16, C24

**Row 41 · §9.3.** An open question enters the open-questions document from a query and stays visible; any member raises staleness as business. *Steps part · actor part · deadline part.*

- *Steps:* How does a query become an entry, how is a question marked solved, and what must the federation decide once staleness is raised?
- *Actor:* Which office keeps the document and enters each question, and who decides that a question is solved?
- *Deadline:* After how long without change is the document stale, and how soon must a query's question be entered?
- *Also open:* Which queries generate a question; what test makes the document stale; what remedy follows a staleness finding; how entries are closed or corrected under §2.5; who is told.
- *The texts give:* §9.3 duty, visibility and the right to raise staleness; by cross-reference §6.3, §6.5, §6.6(b) for business raised in the Governance Federation Channel; §9.18 adds suite failures.
- *See also:* G3, C9

**Row 42 · §9.4.** A contribution is accepted only under terms consistent with the licensing floor; no agreement is signed that would let a party close what is open. *Steps no · actor part · deadline no.*

- *Steps:* What acts check a contribution's terms before acceptance, and what review does an agreement pass before anyone signs it?
- *Actor:* Which office checks a contribution's terms, who reviews an agreement, and which delegate signs it for the Institute under §7.1 and §7.3?
- *Deadline:* Within how long must a contribution's terms be checked and the contributor told whether it is accepted?
- *Also open:* What evidence shows a contribution's terms are consistent with AGPL-3.0-only; what record of acceptance or refusal is made; how an agreement is tested before signature; what follows if a non-conforming contribution or agreement gets through.
- *The texts give:* §9.4 names only 'the Institute' as the party that accepts and signs; no office, step or time limit. By cross-reference §7.1 and §7.3: delegates act for the Institute.
- *The JFA specification adds:* License: "The specification is licensed under AGPL-3.0-only." §9.4 names only JFA software. Nothing says who checks the terms of a contribution.

**Row 43 · §9.5, §2.5.** An entry is made in the governance registry for each listed governance act; correction is by annotation only. *Steps part · actor part · deadline no.*

- *Steps:* How do lapses, readmissions and re-entries reach the Secretary, and what acts request, approve and write a correcting annotation?
- *Actor:* Who detects and reports a lapse, who checks an entry before it is appended, and who may request an annotation?
- *Deadline:* Within how long after an act must its entry be made, and within how long must a requested correction be annotated?
- *Also open:* What fields each kind of entry carries beyond §2.4's hashes, types, timestamps and references; what proof of the act is required; how an annotation points to the entry it corrects; what 're-entries' are; who is notified.
- *The texts give:* §9.5 and §8.4 the Secretary maintains and records; §2.5 annotation only; by cross-reference §8.3 (query results filed with the Secretary), §3.3(d) hashes, §2.4 content floor, §14.3, §18.1.
- *See also:* G3, G6, G9, C4, S4

**Row 44 · §9.6, §9.13, §9.14, §9.15.** The Institute recognizes a claim of conformance. *Steps part · actor part · deadline no.*

- *Steps:* How is a claim submitted, how are its cited tests checked against the registry, and how is recognition issued, recorded or withdrawn?
- *Actor:* Who may make a claim, and which office recognizes it for the Institute and confirms the cited tests exist?
- *Deadline:* Within how long is a claim decided, how long does recognition last, and how often must the suite be re-run?
- *Also open:* Whether every invariant must be bound and passing or only those cited; where recognition is recorded and who is told; what a self-attested claim may be used for; whether recognition checks the twelve lines or only §14.2 audits do.
- *The texts give:* §9.6 and §9.13 decision rule (tests cite registry identifiers); §9.14 when each binding is complete; §9.15 suite reporting and published counts; §9.17, §9.18 by cross-reference.
- *See also:* G9

**Row 45 · §9.10(b).** A minus-one rating is given with a justifying comment of five hundred words or fewer; the text is verified against its hash. *Steps part · actor part · deadline no.*

- *Steps:* Is a §14.2 audit the only occasion on which the comment text is produced for checking, and how is it handed over?
- *Actor:* Who checks the text against its hash (the Vice President's office in a §14.2 audit, an adjudicator, or both), and who may demand it?
- *Deadline:* Within how long after an exchange may a −1 with its comment be given?
- *Also open:* Which hash function; how five hundred words are counted across languages; whether the rated party may read the text; what happens to the −1 if the text is lost (§10.17 sets no retention duty) or fails the hash.
- *The texts give:* §9.10(b) comment rule, refusal, hash to shared record, text kept by rater; §9.10 opening (implementation refuses); by cross-reference §2.4, §14.2 audit compares registry with prosumer records, §10.17 retention.
- *See also:* G11, S4

**Row 46 · §9.10(c).** Both parties rate each other; the rated party answers a claim; a dismissal is recorded as a visible annotation. *Steps part · actor part · deadline part.*

- *Steps:* How is the rated party told of a claim, how do they answer, and what acts lead from answer to dismissal annotation?
- *Actor:* Is a dismissal decided by the §10.10 adjudicator, and does the Secretary's office, which documents disputes (§8.4), write the visible annotation?
- *Deadline:* How long after an exchange may each party rate, and how long does the rated party have to answer a claim?
- *Also open:* Whether an exchange closes if one party never rates; the grounds for dismissal; what the annotation says and where it shows beside the §9.11 chart; what silence by the rated party means; who is told the outcome.
- *The texts give:* §9.10(c) mutual rating, answer right, annotation; by cross-reference §10.10 claim function and adjudicators, §10.15 majority, §10.6 dispute window, §8.2 filing means, §8.4 disputes documented, §9.11 tally, §2.5.

**Row 47 · §9.10(e).** A prosumer releases their ratings record to another platform. *Steps no · actor part · deadline no.*

- *Steps:* How does a prosumer release the record, how is it carried to the other platform, and how does that platform check it?
- *Actor:* Who sends the record once released (operator, orchestrator or Covenant API), and who at the receiving platform confirms it is genuine?
- *Deadline:* How soon after release must the record be delivered, and does a release lapse or cover later ratings?
- *Also open:* Whether release is whole-record or selective and can be withdrawn; what the released record contains; how it is proven against registry hashes; what record of the release is kept; whether the prosumer's §10.17 copy serves if the source refuses.
- *The texts give:* §9.10(e) names the prosumer as releaser; nothing else. By cross-reference §9.10(d), §9.11 typing and display; §4.5(d), §9.10(a) Covenant API serves ratings; §10.17, §14.4 records survive a frontend.
- *The JFA specification adds:* Line 4, in plain words: "Only records of trades and ratings go to other communities." Covenant layer, orchestration tier: "An API serving compliant assessments and reputation records." Nothing on how a record is released, carried or checked.
- *See also:* G11

**Row 48 · §9.12, §8.4.** A reader is authorized to review accumulated rating records, separately from submitting ratings. *Steps no · actor part · deadline no.*

- *Steps:* How does a reader ask for read authorization, how is it granted or refused, and how is it later withdrawn?
- *Actor:* Who grants and withdraws read authorization: the office of the Secretary, the President's Covenant API, or the operator?
- *Deadline:* How long does a read authorization last, and within how long must a request be granted or refused?
- *Also open:* How a reader proves they are planning or reflecting on a transaction (§4.5(d), §9.10(a) 'appropriate users'); what log of reads is kept; whether the rated party is told; how the Secretary's record relates to the President's Covenant API.
- *The texts give:* §9.12 separate capabilities, fail closed; §8.4 office of the Secretary keeps the §9.10(a) record available to authorized readers; by cross-reference §9.10(a), §4.5(d) say whom the data serves.
- *The JFA specification adds:* Terms, Hybrid: "a seller who reads a buyer's ratings can ask for escrow (trust) or accept credit (faith)". Covenant layer, frontend tier: "The interfaces where the API is served." So the reader is the other side of a trade. Nothing on granting or withdrawing read authorization.
- *See also:* G6

**Row 49 · §9.16.** An invariant is added to, retired from, or altered in the registry, with lineage recorded. *Steps part · actor part · deadline part.*

- *Steps:* At what point is a new identifier issued and lineage written, and when is the suite run against the changed registry?
- *Actor:* Who issues a new identifier (Governance RAND at drafting or the Secretary at merge), and who runs the suite and confirms it passes?
- *Deadline:* How long may the ballots stay open, and how soon after adoption must the registry change be merged?
- *Also open:* The identifier format and how reuse is prevented; what a lineage record contains; what happens to claims and bindings that cite a retired identifier; whether passed ballots stand while one federation re-votes.
- *The texts give:* §9.16 sends the change to §9.2 and states the identifier and lineage rules; all steps, actors and timing come by cross-reference from §9.2, §8.3, §8.4, §17.1, §6.5, §6.6(b), §11.3(b).
- *See also:* G1, G2, G8, G12, C16, C24

**Row 50 · §9.17.** A member proposes a repair to the conformance suite; it is made in the open with no ballot. *Steps part · actor part · deadline no.*

- *Steps:* After a repair is proposed, what acts check that no identifier, anchor or binding changed, apply it, and re-run the suite?
- *Actor:* With no ballot, who decides a proposed repair is ordinary maintenance, and who applies it to the suite?
- *Deadline:* How long must a proposed repair stay open to view before it is applied, and how soon must someone act on it?
- *Also open:* Whether a repair is held while a member contests its classification under §6.3; whether an outside reproduction of the run is required before acceptance; what the repair's public record must show beyond §6.6(c)'s work log; who is told.
- *The texts give:* §9.17 any member proposes; made in the open in the Governance Federation Channel, no ballot; by cross-reference §6.6(c) members do the work, logged; §8.4 Secretary keeps the suite whole.
- *See also:* C9

**Row 51 · §9.18.** A failing suite is entered as business and stands until resolved by repair or amendment. *Steps part · actor part · deadline part.*

- *Steps:* How is it chosen between the open-questions document and a RAND channel, between repair and amendment, and what act closes the failure?
- *Actor:* Who enters the failure, who applies the pause on recognition, and who confirms the failure is resolved?
- *Deadline:* How soon after a failing run must the failure be entered, and is there any limit on how long it may stand?
- *Also open:* Who confirms a failing run is reproducible (§9.17) before entry; whether the pause starts at the run or the entry; how touched invariants are identified; whether affected members lapse at once under §3.4; who is told.
- *The texts give:* §9.18 entry, standing business, two ways to resolve, pause on recognition; by cross-reference §9.3, §9.17 (anyone runs, repair), §9.2 with §6.5 (amendment path), §6.3.
- *See also:* C9

### Member duties (Article X)

**Row 52 · §10.1(b), §10.12(1).** An operator joins or leaves a regional or cultural orchestration or a convening. *Steps no · actor part · deadline no.*

- *Steps:* What acts make up joining or leaving: a request, an acceptance, a technical link, a notice to the orchestrator?
- *Actor:* Who confirms a join or a leave, and who checks that the operator is in good standing?
- *Deadline:* When does a join or a leave take effect, and is any notice period owed?
- *Also open:* 'Good standing' is undefined, and §10.1(b) drops it for orchestrations ('any operator'). No record of a join or leave is named, nor who is told. Carries in progress when an operator leaves are not covered.
- *The texts give:* §10.1(b) and §10.12(1) state the right and name the operator; §10.12(1) limits exclusion to Article XIV. Cross-reference: §10.2(b) duty to link when able.

**Row 53 · §10.1(c), §10.12(6), §10.12(7).** An orchestrator convenes operators: agenda published before, record kept, lessons published in the RAND channels. *Steps part · actor part · deadline part.*

- *Steps:* How is a convening called and announced to operators, and where is the agenda published?
- *Actor:* Who writes and publishes the agenda, and who writes the lessons and submits them to the RAND channels?
- *Deadline:* How long before the meeting must the agenda appear, and by when must the lessons be published?
- *Also open:* Which RAND channel receives the lessons, and whether they need a merge. What the record must hold. How often an orchestrator must convene. Who may put items on the agenda.
- *The texts give:* §10.1(c) orchestrator convenes; §10.12(6) agenda before, record; §10.12(7) lessons. Cross-references: §5.3 who keeps and syndicates records; §5.6 publication by pull request; §10.11 audit.
- *See also:* G9

**Row 54 · §10.2(d), §10.10(a).** An operator adjudicates a covenant breach between prosumers and executes the remedy. *Steps part · actor yes · deadline part.*

- *Steps:* What happens between filing and remedy: notice to the other prosumer, answer, evidence, decision, and how a remedy is carried out?
- *Deadline:* Within how long must the operator decide the claim and execute the remedy?
- *Also open:* No list or limit of remedies. No evidence rule or standard of proof. No rule for an operator with an interest. No review beyond the §9.10(c) answer path. Where the decision is recorded is not said.
- *The texts give:* §10.10 claimant calls the LBTAS API function; §10.10(a), §10.2(d) operator adjudicates and executes. Cross-references: §10.6 window source; §8.4 Secretary documents disputes; §10.5 rating.
- *See also:* G13, G17

**Row 55 · §10.2(e).** An operator annotates a default on the record by kind: deceased, departed, adjudicated or unknown. *Steps no · actor part · deadline no.*

- *Steps:* What makes an unpaid balance a default, and how is its kind established before the annotation?
- *Actor:* Who decides that a default has occurred and which kind applies, and on whose report?
- *Deadline:* After how long unpaid is a balance a default, and how soon must it be annotated?
- *Also open:* No evidence rule for 'deceased' or 'departed' under the §2.4 privacy floor. Which record carries the annotation is not named: ledger, registry or both. The 'recent rolling window' of the default rate has no length.
- *The texts give:* §10.2(e) names the operator, the four kinds and the bar on erasing. Cross-references: §2.5 correction by annotation; §10.11 and §14.2 Vice President audits the duty.
- *See also:* G5, S4

**Row 56 · §10.2(g).** An operator discloses custody of prosumer funds or collateral in its published rules. *Steps no · actor yes · deadline no.*

- *Steps:* When is the disclosure first published, and what steps update it when a custodian, processor or term changes?
- *Deadline:* Must the disclosure be published before funds are first held, and how soon after a change must it be updated?
- *Also open:* Where and how 'published rules' are published is nowhere defined. No rule for telling prosumers of a change. What an operator discloses when it holds the funds itself, with no third party, is not stated.
- *The texts give:* §10.2(g) names the operator, the place and the content of the disclosure, and the consequence. Cross-references: §10.11 and §14.2 audit; §10.7; §14.3 referral; §13.1.
- *See also:* G13

**Row 57 · §10.2(j), §8.6.** A prosumer whose operator withholds the governance function joins and votes directly through the governance platform on proof of a record. *Steps part · actor part · deadline part.*

- *Steps:* How does the prosumer present the proof, how is it checked, and must the withholding itself be shown first?
- *Actor:* Who checks the proof of a record and decides that the operator withheld, delayed or degraded the function?
- *Deadline:* Within how long must the proof be checked and direct access opened, given a ballot may close in one week?
- *Also open:* What counts as proof when the record carries no identities (§2.4). What counts as 'delays or degrades'. Whether the operator is told or heard. Whether direct access ends when the function returns.
- *The texts give:* §10.2(j) trigger, route and proof; §3.2(c) record; §8.6 platform. Cross-references: §8.4 Secretary tracks access, investigates capture; §6.5, §6.12, §6.14 voting window and quarterly ceremony; §14.3 referral.
- *See also:* G11, G14, S2

**Row 58 · §10.5, §8.2.** The users involved rate an adjudicator on covenant conduct. *Steps part · actor part · deadline no.*

- *Steps:* What opens the rating after an adjudication, and how are the users involved asked to rate?
- *Actor:* Which users count as 'involved', and who handles the adjudicator's answer to a rating?
- *Deadline:* When does the rating open, and how long after the adjudication may the users rate?
- *Also open:* Whether an operator, a federation or 'the covenant' acting as adjudicator is rated the same way as a witness. Whether the adjudicator rates the users back. What a poor rating leads to for an adjudicator.
- *The texts give:* §10.5 names the raters; §8.2 President provides the means. Cross-references: §9.9 scale; §9.10(b)–(d) comment rule, answer path, 'adjudication conduct' relation; §9.11 chart; §4.8.
- *See also:* C8

**Row 59 · §10.7.** Persistent failure of duties moves from a covenant matter to a membership matter or a referral. *Steps part · actor part · deadline part.*

- *Steps:* What act marks a failure as persistent and moves it from the covenant stage to lapse or referral?
- *Actor:* Who decides that a failure is persistent, and who declares that a §3.3 condition is lost?
- *Deadline:* Over what period or how many failures is a failure persistent, and how long must the covenant stage run first?
- *Also open:* What handling 'a covenant matter first' requires: a −1 rating, a §10.10 claim, or both. No notice to the member and no cure period before the membership stage.
- *The texts give:* §10.7 gives the order and the two exits. Cross-references: §3.4 immediate lapse; §14.3 referral, vote and annotation; §6.5 notice; §9.5 registry; §10.11 and §14.2 audit.
- *See also:* G4, G5, G17, C1, C17

**Row 60 · §10.9, §14.2.** A member reports an apparent copyleft violation; the Vice President audits; the Institute asks for compliance and offers help; legal action is the last resort. *Steps part · actor part · deadline part.*

- *Steps:* What steps lead from the audit result to the request to comply, and from a refusal to legal action?
- *Actor:* Which office asks the party to comply and offers help, and who decides to take legal action?
- *Deadline:* How long does the party have to comply after being asked, and when may legal action begin?
- *Also open:* What a report must contain. Whether the party is told of the audit and may answer. No rule for finding that a violation is shown. What 'help' covers. No limit on the audit period the Vice President sets.
- *The texts give:* §10.9 report, audit, request to comply, help, last resort; §14.2 audit period, Secretary stores, requester's copy. Cross-references: §3.3(e) and §3.4 lapse; §1.2 the Principles.
- *See also:* G3, G4, G6, G17

**Row 61 · §10.10, §8.2, §8.4.** A party files a claim of covenant breach through the LBTAS API; the claim goes to the adjudicator set by who brings it and against whom. *Steps part · actor part · deadline part.*

- *Steps:* What must a claim contain, and where does it go for pairs the table omits or sends to no named body?
- *Actor:* Who adjudicates where the table says 'the covenant', 'portability and covenant', 'these bylaws' or 'vote', and for unlisted pairs?
- *Deadline:* Within how long must the adjudicator take up and decide a claim, and what window applies off an operator's platform?
- *Also open:* Whether a −1 rating must come first. No evidence rule. No notice to the party claimed against. What the Secretary's record of a dispute holds under §2.4. No path if the adjudicator is silent. No appeal.
- *The texts give:* §10.10 filing call and routing table (a)–(e); §8.2 President provides the means; §8.4 Secretary documents disputes. Cross-references: §10.6 window source; §10.15 witness majority; §10.14.
- *See also:* G13, G15, G16, G17

**Row 62 · §10.10.** A crime is reported immediately to local authorities by the legal representation of the operator or orchestrator that identifies it. *Steps part · actor part · deadline yes.*

- *Steps:* How does the matter pass from the operator or orchestrator to its counsel, and what record shows the report was made?
- *Actor:* Who reports for an operator that has no counsel under §10.2(k), or when a prosumer or witness identifies the crime?
- *Also open:* What 'identifies' means: suspicion or knowledge. Which authority is 'relevant' when an exchange crosses territories. What record content may be handed over under §2.4. Whether the Institute or a federation is told.
- *The texts give:* §10.10 names the trigger, the reporter, the recipient, 'immediately' and the §14.3 consequence. Cross-references: §10.1(f), §10.2(k) counsel; §14.3 referral and vote; §14.6 Secretary may appeal to authorities.
- *See also:* G5, C18

**Row 63 · §10.14.** A witness discloses an interest and stands aside; a platform with fewer than two independent witnesses labels itself unfederated. *Steps part · actor part · deadline part.*

- *Steps:* To whom and how is the interest disclosed, and is a replacement witness drawn when one stands aside?
- *Actor:* Who decides whether a disclosed interest conflicts, and who checks that a witness is independent?
- *Deadline:* How soon must a replacement be drawn, and how soon must the unfederated label go up or come down?
- *Also open:* What counts as an interest and when it 'conflicts'. Where the disclosure is recorded. Where the unfederated label shows and who is told. Whether matters in progress continue with one witness.
- *The texts give:* §10.14 disclosure before acting, standing aside, the label, the independence test and the market's draw. Cross-references: §3.3(c); §3.4 immediate lapse; §9.5 registry records lapses.
- *The JFA specification adds:* Terms, Witness: "Witnesses are drawn from a pool of users who sign up to provide witnessing service." Nothing on disclosure, standing aside or a replacement.
- *See also:* G16, C19

**Row 64 · §10.15.** Witnesses adjudicating decide by majority; on a split a third witness is drawn and joins. *Steps part · actor part · deadline part.*

- *Steps:* How do the witnesses receive the case, cast their decisions and issue the result?
- *Actor:* Who tells the market that the bench has split, and who pays the market for the third witness?
- *Deadline:* Does the §10.6 dispute window bound the witnesses' decision, and how soon after a split is the third witness drawn?
- *Also open:* What counts as a split when one witness is silent or stands aside under §10.14. What evidence the witnesses see. Where the decision is recorded and who is told. Who carries out a remedy against an operator.
- *The texts give:* §10.15 majority rule, third witness on a split. Cross-references: §10.14 market draw seeded from the registry; §10.10 claimant starts, which witnesses sit; §10.6 dispute window source.
- *See also:* G13, G16, G17

**Row 65 · §10.16.** Witnesses attest delivery within the delivery commitment; release or reversion follows. *Steps part · actor part · deadline yes.*

- *Steps:* How do the witnesses learn that delivery happened, and how do they submit their attestation?
- *Actor:* Who carries out the release or the reversion once the witnesses attest or the commitment lapses?
- *Also open:* Whether one or both witnesses must attest, and what follows if they differ. What proof of delivery they need. Whether a §10.10 claim stops the clock. What record of the attestation is made.
- *The texts give:* §10.16 escrow from the start, who pays each fee, witnesses alone attest, the source of the delivery commitment, joint release or full reversion. Cross-references: §10.2(g), §13.1 custody.
- *The JFA specification adds:* Terms, Orchestrator: orchestrators "carry signed spends to the witnesses for a fee". Terms, Escrow: "a third party holds the payment until the witnesses attest delivery". Terms, Spend: the two spends of a trade between communities are "bound by the public chain so that both take effect or neither does". Nothing on how the witnesses learn of delivery, or whether both must attest.
- *See also:* G13, G16, G17, S1, S3

**Row 66 · §10.1(f), §10.2(k).** An orchestrator or operator maintains legal counsel (doubtful). *Steps no · actor yes · deadline no.*

- *Steps:* How does an orchestrator or operator engage counsel and show, on the platform, that counsel is in place?
- *Deadline:* By when must counsel be in place, and how long may an orchestrator or operator go without counsel?
- *Also open:* What 'maintain' requires: a retainer, a named lawyer, which jurisdictions. What evidence shows it and where it is recorded. An operator within one nation has no counsel duty, yet §10.10 relies on its legal representation.
- *The texts give:* §10.1(f) and §10.2(k) name the duty-holder and the condition. Cross-references: §10.11, §8.3 and §14.2 Vice President audits Article X duties; §10.10 counsel reports crimes.
- *See also:* C18

**Row 67 · §10.6.** An operator sets the default dispute window in its published platform rules (doubtful). *Steps no · actor yes · deadline no.*

- *Steps:* How does an operator write, publish and change the default window in its platform rules?
- *Deadline:* Is there a shortest or longest allowed window, and how much notice must a change of window have?
- *Also open:* What 'silent' means. What applies when the operator's rules are silent too. From what event the window runs. Where 'published platform rules' are published. Whether a change reaches disputes already open.
- *The texts give:* §10.6 gives the order of sources and names the operator's published platform rules. Cross-reference: §10.11 and §8.3 Vice President audits Article X duties. Nothing says how rules are published.
- *See also:* G13

### Tools, credit and discipline (Articles XII to XIV)

**Row 68a · §12.1.** Someone submits a prosumer tool to the tools repository. *Steps no · actor part · deadline no.*

- *Steps:* How is a tool submitted, reviewed, accepted or refused, and then offered on frontends?
- *Actor:* Who keeps the tools repository ('the federation' of §12.2(e)?), and who reviews a submission and decides whether it is accepted?
- *Deadline:* Within how long must a submitted tool be reviewed and the submitter told the result?
- *Also open:* Acceptance criteria and tests; whether §5.6 pull-request rules govern the tools repository; how operators, who supply tools under §12.2(a), take an accepted tool onto frontends; what the heading's 'commission' means; what record is kept and who is told.
- *The texts give:* §12.1 names the Volunteer Federation and 'anyone who submits' as developers. By cross-reference §12.2(a) and §10.13 operators supply tools; §12.2(e) 'the federation' maintains modules; §9.4 licensing floor.
- *See also:* G16

**Row 68b · §12.6.** An operator submits an education PR through a frontend; the frontend presents PRs and invites contributions. *Steps part · actor part · deadline part.*

- *Steps:* What starts a query to merge or refuse a presented PR, and what does the scroll show once a PR is merged or refused?
- *Actor:* Who is invited to contribute (prosumers too?), and do only PR submitters on the chain (§6.6(d)) vote to merge, or also the sponsoring federation?
- *Deadline:* How soon must a submitted PR appear in the scroll, and how long may a merge vote stay open beyond §6.5's one-week notice?
- *Also open:* Whether prosumers may submit as §11.1 suggests; which RAND repositories each frontend reaches; how the scroll is ordered; whether media are screened before display; how 'all media formats' fits §5.6's markdown proofs; how §2.4 applies to submitted media.
- *The texts give:* §12.6 operators submit, frontend presents in a scroll and invites; by cross-reference §5.6 (open until merged or refused), §6.6(d) (merge queries, voting option), §6.5 (ballot notice), §11.1.
- *See also:* G3, G16, C10

**Row 69 · §13.1, §10.2(f).** An operator switches a deployment from escrow to hybrid or full mutual credit: capacity, published authorizations or finding, prosumer ratification vote. *Steps part · actor part · deadline yes.*

- *Steps:* What act shows the operator has built capacity, how is the in-instance vote opened and counted, and what act opens the gate?
- *Actor:* Who makes the no-authorization finding, who runs and counts the in-instance vote, and what in 'the architecture itself' (§10.8) checks capacity?
- *Also open:* The ratification threshold and turnout (§6.6(b) covers federations only); which prosumers may vote and whether §6.14 proofs apply; what counts as capacity; what a 'finding' contains; what follows a failed vote; where the result is recorded.
- *The texts give:* §13.1 three conditions, thirty-day in-instance vote, publication on the governance platform; §10.2(f) credit terms; by cross-reference §13.2 thirty days' notice, §8.6 platform, §7.6 and §10.8 no approval step.
- *The JFA specification adds:* Terms, Faith: the debt limit is the one "that the community's prosumers ratify", and Terms, Community: "The group of prosumers who trade with each other in one credit ledger." So the electorate is the traders of one ledger. Nothing on the vote's threshold or count, or on what shows capacity.
- *See also:* G4, G5, G13, G14, G17

**Row 70 · §13.1.** A prosumer or orchestrator reports an operator out of compliance with §13.1 to their federation. *Steps no · actor part · deadline no.*

- *Steps:* What must a report contain, what must the federation do on receiving one, and what can follow for the operator?
- *Actor:* Which federation receives an orchestrator's report, who in it handles the report, and who decides what follows?
- *Deadline:* By when must a report be made relative to the switch, and how soon must the federation respond?
- *Also open:* Whether a report is a matter for decision under §6.3, with §6.5 notice, or only informs; what evidence it needs; whether it pauses the switch; how it relates to the §13.3 audit; whether the operator may answer.
- *The texts give:* §13.1 last sentence names who may report and to whom; it gives no step or time. §6.3 not credited: a report is not plainly a matter for decision.
- *See also:* G4

**Row 71 · §13.2, §8.4.** An operator gives notice of the switch to its prosumers and their federation at least thirty days before it takes effect; the Secretary receives and records it. *Steps part · actor yes · deadline part.*

- *Steps:* How does the notice reach the office of the Secretary, which §13.2 does not name as an addressee?
- *Deadline:* Must the Secretary record the notice before the switch may take effect, and within how long of receipt?
- *Also open:* What the notice must say beyond citing authorizations; whether 'their federation' means only the Governance Federation (§4.6); proof of delivery to each prosumer; whether a defective notice restarts the thirty days or an early switch is reversed.
- *The texts give:* §13.2 operator, addressees and thirty days; §8.4 the Secretary receives and records; by cross-reference §9.5 registry entry, §13.1(2) notice cites the authorizations or finding, §4.6 prosumers' federation.
- *See also:* G4, G5

**Row 72 · §13.3, §14.2, §10.9.** Audit: requested by query or challenge, the office of the Vice President sets the period and confirms records and code, the Secretary stores it, the requester receives a copy, next steps follow. *Steps part · actor part · deadline part.*

- *Steps:* How are party records and executed code obtained for comparison, and what are the possible next steps after each kind of result?
- *Actor:* Who sends the requester the copy, and who decides the next steps once the result is known?
- *Deadline:* Is the period's length bounded, how long do parties have to produce records, and how soon are the audit stored and the copy sent?
- *Also open:* Who may request beyond §13.3 and §10.9, and with what content; whether the office may decline; what happens if records are withheld or the period is missed; whether the audited party may answer; whether a challenge pauses the switch.
- *The texts give:* §14.2 scope, period set by the Vice President's office at onset, storage, copy; §13.3 and §10.9 who may start one; by cross-reference §8.3, §8.4, §10.11 confirm the offices' duties.
- *See also:* G3, G4, G6, G9, G11, G12, G17, C15, C17

**Row 73 · §14.3, §14.4.** Expulsion referral: initiated with evidence, decided by the Governance Federation Channel, recorded by annotation, access removed according to the class of the expelled. *Steps part · actor part · deadline part.*

- *Steps:* Is the accused party told and heard before the vote, and what act actually removes access after the annotation?
- *Actor:* Who supplies the covenant ratings to the channel, and does the Vice President's office itself cut access or direct others to?
- *Deadline:* How soon after a referral must the ballot open and close, and how soon after the decision is access removed?
- *Also open:* What evidence opens a referral and who screens it; whether §6.6(b)'s three-quarters turnout applies and what a failed turnout means; who is told the result; how communities served by an expelled orchestrator or operator are warned.
- *The texts give:* §14.3 initiator, deciding body, majority, annotation; §14.4 losses by class; by cross-reference §14.1 (Vice President's office removes), §6.6(e), §6.6(b), §6.5 notice, §9.5 registry.
- *The JFA specification adds:* Terms, Position: a member's positions include "any funds or collateral held for them in escrow", and Line 12 says that positions survive any frontend. No step keeps them within the member's reach after §14.4 removes access.
- *See also:* G1, G2, G3, G4, G6, G8, G10, G12, G17, C9, C12, S5

**Row 74 · §14.5.** Appeal and readmission petition: submission, one-week consideration, vote, decision, ten-week cooldown, bar. *Steps part · actor part · deadline part.*

- *Steps:* Is each office's 'finding of cause' the federation vote itself or a separate act, and what act reinstates the member?
- *Actor:* Does the office of the President, to which §14.1 gives readmission, itself restore access after a grant under §14.5(d), and does each of the two offices named in (f) make its own finding of cause, or is the federation's vote that finding?
- *Deadline:* How long does voting stay open after the consideration week, and from what moment does the ten-week cooldown run?
- *Also open:* Whether §6.6(b)'s three-quarters turnout applies given (d)'s 'no one votes'; whether (e) resubmission is open to a §14.3 expellee whom (f) bars; how a party without channel access submits; whether reinstatement binds an operator that expelled the petitioner.
- *The texts give:* §14.5(a)–(f) steps, one-week consideration, ten-week cooldown, bar; by cross-reference §8.2 and §14.1 (office of the President runs it), §6.6(e) internal majority, §6.5 notice, §9.5 registry.
- *See also:* G1, G2, G4, G5, G6, G8, G10, G11, C4, C12, C20, C21, C22, S5

**Row 75 · §14.6.** The office of the Secretary appeals to the territorial authorities in cases of crimes against the Stack (doubtful). *Steps no · actor part · deadline no.*

- *Steps:* What acts lead from learning of a crime to an appeal: how is it reported in, what is assembled, how is it filed?
- *Actor:* Who brings a crime to the office, and does the office or the Record Federation (§7.3) decide whether to appeal?
- *Deadline:* How soon after learning of a crime must the office decide whether to appeal, and act?
- *Also open:* What counts as a 'crime against the Stack'; which jurisdiction's authorities; what may be handed over under §2.4 when the registry holds only hashes; how this relates to counsel's immediate report under §10.10; what record is kept.
- *The texts give:* §14.6 names the office of the Secretary as the one that may appeal; nothing else. §10.10's 'immediately' binds operators' and orchestrators' counsel, not this office.
- *See also:* G6

**Row 83 · §13.4.** In a hybrid deployment each prosumer decides whether they accept escrow or mutual credit (doubtful). *Steps part · actor part · deadline no.*

- *Steps:* How does a prosumer state the choice (per trade or as a standing setting), and what happens when two parties choose differently?
- *Actor:* Who records and applies each prosumer's choice, and who enforces the newcomer's escrow trades before credit?
- *Deadline:* When must the choice be made (before the switch, or at each trade), and when can it be changed?
- *Also open:* Whether §13.1's escrow default covers a prosumer who never chooses; whether the choice is per trade, per counterparty or account-wide; what happens to open credit balances on change; what record is kept.
- *The texts give:* §13.4 names each prosumer as the one who decides; nothing else. By cross-reference §13.1 names escrow the default format and (3) a ratified count of newcomer escrow trades.
- *The JFA specification adds:* Terms, Hybrid: "a seller who reads a buyer's ratings can ask for escrow (trust) or accept credit (faith)". This names the seller and ties the choice to the reading of ratings in §9.10(a); it moved the steps mark from no to part.

### Corporate and transition (Articles XV to XVIII)

**Row 76 · §15.3.** On dissolution the membership designates a successor steward before dissolution completes. *Steps part · actor part · deadline part.*

- *Steps:* How is dissolution started, how are candidate stewards put forward and accepted, and how are assets handed over?
- *Actor:* Who proposes the successor, who carries out the transfer, and who confirms it before dissolution completes?
- *Deadline:* What marks dissolution as complete, and how long does the membership have to designate once dissolution begins?
- *Also open:* By what vote the membership dissolves (§7.5 bars the Board; §18.3 excepts bootstrap); whether designation needs a §6.6(a) majority or a majority in each federation; who may be a successor; the result if none is designated or it declines.
- *The texts give:* §15.3 membership designates before dissolution completes. By cross-reference: §6.1, §6.6(a) and §6.5 for a membership decision, §7.5 Board may not dissolve, §18.3 bootstrap exception, §1.2 authorities.
- *The JFA specification adds:* Governance layer, protocol tier: "Nonprofit, 501(c)(3) organization." Its Introduction, cited as context, adds: "A nonprofit organization governs the standard". Neither says how a successor is designated, or by whom.
- *See also:* G1, G7, G12, C11

**Row 77a · §16.2.** A member inspects the books and records of the Institute on reasonable notice. *Steps part · actor part · deadline part.*

- *Steps:* To whom and how is notice given, and how is inspection then granted, limited or refused?
- *Actor:* Who receives the notice, who decides it is reasonable, and who grants or refuses the inspection?
- *Deadline:* How many days is reasonable notice, and within how many days must the records be made available?
- *Also open:* Which records are open, given §2.4 and §9.12; what the notice must state; the form of inspection (view, copy, export); whether inspections are logged; the remedy on refusal or silence.
- *The texts give:* §16.2 member's right on reasonable notice; Secretary keeps the books. By cross-reference: §8.4 Secretary keeps the books and records of §16.2 and tracks members' access, §9.5 registry.
- *See also:* G4, G5, G6, G11

**Row 77b · §16.3.** A delegate discloses an interest in a matter before acting and abstains where it conflicts; the Secretary records each disclosure. *Steps yes · actor part · deadline part.*

- *Actor:* Who decides whether a disclosed interest conflicts: the delegate alone, the Board, or the delegate's federation?
- *Deadline:* By when does the office of the Secretary record a disclosure?
- *Also open:* What counts as an interest or a conflict before the Board adopts its policy; to whom disclosure is made and whether it is public under §2.4; who carries the federation's vote when its delegate abstains (§5.5).
- *The texts give:* §16.3 disclose before acting, abstain on conflict, Secretary records each disclosure. By cross-reference: §2.5 append-only record, §8.4 Secretary keeps conflict-of-interest records, §14.3 and §6.9 for a breach.
- *See also:* G6, G9, G10, C4, C23

**Row 77c · §16.3.** The Board adopts a conflict-of-interest policy; the office of the Secretary keeps it. *Steps part · actor part · deadline part.*

- *Steps:* How is the policy drafted and brought forward before the Board acts on it?
- *Actor:* Who drafts the policy, and who checks that it is consistent with the Institute's federal recognition?
- *Deadline:* By when must the Board adopt the policy, and how often must it be reviewed?
- *Also open:* What the policy must contain; whether adoption follows §7.4's quorum of directors or §6.6(a)'s two federations casting; where the policy is published; how it is changed.
- *The texts give:* §16.3 Board adopts, Secretary keeps. By cross-reference: §7.3 and §5.5 federations direct delegates, §6.5 notice of those ballots, §7.4 written consent and quorum, §8.4, §18.3 during bootstrap.
- *See also:* G1, G7, G8, C11, C14

**Row 78 · §17.1, §8.3, §8.4.** Amendment of the bylaws: RAND documentation or records plus a six-month probationary period, ballot carrying the full text, majority in each federation, merge. *Steps part · actor part · deadline part.*

- *Steps:* Does the six-month probation come before the ballot or after adoption, and what does RAND verification consist of?
- *Actor:* Who carries an amendment to every federation's ballot, and which RAND channel performs and confirms the verification?
- *Deadline:* From what event do the six months run, and how soon after adoption must the Secretary merge?
- *Also open:* What 'adopted' RAND documentation or 'substantive' records means; the result if verification fails; who checks §17.2; whether the text is in force during probation; whether all federations vote in one window; whether Volunteer and specialized federations count.
- *The texts give:* §17.1 vote in each federation, full text, probation. By cross-reference: §6.3, §6.5, §6.6(b), §8.3 Governance RAND records reasons, §8.4 Secretary merges, §9.5 registry records it, §18.3 bootstrap.
- *See also:* G1, G2, G5, G8, G12, C7, C16, C24, C26

**Row 79 · §15.1.** Check that anything the Institute holds is replaceable without the network noticing (doubtful). *Steps no · actor part · deadline no.*

- *Steps:* What steps list what the Institute holds, test each item for replaceability, and fix one that fails?
- *Actor:* Who performs the check, who decides an item is a chokepoint, and who must replace it?
- *Deadline:* How often, or at what event, must the Institute's holdings be checked, and how fast must a chokepoint be removed?
- *Also open:* No inventory of hosts, accounts, keys or vendors is required. No test for 'could stop the network' or 'without the network noticing'. No record of a check, and no one is named to be told the result.
- *The texts give:* §15.1 states the bar and the standard only. Cross-references: §8.3 and §14.1 Vice President enforces the bylaws; §6.3 any member may put a matter before a federation.

**Row 80 · §16.4.** The Institute compensates staff and contractors reasonably for services rendered (doubtful). *Steps no · actor part · deadline no.*

- *Steps:* What steps engage a person, set the pay, approve it and make the payment?
- *Actor:* Who decides to engage staff or a contractor, who judges the pay reasonable, and who approves the payment?
- *Deadline:* On what schedule is pay approved and paid, and how often is its reasonableness reviewed?
- *Also open:* No test for 'reasonably': no comparison data, cap or budget limit. Whether a delegate may also be paid as staff or contractor. What record of the decision is kept beyond the §16.2 books, and whether it is published.
- *The texts give:* §16.4 states the power, the 'reasonably' limit and the bar on delegate pay. Cross-references: §8.5 Treasurer accounts for finances; §16.2 books; §16.3 conflict disclosure; §9.7 funds.

**Row 81 · §16.5.** The Institute indemnifies a delegate (doubtful). *Steps no · actor part · deadline no.*

- *Steps:* How does a delegate claim indemnity, and what steps decide the claim and pay it?
- *Actor:* Who receives a delegate's claim, who decides it is permitted, and who pays or buys the insurance?
- *Deadline:* Within how long must a claim be made, decided and paid, and are costs advanced before the matter ends?
- *Also open:* What event triggers indemnity. The limit is left to KRS Chapter 273 and federal recognition, outside the text. Whether former delegates are covered. When insurance is bought and how much. What record is made.
- *The texts give:* §16.5 names the Institute, the delegates, the outside limit, insurance. Cross-references: §8.5 Treasurer accounts for finances; §16.3 interested delegate abstains; §8.1 and §18.3 Bootstrap seats are delegate offices.

**Row 82a · §18.1.** Each act of the Bootstrap Board under bootstrap authority is recorded in the governance registry as a bootstrap act (doubtful). *Steps part · actor part · deadline no.*

- *Steps:* How is an act marked as taken under bootstrap authority, and what steps place it on the registry?
- *Actor:* Who confirms that a registry entry is complete and rightly marked as a bootstrap act, given the Secretary is itself a Bootstrap director?
- *Deadline:* Within how long after an act is taken must it be recorded in the registry?
- *Also open:* What an entry must hold: text, date, vote count, power used. §9.5's list of registry contents omits bootstrap acts. Whether an unrecorded act is valid. No notice to members beyond the public registry (§9.5).
- *The texts give:* §18.1 each act recorded as a bootstrap act, open under §2.3. Cross-references: §18.3 majority of directors; §7.4 written consent; §9.5 and §8.4 Secretary maintains the registry; §2.5; §6.8.
- *See also:* G8, G9, C27

**Row 82b · §18.1.** It is determined that independent federations have at least twelve members with access and provide E&I and orchestration services (doubtful). *Steps no · actor part · deadline no.*

- *Steps:* What steps count the members with access, confirm the services are provided, and declare the threshold met?
- *Actor:* Who decides the threshold is met, including that a federation is independent and provides the services?
- *Deadline:* How often is the threshold checked, and how soon after it is met must Bootstrap Board representation end?
- *Also open:* Whether twelve members means each federation or all together. What 'independent' means. Which services count and for how long. Whether representation ends federation by federation. What happens if numbers later fall. What record is made.
- *The texts give:* §18.1 states the condition only. Cross-references: §8.4 Secretary tracks members' access under §3.2; §3.2 defines access; §18.2 names the act that dissolves the Bootstrap Board.
- *See also:* G2, G8, G10, C25

**Row 82c · §18.2.** The qualified members of each federation assign the task of delivering a letter of relinquishment to the founders (doubtful). *Steps part · actor part · deadline part.*

- *Steps:* What steps draft the letter, deliver it, confirm receipt and then dissolve the Board: seat by seat or all at once?
- *Actor:* Who are 'the founders' and the 'qualified members', and who confirms that the Board is dissolved?
- *Deadline:* By when must the letter be delivered after the assignment, and when does dissolution take effect?
- *Also open:* Whether the §18.1 threshold must be met first. What the letter must contain. How it is 'addressed from the office' while a Bootstrap director holds that office. What follows if one federation never assigns.
- *The texts give:* §18.2 names who assigns, the letter, its sender, its recipients and the result. Cross-references: §6.3, §6.5 and §6.6(b) for the federation's decision; §18.4 letters added to the bylaws.
- *See also:* G1, G2, G8, G12, C25

**Row 82d · §18.4, §18.3.** The bootstrap act record, with the letters of relinquishment, is added to the bylaws as §§18.5 to 18.10 (doubtful). *Steps no · actor part · deadline no.*

- *Steps:* Is the addition an amendment voted under §17.1 or a direct insertion, and what steps compile and insert the record?
- *Actor:* Who compiles the record and the letters, and who approves the addition: the federations, the Bootstrap Board or no one?
- *Deadline:* When is the record added: as each act occurs, at dissolution, or within a set time after the last letter?
- *Also open:* How one record and the letters fill exactly six sections. Whether full texts or only references are added, given §2.4. Whether the six-month probation of §17.1 applies. Who is told when it is done.
- *The texts give:* §18.4 states the outcome only. Cross-references: §8.4 Secretary keeps the bylaws whole and merges amendments; §17.1 amendment vote, not plainly applicable; §18.1 registry source; §18.3 Board's amending power.
- *See also:* G8, C25, C26, C27

### Added from the JFA specification: markets, the record and compute

**Row 100 · spec Witness; §12.4.** A user signs up to the witness pool. *Steps part · actor part · deadline no.*

- *Main question:* What does a user do to sign up as a witness, who admits them to the pool, and what machine or independence conditions must be met first?
- *The texts give:* Spec Terms, Witness: drawn from a pool of users who sign up (names the user). Bylaws §4.8 witness defined; §12.4(b) witnesses set their price; §10.14 independence test. No process or timing.
- *See also:* G16, C6, C8

**Row 101 · §10.14; spec Witness.** The market draws two witnesses; the operator or orchestrator pays the market, which pays them. *Steps part · actor part · deadline no.*

- *Main question:* What triggers a draw and how long do drawn witnesses serve, and how is the fee fixed when witnesses set their own price (§12.4) yet the payer's rules state it?
- *The texts give:* §10.14 market assigns by a verifiable draw seeded from the registry; operator or orchestrator pays the market at its published fee; market pays witnesses. §3.3(c), §10.2(h) two witnesses. Spec Terms, Witness.
- *Closest earlier row:* 63
- *See also:* G13, C6, C19

**Row 102 · §9.10(d), §10.1(e), §10.2(d).** Ratings outside trades (adjudicators, operators, orchestrators, information relations; witness uptime folded in). *Steps part · actor part · deadline no.*

- *Main question:* Who rates whom, and at what event, in verdict satisfaction, knowledge claim and citation quality, and what counts as a point of service for rating an operator or orchestrator?
- *The texts give:* §9.10(d) names the relations; §10.5 the users involved rate adjudicators (row 58); §10.1(e), §10.2(d) operator and orchestrator serve bidirectional assessments at every point of service; §9.9, §9.10(b)-(c) scale, comment, mutual rating; §9.12 authorization. Spec Covenant protocol tier; Terms, Rating level.
- *Closest earlier row:* 46
- *See also:* C8

**Row 103 · spec Rating level; §10.3(a).** Parties accept the covenant (doubtful). *Steps no · actor part · deadline no.*

- *Main question:* Is acceptance a separate recorded act (once on joining a market, or at each exchange), or is it implied by trading, and who presents the agreement?
- *The texts give:* Spec Terms, Rating level: a covenant is the agreement the parties to an exchange accept (names the acceptors). Bylaws §10.3(a) prosumers honor it; §9.8, §9.9 a standing promise. No process stated; doubtful, kept.

**Row 104 · §4.2; spec Prosumer, Ledger.** A user is made a prosumer and gets a ledger account. *Steps no · actor part · deadline no.*

- *Main question:* Who grants a user prosumer ability and opens the ledger account (the operator?), by what steps, and what must the user show or accept first?
- *The texts give:* §4.2 and spec Terms, Prosumer: a user 'granted' the ability (no grantor). §10.2(a) operator provides markets; §10.2(i) and Terms, Ledger: operator maintains the ledger; §14.3 joining another platform; §16.6 nondiscrimination.
- *See also:* S2

**Row 105 · §13.1, §3.2(b); spec Deployment.** An operator starts a deployment for one community, in escrow. *Steps part · actor part · deadline no.*

- *Main question:* What acts define the community and create its ledger and unit, and must custody rules, substrate and two witnesses be in place before the first escrow trade?
- *The texts give:* §3.2(b) operator sets up software and is prompted to federate; §13.1, Line 10, Terms Deployment: begins in escrow; Terms Escrow, §10.2(g) operator publishes custody; §10.2(h)-(i), §10.4 witnesses, ledger, substrate.
- *Closest earlier row:* 1

**Row 106 · §10.2(g), §10.6, §10.14, §10.16.** Publishing and changing an operator's or orchestrator's rules. *Steps no · actor part · deadline no.*

- *Main question:* Where and how are rules published, who may change them, and do prosumers ratify or get notice of a change, as they do for credit terms?
- *The texts give:* Operator publishes: §10.2(g), Terms Escrow custody; §10.6 dispute window; §10.14 witnessing fee (operator or orchestrator); §10.16 delivery commitment where no orchestrator carries the trade (otherwise the orchestrator's transport offer sets it). Operator sets: §10.12(2) own prices and terms. Prosumers ratify: §13.1(3) credit rules. Changes unstated.
- *Closest earlier row:* 56
- *See also:* G13, S1

**Row 107 · §13.1, §10.16; spec Escrow.** Escrow trade: pay in, a third party holds it, witnesses confirm delivery, payment released. *Steps part · actor part · deadline yes.*

- *Main question:* Who releases the held payment once the witnesses attest (the third party or the operator), and how do the witnesses learn that delivery happened?
- *The texts give:* Terms Escrow, Trust: buyer pays in advance, third party holds until witnesses attest; §13.1, Line 10; §10.2(g) custodian in published rules; §10.16 operator fee held and split, witnesses attest, delivery commitment, release or reversion.
- *Closest earlier row:* 65
- *See also:* G13, S1

**Row 108 · §13.1(3), §10.16; spec Faith.** A trade on credit within the debt limit. *Steps part · actor part · deadline yes.*

- *Main question:* Who checks the debt limit and the newcomer's escrow count before the spend is recorded, and is the IOU entered at once or only after witnesses attest delivery?
- *The texts give:* Terms Faith, Mutual credit, Spend, Hybrid; Lines 1, 9: seller accepts the IOU, balances move, signed spend in the ledger; §13.1(3) ratified limit and newcomer trades; §10.2(f), (i); §10.16 fee, attestation, delivery commitment, reversion.
- *Closest earlier row:* 83
- *See also:* S1, S3

**Row 109 · §10.16; spec Line 5.** Trade between two communities: a carry and two linked payments. *Steps part · actor part · deadline yes.*

- *Main question:* How does the buyer hold an account in the seller's community, which community's witnesses attest, and who puts the binding hash on the public chain?
- *The texts give:* §10.16 asker pays the transport fee from the home ledger, held in escrow, witnesses attest, joint release or reversion within the offer's delivery commitment; Line 5; Terms Spend, Public chain, Orchestrator; Substrate orchestration tier; §10.1(a).
- *Closest earlier row:* 65
- *See also:* G13, S1, S3

**Row 110 · §14.4; spec Line 12.** A member moves positions and history to another frontend. *Steps no · actor part · deadline no.*

- *Main question:* What does a member do to reach or carry balances, escrowed funds and history through another frontend, and who must hand them over or confirm them?
- *The texts give:* §14.4 and Line 12 state only that positions and history survive any frontend; Terms Position. §9.10(e) the prosumer releases their ratings record; §10.17 each party keeps a copy; §14.3 may join another platform.
- *Closest earlier row:* 47
- *See also:* S4

**Row 111 · §10.2(g), §14.4; spec Line 12.** An operator quits: records kept, escrow funds recovered. *Steps no · actor part · deadline no.*

- *Main question:* When an operator stops, who takes over the community's ledger and records, and who pays escrowed funds back to prosumers, by what steps and by when?
- *The texts give:* §10.2(g), Terms Escrow: operator's published rules say who holds funds and how a prosumer recovers them; §14.4, Line 12, Terms Community: records survive any operator; §10.17 each party keeps a copy, registry keeps hashes.
- *Closest earlier row:* 56
- *See also:* G13, S4

**Row 112 · §4.5(a), §12.3; spec Substrate.** A device owner joins the compute market and offers capacity. *Steps part · actor part · deadline no.*

- *Main question:* Who admits a computer to the market and checks what it offers, and how are orders matched to it and the owner paid?
- *The texts give:* §4.5(a) owners contribute unused resources to a local market; Substrate frontend tier: the user interface for prosuming substrate resources; Line 2: credit is earned; Substrate protocol tier: nodes join over encrypted overlays; §12.3 cost tools, own price, margins visible.
- *See also:* G16, C6

**Row 113 · §10.4; spec Substrate.** An operator or orchestrator buys compute or provides its own. *Steps no · actor part · deadline no.*

- *Main question:* How does an operator place, pay for and end a substrate order, and what shows that self-provided substrate meets the duty?
- *The texts give:* §10.4 operators and orchestrators must purchase from a federated substrate market or provide their own; §4.5(a) sellers; Substrate protocol tier: market orders sent over the overlay; §10.11, §14.2 Vice President audits the duty.

**Row 114 · §12.2(b)–(e).** Keeping the resource catalog and the contract, market and tool modules. *Steps no · actor part · deadline no.*

- *Main question:* Which federation maintains each item (the instance's, Economy & Information, or Volunteer), who in it does the work, and what must the minimum catalog and module sets contain?
- *The texts give:* §12.2(c)-(e) modules 'should be maintained by the federation'; §12.2(b) catalog, passive, 'in the instance's federation'. By cross-reference §6.6(c) members do office work, logged; §12.1 tools repository; §10.13.
- *Closest earlier row:* 68a

**Row 115 · §12.2(f), §12.3–§12.5.** Pricing with the cost tools, margin shown by default. *Steps part · actor yes · deadline no.*

- *Main question:* May a producer hide the margin shown by default, to whom is it shown, and how are cost inputs entered and the price published to the market?
- *The texts give:* §12.2(a), (f) operators supply cost tools, producers set own price; §12.3 Substrate cost tools, own price; §12.4 record prices from electricity cost plus margin, witnesses included; §12.5 orchestrators assess power cost; margins visible by default.
- *See also:* C19

**Row 116 · §10.1(a)–(b).** An orchestrator forms an orchestration from connection streams the registry proves. *Steps no · actor part · deadline no.*

- *Main question:* What is a connection stream and how do registry exchanges prove one, and what acts by the orchestrator turn proven streams into an orchestration operators can join?
- *The texts give:* §10.1(b) the orchestrator consolidates streams proven by registry exchanges; any operator may join or leave; none exclusive. §10.1(a) markets for operators; Terms Orchestrator; Substrate orchestration tier; §10.11, §14.2 audit of the duty.
- *Closest earlier row:* 52

**Row 117 · §4.9, §9.5; spec Public chain.** A community studies its exchange records in public (doubtful). *Steps no · actor part · deadline n/a.*

- *Main question:* Through what access point and interface does a community query the shared record, and who may read more than its hashes?
- *The texts give:* Spec Line 7: the shared record keeps hashes, types, timestamps and references but no identities; Terms, Public chain: the record for everyone who holds no record of their own; Introduction, as context only: each transaction is data the community can study in public. Bylaws §4.9, §9.5 the registry is public; §9.12 reading is a privileged act; §10.17 each party keeps its own copy.

### Added by the cross-check: governance and office work

**Row 84 · §14.3, §14.5, §9.5.** A platform, orchestrator or federation expels a member without expelling them from the Stack; re-entry is recorded. *Steps part · actor part · deadline no.*

- *Main question:* By what process and on what grounds does an operator, orchestrator or federation expel locally, and who reports that expulsion and any later re-entry to the Secretary's registry?
- *The texts give:* §14.3 last sentence names expulsion from a platform, and §14.5 opening names platform, orchestrator and federation expulsions; §9.5 Secretary records expulsions and re-entries; §14.4 record stands annotated; §10.12(1) orchestrator excludes only under Article XIV.
- *Closest earlier row:* 73
- *See also:* C21

**Row 86 · §8.5, §7.4, §16.1.** The Treasurer's office takes in dues, pays out and closes the year. *Steps part · actor part · deadline part.*

- *Main question:* Who approves a disbursement other than in-person Board funding, who makes the payment, and what acts close the year's accounts and by what date?
- *The texts give:* §8.5 Treasurer's office accounts for finances and reports to the Secretary; §3.3(g) monthly dues as reported to it; §7.4 funding authorized through it; §9.7 funds; §16.1 calendar fiscal year; §16.2 books.
- *Closest earlier row:* 3

**Row 88 · §9.15, §9.17.** Running and publishing the conformance suite; outside reproduction. *Steps part · actor part · deadline part.*

- *Main question:* Who must run the suite and publish the run, where, and how is reproduction by someone outside the Institute shown before the result counts?
- *The texts give:* §9.15 counts of bound and unbound invariants published with each run, delegated reported unbound; §9.17 any member may run; a result no one outside the Institute can reproduce is not a result; §9.2 suite passes before adoption; §9.18 failure entered as business.
- *Closest earlier row:* 44

**Row 89 · §8.3, §8.6, §11.3(c).** Governance RAND sets the platform pattern; the Workspace Administrator builds to it. *Steps part · actor part · deadline part.*

- *Main question:* How does a merged Governance RAND pattern become a build task, and who confirms the built software matches the pattern before it goes into use?
- *The texts give:* §8.3 Governance RAND sets the pattern; §8.6 and §6.10 Workspace Administrator builds, maintains, defends, with listed tooling; §11.3(c); §5.6 RAND pull requests; §6.6(c) logged work; spec Governance frontend tier: software based on the bylaws' ontology.
- *Closest earlier row:* 22

**Row 90 · §18.3, §7.2.** A Bootstrap Board seat is filled or replaced and its contract signed. *Steps no · actor part · deadline part.*

- *Main question:* Who appoints or replaces a Bootstrap director and signs the seat contract for the Institute, and is changing an attached contract a bylaws amendment under §17.1?
- *The texts give:* §18.3 five seats are the §8.1 offices, each director's seat contract attached as Attachments 1–5, Board acts by majority of directors in office; §7.2 term up to one year; §7.3 a federation fills the vacancy in its office at least yearly; §18.1 during bootstrap Board members hold federation representation and do its tasks; §18.1–§18.2 bootstrap ends.
- *Closest earlier row:* 29

**Row 91 · §5.1, §10.6; spec Specialized federation.** A federation changes its protocol, such as a dispute window. *Steps part · actor part · deadline part.*

- *Main question:* Who drafts a protocol change and rolls it out to every instance, and do §6.5 notice and §6.6(b) quorum bind a specialized federation's own vote?
- *The texts give:* §5.1 channel evolves the shared protocol; §6.3, §6.5, §6.6(b) matter, notice, ballot; §5.6 RAND; §10.6 category protocol and dispute window; spec Terms 'Specialized federation' and E&I orchestration tier: self-government through governance frontend, under adopted guidelines.
- *Closest earlier row:* 13

**Row 92 · §5.1, §6.10, §11.5(b).** Reporting and handling a security problem. *Steps no · actor part · deadline no.*

- *Main question:* How is a security problem reported without exposing it in an open channel, who triages and fixes it, and who tells affected instances?
- *The texts give:* §5.1 Federation Channel is where those operating similar instances coordinate security; §6.10 Workspace Administrator defends the governance software; §11.5(b) Substrate RAND Track 2 researches and develops the handling of vulnerabilities; §10.1(c) convenings improve protocol security.
- *Closest earlier row:* 17

**Row 93 · §10.1(c), §10.12.** A convening petitions a government within 501(c)(3) limits. *Steps part · actor part · deadline part.*

- *Main question:* Who checks a petition against the 501(c)(3) limits before it is sent, and whose act is it: the Institute's or the operators' own?
- *The texts give:* §10.1(c) orchestrator convenes operators to petition governments within 501(c)(3) limits; §10.12(6)–(7) agenda before, record, lessons published; §10.12(1)–(5) safeguards; §10.11 and §14.2 Vice President audits the duty; §1.2 authority.
- *Closest earlier row:* 53

**Row 94 · §4.5(f), §11.1.** A volunteer joins and gets channel and repository access. *Steps no · actor part · deadline no.*

- *Main question:* What does a volunteer do to join, who grants channel and repository access, and is any §3.2 qualification or record of joining required?
- *The texts give:* §4.5(f) students and public volunteers make up the Volunteer Federation, without official representation; §11.1 volunteers conduct RAND in federation-affiliated channels; §12.1 they develop tools; §9.3 open questions visible to volunteers; §3.1 stand-alone access point.
- *Closest earlier row:* 6
- *See also:* G16

**Row 95 · §2.4, §2.5, §10.12(3)–(5).** Handling personal data or barred content posted in a channel or record. *Steps part · actor part · deadline part.*

- *Main question:* When personal information or a barred price agreement sits in an append-only record, is it hidden, removed or only annotated, and who does it?
- *The texts give:* §2.4 floor; §2.5 correction by annotation, never erasure; §6.12 ceremony breach is grounds for §14.3 referral; §14.3 anyone with evidence refers, channel decides; §10.12(3)–(5) bars; §10.7; §6.5 notice; spec Lines 6–7.
- *Closest earlier row:* 73
- *See also:* C4

**Row 96 · §2.5; spec Line 6.** Forgiving a harm by adding a note. *Steps no · actor part · deadline no.*

- *Main question:* Who may forgive which harms, such as a −1 rating, a default or an expulsion, and what does the annotation change when tallies stay?
- *The texts give:* §2.5 the Institute forgives by annotating, never erasing; spec Line 6 and its italic sentence: harm forgiven by adding a note; §9.10(c) dismissal as visible annotation; §10.2(e) operator annotates defaults; §14.4.
- *Closest earlier row:* 43
- *See also:* S4

**Row 97 · §1.3.** Appointing or changing the registered office and agent. *Steps no · actor part · deadline no.*

- *Main question:* Which office chooses or changes the registered agent and office, on whose decision, and is the change a record the Secretary's office files under §8.4?
- *The texts give:* §1.3 the Institute maintains the registered office and agent KRS Chapter 273 requires; §8.4 Secretary's office submits records to the §1.2 authorities where required; §7.1 delegates act before those authorities.
- *Closest earlier row:* 36

**Row 98 · §6.7, §6.14.** The public observes an assembly or a ballot. *Steps part · actor part · deadline no.*

- *Main question:* Through what access point does a non-member of the public watch an assembly or ballot, and who applies the privacy floor to what is shown?
- *The texts give:* §6.7 assemblies and ballots open to observation by prosumers and the public, subject to §2.4; §6.14 stamps published so anyone can recount; §9.5 public registry; §3.1 stand-alone access point.
- *Closest earlier row:* 27

**Row 99 · §16.7.** Inviting people who don't use the internet; honoring abstention (doubtful). *Steps no · actor no · deadline no.*

- *Main question:* Who invites people who do not use the internet, by what offline means, and where is a decision to abstain recorded and honored?
- *The texts give:* §16.7 states only the Institute's position that development should invite willing non-internet users and honor abstention; no actor, step or time is given.

## Method and ethics

Claude (Anthropic) did this research and drafted this document at the author's direction.

- **Sources read.** The bylaws and the JFA specification at the commits above, the Janus open-questions register, and the governance-rand READMEs. Read-only queries on 2026-12-11 confirmed that neither text had changed since the checks.
- **How the findings were made.** Separate AI readers rated the rows, and others tried to refute each rating, gap and conflict against the texts. A rating that did not survive was changed. A gap or conflict that did not survive was dropped, or kept and marked doubtful with a best call; a row marked doubtful carries no best call.
- **Code run.** Only scripts written for this research, which read the two texts and build this document. No code from outside contributors was run.
- **Nothing published while drafting.** Nothing was posted, pushed or commented anywhere until this pull request was opened.
- **Privacy.** The document holds no personal data. It names offices, never people, apart from the author line.
- **Limits.** This is a reading of the texts, not legal advice, and counsel has not read it. A mark says what the texts state, not what the Institute does in practice. The Slack workflows that stand in for the platform today may already carry some of these steps; they were not checked.

Much of this text was drafted by a tool. The gaps and conflicts it reports are the author's to put forward and the federation's to test.

---

*Licensed under the [GNU Affero General Public License, version 3 only](https://www.gnu.org/licenses/agpl-3.0.txt) (AGPL-3.0-only), under governance registry Entry 9.*
