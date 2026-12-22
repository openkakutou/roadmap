---
status: todo
depends_on: []
---
# One way to reach the real files in every test

## Description
The tests on real files use a variable per repo (`CHARACTER_`, `SFF_`, `SND_`, `FNT_`, `STAGE_CORPUS_DIR`) and are skipped in silence without it, no CI nor CLAUDE.md naming it; `engine`, `game` and `lifebar` look in `$HOME/workspace/ikemen-quick-versus` directly. One of them fails today without anyone knowing before 2026-12-22 (character 102).

## Acceptance Criteria
- [ ] Every repo looks in the same default place, the variable remaining an override
- [ ] A skipped real-file test says so, and each CLAUDE.md tells how to run them
- [ ] Each of these tests is run once, and what fails becomes an item
