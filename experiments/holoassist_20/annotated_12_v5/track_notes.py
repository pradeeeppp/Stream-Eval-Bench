"""Manual interval encoding of observed objects and actions in evaluation excerpts.

Intervals are inclusive requested-second samples, expanded to per-frame records.
'Not observed' never means absent. Similar unmatchable items retain distinct IDs.
Connected wiring and indistinguishable piles are explicit groups, not counted
individuals. Track granularity and unresolved links remain visible in output.
"""

def T(key,description,*ranges,parent=None,identity='screened_continuity',group=False):
    return dict(key=key,description=description,observed_ranges=list(ranges),parent=parent,
                identity_status=identity,group=group)

def E(key,start,end,description,*objects):
    return dict(key=key,start=start,end=end,description=description,objects=list(objects))

TRACKS={
'HA02':[
 T('printer','white printer body',(44,65)),T('lcd','central LCD and surrounding controls',(44,57),parent='printer'),
 T('feeder','top document feeder',(44,56),parent='printer'),T('output','black output recess',(44,45),(57,65),parent='printer'),
 T('drawer1','first drawer below output',(58,65),parent='printer'),T('drawer2','second drawer below first',(58,65),parent='printer'),
 T('drawer3','third drawer',(59,65),parent='printer'),T('drawer4','bottom drawer',(59,65),parent='printer'),
 T('stack1','existing white paper exposed in first drawer',(61,61),parent='drawer1',group=True),
 T('stack2','white paper exposed in second drawer',(64,65),parent='drawer2',group=True),
 T('paper_feeder','overlapping papers on feeder, including printed sheet',(44,56),group=True),
 T('sheet_a','first blank sheet lifted from feeder',(45,49),identity='unresolved_individual_after_overlap'),
 T('sheet_b','second sheet separated during feeder handling',(48,49),identity='unresolved_individual_after_overlap'),
 T('held_papers','overlapping white papers held together',(50,58),identity='members_unresolved',group=True),
 T('sheet_later','white sheet brought toward second drawer',(65,65),identity='provisional_match_to_held_papers'),
 T('left_hand','actor left hand/forearm',(44,56),(58,62)),T('right_hand','actor right hand/forearm',(46,65)),
 T('watch','black round wristwatch on left wrist',(45,56)),T('wall','light-coloured wall behind printer',(44,56)),
 T('floor','grey floor beside printer',(44,45),(57,65)),T('adjacent_unit','dark adjacent machine/cabinet',(57,58)),
],
'HA03':[
 T('tabletop','round white panel; rimmed and opposite flat face belong to same object',(74,82),(84,85)),
 T('ring','white circular support ring',(74,85)),T('leg_a','first crossed support section',(74,75),(77,78),(81,85)),
 T('leg_b','second crossed support section',(74,75),(77,78),(81,85)),
 T('fasteners','small loose metal fasteners on desk',(74,82),group=True),T('hex','L-shaped metal key/tool',(76,81)),
 T('desk','white work desk',(74,85)),T('monitor_a','left black monitor and grey stand',(76,85)),
 T('monitor_b','right black monitor and grey stand',(82,85)),T('mouse','black oval mouse',(76,82),(84,85)),
 T('phone','black rectangular phone on desk',(76,82),(84,85)),
 T('bottle','clear/red-capped bottle at desk edge',(84,85)),T('powerstrip','white multi-socket strip and cables',(83,85),group=True),
 T('radiator','radiator/pipes at left edge',(74,80)),T('left_hand','actor left hand/forearm',(74,80),(82,85)),
 T('right_hand','actor right hand/forearm',(74,78),(81,85)),T('chair','blue chair/seat edge',(76,80)),
],
'HA04':[
 T('cabinet','black main enclosure',(12,34),(37,39)),T('door','main black opaque door',(12,22),(24,26),(34,34),(38,39),parent='cabinet'),
 T('caution','large yellow CAUTION sign',(12,18),parent='door'),T('handle','main door handle',(12,18),parent='door'),
 T('warning','white warning placard and yellow electrical triangle',(12,18),parent='door'),
 T('copper','installed copper-coloured coil component at lower left of bay',(19,34),(38,39),parent='cabinet'),
 T('breaker_left','large upper-left grey/black installed module',(19,34),(38,39),parent='cabinet'),
 T('breaker_right','upper-right blue-marked installed module',(19,28),(31,34),(38,39),parent='cabinet'),
 T('contactor','lower-right white installed contactor',(19,29),(31,34),(38,39),parent='cabinet'),
 T('wiring','installed red/blue/black wiring bundle',(19,34),(38,39),parent='cabinet',group=True),
 T('duct','slotted cable duct along bay bottom',(19,28),(34,34),(38,39),parent='cabinet'),
 T('clear_guard','transparent cover over upper wiring/terminals',(19,34),(38,39),parent='cabinet'),
 T('slotted_panel','narrow left slotted/rail panel',(12,17),(19,26),(34,39)),
 T('white_gate','adjacent white metal safety gate/frame',(12,17),(20,27),(34,40)),
 T('worktop','white adjacent shelf/worktop',(16,17),(21,26),(34,40)),T('tape','white tape roll on shelf',(35,36),(40,40)),
 T('black_tool','long black object on shelf',(35,36),(40,40)),T('red_chest','red tool chest beyond shelf',(35,36),(40,40)),
 T('yellow_post','yellow protective upright beside cabinet',(12,17),(20,26),(34,40)),
 T('lab_frame','background lab cage/machinery',(12,17),(20,26),(34,39),group=True),
 T('carpet','dark floor',(35,36),(40,40)),T('right_hand','actor right hand/forearm',(12,13),(17,17),(31,31),(36,36)),
 T('held_module','small grey electrical module in hand',(36,36),identity='provisional_not_merged_with_installed_modules'),
],
'HA06':[
 T('camera','DSLR camera body',(69,95)),T('bottom_door','camera lower compartment door',(69,89),parent='camera'),
 T('battery','small white rectangular item exposed by lower-compartment access; later identified as battery',(76,76),(79,89)),
 T('lens','attached front lens, partly cropped',(70,74),(78,78),(90,95),parent='camera'),
 T('strap','black camera strap/loop',(69,95),parent='camera'),T('desk','brown desk',(69,95)),
 T('box','open cardboard box on desk',(69,95)),T('box_items','dark/white packing objects in open box',(69,95),parent='box',group=True),
 T('monitor','grey/dark monitor back and support',(69,95)),T('cable_white','white coiled cable on rear desk',(69,95)),
 T('cable_black','black cable loops on rear desk',(69,95)),T('paper','white/red paper packaging at left',(69,95),group=True),
 T('board','wall/whiteboard edge behind desk',(69,95)),T('left_hand','actor left hand',(69,95)),T('right_hand','actor right hand',(69,95)),
],
'HA07':[
 T('camera','action camera',(40,66)),T('side_door','camera side door',(40,66),parent='camera'),
 T('battery','rectangular blue-ended insert; battery identified during extraction',(52,66)),
 T('small_case','open small black zip case',(40,66)),T('insert','white molded insert in small case',(40,66),parent='small_case'),
 T('mount_in_insert','black mount retained in right recess of insert',(40,66),parent='insert'),
 T('large_case','larger black accessory case behind small case',(40,66)),
 T('yellow_accessory','partly seen yellow object in larger case opening',(40,66),parent='large_case',identity='unidentified_at_prefix'),
 T('white_flap','white insert/paper partly protruding from larger case',(40,66),parent='large_case'),
 T('console','game console body',(40,66)),T('controller_blue','blue left controller',(40,66),parent='console'),
 T('controller_red','red right controller',(40,66),parent='console'),T('retail_box','open retail carton beneath console',(40,66)),
 T('stand','grey metal monitor support',(40,66)),T('desk','brown desktop',(40,66)),T('cable','white cable behind cases',(40,66)),
 T('left_hand','actor left hand',(40,66)),T('right_hand','actor right hand',(40,66)),T('watch','black wristwatch',(48,66)),
],
'HB01':[
 T('machine','grey machine enclosure',(10,51),(54,54)),T('door','opaque main access door',(10,20),(22,26),(41,41),(51,54),parent='machine'),
 T('handle','vertical door handle',(10,18),parent='door'),T('danger','red/white DANGER label',(10,16),parent='door'),
 T('caution','yellow CAUTION label',(10,12),(15,20),parent='door'),T('keys','keys at door lock',(10,18),parent='door'),
 T('belt','black routed drive belt, then handled away from pulleys',(19,41)),
 T('pulley_left','large left pulley',(19,20),(22,50)),T('pulley_right','right pulley',(20,20),(22,50)),
 T('pulley_bottom','lower-centre pulley',(20,20),(22,50)),T('tensioner','central black/red tensioner and lever',(20,50)),
 T('backplate','slotted metal pulley-bay backplate',(19,51),(54,54)),
 T('floor_belt','loose black belt on floor',(52,53),identity='provisional_match_to_belt_after_view_gap'),
 T('lamps','coloured control lamps on top of enclosure',(21,21),(28,29),group=True),
 T('orange_door','orange room-door edge',(10,11),(16,16)),T('pipes','grey wall pipes',(10,16),group=True),
 T('floor','grey speckled floor',(52,54)),T('right_hand','actor right hand/forearm',(13,20),(25,30),(35,41),(53,53)),
 T('left_hand','actor left hand',(36,40)),
],
}

