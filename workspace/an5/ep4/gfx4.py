"""Ep 4 sim-layer graphics (numbers and icons only): life meter, era card, Earth-in-a-day clock, fast-forward icon."""
import math, numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; FM = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
CY = (150, 240, 255)
ON = (110, 235, 140); GREY = (85, 95, 105)


def glow(im, r, col=(120, 230, 255), k=0.7):
    g = im.filter(ImageFilter.GaussianBlur(r)); g2 = Image.new('RGBA', im.size, col + (0,)); g2.putalpha(g.getchannel('A').point(lambda v: int(v * k)))
    return Image.alpha_composite(g2, im)


@lru_cache(maxsize=32)
def life_mask(kind, s):
    """L-mode silhouette: tree, animal, fish, microbe."""
    S = s * 4; im = Image.new('L', (S, S), 0); d = ImageDraw.Draw(im)
    if kind == 'tree':
        d.rectangle((S * .44, S * .55, S * .56, S * .95), fill=255)
        for cx, cy, r in ((.5, .3, .24), (.3, .45, .18), (.7, .45, .18), (.5, .5, .2)): d.ellipse((S * (cx - r), S * (cy - r), S * (cx + r), S * (cy + r)), fill=255)
    elif kind == 'animal':   # four-legged mammal, side view
        d.ellipse((S * .18, S * .38, S * .74, S * .68), fill=255)
        d.ellipse((S * .66, S * .24, S * .9, S * .48), fill=255); d.polygon([(S * .7, S * .3), (S * .74, S * .14), (S * .8, S * .28)], fill=255)
        for x in (.24, .34, .56, .66): d.rounded_rectangle((S * x, S * .58, S * (x + .07), S * .92), S * .03, fill=255)
        d.line((S * .2, S * .48, S * .06, S * .36), fill=255, width=int(S * .05))
    elif kind == 'fish':
        d.ellipse((S * .1, S * .3, S * .72, S * .7), fill=255); d.polygon([(S * .64, S * .5), (S * .94, S * .26), (S * .94, S * .74)], fill=255)
        d.ellipse((S * .2, S * .42, S * .28, S * .5), fill=0)
    else:   # microbe: rod cell with cilia and spots
        d.rounded_rectangle((S * .2, S * .32, S * .8, S * .68), S * .18, fill=255)
        for k in range(9):
            x = S * (.24 + k * .065); d.line((x, S * .32, x - S * .03, S * .2), fill=255, width=int(S * .025)); d.line((x, S * .68, x + S * .03, S * .8), fill=255, width=int(S * .025))
        for x, y in ((.38, .45), (.55, .55), (.66, .44)): d.ellipse((S * (x - .04), S * (y - .04), S * (x + .04), S * (y + .04)), fill=0)
    return im.resize((s, s), Image.LANCZOS)


KINDS = ('tree', 'animal', 'fish', 'microbe')


