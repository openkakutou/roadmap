---
date: 2026-12-03
status: accepted
---
# Ratio is not an Ikemen GO team mode: it leaves the complete-game scope

**Context:** Decision `050` lists Ratio among the team modes in scope (Single, Simul, Turns, Tag, Ratio). While implementing team play (`engine` item 089), Ikemen GO's source at the reference commit `54d4148a` showed no Ratio: its team modes are Single, Simul, Turns and Tag only (`src/system.go:208-216`), with no ratio level trigger and no ratio life or attack multipliers.

**Decision:** Ratio leaves the scope of decision `050`. The team modes in scope are Single, Simul, Turns and Tag, as Ikemen GO has them. `engine` item 089 and `game` item 083 no longer name Ratio.

**Reason:** Decision `038` makes Ikemen GO the reference for every combat behaviour. A mode Ikemen GO does not have has nothing to be verified against, so building it would be an OpenKakutou-only feature, which nobody asked for.

**Rejected alternatives:** *Ratio as an OpenKakutou-only extension* — no reference to check it against, and no product need stated beyond the list in `050`. Revisit if Ikemen GO adds it or the Product Owner asks for it.
