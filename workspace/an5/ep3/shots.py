# Ep 3 shot list. model: V = Veo 3.1 (hero acting, watch faces, creature + hero interaction), H = H3 2K (scenery/creatures, no hero or hero small/far), G = local graphic.
# refs: h = hero master, x = hero expressions, c = hero in hide cloak, t = tribe sheet, W.. = world master, C.. = creature master, D = Dinkinesh group.
# Each line's shots cover its narration; the first shot of an era is the rez-in. Derez/stamp/tier board are composited locally (G overlays), not generated.
HERO = ("The exact character from the reference: smooth clean amber-orange bean head with no freckles, a smooth glossy orange cartoon cowlick made of the same skin as his head, "
        "thick dark-brown eyebrows, glossy brown eyes, four-fingered orange hands, bare orange feet, light-blue plaid flannel pyjamas, "
        "dark digital wristwatch with blank glowing cyan display on his LEFT wrist. Soles of feet never facing camera. No pointing.")
ST = (" Cinematic animated feature film frame: a stylised 3D character in a richly detailed, photoreal prehistoric world matching the world reference exactly, "
      "anamorphic widescreen composition, dramatic natural light, volumetric atmosphere, shallow depth of field. No text, no letters, no logos, no watermark.")
STW = (" Cinematic nature documentary frame, photoreal, matching the world reference exactly, anamorphic widescreen composition, dramatic natural light, volumetric atmosphere. "
       "No people, no text, no letters, no logos, no watermark.")
