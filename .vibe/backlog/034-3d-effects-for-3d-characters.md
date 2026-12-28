---
status: todo
depends_on: []
---
# 3D effects for 3D characters

## Description
Asked by the Product Owner (2026-12-28), for later. Today a 3D character draws its sparks and its projectiles from sprites (`character/docs/3d-character-extension.md`, section 2). A 3D character should be able to have effects in 3D too: hit sparks, fire balls, auras, dust.

The format is additive and exclusive to OpenKakutou, as the 3D characters are (decision `028`): no MUGEN or Ikemen GO content changes.

## Sources found (2026-12-28, licences read on their pages, nothing downloaded or tried)
| Source | What it holds | Licence |
|---|---|---|
| [Effekseer sample effects](https://effekseer.github.io/en/contribute.html) | about 295 effects by the count of the page, in the format of the Effekseer tool | CC0 for that list; the "old" ones of the same page only when played with Effekseer |
| [Effekseer](https://github.com/effekseer/Effekseer) and [its web version](https://github.com/effekseer/EffekseerForWebGL) | the editor and the programs that play its effects | MIT |
| [Hit FX, by Binbun](https://binbun3d.itch.io/hit-fx) | 3D hit effects, made for Godot 4 | CC0 |
| [godot-4-free-vfx](https://github.com/kai777123/godot-4-free-vfx) | 13 effects made of shaders, for Godot 4; made with AI by a reader's comment | MIT |

No ready pack of effects in glTF, the format of our models, was found.

## Questions to settle first
- Play the files of Effekseer in both builds (its native library asks for C++ in the Go build, its web version is another program), or a small effect format of our own that borrows the textures and shapes?
- An effect must be a function of the match's tick, so that a replay and a pause show the same picture.

## Acceptance Criteria
- [ ] A spike plays one same effect in the native game and on the web, and an ADR says which way is taken and why
- [ ] A 3D character can name a 3D effect for a spark and for a projectile, with the fallback to sprites kept
- [ ] The effects shipped have their source and licence written
