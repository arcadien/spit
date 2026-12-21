# Wiring documents review: SPIT, branch `mech-pivot-bore`

Paths and line numbers are those of `mech-pivot-bore` at 7bfb444 (2026-12-20), relative to the repository root. Defects that only concern the S3 Mini or its carrier are left out, as asked. Nothing in the repository was changed.

The wire data itself is sound. `hardware/spit_wiring.html` is the weak document: it is written by hand and has drifted from the sources. The wiring guide has a build-order problem (rows 1 to 4).

## 1. Findings

| # | Severity | Document, location | What is wrong | What the source says | Fix at |
|---|---|---|---|---|---|
| 1 | error | Wiring guide, introduction (PDF p. 1): "everything is done outside SPIT, fitting comes at the end" | Followed literally, the harness cannot be installed. Once both ends of a tube bundle are soldered or crimped, the tube and its connectors no longer pass the 8 mm pivot bores. Steps 5 to 7 only say to thread the tube before crimping; they never say to have the columns on it. | `README.md:189` "Tubes glued in their fixed column, harness threaded bare, collars". `design_notes.md:501-503`: bundles "cannot be threaded with connectors on them". `design_notes.md:559-560`: pull each end out of the back to crimp it. `requirements/platform.md:268`: closed bores, 8.00 / 8.02. | `tools/harness.py:612-613`, plus the "Before" lists of steps 5, 6, 7 (`:121`, `:127`, `:131`) |
| 2 | error | Wiring guide, step 6, diagram 3/3 (PDF p. 24) | W90 (VSYS) and W91 (amplifier GND) run behind the P2 box at the same height as its ports C10 and C9. It looks as if VSYS lands on P2 GND and amplifier GND on P2 3V3. Same effect on p. 23: W84-W87, W77 and W78 pass behind P2. The tables are right. | W90 and W91 go from X13 M to X5 F, without touching P2 (`tools/harness.py:85-87`) | `diagram()`, `tools/harness.py:352-445`: route through-wires around blocks, or put P2 and W90 / W91 in separate diagrams |
| 3 | error | Wiring guide, step 1 "Before" list | It never says to desolder the TP4056's own micro-USB and file off the two nubs. A builder finds out after soldering D3, C9 and up to 9 wires that the 28.7 mm board does not fit the 27.2 mm interior. | `requirements/platform.md:16` "Its own micro-USB is desoldered"; `measurements.md:47`; `bring-up.md:17` | `tools/harness.py:97-101` |
| 4 | error | Wiring guide, whole document; `bring-up.md` section 3 | Two test orders that never mention each other (no match for "bring-up" in the guide, none for "harness" in the sheet). Guide step 1 solders the three power boards together, while bring-up 3.1 and 3.5 test the TP4056 and TPS63020 **alone**. Guide step 4 powers P1 from the S3's USB without the check "3V3 ↔ GND on P1 > 1 kΩ, C1 / C12 polarity, strip cuts". The guide also omits removing the status LEDs. | `bring-up.md:3` (nothing on the 3V3 before 3.6), `:45`, `:54`, `:75`, `:79`; `PLAT-POWER-REG-001.md` Setup 1 "module alone" | `tools/harness.py:95-136` (link each step to its bring-up step, add the checks) and `tests/bench/bring-up.md:51` |
| 5 | error | Wiring diagram: VBAT/2 and VSENSE_B | Both wires are drawn **brown**, the colour of the enable signals. The page's own legend says grey (line 88). | Grey: `design_notes.md:432`, `tools/boards.py:166`, `:177` | `hardware/spit_wiring.html:359`, `:361`, then regenerate the SVG |
| 6 | error | Wiring diagram: microSD supply | The 3V3 wire goes straight from the TPS63020 to the reader, bypassing Q5, and has no rings. SD_EN is not drawn at all; neither is INT1. | SD_3V3 leaves P4 hole I6, after Q5: white, 3 rings, to X15 (`tools/boards.py:300`). SD_EN is on P4 H5 (`:301`). INT1 goes to X2 (`:163`). | `hardware/spit_wiring.html:400-404`, plus two wires to add |
| 7 | warning | `bring-up.md:55`; `TECH-POWER-CHARGE-001.md` (Equipment, step 1); `PLAT-POWER-CHARGE-002.md` (step 2) | The procedures plug USB into the TP4056's own socket, but `bring-up.md:17`, already ticked, had it desoldered. | `requirements/platform.md:16`: feed 5 V on the IN+ / IN− pads through J1 | These three sheets |
| 8 | warning | Guide step 1 test 3; `FUNC-POWER-SWITCH-001.md` step 3; `PERF-POWER-PATH-001.md` step 2; `bring-up.md:65` | 5 V is applied while a bench supply stands in for the cells. The TP4056 then pushes up to 1 A into a supply that usually cannot absorb it. This is my electrical inference; no document covers it. | `PERF-POWER-PATH-001` step 3 already uses a real cell for this reason | `tools/harness.py:102-104` and the sheets: use a half-empty cell, or a load across the supply larger than the charge current |
| 9 | warning | Wiring diagram: wires in the left tube | The drawing says **12**; the table on the same page says 14. | 14, counted from `harness.py`; `design_notes.md:391` | `hardware/spit_wiring.html:313` |
| 10 | warning | Wiring diagram: F1 / F2 | Note and drawing put the fuses "flat on the upper shelf (z 100.5–103.7)". | Standing on the inner front wall in front of the cell, z 69–85 (`design_notes.md:218-219`, `measurements.md:64`) | `hardware/spit_wiring.html:155`, `:333-334` |
| 11 | warning | Wiring diagram: charge port | Drawn a second time under the floor ("µUSB", "floor: charge + switch"). Only the red VUSB wire is drawn, not its black GND. | Port at the heel, at the back (`design_notes.md:225-228`); W25 is the black, purple-band GND | `hardware/spit_wiring.html:316-318`, `:328` |
| 12 | warning | Wiring diagram, whole page | No wire end type and no length, and no link to the guide that has them. The speaker pair is drawn as thin 30 AWG. | Project check and `CLAUDE.md`: each end typed, each wire with a length. Speaker is 26 AWG, soldered at both ends (`tools/harness.py:88-89`). | `hardware/spit_wiring.html:68-71` (at least a link), `:398` |
| 13 | warning | `design_notes.md:22`, `:346-348`; schematic, SW1 | Old switch: body 12.95 × 6.9, 6 mm travel, 10.6 × 4.6 slot, "rating to check (often only 0.3–0.5 A)"; the schematic says "inter. ≥ 1 A". | TC-R13-603C-05, 3 A, 9.75 × 8.17, travel 2.2, slot 6.8 × 4.5 (`measurements.md:55-57`); ≥ 2 A required (`platform.md:88`) | `design_notes.md` and `tools/kicad_sch_gen.py:308` |
| 14 | warning | `design_notes.md:229` | The TP4056's micro-USB "stays unused". | It is desoldered (`platform.md:16`) | `design_notes.md:229` |
| 15 | warning | `bom.md:53`, `shopping_list.md:25` | 30 AWG wire "~20.3 m", "≤ 3.6 m per colour". | 21.16 m in total, yellow 3.66 m (computed from `harness.py`). The colour table in `design_notes.md` adds up to 21.2 m. 26 AWG is 7.76 m: fine. | `bom.md:53`, `shopping_list.md:25` |
| 16 | warning | "~16 cm of wire" from J1: `design_notes.md:18`, `TECH-POWER-HOTPLUG-001.md:7`, `requirements/technical.md:64`. "~35 cm" from the TPS63020 to C1: `design_notes.md:24` | Both are about half of the real wire. The first one sets the hot-plug overshoot that C9 and D3 must handle. | J1 → X10 → TP4056: W24 24 + W16 9 = 33 cm. TPS63020 → X13 → P1 → P3: W22 11 + W68 33 + W30 29 = 73 cm. | These documents; the requirement needs the user's validation |
| 17 | warning | Guide diagrams, steps 1, 2 and 7 (PDF p. 4, 8, 29) | Text overlaps: "B+ pad (R2 1 MΩ in line at the pad end)" covers the signal name and runs out of the TP4056 block; also "IN+ (VUSB)", "F1 (+ plate)", "F2 (+ plate)", "centre lug". In step 1 the wires between the two columns of blocks cannot be followed, only matched by W number. Bands and rings are not drawn, so VUSB, OUT+, VPATH and VSYS look the same. | — | `tools/harness.py:399-401` (text positions), `:372` (32 px gap), `:430-431`; shorter label at `tools/boards.py:298` |
| 18 | warning | Guide, wire end legend | The XHF entry names only X12 for the cell side. | X16 is also female on the cell side (`tools/boards.py:73-81`, `design_notes.md:538`) | `tools/harness.py:622` |
| 19 | warning | Schematic PDF, top left | C9 sits on the sheet frame: its symbol, "C9" and "22µ 16V" are crossed by the border. R2's text runs into U9. | — | `tools/kicad_sch_gen.py:297`, `:310` |
| 20 | warning | Wiring diagram, note on power | "or if USB_DET is high (S3 powered from the PC USB, switch off)". | USB_DET high means the charger is in the charge port, not a PC (`design_notes.md:143`) | `hardware/spit_wiring.html:154` |
| 21 | warning | Hole sizes: diagram lines 102, 104, 163, 298; `bom.md:20-21` | PIR hole Ø10, BME280 vent Ø1.5, microphone hole Ø1. | Ø11.5 (`spit.scad:278`), 2 mm (`platform.md:400`), Ø2 (`spit.scad:246`) | These two files |
| 22 | nit | French left in drawings | Diagram: "jambe gauche", "milieu…", "3,3 V", "(micro)". Schematic: "inter.", "1,2k", "3,3 V", "18650 G / D", "CMS". Board plans: "Composants", "br." for pin. Guide: "case" for cavity. | Documentation is in English (`CLAUDE.md`) | `spit_wiring.html:115`, `:250`, `:276`; `kicad_sch_gen.py:302`, `:308`, `:309`, `:314`, `:315`, `:525`; `boards.py:140`, `:908`, `:934` (`:1048` tests the string "CMS"); `harness.py:306` |
| 23 | nit | Dead pointers | `measurements.md:4` and `power_budget.md:27` point to a README checklist that no longer exists. `bring-up.md:123` names a section "Deep sleep and wake-up". `bring-up.md:33` still gives 8.00 / 8.05. | `bring-up.md`; section "Sleep and wake-up"; 8.00 / 8.02 (`platform.md:268`) | These files |
| 24 | nit | Guide layout | Step 3 prints an empty table, "Wires finished at this step (0)" (p. 12). Pages 6 and 13 carry one and three table rows. | — | `tools/harness.py:484-485` |

