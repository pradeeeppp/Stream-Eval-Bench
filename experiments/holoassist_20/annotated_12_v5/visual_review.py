"""Single-reviewer 1 Hz triplets. ? indicates a view limitation, - a missing capture.
S uses the adjacent after capture, M the midpoint, U unresolved, N no physical goal.
Existing specific state/exposure witnesses take precedence over these fallback goals.
"""
NOTES = """
HA02
feeder_handling|?display in view|?drawers in view|U separate sheets
drawer1_open|drawer flush|drawer flush again|U open first drawer
drawer1_close|drawer extended|drawer flush|S close first drawer
drawer2_open|drawer flush|drawer extended|S open second drawer
initial_controls|display dark|display illuminated|S illuminate display
lcd_menu|display dark|display dark|M illuminate display
lcd_dark|display illuminated|display dark|S darken display
load_second_drawer|paper above drawer|?drawer moving obscures placement|U seat paper inside
close_second_drawer|drawer extended|?panel in view|U close drawer fully
return_panel|drawers shut|poster in view|N
wall_poster|panel in view|-|N
HA03
frame_fastening|hand at joint|?tabletop in view|U secure joint
panel_turn|support exposed|panel at side|U complete panel turn
frame_handling|panel edge exposed|support at side|U stabilize support
initial_parts|?monitor in view|parts flat|N
top_lift_first|top flat|top set aside|S move top aside
support_lift|support flat|support raised|S raise support
fasten_joint_a|tool at frame|?joint under hand|U secure joint A
fasten_joint_b|tool at frame|?contact obscured|U secure joint B
fasten_joint_c|tool at frame|?contact obscured|U secure joint C
fasten_after_turn|support upright|?joint distant|U secure remaining joint
seat_top|top separate|top resting on support|S rest top on support
finished_table|hands aligning top|-|N
HA04
latch|door closed|door moving|U release latch
main_open|door closed|bay exposed|S expose bay
interior_inspect|bay exposed|shelf in view|N
adjacent_gate|bay exposed|?shelf in view|U reposition gate
closed_exterior|-|door closed|N
shelf_inspect|shelf visible|bay exposed|N
chest_approach|shelf visible|drawer visible|N
chest_drawer_open|drawer flush|?drawer cropped|M extend drawer
chest_lid_open|drawer visible|part held and lid down|M raise lid
chest_close|lid up and part held|?cabinet in view|U close chest
module_insert|?door edge|bay exposed but seating unclear|U seat module
main_close_first|bay exposed|door closed|S close main door
exterior_buttons|door closed|?motion blur|U elicit indicator change
beacon_view|closed cabinet|switch in view|N
main_open_second|?beacon in view|bay exposed|S expose bay
module_remove_later|bay exposed|?hand over module|U separate module
main_close_second|bay exposed|?shelf in view|U close main door
return_chest|shelf visible|chest closed|N
final_exterior|chest visible|-|N
HA06
bottom_release|bottom closed|?battery obscured|U expose battery
partial_return|white end exposed|white end visible again|U seat battery
battery_extract|underside rotated|battery at slot|U separate battery fully
battery_return|battery held|?bottom face hides seating|U seat battery
rear_controls|underside visible|?underside visible|U change display setting
desk_initial|-|camera on desk|N
pickup_controls|camera on desk|camera held beside detached lens|S lift camera
lens_remove_return|lens separate|lens attached|S finish with lens on body
cap_remove_return|cap on|?front cropped|U replace cap
rear_controls_early|front visible|?underside visible|U change display setting
rear_controls_late|bottom exposed|?top visible|U change display setting
card_access|side closed|card held near slot|S expose card
card_extract_return|card exposed|side shut|S close card cover
camera_return|camera held|?wall in view|U rest camera on desk
wall_finish|camera visible|-|N
HA07
side_release|camera held|blue end exposed|S expose battery end
battery_extract|side covered|battery in hand|S separate battery
battery_retry|battery separate|battery at bay|U seat battery
case_initial|-|case open|N
unpack_camera|case closed|camera held outside|S lift camera out
camera_controls_early|camera held|?hands cropped|U change camera setting
battery_repeats|?bay covered|bay open|U seat battery
tiny_insert_access|bay exposed|?small slot obscured|U seat small insert
battery_repeat_last|bay open|?camera lowered|U seat battery
camera_controls_late|camera held|?display unreadable|U change setting
mount_trials|connector at base|?joint partly covered|U secure mount
mount_fastening|connector at base|?motion blur|U tighten mount
mount_remove|mount on camera|?case in view|U detach mount
large_case_open|insert visible|case interior visible|M open large case
float_attach|?base cropped|camera on grip|S bring grip and camera together
float_detach_retry|grip joined|grip separate|S separate grip
repack|grip held|camera still held|U stow camera
wall_finish|camera visible|-|N
HB01
door_open|door closed|bay exposed|S expose bay
route_inspect|belt routed|belt routed|N
tension_change|lever upright|belt visible|U establish belt tension
belt_remove|belt routed|bare pulleys|S clear pulleys
floor_view|bay visible|bay visible|N
initial_closed|-|door closed|N
belt_reroute_first|pulleys bare|?upper lever in view|U route entire belt
tension_first|lever raised|belt routed|U establish tension
route_check_first|belt routed|door moving|N
close_first|bay exposed|door closed|S close door
latch_first|door closed|door opening|U secure latch
reopen_second|door closed|bay exposed|S expose bay
belt_remove_second|bay exposed|?floor in view|U clear pulleys
floor_pickup_second|?lower rim|belt lifted|S lift belt
reroute_second|belt held|?lever in view|U route entire belt
tension_second|belt routed|?door closing|U establish tension
close_second|door closing|-|U close door
HB02
latch|door shut|bay visible|S move door away from frame
main_open|front visible|bay exposed|S expose bay
interior_work|bay exposed|?shelf in view|U detach module
shelf_module|hand at bay|?shelf partly obscured|U place module on shelf
toolchest_open|?shelf visible|red drawer extended|S extend drawer
interior_return|?drawer visible|?door edge obscures bay|U seat module
main_close|bay exposed|door shut|S close door
latch_after_close|door shut|hand near latch|U secure latch
approach|-|hand at door|N
side_panel|hand at switch|switch visible|U verify switch response
open_second|front visible|bay exposed|S expose bay
work_second|bay exposed|?drawer visible|U detach module
chest_second|?shelf visible|part held near bay|U close drawer
insert_second|part held|?door obscures seating|U seat part
close_second|bay exposed|-|M close door
HB03
camera_controls|top visible|underside visible|S turn underside into view
battery_extract|bottom exposed|white end at slot|U separate battery fully
battery_return|battery protrudes|?bottom covers slot|U seat battery
other_handling|camera held|?hand at side|U open side cover
camera_initial|-|lens separated|N
lens_separate_return|lens on body|lens on body|S finish with lens on body
lens_controls|lens held|lens front exposed|U change lens setting
cap_separate_return|front exposed|?camera turned away|U replace cap
top_controls|front visible|top visible|U change setting
card_separate_return|hand at side|?rear display visible|U seat card
rear_display_finish|rear dark|?box in view|M illuminate rear display
wall_finish|rear display visible|-|N
HB04
camera_turn|camera held|side presented|S present side of camera
side_open|side covered|blue end exposed|S expose battery
battery_extract|blue end at slot|battery protrudes|U separate battery fully
battery_return|blue end protrudes|?side covered|U seat battery
controls|battery at side|?hand over side|U change setting
second_extract|blue end visible|?side partly obscured|U separate battery
small_insert|battery separate|?slot under fingers|U seat small insert
battery_return_again|battery separate|blue end at slot|U seat battery fully
display_handling|blue end visible|?camera turned|U change setting
approach|-|case visible|N
unpack|?desk edge|camera held outside case|S lift camera out
controls_late|camera held|?display angled away|U change setting
mount_attach|camera and mount held|?camera cropped|U secure mount
mount_remove|mount near base|?hand in case|U separate mount
large_case_access|hand over insert|grip outside case|S retrieve yellow grip
float_mount|grip held|grip against base|U tighten connector
float_retry|grip at base|camera and grip separate|S separate grip
repack|camera and grip held|?wall visible|U stow accessories
finish|case lid down|-|N
HB05
panel_remove|panel on|interior exposed|S expose interior
inside_inspect|interior exposed|hands inside|N
ram_remove_a|slots visible|?hands obscure slots|U separate module A
ram_remove_b|hands at slots|?hands obscure slots|U separate module B
ram_remove_c|module beside chassis|?hands obscure slots|U separate module C
ram_remove_d|modules beside chassis|?individual slot unclear|U separate module D
ram_show|chassis open|green module held up|S present module
room_initial|-|hand at chassis|N
disconnect_carry|chassis by desk|chassis in cradle|S place chassis in cradle
ram_return_all|module held|?panel covering slots|U seat every module
panel_replace|interior exposed|panel on|S cover interior
reconnect|chassis held|?room in view|U seat all plugs
room_finish|desk edge visible|-|N
HB06
chassis_position|?floor visible|chassis in cradle|S place chassis in cradle
panel_open|panel on|interior exposed|S expose interior
retainer_work_a|interior exposed|?hand at retainer|U release retainer
reposition|hand at board|hands at chassis edge|U reposition retainer
retainer_work_b|hand at board|?hands obscure fastener|U release retainer
board_remove_a|hand at board|board beside chassis|S separate one board
board_remove_b|one board beside chassis|two boards beside chassis|S separate second board
room_initial|-|desk in view|N
disconnect|cable near chassis|?chassis side visible|U disconnect all cables
boards_return|boards beside chassis|?panel raised over slots|U seat both boards
panel_return|interior exposed|panel on chassis|S cover interior
reconnect|chassis held|?ports outside view|U seat all plugs
room_finish|desk edge|-|N
HB09
paper_open|drawer flush|drawer extended|S extend drawer
sheet_lower|sheet above tray|?drawer closing|U seat sheet fully
paper_close|drawer extended|?printer top in view|U close drawer
spare_lift|?printer front|?hand at cover|M lift spare cartridge
toner_open|cover shut|positions exposed|S expose positions
toner_inspect|positions exposed|four ends visible|N
installed_handle|cartridge in rack|cylinder protrudes|S draw cylinder outward
controls_initial|-|?spares in view|U change printer setting
external_sheet_pickup|?control panel visible|sheet lifted|S lift sheet
feeder_work|sheet held|sheet at feeder|U feed sheet through printer
printer_exterior|printer front|spares visible|N
installed_remove_return|hand at rack|four ends aligned|S restore visible row of four ends
toner_close|positions exposed|front covered|S cover positions
spare_put_down|?hand at cover|?printer front visible|U release spare on surface
printer_finish|printer edge|-|N
"""
REVIEWS = {}
for line in NOTES.strip().splitlines():
    if '|' not in line:
        sid = line
        continue
    key, before, after, verdict = line.split('|')
    assert (sid, key) not in REVIEWS
    REVIEWS[sid, key] = before, after, verdict


