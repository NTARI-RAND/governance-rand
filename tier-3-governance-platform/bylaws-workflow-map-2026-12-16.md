# Map of the workflows that certainly have to be made

**Tier 3 research · Governance platform · The workflows to make**  
**Filed:** 2026-12-16 · **Author:** Jodson Graves  
**Base:** NTARI-RAND/bylaws `main` at `8509186`, P1-001 Bootstrap Board v1.0 · NTARI-RAND/Janus `main` at `3b38a5e`, the JFA specification  
**Companion:** [Undefined workflow steps and conflicts in the bylaws](https://github.com/NTARI-RAND/governance-rand/pull/12) (pull request 12)

## Summary

The companion document lists 121 workflows that the bylaws and the JFA specification may call for. This one keeps only those that certainly have to be made, and maps how they lead to one another.

- **73 workflows are certain.** 41 are made on the governance platform, 13 on operators' and orchestrators' platforms, 7 on the substrate market, 6 in the covenant API, 4 in a repository and 2 outside the software.
- **They carry 94 of the companion's 121 rows.** 21 of those rows are required but only ever happen inside other workflows, so they are listed as parts to build there. The other 27 rows are left off the map, each with its reason.
- **140 arrows join them.** 76 show one workflow starting another. 64 show a workflow that can't begin, finish or count without another.
- **What this is not.** It doesn't say what exists already, what to build first, or how an undefined step should work. It drafts no amendment and changes nothing.

## How to read the maps

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart LR
  accTitle: How the boxes and arrows are drawn
  g["On the governance platform"]:::gov
  p("On operators' and orchestrators' platforms"):::plat
  s(["On the substrate market"]):::sub
  c{{"In the covenant API"}}:::cov
  r[["In a repository"]]:::rep
  o[/"Outside the software"/]:::out
  d["A workflow of another map<br/>(map B)"]:::door
  x1["First"]:::gov
  y1["Second"]:::gov
  x2["First"]:::gov
  y2["Second"]:::gov
  g ~~~ c
  p ~~~ r
  s ~~~ o
  x1 -->|"the first one starts the second"| y1
  x2 -.->|"the second needs the first"| y2
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef plat fill:#def5ee,stroke:#008f73,stroke-width:2px,color:#191919
  classDef sub fill:#fdeadf,stroke:#d4551a,stroke-width:2px,color:#191919
  classDef cov fill:#fce8f0,stroke:#cf4a82,stroke-width:2px,color:#191919
  classDef rep fill:#ebe6fc,stroke:#6a4ce2,stroke-width:2px,color:#191919
  classDef out fill:#eeeeee,stroke:#666666,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### Boxes and arrows

- **Boxes.** Each box is one workflow. Its number is its row in the companion, which lists the steps, actors and deadlines that the texts leave open. They are not repeated here. Color and shape both show where the workflow is made.
- **Solid arrows.** The first workflow starts the second, by its result or by a failure or breach in it. The words on the arrow say which.
- **Dotted arrows.** The second workflow can't begin, finish or count without the first. Where the words on the arrow name a case, this holds only in that case.
- **Dashed boxes.** A dashed box belongs to another map, which it names. When it stands for several workflows, an arrow at that box holds for every one of them. There is one exception: 2, 57 and 116 need only one kind of trade, whichever of 107, 108 and 109 it is. On map F3, one dashed box stands for three workflows of that same map.
- **Not drawn.** To keep maps B, C1 and F3 readable, some arrows of their workflows are drawn only on the map at the other end. [Where each arrow comes from](#where-each-arrow-comes-from) lists every arrow. And where a workflow has to wait for one that it starts, as 51 waits for the repair (50) or the amendment (40), no second arrow shows the wait.

### Codes

A code in brackets marks an arrow that an open conflict in the companion could change. A conflict that could only add an arrow marks none.

- **C5:** whether access opens on the unique identifier alone, or only once the conditions of §3.3 are met.
- **C9:** whether members outside the Governance Federation may raise business in its channel, such as staleness under §9.3.
- **C12:** whether the turnout of three quarters applies to ballots on expulsions and petitions.
- **C14:** which quorum governs a matter that the bylaws give to the Board.
- **C15:** whether the office of the Secretary or the office of the Vice President investigates captured votes.
- **C19:** who sets the witnessing fee.
- **C23:** whether a delegate with a conflicting interest still casts a vote that their federation decided.
- **S3:** whether credit comes into being when two members agree or when delivery is attested.

Other codes in the text, such as C16, S5 and G8, are also conflicts (C, S) and gaps (G) in the companion. Conflict C1 is not the same as map C1.

### Tables, sections and words

- **Tables.** "Also carries" names the rows that are built as part of that workflow. **†** means that the texts don't name the place, so the place is a best call.
- **Sections.** § numbers are sections of the bylaws. "Standard" means the JFA specification under its heading "The Standard". "Terms" is its list of defined words, and "Line" with a number is one of its twelve numbered Lines.
- **Words.** JFA is the Janus Facing Architecture, the Institute is the Network Theory Applied Research Institute, and RAND is research and development (§5.6). The covenant is LBTAS, the Leveson-Based Trade Assessment Scale, on which the parties to an exchange rate each other (§9.8 to §9.10). The substrate market is where device owners offer spare computing and storage, and where witnesses are hired (§4.5(a), §10.14). The credit gate is the three conditions that must hold before a deployment can move from escrow to credit (§13.1).
- **Words defined in the texts.** Article IV of the bylaws defines prosumer, operator, orchestrator, federation, Stack, witness and governance registry. The standard's Terms define deployment, escrow and hybrid.
- **Bootstrap.** The maps show the routes of the federations. During bootstrap, an act of the Bootstrap Board (31) can stand in for them (§18.1, §18.3). Which of their rules it replaces is open (G8).

### What "certain" means

A workflow is on the map only when all four of these hold.

1. **The text requires it.** A provision orders it, lays down its procedure, or gives someone a right that a platform has to serve. A "may" is not enough where nothing has to exist for the person to act.
2. **People carry it out.** At least one step is an act or a choice by a person, an office or a group (§4.10). What software does alone is left out.
3. **Nothing open could remove it.** No conflict, gap or doubt in the companion could take the whole workflow away. Undefined steps don't count against it.
4. **It stands on its own.** It has its own start and its own result. A process that several workflows share passes. One that is only ever a step or a form of a single other workflow does not.

Where two readings are fair and one of them needs no such workflow, it is not certain.

## The whole map

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 260, "padding": 9}}}%%
flowchart TD
  accTitle: The six areas and how they lead to one another
  F["<b>F · Markets and</b><br/><b>orchestrations</b><br/>deployments, trades, witnesses,<br/>compute, convenings<br/>8, 52, 53, 55, 65, 69,<br/>100, 101, 105, 106, 107,<br/>108, 109, 112, 113, 115, 116"]:::area
  C["<b>C · Offices, the Board</b><br/><b>and the Institute</b><br/>office work, finances,<br/>reports, occasional events<br/>9, 17, 21, 29, 31, 32,<br/>36, 37, 76, 77a, 77b,<br/>77c, 81, 82c, 86"]:::area
  E["<b>E · Ratings, claims</b><br/><b>and discipline</b><br/>ratings, claims, audits,<br/>expulsion<br/>35, 46, 47, 54, 58,<br/>60, 61, 62, 63, 64,<br/>70, 72, 73, 74"]:::area
  D["<b>D · Change the texts</b><br/><b>and the code</b><br/>pull requests, amendments,<br/>the conformance suite<br/>11, 38, 40, 41, 50,<br/>51, 68a, 78, 88, 89"]:::area
  B["<b>B · Vote and decide</b><br/>notice, ballots, delegates,<br/>the ceremony, the registry<br/>10, 12, 13, 14, 15, 16,<br/>20, 24, 27, 33, 43"]:::area
  A["<b>A · Join and stay a member</b><br/>join, pay dues, lapse,<br/>enter the channels<br/>1, 2, 3, 4, 6, 57"]:::area
  B <-->|"ballots fill offices;<br/>delegates cast votes"| C
  F <-->|"trades to rate;<br/>ratings to trade on"| E
  F -->|"lessons of<br/>convenings"| D
  B <-->|"votes on expulsion;<br/>results to record"| E
  A -->|"dues"| C
  A -->|"members in<br/>the channels"| B
  B <-->|"votes on amendments;<br/>adopted texts to record"| D
  A -->|"blocked<br/>votes"| E
  A <-->|"witnesses to hire;<br/>a recorded trade"| F
  B <-->|"the seed of the draw;<br/>the switch to credit"| F
  classDef area fill:transparent,stroke:#8a8a8a,stroke-width:2px
