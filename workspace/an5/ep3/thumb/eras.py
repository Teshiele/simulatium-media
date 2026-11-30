"""Multi-era poster thumbnails (Tesh 1 Dec): several eras in one frame. Reuses the poster2 text system.
Usage: python3 thumb/eras.py [names]"""
import sys; sys.path.insert(0, 'thumb')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from poster import W, H
from poster2 import grade, bars, place, text_layer, wm, CIN, COR, GOLD, P

T, S, G = 'EVERY ERA OF EARTH', '4.5 BILLION YEARS  ·  ONE SURVIVOR', 'How long would you survive?'


def load(k, h=H):
    im = Image.open(P + k + '.src').convert('RGB'); s = h / im.height
    return np.asarray(im.resize((int(im.width * s), h), Image.LANCZOS)).astype(np.float32) / 255


def crop_x(a, w, fx):
    x = int(np.clip(fx * a.shape[1] - w / 2, 0, a.shape[1] - w)); return a[:, x:x + w]


def text_block(img, ty=0.80, size=200, logo='top', sub=S, tag=G, title=T):
    cx = W / 2
    if logo == 'top':
        wm(img, cx, H * 0.115, 760)
        place(img, text_layer('PRESENTS', CIN % 400, 34, 22), cx, H * 0.175, fill=(225, 220, 210), shadow=0.95, sr=8)
    place(img, text_layer(tag.upper(), CIN % 600, 66, 16), cx, H * (ty - 0.125), fill=(245, 238, 225), shadow=1.0, sr=10)
    L = text_layer(title, CIN % 700, size, int(size * 0.09))
    if L.width > W * 0.88: L = L.resize((int(W * 0.88), int(L.height * W * 0.88 / L.width)), Image.LANCZOS)
    place(img, L, cx, H * ty, metallic=True, shadow=0.95, sr=16, glow=((255, 170, 90), 30, 0.25))
    yb = H * ty + size * 0.62; d = ImageDraw.Draw(img); c = (214, 182, 128, 200)
    d.line((cx - 330, yb, cx - 60, yb), fill=c, width=3); d.line((cx + 60, yb, cx + 330, yb), fill=c, width=3)
    d.ellipse((cx - 7, yb - 7, cx + 7, yb + 7), outline=c, width=3)
    place(img, text_layer(sub, CIN % 600, 54, 14), cx, yb + 72, fill=(235, 226, 210), shadow=1.0, sr=8)
    if logo == 'bottom': wm(img, cx, yb + 165, 600)


def finish(name, a, dark=0.8, ty=0.80, top=0.7, **kw):
    yy = np.linspace(0, 1, H)[:, None, None]
    a = a * (1 - dark * np.clip((yy - (ty - 0.25)) / 0.45, 0, 1) ** 1.5) * (1 - top * np.clip(1 - yy / 0.28, 0, 1) ** 1.4)
    a = bars(grade(a)); img = Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')
    text_block(img, ty=ty, **kw); return img


def save(name, img):
    out = img.convert('RGB'); out.save(P + name + '.jpg', quality=93)
    out.resize((1280, 720), Image.LANCZOS).save(P + name + '_1280.jpg', quality=92)
    out.resize((320, 180), Image.LANCZOS).save(P + name + '_mobile.jpg', quality=90)


def gold_lines(img, xs, slant=0, width=4, fade=(0.52, 0.66)):
    """Panel dividers; slant = top-x offset minus bottom-x offset. Fade out before the title band."""
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x in xs: d.line((x + slant / 2, 0, x - slant / 2, H), fill=(214, 182, 128, 235), width=width)
    a = np.asarray(lay).astype(np.float32); yy = np.linspace(0, 1, H)[:, None]
    a[..., 3] *= np.clip((fade[1] - yy) / (fade[1] - fade[0]), 0, 1)
    img.alpha_composite(Image.fromarray(a.astype(np.uint8)))


