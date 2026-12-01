import json, requests, re, difflib, os
from concurrent.futures import ThreadPoolExecutor
K=open('/home/claude/bbc/.key').read().strip(); H={'xi-api-key':K}
L=json.load(open('vo/lines.json'))
def norm(t): return re.sub(r'[^a-z0-9 ]','',re.sub(r'\[[^\]]*\]',' ',t.lower().replace('...',' '))).split()
def chk(l):
    r=requests.post('https://api.elevenlabs.io/v1/speech-to-text',headers=H,timeout=300,files={'file':open(f"vo/{l['key']}.wav",'rb')},data={'model_id':'scribe_v1','language_code':'en'})
    got=norm(r.json().get('text','')); want=norm(l['text'])
    ratio=difflib.SequenceMatcher(None,want,got).ratio()
    ok = ratio>0.85 and got[:1]==want[:1] and got[-1:]==want[-1:]
    return l['key'],round(ratio,2),ok,' '.join(got)
with ThreadPoolExecutor(6) as ex: R=list(ex.map(chk,L))
bad=[r for r in R if not r[2]]
for r in bad: print('FLAG',r[0],r[1],'|',r[3][:120])
print(len(R)-len(bad),'/',len(R),'pass')
json.dump(R,open('vo/stt_check.json','w'),indent=0)
