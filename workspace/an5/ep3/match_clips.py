"""Download clips listed in a 'media_id url' file, match each to its shot by first-frame MSE vs the start frame, save build/clips/<SID>.mp4."""
import json,subprocess,sys,os,numpy as np
from PIL import Image
plan=json.load(open('clip_plan.json'))
done=json.load(open('clip_map.json')) if os.path.exists('clip_map.json') else {}
def kfimg(mid):
    for p in (f'bible/{mid}.jpg',):
        if os.path.exists(p): return p
    for d in ('build/kf_rr','build/kf'):
        for f in os.listdir(d):
            pass
    return None
# map media id -> local file
loc={}
for fn in ('kf_res.txt','kf_rr1_res.txt','kf_rr2_res.txt'):
    for l in open(fn):
        k,m,_=l.split()
        if m=='FAILED': continue
        p=f'build/kf_rr/{k}.jpg' if fn!='kf_res.txt' else f'build/kf/{k}.jpg'
        loc[int(m)]=p
def small(p): return np.asarray(Image.open(p).convert('RGB').resize((96,54)),dtype=np.float32)
ref={}
for sid,v in plan.items():
    if sid in done: continue
    p=loc.get(v['kf']) or (f"bible/{v['kf']}.jpg" if os.path.exists(f"bible/{v['kf']}.jpg") else None)
    if p: ref.setdefault(v['kf'],(small(p),[]))[1].append(sid)
    else: print('no local kf for',sid,v['kf'])
os.makedirs('build/clips',exist_ok=True)
for l in open(sys.argv[1]):
    mid,url=l.split()
    if mid in done.values(): continue
    tmp=f'/tmp/c_{mid}.mp4'
    subprocess.run(['curl','-s','-o',tmp,url],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-vframes','1','-s','96x54',f'/tmp/f_{mid}.png'],check=True)
    f=np.asarray(Image.open(f'/tmp/f_{mid}.png').convert('RGB'),dtype=np.float32)
    best=sorted(((float(((f-r[0])**2).mean()),k) for k,r in ref.items()))
    if not best: print('nothing left'); break
    err,k=best[0]; sids=[s for s in ref[k][1] if s not in done]
    if not sids or err>900: print('UNMATCHED',mid,round(err),k); os.remove(tmp); continue
    # same start frame used twice (e.g. W12 for CR7 & AS1): assign by duration/prompt order
    sid=sids[0]
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',tmp],capture_output=True,text=True).stdout.strip().split(','))
    if abs(w/h-16/9)>0.02: print('BAD ASPECT',mid,w,h); os.remove(tmp); continue
    out=f'build/clips/{sid}.mp4'
    if True:   # always re-encode: Veo 1080p arrives at ~24 MB per clip
        subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-vf','scale=1920:1080:flags=lanczos' if w>1920 else 'null','-c:v','libx264','-crf','20','-preset','veryfast','-an',out],check=True); os.remove(tmp)
    else: os.replace(tmp,out)
    done[sid]=mid; json.dump(done,open('clip_map.json','w'),indent=1)
    print(sid,mid,round(err),w,h,'shared' if len(sids)>1 else '')
