---
status: todo
---
# Scope online play

## Description
Decision `050`: online play is the one Ikemen GO mode family left unscoped. Decide, and record as a decision:
- transport for native and web (TCP, WebRTC data channels, a relay server or none);
- delay-based or rollback netcode, and what rollback asks of `engine` (state save/restore every frame, determinism already required by engine 036);
- whether playing against Ikemen GO itself matters (protocol compatibility) or only OpenKakutou against OpenKakutou;
- which modes go online first (Ikemen GO has netplay versus, team co-op and survival co-op).

Then create the backlog items in the repos concerned.

## Acceptance Criteria
- [ ] A roadmap decision answers the four points above, with Ikemen GO's netplay (`src/` at the reference commit) read as the baseline
- [ ] Backlog items exist in `engine` and `game` for the first online mode
