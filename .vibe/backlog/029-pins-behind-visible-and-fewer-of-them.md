---
status: todo
depends_on: []
---
# Versions left behind are visible, and there are fewer to follow

## Description
Decision `025` left the check of stale versions out unless the manual step proved unreliable. It did: `stage-viewer-web`, `stage-editor`, `lifebar-viewer-web` and `lifebar-editor` still download `sff` v0.8.0 while it is at v0.10.3, so they miss the 772-byte palettes (sff e645f52) and Ikemen GO's transparency (sff 80652d5); `lifebar` v0.9.0 is built with `character` v0.26.0, which is at v0.31.0; `character/CLAUDE.md` does not list `lifebar` nor `game` among its consumers.

## Acceptance Criteria
- [ ] The dashboard (`dashboard/build_data.py`) shows each version left behind, computed from the `go.mod` and `deploy-pages.yml` files, and `/vibe:next-task` can read it
- [ ] The two stage apps decode sprites through the `resolveSprites` the `stage` WASM already exports, and no longer download `sff`
- [ ] The two lifebar apps do the same through `lifebar`
- [ ] Every version left behind today is brought up to date