LOCK = " Locked-off camera or a very slow push-in."
S = [
# ---------------- extra coverage (inserted in programme order by the timeline builder)
# (see EXTRA)
# ---------------- COLD OPEN (Hadean)
('cold_01','CO1','H',6,['W01'],'Low wide over the cracked glowing black crust, steam drifting, the giant Moon low on the horizon through dark red clouds.'+STW,'Very slow push-in, steam rolls across the crust, lava seams pulse, lightning flickers in the clouds.'),
('cold_01','CO2','V',6,['h','W01'],'Close-up: the hero opens his eyes, lying on the black crust, red glow on his face, steam drifting past.'+ST,'His eyes snap open, he blinks, steam drifts past, red light flickers.'),
('cold_02','CO3','V',6,['h','W01'],'The hero scrambles up onto his knees on the hot black rock, lifting his hands off the ground in pain, steam hissing.'+ST,'He jerks his hands off the hot rock and gets up onto his knees, wincing; steam hisses.'),
('cold_02','CO4','H',8,['W01'],'Wide: an ocean of steam and churning dark red clouds, lightning, glowing seams across the black crust to the horizon.'+STW,'Slow drift right; churning clouds, lightning bolts, steam columns.'),
('cold_03','CO5','V',6,['h','W01'],'Over-the-shoulder from behind the hero standing, looking up at the enormous Moon filling a huge slice of the sky.'+ST,'Slow push past his shoulder toward the giant Moon; clouds stream across it.'),
('cold_04','CO6','V',6,['h','W01'],'Medium close: the hero lifts his LEFT wrist and stares at his watch, the display glowing cyan, terrified.'+ST,'He raises his left wrist into frame and stares at it, breathing fast; ash drifts past.'),
('cold_05','CO7','H',6,['W02'],'Wide: a hazy orange sky over a calm sea with stromatolites (preview of what is to come).'+STW,'Slow push-in, gentle ripples.'),
('cold_05','CO8','H',6,['W11'],'A river valley with Triceratops at dawn (preview).'+STW,'Slow drift; animals graze.'),
('cold_05','CO9','H',5,['W12b'],'The sky full of falling fire streaks over a forest (preview).'+STW,'Streaks rain down, the sky glows orange.'),
('cold_06','CO10','V',6,['h','W01'],'Close-up of the hero on the black crust, the red glow intensifying, he squeezes his eyes shut.'+ST,'The light flares brighter, he squeezes his eyes shut, steam whips past.'),
# ---------------- WELCOME (local sim layer over W-collage, plus tier board graphic)
('welcome_01','WE1','G',20,[],'Load-in welcome: sigil, rez, beats (Ep 1 simbuild).',''),
('welcome_sci','WE2','H',6,['W04b'],'Underwater Cambrian reef with trilobites, light rays.'+STW,'Slow glide forward over the reef.'),
('welcome_sci','WE3','H',6,['W10'],'Jurassic prairie with sauropods in the distance.'+STW,'Slow push-in; sauropods walk.'),
('welcome_02','WE4','G',9,[],'Tier board S A B C D F with the S row glowing, empty.',''),
('welcome_03','WE5','V',8,['h','W01'],'The hero standing on black crust, turns to camera with a curious, slightly nervous look, the Moon behind.'+ST,'He turns toward camera, raises an eyebrow, then looks back at the Moon.'),
# ---------------- 1 HADEAN
('had_01','HA1','H',6,['W01'],'High wide: a steaming dark sea below cliffs of black crust, red light.'+STW,'Slow crane down toward the steaming sea.'),
('had_01','HA2','H',7,[],'Macro close-up of a tiny translucent pink zircon crystal on a dark rock grain, scientific macro photography, black background.'+STW,'Slow rotation around the crystal, glints of light.'),
('had_02','HA3','H',8,['W01'],'Close on the dark sea surface, boiling and steaming under heavy clouds.'+STW,'Bubbles and steam rise from the dark water; clouds churn.'),
('had_03','HA4','V',6,['h','W01'],'The hero sways on the black crust, hands at his throat, clouds churning, red light.'+ST,'He sways and gasps, steam whips past; he begins to break apart into glowing cyan pixels (sim derez).'),
('had_04','HA5','H',10,['W03b'],'Time-lapse feel: Earth from orbit, cooling from red glow to blue seas under hazy orange air.'+STW,'Slow orbit; the planet surface shifts from glowing to blue-orange.'),
# ---------------- 2 ARCHEAN
('arc_01','AR1','H',8,['W02'],'Wide: calm shoreline under an orange haze sky, stromatolite mounds in the shallows, a pale sun.'+STW,'Slow push-in along the shore; tiny ripples.'),
('arc_01','AR2','V',6,['h','W02'],'The hero rezzes in standing on dark rock at the shoreline, looks around at the orange sky, relieved.'+ST,'He looks around, relaxed, breathing in; orange haze drifts.'),
('arc_02','AR3','H',8,['W02'],'Low angle up at the orange methane haze, the pale weak sun as a soft disc.'+STW,'Slow tilt up; haze layers drift.'),
('arc_02','AR4','V',6,['h','W02'],'Medium: the hero shades his eyes with his right hand looking at the pale sun.'+ST,'He lifts his right hand to shade his eyes and squints.'),
('arc_03','AR5','H',8,['W02'],'Underwater-surface split: close on grey stromatolite mounds in clear shallow water, layered texture, bubbles of oxygen on the microbial mats.'+STW,'Slow push-in; tiny bubbles rise from the mats.'),
('arc_03','AR6','V',6,['h','W02'],'The hero kneels at the waterline and looks closely at a stromatolite, fascinated.'+ST,'He leans in close, curious, the water lapping.'),
('arc_04','AR7','V',6,['h','W02'],'The hero stands and smiles, hands on hips, the calm sea behind him.'+ST,'He puts his hands on his hips and smiles, nodding.'),
('arc_05','AR8','V',6,['h','x','W02'],'Close-up: the hero takes a deep breath; his smile falters.'+ST,'He inhales deeply, then his expression slowly changes to confusion.'),
('arc_06','AR9','V',6,['h','x','W02'],'Close-up: the hero eyes losing focus, swaying, orange haze.'+ST,'His eyelids droop, he sways gently, calm and unaware.'),
('arc_07','AR10','V',6,['h','W02'],'The hero lifts his LEFT wrist, the watch display glowing; he sways, then dissolves into cyan pixels.'+ST,'He looks at his left wrist, sways, and breaks apart into glowing cyan pixels.'),
('arc_08','AR11','H',8,['W02'],'Macro on a microbial mat in shallow water releasing tiny oxygen bubbles that rise to the surface.'+STW,'Bubbles stream upward in the sunlight.'),
('arc_09','AR12','H',6,['W03b'],'Earth from orbit slowly whitening as ice spreads from the poles.'+STW,'Slow orbit; ice spreads across the planet.'),
# ---------------- 3 SNOWBALL
('snow_01','SN1','H',8,['W03b'],'Earth from orbit, entirely white.'+STW,'Slow orbit, sunlight sweeps across.'),
('snow_01','SN2','V',6,['h','W03'],'The hero rezzes in on the endless white ice plain, wind blowing spindrift around him, he hugs himself.'+ST,'Wind whips spindrift past; he wraps his arms around himself, shivering.'),
('snow_02','SN3','H',8,['W03'],'Wide: endless ice plain, pressure ridges, pale low sun.'+STW,'Slow drift; spindrift streams across the ice.'),
('snow_02','SN4','H',6,['W03'],'Close on a deep blue crack in thick ice showing its depth.'+STW,'Slow push down into the blue crack.'),
('snow_03','SN5','V',6,['h','W03'],'Close-up: the hero shivering, frost on his eyebrows, breath fogging.'+ST,'He shivers hard, breath fogs, frost glitters.'),
('snow_04','SN6','V',6,['h','x','W03'],'The hero suddenly stops shivering and puts a hand to his chest, puzzled.'+ST,'He freezes mid-shiver and touches his chest, puzzled, then gasps.'),
('snow_05','SN7','V',6,['h','W03'],'Wide-ish: the hero on his knees on the ice, gasping, tiny against the white emptiness.'+ST,'He drops to his knees gasping; wind carries snow.'),
('snow_05','SN8','H',6,['W03'],'Very wide aerial over the white plain with a tiny dark figure in the centre.'+STW,'Slow rise upward and away.'),
('snow_06','SN9','V',6,['h','W03'],'The hero lifts his LEFT wrist to check the watch, then dissolves into cyan pixels carried away by the wind.'+ST,'He looks at his left wrist and breaks apart into glowing cyan pixels that blow away.'),
('snow_07','SN10','H',8,['W03'],'At night: a volcano breaking through the ice, glowing, plumes of gas rising.'+STW,'Slow push-in; glowing plume rises.'),
('snow_07','SN11','H',6,['W03'],'The ice cracking open, dark sea water appearing in a widening lead, steam rising.'+STW,'The crack widens, water floods, steam rises.'),
('snow_08','SN12','H',6,['W04b'],'Underwater, first light reaching a sea floor where strange creatures begin to move.'+STW,'Light rays sweep down; creatures stir.'),
# ---------------- 4 CAMBRIAN
('cam_01','CA1','H',8,['W04'],'Wide: bare rocky shore, no plants, wind-blown sand.'+STW,'Slow drift along the shore; sand blows.'),
('cam_01','CA2','V',6,['h','W04'],'The hero rezzes in on bare red rock and turns slowly, looking at the empty land, wind in his face.'+ST,'He turns slowly, wind tugging his pyjamas, looking around at nothing.'),
('cam_02','CA3','V',6,['h','W04'],'The hero wades into the turquoise shallows up to his waist and ducks his head under.'+ST,'He wades in and dips his head under the water.'),
('cam_03','CA4','H',8,['W04b'],'Underwater: a reef teeming with trilobites, sponges and swimming creatures.'+STW,'Glide forward over the busy reef.'),
('cam_03','CA5','H',6,['W04b'],'Close on trilobites crawling across the mud, their compound eyes catching light.'+STW,'Trilobites crawl; silt puffs up.'),
('cam_03','CA6','H',6,['W04b'],'A small swimming creature darts away from a shadow.'+STW,'A creature darts, a shadow passes.'),
('cam_04','CA7','H',8,['C01','W04b'],'Anomalocaris swims gracefully over the reef, frontal appendages curled.'+STW,'It undulates its side flaps and glides past camera.'),
('cam_04','CA8','V',6,['h','C01','W04b'],'Underwater: the hero, eyes wide, watches the Anomalocaris pass in front of him; it is much smaller than he is.'+ST,'The creature swims past his face; he leans back, amazed.'),
('cam_05','CA9','V',6,['h','W04'],'Back on the shore, the hero sits on bare rock, chest heaving, out of breath.'+ST,'He breathes hard, shoulders rising and falling.'),
('cam_05','CA10','H',6,['W04'],'Wide, the empty shore at golden hour; a single tiny figure on the rocks.'+STW,'Slow pull-back.'),
('cam_06','CA11','V',6,['h','W04'],'The hero looks at his LEFT wrist watch, then dissolves into cyan pixels.'+ST,'He looks at his watch, exhales, and breaks apart into cyan pixels.'),
('cam_07','CA12','H',8,['W04'],'Close on the bare wet rock at the water line, a thin green film of algae beginning to creep up.'+STW,'Slow push-in on the green film.'),
# ---------------- 5 SILURIAN
('sil_01','SI1','V',6,['h','W05'],'The hero rezzes in on a riverbank and looks down at his feet, puzzled, surrounded by ankle-high green stems.'+ST,'He looks down at the tiny plants around his ankles, puzzled.'),
('sil_02','SI2','H',8,['W05'],'Macro low angle through the tiny Cooksonia forest, spore caps against the sky.'+STW,'Slow macro slide through the stems.'),
('sil_02','SI3','H',6,['W05'],'Macro: a tiny centipede-like creature crawling between the stems.'+STW,'It crawls between the stems.'),
('sil_03','SI4','V',6,['h','W05'],'The hero cups river water in his right hand and drinks, relieved.'+ST,'He kneels, cups water with his right hand and drinks.'),
('sil_04','SI5','V',6,['h','x','W05'],'The hero pulls up a tiny green stem, sniffs it and pulls a disgusted face.'+ST,'He sniffs the stem, grimaces and drops it.'),
('sil_04','SI6','H',8,['C06','W05'],'A sea scorpion glides through murky river water near the bank.'+STW,'It swims past, paddles stroking.'),
('sil_05','SI7','V',8,['h','W05'],'Days pass: the hero sits on the bank, thinner, the sun moving across the sky.'+ST,'Time-lapse light shifts across the sky as he sits still, slumping.'),
('sil_06','SI8','V',6,['h','W05'],'The hero glances at his LEFT wrist watch and gives a tired, proud little smile, then dissolves into cyan pixels.'+ST,'He looks at his watch, smiles faintly and breaks into cyan pixels.'),
# ---------------- 6 DEVONIAN
('dev_01','DE1','H',8,['W06'],'Wide: the first forest of tall Archaeopteris trees over a delta.'+STW,'Slow crane up the trunks.'),
('dev_01','DE2','V',6,['h','W06'],'The hero rezzes in and looks up at the tall trees in wonder.'+ST,'He tilts his head back, looking up, amazed.'),
('dev_02','DE3','H',8,['C02','W06'],'Tiktaalik props itself up on its front fins in a shallow pool, lifting its head.'+STW,'It pushes up on its fins and turns its head.'),
('dev_02','DE4','V',6,['h','C02','W06'],'The hero crouches at the edge of the pool, face to face with the Tiktaalik.'+ST,'He crouches slowly; the fish lifts its head toward him.'),
('dev_03','DE5','H',6,['C02','W06'],'Close on the fish fin pressing into the mud, bones visible under the skin.'+STW,'The fin presses and slips in the mud.'),
('dev_04','DE6','V',6,['h','C02','W06'],'The hero smiles softly at the fish.'+ST,'He smiles; the fish blinks and slides back into the water.'),
('dev_05','DE7','H',8,['C03'],'Dunkleosteus emerges out of murky water toward camera.'+STW,'It glides out of the gloom, jaws opening.'),
('dev_05','DE8','H',6,['C03'],'Close on the armoured head and bony jaw blades snapping.'+STW,'The jaws snap shut.'),
('dev_05','DE9','V',6,['h','W06'],'The hero at the shore edge backs away quickly from the water.'+ST,'He steps back from the water, wide-eyed.'),
('dev_06','DE10','V',6,['h','W06'],'The hero sits under a tree, thin and tired, glances at his LEFT wrist, then dissolves into cyan pixels.'+ST,'He looks at his watch and breaks into cyan pixels.'),
('dev_07','DE11','H',8,['W07'],'Preview: the steaming Carboniferous swamp with giant trees.'+STW,'Slow push-in.'),
# ---------------- 7 CARBONIFEROUS
('carb_01','CB1','V',6,['h','W07'],'The hero rezzes in inside a steaming giant swamp forest and takes a big, delighted breath.'+ST,'He breathes in deeply, eyes widening with delight.'),
('carb_02','CB2','H',8,['W07'],'Wide: towering Lepidodendron trunks, mist and light shafts.'+STW,'Slow crane up through mist.'),
('carb_03','CB3','H',6,['C04','W07'],'Meganeura flies past between giant trees.'+STW,'It flies across frame, wings blurring.'),
('carb_03','CB4','V',6,['h','C04','W07'],'The hero ducks as the giant griffinfly zips over his head.'+ST,'He ducks; the insect zooms over him.'),
('carb_03','CB5','H',6,['C05','W07'],'Arthropleura ripples over a fallen log.'+STW,'It crawls over the log, legs rippling.'),
('carb_04','CB6','V',6,['h','W07'],'The hero finds a large egg clutch under a log and smiles.'+ST,'He lifts a log and smiles at what is underneath.'),
('carb_05','CB7','V',6,['h','W07'],'The hero relaxes against a giant trunk, arms behind his head.'+ST,'He leans back and relaxes, smiling.'),
('carb_06','CB8','H',6,['W07'],'Lightning strikes a tall tree in the distance; a burst of flame.'+STW,'Lightning hits, flames flare up.'),
('carb_07','CB9','H',8,['W07b'],'The firestorm races through the forest toward camera.'+STW,'A wall of flame rushes forward, embers swirl.'),
('carb_07','CB10','V',6,['h','W07b'],'The hero runs through the swamp, the fire glowing behind him; he dissolves into cyan pixels a frame before the flames reach him.'+ST,'He runs toward camera, fire behind, then breaks into cyan pixels.'),
('carb_08','CB11','H',8,['W07'],'Dark charred swamp, smoke clearing, layers of black ash on the water.'+STW,'Slow drift over charred water.'),
# ---------------- 8 PERMIAN
('perm_01','PE1','H',8,['W08'],'Wide: hot red floodplain, Glossopteris trees, braided river.'+STW,'Slow drift; heat shimmer.'),
('perm_01','PE2','V',6,['h','W08'],'The hero rezzes in and wipes his brow in the heat.'+ST,'He wipes his brow with the back of his hand, squinting.'),
('perm_02','PE3','V',6,['h','W08'],'The hero walks along the dry river bed, looking around nervously.'+ST,'He walks carefully, glancing around.'),
('perm_03','PE4','H',8,['C07','W08'],'Inostrancevia stalks along the river bed through heat haze.'+STW,'It walks forward, head low.'),
('perm_03','PE5','H',6,['C07'],'Close on the sabre canines as it opens its jaws wide.'+STW,'Its mouth gapes wide.'),
('perm_04','PE6','V',6,['h','W08'],'The hero kneels to drink at the river with his cupped right hand.'+ST,'He kneels and drinks from his right hand.'),
('perm_04','PE7','V',6,['h','C07','W08'],'A shadow falls over the water; the hero looks up, frozen, and dissolves into cyan pixels.'+ST,'A shadow falls across him, he looks up and breaks into cyan pixels.'),
('perm_05','PE8','H',6,['W09'],'Volcanic eruptions on the horizon at night, a red sky.'+STW,'Lava fountains, ash plumes rise.'),
# ---------------- 9 GREAT DYING aftermath
('dying_01','GD1','H',8,['W09'],'Siberian Traps eruptions: fissures spewing lava across a dark land, huge gas clouds.'+STW,'Lava flows, gas plumes billow.'),
('dying_02','GD2','H',8,['W09'],'A dead sea floor: empty shells, bleached remains, murky water.'+STW,'Slow glide over the lifeless sea floor.'),
('dying_03','GD3','H',8,['W09'],'Wide: the barren cracked plain under harsh white sun.'+STW,'Heat shimmer ripples; dust blows.'),
('dying_03','GD4','V',6,['h','W09'],'The hero rezzes in on cracked ground and shields his face from the blinding sun.'+ST,'He raises his arm against the sun, squinting.'),
('dying_04','GD5','H',6,[],'Macro of tiny conodont teeth fossils on a dark slide under a microscope light, scientific macro.'+STW,'Slow rotation.'),
('dying_04','GD6','V',6,['h','W09'],'The hero walks on the cracked ground, sweat pouring, heat shimmer around him.'+ST,'He trudges, sweating heavily.'),
('dying_05','GD7','H',8,['W09'],'The flat steaming sea with nothing alive, a dead shoreline.'+STW,'Slow push-in; steam rises from still water.'),
('dying_06','GD8','V',6,['h','W09'],'The hero kneels on cracked ground, head bowed, then dissolves into cyan pixels in the heat haze.'+ST,'He kneels, sways and breaks into cyan pixels.'),
('dying_07','GD9','H',8,['W09'],'Rain returning over the barren land, first green shoots of ferns appearing.'+STW,'Rain falls; green shoots sprout.'),
('dying_08','GD10','H',8,[],'Deep space: a dark rocky asteroid tumbling slowly toward a distant blue Earth.'+STW,'The asteroid tumbles slowly; Earth in the distance.'),
# ---------------- 10 JURASSIC
('jur_01','JU1','V',6,['h','W10'],'The hero rezzes in on a fern prairie; ripples appear in a puddle at his feet as the ground trembles.'+ST,'Ripples pulse in the puddle; he looks up.'),
('jur_02','JU2','H',8,['C08','W10'],'A herd of sauropods walking across the prairie.'+STW,'They walk slowly, necks swaying.'),
('jur_02','JU3','V',6,['h','C08','W10'],'Low angle: the hero tiny beside the giant legs of a sauropod passing by.'+ST,'A huge leg steps down beside him; he looks up, awed.'),
('jur_03','JU4','H',8,['W10'],'Golden light over cycads and conifers, warm humid air.'+STW,'Slow push-in.'),
('jur_03','JU5','H',6,[],'Macro of a fossil dinosaur tooth with glossy enamel under lab light, scientific photography.'+STW,'Slow rotation.'),
('jur_04','JU6','H',8,['C09','W10'],'Allosaurus moves through the ferns, sniffing.'+STW,'It walks and lowers its head, sniffing.'),
('jur_04','JU7','V',6,['h','W10'],'The hero crouches hidden in tall ferns, holding his breath.'+ST,'He crouches lower, eyes wide, holding his breath.'),
('jur_05','JU8','V',6,['h','C09','W10'],'A giant foot steps down beside the hiding hero; a twig snaps under his foot; the head turns; he dissolves into cyan pixels.'+ST,'The foot lands, a twig snaps, he breaks into cyan pixels.'),
# ---------------- 11 CRETACEOUS
('cret_01','CR1','V',6,['h','W11'],'The hero rezzes in among blooming magnolias and smells a flower.'+ST,'He leans toward a flower and smiles.'),
('cret_02','CR2','H',8,['C10','W11'],'Triceratops herd grazing beside the river.'+STW,'They graze; one lifts its head.'),
('cret_02','CR3','H',6,['C11','W11'],'Across the river, a T. rex steps out of the trees.'+STW,'It steps forward and turns its head.'),
('cret_03','CR4','H',6,['C11'],'Close on the T. rex head, nostrils flaring, sniffing the air.'+STW,'Nostrils flare, eye turns toward camera.'),
('cret_04','CR5','V',6,['h','W11'],'The hero hides behind a fern, watching across the river.'+ST,'He peeks out, then ducks back.'),
('cret_05','CR6','V',6,['h','W11'],'The hero looks at his LEFT wrist watch, serious.'+ST,'He checks his watch, the light on his face.'),
('cret_06','CR7','H',6,['W12'],'Fade to the quiet dawn valley with the bright point in the sky.'+STW,'Mist moves slowly.'),
# ---------------- 12 ASTEROID DAY
('ast_01','AS1','H',8,['W12'],'Calm dawn over Hell Creek, mist on the river, birds.'+STW,'Slow push-in; mist drifts.'),
('ast_01','AS2','V',6,['h','W12'],'The hero rezzes in on the riverbank at dawn, peaceful.'+ST,'He stretches and looks around.'),
('ast_02','AS3','V',6,['h','W12'],'The hero shades his eyes looking at the bright point of light low in the sky.'+ST,'He lifts his right hand to shade his eyes and squints.'),
('ast_02','AS4','H',8,[],'Space: a 10 km dark rocky asteroid racing toward Earth, the Gulf of Mexico visible below.'+STW,'The asteroid streaks toward the planet.'),
('ast_03','AS5','H',6,[],'Map-like orbital view of North America and the Gulf of Mexico 66 million years ago, shallow seas.'+STW,'Slow push-in toward the Gulf.'),
('ast_04','AS6','V',6,['h','W12'],'The hero shrugs, relaxed, and sits on a log.'+ST,'He shrugs and sits.'),
('ast_05','AS7','H',8,['W12'],'A brilliant white flash on the far horizon lights the whole sky.'+STW,'A white flash floods the sky, then fades.'),
('ast_05','AS8','H',8,[],'Space view: a huge plume of glowing vaporised rock rising from the Gulf of Mexico out of the atmosphere.'+STW,'The plume rises and expands.'),
('ast_06','AS9','V',6,['h','W12'],'The hero stands, puzzled; the animals around freeze.'+ST,'He stands up slowly, puzzled.'),
('ast_07','AS10','H',6,['W12'],'The ground shakes, trees sway violently, water sloshes.'+STW,'Camera shake; trees sway, water splashes.'),
('ast_08','AS11','V',6,['h','W12b'],'The hero looks up, his face lit by streaks of light.'+ST,'He tilts his head up; streaks reflect in his eyes.'),
('ast_09','AS12','H',8,['W12b'],'The sky filled with countless shooting stars.'+STW,'Streaks of light rain across the sky.'),
('ast_09','AS13','V',6,['h','W12b'],'The hero gazing up, awed, mouth open.'+ST,'He watches in awe, eyes glistening.'),
('ast_10','AS14','H',6,['W12b'],'The sky turning from blue to glowing orange.'+STW,'The sky reddens.'),
('ast_11','AS15','H',8,['W12b'],'Leaves curling and smoking in the heat, the forest starting to burn.'+STW,'Leaves curl, smoke rises, flames start.'),
('ast_12','AS16','H',8,['W12b'],'The forest burning under the glowing sky.'+STW,'Flames spread through the trees.'),
('ast_13','AS17','V',6,['h','W12b'],'The hero running toward the river under the burning sky.'+ST,'He runs toward the river.'),
('ast_13','AS18','V',6,['h','W12b'],'Mid-stride he dissolves into cyan pixels; black.'+ST,'He breaks apart into cyan pixels mid-run.'),
('ast_15','AS19','H',8,['W12b'],'A dark world under black skies, dead trees, falling ash.'+STW,'Ash falls slowly; darkness.'),
('ast_16','AS20','H',6,['C13'],'A small bird lands on a charred branch.'+STW,'The bird lands and fluffs its feathers.'),
('ast_17','AS21','H',6,[],'A small furry early mammal peeks out of a burrow in ashy ground, photoreal.'+STW,'It peeks out and sniffs.'),
# ---------------- 13 PALEOGENE
('pal_01','PA1','H',8,['W13'],'Wide: steaming rainforest river.'+STW,'Slow push-in.'),
('pal_01','PA2','V',6,['h','W13'],'The hero rezzes in on the riverbank, sweating in the humid heat, fanning himself.'+ST,'He fans himself with his hand.'),
('pal_02','PA3','H',6,['W13'],'Steam rising from the canopy, heavy humid haze.'+STW,'Steam rises.'),
('pal_03','PA4','H',6,['W13'],'The river surface moves in a long smooth ripple.'+STW,'A long ripple moves across the water.'),
('pal_04','PA5','H',8,['C12','W13'],'Titanoboa coils through the river.'+STW,'The giant snake slides through the water.'),
('pal_05','PA6','H',6,['C12'],'Close on Titanoboa scales and head rising from the water.'+STW,'The head rises, tongue flicks.'),
('pal_06','PA7','V',6,['h','W13'],'The hero eats fruit with his right hand, sitting with his back to the river.'+ST,'He eats, relaxed.'),
('pal_06','PA8','V',6,['h','C12','W13'],'The water bulges behind him; he dissolves into cyan pixels.'+ST,'The water bulges behind him; he breaks into cyan pixels.'),
# ---------------- 14 PLIOCENE / DINKINESH
('lucy_01','LU1','H',8,['W14'],'Wide: Hadar lakeshore, acacias.'+STW,'Slow push-in.'),
('lucy_02','LU2','V',6,['h','W14'],'The hero rezzes in and freezes, looking at something off-screen with wonder.'+ST,'He freezes and stares, wonder dawning.'),
('lucy_03','LU3','V',8,['D','W14'],'Dinkinesh, a small upright australopithecine, looks curiously straight at camera.'+ST,'She tilts her head, blinks, curious.'),
('lucy_03','LU4','V',6,['h','D','W14'],'The hero slowly kneels to her height, hands low and open.'+ST,'He kneels slowly, hands open; she steps closer.'),
('lucy_04','LU5','H',8,['D','W14'],'The australopithecine group foraging by the lake.'+ST,'They forage; one picks up a root.'),
('lucy_05','LU6','H',6,['W14'],'Eyes and spots of a big cat in long grass.'+STW,'The cat moves slowly through the grass.'),
('lucy_05','LU7','H',6,['W14'],'A crocodile slides into the lake.'+STW,'It slips into the water.'),
('lucy_06','LU8','V',6,['h','D','W14'],'The group stand together watching the grass, the hero among them.'+ST,'They watch together, alert.'),
('lucy_07','LU9','V',6,['h','D','W14'],'Night: the group huddled in a tree, the hero sitting below; eyes shine in the grass; he dissolves into cyan pixels.'+ST,'Eyes shine, he breaks into cyan pixels.'),
# ---------------- 15 ICE AGE (Ep 1 world + tribe)
('ice_01','IC1','R',8,[],'Reuse Ep 1 frozen steppe wide clip.',''),
('ice_02','IC2','V',6,['h','t'],'The hero rezzes in at the edge of the Ep 1 camp; the tribe turns to see him.'+ST,'The tribe turn and look; he raises his hand in greeting (open palm).'),
('ice_03','IC3','V',6,['c','t'],'The elder offers him a fur with her right hand; he takes it with his right.'+ST,'She holds out the fur; he takes it with his right hand.'),
('ice_03','IC4','R',6,[],'Reuse Ep 1 fire / hunting clips.',''),
('ice_04','IC5','V',6,['c','t'],'The hero sits by the fire with the tribe, warm and smiling.'+ST,'They laugh together by the fire.'),
('ice_05','IC6','V',6,['c','t'],'Close-up: the hero looks around the circle of faces, moved.'+ST,'He looks from face to face, smiling, eyes shining.'),
('ice_06','IC7','R',8,[],'Reuse Ep 1 camp wide at dusk.',''),
# ---------------- TODAY
('today_01','TO1','V',8,['h'],'The hero rezzes in on the Ep 1 sofa at home, today, his twin beside him on a phone.'+ST,'He blinks and looks around his living room.'),
('today_02','TO2','V',6,['h'],'The hero looks at his LEFT wrist watch on the sofa.'+ST,'He checks his watch and exhales.'),
('today_03','TO3','R',6,[],'Reuse DE3 Tiktaalik clip (callback).',''),
('today_04','TO4','V',6,['h'],'Close on the hero spreading the fingers of his right hand, looking at it.'+ST,'He spreads his fingers slowly, studying his hand.'),
('today_05','TO5','V',6,['h'],'The hero leans back on the sofa and smiles, content.'+ST,'He leans back and smiles.'),
('today_06','TO6','V',6,['h'],'The hero turns to camera with a playful raised eyebrow.'+ST,'He turns to camera and raises an eyebrow.'),
('outro_01','OU1','H',8,[],'Earth from orbit in the far future, continents rearranged, a brighter Sun.'+STW,'Slow orbit.'),
('outro_02','OU2','H',6,[],'A red giant Sun swelling over a scorched Earth.'+STW,'The Sun swells slowly.'),
('outro_03','OU3','G',4,[],'Exit rez, sigil fades (Ep 1 simexit).',''),
('ast_14','AS18b','G',5,[],'Black, stamp ~1 hour, Melosh chip.',''),
('lucy_08','LU10','G',5,[],'Tier board: Pliocene icon into A, S slot glowing empty.',''),
('today_04','TO4b','G',8,[],'Composite: Tiktaalik fin bones overlay aligning with the hand bones (humerus, radius/ulna, wrist).',''),
('dying_02','GD2b','H',8,['W09'],'Bleached dead coral and empty shells on a lifeless reef.'+STW,'Slow glide.'),
('cam_05','CA9b','H',8,['W04'],'Close on the hero-less bare rock, wind and thin air, high-altitude feel, sunlight harsh.'+STW,'Wind blows sand across rock.'),
('pal_05','PA6b','H',8,['C12','W13'],'Titanoboa body sliding past under the surface, coils visible.'+STW,'Coils slide under the water.'),
('ast_15','AS19b','H',8,[],'Earth from orbit wrapped in dark soot, the Sun dimmed.'+STW,'Slow orbit; dark clouds swirl.'),
('jur_03','JU4b','V',8,['h','W10'],'The hero walks through cycads and ferns in warm golden light, looking around happily.'+ST,'He walks, brushing fern fronds with his right hand.'),
('perm_03','PE5b','V',6,['h','C07','W08'],'From behind a Glossopteris tree, the hero watches the Inostrancevia pass in the distance.'+ST,'He peeks around the trunk, holding still.'),
('lucy_03','LU4b','V',8,['h','D','W14'],'Close two-shot: Dinkinesh reaches out and gently touches his hand.'+ST,'She reaches out and touches his hand; he smiles.'),
('dev_05','DE8b','H',8,['C03','W06'],'Dunkleosteus gliding along a shallow river mouth near the delta.'+STW,'It glides past the shallows.'),
]

