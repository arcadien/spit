# Branch `mech-s3-n16r8` — controller swap to an ESP32-S3 N32R16V board

## Goal

Replace the LOLIN S3 Mini (ESP32-S3FH4R2: 4 MB flash, 2 MB quad PSRAM) by a **Waveshare ESP32-S3-DEV-KIT-N32R16V**
(ESP32-S3-WROOM-2-N32R16V: 32 MB octal flash, 16 MB octal PSRAM, both at 1.8 V), so that the robot can run offline English speech
recognition and speech synthesis on the controller, and load behaviour plugins from the microSD card.
The board stays removable (female headers): the N16R8 version of the same board remains a fallback with the same pin plan.
The branch name dates from the first choice (N16R8).

## State

**Parked: directives only, no model / hardware change yet.** The change touches what branch `mech-pivot-bore` is
still changing (S3 mount in `mechanical/scad/spit.scad`, PLAT-MECH-S3MOUNT-001, S3 plugs, `tools/boards.py`, both
Orca projects). Resume **after `mech-pivot-bore` is merged**: rebase this branch on `main`, then follow the steps
below in RBD order. Nothing here is validated yet: each requirement below is a draft to review with the user.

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
board has the same outline (measured 2026-12-20); its pinout is still to check against the silkscreen. Decide whether to commit them (the datasheet is Espressif's) or link them.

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

- Nothing on GPIO 26–37 (flash / octal PSRAM) and nothing on **GPIO 47–48** (1.8 V logic: a 3.3 V
  signal must not reach them; which of them drives the board's RGB LED is to check).
- Move the five signals now on 33–37: SD_CLK (33), SD_CMD (34), SD_D0 (35), SD_EN (36), VSENSE (37) → **GPIO 39, 40,
  41, 42** (JTAG pins, debug goes through native USB on 19 / 20) **+ 43 or 44** (UART0; the console moves to native
  USB, to check through the board's hub).
- Wake sources stay on RTC GPIOs (0–21): USB_DET on 21, PIR on 3. Strapping pins 0, 45, 46 stay free.
- Everything else keeps its GPIO (1–18, 21, 38).

## Power / sleep

- Feed 3V3 to the board's 3V3 pin as now (TPS63020 → P1 → board). The board's 5 V → 3.3 V regulator is then
  back-fed: check its reverse leakage.
- Remove the power LED and the RGB LED (~0.6–1 mA idle if it is a WS2812, to check) before measuring sleep current.
- Check the USB hub / UART chip is powered from VBUS only (off on battery).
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

## Steps after the rebase (RBD order, one requirement at a time)

1. Measure the board → `hardware/measurements.md` (`docs:` on main): done 2026-12-20.
2. Validate the drafts above with the user → `req(...)` commits with their tests (red, xfail strict).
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
