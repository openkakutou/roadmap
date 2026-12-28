---
date: 2026-12-28
status: accepted
---
# Each original character has its own repository

**Context:** decision `059` put the written files of every character in `character-maker`, beside the tools. A character changes on its own: a picture redrawn or a rule corrected changes how a recorded match plays, and the matches recorded with it are permanent tests (decision `056`). With all of them in one repository, a version would name the tools and every character at once.

**Decision (Product Owner, 2026-12-28):** each character has its own repository, `character-NAME`, with its own versions. This replaces that point of `059`; the rest of it stands. The first one is `character-kakou`.

```mermaid
flowchart LR
  maker["character-maker: the tools, vX"] --> kakou["character-kakou, vX"]
  maker --> next["character-NAME, vX"]
  kakou -- "a version" --> game["game: shipped characters, recorded matches"]
  next -- "a version" --> game
```

It shows that the tools and each character have their own version, and that the game takes a character at a given version.

- The repository holds the character ready to play, its made files (`.sff`, `.air`) included: they cannot be made again without the 3D model, which is in no repository.
- A character with no name yet stays in `character-maker/characters/`, as a trial.

**Rejected alternatives:** one repository for all the characters (one version for things that change apart); the made files only attached to releases (a commit could not be played or compared).
