# Branch mech-no-feet

**Goal:** remove the Ø8.4 × 0.8 rubber-foot recesses and their pads under every column; anti-slip by liquid silicone on the corners instead.

**State (2026-12-04):** [PLAT-MECH-FEET-001](requirements/platform.md#plat-mech-feet-001) validated (no parent: it
changes the original column design, which no requirement traces) and done: test (xfail) then feat removing `feet`,
`foot_d`, `foot_h`, `foot_inset`, `foot_pos`, `foot_pad`; `usbb_z0` unchanged (1.5 mm above the floor); README
*Feet and stability* and BOM: a dab of liquid silicone per floor corner; renders regenerated. Main merged in (#30, #33).

**Open questions:** none.

**Next step:** check the column floors in the renders / Orca (pre-push refreshed the meshes); open the PR; remove
`status.md` before merging.
