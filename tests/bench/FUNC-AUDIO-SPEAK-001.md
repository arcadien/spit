<!-- @req FUNC-AUDIO-SPEAK-001 -->
# Bench test FUNC-AUDIO-SPEAK-001 — sound level and no rattle from the closed robot

Requirement: [FUNC-AUDIO-SPEAK-001](../../requirements/functional.md#func-audio-speak-001). Manual test, run at bring-up
after the volume cap is set ([PERF-AUDIO-PEAK-001](PERF-AUDIO-PEAK-001.md), [bring-up.md](bring-up.md)); add a line to
*Results* every time it is run.

## Equipment
- The assembled robot, lids closed, speaker glued, firmware volume at its cap.
- Bench firmware with a 1 kHz tone and a 200 Hz–8 kHz sweep.
- A phone with a sound level meter (dB(A)), a ruler.

## Setup
1. Quiet room (note the background level), robot standing on a table.
2. Phone 50 cm in front of the lower black panel of the right middle column, at its height.

## Steps
1. Play the 1 kHz tone, read the level.
2. Play the sweep, listen for a rattle or a buzz from the housing.

## Pass criteria
- Step 1: ≥ 70 dB(A).
- Step 2: no rattle, no buzz.

## Results
| Date | Commit / build | Background | 1 kHz at 50 cm | Sweep | Pass | By | Notes |
|---|---|---|---|---|---|---|---|
