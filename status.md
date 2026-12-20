# Branch `mech-s3-n16r8` — controller swap to an ESP32-S3 N32R16V board

## Goal

Replace the LOLIN S3 Mini (ESP32-S3FH4R2: 4 MB flash, 2 MB quad PSRAM) by a **Waveshare ESP32-S3-DEV-KIT-N32R16V**
(ESP32-S3-WROOM-2-N32R16V: 32 MB octal flash, 16 MB octal PSRAM, both at 1.8 V), so that the robot can run offline English speech
recognition and speech synthesis on the controller, and load behaviour plugins from the microSD card.
The board stays removable (female headers): the N16R8 version of the same board remains a fallback with the same pin plan.
The branch name dates from the first choice (N16R8).

## State

**Active since 2026-12-20**: the user decided not to wait for the merge of `mech-pivot-bore` (blocked by AU1). That branch
(7bfb444) is merged in here (9b90e76): work on this branch, in the worktree `../spit-s3-n16r8`. The requirements A
are committed; schematic, P3 plan (10 × 24 holes, assembly score 19, was 28), wire list and pin numbers in the documents are
done (2026-12-20). Still to do: the model (PLAT-MECH-S3MOUNT-001, its test is red), then the documentation B.

**Validated by the user on 2026-12-20 ("ok pour l'ensemble"): do not ask again.**

A. Requirements (**committed 2026-12-20**; the change itself is still to do):
1. TECH-STORAGE-MEMORY-001 (new): the controller has 32 MB of program memory and 16 MB of working memory, on a removable
   board; no signal uses the pins reserved for its memory; a 1.8 V pin never receives 3.3 V.
2. PLAT-MECH-S3MOUNT-001: the board plugs into female headers on a support board held in the left middle column, USB-C
   down; nothing bears on its solder joints; BOOT and RESET are reached with a thin tool through the widened USB-C
   opening, closed by a single plug; the side button holes and their plugs go away.
