"""Ep 2 final build. Every storyboard shot (sb.py) on its word cue; per-shot graded segments cached in build/seg;
compositor adds the Ep 1 sim layer (sigil load-in, rez/derez), WORLD/YOU corner bug with pulses, countdown, breath timer,
globe pins with frozen local times, numbers-only graphics, then mixes VO + score + ambience + sim SFX.
Usage: python3 final.py out.mp4 [--from T] [--to T] [--review]   (--review = 720p, faster)"""
import sys, os, json, subprocess, math, hashlib, numpy as np, cv2
sys.path.insert(0, '/home/claude/an5/ep')
import simfx, wpatch
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = '/home/claude/an5/ep2/'; os.chdir(B); sys.path.insert(0, B)
from sb import SHOTS
from cues import cue
from final_src import SRC, OVL_ARGS
W, H, FPS = 1920, 804, 24; FH = 1080; PADY = (FH - H) // 2
G = ("eq=contrast=1.06:saturation=1.08:gamma=0.98,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.02,"
     "vignette=PI/5")
TL = json.load(open('timeline.json')); END = TL['total']; ST = {s['sid']: s['a'] for s in TL['sections']}
os.makedirs('build/seg', exist_ok=True)
args = sys.argv[1:]; OUT = args[0]
T0 = float(args[args.index('--from') + 1]) if '--from' in args else 0.0
T1 = float(args[args.index('--to') + 1]) if '--to' in args else END
REVIEW = '--review' in args

def t_of(c):
    if isinstance(c, (int, float)): return float(c)
    p = c.split(':'); return cue(p[0], p[1], int(p[2])) if len(p) > 2 else (cue(p[0], p[1]) if len(p) > 1 else cue(p[0]))
rows = []
for c, sid, src, mv, meth, lab in SHOTS: rows.append(dict(id=sid, a=t_of(c), src=src, mv=mv, meth=meth, lab=lab))
rows[0]['a'] = 0.0
for k, r in enumerate(rows):
    r['b'] = rows[k + 1]['a'] if k + 1 < len(rows) else END
    r['fa'] = int(round(r['a'] * FPS)); r['fb'] = int(round(r['b'] * FPS)); r['n'] = r['fb'] - r['fa']
ROW = {r['id']: r for r in rows}

def sh(a): subprocess.run(a, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def depth_of(img):
    p = 'build/depth/' + img.replace('/', '_')
    if os.path.exists(p): return p
    return {'bible/LR1.jpg': 'bible/LR1_depth.jpg', 'bible/10274666.jpg': 'bible/PK_depth.jpg'}.get(img)

def spec(r):
    s = dict(SRC.get(r['id'], {}))
    if 'clip' not in s and 'img' not in s:
        if '@' in r['src']: p, tin = r['src'].split('@'); s.update(clip=p, tin=float(tin))
        else: s['img'] = r['src']
    if 'img' in s:
        s.setdefault('move', r['mv'] or 'push')
        if 'mode' not in s: s['mode'] = 'plx' if depth_of(s['img']) and s['move'] != 'hold' else 'still'
    return s

# ---------------- segment rendering (graded, picture only) ----------------
def decode(path, tin, n, sp, dy=0, crop=None):
    vf = f'setpts={sp:.4f}*PTS,fps={FPS},'
    if crop: vf += f"crop=iw*{crop[2]-crop[0]:.4f}:ih*{crop[3]-crop[1]:.4f}:iw*{crop[0]:.4f}:ih*{crop[1]:.4f},"
    vf += f'scale={W}:-2:flags=lanczos,crop={W}:{H}:0:(ih-{H})/2+{dy}'
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tin:.3f}', '-i', path, '-vf', vf, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    F = list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))
    while len(F) < n: F.append(F[-1] if F else np.zeros((H, W, 3), np.uint8))
    return F[:n]

def decode_iter(path, tin, n, sp, dy=0, crop=None):
    vf = f'setpts={sp:.4f}*PTS,fps={FPS},'
    if crop: vf += f"crop=iw*{crop[2]-crop[0]:.4f}:ih*{crop[3]-crop[1]:.4f}:iw*{crop[0]:.4f}:ih*{crop[1]:.4f},"
    vf += f'scale={W}:-2:flags=lanczos,crop={W}:{H}:0:(ih-{H})/2+{dy}'
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{tin:.3f}', '-i', path, '-vf', vf, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    last = None
    for i in range(n):
        buf = rd.stdout.read(W * H * 3)
        if len(buf) == W * H * 3: last = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        yield last if last is not None else np.zeros((H, W, 3), np.uint8)
    rd.stdout.close(); rd.wait()

