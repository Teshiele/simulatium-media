"""Ep 3 ambience and sim SFX (ElevenLabs sound generation). Key read from file, never printed."""
import requests, os, sys
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
FX = {
 'amb_hadean': ('Deep volcanic rumble, hissing steam vents, crackling cooling lava, distant rolling thunder, no voices', 22),
 'amb_archean': ('Calm shallow sea gently lapping on rocks, soft warm wind, very quiet and alien, no birds, no insects, no voices', 22),
 'sim_complete': ('Gentle warm digital power-down: a soft low synth swell, a calm two-note descending chime and an airy shimmer tail that settles into quiet, cinematic, no harsh high frequencies, no beeps', 4),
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