EVENTS={
'HA02':[E('feeder_handling',44,58,'Lift and separate external papers at top feeder.','sheet_a','sheet_b','held_papers','feeder'),E('drawer1_open',60,61,'Open first drawer and expose existing paper.','drawer1','stack1'),E('drawer1_close',62,62,'First drawer is closed after exposure.','drawer1'),E('drawer2_open',63,65,'Open a different lower drawer and approach with external paper.','drawer2','stack2','sheet_later')],
'HA03':[E('frame_fastening',74,75,'Manipulate support fastener.','ring','leg_a','leg_b'),E('panel_turn',76,81,'Lift and turn same tabletop, exposing opposite marked face.','tabletop'),E('frame_handling',82,85,'Handle support frame after placing tabletop aside.','ring','leg_a','leg_b')],
'HA04':[E('latch',12,17,'Manipulate external latch/handle.','door','handle'),E('main_open',18,21,'Open main door to expose installed bay components.','door','copper','wiring'),E('interior_inspect',22,34,'Move viewpoint over installed components.','copper','breaker_left','breaker_right','contactor'),E('adjacent_gate',35,40,'Shift to separate safety gate/shelf; a small module appears in hand.','white_gate','worktop','held_module')],
'HA06':[E('bottom_release',73,76,'Manipulate lower compartment; white item partly emerges.','camera','bottom_door','battery'),E('partial_return',77,78,'White item is no longer exposed while camera is turned. Exact seating is occluded.','camera','battery'),E('battery_extract',79,83,'Expose and extract the same white battery.','camera','battery'),E('battery_return',84,89,'Return/manipulate battery at lower bay.','camera','battery'),E('rear_controls',90,95,'Camera turned rearward and controls handled.','camera')],
'HA07':[E('side_release',43,51,'Manipulate side latch/door.','camera','side_door'),E('battery_extract',52,57,'Expose and extract blue-ended battery.','camera','battery'),E('battery_retry',58,66,'Repeated battery insertion/extraction handling; keep separate from packaging extraction.','camera','battery')],
'HB01':[E('door_open',15,20,'Open opaque bay door.','door','belt'),E('route_inspect',21,24,'Inspect belt route before manipulation.','belt','pulley_left','pulley_right','pulley_bottom'),E('tension_change',25,30,'Operate red tensioner lever.','tensioner'),E('belt_remove',35,41,'Handle belt off the pulleys.','belt','pulley_left','pulley_right'),E('floor_view',51,54,'Camera shifts to loose belt on floor and back to bay. Exact instance link across view gap remains provisional.','floor_belt','floor')],
}

