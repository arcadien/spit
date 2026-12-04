# Branch `mech-hub-ribs`

**Goal:** the middle lids' P1 / P2 tabs (`hub_tabs`: 2.8 × 3 mm pillars, 15.7 mm long, 45° gussets) are weak, and the
lower gussets reach into the lid screw holes and the column screw posts of `mid_rows[2]` (z 135.9): replace them by
one rib per board side edge, clear of the posts; the middle lids print with 4 walls.

**State:** [PLAT-MECH-HUBRIB-001](requirements/platform.md#plat-mech-hubrib-001) validated and done: `hub_ribs`
(bearing pads on rows 1 / 12, 2 mm off the solder side elsewhere), WARNING against the lid screw posts, test,
boards.py notes, renders; middle lids at 4 walls in both Orca projects. To check: the render (user), a print.

**Findings:** see [reviews/print-feedback.md](reviews/print-feedback.md) (2026-12-04).

**Open questions:** none.

**Next step:** user checks the render and prints a middle lid; then merge.
