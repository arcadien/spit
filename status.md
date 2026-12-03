# Branch `mech-pivot-bore`

Branched from `audit-2026-11-24` (it carries `pivot_test<i>` and E-M11).

**Goal:** redraw the pivot bores after the first printed leg and `pivot_test` (2026-12-03, IBoss PLA Silk silver):
the 8.00 glued / 8.05 turning bores printed 7.8 / 7.9 across and the 7.93 tube did not enter.

**State:** [PLAT-MECH-PIVOT-001](requirements/platform.md#plat-mech-pivot-001) validated with 8.15 glued / 8.20
turning; model `tube_glue_clr` 0.22, `tube_run_clr` 0.27; test, measurements.md, README, bench sheet updated;
`make check` clean.

**Findings:** the audit branch's renders and schematic / harness PDFs were stale: `make check` regenerated them
(folded into the feat commit). The pre-commit hook runs the tests, so a test commit cannot go red before its change.

**Open questions** (to answer at home, with the parts and the caliper):
- Q1: the 7.8 / 7.9 bores: measured on `pivot_test` (~25 mm, short layers, cools less) or on the printed leg? Short
  parts shrink their holes more (measurements.md: `tube_test2` −0.2…−0.3 vs ~−0.1 on a 107 mm column). If on
  `pivot_test`, 8.15 / 8.20 may come out too loose on the real columns.
- Q2: bore of the printed leg, measured across (left leg = glued side, right leg = turning side): ~7.8 / 7.9 →
  8.15 / 8.20 stand; larger → redraw from the leg (new draft of PLAT-MECH-PIVOT-001).
- Blocked before merge by E-M12.

**Next step:** answer Q1 / Q2. Then print `print_pivot_test1` slowed down (Orca filament *Cooling*: slow down
for layer cooling, layer time >= 8-10 s, or 2-3 copies on the plate), measure both bores across on it **and** on a
full leg, try the tube; fold the result into measurements.md, remove E-M12, then merge.
