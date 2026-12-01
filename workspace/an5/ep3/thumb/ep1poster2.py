"""Ep 1 poster thumbnails WITHOUT medallions (Tesh 1 Dec 04:03): same studio line + bottom title block as Ep 3,
but a single epic plate so the channel doesn't look repetitive. python3 thumb/ep1poster2.py [names]"""
import sys; sys.path.insert(0, 'thumb')
from poster2 import poster, P, SILVER
T, S, G = '20,000 YEARS AGO', 'THE ICE AGE  ·  ONE SURVIVOR', 'What if you woke up'
K = dict(ty=0.80, size=200, read=True)
V = {
    'J1_storm_steppe': ('e1_X11', (0.5, 0.3), 1.0, {}),
    'J2_hero_mammoths': ('e1_k10', (0.35, 0.1), 1.0, dict(dark=0.85)),
    'J3_cave_lion': ('e1_L1', (0.58, 0.15), 1.0, dict(pal=SILVER, top=0.8)),
    'J4_iceage_earth': ('e1_W1', (0.5, 0.2), 1.0, dict(pal=SILVER, top=0.8)),
    'J5_storm_camp': ('e1_X12', (0.45, 0.3), 1.0, dict(pal=SILVER)),
    'J6_starlit_ridge': ('e1_N11', (0.55, 0.2), 1.0, dict(pal=SILVER)),
    'J7_wake_in_snow': ('e1_k04', (0.6, 0.3), 1.0, dict(pal=SILVER, dark=0.85)),
    'J8_wake_eye': ('e1_k04b', (0.62, 0.2), 1.0, dict(pal=SILVER, dark=0.8)),
    'J9_frost_breath': ('e1_W6', (0.5, 0.1), 1.0, dict(pal=SILVER, dark=0.85)),
    'J10_frozen_tired': ('e1_D3', (0.62, 0.1), 1.0, dict(pal=SILVER, dark=0.85)),
    'J11_cave_fire': ('e1_X4', (0.5, 0.1), 1.0, dict(dark=0.85)),
    'J12_night_fire': ('e1_N7', (0.55, 0.0), 1.0, dict(pal=SILVER, dark=0.85)),
    'K1_hero_lion': ('g_lion', (0.5, 0.2), 1.0, dict(dark=0.85)),
    'K2_hero_blizzard': ('g_blizzard', (0.5, 0.2), 1.0, dict(pal=SILVER, dark=0.85)),
    'K3_hero_glacier': ('g_glacier', (0.5, 0.2), 1.0, dict(dark=0.85)),
    'K4_hero_stampede': ('g_stampede', (0.5, 0.2), 1.0, dict(dark=0.85)),
    'K5_hero_night_eyes': ('g_night', (0.5, 0.2), 1.0, dict(pal=SILVER, dark=0.85)),
}
if __name__ == '__main__':
    for n, (k, f, z, o) in V.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        poster(n, P + k + '.src', f, z, T, S, G, **{**K, **o})
