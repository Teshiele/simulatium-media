"""Ep 1 Shorts: native 9:16, loop-closed (last shot ends on the first shot's start frame), Isla VO, word-pop captions.
Each shot: (id, model, dur, refs, keyframe prompt, motion prompt, end_frame_of)"""
HERO = ("The exact character from the reference: smooth clean amber-orange bean head with no freckles, orange cowlick tuft, "
        "thick dark-brown eyebrows, glossy brown eyes, four-fingered orange hands, light-blue plaid flannel pyjamas, "
        "dark digital wristwatch with a blank glowing cyan display on his LEFT wrist. Soles of feet never facing camera, no pointing, no thumbs-up.")
GRASS = " Tufts of dry grass poke out of his pyjama collar and cuffs."
CLOAK = " He wears a rough brown hide cloak with fur trim over his light-blue plaid pyjamas."
V = (" Vertical 9:16 cinematic frame from an animated feature film: stylised 3D character in a richly detailed, photoreal Ice Age world, "
     "dramatic natural light, volumetric atmosphere, shallow depth of field, strong subject centred in the frame. No text, no letters, no logos, no watermark.")
VW = (" Vertical 9:16 cinematic nature documentary frame, photoreal, dramatic natural light, volumetric atmosphere, subject centred. "
      "No text, no letters, no logos, no watermark.")
REF = {'h': 10181212, 'x': 10181219, 't': 10187806, 'c': 10190061}

