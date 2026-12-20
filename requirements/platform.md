# Platform Requirements

<!-- Requirements are added here during Phase 2 of the RBD workflow. -->
<!-- Format: req(ID): title -->

### PLAT-POWER-CHARGE-001

**Title:** Protected TP4056 module charged through a separate micro-USB breakout

**Status:** validated

**Dependencies:** [TECH-POWER-CELL-001](technical.md#tech-power-cell-001)

derives_from: [FUNC-POWER-CHARGE-001](functional.md#func-power-charge-001)

**Description:** The charger is one protected TP4056 module (U1, with DW01) lying flat in the left leg. Its own micro-USB is desoldered. A micro-USB breakout in the left foot (position: [PLAT-MECH-CHARGEPORT-001](#plat-mech-chargeport-001)) feeds its IN+ / IN− pads (net VUSB).

### PLAT-POWER-CHARGE-002

**Title:** Charge current set by R_PROG on the TP4056 module

**Status:** validated

**Dependencies:** [PLAT-POWER-CHARGE-001](platform.md#plat-power-charge-001), [PERF-POWER-CHARGE-001](performance.md#perf-power-charge-001), [PERF-POWER-THERMAL-001](performance.md#perf-power-thermal-001)

derives_from: [TECH-POWER-CHARGE-001](technical.md#tech-power-charge-001)

**Description:** The TP4056 module keeps its factory R_PROG, 1.2 kΩ ("122"): the charge current is 1 A. This value holds until the leg wall test of [PERF-POWER-THERMAL-001](performance.md#perf-power-thermal-001) is run at 1 A (E-M8, [open_questions.md](../open_questions.md), which lists the fallback values). The fitted R_PROG is 1.2 kΩ ± 5 % (1.14–1.26 kΩ) and is recorded in [measurements.md](../hardware/measurements.md); the charge current into a half-empty cell is 1200 / R_PROG (A, R in Ω) within ± 10 %, and the TP4056 case stays < 60 °C after 15 min in open air.

### PLAT-POWER-HOTPLUG-001

**Title:** TVS D3 and capacitor C9 on the TP4056 input pads

**Status:** validated

**Dependencies:** [PLAT-POWER-CHARGE-001](platform.md#plat-power-charge-001)

derives_from: [TECH-POWER-HOTPLUG-001](technical.md#tech-power-hotplug-001)

**Description:** A unidirectional SMAJ5.0A TVS (D3) and a 22 µF electrolytic (C9) are soldered across the TP4056 IN+ / IN− pads, with D3's cathode band and C9's + on IN+.

### PLAT-POWER-PROTECT-001

**Title:** The DW01 on the TP4056 module protects the pack

**Status:** draft

**Dependencies:** [PLAT-POWER-CHARGE-001](platform.md#plat-power-charge-001)

derives_from: [TECH-POWER-PROTECT-001](technical.md#tech-power-protect-001)

**Description:** The pack protection is the DW01 and its MOSFET pair on the TP4056 module, switching OUT−. OUT− opens between 2.3 and 2.5 V on over-discharge, and the module's quiescent current with USB out is < 10 µA (see [power_budget.md](../hardware/power_budget.md)).

### PLAT-POWER-FUSE-001

**Title:** XF160 polyfuses F1 / F2 at each cell's + plate

**Status:** validated

**Dependencies:** [TECH-POWER-CELL-001](technical.md#tech-power-cell-001)

derives_from: [TECH-POWER-PROTECT-002](technical.md#tech-power-protect-002)

**Description:** Each cell's + lead goes through an XF160 polyfuse (1.6 A hold, ~3.2 A trip, 30 V): F1 in the left leg, F2 in the right leg. Each stands on the inner front wall in front of its cell, between the cradles, before the wire leaves the cell bay. Each fuse is < 0.2 Ω cold and drops < 0.15 V at a 1 A pack load, and both branches read the same voltage within 0.02 V.

### PLAT-POWER-PATH-001

**Title:** Power path Q1 / D1 / R1 on the power-path board

**Status:** validated

**Dependencies:** [PLAT-POWER-CHARGE-001](platform.md#plat-power-charge-001), [PERF-POWER-PATH-001](performance.md#perf-power-path-001)

derives_from: [FUNC-POWER-PATH-001](functional.md#func-power-path-001)

**Description:** The circuit is: a 1N5822 Schottky D1 from VUSB to VPATH; a logic-level P-MOSFET Q1 (AO3401A, D on OUT+, S on VPATH, G on VUSB); R1 4.7 kΩ from Q1's gate to GND. The choice of parts and values is justified in [design_notes.md](../hardware/design_notes.md) (*Parts*). When the supply is unplugged, VUSB falls below 0.5 V within 1 s.

### PLAT-POWER-SWITCH-001

**Title:** Slide switch SW1 between VPATH and VSYS

**Status:** draft

**Dependencies:** [PLAT-POWER-PATH-001](platform.md#plat-power-path-001)

derives_from: [FUNC-POWER-SWITCH-001](functional.md#func-power-switch-001)

**Description:** SW1, a mini slide switch in the floor of the left leg, sits after the power-path merge (VPATH) and before VSYS. Its contacts are rated ≥ 2 A (the 4 Ω speaker's peaks reach ~1 A on VSYS on top of the ~0.3 A of the rest). Its temperature rise is ≤ 10 °C after 10 min at 2 A. SW1 is rated 3 A 125 V (marking, see [measurements.md](../hardware/measurements.md)); pending: the temperature-rise bench check.

### PLAT-POWER-REG-001

**Title:** TPS63020 module U9 makes the 3.3 V rail

**Status:** validated

**Dependencies:** [PERF-POWER-REG-001](performance.md#perf-power-reg-001)

derives_from: [TECH-POWER-REG-001](technical.md#tech-power-reg-001)

**Description:** A TPS63020 buck-boost module (U9, left leg) is fed from VSYS on its own pair, with EN tied to VIN (always on after SW1). Its output goes to P1 and then the controller board's 3V3 pin. With nothing on its output, VOUT is 3.3 V ± 3 % (never 5 V) and its input idle current is < 0.1 mA (see [power_budget.md](../hardware/power_budget.md)); a few mA means it is stuck in PWM.

### PLAT-POWER-REG-002

**Title:** TPS63020 PS/SYNC tied to GND (power-save mode)

**Status:** validated

**Dependencies:** [PLAT-POWER-REG-001](platform.md#plat-power-reg-001)

derives_from: [TECH-POWER-REG-002](technical.md#tech-power-reg-002)

**Description:** The TPS63020's PS/SYNC pin is tied to GND (power-save mode) and is never pulled high: forced PWM could sink current from the 3.3 V rail when the controller board's own regulator drives it too.

### PLAT-POWER-REG-003

**Title:** C1 220 µF low-ESR polymer capacitor at the controller's 3V3 pin

**Status:** validated

**Dependencies:** [PLAT-POWER-REG-001](platform.md#plat-power-reg-001), [PERF-POWER-REG-002](performance.md#perf-power-reg-002)

derives_from: [TECH-POWER-REG-001](technical.md#tech-power-reg-001)

**Description:** C1, a 220 µF 10 V low-ESR polymer capacitor (ESR ≤ 25 mΩ), sits at the controller board's 3V3 pin on its support board, with + on 3V3. The fitted part and why it is needed: [design_notes.md](../hardware/design_notes.md) (*Parts*).

### PLAT-POWER-DIST-001

**Title:** MAX98357A fed from its own VSYS pair, with C7 470 µF (Panasonic EEUFC1A471, 470 µF, 10 V, low ESR)

**Status:** validated

**Dependencies:** [TECH-POWER-GROUND-001](technical.md#tech-power-ground-001)

derives_from: [TECH-POWER-DIST-001](technical.md#tech-power-dist-001)

**Description:** The MAX98357A's VIN / GND get their own twisted VSYS / GND pair from the star point, with C7 470 µF at VIN (+ on VIN). The amplifier's GND goes to system GND, never to B−.

### PLAT-POWER-MONITOR-001

**Title:** VBAT/2 divider R2 / R3 into GPIO1 (ADC1)

**Status:** validated

**Dependencies:** none

derives_from: [FUNC-POWER-MONITOR-001](functional.md#func-power-monitor-001)

**Description:** R2 / R3 (1 MΩ / 1 MΩ) divide the TP4056 B+ pad voltage; the sense wire carries B+ only behind R2. The midpoint (VBAT/2) goes to GPIO1, an ADC1 channel usable with Wi-Fi on. C6 100 nF ceramic (never tantalum) sits from GPIO1 to GND at the S3. Where each resistor sits: [design_notes.md](../hardware/design_notes.md) (*Parts*). VBAT/2 is B+ / 2 within ± 2 % with the switch on, the switch off and the charger plugged in.

### PLAT-POWER-DETECT-001

**Title:** USB_DET divider R15 / R16 into GPIO21

**Status:** validated

**Dependencies:** [PLAT-POWER-PATH-001](platform.md#plat-power-path-001)

derives_from: [FUNC-POWER-DETECT-001](functional.md#func-power-detect-001)

**Description:** R15 68 kΩ from VUSB and R16 100 kΩ to GND make USB_DET, which goes to GPIO21, with C8 100 nF to GND at the S3. USB_DET is 2.8–3.3 V with the supply plugged in (never > 3.3 V), and < 0.2 V within 1 s of unplugging.

### PLAT-POWER-VSENSE-001

**Title:** VSYS sense: NPN level detector into GPIO47

**Status:** validated

**Dependencies:** [TECH-POWER-BACKFEED-001](technical.md#tech-power-backfeed-001)

derives_from: [FUNC-POWER-VSENSE-001](functional.md#func-power-vsense-001)

**Description:** BC547: base from VSYS through 1 MΩ, 330 kΩ base to GND, emitter to GND, collector to GPIO47 with the internal pull-up enabled only while reading. GPIO47 works at 1.8 V: only that internal pull-up feeds the line, nothing outside the controller does. Rail present = GPIO47 low, from a VSYS threshold inside the 2.3–3.0 V window of [FUNC-POWER-VSENSE-001](functional.md#func-power-vsense-001) (below the minimum of the rail on battery); no voltage above 3V3 reaches the pin. The wire through the tube carries VSYS only behind 1 MΩ. Fitted: BC547B (Q4). Placement, threshold spread and standing current: [design_notes.md](../hardware/design_notes.md) (*Parts*) and [power_budget.md](../hardware/power_budget.md).

### PLAT-POWER-VBUS-001

**Title:** Controller board's 5 V contact removed from its support's header

**Status:** draft

**Dependencies:** none

derives_from: [TECH-POWER-VBUS-001](technical.md#tech-power-vbus-001)

**Description:** The controller board's 5 V pin is connected only on that board (its USB-C receptacle and its own regulator): the matching contact is pulled out of the support board's female header, so the 5 V pin touches no net of the support board.

### PLAT-POWER-GATE-001

**Title:** Q5 switches the microSD 3V3 from SD_EN on GPIO42

**Status:** validated

**Dependencies:** [PLAT-POWER-REG-001](platform.md#plat-power-reg-001)

derives_from: [FUNC-POWER-GATE-001](functional.md#func-power-gate-001)

**Description:** Q5 (AO3401A, on the power-path board) switches +3V3 to SD_3V3 on the high side. Its gate is on SD_EN (GPIO42, low = card powered), and R22 100 kΩ pulls the gate up to 3V3 so the card stays off while the pin floats.

### PLAT-POWER-SLEEP-001

**Title:** Battery-fed status LEDs removed

**Status:** validated

**Dependencies:** none

derives_from: [TECH-POWER-SLEEP-001](technical.md#tech-power-sleep-001)

**Description:** The power or status LEDs are removed from the ZS-042, the TPS63020 module, the GY-291, and the microSD breakout (the BME280 board has none), and the controller board's power LED and RGB LED (on GPIO38, which MIC_WS uses) are removed too. The TP4056 charge LEDs stay (they run on USB power only).

### PLAT-POWER-SLEEP-002

**Title:** DS3231 32 kHz output disabled

**Status:** validated

**Dependencies:** none

derives_from: [TECH-POWER-SLEEP-001](technical.md#tech-power-sleep-001)

**Description:** At start-up the firmware clears the EN32kHz bit (bit 3) of the DS3231's control/status register 0x0F, and leaves the other bits unchanged.

### PLAT-MECH-CHARGEPORT-001

**Title:** Charge port at the heel of the left leg

**Status:** validated

**Dependencies:** [PLAT-POWER-CHARGE-001](platform.md#plat-power-charge-001)

derives_from: [FUNC-POWER-CHARGE-001](functional.md#func-power-charge-001)

**Description:** The micro-USB breakout stands against the outer side wall of the left foot, its receptacle axis horizontal along y. The receptacle mouth is at most 1 mm inside the back face, and its centre is ≥ 6 mm above the floor, so a plug overmold up to 11.6 × 8 mm clears both the table and the leg edges. The breakout is held so that the plug's insertion force (≤ 35 N, micro-USB spec) does not move it, and the lid can still be removed without unsoldering anything. The foot floor has no port opening.

### PLAT-MECH-SWITCH-001

**Title:** Power switch seated in a pocket of a floor pad of the left leg

**Status:** validated

**Dependencies:** [PLAT-MECH-CHARGEPORT-001](platform.md#plat-mech-chargeport-001)

derives_from: [FUNC-POWER-SWITCH-001](functional.md#func-power-switch-001)

**Description:** SW1 (slide switch, 3 A 125 V; body 9.75 × 8.17, lever 3.96 × 3.75 with 2.2 mm of travel, mounting plate 19.5 × 8 × 0.42, see [measurements.md](../hardware/measurements.md)) rests, plate flat, in a 0.6 mm deep pocket that follows its plate outline with 0.15 mm of play, on a pad of the left leg floor. The pocket locates it in x and y, without pins or screws, and takes the lever force; a drop of glue only keeps it from lifting. It is moved 3 mm towards the right side wall so that the pocket clears the charge port. The lever points down into a floor slot, its tip 0.5 mm above the underside: nothing sticks out under SPIT, it is flipped with a pen tip. The lever slides freely over its whole travel.

### PLAT-MECH-CONTACT-001

**Title:** Cell contact plates located on their shelves without glue

**Status:** validated

**Dependencies:** [PLAT-MECH-SWITCH-001](platform.md#plat-mech-switch-001)

derives_from: [TECH-POWER-CELL-001](technical.md#tech-power-cell-001)

**Description:** Each cell contact plate (flat part 13 × 11 × 1.2, centred 3 × 7.5 solder tab, 18.5 overall; see [measurements.md](../hardware/measurements.md)) is located on its shelf without glue: its flat part centred under the cell axis, two stops at its front corners on either side of the tab, two side rails open towards the lid, 0.2 mm of play per side. The guides are 1.0 mm high, below the plate face, so the cell cannot touch them. Their faces towards the front are 45° ramps: no support when the column prints front face down. The tab ends 3 mm over the wire slot. The cell, shelf and lid screw positions do not change. With the cell in and the lid closed, both plates stay in place without glue.

### PLAT-MECH-PIVOT-001

**Title:** Column pivot bores: teardrop, glued 8.00 / turning 8.02 for the 7.93 brass tube

**Status:** validated

**Dependencies:** none

derives_from: [FUNC-MECH-JOINT-001](functional.md#func-mech-joint-001)

**Description:** Each column joint turns on a brass tube (7.93 measured outer Ø), glued into one column and turning in the next. The pivot bores are horizontal when the columns print front face down, so they are teardrop-shaped (point toward the print top, self-supporting 45° ceiling, no support inside the bore). Drawn Ø: glued side 8.00 (tight: sanded to fit, no play), turning side 8.02 (turning force and side play within [FUNC-MECH-JOINT-001](functional.md#func-mech-joint-001)); see [measurements.md](../hardware/measurements.md). Each pivot bore sits in a solid block from the front wall to 2.5 mm behind its Ø14 boss, from 3 mm below the boss up into the column top wall: ≥ 3.5 mm of wall around the bore, including at the teardrop point, so the tube pushing across the layers does not split them. Tight beats loose: a bore that binds is sanded or reamed with an 8 mm drill. The bore clearance alone would let the column tilt ~1° on the tube (~4 mm at the foot); the tilt is taken out by the retaining collar, glued on the tube against the inner face of the turning boss with a 0.1 mm paper shim, removed once cured: the boss is then held between the collar and the bearing ring with ≤ 0.1 mm axial play.

### PLAT-MECH-COLLAR-001

**Title:** Each joint is held together by a collar glued on its tube, its bore sized for the print process

**Status:** validated

**Dependencies:** none

derives_from: [FUNC-MECH-JOINT-001](functional.md#func-mech-joint-001)

**Description:** Each joint is held together axially by a printed collar glued on the tube inside the turning column, against its boss: the turning column cannot slide off the tube, and still turns. The collar bore is its own dimension, sized for the print process used (printer, filament, print orientation), not derived from the pivot bores: the collar goes on the tube by hand up to the boss, without play that would let it tilt. The calibrated value and its measurements are recorded in [measurements.md](../hardware/measurements.md).

### PLAT-MECH-SDSLOT-001

**Title:** microSD breakout held sideways by its grooves, 0.5 mm per side

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-MOUNT-001](technical.md#tech-mech-mount-001)

**Description:** The grooves of the microSD board stop `sd_side_clr` = 0.5 mm from each side edge of the board: the side blocks are solid from the side walls up to there. `flat_slot` takes an optional side clearance: given, the groove bottom sits at the board edge minus it, cut into the walls for a board wider than the interior (buck-boost, `bk_clr`); not given, the grooves still run to the side walls (TP4056 0.9 mm and power-path 0.6 mm total play, both printed and within 1 mm). The board slides in without forcing, with a total side play of 2 × `sd_side_clr` (≤ 1 mm).

### PLAT-MECH-LIDSTOP-001

**Title:** Lid stops on the column side walls

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** Stops on the column side walls carry the lid at each entry `[column, z, side, length]` of `lid_stops` (side: both walls unless one is named; length 5 mm unless given): both legs at the thirds of the battery bay (lid screw rows 0–1); the right leg (DS3231 zone, nothing else near its lid) halfway between screw row 1 and the stop just under its splint, then on both sides of the splint; the left leg on the right wall only (a parked connector on the left) between the TP4056 and the splint, 4 mm long (1.5 mm above the TP4056 parts, which can lift by 1 mm); the left middle column on both sides of its splint; the right middle column just under the band of its (unloaded) controller lid tabs and on both sides of its splint. The splint zone (Ender halves, `seam_z ± splint_h / 2`, + 0.5 mm) stays free of stops. Each stop: 2.5 mm out from the side wall, its top face in the lid's inner plane (`lid_y`), its underside at 45° (no support when the column prints front face down); the lid edge rests on ~2.3 mm of it. The cells stay ≥ 4 mm from the stops, and the stops stay clear of the cell cradles.

### PLAT-MECH-FEET-001

**Title:** Column floors flat, front and back edges rounded for the anti-slip silicone

**Status:** validated

**Dependencies:** none

derives_from: none

**Description:** The underside of every column floor is flat between its front and back edges: no recess for stick-on rubber feet and no pad behind one. Both edges are rounded over the full width of the column, tangent to the floor, so that a tilted leg rests on a curved band rather than on a sharp edge. The rounding stays within 45° of overhang and prints without support. Grip comes from liquid silicone applied by hand on these two bands, not modelled.

### PLAT-MECH-HUBRIB-001

**Title:** Distribution boards P1 / P2 held by two lid ribs, clear of the lid screw posts

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** In each middle column, the lid carries one rib along each side edge of the distribution board (P1 / P2, standing in its mount): from 1 mm above the board's bottom edge to 1 mm below its top edge, from 0.3 mm off the inner face of the side wall to 1.5 mm over the board's side edge (`hub_lip`); these two values are fixed, the rib width (x) follows from the board width (2.8 mm with the 24 mm board). Each rib bears on the board's back (solder side) with 0.15 mm play only on two pads 2.2 mm long (z), one at each end of the rib, over the end rows of holes (rows 1 and 12), and is set back 2 mm from the board's back between them. Rows 1 and 12 of P1 / P2 carry no solder joint, wire, link or jumper at their edge holes (columns A / I; keep-out in `tools/boards.py`), so nothing on the edge hole columns touches a rib. No P1 / P2 rib overlaps the footprint of a lid screw post (Ø7). The ribs stand vertical when the lid prints outer face down (no overhang) and print solid.

### PLAT-MECH-S3TAB-001

**Title:** Controller lid tabs at least 3 mm wide, on the carrier's pad-free bands

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** Each lid tab that holds the controller's carrier from behind is at least 3 mm wide across the column and 2.5 mm along it. It reaches over the carrier only in the bands with no pads (below the first pin row, above the last), so it touches no pad and no soldered wire.

### PLAT-MECH-S3MOUNT-001

**Title:** Controller seated low in the left middle column, short bottom posts bearing on its carrier, buttons and USB-C reachable behind plugs

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** The controller and its carrier stand on the bottom wall of the left middle column, with the USB-C plug facing its opening in that wall. In front, the board bears on two ribs at its top band and, near the bottom wall, on one support against the front face of its USB-C receptacle; nothing stands in front of it between its buttons and its pin rows. The two bottom lid screw posts of that column keep their diameter but run only from the lid down to 0.15 mm above the carrier's back (5.85 mm, for M2.5 × 6 screws), and bear on the carrier's bottom corners in place of the lower lid tabs. Nothing touches the controller board's edges or its solder joints: the side guides stand only behind the controller board, along the carrier, start with a 45° slope and leave 0.4 mm of total side play (drawn). Each side wall has one hole facing each of the two buttons (0, RST), large enough for a paper clip. Each button hole and the USB-C opening sit in a square recess half the wall thick on the outer face, closed by a printed plug.

### PLAT-MECH-SCREEN-001

**Title:** Screen glass half sunk in the front wall, window on the lit area, board on two supports

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** The screen's glass sits in a pocket in the front wall, half the wall thick, the size of the glass plus clearance. The window through the remaining half matches the lit area measured on the screen (23.4 × 23.3, from 8.5 to 31.8 mm below the board's pin edge, centred across, on both screens), so the panel's unlit border and its ribbon stay hidden. Two supports on the wall's inner face, above and below the glass and clear of the header pins, hold the board's front at the glass thickness left out of the pocket (≥ 1.2 mm for the pin solder joints).

### PLAT-MECH-LIDSCREW-001

**Title:** Lid screw heads flush in counterbores

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** Every lid screw hole has a flat-bottomed counterbore on the lid's outer face, 5.4 mm wide and 0.9 mm deep, so the 5 mm × 0.9 mm wafer head of the M2.5 screw sits flush; its edge has a 0.3 mm 45° chamfer. At least 0.7 mm of lid stays under the head, and no screw tip reaches a board. Where a screw sits closer to the lid edge than its counterbore radius plus 0.8 mm, the counterbore runs out through that edge (a U-shaped slot as wide as the counterbore), so no wall of the lid is thinner than one extrusion line.

### PLAT-MECH-MICHOLE-001

**Title:** Microphone port open after printing

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** The microphone's sound hole through the front wall is 2 mm across (the front face prints on the bed: a 1 mm hole closes up), centred on the microphone's port.

### PLAT-MECH-BMEHOLE-001

**Title:** Weather sensor vent open after printing

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** The weather sensor's vent through the front wall of the right leg is 2 mm across (the front face prints on the bed: a smaller hole closes up), centred on the sensor.

### PLAT-MECH-LINES-001

**Title:** Column tops smooth

**Status:** validated

**Dependencies:** none

derives_from: [TECH-MECH-LID-001](technical.md#tech-mech-lid-001)

**Description:** The decorative lines on a column's front and sides stop 2 mm below its top face: no line runs out through the top edge, the top stays a smooth, unbroken surface.

### PLAT-AUDIO-AMP-001

**Title:** MAX98357A clone breakout, screw terminal left off, speaker wires soldered

**Status:** validated

**Dependencies:** [PLAT-POWER-DIST-001](platform.md#plat-power-dist-001)

derives_from: [TECH-AUDIO-SHUTDOWN-001](technical.md#tech-audio-shutdown-001)

**Description:** The amplifier is a MAX98357A breakout with the Adafruit pinout (LRC, BCLK, DIN, GAIN, SD, GND, Vin), 17.7 along its header × 18.8 measured, in the `amp` slot of the right middle column, header row at the top. GAIN stays unconnected (default gain); the speaker screw terminal is not fitted and the speaker's grey 26 AWG pair is soldered to the OUT+ / OUT− pads. The schematic, the boards and the AMP_SD circuit are unchanged. At boot the shutdown pin stays below 0.1 V.

### PLAT-MECH-SPEAKER-001

**Title:** 4 Ω 25.3 × 13.8 × 7.2 speaker glued behind the lower black panel of column 2

**Status:** validated

**Dependencies:** [PLAT-AUDIO-AMP-001](platform.md#plat-audio-amp-001)

derives_from: [FUNC-AUDIO-SPEAK-001](functional.md#func-audio-speak-001)

**Description:** The rectangular speaker (4 Ω, 2 W, 25.27 × 13.80 × 7.15 measured) stands in the right middle column, membrane forward behind the lower black panel, long axis vertical, centred across the column and just under the splint, which hides the panel's top 10 mm (its membrane faces the open part of the panel). Its membrane is flush with its front face and its long edges have no rim, so nothing bears on them or on the membrane, and the window in front of it clears the whole membrane, leaving it room to move. It slides in from the lid side into a cradle that holds it on its four sides across its whole thickness: a rail along each long side, a stop under it and a stop over it. The bottom stop is slotted for the nub of the lower short edge, the top stop for the solder block and its wires; both slots are open towards the lid. In front, only its two short-end mounting tabs bear: the lower one on a pad of the front wall, the upper one on a crossbar of the column across the panel hole. The black plug rests on this crossbar too: it is supported on its four sides and carries no part of the speaker mount. The four Ø2 corner holes are not used (printed pins that thin are not reliable), and the speaker is held by glue only: hot glue on both short-end tabs and a continuous bead along the long sides, which also seals the front from the back (never cyanoacrylate near the membrane). Nothing on the lid touches it. Replacing it means peeling the hot glue (a drop of isopropyl alcohol releases it), nothing is unsoldered; the closed column is its back volume (no hole behind the speaker). The grille slots of the black plug cover the membrane. The speaker is clear of the column walls, the controller lug, the lid screw rows and the amplifier slot, and does not rattle when the robot is shaken by hand. The amplifier's side supports stop short of its pin row, clear of the solder joints.
