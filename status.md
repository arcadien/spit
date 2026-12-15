# Branch `mech-pivot-bore`

Branched from `audit-2026-11-24` (it carries `pivot_test<i>` and E-M11).

**Goal:** size the pivot bores from printed columns so the 7.93 tube is held tight (glued side) and turns with micro
play (turning side), in solid bosses that do not delaminate.

**State:** [PLAT-MECH-PIVOT-001](requirements/platform.md#plat-mech-pivot-001) validated with **8.00 glued / 8.02
turning** (2026-12-07: at 0.16 mm layers the full column left noticeable play with 8.25 / 8.30, and turned freely in
both bores with 8.10 / 8.12);
history moved to `reviews/print-feedback.md`; measurements.md and E-M12 updated. Bosses are solid blocks (>= 3.5 mm
of wall around the bore). [TECH-MECH-PRINT-001](requirements/technical.md#tech-mech-print-001): pivot blocks and
battery supports print 100 % filled (`tools/solid_zones.py`, run by the meshes stage).
[PLAT-MECH-S3TAB-001](requirements/platform.md#plat-mech-s3tab-001): the four S3 lid tabs 3.3 x 2.5 mm.
[PLAT-MECH-FEET-001](requirements/platform.md#plat-mech-feet-001): front and back floor edges rounded 2 mm deep for the
anti-slip silicone (2026-12-14), not printed yet.
CR-10 project at 0.16 mm layers: the bore values hold for that layer height only.

**Findings:** the audit branch's renders and schematic / harness PDFs were stale: `make check` regenerated them.

**Open questions:**
- Q3: a PLA carbon-fibre trial print seems to hold the drawn bores (unlike PLA Silk): which part, measured values?
  The clearances are per filament and layer height.
- Blocked before merge by AU1 (volume cap, [PERF-AUDIO-PEAK-001](requirements/performance.md#perf-audio-peak-001), came
  with `mech-audio`).
- Blocked before merge by E-M12 (a full column printed with 8.00 / 8.02).

**To do on this branch:**
- Orca projects: `mech-hub-ribs` (#31) took this branch's 3MFs. Whichever merges second: keep that branch's 3MF
  settings, then let the pre-push refresh the meshes (`make check-stl` then `make check-meshes`).

**Merged in:** main (#32, #34, #35, #36), `mech-hub-ribs` (#31, not yet on main) and `mech-audio` and `mech-collar-bore` (2026-12-15, neither had a
PR: measured 4 Ω speaker and amplifier housings, speaker tabs gone from the middle lids, SW1 asked ≥ 2 A; the collar keeps its own bore
(PLAT-MECH-COLLAR-001, ported by hand: that branch predates the SPIT rename); mech-audio's older
screwed-switch requirement was dropped, the seated pocket of PLAT-MECH-SWITCH-001 replaced it).

**Next step:** print a full column (right middle one with its lid: independent of the controller board; also checks the
rounded floor edges and the speaker / amplifier housings) with 8.00 / 8.02 (a `pivot_test` piece prints tighter than a column: 8.00 / 8.02 is fine there after a light pass of an 8 mm drill): glued bore tight (sanded at
most), turning bore turns with micro play. Fold the result, remove E-M12, open the PR (base `audit-2026-11-24`), and
print a middle lid for the S3 tabs and #31's ribs.