SHORTS = {
 'lion': dict(title="You Have 1 Second to Decide. Don't Run.", shots=[
  ('A1', 'V', 6, '', "Extreme close-up of an enormous Ice Age cave lion's face half-hidden in frosted tall grass, two huge glowing amber eyes staring straight into camera, frost on its whiskers, breath steaming, cold dusk light." + VW,
   "The cave lion's amber eyes stare into camera, pupils narrowing, breath steams, a low rumbling growl. Very slow push-in. No music, no speech.", None),
  ('A2', 'V', 6, '', "Low angle: a colossal maneless cave lion, pale tawny coat, rising slowly out of frosted tall grass, towering in the frame, staring down into camera, snow falling, dusk." + VW,
   "The lion rises slowly from the grass to full height and stares down at the camera, snow falls, a deep growl. No music, no speech.", None),
  ('A3', 'V', 6, 'hx', "Close-up of the hero frozen in terror in a frosted grassland at dusk, eyes wide, trembling, breath fog, one foot shifting back as if about to run, beside a half-eaten bison carcass." + HERO + GRASS + V,
   "He trembles, eyes darting, one foot slides back as if to run, then he stops himself, breathing hard. Wind ambience, no speech, no music.", None),
  ('A4', 'V', 6, 'hx', "The hero standing as tall as he can in the snow, arms raised wide with open palms, chest out, brave and terrified, facing something huge off-screen, dusk light." + HERO + GRASS + V,
   "He raises his open arms wide to look bigger and takes slow careful steps backwards in the snow, never turning away. Wind, distant growl, no speech, no music.", None),
  ('A5', 'H', 6, 'h', "Over-the-shoulder from behind a giant cave lion's head and shoulder in the foreground, out of focus, looking at the small orange hero in blue pyjamas far ahead in the snow with his arms raised wide, tense standoff, dusk." + HERO + V,
   "The lion's head shifts slightly, watching; the small figure backs away slowly with arms raised. Tense, still.", None),
  ('A6', 'V', 6, '', "Medium shot: the cave lion lowers its head and takes one slow stalking step forward through the frosted grass towards camera, eyes locked on camera, dusk." + VW,
   "The lion takes one slow step forward, head low, and the camera pushes in until the frame is filled by its two glowing amber eyes in the grass. Low growl. No music, no speech.", 'A1'),
 ]),
 'wake': dict(title="You Fall Asleep… and Wake Up 20,000 Years Ago", shots=[
  ('B1', 'V', 6, 'hx', "Extreme close-up of the hero's face lying in snow, eyes closed, snowflakes on his eyebrows and cheeks, frost on his tuft, cold blue morning light." + HERO + V,
   "His eyes snap wide open in shock, he gasps, breath fog bursts, snowflakes land on his face. Wind howls. No speech, no music.", None),
  ('B2', 'H', 6, 'h', "Vertical aerial view high above an endless frozen grassland, the tiny lone orange-headed hero in light-blue pyjamas standing in the centre, a herd of woolly mammoths far away, mist, pale sky." + HERO + V,
   "Fast rising aerial pull-back revealing the vast empty steppe around the tiny figure, mist drifting.", None),
  ('B3', 'V', 6, 'hx', "Close-up of the hero's four-fingered orange hands trembling in the cold, fingertips turning pale with frost, the wristwatch on his left wrist glowing blank cyan, breath fog, snow." + HERO + V,
   "He rubs his trembling hands together and blows on them, frost creeping on the fingertips. Wind, no speech, no music.", None),
  ('B4', 'V', 6, 'hx', "Medium shot: a violent gust of icy wind blasts the hero in the open steppe, snow streaming sideways, his tuft flattened, pyjamas whipping, he turns his face away squinting." + HERO + V,
   "A brutal gust hits, snow blasts sideways, he staggers and shields his face. Howling wind, no speech, no music.", None),
  ('B5', 'H', 6, 'h', "Point of view from deep inside tall frosted grass, out-of-focus grass blades framing the shot, in the distance the small orange-headed hero in blue pyjamas, unaware he is being watched, dusk." + V,
   "Very slow creeping push forward through the grass, blades parting, ominous stillness.", None),
  ('B6', 'V', 6, 'hx', "Close-up of the hero in the snowy steppe slowly turning his head over his shoulder, terrified, sensing something behind him, snow falling." + HERO + V,
   "He slowly turns his head, eyes wide with dread, then squeezes his eyes shut and lies back down into the snow, the camera tilting down into an extreme close-up of his face, eyes closed, snow on his eyebrows.", 'B1'),
 ]),
 'ancestor': dict(title="If You Survive Here, You Become Everyone's Ancestor", shots=[
  ('C1', 'V', 6, 'cx', "Close-up of the hero by a crackling campfire at night inside an Ice Age camp, warm firelight on his face, gently holding a small swaddled baby wrapped in fur, looking down tenderly." + HERO + CLOAK + V,
   "He looks down at the baby, then slowly raises his eyes to the camera with quiet wonder. Fire crackles. No speech, no music.", None),
  ('C2', 'H', 8, '', "A long line of human silhouettes walking across a vast landscape at sunset, the figures change from Ice Age hide clothing at the back to medieval to modern clothing at the front, generations marching towards camera, epic." + VW,
   "The procession of generations walks towards camera, clothes changing across the ages, slow dolly back.", None),
  ('C3', 'H', 6, '', "Vertical view of planet Earth at night from orbit, glittering city lights across continents, thin blue atmosphere glow." + VW,
   "Slow drift over the night side of the Earth, city lights twinkling.", None),
  ('C4', 'H', 6, '', "Top-down aerial view of a huge crowded city crosswalk at dusk, thousands of people of every background crossing in all directions, neon reflections on wet asphalt." + VW,
   "Crowds stream across the crossing in every direction, slow overhead push-in.", None),
  ('C5', 'V', 6, 'cx', "Extreme close-up of the hero's face in the dark, lit by the glow of his wristwatch held near his face, the cyan light reflected in his wide awed eyes, embers drifting." + HERO + CLOAK + V,
   "His eyes widen in awe as the cyan light flickers across his face, embers drift past. Subtle fire crackle. No speech, no music.", None),
  ('C6', 'V', 6, 'cx', "Medium shot of the hero sitting by the campfire at night with Ice Age tribe members in soft focus behind him, firelight, looking down at a small swaddled baby in fur in his arms." + HERO + CLOAK + V,
   "The camera slowly pushes in to a close-up of his face as he looks down tenderly at the baby in the firelight. Fire crackles.", 'C1'),
 ]),
 'night': dict(title="Could You Survive Your First Night in the Ice Age?", shots=[
  ('D1', 'V', 6, 'hx', "Close-up of the hero kneeling in the snow at dusk, frantically spinning a wooden stick between his palms against a flat piece of dry wood, effort and desperation on his face, breath fog." + HERO + V,
   "He spins the fire drill frantically between his palms, faster and faster, a faint wisp of smoke rises. No speech, no music, wind ambience.", None),
  ('D2', 'V', 6, 'hx', "Extreme close-up of the wooden fire drill tip on dry wood, a single thin thread of smoke rising and fading, the hero's red blistered orange palms around the stick, blue dusk light." + HERO + V,
   "A thin thread of smoke rises... then fades away to nothing. His hands stop. Silence, wind. No music.", None),
  ('D3', 'V', 6, 'hx', "The hero shivering in the snowy steppe at blue dusk, stuffing handfuls of dry grass inside his pyjama top, his pyjamas lumpy and stuffed, determined." + HERO + V,
   "He stuffs handfuls of dry grass down his pyjama collar and sleeves, shivering, then hugs himself. Wind, no speech, no music.", None),
  ('D4', 'H', 6, 'h', "Night: inside a small snow cave dug into a snowdrift, the hero curled up in a ball inside, faint cold blue moonlight through the entrance, a blizzard raging outside." + HERO + V,
   "The blizzard rages past the entrance, the hero shivers inside, snow drifting in.", None),
  ('D5', 'V', 6, 'hx', "Golden sunrise over the frozen steppe: the hero crawls out of a snow hole, frosted, exhausted but alive, squinting into the warm light." + HERO + V,
   "He crawls out into the sunrise, stands up stiffly, then freezes, staring into the distance. Wind, no speech, no music.", None),
  ('D0', 'H', 6, '', "Wide vertical view of the frozen steppe at sunrise, on the far horizon a single thin column of smoke rising into the pale sky from a hidden camp." + VW,
   "Slow push-in towards the thin column of smoke on the horizon.", None),
 ]),
}
