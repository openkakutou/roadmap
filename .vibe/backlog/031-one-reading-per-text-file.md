---
status: in_progress
depends_on: []
---
# One reading per text file, and four rules corrected

## Description
Decision `055` (it amends step 5 of `053`): no shared library for Ikemen GO's text files. What costs two corrections for one fault is a file read twice, because the first reader drops something. Four differences touch real files.

## Acceptance Criteria
- [ ] `character`: a command's times read as Ikemen GO's `Atoi` reads them (`time = 0]`, `12f`), a broken section header skipped, `pal.defaults` read as Ikemen GO's list, and what `engine/loader_zerotime.go` and `game`'s `select.go` read again given by the library
- [ ] `stage`: the byte order mark dropped, a line over 64 KiB read, a broken header skipped, the versions given to `game`'s `shadow.go`
- [ ] `engine` and `game` lose their second readers, each checked on the real files the decision names
