# spit — measurements to take

Parts all received (2026-10-27). Fill the **Measured** column as you go; everything is merged into `mechanical/scad/spit.scad` in one
pass at the end, then STL / 3MF are regenerated once. Electrical bench checks are in
[bring-up.md](../tests/bench/bring-up.md), they don't change the model.

**Merged into `mechanical/scad/spit.scad` on 2026-10-27 (23:50)**; every print part renders
with no WARNING. Side effects: polyfuse holders on the front walls, TPS63020 slot cut 0.15 into the walls (`bk_clr`),
TP4056 grooves gone, screen connector box 8 deep (bundle corridor moved back to y 13.5–25), BME280 0.3 lower, AM312
re-centred in its band (asymmetric extents), `active_dz` −1.1. Tube bores merged 2026-10-28 (test3, PLAT-MECH-PIVOT-001).
**Still open**: `bk_h`, `pir_pcb_dn`, active area checked lit, solder tails. STL regenerated with the pivots; Orca projects refreshed by hand.

## Already merged

| Part | Parameter | Value | Date |
|---|---|---|---|
| LOLIN S3 Mini | `d1[1]` length | 34.5 measured → 34.6 | 2026-10-27 |
| LOLIN S3 Mini | `d1_boot_out`: only BOOT sticks out, 1.6 (27 across it) | window through the high-x wall (`d1_boot_window`, 3.6 × 4) | 2026-10-27 |
| LOLIN S3 Mini | `d1_pcb_t` | 1.0 | 2026-10-27 |
| LOLIN S3 Mini | `d1[0]` PCB width without the buttons | 25.4 measured → 25.6 (unchanged, = drawing + margin) | 2026-10-27 |
| Battery spring | solid height | 2.85 (comment only, `spring_work` stays 4) | 2026-10-27 |

## Blocking the columns

