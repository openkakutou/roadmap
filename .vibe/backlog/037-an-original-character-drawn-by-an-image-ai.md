---
status: todo
depends_on: []
---
# An original character drawn by an image AI over our 3D poses

## Description
Asked by the Product Owner (2026-12-30), after two trials. Make a new, original and complete character this way: our 3D skeleton gives the poses, the times and the hit boxes, and an image AI (Gemini in the trials) draws the character over them, so that the result looks like a hand-drawn 2D sprite.

```mermaid
flowchart LR
  skeleton["animated 3D skeleton (character-maker)"] --> sheets["pose sheets: a mannequin, 9 poses a sheet"]
  skeleton --> tpose["mannequin in T pose + side view in stance"]
  tpose --> ai1["image AI"] --> design["reference sheet of the character"]
  design --> ai2["image AI"]
  sheets --> ai2 --> drawn["drawn sheets"]
  drawn --> check{"pose followed?"}
  check -- "no: sheet of corrections" --> ai2
  check -- yes --> pack["cut, green removed, packed: .sff and .air"]
  skeleton -- "times, hit boxes, axis" --> pack
```

It shows what each step gives to the next one: the reference sheet goes with every pose sheet, always the same one.

🔒 MUST: the character loads and plays in Ikemen GO v1.0.0, and has six buttons as in Street Fighter, as every character of ours.

## What the trials showed (2026-12-30, Gemini app, Pro account)
| Trial | Result |
|---|---|
| Brakk repainted from his own pictures, 32 pictures, 16 a sheet | The outline covers the 3D one at 96 to 98 %, sizes within 2 pixels. A slight flicker of the shades in the stance, accepted by the Product Owner. 16 a sheet is too small: about 325 pixels high, against about 410 in the game |
| A ninja drawn over a grey mannequin with Kakou's skeleton, 9 pictures, 9 a sheet | Same costume in every cell, feet in place, about 515 pixels high. 3 poses of 9 not followed: arms left in stance twice, an elbow drawn behind the back once. The floating scarf jumps in one picture |
| A Thai boxer, reference sheet only | Clean on the four views. The writing on the shorts would be mirrored when the character turns |

Guess, not checked: the poses are missed because nothing on an all-grey mannequin tells the near arm from the far arm.

Google's general terms (read on 2026-12-30, https://policies.google.com/terms): Google claims no ownership of the content generated. They forbid passing it off as made by a human, and using it to develop machine learning models. No ban on publishing was found. The terms proper to the Gemini app were not read.

The pictures, the sheets, the texts given to Gemini and the trial scripts are on the Product Owner's machine only, in `character-maker/build/kakou/gemini` and `character-maker/build/brakk/gemini` (not in git). They are trials: each choice is to be questioned again.

## Questions to settle first
- Who is the character? A design without writing, without cloth that floats, and close to the skeleton's build is easier to keep the same.
- By hand in the Gemini app, or through its paid API? Brakk, for scale, needs 28 sheets of 9 for his 230 different pictures. The API spends money: ask the Product Owner first.
- Does a mannequin with one colour per limb (near arm, far arm, near leg, far leg) make the poses followed? Draw the ninja's sheet again with it and compare.
- What does `character-maker` say of itself? Its README states that its tools use no AI and always give the same pictures: true of the 3D pictures, not of these ones.

## Acceptance Criteria
- [ ] The terms that apply to the service used are read, and a decision record says whether its pictures can be published under CC BY 4.0
- [ ] `character-maker` makes the pose sheets and the T pose sheet, cuts the drawn sheets, removes the green, and names each picture whose pose is not followed
- [ ] The Product Owner has accepted the reference sheet, then the numbered sheets of the whole character
- [ ] The character has its own `character-NAME` repository (decision `060`) with its reference sheet, its drawn sheets, the texts given to the AI, and a README that says an image AI drew it
- [ ] It plays a whole match in Ikemen GO v1.0.0 and in OpenKakutou, and covers features that no reference match covers yet (`engine` backlog 053)
