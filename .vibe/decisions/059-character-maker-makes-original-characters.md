---
date: 2026-12-28
status: accepted
---
# `character-maker` holds the tools that make original characters

**Context:** the game needs original characters, free to publish, for its video tests and to be played (game backlog `187`, Kakou). The Product Owner supplies rigged 3D models made with Meshy and wants several characters. The tools written for the first one served the second one, the Athlete, with no pose rewritten (18 pictures looked at): they are worth keeping, and no existing repository is their place. `character` only reads and writes files, `character-editor` edits them in a browser, and these tools need Blender.

**Decision (Product Owner, 2026-12-28):** a separate repository, `character-maker`, holds the tools and, for each character, the files a person writes: poses, actions, constants, states and commands.

```mermaid
flowchart LR
  meshy["rigged models (not in any repository)"] --> maker["character-maker: poses, draws, packs"]
  sff["sff (Go library)"] --> maker
  maker --> files["character files (.def .sff .air .cns .cmd)"]
  files --> game["game: shipped characters, video tests"]
  files --> ikemen["Ikemen GO v1.0.0: the check"]
```

It shows what `character-maker` takes and who uses what it makes.

- The characters are said to be made with the assistance of AI, in the repository and wherever they are shipped.
- The repository is private until the right to redistribute what comes out of the source models is checked. The models themselves stay out of it.

**Rejected alternatives:** a folder of `game` (Blender tools and their pictures have nothing to do with running a match); `character-editor` (a web application, it cannot run Blender).
