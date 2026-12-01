# Ep 4 shot list. model: V = Veo 3.1 (hero acting, watch), H = H3 2K (scenery, no hero), G = local graphic, R = reuse an Ep 3 clip.
# refs: h = hero master, x = expressions, SOFA = Ep 3 sofa keyframe, W.. = Ep 4 world master. No other people anywhere (sim rule).
HERO = ("The exact character from the reference: smooth clean amber-orange bean head with no freckles, a smooth glossy orange cartoon cowlick made of the same skin as his head, never a leaf or sprout, nothing green on his head, "
        "thick dark-brown eyebrows, glossy brown eyes, four-fingered orange hands, bare orange feet, light-blue plaid flannel pyjamas, "
        "dark digital wristwatch with blank glowing cyan display on his LEFT wrist. Soles of feet never facing camera. No pointing, never extends a single finger.")
ST = (" Cinematic animated feature film frame: a stylised 3D character in a richly detailed, photoreal far-future world matching the world reference exactly, "
      "anamorphic widescreen composition, dramatic natural light, volumetric atmosphere, shallow depth of field. No other people, no text, no letters, no logos, no watermark.")
STW = (" Cinematic nature documentary frame, photoreal, matching the world reference exactly, anamorphic widescreen composition, dramatic natural light, volumetric atmosphere. "
       "No people, no buildings, no roads, no ruins, no text, no letters, no logos, no watermark.")