FINDINGS: 24 (errors 6, warnings 15, nits 3)

**Checked and consistent**
- `spit_harness.html` and the four board SVGs match their generators' current output exactly, compared in memory. The boards' own checks and their cross-check with the schematic generator report no error.
- 112 wires, 33 in 26 AWG. Every wire has two typed ends and a length. Tube counts are 14 / 19 / 6.
- Colours, rings and bands in `boards.py` and `harness.py` follow the colour code, on the + wire and on its GND.
- Connector names, pin orders and genders agree between `boards.py`, the guide, `design_notes.md` and the connector table of the diagram page.
- No GPIO contradiction between the schematic, the S3 plan, `design_notes.md`, the requirements and the bench sheets.
- OUT− and B− are never joined outside the charger. Q1, Q5, D1, D3, C1, C7 and C9 have the same orientation wherever it is given. Resistors sit on the board or harness side.
- Relative links and anchors in README, CONTRIBUTING, `open_questions.md`, `status.md`, `hardware/*.md` and `tests/bench/*.md` all resolve.
- Guide PDF: 38 pages, A4, text extractable, none blank. Schematic: one A2 page.

**Not checked**
- SVGs in a real browser. I converted them to images with a small script and Ghostscript, so fonts and text widths are approximate. I report no text-width problem from the SVGs.
- `spit_wiring.svg` against a fresh export: both files were last committed together and their texts match, but I did not run the export.
- ERC and the netlist of the `.kicad_sch` file (KiCad excluded). Nets were read from the generator.
- The S3 carrier plan as an image (out of scope now), and the guide's table-only pages, checked as text only.
- EXIF: the script ran on `renders` and `hardware` and printed nothing; I did not confirm that silence means a pass.
- `tools/harness_geometry.json` was trusted for lengths. It was not recomputed from the model.

