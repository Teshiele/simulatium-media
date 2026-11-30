"""Ep 3 sound design (Tesh 30 Nov: louder, engaging, every detail the viewer sees has a sound, home-theatre weight).
Builds build/sfx_bus.wav: a 48 kHz stereo bus of synced effects for every shot, panned with the on-screen motion, plus
synthesised sub-bass hits under the big moments. build3.py mixes it under the narration with light ducking.
Usage: python3 sd3.py gen   (make missing library sounds with ElevenLabs; key read from file, never printed)
       python3 sd3.py       (build the bus)"""
import json, os, subprocess, sys, numpy as np, requests

# ---------------- library: name -> (prompt, seconds). Every prompt: realistic, no music, no voices.
LIB = {
 # hero foley
 'f_step_rock': ('Slow bare footsteps on crunchy cooling volcanic rock with small grit, close', 4),
 'f_step_snow': ('Slow footsteps crunching in deep dry snow, close', 4),
 'f_step_sand': ('Bare footsteps on wet sand and small pebbles by the sea, close', 4),
 'f_step_mud': ('Bare footsteps squelching in soft mud, close', 4),
 'f_step_ferns': ('Footsteps through ferns and leafy undergrowth, leaves brushing, close', 4),
 'f_step_dry': ('Footsteps on dry cracked hot earth and dust, close', 4),
 'f_step_grass': ('Soft footsteps through tall dry savanna grass, close', 4),
 'f_cloth': ('Soft cotton pyjama fabric rustling as someone moves their arms, close and subtle', 3),
 'f_kneel': ('Someone kneeling down onto gravel and wet stones, close', 2),
 'f_drink': ('Cupping water from a stream with one hand and sipping, water trickling through fingers', 3),
 'f_log_lift': ('Lifting a rotten log: damp wood creaks, bark crumbles and earth drops, close', 3),
 'f_fern_brush': ('A hand brushing through large fern fronds, leaves swishing', 3),
 'f_bite_fruit': ('Biting into a crisp juicy fruit and chewing, close', 3),
 'f_fur': ('Thick animal fur cloak handled and passed between hands, soft heavy rustle', 3),
 'f_sit': ('Someone sitting down on a fallen log in a forest, soft thump and leaves', 2),
 'f_wade': ('Someone wading slowly into shallow sea water, water swirling around legs', 4),
 'f_rock_hands': ('Hands slapping onto hot rock then pulling away quickly, grit scraping', 2),
 'f_sofa': ('Someone shifting on a soft fabric sofa cushion, gentle creak', 3),
 # environment details
 'e_lava_bubble': ('Thick lava bubbling and popping, deep and close', 6),
 'e_steam_vent': ('A steam vent hissing and puffing with low rumble, softened, not shrill', 5),
 'e_sea_boil': ('Hot sea water bubbling and boiling with steam, deep gurgles', 6),
 'e_lapping': ('Gentle water lapping on a rocky shore, calm, close', 6),
 'e_shore_waves': ('Medium waves washing onto a rocky beach and draining through pebbles', 6),
 'e_warm_wind': ('A warm soft wind blowing over open land, low and gentle', 6),
 'e_cold_wind': ('Bitter cold howling wind across a frozen plain, low and deep', 6),
 'e_underwater': ('Deep underwater ambience, low muffled currents and soft pressure, no bubbles', 6),
 'e_bubbles_soft': ('Soft underwater bubbles rising slowly, muffled', 5),
 'e_sand_blow': ('Wind blowing sand and grit across bare rock, gusty', 5),
 'e_rain_earth': ('Heavy rain falling on dry cracked earth, drops pattering and puddles forming', 6),
 'e_heat_wind': ('Dry hot wind with dust, a low airy roar, no high whistle', 6),
 'e_ash_wind': ('A dark low wind with ash falling, muffled and ominous', 6),
 'e_trees_creak': ('Large tree trunks creaking and groaning in the wind, deep wood sounds', 5),
 'e_river_flow': ('A wide slow river flowing past, gentle water movement, close', 6),
 'e_jungle_drip': ('Water dripping from leaves in a humid jungle after rain, soft drops', 6),
 'e_ice_groan': ('A deep groaning of thick ice shifting under pressure, low and slow', 6),
 'e_water_flood': ('Sea water surging up through a crack in ice, rushing and gurgling, steam hissing softly', 5),
 'e_mud_bubble': ('Thick mud bubbling slowly in shallow water, deep plops', 5),
 'e_crackle_embers': ('Burnt wood smouldering with soft crackles and settling embers, quiet', 6),
 'e_space_drone': ('A deep low cinematic space drone, slow and vast, no high tones', 8),
 'e_orbit_whoosh': ('A slow deep airy whoosh like a camera gliding past a planet, cinematic, no high tones', 5),
 'e_morning_birds': ('A quiet misty forest morning with a few distant soft birds and water, peaceful', 6),
 'e_crystal_hum': ('A soft low glassy resonance, like a quartz crystal humming, warm, no high ringing', 4),
 # creatures
 'c_trilobite': ('Small hard-shelled creatures scuttling over sand underwater, muffled clicks and silt puffs', 4),
 'c_fin_flap': ('A large underwater creature undulating its flaps, rhythmic muffled water pulses', 4),
 'c_big_swim': ('A huge fish swimming fast underwater towards the listener: a heavy deep surge of water', 3),
 'c_fish_turn': ('A big fish twisting in shallow water: a heavy splash and slosh, droplets falling', 3),
 'c_fish_slide': ('A large fish sliding off mud back into water with a wet slither and splash', 3),
 'c_fish_head': ('A fish lifting its head out of shallow water, water dripping and a small gulp of air', 3),
 'c_centipede': ('A centipede scuttling between tiny plant stems, very soft quick ticking legs, close', 3),
 'c_scorpion_swim': ('A large sea scorpion swimming in a river, paddling strokes muffled underwater', 4),
 'c_beast_steps': ('A heavy clawed animal walking slowly on dry earth, deep padded footsteps', 5),
 'c_beast_breath': ('A large predator breathing slowly with a low rumbling exhale, close, not a roar', 4),
 'c_beast_sniff': ('A large animal sniffing the air in short heavy snorts', 3),
 'c_sauropod_steps': ('Gigantic animals walking far away, slow deep thudding footsteps shaking the ground', 6),
 'c_herd_graze': ('A herd of large herbivores grazing: tearing plants, chewing and low snorts', 6),
 'c_trex_steps': ('A gigantic animal stepping forward through a river bank: two deep heavy footsteps and water', 4),
 'c_bird_chirp': ('One small bird chirping softly twice on a burnt branch', 3),
 'c_rodent': ('A tiny furry animal sniffing and scratching at the edge of a burrow, very close', 3),
 'c_snake_flick': ('A giant snake raising its head out of water with water pouring off, and a soft hiss', 4),
 'c_coils': ('Giant snake coils sliding under water, slow heavy sloshing', 5),
 'c_hominin_steps': ('Light bare footsteps of small people walking through dry grass, soft', 4),
 'c_forage': ('Hands digging a root out of dry soil, soft scraping and earth', 4),
 'c_night_grass': ('Night savanna: something large moving slowly through tall grass, crickets low and distant', 5),
 'c_tribe_laugh': ('A small group of people laughing warmly around a campfire, no words', 4),
 'c_mammoth_far': ('Very distant low rumble of a large herd moving across a cold plain', 6),
 # v3 Hollywood impact layers
 'h_dino_stomp': ('A colossal dinosaur foot slamming into soft earth: massive deep thud, ground crunch, soil and pebbles spraying', 3),
 'h_stomp_far': ('A gigantic distant footstep: deep booming thud rolling across the ground', 3),
 'h_debris': ('Rocks, soil and pebbles raining down after a heavy impact, scattering on the ground', 3),
 'h_quake': ('A massive earthquake: deep violent ground rumble, rock grinding, trees cracking and swaying, debris falling, building to a roar', 9),
 'h_impact': ('A colossal asteroid impact far away: an enormous explosion, a deep earth-shaking boom with a long rolling roar', 8),
 'h_shockwave': ('A huge pressure shockwave racing across the land: a deep roaring whoosh with wind blast and debris', 5),
 'h_riser': ('A deep cinematic tension riser building for six seconds, low rumble swelling, no high pitch', 6),
 'h_whoosh_big': ('A huge deep cinematic whoosh of something massive passing at speed', 3),
 'h_boom_cine': ('A deep cinematic trailer boom hit with a long low tail', 5),
 'h_eruption_big': ('A massive volcanic eruption: violent explosion, lava blasting upward, deep continuous roar and rock bombs landing', 8),
 'h_thunder_close': ('A lightning strike very close: a violent crack and an enormous rolling thunder boom', 6),
 'h_firestorm': ('A raging firestorm: a deep roaring wall of fire, wind rushing, trees exploding in flames', 8),
 'h_tree_crash': ('A huge burning tree splitting and crashing down onto the ground', 4),
 'h_ice_break': ('A gigantic ice sheet splitting apart: a huge deep crack, booming groans and ice chunks collapsing', 6),
 'h_water_surge': ('A massive volume of water surging and erupting upward, heavy deep slosh and spray', 4),
 'h_jaw_crunch': ('Enormous bony jaws slamming shut underwater: a deep crunching impact with a heavy water thud', 2),
 'h_water_slam': ('A huge body slamming into water: a deep heavy splash with a booming low thump', 3),
 'h_roar_low': ('A huge predator exhaling a deep low rumbling growl that you feel in your chest, close, not a movie roar', 4),
 'h_meteor_hits': ('Small meteors crashing into a forest far and near: scattered deep thuds and booms with fiery hisses', 8),
 'h_flash_boom': ('A blinding flash on the horizon followed by a deep sub boom and a low air rush', 5),
 # sci
 'x_glint': ('A soft warm glassy shimmer, gentle and low, no piercing tones', 2),
}

