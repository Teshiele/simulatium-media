"""Ep 2 graphic shots (G): language-neutral animated readouts in the Simulatium HUD style. Numbers and symbols only.
Usage: python3 gfx.py [ids...]  -> clips/<id>.mp4 (1920x1080, 24 fps, silent)"""
import sys, subprocess, math, numpy as np
sys.path.insert(0, '/home/claude/an5/ep')
import simfx
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1920, 1080, 24
CY = (120, 235, 255); WH = (240, 246, 252); DIM = (90, 130, 150)
FT = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
DG = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
F = lambda s, d=False: ImageFont.truetype(DG if d else FT, s)
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)

_bg = None
def bg():
    global _bg
    if _bg is None:
        y, x = np.mgrid[0:H, 0:W]; r = np.hypot((x - W / 2) / W, (y - H / 2) / H)
        a = np.clip(1 - r * 1.25, 0, 1)[:, :, None]
        base = (np.array([4, 9, 16]) + a * np.array([10, 26, 38])).astype(np.uint8)
        im = Image.fromarray(base); d = ImageDraw.Draw(im)
        for gx in range(0, W, 80): d.line((gx, 0, gx, H), fill=(12, 26, 36))
        for gy in range(0, H, 80): d.line((0, gy, W, gy), fill=(12, 26, 36))
        _bg = im
    return _bg.copy()

def glow_text(im, xy, txt, font, col=CY, a=1.0, anchor='mm', glow=14):
    if a <= 0: return
    L = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(L).text(xy, txt, font=font, fill=(*col, int(255 * a)), anchor=anchor)
    G = L.filter(ImageFilter.GaussianBlur(glow)); im.alpha_composite(G); im.alpha_composite(G); im.alpha_composite(L)

def clock(d, cx, cy, r, ang, col=CY, a=1.0):
    c = tuple(int(v * a) for v in col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=6)
    for k in range(12):
        t = k * math.pi / 6; r1 = r * (0.82 if k % 3 else 0.74)
        d.line((cx + r1 * math.sin(t), cy - r1 * math.cos(t), cx + r * 0.92 * math.sin(t), cy - r * 0.92 * math.cos(t)), fill=c, width=4)
    d.line((cx, cy, cx + r * 0.78 * math.sin(ang), cy - r * 0.78 * math.cos(ang)), fill=c, width=6)
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=c)

def sun_icon(sz, col=CY):
    ic = simfx.icon_sun(sz); c = Image.new('RGBA', ic.size, (*col, 0)); c.putalpha(ic); return c