## 2. Ponytail view: what the documentation could do without

I searched `tests/`, `tools/`, `scripts/`, the requirements and the links for dependencies. Line counts are approximate.

| # | Location | Cut or merge | Single source that stays | Lines gone | Who loses something |
|---|---|---|---|---|---|
| 1 | `spit_wiring.html:153-167` (Notes) | Delete, except the two safety notes: cell matching (`:158`) and CR2032 (`:161`). Findings 10, 20 and part of 21 disappear with it. | `design_notes.md` | 11 very long lines | Nobody; no tool reads them |
| 2 | `spit_wiring.html:131-152` (Connectors) | Replace by a link. Keep "plug / unplug only with the switch off, charger and USB-C out" (`:151`). | `design_notes.md:525-541` (`tests/test_docs.py` requires it there) | 20 | The schematic note `kicad_sch_gen.py:542` points here: redirect it |
| 3 | Guide "Full wire list", `tools/harness.py:644` (PDF p. 32-37) | Drop it: it repeats the step tables, and wires are numbered in the order they are finished | The step tables | 6 PDF pages, 1 code line + its navigation link (`:637`) | Anyone looking up a wire by number, slightly |
| 4 | `design_notes.md:363-379` (table under the sketch) | Delete; it even lists the speaker twice | *Colour code*, `design_notes.md:406-439` | 17 | Nobody |
| 5 | `spit_wiring.html:91-106` (Nets) | Delete; the colour legend above it is enough to read the drawing | `design_notes.md`, *Signals* and *Power and ground* | 16 | A reader who opens only this page: add a link |
| 6 | Tube contents: `spit_wiring.html:122-130` and `:313`, `design_notes.md:434-439`, `kicad_sch_gen.py:541` | Keep one hand-written table, or let `harness.py` print it. This is how "12" survived next to "14". | `design_notes.md:389-393` | 15 | Nobody |
| 7 | `shopping_list.md:75-79` (Sources) and the rows already in stock (`:33`, `:36`, `:37`, `:43`, `:44`, `:46`) | Delete: the links are already in the tables, the parts in the BOM | `bom.md`, and the *already in stock* reminder (`:69-73`), which `CLAUDE.md` relies on | 11 | Move any part missing from the reminder there first |
| 8 | `design_notes.md:121-144` (notes under *Signals*) | Merge repeats: BL_EN is described three times (`:107`, `:123-126`, `:128-129`), AMP_SD twice, shared RST twice | The *Signals* table | 8 | Nobody |
| 9 | `bring-up.md:8-35`, ticked lines only | Replace by a link; keep the open boxes and the TP4056 desoldering line (`:17`) | `measurements.md` | 10 | Nobody; the values are in `measurements.md` |
| 10 | `bring-up.md:117-123` (Firmware) | Replace by links | `design_notes.md`, *Signals* and *Sleep and wake-up*; `requirements/configuration.md` | 6 | Nobody; keep the runtime test line (`:124`) |

