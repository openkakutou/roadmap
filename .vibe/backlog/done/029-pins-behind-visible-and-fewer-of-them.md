---
status: done
depends_on: []
---
# Versions left behind are visible, and there are fewer to follow

## Description
Decision `025` left the check of stale versions out unless the manual step proved unreliable. It did: `stage-viewer-web`, `stage-editor`, `lifebar-viewer-web` and `lifebar-editor` still download `sff` v0.8.0 while it is at v0.10.3, so they miss the 772-byte palettes (sff e645f52) and Ikemen GO's transparency (sff 80652d5); `lifebar` v0.9.0 is built with `character` v0.26.0, which is at v0.31.0; `character/CLAUDE.md` does not list `lifebar` nor `game` among its consumers.

## Acceptance Criteria
- [x] The dashboard (`dashboard/build_data.py`) shows each version left behind, computed from the `go.mod` and `deploy-pages.yml` files, and `/vibe:next-task` can read it
- [x] The two stage apps decode sprites through the `resolveSprites` the `stage` WASM already exports, and no longer download `sff`
- [x] The two lifebar apps do the same through `lifebar`
- [x] Every version left behind today is brought up to date

## Result
`python3 dashboard/versions.py <workspace>` prints one line per version left behind, and the dashboard shows them; the producers' CLAUDE.md point to it instead of a list kept by hand. stage v0.25.0 and lifebar v0.10.0 list and decode sprites, the four apps no longer download `sff`. Left to `engine` and `game`: stage v0.25.0, lifebar v0.10.0, and `game/tools/common-assets` (character v0.19.0, sff v0.8.1), taken with their next release.
