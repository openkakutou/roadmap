---
status: todo
---
# Create the screenpack-editor repo

## Description
`repos.md` lists `screenpack-editor` as planned (decision `029`) with no backlog item anywhere. Create the repo as a web app (decision `047`), on top of the `screenpack` library's WASM entrypoint (`screenpack` 006) and `web-ui-kit`, with a live preview of each screen. Run `/vibe:init` in it, add its first backlog items, and mark it `active` in `repos.md`.

## Acceptance Criteria
- [ ] `github.com/openkakutou/screenpack-editor` exists with `CLAUDE.md`, `.vibe/` and a first backlog
- [ ] `repos.md` lists it as `active`
- [ ] `screenpack` 006 names it as its consumer
