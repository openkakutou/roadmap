---
status: todo
depends_on: []
---
# Full 3D matches, with side steps

## Description
Asked by the Product Owner (2026-12-29), for later: a real 3D environment, where a fighter can step aside. It is used only when all the conditions are met:

- the stage is 3D;
- every character of the match is 3D.

In any other match, nothing changes: one plane, as today.

```mermaid
flowchart TD
  start["Match chosen"] --> stage{"3D stage?"}
  stage -->|no| flat["Match on one plane, as today"]
  stage -->|yes| fighters{"Every character 3D?"}
  fighters -->|no| flat
  fighters -->|yes| full["Full 3D match: depth, side steps, camera that turns"]
```

What is known (read in the sources on 2026-12-29, nothing run):
- Ikemen GO v1.0.0 already has a depth axis: the stage's `topbound` and `botbound`, `size.depth` and `attack.depth`, z velocities, the distance triggers `TopBoundDist` and `BotBoundDist` (`src/bytecode.go`).
- `stage` reads the two bounds. `engine` knows the names of the depth parameters but its fighters have no depth when they push each other (`push.go`, "no Z axis").
- `game` draws a 3D body on a flat picture seen from the side (game decision 207). A camera that turns needs the body drawn in the stage's own space; the models, the poses and the shaders can serve again.

## Order proposed
1. The depth axis of Ikemen GO v1.0.0 in `engine`, tested against the real program: it is part of compatibility, useful without any 3D.
2. The 3D bodies drawn in the space of a 3D stage, with their shadow on its floor.
3. What Ikemen GO does not have, OpenKakutou only: the camera that turns with the fighters, directions read from the line between them, a common side step.

## Questions to settle first
- Which command makes the side step, with six buttons and existing `.cmd` files?
- Does a character have to declare that it is made for full 3D, a fourth condition?
- Boxes with a depth from `attack.depth`, or volumes attached to the bones?

🔒 MUST: strictly additive, MUGEN and Ikemen GO content behaves as before.

## Acceptance Criteria
- [ ] The depth axis gives the same positions and hits as Ikemen GO v1.0.0, tick for tick, on recorded matches
- [ ] Two 3D characters on a 3D stage step aside, and a straight blow misses the one who stepped aside
- [ ] A match with one 2D character, or a 2D stage, plays exactly as before
