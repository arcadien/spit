"""PLAT-MECH acceptance criteria checked on the model (requirements/platform.md): mechanical/scad/spit.scad is
evaluated once by OpenSCAD without any export (part="none"), its echoed values and WARNINGs are read back."""
import os
import re
import shutil
import subprocess

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAD = os.path.join(ROOT, 'mechanical', 'scad', 'spit.scad')
VALUES = ('tube_od', 'tube_glue_clr', 'tube_run_clr', 'hub_rib_w', 'D', 'pivot_block_y1', 'd1_end', 'd1_tab_w', 'collar_clr')


@pytest.fixture(scope='session')
def model(tmp_path_factory):
    d = tmp_path_factory.mktemp('model')
    probe = d / 'probe.scad'
    probe.write_text(f'include <{SCAD.replace(os.sep, "/")}>\necho({", ".join(f"{v}={v}" for v in VALUES)});\n',
                     encoding='utf-8')
    run = subprocess.run([shutil.which('openscad') or 'openscad', '-D', 'part="none"', '-o', str(d / 'm.echo'),
                          str(probe)], capture_output=True, text=True, timeout=300)
    echo = (d / 'm.echo').read_text(encoding='utf-8') + run.stdout + run.stderr
    line = next(ln for ln in echo.splitlines() if ln.startswith(f'ECHO: {VALUES[0]} ='))
    values = {k: float(v) for k, v in re.findall(r'(\w+) = ([-\d.]+)', line)}
    return values, [ln for ln in echo.splitlines() if 'WARNING' in ln or 'ERROR' in ln]


def source():
    return open(SCAD, encoding='utf-8').read()


@pytest.mark.req('PLAT-MECH-CHARGEPORT-001')
def test_plat_mech_chargeport_001_charge_port_geometry_asserts_hold(model):
    # Given the model and its charge-port geometry asserts (axis, mouth depth, height, clearances)
    asserts = re.findall(r'echo\("WARNING: charge port', source())
    assert len(asserts) >= 6, 'charge port asserts removed from spit.scad'
    # When it is evaluated
    _, warnings = model
    # Then it prints no WARNING / ERROR at all (make check clean)
    assert warnings == []


@pytest.mark.req('PLAT-MECH-PIVOT-001')
def test_plat_mech_pivot_001_teardrop_bores_glued_8_00_turning_8_02(model):
    # Given the evaluated model
    values, warnings = model
    # When reading the tube parameters and the pivot cut
    # Then the tube and its two clearances give 8.00 glued / 8.02 turning
    assert {k: values[k] for k in VALUES[:3]} == {'tube_od': 7.93, 'tube_glue_clr': 0.07, 'tube_run_clr': 0.09}
    # And every pivot bore is a teardrop (pivot_cut cuts with xtear only)
    body = re.search(r'module pivot_cut\(i\) \{(.*?)\n\}', source(), re.S).group(1)
    assert 'xtear(' in body and 'cylinder(' not in body
    # And each boss of a column is a solid block: 3 mm below the round, 2.5 mm behind it, up into the top wall
    src = source()
    assert re.search(r'^pivot_boss_down = 3;', src, re.M) and re.search(r'^pivot_boss_back = 2\.5;', src, re.M)
    add = re.search(r'module pivot_add\(i\) \{(.*?)\n\}', src, re.S).group(1)
    assert add.count('H - wall)') == 2
    # And at least 3.5 mm of wall at the teardrop point (point at r * sqrt 2 from the bore centre, towards the block back)
    r = (values['tube_od'] + values['tube_run_clr']) / 2
    assert values['pivot_block_y1'] - values['D'] / 2 - r * 2 ** 0.5 >= 3.5
    # And the model is clean
    assert warnings == []


@pytest.mark.req('PLAT-MECH-COLLAR-001')
def test_plat_mech_collar_001_collar_bore_is_its_own_parameter(model):
    # Given the evaluated model
    values, warnings = model
    # Then the collar bore has its own clearance (calibrated per print process), not the glued pivot one
    assert values['collar_clr'] > 0
    body = re.search(r'module tube_collar\(\) \{(.*?)\n\}', source(), re.S).group(1)
    assert 'tube_od + collar_clr' in body and 'tube_glue_clr' not in body
    # And the model is clean
    assert warnings == []


