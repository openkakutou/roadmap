---
date: 2026-12-25
status: accepted
---
# No shared library for Ikemen GO's text files: read each file once, and correct the rules that real files show

**Amends:** decision `053`, step 5 (backlog `031`). Scoping note asked by `031`.

**Context:** Ikemen GO reads its `.def`, `.cmd`, constants, stage and lifebar files with a few functions (`src/common.go` @ 54d4148a). Our repositories write the same rules about ten times. The question is whether a shared library, as `sff` (decision `007`), should replace them.

How this was measured, on 2026-12-25, at the workspace's HEAD of each repository: a scratch Go program ran our real functions beside Ikemen GO's functions copied from `common.go`. It ran 24 small inputs, then every distinct `.def`, `.cmd`, `.cns`, `.st` and `.air` of two places: `~/workspace/ikemen-quick-versus` (4,342 files, "played" below) and `~/retrogaming/Ikemen` with its zip archives (31,664 files, "archive" below; the two overlap). For each file, our reader read the original, then a clean rewrite of what Ikemen GO keeps of it; a different result is a difference. "Probe" below means one of the small inputs.

## 1. Ikemen GO's rules

`common.go` unless another file is named.

| Rule | What Ikemen GO does | Where |
|---|---|---|
| Line ends | Splits on LF, trims every line, so CRLF works. A lone CR does **not** end a line; only the `go-ini` files (screenpack, storyboard, config) turn it into LF | `SplitAndTrim` :799, `NormalizeNewlines` :495 |
| Byte order mark | One UTF-8 mark dropped at the start of the file | `LoadText` :515 |
| Encoding | Bytes kept as they are. Only file names of a character are decoded from Shift-JIS, when they are not valid UTF-8 | `decodeShiftJIS` :540, `char.go`:4279 |
| Comments | Cut at the first `;`, **even inside quotes** | :866, :1076 |
| Section header | Starts with `[` once trimmed, ends with `]` once the comment is cut. The name runs to the first `]`, then to its first space, **space kept**: `[Info ]` is `"info "`, which no reader asks for. Lower case | `SectionName` :862 |
| Broken header | Never an error. A line starting with `[` ends the section before it; its own lines are skipped | :1054, :1073 |
| Language prefix | `[en.Info]` replaces `[Info]` for the language of the settings (`en` by default) in a character's and a stage's `.def`. The `.cmd` does not know it. In the constants it only matters for the quotes | `char.go`:4221, :4387; `stage.go`:1207; `compiler.go`:8640 |
| Repeated section | The first one is read, by each caller's own flag. `[Command…]` and `[BG …]` add up | `compiler.go`:8580, 8648; `stage.go`:1206 |
| Key | Runs to the first `=`, space or tab. Lower case. A line without `=` is a key with an empty value | :1077-1084 |
| Repeated key | The first wins, even empty | :1085 |
| Quotes | Removed only by the callers that ask for text, and only around the whole value | `getText` :1305 |
| Integer | Sign, then leading digits. `12f` is 12, `abc` is 0, `0x1F` is 0. Clamped to int32 | `Atoi` :191 |
| Decimal | Same, with a point and an exponent. After a signed number the exponent's sign is read from the wrong byte: `-1e-2` is -100 | `Atof` :227, :257 |
| Empty value | The field keeps its default; so does an empty part of a list | `ReadI32` :1102 |
| Lists | Commas. The `ForStage` variants stop after the first part that holds a space | :1102, :1150-1239 |

Ikemen GO does not have one reader for everything either. States (`parseSection`, `compiler.go`:6201), `.air` frames (`anim.go`:341) and storyboards (`go-ini`, `storyboard.go`:391) have their own.

## 2. Where our code writes them

"=" agrees with Ikemen GO on the probes; "≠" differs on at least one. The rows of `character/cns`, `character/air` and `character/storyboard` were read, not probed, except the numbers of the last two and the headers of the first two, compared on the played files.

