# Branch `mech-pivot-bore`

Branched from `audit-2026-11-24` (it carries `pivot_test<i>` and E-M11).

**Goal:** redraw the pivot bores after the first printed leg and `pivot_test` (2026-12-03, IBoss PLA Silk silver):
the 8.00 glued / 8.05 turning bores printed 7.8 / 7.9 across and the 7.93 tube did not enter.

**State:** [PLAT-MECH-PIVOT-001](requirements/platform.md#plat-mech-pivot-001) validated with 8.15 glued / 8.20
turning; model `tube_glue_clr` 0.22, `tube_run_clr` 0.27; test, measurements.md, README, bench sheet updated;
`make check` clean.

**Findings:** the audit branch's renders and schematic / harness PDFs were stale: `make check` regenerated them
(folded into the feat commit). The pre-commit hook runs the tests, so a test commit cannot go red before its change.

**Open questions:** none of its own. Blocked before merge by E-M12 (reprint `pivot_test1`, measure both bores).

**Next step:** print `print_pivot_test1` (`tools/build4.sh tests`), measure both bores across, try the tube; fold
the result into measurements.md, remove E-M12, then merge.
