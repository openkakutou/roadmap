---
status: todo
---
# Everything a 3D character can do

## Description
Asked by the Product Owner (2026-12-31): implement as much as possible for 3D characters, tested with characters made elsewhere. Those that are not free stay in private repositories, one each, and are never distributed: no model, picture or film of them goes in a public repository, a release or a test fixture. What they teach is then covered by a character of ours, so that the public tests hold it.

Known gaps of the reader (`game/native/internal/model3d`, read on 2026-12-31):

| Today | Seen in a character made elsewhere |
|---|---|
| 20,000 triangles, 64 joints, 4 textures of 1,024 at most | Tina Armstrong's page on rigmodels.com: 39,300 faces, 46 textures |
| one texture a material, its colour only | the other maps are not read |
| one skin, the first | - |
| shape changes of the mesh (faces) not read on a character | - |
| no bone that swings by itself (hair, cloth) | the headband of FightMan |
| boxes written by hand in the `.air` | boxes held by the bones in FightMan |
| effects drawn from sprites | item 034 |
| one plane | side steps, item 036 |

Seen by playing FightMan (2026-12-31, the full list is `GAPS.md` in his private repository), the most visible first:

1. effects in 3D (item 034) and ribbons that follow a limb;
2. a state starts at once in its first pose: no blend from the pose before, over 1 to 10 frames in his files;
3. the headband stays stiff;
4. the camera does not turn around the fighters at the intro, the KO and the win.

Order: FightMan is converted (item 035); the gaps are taken one by one in the order above.

## Acceptance Criteria
- [x] FightMan plays a match in OpenKakutou, and what differs from FightingEngine is listed
- [ ] Each gap above is done, or left out with its reason
- [ ] Each thing added is shown by one of our own public characters and has a test
- [ ] Nothing of a character that is not free is in a public repository

## Notes
- After the cleaning of the engine (engine items 144 to 147) for what touches the engine; what touches only the drawing does not wait.
- The cost of a frame is checked by game item 207.
