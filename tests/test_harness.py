"""Hand-wired boards (tools/boards.py) and the harness documents (tools/harness.py)."""
import os
import re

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
@pytest.mark.xfail(strict=True, reason='TECH-HARNESS-NUMBERS-001 not implemented')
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
@pytest.mark.xfail(strict=True, reason='TECH-HARNESS-NUMBERS-001 not implemented')
def test_tech_harness_numbers_001_guide_writes_w12():
    # Given the generated wiring guide
    html = open(GUIDE, encoding='utf-8').read()
    # Then wires are written w12, never W12
    assert re.search(r'>w\d+<', html) and not re.search(r'>W\d+<', html)


@pytest.mark.req('TECH-HARNESS-DIAGRAM-001')
@pytest.mark.xfail(strict=True, reason='TECH-HARNESS-DIAGRAM-001 not implemented')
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
@pytest.mark.xfail(strict=True, reason='TECH-HARNESS-DIAGRAM-001 not implemented')
def test_tech_harness_diagram_001_layout_rules_are_enforced():
    # Given two wires on one vertical, two wires end to end on one track, and a clean layout (x, wire) / (y, x0, x1, wire)
    clash_v = harness.layout_clashes([(10.0, 1), (10.0, 2)], [], pitch=2.5)
    clash_h = harness.layout_clashes([], [(50.0, 0.0, 20.0, 1), (50.0, 21.0, 40.0, 2)], pitch=2.5)
    clean = harness.layout_clashes([(10.0, 1), (12.6, 2)], [(50.0, 0.0, 20.0, 1), (50.0, 30.0, 40.0, 2)], pitch=2.5)
    # Then the clashes are reported and the clean layout passes
    assert clash_v and clash_h and clean == []
    # And the guide holds the diagram
    assert 'multi-wire diagram' in open(GUIDE, encoding='utf-8').read()
