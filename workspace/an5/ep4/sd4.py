"""Ep 4 sound design bus (Ep 3 lessons: every visible event has a sound, home-theatre weight, big hits land in the
narration gaps). Builds build/sfx_bus.wav (synced effects per shot, fixed offsets from the QA'd clips) and
build/sub_bus.wav (synthesised sub-bass under the big moments). build4.py mixes both under the dialogue rider.
Library: Ep 3 sound-design sounds (sfx/sd -> ep3) plus sfx/*.mp3. Usage: python3 sd4.py"""
import json, os, subprocess, sys, numpy as np
os.chdir('/home/claude/an5/ep4')
SR = 48000
D = lambda k: f'sfx/sd/{k}.mp3'
X = lambda k: f'sfx/{k}.mp3'
DARK = ('e_steam_vent', 'sp_steam_hiss', 'e_sand_blow', 'e_sea_boil', 'e_water_flood', 'sp_meteor_hiss')
# shot -> [(file, gain dB, start offset s, pan -1..1 or 'w', mode once|fit|loop)]
DESIGN = {
 'CO1': [(D('e_sea_boil'), -14, 0.0, 'w', 'loop'), (D('e_heat_wind'), -16, 0.0, 'w', 'loop')],
 'CO2': [(D('f_cloth'), -16, 0.6, 0.0, 'once')],
 'CO3': [(D('f_rock_hands'), -12, 0.8, -0.2, 'once'), (D('f_cloth'), -14, 1.2, 0.0, 'once')],
 'CO4': [(X('sp_steam_hiss'), -10, 0.3, 0.3, 'once'), (D('e_sea_boil'), -12, 0.0, 'w', 'loop')],
 'CO5': [(D('f_cloth'), -16, 0.4, 0.0, 'once')],
 'CO6': [(D('x_glint'), -12, 0.8, 0.3, 'once')],
 'CO7': [(X('sp_thunder'), -8, 0.6, 'w', 'once')],
 'CO8': [(D('h_riser'), -12, 0.0, 'w', 'once')],
 'CO9': [(X('sp_flare_rumble'), -7, 0.2, 'w', 'once')],
 'WE2': [(D('e_river_flow'), -16, 0.0, 'w', 'loop')],
 'WE3': [(D('e_water_flood'), -12, 0.0, 'w', 'loop')],
 'WE4': [(X('sp_ice_crack'), -9, 1.0, 0.2, 'once'), (D('h_water_slam'), -12, 2.2, 0.2, 'once')],
 'WE6': [(D('f_sofa'), -12, 0.5, 0.0, 'once')],
 'IC1': [(D('e_cold_wind'), -12, 0.0, 'w', 'loop')],
 'IC2': [(D('f_step_snow'), -12, 0.6, 0.0, 'once'), (X('sp_wind_gust'), -12, 1.5, 'w', 'once')],
 'IC3': [(D('e_cold_wind'), -14, 0.0, 'w', 'loop')],
 'IC4': [(X('sp_ice_crack'), -6, 0.5, 0.2, 'once'), (D('h_ice_break'), -8, 1.4, 'w', 'once'), (D('h_water_slam'), -9, 2.4, 0.2, 'once')],
 'IC5': [(D('e_cold_wind'), -13, 0.0, 'w', 'loop')],
 'IC6': [(X('sp_wind_gust'), -10, 0.3, 'w', 'once'), (D('f_cloth'), -12, 0.5, 0.0, 'once')],
 'IC6b': [(D('e_cold_wind'), -12, 0.0, 'w', 'loop')],
 'IC7': [(X('sp_wind_gust'), -8, 0.0, 'w', 'once'), (D('e_cold_wind'), -10, 0.0, 'w', 'loop')],
 'IC8': [(D('x_glint'), -12, 0.9, 0.3, 'once'), (D('f_cloth'), -14, 0.3, 0.0, 'once')],
 'AF1': [(D('e_water_flood'), -9, 0.0, 'w', 'loop')],
 'AF2': [(D('f_step_dry'), -14, 0.4, 0.0, 'once'), (D('e_heat_wind'), -14, 0.0, 'w', 'loop')],
 'AF3': [(D('e_shore_waves'), -12, 0.0, 'w', 'loop')],
 'AF4': [(D('e_water_flood'), -7, 0.0, 'w', 'loop')],
 'AF5': [(D('e_heat_wind'), -13, 0.0, 'w', 'loop')],
 'AF6': [(D('e_lava_bubble'), -8, 0.0, 0.1, 'loop'), (D('e_steam_vent'), -14, 0.0, 'w', 'loop')],
 'AF7': [(D('f_cloth'), -13, 0.6, 0.0, 'once')],
 'AF8': [(D('f_drink'), -9, 0.6, 0.1, 'once'), (D('e_lapping'), -14, 0.0, 'w', 'loop')],
 'AF8b': [(D('e_shore_waves'), -13, 0.0, 'w', 'loop')],
 'ME1': [(D('e_river_flow'), -14, 0.0, 'w', 'loop'), (D('e_morning_birds'), -16, 0.0, 'w', 'loop')],
 'ME2': [(D('e_space_drone'), -16, 0.0, 'w', 'loop')],
 'ME3': [(D('h_quake'), -10, 0.4, 'w', 'once'), (D('h_debris'), -10, 1.4, 0.2, 'once')],
 'ME4': [(D('e_space_drone'), -16, 0.0, 'w', 'loop')],
 'ME5': [(D('e_morning_birds'), -14, 0.0, 'w', 'loop'), (D('e_river_flow'), -15, 0.0, 'w', 'loop')],
 'ME5b': [(D('e_river_flow'), -13, 0.0, 'w', 'loop')],
 'ME6': [(D('f_wade'), -9, 0.3, 0.0, 'once'), (D('h_water_slam'), -15, 2.0, 0.0, 'once')],
 'ME7': [(D('c_night_grass'), -15, 0.0, 'w', 'loop')],
 'ME8': [(D('e_warm_wind'), -14, 0.0, 'w', 'loop')],
 'SU1': [(D('e_warm_wind'), -16, 0.0, 'w', 'loop'), (D('e_morning_birds'), -18, 0.0, 'w', 'loop')],
 'PA1': [(X('sp_thunder'), -9, 1.2, 'w', 'once'), (D('e_heat_wind'), -12, 0.0, 'w', 'loop')],
 'PA2': [(D('e_space_drone'), -15, 0.0, 'w', 'loop')],
 'PA3': [(D('e_heat_wind'), -13, 0.0, 'w', 'loop')],
 'PA4': [(D('h_whoosh_big'), -14, 0.5, 'w', 'once')],
 'PA5': [(D('e_lava_bubble'), -7, 0.0, 0.0, 'loop'), (X('sp_eruption'), -12, 1.5, 'w', 'once')],
 'PA6': [(D('h_thunder_close'), -8, 1.0, 'w', 'once'), (D('e_sand_blow'), -12, 0.0, 'w', 'loop')],
 'PA7': [(D('e_heat_wind'), -11, 0.0, 'w', 'loop')],
 'PA8': [(D('e_heat_wind'), -14, 0.0, 'w', 'loop')],
 'PA8b': [(D('e_sand_blow'), -11, 0.0, 'w', 'loop')],
 'PA9': [(D('f_step_dry'), -10, 0.2, 0.0, 'once')],
 'PA10': [(X('sp_wave_rock'), -10, 0.8, 0.2, 'once'), (D('e_shore_waves'), -12, 0.0, 'w', 'loop')],
 'PA11': [(D('e_shore_waves'), -11, 0.0, 'w', 'loop'), (D('e_warm_wind'), -15, 0.0, 'w', 'loop')],
 'EC1': [(D('e_trees_creak'), -12, 0.0, 'w', 'loop')],
 'EC2': [(D('f_step_dry'), -15, 0.5, 0.0, 'once')],
 'EC3': [(D('h_riser'), -11, 0.0, 'w', 'once')],
 'EC4': [(D('e_space_drone'), -14, 0.0, 'w', 'loop')],
 'EC5': [(D('e_trees_creak'), -14, 0.0, 'w', 'loop')],
 'EC6': [(D('f_cloth'), -14, 0.4, 0.0, 'once')],
 'EC7': [(D('e_sand_blow'), -13, 0.0, 'w', 'loop'), (D('e_trees_creak'), -12, 0.0, 'w', 'loop')],
 'EC8': [(D('e_sand_blow'), -11, 0.0, 'w', 'loop')],
 'EC9': [(D('f_kneel'), -11, 0.3, 0.0, 'once'), (D('f_rock_hands'), -12, 1.4, 0.0, 'once')],
 'EC10': [(X('sp_flare_rumble'), -8, 0.3, 'w', 'once')],
 'OX1': [(D('e_sea_boil'), -12, 0.0, 'w', 'loop'), (D('e_heat_wind'), -14, 0.0, 'w', 'loop')],
 'OX2': [(D('e_lapping'), -14, 0.0, 'w', 'loop')],
 'OX3': [(D('e_trees_creak'), -12, 0.0, 'w', 'loop')],
 'OX4': [(D('e_space_drone'), -14, 0.0, 'w', 'loop')],
 'OX4b': [(D('e_lapping'), -15, 0.0, 'w', 'loop')],
 'OX4c': [(D('e_sand_blow'), -14, 0.0, 'w', 'loop')],
 'OX5': [(D('e_sand_blow'), -13, 0.0, 'w', 'loop')],
 'OX6': [(D('f_cloth'), -13, 0.4, 0.0, 'once')],
 'OX7': [(D('x_glint'), -12, 0.5, 0.0, 'once')],
 'OX8': [(D('e_steam_vent'), -10, 0.0, 'w', 'loop')],
 'SE1': [(D('e_steam_vent'), -9, 0.0, 'w', 'loop'), (X('sp_thunder'), -10, 1.6, 'w', 'once')],
 'SE2': [(X('sp_steam_hiss'), -8, 0.2, -0.3, 'once'), (D('h_whoosh_big'), -12, 0.6, 'w', 'once')],
 'SE3': [(D('h_thunder_close'), -9, 1.5, 'w', 'once'), (D('e_steam_vent'), -11, 0.0, 'w', 'loop')],
 'SE4': [(D('e_space_drone'), -14, 0.0, 'w', 'loop')],
 'SE5': [(D('e_sea_boil'), -10, 0.0, 'w', 'loop')],
 'SE6': [(D('h_whoosh_big'), -10, 0.0, 'w', 'once'), (X('sp_steam_hiss'), -9, 0.3, 'w', 'once')],
 'SE6b': [(D('e_sea_boil'), -11, 0.0, 'w', 'loop')],
 'LA1': [(D('e_space_drone'), -14, 0.0, 'w', 'loop')],
 'LA2': [(D('e_steam_vent'), -16, 0.0, 'w', 'loop'), (D('e_jungle_drip'), -16, 0.0, 'w', 'loop')],
 'LA3': [(D('f_step_rock'), -14, 0.4, 0.0, 'once')],
 'LA4': [(D('e_bubbles_soft'), -12, 0.0, 'w', 'loop')],
 'LA5': [(D('e_bubbles_soft'), -11, 0.0, 'w', 'loop'), (D('x_glint'), -16, 1.5, 0.2, 'once')],
 'LA6': [(D('e_lapping'), -14, 0.0, 'w', 'loop')],
 'LA7': [(D('e_bubbles_soft'), -12, 0.0, 'w', 'loop')],
 'LA8': [(D('e_crystal_hum'), -15, 0.0, 'w', 'loop')],
 'LA9': [(D('e_warm_wind'), -15, 0.0, 'w', 'loop'), (D('e_morning_birds'), -16, 0.0, 'w', 'loop')],
 'LA10': [(D('h_water_slam'), -11, 1.2, 0.0, 'once'), (D('e_shore_waves'), -14, 0.0, 'w', 'loop')],
 'LA11': [(D('f_kneel'), -13, 0.3, 0.0, 'once'), (D('e_bubbles_soft'), -15, 0.0, 'w', 'loop')],
 'LA12': [(D('e_bubbles_soft'), -16, 0.0, 'w', 'loop')],
 'LA13b': [(D('e_steam_vent'), -16, 0.0, 'w', 'loop')],
 'LA13': [(D('e_bubbles_soft'), -15, 0.0, 'w', 'fit')],
 'EN1': [(D('e_space_drone'), -11, 0.0, 'w', 'loop')],
 'EN2': [(D('e_orbit_whoosh'), -12, 0.5, 'w', 'once'), (D('e_space_drone'), -13, 0.0, 'w', 'loop')],
 'EN3': [(D('e_space_drone'), -12, 0.0, 'w', 'loop')],
 'EN4': [(D('e_orbit_whoosh'), -13, 0.3, 'w', 'once')],
 'EN5': [(X('sp_flare_rumble'), -8, 0.3, 'w', 'once'), (D('e_space_drone'), -12, 0.0, 'w', 'loop')],
 'EN6': [(D('e_lava_bubble'), -10, 0.0, 'w', 'loop'), (D('e_heat_wind'), -12, 0.0, 'w', 'loop')],
 'EN7': [(D('h_shockwave'), -7, 0.8, 'w', 'once')],
 'TO1': [(D('f_sofa'), -12, 0.6, 0.0, 'once')],
 'TO2': [(X('sp_bird_flutter'), -12, 0.8, 0.3, 'once'), (D('e_morning_birds'), -13, 0.0, 'w', 'loop')],
 'TO4': [(D('f_sofa'), -12, 0.4, 0.0, 'once')],
 'TO5': [(D('f_sofa'), -14, 0.4, 0.0, 'once')],
 'TO6': [(D('e_orbit_whoosh'), -14, 0.3, 'w', 'once')],
 'OU1': [(D('e_space_drone'), -12, 0.0, 'w', 'loop'), (D('h_thunder_close'), -16, 1.5, 'w', 'once')],
}
# sub-bass: (shot, offset, kind, length, strength)
SUB = [('CO9', 0.2, 'rumble', 3.5, 0.6), ('IC4', 1.4, 'drop', 2.5, 0.8), ('WE4', 2.2, 'drop', 2.0, 0.5), ('AF1', 0.0, 'rumble', 4.0, 0.35),
       ('AF4', 0.0, 'rumble', 4.0, 0.45), ('ME3', 0.4, 'rumble', 4.0, 0.7), ('PA1', 1.2, 'drop', 2.5, 0.7), ('PA5', 1.5, 'rumble', 4.0, 0.6),
       ('PA6', 1.0, 'drop', 3.0, 0.8), ('EC3', 1.0, 'rumble', 3.5, 0.45), ('EC10', 0.3, 'drop', 3.0, 0.6), ('SE1', 1.6, 'drop', 2.5, 0.6),
       ('SE3', 1.5, 'drop', 2.5, 0.8), ('SE6', 0.0, 'rumble', 3.0, 0.6), ('EN5', 0.3, 'rumble', 6.0, 0.6), ('EN6', 0.0, 'rumble', 6.0, 0.5),
       ('EN7', 0.8, 'drop', 4.0, 1.0), ('OU1', 0.0, 'rumble', 4.0, 0.35)]