| Part | Parameter | Current | Measured | Notes |
|---|---|---|---|---|
| Brass tube | `tube_test`: tightest glued bore that takes the tube (G8.1 / 8.3 / 8.5) | `tube_glue_clr` 0.1 | printed G8.1 / 8.3 / 8.5 → **8.00 / 8.20 / 8.45**; tube **turns even in G8.1** (8.00 printed): too loose for gluing → second test `tube_test2` | holes only ~0.05–0.1 undersize here (not the 0.5 of the PIR plate) |
| Brass tube | `tube_test`: tightest bore that turns freely (R8.3 / 8.5 / 8.7) | `tube_run_clr` 0.3 | printed R8.3 / 8.5 / 8.7 → **8.30 / 8.40 / 8.60**: all turn → second test | |
| Brass tube | outer Ø | `tube_od` 8 | **7.93** | **test3 (2026-10-28, teardrop bores, 108 long)**: G7.95 scrapes hard (sand), **G8.00 holds, no play**, R8.05 micro play and turns, wider: more and more play → merged: `tube_od` 7.93, `tube_glue_clr` 0.07 (8.00), `tube_run_clr` 0.12 (8.05), `pivot_cut` teardrops (PLAT-MECH-PIVOT-001). Before: `tube_test2` (no longer exported): G7.9 (glued) + R8.0 (turning) → printed **7.7 / 7.7** (−0.2 / −0.3, vs −0.05…−0.1 on the 1st print): printing session: slicer ~unchanged (Arachne, no hole compensation, which would not act anyway). Bores are **horizontal** (front face down, like the real columns): the ceiling sags → measure each bore **across (Y) and vertically (Z)**; fix in the model at merge (teardrop / flat-top bore, or oversize on Z). Measured: G7.9 → **7.70 across / 7.41 vertical**, R8.0 → **7.74 / 7.49** (the short part cools less: 1st test, 107 mm long like the columns, lost only ~0.1). **Proposal**: teardrop bores, `tube_od` 7.93, glued drawn 8.0, turning drawn 8.1 (1st test: 8.1 → 8.00 turned), tight then sand; confirm with a teardrop test3 as long as test 1 |
| Brass tube | `pivot_test1` (2026-12-03, ~25 mm tall, IBoss PLA Silk silver, 0.20 mm Ender3): bores drawn 8.00 glued / 8.05 turning | `tube_glue_clr` 0.07, `tube_run_clr` 0.12 | printed **7.8 / 7.9** across: the tube does not enter either | test3 bores came out ~0.2 / 0.15 smaller on this short part (a long column may shrink less: check the left leg) superseded by the left leg row below |
| Brass tube | left leg (col0, 2026-12-03, full column, IBoss PLA Silk silver 205 °C, CR-10): glued bore drawn 8.00 | `tube_glue_clr` 0.07 | printed **7.70** across, **9.07** along the teardrop point (9.66 drawn: the point fills ~0.45, harmless) | a full column shrinks the bore most (0.30, vs 0.2 on pivot_test1) → drawn **8.25 glued** (`tube_glue_clr` 0.32, ~7.95, tight, sand) / **8.30 turning** (`tube_run_clr` 0.37, ~8.00) (PLAT-MECH-PIVOT-001); confirmed on the next row |
| Brass tube | middle column (2026-12-05, full column, CR-10, 0.16 mm layers, solid pivot blocks): bores drawn 8.25 glued / 8.30 turning | `tube_glue_clr` 0.32, `tube_run_clr` 0.37 | turning (two detent bumps) **8.24** across, **9.48** to the teardrop point; glued (detent sockets) **8.05–8.23** across (irregular), **9.50** to the point; tube **7.94** | the tube enters the glued bore by hand **with noticeable play** (user report); a tight bore to sand is preferred → drawn **8.10 glued** (`tube_glue_clr` 0.17, ~7.90–8.08) / **8.12 turning** (`tube_run_clr` 0.19, ~8.06) (PLAT-MECH-PIVOT-001). Valid for 0.16 mm layers only: at 0.20 mm a full column shrinks the bore ~0.30 and the tube would not enter. Confirm on a reprint (E-M12) |
| Brass tube | left middle column (2026-12-07, full column, CR-10, 0.16 mm layers, IBoss PLA Silk silver 205 °C): bores drawn 8.10 glued / 8.12 turning | `tube_glue_clr` 0.17, `tube_run_clr` 0.19 | the tube **turns freely in both** (user report, not measured) | one more 0.1 off both → drawn **8.00 glued** (`tube_glue_clr` 0.07) / **8.02 turning** (`tube_run_clr` 0.09), 0.16 mm layers (PLAT-MECH-PIVOT-001); confirm on a reprint (E-M12) |
| Brass tube | two `pivot_test2` pieces on one plate (reported 2026-12-14, ~25 mm tall, CR-10, 0.16 mm layers, 40 mm/s outer wall, 100 % infill, IBoss PLA Silk silver 205 °C, same direction on the bed as the column): one drawn 8.00 glued / 8.02 turning, one reference drawn 8.10 / 8.12 | `tube_glue_clr` 0.07, `tube_run_clr` 0.09 | the tube is forced in all four bores: the **8.10 / 8.12 reference fits well**, the 8.00 / 8.02 piece is **tighter, acceptable after a light pass of an 8 mm drill** (user report, not measured) | the short piece prints tighter than a full column (8.10 / 8.12 turned freely there), so it does not settle the column's fit; it shows that a bore that comes out too tight is recovered with the drill → 8.00 / 8.02 kept, E-M12 still open on a full column |
| Brass tube | right middle column (2026-12-16, full column, CR-10, 0.16 mm layers): bores drawn 8.00 glued / 8.02 turning | `tube_glue_clr` 0.07, `tube_run_clr` 0.09 | the tube fits **without play** (user report, not measured) | **8.00 / 8.02 confirmed** for full columns at 0.16 mm layers (PLAT-MECH-PIVOT-001); E-M12 closed |
| LOLIN S3 Mini | RST-side notch at the USB end: depth, height | `d1_notch` [1.2, 7] | **[2, 7]** (approx.) | the front rib at z = `d1_btn` reaches 2 mm further on the RST side |
| LOLIN S3 Mini | buttons: top edge above the USB end; depth in front of the PCB; **which side BOOT sticks out** (high x = right seen from the front, per the LOLIN drawing) | `d1_btn` 4.5, `d1_btn_y` 3 | BOOT on the right (confirmed); 3 high in front of the PCB (below the USB-C); sticks out **1.3** → `d1_boot_out` 1.3; z extent not measured (drawing: 1–3.9, `d1_btn` stays 4.5) | still 0.4 into the wall: window kept |
| S3 headers | female header body height | `s3_sock_h` 8.5 | **8.4** | male header (11.10 = 3.1 tail + 2.4 spacer + 5.6 pin) is not this one |
| S3 headers | 1 × 22 female header body height (N32R16V board) | `s3_sock_h` 8.4 | **8.4** | confirmed by the user 2026-12-20 |
| S3 headers | plastic spacer of the male headers on the S3 | `s3_pin_base` 2.5 | **2.40** | |
| S3 carrier (pad perfboard) | thickness | `s3_carrier_t` 1.6 | **1.5** | S3 sits 0.1 closer to the lid |
| 18650 cells | length, Ø | `bat` [18.6, 65] | length **65** (= model); Ø **18.3** → keep 18.6 (0.3 extra play absorbs the printed-hole shrink) | ≤ 65.5 long or the cell won't go in |

