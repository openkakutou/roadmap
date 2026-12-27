---
status: todo
depends_on: []
---
# The engine's small matches, played in MUGEN 1.1 too

## Description
Decision `057`: MUGEN 1.1 is a second witness for the matches that show one rule each (`engine/testdata/differential/drill-*`). MUGEN 1.1b1 runs in a container with Wine; the character prints its numbers on the screen and its actions are triggered by the time of the match.

## Acceptance Criteria
- [ ] One command plays a small match in MUGEN 1.1 and gives its state tick by tick, twice the same
- [ ] Each `drill-*` match whose content MUGEN can read is played there; those it cannot are listed with why
- [ ] Each rule has its verdict of decision `057` beside its match
- [ ] The differences a player can see are shown to the Product Owner with pictures