def life_img(states, t, s=40, gap=14):
    """states: 4 values in 'on' | 'grey' | 'flick' | float 0..1 (fade from grey to on). Returns RGBA strip."""
    im = Image.new('RGBA', (4 * s + 3 * gap + 24, s + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 12, fill=(6, 14, 24, 140))
    for k, (kind, st) in enumerate(zip(KINDS, states)):
        if st == 'flick':
            v = 0.5 + 0.5 * math.sin(t * 23 + k) * math.sin(t * 7.3)
            u = 1.0 if v > 0.45 else 0.15
        elif st == 'on': u = 1.0
        elif st == 'grey': u = 0.0
        else: u = float(st)
        col = tuple(int(GREY[i] + (ON[i] - GREY[i]) * u) for i in range(3))
        c = Image.new('RGBA', (s, s), col + (0,)); c.putalpha(life_mask(kind, s).point(lambda v: int(v * (0.55 + 0.45 * u))))
        if u > 0.5: c = glow(c, 4, ON, 0.5 * u)
        im.alpha_composite(c, (12 + k * (s + gap), 8))
    return im


def ff_icon(s, back=False, col=CY):
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x0 in (0.08, 0.48):
        pts = [(s * x0, s * .15), (s * (x0 + .44), s * .5), (s * x0, s * .85)]
        if back: pts = [(s - x, y) for x, y in pts]
        d.polygon(pts, fill=col + (255,))
    return glow(im, s / 14)


def era_card(num_txt, back=False, size=150):
    f = ImageFont.truetype(FB, size); tw = int(f.getlength(num_txt)); ic = ff_icon(int(size * 0.8), back)
    im = Image.new('RGBA', (ic.width + 40 + tw + size, int(size * 1.5)), (0, 0, 0, 0))
    im.alpha_composite(ic, (size // 4, (im.height - ic.height) // 2))
    t = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(t).text((ic.width + 40 + size // 4, int(size * 0.12)), num_txt, font=f, fill=(235, 250, 255, 255))
    return glow(Image.alpha_composite(im, t), size / 9)


def yr_txt(y):
    if y == 0: return '0'
    return ('+' if y > 0 else '−') + f'{abs(int(y)):,}'


def clock_img(hand_h, marks, readout=None, size=640, pulse=0.0):
    """24-hour dial. hand_h: hour position of the hand (0..24). marks: list of (hour, kind, alpha) with kind in
    'animal' | 'o2' | 'now' | 'sun' | 'arc:a-b'. readout: digital time under the dial."""
    P = 70; S = size; im = Image.new('RGBA', (S + 2 * P, S + 170 + 2 * P), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = S / 2 + P; R = S * 0.42
    d.ellipse((c - R - 18, c - R - 18, c + R + 18, c + R + 18), fill=(6, 14, 24, 170))
    d.ellipse((c - R, c - R, c + R, c + R), outline=CY + (200,), width=5)
    fnum = ImageFont.truetype(FM, 34)
    for h in range(24):
        a = h / 24 * 2 * math.pi - math.pi / 2; r0 = R - (26 if h % 6 == 0 else 14)
        d.line((c + r0 * math.cos(a), c + r0 * math.sin(a), c + R * math.cos(a), c + R * math.sin(a)), fill=CY + (220,), width=4 if h % 6 == 0 else 2)
        if h % 6 == 0:
            tx = f'{h}'; w = fnum.getlength(tx); rr = R - 62
            d.text((c + rr * math.cos(a) - w / 2, c + rr * math.sin(a) - 22), tx, font=fnum, fill=(220, 240, 250, 230))
    for h, kind, al in marks:
        if al <= 0: continue
        if kind.startswith('arc:'):
            a0, a1 = [float(v) for v in kind[4:].split('-')]
            d.arc((c - R + 10, c - R + 10, c + R - 10, c + R - 10), a0 / 24 * 360 - 90, a1 / 24 * 360 - 90, fill=ON + (int(255 * al),), width=16); continue
        a = h / 24 * 2 * math.pi - math.pi / 2; px, py = c + (R + 52) * math.cos(a), c + (R + 52) * math.sin(a)
        if kind == 'animal': ic = Image.new('RGBA', (56, 56), ON + (0,)); ic.putalpha(life_mask('animal', 56).point(lambda v: int(v * al)))
        elif kind == 'o2':
            ic = Image.new('RGBA', (56, 56), (0, 0, 0, 0)); g = ImageDraw.Draw(ic)
            for j, yy in enumerate((.3, .5, .7)): g.line((56 * .1, 56 * yy, 56 * (.9 - .15 * j), 56 * yy), fill=(240, 80, 70, int(255 * al)), width=5)
        elif kind == 'sun':
            ic = Image.new('RGBA', (56, 56), (0, 0, 0, 0)); ImageDraw.Draw(ic).ellipse((6, 6, 50, 50), fill=(240, 90, 60, int(255 * al)))
        else:   # now: pulsing white dot
            r = 12 + 6 * pulse; ic = Image.new('RGBA', (56, 56), (0, 0, 0, 0)); ImageDraw.Draw(ic).ellipse((28 - r, 28 - r, 28 + r, 28 + r), fill=(255, 255, 255, int(255 * al)))
            ic = glow(ic, 6, (255, 255, 255), 0.8)
        im.alpha_composite(ic, (int(px - 28), int(py - 28)))
    a = hand_h / 24 * 2 * math.pi - math.pi / 2
    d.line((c, c, c + (R - 30) * math.cos(a), c + (R - 30) * math.sin(a)), fill=(255, 255, 255, 255), width=8)
    d.ellipse((c - 14, c - 14, c + 14, c + 14), fill=(255, 255, 255, 255))
    if readout:
        f = ImageFont.truetype(FB, 120); w = f.getlength(readout)
        d.text((c - w / 2, S + P + 30), readout, font=f, fill=(235, 250, 255, 255))
    return glow(im, 6)
