"""Orca projects: the mesh refresh (update_orca_project.py) on a throwaway project, and the solid-print modifiers of the
columns in mechanical/3mf checked against the model's load-bearing zones."""
import importlib.util
import os
import shutil
import re
import subprocess
import sys
import zipfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOX = [(x, y, z) for x in (0, 20) for y in (0, 8) for z in (0, 5)]   # part: a 20 x 8 x 5 box
TRIS = [(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1),
        (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)]


def write_stl(path, verts, tris):   # ASCII, as OpenSCAD exports it
    facets = ''.join('facet normal 0 0 0\nouter loop\n' + ''.join(f'vertex {verts[i][0]} {verts[i][1]} {verts[i][2]}\n'
                     for i in t) + 'endloop\nendfacet\n' for t in tris)
    with open(path, 'w') as f:
        f.write(f'solid box\n{facets}endsolid box\n')


@pytest.mark.req('TECH-BUILD-CHECKS-001')
def test_tech_build_checks_001_mesh_refresh_ignores_modifier_meshes(tmp_path):
    # Given a copy of the tools, an STL for the CR-10 left leg and a project whose left leg object holds that part
    # (as Orca stores it, centred) followed by a modifier box mesh in the same object file
    for f in ('update_orca_project.py', 'stl2_3mf.py'):
        os.makedirs(tmp_path / 'tools', exist_ok=True)
        shutil.copy(os.path.join(ROOT, 'tools', f), tmp_path / 'tools' / f)
    os.makedirs(tmp_path / 'mechanical' / 'stl')
    write_stl(tmp_path / 'mechanical' / 'stl' / 'spit_cr10_col0.stl', BOX, TRIS)
    spec = importlib.util.spec_from_file_location('uop', tmp_path / 'tools' / 'update_orca_project.py')
    uop = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(uop)
    part, _ = uop.oriented_centred(BOX, long_x=True)
    modifier = [(x, y, z) for x in (-15, 15) for y in (-15, 15) for z in (-15, 15)]
    obj = ('<?xml version="1.0" encoding="UTF-8"?>\n<model><resources>\n'
           f'  <object id="1" type="model">\n{uop.mesh_xml(part, TRIS)}\n  </object>\n'
           f'  <object id="2" type="model">\n{uop.mesh_xml(modifier, TRIS)}\n  </object>\n</resources></model>\n')
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06">'
             '<resources><object id="5" type="model"><components>'
             '<component p:path="/3D/Objects/cr10_leg_left_1.model" objectid="1"/></components></object></resources>'
             '<build><item objectid="5" transform="1 0 0 0 1 0 0 0 1 100 100 2.5"/></build></model>\n')
    proj = tmp_path / 'p.3mf'
    with zipfile.ZipFile(proj, 'w') as z:
        z.writestr('3D/3dmodel.model', model)
        z.writestr('3D/Objects/cr10_leg_left_1.model', obj)
    before = proj.read_bytes()
    # When the mesh refresh runs on it
    out = subprocess.run([sys.executable, '-I', str(tmp_path / 'tools' / 'update_orca_project.py'), str(proj)],
                         capture_output=True, text=True, cwd=tmp_path)
    # Then the left leg is unchanged and the project is left byte-identical (no rewrite on every push)
    assert out.returncode == 0, out.stderr
    assert 'cr10_leg_left' in out.stdout and 'unchanged' in out.stdout and 'UPDATED' not in out.stdout
    assert 'up to date' in out.stdout and proj.read_bytes() == before