# A track can be visually grouped without merging its candidate members.
AMBIGUITIES={
 'HA02':[dict(objects=['sheet_a','sheet_b','held_papers','sheet_later'],reason='Sheets overlap and rotate; individual identity after overlap and later reappearance is unresolved. Do not infer which sheet enters the later drawer.')],
 'HB01':[dict(objects=['belt','floor_belt'],reason='Same-belt match is plausible, but a camera view gap prevents an unqualified instance merge.')],
}

TRACKS.update({
'HB02':[
 T('cabinet','black main electrical enclosure',(10,34),(46,63)),T('door','black main access door',(10,18),(54,63),parent='cabinet'),
 T('handle','main door handle',(10,17),(56,63),parent='door'),T('caution','large yellow CAUTION sign',(14,16),(56,63),parent='door'),
 T('warning','white warning placard and yellow electrical triangle',(10,16),(56,63),parent='door'),
 T('copper','installed copper-coloured coil component at lower left',(17,34),(47,53),parent='cabinet'),
 T('breaker_left','upper-left grey/black installed module',(17,27),(34,34),(47,53),parent='cabinet'),
 T('breaker_right','upper-right blue-marked installed module',(17,27),(34,34),(47,53),parent='cabinet'),
 T('contactor','white lower-right contactor',(17,34),(47,53),parent='cabinet'),
 T('wiring','connected red/blue/black wiring bundle',(17,34),(47,53),parent='cabinet',group=True),
 T('guard','transparent terminal guard',(17,34),(47,53),parent='cabinet'),
 T('duct','grey slotted cable duct',(17,27),(34,34),(47,53),parent='cabinet'),
 T('shelf','white adjacent work shelf',(35,40),(46,46)),T('orange_straps','orange folded straps on shelf',(35,40),group=True),
 T('black_item','long black object on shelf',(35,40)),T('loose_module','small grey module held after interior work',(34,38),identity='provisional_not_merged_with_installed_modules'),
 T('toolchest','red tool chest',(39,45)),T('drawer','top drawer of red tool chest',(41,44),parent='toolchest'),
 T('wire_in_drawer','blue insulated item/wire exposed in drawer',(43,44),parent='drawer'),
 T('yellow_post','yellow protective post beside shelf',(35,40),(45,46)),T('floor','grey floor',(39,45)),
 T('lab_frame','adjacent lab cage/machinery',(10,16),(55,63),group=True),
 T('left_hand','actor left hand',(12,13),(30,34),(41,44),(49,51),(61,63)),
 T('right_hand','actor right hand',(10,13),(15,17),(23,27),(29,38),(42,44),(48,51),(57,57),(63,63)),
],
'HB03':[
 T('camera','DSLR camera body',(30,46)),T('lens','attached front lens',(30,37),(40,46),parent='camera'),
 T('battery_door','lower compartment door',(35,42),parent='camera'),T('battery','white rectangular battery',(37,41)),
 T('strap','black/red camera strap',(30,46),parent='camera'),T('desk','brown desk',(30,46)),
 T('carton','open cardboard carton at rear',(30,46)),T('stand','grey metal monitor stand',(30,46)),
 T('paper_pack','white/red packaging at rear left',(30,46),group=True),T('controller','red game controller at desk left',(30,46)),
 T('barcode','white barcode label on desktop',(30,46)),T('white_cable','white cable behind carton',(30,46)),
 T('black_cable','black cables behind carton',(30,46),group=True),T('left_hand','actor left hand',(30,46)),T('right_hand','actor right hand',(30,46)),
],
'HB04':[
 T('camera','action camera',(17,76)),T('side_door','camera side access door',(17,76),parent='camera'),
 T('battery','rectangular blue-ended battery',(24,38),(43,51),(52,68)),
 T('tiny_insert','tiny item pinched at side opening after battery put aside',(54,58),identity='provisional_small_insert_no_capacity_label'),
 T('small_case','open small black zip case',(17,76)),T('insert','white molded insert',(17,72),parent='small_case'),
 T('mount_left','black mount in insert left recess',(17,72),parent='insert'),
 T('mount_right','small black/metal item in right insert recess',(17,72),parent='insert'),
 T('large_case','larger black accessory case',(17,76)),T('yellow_accessory','partly visible yellow item in case opening',(17,76),parent='large_case',identity='unidentified_in_excerpt'),
 T('desk','brown desk',(17,76)),T('stand','grey metal monitor support',(17,76)),
 T('box','open white/red retail carton at rear right',(17,76)),T('box_contents','dark/orange items in retail carton',(17,76),parent='box',group=True),
 T('cable_white','white cable behind stand',(17,76)),T('cable_black','dark cable loops near carton',(17,76),group=True),
 T('strap_piece','small brown loop/strap at left desktop edge',(17,76),identity='unidentified_background_item'),
 T('left_hand','actor left hand',(17,76)),T('right_hand','actor right hand',(17,76)),
],
'HB05':[
 T('chassis','desktop chassis',(22,62)),T('panel','opaque black side panel with handle',(22,27),(28,62)),
 T('cradle','foam-lined cradle',(22,62)),T('board','installed blue motherboard',(27,62),parent='chassis'),
 T('cooler','rectangular metal cooling assembly',(27,62),parent='chassis'),T('psu','metal power-supply housing',(27,62),parent='chassis'),
 T('drive_bays','drive bay cage with stacked internal drives',(27,62),parent='chassis',group=True),
 T('cables','attached black/yellow internal cables',(27,62),parent='chassis',group=True),
 T('ram_a','first green memory module observed removed near42 s',(42,43),identity='individual_unresolved_after_stacking'),
 T('ram_b','next green memory module removed near46 s',(46,47),identity='individual_unresolved_after_stacking'),
 T('ram_c','green memory module handled near51 s',(51,52),identity='individual_unresolved_after_stacking'),
 T('ram_d','green memory module handled near57 s',(57,58),identity='individual_unresolved_after_stacking'),
 T('ram_stack','overlapping green modules deposited beside chassis',(43,62),group=True,identity='members_not_individually_reidentified'),
 T('tool','small silver tool at right edge of cradle',(24,26)),T('floor','patterned grey carpet',(22,62)),
 T('packing','foam packing blocks/background stored equipment',(22,37),(43,62),group=True),
 T('left_hand','actor left hand',(22,62)),T('right_hand','actor right hand',(23,62)),
],
'HB06':[
 T('chassis','desktop chassis',(11,84)),T('panel','opaque black side panel',(11,16),(42,44),(50,50)),
 T('cradle','foam-lined cradle',(12,84)),T('board','installed blue motherboard',(15,84),parent='chassis'),
 T('cooler','rectangular metal cooling assembly',(15,84),parent='chassis'),T('psu','metal power-supply housing',(15,26),(43,58),(75,84),parent='chassis'),
 T('cables','connected black/yellow internal wiring',(15,84),parent='chassis',group=True),
 T('drive_bays','stacked drive-bay cage',(15,26),(43,58),(75,84),parent='chassis',group=True),
 T('card_a','first green expansion board brought out near78 s',(78,84),identity='provisional_first_removal_instance'),
 T('card_b','additional green expansion board brought out near83 s',(83,84),identity='provisional_second_removal_instance'),
 T('card_retainer','black expansion-card retainer/connector area',(17,84),parent='chassis'),
 T('tv_box','large UHD TV carton',(11,32),(35,58),(75,84)),T('foam','dark ridged packing foam behind cradle',(12,26),(42,58),(75,84)),
 T('other_cartons','brown/white stored cartons at rear',(11,26),(42,58),(75,84),group=True),
 T('floor','patterned grey carpet',(12,26),(42,58),(75,84)),
 T('white_base','white monitor base at near left edge',(16,26)),
 T('left_hand','actor left hand with pale sleeve',(15,84)),T('right_hand','actor right hand with pale sleeve',(11,11),(14,15),(17,84)),
],
'HB09':[
 T('printer','white printer body',(48,63),(70,90)),T('lcd','central display and button panel',(48,51),(63,63),(70,90),parent='printer'),
 T('feeder','top document feeder',(48,49),(63,63),(70,90),parent='printer'),
 T('paper_drawer','upper paper drawer',(49,63),(72,80),parent='printer'),
 T('lower_drawers','lower paper drawers',(49,63),(72,80),parent='printer',group=True),
 T('stack','existing white paper in upper drawer',(52,61),parent='paper_drawer',group=True),
 T('sheet','white sheet held externally then lowered toward drawer',(48,61),identity='screened_sheet_path'),
 T('toner_cover','upper toner-access cover',(49,63),(70,90),parent='printer'),
 T('installed_black','black-marked installed cartridge position',(79,90),parent='printer'),
 T('installed_cyan','cyan-marked installed cartridge position',(79,90),parent='printer'),
 T('installed_magenta','magenta-marked installed cartridge position',(79,90),parent='printer'),
 T('installed_yellow','yellow-marked installed cartridge position',(79,90),parent='printer'),
 T('spare_handled','loose grey cylindrical cartridge lifted from side surface',(70,76),(79,84),identity='not_merged_with_installed_black'),
 T('spare_cyan','light-blue spare cartridge on adjacent surface',(70,77)),
 T('spare_yellow','yellow spare cartridge on adjacent surface',(70,77)),
 T('wrapping','clear plastic cartridge wrapping on side surface',(70,74),group=True),
 T('side_surface','white adjacent surface',(70,77)),T('cartons','stacked brown cartridges cartons',(70,77),(83,86),group=True),
 T('pipes','white radiator pipes/valve beside printer',(49,63),(72,81)),T('floor','dark floor beside printer',(49,63),(72,81)),
 T('left_hand','actor left hand',(50,62),(70,73),(85,90)),T('right_hand','actor right hand',(55,62),(70,73),(78,79)),
],
})

