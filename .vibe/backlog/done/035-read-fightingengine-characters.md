---
status: done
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

## What was found (2026-12-31)
Read in [the manual](https://fightingengine.com/docs/files.html), in the licence of the release and in the files of FightMan, version 0.1.0 of 2026-12-25; the program was not run.
- **Format**: text only. Moves, commands and settings are sections of `key = value`, documented by examples; the model, the skeleton and the poses are JSON. 60 frames a second, distances in metres. No formal description, and the version is a first one that may change.
- **FightMan**: 1,646 triangles, 58 joints, one texture; its headband is two chains of bones that swing; hit boxes are spheres, capsules, boxes or lines held by bones; side steps, throws in pairs, wall and floor reactions, a second form (`blaze`). Some motions are on another skeleton and must be carried over to his.
- **Licence**: the software is proprietary; a project may include its templates and sample scripts. No licence is named for the model of FightMan.
- **Other characters**: a fan page lists one, King, taken from Tekken 3.

Decision of the Product Owner (2026-12-31): convert these characters for our own tests, in private repositories, never distributed. `character-fightman` holds the files of the first. Converting was done the same day: he plays whole matches in the native game, against himself and against Kakou. Reading the format as it is stays an idea, with no item: it would be asked for by the Product Owner.

## Acceptance Criteria
- [x] The questions above are answered with their sources, and the Product Owner decides whether to go on
- [x] If so, one sample character stands, walks and hits in OpenKakutou, and what is not supported is listed (`GAPS.md` of `character-fightman`)
