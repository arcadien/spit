# Branch `mech-pivot-bore`

Branched from `audit-2026-11-24` (it carries `pivot_test<i>` and E-M11).

**Goal:** redraw the pivot bores after the first printed leg and `pivot_test` (2026-12-03, IBoss PLA Silk silver):
the 8.00 glued / 8.05 turning bores printed 7.8 / 7.9 across and the 7.93 tube did not enter.

**State:** [PLAT-MECH-PIVOT-001](requirements/platform.md#plat-mech-pivot-001) validated with **8.25 glued / 8.30
turning** (2026-12-03), model `tube_glue_clr` 0.32, `tube_run_clr` 0.37; test, measurements.md, README, bench sheet,
E-M12 updated; `make check` clean. Bosses made solid blocks (2026-12-03, after the left leg delaminated at its
boss while forcing the tube): 3 mm below, 2.5 mm behind, up into the top wall, >= 3.5 mm of wall around the bore. Q2 answered: the left leg printed its 8.00 glued bore **7.70** across (9.07 along
the teardrop point): a full column shrinks more than `pivot_test1` (0.30 vs 0.2), so the bores are drawn for the column.

**Findings:** the audit branch's renders and schematic / harness PDFs were stale: `make check` regenerated them.

**Open questions:**
- Q3: a PLA carbon-fibre trial print seems to hold the drawn bores (unlike PLA Silk): which part, measured values?
  The clearances are per filament: if the columns move to PLA-CF, 8.25 / 8.30 would be too loose.
- Blocked before merge by E-M12.

**Next step:** reprint a full column (or a leg) with 8.25 / 8.30, measure both bores across, try the tube; fold the
result into measurements.md, remove E-M12, then merge. Meanwhile the current left leg, reamed with an 8 mm drill,
serves E-M11.
