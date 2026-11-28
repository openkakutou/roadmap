---
date: 2026-11-28
status: accepted
---
# The complete game covers Ikemen GO's modes, team play and character storyboards; online play is scoped separately

**Context:** After the backlog review, the planned game had Versus, Arcade, Training and Watch only (`game` 033, 044-046). Ikemen GO, at the reference commit `54d4148a` (2026-11-17, `external/script/main.lua:2161-2733`), offers: arcade and team arcade, versus and team versus, free battle, team co-op, versus co-op, survival, survival co-op, time attack, bonus games, story arcs, training, watch, replay, demo (attract), and netplay versions of versus, team co-op and survival co-op. Team play (Single, Simul, Turns, Tag, Ratio) needs several fighters per side. Characters ship intro and ending storyboards, played by arcade. Backlog `015` (scope tag battle) was still open.

**Decision:**
- **In scope**, each as a mode definition in `game` (decision `030`), with its rules taken from Ikemen GO's scripts at the reference commit: team arcade and team versus (Single, Simul, Turns, Tag, Ratio), team co-op and versus co-op, survival and survival co-op, time attack, free battle, bonus games, replay, demo (attract). This closes backlog `015`.
- **Team play** needs several fighters per side in `engine` (team side, partner redirection and the team triggers and controllers Ikemen GO provides): 🔒 MUST, since characters written for Ikemen GO use them (decision `038`).
- **Character storyboards** (intro and ending referenced by a character's `.def`) are combat content: 🔒 MUST, parsed in `character`, played by `game`. Screenpack-level storyboards (logo, intro of the game) stay out, as `029` excludes MUGEN/Ikemen screenpacks.
- **Out of scope: story arcs.** Ikemen GO's story mode runs Lua scripts; decision `029` refuses scripting in OpenKakutou's shell. Revisit with a concrete need.
- **Online play** is scoped separately (roadmap backlog `027`): transport for native and web, delay-based or rollback, and whether matching Ikemen GO's netplay matters.

**Reason:** Product Owner direction (2026-11-28): a complete game means the modes players know from Ikemen GO. Ordered after decision `049`'s tiers.

**Rejected alternatives:** *Tag battle alone* (former backlog `015`) — Simul, Turns and Ratio rest on the same several-fighters-per-side engine work. *Story mode through a Lua interpreter* — brings back the scripting `029` rejected.
