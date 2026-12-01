"""Ep 4 compositor (adapted from Ep 3 build3.py). 1920x1080 full frame. Shots from shots4.py placed on the narration
timeline; era changes use the sim transition (derez -> survival stamp -> tier board -> rez -> era card that shrinks
into the corner bug). Forward year bug, life meter (tree, animal, fish, microbe), HUD checklist, watch numbers, source
chips, Earth-in-a-day clock; audio = Isla + score + ambience + sim SFX + sound-design bus, -14 LUFS.
Usage: python3 build4.py OUT.mp4 [--to SECTION] [--part A B] [--audio-only --video V] [--scale 1280]"""
import sys, os, json, subprocess, math, re, numpy as np
sys.path.insert(0, '/home/claude/an5/ep'); sys.path.insert(0, '/home/claude/an5/ep4')
os.chdir('/home/claude/an5/ep4')
import simfx, shots4 as shots, gfx4
import scipy.ndimage as ndi, cv2
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1920, 1080, 24
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; FM = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
G = "eq=contrast=1.05:saturation=1.06:gamma=0.98,vignette=PI/5.5"
TL = json.load(open('timeline.json'))
# 'sub' (the subscribe line) is part of the +50 Myr era: no transition between them
_s = {s['sid']: s for s in TL['sections']}
if 'sub' in _s:
    _s['med']['lines'] = _s['med']['lines'] + _s['sub']['lines']; _s['med']['dur'] += _s['sub']['dur']
    TL['sections'] = [s for s in TL['sections'] if s['sid'] != 'sub']
SECS = TL['sections']; SA = {s['sid']: s for s in SECS}
LN = {l['key']: l for s in SECS for l in s['lines']}
args = sys.argv[1:]; OUT = args[0]; LAST = args[args.index('--to') + 1] if '--to' in args else SECS[-1]['sid']
NS = [s['sid'] for s in SECS].index(LAST) + 1; RUN = SECS[:NS]
CLIPS = 'build/clips/'
# ---------------- per-era data (numbers and icons only on screen)
YEAR = {'cold': 1000000000, 'welcome': 0, 'ice': 100000, 'afar': 10000000, 'med': 50000000, 'pan': 250000000, 'ecl': 600000000,
        'oxy': 1000000000, 'sea': 1500000000, 'last': 2800000000, 'end': 5000000000, 'today': 0, 'outro': 0}
STAMP = {'cold': '2:00', 'ice': '3d', 'afar': '2d', 'med': '120d', 'pan': '6:00:00', 'ecl': '21d', 'oxy': '2:00', 'sea': '0:30', 'last': '0:10'}
TIER = {'today': 'S', 'ice': 'D', 'afar': 'D', 'med': 'B', 'pan': 'F', 'ecl': 'C', 'oxy': 'F', 'sea': 'F', 'last': 'F'}
ICON_SRC = {'today': 'kf/WE6.jpg', 'ice': 'kf/IC5.jpg', 'afar': 'kf/AF3.jpg', 'med': 'kf/ME4.jpg', 'pan': 'kf/PA5.jpg', 'ecl': 'kf/EC3.jpg',
            'oxy': 'kf/OX5.jpg', 'sea': 'kf/SE3.jpg', 'last': 'kf/LA4.jpg'}
CARD = {'ice', 'afar', 'med', 'pan', 'ecl', 'oxy', 'sea', 'last', 'end', 'today'}   # era card on arrival (today: rewind icon, 0)
# HUD: (air, heat, water, food, danger); g/a/r. Changes keyed to lines.
HUD0 = {'ice': 'gagaa', 'afar': 'grrag', 'med': 'ggggg', 'pan': 'gaaag', 'ecl': 'gaarg', 'oxy': 'arrrg', 'sea': 'rrrrr', 'last': 'rrarg', 'today': 'ggggg'}
HUDCH = {'cold_02': 'arrag', 'cold_03': 'rrrrg', 'ice_05': 'gragr', 'afar_04': 'grrag', 'pan_05': 'grrag', 'pan_06': 'grrrg', 'ecl_07': 'gaarg',
         'oxy_03': 'rrrrg', 'sea_02': 'rrrrr'}
CHIPS = [('welcome_sci', 'corner', 'Ganopolski et al. · Nature · 2016'), ('ice_03', 'only just missed', 'Ganopolski et al. · Nature · 2016'),
         ('afar_02', 'in 2005', 'Wright et al. · Nature · 2006'), ('afar_03', 'new ocean', 'Watts et al. · Nature Geoscience · 2025'),
         ('pan_03', 'twenty-five hours', 'Meyers & Malinverno · PNAS · 2018'), ('pan_04', 'supercomputer', 'Farnsworth et al. · Nature Geoscience · 2023'),
         ('pan_06', "can't evaporate", 'Sherwood & Huber · PNAS · 2010'), ('ecl_06', 'newer one', 'Graham et al. · 2024'),
         ('oxy_03', 'Nature Geoscience', 'Ozaki & Reinhard · Nature Geoscience · 2021'), ('sea_01', 'between one and two billion', 'Wolf & Toon · JGR · 2015'),
         ('last_01', 'two point eight billion', "O'Malley-James et al. · Int. J. Astrobiology · 2013"),
         ('end_02', 'thousands of simulations', 'Sawala et al. · Nature Astronomy · 2025'), ('end_03', 'red giant', 'Schröder & Smith · MNRAS · 2008'),
         ('today_04', 'one minute to nine', 'our own simple model')]
_LT = {l['key']: l for l in json.load(open('vo/lines.json'))}
CHIPT = []
for k, cue, txt in CHIPS:   # word-cued: cue position in the line text, scaled to the spoken duration
    tx = _LT[k]['text'].split('] ', 1)[-1]; CHIPT.append((k, 0.6 if k == 'welcome_sci' else max(0.0, tx.lower().index(cue.lower()) / len(tx) * _LT[k]['dur'] - 0.2), txt))
