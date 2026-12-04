"""Fit the solid-print modifiers of the Orca projects to the model's load-bearing zones (TECH-MECH-PRINT-001).

usage: solid_zones.py project.3mf [project.3mf ...] [--check]

Each column object (legs, middle columns, one-piece or halves) keeps its own modifier parts at 100 % infill, drawn by
hand in Orca: one per pivot boss side ("pivot") and, in a leg, one over the cells ("battery support"). This tool only
resizes them, from the zones echoed by mechanical/scad/spit.scad:
  - pivot block: from 3 mm (pivot_boss_down) under the Ø14 boss to the column top, a wall + boss wide band on its
    side wall;
  - battery supports: from the bottom contact shelf to the top one, across the interior;
  - every one in depth from one 0.2 layer above the front wall (the face keeps its finish) to past the back.
A modifier is classed by where it sits: near the column top, on one side band = pivot; else battery support. Its
other settings are kept; plates, objects and meshes are not touched. Orca stores a part's placement twice (the component transform in 3D/3dmodel.model and the part `matrix` in
Metadata/model_settings.config, which can sit in another frame for a turned object): the ratio between the two is
kept. A missing modifier is reported, never created (draw it in Orca, this tool then sizes it).
--check reports the changes without writing. The original file is copied to backups/ first.
"""
import os
import re
import shutil
import subprocess
import sys
import time
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAD = os.path.join(ROOT, "mechanical", "scad", "spit.scad")
VALUES = ("H", "D", "wall", "pivot_boss_l", "pivot_block_z0", "pivot_block_y1", "shelf_z", "shelf_t", "bat_top_shelf_z",
          "bat_y")
MARGIN = 0.5   # each zone is covered this much beyond its model extent


def zones():
    """Model values (OpenSCAD echo)."""
    probe = os.path.join(ROOT, "build", "solid_zones_probe.scad")
    os.makedirs(os.path.dirname(probe), exist_ok=True)
    with open(probe, "w") as f:
        f.write(f'include <{SCAD.replace(os.sep, "/")}>\necho({", ".join(f"{v}={v}" for v in VALUES)});\n')
    echo = probe[:-5] + ".echo"
    run = subprocess.run([shutil.which("openscad") or "openscad", "-D", 'part="none"', "-o", echo, probe],
                         capture_output=True, text=True, timeout=300, check=False)
    text = run.stdout + run.stderr
    if os.path.exists(echo):
        with open(echo) as f:
            text = f.read() + text
    line = next((ln for ln in text.splitlines() if ln.startswith(f"ECHO: {VALUES[0]} =")), None)
    if line is None:
        sys.exit(f"solid_zones: OpenSCAD gave no values for {SCAD}:\n{text}")
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([-\d.]+)", line)}


def m4(t):
    """3MF component transform (row vector, 12 numbers) -> 4x4 column-vector matrix."""
    m = list(map(float, t.split()))
    return [[m[0], m[3], m[6], m[9]], [m[1], m[4], m[7], m[10]], [m[2], m[5], m[8], m[11]], [0, 0, 0, 1]]


def t3mf(a):
    return " ".join(f"{a[r][c]:.6g}" for c in range(4) for r in range(3))


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def inv_affine(a):
    r = [row[:3] for row in a[:3]]
    det = (r[0][0] * (r[1][1] * r[2][2] - r[1][2] * r[2][1]) - r[0][1] * (r[1][0] * r[2][2] - r[1][2] * r[2][0])
           + r[0][2] * (r[1][0] * r[2][1] - r[1][1] * r[2][0]))
    ri = [[(r[(j + 1) % 3][(i + 1) % 3] * r[(j + 2) % 3][(i + 2) % 3] - r[(j + 1) % 3][(i + 2) % 3] * r[(j + 2) % 3][(i + 1) % 3]) / det
           for j in range(3)] for i in range(3)]
    t = [-sum(ri[i][k] * a[k][3] for k in range(3)) for i in range(3)]
    return [ri[0] + [t[0]], ri[1] + [t[1]], ri[2] + [t[2]], [0, 0, 0, 1]]


def apply(a, p):
    return [sum(a[i][k] * p[k] for k in range(3)) + a[i][3] for i in range(3)]


def box(ps):
    return [min(p[i] for p in ps) for i in range(3)], [max(p[i] for p in ps) for i in range(3)]