KEY = '/home/claude/bbc/.key'
SR = 48000
os.makedirs('sfx/sd', exist_ok=True)


def gen():
    H = {'xi-api-key': open(KEY).read().strip()}
    for k, (t, d) in LIB.items():
        f = f'sfx/sd/{k}.mp3'
        if os.path.exists(f): continue
        r = requests.post('https://api.elevenlabs.io/v1/sound-generation', headers=H, timeout=300,
                          json={'text': t + ', realistic, high quality, no music, no voices', 'duration_seconds': d, 'prompt_influence': 0.55})
        if r.status_code != 200: print(k, r.status_code, r.text[:200]); continue
        open(f, 'wb').write(r.content); print(k, 'ok', flush=True)


# ---------------- design: shot -> layers (sound, gain dB, when, pan, mode)
# when: seconds after the shot starts | 'm' biggest on-screen change | 'f' sharpest brightening
# pan: number -1..1 | 't' follow the on-screen motion | 'w' wide (as recorded)
# mode: 'one' play once | 'fit' fade out at the shot end | 'loop' fill the shot
S = lambda f: f'sfx/{f}.mp3'
D = lambda f: f'sfx/sd/{f}.mp3'
DESIGN = {
 # cold open (Hadean)
 'CO1': [(D('e_lava_bubble'), -10, 0.0, 'w', 'fit'), (S('sp_thunder'), -12, 2.0, 0.4, 'one')],
 'CO2': [(D('e_steam_vent'), -13, 0.0, 'w', 'fit'), (D('f_cloth'), -14, 0.4, 0.0, 'one')],
 'CO3': [(D('f_rock_hands'), -8, 0.3, 0.0, 'one'), (S('sp_steam_hiss'), -10, 0.4, 't', 'one'), (D('f_kneel'), -12, 1.8, 0.0, 'one')],
 'CO4': [(S('sp_thunder'), -15, 'f', 't', 'one'), (D('e_steam_vent'), -14, 0.0, 'w', 'fit')],
 'CO5': [(D('e_orbit_whoosh'), -12, 0.0, 'w', 'one')],
 'CO6': [(D('f_cloth'), -12, 0.2, 0.0, 'one'), (D('e_steam_vent'), -16, 0.0, 'w', 'fit')],
 'CO7': [(D('e_lapping'), -12, 0.0, 'w', 'fit')],
 'CO8': [(D('c_sauropod_steps'), -12, 0.0, 'w', 'fit')],
 'CO9': [(S('sp_meteor_hiss'), -11, 0.0, 'w', 'fit')],
 'CO10': [(S('sp_flare_rumble'), -7, 0.0, 'w', 'one'), (D('e_steam_vent'), -12, 0.5, 'w', 'fit')],
 # welcome montage
 'WE3': [(D('c_sauropod_steps'), -14, 1.0, 'w', 'fit')],
 'WE2': [(D('e_underwater'), -12, 0.0, 'w', 'fit'), (D('c_trilobite'), -16, 2.0, 't', 'one')],
 'WE5': [(D('f_cloth'), -14, 0.5, 0.0, 'one'), (D('e_steam_vent'), -18, 0.0, 'w', 'fit')],
 # Hadean
 'HA1': [(D('e_steam_vent'), -11, 0.0, 'w', 'fit'), (D('e_sea_boil'), -12, 2.0, 'w', 'fit')],
 'HA2': [(D('e_crystal_hum'), -13, 0.3, 0.0, 'fit')],
 'HA3': [(D('e_sea_boil'), -8, 0.0, 'w', 'fit'), (S('sp_bubbles'), -12, 1.0, 't', 'one')],
 'HA4': [(D('e_steam_vent'), -10, 0.0, 'w', 'fit'), (D('f_cloth'), -12, 0.6, 0.0, 'one')],
 'HA5': [(D('e_orbit_whoosh'), -10, 0.0, 'w', 'one'), (D('e_space_drone'), -14, 0.0, 'w', 'fit')],
 # Archean
 'AR1': [(D('e_shore_waves'), -9, 0.0, 'w', 'fit'), (S('sp_wave_rock'), -10, 1.5, 0.3, 'one')],
 'AR2': [(D('e_warm_wind'), -12, 0.0, 'w', 'fit'), (D('f_step_sand'), -11, 0.3, 't', 'one')],
 'AR3': [(D('e_warm_wind'), -12, 0.0, 'w', 'fit')],
 'AR4': [(D('f_cloth'), -12, 0.5, 0.0, 'one'), (D('e_lapping'), -14, 0.0, 'w', 'fit')],
 'AR5': [(D('e_bubbles_soft'), -9, 0.0, 't', 'fit'), (D('e_lapping'), -14, 0.0, 'w', 'fit')],
 'AR6': [(D('e_lapping'), -10, 0.0, 'w', 'fit'), (D('f_kneel'), -12, 0.6, 0.0, 'one')],
 'AR7': [(D('f_cloth'), -12, 0.6, 0.0, 'one'), (D('e_shore_waves'), -14, 0.0, 'w', 'fit')],
 'AR8': [(D('e_warm_wind'), -13, 0.0, 'w', 'fit'), (D('e_lapping'), -15, 0.0, 'w', 'fit')],
 'AR9': [(D('e_warm_wind'), -14, 0.0, 'w', 'fit')],
 'AR10': [(D('e_lapping'), -15, 0.0, 'w', 'fit')],
 'AR11': [(D('e_bubbles_soft'), -8, 0.0, 't', 'fit'), (D('e_underwater'), -12, 0.0, 'w', 'fit')],
 'AR12': [(S('sp_ice_crack'), -12, 1.5, 'w', 'one'), (D('e_orbit_whoosh'), -11, 0.0, 'w', 'one')],
 # Snowball
 'SN1': [(D('e_orbit_whoosh'), -11, 0.0, 'w', 'one'), (D('e_space_drone'), -15, 0.0, 'w', 'fit')],
 'SN2': [(S('sp_wind_gust'), -8, 0.0, 'w', 'one'), (D('f_step_snow'), -12, 0.6, 0.0, 'one')],
 'SN3': [(D('e_cold_wind'), -10, 0.0, 'w', 'fit')],
 'SN4': [(S('sp_ice_crack'), -8, 0.8, 0.0, 'one'), (D('e_ice_groan'), -10, 0.0, 'w', 'fit')],
 'SN5': [(D('e_cold_wind'), -11, 0.0, 'w', 'fit'), (D('f_cloth'), -12, 0.3, 0.0, 'one')],
 'SN6': [(D('f_cloth'), -12, 0.2, 0.0, 'one')],
 'SN7': [(D('f_kneel'), -9, 0.4, 0.0, 'one'), (D('f_step_snow'), -13, 0.2, 0.0, 'one'), (D('e_cold_wind'), -12, 0.0, 'w', 'fit')],
 'SN8': [(D('e_cold_wind'), -10, 0.0, 'w', 'fit')],
 'SN9': [(D('e_cold_wind'), -14, 0.0, 'w', 'fit')],
 'SN10': [(S('sp_eruption'), -7, 0.3, 0.0, 'one'), (D('e_ice_groan'), -12, 0.0, 'w', 'fit')],
 'SN11': [(S('sp_ice_crack'), -7, 0.3, 'w', 'one'), (D('e_water_flood'), -8, 0.8, 't', 'fit')],
 'SN12': [(D('e_underwater'), -11, 0.0, 'w', 'fit'), (D('e_bubbles_soft'), -14, 1.0, 'w', 'one')],
 # Cambrian
 'CA1': [(D('e_sand_blow'), -9, 0.0, 'w', 'fit'), (D('e_shore_waves'), -12, 0.0, 'w', 'fit')],
 'CA2': [(D('e_sand_blow'), -11, 0.0, 'w', 'fit'), (D('f_step_sand'), -11, 0.5, 0.0, 'one')],
 'CA3': [(D('f_wade'), -8, 0.0, 0.0, 'one'), (S('sp_splash_dunk'), -7, 'm', 0.0, 'one')],
 'CA4': [(D('e_underwater'), -9, 0.0, 'w', 'fit'), (D('c_trilobite'), -13, 1.5, 't', 'one')],
 'CA5': [(D('c_trilobite'), -8, 0.3, 't', 'fit'), (D('e_underwater'), -12, 0.0, 'w', 'fit')],
 'CA6': [(D('c_fin_flap'), -8, 0.5, 't', 'fit'), (S('sp_underwater_swish'), -9, 'm', 't', 'one'), (D('e_underwater'), -12, 0.0, 'w', 'fit')],
 'CA7': [(D('c_fin_flap'), -7, 0.2, 't', 'fit'), (D('e_underwater'), -12, 0.0, 'w', 'fit')],
 'CA8': [(S('sp_underwater_swish'), -7, 'm', 't', 'one'), (D('c_fin_flap'), -10, 0.3, 't', 'fit')],
 'CA9': [(D('e_shore_waves'), -11, 0.0, 'w', 'fit'), (D('f_cloth'), -13, 0.5, 0.0, 'one')],
 'CA10': [(S('sp_wave_rock'), -9, 0.8, 'w', 'one'), (D('e_shore_waves'), -12, 0.0, 'w', 'fit')],
 'CA9b': [(D('e_sand_blow'), -9, 0.0, 'w', 'fit')],
 'CA11': [(D('e_sand_blow'), -13, 0.0, 'w', 'fit')],
 'CA12': [(D('e_shore_waves'), -11, 0.0, 'w', 'fit'), (S('sp_wave_rock'), -10, 'm', 'w', 'one')],
 # Silurian
 'SI1': [(D('e_warm_wind'), -14, 0.0, 'w', 'fit'), (D('f_cloth'), -13, 0.4, 0.0, 'one')],
 'SI2': [(D('e_warm_wind'), -14, 0.0, 'w', 'fit')],
 'SI3': [(D('c_centipede'), -8, 0.4, 't', 'fit')],
 'SI4': [(D('f_kneel'), -11, 0.3, 0.0, 'one'), (D('f_drink'), -8, 1.4, 0.0, 'one'), (D('e_river_flow'), -13, 0.0, 'w', 'fit')],
 'SI5': [(D('f_cloth'), -13, 0.3, 0.0, 'one'), (D('e_warm_wind'), -15, 0.0, 'w', 'fit')],
 'SI6': [(D('c_scorpion_swim'), -7, 0.3, 't', 'fit'), (D('e_underwater'), -12, 0.0, 'w', 'fit')],
 'SI7': [(D('e_warm_wind'), -13, 0.0, 'w', 'fit')],
 'SI8': [(D('e_river_flow'), -15, 0.0, 'w', 'fit')],
 # Devonian
 'DE1': [(D('e_trees_creak'), -10, 0.0, 'w', 'fit'), (D('e_jungle_drip'), -14, 0.0, 'w', 'fit')],
 'DE2': [(D('e_trees_creak'), -12, 0.0, 'w', 'fit'), (D('f_cloth'), -13, 0.3, 0.0, 'one')],
 'DE3': [(D('c_fish_turn'), -6, 'm', 't', 'one'), (S('sp_mud_flop'), -9, 0.6, 't', 'one'), (D('e_mud_bubble'), -13, 0.0, 'w', 'fit')],
 'DE4': [(D('f_kneel'), -11, 0.3, -0.2, 'one'), (D('c_fish_head'), -7, 'm', 't', 'one'), (D('e_mud_bubble'), -14, 0.0, 'w', 'fit')],
 'DE5': [(S('sp_mud_flop'), -6, 0.3, 't', 'one'), (D('f_step_mud'), -10, 1.5, 't', 'one')],
 'DE6': [(D('c_fish_slide'), -13, 'm', 't', 'one'), (D('e_lapping'), -16, 0.0, 'w', 'fit')],
 'DE7': [(D('c_big_swim'), -6, 0.2, 't', 'one'), (D('e_underwater'), -10, 0.0, 'w', 'fit')],
 'DE8': [(S('sp_jaw_snap'), -4, 'm', 0.0, 'one'), (D('c_big_swim'), -8, 0.0, 't', 'one')],
 'DE9': [(D('f_step_mud'), -9, 0.3, 0.0, 'one'), (D('e_lapping'), -11, 0.0, 'w', 'fit')],
 'DE8b': [(D('c_big_swim'), -8, 0.3, 't', 'one'), (D('e_lapping'), -12, 0.0, 'w', 'fit')],
 'DE10': [(D('e_lapping'), -14, 0.0, 'w', 'fit')],
 'DE11': [(D('e_trees_creak'), -11, 0.0, 'w', 'fit')],
 # Carboniferous
 'CB1': [(D('e_jungle_drip'), -12, 0.0, 'w', 'fit'), (D('f_cloth'), -13, 0.3, 0.0, 'one')],
 'CB2': [(D('e_jungle_drip'), -11, 0.0, 'w', 'fit'), (S('sp_dragonfly'), -12, 2.5, 't', 'one')],
 'CB3': [(S('sp_dragonfly'), -6, 0.0, 't', 'one')],
 'CB4': [(S('sp_dragonfly'), -5, 0.4, 't', 'one'), (D('f_cloth'), -11, 0.3, 0.0, 'one')],
 'CB5': [(S('sp_millipede'), -7, 0.2, 't', 'fit')],
 'CB6': [(D('f_log_lift'), -7, 0.6, 0.0, 'one'), (D('c_centipede'), -12, 2.0, 0.0, 'one')],
 'CB7': [(D('f_sit'), -10, 0.2, 0.0, 'one'), (D('e_jungle_drip'), -13, 0.0, 'w', 'fit')],
 'CB8': [(S('sp_lightning'), -9, 0.45, 't', 'one'), (S('sp_fire_whoosh'), -10, 1.5, 't', 'one')],
 'CB9': [(S('sp_fire_whoosh'), -5, 0.0, 'w', 'one')],
 'CB10': [(D('f_step_ferns'), -9, 0.0, 0.0, 'one')],
 'CB11': [(D('e_crackle_embers'), -9, 0.0, 'w', 'fit')],
 # Permian
 'PE1': [(D('e_heat_wind'), -15, 0.0, 'w', 'fit')],
 'PE2': [(D('f_cloth'), -12, 0.3, 0.0, 'one'), (D('e_heat_wind'), -13, 0.0, 'w', 'fit')],
 'PE3': [(D('f_step_dry'), -9, 0.3, 't', 'fit'), (D('e_heat_wind'), -14, 0.0, 'w', 'fit')],
 'PE4': [(D('c_beast_steps'), -6, 0.2, 't', 'fit'), (D('c_beast_breath'), -11, 1.5, 't', 'one')],
 'PE5': [(S('sp_growl_low'), -5, 0.2, 0.0, 'one'), (D('c_beast_breath'), -10, 2.5, 0.0, 'one')],
 'PE5b': [(D('c_beast_sniff'), -9, 0.8, 0.5, 'one'), (D('e_heat_wind'), -14, 0.0, 'w', 'fit')],
 'PE6': [(D('f_drink'), -8, 0.5, 0.0, 'one'), (D('e_river_flow'), -13, 0.0, 'w', 'fit')],
 'PE7': [(D('c_beast_breath'), -6, 0.0, 0.0, 'one')],
 'PE8': [(S('sp_eruption'), -5, 0.2, 'w', 'one'), (D('e_lava_bubble'), -9, 0.5, 'w', 'fit')],
 # Great Dying
 'GD1': [(D('e_lava_bubble'), -8, 0.0, 'w', 'fit'), (S('sp_eruption'), -10, 0.5, 'w', 'one')],
 'GD2': [(D('e_underwater'), -11, 0.0, 'w', 'fit')],
 'GD2b': [(D('e_underwater'), -12, 0.0, 'w', 'fit')],
 'GD3': [(D('e_heat_wind'), -15, 0.0, 'w', 'fit')],
 'GD4': [(D('f_cloth'), -11, 0.2, 0.0, 'one'), (D('e_heat_wind'), -12, 0.0, 'w', 'fit')],
 'GD5': [(D('e_crystal_hum'), -16, 0.0, 0.0, 'fit')],
 'GD6': [(D('f_step_dry'), -9, 0.2, 't', 'fit'), (D('e_heat_wind'), -12, 0.0, 'w', 'fit')],
 'GD7': [(D('e_steam_vent'), -13, 0.0, 'w', 'fit'), (D('e_heat_wind'), -14, 0.0, 'w', 'fit')],
 'GD8': [(D('f_kneel'), -9, 0.3, 0.0, 'one')],
 'GD9': [(D('e_rain_earth'), -7, 0.0, 'w', 'fit')],
 'GD10': [(D('e_space_drone'), -9, 0.0, 'w', 'fit'), (D('e_orbit_whoosh'), -11, 3.0, 't', 'one')],
 # Jurassic
 'JU1': [(D('c_sauropod_steps'), -8, 0.0, 'w', 'fit'), (D('e_lapping'), -15, 0.0, 'w', 'fit')],
 'JU2': [(D('c_sauropod_steps'), -6, 0.0, 'w', 'fit')],
 'JU3': [(S('sp_giant_step'), -3, 'm', 0.2, 'one')],
 'JU4': [(D('c_sauropod_steps'), -12, 0.0, 'w', 'fit'), (D('e_warm_wind'), -14, 0.0, 'w', 'fit')],
 'JU5': [(D('e_warm_wind'), -13, 0.0, 'w', 'fit')],
 'JU4b': [(D('f_fern_brush'), -8, 0.3, 0.0, 'one'), (D('f_step_ferns'), -11, 0.0, 0.0, 'fit')],
 'JU6': [(D('c_beast_steps'), -7, 0.0, 't', 'fit'), (D('c_beast_sniff'), -7, 'm', 't', 'one')],
 'JU7': [(D('c_beast_breath'), -9, 0.5, 0.3, 'one')],
 'JU8': [(S('sp_twig_snap'), -4, 'm', 0.0, 'one'), (S('sp_giant_step'), -6, 'm', 0.0, 'one')],
 # Cretaceous
 'CR1': [(D('e_morning_birds'), -12, 0.0, 'w', 'fit'), (D('f_cloth'), -13, 0.6, 0.0, 'one')],
 'CR2': [(D('c_herd_graze'), -7, 0.0, 'w', 'fit'), (D('e_river_flow'), -13, 0.0, 'w', 'fit')],
 'CR3': [(D('c_trex_steps'), -5, 0.2, 't', 'one'), (D('e_river_flow'), -13, 0.0, 'w', 'fit')],
 'CR4': [(S('sp_trex_breath'), -4, 0.8, 0.0, 'one'), (D('c_beast_sniff'), -9, 2.6, 0.0, 'one')],
 'CR5': [(D('f_cloth'), -11, 0.3, 0.0, 'one'), (D('f_fern_brush'), -11, 1.2, 0.0, 'one')],
 'CR6': [(D('f_cloth'), -13, 0.3, 0.0, 'one'), (D('e_morning_birds'), -15, 0.0, 'w', 'fit')],
 'CR7': [(D('e_morning_birds'), -12, 0.0, 'w', 'fit')],
 # asteroid
 'AS1': [(D('e_morning_birds'), -11, 0.0, 'w', 'fit')],
 'AS2': [(D('f_cloth'), -12, 0.3, 0.0, 'one'), (D('e_morning_birds'), -14, 0.0, 'w', 'fit')],
 'AS3': [(D('f_cloth'), -13, 0.3, 0.0, 'one'), (D('e_morning_birds'), -15, 0.0, 'w', 'fit')],
 'AS4': [(S('sp_asteroid_whoosh'), -5, 0.0, 't', 'one'), (D('e_space_drone'), -12, 0.0, 'w', 'fit')],
 'AS5': [(D('e_orbit_whoosh'), -10, 0.0, 'w', 'one')],
 'AS6': [(D('f_sit'), -9, 0.3, 0.0, 'one')],
 'AS7': [(S('sp_impact_boom'), -3, 'f', 0.0, 'one')],
 'AS8': [(S('sp_flare_rumble'), -7, 0.3, 'w', 'one'), (S('sp_eruption'), -11, 1.0, 'w', 'one')],
 'AS9': [(D('f_cloth'), -12, 0.3, 0.0, 'one')],
 'AS10': [(S('sp_quake'), -3, 0.0, 'w', 'one'), (D('e_trees_creak'), -8, 0.5, 'w', 'fit')],
 'AS11': [(S('sp_meteor_hiss'), -9, 0.0, 'w', 'fit')],
 'AS12': [(S('sp_meteor_hiss'), -6, 0.0, 'w', 'fit')],
 'AS13': [(S('sp_meteor_hiss'), -10, 0.0, 'w', 'fit')],
 'AS14': [(S('sp_meteor_hiss'), -8, 0.0, 'w', 'fit')],
 'AS15': [(S('sp_fire_whoosh'), -9, 2.0, 'w', 'one'), (D('e_crackle_embers'), -10, 0.0, 'w', 'fit')],
 'AS16': [(S('sp_fire_whoosh'), -7, 0.5, 'w', 'one'), (S('sp_impact_boom'), -12, 3.0, 'w', 'one')],
 'AS17': [(D('f_step_ferns'), -7, 0.0, 't', 'fit')],
 'AS19': [(D('e_ash_wind'), -8, 0.0, 'w', 'fit')],
 'AS19b': [(D('e_ash_wind'), -10, 0.0, 'w', 'fit'), (D('e_orbit_whoosh'), -12, 0.0, 'w', 'one')],
 'AS20': [(S('sp_bird_flutter'), -7, 0.3, 't', 'one'), (D('c_bird_chirp'), -9, 2.4, 't', 'one')],
 'AS21': [(D('c_rodent'), -7, 0.3, 0.0, 'fit')],
 # Palaeocene
 'PA1': [(D('e_jungle_drip'), -10, 0.0, 'w', 'fit'), (D('e_river_flow'), -13, 0.0, 'w', 'fit')],
 'PA2': [(D('f_cloth'), -11, 0.3, 0.0, 'one')],
 'PA3': [(D('e_jungle_drip'), -11, 0.0, 'w', 'fit'), (D('e_river_flow'), -12, 0.0, 'w', 'fit')],
 'PA4': [(S('sp_snake_water'), -10, 0.0, 't', 'fit')],
 'PA5': [(D('c_coils'), -6, 0.3, 't', 'fit')],
 'PA6': [(D('c_snake_flick'), -5, 0.2, 't', 'one')],
 'PA6b': [(D('c_coils'), -7, 0.0, 't', 'fit')],
 'PA7': [(D('f_bite_fruit'), -8, 0.6, 0.0, 'one'), (D('e_river_flow'), -13, 0.0, 'w', 'fit')],
 'PA8': [(S('sp_water_bulge'), -4, 'm', 0.3, 'one')],
 # Dinkinesh
 'LU1': [(D('e_warm_wind'), -12, 0.0, 'w', 'fit')],
 'LU2': [(D('f_cloth'), -13, 0.3, 0.0, 'one')],
 'LU3': [(D('c_hominin_steps'), -12, 0.5, 't', 'one')],
 'LU4': [(D('f_kneel'), -10, 0.3, 0.0, 'one'), (D('c_hominin_steps'), -11, 1.5, 't', 'one')],
 'LU4b': [(D('f_cloth'), -13, 0.5, 0.0, 'one')],
 'LU5': [(D('c_forage'), -8, 0.8, 't', 'one'), (D('c_hominin_steps'), -12, 3.0, 't', 'one'), (D('e_warm_wind'), -14, 0.0, 'w', 'fit')],
 'LU6': [(S('sp_grass_rustle'), -6, 0.2, 't', 'fit')],
 'LU7': [(S('sp_croc_slip'), -5, 'm', 't', 'one'), (D('e_lapping'), -12, 0.0, 'w', 'fit')],
 'LU8': [(D('c_night_grass'), -9, 0.0, 'w', 'fit')],
 'LU9': [(D('c_night_grass'), -10, 0.0, 'w', 'fit')],
 # Ice Age
 'IC1': [(D('e_cold_wind'), -11, 0.0, 'w', 'fit'), (D('c_mammoth_far'), -12, 0.0, 'w', 'fit')],
 'IC2': [(D('f_step_snow'), -10, 0.2, 0.0, 'one'), (S('sp_campfire'), -15, 0.0, 'w', 'fit')],
 'IC3': [(D('f_fur'), -7, 0.8, 0.0, 'one'), (S('sp_campfire'), -14, 0.0, 'w', 'fit')],
 'IC4': [(S('sp_campfire'), -11, 0.0, 'w', 'fit')],
 'IC5': [(S('sp_campfire'), -9, 0.0, 'w', 'fit'), (D('c_tribe_laugh'), -12, 0.5, 'w', 'one')],
 'IC6': [(S('sp_campfire'), -11, 0.0, 'w', 'fit')],
 'IC7': [(S('sp_campfire'), -12, 0.0, 'w', 'fit')],
 # today
 'TO1': [(D('f_sofa'), -12, 0.5, 0.0, 'one')],
 'TO2': [(D('f_cloth'), -13, 0.5, 0.0, 'one')],
 'TO3': [(D('c_fish_turn'), -10, 'm', 't', 'one')],
 'TO4': [(D('f_cloth'), -14, 0.5, 0.0, 'one')],
 'TO5': [(D('f_sofa'), -11, 0.3, 0.0, 'one')],
 # outro
 'OU1': [(D('e_orbit_whoosh'), -10, 0.0, 'w', 'one'), (D('e_space_drone'), -12, 0.0, 'w', 'fit')],
 'OU2': [(D('e_space_drone'), -9, 0.0, 'w', 'fit')],
}
# sub-bass hits (home-theatre weight): shot, when, strength 0..1, length s
SUB = [('CO10', 0.0, 0.7, 3.0), ('CO4', 'f', 0.4, 1.5), ('SN4', 0.8, 0.5, 2.0), ('SN10', 0.3, 0.8, 3.0), ('SN11', 0.3, 0.7, 2.5),
       ('DE8', 'm', 0.6, 1.2), ('DE7', 0.2, 0.4, 1.5), ('CB8', 0.45, 0.9, 2.5), ('CB9', 0.0, 0.6, 2.0), ('PE5', 0.2, 0.4, 1.5),
       ('PE8', 0.2, 0.8, 3.0), ('GD1', 0.5, 0.5, 3.0), ('JU1', 0.6, 0.35, 1.0), ('JU1', 2.6, 0.35, 1.0), ('JU2', 0.5, 0.5, 1.2),
       ('JU2', 2.4, 0.5, 1.2), ('JU3', 'm', 1.0, 1.8), ('JU8', 'm', 0.9, 1.5), ('CR3', 0.4, 0.6, 1.3), ('CR3', 1.9, 0.6, 1.3),
       ('AS4', 1.5, 0.6, 3.0), ('AS7', 'f', 1.0, 4.0), ('AS8', 0.3, 0.7, 4.0), ('AS10', 0.0, 1.0, 6.0), ('AS16', 3.0, 0.5, 3.0),
       ('PA6', 0.2, 0.4, 1.5), ('PA8', 'm', 0.7, 2.0), ('GD10', 0.0, 0.35, 6.0)]