SOURCES = list(dict.fromkeys(c[2] for c in CHIPS if c[2] != 'our own simple model'))
QA = json.load(open('qa_notes.json'))
TRIM = {k: tuple(v) for k, v in QA['TRIM'].items()}; HFLIP = set(QA.get('HFLIP', []))
ZOOM = {}
WATCH = {'CO6': ('up', 0), 'OX7': ('down', 120)}
# ---------------- schedule
def norm(S, L):
    out = []
    for x in S:
        x = list(x)
        if x[2] == 'H' and x[3] < 8: x[3] = 8
        if x[2] == 'V' and L.get(x[0], 0) >= 8 and x[3] == 6: x[3] = 8
        out.append(x)
    return out
S = {x[1]: x for x in norm(shots.S, {k: v['d'] for k, v in LN.items()})}
DROP = set(QA.get('DROP', []))
_UL = {}
def USE(sid):
    """usable seconds of a clip (after the QA trim): shots share a line in proportion to what they can fill"""
    if S[sid][2] == 'G': return S[sid][3]
    if sid not in _UL:
        pth = CLIPS + sid + '.mp4'
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', pth], capture_output=True, text=True).stdout) if os.path.exists(pth) else S[sid][3]
        a, b = TRIM.get(sid, (0.0, d - 0.08)); _UL[sid] = b - a
    return _UL[sid]
plan = []
for i, s in enumerate(RUN):
    nxt = SECS[i + 1]['a'] if i + 1 < len(SECS) else TL['total']
    w0 = s['a'] + (0.4 if i else 0.0); w1 = nxt - (2.0 if s['sid'] not in ('welcome',) else 0.0)
    if s['sid'] == 'cold': w1 = nxt - 2.4
    lines = s['lines']; seq = []
    if s['sid'] == 'welcome':
        l1, l2, ls, l3, l4 = [LN[k] for k in ('welcome_01', 'welcome_02', 'welcome_sci', 'welcome_03', 'welcome_04')]
        seq = [['SIGIL', s['a']], ['WE6', l1['a'] + 5.0], ['WE2', l2['a'] - 0.3], ['WE3', l2['a'] + l2['d'] / 2], ['WE4', ls['a'] - 0.3],
               ['LIFE', l3['a'] - 0.3], ['BOARD', l4['a'] - 0.3]]
    else:
        for j, l in enumerate(lines):
            mine = [x for x in shots.S if x[0] == l['key'] and x[2] in 'VHRG' and x[1] not in DROP]
            la = l['a'] - 0.3; lb = (lines[j + 1]['a'] - 0.3) if j + 1 < len(lines) else w1
            if not mine: continue
            wts = [USE(x[1]) for x in mine]; tot = sum(wts); t = la
            for x, wt in zip(mine, wts): seq.append([x[1], t]); t += (lb - la) * wt / tot
    seq[0][1] = w0
    for k, (sid, a) in enumerate(seq):
        b = seq[k + 1][1] if k + 1 < len(seq) else w1
        plan.append(dict(id=sid, a=a, b=b, sec=s['sid']))
# today: the clock graphic holds from today_02 through today_04
for p in plan:
    if p['id'] == 'TO3': p['b'] = LN['today_05']['a'] - 0.3
plan = [p for p in plan if not (p['sec'] == 'today' and p['id'] != 'TO3' and any(q['id'] == 'TO3' and q['a'] < p['a'] < q['b'] for q in plan))]
for k in range(len(plan) - 1):
    if plan[k]['sec'] == plan[k + 1]['sec']: plan[k]['b'] = plan[k + 1]['a']
# outro: exit rez on 'Simulation complete', wordmark hold, then a 20 s end screen with the sources card
ENDA = None
for p in plan:
    if p['id'] == 'OU2': p['b'] = LN['outro_02']['a'] + LN['outro_02']['d'] + 3.0; ENDA = p['b']
TOTAL = max(TL['total'], (ENDA or 0) + 20.0)
if ENDA: plan.append(dict(id='ENDS', a=ENDA, b=TOTAL, sec='outro'))
END = SECS[NS]['a'] if NS < len(SECS) else TOTAL
for p in plan: p['fa'] = int(round(p['a'] * FPS)); p['fb'] = int(round(p['b'] * FPS))
GFX = ('SIGIL', 'BOARD', 'LIFE', 'TO3', 'OU2')
# ---------------- helpers
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def frames(sid, n, spmax=1.0):
    """n frames of shot sid, slowed up to 1.8x to fill; never reversed or ping-ponged (stretch forward instead)."""
    path = CLIPS + sid + ".mp4"; tin, tout = TRIM.get(sid, (0.0, dur(path) - 0.08)); L = tout - tin; sp = min(1.8 / spmax, max(1.0, n / FPS / L))
    z = ZOOM.get(sid, 1.0); zc = f'crop=iw/{z}:ih/{z},' if z != 1.0 else ''
    fl = 'hflip,' if sid in HFLIP else ''
    vf = f'{zc}{fl}setpts={sp:.4f}*PTS,fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},{G}'
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{tin:.3f}', '-t', f'{L:.3f}', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    F = []
    while len(F) < n:
        buf = rd.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        F.append(cv2.imencode('.jpg', np.frombuffer(buf, np.uint8).reshape(H, W, 3), [cv2.IMWRITE_JPEG_QUALITY, 95])[1])
    rd.stdout.close(); rd.wait()
    if len(F) >= n: return F[:n]
    return [F[min(len(F) - 1, int(i * len(F) / n))] for i in range(n)]
yy, xx = np.mgrid[:H, :W]
GRID = (((xx % 48) < 1) | ((yy % 48) < 1)).astype(np.float32)
def simspace(t):
    base = np.zeros((H, W, 3), np.float32); base[:] = (4, 10, 18)
    g = np.roll(GRID, int(t * 6) % 48, axis=1) * 0.18
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2); glow = np.exp(-r * r / 0.08) * 22
    base += g[..., None] * np.array([90, 200, 230]) + glow[..., None] * np.array([0.4, 1.0, 1.2])
    return np.clip(base, 0, 255).astype(np.uint8)
