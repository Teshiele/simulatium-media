"""E7 follow-ups (Tesh 1 Dec): bigger era medallions, different layouts and backgrounds. python3 thumb/medal.py [names]"""
import sys; sys.path.insert(0, 'thumb')
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
from poster import W, H, bg
from eras import shade_np, text_block, save, P
from poster2 import wm

GOLD = (214, 182, 128)
M = {  # key: (src, fx, fy, zoom) — tight crops on each era's hero subject
    'lava': ('GD1', 0.55, 0.55, 1.5), 'snow': ('SN10', 0.4, 0.5, 1.4), 'sea': ('CA5', 0.5, 0.55, 1.3),
    'fish': ('DE8', 0.55, 0.5, 1.0), 'forest': ('CB11', 0.5, 0.5, 1.2), 'gorgon': ('PE5', 0.62, 0.38, 1.6),
    'sauropod': ('JU3', 0.42, 0.45, 1.15), 'trex': ('CR4', 0.53, 0.45, 1.05), 'impact': ('AS8', 0.5, 0.35, 1.3),
    'chimp': ('LU4b', 0.5, 0.5, 1.3), 'dinkinesh': ('LU3', 0.48, 0.5, 1.35), 'campfire': ('IC5', 0.6, 0.55, 1.4), 'hero': ('AS11', 0.5, 0.42, 1.6),
}
CHRONO = ['lava', 'snow', 'sea', 'fish', 'gorgon', 'sauropod', 'trex', 'chimp', 'campfire']


