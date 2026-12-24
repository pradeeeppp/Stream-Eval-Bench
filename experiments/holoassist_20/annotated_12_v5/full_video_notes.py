"""Full-recording extensions of the manually reviewed 1 Hz object tracks.

The original evaluation-episode tracks remain fixed. Added ranges are observed
sample associations, not inferred persistence through gaps. Similar unidentified
parts get provisional IDs and explicit candidate links instead of forced merges.
"""
import copy
from track_notes import T,E,TRACKS,EVENTS,AMBIGUITIES

EXTENSIONS={
'HA02':[
 T('printer','white printer body',(2,43),(66,74)),T('lcd','central LCD and controls',(2,43),(72,74),parent='printer'),
 T('feeder','top document feeder',(2,43),(73,74),parent='printer'),T('output','black output recess',(2,43),(72,74),parent='printer'),
 T('drawer1','first paper drawer',(66,71),parent='printer'),T('drawer2','second paper drawer',(66,71),parent='printer'),
 T('drawer3','third paper drawer',(66,71),parent='printer'),T('drawer4','bottom paper drawer',(66,71),parent='printer'),
 T('stack2','white paper inside second drawer',(66,69),parent='drawer2',group=True),
 T('paper_feeder','overlapping paper pile on top feeder',(2,43),(73,74),group=True),
 T('sheet_later','white sheet lowered into second drawer',(66,68),identity='provisional_match_to_held_papers'),
 T('wall','light-coloured wall',(0,43),(73,76)),T('poster','blue/black instruction poster on wall',(0,1),(75,76)),
 T('floor','grey floor',(2,5),(57,71)),T('adjacent_unit','dark/orange neighbouring machine edge',(4,12),(14,18),(57,58)),
 T('right_hand','actor right hand',(6,8),(11,13),(15,15),(23,28),(30,31),(33,34),(66,70),(76,76)),
 T('left_hand','actor left hand',(66,69)),T('watch','black round watch on left wrist',(66,68)),
],
'HA03':[
 T('tabletop','round white tabletop',(2,73),(86,121)),
 T('ring','white support ring',(15,73),(86,121)),
 T('leg_a','first white crossed support section',(2,73),(86,121)),T('leg_b','second white crossed support section',(2,73),(86,121)),
 T('fasteners','loose small metal fasteners on desk',(2,16),(28,34),(40,42),(53,75),(86,117),group=True),
 T('hex','L-shaped metal key',(2,16),(28,30),(32,34),(36,40),(43,70),(86,111)),
 T('desk','white desk',(1,73),(86,121)),T('monitor_a','left monitor and stand',(0,31),(43,52),(71,73),(86,121)),
 T('monitor_b','right monitor and stand',(2,31),(43,52),(71,73),(86,121)),
 T('mouse','black oval mouse',(2,10),(16,31),(43,52),(71,73),(86,121)),T('phone','black rectangular phone',(2,10),(16,31),(43,52),(71,73),(86,121)),
 T('bottle','clear/red-capped bottle',(9,10),(16,31),(34,34),(43,52),(71,73),(86,121)),
 T('powerstrip','white socket strip and cables',(16,31),(43,52),(71,73),(86,121),group=True),
 T('radiator','radiator/pipe at left',(12,15),(76,80)),T('chair','blue chair edge',(12,15),(76,80)),
 T('drawer_unit','white drawer unit below desk',(2,9),(117,121)),
 T('black_pouch','black pouch/device at right desk rear',(2,10),(16,31),(43,52),(71,73),(86,121)),
 T('keyboard','black keyboard behind work area',(27,28),(43,52),(86,121)),
 T('cup','white cup near right monitor',(16,31),(43,52),(71,73),(86,121)),
 T('left_hand','actor left hand',(10,19),(27,31),(34,41),(43,73),(86,121)),
 T('right_hand','actor right hand',(10,19),(27,31),(32,73),(86,121)),
],
}

EXTRA_EVENTS={
'HA02':[E('initial_controls',6,15,'Press printer controls while main LCD remains dark.','printer','lcd'),
 E('lcd_menu',16,36,'Illuminated central LCD/menu interaction; side lights remain separate components.','lcd'),
 E('lcd_dark',37,44,'Central display darkens; no power-off conclusion is licensed.','lcd'),
 E('load_second_drawer',66,69,'Lower external paper into second drawer.','sheet_later','drawer2','stack2'),
 E('close_second_drawer',70,71,'Close second drawer.','drawer2'),
 E('return_panel',72,74,'Return viewpoint to printer controls.','printer','lcd'),
 E('wall_poster',75,76,'View and point toward wall instruction poster.','poster')],
'HA03':[E('initial_parts',2,9,'Initial loose tabletop and flattened support sections on desk.','tabletop','leg_a','leg_b'),
 E('top_lift_first',10,15,'Lift tabletop with rimmed face visible and place it aside; no marked opposite-face readout established.','tabletop'),
 E('support_lift',16,28,'Lift and orient support sections for assembly.','ring','leg_a','leg_b'),
 E('fasten_joint_a',29,41,'Align support joint and manipulate small fastener.','leg_a','leg_b','fasteners','hex'),
 E('fasten_joint_b',43,52,'Manipulate another support joint.','leg_a','leg_b','fasteners','hex'),
 E('fasten_joint_c',53,73,'Continue fastening at a different joint/pose.','leg_a','leg_b','fasteners','hex'),
 E('fasten_after_turn',86,111,'Return to support fasteners after marked face was revealed.','leg_a','leg_b','hex'),
 E('seat_top',112,117,'Guide tabletop onto upright support. Alignment and full seating are different observations.','tabletop','ring'),
 E('finished_table',118,121,'Assembled tabletop and support shown together.','tabletop','ring','leg_a','leg_b')],
}

