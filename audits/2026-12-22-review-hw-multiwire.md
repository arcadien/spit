# MR Review — hw-multiwire — 2026-12-22

Reviewed commit: 2acaa02422294b836c57587f6fdc0840a928e647 — branch `hw-multiwire` — PR #39

Base `main` = default branch (not stacked). First pass at 0e0c5bd, re-run at the commit above after the hardware,
ponytail and RBD review fixes.

## Summary

| # | Finding | Status |
|---|---------|--------|
| 1 | Board plans: soldered-end symbol changed from grey disc to triangle with no requirement asking for it | fixed |

Checks with no finding:

- R1: every cited ID exists in `requirements/technical.md` and is `validated`: TECH-HARNESS-NUMBERS-001,
  TECH-HARNESS-DIAGRAM-001, TECH-HARNESS-JUNCTION-001, TECH-BUILD-FONTS-001, TECH-BUILD-DOCS-001.
- R3: every prefix is accepted (`req`, `test`, `tech`, `fix`, `chore`); each `tech(ID)` / `fix(ID)` cites a TECH ID.
  581de48 fixes two requirements in one commit (one shared change in `tools/harness.py`), its prefix matches both.
- R4: each requirement has its pytests: in `test(ID)` commits (NUMBERS, DIAGRAM) or committed red with its `req(ID)`
  commit (FONTS, JUNCTION, as for the first pass); TECH-BUILD-DOCS-001 by `tests/test_docs.py`. All pass at the
  reviewed commit (65 passed, 1 xfailed by choice: board layout).
- R2: the behaviours added since the first pass are covered: board plan numbers (NUMBERS amended), DejaVu fonts and
  the PDF text check (FONTS), header halves stacked, 2.5 mm pitch, ring width, AWG column, Ghostscript required for
  the PDF (DIAGRAM), splices (JUNCTION), project review checklist (DOCS).

## Findings

### Finding 1
**Type:** Uncovered behavior (R2)

**Commit:** c42bc72 tech(TECH-HARNESS-DIAGRAM-001): review fixes of the multi-wire folios

**Location:** tools/boards.py, `end_symbol` and the plan legend; renders/spit_board_p1/p2/power/s3.svg

**Issue:** TECH-HARNESS-DIAGRAM-001 asks for a filled triangle on soldered ends of the multi-wire diagram only. The
commit also changes the board plans (grey disc → grey triangle, legend ● → ▲) so the documents share one symbol. No
requirement covers it (the `end_symbol` docstring is fixed since).

**Resolution:** TECH-HARNESS-DIAGRAM-001 amended (bbec06b, validated by the user 2026-12-22: the board plans mark a
soldered end with a grey triangle too), its pytest in 4d2dcc4.

**Status:** fixed