@pytest.mark.req('PLAT-MECH-SWITCH-001')
def test_plat_mech_switch_001_switch_seated_in_a_pocket(model):
    # Given the model
    src = source()
    # Then the switch is the measured 3 A one: body, lever, travel, mounting plate
    for line in (r'sw_body = \[9\.75, 8\.17\];', r'sw_lever = \[4, 3\.9\];', r'sw_travel = 2\.2;',
                 r'sw_recess = 0\.5;', r'sw_plate = \[19\.5, 8, 0\.42\];', r'sw_pocket = \[0\.6, 0\.15\];',
                 r'sw_x = col_w / 2 \+ 3;'):
        assert re.search('^' + line, src, re.M), line
    # And it sits in a pocket of its plate outline, no pins or screws
    body = re.search(r'module switch_pad\(\) \{(.*?)\n\}', src, re.S).group(1)
    assert 'sw_pocket' in body and 'sw_pin' not in src
    # And the model is clean (charge port, lid and shelf asserts included)
    _, warnings = model
    assert warnings == []


@pytest.mark.req('PLAT-MECH-CONTACT-001')
def test_plat_mech_contact_001_plates_located_by_guides_without_glue(model):
    # Given the model
    src = source()
    # Then the plates are the measured ones (flat part + centred tab)
    assert re.search(r'^contact = \[13, 11, 1\.2\];', src, re.M)
    assert re.search(r'^contact_tab = \[3, 7\.5\];', src, re.M)
    # And both shelves get their guides, below the plate face, clear of the tab
    assert src.count('contact_guides(') >= 3
    assert 'WARNING: contact guides higher than the plate' in src
    assert 'WARNING: contact stops run into the tab' in src
    # And the model is clean
    _, warnings = model
    assert warnings == []


@pytest.mark.req('TECH-MECH-MOUNT-001')
def test_tech_mech_mount_001_flat_boards_side_play_within_1_mm(model):
    # Given the model with its side play assert over every flat board
    src = source()
    assert 'function flat_play(b, clr)' in src
    for board in ('microSD', 'TP4056', 'power-path', 'buck-boost'):
        assert f'["{board}", ' in src
    # When it is evaluated
    _, warnings = model
    # Then no board has more than 1 mm of side play (no WARNING at all)
    assert warnings == []


@pytest.mark.req('PLAT-MECH-SDSLOT-001')
def test_plat_mech_sdslot_001_microsd_grooves_0_5_mm_per_side(model):
    # Given the model
    src = source()
    # Then the microSD grooves stop 0.5 mm from each board edge
    assert re.search(r'^sd_side_clr = 0\.5;', src, re.M)
    assert 'flat_slot(sd, sd_z0, sd_y0, sd_lip, clr = sd_side_clr)' in src
    # And the model is clean
    _, warnings = model
    assert warnings == []


@pytest.mark.req('TECH-MECH-LID-001')
def test_tech_mech_lid_001_no_lid_span_over_30_mm(model):
    # Given the model with its lid support list and span assert
    src = source()
    assert 'function lid_supports(i)' in src and 'mm without support (> 30 mm)' in src
    # When it is evaluated
    _, warnings = model
    # Then no lid span exceeds 30 mm (no WARNING at all)
    assert warnings == []


@pytest.mark.req('PLAT-MECH-LIDSTOP-001')
def test_plat_mech_lidstop_001_lid_stops_on_side_walls(model):
    # Given the model
    src = source()
    # Then the stops are 5 mm long, 2.5 mm out, listed per column and built in every column
    assert re.search(r'^lid_stop = \[5, 2\.5\];', src, re.M)
    assert re.search(r'^lid_stops = ', src, re.M) and 'lid_stops(i);' in src
    # And their clearance asserts are there
    assert 'WARNING: lid stops closer than 4 mm to the cell' in src
    # And the model is clean
    _, warnings = model
    assert warnings == []