## Controller board

Waveshare ESP32-S3-DEV-KIT-N32R16V, marking checked on the module, measured 2026-12-20. It replaces the LOLIN S3 Mini.

| Part | Dimension | Measured | Notes |
|---|---|---|---|
| Board | length × width | **63.36 × 25.5** | 0.85 of play per side in a 27.2 interior |
| Board | PCB thickness | **1.6** | |
| Headers | pins, distance between the rows | 2 × 22, **22.81** | 9 × 2.54 = 22.86: on the perfboard grid |
| Headers | plastic spacer under the board | **2.4** | |
| Module | height above the PCB | **3.2** | 4.8 measured with the PCB |
| USB-C | height above the PCB; overhang past the board edge | **3.2**; **0** | flush with the edge |
| BOOT / RESET | centre to centre; centres from the USB edge | **14.88**; **2.60** | |
| BOOT / RESET | cap height above the PCB | **2.1** | 1.1 below the top of the USB-C |
| Board on P3 | dry fit in the printed left middle column (2026-12-21, CR-10, supports under the crossbar) | — | user report, not measured: the board goes in, upside down (components towards the front, as drawn), on the P3 support with its headers; the user expects the lid to hold the whole. Not checked yet: lid closed, USB-C / BOOT / RESET through the floor, ribs on P1 |

## Power leg modules

