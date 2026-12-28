# Repos

Status of every repo in the OpenKakutou organization (github.com/openkakutou). Kept up to date by hand as repos are created or their role changes.

## Naming convention <!-- keep -->

Each domain (`character`, `stage`, `lifebar`, …) follows the same split, mirrored in the repo name:
- `<domain>` — read/write parsing library for that domain's MUGEN/Ikemen file format(s), no rendering dependency, compiles to WASM. Only exists where the format needs its own parser (`character`, `stage`, `lifebar` — the latter added by `.vibe/decisions/046`, amending `009`).
- `<domain>-viewer-web` — static web app to **visualize** (and, where applicable, control) content of that domain. Read-only.
- `<domain>-editor` — app to **modify and/or create** content of that domain. Read+write.

Three repos sit outside any single domain, shared by several of the above:
- [`sff`](https://github.com/openkakutou/sff) — sprite (`.sff` v1/v2 + palettes) parsing, extracted out of `character` because `stage` and `lifebar` need it too. See `.vibe/decisions/007`.
- [`snd`](https://github.com/openkakutou/snd) — sound (`.snd` v1/v2) parsing, needed independently by `character` (a character's own sounds) and `game` (system/common sound sets). See `.vibe/decisions/026`.
- [`web-ui-kit`](https://github.com/openkakutou/web-ui-kit) — shared design system (Web Components + tokens) for every viewer/editor/mode web app. See `.vibe/decisions/011`.

The playable game is [`game`](https://github.com/openkakutou/game) (formerly `mode-quick-versus`): one runtime hosting every game mode, where a mode is a data file (flow of built-in screens + match rules) and appearance comes from a screenpack. The former `mode-<name>` per-repo convention is retired. See `.vibe/decisions/030` (supersedes `006`) and `.vibe/decisions/029`.

Also outside any single domain: [`openkakutou.github.io`](https://github.com/openkakutou/openkakutou.github.io) is the org's public-facing showcase site — lists and links out to whichever viewer, editor, and complete game (`mode-*`) apps are currently live. Uses GitHub's special user/organization-site repo name so it publishes at the bare root `https://openkakutou.github.io/` rather than a project-site sub-path. Doesn't host or reimplement any app's own functionality, purely a discovery layer on top of each app's own deployment (see `.vibe/decisions/015`). See `.vibe/decisions/018`.

Compatibility target for every parser in this org (`character`, `sff`, `stage`, and `lifebar`): MUGEN 1.0/1.1 **and** Ikemen GO, validated against real community files — not just the spec. Includes Ikemen GO's `.cmd`/`.zss` extensions where applicable (see `.vibe/decisions/012` for `.zss`). Ikemen GO, which itself targets MUGEN compatibility, is the verification reference: behavior is checked against its source and by end-to-end differential tests running the same content in both, for content that works in Ikemen GO; OpenKakutou-only extensions are exempt (see `.vibe/decisions/038`).

## Repos

| Domain | Repo | Status | Role |
|---|---|---|---|
| shared | [`sff`](https://github.com/openkakutou/sff) | active | Read/write Go library for MUGEN/Ikemen `.sff` v1/v2 sprite files and palette resolution. Extracted out of `character`; depended on by `character`, `stage`, `lifebar`, `lifebar-viewer-web`, `lifebar-editor`. Compiles to WASM, no rendering dependency. See `.vibe/decisions/007`. |
| shared | [`snd`](https://github.com/openkakutou/snd) | active | Read/write Go library for MUGEN/Ikemen `.snd` v1/v2 sound files, decoding to raw PCM. Needed by `character` (a character's own hit/voice/taunt sounds), `lifebar` (its own sounds) and directly by `game` (system/common sound sets not tied to any character). Compiles to WASM, no playback dependency — playback is each consuming app's own job. See `.vibe/decisions/026`. |
| shared | [`fnt`](https://github.com/openkakutou/fnt) | active | Read/write Go library for MUGEN/Ikemen `.fnt` v1/v2 bitmap fonts (v2 through `sff`). Consumed by `game`, `lifebar`, `lifebar-viewer-web`, `lifebar-editor`. Compiles to WASM, no rendering dependency. See `.vibe/decisions/035`. |
| shared | [`web-ui-kit`](https://github.com/openkakutou/web-ui-kit) | active | Shared design system (Web Components + CSS tokens, framework-agnostic) for every viewer/editor/mode web app: layout shell, form/input components, canvas/viewport controls, accessibility baseline. See `.vibe/decisions/011`. |
| character | [`character`](https://github.com/openkakutou/character) | active | Read/write Go library for MUGEN/Ikemen GO character files (`.def`/`.air`/`.cns`/`.cmd`/`.zss`, sprites via `sff`). Foundation everything else in this domain depends on; compiles to WASM, no rendering dependency. |
| character | [`character-viewer-web`](https://github.com/openkakutou/character-viewer-web) | active | Visualize and control a character: browse sprites, palettes, characteristics and animations, and trigger animations/moves live, via the `character` WASM build. Read-only. Was backlog-blocked on `character`'s real-world file compatibility fixes; unblocked as of `character` v0.7.0, see `.vibe/decisions/017`. |
| character | [`character-editor`](https://github.com/openkakutou/character-editor) | active | Modify and/or create a character: read+write UI on top of `character` and `sff`. Separate app from `character-viewer-web`, not a successor to it — see `.vibe/decisions/002`. Named `character-editor`, not just `editor` — see `.vibe/decisions/003`. Ships as a web app (GitHub Pages, live); native desktop builds deferred, see `.vibe/decisions/047`. |
| character | [`character-maker`](https://github.com/openkakutou/character-maker) | active | Blender and Go tools that make an original 2D character out of a rigged 3D model (poses, cartoon pictures, `.sff`/`.air`), and the written files of each character (Kakou, the Athlete). Made with the assistance of AI. Private for now, see `.vibe/decisions/059`. |
| stage | [`stage`](https://github.com/openkakutou/stage) | active | Read/write Go library for MUGEN/Ikemen stage (background) `.def` files: BGdef, BG elements/layers, camera bounds. Depends on `sff` for stage sprite sheets. Compiles to WASM. Incl. Ikemen GO 3D model-based stages, see `.vibe/decisions/009`, `.vibe/decisions/014`. |
| stage | [`stage-viewer-web`](https://github.com/openkakutou/stage-viewer-web) | active | Visualize a stage: layers, parallax, animated backgrounds, via the `stage` WASM build. Incl. Ikemen GO 3D model-based stages, see `.vibe/decisions/014`. Read-only. |
| stage | [`stage-editor`](https://github.com/openkakutou/stage-editor) | active | Modify and/or create a stage: read+write UI on top of `stage`. Incl. Ikemen GO 3D model-based stages, see `.vibe/decisions/014`. Ships as a web app (GitHub Pages, live); native desktop builds deferred, see `.vibe/decisions/047`. |
| lifebar | [`lifebar`](https://github.com/openkakutou/lifebar) | active | Read/write Go library for MUGEN/Ikemen lifebar `fight.def` files and layout, sprites via `sff`, fonts via `fnt`. Compiles to WASM. Replaces the per-app parsers. See `.vibe/decisions/046`. |
| lifebar | [`lifebar-viewer-web`](https://github.com/openkakutou/lifebar-viewer-web) | active | Visualize/preview a lifebar (health/power bar UI, combo counter, round display), with live value simulation. Reads the lifebar format through the `lifebar` WASM build (`.vibe/decisions/046`); uses `sff` for referenced sprites. Read-only. |
| lifebar | [`lifebar-editor`](https://github.com/openkakutou/lifebar-editor) | active | Modify and/or create a lifebar: read+write UI. Reads and writes the lifebar format through the `lifebar` WASM build (`.vibe/decisions/046`); uses `sff` for sprite assignment. Ships as a web app (GitHub Pages, live); native desktop builds deferred, see `.vibe/decisions/047`. |
| screenpack | [`screenpack`](https://github.com/openkakutou/screenpack) | active | OpenKakutou-specific screenpack format (not MUGEN/Ikemen's): spec, JSON Schemas, default screenpack, and a Go library (WASM) that loads, validates, resolves fallbacks and writes screenpacks. Consumed by `game` (native + web) and `screenpack-editor`. See `.vibe/decisions/029`, backlog `019`. |
| screenpack | [`screenpack-editor`](https://github.com/openkakutou/screenpack-editor) | active | Create and modify an OpenKakutou screenpack with live preview, on top of `screenpack`. Ships as a web app (GitHub Pages, live) and desktop builds. See `.vibe/decisions/029`. |
| screenpack | `screenpack-viewer-web` | idea | Read-only screenpack preview. Not committed: the editor preview and the game already show screenpacks. See `.vibe/decisions/029`. |
| (org-wide) | [`engine`](https://github.com/openkakutou/engine) | active | Combat simulation that runs while two characters fight: CNS trigger evaluation, state-machine execution, `.zss` execution, physics, hit detection, damage/combo, round flow. Not game modes, not menus/game flow — see `.vibe/decisions/004`, `.vibe/decisions/008`. Depends on `character` and `stage`. |
| (org-wide) | [`game`](https://github.com/openkakutou/game) | active | The playable game, web and native: game runtime on top of `engine` (match, HUD, audio, input, CPU opponent), built-in screen types rendered from an OpenKakutou screenpack, settings, automatic content discovery, and game modes as data — Versus is the first built-in mode; quick versus is the command line that starts one match without menus, as in MUGEN and Ikemen GO (`game` `docs/command-line.md`). Targets Windows, Mac, Linux, then Android (`.vibe/decisions/027`), and web. See `.vibe/decisions/030`, `.vibe/decisions/029`, `.vibe/decisions/010`. |
| (org-wide) | [`openkakutou.github.io`](https://github.com/openkakutou/openkakutou.github.io) | active | Public-facing showcase site, published at the bare org root (https://openkakutou.github.io/) via GitHub's special user/organization-site repo name: lists and links out to whichever viewer, editor, and complete game (`mode-*`) apps are currently live. No app logic of its own — pure discovery/marketing layer on top of each app's own deployment. Deliberately minimal first version (plain HTML, no build/CI) — see `.vibe/decisions/018`, backlog `005`. |

## Status legend

- **active** — repo exists, under development
- **planned** — named and scoped in the roadmap, repo not created yet
- **idea** — mentioned as a possibility, not committed to