# Direct visual states only; the builder emits them only when that object is
# actually associated with the current sampled frame. No hidden-state carryover.
VISUAL_STATES={
 'HA02':[
  ('lcd',2,15,'central_screen_illumination','dark'),('lcd',16,36,'central_screen_illumination','illuminated'),
  ('lcd',37,74,'central_screen_illumination','dark'),
  ('drawer1',58,60,'interior_exposed','NO'),('drawer1',61,61,'interior_exposed','YES'),('drawer1',62,71,'interior_exposed','NO'),
  ('drawer2',58,63,'interior_exposed','NO'),('drawer2',64,69,'interior_exposed','YES'),('drawer2',70,71,'interior_exposed','NO'),
 ],
 'HA03':[
  ('tabletop',2,15,'rimmed_face_exposed','YES'),('tabletop',76,78,'rimmed_face_exposed','YES'),
  ('tabletop',79,80,'dark_markings_on_opposite_face_exposed','YES'),
  ('tabletop',118,121,'seated_on_support','YES'),
 ],
}

# Later identity updates do not overwrite earlier observational descriptions.
DESCRIPTION_HISTORY={}
EXTRA_AMBIGUITIES={}


def full_tracks(sid):
    merged={t['key']:copy.deepcopy(t) for t in TRACKS[sid]}
    for extra in EXTENSIONS[sid]:
        if extra['key'] in merged:
            merged[extra['key']]['observed_ranges']+=extra['observed_ranges']
        else:merged[extra['key']]=copy.deepcopy(extra)
    return list(merged.values())


def full_events(sid):return copy.deepcopy(EVENTS[sid]+EXTRA_EVENTS[sid])
def full_ambiguities(sid):return copy.deepcopy(AMBIGUITIES.get(sid,[])+EXTRA_AMBIGUITIES.get(sid,[]))

# Parts which cannot be individually matched through symmetric rotations are
# explicitly described as assembly sections; their individual identity is not
# upgraded merely because the assembly persists.
for t in EXTENSIONS['HA03']:
    if t['key']=='tabletop':t['observed_ranges']=[(2,15),(32,33),(40,42),(53,70),(86,87),(112,121)]
    if t['key'] in {'leg_a','leg_b'}:t['identity_status']='support_section_correspondence_across_rotations_provisional'

EXTENSIONS['HA04']=[
 T('cabinet','black main enclosure',(0,11),(44,48),(61,88),(90,116),(119,128),(140,143)),
 T('door','main opaque access door',(0,11),(44,46),(61,66),(74,88),(90,112),(123,128),(140,143),parent='cabinet'),
 T('caution','large yellow CAUTION placard',(0,11),(77,88),(90,90),(96,105),(107,112),(125,128),(140,143),parent='door'),
 T('handle','main door handle',(0,11),(77,80),(108,112),(125,128),parent='door'),
 T('warning','warning placard and electrical triangle',(0,11),(77,80),(108,112),(124,128),(140,143),parent='door'),
 T('copper','installed copper-coloured coil component',(44,46),(64,76),(113,116),(119,122),parent='cabinet'),
 T('breaker_left','upper-left installed module',(44,46),(64,76),(113,116),(119,122),parent='cabinet'),
 T('breaker_right','upper-right blue-marked module',(44,46),(64,76),(113,116),(119,122),parent='cabinet'),
 T('contactor','lower-right white contactor',(44,46),(64,76),(113,116),(119,122),parent='cabinet'),
 T('wiring','connected red/blue/black wiring',(44,46),(64,76),(113,116),(119,122),parent='cabinet',group=True),
 T('duct','grey cable duct',(44,46),(64,76),(113,116),(119,122),parent='cabinet'),
 T('clear_guard','transparent terminal guard',(44,46),(64,76),(113,116),(119,122),parent='cabinet'),
 T('slotted_panel','left slotted panel',(0,11),(44,48),(61,66),(74,88),(90,105),(107,116),(119,128),(140,143)),
 T('white_gate','separate white safety gate',(0,11),(41,49),(61,66),(73,79),(88,89),(96,98),(107,110),(117,119),(124,130),(142,142)),
 T('worktop','white adjacent work shelf',(0,11),(41,49),(61,62),(64,66),(73,79),(88,89),(96,98),(107,110),(117,118),(129,130)),
 T('tape','white tape roll',(41,43),(47,49),(61,62),(88,89),(96,98),(107,108),(117,118),(129,130)),
 T('black_tool','long black item on shelf',(41,43),(47,49),(61,62),(88,89),(96,98),(107,108),(117,118),(129,130)),
 T('shelf_module','small grey part on shelf',(40,43),identity='provisional_match_to_held_module36'),
 T('red_chest','red tool-chest stack',(41,43),(49,60),(107,108),(117,118),(129,130),(132,139)),
 T('chest_upper','upper red tool chest',(50,60),(132,139),parent='red_chest'),
 T('chest_base','lower red rolling cabinet',(50,55),(60,60),(132,134),(138,139),parent='red_chest'),
 T('chest_lid','hinged red top lid',(50,60),(132,139),parent='chest_upper'),
 T('chest_drawer','upper pull-out chest drawer',(53,54),(60,60),parent='chest_upper'),
 T('drawer_papers','white printed cards/papers in chest drawer',(54,54),parent='chest_drawer',group=True),
 T('yellow_tool','yellow-handled tool in chest',(56,58)),T('metal_tool','long metallic tool with darker grips',(56,58)),
 T('dark_small_part','small dark part at chest left',(56,57),identity='unidentified_small_part'),
 T('spare_module','small electrical module retrieved from tool chest',(56,60),(63,73),identity='screened_handling_path_to_insertion'),
 T('return_module','small part carried from cabinet toward chest later',(122,123),(131,131),(135,137),identity='provisional_match_to_spare_module'),
 T('yellow_post','yellow guard post by main cabinet',(0,11),(41,49),(61,66),(73,79),(86,86),(96,98),(117,118),(124,130)),
 T('yellow_chest_post','different yellow post beside tool chest',(50,60),(132,139)),
 T('lab_frame','background laboratory cage/machinery',(0,11),(41,50),(61,63),(77,79),(88,89),(92,95),(107,110),(124,130),(132,134),(139,142),group=True),
 T('wall_display','wall panels bearing printed laboratory images',(50,60),(132,139),group=True),
 T('chair_lab','black office chair near background table',(50,52),(132,134)),
 T('table_lab','white background work table',(50,52),(132,134)),
 T('keep_clear','yellow KEEP CLEAR signs near background table',(50,52),(132,134),group=True),
 T('beacon','red beacon atop main cabinet',(81,84),(90,90),(94,95),(99,107),(140,143)),
 T('panel_buttons','two small buttons and red round control on cabinet',(0,11),(18,18),(81,84),(90,90),(99,107),(140,143),parent='cabinet',group=True),
 T('blue_header','large blue overhead header/sign',(91,95),(107,107),(140,142)),
 T('orange_room_door','orange room door',(48,48),(61,61),(140,142)),
 T('storage_cabinet','tall light-coloured storage unit',(140,142)),T('floor_cone','small orange floor cone',(140,142)),
 T('blue_base','small blue wheeled base on room floor',(131,131)),
 T('carpet','grey floor',(41,43),(49,60),(96,98),(117,118),(129,142)),
 T('right_hand','actor right hand',(42,42),(54,54),(58,60),(63,73),(78,80),(86,86),(108,112),(114,116),(118,118),(120,122),(128,128),(131,131),(135,137),(143,143)),
 T('left_hand','actor left hand',(58,60),(85,86),(92,93),(107,107),(111,111),(135,136)),
]
EXTRA_EVENTS['HA04']=[
 E('closed_exterior',0,11,'Observe closed main cabinet and exterior controls.','cabinet','door','caution'),
 E('shelf_inspect',41,43,'Look at separate shelf and small loose part; exact match to the hand-held part is provisional.','shelf_module','worktop'),
 E('chest_approach',48,53,'Approach red tool-chest stack.','red_chest'),
 E('chest_drawer_open',54,54,'Pull out upper chest drawer containing papers.','chest_drawer','drawer_papers'),
 E('chest_lid_open',55,58,'Open separate chest lid and retrieve a small replacement module.','chest_lid','spare_module','yellow_tool','metal_tool'),
 E('chest_close',59,60,'Close chest access while holding retrieved module.','red_chest','spare_module'),
 E('module_insert',63,73,'Carry replacement module to cabinet and manipulate it at the coil/terminal area.','spare_module','copper'),
 E('main_close_first',74,78,'Close main cabinet after interior work.','door'),
 E('exterior_buttons',79,88,'Manipulate external controls/inspect cabinet exterior.','door','panel_buttons'),
 E('beacon_view',90,107,'Inspect top beacon and exterior; red illumination is visible in selected views.','beacon','cabinet'),
 E('main_open_second',108,113,'Reopen main door after a closed interval: a new opening occurrence.','door'),
 E('module_remove_later',114,122,'Handle an internal small module; later physical instance match remains provisional.','copper','return_module'),
 E('main_close_second',123,128,'Close main access after the later interior work.','door'),
 E('return_chest',129,137,'Carry a small part toward chest and access chest again.','return_module','chest_lid'),
 E('final_exterior',138,143,'Return viewpoint to the cabinet exterior.','cabinet','door','beacon'),
]
VISUAL_STATES['HA04']=[
 ('door',0,17,'open','NO'),('door',19,76,'open','YES'),('door',77,112,'open','NO'),
 ('door',113,122,'open','YES'),('door',123,124,'closure_phase','partly_open'),('door',125,143,'open','NO'),
 ('beacon',81,84,'red_illumination','not_visibly_illuminated'),('beacon',94,95,'red_illumination','visibly_illuminated'),
 ('beacon',99,107,'red_illumination','visibly_illuminated'),('beacon',140,143,'red_illumination','visibly_illuminated'),
 ('chest_lid',56,58,'open','YES'),('chest_drawer',54,54,'open','YES'),
]
EXTRA_AMBIGUITIES['HA04']=[
 dict(objects=['held_module','shelf_module'],reason='Small part reappears on shelf after a view gap; keep a candidate match rather than asserting instance identity.'),
 dict(objects=['held_module','spare_module','return_module'],reason='Removed, replacement and later returned modules are separate provisional identities. Similar shape does not establish sameness.'),
]

