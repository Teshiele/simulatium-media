"""Ep 3 narration: Isla recorded as 5 continuous takes split at era breaks (one voice, one seed, one setting), split on the real pauses
using speech-to-text word timings, one processing chain. Outputs vo/<key>.wav (48 kHz mono) + vo/lines.json."""
import requests, json, base64, os, subprocess, numpy as np, re, sys, difflib, unicodedata
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
V = 'VQsuBbuxLjnKBgYLa5sd'; SR = 44100; SEED = 20000; SEP = '\n\n'
os.chdir('/home/claude/an5/ep3')
lines = []
for m in re.finditer(r'^\*\*([a-z]+_[a-z0-9]+)\*\* (.+)$', open('Simulatium_Ep3_script.md').read().split('## SOURCE CHIPS')[0], re.M):
    lines.append([m.group(1), m.group(2).strip()])
TAG = {'cold_01':'[hushed, awed]','cold_02':'[uneasy]','cold_03':'[awed]','cold_04':'[urgent, serious]','cold_05':'[intrigued]','cold_06':'[ominous]',
 'welcome_01':'[warm, confident]','welcome_sci':'[sincere]','welcome_03':'[playful]','had_01':'[curious]','had_03':'[dry]','had_04':'[playful]',
 'arc_01':'[calm]','arc_02':'[awed]','arc_03':'[wonder]','arc_04':'[light]','arc_05':'[serious]','arc_06':'[quiet, unsettling]','arc_07':'[softly]','arc_08':'[intrigued]','arc_09':'[ominous]',
 'snow_01':'[hushed]','snow_03':'[serious]','snow_04':'[dramatic pause]','snow_06':'[dramatic]','snow_08':'[intrigued]',
 'cam_01':'[lonely, quiet]','cam_02':'[excited]','cam_03':'[amazed]','cam_04':'[playful]','cam_05':'[serious]','cam_07':'[intrigued]',
 'sil_01':'[playful]','sil_02':'[wonder]','sil_04':'[wry]','sil_05':'[sadly]','sil_06':'[encouraging]',
 'dev_01':'[awed]','dev_02':'[excited, curious]','dev_04':'[mysterious]','dev_05':'[tense]','dev_07':'[warm, playful]',
 'carb_01':'[intrigued]','carb_03':'[amazed]','carb_04':'[hopeful]','carb_05':'[confident]','carb_06':'[uneasy]','carb_07':'[dramatic]','carb_08':'[reflective]',
 'perm_01':'[calm]','perm_02':'[tense]','perm_03':'[intrigued]','perm_04':'[tense]','perm_05':'[ominous]',
 'dying_01':'[grave]','dying_02':'[sadly]','dying_03':'[bleak]','dying_04':'[serious]','dying_05':'[sadly]','dying_06':'[quiet]','dying_07':'[hopeful]','dying_08':'[ominous, whispering]',
 'jur_01':'[awed]','jur_02':'[amazed]','jur_03':'[intrigued]','jur_04':'[tense]','jur_05':'[playful, uneasy]',
 'cret_01':'[wonder]','cret_02':'[excited]','cret_03':'[tense]','cret_05':'[ominous]','cret_06':'[quiet]',
 'ast_01':'[calm, peaceful]','ast_02':'[serious]','ast_04':'[light, uneasy]','ast_05':'[grave]','ast_06':'[whispering]','ast_07':'[tense]','ast_08':'[hushed]',
 'ast_09':'[awed, emotional]','ast_10':'[ominous]','ast_11':'[urgent]','ast_12':'[dramatic]','ast_13':'[urgent]','ast_14':'[quiet, serious]','ast_15':'[sadly]','ast_16':'[warm, playful]','ast_17':'[intrigued]',
 'pal_01':'[calm]','pal_02':'[amazed]','pal_03':'[intrigued]','pal_04':'[tense, awed]','pal_05':'[curious]','pal_06':'[wry]',
 'lucy_01':'[quiet]','lucy_02':'[emotional, hushed]','lucy_03':'[tender]','lucy_04':'[warm]','lucy_05':'[serious]','lucy_06':'[warm]','lucy_07':'[hopeful]','lucy_08':'[intrigued]',
 'ice_01':'[calm]','ice_02':'[warm]','ice_03':'[proud]','ice_04':'[warm]','ice_05':'[sincere, emotional]','ice_06':'[warm, triumphant]',
 'today_01':'[warm]','today_02':'[thoughtful]','today_03':'[curious]','today_04':'[amazed, warm]','today_05':'[sincere]','today_06':'[playful]',
 'outro_01':'[intrigued]','outro_02':'[mysterious]','outro_03':'[confident]'}
def txt(k,t): return (TAG.get(k,'')+' '+t.replace('…','...').replace('—',',')).strip()
GRP={'cold':'A','welcome':'A','had':'A','arc':'A','snow':'A','cam':'B','sil':'B','dev':'B','carb':'B','perm':'C','dying':'C','jur':'C','cret':'C','ast':'D','pal':'D','lucy':'E','ice':'E','today':'E','outro':'E'}
TAKE = lambda k: GRP[k.split('_')[0]]
L = [dict(key=k, text=txt(k,t), take=TAKE(k)) for k,t in lines]