def medal(img, key, cx, cy, d, ring=6, glow=True):
    k, fx, fy, z = M[key]; im = Image.open(P + k + '.src').convert('RGB'); side = int(im.height / z)
    x0 = int(np.clip(fx * im.width - side / 2, 0, im.width - side)); y0 = int(np.clip(fy * im.height - side / 2, 0, im.height - side))
    t = im.crop((x0, y0, x0 + side, y0 + side)).resize((d, d), Image.LANCZOS).convert('RGBA')
    m = Image.new('L', (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255); t.putalpha(m.resize((d, d), Image.LANCZOS))
    x, y = int(cx - d / 2), int(cy - d / 2); p = 60
    sh = Image.new('RGBA', (d + 2 * p, d + 2 * p), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((p, p + 10, p + d, p + d + 10), fill=(0, 0, 0, 235))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)), (x - p, y - p))
    if glow:
        gl = Image.new('RGBA', (d + 2 * p, d + 2 * p), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((p - 6, p - 6, p + d + 6, p + d + 6), outline=(255, 190, 110, 160), width=14)
        img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(14)), (x - p, y - p))
    img.alpha_composite(t, (x, y))
    dr = ImageDraw.Draw(img); dr.ellipse((x - ring // 2, y - ring // 2, x + d + ring // 2, y + d + ring // 2), outline=GOLD + (245,), width=ring)
    dr.ellipse((x + ring + 4, y + ring + 4, x + d - ring - 4, y + d - ring - 4), outline=(255, 235, 200, 70), width=2)


def path(img, pts, w=3, a=210):
    ImageDraw.Draw(img).line(pts, fill=GOLD + (a,), width=w, joint='curve')


def plate(src, focus=(0.5, 0.4), zoom=1.0, dark=0.93, ty=0.82, top=0.7, dim=1.0, png=False):
    a = bg(P + src + ('.png' if png else '.src'), focus, zoom) * dim
    return shade_np(a, dark=dark, ty=ty, top=top)


def row(img, keys, cy, d, gap):
    n = len(keys); tot = n * d + (n - 1) * gap; x0 = W / 2 - tot / 2 + d / 2
    path(img, [(x0 - d / 2 - 140, cy), (x0 + tot - d / 2 + 140, cy)])
    for i, k in enumerate(keys): medal(img, k, x0 + i * (d + gap), cy, d)


def arc(img, keys, cx, cy, r, a0, a1, d, sizes=None):
    n = len(keys); angs = [math.radians(a0 + (a1 - a0) * i / (n - 1)) for i in range(n)]
    pts = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in np.linspace(a0 - 6, a1 + 6, 80)]
    path(img, pts)
    for i, (k, t) in enumerate(zip(keys, angs)):
        medal(img, k, cx + r * math.cos(t), cy - r * math.sin(t), sizes[i] if sizes else d)


ARC7 = ['lava', 'snow', 'fish', 'trex', 'impact', 'dinkinesh', 'campfire']   # only one medallion shows the hero


def arc_poster(name, src, focus=(0.5, 0.75), zoom=1.05, dark=0.9, top=0.6, dim=1.0, png=False, drop=0.0):
    img = plate(src, focus, zoom, dark=dark, top=top, dim=dim, png=png)
    arc(img, ARC7, W / 2, H * (1.68 + drop), H * 1.4, 123, 57, 250)
    text_block(img, ty=0.82); save(name, img)


if __name__ == '__main__':
    want = sys.argv[1:]
    def go(n): return not want or n in want
    A = {'A1_arc_planet': ('AS5', (0.5, 0.75), 1.05, {}),
         'A2_arc_pangaea': ('OU1', (0.55, 0.6), 1.0, dict(dim=0.9)),
         'A3_arc_impact': ('AS8', (0.5, 0.05), 1.0, dict(dim=0.85)),
         'A4_arc_asteroid': ('AS4', (0.9, 0.05), 1.15, dict(dim=0.85)),
         'A5_arc_deep_space': ('GD10', (0.5, 0.4), 1.0, {}),
         'A6_arc_smoke_earth': ('AS19b', (0.5, 0.3), 1.0, {}),
         'A7_arc_red_sun': ('OU2', (0.5, 0.1), 1.0, dict(dim=0.85)),
         'A8_arc_meteors': ('AS16', (0.5, 0.35), 1.0, dict(dim=0.85)),
         'A8b_arc_meteors_lower': ('AS16', (0.5, 0.35), 1.0, dict(dim=0.85, drop=0.055)),
         'A3b_arc_impact_lower': ('AS8', (0.5, 0.05), 1.0, dict(dim=0.85, drop=0.055)),
         'A9_arc_lava_world': ('GD1', (0.5, 0.4), 1.0, dict(dim=0.85))}
    for n, (src, f, z, o) in A.items():
        if go(n): arc_poster(n, src, f, z, **o)
    if go('M1_big_row'):            # E7, six big medallions
        img = plate('AS8', (0.5, 0.0), dim=0.9); row(img, ['lava', 'snow', 'fish', 'trex', 'chimp', 'campfire'], H * 0.50, 300, 70)
        text_block(img, ty=0.82); save('M1_big_row', img)
    if go('M2_arc_over_earth'):     # medallions orbit along the curve of the planet
        img = plate('AS5', (0.5, 0.75), 1.05, dark=0.9, top=0.6)
        arc(img, ['lava', 'snow', 'fish', 'trex', 'impact', 'chimp', 'campfire'], W / 2, H * 1.68, H * 1.4, 123, 57, 250)
        text_block(img, ty=0.82); save('M2_arc_over_earth', img)
    if go('M3_crescendo'):          # one giant centre medallion (the impact), eras shrinking outward
        img = plate('GD10', (0.5, 0.4), dark=0.9)
        ks = ['lava', 'snow', 'fish', 'impact', 'trex', 'chimp', 'campfire']; ds = [170, 220, 280, 400, 280, 220, 170]
        xs = []; gap = 46; tot = sum(ds) + gap * 6; x = W / 2 - tot / 2
        for d in ds: xs.append(x + d / 2); x += d + gap
        cy = H * 0.47; path(img, [(xs[0] - 200, cy), (xs[-1] + 200, cy)])
        for k, xx, d in zip(ks, xs, ds): medal(img, k, xx, cy, d)
        text_block(img, ty=0.84); save('M3_crescendo', img)
    if go('M4_orbit_ring'):         # eras orbit a central Earth like a clock face
        img = plate('OU1', (0.62, 0.3), 1.0, dark=0.92, top=0.55, dim=0.85)
        ks = ['lava', 'snow', 'fish', 'sauropod', 'trex', 'impact', 'chimp', 'campfire']
        cx, cy, rx, ry = W / 2, H * 0.50, W * 0.42, H * 0.30
        pts = [(cx + rx * math.cos(t), cy - ry * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 200)]
        path(img, pts, a=150)
        angs = np.linspace(172, 8, len(ks))
        for k, a in zip(ks, angs):
            t = math.radians(a); medal(img, k, cx + rx * math.cos(t), cy - ry * math.sin(t), 220 if 30 < a < 150 else 250)
        wm(img, W / 2, H * 0.065, 640); text_block(img, ty=0.84, logo='none'); save('M4_orbit_ring', img)
    if go('M5_ascending'):          # a rising diagonal: time climbs from bottom-left to top-right toward the asteroid
        img = plate('AS4', (0.9, 0.05), 1.15, dark=0.93)
        ks = ['lava', 'snow', 'fish', 'trex', 'chimp']; n = len(ks)
        p0, p1 = (W * 0.09, H * 0.56), (W * 0.47, H * 0.18)
        pts = [(p0[0] + (p1[0] - p0[0]) * i / (n - 1), p0[1] + (p1[1] - p0[1]) * i / (n - 1)) for i in range(n)]
        path(img, [(p0[0] - 60, p0[1] + 40)] + pts)
        for i, (k, (x, y)) in enumerate(zip(ks, pts)): medal(img, k, x, y, 230 + i * 25)
        wm(img, W * 0.80, H * 0.08, 620); text_block(img, ty=0.82, logo='none'); save('M5_ascending', img)
    if go('M6_frame_hero'):         # medallions frame the shocked hero: three each side
        img = plate('AS11', (0.5, 0.0), 1.0, dark=0.9)
        L, R = ['lava', 'snow', 'fish'], ['trex', 'chimp', 'campfire']
        for i, k in enumerate(L): medal(img, k, W * 0.12 + (i % 2) * 120, H * (0.17 + i * 0.205), 250)
        for i, k in enumerate(R): medal(img, k, W * 0.88 - (i % 2) * 120, H * (0.17 + i * 0.205), 250)
        text_block(img, ty=0.84, logo='bottom'); save('M6_frame_hero', img)
