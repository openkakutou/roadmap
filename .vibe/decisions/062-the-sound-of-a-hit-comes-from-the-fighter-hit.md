---
date: 2026-12-29
status: accepted
---
# The sound of a hit comes from where the fighter hit stands, a departure from Ikemen GO v1.0.0

**Context:** in Ikemen GO v1.0.0 the sound of a hit follows the place of the fighter hit, but keeps the scale he had when it started (`char.go:11553`, `sound.go:943`). A fighter taken into the states of an opponent made at another size changes scale: his sounds then jump to the wrong side. Seen when Kakou's counter takes Kung Fu Man (game, match `kakou-kfm`, ticks 799 to 840, about 0.7 second), in the code and in the recorded sound. Not checked in MUGEN.

**Decision (Product Owner, 2026-12-29):** the sound comes from where the fighter stands. This adds a departure to those of decisions `058` and `061`.

**Reason:** the side of a sound tells the player where the hit is; nobody can want it on the other side, and no character can count on it.

**Rejected:** *Doing as v1.0.0*: it would add a fault on purpose, for a gain that no player hears.

- The game's test of loudness names these ticks and compares all the others with v1.0.0.