def gen(take, texts):
    p = f'vo/takes/{take}.json'
    if os.path.exists(p): return json.load(open(p))
    for _ in range(3):
        r = requests.post(f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=pcm_44100', headers=H, timeout=600,
            json={'text': SEP.join(texts), 'model_id': 'eleven_v3', 'seed': SEED,
                  'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8, 'style': 0.0, 'use_speaker_boost': True}})
        d = r.json() if r.headers.get('content-type','').startswith('application/json') else {}
        if 'audio_base64' in d: break
        print(take, r.status_code, str(d)[:200], flush=True)
    else: sys.exit(f'take {take} failed')
    open(f'vo/takes/{take}.pcm','wb').write(base64.b64decode(d['audio_base64']))
    json.dump({'text': SEP.join(texts), 'al': d['alignment']}, open(p,'w')); return json.load(open(p))

def stt(take):
    p = f'vo/takes/{take}_stt.json'
    if os.path.exists(p): return json.load(open(p))
    mp3 = f'vo/takes/{take}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i',f'vo/takes/{take}.pcm','-b:a','96k',mp3], check=True)
    for _ in range(3):
        r = requests.post('https://api.elevenlabs.io/v1/speech-to-text', headers=H, timeout=600, files={'file': open(mp3,'rb')},
                          data={'model_id':'scribe_v1','language_code':'en','timestamps_granularity':'character'})
        if r.status_code == 200: break
    os.remove(mp3); w = [x for x in r.json()['words'] if x.get('type') != 'spacing']
    json.dump(w, open(p,'w')); return w

def nc(t):
    t = re.sub(r'\[[^\]]*\]',' ',t).lower(); return [c for c in t if unicodedata.category(c)[0] in 'LN']

def envelope(x, hop=0.01, win=0.03):
    h, w = int(hop*SR), int(win*SR); n = max(1,(len(x)-w)//h)
    c = np.cumsum(np.concatenate([[0], x.astype(np.float64)**2]))
    return 20*np.log10(np.sqrt((c[np.arange(n)*h+w]-c[np.arange(n)*h])/w+1e-12)), hop

def split(x, texts, take):
    sc = []
    for k,t in enumerate(texts): sc += [(c,k) for c in nc(t)]
    tc = []
    for w in stt(take):
        cs = nc(w['text']); a,b = w['start'], w['end']
        for i,c in enumerate(cs): tc.append((c, a+(b-a)*i/len(cs), a+(b-a)*(i+1)/len(cs)))
    sm = difflib.SequenceMatcher(None,[c for c,_ in sc],[c for c,_,_ in tc],autojunk=False); t0={}; t1={}
    for a,b,n in sm.get_matching_blocks():
        for i in range(n):
            k = sc[a+i][1]; t0.setdefault(k, tc[b+i][1]); t1[k] = tc[b+i][2]
    miss = [k for k in range(len(texts)) if k not in t0]
    if miss: print('WARNING lines not found in STT:', take, miss)
    bounds = [(t0[k], t1[k]) for k in range(len(texts))]
    db, hop = envelope(x); ref = np.percentile(db,95); sp = db > max(-42, ref-38)
    def gap(e0, s1):
        lo, hi = max(int((min(e0,s1)-0.15)/hop),0), min(int((max(e0,s1)+0.15)/hop)+1, len(sp)); best=None; i=lo
        while i < hi:
            if not sp[i]:
                j=i
                while j < len(sp) and not sp[j]: j+=1
                if best is None or (j-i) > (best[1]-best[0]): best=(i,j)
                i=j
            else: i+=1
        if best is None or (best[1]-best[0])*hop < 0.04:
            k = int(np.argmin(db[lo:hi]))+lo; return k*hop,(k+1)*hop
        return best[0]*hop, best[1]*hop
    st=[max(0,int(np.argmax(sp))*hop-0.08)]; en=[]
    for (s0,e0),(s1,e1) in zip(bounds,bounds[1:]):
        g0,g1 = gap(e0,s1); short = g1-g0 < 0.3
        en.append((g0+g1)/2 if short else min(g0+0.22, g1-0.08)); st.append((g0+g1)/2 if short else max(g1-0.08,g0))
    en.append(min(len(x)/SR, np.nonzero(sp)[0][-1]*hop+0.33))
    return list(zip(st,en))

def lufs(pcm):
    o = subprocess.run(['ffmpeg','-v','info','-f','s16le','-ar',str(SR),'-ac','1','-i',pcm,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])

for take in sorted(set(l['take'] for l in L)):
    TL = [l for l in L if l['take']==take]
    gen(take, [l['text'] for l in TL])
    pcm = f'vo/takes/{take}.pcm'; x = np.frombuffer(open(pcm,'rb').read(), np.int16).astype(np.float32)/32768
    g = -13 - lufs(pcm)
    for l,(a,b) in zip(TL, split(x, [l['text'] for l in TL], take)):
        seg = x[int(a*SR):int(b*SR)].copy(); f=int(0.005*SR); seg[:f]*=np.linspace(0,1,f); fo=int(0.06*SR); seg[-fo:]*=np.linspace(1,0,fo)
        raw='vo/takes/_s.f32'; seg.tofile(raw); out=f"vo/{l['key']}.wav"
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i',raw,'-af',
            f'volume={g:.2f}dB,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,aresample=48000','-c:a','pcm_s16le',out],check=True)
        l['dur']=round((b-a),3); l['ta']=round(a,3); l['tb']=round(b,3)
    os.remove('vo/takes/_s.f32'); print(take, len(TL), 'lines', f'{sum(l["dur"] for l in TL):.1f}s', flush=True)
json.dump(L, open('vo/lines.json','w'), indent=0)
print('total', round(sum(l['dur'] for l in L),1), 's')