EXTENSIONS['HA06']=[
 T('camera','DSLR body',(5,68),(96,114)),T('lens','removable front lens',(5,68),(97,114),parent='camera'),
 T('bottom_door','lower battery-bay door',(5,18),(96,96),parent='camera'),T('strap','camera strap',(5,68),(96,114),parent='camera'),
 T('lens_cap','round black front lens cap',(5,26),(39,46),(48,55),(65,65),(98,114)),
 T('card_door','small side card-bay door',(99,111),parent='camera'),T('memory_card','small blue/black memory card',(103,109),identity='screened_extraction_path'),
 T('rear_screen','rear camera display',(21,24),(30,31),(47,47),(57,59),(63,63),(66,69),(77,78),(90,97),(113,113),parent='camera'),
 T('desk','brown desk',(4,68),(96,114)),T('box','open brown carton',(1,68),(96,114)),
 T('box_items','white/dark carton packing',(1,68),(96,114),parent='box',group=True),T('monitor','grey monitor back and stand',(0,68),(96,114)),
 T('cable_white','coiled white cable',(4,68),(96,114)),T('cable_black','dark cable loops',(4,68),(96,114),group=True),
 T('paper','white/red retail packaging',(1,68),(96,114),group=True),T('board','white wall/board',(0,68),(96,116)),
 T('barcode_label','white rectangular barcode label on desk',(5,20),(25,41),(97,99)),
 T('power_strip','white multi-socket power strip',(4,68),(96,114)),T('metal_rail','long metal rail along rear desktop',(4,68),(96,114)),
 T('black_side_surface','dark raised side surface at right',(0,4)),T('floor','dark carpet below desk',(6,18)),
 T('left_hand','left hand',(19,68),(96,114)),T('right_hand','right hand',(19,68),(96,114),(116,116)),T('watch','black wristwatch',(20,21)),
]
EXTRA_EVENTS['HA06']=[
 E('desk_initial',0,18,'Survey desk; camera rests with lens attached.','camera','lens','desk'),
 E('pickup_controls',19,34,'Pick up camera, rotate it and operate front/top controls.','camera','lens'),
 E('lens_remove_return',35,40,'Separate front lens from body, show mount, and return lens.','camera','lens'),
 E('cap_remove_return',41,56,'Remove and replace round front cap; distinct from lens separation.','lens_cap','lens'),
 E('rear_controls_early',57,68,'Operate rear controls and display before battery-bay episode.','camera','rear_screen'),
 E('rear_controls_late',96,98,'Continue rear display/control inspection after battery handling.','camera','rear_screen'),
 E('card_access',99,104,'Open side card bay and expose small memory card.','card_door','memory_card'),
 E('card_extract_return',105,111,'Remove small memory card, show it, then return it and close bay.','memory_card','card_door'),
 E('camera_return',112,114,'Turn camera forward and lower toward desk.','camera','lens'),E('wall_finish',115,116,'View white wall/board.','board'),
]
VISUAL_STATES['HA06']=[('lens',35,37,'separate_from_camera','YES'),('lens',38,40,'attachment_phase','returning'),
 ('lens_cap',47,47,'removed_from_lens','YES'),('rear_screen',67,68,'illumination','illuminated'),('rear_screen',90,95,'illumination','dark'),
 ('card_door',103,110,'open','YES'),('memory_card',105,107,'separate_from_camera','YES')]
