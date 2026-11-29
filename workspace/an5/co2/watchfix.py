"""Re-composite watch digits with per-frame tracking (position, size, tilt) and in-display blending."""
import subprocess, json, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FPS = 24; W, H = 1920, 804
S = json.load(open('tl.json'))['starts']
SEG0 = S['watch']; SRC_IN = 0.3
T0, T1 = SEG0 + 0.55, S['turn']          # patch window (after the dissolve-in, up to the hard cut)
G = ("scale=1920:-2:flags=lanczos,crop=1920:804,eq=contrast=1.06:saturation=1.08:gamma=0.98,"
     "colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.02,vignette=PI/5,noise=alls=5:allf=t")
s0 = SRC_IN + (T0 - SEG0); dur = T1 - T0
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{s0:.4f}', '-i', 'clips/v13.mp4', '-t', f'{dur:.4f}', '-vf', f'fps={FPS},{G}',
                      '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
n = len(F); print('frames', n)
# --- track the glowing cyan display: centroid, size, angle (PCA)
track = []
prev = None
for f in F:
    a = f.astype(np.int16)
    m = (a[:, :, 1] > 165) & (a[:, :, 2] > 175) & ((a[:, :, 2] - a[:, :, 0]) > 45)
    m[:, :900] = False
    if prev is not None:
        cx, cy = prev; yy, xx = np.ogrid[:H, :W]; m &= ((xx - cx) ** 2 + (yy - cy) ** 2) < 220 ** 2
    ys, xs = np.nonzero(m)
    cx, cy = xs.mean(), ys.mean()
    cov = np.cov(np.vstack([xs - cx, ys - cy])); ev, evec = np.linalg.eigh(cov)
    major = evec[:, 1]; ang = np.degrees(np.arctan2(major[1], major[0]))
    ang = ((ang + 45) % 90) - 45            # square-ish display: fold to nearest axis
    size = np.sqrt(len(xs))                  # ~ side length of the lit area
    track.append((cx, cy, ang, size)); prev = (cx, cy)
tr = np.array(track)
# smooth (centred moving average, 5 frames) to remove mask jitter but keep true motion
k = 5; pad = np.pad(tr, ((k // 2, k // 2), (0, 0)), mode='edge')
sm = np.array([pad[i:i + k].mean(0) for i in range(n)])
print('x range', sm[:, 0].min().round(1), sm[:, 0].max().round(1), 'angle', sm[:, 2].min().round(1), sm[:, 2].max().round(1), 'size', sm[:, 3].mean().round(1))
font_path = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
out = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-vf', 'pad=1920:1080:0:138:black,format=yuv420p', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', 'patch.mp4'], stdin=subprocess.PIPE)
for i, f in enumerate(F):
    t_seg = (T0 - SEG0) + i / FPS
    alpha = 0 if t_seg < 1.0 else min(1, (t_seg - 1.0) / 0.25)
    img = Image.fromarray(f)
    if alpha > 0:
        cx, cy, ang, size = sm[i]
        txt = f"00:{int(max(0, t_seg - 1.0)):02d}"
        fs = int(size * 0.42)
        font = ImageFont.truetype(font_path, fs)
        tw, th = font.getbbox(txt)[2], font.getbbox(txt)[3]
        layer = Image.new('L', (tw + 40, th + 40), 0)
        ImageDraw.Draw(layer).text((20, 20 - font.getbbox(txt)[1] // 2), txt, font=font, fill=255)
        layer = layer.rotate(-ang, resample=Image.BICUBIC, expand=True).filter(ImageFilter.GaussianBlur(0.8))
        L = np.zeros((H, W), np.float32)
        lx, ly = int(cx - layer.width / 2), int(cy - layer.height / 2)
        la = np.asarray(layer, np.float32) / 255 * alpha
        x0, y0 = max(0, lx), max(0, ly); x1, y1 = min(W, lx + layer.width), min(H, ly + layer.height)
        L[y0:y1, x0:x1] = la[y0 - ly:y1 - ly, x0 - lx:x1 - lx]
        arr = np.asarray(img, np.float32)
        # LCD-style: digits darken the lit display (multiply towards deep teal), soft halo keeps the glow around them
        ink = np.array([12, 46, 60], np.float32)
        arr = arr * (1 - 0.88 * L[:, :, None]) + ink * (0.88 * L[:, :, None])
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    out.stdin.write(np.asarray(img).tobytes())
out.stdin.close(); out.wait()
json.dump({'T0': T0, 'T1': T1}, open('patch.json', 'w')); print('patch', T0, T1)
