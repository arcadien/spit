# Branch `mech-hub-ribs` (PR #31)

**Goal:** the middle lids' P1 / P2 tabs (`hub_tabs`: 2.8 × 3 mm pillars, 15.7 mm long, 45° gussets) are weak, and the
lower gussets reach into the lid screw holes and the column screw posts of `mid_rows[2]` (z 135.9): replace them by
one rib per board side edge, clear of the posts; the middle lids print with 4 walls.

**State (2026-12-04):**
- [PLAT-MECH-HUBRIB-001](requirements/platform.md#plat-mech-hubrib-001) validated and done: `hub_ribs` from
  `hub_rib_x0` (0.3 mm off the wall) to `hub_lip` (1.5 mm over the board), width derived (2.8 mm), bearing pads 2.2 mm
  on rows 1 / 12, 2 mm off the solder side elsewhere; WARNING against the lid screw posts; test (req → test under
  xfail → feat); boards.py notes; renders.
- Orca projects taken from `mech-pivot-bore` (user's plates, CR-10 plate names, reinforcement modifiers), meshes
  rebuilt from this branch's STLs (ribs, main's pivot bores), middle lids 4 walls; the `update_orca_project` fix
  (modifier meshes) cherry-picked from `mech-pivot-bore`.
- RBD audits 2026-12-04 and 2026-12-04-2: every finding fixed or excluded.
- Main merged in (#30 red marker, #33 hooks).
- The user sliced the middle lids: the ribs look right, better than the old pillars.

**Findings:** see [reviews/print-feedback.md](reviews/print-feedback.md) (2026-12-04).

**Open questions:**
- Q2: on the left leg's lid side, "near the base of the leg, 4 supports, 3 of them only 2 lines (< 1 mm) wide".
  Not found in the lid model (the left leg lid only has two 14 × 2 mm hold tabs, Orca supports are off). Best guess:
  the lid stops of the battery bay on the left leg column (PLAT-MECH-LIDSTOP-001). Needs a slice screenshot and the
  Orca object name (`cr10_lid_leg_left` or `cr10_leg_left`). Possibly its own branch.

**Next step:** answer Q2; print a middle lid (mid-left) to check the ribs on P1 / P2 and the screw holes; remove
`status.md`; merge #31. When `req-history-out` (#32) is merged first or after, merge the two tables of
`reviews/print-feedback.md` by hand.
