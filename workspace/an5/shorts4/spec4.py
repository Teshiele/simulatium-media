"""Ep 4 Shorts: native 9:16, Hollywood look, loop-closed (the last shot's Veo end frame = the first shot's keyframe).
shot: (id, model V=Veo 3.1 / H=H3, dur, refs, keyframe prompt, motion prompt, end_frame_of)"""
HERO = ("The exact character from the reference: smooth clean amber-orange bean head with no freckles, a smooth glossy orange cartoon cowlick made of the same skin as his head, never a leaf, "
        "thick dark-brown eyebrows, glossy brown eyes, four-fingered orange hands, light-blue plaid flannel pyjamas, "
        "dark wristwatch with a completely blank glowing cyan screen, no digits, on his LEFT wrist. Soles of feet never facing camera. No pointing.")
V = (" Vertical 9:16 frame from a big-budget animated feature film: a stylised 3D character in a richly detailed photoreal far-future world "
     "matching the world reference, dramatic cinematic light, volumetric atmosphere, shallow depth of field, subject centred. No other people, no text, no letters, no logos, no watermark.")
VW = (" Vertical 9:16 frame from an epic Hollywood documentary, photoreal, matching the world reference, dramatic cinematic light, volumetric atmosphere, subject centred. "
      "No people, no buildings, no text, no letters, no logos, no watermark.")