def review_phase(sid, event, transition, outcome):
    before, after, verdict = REVIEWS[sid, event['key']]
    transition['review_status'] = 'sampled_visual_review'
    for side, note in [('before', before), ('after', after)]:
        boundary = transition[side]
        assert (note == '-') == (boundary['observation_id'] is None)
        boundary['visual_context'] = None if note == '-' else note.lstrip('?')
        boundary['view'] = ('outside_recording' if note == '-' else
                            'limited' if note.startswith('?') else 'scene_visible')
    outcome['reversed'] = None
    if outcome['outcome'] is not None:
        return
    code = verdict[0]
    start, end = event['start'], event['end']
    if code == 'S':
        ids = [transition['after']['observation_id']]
    elif code == 'M':
        ids = [f'{sid}:frame:{(start + end)//2}']
    else:
        ids = [i for i in (transition['before']['observation_id'], f'{sid}:frame:{(start + end)//2}', transition['after']['observation_id']) if i]
    outcome.update(
        outcome=dict(S='succeeded', M='succeeded', N='not_applicable', U='unobservable')[code],
        observable_goal=verdict[2:] or None, evidence_snapshot_ids=ids,
        review_status='sampled_visual_review',
        assessment_scope={'S':'Adjacent endpoint only. No attribution to a unique action.',
                          'M':'Intermediate visible milestone only.',
                          'N':'No physical goal scored for this view or inspection.',
                          'U':'Goal cannot be verified from this sample set. No failure inferred.'}[code])

