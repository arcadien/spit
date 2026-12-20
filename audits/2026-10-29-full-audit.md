# Full audit — 2026-10-29

Three read-only reviewers on `mech-audio` rebased on main (main + VSENSE + audio): requirements coherence, electronics
(wiring, bench tests, pytest), build tooling and README. Findings merged and de-duplicated; each was checked in the
files by its reviewer. Datasheet limits quoted from memory by the electronics reviewer (MAX98357A 6 V abs max,
TPS63020 7 V abs max, S3 pull-up ~45 k): confirm before changing a criterion.

## A. Hardware risk or a test that cannot fail

| # | Finding | Where | Proposed fix |
|---|---|---|---|
| A1 | FUNC-POWER-PATH-001 bench sheet cannot fail: with a partly discharged cell the charger pushes ~+500 mA, so a 110 mA load drawn from the cell still reads ~+390 mA (> −0.1 mA); 0.1 mA is not resolvable on the 10 A socket. The requirement's acceptance has the same flaw. | tests/bench/FUNC-POWER-PATH-001.md; requirements/functional.md FUNC-POWER-PATH-001 | Full cell, charge terminated, meter on mA: any load draw reads negative. Or: \|ΔI_cell\| ≤ 1 mA with the 33 Ω load on / off while charging. Requirement change. |
| A2 | Nothing checks the orientation of Q1 / D1 (PLAT-POWER-PATH-001 draft, no pytest). Q1 with D/S swapped or D1 reversed passes every test and every bench sheet; swapped Q1 charges the cells from VUSB through its body diode, bypassing the TP4056 limit (~1 A, ~0.7 W in a SOT-23). | tests/; PLAT-POWER-PATH-001 | pytest of the power-path nets now (independent of E-M3); PERF-POWER-PATH-001: on mains, cell current = R_PROG value ± 10 %. |
| A3 | 4 Ω speaker (validated PLAT-MECH-SPEAKER-001) not carried through: schematic LS1 "39×22×10 8Ω", README BOM, wiring page, shopping list, design notes, bring-up still old; X6 still a Dupont while PLAT-AUDIO-AMP-001 says soldered. Electrically: on mains (4.6–4.7 V) full scale ~2.6–2.8 W into a 2 W speaker; amp peak ~1.2 A + 0.2–0.4 A rest vs SW1 "≥ 1 A" and the budget's "several hundred mA"; PERF-AUDIO-PEAK-001 caps at a 3.3 V pack, not at 4.7 V. | kicad_sch_gen.py:484, README:703/310/335, wiring.html:295, shopping_list:74, design_notes:45, bring-up:21, boards.py X6, harness.py SPK, power_budget:21, PLAT-POWER-SWITCH-001 | Propagate the 4 Ω part; decide X6 (solder → remove X6); volume cap for speaker power at VSYS 4.7 V; SW1 ≥ 2 A; budget row ~1.2 A. |
| A4 | Hot-plug pass level 7.0 V is above the MAX98357A abs max (6 V): the overshoot reaches VSYS through D1. The test runs on the TP4056 alone (step 3.1), without D1 / VSYS / C7. | TECH-POWER-HOTPLUG-001; tests/bench/TECH-POWER-HOTPLUG-001.md | Repeat at step 3.9, SW1 on, probe at the amplifier VIN, ≤ 6.0 V. Requirement change. |
| A5 | VSYS sense (1 M / 1 M, as the requirement states) switches at ~1.3–1.5 V, below the amplifier's 2.5 V minimum: between 1.4 and 2.5 V the flag says "present" while the amp could be back-fed (what TECH-POWER-BACKFEED-001 prevents). Off edge slow (C7 470 µF draining through µA loads, then 2 MΩ, τ ≈ 940 s) vs FUNC-POWER-VSENSE-001 "within 100 ms". | PLAT-POWER-VSENSE-001, FUNC-POWER-VSENSE-001 | R24 ≈ 300 k → threshold ~2.7 V; bench the off edge; VSYS bleed or relax the 100 ms to the on edge. Requirement change. |
| A6 | P4 J8 "B+ (sense)" is a 30 AWG wire with raw B+, only behind F1 ∥ F2 (~6 A before both trip). | tools/boards.py P4 J8 | Solder R2 in line at the B+ pad end (like R23): the wire then carries B+ behind 1 MΩ. |

## B. Bench sheets and tests that measure the wrong thing