DESCRIPTION_HISTORY['HA06']=[dict(second=81,object='battery',description='White rectangular battery extracted from lower camera bay.'),dict(second=105,object='memory_card',description='Small removable memory card from side bay; visible text is not a certified capacity annotation.')]

EXTENSIONS['HA07']=[
 T('camera','action camera',(12,39),(67,287)),T('side_door','camera side access door',(19,39),(67,130),parent='camera'),
 T('battery','blue-ended removable battery',(67,74),(88,94),(109,112),(120,124)),
 T('small_case','small black zip case',(6,39),(67,287)),T('insert','white molded case insert',(11,39),(67,287),parent='small_case'),
 T('mount_in_insert','black mount initially in right insert recess',(11,39),(67,152),parent='insert'),
 T('large_case','larger black accessory case',(6,39),(67,287)),T('yellow_accessory','yellow sliver within larger case opening',(6,39),(67,245),parent='large_case',identity='unidentified_at_prefix'),
 T('white_flap','white paper protruding from larger case',(6,39),(67,245),parent='large_case'),
 T('console','game console',(6,39),(67,287)),T('controller_blue','blue controller',(6,39),(67,287),parent='console'),
 T('controller_red','red controller',(6,39),(67,287),parent='console'),T('retail_box','open console retail carton',(6,39),(67,287)),
 T('stand','grey monitor stand',(0,39),(67,288)),T('desk','brown desk',(6,39),(67,287)),T('cable','white cable',(6,39),(67,287)),
 T('board','white wall/board',(0,5),(246,254),(288,288)),T('monitor_back','dark monitor back edge',(0,5)),
 T('metal_rail','long metal rail on desk',(6,39),(67,287)),T('floor','dark carpet',(6,10),(151,151)),
 T('left_hand','left hand',(5,5),(10,39),(67,287)),T('right_hand','right hand',(5,5),(11,39),(67,287)),T('watch','black watch',(10,10),(67,287)),
 T('tiny_insert','tiny item pinched at card-bay region',(105,119),identity='provisional_small_insert_no_legible_capacity'),
 T('folding_fingers','camera folding mount fingers',(148,245),(255,280),parent='camera'),
 T('clip_mount','broad black ribbed mounting plate removed from white insert',(153,160),(166,207),(223,225),identity='screened_shape_and_handling'),
 T('red_pad_mount','flat mount with red adhesive face',(161,165)),
 T('mount_connector','small black connector held at camera base',(174,179),(189,192),(206,221),(240,245),identity='provisional_connector_across_hand_occlusions'),
 T('thumbscrew','black thumb screw / long mounting pin',(183,188),(209,213),(241,245),(261,269),(274,277),identity='provisional_same_screw_across_placement_gaps'),
 T('float_grip','yellow cylindrical floating hand grip',(247,252),(255,282),identity='provisional_match_to_earlier_yellow_sliver'),
 T('case_leaflets','white instruction leaflets inside large case',(247,248),(252,253),(282,282),parent='large_case',group=True),
 T('case_inner_items','remaining dark accessories in large case',(247,248),(252,253),(282,282),parent='large_case',group=True),
 T('other_camera','separate DSLR at far end of desk',(151,151),identity='separate_device_not_action_camera'),
]
EXTRA_EVENTS['HA07']=[
 E('case_initial',0,10,'Approach desk with small closed case.','small_case','desk'),
 E('unpack_camera',11,14,'Open small zip case and lift action camera from insert.','small_case','insert','camera'),
 E('camera_controls_early',15,42,'Rotate camera and examine displays/controls before side access.','camera'),
 E('battery_repeats',67,104,'Repeated battery-bay handling and camera rotations.','camera','side_door','battery'),
 E('tiny_insert_access',105,119,'Pinch a tiny item at side bay; distinct from large blue-ended battery.','camera','tiny_insert'),
 E('battery_repeat_last',120,130,'Another battery extraction/return then close side access.','camera','battery','side_door'),
 E('camera_controls_late',131,147,'Handle front/rear controls after closing side access.','camera'),
 E('mount_trials',148,192,'Compare separate mounting plates/connectors at folding camera fingers.','camera','folding_fingers','clip_mount','red_pad_mount','mount_connector'),
 E('mount_fastening',193,239,'Manipulate mounting connector and screw, then inspect camera.','camera','mount_connector','thumbscrew'),
 E('mount_remove',240,245,'Handle/remove small mounting pieces before opening large case.','camera','mount_connector','thumbscrew'),
 E('large_case_open',246,252,'Open larger case; retrieve yellow grip and reveal leaflets.','large_case','float_grip','case_leaflets'),
 E('float_attach',255,269,'Align yellow grip and tighten mounting screw at camera base.','camera','float_grip','thumbscrew'),
 E('float_detach_retry',270,280,'Separate and realign grip/camera, then continue fastening.','camera','float_grip','thumbscrew'),
 E('repack',281,287,'Put yellow grip in large case and bring camera back to small insert.','camera','float_grip','large_case','small_case'),
 E('wall_finish',288,288,'Return viewpoint to wall.','board'),
]
VISUAL_STATES['HA07']=[('small_case',6,10,'open','NO'),('small_case',11,287,'open','YES'),
 ('side_door',44,50,'opening_phase','manipulated'),('side_door',55,124,'open','YES'),
 ('large_case',247,248,'lid_raised','YES'),('large_case',252,253,'lid_raised','YES'),
 ('float_grip',255,269,'at_camera_mount','YES'),('float_grip',270,272,'separate_from_camera','YES')]