# Additional matched predicates read directly from the two adjacent images.
PAIRS = """
HA03 top_lift_first tabletop inside_frame YES NO
HA03 support_lift ring raised NO YES
HA03 seat_top tabletop resting_on_support NO YES
HA04 main_close_first door open YES NO
HA06 pickup_controls camera held NO YES
HA06 partial_return battery white_end_visible YES YES
HA07 battery_retry battery separate_from_camera YES NO
HA07 float_detach_retry float_grip against_camera YES NO
HB01 door_open door open NO YES
HB01 route_inspect belt routed YES YES
HB01 belt_remove belt routed YES NO
HB01 reopen_second door open NO YES
HB02 latch door open NO YES
HB02 main_open door open NO YES
HB02 main_close door open YES NO
HB03 lens_separate_return lens on_body YES YES
HB04 battery_return_again battery separate_from_camera YES NO
HB04 float_retry float_grip against_camera YES NO
HB05 disconnect_carry chassis in_cradle NO YES
HB06 panel_open panel interior_exposed NO YES
HB06 panel_return panel interior_exposed YES NO
HB09 paper_open paper_drawer open NO YES
HB09 installed_handle installed_black protruding NO YES
"""
MATCHED = {}
for line in PAIRS.strip().splitlines():
    sid, key, obj, predicate, left, right = line.split()
    MATCHED[sid, key] = obj, predicate, left, right


def add_pairs(sid, event, transition, observations):
    pair = MATCHED.get((sid, event['key']))
    if pair:
        obj, predicate, left, right = pair
        assert obj in event['objects']
        if any(f'{sid}:{obj}' not in observations[transition[k]['observation_id']]['observed_object_ids']
               for k in ('before', 'after')):
            transition['pair_exclusion'] = 'Target absent from at least one adjacent object track'
            return
        for side, value in [('before', left), ('after', right)]:
            assert transition[side]['observation_id']
            transition[side]['reviewed_states'] = [
                dict(object_id=f'{sid}:{obj}', predicate=predicate, value=value)]
