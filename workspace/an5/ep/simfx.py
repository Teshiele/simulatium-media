"""Simulatium 'sim layer' FX: sigil, grid rez/derez transition, HUD readout, letterbox corner marker."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
CYAN = np.array([120, 235, 255], np.float32)

def sigil(s, col=(150, 240, 255)):
    """Language-neutral mark: ring + 3x3 grid of nodes, bright centre node."""
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w = max(2, s // 22)
    d.ellipse((w, w, s - w, s - w), outline=(*col, 255), width=w)
    g = [0.32, 0.5, 0.68]
    for i, x in enumerate(g):
        d.line((s * x, s * 0.3, s * x, s * 0.7), fill=(*col, 110), width=max(1, w // 2))
        d.line((s * 0.3, s * x, s * 0.7, s * x), fill=(*col, 110), width=max(1, w // 2))
        for y in g:
            r = s * (0.07 if (x == 0.5 and y == 0.5) else 0.035)
            d.ellipse((s * x - r, s * y - r, s * x + r, s * y + r), fill=(*col, 255 if (x == 0.5 and y == 0.5) else 200))
    glow = im.filter(ImageFilter.GaussianBlur(s / 18))
    return Image.alpha_composite(glow, im)

def rez(A, B, p, cell=24, band=0.22):
    """Transition A->B at progress p (0..1): a scan front sweeps left->right; behind it B resolves out of
    glowing grid cells, ahead A breaks into cells. A,B: HxWx3 uint8."""
    H, W, _ = A.shape
    x = np.arange(W)[None, :] / W
    front = -band + p * (1 + 2 * band)
    dist = (x - front) / band                       # <-1 fully B, >1 fully A
    rng = np.random.default_rng(7)
    cw, ch = W // cell + 1, H // cell + 1
    jitter = np.kron(rng.random((ch, cw)), np.ones((cell, cell)))[:H, :W] * 1.2 - 0.6
    m = np.clip((dist + jitter + 1) / 2, 0, 1)       # 0 -> B, 1 -> A (blocky edge)
    # pixelate both inside the band
    def pix(I):
        sm = Image.fromarray(I).resize((cw, ch), Image.BILINEAR).resize((cw * cell, ch * cell), Image.NEAREST)
        return np.asarray(sm)[:H, :W].astype(np.float32)
    inband = np.clip(1 - np.abs(dist), 0, 1)[..., None]
    Af = A.astype(np.float32) * (1 - inband) + pix(A) * inband
    Bf = B.astype(np.float32) * (1 - inband) + pix(B) * inband
    out = Bf * (1 - m[..., None]) + Af * m[..., None]
    # grid lines + glow in the band
    yy, xx = np.mgrid[:H, :W]
    grid = ((xx % cell) < 2) | ((yy % cell) < 2)
    gl = grid * inband[..., 0] * 0.55
    edge = np.exp(-((dist) ** 2) / 0.02) * 0.9          # bright scan line
    glow = np.clip(gl + edge[..., :] if edge.ndim == 2 else gl, 0, 1)
    out = out * (1 - glow[..., None] * 0.6) + CYAN * glow[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

def hud(img, items, a=1.0):
    """items: list of (icon_kind, text). Thin readout, top-left of picture area, numbers/icons only."""
    im = img.convert('RGBA'); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = ImageFont.truetype(FONT, 40); x, y = 110, 90
    pw = max(d.textlength(t, font=f) for _, t in items) + 110
    panel = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(panel).rounded_rectangle((80, 70, 80 + pw, 90 + 60 * len(items)), 14, fill=(6, 14, 24, int(150 * a)))
    lay.alpha_composite(panel.filter(ImageFilter.GaussianBlur(2)))
    for kind, txt in items:
        ic = icon(kind, 40); c = Image.new('RGBA', ic.size, (150, 240, 255, 0)); c.putalpha(ic.point(lambda v: int(v * a)))
        lay.alpha_composite(c, (x, y + 4)); d.text((x + 56, y), txt, font=f, fill=(235, 250, 255, int(240 * a)))
        y += 60
    d.line((96, 84, 96, y - 8), fill=(150, 240, 255, int(200 * a)), width=2)
    return Image.alpha_composite(im, lay).convert('RGB')

def icon(kind, s):
    im = Image.new('L', (s, s), 0); d = ImageDraw.Draw(im); w = max(2, s // 14); c = s / 2
    if kind == 'clock':   # hourglass-ish: time travel
        d.polygon([(s * .2, s * .1), (s * .8, s * .1), (s * .5, s * .5)], outline=255, width=w)
        d.polygon([(s * .2, s * .9), (s * .8, s * .9), (s * .5, s * .5)], fill=255)
    elif kind == 'temp':
        d.rounded_rectangle((s * .4, s * .05, s * .6, s * .7), s * .1, outline=255, width=w); d.ellipse((s * .28, s * .6, s * .72, s * .98), fill=255)
    elif kind == 'pin':
        d.ellipse((s * .2, s * .05, s * .8, s * .65), fill=255); d.polygon([(s * .25, s * .45), (s * .75, s * .45), (s * .5, s * .98)], fill=255)
        d.ellipse((s * .4, s * .22, s * .6, s * .42), fill=0)
    return im

def marker(img, clock_txt, sun=False, a=1.0):
    """Corner marker in the top letterbox bar (outside the picture): sigil + live dot + sim clock."""
    im = img.convert('RGBA'); s = 60
    sg = sigil(s); sg.putalpha(sg.getchannel('A').point(lambda v: int(v * 0.85 * a)))
    im.alpha_composite(sg, (40, (138 - s) // 2))
    d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 38)
    d.ellipse((114, 62, 128, 76), fill=(255, 90, 80, int(220 * a)))
    x = 142
    if sun:
        ic = icon_sun(36); c = Image.new('RGBA', ic.size, (220, 240, 250, 0)); c.putalpha(ic.point(lambda v: int(v * .8 * a))); im.alpha_composite(c, (x, 52)); x += 46
    d.text((x, 47), clock_txt, font=f, fill=(220, 240, 250, int(200 * a)))
    return im.convert('RGB')

def icon_sun(s):
    im = Image.new('L', (s, s), 0); d = ImageDraw.Draw(im); c = s / 2; r = s * .2
    d.ellipse((c - r, c - r, c + r, c + r), fill=255)
    for k in range(8):
        a = k * np.pi / 4; d.line((c + s * .3 * np.cos(a), c + s * .3 * np.sin(a), c + s * .46 * np.cos(a), c + s * .46 * np.sin(a)), fill=255, width=2)
    return im