| Part | Parameter | Current | Measured | Notes |
|---|---|---|---|---|
| TP4056 | board length, width | `charger` 28 × 17.1 | **28.7 × 17.15**, trimmed to **26.3** × 17.15 | 2026-10-27 re-measure (was 28 × 17.1 on 10-24). 27.2 with its micro-USB socket, **26.3 with the socket desoldered** (unused: charging goes through the separate micro-USB breakout on the IN pads). 28.7 = 27.2 + two panel-break nubs (~0.75 each end, no traces): file them off → fits the 27.2 interior with 0.45 side play: drop the side-wall grooves (`charger_groove`), plain lower ledges like the TPS63020; check `charger_lip` still clears the pads after trimming |
| TP4056 | IN-end pads distance from the board end | ≥ 0.65 assumed | pad **centre 1.43** from the edges that sit on the ledges (pad edge ~0.6) | see `charger_lip` |
| TP4056 | free edge under the side grooves | `charger_lip` 0.9 | 0.9 would run under the pads (edge ~0.6 from the board edge) | at merge: **`charger_lip` 0.5**, and the pads' underside joints kept flat |
| Micro-USB breakout | width, length, PCB | `usbb` [15, 13, 1.6] | **14.3 × 14.85 × 1.5**, receptacle on a 14.3 side (width confirmed 2026-10-28; length re-measured 2026-11-22: 16 was wrong, the printed left leg left the PCB ~1 mm short of the lid) | since 2026-10-28 standing on the outer side wall of the foot: width along z (3.1–17.4), length along y, receptacle at the heel; the front post in the foot stops the PCB's front edge, so the length sets the mouth depth |
| Micro-USB breakout | plug overmold | ≤ 11.6 × 8 | **7.9 × 5.5** | wide side vertical, bottom ~6.3 above the floor |
| Micro-USB breakout | receptacle mouth past the PCB's back edge | `usbb_out` 1.1 | **~1.1** (2026-10-28, hard to read) | only drawn and checked, no printed geometry depends on it; ≥ 0.8 so the mouth is ≤ 1 mm inside the back face with the PCB against the lid (PLAT-MECH-CHARGEPORT-001); less → the PCB goes through the lid |
| Micro-USB breakout | receptacle shell width, height above the PCB | `usbb_rec` [7.85, 2.47] | **7.85 × 2.47** (2026-10-28) | lid notch = shell + 0.3 each side (8.45 × 3.07); height sets the gap to the switch pad |
| Cell contact plates | flat part (x, y, thickness), solder tab (width, length) | `contact` [13, 11, 1.2], `contact_tab` [3, 7.5] | **13 × 11 × 1.2**, tab **3 × 7.5** centred, **18.5–18.55** overall (2026-11-26) | front stops and side rails of PLAT-MECH-CONTACT-001 |
| SW1 slide switch (TRU Components TC-R13-603C-05) | rating; body under the plate (x along the slide, y) | — ; `sw_body` [9.75, 8.17] | **3 A 125 V** (marking); **9.75 × 8.17** (2026-11-26) | rating ≥ 2 A (PLAT-POWER-SWITCH-001) |
| SW1 slide switch | mounting plate (x, y, thickness), hole spacing, hole Ø | `sw_plate` [19.5, 8, 0.42] (holes not used) | **0.42** thick, **14.45**, **Ø2.45** (2026-11-26); 19.5 × 8 datasheet | plate pocket 0.6 deep, 0.15 play (`sw_pocket`); the plate outline sets the 3 mm offset (`sw_x`) away from the charge port |
| SW1 slide switch | lever (x, y), travel | `sw_lever` [4, 3.9], `sw_travel` 2.2 | **3.96 × 3.75**, travel **2.2** (6.13 − 3.96) (2026-11-26) | floor slot 6.8 × 4.5 |
| MAX98357A amplifier | board along the 7-pin header × across | `amp` [17.7, 18.8, 1.6] | **17.7 × 18.78** (clone, 2026-10-31); header row ~2.4 from its edge, speaker pads ~3.1 from the opposite edge at 3.5 pitch, SD pull-up marked 105 (photo), SD 36 mV with 10 kΩ to GND at Vin 4 V (E-M1, 2026-10-31) | folded in (PLAT-AUDIO-AMP-001). Replaces the first board, 22.4 × 38.4 (2026-10-28), not a MAX98357A and without a shutdown pin. PCB thickness not measured |
| Speaker | width × height × thickness | `spk` [13.8, 7.15, 25.27] (x, y, z) | **25.27 × 13.80 × 7.15**, 4 Ω 2 W (2026-10-29); short-end tabs 2 mm, nub 2.9 wide in the middle of each short edge, membrane flush with the face, no rim on the long edges | folded in (PLAT-MECH-SPEAKER-001). Earlier candidates did not fit: boxed 66 × 30 × 17 (2026-10-28), bare oval driver 28.6 × 40 × 11.6 (wider than the 27.2 interior) |
| TPS63020 | width, depth, PCB | `bk` [26.2, 17.4, 1.6] | **[26.7, 17.7, 1.6]** | no model warning; only 0.25 side play in the 27.2 interior (printed walls shrink it): widen the slot into the walls at merge |
| TPS63020 | inductor height | `bk_h` 4 | | |
| TPS63020 | free edge under the grooves | `bk_lip` 0.9 | a pad pair at each corner: centres 1.3 and 4 from the side edge (nearest pad edge ~0.5) → 0.9 runs under them | decided: wire only the inner pad of each pair (centre 4 from the edge), the outer one stays bare (no solder underneath) → `bk_lip` 0.9 unchanged, full length |
| microSD reader | free edge under the grooves | `sd_lip` 1.2 | **1.0** (more room for the GND pad) | 0.8 min grip with the 0.2 groove play; socket check OK |
| Polyfuses | width, height, thickness | `fuse` [12, 14, 3.2] | **[15, 16, 2.5]**, marked XF160 (1.6 A hold / ~3.2 A trip: same rating as the MF-R160) | thinner: 2.1 under the DS3231 stop (OK). **Conflict**: 15 wide > 14.2 between the top-shelf screw posts (x 4.6 / 25.8, Ø7, row z 103) → model WARNING. **Proposal (2026-10-27)**: move each fuse off the top shelf, standing flat against the inner front wall in front of the cell, between the two cradles (free: y 1.6–9.9 = 8.3 deep, z 38.7–85.7 = 47 high, full width), high up (z ~68–85) so the B+ loop from the + tab stays short; two ribs + a dab of glue. Frees the top shelf and the DS3231 stop. **Validated** |
| Power-path perfboard | width, depth, thickness | `pp_b` [26.6, 20, 1.6] | thickness **1.5** (pad perfboard); size = cut to the plan | dry fit of the bare board in the printed left leg (2026-12-20, user report, not measured): slides in its grooves, the lid closes |
| Power-path perfboard | tallest part (D1 lying) | `pp_parts` 6 | D1 lying **5.2** → keep 6 (leads / solder above it) | |
| Stripboard P1 / P2 | thickness | `hub_b[2]` 1.6 | **1.61** → keep 1.6 | cut to 24 × 32; dry fit of the bare boards in the printed middle columns (2026-12-20, user report, not measured): both go in, the lids close (rib contact not checked) |
| TP4056 | R_PROG (PLAT-POWER-CHARGE-002) | 1.2 kΩ "122" (1 A, factory) | pending (E-M8) | fallbacks 2.4 kΩ "242" (0.5 A), then 3.6 kΩ "362" (0.33 A), if the leg wall goes > 45 °C during charge (E-M8 in open_questions.md) |

