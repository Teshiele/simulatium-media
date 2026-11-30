"""Ep 3 compositor. Shots from shots.py placed on the narration timeline (timeline.json); era changes use the sim transition
(full-frame derez into sim space -> survival stamp -> tier board -> rez into the next world); HUD checklist, corner year bug,
watch-face numbers, source chips; audio = Isla + score + ambience + sim SFX, -14 LUFS.
Usage: python3 build3.py OUT.mp4 --to SECTION   (renders from the start through SECTION)"""
import sys, os, json, subprocess, math, re, numpy as np
sys.path.insert(0, '/home/claude/an5/ep'); sys.path.insert(0, '/home/claude/an5/ep3')
os.chdir('/home/claude/an5/ep3')
import simfx, shots
import scipy.ndimage as ndi, cv2
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1920, 804, 24
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; FM = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
G = "eq=contrast=1.05:saturation=1.06:gamma=0.98,vignette=PI/5.5"
TL = json.load(open('timeline.json')); SECS = TL['sections']; SA = {s['sid']: s for s in SECS}
LN = {l['key']: l for s in SECS for l in s['lines']}
args = sys.argv[1:]; OUT = args[0]; LAST = args[args.index('--to') + 1] if '--to' in args else SECS[-1]['sid']
NS = [s['sid'] for s in SECS].index(LAST) + 1; RUN = SECS[:NS]
END = SECS[NS]['a'] if NS < len(SECS) else TL['total']
CLIPS = 'build/clips/'
# ---------------- per-era data (numbers and icons only on screen)
YEAR = {'cold': -4400000000, 'welcome': -4400000000, 'had': -4400000000, 'arc': -3000000000, 'snow': -700000000, 'cam': -520000000,
        'sil': -425000000, 'dev': -375000000, 'carb': -305000000, 'perm': -255000000, 'dying': -249000000, 'jur': -150000000,
        'cret': -67000000, 'ast': -66000000, 'pal': -59000000, 'lucy': -3200000, 'ice': -20000, 'today': 0, 'outro': 0}
STAMP = {'cold': '0:09', 'had': '0:09', 'arc': '2:00', 'snow': '5:00', 'cam': '36:00:00', 'sil': '21d', 'dev': '28d', 'carb': '120d',
         'perm': '14d', 'dying': '6:00:00', 'jur': '14d', 'ast': '1:00:00', 'pal': '90d', 'lucy': '365d+', 'ice': '∞'}
TIER = {'had': 'F', 'arc': 'F', 'snow': 'F', 'cam': 'D', 'sil': 'C', 'dev': 'C', 'carb': 'B', 'perm': 'C', 'dying': 'F', 'jur': 'C',
        'ast': 'F', 'pal': 'B', 'lucy': 'A', 'ice': 'S'}
ICON_SRC = {'had': 'bible/10301489.jpg', 'arc': 'bible/10301506.jpg', 'snow': 'bible/10301523.jpg', 'cam': 'bible/10301552.jpg',
            'sil': 'bible/10303143.jpg', 'dev': 'bible/10303179.jpg', 'carb': 'bible/10304531.jpg', 'perm': 'bible/10309563.jpg',
            'dying': 'bible/10301575.jpg', 'jur': 'bible/10301758.jpg', 'ast': 'bible/10301733.jpg', 'pal': 'bible/10301630.jpg',
            'lucy': 'bible/10301626.jpg', 'ice': 'build/kf/IC5.jpg'}
# HUD: (air, heat, water, food, predator); g/a/r. Changes keyed to lines.
HUD0 = {'cold': 'rrrrg', 'had': 'rrrrg', 'arc': 'gggag', 'snow': 'aragg', 'cam': 'agaga', 'sil': 'aggrg', 'dev': 'aggag',
        'carb': 'gggag', 'perm': 'gaagg', 'dying': 'rrrrg', 'jur': 'ggaag', 'cret': 'gggag', 'ast': 'ggggg', 'pal': 'grggg',
        'lucy': 'ggaag', 'ice': 'grgag', 'today': 'ggggg'}
HUDCH = {'cold_04': 'rrrrg', 'arc_05': 'rggag', 'snow_05': 'rragg', 'dev_05': 'aggar', 'carb_07': 'grgaa', 'perm_03': 'gaagr',
         'cret_03': 'gggar', 'ast_11': 'arrrg', 'pal_04': 'grggr', 'lucy_06': 'ggaar', 'ice_04': 'gaggg'}
CHIPS = [('welcome_sci', 4.5, 'Catling & Zahnle · Science Advances · 2020'), ('had_01', 6.5, 'Wilde et al. · Nature · 2001'),
         ('had_02', 1.0, 'Zahnle et al. · Space Science Reviews · 2007'), ('arc_05', 3.5, 'Catling & Zahnle · Science Advances · 2020'),
         ('arc_06', 4.0, 'OSHA Safety Bulletin · 2004')]