```

Each box is one area, with the numbers of its workflows. A line means that at least one arrow on the area maps runs that way. A line with two heads means that arrows run both ways. 71 of the 140 arrows cross from one area to another.

### Where each one is made

| Made in |  | Workflows |
|---|---|---|
| Governance platform | 41 | 3†, 4, 6, 9†, 10, 12†, 13, 14, 15, 16, 17, 20, 21, 24, 27, 29, 31†, 33, 35, 36, 37, 38, 40, 43, 50, 51, 57, 60, 70†, 72, 73, 74, 76, 77a†, 77b, 77c†, 78, 81†, 82c, 86, 89 |
| Operator or orchestrator platform | 13 | 1, 2, 8†, 52, 53, 55, 69, 105, 106, 107, 108, 109, 116 |
| Substrate market | 7 | 63†, 65†, 100†, 101, 112, 113, 115 |
| Covenant API | 6 | 46, 47†, 54, 58, 61, 64 |
| Repository | 4 | 11, 41†, 68a, 88† |
| Outside the software | 2 | 32†, 62 |

Prosumers join (6), raise business (13) and vote (27) through a function that their operator must provide in its own frontend (§10.2(j)).

## A. Join and stay a member

Six workflows, on two maps.

### A1. Operators and orchestrators

Operators and orchestrators are asked to join when they set up the software (1). Monthly dues (3) and two independent witnesses (101) are two of the conditions that keep them in. When a condition stops being met, the lapse is recorded (4), and a lapsed member comes back the way it came in.

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map A1. Operators and orchestrators
  accDescr: The tables of this document give every box and every arrow in words.
  d_dep["105 · Start a deployment<br/>(map F2)"]:::door
  d_reg["43 · The registry<br/>(map B)"]:::door
  d_wit["101 · Hire two witnesses<br/>(map F1)"]:::door
  d_chan["6 · Join each layer's channel<br/>(map A2)"]:::door
  d_fin["86 · The Institute's finances<br/>(map C1)"]:::door
  w1("1 · Join as an operator or orchestrator"):::plat
  w3["3 · Report revenue and pay monthly dues"]:::gov
  w4["4 · Record a lapse and end governance access"]:::gov
  w1 -.->|"access under §3.2<br/>(C5)"| d_chan
  w1 -->|"two witnesses to<br/>hire"| d_wit
  d_dep -->|"the prompt to<br/>federate"| w1
  w4 -->|"the lapse"| d_reg
  w1 -->|"dues, while<br/>federated"| w3
  w3 -->|"if dues are not<br/>paid"| w4
  w3 -->|"the report and<br/>the dues"| d_fin
  w4 -->|"if the lapsed<br/>member returns"| w1
  d_wit -->|"if fewer than two<br/>are independent"| w4
  w1 -->|"the recognition"| d_reg
  classDef plat fill:#def5ee,stroke:#008f73,stroke-width:2px,color:#191919
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### A2. Prosumers, and the way into the channels

A prosumer needs one recorded trade before they can join (2). If their operator blocks the governance function, they can use the governance platform directly (57). Every way in leads to the Federation Channels (6).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map A2. Prosumers, and the way into the channels
  accDescr: The tables of this document give every box and every arrow in words.
  w57["57 · Use governance directly when an operator blocks it"]:::gov
  w6["6 · Join each layer's Federation Channel"]:::gov
  w2("2 · Join as a prosumer"):::plat
  d_op["1 · Join as an operator or orchestrator<br/>(map A1)"]:::door
  d_vote["13, 27 · Raise business and vote<br/>(map B)"]:::door
  d_disc["35, 73 · Investigate, or refer for expulsion<br/>(maps E2, E3)"]:::door
  d_tr["107, 108, 109 · A recorded trade<br/>(map F3)"]:::door
  d_reg["43 · The registry<br/>(map B)"]:::door
  w2 -->|"the recognition"| d_reg
  d_op -.->|"access under §3.2<br/>(C5)"| w6
  w6 -.->|"a place in the<br/>channel (C9 for<br/>13)"| d_vote
  w2 -->|"if the operator<br/>blocks it"| w57
  w57 -->|"directly"| d_vote
  d_tr -.->|"one recorded<br/>trade"| w2
  w2 -.->|"access under §3.2"| w6
  d_tr -.->|"proof of one<br/>recorded trade"| w57
  w57 -->|"directly"| w6
  w57 -->|"if votes are<br/>blocked or<br/>captured (C15 for<br/>35)"| d_disc
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef plat fill:#def5ee,stroke:#008f73,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### The workflows of area A

| Workflow | Starts when | Who acts | Ends with | Made in |
|---|---|---|---|---|
| **1. Join as an operator or orchestrator**<br>§3.2(b), (d), (e), §3.4<br>Also carries 5 | An operator or orchestrator sets up the software and is prompted to federate, or a lapsed member comes back | Operator or orchestrator | The instance has its unique identifier; whether access to governance opens then, or only once §3.3 is met, is open (C5) | Operator or orchestrator platform |
| **2. Join as a prosumer**<br>§3.2(c), §10.2(j) | A prosumer who is party to one record in the registry wants to join | Prosumer | The prosumer can access governance | Operator or orchestrator platform |
| **3. Report revenue and pay monthly dues**<br>§3.3(g) | Each month | Operator or orchestrator, to the office of the Treasurer | The gross revenue received in exogenous currency is reported, and dues of 1% of it are paid in exogenous currency | Governance platform † |
| **4. Record a lapse and end governance access**<br>§3.4, §8.4, §9.5 | An instance stops meeting a condition of §3.3 | Office of the Secretary records it | The lapse is in the registry, and the instance's access to the governance channels has ended | Governance platform |
| **6. Join each layer's Federation Channel**<br>§3.1, §4.6, §5.1, §8.6, §10.2(j) | A member with access operates in a layer; every prosumer belongs to Governance | Member | The member is in that layer's channel | Governance platform |
| **57. Use governance directly when an operator blocks it**<br>§10.2(j) | An operator withholds, delays or degrades the governance function | Prosumer, on proof that they are party to a record | The prosumer joins, raises business and votes through the governance platform | Governance platform |

## B. Vote and decide

Eleven workflows, on one map.

A member puts a matter before a federation (13), notice goes out (14) and the federation holds its ballot (16). At the quarterly ceremony, each person present has one code on the list of their group (24), and a vote counts only with a code from the latest ceremony (27). Where two or more federations must decide (15), each delegate casts what their federation decided (10). Any decision can be reopened (20). The registry (43) keeps the acts that §9.5 and §18.1 list.

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map B. Vote and decide
  accDescr: The tables of this document give every box and every arrow in words.
  d_acts["1, 2, 4, 31, 40, 69, 73, 74, 78 · Acts to record<br/>(maps A1, A2, C2, D1, E3, F2)"]:::door
  d_reads["72, 101 · Audits and the witness draw<br/>(maps E2, F1)"]:::door
  d_uses["21, 29, 38, 40, 73, 74, 78, 82c · Each needs this ballot<br/>(maps C1, C3, D1, D2, E3)"]:::door
  d_chan["6 · Join each layer's channel<br/>(map A2)"]:::door
  w43["43 · Enter governance acts in the registry"]:::gov
  w13["13 · Put a matter before a federation"]:::gov
  w15["15 · Decide a matter of two or more federations"]:::gov
  w33["33 · File query results with the Secretary"]:::gov
  w20["20 · Reopen a decided matter"]:::gov
  w27["27 · Cast and count a vote"]:::gov
  w10["10 · Cast the federation's decision as delegate"]:::gov
  w24["24 · Hold the quarterly personhood ceremony"]:::gov
  w16["16 · Hold a ballot within a federation"]:::gov
  w12["12 · Hold the annual assembly"]:::gov
  w14["14 · Publish notice of an assembly or ballot"]:::gov
  w16 -->|"the decision, or<br/>none in time"| w10
  w20 -->|"the query's<br/>result"| w33
  w10 -.->|"the federations'<br/>votes"| w15
  w24 -.->|"a code from the<br/>latest ceremony"| w27
  w27 -.->|"votes from three<br/>quarters of the<br/>members (C12 for<br/>73, 74)"| w16
  w16 -->|"if a member<br/>challenges it"| w20
  w13 -->|"the matter to<br/>decide"| w14
  w15 -->|"if a member<br/>challenges it"| w20
  w14 -.->|"valid notice"| w16
  w43 -.->|"the record they<br/>rely on"| d_reads
  w16 -.->|"the body's vote"| d_uses
  d_acts -->|"an entry in the<br/>registry"| w43
  d_chan -.->|"a place in the<br/>channel (C9)"| w13
  d_chan -.->|"a place in the<br/>channel"| w27
  w14 -.->|"notice of the<br/>assembly"| w12
  w20 -->|"the matter is<br/>open again"| w14
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

| Workflow | Starts when | Who acts | Ends with | Made in |
|---|---|---|---|---|
| **10. Cast the federation's decision as delegate**<br>§5.5, §6.4, §7.5 | The federation has decided a matter that goes to a delegate vote, or its window closes without a decision | The federation's delegate | The federation's vote is cast, or the abstention is recorded | Governance platform |
| **12. Hold the annual assembly**<br>§6.2 | At least once each year | The membership, together at one time | The membership has met to submit official documents to Kentucky and the US federal government | Governance platform † |
| **13. Put a matter before a federation**<br>§6.3, §7.3, §9.3, §10.2(j)<br>Also carries 30 | A member has a matter to raise, at any time, or a matter is brought before a standing delegate | Any member of that federation; any member, if the open-questions document is stale (§9.3) | The matter opens for decision on notice | Governance platform |
| **14. Publish notice of an assembly or ballot**<br>§6.5, §8.4<br>Also carries part of 34 | An assembly or ballot is to be held | Office of the Secretary | The notice is in the appropriate channel at least one week before the vote closes | Governance platform |
| **15. Decide a matter of two or more federations**<br>§5.2, §6.6(a)<br>Also carries 7 | A matter concerns two or more federations | The federations, through their delegates | A majority decides, with at least two federations casting | Governance platform |
| **16. Hold a ballot within a federation**<br>§6.6(b), (e)<br>Also carries 19 | A matter opens for decision on notice | Members of the federation | The measure passes or fails, or the ballot is not valid | Governance platform |
| **20. Reopen a decided matter**<br>§2.3, §6.8, §6.10<br>Also carries 22 | A member queries a decision back before the Stack, or documents a harm done by a procedure | Any member; the Stack decides again | The decision changes, or it is reaffirmed and that member may not reopen the same matter for ninety days (whether this holds against a documented harm is open: C13) | Governance platform |
| **24. Hold the quarterly personhood ceremony**<br>§3.2(a), §6.12, §6.13<br>Also carries 25 and 26 | Every quarter | Office of the Vice President; the participants | Each group's signed list of codes is admitted | Governance platform |
| **27. Cast and count a vote**<br>§6.4, §6.11, §6.14, §10.2(j)<br>Also carries 23 and 28 | A ballot is open | Member; anyone can recount | The vote counts, and its stamp is published | Governance platform |
| **33. File query results with the Secretary**<br>§8.3 | A query has a result, such as a reopened matter (20), an audit (72) or an expulsion referral (73) | Office of the Vice President | The office of the Secretary has the result | Governance platform |
| **43. Enter governance acts in the registry**<br>§2.5, §9.5, §18.1<br>Also carries 82a and part of 34 | An act that §9.5 or §18.1 lists happens, or an entry needs a correction | Office of the Secretary | An entry, or a note that corrects one, stands in the registry | Governance platform |

## C. Offices, the Board and the Institute

Fifteen workflows, on three maps.

### C1. Offices and delegates

Each of the five layers has a federation, and each federation fills one office (29): Covenant the President, Governance the Vice President, Substrate the Workspace Administrator, Record the Secretary, and Economy & Information the Treasurer (§8.2 to §8.6). These five delegates are the Board (§7.2). A federation can recall its delegate at any time (21). Two workflows stand apart: the Treasurer's reports (37), and the way that all office work is taken up and logged (17).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map C1. Offices and delegates
  accDescr: The tables of this document give every box and every arrow in words.
  d_cast["10 · Cast the decision as delegate<br/>(map B)"]:::door
  d_asm["12 · The annual assembly<br/>(map B)"]:::door
  d_bal["16 · Hold a ballot<br/>(map B)"]:::door
  d_dues["3 · Pay monthly dues<br/>(map A1)"]:::door
  w21["21 · Recall a delegate"]:::gov
  w36["36 · Submit records to the authorities"]:::gov
  w86["86 · Account for the Institute's finances"]:::gov
  w77b["77b · Disclose a delegate's conflict of interest"]:::gov
  w17["17 · Take up office work and log it"]:::gov
  w37["37 · Send the Treasurer's reports to the Secretary"]:::gov
  w29["29 · Fill a federation's office"]:::gov
  d_asm -->|"the documents to<br/>submit"| w36
  d_bal -.->|"the federation's<br/>choice"| w29
  w29 -.->|"a delegate to sign"| d_asm
  w21 -->|"if the delegate is<br/>recalled"| w29
  d_cast ~~~ w37
  d_bal -.->|"a majority of votes<br/>cast"| w21
  w37 ~~~ w17
  d_dues -->|"the report and the<br/>dues"| w86
  w29 -.->|"a delegate to sign"| w36
  d_cast -->|"if cast against the<br/>decision, or<br/>without one"| w21
  w36 ~~~ d_dues
  w29 -.->|"a delegate in<br/>office"| d_cast
  w77b -.->|"if the delegate<br/>holds an interest<br/>(C23)"| d_cast
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### C2. What the Board does

The Board acts by written consent (31). The texts give it two acts by name: the governance venue (9) and the conflict-of-interest policy (77c).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map C2. What the Board does
  accDescr: The tables of this document give every box and every arrow in words.
  d_off["29 · Offices filled<br/>(map C1)"]:::door
  d_cast["10 · Cast the decision as delegate<br/>(map B)"]:::door
  d_coi["77b · Disclose an interest<br/>(map C1)"]:::door
  d_cer["24 · The personhood ceremony<br/>(map B)"]:::door
  d_reo["20, 43 · Record it; it can be reopened<br/>(map B)"]:::door
  w31["31 · Take Board action by written consent"]:::gov
  w9["9 · Designate or change the governance venue"]:::gov
  w77c["77c · Adopt the conflict-of-interest policy"]:::gov
  w31 -.->|"stand-ins,<br/>first ceremony<br/>only"| d_cer
  w31 -.->|"the Board's<br/>action (C14)"| w77c
  d_cast -.->|"the<br/>federations'<br/>decisions"| w77c
  w31 -.->|"the Board's<br/>action (C14)"| w9
  d_cast -.->|"the<br/>federations'<br/>decisions"| w9
  d_off -.->|"directors in<br/>office"| w31
  d_coi -.->|"if a director<br/>holds an<br/>interest"| w31
  w31 -->|"if it is a<br/>bootstrap act"| d_reo
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### C3. Occasional events

These start only when something happens: global communications fail (32), a delegate has a cost to cover (81), a member asks to see the books (77a), the Institute is to dissolve (76), or the qualified members of a federation assign its letter of relinquishment (82c).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart LR
  accTitle: Map C3. Occasional events
  accDescr: The tables of this document give every box and every arrow in words.
  w32[/"32 · Call and fund an in-person Board meeting"/]:::out
  w81["81 · Indemnify a delegate"]:::gov
  w76["76 · Designate a successor steward"]:::gov
  w82c["82c · Deliver a letter of relinquishment"]:::gov
  w77a["77a · Inspect the Institute's books and records"]:::gov
  d_fin["86 · The Institute's finances<br/>(map C1)"]:::door
  d_multi["15 · Decide between federations<br/>(map B)"]:::door
  d_bal["16 · Hold a ballot<br/>(map B)"]:::door
  w32 -->|"the funding"| d_fin
  w81 -->|"if the Institute<br/>pays a cost"| d_fin
  d_multi -.->|"the membership's<br/>decision"| w76
  d_bal -.->|"the members assign<br/>the task"| w82c
  classDef out fill:#eeeeee,stroke:#666666,stroke-width:2px,color:#191919
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### The workflows of area C

| Workflow | Starts when | Who acts | Ends with | Made in |
|---|---|---|---|---|
| **9. Designate or change the governance venue**<br>§5.4, §7.5 | A venue must be designated or changed | The Board, each delegate casting their federation's decision | A venue is in force; a proprietary one only as a named interim with a committed exit | Governance platform † |
| **17. Take up office work and log it**<br>§6.6(c) | A federation's office has work to do | Members of the federation and its RAND channel, as volunteers | The work is done, and the log says who completed what | Governance platform |
| **21. Recall a delegate**<br>§5.5, §6.9 | A federation moves to recall its delegate; no cause is needed | The federation that orders the office | The delegate is recalled at once, or stays | Governance platform |
| **29. Fill a federation's office**<br>§7.2, §7.3 | A term of up to one year ends, or the office is vacant | The federation that orders the office | A delegate holds the office for a term of up to one year; no delegate serves more than five terms | Governance platform |
| **31. Take Board action by written consent**<br>§7.4, §18.3 | The Board has an action to take | The directors; a majority in office is a quorum, and during bootstrap an act needs a majority of those in office | The action is taken and recorded | Governance platform † |
| **32. Call and fund an in-person Board meeting**<br>§7.4, §8.4<br>Also carries part of 34 | Global internet and telecommunication systems fail, and the Board must act in person | Office of the Secretary issues the notice; office of the Treasurer authorizes the funding | Thirty days' notice and the funding are given | Outside the software † |
| **36. Submit records to the authorities**<br>§6.2, §7.3, §8.4 | An authority of §1.2 requires records, or the annual assembly has documents to submit (12) | Office of the Secretary; a delegate signs | The authority has the records | Governance platform |
| **37. Send the Treasurer's reports to the Secretary**<br>§8.5 | A report is due (the bylaws set no date) | Office of the Treasurer | The office of the Secretary has the report | Governance platform |
| **76. Designate a successor steward**<br>§15.3 | The Institute is to dissolve | The membership | A successor steward for all assets and intellectual property is designated before dissolution completes | Governance platform |
| **77a. Inspect the Institute's books and records**<br>§16.2 | A member gives reasonable notice | Member; the office of the Secretary keeps the books | The member has inspected them | Governance platform † |
| **77b. Disclose a delegate's conflict of interest**<br>§16.3 | A delegate holds an interest in a matter before them | The delegate; the office of the Secretary records it | The disclosure is on record, and the delegate abstains where the interest conflicts | Governance platform |
| **77c. Adopt the conflict-of-interest policy**<br>§7.5, §16.3 | The Board has no such policy in force, or changes it | The Board, each delegate casting their federation's decision; the office of the Secretary keeps the policy | The policy is adopted and kept | Governance platform † |
| **81. Indemnify a delegate**<br>§16.5 | A delegate has a cost that the law lets the Institute cover | The Institute (no office is named) | The delegate is indemnified as far as the law permits | Governance platform † |
| **82c. Deliver a letter of relinquishment**<br>§18.2, §18.4 | The qualified members of a federation assign the task | The qualified members of each federation assign it (who delivers it is not stated) | The founders have that federation's letter; the Bootstrap Board is dissolved as each federation does this | Governance platform |
| **86. Account for the Institute's finances**<br>§8.5, §16.1 | Money comes in or goes out, and the calendar year ends | Office of the Treasurer | The Institute's finances are accounted for | Governance platform |

## D. Change the texts and the code

Ten workflows, on three maps.

### D1. Amendments

Under Article XVII, both texts change only by a ballot in each federation, on notice (14, 16). For the specification, the reasons must be merged in Governance RAND first, and the conformance suite must pass on the amended text (40). For the bylaws, adopted RAND documentation or the records of §9.5 must call for the change (78). The covenant (LBTAS) is also amended only under Article XVII (§9.8). During bootstrap, a bootstrap act (31) can stand in for that route (§18.3).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart LR
  accTitle: Map D1. Amendments
  accDescr: The tables of this document give every box and every arrow in words.
  d_fail["51 · Resolve a failing suite<br/>(map D3)"]:::door
  d_regin["43 · The registry<br/>(map B)"]:::door
  d_rec["43, 20 · Record it; it can be reopened<br/>(map B)"]:::door
  d_rand["11 · Decide a RAND pull request<br/>(map D2)"]:::door
  d_suite["88 · Run the conformance suite<br/>(map D3)"]:::door
  d_nb["14, 16 · Notice and ballot<br/>(map B)"]:::door
  d_plat["89 · Build the platform<br/>(map D2)"]:::door
  w78["78 · Amend the bylaws"]:::gov
  w40["40 · Amend the JFA specification"]:::gov
  d_rand -.->|"reasons merged in<br/>Governance RAND"| w40
  d_regin -->|"if records call<br/>for a change"| w78
  d_nb -.->|"notice and a<br/>majority"| w40
  w78 -->|"if adopted, or if<br/>challenged"| d_rec
  w40 -->|"if adopted, or if<br/>challenged"| d_rec
  d_rand -->|"adopted RAND<br/>documentation"| w78
  d_nb -.->|"notice and a<br/>majority"| w78
  d_suite -.->|"a pass on the<br/>amended text"| w40
  d_fail -->|"if the text must<br/>change"| w40
  w78 -->|"if the ontology<br/>changes"| d_plat
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

One arrow is left out on purpose. §17.1 lets the records of §9.5 call for an amendment of either text, but §9.2 asks for reasons merged in Governance RAND before the specification can change. The companion's best call on that conflict (C16) is that §9.2 is the narrower rule, so no arrow runs from 43 to 40.

§17.1 also sets a six-month probation. The text can be read to apply it to every amendment of the bylaws (78), or only to one that the records of §9.5 call for. It doesn't say whether the probation comes before the ballot or after adoption. Whether it applies to the specification (40) is part of C16; the companion's best call is that it does, after adoption.

### D2. Research, guidelines and the platform

A RAND pull request (11) can lead to an amendment, to a guideline of the Treasurer (38) or to a change in the pattern of the governance platform (89). Prosumer tools (68a) stand apart.

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map D2. Research, guidelines and the platform
  accDescr: The tables of this document give every box and every arrow in words.
  d_conv["53 · Lessons of convenings<br/>(map F4)"]:::door
  d_bal["16 · Hold a ballot<br/>(map B)"]:::door
  d_spec["40 · Amend the JFA specification<br/>(map D1)"]:::door
  d_by["78 · Amend the bylaws<br/>(map D1)"]:::door
  w68a[["68a · Submit a prosumer tool"]]:::rep
  w89["89 · Build the governance platform to its pattern"]:::gov
  w38["38 · Adopt the Treasurer's guidelines"]:::gov
  w11[["11 · Submit, test and decide a RAND pull request"]]:::rep
  w11 -->|"the pattern, set<br/>or changed"| w89
  d_by -->|"if the ontology<br/>changes"| w89
  w11 -.->|"reasons merged in<br/>Governance RAND"| d_spec
  d_conv -->|"the lessons"| w11
  w11 -->|"adopted RAND<br/>documentation"| d_by
  w11 -->|"a guideline to<br/>adopt"| w38
  d_bal -.->|"the federation's<br/>vote"| w38
  classDef rep fill:#ebe6fc,stroke:#6a4ce2,stroke-width:2px,color:#191919
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### D3. The conformance suite and the open questions

The conformance suite is the set of tests that checks the JFA specification against itself (§1.7, §9.13). Anyone can run it (88). A failure goes on record, for example as an open question (41), and stays before the Governance Federation (51) until the suite is repaired (50) or the specification is amended (40).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map D3. The conformance suite and the open questions
  accDescr: The tables of this document give every box and every arrow in words.
  w88[["88 · Run the conformance suite"]]:::rep
  w51["51 · Resolve a failing conformance suite"]:::gov
  w50["50 · Repair the conformance suite"]:::gov
  w41[["41 · Keep the open-questions document"]]:::rep
  d_spec["40 · Amend the JFA specification<br/>(map D1)"]:::door
  d_reo["20 · Reopen a decided matter<br/>(map B)"]:::door
  d_raise["13 · Put a matter before a federation<br/>(map B)"]:::door
  w88 -.->|"a pass on the<br/>amended text"| d_spec
  w88 -->|"if the suite fails<br/>on the current text"| w51
  w88 -->|"if the suite fails<br/>on the current text"| w41
  w51 -->|"if the text must<br/>change"| d_spec
  w51 -->|"if the suite must<br/>be repaired"| w50
  d_reo -->|"if it raises a<br/>question"| w41
  w41 -->|"if the document<br/>goes stale"| d_raise
  classDef rep fill:#ebe6fc,stroke:#6a4ce2,stroke-width:2px,color:#191919
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### The workflows of area D

| Workflow | Starts when | Who acts | Ends with | Made in |
|---|---|---|---|---|
| **11. Submit, test and decide a RAND pull request**<br>§5.6, §6.6(d), §11.1, §12.6(a)<br>Also carries 18 and 68b | Someone submits a hypothesis or proof as a pull request | Contributors; RAND channel members with pull requests on the same chain, who get the vote; the federation of scientists working on the subject | The pull request is merged or refused | Repository |
| **38. Adopt the Treasurer's guidelines**<br>§8.5, §11.6(a); standard, Terms: Specialized federation | The office of the Treasurer has developed a guideline for exchanges, mutual credit or specialized federations | Economy & Information Federation | The guideline is adopted and binds, or is not adopted | Governance platform |
| **40. Amend the JFA specification**<br>§8.4, §9.2, §9.16, §17.1<br>Also carries 49 | The Governance Federation brings an amendment whose reasons are merged in Governance RAND | The members of each federation; the office of the Secretary merges | The amendment is adopted and merged, or not adopted; each federation needs a majority, and the conformance suite must pass on the amended text | Governance platform |
| **41. Keep the open-questions document**<br>§9.3, §9.18 | A query raises a question, or the conformance suite fails against the current specification | The Institute (no office is named) | The question stays visible until it is solved | Repository † |
| **50. Repair the conformance suite**<br>§9.17 | A member proposes a repair that changes no identifier, anchor or binding | Any member proposes (who applies it is not stated) | The repair is made in the open, without a ballot | Governance platform |
| **51. Resolve a failing conformance suite**<br>§9.18 | The suite fails against the current specification | Governance Federation Channel | The suite is repaired, or the specification is amended | Governance platform |
| **68a. Submit a prosumer tool**<br>§12.1 | Someone has built a tool | The Volunteer Federation, or anyone who submits | The tool is in the tools repository | Repository |
| **78. Amend the bylaws**<br>§8.3, §8.4, §9.8, §17.1 | Adopted RAND documentation, or records under §9.5, call for a change to the bylaws or to the covenant (LBTAS) | The members of each federation; the office of the Secretary merges | The amendment is adopted and merged, or not adopted; each federation needs a majority | Governance platform |
| **88. Run the conformance suite**<br>§9.2, §9.15, §9.17 | Anyone chooses to run it, or an amended text must be checked | Any member, or anyone outside the Institute | A result that others can reproduce, published with the counts of bound and unbound invariants | Repository † |
| **89. Build the governance platform to its pattern**<br>§6.10, §8.3, §8.6 | Governance RAND sets or changes the pattern, or an amendment of the bylaws (78) changes the ontology that the software is based on | Office of the Workspace Administrator | The platform matches the pattern | Governance platform |

## E. Ratings, claims and discipline

Fourteen workflows, on three maps.

### E1. Ratings and claims

After an exchange, both parties rate each other (46). Ratings can lead a seller to ask for escrow (trust) or to accept credit (faith). A claim (61) goes where §10.10 sends it: for example, to the operator (54), to the witnesses (64) or to the Record Federation (16).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map E1. Ratings and claims
  accDescr: The tables of this document give every box and every arrow in words.
  d_rules["106 · The platform's rules<br/>(map F2)"]:::door
  d_wit["101 · Hire two witnesses<br/>(map F1)"]:::door
  d_att["65 · Attest delivery<br/>(map F1)"]:::door
  d_tr["107, 108, 109 · A trade<br/>(map F3)"]:::door
  d_bal["16 · Hold a ballot<br/>(map B)"]:::door
  d_next["107, 108 · The next trade<br/>(map F3)"]:::door
  w61{{"61 · File a claim of covenant breach"}}:::cov
  w54{{"54 · Decide a claim between prosumers"}}:::cov
  w46{{"46 · Rate each other and answer claims"}}:::cov
  w58{{"58 · Rate an adjudicator"}}:::cov
  w47{{"47 · Release a ratings record to another platform"}}:::cov
  w64{{"64 · Decide a claim by the witness bench"}}:::cov
  w63(["63 · Disclose a witness's interest and stand aside"]):::sub
  d_rules -.->|"the default dispute<br/>window, if the<br/>protocol sets none"| w61
  w61 -->|"prosumer against<br/>prosumer, on one<br/>instance"| w54
  d_wit -.->|"the assigned witnesses"| w64
  w61 -->|"if decided by vote"| d_bal
  w54 -->|"the adjudicator's<br/>conduct"| w58
  d_next ~~~ d_rules
  w63 -.->|"if a witness has an<br/>interest"| w64
  w46 -->|"if ratings lead to<br/>trust or faith"| d_next
  w63 -.->|"if a witness has an<br/>interest"| d_att
  d_tr -->|"the exchange to rate"| w46
  w61 -->|"if witnesses decide"| w64
  w64 -->|"the adjudicator's<br/>conduct"| w58
  w46 -.->|"ratings received"| w47
  w64 -->|"if the witnesses split"| d_wit
  classDef cov fill:#fce8f0,stroke:#cf4a82,stroke-width:2px,color:#191919
  classDef sub fill:#fdeadf,stroke:#d4551a,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

Some claims have no arrow, because §10.10 names no body for them: it says "the covenant", "portability and covenant" or "these bylaws", or it leaves the pair out. A claim against a federation is decided "by vote", but §10.10 doesn't say whose vote; the map draws it to 16.

### E2. Reports and audits

A reported copyleft violation (60) or a challenged switch to credit (69) leads to an audit (72). The office of the Secretary investigates captured votes (35). Both an audit and an investigation can end in a referral for expulsion (73). Prosumers and orchestrators can report an operator that breaks the credit gate (70).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map E2. Reports and audits
  accDescr: The tables of this document give every box and every arrow in words.
  w60["60 · Report and resolve a copyleft violation"]:::gov
  w70["70 · Report an operator that breaks the credit gate"]:::gov
  w35["35 · Investigate the capture of prosumer votes"]:::gov
  w72["72 · Audit a member's records and code"]:::gov
  d_votes["27, 57 · Votes cast or blocked<br/>(maps A2, B)"]:::door
  d_sw["69 · Switch to credit<br/>(map F2)"]:::door
  d_regin["43 · The registry<br/>(map B)"]:::door
  d_file["33 · File query results<br/>(map B)"]:::door
  d_ref["73 · Decide an expulsion referral<br/>(map E3)"]:::door
  d_sw -->|"if a condition is<br/>not met"| w70
  d_sw -->|"if the conditions<br/>are challenged"| w72
  w60 -->|"the reported<br/>violation"| w72
  d_regin -.->|"the registry to<br/>check against"| w72
  d_votes -->|"if votes may be<br/>captured (C15)"| w35
  w72 -->|"the audit's result"| d_file
  w72 -->|"evidence for a<br/>referral"| d_ref
  w35 -->|"grounds for<br/>referral (C15)"| d_ref
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### E3. Expulsion and readmission

Anyone with evidence of a violation can refer a party (73). The Governance Federation decides. An expelled member can petition the Covenant Federation to come back (74).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map E3. Expulsion and readmission
  accDescr: The tables of this document give every box and every arrow in words.
  d_br["24, 27, 57, 106 · Breaches named in the bylaws<br/>(maps A2, B, F2)"]:::door
  d_reg["43 · The registry<br/>(map B)"]:::door
  d_found["35, 72 · Investigations and audits<br/>(map E2)"]:::door
  d_bal["16 · Hold a ballot<br/>(map B)"]:::door
  d_file["33 · File query results<br/>(map B)"]:::door
  w62[/"62 · Report a crime to local authorities"/]:::out
  w74["74 · Petition for readmission"]:::gov
  w73["73 · Decide an expulsion referral"]:::gov
  d_bal -.->|"the Covenant<br/>Federation's<br/>vote"| w74
  w73 -->|"the referral's<br/>result"| d_file
  w74 -->|"if the member<br/>is readmitted"| d_reg
  w73 -->|"if the expelled<br/>party petitions"| w74
  d_bal -.->|"the Governance<br/>Federation's<br/>vote"| w73
  d_br -->|"grounds for<br/>referral"| w73
  d_found -->|"evidence for a<br/>referral (C15<br/>for 35)"| w73
  w62 -->|"if a crime is<br/>not reported"| w73
  w73 -->|"if the party is<br/>expelled"| d_reg
  classDef out fill:#eeeeee,stroke:#666666,stroke-width:2px,color:#191919
  classDef gov fill:#e3effc,stroke:#257de0,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

One arrow is left out on purpose. §14.3 lets the voters read covenant ratings in an expulsion, but Line 9 of the standard says that reputation decides trust or faith and "nothing else". The companion records that as a doubtful conflict (S5), and §17.2 says that the specification controls, so no arrow runs from 46 to 73. The companion's best call leaves one narrow use: −1 comments as evidence of a named harm.

### The workflows of area E

| Workflow | Starts when | Who acts | Ends with | Made in |
|---|---|---|---|---|
| **35. Investigate the capture of prosumer votes**<br>§6.11, §8.4, §10.2(j) | Prosumers' votes may have been withheld, cast or directed by someone else, or multiplied, sold or lent | Office of the Secretary | The investigation has a result, which can be grounds for referral | Governance platform |
| **46. Rate each other and answer claims**<br>§9.10(b) to (d), §10.1(e), §10.2(d)<br>Also carries 45 and 102 | Two parties exchange goods, services or information, or a host serves someone | Both parties | Both ratings stand, each claim can be answered, and a dismissal shows as a note | Covenant API |
| **47. Release a ratings record to another platform**<br>§9.10(e); standard, Covenant layer, orchestration tier | A prosumer wants their ratings read on another platform | Prosumer | The ratings go to the other platform | Covenant API † |
| **54. Decide a claim between prosumers**<br>§10.2(d), §10.10(a) | A prosumer files a claim against another prosumer on the same instance (across instances: 64) | The operator | The claim is decided, and any remedy is carried out | Covenant API |
| **58. Rate an adjudicator**<br>§8.2, §9.10(c), §10.5 | An adjudicator has decided a claim | The users involved; the adjudicator can answer | The adjudicator's conduct is rated | Covenant API |
| **60. Report and resolve a copyleft violation**<br>§3.3(e), §10.9 | A member reports an apparent violation | Any member; the office of the Vice President audits; the Institute seeks compliance where it holds the copyright | The party complies, or the Institute takes legal action as a last resort; an instance that does not publish its source also fails §3.3(e), a condition of membership | Governance platform |
| **61. File a claim of covenant breach**<br>§8.2, §8.4, §10.6, §10.10 | A party says that another broke the covenant | The party with the claim; the office of the Secretary documents the dispute | The claim is where §10.10 sends it | Covenant API |
| **62. Report a crime to local authorities**<br>§10.10 | An operator or orchestrator identifies a crime | Its legal representation, immediately | The local authorities have the report | Outside the software |
| **63. Disclose a witness's interest and stand aside**<br>§10.14 | A witness holds an interest in a party to a matter before it | Witness | The interest is disclosed, and the witness stands aside where it conflicts | Substrate market † |
| **64. Decide a claim by the witness bench**<br>§10.2(d), §10.10, §10.15 | Someone files a claim that §10.10 gives to witnesses | The witnesses; a third joins if they split | A majority decides the claim, and any remedy is carried out | Covenant API |
| **70. Report an operator that breaks the credit gate**<br>§13.1 | An operator is out of compliance with §13.1 | Any prosumer or orchestrator | The reporter's federation has the report | Governance platform † |
| **72. Audit a member's records and code**<br>§8.3, §10.9, §10.11, §13.3, §14.2 | Someone asks for an audit | Office of the Vice President; the office of the Secretary stores it | The audit is stored, the requester has a copy, and the next steps are set | Governance platform |
| **73. Decide an expulsion referral**<br>§6.6(e), §14.1, §14.3, §14.4 | Anyone with evidence of a violation refers a party | Governance Federation Channel decides; the office of the Vice President removes the party | The party is expelled, with a note in the registry, or is not expelled | Governance platform |
| **74. Petition for readmission**<br>§6.6(e), §8.2, §14.5 | A party expelled from the Stack (73), or from a platform, an orchestrator or a federation, petitions | Covenant Federation; the office of the President runs the procedure | The member is reinstated, denied or barred | Governance platform |

## F. Markets and orchestrations

Seventeen workflows, on four maps.

### F1. Compute and witnesses

Device owners put spare capacity on offer (112) at their own price (115). Operators and orchestrators buy storage and processing there, or provide their own (113). Users sign up as witnesses (100), each operator and orchestrator hires two of them at random (101), and only witnesses attest delivery (65).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map F1. Compute and witnesses
  accDescr: The tables of this document give every box and every arrow in words.
  w113(["113 · Buy or provide storage and processing"]):::sub
  w101(["101 · Hire and pay two random witnesses"]):::sub
  w115(["115 · Set a price with cost tools"]):::sub
  w112(["112 · Join the compute market with a device"]):::sub
  w65(["65 · Attest delivery of an exchange"]):::sub
  w100(["100 · Sign up to the witness pool"]):::sub
  d_lapse["4 · Record a lapse<br/>(map A1)"]:::door
  d_int["63 · Disclose a witness's interest<br/>(map E1)"]:::door
  d_tr["107, 108, 109 · A trade<br/>(map F3)"]:::door
  d_bench["64 · Decide a claim by the witness bench<br/>(map E1)"]:::door
  d_join["1 · Join as an operator or orchestrator<br/>(map A1)"]:::door
  d_rules["106 · The platform's rules<br/>(map F2)"]:::door
  d_reg["43 · The registry<br/>(map B)"]:::door
  w112 -.->|"capacity on<br/>offer, if they<br/>buy"| w113
  w101 -.->|"the hired<br/>witnesses"| w65
  d_bench -->|"if the<br/>witnesses split"| w101
  w100 -.->|"a pool to draw<br/>from"| w101
  w101 -.->|"the assigned<br/>witnesses"| d_bench
  d_int -.->|"if a witness<br/>has an interest"| w65
  w113 ~~~ d_reg
  w101 -->|"if fewer than<br/>two are<br/>independent"| d_lapse
  d_join -->|"two witnesses<br/>to hire"| w101
  w112 -->|"the owner's<br/>price"| w115
  d_reg -.->|"the seed of the<br/>draw"| w101
  w65 -.->|"attested<br/>delivery (S3<br/>for 108, 109)"| d_tr
  d_rules -.->|"the witnessing<br/>fee (C19)"| w101
  d_rules -.->|"the delivery<br/>commitment,<br/>where no<br/>orchestrator<br/>carries the<br/>trade"| w65
  w115 -.->|"a price to pay,<br/>if they buy"| w113
  classDef sub fill:#fdeadf,stroke:#d4551a,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### F2. Deployments

Every deployment starts in escrow (105), under rules that the platform publishes (106). It can move on to credit only when the operator has built the capacity, the local authorizations (or a finding that none is required) are published, and the prosumers have ratified the decision in a vote held for thirty days. Notice follows that vote, and the switch can take effect at least thirty days after the notice (69).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart LR
  accTitle: Map F2. Deployments
  accDescr: The tables of this document give every box and every arrow in words.
  w105("105 · Start a deployment in escrow"):::plat
  w106("106 · Publish the platform's rules"):::plat
  w69("69 · Switch a deployment from escrow to credit"):::plat
  d_wit["101 · Hire two witnesses<br/>(map F1)"]:::door
  d_claim["61 · File a claim<br/>(map E1)"]:::door
  d_att["65 · Attest delivery<br/>(map F1)"]:::door
  d_cr["108 · Trade on credit<br/>(map F3)"]:::door
  d_reg["43 · The registry<br/>(map B)"]:::door
  d_chk["70, 72 · Report it, or ask for an audit<br/>(map E2)"]:::door
  d_join["1 · Join as an operator<br/>(map A1)"]:::door
  d_ref["73 · Decide an expulsion referral<br/>(map E3)"]:::door
  d_esc["107 · Trade in escrow<br/>(map F3)"]:::door
  w106 -.->|"the delivery<br/>commitment, where<br/>no orchestrator<br/>carries the trade"| d_att
  w69 -->|"the notice"| d_reg
  w106 -->|"if custody is not<br/>disclosed"| d_ref
  w106 -.->|"the witnessing<br/>fee (C19)"| d_wit
  w69 -.->|"credit only after<br/>the switch"| d_cr
  w105 -->|"who holds the<br/>funds"| w106
  w105 -.->|"a deployment in<br/>escrow"| w69
  w105 -->|"the prompt to<br/>federate"| d_join
  w106 -.->|"the default<br/>dispute window,<br/>if the protocol<br/>sets none"| d_claim
  w69 -->|"if a condition is<br/>not met, or is<br/>challenged"| d_chk
  w105 -.->|"a running<br/>deployment"| d_esc
  classDef plat fill:#def5ee,stroke:#008f73,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### F3. Trades

A trade runs in escrow (107), on credit (108) or between two communities (109). Every kind needs attested delivery, leads to ratings, and counts as the recorded trade that lets a prosumer into governance.

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map F3. Trades
  accDescr: The tables of this document give every box and every arrow in words.
  d_rec["2, 57, 116 · Governance access, and orchestrations<br/>(maps A2, F4)"]:::door
  d_all["107, 108, 109 · Any of these trades<br/>(this map)"]:::door
  d_rate["46 · Rate each other<br/>(map E1)"]:::door
  d_dep["105 · Start a deployment<br/>(map F2)"]:::door
  d_sw["69 · Switch to credit<br/>(map F2)"]:::door
  d_att["65 · Attest delivery<br/>(map F1)"]:::door
  w108("108 · Trade on credit within the debt limit"):::plat
  w55("55 · Annotate a default by its kind"):::plat
  w109("109 · Trade between two communities"):::plat
  w107("107 · Trade in escrow"):::plat
  d_all -.->|"the recorded trade"| d_rec
  w108 -->|"if the debt defaults"| w55
  d_dep -.->|"a running deployment"| w107
  d_att -.->|"attested delivery (S3<br/>for 108, 109)"| d_all
  w107 -.->|"a newcomer's first<br/>trades"| w108
  d_sw -.->|"credit only after the<br/>switch"| w108
  d_all -->|"the exchange to rate"| d_rate
  classDef plat fill:#def5ee,stroke:#008f73,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### F4. Orchestrations and convenings

Recorded trades prove the streams that an orchestrator combines (116). Operators may join or leave (52), the orchestrator convenes them (53), and each convening keeps its record (8) and publishes its lessons (11).

```mermaid
%%{init: {"elk": {"lineHops": false}, "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "wrappingWidth": 160, "padding": 9}}}%%
flowchart TD
  accTitle: Map F4. Orchestrations and convenings
  accDescr: The tables of this document give every box and every arrow in words.
  w116("116 · Form a regional or cultural orchestration"):::plat
  w52("52 · Join or leave an orchestration or convening"):::plat
  w53("53 · Convene the operators of an orchestration"):::plat
  w8("8 · Keep and syndicate records of proceedings"):::plat
  d_tr["107, 108, 109 · Recorded trades<br/>(map F3)"]:::door
  d_rand["11 · RAND pull requests<br/>(map D2)"]:::door
  d_tr -.->|"exchanges that<br/>prove the streams"| w116
  w116 -.->|"an orchestration to<br/>join"| w52
  w52 -.->|"the operators who<br/>joined"| w53
  w53 -->|"the record"| w8
  w53 -->|"the lessons"| d_rand
  classDef plat fill:#def5ee,stroke:#008f73,stroke-width:2px,color:#191919
  classDef door fill:transparent,stroke:#8a8a8a,stroke-width:1.5px,stroke-dasharray:5 4
```

### The workflows of area F

| Workflow | Starts when | Who acts | Ends with | Made in |
|---|---|---|---|---|
| **8. Keep and syndicate records of proceedings**<br>§5.3, §10.12(6) | Operators or orchestrators hold a proceeding, such as a convening | Operators and orchestrators | An append-only record is kept and syndicated | Operator or orchestrator platform † |
| **52. Join or leave an orchestration or convening**<br>§10.1(b), §10.2(b), §10.12(1) | An operator chooses to join or leave | Operator | The operator is in or out | Operator or orchestrator platform |
| **53. Convene the operators of an orchestration**<br>§10.1(c), §10.12<br>Also carries 93 | An orchestrator calls a convening and publishes its agenda | Orchestrator; the operators who attend | The record is kept, and the lessons are published in the RAND channels | Operator or orchestrator platform |
| **55. Annotate a default by its kind**<br>§10.2(e) | A prosumer's debt goes into default | Operator | The default stands on the record as deceased, departed, adjudicated or unknown | Operator or orchestrator platform |
| **65. Attest delivery of an exchange**<br>§10.16; standard, Terms: Witness | An exchange waits for delivery | The witnesses only | Delivery is attested and the payments are released, or every spend reverts | Substrate market † |
| **69. Switch a deployment from escrow to credit**<br>§8.4, §10.2(f), §13.1, §13.2; standard, Line 10<br>Also carries 71 and part of 34 | An operator decides to move beyond escrow | Operator; the prosumers, who vote for thirty days before the notice; the office of the Secretary records the notice | The three conditions are true, thirty days' notice has passed, and the switch takes effect | Operator or orchestrator platform |
| **100. Sign up to the witness pool**<br>Standard, Terms: Witness | A user wants to provide witnessing | User | The user is in the pool | Substrate market † |
| **101. Hire and pay two random witnesses**<br>§3.3(c), §10.2(h), §10.14, §10.15; standard, Terms: Witness | An operator or orchestrator needs its two witnesses, or witnesses split on a claim and a third must be drawn (64) | Operator or orchestrator; the market draws the witnesses and pays them | Two independent witnesses are assigned and paid through the market; or a third witness is assigned for that one dispute | Substrate market |
| **105. Start a deployment in escrow**<br>§3.2(b), §10.2(a), §13.1; standard, Terms: Deployment, Line 10 | An operator sets up JFA software for a community | Operator | The community can trade in escrow on a running instance | Operator or orchestrator platform |
| **106. Publish the platform's rules**<br>§10.2(g), §10.6, §10.14, §10.16<br>Also carries 56 and 67 | An operator or orchestrator sets or changes terms that its rules must carry | Operator or orchestrator | The rules are published: who holds prosumers' funds, on what terms and how a prosumer recovers them; the default dispute window; the witnessing fee; and, where no orchestrator carries the trade, the delivery commitment | Operator or orchestrator platform |
| **107. Trade in escrow**<br>§10.16, §13.1; standard, Terms: Escrow, Line 10<br>Also carries 83 | A buyer agrees to a trade and pays in advance | Buyer, seller, the third party that holds the payment, and the witnesses | The payment is released once the witnesses attest delivery, or it reverts | Operator or orchestrator platform |
| **108. Trade on credit within the debt limit**<br>§10.16, §13.1(3), §13.4; standard, Terms: Faith, Line 1<br>Also carries 83 | A seller accepts the buyer's IOU in a hybrid or full credit deployment | Buyer and seller; the witnesses attest delivery | The buyer's balance goes down and the seller's goes up by the same amount, or both revert | Operator or orchestrator platform |
| **109. Trade between two communities**<br>§10.16; standard, Line 5 | A prosumer asks an orchestrator to carry an exchange with another community, under the orchestrator's transport offer, which sets the delivery commitment | Two prosumers, an orchestrator and the witnesses | Both payments and the fees take effect together, or all revert | Operator or orchestrator platform |
| **112. Join the compute market with a device**<br>§4.5(a); standard, Substrate layer | A device owner offers unused capacity | Device owner | The device's capacity is on offer | Substrate market |
| **113. Buy or provide storage and processing**<br>§10.4 | An operator or orchestrator needs storage and processing | Operator or orchestrator | They are bought from a federated substrate market, or self-provided | Substrate market |
| **115. Set a price with cost tools**<br>§12.3, §12.4 | A producer offers a substrate or record-layer service | The producer, for example a device owner or a witness | The price is set, above or below cost, with the margin visible by default; a record-layer price is based on the cost of electricity plus the margin | Substrate market |
| **116. Form a regional or cultural orchestration**<br>§10.1(b) | Exchanges in the registry prove connection streams | Orchestrator | There is an orchestration that any operator may join or leave | Operator or orchestrator platform |

## What the others depend on

These workflows are needed by three or more others, so an open point in one of them can hold up the rest.

| Workflow | Needed by | Also starts |
|---|---|---|
| **16. Hold a ballot within a federation** | 21, 29, 38, 40, 73, 74, 78, 82c | 10, 20 |
| **14. Publish notice of an assembly or ballot** | 12, 16, 40, 78 | - |
| **29. Fill a federation's office** | 10, 12, 31, 36 | - |
| **10. Cast the federation's decision as delegate** | 9, 15, 77c | 21 |
| **31. Take Board action by written consent** | 9, 24, 77c | 20, 43 |
| **65. Attest delivery of an exchange** | 107, 108, 109 | - |
| **106. Publish the platform's rules** | 61, 65, 101 | 73 |
| **107, 108 or 109: any one kind of trade** | 2, 57, 116 (and 107 by 108) | 46 (and 55 from 108) |

- **Notice, votes and the ceremony stand behind the ballots.** A ballot (16) is valid only with notice (14) and votes from three quarters of the members (27), and a vote counts only with a code from the latest ceremony (24). So 14, 24 and 27 stand behind nearly everything that a federation decides. One exception is certain: a petition is denied if no one votes (§14.5(d)). Whether the turnout rule covers expulsions and petitions (73, 74) is open (C12).
- **The registry is where the most arrows end.** Nine workflows send an entry to 43: 1, 2, 4, 31, 40, 69, 73, 74 and 78.
- **Two reach further than their arrows show.** Work given to any of the five offices is taken up and logged through 17 (§6.6(c)). The other 40 workflows on the governance platform need the platform that 89 builds (§8.6). Those arrows would hide all the rest, so they are not drawn.
- **Besides 17, three have no arrow.** Apart from those links to 17 and 89, the texts tie 37, 68a and 77a to no other workflow.

## Left off the map

### Required, but part of another workflow

These 21 rows are steps or forms of a workflow on the map. Whoever makes that workflow makes them with it. Row 34 is split between four workflows, and 83 opens either of two.

| Row | Name | Made inside | Why |
|---|---|---|---|
| 5 | Readmit a lapsed member | 1. Join as an operator or orchestrator | It is the path of a new member, run again (§3.4). |
| 7 | Inform the Stack and gather its input | 15. Decide a matter of two or more federations | It is a step of deciding a matter that spans layers (§5.2). |
| 18 | Vote on merging a pull request | 11. Submit, test and decide a RAND pull request | The vote is always about a pull request, and its result is the merge or the refusal (§6.6(d)). |
| 19 | Decide a matter given to one body | 16. Hold a ballot within a federation | It is the same ballot, with no delegate vote after it (§6.6(e)). |
| 22 | Reopen a procedure over a documented harm | 20. Reopen a decided matter | A documented harm is a reason that suffices to reopen. The route is the same, but whether the ninety-day block applies is open (C13). Tuning a procedure is only permitted (§6.10). |
| 23 | Choose one portal to vote through | 27. Cast and count a vote | The choice is part of casting the vote (§6.11). |
| 25 | Choose stand-ins for the first ceremony | 24. Hold the quarterly personhood ceremony | The choice is a bootstrap act (31). Standing in is one step added to the first ceremony (§6.12, §18.1). |
| 26 | Settle a dispute at a ceremony | 24. Hold the quarterly personhood ceremony | It arises while a group signs its list, and it ends in that list (§6.13). |
| 28 | Choose the person who votes for an organization | 27. Cast and count a vote | The choice is part of casting the vote (§6.14). |
| 30 | Send a delegate's matter to the federation | 13. Put a matter before a federation | Its result is that the matter is before the federation (§7.3). |
| 34 | Issue, receive and record required notices | 14. Publish notice of an assembly or ballot; also 32, 43 and 69 | This row is split. Issuing notices is part of 14 and 32, receiving them is part of 69, and recording them is part of 43 (§8.4). |
| 45 | Give a −1 rating with its comment | 46. Rate each other and answer claims | A −1 is one of the six levels, and its comment is a condition of giving it (§9.10(b)). |
| 49 | Change an invariant in the conformance registry | 40. Amend the JFA specification | The text calls it an amendment of the specification (§9.16). |
| 56 | Disclose who holds prosumer funds | 106. Publish the platform's rules | The disclosure stands in the published rules (§10.2(g)). |
| 67 | Set the default dispute window | 106. Publish the platform's rules | The window is one term of the published rules (§10.6). |
| 68b | Submit an education pull request through a frontend | 11. Submit, test and decide a RAND pull request | Contributions are "governed by §5.6", which is 11 (§12.6(a)). |
| 71 | Give notice of the switch to credit | 69. Switch a deployment from escrow to credit | The notice is given only for the switch (§13.2). |
| 82a | Record a bootstrap act in the registry | 43. Enter governance acts in the registry | It is one more kind of registry entry (§18.1). |
| 83 | Choose escrow or credit in a hybrid deployment | 107. Trade in escrow, and 108. Trade on credit within the debt limit | It is the seller's first step in a trade in a hybrid deployment, and it decides whether that trade is 107 or 108 (§13.4). So it is a step of one trade, not a process that the two share. |
| 93 | Petition a government through a convening | 53. Convene the operators of an orchestration | It is one of the purposes of a convening (§10.1(c)). |
| 102 | Rate services, adjudication and information exchanges | 46. Rate each other and answer claims | It is the same two-way rating at other points of service; rating an adjudicator is 58 (§10.2(d)). Witnesses are also rated on the uptime of their machines (§4.8); whether that is a covenant rating is open (C8). |

### Not certain

Being on this list doesn't mean that a workflow isn't needed. It means that the texts can fairly be read without a separate workflow for it, even where the duty or right itself is certain. 27 of these 28 are rows of the companion; 118 is new.

| Row | Name | Why it is not certain |
|---|---|---|
| 39 | Form a specialized federation | The texts say where these federations form and that they govern themselves. They state no step, duty or right to form one, so one may exist as soon as operators share a market and a protocol (§4.6; standard, Terms: Specialized federation). |
| 42 | Check contributions and agreements against the licensing floor | The text limits what the Institute may accept and sign, wherever that happens (11 and 68a, for example). It names no act of checking (§9.4). |
| 44 | Recognize a claim of conformance | "Only where" sets a condition. No one is told to rule on a claim, so recognition may simply follow when tests cite the identifiers (§9.6). |
| 48 | Authorize a reader of rating records | The API may check access by itself. No person or office is said to grant it (§9.12). |
| 59 | Escalate a persistent failure of duties | An open conflict (C1) could remove it: a failed duty may lapse membership at once (§3.4, §10.7). |
| 66 | Maintain legal counsel | A standing state is required, with no act, start or result. Counsel can be engaged privately (§10.1(f), §10.2(k)). |
| 75 | Appeal to territorial authorities over a crime | It is a permission: the office "may appeal" (§14.6). |
| 79 | Check that Institute holdings are replaceable | The text sets a standard for what the Institute holds and requires no check (§15.1). |
| 80 | Compensate staff and contractors | It is a permission: the Institute "may compensate" (§16.4). |
| 82b | Determine that the bootstrap threshold is met | The text states a condition and tells no one to count or declare it (§18.1; C25). |
| 82d | Add the bootstrap record to the bylaws | The addition is ordered, but C27 leaves open whether the bylaws cite the registry entries instead. Its route is open too: an amendment (78), clerical work of an office (17) or a bootstrap act (31) (§18.4; C26). |
| 84 | Expel a member from one platform, orchestrator or federation only | The texts assume that it happens and lay down no process of its own for it (§14.3, §14.5). An orchestrator may exclude an operator from a convening only under Article XIV (§10.12(1)). |
| 90 | Fill a Bootstrap Board seat | The text says what a seat contract does, not who fills a seat during bootstrap or how (§18.3). Filling an office at least yearly is 29 (§7.3). |
| 91 | Change a federation's shared protocol | The text says what a channel is for. A change can run as ordinary business (13, 16) or as a pull request (11) (§5.1). |
| 92 | Report and handle a security problem | The texts say where security is coordinated and who defends the software, not that a process must exist (§5.1, §6.10). |
| 94 | A volunteer joins and gets channel and repository access | The texts say who volunteers are and that they take part. They state no step, duty or right to join (§4.5(f), §11.1). |
| 95 | Handle personal or barred content in records | The texts say what may not enter a record. Once it is there, they give only a correction by annotation, which is 43, and a referral for the breach, which is 73 (§2.4, §2.5, §6.12, §14.3). Whether more must be done is open (C4). |
| 96 | Forgive a harm by adding a note | The texts say how forgiveness shows, not that anyone must or may start it (§2.5; standard, Line 6). |
| 97 | Appoint or change the registered office and agent | The text requires only that the Institute maintains them and names no act. Filing a change with the state is 36 (§1.3). |
| 98 | The public observes an assembly or a ballot | The right is certain, but open publication serves it with no act by anyone. It is a quality that assemblies and ballots, such as 12 and 16, must have (§6.7). |
| 99 | Invite people who don't use the internet | It is the Institute's position, with no duty holder and no act (§16.7). |
| 103 | Accept the covenant | Accepting may simply be part of trading. No separate act is required (§10.3(a); standard, Terms: Rating level). |
| 104 | Become a prosumer with a ledger account | The only support is a definition. Software may open the account on first use (§4.2). |
| 110 | Move positions and history to another frontend | The texts require that positions and history survive, not that anyone moves them (§14.4; standard, Line 12). |
| 111 | Keep the records and recover held funds when an operator stops | The texts require that a community's records survive any operator, not that anyone takes them over (§14.4; standard, Line 12). For funds, the duty is to publish how they are recovered, which is 106. The way itself is left to each operator and can be automatic (§10.2(g)). |
| 114 | Maintain the resource catalog and tool modules | The text says "should", not "must" (§12.2(b) to (e)). The cost tools that operators supply (§12.2(a)) and that orchestrators must have (§12.5) are required, but as software, not as a workflow. |
| 117 | Study a community's exchange records | The record is public, and anyone can read it without a workflow (§4.9). |
| 118 | Publish the source of a modified instance | New: it is not a row of the companion. The duty is certain, but the text says that every hosted instance conveys its source, which software can do alone (§3.3(e), §10.9). |

## Close calls

These calls sit closest to the line, so they are the first to check. Each group says what the doubt is about.

**On the map: needed either way, but it might not need a place of its own**

- **9 and 77c, two acts of the Board.** Each could be one more subject of 31. The texts name each act and its result, so they stand apart from Board action in the way that 21, 29 and 38 stand apart from the ballot (16).
- **10. Cast the federation's decision as delegate.** It could be a step of 15. §7.5 also uses it for matters given to the Board.
- **17. Take up office work and log it.** It could be a rule for how every office workflow runs. The taking up and the logging would still have to be made once.
- **27. Cast and count a vote.** It could be a step of 16. It has its own actor, the member, and its own result, a published stamp that anyone can recount (§6.14).
- **38. Adopt the Treasurer's guidelines.** The companion asks whether adoption is separate from the merge in RAND (11). §11.6(a) gives it to the whole federation under §6.6(b), while a merge vote goes to contributors (§6.6(d)).
- **58. Rate an adjudicator.** It could be a form of 46. It has its own start and its own raters, and §8.2 gives it its own means.
- **68a. Submit a prosumer tool.** It could be one more pull request (11), as 68b is. §12.1 names a repository of its own, open to anyone who submits.
- **70. Report an operator that breaks the credit gate.** It could be one more matter put before a federation (13). §13.1 gives it to prosumers and orchestrators by name, and a report need not ask for a decision.
- **82c. Deliver a letter of relinquishment.** The companion marks it doubtful, which means that it may not need a workflow of its own. It could run as a ballot (16) and then office work (17). §18.2 names the act and its own result, the end of the Bootstrap Board.

**On the map: the text might be met without a workflow for people**

- **2. Join as a prosumer.** Software could open the access by itself once a trade is on record, and joining the channel is 6. But membership is optional (§3.1), so the prosumer has to choose it, and the registry records the recognition (§9.5).
- **4. Record a lapse and end governance access.** Software could end the access, and the entry is 43. But someone has to judge some conditions of §3.3, and the office of the Secretary tracks access (§8.4).
- **8. Keep and syndicate records of proceedings.** Software could do much of it alone. §5.3 gives the duty to operators and orchestrators, not to the instance.
- **47. Release a ratings record to another platform.** §9.10(e) could be no more than a limit. But ratings do go to other communities (standard, Line 4), and a release is the only way that the texts give.
- **81. Indemnify a delegate.** The companion marks it doubtful too, and the text states no steps. But §16.5 states a duty to a named person, and someone has to judge what the law permits.
- **88. Run the conformance suite.** Software could run it alone. §9.17 gives every member the right to run it.

**Off the map: needed, but as part of another workflow**

- **22 and 26.** Each has a provision of its own, but each runs only as part of 20 or 24.
- **83. Choose escrow or credit in a hybrid deployment.** It has a provision of its own (§13.4) and can open either of two workflows. It is still only the first step of one trade.
- **Building the duties of Article X into the platforms of the Economy & Information layer.** This is not a row of the companion. §8.5 gives it to Economy & Information RAND, and RAND works through pull requests (11). Building the governance platform (89) stands apart, because §8.6 has an office build it to a set pattern.

**Off the map: the texts can fairly be read without a workflow for it**

- **39. Form a specialized federation.** Both texts say that these federations form under the Economy & Information Federation, and §4.6 adds "with guidance from the office of the Treasurer". But neither says who forms one or by what act.
- **44. Recognize a claim of conformance.** The bylaws speak of the Institute recognizing claims, but they tell no one to rule on one.
- **66 and 97, legal counsel and the registered agent.** Someone must act when either is lost, but the texts name no act.
- **82d. Add the bootstrap record to the bylaws.** It is ordered. C27 leaves open whether the bylaws cite the registry entries instead, and C26 which workflow would carry it.
- **94. A volunteer joins.** Volunteers work in channels, but no text says how they get in.
- **98. The public observes.** The right is certain. Open publication can serve it.
- **111. Keep the records and recover held funds when an operator stops.** The records must survive and the disclosed way has to work, but both may be automatic.
- **118. Publish the source of a modified instance.** The duty is certain. Software can meet it alone.

## Where each arrow comes from

Every arrow rests on words in the two texts. "Starts" is a solid arrow and "is needed by" is a dotted one. Arrows that rest on the same words share a row. The rows follow the number of the first workflow.

| From |  | To | What passes, or when | The text |
|---|---|---|---|---|
| 1. Join as an operator or orchestrator | starts | 3. Report revenue and pay monthly dues | dues, while federated | "it pays the Institute monthly dues, in exogenous currency only, of 1% of its gross revenue received in exogenous currency"<br>§3.3(g) |
| 1. Join as an operator or orchestrator | is needed by | 6. Join each layer's Federation Channel | access under §3.2 (C5) | "Members have access to the Federation Channel of each layer in which they operate an instance in compliance with Article III."<br>§3.2(d), (e), §5.1 |
| 1. Join as an operator or orchestrator<br>2. Join as a prosumer | starts | 43. Enter governance acts in the registry | the recognition | "recognitions and lapses of membership"<br>§9.5 |
| 1. Join as an operator or orchestrator | starts | 101. Hire and pay two random witnesses | two witnesses to hire | "it syndicates the input and output of its server with two random witnesses hired from the substrate layer"<br>"Hire two random witnesses as syndicated monitors of transmission logs."<br>§3.3(c), §10.2(h) |
| 2. Join as a prosumer | is needed by | 6. Join each layer's Federation Channel | access under §3.2 | "Provide prosumers a function in the platform frontend to join, raise business in, and vote in the Governance Federation Channel under §3.2"<br>§3.2(c), §10.2(j) |
| 2. Join as a prosumer | starts | 57. Use governance directly when an operator blocks it | if the operator blocks it | "A prosumer whose operator does so may join, raise business in and vote in the Governance Federation Channel directly, through the governance platform of §8.6"<br>§10.2(j) |
| 3. Report revenue and pay monthly dues | starts | 4. Record a lapse and end governance access | if dues are not paid | "Membership lapses if an instance ceases to satisfy the conditions of §3.3."<br>§3.3(g), §3.4 |
| 3. Report revenue and pay monthly dues | starts | 86. Account for the Institute's finances | the report and the dues | "as it reports to the office of the Treasurer"<br>"the office of the Treasurer accounts for the Institute's finances"<br>§3.3(g), §8.5 |
| 4. Record a lapse and end governance access | starts | 1. Join as an operator or orchestrator | if the lapsed member returns | "A lapsed member is readmitted by the same recognition path as a new member, except where Article XIV governs."<br>§3.4 |
| 4. Record a lapse and end governance access | starts | 43. Enter governance acts in the registry | the lapse | "recognitions and lapses of membership"<br>§9.5 |
| 6. Join each layer's Federation Channel | is needed by | 13. Put a matter before a federation | a place in the channel (C9) | "Any member may put a matter before a federation to which it belongs at any time"<br>"Provide prosumers a function in the platform frontend to join, raise business in, and vote in the Governance Federation Channel under §3.2"<br>§6.3, §10.2(j) |
| 6. Join each layer's Federation Channel | is needed by | 27. Cast and count a vote | a place in the channel | "Participate in voting activity in the federation channel"<br>"Provide prosumers a function in the platform frontend to join, raise business in, and vote in the Governance Federation Channel under §3.2"<br>§10.1(d), §10.2(c), (j) |
| 10. Cast the federation's decision as delegate | is needed by | 9. Designate or change the governance venue<br>77c. Adopt the conflict-of-interest policy | the federations' decisions | "Where these bylaws give a matter to the Board, a delegate casting their federation's decision under §5.5 acts as that federation's delegate and not as the Board"<br>§7.5 |
| 10. Cast the federation's decision as delegate | is needed by | 15. Decide a matter of two or more federations | the federations' votes | "is decided by majority vote of the members of the federations cast through their delegates under §5.5"<br>§6.6(a) |
| 10. Cast the federation's decision as delegate | starts | 21. Recall a delegate | if cast against the decision, or without one | "A delegate who casts against their federation's decision, or who casts where the federation reached none, is subject to the recall of §6.9."<br>§5.5 |
| 11. Submit, test and decide a RAND pull request | starts | 38. Adopt the Treasurer's guidelines | a guideline to adopt | "research, develop and maintain guidelines for specialized federation governance"<br>§8.5, §11.6(a) |
| 11. Submit, test and decide a RAND pull request | is needed by | 40. Amend the JFA specification | reasons merged in Governance RAND | "only after Governance RAND has recorded the reasons for it and those reasons have been merged into its repository"<br>§9.2 |
| 11. Submit, test and decide a RAND pull request | starts | 78. Amend the bylaws | adopted RAND documentation | "Amendments must be driven by adopted RAND documentation or substantive records produced through §9.5"<br>§17.1 |
| 11. Submit, test and decide a RAND pull request | starts | 89. Build the governance platform to its pattern | the pattern, set or changed | "It builds the governance layer frontend to the pattern Governance RAND sets under §8.3"<br>§8.3, §8.6 |
| 12. Hold the annual assembly | starts | 36. Submit records to the authorities | the documents to submit | "The membership assembles synchronously at least once each year to submit official documents to the Commonwealth of Kentucky and the US federal government."<br>"Where required, the office submits records to the authorities of §1.2."<br>§6.2, §8.4 |
| 13. Put a matter before a federation | starts | 14. Publish notice of an assembly or ballot | the matter to decide | "the matter opens for decision on notice under §6.5 and is decided under §6.6"<br>§6.3, §6.5 |
| 14. Publish notice of an assembly or ballot | is needed by | 12. Hold the annual assembly | notice of the assembly | "Notice of any assembly or ballot states the matter to be decided and is published to the appropriate Federation Channel at least one week before the vote closes."<br>§6.5 |
| 14. Publish notice of an assembly or ballot | is needed by | 16. Hold a ballot within a federation | valid notice | "A federation's ballot is valid when notice under §6.5 was given and at least three quarters of the members cast."<br>§6.6(b) |
| 14. Publish notice of an assembly or ballot | is needed by | 40. Amend the JFA specification<br>78. Amend the bylaws | notice of the amendment | "A federation's ballot is valid when notice under §6.5 was given and at least three quarters of the members cast."<br>"within the window and ballot notice of §6.5, carrying the full text of the amendment"<br>§6.6(b), §9.2, §17.1 |
| 15. Decide a matter of two or more federations | is needed by | 76. Designate a successor steward | the membership's decision | "the membership designates a successor steward for all assets and intellectual property before dissolution completes"<br>§6.6(a), §15.3 |
| 16. Hold a ballot within a federation | starts | 10. Cast the federation's decision as delegate | the decision, or none in time | "A delegate casts their federation's vote as the federation decided it in an official, simple-majority vote."<br>"Where a federation reaches no decision within the window of §6.5, its delegate abstains and the abstention is recorded."<br>§5.5 |
| 16. Hold a ballot within a federation<br>15. Decide a matter of two or more federations | starts | 20. Reopen a decided matter | if a member challenges it | "No decision of the membership is permanently closed. Any member may bring a decided matter back before the Stack under §6.8."<br>§2.3, §6.8 |
| 16. Hold a ballot within a federation | is needed by | 21. Recall a delegate | a majority of votes cast | "by a majority of votes cast in that federation under §6.6"<br>§6.9 |
| 16. Hold a ballot within a federation | is needed by | 29. Fill a federation's office | the federation's choice | "Within a federation, matters are decided by a majority of votes cast for or against measures."<br>"A federation fills the vacancy in its office at least yearly"<br>§6.6(b), §7.3 |
| 16. Hold a ballot within a federation | is needed by | 38. Adopt the Treasurer's guidelines | the federation's vote | "Guidelines bind specialized federations only after the E&I Federation adopts them under §6.6(b)."<br>§11.6(a) |
| 16. Hold a ballot within a federation | is needed by | 40. Amend the JFA specification | a majority in each federation | "It is adopted by a majority vote in each federation under §6.6(b)"<br>§9.2 |
| 16. Hold a ballot within a federation | is needed by | 73. Decide an expulsion referral | the Governance Federation's vote | "including expulsion referrals under §14.3 and the petitions of §14.5 — that body decides it by the same internal majority and no delegate vote is taken"<br>§6.6(e), §14.3 |
| 16. Hold a ballot within a federation | is needed by | 74. Petition for readmission | the Covenant Federation's vote | "including expulsion referrals under §14.3 and the petitions of §14.5 — that body decides it by the same internal majority and no delegate vote is taken"<br>§6.6(e), §14.5 |
| 16. Hold a ballot within a federation | is needed by | 78. Amend the bylaws | a majority in each federation | "are amended only by a majority vote in each federation under §6.6(b)"<br>§17.1 |
| 16. Hold a ballot within a federation | is needed by | 82c. Deliver a letter of relinquishment | the members assign the task | "as the qualified members of each federation assign the task of delivering a letter of relinquishment to the founders"<br>§6.6(b), §18.2 |
| 20. Reopen a decided matter | starts | 14. Publish notice of an assembly or ballot | the matter is open again | "the query states what decision is challenged and what outcome is sought, and the matter enters the appropriate Federation Channel"<br>§6.5, §6.8 |
| 20. Reopen a decided matter | starts | 33. File query results with the Secretary | the query's result | "it files query results with the office of the Secretary"<br>§8.3 |
| 20. Reopen a decided matter | starts | 41. Keep the open-questions document | if it raises a question | "Questions generated through queries in the governance layer stay visible for operators, orchestrators, prosumers and volunteers to solve"<br>§9.3 |
| 21. Recall a delegate | starts | 29. Fill a federation's office | if the delegate is recalled | "A recall requires no cause and takes effect immediately."<br>"A federation fills the vacancy in its office at least yearly"<br>§6.9, §7.3 |
| 24. Hold the quarterly personhood ceremony | is needed by | 27. Cast and count a vote | a code from the latest ceremony | "a proof that the voter's code is on the list of the latest ceremony held before the ballot opened"<br>§6.14 |
| 24. Hold the quarterly personhood ceremony | starts | 73. Decide an expulsion referral | if personal data is asked for | "No name, image, identity document, or other personal information may be asked for or recorded. Breach is grounds for referral under §14.3."<br>§6.12 |
| 27. Cast and count a vote | is needed by | 16. Hold a ballot within a federation | votes from three quarters of the members (C12 for 73, 74) | "A federation's ballot is valid when notice under §6.5 was given and at least three quarters of the members cast."<br>§6.6(b) |
| 27. Cast and count a vote | starts | 35. Investigate the capture of prosumer votes | if votes may be captured (C15) | "investigates the capture of prosumer votes under §10.2(j) and §6.11"<br>§6.11, §8.4 |
| 27. Cast and count a vote | starts | 73. Decide an expulsion referral | if votes are multiplied, sold or lent | "Casting votes under more than one secret in a ballot, making accounts to multiply votes, or selling or lending the secret of §6.12 is grounds for referral under §14.3."<br>§6.11 |
| 29. Fill a federation's office | is needed by | 10. Cast the federation's decision as delegate | a delegate in office | "A delegate casts their federation's vote as the federation decided it in an official, simple-majority vote."<br>§5.5, §7.2 |
| 29. Fill a federation's office | is needed by | 12. Hold the annual assembly | a delegate to sign | "A federation fills the vacancy in its office at least yearly to sign documents reporting to the authorities of §1.2."<br>§6.2, §7.3 |
| 29. Fill a federation's office | is needed by | 31. Take Board action by written consent | directors in office | "The delegates of the Board are its directors under KRS Chapter 273."<br>"A majority of the directors in office is considered quorum."<br>§7.2, §7.4 |
| 29. Fill a federation's office | is needed by | 36. Submit records to the authorities | a delegate to sign | "A federation fills the vacancy in its office at least yearly to sign documents reporting to the authorities of §1.2."<br>§7.3, §8.4 |
| 31. Take Board action by written consent | is needed by | 9. Designate or change the governance venue | the Board's action (C14) | "The venue in force is designated by the Board"<br>§5.4, §7.4 |
| 31. Take Board action by written consent | starts | 20. Reopen a decided matter | if a bootstrap act is challenged | "Bootstrap acts remain valid but stand open to the membership under §2.3 like any other decision."<br>§2.3, §18.1 |
| 31. Take Board action by written consent | is needed by | 24. Hold the quarterly personhood ceremony | stand-ins, first ceremony only | "At the first ceremony, participants chosen by bootstrap act under §18.1 stand in for previous code holders."<br>§6.12, §18.1 |
| 31. Take Board action by written consent | starts | 43. Enter governance acts in the registry | if it is a bootstrap act | "Each act taken under this authority is recorded in the governance registry as a bootstrap act."<br>§18.1 |
| 31. Take Board action by written consent | is needed by | 77c. Adopt the conflict-of-interest policy | the Board's action (C14) | "The Board adopts a conflict-of-interest policy"<br>§7.4, §16.3 |
| 32. Call and fund an in-person Board meeting | starts | 86. Account for the Institute's finances | the funding | "thirty days' notice with funding from the Institute shall be provided, authorized through the office of the Treasurer"<br>"the office of the Treasurer accounts for the Institute's finances"<br>§7.4, §8.5 |
| 35. Investigate the capture of prosumer votes | starts | 73. Decide an expulsion referral | grounds for referral (C15) | "is grounds for referral under §14.3"<br>"Withholding the function is a failure of duty under §10.7 and grounds for referral under §14.3."<br>§6.11, §10.2(j) |
| 40. Amend the JFA specification<br>78. Amend the bylaws | starts | 20. Reopen a decided matter | if a member challenges it | "An adopted amendment, like any decision, remains open under §2.3."<br>§17.3 |
| 40. Amend the JFA specification<br>78. Amend the bylaws | starts | 43. Enter governance acts in the registry | if adopted | "each amendment of the JFA specification and of these bylaws"<br>§9.5 |
| 41. Keep the open-questions document | starts | 13. Put a matter before a federation | if the document goes stale | "Any member may raise staleness as business in the Governance Federation Channel."<br>§9.3 |
| 43. Enter governance acts in the registry | is needed by | 72. Audit a member's records and code | the registry to check against | "The office of the Vice President confirms the record of §9.5 against orchestrator, operator, witness, and prosumer records and against the executed code"<br>§14.2 |
| 43. Enter governance acts in the registry | starts | 78. Amend the bylaws | if records call for a change | "Amendments must be driven by adopted RAND documentation or substantive records produced through §9.5"<br>§17.1 |
| 43. Enter governance acts in the registry | is needed by | 101. Hire and pay two random witnesses | the seed of the draw | "by a draw seeded from the governance registry, so that anyone can verify the draw"<br>§10.14 |
| 46. Rate each other and answer claims | is needed by | 47. Release a ratings record to another platform | ratings received | "Ratings that a prosumer received on one platform go to another platform only when the prosumer releases their record."<br>§9.10(e) |
| 46. Rate each other and answer claims | starts | 107. Trade in escrow | if ratings lead to trust | "a seller who reads a buyer's ratings can ask for escrow (trust) or accept credit (faith) (Line 9)"<br>Standard, Terms: Hybrid, Line 9 |
| 46. Rate each other and answer claims | starts | 108. Trade on credit within the debt limit | if ratings lead to faith | "a seller who reads a buyer's ratings can ask for escrow (trust) or accept credit (faith) (Line 9)"<br>Standard, Terms: Hybrid, Line 9 |
| 51. Resolve a failing conformance suite | starts | 40. Amend the JFA specification | if the text must change | "until it is resolved by repair of the suite or by amendment of the specification"<br>§9.18 |
| 51. Resolve a failing conformance suite | starts | 50. Repair the conformance suite | if the suite must be repaired | "until it is resolved by repair of the suite or by amendment of the specification"<br>§9.17, §9.18 |
| 52. Join or leave an orchestration or convening | is needed by | 53. Convene the operators of an orchestration | the operators who joined | "Convene the operators of its regional and cultural orchestrations"<br>§10.1(b), (c) |
| 53. Convene the operators of an orchestration | starts | 8. Keep and syndicate records of proceedings | the record | "Each convening publishes its agenda before it meets, and keeps its record under §5.3."<br>§10.12(6) |
| 53. Convene the operators of an orchestration | starts | 11. Submit, test and decide a RAND pull request | the lessons | "The lessons of each convening are published in the RAND channels under §5.6, as research and education under §1.6(c) and (d)."<br>§10.12(7) |
| 54. Decide a claim between prosumers<br>64. Decide a claim by the witness bench | starts | 58. Rate an adjudicator | the adjudicator's conduct | "Adjudicators are rated on their covenant conduct by the users involved."<br>§10.5 |
| 57. Use governance directly when an operator blocks it | starts | 6. Join each layer's Federation Channel<br>13. Put a matter before a federation<br>27. Cast and count a vote | directly | "A prosumer whose operator does so may join, raise business in and vote in the Governance Federation Channel directly, through the governance platform of §8.6"<br>§10.2(j) |
| 57. Use governance directly when an operator blocks it | starts | 35. Investigate the capture of prosumer votes | if votes may be captured (C15) | "investigates the capture of prosumer votes under §10.2(j) and §6.11"<br>§8.4, §10.2(j) |
| 57. Use governance directly when an operator blocks it | starts | 73. Decide an expulsion referral | grounds for referral | "Withholding the function is a failure of duty under §10.7 and grounds for referral under §14.3."<br>§10.2(j) |
| 60. Report and resolve a copyleft violation | starts | 72. Audit a member's records and code | the reported violation | "Any member may report an apparent violation to the office of the Vice President, which audits it under §14.2."<br>§10.9 |
| 61. File a claim of covenant breach | starts | 16. Hold a ballot within a federation | if decided by vote | "against a federation, by vote"<br>"Claims against any party must be brought before the Record Federation."<br>§6.6(e), §10.10(b) to (d) |
| 61. File a claim of covenant breach | starts | 54. Decide a claim between prosumers | prosumer against prosumer, on one instance | "A claim against another prosumer is adjudicated by the operator; against an operator, by the witnesses; against a witness, by the covenant."<br>"Where matters are adjudicated across instances, the witnesses of the orchestrator adjudicate."<br>§10.10(a) |
| 61. File a claim of covenant breach | starts | 64. Decide a claim by the witness bench | if witnesses decide | "A claim against a prosumer is adjudicated by the witnesses; against another operator, by the witnesses of the orchestrator"<br>"Witnesses who adjudicate under §10.10 decide by a majority."<br>§10.10(a) to (c), §10.15 |
| 62. Report a crime to local authorities | starts | 73. Decide an expulsion referral | if a crime is not reported | "Failure to report a crime is grounds for expulsion under §14.3."<br>§10.10 |
| 63. Disclose a witness's interest and stand aside | is needed by | 64. Decide a claim by the witness bench<br>65. Attest delivery of an exchange | if a witness has an interest | "A witness discloses any interest it holds in a party to a matter before it acts on the matter, and stands aside where the interest conflicts."<br>§10.14 |
| 64. Decide a claim by the witness bench | starts | 101. Hire and pay two random witnesses | if the witnesses split | "Where they split, a third witness joins them, drawn for that dispute alone under §10.14 and paid through the market only when the dispute arises."<br>§10.15 |
| 65. Attest delivery of an exchange | is needed by | 107. Trade in escrow | attested delivery | "a third party holds the payment until the witnesses attest delivery"<br>§10.16; standard, Terms: Escrow |
| 65. Attest delivery of an exchange | is needed by | 108. Trade on credit within the debt limit | attested delivery (S3) | "Only the witnesses attest delivery; operators and orchestrators keep their records of a carry and never attest to one."<br>§10.16 |
| 65. Attest delivery of an exchange | is needed by | 109. Trade between two communities | attested delivery (S3) | "Release is joint and all-or-nothing: if the witnesses do not attest delivery within the delivery commitment of the transport offer"<br>§10.16 |
| 69. Switch a deployment from escrow to credit | starts | 43. Enter governance acts in the registry | the notice | "receives and records the notices of Article XIII"<br>§8.4, §9.5 |
| 69. Switch a deployment from escrow to credit | starts | 70. Report an operator that breaks the credit gate | if a condition is not met | "Prosumers and orchestrators may report operators out of compliance with §13.1 to their respective federations."<br>§13.1 |
| 69. Switch a deployment from escrow to credit | starts | 72. Audit a member's records and code | if the conditions are challenged | "may challenge whether the conditions of §13.1 were in fact met by initiating an audit under §14.2"<br>§13.3 |
| 69. Switch a deployment from escrow to credit | is needed by | 108. Trade on credit within the debt limit | credit only after the switch | "Until all three are true, the switch is gated, whatever else has been done"<br>§13.1; standard, Line 10 |
| 72. Audit a member's records and code | starts | 33. File query results with the Secretary | the audit's result | "it files query results with the office of the Secretary and audits the duties of Article X under §10.11"<br>"at the onset of an audit query"<br>§8.3, §14.2 |
| 72. Audit a member's records and code | starts | 73. Decide an expulsion referral | evidence for a referral | "Next steps are determined by the result of the audit and the goal of the requestor."<br>"A referral for expulsion from the Stack may be initiated by anyone with evidence of violations of these bylaws."<br>§14.2, §14.3 |
| 73. Decide an expulsion referral | starts | 33. File query results with the Secretary | the referral's result | "it files query results with the office of the Secretary"<br>"Expulsion referral queries the Governance Federation Channel"<br>§8.3, §14.3 |
| 73. Decide an expulsion referral | starts | 43. Enter governance acts in the registry | if the party is expelled | "Expulsion is recorded by annotation in the governance registry."<br>§9.5, §14.3 |
| 73. Decide an expulsion referral | starts | 74. Petition for readmission | if the expelled party petitions | "A Stack member expelled from a specific platform, an orchestrator, or a federation may petition the Covenant Federation for readmission"<br>§14.5 |
| 74. Petition for readmission | starts | 43. Enter governance acts in the registry | if the member is readmitted | "expulsions, readmissions, and re-entries under Article XIV"<br>§9.5 |
| 77b. Disclose a delegate's conflict of interest | is needed by | 10. Cast the federation's decision as delegate | if the delegate holds an interest (C23) | "Every delegate discloses any interest they hold in a matter before acting on it, and abstains where the interest conflicts."<br>§16.3 |
| 77b. Disclose a delegate's conflict of interest | is needed by | 31. Take Board action by written consent | if a director holds an interest | "Every delegate discloses any interest they hold in a matter before acting on it, and abstains where the interest conflicts."<br>§7.2, §16.3 |
| 78. Amend the bylaws | starts | 89. Build the governance platform to its pattern | if the ontology changes | "The office of the Vice President maintains these bylaws as an ontology for governance layer software."<br>"Software based on the bylaws' ontology."<br>§6.10; standard, Governance layer, frontend tier |
| 81. Indemnify a delegate | starts | 86. Account for the Institute's finances | if the Institute pays a cost | "The Institute indemnifies its delegates"<br>"the office of the Treasurer accounts for the Institute's finances"<br>§8.5, §16.5 |
| 88. Run the conformance suite | is needed by | 40. Amend the JFA specification | a pass on the amended text | "not until the conformance suite passes against the amended text"<br>§9.2 |
| 88. Run the conformance suite | starts | 41. Keep the open-questions document | if the suite fails on the current text | "the failure is entered in the open-questions document under §9.3 or in the appropriate RAND channel"<br>§9.18 |
| 88. Run the conformance suite | starts | 51. Resolve a failing conformance suite | if the suite fails on the current text | "stands as business in the Governance Federation Channel until it is resolved by repair of the suite or by amendment of the specification"<br>§9.18 |
| 100. Sign up to the witness pool | is needed by | 101. Hire and pay two random witnesses | a pool to draw from | "Witnesses are drawn from a pool of users who sign up to provide witnessing service."<br>Standard, Terms: Witness |
| 101. Hire and pay two random witnesses | starts | 4. Record a lapse and end governance access | if fewer than two are independent | "A platform with fewer than two independent witnesses labels itself unfederated and does not maintain federation under §3.3."<br>§3.4, §10.14 |
| 101. Hire and pay two random witnesses | is needed by | 64. Decide a claim by the witness bench | the assigned witnesses | "A claim against an operator is adjudicated by the witnesses of the operator"<br>§10.10(c), §10.15 |
| 101. Hire and pay two random witnesses | is needed by | 65. Attest delivery of an exchange | the hired witnesses | "Each operator hires two random witnesses, and only witnesses attest delivery."<br>Standard, Terms: Witness |
| 105. Start a deployment in escrow | starts | 1. Join as an operator or orchestrator | the prompt to federate | "When setting up software, operators and orchestrators are prompted to federate."<br>§3.2(b) |
| 105. Start a deployment in escrow | is needed by | 69. Switch a deployment from escrow to credit | a deployment in escrow | "Every deployment begins in escrow, and it can change to hybrid or full mutual credit only as Line 10 says."<br>Standard, Terms: Deployment |
| 105. Start a deployment in escrow | starts | 106. Publish the platform's rules | who holds the funds | "Where prosumer funds or collateral are held by a third party, disclose in the platform's published rules who holds them, on what terms, and how a prosumer recovers them if the platform ceases to operate"<br>§10.2(g), §13.1 |
| 105. Start a deployment in escrow | is needed by | 107. Trade in escrow | a running deployment | "Deployments begin with escrow as the default transaction format"<br>§13.1 |
| 106. Publish the platform's rules | is needed by | 61. File a claim of covenant breach | the default dispute window, if the protocol sets none | "Where an Economy & Information category protocol is silent on its dispute window, the operator's published platform rules set the default window."<br>§10.6 |
| 106. Publish the platform's rules | is needed by | 65. Attest delivery of an exchange | the delivery commitment, where no orchestrator carries the trade | "or of the platform's published rules where no orchestrator carries the trade"<br>§10.16 |
| 106. Publish the platform's rules | starts | 73. Decide an expulsion referral | if custody is not disclosed | "Undisclosed custody is a failure of duty under §10.7 and grounds for referral under §14.3."<br>§10.2(g) |
| 106. Publish the platform's rules | is needed by | 101. Hire and pay two random witnesses | the witnessing fee (C19) | "It pays the market for witnessing at the fee in its published rules"<br>§10.14 |
| 107. Trade in escrow<br>108. Trade on credit within the debt limit<br>109. Trade between two communities | is needed by | 2. Join as a prosumer | one recorded trade | "Prosumers may access governance after they use the software to conduct business, being party to one record contributed to the governance registry."<br>§3.2(c) |
| 107. Trade in escrow<br>108. Trade on credit within the debt limit<br>109. Trade between two communities | starts | 46. Rate each other and answer claims | the exchange to rate | "Both parties to an exchange rate each other, every claim is answerable, and a dismissal is a visible annotation, never an erasure."<br>§9.10(c) |
| 107. Trade in escrow<br>108. Trade on credit within the debt limit<br>109. Trade between two communities | is needed by | 57. Use governance directly when an operator blocks it | proof of one recorded trade | "through the governance platform of §8.6, on proof that they are party to a record under §3.2(c)"<br>§3.2(c), §10.2(j) |
| 107. Trade in escrow | is needed by | 108. Trade on credit within the debt limit | a newcomer's first trades | "including how many trades a newcomer makes in escrow before any trade on credit"<br>§13.1(3) |
| 107. Trade in escrow<br>108. Trade on credit within the debt limit<br>109. Trade between two communities | is needed by | 116. Form a regional or cultural orchestration | exchanges that prove the streams | "Consolidate connection streams proven by exchanges in the governance registry into regional and cultural orchestrations"<br>§10.1(b) |
| 108. Trade on credit within the debt limit | starts | 55. Annotate a default by its kind | if the debt defaults | "Annotate defaults on the record by kind — deceased, departed, adjudicated, or unknown — never erasing them"<br>§10.2(e) |
| 112. Join the compute market with a device | is needed by | 113. Buy or provide storage and processing | capacity on offer, if they buy | "contribute unused resources to a local compute and storage market"<br>"Operators and orchestrators must purchase storage and processing from a federated substrate market or provide their own."<br>§4.5(a), §10.4 |
| 112. Join the compute market with a device | starts | 115. Set a price with cost tools | the owner's price | "Producers must be able to set their own price above or below cost, with margins visible by default."<br>§12.3(b) |
| 115. Set a price with cost tools | is needed by | 113. Buy or provide storage and processing | a price to pay, if they buy | "Producers must be able to set their own price above or below cost, with margins visible by default."<br>"Operators and orchestrators must purchase storage and processing from a federated substrate market or provide their own."<br>§10.4, §12.3(b) |
| 116. Form a regional or cultural orchestration | is needed by | 52. Join or leave an orchestration or convening | an orchestration to join | "regional and cultural orchestrations that any operator may join or leave"<br>§10.1(b) |

## Method and ethics

Claude (Anthropic) did this research and drafted this document at the author's direction.

- **Sources read:** the [bylaws](https://github.com/NTARI-RAND/bylaws/blob/8509186/P1-001_Bylaws_Bootstrap-Board_v1.0.md) and the [JFA specification](https://github.com/NTARI-RAND/Janus/blob/3b38a5e/janus-facing-architecture.md) in full, and the companion. Both texts are the same, byte for byte, as the versions that the companion cites. In the specification, only the text under "The Standard" counts as support; its example of two cities and every Example paragraph do not.
- **How the workflows were chosen:** AI readers tested each of the 121 rows against the four-part test, and at least one other reader checked each call. One more searched the texts actor by actor for anything missing, and found one workflow, which is number 118 here. Two others judged 25 close cases separately, and a third checked that like cases were treated alike. Where they still disagreed, the drafting tool re-read the texts and decided.
- **How the arrows were found:** four readers traced 159 possible arrows from the texts, and two others tried to overturn each one. Twenty-three fell. The drafting tool then re-read both texts, took out eight more and added thirteen. A later check took out one more.
- **How the finished document was checked:** readers who had not seen the work tested it against both texts in three rounds, and others tried to overturn each point that they raised. The rounds raised 94, 28 and 16 points, of which 13, 3 and 9 fell. The drafting tool checked the rest against the texts and corrected what held. In the last round, one reader tried to knock each of the 73 workflows off the map, and another tried to put each left-off row on it. No row moved.
- **Checks by script:** every quoted passage was found in its section, every section number exists, every workflow and every arrow is drawn, and every count here is computed from the same data as the tables and the diagrams.
- **The drawings:** every diagram was tested in GitHub's own renderer, in the light and the dark theme. Line hops are turned off in each one, because GitHub draws a dotted arrow as a solid one where it hops over another arrow. Keep that setting when you edit a diagram.
- **Nothing published while drafting:** the work was done on a local copy. Nothing was posted, and no text was changed.
- **Privacy:** this document uses no personal data and names no person but its author.
- **Limits:** the readers are AI models of one family, so they can share blind spots. "Certain" is a reading of the texts. It is not a ruling or legal advice, and counsel has not read it. The Slack workflows that stand in for the platform today may already do some of this work; they were not checked. The bylaws can still change, and the map would change with them.

Much of this text was drafted by a tool. The calls are the author's to put forward and the federation's to test.

---

*Licensed under the [GNU Affero General Public License, version 3 only](https://www.gnu.org/licenses/agpl-3.0.txt) (AGPL-3.0-only), under governance registry Entry 9.*