def norm(S, L):
    """Durations: H3 shots at least 8 s; Veo 8 s when the line is 8 s or longer."""
    out = []
    for x in S:
        x = list(x)
        if x[2] == 'H' and x[3] < 8: x[3] = 8
        if x[2] == 'V' and L.get(x[0], 0) >= 8 and x[3] == 6: x[3] = 8
        out.append(x)
    return out

# ---------------- TRANSITION RULES (Tesh, 30 Nov: "not too abrupt, keep it cinematic")
TRANSITIONS = {
 'within_era': 'Motivated cuts only: on action or eye-line, matched screen direction and camera movement continuing across the cut. '
               'Soft 8–12 frame dissolves between world-only shots. Never two hard cuts closer than 2 s.',
 'era_change': 'Hero derez (cyan pixels, 1 s) -> survival stamp + tier board over a slow 1.5–2 s dissolve to the next world -> sim rez-in of the hero. '
               'Sound bridge: the next era\'s ambience fades in 1–1.5 s before the picture (J-cut); music phrases end on the derez, never mid-bar.',
 'orbit_bridges': 'Where an era hands over via Earth from orbit (Hadean->Archean, Archean->Snowball, Snowball->Cambrian), use a slow push or morph dissolve so the planet changes in one continuous move.',
 'big_moments': 'The asteroid flash, the firestorm and the Dinkinesh look get extra air: 0.5–1 s held frames before and after, no chips, no graphics.',
 'black': 'Fades to black only at the cold-open end, the asteroid pull-out (ast_14) and the outro; never a hard cut to or from black.',
}
