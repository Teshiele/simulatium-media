"""Match downloaded Veo clips to their request by first frame. Usage: python3 ident.py file.mp4 ..."""
import sys, subprocess, numpy as np, os
from PIL import Image
B='/home/claude/an5/ep2/'
START = dict(S02='build/kf/S02k.jpg',S06='build/kf/S06k.jpg',S10='build/kf/S10k.jpg',S11='build/kf/S11k.jpg',S14='build/kf/S14k.jpg',
 S16='build/kf/S16k.jpg',S15='bible/sb/S14.jpg',C07='bible/sb/C07.jpg',R01='bible/sb/R01.jpg',R02='build/kf/R02k.jpg',R03='build/kf/R03k.jpg',
 R04='bible/sb/R05.jpg',R05='bible/sb/T04.jpg',T02='masters/older.jpg',T05='build/kf/T05k.jpg',X03='bible/sb/X02b.jpg',X09='bible/sb/X05.jpg',
 M01='bible/sb/M01.jpg',M03='bible/sb/M02b.jpg',H01='kf/O1i.jpg',H02='bible/sb/H02a.jpg',D02='bible/sb/D02.jpg',D04='bible/sb/D03.jpg',
 D05='bible/sb/D04.jpg',D07='bible/sb/D05.jpg',D09='kf/O4.jpg',WCU='build/kf/WCU.jpg',C02='build/kf/C02k.jpg',C13='build/kf/C13k.jpg',
 S07='build/kf/S07k.jpg',C01='build/kf/C01k.jpg',Y14='build/kf/Y14k2.jpg')
def sig(im): return np.asarray(im.convert('L').resize((96, 40), Image.BILINEAR), np.float32)
cand = {k: sig(Image.open(B + v)) for k, v in START.items() if os.path.exists(B + v)}
for f in sys.argv[1:]:
    raw = subprocess.run(['ffmpeg','-v','error','-ss','0.05','-i',f,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    import io; im = Image.open(io.BytesIO(raw)); w, h = im.size
    opts = [im, im.crop((0, (h - int(w / 2.357)) // 2, w, (h + int(w / 2.357)) // 2))]
    best = sorted((min(np.abs(sig(o) - c).mean() for o in opts), k) for k, c in cand.items())[:3]
    print(f, [(k, round(s, 1)) for s, k in best])
