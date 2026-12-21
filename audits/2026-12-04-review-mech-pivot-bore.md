# MR Review — mech-pivot-bore — 2026-12-04

Reviewed commit: 7156ff533d4f129b568514292946a56e31c37c3c — branch `mech-pivot-bore` — no PR yet (automatic mode)

Base: `audit-2026-11-24` (the branch it was cut from). Reviewed commits: those of this branch only, i.e. reachable from
HEAD and not from `origin/audit-2026-11-24`, `origin/main` or `origin/mech-hub-ribs` (main and #31 are reviewed in
their own PRs), plus the two merge commits that resolved conflicts (bdc59b1, b5a32ff).

Stacked branch warning: the PR will target `audit-2026-11-24`, not `main`. Once #28 merges, retarget it to `main`
(or merge it into the audit branch first).

## Summary

| # | Finding | Status |
|---|---------|--------|
| 1 | PLAT-MECH-PIVOT-001 cited with `feat(...)`, the plugin expects `plat(...)` for PLAT-* | open |
| 2 | TECH-BUILD-ARTIFACTS-001 cited with `conf(...)` and `fix(...)`, the plugin expects `tech(...)` | open |
| 3 | Requirement wording changed inside merge commits bdc59b1 / b5a32ff, not in a `req(...)` commit | open |
| 4 | 898dd71 changes how `update_orca_project.py` compares meshes, under a requirement that does not describe it, without a test | open |
| 5 | Left-leg reinforcement modifiers (4 walls, 100 % infill) in the CR-10 project: print behaviour no requirement states | open |

R1 (coverage): every cited ID exists and is validated (PLAT-MECH-PIVOT-001, TECH-BUILD-ARTIFACTS-001,
TECH-BUILD-CHECKS-001, PLAT-MECH-FEET-001, PLAT-MECH-HUBRIB-001). No finding.
R4 (tests): PLAT-MECH-PIVOT-001 has its `test(...)` commits on the branch (353ba7b, bb83bdb, 859667e, red then green);
the TECH-BUILD-* requirements have tagged tests in their history. No finding.

## Findings

### Finding 1
**Type:** Commit prefix consistency (R3)
**Commits:** ecac57f, 0feee40, 6b1a526, 9134bce, 74ff537, 83d4581, ed743fd — `feat(PLAT-MECH-PIVOT-001): ...`
**Issue:** The plugin maps PLAT-* to `plat(ID):`. The project's convention (CLAUDE.md prefix list, commit-msg hook) has
no `plat` and uses `feat(PLAT-...)` for every platform change on main. Systemic, not specific to this branch.
**Status:** open — decide: adopt `plat(` from now on, or record the convention as an exclusion.

### Finding 2
**Type:** Commit prefix consistency (R3)
**Commits:** ebedb75, 5bd4734, 4e9b261, 1ed65fe, 9fb16fa (`conf(TECH-BUILD-ARTIFACTS-001)`), 898dd71
(`fix(TECH-BUILD-ARTIFACTS-001)`)
**Issue:** TECH-* expects `tech(ID):`. The Orca project commits use `conf(` (print settings) by the project's own
habit; `fix(` is not an implementation prefix of the mapping.
**Status:** open — same decision as finding 1 (convention or rename going forward).

### Finding 3
**Type:** Uncovered change / process (R2)
**Location:** `requirements/platform.md` (PLAT-MECH-CHARGEPORT-001, PLAT-MECH-SDSLOT-001, PLAT-MECH-LIDSTOP-001,
PLAT-MECH-FEET-001, PLAT-MECH-HUBRIB-001), `requirements/technical.md` (TECH-MECH-LID-001), in merge commits bdc59b1
and b5a32ff
**Issue:** The conflict resolution combined two already validated rules (audit finding 12: no "Acceptance" sentence;
#32: no print history in requirements) and so rewrote those descriptions; the "Acceptance" sentences of
PLAT-MECH-FEET-001 and PLAT-MECH-HUBRIB-001 were dropped. No new content, but the wording was not shown to the user
and did not go through a `req(...)` commit.
**Status:** open — user to confirm the merged wording (or ask for a `req(TECH-BUILD-DOCS-001)` commit restating it).

### Finding 4
**Type:** Uncovered behavior (R2)
**Location:** `tools/update_orca_project.py` (898dd71, 2 lines)
**Issue:** The mesh refresh now compares only the part mesh of an object file, not its modifier meshes. That is the
pre-push mesh refresh of TECH-BUILD-CHECKS-001, not the versioning rule of TECH-BUILD-ARTIFACTS-001 cited; no test
pins it (a project with modifiers used to be rewritten on every push).
**Status:** open — cite TECH-BUILD-CHECKS-001 next time; consider a pytest with a 3MF holding a modifier.

### Finding 5
**Type:** Uncovered behavior (R2)
**Location:** `mechanical/3mf/spit_cr10.3mf`, `spit.3mf` (ebedb75, 5bd4734, 4e9b261): modifiers "Renfo battery
support" and "Renfo pivot", 4 walls, 100 % infill, from one layer above the front wall
**Issue:** These change how the legs print (solid around the pivot and the battery supports). PLAT-MECH-PIVOT-001
reaches its ≥ 3.5 mm wall through the model; the modifiers are an extra print setting no requirement states
(PLAT-MECH-HUBRIB-001 does state "4 walls in the Orca projects" for the lid ribs, so there is a precedent).
**Status:** open — user's call: leave as a print setting, or add a line to PLAT-MECH-PIVOT-001 / the battery support
requirement.
