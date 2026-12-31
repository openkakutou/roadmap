---
status: todo
---
# A character select screen of our own

## Description
The Product Owner likes the select screen of another game (2026-12-31, one picture, not kept here: it is not ours) and wants it as inspiration when we give our select screen its own look. For later.

What the picture shows:
- **Two halves, one a player**: blue on the left, red on the right, cut by a slanted line with a large "VS" on a lightning bolt; an arena with its spotlights and crowd behind, tinted with the colour of the side.
- **The chosen fighter standing in full**, large, in its stance, turned to the other, on a ring of light on the floor. The fighters shown are in 3D.
- **A vertical strip of portraits at each edge**, one list a player rather than one grid for two: seven slanted portraits set on a curve, the chosen one larger, framed in white between two yellow arrows. The place in the list is written above ("22 / 27").
- **A banner under each fighter**: its name in large slanted capitals, then its fighting style and its palette ("AIKIDO / ALT 01").
- **A title at the top**, "FIGHTER SELECT", between the "P1 SELECT" and "P2 SELECT" plates.
- **The keys at the bottom**, each player's in its colour (pick, lock), the common ones in the middle (arcade, training, help).

**Categories, to hold a very large roster** (Product Owner, same day). The model is the Product Owner's own launcher, [quick-versus](https://github.com/ikemen-launcher/quick-versus) (MIT), made for this. Read in its README, and in the settings and screenshot of the Product Owner's installation, which holds 382 characters in 37 categories, plus 124 other versions of them:
- Characters are grouped by category (the game or series they come from), each with its name and its logo, shown above the player's list; the shoulder buttons go to the category before or after, and each player is in a category of their own.
- Within a category, a grid at the edge of the screen, its number of columns chosen, that scrolls; the place in the list is written above it.
- **Styles**, a strong point of it for the Product Owner: the versions of one character are gathered in one cell, with their number on it. A version is a whole character of its own, with its files, often by another author and from another folder, and a name for its style: Ryu has twelve, from "Street Fighter II" to "Capcom VS SNK Groove C". The style is chosen after the character, then the colour, then the level of the computer.
- A random choice among all, and one within the category.
- The chosen character as a large portrait, and its stance animated beside its name.

## Acceptance Criteria
- [ ] With several hundred characters, a player reaches any of them in a few presses, by category, and the screen opens and scrolls without a wait
- [ ] Versions of one character, wherever their files are, are gathered in one cell and chosen by the name of their style
- [ ] A random choice exists among all and within a category
- [ ] The default screenpack has a select screen in this spirit, with a drawing of our own, approved by the Product Owner on pictures before it is built
- [ ] What it needs and the screenpack format cannot say yet is listed, then added: a list a player, slanted portraits, the chosen fighter animated in full (sprites or 3D), its style and its palette
- [ ] It can be read and used with a keyboard, a pad and by touch, and on a narrow screen
- [ ] A screenpack made before still shows as it did

## Notes
- Nothing of the picture is copied: neither its art nor its characters.
- Repositories: `screenpack` (format, default screenpack), `game` (drawing), `screenpack-editor`.
- To settle then: where a category, its logo and the versions of a character come from. The folders of a collection (`chars/CATEGORY/NAME`) already say the category, but not which characters are versions of one another: that has to be written somewhere, and easy to write; decision 034 wants no file beside the content for the order, and the screenpack's `grid` only sorts by folder, name or author today.
- To look at with it: the palettes chosen with pads and touch (game item 151).