def render(name, dur, frame):
    n = int(dur * FPS)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f'clips/{name}.mp4'], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS; im = bg().convert('RGBA'); frame(im, t, dur)
        k = min(1, t / 0.4, (dur - t) / 0.4)  # fade from/to black
        arr = np.asarray(im.convert('RGB'), np.float32) * max(0, k)
        p.stdin.write(arr.astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print(name, 'done')

# ---------------- shots ----------------
def S3(im, t, D):  # a single readout 0.000, pulsing, on near-black
    im.paste((2, 4, 8), (0, 0, W, H))
    pulse = 0.75 + 0.25 * math.sin(t * 2 * math.pi / 1.2)
    glow_text(im, (W / 2, H / 2), '0.000', F(230, True), a=pulse, glow=22)
    if int(t * 2) % 2 == 0: ImageDraw.Draw(im).rectangle((W / 2 + 330, H / 2 + 60, W / 2 + 350, H / 2 + 100), fill=(*CY, 200))

def S8(im, t, D):  # glitch tear into scan-lines, HUD frame + sigil appear
    d = ImageDraw.Draw(im); rng = np.random.default_rng(int(t * FPS))
    g = max(0, 1 - t / 1.6)
    for _ in range(int(40 * g)):
        y = int(rng.uniform(0, H)); h = int(rng.uniform(2, 30)); x0 = int(rng.uniform(-200, W))
        d.rectangle((x0, y, x0 + int(rng.uniform(200, 900)), y + h), fill=(*CY, int(rng.uniform(40, 200))))
    for y in range(0, H, 6): d.line((0, y, W, y), fill=(0, 0, 0, 60))
    a = ease((t - 0.8) / 0.8); c = (*CY, int(230 * a)); m = 90; L = 160
    for (x, y, sx, sy) in [(m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)]:
        d.line((x, y, x + sx * L, y), fill=c, width=5); d.line((x, y, x, y + sy * L), fill=c, width=5)
    if a > 0:
        s = int(200 + 40 * a); sg = simfx.sigil(s); sg.putalpha(sg.getchannel('A').point(lambda v: int(v * a)))
        im.alpha_composite(sg, (W // 2 - s // 2, H // 2 - s // 2))

def N8(im, t, D):  # Sun -> Earth, the light beam freezes halfway; readout 8:20
    d = ImageDraw.Draw(im); sx, ex, y = 300, 1640, 470
    sun = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sun)
    sd.ellipse((sx - 120, y - 120, sx + 120, y + 120), fill=(255, 196, 90, 255)); im.alpha_composite(sun.filter(ImageFilter.GaussianBlur(40))); im.alpha_composite(sun)
    d.ellipse((ex - 34, y - 34, ex + 34, y + 34), fill=(70, 140, 230)); d.arc((ex - 34, y - 34, ex + 34, y + 34), 200, 340, fill=(120, 200, 140), width=10)
    prog = min(t / 2.6, 0.52)  # travels, then stops dead
    head = sx + 140 + (ex - 34 - sx - 140) * prog
    for k in range(0, int(head - sx - 140), 22): d.ellipse((sx + 140 + k - 5, y - 5, sx + 140 + k + 5, y + 5), fill=(255, 230, 160))
    glow_text(im, (head, y), '•', F(80), col=(255, 240, 200), glow=10)
    sec = min(500, t / 2.6 * 500 * (0.52 / 0.52)) if t < 2.6 else 500 * 0.52 / 0.52
    total = 500; shown = min(total, int(t / 2.6 * 260)) if t < 2.6 else 260
    glow_text(im, (W / 2, 760), '8:20', F(150, True), a=ease(t / 0.8))
    glow_text(im, (W / 2, 900), f'{shown // 60}:{shown % 60:02d}', F(70, True), col=WH, a=ease((t - 0.6) / 0.6), glow=8)

def D6(im, t, D):  # day counter 1..7 with a sun icon, seven slots filling
    d = ImageDraw.Draw(im); day = min(7, 1 + int(t / (D - 1.2) * 7))
    ic = sun_icon(120); im.alpha_composite(ic, (W // 2 - 260, 330))
    glow_text(im, (W / 2 + 80, 390), str(day), F(200, True))
    for k in range(7):
        x = W / 2 - 3 * 110 + k * 110; on = k < day
        d.rounded_rectangle((x - 40, 640, x + 40, 720), radius=10, outline=CY, width=4, fill=(*CY, 170) if on else None)

def Y5(im, t, D):  # her body clock runs (+21 suns), the world clock stays 0.000
    d = ImageDraw.Draw(im)
    clock(d, 620, 470, 210, t * 2 * math.pi * 1.4)
    clock(d, 1300, 470, 210, 0, col=DIM)
    n = min(21, int(t / (D - 1.0) * 21) + 1)
    im.alpha_composite(sun_icon(70), (470, 760)); glow_text(im, (640, 795), f'+{n}', F(90, True), anchor='lm')
    glow_text(im, (1300, 795), '0.000', F(90, True), col=DIM, glow=4)

def T2(im, t, D):  # 4 h x 365 x 50 = 73,000 h  ~ 8.3 (orbits)
    glow_text(im, (W / 2, 330), '4 h  ×  365  ×  50', F(110, True), col=WH, a=ease(t / 0.7), glow=6)
    glow_text(im, (W / 2, 540), '= 73,000 h', F(150, True), a=ease((t - 1.5) / 0.7))
    a = ease((t - 3.0) / 0.7)
    if a > 0:
        glow_text(im, (W / 2 - 40, 760), '≈ 8.3', F(150, True), a=a)
        d = ImageDraw.Draw(im); cx, cy = W / 2 + 230, 760; c = (*CY, int(255 * a))   # orbit icon = years
        d.ellipse((cx - 55, cy - 30, cx + 55, cy + 30), outline=c, width=5); d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=(255, 200, 90, int(255 * a)))
        ang = t * 2; d.ellipse((cx + 55 * math.cos(ang) - 9, cy + 30 * math.sin(ang) - 9, cx + 55 * math.cos(ang) + 9, cy + 30 * math.sin(ang) + 9), fill=c)

def X1(im, t, D):  # two clocks drift apart
    d = ImageDraw.Draw(im)
    clock(d, 620, 450, 200, t * 2 * math.pi * 0.5); clock(d, 1300, 450, 200, t * 2 * math.pi * 0.5 + t * 0.05)
    glow_text(im, (620, 740), '0.000000', F(70, True), col=WH, glow=4)
    glow_text(im, (1300, 740), f'+0.{int(min(38, t / (D - 1) * 38)):06d}', F(70, True))

def X3(im, t, D):  # Earth, GPS orbit, +45 -7 = +38 µs a day, ~11 km
    d = ImageDraw.Draw(im); cx, cy = 560, 540
    d.ellipse((cx - 170, cy - 170, cx + 170, cy + 170), fill=(40, 100, 190)); d.arc((cx - 170, cy - 170, cx + 170, cy + 170), 190, 330, fill=(90, 170, 120), width=26)
    d.ellipse((cx - 330, cy - 330, cx + 330, cy + 330), outline=(*CY, 120), width=3)
    a = t * 0.9; px, py = cx + 330 * math.cos(a), cy + 330 * math.sin(a)
    glow_text(im, (px, py), '◆', F(56), glow=8)
    rows = [('+45 µs', CY, 0.6), ('−7 µs', (255, 150, 140), 1.6), ('= +38 µs', WH, 2.8), ('≈ 11 km', CY, 4.0)]
    for i, (txt, col, t0) in enumerate(rows):
        glow_text(im, (1100, 300 + i * 160), txt, F(100, True), col=col, a=ease((t - t0) / 0.6), anchor='lm', glow=8)

def X6(im, t, D):  # two atomic clocks, 33 cm apart; the higher one ticks faster
    d = ImageDraw.Draw(im)
    clock(d, 760, 300, 150, t * 2 * math.pi * 0.62); clock(d, 760, 800, 150, t * 2 * math.pi * 0.60)
    d.line((1000, 300, 1000, 800), fill=CY, width=4); d.line((980, 300, 1020, 300), fill=CY, width=4); d.line((980, 800, 1020, 800), fill=CY, width=4)
    glow_text(im, (1050, 550), '33 cm', F(90, True), anchor='lm', glow=6)
    glow_text(im, (1400, 300), '▲', F(80), a=ease((t - 1.5) / 0.6), glow=8)

def E1(im, t, D):  # exit rez: grid collapses to the sigil
    d = ImageDraw.Draw(im); p = ease(t / (D - 0.8))
    for gx in range(0, W, 80):
        x = W / 2 + (gx - W / 2) * (1 - p); d.line((x, 0, x, H), fill=(*CY, int(120 * (1 - p))), width=2)
    for gy in range(0, H, 80):
        y = H / 2 + (gy - H / 2) * (1 - p); d.line((0, y, W, y), fill=(*CY, int(120 * (1 - p))), width=2)
    s = int(160 + 80 * p); sg = simfx.sigil(s); im.alpha_composite(sg, (W // 2 - s // 2, H // 2 - s // 2))

def WG(im, t, D):  # load-in: grid builds out from the centre, sigil, world clock 0.000
    d = ImageDraw.Draw(im); p = ease(t / 3.0)
    for gx in range(0, W, 80):
        x = W / 2 + (gx - W / 2) * p; d.line((x, 0, x, H), fill=(*CY, int(70 * p)), width=2)
    for gy in range(0, H, 80):
        y = H / 2 + (gy - H / 2) * p; d.line((0, y, W, y), fill=(*CY, int(70 * p)), width=2)
    a = ease((t - 1.5) / 1.0)
    if a > 0:
        s = 260; sg = simfx.sigil(s); sg.putalpha(sg.getchannel('A').point(lambda v: int(v * a))); im.alpha_composite(sg, (W // 2 - s // 2, H // 2 - s // 2 - 80))
    glow_text(im, (W / 2, H / 2 + 170), '0.000', F(110, True), a=ease((t - 3.0) / 0.8))

SPEC = {'WG': (WG, 8), 'S3': (S3, 4), 'S8': (S8, 5), 'N8': (N8, 7), 'D6': (D6, 6), 'Y5': (Y5, 6), 'T2': (T2, 6), 'X1': (X1, 6), 'X3': (X3, 6), 'X6': (X6, 7), 'E1': (E1, 5)}
if __name__ == '__main__':
    for k in (sys.argv[1:] or SPEC): render(k, SPEC[k][1], SPEC[k][0])