def dec(f):
    c = 'clean/' + os.path.splitext(f)[0] + '.wav'
    if os.path.exists(c): f = c
    dark = any(k in f for k in DARK)
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f] + (['-af', 'lowpass=f=6500:p=2,highshelf=f=3500:g=-4'] if dark else []) +
                       ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.float32).reshape(-1, 2).copy()


def build():
    src = open('build4.py').read(); cut = src.index('# ---------------- helpers'); sys.argv = ['x', '/tmp/x.mp4']
    g = {}; exec(src[:cut], g); plan = g['plan']; END = g['END']
    P = {p['id']: p for p in plan}
    N = int(END * SR) + SR; bus = np.zeros((N, 2), np.float32); sub = np.zeros((N, 2), np.float32); cache = {}
    rng = np.random.default_rng(7)

    def put(buf, t0, y):
        i0 = int(t0 * SR); i1 = min(N, i0 + len(y))
        if i0 < 0 or i1 <= i0: return
        buf[i0:i1] += y[:i1 - i0]
    for sid, layers in DESIGN.items():
        if sid not in P: print('no shot', sid); continue
        p = P[sid]
        for f, gdb, when, pan, mode in layers:
            if not os.path.exists(f): print('missing', f); continue
            if f not in cache: cache[f] = dec(f)
            x = cache[f].copy(); t0 = p['a'] + when
            if mode == 'loop':
                reps = int(np.ceil((p['b'] - p['a'] + 1.0) * SR / max(1, len(x)))); x = np.tile(x, (reps, 1))
            if mode in ('fit', 'loop'):
                Lm = int((p['b'] + 0.35 - t0) * SR)
                if len(x) > Lm: x = x[:Lm]
            fo = min(len(x), int(0.5 * SR)); x[-fo:] *= np.linspace(1, 0, fo)[:, None]
            fi = min(len(x), int(0.2 * SR)); x[:fi] *= np.linspace(0, 1, fi)[:, None]
            x *= 10 ** ((gdb + 2) / 20)
            if pan != 'w':
                m = x.mean(1); th = (float(pan) + 1) * np.pi / 4; x = np.stack([m * np.cos(th), m * np.sin(th)], 1) * 1.414
            put(bus, t0, x)

    def lowband(n, lo=22, hi=95):
        X_ = np.fft.rfft(rng.standard_normal(n)); fq = np.fft.rfftfreq(n, 1 / SR); X_[(fq < lo) | (fq > hi)] = 0
        y = np.fft.irfft(X_, n); return y / (np.abs(y).max() + 1e-9)
    for sid, off, kind, L, s in SUB:
        if sid not in P: continue
        t0 = P[sid]['a'] + off; n = int(L * SR); t = np.arange(n) / SR
        if kind == 'drop':
            fr = 30 + 32 * np.exp(-t / (L * 0.25)); ph = 2 * np.pi * np.cumsum(fr) / SR
            y = np.sin(ph) * (1 - np.exp(-t / 0.006)) * np.exp(-t / (L * 0.33)) * 0.62 * s; put(sub, t0, np.stack([y, y], 1))
        else:
            env = np.minimum(1, t / 0.6) * np.exp(-np.maximum(0, t - 0.6) / (L * 0.45)) * np.minimum(1, (L - t) / 0.4).clip(0, 1)
            l = lowband(n); r = 0.7 * l + 0.3 * lowband(n); body = np.sin(2 * np.pi * 34 * t) * 0.35
            put(sub, t0, np.stack([(l + body) * env, (r + body) * env], 1) * 0.5 * s)
    for nm, b in (('build/sfx_bus.wav', bus), ('build/sub_bus.wav', sub)):
        pk = np.abs(b).max(); print(nm, 'peak', round(float(pk), 3))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', nm],
                       input=b.astype(np.float32).tobytes(), check=True)


if __name__ == '__main__':
    build()
