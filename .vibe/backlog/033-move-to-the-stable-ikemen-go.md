---
status: todo
depends_on: []
---
# Move to the stable Ikemen GO, v1.0.0

## Description
Decision `056`: the reference is v1.0.0, no longer the development commit 54d4148a on which every repository was measured. First know what differs in play, then correct, repository by repository, `engine` first.

## Acceptance Criteria
- [ ] The recorder (engine `docs/differential.md`) runs on v1.0.0; the 53 recordings and the 60 pairs of scans 13, 14 and 16 are recorded again with it, on a machine that skips no frame
- [ ] A table says, for each match, whether the engine is that of v1.0.0, that of 54d4148a, or neither, and each cause of a difference is named with its lines in both versions
- [ ] The causes are ordered by what a player sees; each becomes an item of the repository it is in
- [ ] The same for pictures: the stages, lifebars and films compared so far, on v1.0.0
- [ ] `CLAUDE.md` and the docs of each repository name v1.0.0; a citation of 54d4148a stays true where the lines are the same, and is made again when its code is touched
