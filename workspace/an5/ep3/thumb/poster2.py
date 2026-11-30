"""Hollywood one-sheet style thumbnails (Tesh 1 Dec, v2): film grade + grain, Trajan-style serif (Cinzel) title in
metallic fill, small tracked credit lines, 'SIMULATIUM PRESENTS' studio line. Usage: python3 thumb/poster2.py"""
import sys; sys.path.insert(0, 'thumb')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from poster import bg, W, H, WM
F = 'thumb/fonts/'; CIN = F + 'cinzel-latin-%d-normal.woff'; COR = F + 'cormorant-garamond-latin-600-normal.woff'
P = 'thumb/poster/'
rng = np.random.default_rng(7)


def grade(a, teal=0.35, crush=0.04, grain=0.035):
    l = a.mean(2, keepdims=True)
    sh = np.clip(1 - l * 2.2, 0, 1)                               # shadows → teal, highlights keep warmth
    a = a + teal * sh * (np.array([-0.10, 0.02, 0.08]) )
    a = np.clip((a - crush) / (1 - crush), 0, 1) ** 1.08           # crushed blacks, filmic contrast
    g = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    g = np.asarray(Image.fromarray(((g * 0.25 + 0.5) * 255).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255 - 0.5
    return np.clip(a + grain * g[..., None] * 2, 0, 1)


def bars(a, h=0.035):
    n = int(H * h); a[:n] *= 0.05; a[-n:] *= 0.05; return a


def text_layer(txt, font, size, track):
    f = ImageFont.truetype(font, size)
    ws = [f.getlength(c) for c in txt]; tw = int(sum(ws) + track * (len(txt) - 1)) + 20
    asc, desc = f.getmetrics(); L = Image.new('L', (tw, asc + desc + 20), 0); d = ImageDraw.Draw(L); x = 10
    for c, w in zip(txt, ws): d.text((x, 10), c, font=f, fill=255); x += w + track
    return L.crop(L.getbbox())


GOLD = ((255, 246, 225), (222, 190, 132), (140, 100, 58))
SILVER = ((255, 255, 255), (200, 214, 228), (110, 128, 150))


def metal(L, top=(255, 246, 225), mid=(222, 190, 132), bot=(140, 100, 58)):
    h = L.height; y = np.linspace(0, 1, h)[:, None]; top, mid, bot = map(np.array, (top, mid, bot))
    c = np.where(y < 0.55, top + (mid - top) * (y / 0.55), mid + (bot - mid) * ((y - 0.55) / 0.45))
    c = np.repeat(c[:, None, :], L.width, 1).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(c).convert('RGBA'); im.putalpha(L); return im


def place(img, L, cx, cy, fill=None, metallic=False, pal=None, shadow=0.85, sr=14, glow=None):
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    pad = Image.new('RGBA', img.size, (0, 0, 0, 0))
    sh = Image.new('RGBA', L.size, (0, 0, 0, 0)); sh.putalpha(L.filter(ImageFilter.GaussianBlur(sr)).point(lambda v: int(v * shadow)))
    pad.alpha_composite(sh, (x + 3, y + 6))
    if glow:
        gl = Image.new('RGBA', L.size, glow[0] + (0,)); gl.putalpha(L.filter(ImageFilter.GaussianBlur(glow[1])).point(lambda v: int(v * glow[2])))
        pad.alpha_composite(gl, (x, y))
    top = metal(L, *(pal or GOLD)) if metallic else Image.new('RGBA', L.size, fill + (0,))
    if not metallic: top.putalpha(L)
    pad.alpha_composite(top, (x, y)); img.alpha_composite(pad)


def wm(img, cx, cy, width, alpha=1.0):
    w = WM.resize((width, int(WM.height * width / WM.width)), Image.LANCZOS)
    if alpha < 1: w.putalpha(w.getchannel('A').point(lambda v: int(v * alpha)))
    img.alpha_composite(w, (int(cx - w.width / 2), int(cy - w.height / 2)))


def poster(name, src, focus, zoom, title, sub, tag, ty=0.80, flip=False, dark=0.75, size=230, warm=1.0, split=None, top=0.7, pal=None, read=False, logo='top'):
    a = bg(src, focus, zoom, warm)
    if flip: a = a[:, ::-1].copy()
    yy = np.linspace(0, 1, H)[:, None, None]
    a = a * (1 - dark * np.clip((yy - (ty - 0.25)) / 0.45, 0, 1) ** 1.5) * (1 - top * np.clip(1 - yy / 0.28, 0, 1) ** 1.4)
    if a.mean() > 0.5: a = a * (0.5 / a.mean()) ** 0.6
    a = bars(grade(a))
    img = Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')
    cx = W / 2
    # studio line top
    if logo == 'top':
        wm(img, cx, H * 0.115, 760)                                      # the real Simulatium logo, studio-card style
        place(img, text_layer('PRESENTS', CIN % 400, 34, 22), cx, H * 0.175, fill=(225, 220, 210), shadow=0.95, sr=8)
    # tagline above title
    if read: place(img, text_layer(tag.upper(), CIN % 600, 66, 16), cx, H * (ty - 0.125), fill=(245, 238, 225), shadow=1.0, sr=10)
    else: place(img, text_layer(tag, COR, 64, 10), cx, H * (ty - 0.115), fill=(236, 228, 212), shadow=0.9, sr=10)
    lines = split or [title]
    for i, t in enumerate(lines):
        L = text_layer(t, CIN % 700, size, int(size * 0.09))
        if L.width > W * 0.88: L = L.resize((int(W * 0.88), int(L.height * W * 0.88 / L.width)), Image.LANCZOS)
        place(img, L, cx, H * ty + i * size * 1.05, metallic=True, pal=pal, shadow=0.9, sr=16, glow=((255, 170, 90), 30, 0.25))
    yb = H * ty + (len(lines) - 1) * size * 1.05 + size * 0.62
    # thin rule + sub line
    d = ImageDraw.Draw(img); d.line((cx - 330, yb, cx - 60, yb), fill=((214, 182, 128) if pal is None else (190, 210, 230)) + (200,), width=3); d.line((cx + 60, yb, cx + 330, yb), fill=((214, 182, 128) if pal is None else (190, 210, 230)) + (200,), width=3)
    d.ellipse((cx - 7, yb - 7, cx + 7, yb + 7), outline=(214, 182, 128, 220), width=3)
    if read: place(img, text_layer(sub, CIN % 600, 54, 14), cx, yb + 72, fill=(235, 226, 210), shadow=1.0, sr=8)
    else: place(img, text_layer(sub, CIN % 400, 40, 16), cx, yb + 62, fill=(210, 200, 185), shadow=0.9, sr=6)
    if logo == 'bottom': wm(img, cx, yb + 165, 600)
    out = img.convert('RGB'); out.save(P + name + '.jpg', quality=93)
    out.resize((1280, 720), Image.LANCZOS).save(P + name + '_1280.jpg', quality=92)
    out.resize((320, 180), Image.LANCZOS).save(P + name + '_mobile.jpg', quality=90)


if __name__ == '__main__':
    import sys as _s
    T, S, G = 'EVERY ERA OF EARTH', '4.5 BILLION YEARS  ·  ONE SURVIVOR', 'How long would you survive?'
    K = dict(ty=0.79, size=200, read=True)
    V = {
        'W0_meteor_wide': ('AS16', (0.5, 0.4), 1.0, {}),
        'W1_impact_orbit': ('AS8', (0.5, 0.3), 1.0, {}),
        'W2_asteroid_approach': ('AS4', (0.5, 0.4), 1.0, {}),
        'W3_hadean_lava': ('GD1', (0.5, 0.4), 1.0, {}),
        'W4_lone_ice': ('SN8', (0.5, 0.35), 1.0, dict(pal=SILVER, dark=0.97, top=0.95, warm=0.85)),
        'W5_ice_crevasse': ('SN4', (0.5, 0.35), 1.0, dict(pal=SILVER)),
        'W6_dunkleosteus': ('DE8', (0.5, 0.35), 1.0, dict(pal=SILVER)),
        'W7_meteor_river': ('AS14', (0.5, 0.4), 1.0, {}),
        'W8_gorgonopsid': ('PE5', (0.5, 0.35), 1.0, {}),
        'Y1_impact_tight': ('AS8', (0.5, 0.0), 1.2, {}),
        'Y2_impact_mushroom': ('AS8_t3', (0.5, 0.0), 1.0, dict(logo='bottom', ty=0.66)),
        'Y3_impact_shockwave': ('AS8_t4.5', (0.5, 0.0), 1.0, dict(logo='bottom', ty=0.66)),
        'Y4_entry_fireball': ('AS4_t3', (0.6, 0.3), 1.0, dict(dark=0.93)),
        'Y5_entry_trail': ('AS4_t5', (0.6, 0.3), 1.0, dict(dark=0.93)),
        'Y6_aftermath_earth': ('AS19b_t5', (0.5, 0.2), 1.0, {}),
        'X1_asteroid_tight': ('AS4', (0.9, 0.05), 1.15, {}),
        'X2_asteroid_deep_space': ('GD10', (0.5, 0.4), 1.0, {}),
        'X3_pangaea_sunrise': ('OU1', (0.6, 0.3), 1.0, {}),
        'X4_red_sun': ('OU2', (0.5, 0.15), 1.0, {}),
        'X5_fire_and_ice': ('SN10', (0.4, 0.3), 1.05, {}),
        'X6_volcanic_savanna': ('PE8', (0.5, 0.3), 1.0, {}),
        'X7_jungle_sunset': ('AS7', (0.5, 0.35), 1.0, {}),
        'X8_burning_leaves': ('AS15', (0.5, 0.3), 1.0, {}),
        'X9_lava_tight': ('GD1', (0.55, 0.3), 1.2, {}),
    }
    for n, (k, f, z, o) in V.items():
        if len(_s.argv) > 1 and n not in _s.argv[1:]: continue
        poster(n, P + k + ('.png' if '_t' in k else '.src'), f, z, T, S, G, **{**K, **o})
