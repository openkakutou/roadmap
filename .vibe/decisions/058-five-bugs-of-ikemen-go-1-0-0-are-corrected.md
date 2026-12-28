---
date: 2026-12-28
status: accepted
---
# Five bugs of Ikemen GO v1.0.0 are corrected now, and written down as departures

**Context:** decision `057` puts a bug of v1.0.0 to the Product Owner. The small matches played in MUGEN 1.1 beta 1 showed five. In each, MUGEN and the development version of Ikemen GO (nightly `4aa65050`, 2026-12-26) agree against v1.0.0. The choice was to keep them until the next stable version, so that everything stays comparable to v1.0.0, or to correct them now.

**Decision (Product Owner, 2026-12-28):** they are corrected now, and each departure from v1.0.0 is written down. These are the only ones:

| | Rule | v1.0.0 | OpenKakutou |
|---|---|---|---|
| B1 | How long a guard holds when the attack gives no `guard.hittime`, for a character without an `ikemenversion` | `ground.slidetime` (`char.go:878-884`) | `ground.hittime` |
| B2 | A hit with a `p1stateno` that is not a throw, against a plain hit of the same priority | only the first one looked at lands (`char.go:10831`) | both land |
| B3 | An attack that a `ReversalDef` reverses | still hits the partner, or the owner of the helper that reverses it (`char.go:13445-13657`) | hits nobody else |
| B4 | A `ReversalDef` with `hitonce = 1` that has reversed one attack | the second attacker hits one tick later | it hits in the same tick |
| B5 | How much farther the enemy behind counts when the nearest is chosen | 30 of the character's own units (`char.go:14301`) | 30 of the common units |

- The engine can still play by v1.0.0's five rules, on demand. The matches recorded on v1.0.0 are checked that way, tick for tick, so none of them loses its worth. A game never asks for it.
- The corrected rules have their own matches, compared with the nightly and with MUGEN's verdicts.
- A later correction of Ikemen GO is not taken by itself: a sixth departure needs its own decision. At the next stable version of Ikemen GO, each of the five that it corrects stops being a departure.

```mermaid
flowchart LR
  engine["the engine"] -->|"as played: five rules corrected"| game["the game"]
  engine -->|"as played"| nightly["matches of the five rules,<br/>against the nightly and MUGEN 1.1"]
  engine -->|"on demand: v1.0.0's five rules"| store["every match recorded<br/>on v1.0.0"]
```

**Reason:** a player meets the short guard often, and MUGEN's characters were made with the long one. Two programs that agree against one are the best proof there is of a bug.

**Rejected:** *Waiting for the next stable version*: no date is known for it. *Accepting a gap in each recorded match concerned*: a match is worth nothing after its first gap, and a guard is in many of them. *Recording everything again on the nightly*: it changes every day, and decision `056` left it.