DARK = ('e_steam_vent', 'sp_steam_hiss', 'sp_meteor_hiss', 'e_sand_blow', 'e_sea_boil', 'e_water_flood', 'e_rain_earth', 'sp_fire_whoosh', 'e_crackle_embers')


def dec(f):
    c = 'clean/' + os.path.splitext(f)[0] + '.wav'          # de-whined copy (hfclean.py)
    if os.path.exists(c): f = c
    dark = any(k in f for k in DARK)                          # hiss-heavy layers: keep the body, lose the fizz
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f] + (['-af', 'lowpass=f=6500:p=2,highshelf=f=3500:g=-4'] if dark else []) +
                       ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.float32).reshape(-1, 2).copy()


def build():
    src = open('build3.py').read(); cut = src.index('# ---------------- helpers'); sys.argv = ['x', '/tmp/x.mp4']
    g = {}; exec(src[:cut], g); plan = g['plan']; END = g['END']
    P = {p['id']: p for p in plan}
    N = int(END * SR) + SR; bus = np.zeros((N, 2), np.float32)
    cache = {}

    def frames(a, b, w=96, h=40):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-t', f'{max(0.2, b - a):.3f}', '-i', 'out/Ep3_full.mp4',
                              '-vf', f'scale={w}:{h},fps=24', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
        return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)

    def event(p, kind):
        a, b = p['a'] + 0.35, p['b'] - 0.6
        F = frames(a, b)
        if len(F) < 3: return p['a'] + 0.3
        if kind == 'f': k = int(np.argmax(np.diff(F.mean((1, 2)))))
        else: k = int(np.argmax(np.abs(np.diff(F, axis=0)).mean((1, 2))))
        return a + (k + 1) / 24 - 0.15          # Tesh: hits were a touch late; lead the picture slightly

    def track(p):
        """pan curve (one value per 1/24 s) from the horizontal centroid of on-screen motion"""
        F = frames(p['a'], p['b'])
        if len(F) < 3: return np.zeros(2)
        Dm = np.abs(np.diff(F, axis=0)); xs = np.arange(F.shape[2]) / (F.shape[2] - 1)
        wsum = Dm.sum((1, 2)) + 1e-6; cx = (Dm.sum(1) * xs).sum(1) / wsum
        cx = np.convolve(np.pad(cx, (6, 6), mode='edge'), np.ones(13) / 13, 'valid')
        return np.clip((cx - 0.5) * 1.6, -0.85, 0.85)

    log = []
    for sid, layers in DESIGN.items():
        if sid not in P: print('no shot', sid); continue
        p = P[sid]; dur_shot = p['b'] - p['a']; pc = None
        for f, gdb, when, pan, mode in layers:
            if not os.path.exists(f): print('missing', f); continue
            if f not in cache: cache[f] = dec(f)
            x = cache[f].copy()
            t0 = p['a'] + when if isinstance(when, (int, float)) else event(p, when)
            if mode == 'loop':
                reps = int(np.ceil((dur_shot + 0.5) * SR / len(x))); x = np.tile(x, (reps, 1))
            if mode in ('fit', 'loop'):
                L = int((p['b'] + 0.35 - t0) * SR)
                if len(x) > L: x = x[:L]
                fo = min(len(x), int(0.6 * SR)); x[-fo:] *= np.linspace(1, 0, fo)[:, None]
                fi = min(len(x), int(0.25 * SR)); x[:fi] *= np.linspace(0, 1, fi)[:, None]
            x *= 10 ** ((gdb + 2) / 20)          # v3: everything 2 dB hotter
            if pan != 'w':
                m = x.mean(1)
                if pan == 't':
                    if pc is None: pc = track(p)
                    tt = (np.arange(len(m)) / SR + (t0 - p['a'])) * 24
                    pv = np.interp(tt, np.arange(len(pc)), pc)
                else: pv = np.full(len(m), float(pan))
                th = (pv + 1) * np.pi / 4; x = np.stack([m * np.cos(th), m * np.sin(th)], 1) * 1.414
            i0 = int(t0 * SR); i1 = min(N, i0 + len(x)); bus[i0:i1] += x[:i1 - i0]
            log.append((sid, os.path.basename(f), round(t0, 2), gdb, pan))
    # ---------------- v3 (Tesh 30 Nov: Hollywood impact): layered hits, footfalls, synthesised sub-bass on its own bus
    sub = np.zeros((N, 2), np.float32); HITS = []
    rng = np.random.default_rng(7)

    def lowband(n, lo=22, hi=95):
        X = np.fft.rfft(rng.standard_normal(n)); fq = np.fft.rfftfreq(n, 1 / SR)
        X[(fq < lo) | (fq > hi)] = 0; y = np.fft.irfft(X, n); return y / (np.abs(y).max() + 1e-9)

    def put(buf, t0, y):
        i0 = int(t0 * SR); i1 = min(N, i0 + len(y))
        if i0 < 0 or i1 <= i0: return
        buf[i0:i1] += y[:i1 - i0]

    def sdrop(t0, L, s, f0=62, f1=30):          # sub drop: sine sweep with a punchy attack
        n = int(L * SR); t = np.arange(n) / SR; fr = f1 + (f0 - f1) * np.exp(-t / (L * 0.25))
        ph = 2 * np.pi * np.cumsum(fr) / SR; env = (1 - np.exp(-t / 0.006)) * np.exp(-t / (L * 0.33))
        y = np.sin(ph) * env * 0.62 * s; put(sub, t0, np.stack([y, y], 1))

    def rumble(t0, L, s, att=0.25, trem=0.0, depth=0.0):   # filtered noise + 34 Hz body, slow swell, optional tremor
        n = int(L * SR); t = np.arange(n) / SR
        env = np.minimum(1, t / max(0.02, att)) * np.exp(-np.maximum(0, t - att) / (L * 0.45))
        env *= np.minimum(1, (L - t) / 0.4).clip(0, 1)
        tr = 1 - depth * (0.5 + 0.5 * np.sin(2 * np.pi * trem * t + rng.uniform(0, 6))) if trem else 1
        l = lowband(n); r = 0.7 * l + 0.3 * lowband(n)          # slightly decorrelated L/R for width
        body = np.sin(2 * np.pi * 34 * t) * 0.35
        y = np.stack([(l + body) * env * tr, (r + body) * env * tr], 1) * 0.5 * s; put(sub, t0, y)

    def layer(f, t0, g, pan=0.0):
        if not os.path.exists(f): print('missing', f); return
        if f not in cache: cache[f] = dec(f)
        x = cache[f] * 10 ** (g / 20)
        if pan != 'w':
            m = x.mean(1); th = (float(pan) + 1) * np.pi / 4; x = np.stack([m * np.cos(th), m * np.sin(th)], 1) * 1.414
        put(bus, t0, x); log.append(('hit', os.path.basename(f), round(t0, 2), g, pan))
        if g >= -7: HITS.append((t0 - 0.05, t0 + 1.4))

    def footfalls(p, gap=0.7, nmax=8):
        """footfall times: peaks of motion in the lower part of the frame (where the feet land)"""
        F = frames(p['a'] + 0.1, p['b'] - 0.2)
        if len(F) < 6: return [p['a'] + 0.4]
        e = np.abs(np.diff(F[:, F.shape[1] * 11 // 20:, :], axis=0)).mean((1, 2))
        e = np.convolve(e, np.ones(3) / 3, 'same'); from scipy.signal import find_peaks
        pk, pr = find_peaks(e, distance=int(gap * 24), prominence=e.std() * 0.4)
        pk = sorted(pk[np.argsort(-pr['prominences'])][:nmax])
        return [p['a'] + 0.1 + (k + 1) / 24 - 0.12 for k in pk] or [p['a'] + 0.4]

    def at(sid, when):
        p = P[sid]; return p['a'] + when if isinstance(when, (int, float)) else event(p, when)

    H = lambda k: f'sfx/sd/{k}.mp3'
    # gentle volcanic / sea rumbles under the scenery
    for sid, s in [('CO1', 0.35), ('CO4', 0.3), ('HA1', 0.25), ('HA3', 0.3), ('HA5', 0.25), ('SN3', 0.2), ('SN8', 0.2), ('GD7', 0.2),
                   ('GD10', 0.35), ('AS19', 0.35), ('AS19b', 0.4), ('OU2', 0.45), ('PE1', 0.2)]:
        p = P[sid]; rumble(p['a'], p['b'] - p['a'] + 0.4, s, att=1.0)
    # the hits
    t = at('CO10', 0.0); layer(H('h_riser'), P['CO9']['a'] + 0.5, -7, 'w'); layer(H('h_flash_boom'), t + 0.8, -3, 'w'); sdrop(t + 0.8, 4, 0.9); rumble(t + 0.8, 5, 0.6)
    t = at('CO4', 'f'); layer(H('h_thunder_close'), t, -13, 'w'); sdrop(t + 0.1, 2.5, 0.45)   # under cold_02: keep Isla clear
    t = at('SN4', 0.8); layer(H('h_ice_break'), t, -6, 'w'); rumble(t, 4.5, 0.6, att=0.3)
    t = at('SN10', 0.3); layer(H('h_eruption_big'), t, -4, 'w'); sdrop(t, 3, 0.8); rumble(t, 6.5, 0.8, att=0.2, trem=6, depth=0.35)
    t = at('SN11', 0.3); layer(H('h_ice_break'), t, -3, 'w'); layer(H('h_water_surge'), t + 1.0, -7, 'w'); sdrop(t, 2.5, 0.8); rumble(t, 5, 0.7, att=0.15)
    t = at('DE7', 0.3); layer(H('h_whoosh_big'), t, -8, 't' if False else 0.0); rumble(t, 2.5, 0.45, att=0.6)
    t = at('DE8', 'm'); layer(H('h_jaw_crunch'), t - 0.04, -2, 0.0); layer(H('h_water_slam'), t, -6, 'w'); sdrop(t, 1.8, 1.0, 70, 32)
    t = at('CB8', 0.45); layer(H('h_thunder_close'), t, -6, 'w'); sdrop(t + 0.05, 3, 1.0); rumble(t, 4.5, 0.65, att=0.1)
    t = at('CB9', 0.0); layer(H('h_firestorm'), t, -4, 'w'); layer(H('h_whoosh_big'), t, -7, 'w'); rumble(t, 3.5, 0.6, att=0.2)
    layer(H('h_firestorm'), P['CB10']['a'], -7, 'w')
    for tt in footfalls(P['PE4'], 0.8, 5): layer(H('h_stomp_far'), tt, -9, 0.0); sdrop(tt, 0.9, 0.45, 55, 34)
    t = at('PE5', 0.2); layer(H('h_roar_low'), t, -4, 0.0); rumble(t, 2.8, 0.55, att=0.3, trem=16, depth=0.5)
    t = at('PE7', 0.0); layer(H('h_roar_low'), t, -5, 0.0); sdrop(t + 0.3, 1.6, 0.6)
    t = at('PE8', 0.2); layer(H('h_eruption_big'), t, -3, 'w'); sdrop(t, 3, 0.9); rumble(t, 7, 0.85, att=0.2, trem=5, depth=0.35)
    t = at('GD1', 0.3); layer(H('h_eruption_big'), t, -7, 'w'); rumble(t, 11, 0.6, att=1.5, trem=4, depth=0.25)
    for sid, g, s in [('CO8', -11, 0.4), ('WE3', -12, 0.35), ('JU2', -5, 0.75), ('JU4', -11, 0.35)]:
        for tt in footfalls(P[sid], 1.1, 6): layer(H('h_stomp_far'), tt, g, 'w'); sdrop(tt, 1.2, s, 50, 30)
    p = P['JU1']                                   # the ripples in the puddle: distant footfalls you feel before you see them
    for k in range(4): tt = p['a'] + 0.5 + k * 1.75; layer(H('h_stomp_far'), tt, -7 + k, 'w'); sdrop(tt, 1.3, 0.55 + 0.1 * k, 50, 30)
    t = at('JU3', 'm') - 0.05; layer(H('h_dino_stomp'), t, -1, 0.15); layer(H('h_debris'), t + 0.15, -6, 'w'); layer(H('h_boom_cine'), t, -8, 'w')
    sdrop(t, 2.6, 1.0, 66, 28); rumble(t, 3.2, 0.7, att=0.05, trem=9, depth=0.4)
    for tt in footfalls(P['JU6'], 0.8, 6): layer(H('h_dino_stomp'), tt, -10, 't' if False else 0.0); sdrop(tt, 1.0, 0.5)
    t = at('JU7', 1.0); layer(H('h_roar_low'), t, -8, 0.3); rumble(t, 2.5, 0.35, att=0.5, trem=14, depth=0.4)
    t = at('JU8', 'm8') if False else at('JU8', 'm'); layer(H('h_dino_stomp'), t - 0.05, -1, 0.0); layer(H('h_debris'), t + 0.1, -8, 'w'); sdrop(t, 2.2, 1.0, 66, 28)
    for dt in (0.4, 1.9):
        t = P['CR3']['a'] + dt; layer(H('h_dino_stomp'), t, -4, 0.2); sdrop(t, 1.6, 0.9, 60, 30)
    t = at('CR4', 0.8); layer(H('h_roar_low'), t, -5, 0.0); rumble(t, 2.6, 0.6, att=0.3, trem=14, depth=0.5)
    # the asteroid: approach, flash, silence of the plume, the shockwave, the storm of fire
    layer(H('h_riser'), P['AS3']['a'] + 1.0, -6, 'w')
    t = at('AS4', 0.0); layer(H('h_whoosh_big'), t + 0.8, -3, 'w'); rumble(t, 6.5, 0.7, att=2.5)
    layer(H('h_riser'), P['AS5']['a'], -8, 'w')
    t = at('AS7', 'f'); layer(H('h_flash_boom'), t, -1, 'w'); layer(H('h_impact'), t + 0.25, -2, 'w'); layer(H('h_boom_cine'), t, -4, 'w')
    sdrop(t, 6, 1.0, 70, 26); rumble(t + 0.2, 8, 0.85, att=0.4, trem=3, depth=0.3)
    t = at('AS8', 0.3); layer(H('h_eruption_big'), t, -8, 'w'); rumble(t, 7.5, 0.75, att=1.0)
    p = P['AS9']; rumble(p['a'], p['b'] - p['a'] + 0.5, 0.45, att=p['b'] - p['a'])     # the ground starts to hum
    t = at('AS10', 0.0); layer(H('h_quake'), t, -3, 'w'); layer(H('h_shockwave'), t, -3, 'w'); layer(H('h_debris'), t + 1.6, -7, 'w')
    layer(H('h_tree_crash'), t + 3.2, -7, -0.4); sdrop(t, 3.5, 1.0, 64, 26); rumble(t, 10, 1.0, att=0.15, trem=7, depth=0.55)
    for sid in ('AS11', 'AS12', 'AS13', 'AS14'):
        p = P[sid]; layer(H('h_meteor_hits'), p['a'], -6 if sid == 'AS12' else -9, 'w'); rumble(p['a'], p['b'] - p['a'] + 0.4, 0.45, att=0.5)
        tt = p['a'] + 0.6
        while tt < p['b'] - 0.4: sdrop(tt, 1.1, float(rng.uniform(0.3, 0.6)), 55, 32); tt += float(rng.uniform(1.0, 2.0))
    for sid, g in (('AS15', -5), ('AS16', -3), ('AS17', -6)):
        p = P[sid]; layer(H('h_firestorm'), p['a'], g, 'w'); rumble(p['a'], p['b'] - p['a'] + 0.3, 0.65, att=0.6, trem=2, depth=0.2)
    layer(H('h_tree_crash'), P['AS15']['a'] + 4.0, -9, 0.5); layer(H('h_tree_crash'), P['AS16']['a'] + 2.0, -6, -0.5); sdrop(P['AS16']['a'] + 2.1, 1.8, 0.6)
    t = at('PA6', 0.2); layer(H('h_water_surge'), t, -6, 0.2); rumble(t, 2.0, 0.5, att=0.2)
    t = at('PA8', 'm'); layer(H('h_water_surge'), t - 0.1, -3, 0.3); layer(H('h_water_slam'), t, -6, 0.3); sdrop(t, 2.0, 0.9)
    t = at('LU7', 'm'); layer(H('h_water_slam'), t, -10, 0.2)
    # the early pull-out: cut the world dead at the derez (a beat of silence before the dark)
    a = P['AS18b']['a'] + 0.3; b = P['AS18b']['b']; i0 = int(a * SR); i1 = int(b * SR); fo = int(0.25 * SR)
    for buf in (bus, sub):
        buf[i0:i0 + fo] *= np.linspace(1, 0, fo)[:, None]; buf[i0 + fo:i1] = 0
    for name, buf in (('sfx_bus', bus), ('sub_bus', sub)):
        pk = np.abs(buf).max(); print(name, 'peak', round(float(pk), 3))
        if pk > 3.5: buf *= 3.5 / pk                  # float bus: headroom is handled in the mix
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', f'build/{name}.wav'],
                       input=buf.tobytes(), check=True)
    print('layers', len(log), 'protected hits', len(HITS)); json.dump(log, open('build/sfx_bus.json', 'w')); json.dump(HITS, open('build/hits.json', 'w'))


if __name__ == '__main__':
    gen() if 'gen' in sys.argv[1:] else build()
