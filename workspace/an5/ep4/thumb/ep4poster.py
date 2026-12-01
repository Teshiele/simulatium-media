"""Ep 4 poster thumbnails (Hollywood one-sheet, Ep 3 poster2 style, single plate, no medallions).
Run from an5/ep3:  python3 ../ep4/thumb/ep4poster.py [names]"""
import sys, os; sys.path.insert(0, 'thumb')
import poster2
from poster2 import poster, SILVER
poster2.P = '/home/claude/an5/ep4/thumb/poster/'
T, S, G = "EVERY ERA OF EARTH'S FUTURE", '7.6 BILLION YEARS  ·  ONE SURVIVOR', '+7,600,000,000'
K = dict(ty=0.80, size=200, read=True)
V = {'L1_red_giant': ('e4_red', (0.5, 0.25), 1.0, {}),
     'T1_eclipse': ('e4_ecl', (0.5, 0.25), 1.0, {}),
     'T2_pangaea_heat': ('e4_pan', (0.5, 0.35), 1.0, dict(top=0.85))}
for n, (k, f, z, o) in V.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    poster(n, poster2.P + k + '.src', f, z, T, S, G, **{**K, **o})