def freeze_iter(F, box):
    x0, y0, x1, y1 = box; m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle([x0 * W, y0 * H, x1 * W, y1 * H], radius=60, fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(36)), np.float32)[:, :, None] / 255; f0 = None
    for f in F:
        if f0 is None: f0 = f.astype(np.float32)
        yield (f0 * (1 - m) + f.astype(np.float32) * m).astype(np.uint8)

def freeze(F, box):
    x0, y0, x1, y1 = box; m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle([x0 * W, y0 * H, x1 * W, y1 * H], radius=60, fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(36)), np.float32)[:, :, None] / 255; f0 = F[0].astype(np.float32)
    return [(f0 * (1 - m) + f.astype(np.float32) * m).astype(np.uint8) for f in F]

def warp_frames(img, n, mv, amt=1.0):
    im = cv2.cvtColor(cv2.imread(img), cv2.COLOR_BGR2RGB); ih, iw = im.shape[:2]; s = max(W / iw, H / ih) * 1.08
    im = cv2.resize(im, (int(iw * s), int(ih * s)), interpolation=cv2.INTER_AREA); Hh, Ww = im.shape[:2]; cx, cy = Ww / 2, Hh / 2
    for i in range(n):
        u = i / max(1, n - 1); e = (u * u * (3 - 2 * u) * 0.5 + u * 0.5) * amt; z, tx, ty = 1.0, 0.0, 0.0
        if mv == 'push': z = 1 + 0.06 * e
        elif mv == 'pull': z = 1.06 - 0.06 * e
        elif mv == 'truck': tx = -0.035 * Ww * (e - 0.5)
        elif mv == 'crane': ty = 0.035 * Hh * (e - 0.5)
        elif mv == 'orbit': z = 1 + 0.03 * e; tx = -0.03 * Ww * (e - 0.5)
        M = np.float32([[z, 0, (1 - z) * cx + tx - (Ww - W) / 2], [0, z, (1 - z) * cy + ty - (Hh - H) / 2]])
        yield cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

def encode(F, out, grade=True):
    tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          *(['-vf', G] if grade else []), '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in F: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)

def segment(r):
    s = spec(r); n = r['n']
    key = hashlib.md5(json.dumps([s, n], sort_keys=True, default=str).encode()).hexdigest()[:10]
    out = f"build/seg/{r['id']}_{key}.mp4"
    if os.path.exists(out): return out, s
    for f_ in os.listdir('build/seg'):
        if f_.startswith(r['id'] + '_') and f_.endswith('.mp4'): os.remove('build/seg/' + f_)
    if 'clip' in s:
        L = dur(s['clip']) - s['tin'] - 0.06; need = n / FPS
        sp = s.get('speed') or max(1.0, min(s.get('maxslow', 1.5), need / L))
        if 'watch' in s or s.get('rev'): F = decode(s['clip'], s['tin'], n, sp, s.get('dy', 0), s.get('crop'))
        else: F = decode_iter(s['clip'], s['tin'], n, sp, s.get('dy', 0), s.get('crop'))
        if s.get('rev'): F = F[::-1]
        if 'freeze' in s: F = list(freeze_iter(F, s['freeze'])) if 'watch' in s else freeze_iter(F, s['freeze'])
        if 'watch' in s:
            w = s['watch']; F = wpatch.patch(F, (lambda i, w=w: w(r['a'] + i / FPS)) if callable(w) else w, t_on=s.get('watch_on', 0.25))
        encode(F, out)
    elif s['mode'] == 'plx':
        tmp = f"/tmp/plx_{r['id']}.mp4"
        sh(['python3', 'parallax.py', s['img'], depth_of(s['img']), tmp, '--dur', f'{n / FPS + 0.1:.3f}', '--move', 'push' if s['move'] == 'pull' else s['move'],
            '--amt', str(s.get('amt', 1.0)), '--size', f'{W}x{H}', *(['--crop', s['crop']] if s.get('crop') else [])])
        if s['move'] == 'pull': encode(decode(tmp, 0, n, 1.0)[::-1], out)
        else: encode(decode_iter(tmp, 0, n, 1.0), out)
        os.remove(tmp)
    else:
        encode(warp_frames(s['img'], n, s['move'], s.get('amt', 1.0)), out)
    return out, s

# ---------------- overlays ----------------
CY = (120, 235, 255); WH = (240, 248, 255); RED = (255, 90, 80)
DG = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
FNT = lambda s, d=False: ImageFont.truetype(DG if d else simfx.FONT, s)
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def glow_text(im, xy, txt, font, col=CY, a=1.0, anchor='mm', glow=12):
    if a <= 0: return
    L = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(L).text(xy, txt, font=font, fill=(*col, int(255 * a)), anchor=anchor)
    Gl = L.filter(ImageFilter.GaussianBlur(glow)); im.alpha_composite(Gl); im.alpha_composite(L)
