# Hardware documentation checklist (SPIT)

Project part of the review; the generic checks come from the `hardware-rbd-extension` plugin.

## Sources of truth
- Nets: `tools/kicad_sch_gen.py` (schematic `hardware/kicad/`), checked by `tools/boards.py` against it.
- Wires, ends, lengths, build steps: `tools/boards.py` (board wire lists) and `tools/harness.py` (`EXTRA`, `STEPS`);
  wire numbers: `tools/harness_wire_numbers.json`.
- Conventions: `CLAUDE.md` (*Hardware Conventions*, colour code), `hardware/design_notes.md` (*Colour code*).
- Values: `requirements/*.md`, `hardware/measurements.md`, `hardware/power_budget.md`.

## Documents in scope
`hardware/spit_harness.html` + `.pdf` (guide, multi-wire folios, length folio), `renders/spit_board_*.svg` (board plans),
`hardware/spit_wiring.html`, `hardware/design_notes.md`, `hardware/bom.md`, `hardware/shopping_list.md`,
`hardware/power_budget.md`, `tests/bench/`.

## Project checks
- Wire numbers: one number per wire, written w12 in the guide and the board plan tables, bare in the folios and the
  plan hole discs; the plans have no numbering of their own (TECH-HARNESS-NUMBERS-001).
- Connector pairs: both halves drawn on the folio where the pair sits, a module's own header stacked on its housing
  (TECH-HARNESS-DIAGRAM-001).
- Folio grid pitch ≥ 2.5 mm, colour rings of neighbour wires 0.6 mm apart, no text touching its neighbour.
- Length folio: each row gives number, colour, AWG, marks (band / rings / in-line resistor), both ends, cut length.
- Several wires on one module pad: spliced 1 cm before the pad, named in the step, the table notes and the folio
  "splice" mark, all derived from the wire list (TECH-HARNESS-JUNCTION-001).
- PDF: fonts from `hardware/fonts/` (DejaVu), text extractable with `gs -sDEVICE=txtwrite`, the PDF unchanged when
  regenerated twice (TECH-BUILD-FONTS-001); no near-blank page.
- Colour code: red / black pairs with their band colour per rail, white / blue for 3V3 / logic GND, blue never a
  signal, bus rings 1 / 2 / 3.
- TP4056: its own micro-USB desoldered, charging through J1 to its IN pads.

## Accepted exceptions
Format: `- <file / item>: <deviation> — <why it is intended> (<date>)`.
