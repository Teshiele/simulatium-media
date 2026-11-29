import json, re, requests, concurrent.futures as cf
K = open('/home/claude/bbc/.key').read().strip()
L = json.load(open('vo2/lines.json'))
def norm(t): return re.sub(r"[^a-z0-9 ]", "", re.sub(r"\[[^\]]*\]", "", t.lower()).replace('-', ' ')).split()
def stt(l):
    r = requests.post('https://api.elevenlabs.io/v1/speech-to-text', headers={'xi-api-key': K},
                      files={'file': open(l['out'], 'rb')}, data={'model_id': 'scribe_v1', 'language_code': 'en'})
    return l, r.json().get('text', '')
bad = []
with cf.ThreadPoolExecutor(6) as ex:
    for l, t in ex.map(stt, L):
        a, b = norm(l['text']), norm(t)
        ok = b[:1] == a[:1] and b[-1:] == a[-1:] and abs(len(a) - len(b)) <= 1
        if not ok: bad.append((l['key'], ' '.join(a), '|', ' '.join(b)))
print(len(L), 'checked;', len(bad), 'mismatches')
for x in bad: print(*x)