@pytest.mark.req('PLAT-MECH-FEET-001')
def test_plat_mech_feet_001_flat_column_floors_rounded_edges(model):
    # Given the model
    src = source()
    # When it is evaluated
    _, warnings = model
    # Then no column floor has a rubber-foot recess or a pad behind one
    for name in ('feet', 'foot_d', 'foot_h', 'foot_inset', 'foot_pos', 'foot_pad'):
        assert not re.search(rf'\b{name}\b', src), name
    # And every column (middle or leg) has its front and back floor edges rounded over its full width
    column = re.search(r'module column\(i\) \{(.*?)\n\}', src, re.S).group(1)
    assert re.search(r'^        floor_edge_cut\(\);', column, re.M)
    cut = re.search(r'module floor_edge_cut\(\)(.*?)\n\}', src, re.S).group(1)
    assert 'linear_extrude(col_w + 2)' in cut and 'D - p[0]' in cut
    # And the arc is tangent to the floor and ends at 45 degrees at most on the face
    assert re.search(r'^floor_edge = 2;', src, re.M)
    assert float(re.search(r'^floor_edge_a = ([\d.]+);', src, re.M).group(1)) <= 45
    assert re.search(r'^floor_edge_r = floor_edge / sin\(floor_edge_a\);', src, re.M)
    # And the model is clean
    assert warnings == []


@pytest.mark.req('PLAT-MECH-HUBRIB-001')
def test_plat_mech_hubrib_001_ribs_bear_on_end_rows_clear_of_screw_posts(model):
    # Given the model
    src = source()
    # When it is evaluated
    values, warnings = model
    # Then each rib starts 0.3 mm off the side wall's inner face and reaches 1.5 mm over the board's side edge
    assert re.search(r'^hub_rib_x0 = 0\.3;', src, re.M) and re.search(r'^hub_lip = 1\.5;', src, re.M)
    assert re.search(r'^hub_rib_w = col_w / 2 - hub_b\[0\] / 2 \+ hub_lip - wall - hub_rib_x0;', src, re.M)
    # And its width follows: 2.8 mm with the 24 mm board
    assert values['hub_rib_w'] == pytest.approx(2.8)
    # And the lid carries the ribs, placed from the offset, not the gusseted corner tabs
    assert 'hub_ribs();' in src and 'hub_tabs' not in src
    body = re.search(r'module hub_ribs\(\) \{(.*?)\n\}', src, re.S).group(1)
    assert 'lid_gusset' not in body and 'translate([wall + hub_rib_x0, 0, 0])' in body
    # And the ribs bear on the end rows only (pads 2.2 high), set back 2 mm in between
    assert re.search(r'^hub_tab = 2\.2;', src, re.M) and re.search(r'^hub_rib_back = 2;', src, re.M)
    # And the screw post overlap check is there, and the model is clean
    assert 'WARNING: P1 / P2 lid rib over a lid screw post' in src
    assert warnings == []


@pytest.mark.req('PLAT-MECH-S3TAB-001')
def test_plat_mech_s3tab_001_lid_tabs_wide_on_pad_free_bands(model):
    # Given the model
    src = source()
    # When it is evaluated
    values, warnings = model
    # Then every controller lid tab reaches the same 2.8 mm over the carrier: >= 3 mm wide, 2.5 mm along the column
    assert re.search(r'^d1_tab_reach = 2\.8;', src, re.M)
    body = re.search(r'module d1_back_tabs\(\) \{(.*?)\n\}', src, re.S).group(1)
    assert 'd1_tab_w' in body and 'd1_step' not in body
    assert re.search(r'^d1_tab_w = .*\+ d1_tab_reach', src, re.M)
    assert values['d1_tab_w'] >= 3 and values['d1_end'] >= 2.5
    # And the tabs stay off the pin pad band (model check), and the model is clean
    assert re.search(r'^d1_pins = \[7\.9, 27\.5\];', src, re.M)
    assert 'WARNING: S3 lid tab over the pin pads' in src
    assert warnings == []


