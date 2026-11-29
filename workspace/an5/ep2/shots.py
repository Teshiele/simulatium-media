# Episode 2 "What If You Could Stop Time?" shot list (16:9 full frame).
# model: V=Veo 3.1 (acting), H=H3 2K (camera move over scenery), K=local push-in on the keyframe (frozen stills, free), G=local graphic
# refs: h=hero master 10181212, x=expressions 10181219, l=living room 10181389, t=twin 10250157, o=older hero 10250150,
#       s=stranger 10250151, w=frozen wave 10250446, r=rain street 10250422, b=hummingbird 10250270, k=staircase 10250295, z=lightning 10250454
REF = {'h':10181212,'x':10181219,'l':10181389,'t':10250157,'o':10250150,'s':10250151,'w':10250446,'r':10250422,'b':10250270,'k':10250295,'z':10250454}

HERO = ("The exact character from the reference: smooth clean amber-orange bean head with no freckles, a small smooth glossy orange cowlick "
        "made of the same skin as his head, thick dark-brown eyebrows, glossy brown eyes, four-fingered orange hands, bare orange feet, "
        "light-blue plaid flannel pyjamas, dark digital wristwatch with blank glowing cyan display on his LEFT wrist. Soles of feet never facing camera.")
OLD = (" He is now about ten years older, as in the older-hero reference: grey-flecked eyebrows, soft lines at the eyes, faint grey stubble, "
       "faded frayed pyjamas with a patch on the knee.")
TWIN = (" His identical twin brother, as in the twin reference: same orange bean head and face, charcoal-grey hoodie, dark-grey joggers, no watch.")
STRANGER = (" The woman from the stranger reference: smooth deep teal-blue bean head, dark-navy hair bun, mustard-yellow hooded raincoat, cream jumper, dark trousers, brown ankle boots.")
FROZEN = (" Time is completely stopped: everything except the hero is perfectly motionless, frozen mid-action.")
ST = (" Cinematic animated feature film frame: stylised 3D characters in a richly detailed photoreal world, 16:9 widescreen composition, "
      "dramatic natural light, volumetric atmosphere, shallow depth of field. No text, no letters, no signs, no logos, no watermark.")
STW = (" Cinematic nature documentary frame, photoreal, 16:9 widescreen composition, dramatic light. No text, no letters, no signs, no logos, no watermark.")
STILLM = (" The camera moves slowly; NOTHING in the scene moves at all, every object, drop and particle stays perfectly frozen in place.")
NOSOUND = " No speech, no music."

