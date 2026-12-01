"""Native dubs of the Ep 4 narration (copy of Ep 3 gen_dub3.py) (adapted from Ep 1 gen_dub.py), recorded like the English: a few continuous takes per language (same take
structure A-F), one voice, one seed, one setting, split on the real pauses in the audio, one processing chain.
Usage: python3 gen_dub.py es,pt,...   Outputs dub/<lang>/<key>.wav (48 kHz mono) and dub/<lang>/lines.json."""
import requests, json, base64, os, subprocess, numpy as np, sys, re
os.chdir('/home/claude/an5/ep4')
from concurrent.futures import ThreadPoolExecutor
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
VOICES = json.load(open('/home/claude/bbc/rts/voices.json'))
SR = 44100; SEED = 20000; SEP = '\n\n'
EN = json.load(open('vo/lines.json'))
# window per line = room until the next line in the final timeline (last line of a section: its English length + 0.4 s,
# because it is spoken over the derez exactly like the English)
_TL = json.load(open('timeline.json')); _D = {l['key']: l['dur'] for l in EN}; _W = {}
for _s in _TL['sections']:
    for _i, _l in enumerate(_s['lines']):
        _W[_l['key']] = (_s['lines'][_i + 1]['a'] - _l['a'] - 0.25) if _i + 1 < len(_s['lines']) else _D[_l['key']] + 0.4
for _l in EN: _l['win'] = round(_W[_l['key']], 3)
TEMPO_MAX = 1.10


def tr(lang):
    d = {}
    for x in open(f'dub/tr/{lang}.txt', encoding='utf-8'):
        if x.strip():
            k, t = x.rstrip('\n').split('|', 1); d[k] = t.strip()
    return d


def gen(lang, take, texts):
    os.makedirs(f'dub/{lang}/takes', exist_ok=True)
    p = f'dub/{lang}/takes/{take}.json'
    if os.path.exists(p): return json.load(open(p))
    text = SEP.join(texts)
    sf = f'dub/{lang}/takes/{take}.seed'; seed = SEED + (int(open(sf).read()) if os.path.exists(sf) else 0)
    for attempt in range(3):
        r = requests.post(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICES["isla_" + lang]}/with-timestamps?output_format=pcm_44100',
                          headers=H, timeout=600,
                          json={'text': text, 'model_id': 'eleven_v3', 'language_code': lang, 'seed': seed,
                                'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8, 'style': 0.0, 'use_speaker_boost': True}})
        d = r.json() if r.headers.get('content-type', '').startswith('application/json') else {}
        if 'audio_base64' in d: break
        print(lang, take, r.status_code, str(d)[:300], flush=True)
    else:
        raise SystemExit(f'{lang} {take} failed')
    open(f'dub/{lang}/takes/{take}.pcm', 'wb').write(base64.b64decode(d['audio_base64']))
    json.dump({'text': text, 'al': d['alignment']}, open(p, 'w'), ensure_ascii=False)
    return json.load(open(p))


def envelope(x, hop=0.01, win=0.03):
    h, w = int(hop * SR), int(win * SR); n = max(1, (len(x) - w) // h)
    c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2]))
    e = np.sqrt((c[np.arange(n) * h + w] - c[np.arange(n) * h]) / w + 1e-12)
    return 20 * np.log10(e), hop


def _norm_chars(t):
    import unicodedata
    t = re.sub(r'\[[^\]]*\]', ' ', t).lower()
    return [c for c in t if unicodedata.category(c)[0] in 'LN']


def stt_take(lang, take):
    """Word timings of the whole take from speech-to-text (cached)."""
    p = f'dub/{lang}/takes/{take}_stt.json'
    if os.path.exists(p): return json.load(open(p))
    wav = f'dub/{lang}/takes/{take}_stt.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', f'dub/{lang}/takes/{take}.pcm', '-b:a', '96k', wav], check=True)
    for _ in range(3):
        r = requests.post('https://api.elevenlabs.io/v1/speech-to-text', headers=H, timeout=600, files={'file': open(wav, 'rb')},
                          data={'model_id': 'scribe_v1', 'language_code': lang, 'timestamps_granularity': 'character'})
        if r.status_code == 200: break
    os.remove(wav)
    w = [x for x in r.json()['words'] if x.get('type') != 'spacing']
    json.dump(w, open(p, 'w'), ensure_ascii=False); return w