SIM = [simspace(i / FPS) for i in range(48)]
del yy, xx, GRID
WORDMARK = Image.open('/home/claude/an5/co2/wordmark.png').convert('RGBA')
def sim(i): return SIM[i % 48]
def text_img(txt, size, fill=(225, 250, 255), font=FB, glow=True):
    f = ImageFont.truetype(font, size); w = int(f.getlength(txt)) + size; im = Image.new('RGBA', (w, int(size * 1.5)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((size // 2, size // 4), txt, font=f, fill=fill + (255,))
    if glow:
        g = im.filter(ImageFilter.GaussianBlur(size / 8)); g2 = Image.new('RGBA', im.size, (120, 230, 255, 0)); g2.putalpha(g.getchannel('A').point(lambda v: int(v * .7)))
        im = Image.alpha_composite(g2, im)
    return im
def paste(fr, im, x, y, a=1.0):
    if a <= 0: return fr
    h, w = im.height, im.width; x, y = int(x), int(y)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return fr
    arr = np.asarray(im, np.float32)[y0 - y:y1 - y, x0 - x:x1 - x]; al = arr[..., 3:4] / 255 * min(1.0, a)
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - al) + arr[..., :3] * al).astype(np.uint8); return fr
def hourglass(s):
    ic = simfx.icon('clock', s); im = Image.new('RGBA', (s, s), (150, 240, 255, 0)); im.putalpha(ic); return im
def stamp_img(txt):
    hg = hourglass(130); t = text_img(txt, 140); im = Image.new('RGBA', (hg.width + 30 + t.width, max(hg.height, t.height)), (0, 0, 0, 0))
    im.alpha_composite(hg, (0, (im.height - hg.height) // 2)); im.alpha_composite(t, (hg.width + 10, (im.height - t.height) // 2)); return im
@lru_cache(maxsize=64)
def circle_thumb(path, s=76):
    im = Image.open(path).convert('RGB'); m = min(im.size); im = im.crop(((im.width - m) // 2, (im.height - m) // 2, (im.width + m) // 2, (im.height + m) // 2)).resize((s, s))
    mk = Image.new('L', (s, s), 0); ImageDraw.Draw(mk).ellipse((0, 0, s - 1, s - 1), fill=255); out = Image.new('RGBA', (s, s)); out.paste(im, (0, 0), mk)
    ImageDraw.Draw(out).ellipse((0, 0, s - 1, s - 1), outline=(150, 240, 255, 255), width=3); return out
TCOL = {'S': (255, 205, 70), 'A': (120, 220, 120), 'B': (110, 200, 230), 'C': (170, 170, 230), 'D': (230, 170, 110), 'F': (230, 90, 90)}
def board_img(placed, new=None, p=1.0, glowS=0.0):
    rows = 'SABCDF'; rh = 96; wdt = 760; im = Image.new('RGBA', (wdt, rh * 6 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FB, 62)
    for k, r in enumerate(rows):
        y = 10 + k * rh; col = TCOL[r]
        d.rounded_rectangle((0, y, wdt, y + rh - 12), 14, fill=(8, 18, 30, 200), outline=(60, 110, 140, 200), width=2)
        d.rounded_rectangle((0, y, 108, y + rh - 12), 14, fill=col + (235,)); d.text((28, y + 2), r, font=f, fill=(10, 14, 20, 255))
        if r == 'S' and glowS > 0: d.rounded_rectangle((-2, y - 2, wdt + 2, y + rh - 10), 16, outline=(255, 215, 90, int(255 * glowS)), width=4)
        xs = 128
        for e in placed:
            if TIER[e] != r or e == new: continue
            im.alpha_composite(circle_thumb(ICON_SRC[e]), (xs, y + 4)); xs += 88
        if new and TIER[new] == r:
            th = circle_thumb(ICON_SRC[new]); ty = y + 4 + int((1 - p) * -300)
            if ty > -70: im.alpha_composite(th, (xs, max(0, ty)))
    return im
@lru_cache(maxsize=64)
def hud_img(st, a=1.0):
    s = 46; im = Image.new('RGBA', (s * 5 + 4 * 22 + 40, s + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 14, fill=(6, 14, 24, int(150 * a)))
    COL = {'g': (90, 220, 120), 'a': (240, 190, 70), 'r': (240, 80, 70)}
    for k, c in enumerate(st):
        x = 20 + k * (s + 22); y = 20; col = COL[c] + (int(255 * a),)
        g = Image.new('L', (s, s), 0); gd = ImageDraw.Draw(g); w = 4
        if k == 0:
            for j, yy_ in enumerate((.3, .5, .7)): gd.line((s * .1, s * yy_, s * (.9 - .15 * j), s * yy_), fill=255, width=w)
        elif k == 1:
            gd.rounded_rectangle((s * .4, s * .05, s * .6, s * .65), s * .1, outline=255, width=w); gd.ellipse((s * .28, s * .55, s * .72, s * .98), fill=255)
        elif k == 2:
            gd.polygon([(s * .5, s * .05), (s * .2, s * .6), (s * .8, s * .6)], fill=255); gd.ellipse((s * .2, s * .38, s * .8, s * .98), fill=255)
        elif k == 3:
            gd.ellipse((s * .15, s * .25, s * .85, s * .95), fill=255); gd.line((s * .5, s * .28, s * .6, s * .05), fill=255, width=w)
        else:   # danger: warning triangle
            gd.polygon([(s * .5, s * .06), (s * .95, s * .92), (s * .05, s * .92)], outline=255, width=w); gd.line((s * .5, s * .36, s * .5, s * .64), fill=255, width=w); gd.ellipse((s * .45, s * .72, s * .55, s * .82), fill=255)
        c_ = Image.new('RGBA', (s, s), col); c_.putalpha(g.point(lambda v: int(v * a))); im.alpha_composite(c_, (x, y))
    return im
@lru_cache(maxsize=256)
def bug_img(year):
    sg = simfx.sigil(44); t = text_img(gfx4.yr_txt(year), 30, fill=(220, 240, 250), font=FM, glow=False)
    im = Image.new('RGBA', (44 + 40 + t.width, 50), (0, 0, 0, 0)); im.alpha_composite(sg, (0, 3))
    ImageDraw.Draw(im).ellipse((56, 19, 68, 31), fill=(255, 90, 80, 220)); im.alpha_composite(t, (70, 2)); return im
@lru_cache(maxsize=64)
def chip_img(txt):
    f = ImageFont.truetype(FM, 28); w = int(f.getlength(txt)) + 78; im = Image.new('RGBA', (w, 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 49), 10, fill=(6, 14, 24, 150))
    d.rectangle((14, 12, 31, 38), outline=(150, 240, 255, 230), width=2); d.line((18, 19, 27, 19), fill=(150, 240, 255, 230), width=2); d.line((18, 26, 27, 26), fill=(150, 240, 255, 230), width=2)
    d.text((46, 8), txt, font=f, fill=(240, 248, 252, 217)); return im
def src_col():
    f = ImageFont.truetype(FM, 30); rows = SOURCES; lh = 58
    im = Image.new('RGBA', (int(max(f.getlength(r) for r in rows)) + 90, 90 + lh * len(rows)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((14, 12, 40, 50), outline=(150, 240, 255, 230), width=3); d.line((20, 23, 34, 23), fill=(150, 240, 255, 230), width=3); d.line((20, 33, 34, 33), fill=(150, 240, 255, 230), width=3)
    for i, r in enumerate(rows): d.text((14, 90 + i * lh), r, font=f, fill=(235, 245, 250, 225))
    return im
def watch_patch(fr, num):
    a = fr.astype(np.int16); m = (a[:, :, 1] > 190) & (a[:, :, 2] > 200) & ((a[:, :, 2] - a[:, :, 0]) > 40)
    lab, n = ndi.label(m)
    if n == 0: return fr
    sz = ndi.sum(m, lab, range(1, n + 1)); k = int(np.argmax(sz)) + 1
    if sz[k - 1] < 300: return fr
    mk = ndi.binary_fill_holes(ndi.binary_closing(lab == k, iterations=5)); ys, xs = np.nonzero(mk)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); bw, bh = x1 - x0, y1 - y0
    t = text_img(num, max(14, int(bh * 0.42)), fill=(10, 40, 55), glow=False)
    sc = min(bw * 0.86 / t.width, bh * 0.7 / t.height); t = t.resize((max(1, int(t.width * sc)), max(1, int(t.height * sc))))
    lay = np.zeros((H, W, 4), np.float32); tx, ty = int(x0 + (bw - t.width) / 2), int(y0 + (bh - t.height) / 2)
    tt = np.asarray(t, np.float32); h_, w_ = tt.shape[:2]; lay[ty:ty + h_, tx:tx + w_] = tt[:H - ty, :W - tx][:h_, :w_]
    al = lay[..., 3:4] / 255 * mk[..., None]
    return (fr * (1 - al) + lay[..., :3] * al).astype(np.uint8)
def hit(e, t): return t - 1.0 / FPS < e <= t
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
# ---------------- life meter: tree, animal, fish, microbe
def life_states(t):
    st = ['on'] * 4
    def la(k): return LN[k]['a']
    if 'pan_08' in LN and la('pan_08') <= t < SA['pan']['a'] + SA['pan']['dur']: st[1] = 'flick'
    if t >= la('oxy_04'): st[0] = 'grey'
    if t >= la('oxy_04') + 1.6: st[1] = 'grey'
    if t >= la('sea_03') + 0.8: st[2] = 'grey'
    if la('last_08') <= t < la('last_09'): st[3] = 'flick'
    if t >= la('last_09') + 0.6: st[3] = 'grey'
    if t >= SA['today']['a']:   # back to today: the icons light up one by one on 'every icon is green'
        u = t - la('today_01') - 1.0; st = [min(1.0, max(0.0, (u - 0.5 * k) / 0.5)) for k in range(4)]
    return st
def year_at(t, sec):
    if sec == 'end':   # the Sun swells: the clock runs from +5 to +7.6 billion through end_03 and stops as Earth is pulled in
        a3, a4 = LN['end_03']['a'], LN['end_04']['a']
        if t < a3: return 5000000000
        return min(7600000000, 5000000000 + int(ease((t - a3) / (a4 - a3)) * 2.6e9) // 10000000 * 10000000)
    return YEAR[sec]
XCARDS = [(1.0, 1000000000), (LN['end_04']['a'] - 0.2, 7600000000)]   # extra era cards: cold-open arrival, the Sun's last number
# ---------------- render
NF = int(round(END * FPS)); placed = ['today']
PART = (float(args[args.index('--part') + 1]), float(args[args.index('--part') + 2])) if '--part' in args else None
F0, F1 = (int(round(PART[0] * FPS)), min(NF, int(round(PART[1] * FPS)))) if PART else (0, NF)
for T, a_s, b_s in [(SECS[i]['a'], SECS[i - 1]['sid'], SECS[i]['sid']) for i in range(1, NS)]:
    if T < F0 / FPS and a_s in TIER and a_s not in placed: placed.append(a_s)
bounds = []
for i in range(1, NS + (1 if NS < len(SECS) else 0)):
    if i < len(SECS): bounds.append((SECS[i]['a'], SECS[i - 1]['sid'], SECS[i]['sid']))
VOUT = OUT if PART else 'build/_v.mp4'
cache = {}
def shot_frame(p, f):
    if p['id'] in GFX: return None
    key = p['id']; src = 'TO6' if key == 'ENDS' else key
    if key not in cache:
        for k in list(cache):
            if k not in [q['id'] for q in plan if q['fa'] - 12 <= f <= q['fb'] + 2]: del cache[k]
        import gc; gc.collect()
        n = p['fb'] - p['fa'] + 4; cache[key] = frames(src, n, 0.3 if key == 'ENDS' else 1.0)
    F = cache[key]; i = min(len(F) - 1, max(0, f - p['fa'])); return cv2.imdecode(F[i], cv2.IMREAD_COLOR)
def frame_of(q, f):
    fr = shot_frame(q, f); return sim(f).copy() if fr is None else fr
def active(f): return [p for p in plan if p['fa'] <= f < p['fb']]
SCALE = int(args[args.index('--scale') + 1]) if '--scale' in args else None
OW, OH = (SCALE, SCALE * 9 // 16) if SCALE else (W, H)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        *(['-vf', f'scale={OW}:{OH}:flags=lanczos'] if SCALE else []),
                        '-c:v', 'libx264', '-crf', '18' if not SCALE else '21', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', VOUT + '.tmp.mp4'], stdin=subprocess.PIPE)
hud_state = {}; sfx = []
STAMPS = {s: stamp_img(STAMP[s]) for s in STAMP}
SRC_COL = src_col()
CARDS = {s: gfx4.era_card(gfx4.yr_txt(YEAR[s]), back=(s == 'today'), size=150) for s in CARD}
CARDS.update({y: gfx4.era_card(gfx4.yr_txt(y), size=150) for _, y in XCARDS})
BUGXY = (40, 20)
if '--audio-only' in args: F1 = F0
for f in range(F0, F1):
    t = f / FPS; ps = active(f); p = ps[0] if ps else None; sec = p['sec'] if p else RUN[-1]['sid']
    if p is None: fr = sim(f).copy()
    elif p['id'] == 'SIGIL':   # wordmark sting on black as Isla says the name, then cross to the sofa
        u = t - LN['welcome_01']['a'] + 0.5; fr = np.zeros((H, W, 3), np.uint8)
        fr = paste(fr, WORDMARK, 0, 0, ease(u / 1.2))
        nx = [q for q in plan if q['fa'] == p['fb']][0]
        if p['fb'] - f <= 19: a_ = 1 - (p['fb'] - f) / 19; fr = (fr * (1 - a_) + frame_of(nx, nx['fa']) * a_).astype(np.uint8)
    elif p['id'] == 'LIFE':    # the four life icons, big, over sim space; they then shrink into the corner under the bug
        u = t - p['a']; prv = [q for q in plan if q['fb'] == p['fa']][0]
        fr = simfx.rez(frame_of(prv, prv['fb'] - 1), sim(f), ease(u / 0.8)) if u < 0.8 else sim(f).copy()
        big = gfx4.life_img(['on'] * 4, t, s=150, gap=60)
        k = ease((t - (p['b'] - 0.9)) / 0.7); sc = 1 - k * (1 - 40 / 150)
        im = big.resize((max(1, int(big.width * sc)), max(1, int(big.height * sc))))
        x = (W - im.width) / 2 * (1 - k) + 40 * k; y = (H - im.height) / 2 * (1 - k) + 78 * k
        pop = [ease((u - 0.6 - 0.45 * j) / 0.3) for j in range(4)]
        if u < 2.8:   # icons light up one by one
            big = gfx4.life_img([pop[j] for j in range(4)], t, s=150, gap=60); im = big.resize((max(1, int(big.width * sc)), max(1, int(big.height * sc))))
        fr = paste(fr, im, x, y, ease((u - 0.5) / 0.4))
        if hit(p['a'], t): sfx.append((p['a'], 'sfx/derez.mp3', -6))
    elif p['id'] == 'BOARD':   # 'Today already has the top spot': the board with today in S, S row glowing
        u = t - p['a']; fr = sim(f).copy(); bd = board_img(placed[:1], glowS=0.5 + 0.5 * math.sin(u * 4))
        fr = paste(fr, bd, W / 2 - bd.width / 2, H / 2 - bd.height / 2, ease(u / 0.6))
    elif p['id'] == 'TO3':     # Earth's story as one day
        u = t - p['a']; prv = [q for q in plan if q['fb'] == p['fa']][0]
        fr = simfx.rez(frame_of(prv, prv['fb'] - 1), sim(f), ease(u / 0.8)) if u < 0.8 else sim(f).copy()
        a2, a3, a4 = LN['today_02']['a'], LN['today_03']['a'], LN['today_04']['a']
        NOW = 4.54 / 12.1 * 24; ANI = (4.54 - 0.62) / 12.1 * 24; OXY = 5.54 / 12.1 * 24
        if t < a3: hh = 24 * ease((t - a2 - 1.0) / 5.0)                       # one full day: formation to the Sun's end
        elif t < a4: hh = ANI * ease((t - a3) / 1.0) + (OXY - ANI) * ease((t - a3 - 2.2) / 1.6)
        else: hh = OXY + (NOW - OXY) * ease((t - a4 - 0.2) / 1.4)
        marks = [(24, 'sun', ease((t - a2 - 5.5) / 0.4)), (ANI, 'animal', ease((t - a3 - 0.2) / 0.4)), (OXY, 'o2', ease((t - a3 - 3.2) / 0.4)),
                 (0, f'arc:{ANI:.2f}-{OXY:.2f}', ease((t - a4 - 0.2) / 0.8)), (NOW, 'now', ease((t - a4 - 2.6) / 0.4))]
        ro = None
        if t >= a3:
            ro = f'{int(hh)}:{int((hh % 1) * 60):02d}'
            if t >= a4 + 1.6: ro = '8:59'
        ck = gfx4.clock_img(hh, marks, ro, size=620, pulse=0.5 + 0.5 * math.sin(u * 5))
        fr = paste(fr, ck, W / 2 - ck.width / 2, H / 2 - ck.height / 2 - 40, ease((u - 0.4) / 0.5) * (1 - ease((t - (p['b'] - 0.5)) / 0.4)))
        if hit(p['a'], t): sfx.append((p['a'], 'sfx/derez.mp3', -6))
    elif p['id'] == 'OU2':     # exit rez: the world breaks into sim space, the wordmark fades up and away
        u = t - p['a']; prv = [q for q in plan if q['fb'] == p['fa']][0]
        fr = simfx.rez(frame_of(prv, prv['fb'] - 1), sim(f), ease(u / 1.0)) if u < 1.0 else sim(f).copy()
        fr = (fr * (1 - 0.85 * ease((u - 0.8) / 0.8))).astype(np.uint8)
        fr = paste(fr, WORDMARK, 0, 0, ease((u - 0.9) / 0.8))
    elif p['id'] == 'ENDS':    # end screen: dim slow orbit of today's Earth, sources scroll on the left, right half kept clear
        u = t - p['a']; fr = (shot_frame(p, f).astype(np.float32) * 0.32).astype(np.uint8)
        if u < 2.0:
            wm = paste((sim(f).astype(np.float32) * 0.15).astype(np.uint8), WORDMARK, 0, 0, 1 - ease(u / 1.4))
            k = ease(u / 2.0); fr = (wm.astype(np.float32) * (1 - k) + fr.astype(np.float32) * k).astype(np.uint8)
        fr = paste(fr, SRC_COL, 70, H - (u * 40) % (SRC_COL.height + H), ease(u / 1.0) * (1 - ease((t - (p['b'] - 0.8)) / 0.8)))
        fr = (fr * (1 - ease((t - (p['b'] - 0.6)) / 0.6))).astype(np.uint8)
    else:
        fr = shot_frame(p, f).copy()
        nx = [q for q in plan if q['fa'] == p['fb']]
        if nx and nx[0]['id'] not in GFX and S.get(p['id'], ' ' * 3)[2] == 'H' and S.get(nx[0]['id'], ' ' * 3)[2] in 'HR' and p['fb'] - f <= 10:
            a_ = 1 - (p['fb'] - f) / 10; fr = (fr * (1 - a_) + shot_frame(nx[0], nx[0]['fa']) * a_).astype(np.uint8)
        prv = [q for q in plan if q['fb'] == p['fa']]
        if prv and prv[0]['id'] in ('LIFE', 'TO3', 'BOARD') and t < p['a'] + 1.2:   # rez back into the world after a sim graphic
            fr = simfx.rez(sim(f), fr, ease((t - p['a']) / 1.2))
            if hit(p['a'], t): sfx.append((p['a'], 'sfx/rez_in.mp3', -6))
        if p['id'] in WATCH:
            mode, n0 = WATCH[p['id']]
            if mode == 'fixed': fr = watch_patch(fr, n0)
            else:
                el = int(t - p['a']); v = max(0, n0 - el) if mode == 'down' else n0 + el
                fr = watch_patch(fr, f'{v // 60}:{v % 60:02d}')
    # era transitions
    card = None
    for T, a_s, b_s in bounds:
        if T - 3.0 <= t < T + 3.4:
            if a_s == 'welcome':
                if t < T + 0.4 and t >= T - 0.8:
                    nxt = [q for q in plan if q['sec'] == b_s][0]
                    fr = simfx.rez(sim(f), frame_of(nxt, max(f, nxt['fa'])), ease((t - (T - 0.8)) / 1.2))
                    if hit(T - 0.8, t): sfx.append((T - 0.8, 'sfx/rez_in.mp3', -6))
                if b_s in CARD and t >= T + 0.2: card = (b_s, t - (T + 0.2))
                break
            u = t - (T - 3.0)
            if u < 1.0:
                fr = simfx.rez(fr, sim(f), ease(u))
                if hit(T - 3.0, t): sfx.append((T - 3.0, 'sfx/derez.mp3', -6))
            elif t < T + 0.4:
                fr = sim(f).copy(); v = t - (T - 2.0)
                if a_s in STAMP:
                    st = STAMPS[a_s]; sc = 1 + 0.25 * (1 - ease(v / 0.25)); im = st.resize((int(st.width * sc), int(st.height * sc)))
                    fr = paste(fr, im, W * (0.28 if a_s in TIER else 0.5) - im.width / 2, H / 2 - im.height / 2, ease(v / 0.2) * (1 - ease((t - (T + 0.1)) / 0.3)))
                    if hit(T - 2.0, t): sfx.append((T - 2.0, 'sfx/stamp.mp3', -4))
                if a_s in TIER:
                    if a_s not in placed: placed.append(a_s)
                    bd = board_img(placed, new=a_s, p=ease((v - 0.4) / 0.8)); fr = paste(fr, bd, W * 0.70 - bd.width / 2, H / 2 - bd.height / 2, ease((v - 0.2) / 0.3) * (1 - ease((t - (T + 0.1)) / 0.3)))
                    if hit(T - 1.6, t): sfx.append((T - 1.6, 'sfx/board.mp3', -8))
                if a_s == 'cold': fr = (fr * (1 - ease((t - (T - 0.6)) / 0.6))).astype(np.uint8)
            elif t < T + 1.6:
                if b_s != 'welcome':
                    nxt = [q for q in plan if q['sec'] == b_s][0]; B = frame_of(nxt, max(f, nxt['fa']))
                    fr = simfx.rez(sim(f), B, ease((t - (T + 0.4)) / 1.2))
                    if hit(T + 0.4, t): sfx.append((T + 0.4, 'sfx/rez_in.mp3', -6))
            if b_s in CARD and t >= T + 0.6: card = (b_s, t - (T + 0.6))
            break
    for tc, yc in XCARDS:
        if tc <= t < tc + 2.6: card = (yc, t - tc)
    inends = p is not None and p['id'] in ('ENDS', 'OU2')
    s0 = [s for s in RUN if s['a'] <= t][-1]
    # HUD checklist (below the bug and life meter)
    for k, l in LN.items():
        if k in HUDCH and abs(t - l['a']) < 0.5 / FPS: hud_state = dict(st=HUDCH[k], t=t)
    if s0['sid'] in HUD0 and abs(t - (s0['a'] + 3.6)) < 0.5 / FPS: hud_state = dict(st=HUD0[s0['sid']], t=t)
    if hud_state and not inends and s0['sid'] not in ('outro', 'end', 'welcome') and 0 <= t - hud_state['t'] < 3.8 and (p is None or p['id'] not in GFX):
        u = t - hud_state['t']; fr = paste(fr, hud_img(hud_state['st']), 40, 150 if t >= SA['welcome']['a'] else 80, ease(u / 0.3) * (1 - ease((u - 3.3) / 0.5)))
    # era card: big number on arrival, then it shrinks into the corner bug
    hide_bug = False
    if card is not None:
        cs, u = card; im0 = CARDS[cs]
        if u < 2.6:
            hide_bug = True; k = ease((u - 2.0) / 0.6); fin = bug_img(YEAR[cs] if isinstance(cs, str) else cs)
            sc = (1 + 0.12 * (1 - ease(u / 0.3))) * (1 - k) + (fin.height / im0.height) * k
            im = im0.resize((max(1, int(im0.width * sc)), max(1, int(im0.height * sc))))
            x = (W - im.width) / 2 * (1 - k) + (BUGXY[0] + 60) * k; y = (H - im.height) / 2 * (1 - k) + BUGXY[1] * k
            fr = paste(fr, im, x, y, ease(u / 0.25) * (1 - 0.6 * k))
    # corner bug + life meter (from the sofa shot in the welcome on)
    bug_on = (s0['sid'] == 'cold' and 1.0 <= t < SA['welcome']['a'] - 3.0) or (t >= SA['welcome']['a'] + 5.0 and s0['sid'] != 'cold')
    if bug_on and not inends and (p is None or p['id'] not in ('SIGIL',)):
        if not hide_bug: fr = paste(fr, bug_img(year_at(t, s0['sid'])), BUGXY[0], BUGXY[1], 0.85)
        if t >= LN['welcome_03']['a'] - 0.3 + 0.0 and not (p is not None and p['id'] == 'LIFE') and s0['sid'] != 'outro':
            fr = paste(fr, gfx4.life_img(life_states(t), t), 40, 78, 0.9)
    # source chips
    for k, off, txt in CHIPT:
        if k in LN:
            c0 = LN[k]['a'] + off
            if c0 <= t < c0 + 3.8: fr = paste(fr, chip_img(txt), 40, H - 90, ease((t - c0) / 0.4) * (1 - ease((t - c0 - 3.4) / 0.4)))
    enc.stdin.write(np.ascontiguousarray(fr).tobytes())
    if f % 480 == 0: print(f'{t:6.1f}s', flush=True)
enc.stdin.close(); enc.wait()
if '--audio-only' not in args: os.replace(VOUT + '.tmp.mp4', VOUT)
elif os.path.exists(VOUT + '.tmp.mp4'): os.remove(VOUT + '.tmp.mp4')
if PART:
    old = json.load(open('build/_sfx.json')) if os.path.exists('build/_sfx.json') else {}
    old[f'{PART[0]:.1f}'] = sfx; json.dump(old, open('build/_sfx.json', 'w')); print('part done', OUT); sys.exit(0)
# ---------------- audio
L = json.load(open('vo/lines.json')); inputs = []; filt = []; n = 0
def add(path, t, gain=0.0, extra=''):
    global n
    cp = 'clean/' + os.path.splitext(path)[0] + '.wav'
    if not path.startswith(('vo/', 'dub/', 'build/')) and os.path.exists(cp) and '--raw' not in args: path = cp
    inputs.extend(['-i', path]); d_ = int(t * 1000)
    filt.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo{extra},volume={gain}dB,adelay={d_}|{d_}[a{n}]'); n += 1
VOSHIFT = {}
for k_, d_ in VOSHIFT.items(): LN[k_]['a'] = LN[k_]['a'] + d_
json.dump(VOSHIFT, open('build/voshift.json', 'w'))
LANG = args[args.index('--lang') + 1] if '--lang' in args else None
PLACED = {}
if LANG:
    DL = {d['key']: d for d in json.load(open(f'dub/{LANG}/lines.json'))}
    for s_ in SECS:
        prev_end = -1.0
        for l_ in s_['lines']:
            a_ = max(LN[l_['key']]['a'], prev_end + 0.2); PLACED[l_['key']] = (round(a_, 3), DL[l_['key']]['dur']); prev_end = a_ + DL[l_['key']]['dur']
    json.dump(PLACED, open(f'dub/{LANG}/placed.json', 'w'))
for l in L:
    if l['key'] in LN and LN[l['key']]['a'] < END:
        if LANG: add(f"dub/{LANG}/{l['key']}.wav", PLACED[l['key']][0], 0.0)
        else: add(f"vo/{l['key']}.wav", LN[l['key']]['a'], 0.0)
NV = n
_ML = json.load(open('build/mus_lufs.json')) if os.path.exists('build/mus_lufs.json') else {}
def MUSN(k):
    if k not in _ML:
        f_ = f'clean/mus/{k}.wav' if os.path.exists(f'clean/mus/{k}.wav') else f'mus/{k}.mp3'
        o_ = subprocess.run(['ffmpeg', '-v', 'info', '-i', f_, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        _ML[k] = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o_)[-1]); json.dump(_ML, open('build/mus_lufs.json', 'w'))
    return -16.0 - _ML[k]
MUSC = 'acompressor=threshold=-26dB:ratio=3:attack=300:release=1500:makeup=1'
MUS = {'cold': 'm1', 'welcome': 'm2', 'ice': 'm3', 'afar': 'm4', 'med': 'm5', 'pan': 'm6', 'ecl': 'm7', 'oxy': 'm8', 'sea': 'm9', 'last': 'm10',
       'end': 'm11', 'today': 'm12', 'outro': 'm13'}
for s in RUN:
    if s['sid'] == 'outro' and ENDA:
        add('mus/m13.mp3', s['a'], -15.0 + MUSN('m13'), f",afade=t=out:st={ENDA - 1.5 - s['a']:.2f}:d=2.5")
        add('mus/m20.mp3', ENDA - 1.5, -17.0 + MUSN('m20') + 2.0, f",afade=t=in:d=2.5,afade=t=out:st={TOTAL - (ENDA - 1.5) - 3.0:.2f}:d=3.0"); continue
    if s['sid'] in MUS and os.path.exists(f"mus/{MUS[s['sid']]}.mp3"):
        add(f"mus/{MUS[s['sid']]}.mp3", s['a'], -15.0 + MUSN(MUS[s['sid']]), f",{MUSC},afade=t=out:st={max(0, s['dur'] - 1.5):.2f}:d=1.5")
AMB = {'cold': ['sd/e_heat_wind', 'sd/e_sea_boil'], 'ice': ['amb_snow', 'sd/e_cold_wind'], 'afar': ['sd/e_heat_wind', 'sd/e_water_flood'],
       'med': ['sd/e_river_flow', 'sd/e_morning_birds'], 'pan': ['sd/e_heat_wind', 'sd/e_sand_blow'], 'ecl': ['amb_dead', 'sd/e_trees_creak'],
       'oxy': ['sd/e_heat_wind', 'sd/e_sea_boil'], 'sea': ['sd/e_steam_vent', 'sd/e_sea_boil'], 'last': ['sd/e_bubbles_soft', 'sd/e_steam_vent'],
       'end': ['sd/e_space_drone'], 'today': ['amb_room']}
for s in RUN:
    for j, nm in enumerate(AMB.get(s['sid'], [])):
        d_ = s['dur'] - 2.0
        add(f"sfx/{nm}.mp3", max(0, s['a'] - 1.2), -16.0 - 4.0 * j, f",aloop=loop=-1:size=2e9,atrim=0:{d_:.2f},afade=t=in:d=1.5,afade=t=out:st={d_ - 1.5:.2f}:d=1.5")
add('/home/claude/an5/ep/sim/boot.mp3', SA['welcome']['a'] + 0.2, -6.0)
SFXG = {'sfx/derez.mp3': -4.0, 'sfx/rez_in.mp3': -5.0, 'sfx/board.mp3': -4.0}
EV = []
for T, a_s, b_s in bounds:
    if a_s == 'welcome': EV.append((T - 0.8, 'sfx/rez_in.mp3', -6))
    else:
        EV.append((T - 3.0, 'sfx/derez.mp3', -6))
        if a_s in STAMP: EV.append((T - 2.0, 'sfx/stamp.mp3', -4))
        if a_s in TIER: EV.append((T - 1.6, 'sfx/board.mp3', -8))
        if b_s != 'welcome': EV.append((T + 0.4, 'sfx/rez_in.mp3', -6))
    if b_s in CARD: EV.append((T + (0.2 if a_s == 'welcome' else 0.6), 'sfx/stamp.mp3', -9))
for tc, _ in XCARDS: EV.append((tc, 'sfx/stamp.mp3', -9))
for p in plan:
    if p['id'] in ('LIFE', 'TO3'): EV += [(p['a'], 'sfx/derez.mp3', -6), (p['b'], 'sfx/rez_in.mp3', -6)]
    if p['id'] == 'OU2': EV += [(p['a'], 'sfx/derez.mp3', -6), (LN['outro_02']['a'] + 0.3, 'sfx/sim_complete.mp3', -11), (p['b'] - 0.2, 'sfx/derez.mp3', -12)]
for t_, pth, g in EV:
    if t_ < END: add(pth, t_, g + SFXG.get(pth, 0.0), ',lowpass=f=5000')
SFXB = SUBB = None
if os.path.exists('build/sfx_bus.wav') and '--no-sfx' not in args:
    SFXB = n; add('build/sfx_bus.wav', 0.0, 3.0)
    if os.path.exists('build/sub_bus.wav'): SUBB = n; add('build/sub_bus.wav', 0.0, 3.0)
mix_v = ''.join(f'[a{i}]' for i in range(NV)); OI = [i for i in range(NV, n) if i not in (SFXB, SUBB)]; mix_o = ''.join(f'[a{i}]' for i in OI)
extra_in = ''.join(f'[a{i}]' for i in (SFXB, SUBB) if i is not None)
fc = ';'.join(filt) + f';{mix_v}amix=inputs={NV}:normalize=0,apad,atrim=0:{END:.3f}[vx];{mix_o}{extra_in}amix=inputs={len(OI) + sum(1 for i in (SFXB, SUBB) if i is not None)}:normalize=0,apad,atrim=0:{END:.3f}[fx]'
AW = f'build/_a_{LANG}.wav' if LANG else 'build/_a.wav'
RAW = AW[:-4] + '_raw.wav'; SFX_ = AW[:-4] + '_fx.wav'; SVO_ = AW[:-4] + '_vo.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[fx]', '-ar', '48000', '-c:a', 'pcm_f32le', SFX_,
                '-map', '[vx]', '-ar', '48000', '-c:a', 'pcm_f32le', SVO_], check=True)
import mix3; mix3.mix(SFX_, SVO_, RAW, stems='--stems' in args)
os.remove(SFX_); os.remove(SVO_)
o = subprocess.run(['ffmpeg', '-v', 'info', '-i', RAW, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]); gdb = -13.4 - I
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', RAW, '-af', f'volume={gdb:.2f}dB,alimiter=limit={os.environ.get("LIMIT", "0.8")}:attack=3:release=60:level=disabled',
                '-ar', '48000', '-c:a', 'pcm_s16le', AW], check=True); os.remove(RAW); print('mix gain', round(gdb, 2))
if LANG or '--track' in args:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', AW, '-c:a', 'aac', '-b:a', '256k', OUT], check=True); os.remove(AW); print('done', OUT); sys.exit(0)
VIN = args[args.index('--video') + 1] if '--video' in args else 'build/_v.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VIN, '-i', AW, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', OUT + '.tmp.mp4'], check=True)
os.replace(OUT + '.tmp.mp4', OUT); print('done', OUT)