@pytest.mark.req('PLAT-MECH-S3MOUNT-001')
def test_plat_mech_s3mount_001_controller_low_clear_buttons_and_usb_behind_plugs(model):
    # Given the model
    src = source()
    # When it is evaluated
    _, warnings = model
    # Then the controller stands on the bottom wall
    assert re.search(r'^d1_z0 = wall;', src, re.M)
    # And in front it bears on the top ribs only and on one support against its USB-C receptacle's front face
    assert 'module d1_usb_support()' in src and 'd1_usb_support();' in src and 'd1_usb_supports' not in src
    # And the bottom lid screw posts of its column run from the lid to 0.15 mm above the carrier's back, in place of the
    # lower lid tabs (the lid tabs only at the top band)
    assert re.search(r'^d1_post_y0 = d1_hold_y \+ 0\.15;', src, re.M) and 'module d1_low_posts' in src
    tabs = re.search(r'module d1_back_tabs\(\) \{(.*?)\n\}', src, re.S).group(1)
    assert 'z = [d1_holds[1]]' in tabs
    # And the side guides stand behind the board only, with 0.2 mm of play per side (0.4 total)
    assert re.search(r'^d1_groove_clr = 0\.2;', src, re.M)
    guides = re.search(r'module d1_guides\(\) \{(.*?)\n\}', src, re.S).group(1)
    assert 'd1_back_y' in guides and 'z = [d1_holds[1]]' in guides
    # And both side walls have a button hole, and the holes and the USB-C opening sit in half-wall recesses with plugs
    assert 'module d1_btn_windows' in src and 'd1_boot_window' not in src
    assert re.search(r'^plug_recess = wall / 2;', src, re.M) and 'module s3_plugs' in src
    # And the model is clean
    assert warnings == []


@pytest.mark.req('PLAT-MECH-SCREEN-001')
def test_plat_mech_screen_001_glass_half_sunk_window_on_lit_area(model):
    # Given the model
    src = source()
    # When it is evaluated
    _, warnings = model
    # Then the screen is the measured one: board 27.35 x 42.08, 3.28 thick, PCB 1.2, glass 26 x 26.25 at 7.2 from the
    # pin edge, lit area 23.4 x 23.3 from 8.5 to 31.8 below the pin edge (centre 0.89 above the board centre)
    for kv in (r'\["module", \[27\.35, 42\.08\]\]', r'\["thickness", 3\.28\]', r'\["pcb_t", 1\.2\]',
               r'\["glass", \[26, 26\.25\]\]', r'\["glass_top", 7\.2\]', r'\["active", \[23\.4, 23\.3\]\]',
               r'\["active_dz", 0\.89\]'):
        assert re.search(kv, src), kv
    # And the glass sits in a pocket half the wall thick, the board on two supports leaving >= 1.2 mm for the joints
    assert re.search(r'^scr_pocket = wall / 2;', src, re.M) and 'module scr_supports' in src
    assert 'WARNING: screen supports under 1.2 mm' in src
    # And the model is clean
    assert warnings == []


@pytest.mark.req('PLAT-MECH-LIDSCREW-001')
def test_plat_mech_lidscrew_001_heads_flush_in_counterbores(model):
    # Given the model
    src = source()
    # When it is evaluated
    _, warnings = model
    # Then every lid screw hole has a 5.4 x 0.9 counterbore with a 0.3 mm chamfer, for a 5.6 mm screw thread
    assert re.search(r'^lid_cb = \[5\.4, 0\.9\];', src, re.M) and re.search(r'^lid_cb_chamfer = 0\.3;', src, re.M)
    assert re.search(r'^lid_screw = 5\.6;', src, re.M)
    lid = re.search(r'module lid\(mid = false.*?\{(.*?)\n\}', src, re.S).group(1)
    assert 'lid_screw_seat(' in lid
    # And a counterbore closer to a lid edge than its radius + 0.8 mm runs out through that edge (U-shaped slot)
    assert re.search(r'^lid_cb_rim = 0\.8;', src, re.M)
    seat = re.search(r'module lid_screw_seat\(p\) \{(.*?)\n\}', src, re.S).group(1)
    assert 'lid_cb_rim' in seat
    # And the model checks the lid left under the head and the screw tips against the controller's carrier
    assert 'WARNING: under 0.7 mm of lid under a screw head' in src
    assert 'WARNING: a lid screw tip reaches the controller carrier' in src
    assert warnings == []


