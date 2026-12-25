---
status: todo
depends_on: []
---
# Test pictures of our own

## Description
`v1-basic.sff`, a test sheet copied from repository to repository since the first `sff` tests, shows a character that is not ours, and its source is not written anywhere. Fourteen copies are in ten public repositories (`git ls-files`, 2026-12-25): character, character-editor, character-viewer-web, game, lifebar-editor, lifebar-viewer-web, sff, stage, stage-editor, stage-viewer-web. Decision `044` allows named reference fixtures (Kung Fu Man, the common states), not this one. Visual baselines show it too.

## Acceptance Criteria
- [ ] One small sheet drawn by a script of ours, version 1 like the old one, asymmetric so that a flip, a turn or a mirror shows, takes its place in every repository, `sff` first
- [ ] The other binary fixtures of the public repositories are listed with their source; one with none is replaced
- [ ] The baselines that showed the old one are made again
- [ ] The files stay in the git history: whether to rewrite it is the Product Owner's decision