| Place | Mark, long lines | Header | Key, repeated key | Numbers |
|---|---|---|---|---|
| `character/def/parser.go`:100, 294 | = | ≠ `[Info ]` read; text after `]` or no `]` refuses the file (:130) | = | = (`ikemen.Atoi`) |
| `character/cmd/parser.go`:142, 297 | = | ≠ `[Defaults] x]` only | = | **≠ `time = 12f` ignored** (:227-251, `strconv.Atoi`) |
| `character/cns/parser.go`:75 (states) | = | = on real files | own rule, as Ikemen GO's | not compared |
| `character/air/parser.go`:49 | = | = on real files | none | = |
| `character/storyboard` | = | read by `go-ini`, as Ikemen GO | same | = |
| `stage/parser.go`:89, 421 | ≠ mark kept; a line over 64 KiB ends the read without an error (:96) | ≠ `[Info ]` read; a broken header refuses the file (:192) | = | = but `-1e-2` and `1e999` (accepted, stage decision `015`) |
| `lifebar/ini.go` | = | = | = | = |
| `fnt/parse.go`:145, 170 | = | = | = | = |
| `engine/evaluator/constants.go`:423-479, 606 | = | ≠ `[Data] x` and `[Data ]` read | = | ≠ exponent ignored: `1e2` is 1 |
| `engine/loader_zerotime.go`:58 | ≠ mark kept | ≠ `[Defaults ]` read | ≠ `time x = 0` | **≠ `time = 0]` ignored** (:93) |
| `game` `internal/game/select.go`:61 | = | ≠ `[Info ]` read | ≠ an empty first key does not win; a second `[Info]` is read | ≠ `pal.defaults = 1,2x` |
| `game` `internal/game/shadow.go`:412 | ≠ mark kept | ≠ `[Info ]` read | ≠ the last key wins | not compared |

- `Atoi` is written seven times. All seven agree with Ikemen GO on 12 inputs. `Atof` is written four times; two agree fully (`lifebar`, `character/storyboard`).
- None of our readers knows `[en.Info]`, except the storyboard's.
- `engine/differential/setup.go`:177 keeps the last value of a key, but only checks our own recorded matches. `screenpack` and `screenpack-editor` read JSON, not these files.
- `game` `storyboard_bg.go`:68 renames sections before `stage.Parse`; `game` item 145 already removes it.

## 3. What touches a real file

| Compared | Played: files, different | Archive: files, different |
|---|---|---|
| `.cmd`, `character/cmd` | 520, **3** | 4,624, **12** |
| `.cmd`, `engine/loader_zerotime.go` | 520, **6** | 4,624, **17** |
| Character `.def`, `character/def` | 617, 0 | 4,261, **1** |
| Character `.def`, `game`'s `select.go` | 617, 0 | 4,261, **19** |
| Stage `.def`, `stage` | 69, 0 | 586, **4** |
| Stage `.def`, `game`'s `stageVersions` | 69, 0 | 586, **the same 4** |
| Constants, `engine` | 532, 0 | 4,191, 0 |
| `fight.def`, `lifebar` | 18, 0 | 17, 0 |
| Font `.def`, `fnt` | 63, 0 | 125, 0 |
| `.air` action numbers, `character/air` | 498, 0 | not run |
| Number of states of `.cns` and `.st`, `character/cns` | 2,476, 0 | not run |

- **A command time followed by other text** (`strconv.Atoi` in both places).
  - `cvs2_honda.cmd`, `cvs2_bison.cmd`, `cvs2_zangief.cmd` and `cvs2_nool.cmd` write `time = 0]` for the command `cpu7` (`y, x`). Ikemen GO gives it no time, so no player can enter it. We give it the default 15 ticks. **Pressing y then x fires `cpu7` here and not with Ikemen GO's numbers** (run through `engine/input.Step` for the four files). That command sets `fvar(38) = 1` (`cvs2_bison.cmd`:737-783), the variable that opens the moves of the character's own computer player (:787).
  - `ROBO-KY_MK-II.cmd` (two copies) writes `Time = 0` and full-width spaces for 15 of its 31 `AI_…` commands: same effect expected, not run.
  - `JOJO.cmd`:461 and `joseph.cmd`:736 write `time = 12f`: 12 ticks there, 15 here. `mario.cmd`:12 writes `command.time = 30command.buffer.time = 1`: 30 there, 15 here.
