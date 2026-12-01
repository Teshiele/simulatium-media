"""Ep 3 Shorts: native 9:16, Hollywood look, loop-closed (the last shot's Veo end frame = the first shot's keyframe).
shot: (id, model V=Veo 3.1 / H=H3, dur, refs, keyframe prompt, motion prompt, end_frame_of)"""
HERO = ("The exact character from the reference: smooth clean amber-orange bean head with no freckles, a smooth glossy orange cartoon cowlick made of the same skin as his head, "
        "thick dark-brown eyebrows, glossy brown eyes, four-fingered orange hands, bare orange feet, light-blue plaid flannel pyjamas, "
        "dark digital wristwatch with blank glowing cyan display on his LEFT wrist. Soles of feet never facing camera. No pointing.")
V = (" Vertical 9:16 frame from a big-budget animated feature film: a stylised 3D character in a richly detailed photoreal prehistoric world "
     "matching the world reference, dramatic cinematic light, volumetric atmosphere, shallow depth of field, anamorphic lens character, subject centred. "
     "No text, no letters, no logos, no watermark.")
VW = (" Vertical 9:16 frame from an epic Hollywood nature documentary, photoreal, matching the world reference, dramatic cinematic light, volumetric atmosphere, "
      "subject centred. No people, no text, no letters, no logos, no watermark.")
REF = {'h': 10181212, 'x': 10181219, 'W03': 10301523, 'W03b': 10301531, 'W06': 10303179, 'W12': 10301733, 'W12b': 10301820,
       'W13': 10301630, 'C03': 10301573, 'C12': 10301636}
