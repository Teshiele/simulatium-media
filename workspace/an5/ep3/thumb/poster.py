"""Movie-poster style thumbnails (Tesh 1 Dec): an epic frame from the episode, the SIMULATIUM wordmark, and the episode
title as a cinematic subtitle. 1280x720 (YouTube) + a 2560x1440 master. Usage: python3 thumb/poster.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
W, H = 2560, 1440
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
MONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
WM = Image.open('/home/claude/an5/co2/wordmark.png').convert('RGBA')
WM = WM.crop(WM.getbbox())


def bg(src, focus=(0.5, 0.5), zoom=1.0, warm=1.0):
    im = Image.open(src).convert('RGB')
    s = max(W / im.width, H / im.height) * zoom
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x = int((im.width - W) * focus[0]); y = int((im.height - H) * focus[1])
    im = im.crop((x, y, x + W, y + H))
    im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.08 * warm)
    a = np.asarray(im).astype(np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a *= (1 - 0.45 * np.clip(r - 0.55, 0, 1) ** 1.3)[..., None]                       # vignette
    return a


def shade(a, top=0.0, bottom=0.0, th=0.32, bh=0.42):
    yy = np.linspace(0, 1, H)[:, None, None]
    g = 1 - top * np.clip(1 - yy / th, 0, 1) ** 1.6 - bottom * np.clip((yy - (1 - bh)) / bh, 0, 1) ** 1.4
    return a * g


def glow_text(img, txt, font, size, xy_center, fill=(255, 255, 255), glow=(120, 225, 255), gr=18, ga=0.55, track=0, shadow=0.75):
    f = ImageFont.truetype(font, size)
    if font == MONT: f.set_variation_by_axes([700])
    widths = [f.getlength(c) for c in txt]; tw = sum(widths) + track * (len(txt) - 1)
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    x = xy_center[0] - tw / 2; asc, desc = f.getmetrics(); y = xy_center[1] - (asc + desc) / 2
    for c, w in zip(txt, widths): d.text((x, y), c, font=f, fill=fill + (255,)); x += w + track
    al = layer.getchannel('A')
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); sh.putalpha(al.filter(ImageFilter.GaussianBlur(gr * 0.9)).point(lambda v: int(v * shadow)))
    gl = Image.new('RGBA', img.size, glow + (0,)); gl.putalpha(al.filter(ImageFilter.GaussianBlur(gr)).point(lambda v: int(v * ga)))
    img.alpha_composite(sh); img.alpha_composite(gl); img.alpha_composite(layer)


def wordmark(img, cx, cy, width):
    wm = WM.resize((width, int(WM.height * width / WM.width)), Image.LANCZOS)
    al = wm.getchannel('A')
    sh = Image.new('RGBA', wm.size, (0, 0, 0, 0)); sh.putalpha(al.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.9)))
    pad = Image.new('RGBA', img.size, (0, 0, 0, 0)); x, y = int(cx - wm.width / 2), int(cy - wm.height / 2)
    pad.alpha_composite(sh, (x, y)); pad.alpha_composite(wm, (x, y)); img.alpha_composite(pad)


def rule(img, cx, cy, w, col=(150, 230, 255), a=200):
    d = ImageDraw.Draw(img); d.line((cx - w / 2, cy, cx + w / 2, cy), fill=col + (a,), width=4)


def make(name, src, focus, zoom, top, bottom, layout, title, tag=None, warm=1.0, flip=False, left=0.0):
    a = shade(bg(src, focus, zoom, warm), top, bottom)
    if flip: a = a[:, ::-1].copy()
    if left: a = a * (1 - left * np.clip(1 - np.linspace(0, 1, W) / 0.6, 0, 1) ** 1.1)[None, :, None] * (1 - 0.55 * np.clip((np.linspace(0, 1, H) - 0.45) / 0.55, 0, 1))[:, None, None] ** 1
    img = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    if layout == 'bottom':           # wordmark small at top, title big at the bottom
        wordmark(img, W / 2, 165, 1500)
        if tag: glow_text(img, tag, MONT, 62, (W / 2, H - 395), fill=(210, 240, 255), glow=(90, 200, 255), gr=10, ga=0.5, track=14)
        glow_text(img, title, ANTON, 250, (W / 2, H - 205), gr=26, ga=0.35, track=10)
    elif layout == 'top':            # title at the top, wordmark under it, image owns the lower two-thirds
        wordmark(img, W / 2, 120, 1150)
        glow_text(img, title, ANTON, 240, (W / 2, 330), gr=26, ga=0.35, track=10)
    elif layout == 'left':           # poster block on the left third
        glow_text(img, title, ANTON, 250, (620, 820), gr=24, ga=0.35, track=8)
        if tag: glow_text(img, tag, ANTON, 250, (620, 1070), gr=24, ga=0.35, track=8)
        wordmark(img, 620, 1300, 1000)
    out = img.convert('RGB')
    out.save(f'thumb/poster/{name}.jpg', quality=93)
    out.resize((1280, 720), Image.LANCZOS).save(f'thumb/poster/{name}_1280.jpg', quality=92)
    out.resize((320, 180), Image.LANCZOS).save(f'thumb/poster/{name}_mobile.jpg', quality=90)


if __name__ == '__main__':
    P = 'thumb/poster/'
    make('P1_meteor_hero', P + 'AS13.src', (0.62, 0.5), 1.0, 0.75, 0.85, 'bottom', 'EVERY ERA OF EARTH', 'HOW LONG WOULD YOU SURVIVE?')
    make('P2_sauropod', P + 'JU3.src', (0.5, 0.9), 1.08, 0.9, 0.3, 'top', 'EVERY ERA OF EARTH')
    make('P3_trex', P + 'CR4.src', (0.5, 0.4), 1.0, 0.2, 0.3, 'left', 'EVERY ERA', 'OF EARTH', flip=True, left=0.8)
    make('P5_meteor_hero_alt', P + 'AS11.src', (0.5, 0.45), 1.0, 0.75, 0.85, 'bottom', '4.5 BILLION YEARS', 'HOW LONG WOULD YOU SURVIVE?')
    make('P4_meteor_wide', P + 'AS16.src', (0.5, 0.45), 1.0, 0.7, 0.85, 'bottom', '4.5 BILLION YEARS', 'HOW LONG WOULD YOU SURVIVE?')