- **A byte order mark before `[Info]`**: four stages (`koopacastle.def`, `mukuro.def` and two variants) lose their name, author and versions, in `stage` and again in `game`.
- **A broken header**: `Parace_L'sia.def` holds `[State -1` at line 15431. `character` refuses the character, Ikemen GO skips the line.
- **`pal.defaults` with other text or spaces**: ten characters (such as `Iori.Yagami.def`) get another list of default palettes in `game`.
- **A `;` inside a quoted author**: seven characters show the whole author in `game`; Ikemen GO cuts it at the `;`. Two more (two copies of `leela0.def`, `Author Sprite = "Warner"`) lose their author in `game`, which does not end a key at its first space.

The causes of the archive's 12 and 17 `.cmd` files were not all sorted. In the `.def` files, no other "≠" of section 2 shows: no character `.def` has an `[en.…]` section (the prefixes found are `ja`, `zh` and `pt`), and the only line over 64 KiB is in a `.cns`, which is read.

## Decision

1. **No new repository.** The readers stay where they are.
2. **One reading per file.** Three of the readers above read a file that a library has just read, only because the library drops something: `loader_zerotime.go`, `select.go` and `stageVersions`. The library gives it, and they go.
   - `cmd.Command` and `cmd.CommandDefaults` say whether a time was written, so that 0 and "none" differ.
   - `def.CharacterInfo` gives `displayname`, `lifebarname`, `pal.defaults` and `[Palette Keymap]`.
   - `stage` gives the two versions it already reads (`stage/parser.go`:299-302).
3. **Four corrections, each with a file:** command times through `ikemen.Atoi` and a broken header skipped in `character`; the byte order mark dropped in `stage`; `pal.defaults` read as Ikemen GO's list, on the way to `character`.
4. **The other "≠" of section 2 are not scheduled.** They are listed here so that the first real file that shows one is quick to understand.

```mermaid
flowchart LR
  subgraph Today
    CMD1[".cmd"] --> CP1["character/cmd"] --> EN1["engine"]
    CMD1 -- "read a second time" --> ZT["engine/loader_zerotime.go"] --> EN1
    DEF1["character .def"] --> CD1["character/def"]
    DEF1 --> SEL1["game: select.go"]
    CNS1["constants"] --> EC1["engine/evaluator"]
    ST1["stage .def"] --> SP1["stage"]
    ST1 --> SV1["game: shadow.go"]
    SB1["storyboard background"] -- "headers renamed" --> SP1
    FD1["fight.def"] --> LB1["lifebar"]
    FO1["font .def"] --> FN1["fnt"]
  end
  subgraph After
    CMD2[".cmd"] --> CP2["character/cmd<br/>says if a time is written"] --> EN2["engine"]
    DEF2["character .def"] --> CD2["character/def<br/>gives names and palettes"] --> G2["game"]
    CNS2["constants"] --> EC2["engine/evaluator"]
    ST2["stage .def"] --> SP2["stage<br/>gives the versions"] --> G2
    SB2["storyboard background"] -- "ParseBackground, game 145" --> SP2
    FD2["fight.def"] --> LB2["lifebar"]
    FO2["font .def"] --> FN2["fnt"]
  end
```

- **Without this change:** a player who presses y then x with Honda, Bison, Zangief or Nool turns on the character's own computer player (read in the files and run through our command matcher, not seen in a match).
- **Against what exists:** correcting in place means correcting twice. The command times are wrong in `character` and in `engine`, the byte order mark in `stage` and in `game`. Each time the second place is a second reading of the same file.

**Order and checks:**

