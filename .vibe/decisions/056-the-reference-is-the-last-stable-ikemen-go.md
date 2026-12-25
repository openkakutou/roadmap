---
date: 2026-12-25
status: accepted
---
# The reference is the last stable Ikemen GO, v1.0.0 today

**Context:** Decisions `038` and `041` make Ikemen GO the reference without saying which version. In fact every repository cites and compares with commit 54d4148a (2026-11-17), a development version, and its nightly build. The Product Owner plays a build of 2024-08-19 (57735f54). On 2026-12-25 the difference showed: four Capcom vs SNK 2 stages are clean on the Product Owner's build and smeared since 931a6f47 (2025-01-12), and we told the Product Owner that "Ikemen GO" smears them. The Product Owner: the last stable version should be taken.

**Decision:**
- The reference is the **last stable release** of Ikemen GO: today **v1.0.0** (81c6da71, published 2026-09-12). Its source is cited, its published build is run.
- When a new stable version comes out, moving to it is a task of its own: what changes is measured first.
- Where v1.0.0 and 54d4148a differ, v1.0.0 is right. What only the development version has (a parameter, a trigger, a file form) may stay when content of v1.0.0 cannot see it.
- A statement on Ikemen GO names the version it was checked on.
- Exceptions stay recorded one by one: the cvs2 stages (game decision `204`), which v1.0.0 smears too (it contains 931a6f47; read in its history, not run).

**What it costs:** v1.0.0 left the common trunk at f1085032 (2026-07-26); 54d4148a has 672 commits it has not, v1.0.0 has 146 of its own. Between the two, 15 files we rely on differ by 11,025 added and 6,778 removed lines (`git diff --stat v1.0.0 54d4148a`), `bytecode.go` and `char.go` first. How much of it a match shows is not known yet: item `033` measures it before anything is changed.

**Reason:** A stable version is what players install and authors test on, and it does not move under us.

**Rejected alternatives:** the development version (it changes every day; a behavior copied from it may never be released); the Product Owner's build of 2024 (older than what authors use today).

**Amends** `038` and `041` on the version only.
