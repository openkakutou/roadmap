---
date: 2026-12-22
status: accepted
---
# Stages the game cannot show come before the rest of decision 053

**Context:** Stills next to Ikemen GO, taken while porting the camera's zoom, showed on 2026-12-22 that the game does not show most stages of the `ikemen-quick-versus` collection: 32 of 58 are 3D models it never draws, and in 13 others a blended layer drawn opaque hides the match. No check and no backlog item said so.

**Decision:** `game` 134 (blended layers) goes into the next release, then `game` 135 (3D stages) is the first priority of `game`, before the single drawing of the match (`game` 098, decision `053`). The stills compared with Ikemen GO (`game` 105) come alongside, on these stages first. The rest of decision `053` keeps its order.

**Reason:** a match on a missing stage is the most visible gap left, and 3D stages need their own drawing code in each build whatever becomes of 098.

**Rejected alternatives:** *Do 098 first so that 3D stages are written once*: a 3D model is drawn by each build's GPU code anyway, as the 3D characters are (game decision 044).
