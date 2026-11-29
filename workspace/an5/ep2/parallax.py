"""Method C: a 2.5D camera move through a still master image, so nothing in the frozen world can change.
The image is cut into depth layers using its depth map (white = near). The farthest layer has the gaps behind nearer
objects filled in; each layer then moves by an amount set by its depth, like a real dolly, and they are stacked far to near.
Usage: python3 parallax.py image.jpg depth.png out.mp4 --dur 6 --move push|truck|crane|orbit --amt 1.0 [--size 1920x804] [--layers 4]"""
import argparse, subprocess, numpy as np, cv2
ap = argparse.ArgumentParser()
ap.add_argument('img'); ap.add_argument('depth'); ap.add_argument('out')
ap.add_argument('--dur', type=float, default=6); ap.add_argument('--move', default='push'); ap.add_argument('--amt', type=float, default=1.0)
ap.add_argument('--size', default='1920x804'); ap.add_argument('--fps', type=int, default=24); ap.add_argument('--layers', type=int, default=4)
ap.add_argument('--crop', default='')  # x0,y0,x1,y1 fractions of the source to frame (optional)
a = ap.parse_args(); W, H = map(int, a.size.split('x'))
img = cv2.imread(a.img)
D = cv2.imread(a.depth, cv2.IMREAD_GRAYSCALE); D = cv2.resize(D, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC)
if a.crop:
    x0, y0, x1, y1 = [float(v) for v in a.crop.split(',')]; h, w = img.shape[:2]
    img = img[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; D = D[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
ih, iw = img.shape[:2]
s = max(W / iw, H / ih) * 1.10                      # headroom so the frame edges never show
img = cv2.resize(img, (int(iw * s), int(ih * s)), interpolation=cv2.INTER_LANCZOS4)
D = cv2.resize(D, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
D = cv2.medianBlur((D * 255).astype(np.uint8), 5).astype(np.float32) / 255
Hh, Ww = img.shape[:2]
# depth bands by percentile (far -> near)
qs = np.quantile(D, np.linspace(0, 1, a.layers + 1)); qs[0] -= 1e-3; qs[-1] += 1e-3
layers = []
for i in range(a.layers):
    m = ((D > qs[i]) & (D <= qs[i + 1])).astype(np.uint8)
    nearer = (D > qs[i + 1]).astype(np.uint8)
    depth = float(np.median(D[m > 0])) if m.any() else (qs[i] + qs[i + 1]) / 2
    if i == 0:   # far plate: fill everything nearer so moving layers never reveal holes
        hole = cv2.dilate((D > qs[1]).astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
        small = cv2.resize(img, (Ww // 3, Hh // 3)); sh = cv2.resize(hole, (Ww // 3, Hh // 3), interpolation=cv2.INTER_NEAREST)
        fill = cv2.resize(cv2.inpaint(small, sh, 9, cv2.INPAINT_TELEA), (Ww, Hh), interpolation=cv2.INTER_CUBIC)
        col = np.where(hole[:, :, None] > 0, fill, img); al = np.ones((Hh, Ww), np.float32)
    else:        # nearer layers: own pixels plus everything nearer (so edges stay attached), softly feathered
        own = ((D > qs[i])).astype(np.float32)
        al = cv2.GaussianBlur(cv2.dilate(own, np.ones((3, 3), np.uint8)), (0, 0), 1.2); col = img
    layers.append((col.astype(np.float32), al[:, :, None], depth))
n = int(a.dur * a.fps); cx, cy = Ww / 2, Hh / 2
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(a.fps), '-i', '-',
                      '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
for f in range(n):
    u = f / max(1, n - 1); e = u * u * (3 - 2 * u) * 0.6 + u * 0.4
    out = np.zeros((H, W, 3), np.float32)
    for col, al, d in layers:
        w = 0.15 + 0.85 * d; k = a.amt
        z, tx, ty = 1.0, 0.0, 0.0
        if a.move == 'push': z = 1 + 0.05 * k * e * w
        elif a.move == 'truck': tx = -0.03 * Ww * k * (e - 0.5) * w
        elif a.move == 'crane': ty = 0.03 * Hh * k * (e - 0.5) * w
        else: z = 1 + 0.025 * k * e * w; tx = -0.025 * Ww * k * (e - 0.5) * w
        M = np.float32([[z, 0, (1 - z) * cx + tx - (Ww - W) / 2], [0, z, (1 - z) * cy + ty - (Hh - H) / 2]])
        c = cv2.warpAffine(col, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        m = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[:, :, None]
        out = c * m + out * (1 - m)
    p.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('done', a.out)
