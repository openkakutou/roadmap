---
date: 2026-12-29
status: accepted
---
# The points of a run depart from Ikemen GO v1.0.0 in two places

**Context:** the game counts the points of a match as Ikemen GO v1.0.0 does, with the same script, `score.zss`. Two things of v1.0.0 look like mistakes. Both were read in its files, not seen in the program running.

- **The win streak bonus is never given.** `score.zss` gives 30000 points, and 10000 more for each match before it, to who wins a match without losing a round, against the computer and away from home, from the second round or the second match of a run on. The script asks for the bonus while the round is played (RoundState 2 and 3), and its function `IkSys_WinStreak` answers only once it is over (RoundState 4). The engine, which runs the same script, never gave it either.
- **The points nearly go back to zero after a continue.** `f_prefightHUD` (`external/script/start.lua`) looks for the last match at the place of its number. A fight lost then played again has two places, so the fight after it takes the lost one for the last, and starts with the number of losses as its points.

**Decision (Product Owner, 2026-12-29):**

| | v1.0.0 | OpenKakutou |
|---|---|---|
| Win streak bonus | never given | given, as its authors wrote it |
| Points and time of a run after a continue | nearly back to zero one fight later; the time of the lost fight is not counted | the run keeps its points and its time |

- The bonus keeps the conditions its authors wrote. Tag and Turns fighters do not get it yet: none of the bonuses of `score.zss` is given to them (engine item 138).
- The bonus is a change in the game's copy of `score.zss`, not in the engine. The matches recorded on v1.0.0 are played with v1.0.0's own file, so none of them changes.

```mermaid
flowchart LR
  original["score.zss of v1.0.0"] --> store["the matches recorded on v1.0.0"]
  original -->|"win streak bonus moved to RoundState 4"| shipped["score.zss of the game"]
  shipped --> game["a match in the game"]
```

**Rejected:** *Giving no bonus, as v1.0.0*: its authors wrote one, with its amounts, that a player would never see. *Copying the reset after a continue*: nothing says it is wanted.