def split(x, meta, texts, lang=None, take=None):
    """Line boundaries: spoken start/end of each line from speech-to-text word timings mapped onto the script text,
    then the cut goes in the silence between them (never inside a line)."""
    chars = meta['al']['characters']; st = meta['al']['character_start_times_seconds']; en = meta['al']['character_end_times_seconds']
    # script chars with line index
    sc = []
    for k, t in enumerate(texts):
        sc += [(c, k, j) for j, c in enumerate(_norm_chars(t))]
    # transcript chars with times
    W = stt_take(lang, take); tc = []
    for w in W:
        cs = _norm_chars(w['text']); 
        if not cs: continue
        a, b = w['start'], w['end']
        for i, c in enumerate(cs): tc.append((c, a + (b - a) * i / len(cs), a + (b - a) * (i + 1) / len(cs)))
    import difflib
    sm = difflib.SequenceMatcher(None, [x[0] for x in sc], [c for c, _, _ in tc], autojunk=False)
    t0 = {}; t1 = {}; j0 = {}; j1 = {}
    for a, b, n in sm.get_matching_blocks():
        for i in range(n):
            k, j = sc[a + i][1], sc[a + i][2]; _, s_, e_ = tc[b + i]
            if k not in t0: t0[k] = s_; j0[k] = j
            t1[k] = e_; j1[k] = j
    # TTS alignment as fallback
    text = meta['text']; tag = np.zeros(len(text), bool); depth = 0
    for i, c in enumerate(text):
        if c == '[': depth = 1
        tag[i] = depth == 1
        if c == ']': depth = 0
    pos = 0; al = []
    for t in texts:
        i0 = text.index(t, pos); i1 = i0 + len(t); pos = i1
        idx = [i for i in range(i0, i1) if chars[i].strip() and not tag[i]]
        al.append((st[idx[0]], en[idx[-1]]))
    # per-line TTS times of each normalised char: when the first/last words were not matched (e.g. a name the STT wrote in
    # Latin script), extrapolate the start/end from the first/last matched char using the TTS spacing
    lt = []; pos = 0
    import unicodedata
    for t in texts:
        i0 = text.index(t, pos); pos = i0 + len(t); d = 0; ts = []
        for i in range(i0, pos):
            c = text[i]
            if c == '[': d = 1
            if d == 0 and unicodedata.category(c.lower()[0])[0] in 'LN': ts.extend([(st[i], en[i])] * len(c.lower()))
            if c == ']': d = 0
        lt.append(ts)
    def est(k):
        if k not in t0: return al[k]
        a_, b_ = t0[k], t1[k]; ts = lt[k]
        if ts and j0[k] > 0 and j0[k] < len(ts): a_ -= max(0.0, ts[j0[k]][0] - ts[0][0])
        if ts and j1[k] < len(ts) - 1: b_ += max(0.0, ts[-1][1] - ts[j1[k]][1])
        return a_, b_
    bounds = [est(k) for k in range(len(texts))]
    db, hop = envelope(x); ref = np.percentile(db, 95); sp = db > max(-42, ref - 38)

    def gap_between(e0, s1):
        lo, hi = max(int((min(e0, s1) - 0.15) / hop), 0), min(int((max(e0, s1) + 0.15) / hop) + 1, len(sp)); best = None; i = lo
        while i < hi:
            if not sp[i]:
                j = i
                while j < len(sp) and not sp[j]: j += 1
                if best is None or (j - i) > (best[1] - best[0]): best = (i, j)
                i = j
            else: i += 1
        if best is None or (best[1] - best[0]) * hop < 0.04:
            k = int(np.argmin(db[lo:hi])) + lo; return k * hop, (k + 1) * hop
        return best[0] * hop, best[1] * hop
    on0 = int(np.argmax(sp)) * hop
    starts, ends = [max(0, on0 - 0.08)], []
    for (s0, e0), (s1, e1) in zip(bounds, bounds[1:]):
        g0, g1 = gap_between(e0, s1)
        short = g1 - g0 < 0.3
        ends.append((g0 + g1) / 2 if short else min(g0 + 0.22, g1 - 0.08))
        starts.append((g0 + g1) / 2 if short else max(g1 - 0.08, g0))
    last = np.nonzero(sp)[0]; ends.append(min(len(x) / SR, last[-1] * hop + 0.33))
    return list(zip(starts, ends))


def take_lufs(pcm):
    o = subprocess.run(['ffmpeg', '-v', 'info', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', pcm, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])


def run(lang):
    T = tr(lang); out = []
    takes = sorted(set(l['take'] for l in EN))
    metas = {}
    with ThreadPoolExecutor(3) as ex:
        res = ex.map(lambda tk: (tk, gen(lang, tk, [T[l['key']] for l in EN if l['take'] == tk])), takes)
        for tk, m in res: metas[tk] = m
    for tk in takes:
        lines = [l for l in EN if l['take'] == tk]; texts = [T[l['key']] for l in lines]
        x = np.frombuffer(open(f'dub/{lang}/takes/{tk}.pcm', 'rb').read(), np.int16).astype(np.float32) / 32768
        g = -13.0 - take_lufs(f'dub/{lang}/takes/{tk}.pcm')
        for l, (a, b), t in zip(lines, split(x, metas[tk], texts, lang, tk), texts):
            seg = x[int(a * SR):int(b * SR)].copy()
            f = int(0.005 * SR); seg[:f] *= np.linspace(0, 1, f); f = int(0.06 * SR); seg[-f:] *= np.linspace(1, 0, f)
            dur = len(seg) / SR; tempo = 1.0
            win = l['win']
            if dur > win: tempo = min(TEMPO_MAX, dur / win)
            af = (f'atempo={tempo:.4f},' if tempo > 1 else '') + \
                 f'volume={g:.2f}dB,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=1,aresample=48000'
            o = f'dub/{lang}/{l["key"]}.wav'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-c:a', 'pcm_s16le', o],
                           input=seg.tobytes(), check=True)
            d2 = dur / tempo
            out.append(dict(key=l['key'], text=t, out=o, win=win, dur=round(d2, 3), tempo=round(tempo, 3), over=round(d2 - win, 2)))
    json.dump(out, open(f'dub/{lang}/lines.json', 'w'), indent=0, ensure_ascii=False)
    long = [(o['key'], o['over']) for o in out if o['over'] > 0.05]
    print(lang, 'lines', len(out), 'still long:', long, flush=True)


if __name__ == '__main__':
    for lang in sys.argv[1].split(','): run(lang)