CUECHIPS = [('snow_02', 'minus fifty', 'Hoffman et al. · Science Advances · 2017'), ('cam_05', 'how much oxygen', 'Stockey et al. · Nature Geoscience · 2024'),
            ('sil_02', 'first true plants', 'Edwards et al. · Nature · 1992'), ('dev_05', 'closer to four', 'Engelman · Diversity · 2023'),
            ('carb_02', 'a third of every breath', 'Glasspool & Scott · Nature Geoscience · 2010'), ('perm_03', 'Three metres', 'Kammerer et al. · Current Biology · 2023'),
            ('dying_04', 'forty degrees', 'Sun et al. · Science · 2012'), ('jur_03', 'dinosaur teeth', 'Feng et al. · PNAS · 2025'),
            ('ast_05', 'a hundred and eighty', 'Schulte et al. · Science · 2010'), ('ast_14', 'pulls you out', 'Melosh et al. · Nature · 1990'),
            ('pal_04', 'Thirteen metres', 'Head et al. · Nature · 2009'), ('lucy_04', 'a million years', 'Johanson & White · Science · 1979'),
            ('today_04', 'same pattern', 'Shubin, Daeschler & Jenkins · Nature · 2006')]
_LT = {l['key']: l for l in json.load(open('vo/lines.json'))}
for k, cue, txt in CUECHIPS:   # word-cued: position of the cue in the line text, scaled to the spoken duration
    tx = _LT[k]['text'].split('] ', 1)[-1]; CHIPS.append((k, max(0.0, tx.lower().index(cue.lower()) / len(tx) * _LT[k]['dur'] - 0.2), txt))
SOURCES = [c[2] for c in CHIPS[1:]]
TRIM = {'OU2': (0.0, 1.4), 'CB3': (0.0, 3.4), 'CO2': (0.0, 4.6), 'CO5': (0.0, 3.9), 'AR10': (0.0, 4.3), 'CO3': (3.2, 7.9),
        'SN7': (1.8, 7.9), 'DE6': (0.0, 4.6), 'CB6': (0.0, 4.2), 'DE9': (0.0, 5.6), 'JU1': (1.4, 5.9), 'CR1': (0.0, 3.4), 'LU2': (3.0, 5.9), 'TO4': (0.0, 5.2), 'TO6': (2.4, 5.9), 'JU4b': (0.0, 4.6)}   # QA: avoid melted face, push into head, sole to camera, finger
ZOOM = {'HA2': 1.35, 'AS6': 1.12}   # letterboxed keyframe
WATCH = {'CO6': ('down', 9), 'AR10': ('up', 118), 'SN9': ('up', 293), 'SI8': ('fixed', '21d'), 'DE10': ('fixed', '28d')}   # watch display numbers on these shots
# ---------------- schedule
S = {x[1]: x for x in shots.norm(shots.S, {k: v['d'] for k, v in LN.items()})}
def sec_of(line): return line.split('_')[0]
DROP = {'AS18'}   # cut at QA: the early pull-out (AS18b) derezzes straight from AS17
plan = []   # dict(id, a, b, kind)
for i, s in enumerate(RUN):
    nxt = SECS[i + 1]['a'] if i + 1 < len(SECS) else TL['total']
    w0 = s['a'] + (0.4 if i else 0.0); w1 = nxt - (2.0 if s['sid'] not in ('welcome',) else 0.0)
    if s['sid'] == 'cold': w1 = nxt - 2.4
    lines = s['lines']; seq = []
    for j, l in enumerate(lines):
        mine = [x for x in shots.S if x[0] == l['key'] and x[2] in 'VHRG' and x[1] not in DROP]
        if l['key'] == 'today_04': mine.sort(key=lambda x: x[1] != 'TO4b')
        if s['sid'] == 'welcome': continue
        la = l['a'] - 0.3; lb = (lines[j + 1]['a'] - 0.3) if j + 1 < len(lines) else w1
        if not mine: continue
        wts = [S[x[1]][3] for x in mine]; tot = sum(wts); t = la
        for x, wt in zip(mine, wts): seq.append([x[1], t]); t += (lb - la) * wt / tot
    if s['sid'] == 'welcome':
        l1, ls, l2, l3 = [LN[k] for k in ('welcome_01', 'welcome_sci', 'welcome_02', 'welcome_03')]
        seq = [['SIGIL', s['a']], ['WE3', s['a'] + 5.6], ['WE2', (s['a'] + 5.6 + l2['a'] - 0.3) / 2], ['BOARD', l2['a'] - 0.3], ['WE5', l3['a'] - 0.4]]
    seq[0][1] = w0
    for k, (sid, a) in enumerate(seq):
        b = seq[k + 1][1] if k + 1 < len(seq) else w1
        plan.append(dict(id=sid, a=a, b=b, sec=s['sid']))
# outro: exit rez on 'Simulation complete', then the 20 s end screen with the sources card
for p in plan:
    if p['id'] == 'OU3': p['b'] = LN['outro_03']['a'] + LN['outro_03']['d'] + 3.0; ENDA = p['b']   # Tesh 30 Nov: hold the wordmark, then dissolve into the credits
