# Branch `mech-hub-ribs`

**Goal:** the middle lids' P1 / P2 tabs (`hub_tabs`: 2.8 × 3 mm pillars, 15.7 mm long, 45° gussets) are weak, and the
lower gussets reach into the lid screw holes and the column screw posts of `mid_rows[2]` (z 135.9): replace them by
one rib per board side edge, clear of the posts; the middle lids print with 4 walls.

**State:** [PLAT-MECH-HUBRIB-001](requirements/platform.md#plat-mech-hubrib-001) drafted, to validate.

**Findings:** see [reviews/print-feedback.md](reviews/print-feedback.md) (2026-12-04).

**Open questions:**
- Q1: "screen support walls" at 4 walls: the lid ribs behind the screen only (covered by 4 walls on the middle lids),
  or also the screen frame in the column (`scr_frame`)?

**Next step:** validate the requirement, then test + model (`hub_tabs` → ribs, overlap WARNING against the lid posts),
renders, Orca projects (`wall_loops` 4 on the middle lids).