# (sid, id, model, dur, refs, keyframe prompt, motion prompt)
S = [
# ---- COLD OPEN (cold_01..06)
('cold','C1','V',6,'hlt',"A cosy modern living room at night, rain on the big window, warm lamp light: the hero sits on a grey sofa on the left, his twin sits beside him on the right looking at a phone; a full glass of water stands on the low wooden coffee table near the hero's right hand."+HERO+TWIN+ST,
 "The hero reaches lazily for the glass with his right hand and clumsily knocks it; the glass tips off the edge of the table. His twin keeps looking at his phone. Rain on the window, soft room tone."+NOSOUND),
('cold','C2','V',5,'hx',"Close-up of the hero on the sofa raising his right hand, fingers ready to snap, eyes wide, the tipping glass blurred in the foreground."+HERO+ST,
 "He snaps his fingers sharply with his right hand, eyes wide. A crisp finger snap sound, then sudden total silence."+NOSOUND),
('cold','C3','K',5,'l',"Macro close-up: a drinking glass frozen in mid-air just below the edge of a wooden coffee table, the water curling out of it in a perfect glassy arc, individual droplets hanging motionless, warm lamp light glinting through the water, living room softly out of focus behind."+FROZEN+ST,
 "slow push-in"),
('cold','C4','H',5,'l',"The cosy living room seen wide, time stopped: the wall clock's second hand frozen, rain drops hanging motionless outside the window, the twin frozen mid-scroll on the sofa."+FROZEN+ST,
 "Slow dolly across the room."+STILLM),
('cold','C5','K',4,'',"Through a rain-streaked window at night: a pigeon frozen mid-flight in the air outside above a city street, raindrops hanging still around it, city lights bokeh."+FROZEN+STW,
 "slow push-in"),
('cold','C6','V',5,'hx',"Medium close-up: the hero standing beside the sofa in the frozen living room, he glances at his wristwatch, then looks up with dawning horror, hand going to his throat."+HERO+FROZEN+ST,
 "He glances down at his watch, then looks up with growing alarm and puts a hand to his throat as if he cannot breathe. Silence."+NOSOUND),
('cold','C7','V',5,'hx',"Close-up of the hero's face, eyes narrowing with curiosity and a hint of a knowing smile, cowlick standing upright, frozen living room behind."+HERO+ST,
 "He narrows his eyes thoughtfully, then the corner of his mouth lifts in a small knowing smile. Silence."+NOSOUND),
# ---- WELCOME (sim insert built by simbuild.py on a watch close-up)
('welcome','WL1','V',8,'h',"Extreme close-up of the hero's orange four-fingered left wrist wearing a dark rugged digital wristwatch with a blank glowing cyan display, the frozen living room softly blurred behind, warm lamp light."+ST,
 "Very slow push-in on the glowing watch face, the hand perfectly still. Silence."+NOSOUND),
# ---- CH1 SECOND ONE (sec_01..10)
('sec','S1','K',5,'l',"The frozen living room from the doorway, the glass of water hanging in mid-air over the table, the twin frozen on the sofa, everything still and quiet."+FROZEN+ST,
 "slow push-in"),
('sec','S2','V',6,'hx',"Medium shot: the hero in the living room as the light around him drains to near black, only his face faintly visible, eyes wide, groping forward with open hands."+HERO+ST,
 "The light drains away around him until he is almost in darkness; he blinks and gropes forward with open hands, lost. Silence."+NOSOUND),
('sec','S3','G',4,'',"graphic: black frame, a single cyan sim readout 0.000 pulses","" ),
('sec','S4','H',6,'',"Visualised air: a dense field of tiny glowing air molecules hanging motionless in a dark room like a three-dimensional lattice of frozen dust, cinematic macro."+STW,
 "Camera drifts slowly through the frozen field of particles."+STILLM),
('sec','S5','V',6,'hx',"Close-up of the hero gasping, chest heaving, cheeks puffed, he presses both hands to his chest; tiny glowing air particles hang frozen in front of his mouth."+HERO+ST,
 "He tries to breathe in, chest straining, nothing comes; panic in his eyes, he clutches his chest. Strained silence."+NOSOUND),
('sec','S6','V',6,'hx',"Close-up of the hero holding his breath, cheeks puffed out, glancing at his wristwatch, dim frozen room behind."+HERO+ST,
 "He holds his breath with puffed cheeks and stares at his watch, a bead of sweat runs down. Heartbeat sound."+NOSOUND),
('sec','S7','V',6,'hx',"The hero sinking slowly to his knees beside the sofa, eyes heavy, swaying, dim cold light."+HERO+ST,
 "He sways, eyes fluttering, and slowly sinks to his knees, hands on the floor, feet tucked behind him. Fading heartbeat."+NOSOUND),
('sec','S8','G',5,'',"graphic: the screen glitches and tears into cyan scan-lines, a HUD frame appears","" ),
('sec','S9','V',6,'hx',"Medium shot: the hero kneeling as warm colour floods back into the frozen living room, he gasps in a huge breath, his wristwatch flashing cyan."+HERO+ST,
 "Colour floods back into the room; he gasps a huge breath of air and looks at his flashing watch in astonishment. A deep whoosh of air."+NOSOUND),
('sec','S10','V',8,'hlx',"The hero standing under the glass frozen in mid-air in the living room, cupping the hanging arc of water in his right hand; the water splashes into his palm."+HERO+FROZEN+ST,
 "He gently touches the frozen arc of water with his right hand; the water he touches comes alive and splashes into his palm while the rest stays frozen. Then he lets a single drop fall from his fingertip; it stops dead in mid-air. Tiny water sounds."+NOSOUND),
('sec','S11','K',4,'',"Extreme macro: a single water drop hanging motionless in mid-air just below an orange fingertip, warm light refracting through it."+FROZEN+ST,
 "slow push-in"),
('sec','S12','V',5,'hx',"Close-up of the hero looking at the hanging drop, then glancing uneasily at his wristwatch, a flicker of worry."+HERO+ST,
 "He admires the hanging drop, then his smile fades and he glances uneasily at his watch. Silence."+NOSOUND),
# ---- CH2 MINUTE ONE (min_01..09)
('min','N1','V',6,'hr',"The hero steps out of a front door onto a rainy European cobbled street at dusk, rain frozen in the air like a beaded curtain, warm street lamps."+HERO+FROZEN+ST,
 "He steps out of the doorway into the street and stops, staring in wonder at the rain hanging in the air. Silence."+NOSOUND),
('min','N2','V',8,'hrs',"Medium-wide: the hero walking through the frozen rain on the cobbled street, drops bursting into tiny splashes on his head and shoulders as he passes; pedestrians with umbrellas frozen mid-step; the woman in the mustard raincoat frozen beside him."+HERO+STRANGER+FROZEN+ST,
 "He walks slowly forward through the frozen rain; drops burst softly as they touch him, every other drop and person stays frozen. Soft tiny splash sounds."+NOSOUND),
('min','N3','K',4,'r',"Macro: a puddle splash on wet cobblestones frozen as a perfect crown of water, droplets hanging above it, warm lamp reflections."+FROZEN+STW,
 "slow push-in"),
('min','N4','K',6,'b',"Use the hummingbird reference exactly: hummingbird frozen mid-hover beside a red flower, wings sharp mid-beat, nectar drop hanging."+FROZEN+STW,
 "slow push-in"),
('min','N5','V',6,'hb',"The hero leaning in close to a hummingbird frozen mid-hover beside a red flower in a garden, studying it with delight, hands behind his back."+HERO+FROZEN+ST,
 "He leans in slowly to study the frozen hummingbird, a delighted smile spreading, hands clasped behind his back. Silence."+NOSOUND),
('min','N6','H',8,'w',"Use the frozen-wave reference exactly: colossal teal wave frozen mid-curl over the beach, tiny hero beneath it looking up."+FROZEN+ST,
 "Very slow crane up from the hero to the curling lip of the wave."+STILLM),
('min','N7','V',6,'hwx',"Close-up looking up at the hero's face from low, framed by the giant frozen wave above him, spray hanging like glass beads, awe on his face, cowlick upright."+HERO+FROZEN+ST,
 "He gazes up in awe, slowly reaching up with an open right hand toward a hanging droplet. Silence."+NOSOUND),
('min','N8','G',7,'',"graphic: Sun to Earth, a frozen beam of light hanging in space, cyan readout 8:20","" ),
('min','N9','K',8,'z',"Use the lightning reference exactly: huge branching lightning bolt frozen across the sky above a city skyline, raindrops hanging."+FROZEN+STW,
 "slow push-in"),
# N10 (hero + lightning) dropped: hero+lightning prompts fail on nano_banana_pro (5 attempts). N9 holds longer.
('min','N11','H',6,'',"An airliner frozen in the sky among sunset clouds, seen from slightly below and to the side, its lights on, a cloud wisp frozen around one wing."+FROZEN+STW,
 "Slow orbit around the frozen airliner."+STILLM),
('min','N12','K',4,'',"Through an airliner window: passengers frozen mid-sip and mid-laugh, a coffee pour frozen in mid-air from a pot into a cup."+FROZEN+ST,
 "slow push-in"),
('min','N13','V',5,'hx',"Close-up of the hero's left wrist: his digital watch display ticking, a frozen city behind, he looks at it, then up, frowning, as if noticing something missing."+HERO+ST,
 "He checks his watch, then slowly looks up with a puzzled frown, sensing something is wrong. Silence."+NOSOUND),
# ---- CH3 HOUR ONE (hour_01..08)
('hour','O1','V',6,'hx',"The hero sneaking past a velvet rope into a grand empty museum gallery with frozen visitors, grinning mischievously."+HERO+FROZEN+ST,
 "He steps over the rope with an exaggerated tiptoe and a cheeky grin. Silence."+NOSOUND),
('hour','O2','V',6,'hx',"The hero turning a frozen businessman's hat backwards on a busy frozen city pavement, stifling a laugh."+HERO+FROZEN+ST,
 "He gently turns the frozen man's hat around, then covers his mouth to stifle a laugh. Silence."+NOSOUND),
('hour','O3','H',7,'h',"The hero standing in the middle of a motorway between frozen lorries and cars at dusk, headlights frozen, rain hanging in the air, seen wide from above."+HERO+FROZEN+ST,
 "Slow crane up and back revealing the endless frozen traffic around the tiny figure."+STILLM),
('hour','O4','V',6,'hx',"Close-up: the hero taking out a smartphone and holding it up, its screen lit, excited."+HERO+FROZEN+ST,
 "He pulls out his phone and taps the screen eagerly, waiting. Silence."+NOSOUND),
('hour','O5','K',4,'',"Macro of a smartphone screen showing only a no-signal icon (crossed-out bars) and nothing else, held in an orange four-fingered hand."+ST,
 "slow push-in"),
('hour','O6','H',6,'',"Visualised radio waves: shimmering translucent cyan ripples frozen in the air between city rooftops and a phone mast at dusk, like ripples of glass hanging still."+FROZEN+STW,
 "Slow push between the frozen ripples."+STILLM),
('hour','O7','H',7,'h',"The hero alone on a rooftop at dusk looking out over a huge frozen city with millions of lights, small in the frame, seen from behind."+HERO+FROZEN+ST,
 "Slow pull back from the lonely figure to reveal the vast frozen city."+STILLM),
('hour','O8','V',8,'hrs',"On the frozen rain street, the hero gently takes the right hand of the woman in the mustard raincoat with his right hand; colour returns to her face as she blinks awake, looking around in astonishment."+HERO+STRANGER+FROZEN+ST,
 "He gently takes her hand; she blinks and comes to life, staring around at the frozen rain in astonishment, then at him. The rain around them stays frozen. Soft gasp."+NOSOUND),
('hour','O9','V',6,'hs',"Two-shot: the hero and the woman in the mustard raincoat holding hands in the frozen street, she laughs in wonder, reaching out with her free hand to touch a hanging raindrop."+HERO+STRANGER+FROZEN+ST,
 "She laughs in wonder and touches a hanging raindrop with her free hand; it bursts. They share a delighted look. Soft laughter."+NOSOUND),
('hour','O10','V',6,'hs',"The hero lets go of the woman's hand; she freezes instantly mid-word, mouth open, hand raised, while he stands there."+HERO+STRANGER+FROZEN+ST,
 "He lets go of her hand and she instantly freezes mid-word, completely still. He lowers his hand slowly, his smile fading. Silence."+NOSOUND),
# ---- CH4 DAY ONE (day_01..07)
('day','D1','V',6,'hx',"The hero in a frozen supermarket aisle, picking a red apple from a frozen display with his right hand and biting it."+HERO+FROZEN+ST,
 "He picks the apple with his right hand, takes a bite and chews, looking around the frozen shop. Crunch."+NOSOUND),
('day','D2','K',5,'',"A frozen city market at noon: a baker frozen mid-throw of dough, a delivery van frozen mid-turn, a stream of coffee frozen mid-pour; nothing will ever be cooked or delivered."+FROZEN+STW,
 "slow push-in"),
('day','D3','V',6,'hx',"The hero lying on a park bench under a blazing sun fixed high in the sky, eyes squeezed shut, arm over his face, unable to sleep."+HERO+FROZEN+ST,
 "He tosses on the bench, squints at the unmoving sun, then pulls his arm over his eyes in frustration. Silence."+NOSOUND),
('day','D4','H',6,'',"The sun nailed in place high in a deep blue sky above a frozen city, birds frozen mid-flight, shadows short and sharp, eerie stillness."+FROZEN+STW,
 "Slow tilt down from the unmoving sun to the silent city."+STILLM),
('day','D5','V',6,'hx',"Medium shot: the hero sitting alone on the kerb of an empty frozen street, hugging his knees with his feet flat on the road, staring at nothing, cowlick drooping."+HERO+FROZEN+ST,
 "He sits hugging his knees, rocking very slightly, eyes distant, his cowlick drooping. Silence."+NOSOUND),
('day','D6','G',6,'',"graphic: archival-style illustration of a small isolation cubicle with a reclining figure in goggles and cuffs, 1950s, cyan day counter 1…7","" ),
('day','D7','V',6,'hx',"The hero in a frozen street turning sharply, wide-eyed, as if he saw something move at the edge of his vision; nothing is there."+HERO+FROZEN+ST,
 "He whips his head round, wide-eyed, at a flicker in the corner of his eye; nothing there. He swallows. Silence."+NOSOUND),
('day','D8','H',8,'h',"High aerial shot of a vast frozen city square full of thousands of motionless people, the tiny orange hero the only figure walking among them."+HERO+FROZEN+ST,
 "Slow aerial drift over the frozen crowd, following the one moving figure."+STILLM),
('day','D9','V',6,'hx',"Close-up of the hero looking at his own open right hand, then closing it into a fist, lonely and thoughtful, frozen street behind."+HERO+ST,
 "He opens his hand, looks at it, then slowly closes it into a fist, eyes glistening. Silence."+NOSOUND),
# ---- CH5 YEAR ONE (year_01..10)
('year','Y1','V',8,'hrs',"The hero and the woman in the mustard raincoat walking hand in hand along the frozen rain street, both smiling, talking."+HERO+STRANGER+FROZEN+ST,
 "They walk hand in hand through the frozen rain, chatting and smiling; she gestures with her free open hand as she talks. Soft footsteps."+NOSOUND),
('year','Y2','V',6,'hs',"The hero and the woman laughing together on a bench by a frozen fountain, water arcs hanging in the air, holding hands."+HERO+STRANGER+FROZEN+ST,
 "They laugh together on the bench, still holding hands; she wipes a tear of laughter. Soft laughter."+NOSOUND),
('year','Y3','V',6,'hs',"Close-up: their joined hands, his orange four-fingered hand and her teal four-fingered hand; his fingers slowly open and let go."+STRANGER+ST,
 "His fingers slowly loosen and let go of hers. Silence."+NOSOUND),
('year','Y4','V',6,'hs',"The woman frozen mid-smile on the bench as the hero steps back from her, stricken, hands dropping to his sides."+HERO+STRANGER+FROZEN+ST,
 "He steps back from her frozen smiling figure, his face falling, hands dropping limply to his sides. Silence."+NOSOUND),
('year','Y5','G',6,'',"graphic: two clocks side by side, her body clock advancing +3 weeks, the world clock fixed at 0.000","" ),
('year','Y6','H',7,'h',"The hero walking alone along an endless road through a frozen desert, heat haze frozen in place, dunes, his tiny figure seen from far away."+HERO+FROZEN+ST,
 "Slow tracking shot alongside the distant walking figure."+STILLM),
('year','Y7','H',7,'h',"The hero walking alone through a frozen mountain pass, snow flurries hanging in the air, seen wide."+HERO+FROZEN+ST,
 "Slow push following the small figure through the pass."+STILLM),
('year','Y8','V',6,'hx',"The hero sitting cross-legged in a grand frozen library reading a book, a tall stack of finished books beside him, feet tucked under him."+HERO+FROZEN+ST,
 "He turns a page and adds the finished book to the tall stack beside him. Page turn."+NOSOUND),
('year','Y9','H',6,'',"The same tree-lined frozen street; the leaves on the trees hang in place, a single leaf frozen mid-fall, identical clouds overhead, eerie sameness."+FROZEN+STW,
 "Slow push down the frozen street."+STILLM),
('year','Y10','K',6,'hx',"The hero lying on a rooftop under the unmoving sun, an eye mask made from a folded scarf over his eyes, asleep."+HERO+FROZEN+ST,
 "push-in to the face and umbrella only (crop excludes his feet)"),
('year','Y11','V',6,'hx',"The hero walking briskly down a frozen street greeting frozen people with a friendly open-hand wave, like old neighbours."+HERO+FROZEN+ST,
 "He walks along giving friendly open-hand waves to the frozen people as if they were neighbours. Footsteps."+NOSOUND),
# Y12 (slip on stairs) dropped: every render showed the soles of his feet. Y13 holds longer.
('year','Y13','K',8,'k',"Use the staircase reference exactly: the hero sitting on the wet stone staircase holding his lower leg, sad and tired, frozen pedestrians and pigeons around him."+HERO+FROZEN+ST,
 "slow push-in"),
('year','Y14','H',6,'',"A frozen ambulance on a rain-soaked street at night, its blue lights frozen mid-flash, paramedics frozen mid-step, no letters or markings visible."+FROZEN+STW,
 "Slow dolly past the frozen ambulance."+STILLM),
('year','Y15','V',6,'hkx',"Close-up of the hero on the staircase raising his right hand, fingers ready to snap, hesitating, then lowering it, jaw set."+HERO+FROZEN+ST,
 "He raises his hand to snap, hesitates, then slowly lowers it, choosing to wait. Silence."+NOSOUND),
('year','Y16','V',6,'hx',"The hero limping slowly along a frozen street with a crutch made from a broom, determined, months later."+HERO+FROZEN+ST,
 "He limps forward on the makeshift crutch, determined. Slow uneven footsteps."+NOSOUND),
('year','Y17','V',6,'hx',"Close-up of the hero's left wrist: the watch display flashing, he looks at it and his face changes to dawning realisation."+HERO+ST,
 "He looks at his flashing watch and his expression slowly shifts to realisation. A soft alarm beep."+NOSOUND),
# ---- CH6 THE COST (cost_01..06)
('cost','T1','V',6,'hox',"Close-up of the hero looking at his reflection in a frozen shop window: in the glass he is visibly older, grey in his eyebrows."+HERO+OLD+FROZEN+ST,
 "He touches his face, studying the older reflection, startled. Silence."+NOSOUND),
('cost','T2','G',6,'',"graphic: 4 h × 365 × 50 = 73,000 h = 8.3 years, cyan counters","" ),
('cost','T3','V',8,'hto',"Split frame side by side: on the left the twin in his grey hoodie at fifty looking normal; on the right the hero visibly older with grey in his eyebrows and faded pyjamas; both stand against the same plain backdrop."+TWIN+OLD+ST,
 "Both turn to look at each other; the older hero's face is weary, the twin's surprised. Silence."+NOSOUND),
('cost','T4','V',6,'hox',"The much older hero, years older, sitting alone on a frozen park bench, frozen pigeons around, quiet and weary."+HERO+OLD+FROZEN+ST,
 "He sits quietly, breathing slowly, looking at the frozen pigeons. Silence."+NOSOUND),
('cost','T5','H',6,'o',"The older hero walking slowly away down a long empty frozen boulevard at golden hour, small in frame, seen from behind."+HERO+OLD+FROZEN+ST,
 "Slow pull back from the lonely walking figure."+STILLM),
# ---- CH7 TIME RESTARTS (restart_01..05)
('restart','R1','V',8,'holx',"The older hero walking back into the frozen living room at night, the glass of water still hanging in mid-air over the coffee table, the twin frozen on the sofa with his phone."+HERO+OLD+TWIN+FROZEN+ST,
 "He walks slowly into the room and stops beside the hanging glass, looking at his frozen twin with deep emotion. Silence."+NOSOUND),
('restart','R2','V',5,'hox',"Close-up of the older hero raising his right hand, fingers ready to snap, eyes wet, a small smile."+HERO+OLD+ST,
 "He snaps his fingers with his right hand. Sharp snap, then the room sound rushes back."+NOSOUND),
('restart','R3','V',5,'holx',"The older hero catching the falling glass of water in mid-air with his right hand in the living room, water sloshing, rain sound returning."+HERO+OLD+ST,
 "He catches the falling glass with his right hand just before it hits the floor, a little water sloshes. Rain and room sound rush back."+NOSOUND),
('restart','R4','V',6,'tlx',"Close-up: the twin on the sofa looking up from his phone, then freezing in shock as he stares at his brother."+TWIN+ST,
 "He glances up from his phone casually, then does a slow double take, his eyes widening in shock. Rain on the window."+NOSOUND),
('restart','R5','V',8,'tolx',"Two-shot in the living room: the twin on the sofa staring up at his visibly older brother, who holds the glass of water, a long silent beat."+HERO+OLD+TWIN+ST,
 "They stare at each other in silence; the older hero gives a small sad smile. Rain on the window, a clock ticking."+NOSOUND),
# ---- CH8 THE TWIST (twist_01..05)
('twist','X1','G',6,'',"graphic: two clocks drifting apart; cyan readout","" ),
('twist','X2','H',7,'',"A GPS satellite with golden solar panels orbiting high above a blue Earth, the planet's curve glowing, deep space behind."+STW,
 "Slow orbit following the satellite across the Earth."),
('twist','X3','G',6,'',"graphic: Earth with GPS orbit, +45 µs gravity, −7 µs speed, = +38 µs a day; position drift ~11 km/day","" ),
('twist','X4','H',7,'',"The International Space Station gliding over Earth at night, city lights below, the station's solar arrays glinting."+STW,
 "Slow tracking shot alongside the space station."),
('twist','X5','V',6,'ht',"The hero and his twin standing side by side against a plain backdrop, both looking at their wristwatches, puzzled."+HERO+TWIN+ST,
 "They both look at their watches, then at each other, puzzled. Silence."+NOSOUND),
('twist','X6','G',7,'',"graphic: two atomic clocks 33 cm apart in height, the higher one ticking faster; then the hero silhouette, head clock faster than feet clock","" ),
('twist','X7','V',6,'hlx',"The younger hero back on the sofa at night, looking down at his own feet, then up, with a wondering smile."+HERO+ST,
 "He looks down at his feet, then up into the distance with a slow wondering smile. Rain on the window."+NOSOUND),
# ---- OUTRO (outro_01..02)
('outro','E1','G',5,'',"graphic: exit rez (simexit.py)","" ),
('outro','E2','V',8,'hlx',"The hero on the sofa at night glancing at the window: outside, the rain is falling harder and harder, water starting to stream down the glass, ominous."+HERO+ST,
 "He looks toward the window as the rain grows heavier and heavier, streaming down the glass; he looks worried. Heavy rain building."+NOSOUND),
('outro','E3','H',20,'l',"The rain-lashed window of the living room at night, calm, for the end screen, softly lit."+ST,
 "Very slow push towards the window, rain running down the glass."),
]

