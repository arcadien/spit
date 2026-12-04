"""update_orca_project.py on a throwaway project: an object holding a modifier is not rewritten when its part is current."""
import importlib.util
import os
import shutil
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