def shade_np(a, dark=0.88, top=0.7, ty=0.80):
    yy = np.linspace(0, 1, H)[:, None, None]
    a = a * (1 - dark * np.clip((yy - (ty - 0.25)) / 0.45, 0, 1) ** 1.5) * (1 - top * np.clip(1 - yy / 0.28, 0, 1) ** 1.4)
    return Image.fromarray((bars(grade(a)) * 255).astype(np.uint8)).convert('RGBA')


def medallions(img, eras, cy, d=200, gap=70):
    n = len(eras); tot = n * d + (n - 1) * gap; x0 = W / 2 - tot / 2
    dr = ImageDraw.Draw(img); c = (214, 182, 128, 235)
    dr.line((x0 - 120, cy, x0 + tot + 120, cy), fill=c, width=3)
    for i, (k, fx, fy, z) in enumerate(eras):
        im = Image.open(P + k + '.src').convert('RGB'); side = int(im.height / z)
        cx_, cy_ = int(fx * im.width), int(fy * im.height)
        box = (max(0, cx_ - side // 2), max(0, cy_ - side // 2)); box = (min(box[0], im.width - side), min(box[1], im.height - side))
        t = im.crop((box[0], box[1], box[0] + side, box[1] + side)).resize((d, d), Image.LANCZOS)
        m = Image.new('L', (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255); m = m.resize((d, d), Image.LANCZOS)
        x = int(x0 + i * (d + gap)); y = int(cy - d / 2)
        sh = Image.new('RGBA', (d + 80, d + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((40, 40, d + 40, d + 40), fill=(0, 0, 0, 230))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)), (x - 40, y - 34))
        tt = t.convert('RGBA'); tt.putalpha(m); img.alpha_composite(tt, (x, y))
        dr.ellipse((x - 3, y - 3, x + d + 3, y + d + 3), outline=c, width=5)


ERAS7 = [('GD1', 0.55), ('SN4', 0.5), ('DE8', 0.38), ('CB11', 0.5), ('CR4', 0.42), ('AS8', 0.5), ('IC5', 0.6)]


def slices(name, eras=ERAS7, slant=0, feather=0):
    n = len(eras); w = W / n; a = np.zeros((H, W, 3), np.float32)
    xx = np.arange(W)[None, :]; yy = np.arange(H)[:, None]
    for i, (k, fx) in enumerate(eras):
        src = crop_x(load(k), W, fx * 0 + 0.5) if False else None
        L = load(k); pw = int(w + abs(slant) + 4 * feather + 40)
        panel = crop_x(L, pw, fx)
        x0 = int(i * w - (abs(slant) / 2 + 2 * feather + 20)); full = np.zeros((H, W, 3), np.float32)
        lo, hi = max(0, x0), min(W, x0 + pw); full[:, lo:hi] = panel[:, lo - x0:hi - x0]
        edge = xx - (yy / H - 0.5) * (-slant)                       # slanted coordinate
        l = i * w; r = (i + 1) * w
        if feather:
            m = np.clip((edge - l + feather) / (2 * feather), 0, 1) * np.clip((r - edge + feather) / (2 * feather), 0, 1)
            if i == 0: m = np.clip((r - edge + feather) / (2 * feather), 0, 1)
            if i == n - 1: m = np.clip((edge - l + feather) / (2 * feather), 0, 1)
        else:
            m = ((edge >= l) | (i == 0)) & ((edge < r) | (i == n - 1))
        m = np.broadcast_to(m, (H, W)).astype(np.float32)[..., None]
        a = a * (1 - m) + full * m
    return a


def center_hero(name, side=(('GD1', 0.55), ('SN4', 0.5), ('DE8', 0.38), ('CR4', 0.42), ('AS8', 0.5), ('IC5', 0.6)), hero=('AS11', 0.62), cw=0.34, slant=160):
    a = np.zeros((H, W, 3), np.float32); xx = np.arange(W)[None, :]; yy = np.arange(H)[:, None]
    edge = xx - (yy / H - 0.5) * (-slant)
    c0, c1 = W * (0.5 - cw / 2), W * (0.5 + cw / 2); k = len(side) // 2
    lw = c0 / k
    bounds = [(i * lw, (i + 1) * lw) for i in range(k)] + [(c1 + i * lw, c1 + (i + 1) * lw) for i in range(k)]
    for (src, fx), (l, r) in zip(side, bounds):
        Ls = load(src); pw = int(r - l + slant + 40); panel = crop_x(Ls, pw, fx); x0 = int(l - slant / 2 - 20)
        full = np.zeros((H, W, 3), np.float32); lo, hi = max(0, x0), min(W, x0 + pw); full[:, lo:hi] = panel[:, lo - x0:hi - x0]
        m = ((edge >= l) | (l == 0)) & ((edge < r) | (r >= W - 1)); m = np.broadcast_to(m, (H, W)).astype(np.float32)[..., None] * 0.75
        a = a * (1 - (m > 0)) + full * m                                     # side eras slightly dimmed
    Lh = load(hero[0], int(H * 1.0)); pw = int(c1 - c0 + slant + 40); panel = crop_x(Lh, pw, hero[1]); x0 = int(c0 - slant / 2 - 20)
    full = np.zeros((H, W, 3), np.float32); full[:, x0:x0 + pw] = panel
    m = ((edge >= c0) & (edge < c1)); m = np.broadcast_to(m, (H, W)).astype(np.float32)[..., None]
    a = a * (1 - m) + full * m
    return a, [b[1] for b in bounds[:k - 1]] + [c0, c1] + [b[1] for b in bounds[k:-1]]


if __name__ == '__main__':
    want = sys.argv[1:]
    def go(n): return not want or n in want
    if go('E5_survivor_panels'):                # the hero in six eras, slanted panels
        sl = 200; eras = [('GD4', 0.5), ('SN5', 0.5), ('CB6', 0.6), ('JU3', 0.36), ('AS11', 0.5), ('IC5', 0.62)]
        a = slices('E5', eras=eras, slant=sl); img = shade_np(a)
        gold_lines(img, [W / 6 * i for i in range(1, 6)], slant=sl); text_block(img); save('E5_survivor_panels', img)
    if go('E6_era_panels'):                     # five big moments, no hero
        sl = 200; eras = [('GD1', 0.55), ('SN10', 0.4), ('JU3', 0.6), ('AS8', 0.5), ('IC5', 0.62)]
        a = slices('E6', eras=eras, slant=sl); img = shade_np(a)
        gold_lines(img, [W / 5 * i for i in range(1, 5)], slant=sl); text_block(img); save('E6_era_panels', img)
    if go('E4_hero_centre'):
        a, xs = center_hero('E4', side=(('GD1', 0.55), ('SN10', 0.4), ('JU3', 0.6), ('AS8', 0.5), ('PE8', 0.45), ('IC5', 0.62)), hero=('AS11', 0.5), cw=0.36)
        img = shade_np(a); gold_lines(img, xs, slant=160); text_block(img); save('E4_hero_centre', img)
    if go('E7_medallions'):                     # epic impact plate + a timeline of era medallions
        from poster import bg
        a = bg(P + 'AS8.src', (0.5, 0.0), 1.0); img = shade_np(a, dark=0.93, ty=0.82)
        med = [('GD1', 0.55, 0.5, 1.4), ('SN4', 0.5, 0.5, 1.2), ('CA5', 0.5, 0.55, 1.3), ('DE8', 0.36, 0.5, 1.4),
               ('CB11', 0.5, 0.5, 1.2), ('CR4', 0.38, 0.4, 1.6), ('LU7', 0.5, 0.6, 1.4), ('IC5', 0.62, 0.55, 1.5)]
        medallions(img, med, H * 0.53, d=200, gap=60); text_block(img, ty=0.82); save('E7_medallions', img)
