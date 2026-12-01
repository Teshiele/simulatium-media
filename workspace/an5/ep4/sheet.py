import sys,glob
from PIL import Image, ImageDraw
ks=sys.argv[2:]; out=sys.argv[1]; W,H=640,360; cols=4
rows=(len(ks)+cols-1)//cols; s=Image.new('RGB',(W*cols,H*rows))
for i,k in enumerate(ks):
    try: im=Image.open(f'kf/{k}.jpg').convert('RGB').resize((W,H))
    except Exception: im=Image.new('RGB',(W,H))
    d=ImageDraw.Draw(im); d.rectangle((0,0,70,28),fill=(0,0,0)); d.text((5,6),k,fill=(255,255,0))
    s.paste(im,((i%cols)*W,(i//cols)*H))
s.save(out,quality=80)