I would start with 1, 2 and 5. They remove most of the page that has drifted the most and leave it as what it is good at: a drawing.

## 3. Every place that names the S3 Mini, its carrier or GPIO 33 to 37

The search also matches plain "S3", "P3", "LOLIN" and the model's `s3_` / `d1_` names, so a few lines will not need a change.

**Generators and code**
- `tools/boards.py`: 1, 64, 66, 67, 109, 112-114, 116-119, 121, 123-125, 127, 134, 135, 140, 146, 180-184, 186, 187, 205, 209, 212, 214, 216, 218, 248, 256, 263, 298, 299, 301, 302, 313, 509
- `tools/harness.py`: 30, 31, 33, 110, 112-114, 118, 119, 123, 124, 141, 178, 179, 206, 207, 631, 641
- `tools/kicad_sch_gen.py`: 8, 277, 279, 342, 355-357, 360, 363, 366 (pin map with 33 to 37), 369, 371, 373, 376, 380 (R11 on pin 33), 385, 403, 425, 426, 428, 431, 462, 468, 471, 473, 475, 477, 478, 507, 524, 532, 536, 538, 539, 542, 590
- `tools/build4.sh`: 17, 60, 157. `tools/update_orca_project.py`: 40, 41
- `mechanical/scad/spit.scad`: 2, 140-170, 234, 241, 284, 298, 426, 529-532, 558-564, 587, 790, 799, 829-837, 1062, 1078, 1092-1095, 1108-1124, 1166, 1173-1218, 1383-1397, 1448-1452, 1514, 1525-1527, 1614, 1615, 1628, 1637, 1671-1674, 1713-1718, 1750