| Step | Files | Check |
|---|---|---|
| 1. `character`, release | `cmd/parser.go`, `def/parser.go`, their models | Of the played `.cmd` files, only `JOJO.cmd`, `joseph.cmd` and `mario.cmd` change; `Parace_L'sia.def` loads |
| 2. `stage`, release | `parser.go`, the model | The four stages have their name; the 69 played stages unchanged |
| 3. `engine`, release | `loader_zerotime.go` removed, `loader.go`, `input/matcher.go` | `cpu7` stays silent on y, x in the four files; the recorded matches unchanged |
| 4. `game`, release | `select.go`, `shadow.go`, `roster.go`, `match.go`, versions | Same names, authors and palettes on the 617 played characters; Honda in both builds: y, x does not start the computer player |

What stays in each repository: its reader, its writer (character decision `033`) and the meaning of its format.

**Reason:** a library would cost more, and would not remove the second readings, which are what makes one fault cost two corrections.

- **Its cost:** one repository to create and release; six Go modules to move (`character`, `stage`, `lifebar`, `fnt`, `engine`, `game/native`) and six releases; then, for every later correction, one release more and the same six versions to raise. Commit messages already name a version bump 18 times in `engine` and 28 times in `game` since 2026-11-25 (`git log --grep=bump`).
- **Its gain today:** no file beyond those of section 3, which the four steps correct with four releases.
- **It is late:** the corrections that motivated `031` are done. Stage 026, 028, 031, 032 and 038, and character 096 and 101, are all in `done/`.
- **It would not reach everything:** states, `.air` frames and storyboards have their own rules in Ikemen GO too, and the web apps' small readers (`character-viewer-web/src/input/def-files-section.ts`) are TypeScript.

**The strongest argument against this decision:** `stage` differs on 12 of the small inputs (byte order mark, long lines, headers), and a library would close them all at once instead of waiting for a file. **Reopen it** if, once the second readings are gone, a rule of section 1 has to be corrected in two repositories because of a real file.

**Rejected alternatives:**
- *A `mugentext` library.* Rejected for the cost above. For the record, its interface would be:
  ```go
  func Text(data []byte) string                         // LoadText: one mark dropped
  func Sections(text string) []Section                  // ReadIniSection over the file
  func SectionName(line string) (name, sub string)
  type Section struct {
  	Name, Sub string // Name in lower case, its trailing space kept
  	Line      int
  	Raw       []string // for .air blocks and font maps
  	Keys      []Key    // first line of each key, file order
  }
  type Key struct { Name, Value string; Line int }
  func Localized(all []Section, lang, name string) (Section, bool)
  func (s Section) Value(key string) (string, bool)
  func (s Section) Text(key string) string              // getText
  func (s Section) Ints(key string, out ...*int) bool   // ReadI32
  func (s Section) Floats(key string, out ...*float64) bool
  func (s Section) Bool(key string, out *bool) bool
  func (s Section) StageInts(key string, out ...*int) bool // readI32ForStage
  func (s Section) StageFloats(key string, out ...*float64) bool
  func (s Section) IntList(key string) []int            // readI32CsvForStage
  func Atoi(s string) int32
  func Atof(s string) float64
  ```
  It would start from `lifebar/ini.go`, which already is that reader, then move `stage` (the most differences), `fnt`, `character/def` and `cmd`, `engine`'s constants, and `game`'s select screen, each compared on the files of section 3.
- *The same code as a package of `sff`*, which these six modules already require: no new repository, but a sprite library that reads text files is the wrong dependency decision `007` removed, and every correction would still raise the same versions.
- *Correct every "≠" now:* in the `.def` and constants files of the two places, nothing shows the others.
- *Move `.air` out of `character` so that `lifebar` no longer depends on it* (`031`, third criterion): it is not a rule of this reader, and no cost was found beyond raising `character`'s version in `lifebar`.

**Not checked:** the `.rar` and `.7z` archives, and one zip that could not be opened; settings in a language other than `en`; whether we decode the Shift-JIS file names that 14 `[Files]` sections of the archive hold; the effect in a running `game` or in a running Ikemen GO (the comparison uses its copied functions).
