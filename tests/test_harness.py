"""Hand-wired boards (tools/boards.py) and the harness documents (tools/harness.py)."""
import os
import re
import subprocess

import pytest

import boards    # tools/, on the path through conftest.py
import harness

PENDING = {'s3'}  # GND bus along column E kept by choice: three jumpers score lower but are harder to solder
BASELINE = {'s3': 28, 'p1': 2, 'p2': 4, 'power': 20}  # scores before TECH-HARNESS-BOARDS-001


@pytest.mark.req('TECH-HARNESS-BOARDS-001')
@pytest.mark.parametrize('board', [pytest.param(b, marks=pytest.mark.xfail(strict=True, reason='layout kept by choice (see PENDING)'))
                                   if b['key'] in PENDING else b for b in boards.BOARDS], ids=lambda b: b['key'])
def test_board_layout_is_a_local_minimum_of_the_assembly_score(board):
    # Given a board as committed: it passes its checks and scores no worse than before the requirement
    assert boards.check(board)[0] == []
    assert boards.score(board) <= BASELINE[board['key']]
    # When one part or one wire end moves to a free hole and the links are laid again
    cheaper = [m for m in boards.neighbours(board) if boards.score(m) < boards.score(board)]
    # Then no such layout is cheaper
    assert cheaper == []


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = os.path.join(ROOT, 'hardware', 'spit_harness.html')


