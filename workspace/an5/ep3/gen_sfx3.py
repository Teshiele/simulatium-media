"""Ep 3 ambience and sim SFX (ElevenLabs sound generation). Key read from file, never printed."""
import requests, os, sys
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
FX = {
 'amb_hadean': ('Deep volcanic rumble, hissing steam vents, crackling cooling lava, distant rolling thunder, no voices', 22),
 'amb_archean': ('Calm shallow sea gently lapping on rocks, soft warm wind, very quiet and alien, no birds, no insects, no voices', 22),
 'sim_complete': ('Gentle warm digital power-down: a soft low synth swell, a calm two-note descending chime and an airy shimmer tail that settles into quiet, cinematic, no harsh high frequencies, no beeps', 4),
 # spot effects (Tesh 30 Nov: light sound on visible events)
 'sp_steam_hiss': ('Hot rock hissing, a burst of steam and crackling cooling lava, close, realistic, no music', 3),
 'sp_thunder': ('Distant rolling thunder with a low rumble, realistic nature recording, no music', 5),
 'sp_flare_rumble': ('Deep rising rumble and a soft whoosh as a bright light flares, cinematic, no music', 4),
 'sp_wave_rock': ('A single ocean wave crashing onto rocks with spray and foam draining back, realistic, no music', 4),
 'sp_bubbles': ('Gentle underwater bubbles rising, close, soft, realistic, no music', 4),
 'sp_ice_crack': ('Huge sheet of ice cracking with deep groans and sharp creaks, echoing, realistic, no music', 5),
 'sp_wind_gust': ('A cold wind gust howling past with blowing snow, realistic, no music', 4),
 'sp_eruption': ('Volcanic eruption: a deep boom, lava fountaining and roaring rumble, realistic, no music', 6),
 'sp_splash_dunk': ('Someone dips their head into the sea: a splash then muffled underwater sound, realistic, no music', 3),
 'sp_underwater_swish': ('A large animal gliding past underwater: a soft whooshing water movement, muffled, realistic, no music', 3),
 'sp_jaw_snap': ('A huge armoured fish snapping its bony jaws shut underwater: a heavy crunching clack with a muffled thud, realistic, no music', 2),
 'sp_mud_flop': ('A wet fish fin slapping and sliding in shallow mud, small splashes, close, realistic, no music', 3),
 'sp_dragonfly': ('A very large dragonfly buzzing and whirring past close to the microphone, realistic, no music', 3),
 'sp_millipede': ('Many tiny legs rustling over bark and moss, close, realistic, no music', 3),
 'sp_lightning': ('A close lightning strike: a sharp crack then a deep boom and crackle of fire catching, realistic, no music', 4),
 'sp_fire_whoosh': ('A wall of flame whooshing forward with roaring fire and embers crackling, realistic, no music', 3),
 'sp_growl_low': ('A large reptile-like predator gives a low rumbling growl and hiss with its mouth open, realistic, not a roar, no music', 3),
 'sp_giant_step': ('One enormous footstep landing on soft ground: a deep heavy thud with the ground shuddering, realistic, no music', 3),
 'sp_twig_snap': ('A heavy foot lands with a deep thud and a dry branch snaps, close, realistic, no music', 2),
 'sp_trex_breath': ('A huge animal breathing out through its nostrils: a deep heavy snort, close, realistic, no roar, no music', 3),
 'sp_asteroid_whoosh': ('A massive object streaking through the atmosphere: a deep rising rushing roar, cinematic, no music', 5),
 'sp_impact_boom': ('A very distant gigantic explosion: a deep sub-bass boom rolling across the land, cinematic, no music', 6),
 'sp_quake': ('A powerful earthquake: deep ground rumble, trees creaking and water sloshing, realistic, no music', 7),
 'sp_meteor_hiss': ('Many small meteors streaking down: soft hissing streaks and faint crackles in the sky, cinematic, no music', 6),
 'sp_bird_flutter': ('A small bird lands on a branch with a flutter of wings and one soft chirp, realistic, no music', 3),
 'sp_snake_water': ('A huge snake sliding through river water: slow sloshing and rippling, realistic, no music', 5),
 'sp_water_bulge': ('Water surging and bulging up from below, a heavy slosh and splash, realistic, no music', 3),
 'sp_croc_slip': ('A crocodile slipping into a lake with a low splash and ripples, realistic, no music', 3),
 'sp_grass_rustle': ('A large cat moving slowly through dry tall grass, soft rustling, realistic, no music', 4),
 'sp_campfire': ('A campfire crackling and popping, close, warm, realistic, no music', 6),
 'stamp': ('Deep soft digital impact with a short airy shimmer tail, cinematic interface hit', 2),
 'derez': ('Glassy digital disintegration, shimmering particles dissolving upward, soft whoosh', 2),
 'rez_in': ('Digital materialise, rising shimmering particles assemble into a soft bass thump', 2),
 'amb_snow': ('Howling icy wind over a frozen plain, creaking ice, very cold and empty, no voices', 22),
 'amb_sea': ('Underwater ambience, gentle muffled currents, soft bubbles, distant deep hum, no voices', 22),
 'amb_coast': ('Waves breaking on bare rocky shore, strong wind, no birds, no insects, no voices', 22),
 'amb_devonian': ('Quiet primeval forest by shallow water, soft dripping, gentle wind in branches, no birds, no voices', 22),
 'amb_carb': ('Humid swamp forest, loud buzzing of large insects, dripping water, rich and alive, no birds, no voices', 22),
 'amb_desert': ('Hot dry wind across cracked arid ground, faint dry rustle of plants, heat, no voices', 22),
 'amb_dead': ('Oppressive still heat, very faint hot wind, empty and lifeless, low distant rumble, no voices', 22),
 'amb_jungle_meso': ('Warm Mesozoic forest, distant deep animal calls, rustling ferns, insects, gentle wind, no birds singing, no voices', 22),
 'amb_fire': ('Roaring forest fire, crackling burning trees, wind of flames, falling embers, no voices', 22),
 'amb_rainforest': ('Hot tropical rainforest, frogs and insects, warm rain drips, river flowing, no voices', 22),
 'amb_savanna': ('African savanna at golden hour, light wind in dry grass, distant birds, gentle lake water, no voices', 22),
 'amb_ice_camp': ('Cold wind outside, crackling campfire close by, soft footsteps on snow, no voices, no speech', 22),
 'amb_room': ('Quiet cosy living room at night, gentle rain on the window, soft distant city hum, no voices', 22),
 'board': ('Soft futuristic interface slide with a gentle tick, subtle', 1.5),
}
want = [a for a in sys.argv[1:]] or list(FX)
for k in want:
    f = f'sfx/{k}.mp3'
    if os.path.exists(f): continue
    t, dur = FX[k]
    r = requests.post('https://api.elevenlabs.io/v1/sound-generation', headers=H, json={'text': t, 'duration_seconds': dur, 'prompt_influence': 0.5}, timeout=300)
    if r.status_code != 200: print(k, r.status_code, r.text[:200]); continue
    open(f, 'wb').write(r.content); print(k, 'ok', flush=True)
