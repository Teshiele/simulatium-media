"""Ep 2 final sources per storyboard shot. A shot without an entry uses its storyboard source (sb.py): clip@in as is,
stills as layered parallax when a depth map exists (build/depth), else a plain move.
Keys: clip, tin, speed, maxslow, dy, crop, rev, freeze (box fractions), watch (text or fn(t)), sigil, rez_in (s),
rez_out_black (s), rez_at (s), flash, dark (gain), amb (dB: use the clip's own sound), img, move, amt, mode."""
import os
def C(path, tin=0.0, **kw):
    """Clip source if the file exists (new clips land in build/clips); otherwise {} -> storyboard fallback."""
    fb = kw.pop('fallback', {})
    return dict(clip=path, tin=tin, **kw) if os.path.exists(path) else dict(fb)
N = 'build/clips/'; O = 'clips/'
LON = (-0.12, 51.5)
SRC = {
 # cold open (normal world until the snap; then silence)
 'C01': C(N + 'C01.mp4', 0.0, amb=-4),
 'C02': C(N + 'C02.mp4', 0.0, amb=-2),
 'C03': dict(img='bible/LR1.jpg', move='push', amt=0.7),
 'C07': C(N + 'C07.mp4', 0.2, freeze=(.44, 0, .72, 1)),
 'C08': C(N + 'WCU.mp4', 0.5),
 'C09': C(O + 'O8.mp4', 1.2, freeze=(.28, .25, .72, 1), flash=True),
 'C10': dict(img='bible/10274713.jpg', move='push', flash=True),
 'C11': C(N + 'R04.mp4', 2.0, flash=True, fallback=dict(img='bible/sb/R05.jpg', move='push', flash=True)),
 'C12': dict(img='bible/10275317.jpg', move='crane', flash=True),
 'C13': C(N + 'C13.mp4', 0.3, freeze=(0, 0, .55, 1)),
 # welcome / sim load-in
 'W01': C(N + 'WCU.mp4', 0.2, sigil=True, fallback=dict(img='bible/LR1.jpg', move='orbit')),
 'W02': dict(img='bible/sb/C04.jpg', move='orbit', rez_in=1.0),
 'W03': C(N + 'WCU.mp4', 2.6, watch='0.000'),
 # first seconds: blind, silent, airless
 'S01': dict(img='bible/LR1.jpg', move='push', dark=0.8),
 'S02': C(N + 'S02.mp4', 2.0),
 'S04': C(N + 'S02.mp4', 5.7, fallback=dict(clip=O + 'S2.mp4', tin=3.6)),
 'S06': C(N + 'S06.mp4', 0.2, fallback=dict(clip='proof/P2f.mp4', tin=0)),
 'S07': C(N + 'S07.mp4', 0.2, fallback=dict(clip=O + 'S5.mp4', tin=0.2)),
 'S09': C(N + 'S07.mp4', 3.9, fallback=dict(clip=O + 'S5.mp4', tin=3.4)),
 'S10': C(N + 'S10.mp4', 0.2, fallback=dict(clip=O + 'S6.mp4', tin=0.1)),
 'S11': C(N + 'S11.mp4', 0.2, fallback=dict(clip=O + 'S7.mp4', tin=0.2)),
 'S12': dict(img='bible/sb/S12.jpg', move='crane', dark=0.32),
 'S13': dict(img='bible/LR1.jpg', move='push', amt=0.6, rez_in=2.2),
 'S14': C(N + 'S14.mp4', 0.2, freeze=(.33, .1, .62, 1), fallback=dict(clip=O + 'S9.mp4', tin=1.4)),
 'S15': C(N + 'S15.mp4', 0.3),
 'S16': C(N + 'S16.mp4', 0.3, fallback=dict(clip=O + 'S12.mp4', tin=0.3)),
 'S17': C(N + 'S16.mp4', 3.6, fallback=dict(clip=O + 'S12.mp4', tin=3.0)),
 # first minutes: the wonder tour
 'M01': C(N + 'M01.mp4', 0.2, freeze=(0, 0, .45, 1)),
 'M02': C(O + 'N2.mp4', 0.3, freeze=(.22, .08, .78, 1)),
 'M03': C(N + 'M03.mp4', 0.2),
 'M11': C(N + 'WCU.mp4', 1.0),
 'M12': C(O + 'N13.mp4', 0.2, freeze=(.2, .05, .8, 1)),
 # first hour
 'H01': C(N + 'H01.mp4', 0.2, freeze=(.25, .05, .75, 1)),
 'H02': dict(img='bible/sb/H02a.jpg', move='push'),  # Veo H02 takes rejected (statue walks)
 'H04': C(O + 'O4.mp4', 0.2, freeze=(.2, 0, .8, 1)),
 'H05': C(O + 'O4.mp4', 3.0, freeze=(.2, 0, .8, 1)),
 'H08': C(O + 'O8.mp4', 0.0, freeze=(.28, .25, .72, 1)),
 'H09': C(O + 'O8.mp4', 1.6, freeze=(.28, .25, .72, 1)),
 'H10': C(O + 'O9.mp4', 0.3, freeze=(.28, .08, .72, 1)),
 'H11': C(O + 'O10.mp4', 0.0, freeze=(.1, .15, .7, 1)),
 # first day (always night here)
 'D02': C(N + 'D02.mp4', 0.2, freeze=(.3, .1, .65, 1)),
 'D04': dict(img='bible/sb/D03.jpg', move='push', amt=0.8),  # Veo D04 rejected: crowd jogging, camera moved
 'D04b': C(N + 'WCU.mp4', 3.0, watch='sun:1'),
 'D05': C(N + 'D05.mp4', 0.2, freeze=(0, .3, .45, 1)),
 'D07': C(N + 'D07.mp4', 0.2, freeze=(.3, 0, .72, 1)),
 'D09': C(N + 'D09.mp4', 0.2, freeze=(.25, 0, .75, 1)),
 'D10': C(O + 'N13.mp4', 2.0, freeze=(.2, .05, .8, 1)),
 # day 40 to year 1
 'Y01': C(O + 'N2.mp4', 3.5, freeze=(.22, .08, .78, 1)),
 'Y03': C(O + 'Y2.mp4', 0.3, freeze=(.3, .35, .75, 1)),
 'Y04': C(O + 'Y3.mp4', 0.3, freeze=(0, .3, 1, 1)),
 'Y06': C(O + 'Y4.mp4', 0.5, freeze=(.5, .04, 1, 1)),
 'Y07': C(O + 'Y4.mp4', 3.5, freeze=(.5, .04, 1, 1)),
 'Y09': C(O + 'Y8.mp4', 0.3),
 'Y13': C(O + 'Y11.mp4', 0.3, freeze=(.38, .15, .72, 1)),
 'Y14': C(N + 'Y14.mp4', 0.2, freeze=(.15, 0, .85, 1), fallback=dict(img='build/kf/Y14k2.jpg', move='push')),
 'Y16': C(O + 'Y15.mp4', 0.3, freeze=(.1, .3, .9, 1)),
 'Y17': C(O + 'Y16.mp4', 0.3, freeze=(.35, .1, .7, 1)),
 'Y18': C(O + 'Y17.mp4', 0.3),
 # the cost
 'T02': C(N + 'T02.mp4', 2.3),
 'T04': C(N + 'T04.mp4', 0.2),
 'T04b': C(N + 'T04.mp4', 1.8),
 'T05': dict(img='build/kf/T05k.jpg', move='push', amt=0.8),  # Veo T05 takes rejected twice (crowd walks)
 'T06': C(O + 'T4.mp4', 0.3, freeze=(.3, .1, .7, 1)),
 # restart (normal world returns)
 'R01': dict(img='bible/sb/R01.jpg', move='push', amt=0.8),  # Veo R01 takes rejected (glass falls / design drift)
 'R02': C(N + 'R02.mp4', 2.0, amb=-4),
 'R03': C(N + 'R03.mp4', 0.2, amb=-4),
 'R04': C(N + 'R04.mp4', 0.2, amb=-6),
 'R05': C(N + 'R05.mp4', 0.2, amb=-8),
 # twist
 'X01': C(N + 'R05.mp4', 4.0, amb=-10),
 'X03': C(N + 'X03.mp4', 0.2),
 'X09': C(N + 'X09.mp4', 0.2, amb=-8),
 # outro
 'E01': C(O + 'E2.mp4', 0.3, amb=-8),
 'E02': dict(img='kf/E3.jpg', move='push', rez_out_black=1.4, rez_at=2.6),
}
OVL_ARGS = {
 'W04': ('pin', (LON[0], LON[1], '23:04', True)),
 'W05': ('pin', (139.7, 35.7, '08:04', False)),
 'M04': ('pin', (-84.1, 9.9, '17:04', False)),
 'M05': ('pin', (-157.8, 21.3, '13:04', False)),
 'M07': ('pin', (72.9, 19.1, '04:34', True)),
 'M09': ('pin', (-30.0, 50.0, '21:04', True)),
 'M06': ('readout', '8:20'),
 'M11': ('two_clocks',),
 'D06b': ('days',),
 'Y07': ('subscribe',),
 'T03': ('hours',),
 'T04b': ('ages', 0.33, 0.66),
 'X02c': ('gps',),
 'X06': ('kelly',),
 'X08': ('heights',),
 'X10': ('comment',),
}