def sun_rgba(sz, col=CY):
    ic = simfx.icon_sun(sz); c = Image.new('RGBA', ic.size, (*col, 0)); c.putalpha(ic); return c
def moon_rgba(sz, col=CY):
    L = Image.new('L', (sz, sz), 0); d = ImageDraw.Draw(L); d.ellipse((sz * .15, sz * .15, sz * .85, sz * .85), fill=255)
    d.ellipse((sz * .38, sz * .05, sz * 1.02, sz * .7), fill=0); c = Image.new('RGBA', (sz, sz), (*col, 0)); c.putalpha(L); return c

def blend(f, ov, x=0, y=0):
    """alpha-composite RGBA PIL image (or ndarray) onto RGB ndarray f at x,y (in place on a copy region)."""
    o = np.asarray(ov, np.float32) if not isinstance(ov, np.ndarray) else ov
    h, w = o.shape[:2]; x1, y1 = min(W, x + w), min(H, y + h); x0, y0 = max(0, x), max(0, y)
    if x1 <= x0 or y1 <= y0: return f
    o = o[y0 - y:y1 - y, x0 - x:x1 - x]; a = o[:, :, 3:] / 255
    reg = f[y0:y1, x0:x1].astype(np.float32); f[y0:y1, x0:x1] = (reg * (1 - a) + o[:, :, :3] * a).astype(np.uint8); return f

# --- corner bug (Ep 1 style): sigil, live dot, WORLD clock, YOU clock ---
def you_state(t):
    stop = t_of('cold_03:everything')
    if t < ST['min']: s = int(max(0, t - stop)); return f'0:{s // 60:02d}:{s % 60:02d}', None
    if t < ST['hour']: s = 60 + int((t - ST['min']) * 0.8); return f'0:{s // 60:02d}:{s % 60:02d}', None
    if t < ST['day']: return '1:00:00', None
    if t < ST['year']: return '1', 'sun'
    if t < t_of('year_04'): return '40', 'sun'
    if t < ST['cost']: return '365', 'sun'
    if t < ST['restart']: return '3,650', 'sun'
    return None, None
def world_txt(t):
    t0 = t_of('restart_02:snap')
    return '0.000' if t < t0 else f'{t - t0:.3f}'
_bugc = {}
def bug_img(world, you, icon, k=0.0, ring=None):
    key = (world, you, icon, round(k, 2), None if ring is None else round(ring, 2))
    if key in _bugc: return _bugc[key]
    base = Image.new('RGBA', (760, 120), (0, 0, 0, 0)); sg = simfx.sigil(52); base.alpha_composite(sg, (30, 22))
    d = ImageDraw.Draw(base); f = FNT(32); x = 96
    d.ellipse((x, 42, x + 12, 54), fill=(*RED, 235)); x += 22
    d.text((x, 28), world, font=f, fill=(*WH, 235)); x += int(d.textlength(world, font=f)) + 22
    if you:
        d.line((x - 11, 34, x - 11, 62), fill=(*WH, 90), width=2)
        col = tuple(int(a + (b - a) * k) for a, b in zip(CY, (220, 255, 255)))
        if icon == 'sun': base.alpha_composite(sun_rgba(32, col), (x, 31)); x += 40
        d.text((x, 28), you, font=f, fill=(*col, 240))
    if k > 0:
        sc = 1 + 0.35 * k; cx, cy = 56, 48
        big = base.resize((int(760 * sc), int(120 * sc)), Image.BICUBIC); b2 = Image.new('RGBA', (760, 120), (0, 0, 0, 0))
        b2.alpha_composite(big.crop((int(cx * sc - cx), int(cy * sc - cy), int(cx * sc - cx) + 760, int(cy * sc - cy) + 120))); base = b2
    A = base.getchannel('A'); shd = Image.new('RGBA', base.size, (0, 0, 0, 0)); shd.putalpha(A.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * .6)))
    out = Image.alpha_composite(shd, base)
    if k > 0:
        gl = Image.new('RGBA', base.size, (90, 230, 255, 0)); gl.putalpha(A.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(min(255, v * 2.5 * k))))
        out = Image.alpha_composite(gl, out)
    if ring is not None and ring < 1:
        rr = 26 + 80 * ring; a = int(255 * (1 - ring) ** 1.2); rl = Image.new('RGBA', base.size, (0, 0, 0, 0))
        ImageDraw.Draw(rl).ellipse((56 - rr, 48 - rr, 56 + rr, 48 + rr), outline=(120, 240, 255, a), width=max(2, int(7 * (1 - ring))))
        out = Image.alpha_composite(out, rl.filter(ImageFilter.GaussianBlur(1)))
    arr = np.asarray(out, np.float32); _bugc[key] = arr; return arr