| # | Finding | Where | Proposed fix |
|---|---|---|---|
| B1 | "3.9 Ω 5 W ≈ 1 A" on mains is ~1.2 A, 5.4–5.7 W for 30 min; 6.8 Ω "≥ 2 W" at 4.2 V is 2.6 W and, across B+ / B−, bypasses the DW01. | PERF-POWER-MAINS-001, PERF-POWER-THERMAL-001 (B), FUNC-POWER-PATH-002, PERF-POWER-CHARGE-001 sheets | 4.7 Ω ≥ 10 W on mains; 6.8 Ω ≥ 5 W on VSYS (DW01 still protects). |
| B2 | bring-up 3.2 "SW1 on with 1 A load" while a 300 mA-limited bench supply stands in for the cells. | bring-up.md:62 | Move to 3.4 (cells in) or 1.5 A limit for that check. |
| B3 | Multimeter min-hold (100–250 ms) misses the ~80 ms VSYS dip on unplug (Q1 body diode); one single-shot trigger is not a 60 s minimum. | FUNC-POWER-PATH-002, PERF-POWER-REG-002 sheets | Scope only; normal mode + persistence or min measurement. |
| B4 | Charge-current sheets say "mA / 10 A ranges" for ~0.5 A: the mA socket fuse (200–400 mA) blows. | FUNC-POWER-CHARGE-001, FUNC-POWER-SWITCH-002, TECH-POWER-CHARGE-001, PLAT-POWER-CHARGE-002 | "10 A socket". |
| B5 | VBAT/2 = B+/2 ± 2 % with a 10 MΩ meter on a 500 kΩ node reads 4.8 % low: a good divider fails. | bring-up.md:65 | Expect 0.476·B+ ± 2 %, or check R2 / R3 unpowered. |
| B6 | TECH-POWER-GROUND-001 bench part: ohmmeter on a live circuit, below DMM lead resistance; no sheet. | bring-up.md:72 | Sheet: mV drop to the star at 1 A (< 100 mV). |
| B7 | µA range in series at TPS63020 power-up can stall it; the test runs before the LED removal (fails < 0.1 mA). | PLAT-POWER-REG-001 sheet, bring-up.md:45/48 | Power up on the A range then switch; remove LEDs first. |
| B8 | "Rest 30 min, B+ ≈ 3.30 V": a pack cut at 3.30 V loaded recovers to ~3.4–3.5 V. | PERF-POWER-CHARGE-001 sheet | Define the start as the rested voltage after the loaded cut-off. |
| B9 | TECH-POWER-PROTECT-001 title names overcharge and overcurrent, acceptance tests over-discharge only. | requirement + sheet | Add an overcurrent pulse or narrow the title. |
| B10 | Coverage test: any acceptance mentioning firmware turns the whole requirement into "pending", hiding its pytest / bench part: TECH-AUDIO-SHUTDOWN-001 (validated, "pytest on the schematic … R10, R18") has no test; FUNC-POWER-GATE-001's bench part (< 0.1 V with the controller in reset) has no sheet. | tests/test_requirements.py:52 | Only defer the firmware part: require a pytest / sheet when the acceptance names one. Add the AMP_SD pytest and a gate sheet. |
| B11 | test_tech_power_reg_001 too permissive: any net touched by a resistor with +3V3 on a pin counts as "fed by 3V3" (DS3231 VCC on SD_EN via R22 100 k passes). | tests/test_power.py:65-67 | Whitelist the two intended feeds (R21 → U10.VIN, Q5.D → J2.VCC), +3V3 everywhere else. |

## C. Build pipeline

