---
date: 2026-11-28
status: accepted
---
# Android ships after the complete game, through an OpenGL ES 3 path of the native renderer

**Context:** Backlog `014`. Decision `027` deferred Android until the desktop native build shipped; it now has. Open points: when, how to bridge desktop OpenGL and Android's OpenGL ES (gl4es or a second path, decision `027`), and how the build is verified.

**Decision:**
- **Go, sequenced after the complete game:** after the five tiers of decision `049`, the modes of decision `050` included.
- **Rendering:** the native renderer (`game` 071, OpenGL 3.3 core in `internal/gfx`) gets an OpenGL ES 3 path sharing its code and shaders (GLSL 330 core and GLSL ES 300 differ mostly in the version header and precision qualifiers), as Ikemen GO ships OpenGL 3.3 and OpenGL ES 3.2 renderers side by side. No gl4es translation layer. Vulkan (`game` 072) stays deferred: scheduling Android does not need it, since OpenGL ES 3 covers the devices targeted.
- **Verification:** the Product Owner tests on a real Android device, as for Windows and macOS (`game` 015, 016); an emulator run is not enough to call the build verified.

**Reason:** Product Owner direction (2026-11-28). One renderer with two shader dialects follows Ikemen GO and avoids a translation layer's performance and fidelity unknowns.

**Rejected alternatives:** *Android right after desktop* — before the modes, against the Product Owner's choice. *No Android, web on phones* — decision `010` keeps Android a committed target. *gl4es* — translates legacy desktop GL, which the 3.3 core renderer does not use.