def project_parts(path):
    """Per object: (name, part bbox, [(infill, modifier bbox)]) in the object frame (3MF transforms)."""
    def tf(t, p):
        m = list(map(float, t.split()))
        return tuple(p[0] * m[c] + p[1] * m[3 + c] + p[2] * m[6 + c] + m[9 + c] for c in range(3))

    def box(ps):
        return [min(p[i] for p in ps) for i in range(3)], [max(p[i] for p in ps) for i in range(3)]
    z = zipfile.ZipFile(path)
    model, cfg = z.read('3D/3dmodel.model').decode(), z.read('Metadata/model_settings.config').decode()
    meshes = {}
    for n in z.namelist():
        if n.startswith('3D/Objects/'):
            for i, b in re.findall(r'<object id="(\d+)"(.*?)</object>', z.read(n).decode(), re.S):
                meshes[('/' + n, i)] = [tuple(map(float, t)) for t in
                                        re.findall(r'<vertex x="(\S+)" y="(\S+)" z="(\S+)"/>', b)]
    out = []
    for oid, body in re.findall(r'<object id="(\d+)"[^>]*>\s*<components>(.*?)</components>', model, re.S):
        comps = re.findall(r'p:path="([^"]+)" objectid="(\d+)"[^>]*transform="([^"]+)"', body)
        o = re.search(r'<object id="%s"[^>]*>.*?</object>' % oid, cfg, re.S).group(0)
        parts = re.findall(r'<part id="\d+" subtype="(\w+)">\s*<metadata key="name" value="([^"]*)"(.*?)</part>', o, re.S)
        name = parts[0][1]
        mods = [(float((re.search(r'sparse_infill_density" value="([\d.]+)', rest) or [0, 0])[1]),
                 box([tf(t, p) for p in meshes[(pth, mid)]]))
                for (pth, mid, t), (sub, _, rest) in zip(comps, parts) if sub == 'modifier_part']
        part = box([tf(comps[0][2], p) for p in meshes[(comps[0][0], comps[0][1])]])
        out.append((name, part, mods))
    return out


@pytest.fixture(scope='module')
def zones():
    import solid_zones   # tools/ is on sys.path (conftest)
    return solid_zones.zones()


def placements(model, cfg):   # every number of the component transforms and Orca part matrices
    return [float(x) for t in re.findall(r'transform="([^"]+)"', model) + re.findall(r'key="matrix" value="([^"]+)"', cfg)
            for x in t.split()]


@pytest.mark.req('TECH-MECH-PRINT-001')
def test_tech_mech_print_001_solid_zones_refits_a_moved_modifier(zones, tmp_path, capsys):
    import solid_zones as sz
    # Given a copy of spit.3mf whose first 100 % modifier is shrunk and moved in its own frame, in both places Orca
    # stores it (component transform A -> A.P, part matrix K -> K.P)
    with zipfile.ZipFile(os.path.join(ROOT, 'mechanical', '3mf', 'spit.3mf')) as z:
        entries = {i: z.read(i.filename) for i in z.infolist()}
        model, cfg = z.read('3D/3dmodel.model').decode(), z.read('Metadata/model_settings.config').decode()
    p = [[0.8, 0, 0, 1], [0, 0.8, 0, 2], [0, 0, 0.8, 3], [0, 0, 0, 1]]
    for mo in re.finditer(r'<object id="(\d+)"[^>]*>\s*<components>(.*?)</components>', model, re.S):
        o = re.search(r'<object id="%s"[^>]*>.*?</object>' % mo.group(1), cfg, re.S).group(0)
        parts = re.findall(r'<part id="\d+" subtype="\w+">.*?</part>', o, re.S)
        k = next((i for i, pt in enumerate(parts) if 'sparse_infill_density" value="100%"' in pt), None)
        if k is not None and re.search(r'name" value="leg_left', o):
            break
    comp = list(re.finditer(r'transform="([^"]+)"', mo.group(2)))[k]
    start = mo.start(2) + comp.start(1)
    moved_model = model[:start] + sz.t3mf(sz.mul(sz.m4(comp.group(1)), p)) + model[mo.start(2) + comp.end(1):]
    mx = re.search(r'key="matrix" value="([^"]+)"', parts[k]).group(1)
    kk = [list(map(float, mx.split()))[r * 4:r * 4 + 4] for r in range(4)]
    moved_k = ' '.join(f'{x:.6g}' for row in sz.mul(kk, p) for x in row)
    moved_cfg = cfg.replace(o, o.replace(parts[k], parts[k].replace(mx, moved_k, 1), 1), 1)   # parts repeat across objects
    proj = str(tmp_path / 'p.3mf')
    with zipfile.ZipFile(proj, 'w', zipfile.ZIP_DEFLATED) as z:
        for info, data in entries.items():
            z.writestr(info, {'3D/3dmodel.model': moved_model.encode(),
                              'Metadata/model_settings.config': moved_cfg.encode()}.get(info.filename, data))
    # When the tool fits the copy
    assert sz.fit(proj, zones, False) is False
    # Then it rewrote it, a second pass finds nothing to change, and every placement is back to the original one
    assert 'written' in capsys.readouterr().out
    assert sz.fit(proj, zones, True) is False
    with zipfile.ZipFile(proj) as z:
        after = placements(z.read('3D/3dmodel.model').decode(), z.read('Metadata/model_settings.config').decode())
    before = placements(model, cfg)
    assert len(after) == len(before) and max(abs(a - b) for a, b in zip(after, before)) < 1e-3


