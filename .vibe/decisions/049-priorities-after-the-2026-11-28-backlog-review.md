---
date: 2026-11-28
status: accepted
---
# Priorities after the 2026-11-28 backlog review: finish the shared core, then prove the fight

**Context:** A backlog review found that decision `036`'s order was not followed: guard, throws, projectiles and helpers (engine 023, 024, 026, 029) shipped before an unmodified real common1 (engine 035) and before the differential test against Ikemen GO (engine 036), which `036` made the gate of every later step and the measure of "good enough to ship v1 versus". Decision `041` also asked for `character` 074-077 as soon as eligible; they stayed `todo` because decision `048` put `game` 060 first.

**Decision:** `vibe:next-task` treats this order as the hub's priority, one tier after another:
1. **Finish `game` 060** (its last steps, `game` 065 and 066): four of its six steps are done, and stopping halfway leaves the web on two code paths.
2. **Real characters load as in Ikemen GO:** `character` 074-077, then `game` 054 (the web fetches every state file).
3. **Prove the fight:** `engine` 035 (unmodified real common1), then `engine` 036 (differential conformance), then `game` 051 (full-match differential). From then on, `engine` 036 is the gate: a new engine feature item is done only when the differential run shows no new divergence.
4. **Finish versus:** `game` 024 (projectiles and hit effects), `game` 023 (CPU blocking).
5. **The complete-game expansion of decision `050`** (team modes, more modes, storyboards).

Defects, CI and documentation items stay eligible at any time, as before.

**Reason:** Product Owner direction (2026-11-28): fix every inconsistency the review found. Finishing 060 first costs two items and avoids leaving two web code paths; the rest restores `036`'s "measure, then build, then prove" before adding modes that multiply what a divergence would break.

**Rejected alternatives:** *Pause 060 for engine 035/036 now* — leaves the web half on the old path for the length of the fidelity work. *Keep going in number order* — repeats what produced the drift.