if any(p['id'] == 'OU3' for p in plan): plan.append(dict(id='ENDS', a=ENDA, b=TL['total'], sec='outro'))
for p in plan: p['fa'] = int(round(p['a'] * FPS)); p['fb'] = int(round(p['b'] * FPS))
# ---------------- helpers
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def frames(sid, n, spmax=1.5):
    """n frames of shot sid: slowed up to 1.5x to fill, then ping-pong for scenery; centre-cropped to 2.39:1."""
    path = CLIPS + sid + '.mp4'; tin, tout = TRIM.get(sid, (0.0, dur(path) - 0.08)); L = tout - tin; sp = min(1.5 / spmax, max(1.0, n / FPS / L))
    z = ZOOM.get(sid, 1.0); zc = f'crop=iw/{z}:ih/{z},' if z != 1.0 else ''
    vf = f'{zc}setpts={sp:.4f}*PTS,fps={FPS},scale={W}:-2:flags=lanczos,crop={W}:{H}:0:(ih-{H})/2,{G}'
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{tin:.3f}', '-t', f'{L:.3f}', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    F = []
    while len(F) < n:
        buf = rd.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        F.append(cv2.imencode('.jpg', np.frombuffer(buf, np.uint8).reshape(H, W, 3), [cv2.IMWRITE_JPEG_QUALITY, 96])[1])
    rd.stdout.close(); rd.wait()
    if len(F) >= n: return F[:n]
    idx = []; k = 0; d = 1
    while len(idx) < n:
        idx.append(k); k += d
        if k >= len(F) or k < 0: d = -d; k += 2 * d
    return [F[i] for i in idx]
yy, xx = np.mgrid[:H, :W]
GRID = (((xx % 48) < 1) | ((yy % 48) < 1)).astype(np.float32)
def simspace(t):
    base = np.zeros((H, W, 3), np.float32); base[:] = (4, 10, 18)
    g = np.roll(GRID, int(t * 6) % 48, axis=1) * 0.18
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2); glow = np.exp(-r * r / 0.08) * 22
    base += g[..., None] * np.array([90, 200, 230]) + glow[..., None] * np.array([0.4, 1.0, 1.2])
    return np.clip(base, 0, 255).astype(np.uint8)
SIM = [simspace(i / FPS) for i in range(48)]
WORDMARK = Image.open('/home/claude/an5/co2/wordmark.png').convert('RGBA').crop((0, (1080 - H) // 2, W, (1080 - H) // 2 + H))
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
    arr = np.asarray(im, np.float32)[y0 - y:y1 - y, x0 - x:x1 - x]; al = arr[..., 3:4] / 255 * a
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - al) + arr[..., :3] * al).astype(np.uint8); return fr
# --- graphics
def hourglass(s):
    ic = simfx.icon('clock', s); im = Image.new('RGBA', (s, s), (150, 240, 255, 0)); im.putalpha(ic); return im
