---
status: todo
depends_on: []
---
# Read the characters of FightingEngine

## Description
Another team makes a 3D fighting engine with its editor, "FightingEngine" (Product Owner, 2026-12-28, one screenshot). The Product Owner would like OpenKakutou to play its characters one day. An idea for later, not a commitment.

Seen on the screenshot only, nothing else is verified: a character is `character.fedef`, `.festate`, `.fecmd`, `.feanim` and `.ferules`, and a 3D model. The names recall MUGEN's `.def`, states, `.cmd` and `.air`. States are grouped in families: thrown, guard, hit, down, wall.

To find out first:
- Where the project is, whether its format is documented and stable, and under which licence.
- Whether a sample character may be used for tests.
- What the files hold, and which rules have no equivalent here. The view shows a 3D room and wall states: side steps and boxes with a depth would be out of reach of our 2D fight plane.
- Which is better: converting a character to our files (`Pose3D`, glTF), or reading the format as it is.

🔒 MUST: strictly additive, MUGEN and Ikemen GO characters behave as before.

## Acceptance Criteria
- [ ] The questions above are answered with their sources, and the Product Owner decides whether to go on
- [ ] If so, one sample character stands, walks and hits in OpenKakutou, and what is not supported is listed