VS = " Vertical 9:16 photoreal cinematic space image, full-bleed starfield to every edge, no black bars. No text, no logos."
REF = {'h': 10181212, 'x': 10181219, 'W04': 10382651, 'W06': 10382669, 'W07': 10382671, 'W08': 10382673, 'W08b': 10382835, 'W09': 10382655, 'W10': 10383033}
SHORTS = {
 'pangaea': dict(title="Out Here, You Have Hours. 250 Million Years From Now.", chip='+250 Ma', shots=[
  ('P1', 'V', 6, 'h W04', "Close-up of the hero on a scorching red cracked plain under a blinding white sky, sweat beading on his face, squinting, his right hand raised to shade his eyes, heat haze." + HERO + V,
   "Sweat runs down his face, he squints into the glare and pants, heat haze ripples behind him. Hot wind. No speech, no music.", None),
  ('P2', 'H', 6, 'W04', "Vertical view from orbit: one giant reddish supercontinent sprawled across the equator of Earth, deserts and a few green coastal fringes, a huge ocean around it, white swirling storms." + VS,
   "Slow orbit over the supercontinent, cloud bands drifting.", None),
  ('P3', 'H', 6, 'W04', "Vertical: a red cracked plain with a glowing lava fault line across it, and on the horizon a gigantic black storm wall with lightning, white-hot sky." + VW,
   "Lightning flickers in the storm wall, lava glows and bubbles in the fault, heat haze ripples.", None),
  ('P4', 'V', 6, 'h W04', "Medium shot from the waist up: the hero trudging across the red cracked plain, drenched in sweat, wiping his brow with his right forearm, white sky." + HERO + V,
   "He trudges forward, wipes his brow, his shoulders sag in the heat, haze ripples. Hot wind. No speech, no music.", None),
  ('P5', 'H', 6, 'W04', "Vertical: dust devils twisting over a red cracked desert under a white-hot sky, heat shimmer bending the horizon." + VW,
   "Dust devils spin and drift, the horizon wobbles in the heat.", None),
  ('P6', 'V', 6, 'h W04', "The hero from the waist up on the red plain, stopping and turning toward camera, exhausted, sweat on his face, heat haze." + HERO + V,
   "He stops, turns toward camera, raises his right hand to shade his eyes and squints into the glare as the camera pushes into a close-up of his sweating face.", 'P1'),
 ]),
 'oxygen': dict(title="Take a Breath. It's Your Last Good One.", chip='+1 Ga', shots=[
  ('O1', 'V', 6, 'h W06', "Close-up of the hero on a bleached rocky coast under a white-gold sky, eyes closed, taking a deep slow breath, harsh white light, the sea steaming behind him." + HERO + V,
   "He breathes in deeply, chest rising, then exhales slowly, steam drifting behind him. Wind and distant hissing sea. No speech, no music.", None),
  ('O2', 'H', 6, 'W06', "Vertical: a huge blinding white Sun over a steaming calm sea and bleached rocks, white-gold sky." + VW,
   "Steam rises off the sea, heat shimmer, slow push-in toward the Sun's glare.", None),
  ('O3', 'H', 6, 'W06', "Vertical: a dying forest, trees turning brown and grey, leaves falling, a white-gold sky, pale dry ground." + VW,
   "Brown leaves fall and drift, dust blows between the trunks, slow push-in.", None),
  ('O4', 'H', 6, 'W07', "Vertical aerial: thin streaks of green algae on a pale turquoise sea, fading and breaking apart, white-gold light." + VW,
   "The green streaks thin out and drift apart on the water, slow aerial glide.", None),
  ('O5', 'V', 6, 'h W06', "Medium close-up of the hero on the bleached coast, worried, raising his LEFT wrist to look at his glowing watch, gasping, white glare." + HERO + V,
   "He looks at his watch, gasps for air, sways a little, his eyelids grow heavy, the white glare blooms around him. No speech, no music.", None),
  ('O6', 'V', 6, 'h W06', "Close-up of the hero on the bleached coast with his eyes closed in harsh white light, steam drifting behind." + HERO + V,
   "He stands still with eyes closed, then lifts his chin and draws a deep slow breath as the camera eases in to a close-up.", 'O1'),
 ]),
 'family': dict(title="The Last Living Thing on Earth Is Family", chip='+2.8 Ga', shots=[
  ('L1', 'H', 6, 'W08', "Vertical: a scorched, waterless desert planet surface near the pole, cracked salt plains and dark rock under a huge white Sun low on the horizon, heat haze, no water anywhere." + VW,
   "Heat shimmer ripples over the scorched ground, dust drifts, slow push-in.", None),
  ('L2', 'H', 6, 'W08', "Vertical: inside a dark cave deep underground, a single shaft of pale light falling onto a small steaming warm pool that glints with faint green and violet." + VW,
   "Steam drifts through the light shaft, slow push-in toward the glinting pool.", None),
  ('L3', 'H', 6, 'W08b', "Vertical macro: a living microbial film on warm water, glistening green, orange and violet, tiny bubbles rising, glowing." + VW,
   "Tiny bubbles rise, the film glistens and pulses gently, slow macro drift.", None),
  ('L4', 'H', 6, '', "Vertical: a glowing DNA double helix made of soft cyan and amber light twisting slowly through a dark starry space." + VS,
   "The helix rotates slowly, light pulses along it.", None),
  ('L5', 'V', 6, 'h W08', "From the waist up: the hero kneeling beside a small glinting pool in a dark cave, lit by a shaft of pale light, hands low and open, gazing at it with gentle awe, a tear in his eye, feet out of frame." + HERO + V,
   "He gazes at the glinting pool, a soft smile forms, a tear rolls down, steam drifts through the light. No speech, no music.", None),
  ('L6', 'V', 6, 'W08', "Vertical: the cave pool seen from above in a shaft of light, steam rising toward the opening far above." + VW,
   "The camera rises steadily up the light shaft out of the cave and up into the open, revealing the scorched waterless desert under a huge white Sun.", 'L1'),
 ]),
 'redgiant': dict(title="The Sun Isn't a Coin Flip", chip='+7.6 Ga', shots=[
  ('R1', 'V', 6, 'h W10', "The hero seen from behind and slightly to the side, small, on a cracked plain glowing with molten seams, looking up at a colossal swollen red Sun filling most of the sky, his right hand raised to shade his eyes." + HERO + V,
   "He stands looking up as the red Sun churns and bulges, embers drift past, heat haze. Deep rumble. No speech, no music.", None),
  ('R2', 'H', 6, 'W10', "Vertical: a colossal churning red giant Sun with a tiny dark charred Earth silhouetted at its edge, flares arcing." + VS,
   "The red surface churns and flares arc, slow push-in toward the tiny Earth.", None),
  ('R3', 'H', 6, 'W09', "Vertical: two great spiral galaxies, the Milky Way and Andromeda, passing close to each other in deep space, tidal streams of stars between them." + VS,
   "The galaxies glide slowly past each other, star streams stretching.", None),
  ('R4', 'H', 6, 'W10', "Vertical: from the surface of a molten Earth, an enormous red Sun filling half the sky over a glowing landscape of lava and black crust." + VW,
   "The red Sun slowly swells on the horizon, lava glows and flows.", None),
  ('R5', 'H', 6, 'W10', "Vertical: a small charred Earth sinking into the glowing outer layers of a red giant Sun." + VS,
   "The planet sinks into the red glow and vanishes in a bright flare.", None),
  ('R6', 'V', 6, 'h W10', "Close-up of the hero on the glowing molten plain looking up, red light on his face, awe and calm." + HERO + V,
   "He looks up in awe, then turns away from camera toward the huge red Sun as the camera pulls back and rises behind him, revealing him small beneath the colossal red Sun with his right hand raised to shade his eyes.", 'R1'),
 ]),
}