BUG_ON = ST['welcome'] + 6.0; BUG_OFF = ST['twist']
def bug_changes():
    ch = [BUG_ON]; prev = you_state(BUG_ON)
    for k in range(int(BUG_ON * FPS), int(BUG_OFF * FPS)):
        t = k / FPS; y = you_state(t)
        if (y[1], y[0] if y[1] else 'x') != (prev[1], prev[0] if prev[1] else 'x') or (y[0] is None) != (prev[0] is None): ch.append(t)
        prev = y
    for x in ('restart_02:snap',): ch.append(t_of(x))
    return sorted(set(round(c, 3) for c in ch))
PULSES = bug_changes()
def bug_at(f, t):
    if t < BUG_ON - 0.0 or t >= BUG_OFF: return f
    you, icon = you_state(t); k, ring = 0.0, None
    for p in PULSES:
        if p <= t < p + 1.6:
            u = t - p; k = 1.0 if u < 0.35 else max(0.0, 1 - (u - 0.35) / 1.25) ** 1.6; ring = u / 0.9 if u < 0.9 else None
    a = min(1.0, (t - BUG_ON) / 0.4)
    img = bug_img(world_txt(t), you, icon, k, ring)
    if a < 1: img = img.copy(); img[:, :, 3] *= a
    return blend(f, img, 4, 4)

