import subprocess, sys
from PIL import Image, ImageDraw
ids = sys.argv[2].split(','); out = sys.argv[1]
W, H = 180, 320; T = [0.05, 1.5, 3.0, 4.5, 5.9]
sh = Image.new('RGB', (W * len(T), (H + 18) * len(ids)), (15, 15, 15)); d = ImageDraw.Draw(sh)
for r, k in enumerate(ids):
    for c, t in enumerate(T):
        p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', f'clips/{k}.mp4', '-frames:v', '1', '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        if len(p) == W * H * 3: sh.paste(Image.frombytes('RGB', (W, H), p), (c * W, r * (H + 18) + 18))
    d.text((4, r * (H + 18) + 3), k, fill='yellow')
sh.save(out, quality=85)
