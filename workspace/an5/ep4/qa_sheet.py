import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
ids=sys.argv[2:]; out=sys.argv[1]; w,h=480,270
sheet=Image.new('RGB',(w*4,h*len(ids)))
for r,sid in enumerate(ids):
    p=f'build/clips/{sid}.mp4'
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    for c,fr in enumerate((0.15,0.4,0.65,0.95)):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{d*fr:.2f}','-i',p,'-vframes','1','-s',f'{w}x{h}','/tmp/q.png'])
        im=Image.open('/tmp/q.png').convert('RGB')
        if c==0: ImageDraw.Draw(im).rectangle([0,0,90,32],fill='black'); ImageDraw.Draw(im).text((4,2),sid,font=f,fill='yellow')
        sheet.paste(im,(c*w,r*h))
sheet.save(out,quality=82)
