"""TO4b: fin-to-hand bones graphic (no text). Tiktaalik fin (left) and human arm (right) drawn as glowing line art on sim space;
the matching parts light up in sync with Isla: one bone (humerus, gold) -> two bones (radius/ulna, green) -> wrist (pink),
then the fin glides over and lays onto the arm. 1920x1080, 24 fps, 9 s -> build/clips/TO4b.mp4"""
import numpy as np, subprocess, json, math
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS, D = 1920, 1080, 24, 9.0
L = {l['key']: l for l in json.load(open('/home/claude/an5/ep3/vo/lines.json'))}['today_04']
txt = L['text'].split('] ', 1)[-1]; dur = L['dur']
def at(word): return txt.index(word) / len(txt) * dur
T1, T2, T3, T4 = at('one bone'), at('then two'), at('a wrist'), at('same pattern')
GOLD, GREEN, PINK, CY = (255, 205, 80), (110, 230, 140), (255, 120, 190), (120, 220, 255)
def seg(d, p, q, col, w, a):   # capsule bone
    d.line([p, q], fill=col + (int(255 * a),), width=w); r = w * 0.7
    for c in (p, q): d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=col + (int(255 * a),))
def arm(ox, oy, s):
    h = [((0, 0), (300, 0))]; ru = [((320, -14), (560, -26)), ((320, 14), (560, 22))]
    wr = [((585 + 22 * (i % 3), -30 + 22 * (i // 3)), (595 + 22 * (i % 3), -22 + 22 * (i // 3))) for i in range(9)]
    fing = []
    for k, ang in enumerate((-.35, -.15, .03, .2, .42)):
        x0, y0 = 650, -10 + k * 6; L_ = 150 if k else 110
        fing.append(((x0, y0), (x0 + L_ * math.cos(ang), y0 + L_ * math.sin(ang) * 2.2)))
    tf = lambda p: (ox + p[0] * s, oy + p[1] * s)
    return [[(tf(a), tf(b)) for a, b in g] for g in (h, ru, wr, fing)]
def fin(ox, oy, s):
    h = [((0, 0), (190, 10))]; ru = [((205, -6), (330, -30)), ((205, 22), (330, 34))]
    wr = [((350 + 26 * i, -24 + 18 * (i % 2)), (365 + 26 * i, -14 + 18 * (i % 2))) for i in range(6)]
    rays = [((340 + 30 * (i % 6), 40 - 6 * i), (520 + 25 * i, -140 + 32 * i)) for i in range(11)]
    tf = lambda p: (ox + p[0] * s, oy + p[1] * s)
    return [[(tf(a), tf(b)) for a, b in g] for g in (h, ru, wr, rays)]
yy, xx = np.mgrid[:H, :W]; GRID = (((xx % 64) < 1) | ((yy % 64) < 1)).astype(np.float32)
def bg(t):
    b = np.zeros((H, W, 3), np.float32); b[:] = (4, 10, 18); g = np.roll(GRID, int(t * 8) % 64, axis=1) * 0.14
    return np.clip(b + g[..., None] * np.array([90, 200, 230]), 0, 255).astype(np.uint8)
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
    '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '/home/claude/an5/ep3/build/clips/TO4b.mp4'], stdin=subprocess.PIPE)
for f in range(int(D * FPS)):
    t = f / FPS; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    m = ease((t - T4) / 1.6)   # fin glides onto the arm
    S0 = 1.15; ax = 900 + (520 - 900) * m; A = arm(ax, 560, S0); Fx = 120 + (520 - 120) * m
    Fi = fin(Fx, 560, S0 * (1.0 + 0.7 * m))
    cols = [GOLD, GREEN, PINK, CY]; on = [ease((t - T1) / .4), ease((t - T2) / .4), ease((t - T3) / .4), 0]
    for gi, g in enumerate(A):
        base = 0.35 * ease(t / 1.0); c = tuple(int(CY[i] * (1 - on[gi]) + cols[gi][i] * on[gi]) for i in range(3)) if gi < 3 else CY
        for p, q in g: seg(d, p, q, c, 18 if gi < 2 else 12, max(base, on[gi]) if gi < 3 else base + .25)
    for gi, g in enumerate(Fi):
        c = tuple(int(CY[i] * (1 - on[gi]) + cols[gi][i] * on[gi]) for i in range(3)) if gi < 3 else CY
        a = ease(t / 0.8) * (1 - 0.35 * m)
        for p, q in g: seg(d, p, q, c, 16 if gi < 2 else (10 if gi == 2 else 4), a * (max(.6, on[gi]) if gi < 3 else .55))
    gl = im.filter(ImageFilter.GaussianBlur(10)); out = Image.fromarray(bg(t)).convert('RGBA')
    out.alpha_composite(gl); out.alpha_composite(gl); out.alpha_composite(im)
    fade = ease(t / 0.4) * (1 - ease((t - D + 0.4) / 0.4))
    arr = (np.asarray(out.convert('RGB'), np.float32) * fade).astype(np.uint8)
    enc.stdin.write(arr.tobytes())
enc.stdin.close(); enc.wait(); print('TO4b ok', round(T1, 2), round(T2, 2), round(T3, 2), round(T4, 2))
