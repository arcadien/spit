# Print feedback

What a print showed, and the change it led to. Requirements state only the resulting rule; the history lives here.

| Date | Part / printer | Observed | Change |
|---|---|---|---|
| 2026-11-21 | Left leg, lid | The lid flexed over the battery bay, its screw rows 77 mm apart | [TECH-MECH-LID-001](../requirements/technical.md#tech-mech-lid-001): no lid span over 30 mm without a support; [PLAT-MECH-LIDSTOP-001](../requirements/platform.md#plat-mech-lidstop-001): lid stops on the side walls |
| 2026-11-21 | microSD board slot | 4 mm of the former 4.5 mm side gap per side can be filled | [PLAT-MECH-SDSLOT-001](../requirements/platform.md#plat-mech-sdslot-001): grooves stop 0.5 mm from each board edge, side blocks solid up to there |
| 2026-12-04 | Middle lid, CR-10 slicing | P1 / P2 corner tabs (`hub_tabs`) are thin pillars (2.8 × 3 mm, 15.7 mm long) on small 45° gussets; the two lower gussets reach into the lid screw holes and the column's screw posts of the row just below the board (z 135.9), so the lid cannot close flat | [PLAT-MECH-HUBRIB-001](../requirements/platform.md#plat-mech-hubrib-001): one rib per board side edge, clear of the lid screw posts; middle lids printed with 4 walls (branch `mech-hub-ribs`) |
