import subprocess, sys
from PIL import Image, ImageDraw
f = sys.argv[1]; T = [float(x) for x in sys.argv[2].split(',')]; out = sys.argv[3]
W, H = 216, 384
sh = Image.new('RGB', (W * len(T), H + 16), (15, 15, 15)); d = ImageDraw.Draw(sh)
for c, t in enumerate(T):
    p = subprocess.run(['ffmpeg', '-v', 'error', *(['-sseof', '-0.3'] if t < 0 else ['-ss', str(t)]), '-i', f, *([] if t < 0 else ['-frames:v', '1']), '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    sh.paste(Image.frombytes('RGB', (W, H), p[-W*H*3:]), (c * W, 16)); d.text((c * W + 3, 2), f'{t}', fill='yellow')
sh.save(out)