@pytest.mark.req('TECH-MECH-PRINT-001')
@pytest.mark.parametrize('project', ['spit.3mf', 'spit_cr10.3mf'])
def test_tech_mech_print_001_load_bearing_zones_print_solid(project, zones):
    # Given the model's pivot block and battery support zones, and the Orca project's column parts with their modifiers
    v = zones
    pivot = (v['pivot_block_z0'], v['H'] - v['wall'])
    battery = (v['shelf_z'] - v['shelf_t'], v['bat_top_shelf_z'] + v['shelf_t'])
    depth_pivot = v['pivot_block_y1']
    band = v['wall'] + v['pivot_boss_l']
    cols = project_parts(os.path.join(ROOT, 'mechanical', '3mf', project))
    names = {re.sub(r'^cr10_|_(top|bottom)$', '', n) for n, _, mods in cols if any(inf >= 100 for inf, _ in mods)}
    # When each column part is read in its own frame (long axis X or Y, column top at its negative end, front face
    # on the bed at its lowest z)
    missing = []
    for want in ('leg_left', 'mid_left', 'mid_right', 'leg_right'):
        if want not in names:
            missing.append(f'{want}: no modifier at all')
    for name, (lo, hi), mods in cols:
        if not re.search(r'(leg|mid)_(left|right)', name) or 'lid' in name:
            continue
        ax = 0 if hi[0] - lo[0] > hi[1] - lo[1] else 1
        cx = 1 - ax
        top, length = lo[ax], hi[ax] - lo[ax]
        z0 = v['H'] - length if name.endswith('_top') else 0

        def to_axis(z):   # model z -> object long axis (column top at the negative end)
            return top + (z0 + length - z)
        solid = [(mlo, mhi) for inf, (mlo, mhi) in mods if inf >= 100]

        def covered(z_a, z_b, x_a, x_b, d_b):
            a, b = sorted((to_axis(z_a), to_axis(z_b)))
            return any(mlo[ax] <= a + 0.3 and mhi[ax] >= b - 0.3 and mlo[cx] <= x_a + 0.3 and mhi[cx] >= x_b - 0.3
                       and mlo[2] <= lo[2] + v['wall'] + 0.5 and mhi[2] >= lo[2] + d_b - 0.3 for mlo, mhi in solid)
        # Then every pivot block in the part is inside a 100 % modifier (both side bands of a middle column)
        if pivot[1] > z0 and pivot[0] < z0 + length:
            sides = [(lo[cx], lo[cx] + band), (hi[cx] - band, hi[cx])]
            hits = [covered(max(pivot[0], z0), min(pivot[1], z0 + length), a, b, depth_pivot) for a, b in sides]
            if sum(hits) < (2 if 'mid' in name else 1):
                missing.append(f'{name}: pivot block z {pivot[0]:.1f}-{pivot[1]:.1f} not fully at 100 %')
        # And the battery supports of a leg, from the bottom shelf to the top shelf, across the interior
        if 'leg' in name and battery[1] > z0 and battery[0] < z0 + length:
            if not covered(max(battery[0], z0), min(battery[1], z0 + length), lo[cx] + v['wall'], hi[cx] - v['wall'],
                           v['bat_y']):
                missing.append(f'{name}: battery supports z {battery[0]:.1f}-{battery[1]:.1f} not fully at 100 %')
    assert missing == []