3. PLAT-POWER-GATE-001: SD_EN on GPIO 42 (title too).
4. PLAT-POWER-VSENSE-001: the detector's collector on GPIO 47 (title too); only the internal pull-up feeds the line.
5. PLAT-POWER-VBUS-001 (stays draft): the 5 V contact of the new board is the one removed from the support.
6. PLAT-POWER-SLEEP-001: the power LED and the RGB LED of the new board are removed.
7. Rename only ("S3 Mini" → the new board): PLAT-POWER-REG-001, -002 (its ME6211 is the S3 Mini's regulator), -003.
Voice and plugins are left out: the swap does not depend on them (drafts 1 and 2 below stay drafts).

B. Documentation: fix the 24 findings of [the wiring review](audits/2026-12-20-wiring-docs-review.md), and two cuts of
its second table: `hardware/spit_wiring.html` reduced to the drawing with links (its rows 1, 2, 5; safety notes kept),
and the duplicate "Full wire list" of the guide (row 3). Not included: finding 16 in `requirements/technical.md` (real J1
wire ~33 cm, not ~16), to submit to the user separately. Its third section lists every place that names the S3 Mini.
**Nothing is to be soldered from the wiring guide before findings 1 to 4 are fixed.**

## Decisions taken with the user (2026-12-10 to 2026-12-12)

- Board: **N32R16 version ordered** (user, 2026-12-12; replaces the N16R8 first chosen). Received 2026-12-20,
  marking N32R16V checked on the module. Rejected: the
  ESP32-S3-DevKitC-1 clone (28.2 wide, does not fit the 27.2 inner width of a column).
- Speech: **English only** (no on-device French model exists). Candidate stacks: Lokutor Ito (TTS) + Oído (STT),
  or Babytalk (Citrinet STT + sanoTTS). Both ask for 16 MB flash and 8 MB PSRAM, and were
  measured on quad-flash boards: their firmware has to be rebuilt for octal flash (to try on the board). Choice open.
- Plugins: behaviour plugins loaded from the microSD card without reflashing. Preferred approach: native firmware
  (ESP-IDF) for voice, screens and power, with an embedded interpreter (MicroPython or Berry) running
  `/plugins/*` from the card through a small API (say, listen, screen, sensors, motion events).
- Mount: the board stays **removable on female headers** on a support perfboard (same principle as the S3 carrier),
  so that it can be replaced.
- Buttons (BOOT, RESET): reached **through a widened USB-C window in the bottom wall**, on both sides of the
  receptacle (no separate side holes any more).

## Board data (Waveshare drawing `references/ESP32-S3-DEV-KIT-N8R8.pdf`, WROOM-2 datasheet v1.7)

Reference files are untracked in the main working copy (`references/`): Waveshare drawing PDF, board photos
(`esp32-wroom-1.avif`), WROOM-1 datasheet. The WROOM-2 one is at
https://documentation.espressif.com/esp32-s3-wroom-2_datasheet_en.pdf. The drawing is the N8R8 board's: the N32R16V
board has the same outline (measured 2026-12-20); its pinout is the same (silkscreen). Decide whether to commit them (the datasheet is Espressif's) or link them.

| Item | Value | Source |
|---|---|---|
| Board | 63.36 × 25.5, PCB 1.6 | measured |
| Mounting holes | 4 × Ø2, 1.8 from the edges; 59.7 apart along the length, 21.8 across | drawing |
| BOOT / RESET | at the USB end, 14.88 apart across; axis 2.60 from the USB edge; caps 2.1 above the PCB | measured |
| USB-C | one receptacle, centred on the short edge (native USB + UART through an on-board hub); flush with the edge, 3.2 above the PCB | drawing, photo, measured |
| Header pins | 2 × 22, rows 22.81 apart (9 × 2.54), 2.4 spacer; 8.5 long, on the side opposite the components | measured; length from the drawing |
| Module | 18 × 25.5 × 3.1, PCB antenna at the far end (inside the 63.3 outline) | datasheet |
| Unavailable pins | module pins 28–30 (GPIO 35, 36, 37 on the WROOM-1) are NC; GPIO 26–34 not on the module | datasheet |
| GPIO 47, 48 | **1.8 V** logic (VDD_SPI domain) | datasheet |
| Flash | octal, up to 120 MHz, no auto-suspend | datasheet |
| Deep sleep | 8 µA (7 µA with RTC peripherals off); PSRAM unpowered in deep sleep | datasheet |
| Ambient temperature | −40 … 65 °C (85 °C with the PSRAM ECC on, which takes 1/16 of it) | datasheet |

Measured 2026-12-20, recorded in `hardware/measurements.md` on main. Still to measure: sleep current after removing the
LEDs.

## Fit (checked against the current model, D = 31)

- Width: 25.5 in a 27.2 inner width → 0.85 per side. Short side ribs (off the pin rows) can guide it.
- Length: z 1.6 → 64.9 in the left middle column; first screw row above it at z 99. The Ender seam splint sits at
  z 56–76 against the **front** wall: no clash expected, check in the model.
- Depth (front wall 1.6 → lid 29.4, 27.8 inside): components 3.2 + PCB 1.6 + header spacer 2.4 + female socket
  8.4 + support perfboard 1.5 + 6 for wires (assumed) = 23.1 → 4.7 spare. Use ≥ 3 of it in front of the buttons (tool access).
- Support perfboard ~63 × ≤ 26.8 with two 1 × 22 female headers (or cut 1 × 40 strips); it carries what the S3
  carrier carries now (C1, Q4, R24, R12 / R19, C6, C8, series resistors).

## Pin plan (WROOM-2 N32R16V, also valid on the WROOM-1 N16R8)

- Nothing on GPIO 26–37 (flash / octal PSRAM). **GPIO 47–48** are 1.8 V logic: a 3.3 V signal must not reach them.
- Validated 2026-12-20: SD_CLK 33 → **39**, SD_CMD 34 → **40**, SD_D0 35 → **41**, SD_EN 36 → **42**, VSENSE 37 → **47**.
  VSENSE on 47 is safe at 1.8 V: Q4 only pulls the line to GND, the internal pull-up feeds it. GPIO 43 / 44 stay free:
  they go to the board's USB-UART chip, which could fight a signal there.
- Pin order, read 2026-12-20 in the N8R8 schematic
  (https://files.waveshare.com/wiki/ESP32-S3-DEV-KIT-N8R8/ESP32-S3-DEV-KIT-N8R8-schematic.pdf), pin 1 first; numbers are GPIOs:
  - P1: 3V3, 3V3, EN, 4, 5, 6, 7, 15, 16, 17, 18, 8, 3, 46, 9, 10, 11, 12, 13, 14, 5V, GND.
  - P2: GND, 43 (TX), 44 (RX), 1, 2, 42, 41, 40, 39, 38, 37, 36, 35, 0, 45, 48, 47, 21, 20, 19, GND, GND.
  - Same 44 pins on the silkscreen of the N32R16V (user photos, 2026-12-20). Pin 1 of both rows is at the **antenna** end;
    from the front, USB-C down: P1 on the left, P2 on the right, BOOT on the left, RESET on the right.
- The RGB LED (LED1, WS2812B) is on **GPIO 38 = MIC_WS**, through R5 (0 Ω): removing the LED, already validated, frees
  the line.
- Wake sources stay on RTC GPIOs (0–21): USB_DET on 21, PIR on 3. Strapping pins 0, 45, 46 stay free.
- Everything else keeps its GPIO (1–18, 21, 38).

## Power / sleep

- Feed 3V3 to the board's 3V3 pin as now (TPS63020 → P1 → board). The board's 5 V → 3.3 V regulator (U2, SGM2212-3.3 or
  AMS1117) is then back-fed and lifts the 5V pin: check its reverse leakage.
- Remove the power LED (LED2, 10 kΩ on 3V3) and the RGB LED (LED1, WS2812B on 3V3) before measuring sleep current.
- The USB hub (CH334F) and the UART chip (CH343P) take 3V3 through a P-MOSFET switched by VBUS: off on battery by design.
  Bench: with no USB cable, VBUS stays near 0 V although the 5V pin is back-fed (Schottky D1 leaking into R14 + R32,
  100 kΩ), otherwise that MOSFET starts to conduct.
- Dual-core load: Lokutor reports a 3.3 V supply collapse on a DevKitC under dense dual-core load. Bench: 3V3 at the
  board under full dual-core load + Wi-Fi TX (C1 220 µF close to the 3V3 pin, ~35 cm from the TPS63020).

## Draft requirements (to review with the user; tool-neutral, principle only, values in measurements.md)

1. **FUNC** — offline voice: the robot recognises an English utterance and answers aloud in English without any
   network connection.
2. **FUNC** — plugins: the robot's behaviour is extended by plugins read from the memory card at start-up, without
   reflashing the controller; a faulty plugin does not stop the robot.
3. **TECH** — controller memory: the controller has at least 16 MB of program memory and 8 MB of working memory, on a
   removable board; its pin allocation leaves free the pins its memory may use (so a larger-memory board with the
   same pinout drops in).
4. **PLAT** — amend PLAT-MECH-S3MOUNT-001 (as merged by `mech-pivot-bore`): the controller board plugs into female
   headers on a support board held in the column; its boot and reset buttons are reached with a thin tool through the
   opening of its USB receptacle in the bottom wall; one plug closes that opening.
5. **PLAT** — amend PLAT-MECH-S3TAB-001 / the S3 plugs: side button holes and their plugs removed.

## Next step

1. Waiting for the user: how far the USB-C receptacle sticks out of the PCB edge (the photo shows it past the edge, the table
   above says flush): the plug recess in the bottom wall depends on it. And which perfboard makes P3 (below).
2. Model: step 4 below. The two bottom lid posts (Ø7, z 1.1–8.1) reach over the first pin row of P3 (z 6.6): they must stop
   ~2 mm behind it, the lid tabs bear on the bare rows 1 and 24 instead. Preview render to the user first.
3. Documentation B (the documents that name the S3 Mini are listed there). The drawing of Q4 on the P3 plan had its flat
   face on the wrong side (collector and emitter swapped for whoever followed it): fixed with the new plan.
5. Run **one** check or push at a time: two in parallel exhausted the virtual memory (KiCad error 1455).
4. Parts: the two 1 × 22 female headers are in stock (user, 2026-12-20). P3 needs a perfboard of 10 × 24 holes: the boards of
   the parts inventory (28 × 6, 20 × 14 holes) are too small in one piece.

## Steps (RBD order, one requirement at a time)

1. Measure the board → `hardware/measurements.md` (`docs:` on main): done 2026-12-20.
2. Validate the drafts above with the user → `req(...)` commits with their tests (red, xfail strict): done 2026-12-20
   for A; voice and plugins stay drafts.
3. Hardware: pin remap in `tools/kicad_sch_gen.py` (netlist, ERC, PDF), `tools/boards.py` (new support board plan,
   net check), `tools/harness.py` (wires, lengths), `hardware/design_notes.md`, `bom.md`, `power_budget.md`
   (row for the new board), `shopping_list.md` (1 × 22 headers if not in stock), `tests/bench/` (sleep current,
   3V3 under dual-core load).
4. Model: `d1` → board 63.3 × 25.4 and support board; header stack; side ribs; floor window widened for the buttons
   (~19 wide) and its single plug; USB support re-placed on the new receptacle; short bottom posts on the support
   board's corners; side button holes and plugs removed; parts in `tools/build4.sh`, `update_orca_project.py`
   mapping, `CONTRIBUTING.md`; renders; no new overhang > 45° unflagged.
5. `open_questions.md`: sleep current with the new board (E-M7 restarts), 3V3 under dual-core load, D-M9 (S3 pin
   row position) obsolete once the new board is measured.
6. README (parts table), firmware notes (pin plan, voice stack choice, plugin API) when the firmware starts.

## Open questions of this branch

- Voice stack: Lokutor (streaming STT, better TTS, models non-commercial) or Babytalk (lighter PSRAM, MIT code,
  TTS under GPL-3.0)?
- Plugin interpreter: MicroPython or Berry? Signed plugins or not (anyone with a card runs code)?
- Commit the reference files or link them?
