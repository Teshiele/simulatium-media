"""Freeze everything outside a soft mask to the clip's own first frame (Veo animates background crowds)."""
import subprocess,sys
from PIL import Image,ImageDraw,ImageFilter
BOX={'P2':(0,0,.6,1),'N2':(.22,.08,.78,1),'O8':(.28,.25,.72,1),'O9':(.28,.08,.72,1),'D1':(.27,.08,.71,1),'D7':(.24,.04,.8,1),
     'D9':(.30,0,1,1),'Y4':(.5,.04,1,1),'Y15':(.1,.3,.9,1),'O10':(.1,.15,.7,1),'O10b':(.44,.1,.8,1),'Y1':(.25,.15,.75,1)}
def run(sid, src, out, ss=0):
    x0,y0,x1,y1=BOX[sid]; W,H=1920,1080
    dur=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',src]))
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle([x0*W,y0*H,x1*W,y1*H],radius=60,fill=255)
    m.filter(ImageFilter.GaussianBlur(40)).save(f'/tmp/m_{sid}.png')
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-frames:v','1','-vf','scale=1920:1080',f'/tmp/s_{sid}.png'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-loop','1','-i',f'/tmp/s_{sid}.png','-loop','1','-i',f'/tmp/m_{sid}.png',
      '-filter_complex','[0:v]scale=1920:1080,fps=30,format=yuva444p[v];[2:v]format=gray,scale=1920:1080[m];[v][m]alphamerge[va];[1:v]scale=1920:1080,format=yuva444p[s];[s][va]overlay=shortest=1,format=yuv420p[o]',
      '-map','[o]','-map','0:a?','-shortest','-t',str(dur-ss),'-c:v','libx264','-crf','18','-preset','veryfast','-c:a','aac','-b:a','160k',out+'.tmp.mp4'],check=True)
    import os; os.replace(out+'.tmp.mp4',out)
if __name__=='__main__': run(sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]) if len(sys.argv)>4 else 0)