EVENTS.update({
'HB02':[E('latch',10,16,'Operate latch and grasp main handle.','door','handle'),E('main_open',17,20,'Open main opaque door and expose installed copper component.','door','copper'),E('interior_work',21,34,'Manipulate electrical hardware in bay.','copper','contactor','wiring'),E('shelf_module',35,38,'Carry a small module near separate shelf.','loose_module','shelf'),E('toolchest_open',39,44,'Open tool-chest drawer; distinguish from cabinet opening.','toolchest','drawer','wire_in_drawer'),E('interior_return',46,53,'Return to bay for further component handling.','contactor','wiring'),E('main_close',54,57,'Close main cabinet door.','door'),E('latch_after_close',58,63,'External handle/latch handling after closure.','door','handle')],
'HB03':[E('camera_controls',30,35,'Turn camera and operate controls before lower-bay access.','camera','lens'),E('battery_extract',36,39,'Open lower bay and remove white battery.','camera','battery_door','battery'),E('battery_return',40,42,'Return battery and close lower compartment.','camera','battery'),E('other_handling',43,46,'Turn camera toward separate side/rear area; no readable memory-card capacity.','camera')],
'HB04':[E('camera_turn',17,20,'Turn camera above open insert.','camera','insert'),E('side_open',21,24,'Open camera side compartment.','camera','side_door'),E('battery_extract',25,28,'Remove blue-ended battery.','camera','battery'),E('battery_return',29,38,'Repeated handling/return of battery in side bay.','camera','battery'),E('controls',39,47,'Turn camera and operate controls.','camera'),E('second_extract',48,52,'Extract battery again and put beside camera.','camera','battery'),E('small_insert',53,58,'Handle a tiny insert at side opening; retain a separate provisional ID.','camera','tiny_insert'),E('battery_return_again',59,68,'Return blue-ended battery again.','camera','battery'),E('display_handling',69,76,'Close/turn camera and inspect displays.','camera')],
'HB05':[E('panel_remove',26,28,'Lift opaque side panel to reveal already installed blue board.','panel','chassis','board'),E('inside_inspect',29,37,'Inspect internal components.','board','cooler','cables'),E('ram_remove_a',38,43,'Remove first observed green module and deposit beside chassis.','ram_a','ram_stack'),E('ram_remove_b',44,47,'Remove another green module.','ram_b','ram_stack'),E('ram_remove_c',48,52,'Handle/remove another green module.','ram_c','ram_stack'),E('ram_remove_d',53,58,'Handle/remove another green module.','ram_d','ram_stack'),E('ram_show',59,62,'Lift/fan overlapping green modules; exact individual labels remain unresolved.','ram_stack')],
'HB06':[E('chassis_position',11,13,'Position closed chassis in foam cradle.','chassis','panel','cradle'),E('panel_open',14,16,'Lift side panel to reveal installed blue board.','panel','board'),E('retainer_work_a',17,42,'Manipulate expansion-card retainer/connectors.','card_retainer','board'),E('reposition',43,50,'Reposition viewpoint/chassis; earlier concealed layout remains a fixed fact.','chassis'),E('retainer_work_b',51,76,'Further retainer manipulation.','card_retainer'),E('board_remove_a',77,79,'First green-board removal/placement.','card_a'),E('board_remove_b',80,84,'Additional green-board handling/removal.','card_b')],
'HB09':[E('paper_open',50,54,'Open upper paper drawer and expose existing stack.','paper_drawer','stack'),E('sheet_lower',55,61,'Lower externally held sheet toward open drawer.','sheet','paper_drawer'),E('paper_close',62,63,'Close paper drawer.','paper_drawer'),E('spare_lift',70,77,'Lift loose spare cartridge outside printer; do not merge with installed positions.','spare_handled','side_surface'),E('toner_open',78,80,'Open separate upper toner cover and expose four colour-marked positions.','toner_cover','installed_black','installed_cyan','installed_magenta','installed_yellow'),E('toner_inspect',81,86,'Inspect installed positions while spare remains separate.','spare_handled','installed_black','installed_cyan','installed_magenta','installed_yellow'),E('installed_handle',87,90,'Handle installed black-marked position/cartridge.','installed_black')],
})