SHORTS = {
 'asteroid': dict(title="You Have One Hour Left. The Dinosaurs Have the Same.", shots=[
  ('S1', 'V', 6, 'hxW12', "Close-up of the hero on a misty riverbank at dawn in Hell Creek, calm, looking toward the far horizon, soft blue dawn light on his face, ferns and conifers behind him." + HERO + V,
   "A blinding white flash from the horizon floods his face with light, he flinches and squints, raising his left forearm to shield his eyes. Wind, birds stop. No speech, no music.", None),
  ('S2', 'H', 6, 'W12', "Vertical: a misty river valley at dawn, Triceratops silhouettes in the foreground mist, and on the far horizon a gigantic glowing column of fire and vaporised rock rising into the sky, the whole sky lit white-gold." + VW,
   "The glowing column rises and spreads over the horizon, light pulses across the valley, the Triceratops lift their heads.", None),
  ('S3', 'H', 6, '', "Vertical view from orbit: thousands of glowing streaks of molten rock re-entering Earth's atmosphere over North America like a storm of meteors, the planet's limb glowing orange, black space above." + VW,
   "Countless fiery streaks rain down into the atmosphere, the glow spreading across the planet.", None),
  ('S4', 'V', 6, 'hxW12b', "The hero standing on the riverbank looking straight up, mouth open in awe and fear, his face lit orange, the sky above him filled with countless fiery shooting streaks." + HERO + V,
   "Fiery streaks pour across the sky, flickering light on his face, he slowly backs away still staring up. Roaring wind. No speech, no music.", None),
  ('S5', 'H', 6, 'W12b', "Vertical: a conifer forest under a blazing orange sky bursting into flames, leaves curling and smoking, small feathered dinosaurs fleeing through the smoke toward camera." + VW,
   "The forest catches fire, flames race up the trunks, small dinosaurs sprint past through smoke and embers.", None),
  ('S6', 'V', 6, 'hxW12b', "The hero running along the riverbank under a burning orange sky, embers flying, forest burning behind him." + HERO + V,
   "He runs, then stops and turns to camera; the fire and orange glow fade into soft blue dawn mist as the camera pushes into a close-up of his calm face looking toward the horizon.", 'S1'),
 ]),
 'snowball': dict(title="It Isn't the Cold That Kills You Here", shots=[
  ('F1', 'V', 6, 'hxW03', "Extreme close-up of the hero's face on an endless ice plain, thick frost on his eyebrows and cowlick, breath fogging, spindrift blowing past, pale low sun." + HERO + V,
   "He shivers violently, teeth chattering, breath fog bursting, spindrift whips across his face. Howling wind. No speech, no music.", None),
  ('F2', 'H', 6, 'W03b', "Vertical view from space: planet Earth completely frozen white from pole to equator, a thin blue atmosphere glow, the Sun rising over the white limb." + VW,
   "Slow orbit over the frozen white planet, sunlight sweeping across the ice.", None),
  ('F3', 'H', 6, 'hW03', "Vertical aerial: an endless white ice plain with pressure ridges to the horizon, a single tiny orange-headed figure in light-blue pyjamas alone in the centre, spindrift streaming, pale sun." + VW.replace('No people, ', ''),
   "Slow rising aerial pull-back revealing the tiny figure alone in the vast frozen emptiness, spindrift streaming.", None),
  ('F4', 'V', 6, 'hxW03', "Medium close-up of the hero on the ice plain suddenly no longer shivering, puzzled, one hand flat on his chest, frost on his eyebrows." + HERO + V,
   "He stops shivering, frowns, touches his chest, takes a shallow breath, then another, eyes widening with confusion. Wind. No speech, no music.", None),
  ('F5', 'V', 6, 'hxW03', "The hero sinking to his knees on the ice, swaying, eyelids heavy, the world around him dimming, frost and blowing snow." + HERO + V,
   "He sways and slowly sinks onto his knees, eyes drooping, the light dims around him. Wind. No speech, no music.", None),
  ('F6', 'V', 6, 'hxW03', "Close-up of the hero on the ice, eyes half closed, frost on his eyebrows, blowing snow, the light dim and cold." + HERO + V,
   "His eyes flutter, then snap open as he shivers hard again, the camera pushes into an extreme close-up of his frosted face, breath fogging, spindrift blowing.", 'F1'),
 ]),
 'dunk': dict(title="Don't Go in the Water. 375 Million Years Ago.", shots=[
  ('D1', 'V', 6, 'hxW06', "The hero crouching at the edge of dark calm water on a Devonian delta shore, reaching his right hand toward the surface, curious, his reflection in the water, tall early trees and mist behind." + HERO + V,
   "He leans closer and dips his fingertips into the water, ripples spread. Gentle water and wind. No speech, no music.", None),
  ('D2', 'H', 6, 'W06', "Vertical: a misty Devonian river delta at dawn, the first forest of tall Archaeopteris trees, glassy dark water, golden light rays." + VW,
   "Slow push-in over the glassy water through the mist.", None),
  ('D3', 'H', 6, 'C03', "Vertical underwater: the huge armoured fish Dunkleosteus rising out of the murky green deep toward the bright surface, heavy bony head plates, shafts of light." + VW,
   "Dunkleosteus glides upward toward the surface and camera, its armoured head looming larger.", None),
  ('D4', 'H', 6, 'C03', "Vertical extreme close-up of Dunkleosteus' armoured head, the bony blade-like jaws opening wide toward camera, murky water, particles." + VW,
   "The jaws gape open fast toward camera and snap shut, water churning.", None),
  ('D5', 'H', 6, 'hC03', "Vertical view from underwater looking up at the bright surface: the small silhouette of a crouching figure at the shore above, and a huge dark armoured fish gliding beneath, almost touching the surface." + VW.replace('No people, ', ''),
   "The enormous shadow glides slowly beneath the surface toward the silhouette above.", None),
  ('D6', 'V', 6, 'hxW06', "The hero scrambling backwards away from the water's edge on the Devonian shore, shocked, a swell bulging on the dark water in front of him." + HERO + V,
   "He scrambles back, the water calms, he catches his breath, then curiously crouches again at the edge and reaches his right hand toward the water.", 'D1'),
 ]),
 'titanoboa': dict(title="That's Not a Log. 59 Million Years Ago.", shots=[
  ('T1', 'V', 6, 'hxW13', "The hero ankle-deep in a muddy brown river in a steaming tropical rainforest, sweating, about to step over a huge dark scaly log lying in the water, heat haze." + HERO + V,
   "He wipes sweat from his brow and lifts one foot to step over the dark log in the water. Insects buzz, water laps. No speech, no music.", None),
  ('T2', 'H', 6, 'W13', "Vertical: a steaming Paleocene rainforest river, giant trees, heavy heat haze and mist, murky brown water, harsh tropical light." + VW,
   "Slow push-in through the hot haze over the river, steam rising from the canopy.", None),
  ('T3', 'H', 6, 'C12W13', "Vertical close shot: what looked like a log in the brown river is a gigantic snake's body, huge scaled coils sliding through the water." + VW,
   "The massive coils slide and ripple through the water, the 'log' moving.", None),
  ('T4', 'H', 6, 'C12', "Vertical close-up: the head of the giant snake Titanoboa rising slowly out of murky river water, cold eye, water streaming off its scales, tongue flicking." + VW,
   "The head rises from the water, tongue flicks, water pours off the scales.", None),
  ('T5', 'H', 6, 'hC12W13', "Vertical top-down aerial: an enormous snake 13 metres long swimming in a winding brown rainforest river in a long S-curve, a tiny orange figure on the muddy bank for scale." + VW.replace('No people, ', ''),
   "The giant snake glides along the river in a long S-curve, slow overhead push-in.", None),
  ('T6', 'V', 6, 'hxW13', "The hero frozen ankle-deep in the muddy river, slowly looking down at the water around his feet, sweat on his brow, eyes wide." + HERO + V,
   "He stares down at the water, a ripple passes his ankles, he swallows, then looks ahead and lifts his foot to step over a dark log in the water.", 'T1'),
 ]),
}
