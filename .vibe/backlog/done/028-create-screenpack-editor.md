---
status: done
---
# Create the screenpack-editor repo

## Description
`repos.md` lists `screenpack-editor` as planned (decision `029`) with no backlog item anywhere. Create the repo as a web app (decision `047`), on top of the `screenpack` library's WASM entrypoint (`screenpack` 006) and `web-ui-kit`, with a live preview of each screen. Run `/vibe:init` in it, add its first backlog items, and mark it `active` in `repos.md`.

## Acceptance Criteria
- [x] `github.com/openkakutou/screenpack-editor` exists with `CLAUDE.md`, `.vibe/` and a first backlog
- [x] `repos.md` lists it as `active`
- [x] `screenpack` 006 names it as its consumer

## Result (2026-12-25)
Public since today, v0.1.0, live at https://openkakutou.github.io/screenpack-editor/ (Product Owner agreed on 2026-12-25).