DESCRIPTION_HISTORY['HA07']=[dict(second=55,object='battery',description='Extracted blue-ended rectangular battery; earlier blue sliver retains observational description.'),dict(second=247,object='float_grip',description='Yellow floating grip retrieved from large case; candidate correspondence to earlier partly hidden yellow item, not an asserted identity merge.')]
EXTRA_AMBIGUITIES['HA07']=[dict(objects=['yellow_accessory','float_grip'],reason='Early yellow sliver is largely hidden; later grip is a candidate match, kept separate.'),dict(objects=['mount_in_insert','clip_mount','mount_connector'],reason='Adapters can be distinguished in clear hand views but exact correspondence through hidden insert placements remains provisional.'),dict(objects=['tiny_insert','battery'],reason='Tiny pinched insert and large blue-ended battery are distinct size/handling tracks; no capacity inferred.')]

EXTENSIONS['HB01']=[
 T('machine','grey machine enclosure',(0,9),(55,175)),
 T('door','opaque access door',(0,9),(55,58),(71,71),(75,76),(109,124),(129,134),(168,175),parent='machine'),
 T('handle','vertical door handle',(0,9),(118,124),(129,134),(169,175),parent='door'),
 T('danger','red/white DANGER placard',(0,9),(118,131),(170,175),parent='door'),
 T('caution','yellow CAUTION placard',(0,9),(115,118),(122,128),(132,134),(168,169),(173,175),parent='door'),
 T('keys','keys at main-door lock',(0,9),(118,124),(129,134),(169,175),parent='door'),
 T('backplate','slotted metal pulley-bay backplate',(55,117),(133,149),(153,168)),
 T('pulley_left','large left pulley',(55,117),(134,149),(153,168)),
 T('pulley_right','right pulley',(55,117),(134,149),(153,168)),
 T('pulley_bottom','lower pulley',(55,117),(134,149),(153,168)),
 T('tensioner','central black/red tensioner and lever',(55,117),(134,149),(153,168)),
 T('belt_refit','belt handled from lower bay then routed over pulleys',(55,98),(108,114),identity='provisional_match_to_floor_belt'),
 T('belt_second','belt in second opening/handling episode',(134,149),identity='provisional_match_across_closed_door_interval'),
 T('floor_belt_second','loose belt picked from floor at second episode',(150,152),identity='provisional_match_to_belt_second'),
 T('belt_refit_second','belt handled back over pulleys after second floor view',(153,162),(167,167),identity='provisional_match_to_floor_belt_second'),
 T('lamps','coloured enclosure control lamps',(0,5),(101,103),(109,113),(121,124),(133,133),(137,138),(163,164),(175,175),group=True),
 T('gauges','three round gauges above pulley opening',(0,5),(101,103),(109,113),(121,124),(133,133),(137,138),(163,164),(175,175),group=True),
 T('orange_door','orange room door',(0,2),(118,118),(123,127),(132,132),(169,170),(174,175)),
 T('pipes','grey wall pipes',(0,3),(5,15),(118,131),(169,175),group=True),
 T('floor','grey floor',(55,58),(150,152)),T('shoe','actor shoe tip',(150,150)),
 T('left_hand','left hand',(60,70),(78,80),(89,89),(95,96),(113,113),(115,117),(133,133),(141,143),(146,147),(150,162)),
 T('right_hand','right hand',(55,70),(73,76),(80,86),(89,90),(92,95),(99,108),(118,120),(128,132),(134,149),(150,165),(169,172),(175,175)),
 T('bracelet','thin wrist bracelet',(150,152)),
]
EXTRA_EVENTS['HB01']=[
 E('initial_closed',0,9,'Inspect closed labelled machine door.','machine','door','danger'),
 E('belt_reroute_first',55,98,'Lift belt from lower bay, inspect and reroute over pulleys. Physical match to preceding floor-belt sighting remains provisional.','belt_refit','pulley_left','pulley_right','pulley_bottom'),
 E('tension_first',99,108,'Manipulate upper tensioner and red lever after rerouting.','tensioner'),
 E('route_check_first',109,114,'Inspect routed belt without assuming unseen seating/contact.','belt_refit','backplate'),
 E('close_first',115,122,'Close main door after first belt work.','door'),
 E('latch_first',123,131,'Closed exterior inspection and latch manipulation.','door','keys'),
 E('reopen_second',132,134,'Open same door again: distinct opening occurrence.','door'),
 E('belt_remove_second',135,149,'Operate tensioner then handle belt away from pulleys.','tensioner','belt_second'),
 E('floor_pickup_second',150,152,'Pick up loose belt from floor; preserve provisional identity over viewpoint gap.','floor_belt_second','floor'),
 E('reroute_second',153,162,'Reroute belt through pulley assembly in second episode.','belt_refit_second','pulley_left','pulley_right','pulley_bottom'),
 E('tension_second',163,168,'Manipulate upper mechanism and red tensioner after second refit.','tensioner'),
 E('close_second',169,175,'Close and latch main door again.','door','keys'),
]
VISUAL_STATES['HB01']=[('door',0,14,'open','NO'),('door',19,117,'open','YES'),('door',121,131,'open','NO'),
 ('door',134,168,'open','YES'),('door',172,175,'open','NO')]
EXTRA_AMBIGUITIES['HB01']=[dict(objects=['floor_belt','belt_refit'],reason='Short viewpoint gap separates floor sighting and lift into bay; candidate identity, not forced merge.'),dict(objects=['belt_refit','belt_second','floor_belt_second','belt_refit_second'],reason='Closed-door interval and later floor viewpoint gap break direct instance observation. IDs preserve episode-specific sightings and candidate correspondence.')]

