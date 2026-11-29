from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance
src=Image.open('banner_bg.jpg').convert('RGB')
W,H=2560,1440
bg=src.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
bg=ImageEnhance.Brightness(bg).enhance(0.55)
y0,y1=398,1140
strip=src.crop((0,y0,src.width,y1))
s=0.62
sw,sh=int(strip.width*s),int(strip.height*s)
strip=strip.resize((sw,sh),Image.LANCZOS)
# feathered mask
m=Image.new('L',(sw,sh),255);d=ImageDraw.Draw(m)
F=90
for i in range(F):
    a=int(255*i/F)
    d.line([(i,0),(i,sh)],fill=a);d.line([(sw-1-i,0),(sw-1-i,sh)],fill=a)
mv=Image.new('L',(sw,sh),255);dv=ImageDraw.Draw(mv)
for i in range(30):
    a=int(255*i/30);dv.line([(0,i),(sw,i)],fill=a);dv.line([(0,sh-1-i),(sw,sh-1-i)],fill=a)
from PIL import ImageChops
m=ImageChops.multiply(m,mv)
ox,oy=(W-sw)//2,(H-sh)//2
bg.paste(strip,(ox,oy),m)
# text
def spaced(draw,xy,txt,font,sp,fill):
    x,y=xy
    for ch in txt:
        draw.text((x,y),ch,font=font,fill=fill);x+=draw.textlength(ch,font=font)+sp
def width(draw,txt,font,sp): return sum(draw.textlength(c,font=font) for c in txt)+sp*(len(txt)-1)
f1=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Light.otf',78)
f2=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',34)
cx,cy=1530,660
glow=Image.new('RGBA',(W,H),(0,0,0,0));g=ImageDraw.Draw(glow)
t1='SIMULATIUM';sp1=26;w1=width(g,t1,f1,sp1)
t2='What if it happened to you?';sp2=3;w2=width(g,t2,f2,sp2)
spaced(g,(cx-w1/2,cy-50),t1,f1,sp1,(80,230,255,255))
glow=glow.filter(ImageFilter.GaussianBlur(14))
shadow=Image.new('RGBA',(W,H),(0,0,0,0));sd=ImageDraw.Draw(shadow)
sd.ellipse((cx-w1/2-80,cy-120,cx+w1/2+80,cy+130),fill=(0,10,20,150))
shadow=shadow.filter(ImageFilter.GaussianBlur(60))
out=bg.convert('RGBA');out=Image.alpha_composite(out,shadow);out=Image.alpha_composite(out,glow)
t=ImageDraw.Draw(out)
spaced(t,(cx-w1/2,cy-50),t1,f1,sp1,(240,252,255,255))
spaced(t,(cx-w2/2,cy+60),t2,f2,sp2,(120,225,245,255))
out=out.convert('RGB');out.save('Simulatium_banner_2560x1440.jpg',quality=92)
# preview with desktop and mobile safe areas
pv=out.copy();pd=ImageDraw.Draw(pv)
pd.rectangle((0,(H-423)//2,W,(H+423)//2),outline=(255,0,0),width=4)
pd.rectangle(((W-1546)//2,(H-423)//2,(W+1546)//2,(H+423)//2),outline=(255,255,0),width=4)
pv.thumbnail((1280,1280));pv.save('preview_banner.jpg',quality=85)
# avatar
a=Image.open('avatar_src.jpg').convert('RGB').resize((800,800),Image.LANCZOS)
a.save('Simulatium_profile_800.png')