**Documents**
- `README.md`: 4, 12, 64, 112, 117, 190, 220. `CONTRIBUTING.md`: 75. `CLAUDE.md`: 19. `open_questions.md`: 13 (D-M9). `status.md`: 14, 50
- `hardware/design_notes.md`: 23, 24, 27-29, 35, 36, 38, 47, 61, 62, 64, 94, 104, 109, 111, 115, 117-119, 123, 129, 135, 141, 148, 150, 152, 160, 165-185, 299, 312, 319, 330, 332, 333, 370, 419, 439, 447, 456, 474, 479, 483-487, 501, 527, 529, 546, 551-554
- `hardware/bom.md`: 10, 27, 33, 37, 38, 40, 42, 48, 49, 56, 57, 66
- `hardware/shopping_list.md`: 13, 14, 16, 17, 37, 43, 71
- `hardware/power_budget.md`: 9, 18, 23, 35. `hardware/measurements.md`: 17-20, 36-40
- `hardware/spit_wiring.html`: 73, 79, 83, 96, 97, 99-101, 103, 111, 126, 127, 135, 151, 154, 159, 164, 281, 324, 348, 353, 360, 370

**Requirements**
- `requirements/platform.md`: 100, 112, 116, 124, 148, 160, 164, 172, 176, 184, 188, 196, 208, 332, 340, 344, 352
- `requirements/technical.md`: 194

**Tests**
- `tests/test_platform.py`: 12-14, 81, 82, 102, 104, 119, 127-129, 132, 135, 150-152
- `tests/test_mechanical.py`: 12, 211-219, 230-244, 283, 285
- `tests/test_audio.py`: 7, 9. `tests/test_harness.py`: 6, 7
- `tests/bench/bring-up.md`: 8, 82, 85-88, 96, 117, 122
- `tests/bench/`: `FUNC-POWER-GATE-001.md` 4, 7; `PERF-POWER-REG-002.md` 7, 14; `PLAT-POWER-SLEEP-001.md` 8, 15; `TECH-POWER-REG-002.md` 7, 16; `TECH-POWER-VBUS-001.md` 7, 11

**Regenerate, do not edit**
- `hardware/kicad/spit.kicad_sch`, `spit.kicad_sym`, `spit_schematic.pdf`; `hardware/spit_harness.html` and `.pdf`; `renders/spit_wiring.svg`; `renders/spit_board_*.svg` (P1, P2 and P4 also name S3 pins or carrier holes); `tools/harness_geometry.json`

**References that become obsolete**
- `references/s3_mini_dimensions.png`, `esp32_s3_mini.png`, `s3_mini_v1.0.0.jpg`

**History, leave as is:** `audits/`, `reviews/`.

Signals that must move, since GPIO 33 to 37 are unavailable on the new board: SD_CLK (33), SD_CMD (34), SD_D0 (35), SD_EN (36), VSENSE (37). The GPIO number also appears in `boards.py:301` ("S3 IO36") and in two requirement titles (`platform.md:164`, `:188`).