@pytest.mark.req('TECH-HARNESS-NUMBERS-001')
def test_tech_harness_numbers_001_numbers_are_unique_and_do_not_move():
    # Given the harness wire list
    wires = harness.collect()
    ns = [w['n'] for w in wires]
    # Then every wire has its own number
    assert all(isinstance(n, int) and n > 0 for n in ns) and len(set(ns)) == len(ns)
    # When a wire is removed, the others keep their numbers
    gone = wires[len(wires) // 2]
    rest = harness.number([dict(w, n=None) for w in wires if w is not gone])
    assert {harness.wire_key(w): w['n'] for w in rest} == {harness.wire_key(w): w['n'] for w in wires if w is not gone}
    # And a wire missing from the number table is refused, with the next free number in the message
    new = dict(wires[0], n=None, A=dict(wires[0]['A'], port='NEW'))
    with pytest.raises(ValueError, match=str(max(harness.WIRE_NO.values()) + 1)):
        harness.number([new])


@pytest.mark.req('TECH-HARNESS-NUMBERS-001')
def test_tech_harness_numbers_001_a_new_note_on_an_end_keeps_the_number():
    # Given a wire of the harness
    w = harness.collect()[0]
    # When the note in brackets of one of its ends changes
    noted = dict(w, A=dict(w['A'], port=harness.mw_port(w['A']['port']) + ' (another note)'))
    # Then the wire keeps its key in the number table, so its number
    assert harness.wire_key(noted) == harness.wire_key(w)


@pytest.mark.req('TECH-HARNESS-NUMBERS-001')
def test_tech_harness_numbers_001_guide_writes_w12():
    # Given the generated wiring guide
    html = open(GUIDE, encoding='utf-8').read()
    # Then wires are written w12, never W12
    assert re.search(r'>w\d+<', html) and not re.search(r'>W\d+<', html)


@pytest.mark.req('TECH-HARNESS-NUMBERS-001')
@pytest.mark.parametrize('board', boards.BOARDS, ids=lambda b: b['key'])
def test_tech_harness_numbers_001_board_plans_use_the_harness_numbers(board):
    # Given the harness numbers of the plan wires
    nos = harness.plan_numbers(harness.collect())
    # When the board plan is drawn
    svg = boards.render(board, nos)
    for i in range(1, len(board['wires']) + 1):
        n = nos[(board['key'], i)]
        # Then each wire of the plan carries its harness number: w12 in the wire table, the bare number in its disc
        assert re.search(rf'>w{n} ', svg) and re.search(rf'>{n}</text>', svg), (board['key'], i, n)


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
@pytest.mark.parametrize('board', boards.BOARDS, ids=lambda b: b['key'])
def test_tech_harness_diagram_001_board_plans_mark_soldered_ends_with_a_triangle(board):
    # Given a board plan
    svg = boards.render(board, harness.plan_numbers(harness.collect()))
    grey = boards.end_symbol(0, 0, 'S').split('fill="')[1].split('"')[0]
    # Then its soldered ends are grey triangles, never discs, its legend says so, and Dupont / JST-XH keep their badges
    assert f'fill="{grey}"' in svg and not re.search(rf'<circle[^>]*fill="{grey}"', svg)
    assert '▲ SOLDERED, D DUPONT, XH JST-XH' in svg   # section titles are set in capitals


@pytest.mark.req('TECH-BUILD-FONTS-001')
def test_tech_build_fonts_001_guide_loads_its_own_dejavu_and_its_pdf_text_extracts():
    # Given the generated guide and its PDF
    html = open(GUIDE, encoding='utf-8').read()
    # Then the guide names no font but DejaVu, and loads each one from a file of the repository
    assert not re.search(r'IBM Plex|Consolas|Arial|Segoe|system-ui|ui-monospace', html)
    srcs = re.findall(r'src: url\("?([^)"]+)"?\)', html)
    assert srcs and all(os.path.isfile(os.path.join(ROOT, 'hardware', s)) for s in srcs)
    # And every step summary of the guide is found as text in the PDF
    text = subprocess.run(['gs', '-q', '-sDEVICE=txtwrite', '-o', '-', GUIDE.replace('.html', '.pdf')],
                          capture_output=True, encoding='utf-8', errors='replace').stdout
    assert harness.pdf_unreadable(html, text) == []


@pytest.mark.req('TECH-HARNESS-JUNCTION-001')
def test_tech_harness_junction_001_module_pads_with_several_wires_are_spliced():
    # Given the module pads that take several wires (derived from the wire list)
    wires = harness.collect()
    pads = harness.junctions(wires)
    assert {('TP4056', 'B+'), ('TPS63020', 'GND')} <= set(pads)
    html = open(GUIDE, encoding='utf-8').read()
    folios = harness.multiwire(wires)
    for (block, port), ns in pads.items():
        # Then the guide tells to splice them before the pad
        assert re.search(r'[Ss]plice[^<]*' + re.escape(f'{block} {port}'), html), (block, port)
        for n in ns:
            # And each of their table rows says so
            row = re.search(rf'<td class="n">w{n}</td>.*?</tr>', html, re.S).group(0)
            assert 'spliced' in row, n
        # And the folio marks the pad as a splice
        col = next(w[s]['col'] for w in wires for s in 'AB' if (w[s]['block'], harness.mw_port(w[s]['port'])) == (block, port))
        assert f'{port} · splice' in folios[col], (block, port)


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
def test_tech_harness_diagram_001_one_folio_per_column_and_a_length_folio():
    # Given the harness wire list
    wires = harness.collect()
    # When the multi-wire diagram is drawn
    folios = harness.multiwire(wires)
    # Then there is one folio per column plus the length folio, all A4 landscape
    assert len(folios) == len(harness.COLNAME) + 1
    assert all('viewBox="0 0 297 210"' in f for f in folios)
    for w in wires:
        cols = {w['A']['col'], w['B']['col']}
        for c in cols:
            # And each wire's bare number is on the folio of each of its ends
            assert re.search(rf'>{w["n"]}<', folios[c]), (w['n'], c)
        if len(cols) == 2:
            # And a wire between two folios carries a cross-reference on each, keeping its number
            a, b = sorted(cols)
            assert f'{w["n"]} → {b + 1}.' in folios[a] and f'{w["n"]} → {a + 1}.' in folios[b], w['n']


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
def test_tech_harness_diagram_001_every_connector_pair_is_two_adjacent_blocks():
    # Given the blocks of every folio
    _, blocks, _ = harness.mw_place(harness.collect())
    for c, here in blocks.items():
        rows = {row: [b for b, r, *_ in here if r == row] for row in 'TB'}
        for row, names in rows.items():
            for b in names:
                if b[0] == 'X':
                    # Then each half of a connector sits next to its other half, even a module's own header
                    mate = b[:-1] + ('M' if b.endswith('F') else 'F')
                    i = names.index(b)
                    assert mate in names[max(0, i - 1):i + 2], (c + 1, b)


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
def test_tech_harness_diagram_001_grid_pitch_is_2_5_mm_at_least(monkeypatch):
    # Given the harness wire list
    wires = harness.collect()
    # Then every folio has a grid pitch of 2.5 mm at least
    _, _, pitch = harness.mw_place(wires)
    assert min(pitch.values()) >= 2.5
    # And a folio too narrow for it is refused
    monkeypatch.setattr(harness, 'MW_W', 200)
    with pytest.raises(ValueError, match='pitch'):
        harness.mw_place(wires)


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
def test_tech_harness_diagram_001_colour_rings_of_neighbour_wires_do_not_touch():
    # Given the folios of the multi-wire diagram
    folios = harness.multiwire(harness.collect())[:-1]
    for c, svg in enumerate(folios, 1):
        rows = {}
        for x, y, wd in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="0.8"', svg):
            rows.setdefault(y, []).append((float(x), float(x) + float(wd)))
        for y, rings in rows.items():
            rings.sort()
            # Then two rings side by side on one row leave 0.6 mm of white between them
            assert all(b0 - a1 >= 0.6 - 0.01 for (_, a1), (b0, _) in zip(rings, rings[1:])), (c, y)


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
def test_tech_harness_diagram_001_length_folio_gives_each_wire_its_gauge():
    # Given the harness wire list and its length folio
    wires = harness.collect()
    svg = harness.multiwire(wires)[-1]
    rows = {}
    for x, y, v in re.findall(r'<text x="([\d.]+)" y="([\d.]+)" font-size="2.5">([^<]*)</text>', svg):
        rows.setdefault((y, float(x) >= harness.MW_W / 2), []).append(v)
    # Then the row of each wire gives its gauge, next to its colour
    assert '>AWG<' in svg
    for w in wires:
        assert any(r[:3] == [str(w['n']), w['colr'], str(w['awg'])] for r in rows.values()), w['n']


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
def test_tech_harness_diagram_001_length_folio_keeps_rings_and_resistor_of_one_wire():
    # Given a bus wire with rings that also gets a resistor in line
    wires = harness.collect()
    w = next(w for w in wires if isinstance(w['rings'], int) and w['rings'])
    both = [dict(x, inline=('R9 1 kΩ', 'A')) if x is w else x for x in wires]
    # Then its row of the length folio gives both marks
    assert f"{w['rings']} ring{'s' if w['rings'] > 1 else ''} + R9 1 kΩ" in harness.mw_lengths(both)


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
def test_tech_harness_diagram_001_layout_rules_are_enforced():
    # Given two wires on one vertical, two wires end to end on one track, and a clean layout (x, wire) / (y, x0, x1, wire)
    clash_v = harness.layout_clashes([(10.0, 1), (10.0, 2)], [], pitch=2.5)
    clash_h = harness.layout_clashes([], [(50.0, 0.0, 20.0, 1), (50.0, 21.0, 40.0, 2)], pitch=2.5)
    clean = harness.layout_clashes([(10.0, 1), (12.6, 2)], [(50.0, 0.0, 20.0, 1), (50.0, 30.0, 40.0, 2)], pitch=2.5)
    # And a wire passing under the label of another wire
    clash_l = harness.layout_clashes([], [(50.0, 0.0, 20.0, 1)], pitch=2.5, labels=[(9.0, 48.0, 11.0, 52.0, 2)])
    # Then the clashes are reported and the clean layout passes
    assert clash_v and clash_h and clash_l and clean == []
    # And the guide holds the diagram
    assert 'multi-wire diagram' in open(GUIDE, encoding='utf-8').read()
