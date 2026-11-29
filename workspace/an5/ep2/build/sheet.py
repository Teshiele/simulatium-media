import sys
from PIL import Image, ImageDraw
fs=sys.argv[2:]; out=sys.argv[1]; cols=4; w=480
ims=[Image.open(f).convert('RGB') for f in fs]; hs=[int(w*im.height/im.width) for im in ims]; h=max(hs)
S=Image.new('RGB',(w*cols,h*((len(ims)+cols-1)//cols)));d=ImageDraw.Draw(S)
for i,(f,im) in enumerate(zip(fs,ims)):
    x,y=(i%cols)*w,(i//cols)*h; S.paste(im.resize((w,int(w*im.height/im.width))),(x,y)); d.text((x+6,y+6),f.split('/')[-1][:12],fill='yellow')
S.save(out,quality=82)
