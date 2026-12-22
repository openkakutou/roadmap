---
status: todo
depends_on: [030]
---
# One reader for Ikemen GO's text files

## Description
Ikemen GO reads its `.def`, `.cmd`, `.air` headers and stage files with one reader (src/common.go: `LoadText`, `Atoi`, `SectionName`, `ReadIniSection`, `IniSection` @ 54d4148a). Here the rule is written about ten times in `character`, `stage`, `lifebar`, `fnt`, `engine` and `game`, and was fixed one section at a time: stage 026, 028, 038, character bc8d74b; stage 031, character 096 and 101 are still open. The `.air` action rules exist in `character` and in `lifebar`.
A shared library as `sff` was extracted (decision `007`), for reading only: the writers stay in each repo (character decision 033).

## Acceptance Criteria
- [ ] A scoping note says what goes in it, and in which order the repos move, each move checked on the real files
- [ ] `character`, `stage` and `lifebar` read through it; stage 031, character 096 and 101 are closed by it
- [ ] `lifebar` no longer depends on `character` for `.air`