if __name__ == '__main__':
    from collections import Counter
    c = Counter(s[2] for s in S); d = sum(s[3] for s in S)
    vs = sum(s[3] for s in S if s[2]=='V'); hs = sum(s[3] for s in S if s[2]=='H')
    nk = sum(1 for s in S if s[2] in 'VHK')
    est = sum(42 if s[3]<=6 else 56 for s in S if s[2]=='V') + 4*hs + 3*nk
    print(len(S), 'shots', dict(c), f'{d}s total', f'V {vs}s, H {hs}s', f'keyframes {nk}', f'est credits {est} (before re-rolls)')

# QA lesson (batch 1): the living-room window gave "HOLLYWOOD" signs and neon lettering. Always add WIN to living-room prompts.
WIN = (" Outside the big window only soft out-of-focus city lights and rain: absolutely no signs, no hillside letters, no neon lettering anywhere.")
# QA lesson (batch 3): "frozen" made the model paint ice and snow (D5, D7, D9, Y11, Y16). Use "time stopped" plus NOICE.
NOICE = (" Time is stopped, but nothing is icy: normal mild dry weather, no snow, no ice, no frost; people look like ordinary people paused mid-action.")
# Soles: seated and cross-legged poses kept showing soles (D3, Y8, Y15). Ask for "feet tucked out of view" or frame waist-up.
# STYLE RULE (Tesh, 29 Nov): everyone except the hero and his twin is a HUMAN in the Ep 1 tribe style
# (stylised 3D feature-animation humans, natural skin tones), in photoreal worlds. Stranger master is now 10259503.
REF['s'] = 10259503
REF['p'] = 10187806   # Ep 1 tribe sheet = style reference for all other people
PEOPLE = (" All other people are HUMANS drawn in the same stylised 3D feature-animation human style as the tribe reference "
          "(realistic human proportions, natural skin tones, expressive animated faces), never bean-heads and never brightly coloured skin.")
STRANGER_H = (" The woman from the stranger reference: an adult human woman with warm light-brown skin, dark curly hair in a loose bun, "
              "mustard-yellow hooded raincoat over a cream jumper, dark trousers, brown ankle boots.")