def stamp_img(txt):
    hg = hourglass(110); t = text_img(txt, 120); im = Image.new('RGBA', (hg.width + 30 + t.width, max(hg.height, t.height)), (0, 0, 0, 0))
    im.alpha_composite(hg, (0, (im.height - hg.height) // 2)); im.alpha_composite(t, (hg.width + 10, (im.height - t.height) // 2)); return im
@lru_cache(maxsize=64)
def circle_thumb(path, s=64):
    im = Image.open(path).convert('RGB'); m = min(im.size); im = im.crop(((im.width - m) // 2, (im.height - m) // 2, (im.width + m) // 2, (im.height + m) // 2)).resize((s, s))
    mk = Image.new('L', (s, s), 0); ImageDraw.Draw(mk).ellipse((0, 0, s - 1, s - 1), fill=255); out = Image.new('RGBA', (s, s)); out.paste(im, (0, 0), mk)
    ImageDraw.Draw(out).ellipse((0, 0, s - 1, s - 1), outline=(150, 240, 255, 255), width=3); return out
TCOL = {'S': (255, 205, 70), 'A': (120, 220, 120), 'B': (110, 200, 230), 'C': (170, 170, 230), 'D': (230, 170, 110), 'F': (230, 90, 90)}
def board_img(placed, new=None, p=1.0, glowS=0.0):
    rows = 'SABCDF'; rh = 80; wdt = 620; im = Image.new('RGBA', (wdt, rh * 6 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FB, 52)
    for k, r in enumerate(rows):
        y = 10 + k * rh; col = TCOL[r]
        d.rounded_rectangle((0, y, wdt, y + rh - 10), 12, fill=(8, 18, 30, 200), outline=(60, 110, 140, 200), width=2)
        d.rounded_rectangle((0, y, 90, y + rh - 10), 12, fill=col + (235,)); d.text((22, y + 4), r, font=f, fill=(10, 14, 20, 255))
        if r == 'S' and glowS > 0: d.rounded_rectangle((-2, y - 2, wdt + 2, y + rh - 8), 14, outline=(255, 215, 90, int(255 * glowS)), width=4)
        xs = 110
        for e in placed:
            if TIER[e] != r: continue
            if e == new: continue
            im.alpha_composite(circle_thumb(ICON_SRC[e]), (xs, y + 3)); xs += 74
        if new and TIER[new] == r:
            th = circle_thumb(ICON_SRC[new]); yoff = int((1 - p) * -260)
            ty = y + 3 + yoff
            if ty > -60: im.alpha_composite(th, (xs, max(0, ty)))
    return im
@lru_cache(maxsize=64)
def hud_img(st, a=1.0):
    s = 46; im = Image.new('RGBA', (s * 5 + 4 * 22 + 40, s + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 14, fill=(6, 14, 24, int(150 * a)))
    COL = {'g': (90, 220, 120), 'a': (240, 190, 70), 'r': (240, 80, 70)}
    for k, c in enumerate(st):
        x = 20 + k * (s + 22); y = 20; col = COL[c] + (int(255 * a),)
        g = Image.new('L', (s, s), 0); gd = ImageDraw.Draw(g); w = 4
        if k == 0:   # air: three wind lines
            for j, yy_ in enumerate((.3, .5, .7)): gd.line((s * .1, s * yy_, s * (.9 - .15 * j), s * yy_), fill=255, width=w)
        elif k == 1:  # heat: thermometer
            gd.rounded_rectangle((s * .4, s * .05, s * .6, s * .65), s * .1, outline=255, width=w); gd.ellipse((s * .28, s * .55, s * .72, s * .98), fill=255)
        elif k == 2:  # water: drop
            gd.polygon([(s * .5, s * .05), (s * .2, s * .6), (s * .8, s * .6)], fill=255); gd.ellipse((s * .2, s * .38, s * .8, s * .98), fill=255)
        elif k == 3:  # food: apple-ish
            gd.ellipse((s * .15, s * .25, s * .85, s * .95), fill=255); gd.line((s * .5, s * .28, s * .6, s * .05), fill=255, width=w)
        else:        # predator: three claw slashes
            for j in range(3): gd.line((s * (.2 + .25 * j), s * .9, s * (.45 + .25 * j), s * .1), fill=255, width=w + 1)
        c_ = Image.new('RGBA', (s, s), col); c_.putalpha(g.point(lambda v: int(v * a))); im.alpha_composite(c_, (x, y - 0))
    return im
from functools import lru_cache
@lru_cache(maxsize=64)
def bug_img(year):
    sg = simfx.sigil(44); t = text_img(f'{year:,}'.replace('-', '−') if year else '0', 30, fill=(220, 240, 250), font=FM, glow=False)
    im = Image.new('RGBA', (44 + 40 + t.width, 50), (0, 0, 0, 0)); im.alpha_composite(sg, (0, 3))
    ImageDraw.Draw(im).ellipse((56, 19, 68, 31), fill=(255, 90, 80, 220)); im.alpha_composite(t, (70, 2)); return im
@lru_cache(maxsize=64)
def chip_img(txt):
    f = ImageFont.truetype(FM, 26); w = int(f.getlength(txt)) + 74; im = Image.new('RGBA', (w, 46), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 45), 10, fill=(6, 14, 24, 150))
    d.rectangle((14, 11, 30, 35), outline=(150, 240, 255, 230), width=2); d.line((18, 18, 27, 18), fill=(150, 240, 255, 230), width=2); d.line((18, 24, 27, 24), fill=(150, 240, 255, 230), width=2)
    d.text((44, 8), txt, font=f, fill=(240, 248, 252, 217)); return im
def src_col():
    f = ImageFont.truetype(FM, 26); rows = list(dict.fromkeys(SOURCES)); lh = 50
    im = Image.new('RGBA', (int(max(f.getlength(r) for r in rows)) + 90, 80 + lh * len(rows)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((14, 12, 38, 46), outline=(150, 240, 255, 230), width=3); d.line((20, 22, 32, 22), fill=(150, 240, 255, 230), width=3); d.line((20, 31, 32, 31), fill=(150, 240, 255, 230), width=3)
    for i, r in enumerate(rows): d.text((14, 80 + i * lh), r, font=f, fill=(235, 245, 250, 225))
    return im
SRC_COL = None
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
# ---------------- render
NF = int(round(END * FPS)); placed = []
PART = (float(args[args.index('--part') + 1]), float(args[args.index('--part') + 2])) if '--part' in args else None
F0, F1 = (int(round(PART[0] * FPS)), min(NF, int(round(PART[1] * FPS)))) if PART else (0, NF)
for T, a_s, b_s in [(SECS[i]['a'], SECS[i - 1]['sid'], SECS[i]['sid']) for i in range(1, NS)]:
    if T < F0 / FPS and a_s in TIER and a_s in ICON_SRC and a_s not in placed: placed.append(a_s)
bounds = []   # (T, prev_sec, next_sec)
for i in range(1, NS + (1 if NS < len(SECS) else 0)):
    if i < len(SECS): bounds.append((SECS[i]['a'], SECS[i - 1]['sid'], SECS[i]['sid']))
VOUT = OUT if PART else 'build/_v.mp4'
cache = {}
def shot_frame(p, f):
    if p['id'] in ('SIGIL', 'BOARD', 'AS18b', 'OU3', 'LU10'): return None
    if p['id'] == 'ENDS': p = dict(p, id='TO5')
    if p['id'] not in cache:
        for k in list(cache):
            if k not in [q['id'] for q in plan if q['fa'] - 12 <= f <= q['fb'] + 2]: del cache[k]
        import gc; gc.collect()
        n = p['fb'] - p['fa'] + 4; cache[p['id']] = frames(p['id'], n, 1.0 if p['id'] != 'TO5' or p['b'] - p['a'] < 10 else 0.5)
    F = cache[p['id']]; i = min(len(F) - 1, max(0, f - p['fa'])); return cv2.imdecode(F[i], cv2.IMREAD_COLOR)
def active(f): return [p for p in plan if p['fa'] <= f < p['fb']]
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', VOUT + '.tmp.mp4'], stdin=subprocess.PIPE)
hud_state = {}; sfx = []   # (time, file, gain_db)
STAMPS = {s: stamp_img(STAMP[s]) for s in STAMP}
SRC_COL = src_col()
sfx = []
if '--audio-only' in args: F1 = F0
for f in range(F0, F1):
    t = f / FPS; ps = active(f); p = ps[0] if ps else None; sec = p['sec'] if p else RUN[-1]['sid']
    # base picture
    if p is None: fr = sim(f).copy()
    elif p['id'] == 'SIGIL':   # Ep 1 wordmark sting (Tesh 30 Nov): S I M U L A T I U M fades in on black as Isla says the name
        u = t - LN['welcome_01']['a'] + 0.5; fr = np.zeros((H, W, 3), np.uint8)
        fr = paste(fr, WORDMARK, 0, 0, ease(u / 1.2))
        nx = [q for q in plan if q['fa'] == p['fb']][0]
        if p['fb'] - f <= 19: a_ = 1 - (p['fb'] - f) / 19; fr = (fr * (1 - a_) + shot_frame(nx, nx['fa']) * a_).astype(np.uint8)
    elif p['id'] == 'AS18b':   # the sim pulls you out early: derez to sim space, ~1 hour stamp
        u = t - p['a']; prv = [q for q in plan if q['fb'] == p['fa']][0]
        fr = simfx.rez(shot_frame(prv, prv['fb'] - 1), sim(f), ease(u / 1.0)) if u < 1.0 else sim(f).copy()
        if hit(p['a'], t): sfx.append((p['a'], 'sfx/derez.mp3', -6))
        v = u - 1.3
        if v > 0:
            st = STAMPS['ast']; sc = 1 + 0.25 * (1 - ease(v / 0.25)); im = st.resize((int(st.width * sc), int(st.height * sc)))
            fr = paste(fr, im, W / 2 - im.width / 2, H / 2 - im.height / 2, ease(v / 0.2) * (1 - ease((t - (p['b'] - 0.5)) / 0.4)))
            if hit(p['a'] + 1.3, t): sfx.append((p['a'] + 1.3, 'sfx/stamp.mp3', -4))
    elif p['id'] == 'OU3':     # exit rez: the world breaks into sim space, the wordmark fades up and away
        u = t - p['a']; prv = [q for q in plan if q['fb'] == p['fa']][0]
        fr = simfx.rez(shot_frame(prv, prv['fb'] - 1), sim(f), ease(u / 1.0)) if u < 1.0 else sim(f).copy()
        fr = (fr * (1 - 0.85 * ease((u - 0.8) / 0.8))).astype(np.uint8)
        fr = paste(fr, WORDMARK, 0, 0, ease((u - 0.9) / 0.8))
        if hit(p['a'], t): sfx.append((p['a'], 'sfx/derez.mp3', -6))
    elif p['id'] == 'ENDS':    # end screen: dim slow drift over the sofa, sources scroll on the left, right half kept clear
        u = t - p['a']; fr = (shot_frame(p, f).astype(np.float32) * 0.32).astype(np.uint8)
        if u < 2.0:   # dissolve from the wordmark over sim space into the credits
            wm = paste((sim(f).astype(np.float32) * 0.15).astype(np.uint8), WORDMARK, 0, 0, 1 - ease(u / 1.4))
            k = ease(u / 2.0); fr = (wm.astype(np.float32) * (1 - k) + fr.astype(np.float32) * k).astype(np.uint8)
        fr = paste(fr, SRC_COL, 70, H - (u * 38) % (SRC_COL.height + H) , ease(u / 1.0) * (1 - ease((t - (p['b'] - 0.8)) / 0.8)))
        fr = (fr * (1 - ease((t - (p['b'] - 0.6)) / 0.6))).astype(np.uint8)
    elif p['id'] == 'LU10':    # 'one empty slot at the top of the board': board so far, S row pulsing, faded in from sim space
        u = t - p['a']; fr = simfx.rez(shot_frame(plan[plan.index(p) - 1], p['fa'] - 1), sim(f), ease(u / 0.8)) if u < 0.8 else sim(f).copy()
        bd = board_img(placed, glowS=0.5 + 0.5 * math.sin(u * 4)); fr = paste(fr, bd, W / 2 - bd.width / 2, H / 2 - bd.height / 2, ease((u - 0.4) / 0.6))
        if hit(p['a'], t): sfx.append((p['a'], 'sfx/derez.mp3', -6))
        if hit(p['a'] + 0.6, t): sfx.append((p['a'] + 0.6, 'sfx/board.mp3', -8))
    elif p['id'] == 'BOARD':
        u = t - p['a']; fr = sim(f).copy(); bd = board_img([], glowS=0.5 + 0.5 * math.sin(u * 4)); fr = paste(fr, bd, W / 2 - bd.width / 2, H / 2 - bd.height / 2, ease(u / 0.6))
    else:
        fr = shot_frame(p, f).copy()
        # soft dissolve into the next scenery shot (both world-only)
        nx = [q for q in plan if q['fa'] == p['fb']]
        if nx and nx[0]['id'] not in ('SIGIL', 'BOARD') and S.get(p['id'], ' ' * 3)[2] == 'H' and S.get(nx[0]['id'], ' ' * 3)[2] == 'H' and p['fb'] - f <= 10:
            a_ = 1 - (p['fb'] - f) / 10; fr = (fr * (1 - a_) + shot_frame(nx[0], nx[0]['fa']) * a_).astype(np.uint8)
        prv = [q for q in plan if q['fb'] == p['fa']]
        if prv and prv[0]['id'] == 'AS18b' and t < p['a'] + 1.2:   # rez back into the world after the pull-out
            fr = simfx.rez(sim(f), fr, ease((t - p['a']) / 1.2))
            if hit(p['a'], t): sfx.append((p['a'], 'sfx/rez_in.mp3', -6))
        if p['id'] in WATCH:
            mode, n0 = WATCH[p['id']]
            if mode == 'fixed': fr = watch_patch(fr, n0)
            else:
                el = int(t - p['a']); v = max(0, n0 - el) if mode == 'down' else n0 + el
                fr = watch_patch(fr, f'{v // 60}:{v % 60:02d}')
    # era transitions
    for T, a_s, b_s in bounds:
        if T - 3.0 <= t < T + 1.6:
            if a_s == 'welcome':
                if t >= T - 0.8:
                    nxt = [q for q in plan if q['sec'] == b_s][0]; last = [q for q in plan if q['sec'] == a_s][-1]
                    A = shot_frame(last, min(f, last['fb'] - 1)); B = shot_frame(nxt, max(f, nxt['fa']))
                    fr = simfx.rez(A, B, ease((t - (T - 0.8)) / 1.2))
                    if hit(T - 0.8, t): sfx.append((T - 0.8, 'sfx/rez_in.mp3', -6))
                break
            u = t - (T - 3.0)
            if u < 1.0:   # derez into sim space
                if a_s != 'cold' or True: fr = simfx.rez(fr, sim(f), ease(u))
                if hit(T - 3.0, t): sfx.append((T - 3.0, 'sfx/derez.mp3', -6))
            elif t < T + 0.4:
                fr = sim(f).copy(); v = t - (T - 2.0)
                if a_s in STAMP and a_s != 'ast':   # ast: the stamp already came at the early pull-out
                    st = STAMPS[a_s]; sc = 1 + 0.25 * (1 - ease(v / 0.25)); im = st.resize((int(st.width * sc), int(st.height * sc)))
                    fr = paste(fr, im, W * (0.30 if a_s in TIER else 0.5) - im.width / 2, H / 2 - im.height / 2, ease(v / 0.2) * (1 - ease((t - (T + 0.1)) / 0.3)))
                    if hit(T - 2.0, t): sfx.append((T - 2.0, 'sfx/stamp.mp3', -4))
                if a_s in TIER and a_s in ICON_SRC:
                    if a_s not in placed: placed.append(a_s)
                    bd = board_img(placed, new=a_s, p=ease((v - 0.4) / 0.8)); fr = paste(fr, bd, W * 0.70 - bd.width / 2, H / 2 - bd.height / 2, ease((v - 0.2) / 0.3) * (1 - ease((t - (T + 0.1)) / 0.3)))
                    if hit(T - 1.6, t): sfx.append((T - 1.6, 'sfx/board.mp3', -8))
                if a_s == 'cold': fr = (fr * (1 - ease((t - (T - 0.6)) / 0.6))).astype(np.uint8)
            else:         # rez into the next world
                if b_s == 'welcome': break
                nxt = [q for q in plan if q['sec'] == b_s][0]; B = shot_frame(nxt, max(f, nxt['fa'])) if nxt['id'] not in ('SIGIL', 'BOARD') else sim(f)
                fr = simfx.rez(sim(f), B, ease((t - (T + 0.4)) / 1.2))
                if hit(T + 0.4, t): sfx.append((T + 0.4, 'sfx/rez_in.mp3', -6))
            break
    inends = p is not None and p['id'] in ('ENDS', 'OU3')
    # HUD checklist: shown 5 s after arrival and 4 s after each change
    for k, l in LN.items():
        if k in HUDCH and abs(t - l['a']) < 0.5 / FPS: hud_state = dict(st=HUDCH[k], t=t)
    s0 = [s for s in RUN if s['a'] <= t][-1]
    if s0['sid'] in HUD0 and abs(t - (s0['a'] + 1.8)) < 0.5 / FPS and s0['sid'] != 'cold': hud_state = dict(st=HUD0[s0['sid']], t=t)
    if hud_state and not inends and s0['sid'] != 'outro' and 0 <= t - hud_state['t'] < 3.8 and t < [q for q in RUN if q['a'] <= hud_state['t']][-1]['a'] + [q for q in RUN if q['a'] <= hud_state['t']][-1]['dur'] - 4.0:
        u = t - hud_state['t']; fr = paste(fr, hud_img(hud_state['st']), 40, 80, ease(u / 0.3) * (1 - ease((u - 3.3) / 0.5)))
    # corner bug (from the welcome on)
    inends = p is not None and p['id'] in ('ENDS', 'OU3')
    if t >= SA['welcome']['a'] + 6.0 and s0['sid'] not in ('cold',) and not inends:
        yr = YEAR[s0['sid']]
        if s0['sid'] == 'outro':   # the clock runs forward into the future: +1,000 ... +100,000,000
            yr = int(round(10 ** min(8.0, 3.0 + max(0.0, t - s0['a'] - 0.5) * 0.55), -2))
        fr = paste(fr, bug_img(yr), 40, 20, 0.85)
    # source chips
    for k, off, txt in CHIPS:
        if k in LN:
            c0 = LN[k]['a'] + off
            if c0 <= t < c0 + 3.8: fr = paste(fr, chip_img(txt), 40, H - 80, ease((t - c0) / 0.4) * (1 - ease((t - c0 - 3.4) / 0.4)))
    enc.stdin.write(np.ascontiguousarray(fr).tobytes())
    if f % 480 == 0: print(f'{t:6.1f}s', flush=True)
enc.stdin.close(); enc.wait()
if '--audio-only' not in args: os.replace(VOUT + '.tmp.mp4', VOUT)
else: os.remove(VOUT + '.tmp.mp4') if os.path.exists(VOUT + '.tmp.mp4') else None
if PART:
    old = json.load(open('build/_sfx.json')) if os.path.exists('build/_sfx.json') else {}
    old[f'{PART[0]:.1f}'] = sfx; json.dump(old, open('build/_sfx.json', 'w')); print('part done', OUT); sys.exit(0)
if '--audio-only' not in args: json.dump({'0': sfx}, open('build/_sfx.json', 'w'))
# ---------------- audio
L = json.load(open('vo/lines.json')); inputs = []; filt = []; n = 0
def add(path, t, gain=0.0, extra=''):
    global n
    cp = 'clean/' + os.path.splitext(path)[0] + '.wav'          # de-whined copy (hfclean.py) of music/ambience/effects
    if not path.startswith(('vo/', 'dub/', 'build/')) and os.path.exists(cp) and '--raw' not in args: path = cp
    inputs.extend(['-i', path]); d_ = int(t * 1000)
    filt.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo{extra},volume={gain}dB,adelay={d_}|{d_}[a{n}]'); n += 1
# Tesh 30 Nov: let the biggest hits land in clear air: these lines start a beat later (all languages follow the English starts)
VOSHIFT = {'cold_06': 1.6, 'snow_07': 0.8, 'perm_05': 1.5, 'ast_07': 1.6, 'ast_12': 1.2}
for k_, d_ in VOSHIFT.items(): LN[k_]['a'] = LN[k_]['a'] + d_
json.dump(VOSHIFT, open('build/voshift.json', 'w'))
LANG = args[args.index('--lang') + 1] if '--lang' in args else None   # dub track: same mix, dub lines placed on the English starts
PLACED = {}
if LANG:
    DL = {d['key']: d for d in json.load(open(f'dub/{LANG}/lines.json'))}
    for s_ in TL['sections']:
        prev_end = -1.0
        for l_ in s_['lines']:
            a_ = max(LN[l_['key']]['a'], prev_end + 0.2); PLACED[l_['key']] = (round(a_, 3), DL[l_['key']]['dur']); prev_end = a_ + DL[l_['key']]['dur']
    json.dump(PLACED, open(f'dub/{LANG}/placed.json', 'w'))
for l in L:
    if l['key'] in LN and LN[l['key']]['a'] < END:
        if LANG: add(f"dub/{LANG}/{l['key']}.wav", PLACED[l['key']][0], 0.0)
        else: add(f"vo/{l['key']}.wav", LN[l['key']]['a'], 0.0)
NV = n
# Tesh 30 Nov: music level steady (the asteroid-approach level), no cue louder than another, swells held in check
_ML = json.load(open('build/mus_lufs.json')) if os.path.exists('build/mus_lufs.json') else {}
def MUSN(k):
    if k not in _ML:
        f_ = f'clean/mus/{k}.wav' if os.path.exists(f'clean/mus/{k}.wav') else f'mus/{k}.mp3'
        o_ = subprocess.run(['ffmpeg', '-v', 'info', '-i', f_, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        _ML[k] = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o_)[-1]); json.dump(_ML, open('build/mus_lufs.json', 'w'))
    return -16.0 - _ML[k]
MUSC = 'acompressor=threshold=-26dB:ratio=3:attack=300:release=1500:makeup=1'
MUS = {'cold': 'm1', 'welcome': 'm2', 'had': 'm3', 'arc': 'm4', 'snow': 'm5', 'cam': 'm6', 'sil': 'm7', 'dev': 'm8', 'carb': 'm9',
       'perm': 'm10', 'dying': 'm11', 'jur': 'm12', 'cret': 'm13', 'ast': 'm14', 'pal': 'm15', 'lucy': 'm16', 'ice': 'm17', 'today': 'm18', 'outro': 'm19'}
for s in RUN:
    if s['sid'] == 'outro' and 'ENDA' in globals():   # outro cue hands over to the light credits cue (m20) under the wordmark dissolve
        add('mus/m19.mp3', s['a'], -15.0, f",afade=t=out:st={ENDA - 1.5 - s['a']:.2f}:d=2.5")
        add('mus/m20.mp3', ENDA - 1.5, -17.0, f",afade=t=in:d=2.5,afade=t=out:st={END - (ENDA - 1.5) - 3.0:.2f}:d=3.0"); continue
    if s['sid'] in MUS: add(f"mus/{MUS[s['sid']]}.mp3", s['a'], -15.0 + MUSN(MUS[s['sid']]), f",{MUSC},afade=t=out:st={max(0, s['dur'] - 1.5):.2f}:d=1.5")
AMB = {'cold': 'amb_hadean', 'had': 'amb_hadean', 'arc': 'amb_archean', 'snow': 'amb_snow', 'cam': 'amb_sea', 'sil': 'amb_coast',
       'dev': 'amb_devonian', 'carb': 'amb_carb', 'perm': 'amb_desert', 'dying': 'amb_dead', 'jur': 'amb_jungle_meso',
       'cret': 'amb_jungle_meso', 'ast': 'amb_jungle_meso', 'pal': 'amb_rainforest', 'lucy': 'amb_savanna', 'ice': 'amb_ice_camp', 'today': 'amb_room'}
if 'ast' in SA and SA['ast']['a'] < END:
    fa = LN['ast_11']['a']; fb = LN['ast_14']['a']
    add('sfx/amb_fire.mp3', fa, -14.0, f",aloop=loop=-1:size=2e9,atrim=0:{fb - fa:.2f},afade=t=in:d=2,afade=t=out:st={fb - fa - 1.0:.2f}:d=1.0")
for s in RUN:
    if s['sid'] in AMB:
        d_ = s['dur'] - 2.0
        add(f"sfx/{AMB[s['sid']]}.mp3", max(0, s['a'] - 1.2), -16.0, f",aloop=loop=-1:size=2e9,atrim=0:{d_:.2f},afade=t=in:d=1.5,afade=t=out:st={d_ - 1.5:.2f}:d=1.5")
add('/home/claude/an5/ep/sim/boot.mp3', SA['welcome']['a'] + 0.2, -6.0)
SFXG = {'sfx/derez.mp3': -4.0, 'sfx/rez_in.mp3': -5.0, 'sfx/board.mp3': -4.0}   # Tesh 30 Nov: transition screech too loud
EV = []
for T, a_s, b_s in bounds:
    if a_s == 'welcome': EV.append((T - 0.8, 'sfx/rez_in.mp3', -6)); continue
    EV.append((T - 3.0, 'sfx/derez.mp3', -6))
    if a_s in STAMP: EV.append((T - 2.0, 'sfx/stamp.mp3', -4))
    if a_s in TIER and a_s in ICON_SRC: EV.append((T - 1.6, 'sfx/board.mp3', -8))
    if b_s != 'welcome': EV.append((T + 0.4, 'sfx/rez_in.mp3', -6))
for p in plan:
    if p['id'] == 'AS18b': EV += [(p['a'], 'sfx/derez.mp3', -6), (p['a'] + 1.3, 'sfx/stamp.mp3', -4), (p['b'], 'sfx/rez_in.mp3', -6)]
    if p['id'] == 'OU3': EV += [(p['a'], 'sfx/derez.mp3', -6), (LN['outro_03']['a'] + 0.3, 'sfx/sim_complete.mp3', -11), (p['b'] - 0.2, 'sfx/derez.mp3', -12)]
for part in [EV]:
    for t_, pth, g in part:
        if t_ < END: add(pth, t_, g + SFXG.get(pth, 0.0), ',lowpass=f=5000')
SFXB = SUBB = None
if os.path.exists('build/sfx_bus.wav') and '--no-sfx' not in args:   # sound-design bus (sd3.py): its own, lighter ducking
    SFXB = n; add('build/sfx_bus.wav', 0.0, 3.0)
    if os.path.exists('build/sub_bus.wav'): SUBB = n; add('build/sub_bus.wav', 0.0, 3.0)
mix_v = ''.join(f'[a{i}]' for i in range(NV)); OI = [i for i in range(NV, n) if i not in (SFXB, SUBB)]; mix_o = ''.join(f'[a{i}]' for i in OI)
if SFXB is None:
    fc = ';'.join(filt) + f';{mix_v}amix=inputs={NV}:normalize=0,asplit=2[vo][vo2];{mix_o}amix=inputs={len(OI)}:normalize=0[bed];' \
         f'[vo]apad[vop];[bed][vop]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[bd];[bd][vo2]amix=inputs=2:normalize=0,apad,atrim=0:{END:.3f},' \
         f'loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.95:level=disabled[out]'
else:   # v4: effects and music as one stem, narration as another; the dialogue rider (mix3.py) protects Isla
    fc = ';'.join(filt) + f';{mix_v}amix=inputs={NV}:normalize=0,apad,atrim=0:{END:.3f}[vx];{mix_o}amix=inputs={len(OI)}:normalize=0[bed];' \
         f'[bed][a{SFXB}][a{SUBB}]amix=inputs=3:normalize=0,apad,atrim=0:{END:.3f}[fx]'
AW = f'build/_a_{LANG}.wav' if LANG else 'build/_a.wav'
if SFXB is not None:
    RAW = AW[:-4] + '_raw.wav'; SFX_ = AW[:-4] + '_fx.wav'; SVO_ = AW[:-4] + '_vo.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[fx]', '-ar', '48000', '-c:a', 'pcm_f32le', SFX_,
                    '-map', '[vx]', '-ar', '48000', '-c:a', 'pcm_f32le', SVO_], check=True)
    import mix3; mix3.mix(SFX_, SVO_, RAW, stems='--stems' in args)
    os.remove(SFX_); os.remove(SVO_)
    o = subprocess.run(['ffmpeg', '-v', 'info', '-i', RAW, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]); gdb = -13.4 - I          # the limiter takes ~0.6 dB back
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', RAW, '-af', f'volume={gdb:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=disabled',
                    '-ar', '48000', '-c:a', 'pcm_s16le', AW], check=True); os.remove(RAW); print('mix gain', round(gdb, 2))
else:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[out]', '-ar', '48000', '-c:a', 'pcm_s16le', AW], check=True)
if LANG or '--track' in args:   # language track only (m4a), sample-aligned with the master
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', AW, '-c:a', 'aac', '-b:a', '256k', OUT], check=True); os.remove(AW); print('done', OUT); sys.exit(0)
VIN = args[args.index('--video') + 1] if '--video' in args else 'build/_v.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VIN, '-i', 'build/_a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', OUT + '.tmp.mp4'], check=True)
os.replace(OUT + '.tmp.mp4', OUT); print('done', OUT)
