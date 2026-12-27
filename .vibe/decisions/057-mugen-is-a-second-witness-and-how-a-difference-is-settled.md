---
date: 2026-12-27
status: accepted
---
# MUGEN 1.1 is a second witness, and how a difference between the two programs is settled

**Context:** Decision `038` made Ikemen GO the only reference and left MUGEN out, as closed and not automatable. Decision `056` names its version, v1.0.0. MUGEN 1.1 beta 1 has since been run in a container, tick by tick: a fight whose actions are written in the character gives the same state, position, speed and life twice, on 295 ticks out of 295. The Product Owner asked how to know whether what is reproduced is right, since both programs can have bugs.

**Decision:** Ikemen GO v1.0.0 stays the reference. The small matches that show one rule each (the engine's `drill-*`) are also played in MUGEN 1.1, and each rule gets one of these verdicts:

| What is seen | What it means | What OpenKakutou does |
|---|---|---|
| Both programs agree | It is the rule, however odd: characters were made with it | Follows it |
| They differ, and Ikemen GO's source, documentation or history says the difference is wanted | A choice of Ikemen GO | Follows Ikemen GO |
| They differ, and a later Ikemen GO corrected it towards MUGEN | A bug of v1.0.0 | Is put to the Product Owner, with the correction proposed |
| They differ and nothing explains it | Not known | Follows Ikemen GO, and the difference is listed |

```mermaid
flowchart TD
  rule["one rule, one small match"] --> same{"MUGEN 1.1 and Ikemen GO v1.0.0 agree?"}
  same -->|yes| both["the rule: followed"]
  same -->|no| wanted{"does Ikemen GO say why?"}
  wanted -->|"a choice"| ikemen["Ikemen GO followed"]
  wanted -->|"corrected later"| owner["the Product Owner decides, correction proposed"]
  wanted -->|"nothing"| listed["Ikemen GO followed, difference listed"]
```

- A difference a player can see is shown to the Product Owner whatever its verdict, with the two pictures.
- The match keeps its verdict beside it, so that a non-regression test says what it protects: a rule both programs share, or a behaviour of Ikemen GO alone.
- A character says which program it was made for (`mugenversion`, `ikemenversion`), and Ikemen GO has rules that depend on it: a match states it, and a rule is played with each when it matters.

**Reason:** what is right for a character is what its author saw when making it. Two programs written apart that agree are the best proof there is of it; where they part, the choice must be written, not guessed.

**Limits:** MUGEN is run from the content only (keys sent from outside get lost) and read from its screen, so the matches of real characters stay on Ikemen GO alone.

**Rejected:** *MUGEN as the reference*: closed, slow to record, and content made for Ikemen GO does not run in it. *Asking at each difference*: most are invisible to a player.