| # | Finding | Where | Proposed fix |
|---|---|---|---|
| C1 | The stage cache keeps every digest that passed; true for committed outputs, false for STLs (not in git): A→B→A in one worktree skips `stl` with B's STLs on disk, and `meshes` then writes B's meshes into A's Orca projects. Deleted STLs are not seen either. | scripts/check.sh cache | For `stl`, overwrite the .sum, or put the presence / digest of the output STLs in its digest. |
| C2 | Generator mismatches pass: kicad_sch_gen.py prints WARNINGs and exits 0; no stage regenerates the schematic or checks it against the generator; the schematic PDF is exported by hand only. | tools/kicad_sch_gen.py:607-631, check.sh | Exit 1 on mismatch; a stage that regenerates and fails on a diff, plus the PDF export. |
| C3 | CI regenerates tracked docs but never diffs them: stale outputs pushed with --no-verify pass. | .github/workflows/check.yml | `git diff --exit-code -- renders hardware` after the checks. |
| C4 | Hooks detect "rewritten" files by name: an already-modified file rewritten again is not reported; pre-commit checks the working tree, not the index, and has no dirty-input guard. | scripts/pre-commit, scripts/pre-push | Compare content hashes; refuse unstaged changes in check inputs at pre-commit. |
| C5 | `meshes` passes after refreshing nothing: update_orca_project.py only prints NOTE for a missing STL / unmapped object (orca stage treats the same as failure). | tools/update_orca_project.py:370-393 | Exit 1 on "no STL". |
| C6 | tube_section.py / column_sections.py are run by no stage: their tracked SVGs are stale (left tube still 13 wires). | check.sh docs stage | Add both to `docs` with their inputs. |
| C7 | harness.py calls `gs` directly (check.sh accepts gswin64c): on Windows the PDF silently falls back to "landscape only" (it is why the PDF differs between machines); missing Firefox / pdfunite / pdftotext silent too. | tools/harness.py:667, 686-716 | Same gs lookup as check.sh; WARNING on every fallback. |
| C8 | No hook checks commit prefixes on push, though CLAUDE.md and CONTRIBUTING say so; `make hook` replaces any RBD pre-push. | Makefile, scripts/pre-push | Chain the RBD check from scripts/pre-push, or drop the claim. |
| C9 | erc inputs miss software/** (Unity tags read by the coverage test) and .gitignore (test_build). | check.sh erc inputs | Add them. |
| C10 | Linux-only paths unlabeled (Orca presets ~/.config, html2pdf `file://` + C:\ path); overhang_allow.json cited but absent; part ↔ STL mapping copied in 4 places (orca_check.py seed not in the CLAUDE.md list); read_stl / bbox duplicated; orca_check slices PETG profiles while the README says PLA. | various | Label, create `[]`, one shared mapping and reader, align the profile. |

## D. Requirements coherence

| # | Finding | Proposed fix |
|---|---|---|
| D1 | Dependency cycles: FUNC-POWER-MONITOR-001 ↔ PERF-POWER-MONITOR-001; TECH-POWER-SLEEP-001 ↔ PERF-POWER-SLEEP-001. | PERF depends on FUNC / TECH, not the reverse. |
| D2 | Validated requirements depending on drafts: FUNC-POWER-SWITCH-001 and TECH-POWER-REG-002 → TECH-POWER-VBUS-001; FUNC-POWER-MONITOR-001 → PERF-POWER-MONITOR-001; TECH-POWER-SLEEP-001 → PERF-POWER-SLEEP-001; PLAT-POWER-MONITOR-001 → CONF-POWER-ADCCAL-001; PLAT-POWER-DETECT-001 → PLAT-POWER-PATH-001; PLAT-POWER-VSENSE-001 → PLAT-POWER-SWITCH-001; PLAT-MECH-SPEAKER-001 → PLAT-AUDIO-AMP-001; FUNC-AUDIO-SPEAK-001 relies on PERF-AUDIO-PEAK-001 without listing it. | Re-draft or drop each dependency. |
| D3 | Parents: PLAT-POWER-VSENSE-001 derives from TECH-POWER-BACKFEED-001, should derive from FUNC-POWER-VSENSE-001; PLAT-MECH-PIVOT-001 has no parent. | Fix derives_from. |
| D4 | TECH-AUDIO-SHUTDOWN-001 "< 1 µA with AMP_SD low" impossible with the board's 1 MΩ SD pull-up (~4 µA through R18; ~40 µA with 100 k); budget row says < 1 µA too. | ~5 µA including the pull-up, or measure the chip alone. |
| D5 | "Full" threshold ≥ 4.19 V then ≤ 4.17 V (FUNC-POWER-MONITOR-003, CONF-POWER-THRESH-001) vs docs "~4.15 V" vs TECH-POWER-CHARGE-001 termination down to 4.158 V: a compliant charger may never read "full". | Relative threshold (peak − 20 mV) or lower trigger; align docs. |
| D6 | Hunger bands overlap at 3.90 / 3.30 V while the acceptance tests the boundaries. | Half-open intervals. |
| D7 | PLAT-MECH-SPEAKER-001 says 1 mm pads, model and README 1.5 mm. | Requirement to 1.5 mm. |
| D8 | Runtime ≥ 20 h vs budget 150–260 mA on 2 × 2500 mAh (~17–19 h at the high end); capacity fixed nowhere. Sleep target three values (requirement 0.65 mA with card cut, README 0.35–0.65, design notes 0.2–0.4). | State the capacity; align to the requirement. |
| D9 | Backfeed gating: README:226 and bring-up say "until B+ is validated", TECH-POWER-BACKFEED-001 says until VSYS sense (GPIO37) reports the rail. | README / bring-up to GPIO37. |
| D10 | VSENSE_B wire: 1 black ring is reserved for the I2S / PIR bus (CLAUDE.md colour code). Proposed by me, accepted as V1. | Pick a ring count with no bus meaning, or add "sense" to the ring table. |

## E. Stale documentation

- README: left tube 13 → 14 wires, "110 wires" → 112, ~37 % fill; VSENSE_B missing from the colour table and left-tube text; Validation section (pre-commit = `make check`, STLs refreshed, no `model` row, erc row incomplete, CR-10 300 × 300); Orca project "4 plates" → 5; `make check` named instead of `meshes` / `orca` for the Orca projects; lid speaker tabs (README:100 vs :392); X1–X15 → X1–X16; requirement domains ("POWER only"); build4.sh options; tube test3 still open.
- CONTRIBUTING: pre-commit "runs `make check`", STL bullet ("re-exported byte-different, commit them"), KiCad "only when hardware/kicad changes" (the erc stage, run at every commit, needs it), uv "two scripts" (three).
- CLAUDE.md: "STLs are re-exported byte-different", `hardware/tars4_schematic.html` still listed (yours to change).
- open_questions: T1 tube test3 answered; B1 "X14 as JST-PH 3" (JST-XH 4). power_budget: VSENSE "(draft)". measurements.md: the 22.4 × 38.4 amplifier row describes the rejected board. shopping_list: MF-R160 to buy while XF160 fitted; the MAX98357A clone not listed. build4.sh echo "tars4_inserts.stl (x2)". French strings in boards.py plans ("attache de toron", "grille de Q1").
