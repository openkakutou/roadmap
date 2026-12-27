---
status: in_progress
depends_on: []
---
# Move to the stable Ikemen GO, v1.0.0

## Description
Decision `056`: the reference is v1.0.0, no longer the development commit 54d4148a on which every repository was measured. First know what differs in play, then correct, repository by repository, `engine` first.

## Acceptance Criteria
- [x] The recorder (engine `docs/differential.md`) runs on v1.0.0; the 53 recordings and the 60 pairs of scans 13, 14 and 16 are recorded again with it, on a machine that skips no frame
- [x] A table says, for each match, whether the engine is that of v1.0.0, that of 54d4148a, or neither, and each cause of a difference is named with its lines in both versions
- [x] The causes are ordered by what a player sees, and corrected (engine v2.111.0, game v0.75.0)
- [x] The same for pictures: the stages, lifebars and films compared so far, on v1.0.0
- [ ] `CLAUDE.md` and the docs of each repository name v1.0.0; a citation of 54d4148a stays true where the lines are the same, and is made again when its code is touched

## Result of the measure and of the first corrections (2026-12-27)
- 113 recordings on v1.0.0: 45 played the same on both versions and in the engine, 68 as 54d4148a only. Six rules explained them (engine decision `063`); with them and three faults of our own corrected, engine v2.111.0 plays the 113 as v1.0.0 on every tick.
- The game's nine recorded matches are recorded again on v1.0.0 (game item 179).
- What still follows the development version by reading is engine item 127.
- Left here: the documents of the other repositories.

## Pictures (2026-12-27)
46 stages, 14 lifebars and 8 films on v1.0.0. Only two pictures came from the change of version (the place and number of the afterimages, the colour of reflections); the others were faults of ours. Corrected in stage v0.42.0, fnt v0.6.0, engine v2.112.0, lifebar v0.27.0 and game v0.76.0, but for the colour of reflections: v1.0.0 exchanges red and blue, a mistake Ikemen GO corrected since, so ours is kept (Product Owner, 2026-12-27; game decision 206). What is left is in game item 158. The viewers and editors of stages and lifebars have an item each to take the new libraries.
