import sys, numpy as np, math
sys.path.insert(0,'/home/claude/an5/ep')
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import simfx
FONT='/usr/share/fonts/opentype/inter/Inter-Black.otf'
def face(im):
    a=np.asarray(im).astype(int); m=(a[...,1]>190)&(a[...,2]>190)&(a[...,0]<150)
    from scipy import ndimage
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); k=int(np.argmax(sz))+1
    ys,xs=np.nonzero(lab==k); return int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())
def sun(d,cx,cy,r,col):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
    for k in range(8):
        a=k*math.pi/4; d.line((cx+math.cos(a)*r*1.4,cy+math.sin(a)*r*1.4,cx+math.cos(a)*r*1.9,cy+math.sin(a)*r*1.9),fill=col,width=max(2,int(r*0.28)))
def make(n,label,mirror,icon=False):
    im=Image.open(n+'.jpg').convert('RGB')
    if mirror: im=ImageOps.mirror(im)
    x0,y0,x1,y1=face(im); cx,cy=(x0+x1)/2,(y0+y1)/2; rw,rh=(x1-x0)/2,(y1-y0)/2
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.ellipse((cx-rw*1.03,cy-rh*1.03,cx+rw*1.03,cy+rh*1.03),fill=(6,18,28,255))
    d.ellipse((cx-rw*0.97,cy-rh*0.97,cx+rw*0.97,cy+rh*0.97),outline=(120,235,255,200),width=max(3,int(rw*0.04)))
    col=(150,245,255,255)
    # sigil top of display
    s=int(rw*0.42); g=simfx.sigil(s).resize((s,int(s*rh/rw)))
    ov.alpha_composite(g,(int(cx-s/2),int(cy-rh*0.78)))
    fs=int(rw*(0.52 if len(label)>4 else 0.62)); f=ImageFont.truetype(FONT,fs)
    tw=d.textlength(label,font=f); ty=cy-fs*0.42
    if icon:
        sr=fs*0.22; tot=tw+sr*4.2; tx=cx-tot/2+sr*4.2; sun(d,cx-tot/2+sr*1.9,ty+fs*0.55,sr,col)
    else: tx=cx-tw/2
    d.text((tx,ty),label,font=f,fill=col)

    # glow only from the bright text, keep base disc sharp
    out=Image.alpha_composite(im.convert('RGBA'),ov)
    gl=Image.new('RGBA',im.size,(0,0,0,0)); gd=ImageDraw.Draw(gl); gd.text((tx,ty),label,font=f,fill=(120,240,255,170))
    out=Image.alpha_composite(out,gl.filter(ImageFilter.GaussianBlur(rw*0.05)))
    out=out.convert('RGB')
    out.resize((1920,1080),Image.LANCZOS).save(f'Ep3_thumb_{n}.jpg',quality=93)
    out.resize((1280,720),Image.LANCZOS).save(f'Ep3_thumb_{n}_1280.jpg',quality=92)
    out.resize((480,270),Image.LANCZOS).save(f'Ep3_thumb_{n}_mobile.jpg',quality=90)
make('A','0:09',False); make('B','0:07',False); make('C','1,095',True,icon=True)