SPC = " Photoreal cinematic space imagery, full-bleed starfield reaching the top and bottom edges, no black bars. No text, no letters, no logos, no watermark."
S = [
# ---------------- COLD OPEN (+1 Gyr)
('cold_01','CO1','H',6,['W06'],'Wide: a barren bleached rocky coast under a white-gold hazy sky, a blinding white Sun, the distant sea steaming.'+STW,'Very slow push-in; vapour plumes drift up off the sea, heat shimmer ripples.'),
('cold_01','CO2','V',6,['h','W06'],'Close-up from the chest up: the hero lying on bleached pale rock, eyes closed, harsh white light on his face.'+ST,'His eyes snap open, he squints against the glare, blinking.'),
('cold_02','CO3','V',6,['h','W06'],'Medium shot from the waist up: the hero sitting up on the pale rock, raising his right hand to shade his eyes from the huge white Sun.'+ST,'He sits up and lifts his right hand to shade his eyes, squinting at the sky.'),
('cold_02','CO4','H',6,['W06'],'Low angle over a steaming calm sea, thick plumes of vapour rising into a white-gold sky.'+STW,'Slow drift sideways; steam boils up off the water surface.'),
('cold_03','CO5','V',6,['h','x','W06'],'Close-up: the hero takes a deep breath, his expression turning puzzled, one hand on his chest.'+ST,'He breathes in deeply, pauses, touches his chest with his right hand, frowning.'),
('cold_04','CO6','V',6,['h','W06'],'Medium close: the hero raises his LEFT wrist and stares at the glowing cyan watch display, worried, white glare behind.'+ST,'He lifts his left wrist into frame and stares at it, breathing faster.'),
('cold_05','CO7','H',4,['W04'],'Preview: cracked red desert under a white sky, a lava fissure, a storm wall.'+STW,'Fast push-in; heat shimmer, lightning in the storm.'),
('cold_05','CO8','H',4,['W05'],'Preview: a ring-of-fire eclipse over a dry twisted forest in bronze light.'+STW,'Slow push-in toward the ring in the sky.'),
('cold_05','CO9','H',5,['W10'],'Preview: a colossal red giant Sun with a tiny charred Earth at its edge.'+SPC,'Slow push-in; the red surface churns.'),
('cold_06','CO10','V',6,['h','W06'],'Close-up: the hero sways, eyes half closed, white glare blooming around him.'+ST,'He sways gently, his eyelids droop, the glare blooms brighter.'),
# ---------------- WELCOME
('welcome_01','WE1','G',20,[],'Load-in welcome: wordmark, sigil, rez, beats.',''),
('welcome_02','WE2','H',6,['W03'],'Aerial over an empty green mountain valley with a river, no people anywhere, snowy peaks.'+STW,'Slow aerial glide up the valley.'),
('welcome_02','WE3','H',6,['W02'],'Aerial over an empty salt desert and a new sea pouring into a rift.'+STW,'Slow aerial drift; the waterfall thunders.'),
('welcome_sci','WE4','H',6,['W01'],'Wide: a glacier calving into a grey fjord, empty tundra.'+STW,'Slow push-in; ice crashes into the water.'),
('welcome_03','WE5','G',8,[],'Life meter graphic (tree, animal, fish, microbe) under the corner bug.',''),
('welcome_04','WE6','V',8,['h','SOFA'],'The hero sitting on the sofa in his living room at home, turning to camera with a curious, playful look.'+ST,'He turns toward camera and raises an eyebrow, then glances at his watch.'),
# ---------------- 1 +100,000 YEARS
('ice_01','IC1','H',8,['W01'],'Wide: a northern coastal valley of snow-dusted tundra, a blue-white glacier reaching a grey fjord, snow squalls.'+STW,'Slow push-in; snow squalls sweep across, an iceberg drifts.'),
('ice_01','IC2','V',6,['h','W01'],'The hero standing on snow-dusted tundra from the waist up, looking around at the glacier and fjord, wind tugging his pyjamas.'+ST,'He looks around in wonder, wind ruffling his pyjamas, snowflakes drifting.'),
('ice_02','IC3','H',7,[],'Night sky over dark snowy mountains: a brilliant starfield with a faint green aurora, the stars of the Plough visibly bent out of their familiar shape.'+STW,'Slow tilt up into the stars; the aurora ripples.'),
('ice_03','IC4','H',6,['W01'],'Close on the glacier front, a tall blue ice cliff calving huge chunks into the fjord.'+STW,'A slab of ice breaks off and crashes into the water, spray rising.'),
('ice_03','IC5','H',7,[],'Earth from orbit 100,000 years in the future: white ice sheets spreading south across the northern continents, swirling clouds, blue oceans.'+SPC,'Slow orbit; the white ice cover edges outward.'),
('ice_04','IC6','V',6,['h','W01'],'Close-up: the hero hugging himself, shivering, frost on his eyebrows, breath fogging.'+ST,'He shivers hard, breath fogs, snow settles on his head.'),
('ice_04','IC6b','H',8,[],'Alternate angle from the IC4 keyframe.','Slow aerial pull-back from the glacier front, snow streaming off the ice cliff.'),   # added at QA: line too long for one clip
('ice_05','IC7','H',6,['W01'],'A fierce blizzard sweeping across the snowy tundra toward the glacier.'+STW,'Snow streams sideways in the wind, gusts swirl across the tundra.'),
('ice_05','IC8','V',6,['h','W01'],'Medium close: the hero lifts his LEFT wrist, frost on the glowing watch, shivering.'+ST,'He raises his left wrist and wipes frost from the watch with his right hand.'),
# ---------------- 2 +10 MILLION YEARS
('afar_01','AF1','H',7,['W02'],'Wide: a hot salt desert with black basalt ridges, the sea pouring through a gap in the rock as a huge waterfall into a flooding rift valley.'+STW,'Slow push-in; the waterfall thunders, mist rises, heat haze.'),
('afar_02','AF2','V',6,['h','W02'],'The hero standing on a white salt crust from the waist up, shading his eyes with his right hand, the rift and waterfall behind.'+ST,'He shades his eyes and turns to take in the rift, sweating.'),
('afar_02','AF3','H',7,[],'Aerial view of a long fresh fissure tearing across a hot desert of black basalt and salt, steam venting along the crack.'+STW,'Slow aerial tracking shot along the crack; steam vents puff.'),
('afar_03','AF4','H',7,['W02'],'Close on the sea water pouring over the black rock lip into the rift, huge spray and mist.'+STW,'The water thunders down, spray rolls up, a rainbow in the mist.'),
('afar_03','AF5','H',6,[],'Earth from orbit: the Horn of Africa split from the continent by a new narrow sea, turquoise water between brown deserts.'+SPC,'Slow orbit over East Africa.'),
('afar_04','AF6','H',6,['W02'],'A volcano with a glowing lava lake on the horizon above the salt desert, heat shimmer.'+STW,'Slow push-in; the lava lake bubbles, smoke drifts.'),
('afar_04','AF7','V',6,['h','x','W02'],'Close-up: the hero sweating heavily in the glare, wiping his brow with his right forearm.'+ST,'He wipes sweat from his brow, panting in the heat.'),
('afar_05','AF8','V',6,['h','W02'],'From the waist up: the hero kneeling at the turquoise waterline, cupping sea water in his right hand, feet out of frame.'+ST,'He scoops water in his right hand, looks at it, and lets it run out through his fingers, disappointed.'),
('afar_05','AF8b','H',8,[],'Alternate angle from the AF3 keyframe.','Slow aerial drift along the new shoreline, heat haze shimmering over the salt crust.'),   # added at QA: line too long for one clip
# ---------------- 3 +50 MILLION YEARS
('med_01','ME1','H',7,['W03'],'Aerial: a lush green valley with a braided river beneath a colossal range of snowy peaks.'+STW,'Slow aerial glide up the valley toward the peaks.'),
('med_02','ME2','H',6,[],'Earth from orbit 50 million years in the future: Africa pushed up against Europe with a long new mountain range where the Mediterranean was, the Atlantic wider.'+SPC,'Slow orbit across the new mountain belt.'),
('med_02','ME3','H',6,['W03'],'Close on jagged snowy peaks, a powder avalanche pouring down a ridge.'+STW,'The avalanche cascades down the slope, snow billowing.'),
('med_03','ME4','H',5,[],'Earth from orbit: Australia joined to Southeast Asia, green islands crushed together, clouds.'+SPC,'Slow orbit.'),
('med_04','ME5','V',6,['h','W03'],'The hero standing among wildflowers by the clear river from the waist up, breathing in, smiling with relief.'+ST,'He breathes in the mountain air and smiles, looking around.'),
('med_04','ME5b','H',8,[],'Alternate angle from the ME4 keyframe.','Slow aerial glide down the valley, the river glinting in the sun.'),   # added at QA: line too long for one clip
('med_05','ME6','V',6,['h','W03'],'From the waist up: the hero standing knee-deep in the clear river, trying to catch a fish with both hands, splashing.'+ST,'He lunges and grabs at a fish with both hands, water splashing, then laughs.'),
('med_05','ME7','V',6,['h','W03'],'Night: the hero sleeping curled up under a rock overhang, stars over the peaks, from the chest up, feet hidden.'+ST,'He shifts in his sleep; stars wheel slowly over the peaks.'),
('med_06','ME8','H',6,['W03'],'Golden-hour light sweeping across the valley and peaks, clouds moving.'+STW,'Time-lapse clouds stream over the peaks, light shifts gold.'),
('sub_01','SU1','V',5,['h','W03'],'The hero sitting on a boulder from the waist up at golden hour, turning to camera with a warm playful smile.'+ST,'He turns toward camera, smiles, then glances up at the sky as it brightens.'),
# ---------------- 4 +250 MILLION YEARS
('pan_01','PA1','H',8,['W04'],'Wide: an endless cracked red desert under a white blazing sky, a lava fissure, a black storm wall on the horizon.'+STW,'Slow push-in; heat shimmer warps the horizon, lightning in the storm wall.'),
('pan_02','PA2','H',8,[],'Earth from orbit 250 million years in the future: one giant ring-shaped supercontinent wrapped around the equator around a central inland sea, a vast dry red interior, thin green coasts, swirling storms.'+SPC,'Slow orbit over the supercontinent.'),
('pan_03','PA3','V',6,['h','W04'],'The hero standing on the cracked red ground from the waist up, looking up at a small pale Moon in the white sky, heat haze.'+ST,'He looks up at the Moon, then around at the vast plain, squinting.'),
('pan_03','PA4','H',6,['W04'],'Time-lapse: long shadows sweeping across the cracked red desert as the Sun crosses a white sky.'+STW,'Fast time-lapse; shadows sweep and shrink.'),
('pan_04','PA5','H',6,['W04'],'Close on the volcanic fissure: orange lava glowing, smoke and gas pouring into the sky.'+STW,'Lava bubbles and spurts, smoke billows upward.'),
('pan_04','PA6','H',8,['W04'],'A towering black wall of storm clouds with lightning over the endless red plain.'+STW,'The storm wall churns, lightning flashes, dust lifts.'),
('pan_05','PA7','H',5,['W04'],'Extreme heat shimmer over the horizon, the air rippling like water.'+STW,'The horizon wobbles and bends in the heat.'),
('pan_06','PA8','V',6,['h','x','W04'],'Close-up: the hero drenched in sweat, beads of sweat on his face, eyes squinting, exhausted.'+ST,'Sweat runs down his face, he pants, blinking slowly.'),
('pan_06','PA8b','H',8,[],'Alternate angle from the PA7 keyframe.','Slow push-in; dust devils lift off the cracked ground, heat haze ripples.'),   # added at QA: line too long for one clip
('pan_07','PA9','V',6,['h','W04'],'Medium wide: the hero walking slowly across the red plain, shading his eyes with his right hand, then stopping.'+ST,'He walks slowly, then stops and sways in the heat haze.'),
('pan_08','PA10','H',7,[],'The green coastal edge of a supercontinent: a narrow strip of dense green forest on cliffs above a stormy grey-green sea, warm rain squalls.'+STW,'Slow aerial drift along the coast; waves crash, rain sweeps in.'),
('pan_09','PA11','H',6,[],'Waves breaking on a rocky green coast under heavy rain clouds, lush ferns and trees clinging to the cliffs.'+STW,'Waves crash and recede; rain drifts.'),
# ---------------- 5 +600 MILLION YEARS
('ecl_01','EC1','H',7,['W05'],'Wide: a sparse dry forest of twisted trees on pale dusty ground in harsh bright light.'+STW,'Slow push-in; dust drifts, leaves stir.'),
('ecl_02','EC2','V',6,['h','W05'],'The hero standing among dry twisted trees from the waist up, the light dimming strangely, looking around uneasily.'+ST,'The light dims; he looks around, puzzled, then glances up, shading his eyes with his right hand.'),
('ecl_02','EC3','H',7,['W05'],'The sky: the dark Moon sliding across the Sun until a blazing thin ring of fire remains, bronze sky.'+STW,'The Moon slides into place leaving a glowing ring.'),
('ecl_03','EC4','H',7,[],'Space: Earth and a small distant Moon, the Moon slowly drifting further away, sunlight on both.'+SPC,'Slow pull-back as the Moon drifts away from Earth.'),
('ecl_04','EC5','H',6,['W05'],'Close on the forest floor: hundreds of tiny ring-shaped spots of light dappled through the leaves, bronze light.'+STW,'The dappled rings of light shimmer as leaves move.'),
('ecl_04','EC6','V',6,['h','W05'],'Medium: the hero in bronze eclipse light, shading his eyes with his right hand, looking up in awe, never looking straight at the Sun.'+ST,'He looks up in awe under his shading hand, the bronze light flickering.'),
('ecl_05','EC7','H',6,['W05'],'Close on a dying twisted branch, the last brown leaves falling in a dry wind.'+STW,'Dry leaves detach and fall, dust blows.'),
('ecl_06','EC8','H',6,['W05'],'Wide: the thin forest, many trees dead and bare, dust blowing across cracked ground.'+STW,'Slow drift; dust devils swirl between the trees.'),
('ecl_07','EC9','V',6,['h','W05'],'From the waist up: the hero kneeling, digging in the dry dusty ground with his hands, finding nothing, feet out of frame.'+ST,'He digs with his hands, lifts dust, lets it fall, and sighs.'),
('ecl_07','EC10','H',5,['W05'],'The eclipse ending: the ring of fire breaks, brilliant light bursts back over the forest.'+STW,'The ring breaks into a blinding flare, light floods back.'),
# ---------------- 6 +1 BILLION YEARS
('oxy_01','OX1','H',7,['W06'],'Wide: the bleached rocky coast under the white-gold sky, the sea steaming, the white Sun.'+STW,'Slow push-in; steam rises from the sea.'),
('oxy_02','OX2','H',6,[],'Shallow sea surface with thin streaks of green algae fading and breaking apart in harsh sunlight, seen from just above the water.'+STW,'The green streaks thin out and drift apart.'),
('oxy_02','OX3','H',7,[],'Time-lapse: a forest turning from green to brown to grey under a fierce bright Sun.'+STW,'Fast time-lapse; leaves brown and fall, branches go bare.'),
('oxy_03','OX4','H',8,[],'Earth from orbit 1 billion years in the future: the green of the continents fading to brown and bare rock, hazy white atmosphere.'+SPC,'Slow orbit; the green fades to brown.'),
('oxy_03','OX4b','H',8,[],'Alternate angle from the OX2 keyframe.','Slow drift low over the pale sea, the last green streaks fading.'),   # added at QA: line too long for one clip
('oxy_03','OX4c','H',8,[],'Alternate angle from the OX5 keyframe.','Slow lateral track past bare white trunks, dust drifting.'),   # added at QA: line too long for one clip
('oxy_04','OX5','H',7,[],'A dead grey forest of bare tree skeletons under a white sky, no life anywhere.'+STW,'Very slow push-in through the dead trunks; dust drifts.'),
('oxy_05','OX6','V',6,['h','x','W06'],'From the waist up: the hero on the bleached rocks gasping, swaying, his eyes losing focus, white glare behind.'+ST,'He gasps, sways, and sinks slowly to his knees, eyes drooping.'),
('oxy_05','OX7','V',6,['h','W06'],'Close on the hero\'s LEFT wrist, the watch display flickering cyan.'+ST,'The watch display flickers; his hand trembles.'),
('oxy_06','OX8','H',5,['W07'],'The steaming sea on the horizon, steam towers rising into storm clouds.'+STW,'Steam columns surge upward.'),
# ---------------- 7 +1.5 BILLION YEARS
('sea_01','SE1','H',7,['W07'],'Wide from a cliff: a shrunken steaming sea, exposed salt-crusted seabed, towering steam columns into storm clouds.'+STW,'Slow push-in; steam columns rise, lightning flickers.'),
('sea_01','SE2','V',6,['h','W07'],'The hero standing on the cliff edge from the waist up, a hot wind of steam blasting past him, shielding his face with his right forearm.'+ST,'A blast of hot steam whips past; he turns his face away, shielding it.'),
('sea_02','SE3','H',7,['W07'],'Towering columns of steam rising from the sea into monstrous storm clouds lit by lightning.'+STW,'The columns surge upward, lightning cracks.'),
('sea_02','SE4','H',7,[],'Earth from orbit 1.5 billion years in the future: thick swirling white steam clouds, shrinking dark-blue seas, brown continents.'+SPC,'Slow orbit; the clouds swirl.'),
('sea_03','SE5','H',6,['W07'],'Close on cracked salt-crusted seabed, the last thin film of water steaming away.'+STW,'Time-lapse: the water shrinks and steams off, cracks spread.'),
('sea_04','SE6','V',5,['h','W07'],'Close-up: the hero gasping in the steam, recoiling as a wall of hot vapour rolls toward him.'+ST,'He recoils as the vapour rolls in, squeezing his eyes shut.'),
('sea_04','SE6b','H',8,[],'Alternate angle from the SE5 keyframe.','Slow push-in; steam boils off the last shallow water, cracks spreading.'),   # added at QA: line too long for one clip
# ---------------- 8 +2.8 BILLION YEARS
('last_01','LA1','H',7,[],'Earth from orbit 2.8 billion years in the future: a scorched brown and ochre planet with no oceans and a thin haze, a tiny pale patch at the pole.'+SPC,'Slow orbit toward the pole.'),
('last_01','LA2','H',6,['W08'],'Wide: a dark cave near the pole, a shaft of hot pale light from a crack above, steam drifting.'+STW,'Slow push-in into the cave; steam swirls in the light shaft.'),
('last_02','LA3','V',6,['h','W08'],'The hero standing in the dark cave from the waist up, lit by the pale light shaft, sweating, looking down at something.'+ST,'He looks around the dark cave, then down at the floor, curious.'),
('last_03','LA4','H',7,['W08'],'Slow approach to the small warm pool on the cave floor, its surface covered by an iridescent living film.'+STW,'Slow push-in toward the glinting pool.'),
('last_04','LA5','H',7,['W08b'],'Extreme macro of the living microbial film: glistening cells, green and purple colours, tiny bubbles.'+STW,'Slow macro drift; tiny bubbles rise, the film glistens.'),
('last_05','LA6','R',6,[],'Reuse Ep 3 AR5 stromatolite clip (callback).',''),
('last_05','LA7','H',6,['W08b'],'Macro: microbial cells dividing and glowing faintly in the warm water.'+STW,'The cells pulse and divide slowly.'),
('last_06','LA8','H',5,[],'Extreme close-up of a glowing DNA double helix rotating in dark space, scientific visualisation, cyan and amber light.'+STW,'The double helix rotates slowly.'),
('last_06','LA9','H',4,[],'A great oak tree in a green meadow on a summer day, today.'+STW,'Leaves rustle in a gentle breeze.'),
('last_06','LA10','H',4,[],'A humpback whale breaching out of a blue ocean, today.'+STW,'The whale rises out of the water and crashes back.'),
('last_07','LA11','V',7,['h','W08'],'From the waist up: the hero kneeling beside the glinting pool in the cave, hands low and open, gazing at it with gentle awe, feet out of frame.'+ST,'He leans gently toward the pool, his face softening with emotion.'),
('last_07','LA12','V',6,['h','x','W08'],'Close-up: the hero\'s face, sweat on his skin, eyes glistening with emotion, red-orange glow.'+ST,'He blinks slowly, a tender, emotional expression.'),
('last_08','LA13b','H',8,[],'Alternate angle from the LA4 keyframe.','Slow pull-back from the pool into the darkness of the cave, steam drifting.'),   # added at QA: line too long for one clip
('last_08','LA13','H',5,['W08b'],'Macro: the living film, its glints of light slowly fading.'+STW,'The glints fade one by one into darkness.'),
# ---------------- 9 THE END OF EARTH
('end_01','EN1','H',6,['W09'],'Space: a dead scorched Earth slowly turning, its night side glowing with molten cracks.'+SPC,'Slow orbit around the dead planet.'),
('end_02','EN2','H',7,['W09'],'Space: the Andromeda galaxy looming large behind the dead Earth.'+SPC,'Slow push past the Earth toward Andromeda.'),
('end_02','EN3','H',7,[],'Two great spiral galaxies, the Milky Way and Andromeda, drawing close to each other in deep space, tidal streams of stars.'+SPC,'Slow drift as the galaxies approach.'),
('end_02','EN4','H',6,[],'Two great spiral galaxies passing each other at a distance in deep space, both intact.'+SPC,'The galaxies glide past each other.'),
('end_03','EN5','H',8,['W10'],'Space: the swollen red giant Sun filling the frame, churning surface, a tiny charred Earth at its edge.'+SPC,'Slow push-in; the red surface churns and bulges outward.'),
('end_03','EN6','H',7,[],'From the scorched surface of Earth: an enormous red Sun filling half the sky over a molten glowing landscape.'+STW,'The red Sun slowly swells on the horizon, the ground glows.'),
('end_04','EN7','H',6,['W10'],'Space: the charred Earth drawn into the red giant\'s glowing outer layers and vanishing.'+SPC,'The planet sinks into the red glow and disappears.'),
# ---------------- TODAY
('today_01','TO1','V',7,['h','SOFA'],'The hero on the sofa in his living room at home, today, his twin beside him on a phone, turning to look out of the window.'+ST,'He blinks, looks around the room, then turns to look out of the window.'),
('today_01','TO2','H',6,[],'Through a living-room window: green trees, birds flying, a bright blue sky on a summer day.'+STW,'Leaves sway, birds fly past.'),
('today_02','TO3','G',13,[],'Clock graphic: Earth\'s life as one day (numbers only).',''),
('today_05','TO4','V',6,['h','SOFA'],'The hero leaning back on the sofa and smiling, content.'+ST,'He leans back and smiles.'),
('today_06','TO5','V',6,['h','SOFA'],'The hero turning to camera with a playful raised eyebrow.'+ST,'He turns to camera and raises an eyebrow.'),
('today_06','TO6','H',6,[],'Earth from orbit today: blue oceans, green continents, white clouds, alive.'+SPC,'Slow orbit.'),
# ---------------- OUTRO
('outro_01','OU1','H',6,[],'Earth from space with a sharp, still line between day and night, the day side bleached and the night side frozen, ferocious cloud storms swirling along the line.'+SPC,'Slow push-in; the storms whirl along the day-night line.'),
('outro_02','OU2','G',20,[],'Exit rez, wordmark hold, dissolve, end screen.',''),
]
if __name__ == '__main__':
    gen = [x for x in S if x[2] in 'VH']
    print(len(S), 'shots;', sum(x[2]=='V' for x in S), 'Veo,', sum(x[2]=='H' for x in S), 'H3;', 'H3 s', sum(x[3] for x in S if x[2]=='H'))