def fit(project, v, check):
    zin = zipfile.ZipFile(project)
    model = zin.read("3D/3dmodel.model").decode()
    cfg = zin.read("Metadata/model_settings.config").decode()
    meshes = {}
    for n in zin.namelist():
        if n.startswith("3D/Objects/"):
            for i, b in re.findall(r'<object id="(\d+)"(.*?)</object>', zin.read(n).decode(), re.S):
                meshes[("/" + n, i)] = [tuple(map(float, t)) for t in re.findall(r'<vertex x="(\S+)" y="(\S+)" z="(\S+)"/>', b)]
    pivot = (v["pivot_block_z0"], v["H"])   # the block merges into the top wall: cover it too
    battery = (v["shelf_z"] - v["shelf_t"], v["bat_top_shelf_z"] + v["shelf_t"])
    band = v["wall"] + v["pivot_boss_l"]
    changes, notes = [], []

    new_model, new_cfg, last = [], cfg, 0
    for mo in re.finditer(r'(<object id="(\d+)"[^>]*>\s*<components>)(.*?)(</components>)', model, re.S):
        oid, body = mo.group(2), mo.group(3)
        comps = list(re.finditer(r'p:path="([^"]+)" objectid="(\d+)"[^>]*?transform="([^"]+)"', body))
        om = re.search(rf'<object id="{oid}"[^>]*>.*?</object>', new_cfg, re.S)
        parts = list(re.finditer(r'<part id="\d+" subtype="(\w+)">\s*<metadata key="name" value="([^"]*)"(.*?)</part>',
                                 om.group(0), re.S))
        name = parts[0].group(2)
        if not re.search(r"(leg|mid)_(left|right)", name) or "lid" in name:
            continue
        if len(comps) != len(parts):
            notes.append(f"{name}: {len(comps)} meshes but {len(parts)} parts in the settings, skipped")
            continue
        plo, phi = box([apply(m4(comps[0].group(3)), p) for p in meshes[(comps[0].group(1), comps[0].group(2))]])
        ax = 0 if phi[0] - plo[0] > phi[1] - plo[1] else 1
        cx, length = 1 - ax, phi[ax] - plo[ax]
        z0 = v["H"] - length if name.endswith("_top") else 0

        def along(za, zb, top=plo[ax] + z0 + length):   # model z -> object long axis (column top at its negative end)
            a, b = sorted((top - za, top - zb))
            return a - MARGIN, b + MARGIN
        has_pivot = pivot[1] > z0 and pivot[0] < z0 + length
        has_battery = "leg" in name and battery[1] > z0 and battery[0] < z0 + length
        seen = {"lo": False, "hi": False, "battery": False}
        new_body, body_last, obj_cfg = [], 0, om.group(0)
        for k, (comp, part) in enumerate(zip(comps, parts)):
            if part.group(1) != "modifier_part" or not re.search(r'sparse_infill_density" value="100%"', part.group(3)):
                continue
            a = m4(comp.group(3))
            if any(abs(a[i][j]) > 1e-6 for i in range(3) for j in range(3) if i != j):
                notes.append(f"{name} / {part.group(2)}: turned modifier, left as is")
                continue
            mlo_l, mhi_l = box(meshes[(comp.group(1), comp.group(2))])
            mlo, mhi = box([apply(a, p) for p in meshes[(comp.group(1), comp.group(2))]])
            centre = [(mlo[i] + mhi[i]) / 2 for i in range(3)]
            near_top = z0 + length - (centre[ax] - plo[ax]) > pivot[0] - 20   # its centre, in model z
            side = "lo" if centre[cx] < (plo[cx] + phi[cx]) / 2 else "hi"
            # depth: one 0.2 layer above the front wall (its face keeps its finish) to past the back, for every modifier
            lo_t, hi_t = [0, 0, plo[2] + v["wall"] + 0.2], [0, 0, phi[2] + MARGIN]
            if has_pivot and near_top and abs(mhi[cx] - mlo[cx]) < (phi[cx] - plo[cx]) / 2:
                lo_t[ax], hi_t[ax] = along(min(pivot[1], z0 + length), max(pivot[0], z0))
                ring = 1.5   # the part edge may be the bearing ring or a detent bump, out of the wall
                if side == "lo":
                    lo_t[cx], hi_t[cx] = plo[cx] - 0.3, plo[cx] + band + ring
                else:
                    lo_t[cx], hi_t[cx] = phi[cx] - band - ring, phi[cx] + 0.3
                seen[side] = True
            elif has_battery:
                lo_t[ax], hi_t[ax] = along(min(battery[1], z0 + length), max(battery[0], z0))
                lo_t[cx], hi_t[cx] = plo[cx] + v["wall"] - 0.2, phi[cx] - v["wall"] + 0.2
                seen["battery"] = True
            else:
                notes.append(f"{name} / {part.group(2)}: not recognised as a pivot or battery support modifier")
                continue
            if all(abs(lo_t[i] - mlo[i]) < 0.01 and abs(hi_t[i] - mhi[i]) < 0.01 for i in range(3)):
                continue
            s = [(hi_t[i] - lo_t[i]) / (mhi_l[i] - mlo_l[i]) for i in range(3)]
            b = [[s[0], 0, 0, lo_t[0] - s[0] * mlo_l[0]], [0, s[1], 0, lo_t[1] - s[1] * mlo_l[1]],
                 [0, 0, s[2], lo_t[2] - s[2] * mlo_l[2]], [0, 0, 0, 1]]
            changes.append(f"{name:18s} {part.group(2)[:22]:22s} "
                           + " ".join(f"{'xyz'[i]} {mlo[i]:.1f}..{mhi[i]:.1f} -> {lo_t[i]:.1f}..{hi_t[i]:.1f}" for i in range(3)
                                      if abs(lo_t[i] - mlo[i]) > 0.01 or abs(hi_t[i] - mhi[i]) > 0.01))
            new_body += [body[body_last:comp.start(3)], t3mf(b)]
            body_last = comp.end(3)
            mx = re.search(r'key="matrix" value="([^"]+)"', part.group(0))
            if mx:   # keep Orca's ratio between its part matrix and the component transform
                k4 = list(map(float, mx.group(1).split()))
                kk = [k4[0:4], k4[4:8], k4[8:12], k4[12:16]]
                new_k = mul(mul(kk, inv_affine(a)), b)
                new_part = part.group(0).replace(mx.group(1), " ".join(f"{new_k[r][c]:.6g}" for r in range(4) for c in range(4)))
                obj_cfg = obj_cfg.replace(part.group(0), new_part, 1)
        need = (["lo", "hi"] if "mid" in name else []) if has_pivot else []
        if has_pivot and "leg" in name and not (seen["lo"] or seen["hi"]):
            notes.append(f"{name}: no pivot modifier at 100 % (draw one in Orca)")
        notes += [f"{name}: no pivot modifier on its {s} side (draw one in Orca)" for s in need if not seen[s]]
        if has_battery and not seen["battery"]:
            notes.append(f"{name}: no battery support modifier at 100 % (draw one in Orca)")
        new_body.append(body[body_last:])
        new_model += [model[last:mo.start(3)], "".join(new_body)]
        last = mo.end(3)
        new_cfg = new_cfg.replace(om.group(0), obj_cfg, 1)
    new_model.append(model[last:])
    new_model = "".join(new_model)

    print(f"== {project}")
    for c in changes:
        print("  ", c)
    for n in notes:
        print("  NOTE:", n)
    if check or not changes:
        print("   up to date" if not changes else "   (check only, not written)")
        return bool(changes) or bool(notes)
    os.makedirs(os.path.join(ROOT, "backups"), exist_ok=True)
    shutil.copy2(project, os.path.join(ROOT, "backups", os.path.basename(project) + time.strftime(".bak-%Y%m%d-%H%M%S")))
    tmp = project + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = {"3D/3dmodel.model": new_model.encode(), "Metadata/model_settings.config": new_cfg.encode()}.get(
                info.filename) or zin.read(info.filename)
            zout.writestr(info, data)
    zin.close()
    os.replace(tmp, project)
    print("   written")
    return bool(notes)


def main():
    args = sys.argv[1:]
    check = "--check" in args
    projects = [a for a in args if a != "--check"]
    v = zones()
    bad = [fit(p, v, check) for p in projects]
    sys.exit(1 if any(bad) else 0)


if __name__ == "__main__":
    main()