# --- countdown (1:00 from cold_05:one) and breath timer ---
CD0 = t_of('cold_05:one')
_cdc = {}
def countdown_at(f, t):
    if not (CD0 <= t < CD0 + 61.2): return f
    s = max(0, 60 - int(t - CD0)); big = t < CD0 + 2.4; col = RED if s <= 10 else CY
    key = (s, big, int((t - CD0) * 4) % 2 if s == 0 else 0)
    if key not in _cdc:
        im = Image.new('RGBA', (360, 180) if big else (170, 80), (0, 0, 0, 0)); txt = f'{s // 60}:{s % 60:02d}'
        if big: glow_text(im, (180, 90), txt, FNT(120, True), col, glow=16)
        else: glow_text(im, (150, 40), txt, FNT(46, True), col, anchor='rm', glow=8)
        if s == 0 and key[2]: im = Image.new('RGBA', im.size, (0, 0, 0, 0))
        _cdc[key] = np.asarray(im, np.float32)
    o = _cdc[key]
    return blend(f, o, (W - 360) // 2, H - 220) if big else blend(f, o, W - 190, 18)
def breath_at(f, t):
    a0, b0 = t_of('sec_05'), t_of('sec_06')
    if not (a0 <= t < b0): return f
    im = Image.new('RGBA', (200, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = t - a0; r = 70
    d.ellipse((30, 30, 170, 170), outline=(*CY, 80), width=5); d.arc((30, 30, 170, 170), -90, -90 + 6 * u, fill=(*CY, 255), width=8)
    glow_text(im, (100, 100), str(int(u)), FNT(64, True), glow=6)
    return blend(f, np.asarray(im, np.float32), W - 240, H - 240)

# --- globe pin with frozen local time ---
def globe(lon, lat, r=44):
    s = 2 * r + 16; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s / 2; lon0 = lon - 15; lat0 = 15
    d.ellipse((c - r, c - r, c + r, c + r), fill=(6, 16, 26, 170), outline=(*CY, 200), width=2)
    def proj(lo, la):
        lo, la, l0, p0 = map(math.radians, (lo, la, lon0, lat0))
        x = math.cos(la) * math.sin(lo - l0); y = math.cos(p0) * math.sin(la) - math.sin(p0) * math.cos(la) * math.cos(lo - l0)
        vis = math.sin(p0) * math.sin(la) + math.cos(p0) * math.cos(la) * math.cos(lo - l0) > 0
        return c + r * x, c - r * y, vis
    for la in range(-60, 61, 30):
        pts = [proj(lo, la) for lo in range(-180, 181, 6)]; seg = [(x, y) for x, y, v in pts if v]
        if len(seg) > 1: d.line(seg, fill=(*CY, 70), width=1)
    for lo in range(-180, 180, 30):
        pts = [proj(lo, la) for la in range(-90, 91, 6)]; seg = [(x, y) for x, y, v in pts if v]
        if len(seg) > 1: d.line(seg, fill=(*CY, 70), width=1)
    x, y, _ = proj(lon, lat); d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(*RED, 255))
    return im
_pinc = {}
def pin_at(f, tl, n, city):
    lon, lat, hhmm, night = city; key = (lon, lat, hhmm, night)
    if key not in _pinc:
        im = Image.new('RGBA', (420, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((4, 10, 400, 120), 18, fill=(4, 12, 20, 140))
        im.alpha_composite(globe(lon, lat), (14, 11)); ic = moon_rgba(40) if night else sun_rgba(40)
        im.alpha_composite(ic, (128, 45)); d.text((182, 64), hhmm, font=FNT(58, True), fill=(*WH, 245), anchor='lm')
        _pinc[key] = np.asarray(im, np.float32)
    t = tl / FPS; a = ease((t - 0.35) / 0.35) * min(1, (n - tl) / 6)
    if a <= 0: return f
    o = _pinc[key].copy(); o[:, :, 3] *= a
    return blend(f, o, 40, H - 170 + int(12 * (1 - a)))

# --- graphic overlays (numbers/symbols only) ---
def panel_text(f, items, a, cx=W // 2, cy=H // 2, size=110, col=CY, dim=0.35):
    """items: list of (text, col, appear_alpha). Darken frame by dim*a and draw centred lines."""
    if a <= 0: return f
    f = (f.astype(np.float32) * (1 - dim * a)).astype(np.uint8)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); y = cy - (len(items) - 1) * size * 0.62
    for txt, c, k in items:
        if k > 0: glow_text(im, (cx, y + 18 * (1 - k)), txt, FNT(size, True), c, a * k, glow=14)
        y += size * 1.24
    return blend(f, np.asarray(im, np.float32))
def g_two_clocks(f, tl, n, *_):
    t = tl / FPS; a = ease(t / 0.5) * min(1, (n - tl) / 8)
    if a <= 0: return f
    f = (f.astype(np.float32) * (1 - 0.45 * a)).astype(np.uint8); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = 60 + int(t); glow_text(im, (W * 0.3, H * 0.5), '0.000', FNT(150, True), WH, a); d.ellipse((W * 0.3 - 230, H * 0.5 - 12, W * 0.3 - 206, H * 0.5 + 12), fill=(*RED, int(235 * a)))
    glow_text(im, (W * 0.7, H * 0.5), f'{s // 60}:{s % 60:02d}', FNT(150, True), CY, a)
    im.alpha_composite(sun_rgba(1).resize((1, 1)), (0, 0))
    sg = simfx.sigil(70); sg.putalpha(sg.getchannel('A').point(lambda v: int(v * a))); im.alpha_composite(sg, (W // 2 - 35, int(H * 0.5) - 35))
    return blend(f, np.asarray(im, np.float32))
def g_subscribe(f, tl, n, *_):
    t = tl / FPS; a = ease((t - 0.3) / 0.4) * min(1, (n - tl) / 8)
    if a <= 0: return f
    im = Image.new('RGBA', (360, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 20, 350, 140), 30, fill=(200, 30, 40, int(230 * a)))
    sg = simfx.sigil(80); sg.putalpha(sg.getchannel('A').point(lambda v: int(v * a))); im.alpha_composite(sg, (40, 40))
    bx, by = 230, 80; sw = math.sin(t * 9) * 12 * max(0, 1 - (t - 0.8) / 1.5) if t > 0.8 else 0  # bell rings
    bell = Image.new('RGBA', (100, 100), (0, 0, 0, 0)); bd = ImageDraw.Draw(bell)
    bd.pieslice((15, 10, 85, 85), 180, 360, fill=(255, 255, 255, int(250 * a))); bd.rectangle((15, 47, 85, 70), fill=(255, 255, 255, int(250 * a)))
    bd.rectangle((8, 68, 92, 76), fill=(255, 255, 255, int(250 * a))); bd.ellipse((42, 76, 58, 92), fill=(255, 255, 255, int(250 * a))); bd.ellipse((44, 2, 56, 14), fill=(255, 255, 255, int(250 * a)))
    bell = bell.rotate(sw, center=(50, 8)); im.alpha_composite(bell, (bx - 50, by - 50))
    return blend(f, np.asarray(im, np.float32), W // 2 - 180, H - 210 + int(20 * (1 - a)))
def g_hours(f, tl, n, *_):
    t = tl / FPS; D = n / FPS; a = min(1, t / 0.4, (D - t) / 0.4)
    k = [ease((t - s) / 0.5) for s in (0.3, 1.6, 3.2)]
    return panel_text(f, [('4 h  ×  365  ×  50', WH, k[0]), ('= 73,000 h', CY, k[1]), ('≈ +8', CY, k[2])], a, size=96)
def g_ages(f, tl, n, xl=0.22, xr=0.60, *_):
    t = tl / FPS; a = ease((t - 0.3) / 0.5) * min(1, (n - tl) / 8)
    if a <= 0: return f
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); v = 50 + int(8 * ease((t - 1.6) / 1.6))
    glow_text(im, (W * xl, H * 0.13), '50', FNT(120, True), WH, a); glow_text(im, (W * xr, H * 0.13), str(v), FNT(120, True), CY if v < 58 else RED, a)
    return blend(f, np.asarray(im, np.float32))
def g_gps(f, tl, n, *_):
    t = tl / FPS; D = n / FPS; a = min(1, t / 0.4, (D - t) / 0.4); k = [ease((t - s) / 0.5) for s in (0.3, 1.4, 2.6)]
    return panel_text(f, [('+45 µs', WH, k[0]), ('−7 µs', WH, k[1]), ('= +38 µs', CY, k[2])], a, cx=int(W * 0.72), size=88, dim=0.2)
def g_kelly(f, tl, n, *_):
    t = tl / FPS; D = n / FPS; a = min(1, t / 0.4, (D - t) / 0.4); ms = int(5 * ease((t - 1.5) / 1.5))
    return panel_text(f, [('6:00', WH, ease((t - 0.3) / 0.5)), (f'6:00.{ms:03d}', CY, ease((t - 1.2) / 0.5))], a, size=120, dim=0.3)
def g_heights(f, tl, n, *_):
    t = tl / FPS; D = n / FPS; a = min(1, t / 0.4, (D - t) / 0.4)
    if a <= 0: return f
    f = (f.astype(np.float32) * (1 - 0.35 * a)).astype(np.uint8); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for cy, sp, col in ((H * 0.28, 1.0004, CY), (H * 0.72, 1.0, WH)):
        cx = W * 0.72; r = 90; ang = t * 2 * math.pi / 2.0 * sp + (0.35 * t if col == CY else 0)
        c = tuple(int(v) for v in col); d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*c, int(240 * a)), width=6)
        for kk in range(12):
            th = kk * math.pi / 6; d.line((cx + r * .78 * math.sin(th), cy - r * .78 * math.cos(th), cx + r * .92 * math.sin(th), cy - r * .92 * math.cos(th)), fill=(*c, int(200 * a)), width=4)
        d.line((cx, cy, cx + r * .8 * math.sin(ang), cy - r * .8 * math.cos(ang)), fill=(*c, int(255 * a)), width=6)
    d.line((W * 0.72 + 140, H * 0.28, W * 0.72 + 140, H * 0.72), fill=(*WH, int(160 * a)), width=3)
    glow_text(im, (W * 0.72 + 230, H * 0.5), '30 cm', FNT(64, True), WH, a, glow=6)
    return blend(f, np.asarray(im, np.float32))
def g_comment(f, tl, n, *_):
    t = tl / FPS; a = ease((t - 0.6) / 0.5) * min(1, (n - tl) / 8)
    if a <= 0: return f
    im = Image.new('RGBA', (300, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im); pulse = 1 + 0.05 * math.sin(t * 5)
    d.rounded_rectangle((20, 20, 280, 170), 34, fill=(*WH, int(235 * a))); d.polygon([(70, 165), (60, 225), (130, 168)], fill=(*WH, int(235 * a)))
    d.text((150, 95), '?', font=FNT(int(120 * pulse), True), fill=(10, 20, 30, int(255 * a)), anchor='mm')
    return blend(f, np.asarray(im, np.float32), int(W * 0.70), 40)
def g_readout(f, tl, n, txt, *_):
    t = tl / FPS; a = ease((t - 0.6) / 0.5) * min(1, (n - tl) / 8)
    if a <= 0: return f
    im = Image.new('RGBA', (560, 220), (0, 0, 0, 0)); glow_text(im, (520, 110), txt, FNT(150, True), WH, a, anchor='rm', glow=16)
    return blend(f, np.asarray(im, np.float32), W - 620, H - 260)
def g_days(f, tl, n, *_):
    t = tl / FPS; a = ease((t - 0.2) / 0.4) * min(1, (n - tl) / 6)
    if a <= 0: return f
    d_ = 1 + min(6, int(t / (n / FPS - 0.6) * 7)) if n > 20 else 7
    im = Image.new('RGBA', (900, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(7):
        x = 40 + k * 120; on = k < d_
        ic = sun_rgba(70, CY if on else (60, 90, 100)); im.alpha_composite(ic, (x, 20))
    glow_text(im, (870, 55), str(d_), FNT(90, True), WH, a, anchor='rm', glow=8)
    im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    return blend(f, np.asarray(im, np.float32), (W - 900) // 2, H - 200)
OVL = dict(two_clocks=g_two_clocks, subscribe=g_subscribe, hours=g_hours, ages=g_ages, gps=g_gps, kelly=g_kelly, heights=g_heights,
           comment=g_comment, pin=pin_at, readout=g_readout, days=g_days)

# --- sim layer: sigil on the watch display (load-in) ---
def sigil_on_watch(F, t_on=0.4):
    out = []; sg0 = None
    for i, f in enumerate(F):
        a = f.astype(np.int16); m = (a[:, :, 1] > 170) & (a[:, :, 2] > 180) & ((a[:, :, 2] - a[:, :, 0]) > 40)
        ys, xs = np.nonzero(m)
        if len(xs) < 300 or i / FPS < t_on: out.append(f); continue
        cx, cy = int(np.median(xs)), int(np.median(ys)); r = int(np.sqrt(len(xs) / math.pi) * 1.5)
        k = ease((i / FPS - t_on) / 0.5); sg = simfx.sigil(max(8, 2 * r)); arr = np.asarray(sg, np.float32).copy()
        inv = arr.copy(); inv[:, :, :3] = [10, 40, 55]; inv[:, :, 3] *= 0.9 * k
        out.append(blend(f.copy(), inv, cx - r, cy - r))
    return out

# ---------------- compositor ----------------
def rez_frames(A, Bf, n):
    return [simfx.rez(A, b, (i + 1) / (n + 1)) for i, b in enumerate(Bf[:n])] + list(Bf[n:])

def main():
    FWo, FHo = (1280, 720) if REVIEW else (1920, 1080)
    tmpv = '/tmp/final_v.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{FH}', '-r', str(FPS), '-i', '-',
                          '-vf', f"split[a][b];[b]crop={W}:{H}:0:{PADY},noise=alls=5:allf=t[n];[a][n]overlay=0:{PADY}" + (f',scale={FWo}:{FHo}:flags=lanczos' if REVIEW else ''), '-c:v', 'libx264', '-crf', '20' if REVIEW else '14',
                          '-preset', 'veryfast' if REVIEW else 'medium', '-pix_fmt', 'yuv420p', tmpv], stdin=subprocess.PIPE)
    prev_last = None; full = np.zeros((FH, W, 3), np.uint8); f0 = int(round(T0 * FPS)); f1 = int(round(T1 * FPS))
    for r in rows:
        if r['fb'] <= f0 or r['fa'] >= f1:
            continue
        path, s = segment(r)
        n = r['n']; oa = OVL_ARGS.get(r['id'])
        k_in = int(s.get('rez_in', 0) * FPS) if prev_last is not None else 0
        k_out = int(s.get('rez_out_black', 0) * FPS); i_out = int(s.get('rez_at', 0) * FPS)
        rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        last = None
        for i in range(n):
            buf = rd.stdout.read(W * H * 3)
            f = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy() if len(buf) == W * H * 3 else (last.copy() if last is not None else np.zeros((H, W, 3), np.uint8))
            if s.get('dark'): f = (f.astype(np.float32) * s['dark']).astype(np.uint8)
            if s.get('sigil'): f = sigil_on_watch([f], t_on=0.4 - i / FPS)[0]
            if i < k_in: f = simfx.rez(prev_last, f, (i + 1) / (k_in + 1))
            if k_out:
                if i_out <= i < i_out + k_out: f = simfx.rez(f, np.zeros_like(f), (i - i_out + 1) / (k_out + 1))
                elif i >= i_out + k_out: f = np.zeros_like(f)
            if s.get('flash') and i < 3: f = np.clip(f.astype(np.float32) + (255 - f) * (1 - i / 3) * 0.85, 0, 255).astype(np.uint8)
            last = f
            fr = r['fa'] + i
            if fr < f0 or fr >= f1: continue
            t = fr / FPS; g = f.copy()
            if oa:
                name, *ex = oa; g = OVL[name](g, i, n, *ex)
            g = bug_at(g, t); g = countdown_at(g, t); g = breath_at(g, t)
            full[PADY:PADY + H] = g; p.stdin.write(full.tobytes())
        rd.stdout.close(); rd.wait()
        prev_last = last; print(r['id'], f"{r['a']:.1f}", flush=True)
    p.stdin.close(); p.wait()
    mix(tmpv, OUT)

# ---------------- audio ----------------
SFX = []  # (t, file, dB)
def mix(v, out):
    lines = [l for s in TL['sections'] for l in s['lines']]
    ins, fl = [], []; n = 0
    for l in lines:
        ins += ['-i', f"vo/{l['key']}.wav"]; dl = int(l['a'] * 1000)
        fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={dl}|{dl}[l{n}]"); n += 1
    fl.append(''.join(f'[l{k}]' for k in range(n)) + f'amix=inputs={n}:normalize=0,apad,atrim=duration={END:.3f}[vo]')
    CUES = [('m1', 0.0), ('m2', ST['min']), ('m3', ST['day']), ('m4', ST['cost'])]; n0 = n
    for j, (c, t) in enumerate(CUES):
        ins += ['-i', f'mus/{c}.mp3']; dl = int(t * 1000)
        fl.append(f"[{n0 + j}:a]aresample=48000,aformat=channel_layouts=stereo,afade=in:d={0.05 if j == 0 else 1.2},adelay={dl}|{dl}[m{j}]")
    fl.append(''.join(f'[m{j}]' for j in range(len(CUES))) + f'amix=inputs={len(CUES)}:normalize=0,apad,atrim=duration={END:.3f},volume=-12dB,afade=out:st={END-4:.2f}:d=4[mu]')
    n1 = n0 + len(CUES); fx = []
    amb = build_ambience()
    ins += ['-i', amb]; fx.append(f'[{n1}:a]aresample=48000,aformat=channel_layouts=stereo[amb]'); n1 += 1
    sfx = [(t, f_, db) for t, f_, db in sfx_list()]
    for j, (t, f_, db) in enumerate(sfx):
        ins += ['-i', f_]; dl = int(t * 1000)
        fx.append(f"[{n1 + j}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={dl}|{dl}[x{j}]")
    fx.append('[amb]' + ''.join(f'[x{j}]' for j in range(len(sfx))) + f'amix=inputs={len(sfx) + 1}:normalize=0,apad,atrim=duration={END:.3f}[fx]')
    fl += fx
    fl.append("[vo]asplit=2[v1][sc];[mu][sc]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=700[md];"
              "[v1][md][fx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5,alimiter=limit=0.89:level=disabled[a]")
    sh(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[a]', '-ar', '48000', 'build/mix.wav'])
    sh(['ffmpeg', '-v', 'error', '-y', '-i', v, '-ss', f'{T0:.3f}', '-t', f'{T1 - T0:.3f}', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a',
        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out])
    os.remove(v); print('done', out)

def build_ambience():
    """Clip audio for shots flagged amb (dB gain); silence elsewhere (frozen world)."""
    out = 'build/amb.wav'; parts = []
    for r in rows:
        s = spec(r)
        if 'amb' in s and 'clip' in s:
            parts.append((r, s))
    ins, fl = ['-f', 'lavfi', '-t', f'{END:.3f}', '-i', 'anullsrc=r=48000:cl=stereo'], ['[0:a]anull[z]']
    for j, (r, s) in enumerate(parts):
        L = r['n'] / FPS; sp = s.get('speed') or 1.0
        ins += ['-ss', f"{s['tin']:.3f}", '-t', f'{L / sp + 0.1:.3f}', '-i', s['clip']]; dl = int(r['a'] * 1000)
        at = f'atempo={1 / sp:.4f},' if sp != 1.0 else ''
        fl.append(f"[{j + 1}:a]{at}aresample=48000,aformat=channel_layouts=stereo,volume={s['amb']}dB,afade=in:d=0.08,afade=out:st={max(0, L - 0.15):.3f}:d=0.15,adelay={dl}|{dl}[p{j}]")
    fl.append('[z]' + ''.join(f'[p{j}]' for j in range(len(parts))) + f'amix=inputs={len(parts) + 1}:normalize=0,atrim=duration={END:.3f}[o]')
    sh(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[o]', out]); return out

def sfx_list():
    S = '/home/claude/an5/ep/sim/'; L = []
    L.append((ST['welcome'] - 0.2, S + 'boot.mp3', -8))
    for p in PULSES: L.append((p, S + 'blip1.mp3', -14))
    L.append((t_of('sec_08') + 0.2, S + 'sweep.mp3', -8))
    L.append((ROW['E02']['a'] + 0.6, S + 'sweep.mp3', -8))
    L.append((t_of('restart_02:snap'), 'build/sfx/snap.wav', -3))
    if os.path.exists('build/sfx/ring.wav'): L.append((t_of('cold_03:everything'), 'build/sfx/ring.wav', -22))
    return L

if __name__ == '__main__': main()
