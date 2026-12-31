---
status: todo
---
# Static Recompilation of Retro Games

## Description
Asked by the Product Owner (2026-12-31): find out what is done in recompiling games, which is no longer emulation but still retro games. A research item, to decide whether it has a place in OpenKakutou's direction (a fighting-game platform that stays faithful to Ikemen GO v1.0.0); not a commitment.

## What was found (2026-12-31)
From web searches only (news, project pages, aggregator lists); no project was downloaded, built or run, and star counts, dates and statuses vary between the sources: verify each on its own repository before relying on it.

**The technique.** Static recompilation translates a game's machine code, once and ahead of time, into C or C++ that is built into a native program for the PC. Unlike an emulator (which interprets or translates the code while the game runs), the result is a normal executable; a separate layer replaces the console's hardware (graphics, sound, input). Gains named by the projects: widescreen, high frame rates, native controllers, mods and texture packs, and a path towards readable source. It is different from a decompilation (rewriting the source by hand, as for Super Mario 64), which the same community lists beside it.

**Toolchains, by console** (as listed by the Recompendium aggregator and the projects' own pages):
- Nintendo 64: N64: Recompiled, by Mr-Wiseguy, with the RT64 renderer; first public release for Zelda: Majora's Mask in May 2024 (Zelda 64: Recompiled, GPL-3.0, v1.2.2 in August 2025 per one source); said to work for nearly all N64 games.
- Xbox 360: XenonRecomp and Unleashed Recompiled (Sonic Unleashed); a newer SDK, ReXGlue, follows the same approach.
- Dreamcast, PSP, GameCube/Wii, PS1: tools or projects listed; first static recompilation of a Wii game reported (Mario Kart Wii).
- NES and SNES: recompilation frameworks and single-game projects listed (Mega Man 2 for the NES).
- Arcade: `cps2recomp` for Capcom CP System II games.

**Fighting games recompiled** (each fan-made; each requires the player's own copy of the game): Street Fighter Alpha 3 (Dreamcast, SH-4 code to C), Tekken Tag Tournament 2 (Wii U, PowerPC to C++), Dead or Alive 3, Bloody Roar II (PS1), CPS-2 arcade games through `cps2recomp`, Super Smash Bros. Ultimate and Smash 4. No Soulcalibur or Power Stone port was found.

**The usual shape of a project.** The program holds no asset of the game: it reads the player's own dump (a ROM or disc image) the first time and builds what it needs from it. This is the common answer to copyright and is the same as what our own reference content does (decision 044).

**Legal state.** Not settled: no court decision on recompilation was found. Takedowns have hit recompilation projects, mainly those distributing the original game's material (reported: Super Mario Odyssey, Mario Tennis Fever and Skyward Sword HD recomps, and a remake of Ocarina of Time), while others remain online. The sources agree that the risk lies in what is distributed and in whether preparing the files circumvents an access control; none gives legal advice, and nor does this item.

## Questions this research leaves
- Does it concern OpenKakutou at all? Three possibilities, none decided:
  1. **A source of reference matches**: a recompiled fighting game is a native program whose rules can be driven and recorded much more precisely than a real console, as Ikemen GO v1.0.0 is for us today. Worth looking at only for a game that is not already covered by MUGEN and Ikemen GO.
  2. **A way for the player to play original games next to ours**: a launcher that lists them beside our characters (the Product Owner's own launcher already lists games and characters). Distribution would be the player's own copy, never ours.
  3. **Nothing for us**, kept only as culture: our goal is characters and a platform for MUGEN and Ikemen GO content, not console games.
- If 1: which fighting game has a recompilation whose rules could be read (the Street Fighter Alpha 3 Dreamcast project, `cps2recomp`), what its licence says, and what we could keep without copying anything of the game (decision 044).
- Which of our projects would hold it: a new repository or none.

## Acceptance Criteria
- [ ] The Product Owner chooses one of the three possibilities above, or another, after reading this
- [ ] If 1 or 2: each project looked at is read on its own repository (licence, state, what it needs from the player), by building and running it in a container without network, and written in this item with its source
- [ ] Nothing of a game, its code or its assets enters a public repository of the organisation, whatever the choice

## Notes
- Sources of the first reading: [Tom's Hardware on N64 recompilation](https://www.tomshardware.com/video-games/nearly-all-nintendo-64-games-can-now-be-recompiled-into-native-pc-ports-to-add-proper-ray-tracing-ultrawide-high-fps-and-more), [Recompendium](https://recompendium.com/en/recomps/) and [its list of launchers and tools](https://nio03.github.io/unricopie/en/launchers/), [XDA on native ports and preservation](https://www.xda-developers.com/emulation-is-great-but-native-pc-ports-are-changing-how-old-games-might-be-preserved/), [Zelda 64: Recompiled](https://recomplauncher.org/games/majoras-mask/), [Street Fighter Alpha 3 Dreamcast recompilation](https://raw.githubusercontent.com/irnutsmurt/Street-Alpha-3-Dreamcast-Recomp/main/README.md), [cps2recomp](https://raw.githubusercontent.com/tmcleroy/cps2recomp/main/README.md), [Tekken Tag 2 Recompiled](https://raw.githubusercontent.com/Petexy/Tekken-Tag-2-Recompiled/HEAD/README.md), [reports on takedowns](https://pbxscience.com/nintendo-reportedly-takes-down-four-fan-made-pc-ports-in-new-dmca-wave/) and [on the legal question](https://finalboss.io/ocarina-of-time-remake-on-pc-what-nintendos-dmca-claims-mean).
- Several of these projects are said to have been written largely with AI help (a report on "vibe-coded" recompilations); their quality is not verified.
- Downloaded code is untrusted data: own directory, run only in a container without network.