EXTENSIONS['HB03']=[
 T('camera','DSLR body',(0,29),(47,54)),T('lens','removable front lens',(0,29),(47,54),parent='camera'),
 T('strap','black/red strap',(0,29),(47,54),parent='camera'),T('desk','brown desk',(0,29),(47,55)),
 T('carton','open brown carton',(0,29),(47,55)),T('stand','grey monitor stand',(0,29),(47,55)),
 T('paper_pack','white/red retail packaging',(0,29),(47,55),group=True),T('controller','red game controller',(0,29),(47,54)),
 T('barcode','white barcode label',(0,29),(47,54)),T('white_cable','white cable',(0,29),(47,55)),
 T('black_cable','dark cable loops',(0,29),(47,55),group=True),T('left_hand','left hand',(0,29),(47,54)),T('right_hand','right hand',(0,29),(47,55)),
 T('lens_cap','round black front lens cap',(0,7),(10,18),(20,23)),
 T('memory_card','small blue/dark memory card extracted from side bay',(48,51),identity='screened_extraction_path'),
 T('card_door','side card-bay door',(47,52),parent='camera'),T('rear_display','camera rear display',(35,46),(47,54),parent='camera'),
 T('wall_board','white wall/board',(55,55)),T('powerstrip','white multi-socket strip on rear desk',(0,29),(47,55)),
 T('metal_rail','metal rail across rear desktop',(0,29),(47,55)),
]
EXTRA_EVENTS['HB03']=[
 E('camera_initial',0,6,'Pick up camera and inspect front/top controls.','camera','lens'),
 E('lens_separate_return',7,11,'Separate lens from camera mount then reattach.','camera','lens'),
 E('lens_controls',12,17,'Handle lens/front controls with lens attached.','camera','lens'),
 E('cap_separate_return',18,23,'Remove and replace round lens cap; different component and occurrence from lens removal.','lens_cap','lens'),
 E('top_controls',24,29,'Turn camera and inspect top controls before lower-bay access.','camera'),
 E('card_separate_return',47,52,'Open side bay, remove small memory card, then return it. This occurs after the evaluation follow-up cutoff.','camera','memory_card','card_door'),
 E('rear_display_finish',53,54,'Inspect rear display after card return.','camera','rear_display'),E('wall_finish',55,55,'Look toward wall and packaging.','wall_board','carton'),
]
VISUAL_STATES['HB03']=[('lens',7,9,'separate_from_camera','YES'),('lens_cap',18,19,'separate_from_lens','YES'),
 ('memory_card',49,49,'separate_from_camera','YES'),('rear_display',53,54,'illumination','illuminated')]
DESCRIPTION_HISTORY['HB03']=[dict(second=49,object='memory_card',description='Small memory card shown after extraction; later observation must not leak into the earlier follow-up answer.')]

# Full-source sightings outside the fixed evaluation excerpts.
def X(sid, key, *ranges):
    original=next(t for t in TRACKS[sid] if t['key']==key)
    return T(key,original['description'],*ranges,parent=original['parent'],identity=original['identity_status'],group=original['group'])

EXTENSIONS['HB02']=[
 X('HB02','cabinet',(3,9),(64,114)),X('HB02','door',(3,9),(64,85),(106,113)),
 X('HB02','handle',(4,9),(64,68),(80,85),(107,113)),X('HB02','caution',(4,9),(64,68),(78,85),(107,113)),
 X('HB02','warning',(4,9),(64,68),(80,85),(107,113)),
 *[X('HB02',k,(85,91),(99,106)) for k in ['copper','breaker_left','breaker_right','contactor','wiring','guard','duct']],
 X('HB02','shelf',(0,3),(78,79),(92,92),(96,98),(114,114)),X('HB02','orange_straps',(0,3),(78,79),(96,97)),
 X('HB02','black_item',(0,3),(78,79),(96,97)),X('HB02','toolchest',(0,3),(78,79),(92,98)),
 X('HB02','drawer',(92,95)),X('HB02','wire_in_drawer',(93,95)),X('HB02','yellow_post',(0,3),(78,79),(92,98),(114,114)),
 X('HB02','floor',(0,3),(78,79),(92,98),(114,114)),X('HB02','lab_frame',(0,9),(64,68),(78,84),(107,114)),
 X('HB02','left_hand',(64,65),(71,72),(76,76),(81,82),(93,94),(100,102),(112,112)),
 X('HB02','right_hand',(64,66),(80,82),(84,84),(89,91),(95,97),(99,102),(107,113)),
 T('side_instructions','two illustrated instructions and QR label on cabinet side',(69,77),parent='cabinet',group=True),
 T('beacon','red top beacon',(70,74),parent='cabinet'),T('blue_header','blue overhead laboratory header',(69,78)),
 T('orange_room_door','orange room door',(0,3),(28,28),(79,79),(114,114)),
 T('spare_first','small part returned from chest toward coil',(48,51),identity='provisional_chest_to_coil_part'),
 T('module_second','small module removed in second opening',(90,92),identity='provisional_second_removal_instance'),
 T('spare_second','small dark part held after second chest access',(99,102),identity='provisional_second_chest_to_coil_part'),
]
EXTRA_EVENTS['HB02']=[E('approach',0,9,'Approach closed cabinet from adjacent shelf.','cabinet','shelf'),
 E('side_panel',64,79,'Inspect exterior side instruction panel and QR label.','door','side_instructions','beacon'),
 E('open_second',80,85,'Reopen main access after closed interval; distinct event.','door'),
 E('work_second',86,91,'Handle installed coil-area component.','copper','module_second'),
 E('chest_second',92,98,'Access red chest drawer again.','drawer','module_second'),
 E('insert_second',99,105,'Return a small part to coil-area terminals. Identity with removed part remains unverified.','spare_second','copper'),
 E('close_second',106,114,'Close main cabinet and manipulate latch again.','door','handle')]
VISUAL_STATES['HB02']=[('door',4,16,'open','NO'),('door',18,53,'open','YES'),('door',56,84,'open','NO'),('door',85,105,'open','YES'),('door',107,113,'open','NO')]
EXTRA_AMBIGUITIES['HB02']=[dict(objects=['loose_module','spare_first','module_second','spare_second'],reason='Small modules handled at separate removals/chest visits remain provisional; no identity merge from similar shape.')]

