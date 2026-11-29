"""Watch readout compositor (from Ep 1 build_ep.watch_patch), size-agnostic: tracks the lit cyan watch display
and composites dark LCD digits (or a sun icon + number) onto it."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
DIGIT = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'

def sun_icon(s):
    im = Image.new('L', (s, s), 0); d = ImageDraw.Draw(im); c = s / 2; r = s * 0.2
    d.ellipse((c - r, c - r, c + r, c + r), fill=255)
    for k in range(8):
        a = k * np.pi / 4; d.line((c + np.cos(a) * s * 0.3, c + np.sin(a) * s * 0.3, c + np.cos(a) * s * 0.46, c + np.sin(a) * s * 0.46), fill=255, width=max(2, s // 12))
    return im

def layer(txt, size):
    if txt.startswith('sun:'):
        n = txt[4:]; fs = int(size * (0.42 if len(n) < 3 else 0.34)); font = ImageFont.truetype(DIGIT, fs)
        bb = font.getbbox(n); tw, th = bb[2], bb[3]; ic = int(fs * 0.95)
        L = Image.new('L', (ic + tw + 60, max(ic, th) + 40), 0)
        L.paste(sun_icon(ic), (20, (L.height - ic) // 2)); ImageDraw.Draw(L).text((ic + 30, 20 - bb[1] // 2), n, font=font, fill=255)
        return L
    fs = int(size * 0.42); font = ImageFont.truetype(DIGIT, fs); bb = font.getbbox(txt)
    L = Image.new('L', (bb[2] + 40, bb[3] + 40), 0); ImageDraw.Draw(L).text((20, 20 - bb[1] // 2), txt, font=font, fill=255)
    return L

def patch(frames, txt_of, t_on=0.3, thr=(160, 170, 45), fps=24):
    """frames: list of HxWx3 uint8 RGB. txt_of: str or function(frame_index)->str."""
    H, W = frames[0].shape[:2]; track = []; prev = None
    for f in frames:
        a = f.astype(np.int16)
        m = (a[:, :, 1] > thr[0]) & (a[:, :, 2] > thr[1]) & ((a[:, :, 2] - a[:, :, 0]) > thr[2])
        if prev is not None:
            yy, xx = np.ogrid[:H, :W]; m &= ((xx - prev[0]) ** 2 + (yy - prev[1]) ** 2) < (W * 0.14) ** 2
        ys, xs = np.nonzero(m)
        if len(xs) < 200: track.append(track[-1] if track else None); continue
        if prev is None:
            mx, my = np.median(xs), np.median(ys); keep = (abs(xs - mx) < W * 0.14) & (abs(ys - my) < W * 0.14); xs, ys = xs[keep], ys[keep]
        cx, cy = xs.mean(), ys.mean()
        cov = np.cov(np.vstack([xs - cx, ys - cy])); ev, evec = np.linalg.eigh(cov)
        ang = np.degrees(np.arctan2(evec[1, 1], evec[0, 1])); ang = ((ang + 45) % 90) - 45
        track.append((cx, cy, ang, np.sqrt(len(xs)))); prev = (cx, cy)
    first = next((t for t in track if t is not None), None)
    if first is None: print('  ! watch not found'); return frames
    track = [t if t is not None else first for t in track]
    tr = np.array(track); k = 7; pad = np.pad(tr, ((k // 2, k // 2), (0, 0)), mode='edge')
    sm = np.array([pad[i:i + k].mean(0) for i in range(len(tr))]); size0 = np.median(sm[:, 3]); out = []; cache = {}
    for i, f in enumerate(frames):
        t = i / fps; alpha = 0 if t < t_on else min(1, (t - t_on) / 0.25)
        if alpha <= 0: out.append(f); continue
        txt = txt_of(i) if callable(txt_of) else txt_of
        if txt not in cache: cache[txt] = layer(txt, size0)
        base = cache[txt]; cx, cy, ang, size = sm[i]; sc = size / size0
        lay = base.resize((max(1, int(base.width * sc)), max(1, int(base.height * sc))), Image.BICUBIC)
        lay = lay.rotate(-ang, resample=Image.BICUBIC, expand=True).filter(ImageFilter.GaussianBlur(0.8))
        Lm = np.zeros((H, W), np.float32); lx, ly = int(cx - lay.width / 2), int(cy - lay.height / 2)
        la = np.asarray(lay, np.float32) / 255 * alpha
        x0, y0 = max(0, lx), max(0, ly); x1, y1 = min(W, lx + lay.width), min(H, ly + lay.height)
        if x1 > x0 and y1 > y0: Lm[y0:y1, x0:x1] = la[y0 - ly:y1 - ly, x0 - lx:x1 - lx]
        arr = f.astype(np.float32); ink = np.array([12, 46, 60], np.float32)
        arr = arr * (1 - 0.88 * Lm[:, :, None]) + ink * (0.88 * Lm[:, :, None])
        out.append(np.clip(arr, 0, 255).astype(np.uint8))
    return out