@pytest.mark.req('PLAT-MECH-MICHOLE-001')
def test_plat_mech_michole_001_sound_hole_2_mm(model):
    # Given the model
    src = source()
    # Then the microphone's sound hole is 2 mm across
    assert re.search(r'^mic_hole_d = 2;', src, re.M)
    # And the model is clean
    assert model[1] == []


@pytest.mark.req('PLAT-MECH-BMEHOLE-001')
def test_plat_mech_bmehole_001_weather_vent_2_mm(model):
    # Given the model
    src = source()
    # Then the weather sensor's vent is 2 mm across
    assert re.search(r'^bme_hole_d = 2;', src, re.M)
    # And the model is clean
    assert model[1] == []


@pytest.mark.req('PLAT-MECH-LINES-001')
def test_plat_mech_lines_001_lines_stop_below_the_top(model):
    # Given the model
    src = source()
    # Then the vertical lines of the legs and of the middle columns stop 2 mm below the top face
    assert re.search(r'^line_top_gap = 2;', src, re.M)
    leg = re.search(r'module leg_lines_cut\(\) \{(.*?)\n\}', src, re.S).group(1)
    mid = re.search(r'module mid_lines_cut\(\) \{(.*?)\n\}', src, re.S).group(1)
    assert leg.count('H - line_top_gap') == 2 and 'H + 2 * eps' not in leg
    assert 'H - line_top_gap' in mid and 'H + eps' not in mid
    # And the model is clean
    assert model[1] == []


@pytest.mark.req('PLAT-AUDIO-AMP-001')
def test_plat_audio_amp_001_measured_board_in_its_slot(model):
    # Given the clone breakout as measured: 17.7 along its 7-pin header (x), 18.8 across (z)
    assert re.search(r'^amp = \[17\.7, 18\.8,', source(), re.M), 'amp is not the measured board'
    # When the model is evaluated
    _, warnings = model
    # Then the slot clears the lid screw posts: no WARNING / ERROR at all (make check clean)
    assert warnings == []


@pytest.mark.req('PLAT-MECH-SPEAKER-001')
def test_plat_mech_speaker_001_speaker_geometry_asserts_hold(model):
    # Given the model and its speaker geometry asserts (side rails, controller lug, lid screw row, splint, front wall)
    asserts = re.findall(r'echo\("WARNING: speaker', source())
    assert len(asserts) >= 5, 'speaker asserts removed from spit.scad'
    # When it is evaluated
    _, warnings = model
    # Then it prints no WARNING / ERROR at all (make check clean)
    assert warnings == []


@pytest.mark.req('PLAT-MECH-SPEAKER-001')
@pytest.mark.xfail(strict=True, reason='no four-sided cradle until the PLAT-MECH-SPEAKER-001 change')
def test_plat_mech_speaker_001_four_sided_cradle_plug_carries_nothing(model):
    # Given the model
    src = source()
    mount = re.search(r'module sound_mount\(\) \{(.*?)\n\}', src, re.S).group(1)
    ledge = re.search(r'module low_panel_ledge\(\) \{(.*?)\n\}', src, re.S).group(1)
    plugs = re.search(r'module inserts\(.*?\) \{(.*?)\n\}', src, re.S).group(1)
    # Then the cradle has its stops, one slotted for the nub and one for the wires, between the two side rails
    assert re.search(r'^spk_stop_h = ', src, re.M)
    assert 'spk_nub_y' in mount and 'spk_wire' in mount and mount.count('spk_rail();') == 2
    # And the pad of the upper tab is the column's crossbar, not the black plug
    assert 'spk_pad' in ledge and 'spk_pad' not in plugs
    # And the amplifier's side supports stop short of its pin row
    assert 'gap_skip = amp_pins_clr' in mount
    # And the model is clean
    assert model[1] == []
