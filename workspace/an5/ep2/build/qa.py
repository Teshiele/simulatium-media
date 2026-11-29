"""Contact sheet: 5 frames per clip, one row each. Usage: python3 qa.py out.jpg clip.mp4 ..."""
import sys, subprocess, io
from PIL import Image, ImageDraw
out = sys.argv[1]; fs = sys.argv[2:]; w = 384; rows = []
for f in fs:
    d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    r = []
    for k in range(5):
        raw = subprocess.run(['ffmpeg','-v','error','-ss',f'{d*(0.02+0.96*k/4):.2f}','-i',f,'-frames:v','1','-vf',f'scale={w}:-2','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
        r.append(Image.open(io.BytesIO(raw)).convert('RGB'))
    rows.append((f, r))
h = rows[0][1][0].height; S = Image.new('RGB', (w * 5, h * len(rows))); D = ImageDraw.Draw(S)
for i, (f, r) in enumerate(rows):
    for k, im in enumerate(r): S.paste(im, (k * w, i * h))
    D.text((6, i * h + 6), f.split('/')[-1], fill='yellow')
S.save(out, quality=80)