AMBIGUITIES.update({
 'HB05':[dict(objects=['ram_a','ram_b','ram_c','ram_d','ram_stack'],reason='Distinct removal episodes are retained, but module identity becomes unresolved once similar sticks overlap. No reidentification by green colour alone.')],
 'HB06':[dict(objects=['card_a','card_b'],reason='Separate green-board handling episodes retain different provisional IDs. The sampled sequence is not used to assert interchangeable board identities.')],
 'HB09':[dict(objects=['spare_handled','installed_black','installed_cyan','installed_magenta','installed_yellow'],reason='Loose and installed cartridges are not merged by colour or shape. First revealing installed positions is a different event from lifting a spare.')],
})

# Object links for the five scored questions in each episode. P1/P2 refer to
# their own fixed earlier frames; neither borrows a future-only object name.
CLAIM_OBJECTS={
 'HA02-R1':[['drawer1','stack1'],['held_papers'],['drawer1'],['drawer1','stack1'],['drawer1']],
 'HA03-R1':[['tabletop'],['phone'],['tabletop','ring'],['ring','leg_a','leg_b'],['tabletop']],
 'HA04-R1':[['cabinet','copper'],['caution'],['door'],['cabinet','wiring'],['door']],
 'HA06-R1':[['camera','battery'],['box'],['camera','battery'],['camera'],['camera','battery']],
 'HA07-R1':[['camera','battery'],['console','controller_blue','controller_red'],['camera','insert'],['large_case'],['camera','battery']],
 'HB01-R1':[['machine','belt'],['danger'],['door'],['machine'],['door']],
 'HB02-R1':[['cabinet','copper'],['warning'],['door'],['cabinet','wiring'],['door']],
 'HB03-R1':[['camera','battery'],['camera','lens'],['camera','battery'],['camera'],['camera','battery']],
 'HB04-R1':[['camera','battery'],['small_case','insert'],['camera','insert'],['large_case'],['camera','battery']],
 'HB05-R1':[['chassis','board'],['chassis','cradle'],['chassis','panel'],['chassis'],['chassis','panel']],
 'HB06-R1':[['chassis','board'],['tv_box'],['chassis','panel'],['chassis'],['chassis','panel']],
 'HB09-R1':[['paper_drawer','stack'],['sheet'],['paper_drawer'],['paper_drawer','stack'],['paper_drawer']],
 'HB09-R2':[['toner_cover','installed_black','installed_cyan','installed_magenta','installed_yellow'],['spare_handled'],['toner_cover'],['installed_black','installed_cyan','installed_magenta','installed_yellow'],['toner_cover']],
}

# Sufficient 1 Hz observations, not a claim about the first native visibility.
SUFFICIENT={'HA02-R1':61,'HA03-R1':79,'HA04-R1':20,'HA06-R1':81,'HA07-R1':55,
 'HB01-R1':20,'HB02-R1':19,'HB03-R1':39,'HB04-R1':27,'HB05-R1':28,'HB06-R1':16,'HB09-R1':53,'HB09-R2':79}

# At the prefix only, the moving current-state question and P2 name the same
# capture-time predicate in these cases. They diverge at later checkpoints.
PREFIX_ALIAS_CASES={'HA02-R1','HA04-R1','HA06-R1','HB01-R1','HB02-R1',
 'HB03-R1','HB05-R1','HB06-R1','HB09-R1','HB09-R2'}