EXTENSIONS['HB04']=[
 *[X('HB04',k,(11,16),(77,155)) for k in ['camera','left_hand','right_hand']],
 *[X('HB04',k,(10,16),(77,156)) for k in ['small_case','insert','large_case','desk','stand','box','box_contents','cable_white','cable_black','strap_piece']],
 X('HB04','mount_left',(11,16),(77,90)),X('HB04','mount_right',(11,16),(77,90)),
 X('HB04','yellow_accessory',(8,16),(77,123)),X('HB04','side_door',(77,90)),
 T('wall_board','white wall/board',(0,9),(157,158)),T('monitor','monitor and grey support',(0,10),(157,158)),
 T('metal_rail','metal rail along desktop',(8,16),(77,156)),T('powerstrip','white rear socket strip',(6,16),(77,156)),
 T('folding_fingers','fold-out camera mount fingers',(90,123),(127,153),parent='camera'),
 T('adapter','black mount/adapter at camera base',(92,123),identity='provisional_mount_correspondence_after_insert_pickup'),
 T('thumbscrew','small mounting screw',(94,106),(117,122),(132,142),(148,151),identity='provisional_same_fastener_across_hand_occlusions'),
 T('float_grip','yellow cylindrical floating grip',(126,155),identity='candidate_match_to_early_yellow_sliver'),
 T('leaflets','white instruction papers inside large accessory case',(125,125),(155,156),parent='large_case',group=True),
]
EXTRA_EVENTS['HB04']=[E('approach',0,9,'Approach camera cases on desk.','wall_board','desk'),E('unpack',10,16,'Open small case and extract camera.','small_case','camera'),
 E('controls_late',77,90,'Inspect displays and controls after battery return.','camera'),
 E('mount_attach',91,116,'Fold out fingers and fit separate black mount/adapter.','camera','folding_fingers','adapter','thumbscrew'),
 E('mount_remove',117,123,'Manipulate/remove adapter and mounting screw.','adapter','thumbscrew'),
 E('large_case_access',124,126,'Reach into larger case and retrieve yellow floating grip.','large_case','float_grip'),
 E('float_mount',127,142,'Align grip with camera and tighten screw.','camera','float_grip','thumbscrew'),
 E('float_retry',143,153,'Reorient grip/camera, loosen and detach mount.','camera','float_grip','thumbscrew'),
 E('repack',154,156,'Return camera toward small insert and grip toward large case.','camera','float_grip','small_case','large_case'),
 E('finish',157,158,'View monitor and wall.','monitor','wall_board')]
VISUAL_STATES['HB04']=[('small_case',11,156,'open','YES'),('battery',27,28,'separate_from_camera','YES'),('battery',52,58,'outside_camera','YES'),('float_grip',132,142,'at_camera_mount','YES')]
EXTRA_AMBIGUITIES['HB04']=[dict(objects=['yellow_accessory','float_grip'],reason='Early partly hidden yellow item is only a candidate match to later grip.'),dict(objects=['mount_left','mount_right','adapter'],reason='Small dark mount pieces can be hidden by hands/insert; correspondence after pickup remains provisional.')]

EXTENSIONS['HB05']=[
 X('HB05','chassis',(10,21),(63,120)),X('HB05','panel',(10,21),(63,120)),X('HB05','cradle',(1,6),(21,21),(63,106)),
 *[X('HB05',k,(63,99)) for k in ['board','cooler','psu','drive_bays','cables']],
 X('HB05','ram_stack',(63,70),(79,80),(88,88)),X('HB05','floor',(1,6),(8,21),(63,120)),
 X('HB05','left_hand',(11,21),(63,120)),X('HB05','right_hand',(11,21),(63,120)),
 T('ram_return_a','first loose green module selected for return',(61,64),identity='unresolved_match_to_removed_ram'),
 T('ram_return_b','second loose green module selected for return',(70,70),(73,74),identity='unresolved_match_to_removed_ram'),
 T('ram_return_c','third loose green module selected for return',(80,82),identity='unresolved_match_to_removed_ram'),
 T('ram_return_d','fourth loose green module selected for return',(88,89),identity='unresolved_match_to_removed_ram'),
 T('white_table','white nearby table',(8,18),(107,120)),T('monitor_base','black/white monitor base on table',(8,10),(120,120)),
 T('rear_cable','white connection lead',(8,18),(107,120)),T('floor_vent','round floor ventilation grille',(1,6),(9,16),(108,120)),
 T('room_cartons','stacked brown cartons in storage room',(0,7),(121,121),group=True),
 T('stored_computers','overlapping stored computer towers in room',(0,7),(121,121),group=True,identity='background_instances_unresolved_at_contact_sheet_scale'),
 T('storage_shelving','room storage shelving',(0,7),(121,121)),T('tv_carton','large upright television carton',(1,6),(105,106)),
 T('shoe','actor dark shoe',(9,16),(110,120)),T('small_tool_late','small silver tool by cradle edge',(100,104),identity='candidate_match_to_tool24'),
]
EXTRA_EVENTS['HB05']=[E('room_initial',0,10,'Survey storage room and empty cradle; approach computer.','room_cartons','stored_computers','cradle'),
 E('disconnect_carry',11,21,'Manipulate rear connections and carry closed computer to cradle.','chassis','rear_cable'),
 E('ram_return_all',63,98,'Select four loose green modules in sequence and work at memory slots; individual match to removed modules remains unresolved.','ram_return_a','ram_return_b','ram_return_c','ram_return_d','board'),
 E('panel_replace',99,106,'Replace side panel and lift computer from cradle.','panel','chassis','cradle'),
 E('reconnect',107,120,'Return computer upright and manipulate rear connectors.','chassis','rear_cable'),E('room_finish',121,121,'Look back across storage room.','room_cartons','stored_computers')]
VISUAL_STATES['HB05']=[('chassis',11,26,'interior_exposed','NO'),('chassis',28,99,'interior_exposed','YES'),('chassis',102,120,'interior_exposed','NO')]
EXTRA_AMBIGUITIES['HB05']=[dict(objects=['ram_a','ram_b','ram_c','ram_d','ram_stack','ram_return_a','ram_return_b','ram_return_c','ram_return_d'],reason='Removed modules overlap in stack. Return-order IDs do not imply same identity as removal-order IDs.'),dict(objects=['tool','small_tool_late'],reason='Metal tool reappears after gap; candidate match only.')]