## Sensors, screens, connectors

| Part | Parameter | Current | Measured | Notes |
|---|---|---|---|---|
| AM312 | board mid-plane offset from the detector axis | `pir_pcb_dn` 1.85 | | |
| BME280 | width, length, PCB + can | `bme_b` [11.5, 15, 2.6] | **[12, 15.6, 2.6]** (PCB 1.62, 2.58 with the can) | header removed |
| BME280 | sensor can centre above board centre | `bme_port_dz` 0 | **0** (centred, 7.7 of 15.6) | |
| DS3231 (ZS-042) | right-angle header row depth in front of the board back | `rtc_hdr_y` 3 | **~4** (lid-side face → pin axis; standard right-angle header: plastic body then the bend) | |
| 1.3" screen | board, thickness, glass position (`active_dz`, `active_dx`), holes | `lcd130cs` module [27, 42], thickness 4 | board **27.35 × 42.12**, **3.3** with the protective film; 4 holes Ø2.54, centres ~1.7 from the long edges, **4.7** from the short edge on the pad side, **1.5** from the opposite one. Glass **27.35 × ~29.9**: flush with the long edges, 7.2 from the pad-side short edge, 5 from the other → glass centre 1.1 off the board centre, away from the pads → `active_dz` ≈ **−1.1** (pads at the top, active area assumed centred in the glass; check lit), `active_dx` 0 | holes asymmetric: not centred standoffs |
| 0.85" screen | glass position | — | | if used |
| Screens | back side parts | — | **3 high, from 8.7 below the pad row centre** | **No conflict** (dry fit 2026-10-27: right-angle header + female Dupont housings in place, clear of the parts). At merge: check the model's keep-out box against the parts so it does not flag a false clash; overall height PCB back → housing top **~6.9** (model box: ~3.9 incl. 1 mm key rib → raise to ~8 with the rib; check against the lid and parts behind the screens) |
| Screens | header pin row below the board top edge | `scr_hdr_dz` 2 | **1.4** (pad centre → short edge) | |
| C7 470 µF | Ø, length | `c7` [8, 12] | **8 × 11.5** → keep [8, 12] (margin) | |
| JST-XH | crimped male housing behind the shroud | `xh_male_back` 4 | **1.0** (male 8 overall − the model's 7 shroud) | plastic only; the wire bend is added separately in the keep-out boxes |
| JST-XH | XHP female: length, part outside the shroud once mated | `xh_female` [9.8, 4.3] | **[7, 1.7]** (female 7; mated 9.7 − male 8 = 1.7 out) | mated stack 1 + 7 + 1.7 = 9.7 = measured; 9.8 / 4.3 were datasheet guesses |
| Boards on the wall side | solder tails | ≤ 1 (`pcb_gap` 1.2) | | ADXL345, MAX98357A, micro-USB |
