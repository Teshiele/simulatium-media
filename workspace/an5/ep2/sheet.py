import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
ids=sys.argv[2:]; out=sys.argv[1]
rows={l.split()[0]:l.split() for l in open('kf_res.txt')}
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',28)
ims=[]
for i in ids:
  p=f'kf/{i}.jpg'
  if not os.path.exists(p): subprocess.run(['curl','-s','-o',p,rows[i][2]])
  im=Image.open(p).convert('RGB').resize((640,360));d=ImageDraw.Draw(im);d.rectangle((0,0,90,40),fill=(0,0,0));d.text((6,4),i,font=f,fill=(255,255,0));ims.append(im)
c=3;r=(len(ims)+c-1)//c
S=Image.new('RGB',(640*c,360*r))
for k,im in enumerate(ims): S.paste(im,((k%c)*640,(k//c)*360))
S.save(out,quality=85)