EXTENSIONS['HB06']=[
 X('HB06','chassis',(7,10),(85,121)),X('HB06','panel',(7,10),(102,121)),X('HB06','cradle',(5,6),(85,110)),
 *[X('HB06',k,(85,100)) for k in ['board','cooler','psu','cables','drive_bays','card_retainer']],
 X('HB06','card_a',(85,87)),X('HB06','card_b',(85,87)),
 *[X('HB06',k,(85,110)) for k in ['tv_box','foam','other_cartons','floor']],
 X('HB06','floor',(5,10),(111,121)),X('HB06','white_base',(7,9),(111,121)),
 X('HB06','left_hand',(7,9),(85,121)),X('HB06','right_hand',(7,9),(85,121)),
 T('room_cartons','stacked brown storage cartons',(0,4),(123,124),group=True),
 T('stored_computers','overlapping stored computer towers',(0,4),(123,124),group=True,identity='background_instances_unresolved_at_contact_sheet_scale'),
 T('storage_shelf','room storage shelf',(0,4),(123,124)),T('wood_crate','upright wooden shipping crate',(6,6),(112,112),(121,121)),
 T('white_table','nearby white table',(5,9),(111,121)),T('rear_cable','white connection cable',(7,9),(111,121)),
 T('red_storage','red storage drawer faces',(7,9),(112,114),(120,122)),T('shoe','actor white shoe',(8,8)),
 T('return_board','green board selected after overlapping board display',(88,90),identity='unresolved_match_to_card_a_or_card_b'),
]
EXTRA_EVENTS['HB06']=[E('room_initial',0,6,'Survey room and approach closed computer.','room_cartons','stored_computers','white_table'),
 E('disconnect',7,10,'Manipulate rear connections before carrying chassis.','chassis','rear_cable'),
 E('boards_return',85,101,'Place loose boards beside chassis then manipulate return/retainer region. Board identity after overlap is unresolved.','card_a','card_b','return_board','card_retainer'),
 E('panel_return',102,110,'Return opaque panel and lift chassis from cradle.','panel','chassis','cradle'),
 E('reconnect',111,121,'Set computer upright and reconnect rear leads.','chassis','rear_cable'),
 E('room_finish',122,124,'Return viewpoint to storage room.','red_storage','room_cartons')]
VISUAL_STATES['HB06']=[('chassis',11,13,'interior_exposed','NO'),('chassis',16,100,'interior_exposed','YES'),('chassis',104,121,'interior_exposed','NO')]
EXTRA_AMBIGUITIES['HB06']=[dict(objects=['card_a','card_b','return_board'],reason='Two removal instances are retained; overlap and later pickup do not establish return identity.')]

EXTENSIONS['HB09']=[
 X('HB09','printer',(0,47),(64,69),(91,113)),X('HB09','lcd',(0,47),(64,69),(91,113)),
 X('HB09','feeder',(0,47),(64,69),(91,113)),X('HB09','toner_cover',(0,47),(64,69),(91,113)),
 X('HB09','sheet',(31,47)),X('HB09','spare_handled',(30,33),(108,110)),
 X('HB09','spare_cyan',(30,33),(108,110)),X('HB09','spare_yellow',(30,33),(108,110)),
 X('HB09','side_surface',(30,33),(108,110)),X('HB09','wrapping',(30,33),(108,110)),
 X('HB09','cartons',(0,33),(64,69),(108,110)),X('HB09','pipes',(91,93),(111,112)),X('HB09','floor',(91,93),(111,112)),
 *[X('HB09',k,(91,105)) for k in ['installed_black','installed_cyan','installed_magenta','installed_yellow']],
 X('HB09','left_hand',(31,47),(91,92),(94,95)),X('HB09','right_hand',(7,11),(18,26),(31,40),(43,47),(91,110)),
 T('feeder_lid','dark transparent top feeder flap',(0,47),(64,69),(91,113),parent='feeder'),
 T('nfc_panel','white panel with contactless symbol beside LCD',(0,29),(34,47),(64,69),(91,113),parent='printer'),
 T('output_recess','open output recess below feeder',(0,29),(48,51),(64,69),(91,113),parent='printer'),
 T('wall','white wall behind printer',(0,47),(64,69),(91,113)),T('orange_board','orange-backed wall board',(0,47),(64,69),(111,113)),
 T('installed_cartridge_extracted','grey ribbed cartridge removed from left installed position',(91,104),identity='screened_continuous_extraction_from_left_slot'),
 T('watch','black wristwatch',(98,102)),
]
EXTRA_EVENTS['HB09']=[E('controls_initial',0,29,'Operate central printer LCD; distinguish dark display from side status lights.','printer','lcd'),
 E('external_sheet_pickup',30,34,'Pick up white sheet beside spare cartridges.','sheet','side_surface','spare_handled'),
 E('feeder_work',35,47,'Handle external sheet and transparent feeder flap.','sheet','feeder_lid'),
 E('printer_exterior',64,69,'Inspect closed printer before loose-cartridge episode.','printer','toner_cover'),
 E('installed_remove_return',91,104,'Extract installed left-position cartridge, show it and return it; separate from loose spare handled earlier.','installed_cartridge_extracted','installed_black'),
 E('toner_close',105,107,'Close toner-access cover.','toner_cover'),
 E('spare_put_down',108,110,'Return separately held spare to adjacent surface.','spare_handled','side_surface'),
 E('printer_finish',111,113,'Final view of printer and wall.','printer','wall')]
VISUAL_STATES['HB09']=[('lcd',0,12,'illumination','dark'),('lcd',13,26,'illumination','illuminated'),('lcd',27,113,'illumination','dark'),
 ('toner_cover',0,77,'open','NO'),('toner_cover',79,105,'open','YES'),('toner_cover',107,113,'open','NO'),
 ('installed_cartridge_extracted',92,100,'separate_from_printer','YES')]
EXTRA_AMBIGUITIES['HB09']=[dict(objects=['spare_handled','installed_cartridge_extracted'],reason='Separate source paths: spare lifted from side counter versus cartridge pulled from installed left slot. Similar grey cylinders are not merged.')]
