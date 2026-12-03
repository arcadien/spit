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
- Q2: glued bore of the printed left leg (col0, the USB charger one: its only bore, drawn 8.00), measured across.
  The 7.8 / 7.9 came from `pivot_test1` (short part, cools less, may shrink more than a column). ~7.8 → 8.15 / 8.20
  stand; ~7.9-8.0 → the columns shrink less: redraw from the leg (new draft of PLAT-MECH-PIVOT-001). No printed
  part yet for the turning side on a full column (right leg): it follows the same correction.
- Q3: a PLA carbon-fibre trial print seems to hold the drawn bores (unlike PLA Silk): which part, measured values?
  The clearances are per filament: if the columns move to PLA-CF, 8.15 / 8.20 would be too loose and the bores go
  back towards 8.00 / 8.05 (PLA Silk kept for now, 2026-12-03).
- Blocked before merge by E-M12.

**Next step:** answer Q2 / Q3. Then print `print_pivot_test1` slowed down (Orca filament *Cooling*: slow down
for layer cooling, layer time >= 8-10 s, or 2-3 copies on the plate), measure both bores across on it **and** on a
full leg, try the tube; fold the result into measurements.md, remove E-M12, then merge.
