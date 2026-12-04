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

**To do on this branch (2026-12-04 handoff):**
- PLAT-MECH-PIVOT-001 still carries history (tube_test3 2026-10-28, pivot_test1 / left leg trials): move it to
  `reviews/print-feedback.md` (created by #31 / #32) with a req(PLAT-MECH-PIVOT-001) commit, rule only in the requirement.
- Orca projects: `mech-hub-ribs` (#31) took this branch's 3MFs (plates, plate names, modifiers) and rebuilt the meshes
  from its own STLs. Whichever merges second: keep that branch's 3MF settings, then let the pre-push refresh the meshes
  (`make check-stl` then `make check-meshes`).
- The `update_orca_project` fix (898dd71) is also on #31.
- Main merged in (#30 red marker, #33 hooks); new pytests follow req → test (xfail) → feat.

**Merged in (2026-12-04):** main (#32 requirement history out, #34 flat floors) and `mech-hub-ribs` (#31, P1 / P2
lid ribs, not yet on main), so one print carries the new pivot, the solid bosses, the flat floors and the lid ribs.

**Next step:** print a leg and a middle lid from this branch: E-M12 (both bores across, tube without forcing) and #31's
lid check (ribs bear on P1 / P2, lid closes flat, no rib over a screw hole). Fold the results, move the history of
PLAT-MECH-PIVOT-001 to `reviews/print-feedback.md`, remove E-M12, then merge (#31 may go to main first: nothing to redo).
