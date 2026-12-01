"""SRT captions for Ep 4 (adapted from Ep 1) in each language, timed from where every line actually sits in that language's track
(dub/<lang>/placed.json). Long lines are broken at sentence/clause boundaries, and each cue boundary snaps to a real
pause in the line's audio. Usage: python3 make_captions.py en,es,...  ->  out/Simulatium_Ep1_captions_<lang>.srt"""
import json, re, sys, subprocess, numpy as np, os, requests, difflib, unicodedata
from concurrent.futures import ThreadPoolExecutor
KEY = open('/home/claude/bbc/.key').read().strip()
SR = 16000
CJK = {'ja'}
MAXL = {'ja': 18, 'hi': 40, 'ar': 40}            # characters per caption line
END_RE = r'(?<=[.!?。！？؟…])\s*'


def clean(t):
    t = re.sub(r'\[[^\]]*\]\s*', '', t).strip().replace('...', '…')
    return re.sub(r'\s+([,،、])', r'\1', re.sub(r'\s+', ' ', t))


def gaps(wav):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                                     capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    h = int(0.01 * SR); n = len(x) // h
    if n < 3: return [], len(x) / SR
    e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
    sp = e > max(-45, np.percentile(e, 95) - 35); out = []; i = 0
    while i < n:
        if not sp[i]:
            j = i
            while j < n and not sp[j]: j += 1
            if (j - i) >= 12 and i > 0 and j < n: out.append(((i + j) / 2) * 0.01)
            i = j
        else: i += 1
    first = np.argmax(sp) * 0.01; last = (n - np.argmax(sp[::-1])) * 0.01
    return out, (first, last)


def chunks(t, lang):
    m = MAXL.get(lang, 42) * 2
    parts = [p for p in re.split(r'(?<=[。！？])' if lang in CJK else r'(?<=[.!?؟।])\s+', t) if p.strip()]
    out = []
    for p in parts:
        while len(p) > m:
            cut = max((p.rfind(c, 0, m) for c in [',', '、', '،', ';', ':', '：', ' — ']), default=-1)
            if cut < m * 0.35: cut = p.rfind(' ', 0, m) if lang not in CJK else m - 1
            if cut <= 0: cut = m - 1
            out.append(p[:cut + 1].strip()); p = p[cut + 1:].strip()
        if p: out.append(p)
    # merge tiny fragments into the previous cue when they fit
    merged = []
    for c in out:
        if merged and len(merged[-1]) + len(c) + 1 <= m and (len(c) < 14 or len(merged[-1]) < 14):
            merged[-1] = merged[-1] + ('' if lang in CJK else ' ') + c
        else: merged.append(c)
    return merged


def wrap(c, lang):
    n = MAXL.get(lang, 42)
    if len(c) <= n: return c
    if lang in CJK:
        mid = len(c) / 2; best = None
        for k in range(3, len(c) - 2):
            pr = 0 if c[k - 1] in '、。！？…：' else (2 if c[k - 1] in 'はがをにでともへや' and c[k] not in 'ゃゅょっー' else 9)
            sc = abs(k - mid) + pr * 2 + (100 if max(k, len(c) - k) > n else 0)
            if best is None or sc < best[0]: best = (sc, k)
        k = best[1]; return c[:k] + '\n' + c[k:].lstrip()
    words = c.split(' '); best = None
    for i in range(1, len(words)):
        a, b = ' '.join(words[:i]), ' '.join(words[i:])
        sc = abs(len(a) - len(b)) + (100 if max(len(a), len(b)) > n else 0)
        if best is None or sc < best[0]: best = (sc, a, b)
    return best[1] + '\n' + best[2]


def ts(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s_, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s_:02d},{ms:03d}'


def en_placed():
    TL = json.load(open('timeline.json')); SH = json.load(open('build/voshift.json')) if os.path.exists('build/voshift.json') else {}
    return sorted([dict(key=l['key'], t=l['a'] + SH.get(l['key'], 0)) for sec in TL['sections'] for l in sec['lines']], key=lambda p: p['t'])


def ncs(t):
    t = re.sub(r'\[[^\]]*\]', ' ', t).lower()
    return [ch for ch in t if unicodedata.category(ch)[0] in 'LN']


def word_times(wav, lang, key):
    d = f'dub/{lang}/stt_lines'; os.makedirs(d, exist_ok=True); p = f'{d}/{key}.json'
    if os.path.exists(p): return json.load(open(p))
    for _ in range(3):
        r = requests.post('https://api.elevenlabs.io/v1/speech-to-text', headers={'xi-api-key': KEY}, timeout=120, files={'file': open(wav, 'rb')},
                          data={'model_id': 'scribe_v1', 'language_code': lang})
        if r.status_code == 200: break
    w = [x for x in r.json().get('words', []) if x.get('type') == 'word']
    json.dump(w, open(p, 'w'), ensure_ascii=False); return w


def char_clock(text, words):
    """time (s, line-relative) for every normalized script character, from the transcript's word timings"""
    tc = []
    for w in words:
        cs = ncs(w['text'])
        for i, ch in enumerate(cs): tc.append((ch, w['start'] + (w['end'] - w['start']) * i / max(1, len(cs)), w['start'] + (w['end'] - w['start']) * (i + 1) / max(1, len(cs))))
    sc = ncs(text); T0 = [None] * len(sc); T1 = [None] * len(sc)
    sm = difflib.SequenceMatcher(None, sc, [x[0] for x in tc], autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for i in range(n): T0[a + i] = tc[b + i][1]; T1[a + i] = tc[b + i][2]
    return T0, T1


def build(lang):
    D = 'vo' if lang == 'en' else f'dub/{lang}'
    placed = sorted([dict(key=k, t=v[0]) for k, v in json.load(open(f'dub/{lang}/placed.json')).items()], key=lambda p: p['t']) if lang != 'en' else en_placed()
    lines = {l['key']: l for l in json.load(open(f'{D}/lines.json'))}
    cues = []
    jobs = [(p, lines[p['key']]) for p in placed]
    def wav_of(p, l):
        return f'vo/{p["key"]}.wav' if lang == 'en' else l['out']
    with ThreadPoolExecutor(6) as ex:
        WT = list(ex.map(lambda j: word_times(wav_of(*j), lang, j[0]['key']), jobs))
    for (p, l), words in zip(jobs, WT):
        text = clean(l['text']); wav = wav_of(p, l)
        g, (first, last) = gaps(wav)
        cs = chunks(text, lang)
        T0, T1 = char_clock(text, words)
        n_all = len(ncs(text)); acc = 0; spans = []
        for ch in cs:
            k = len(ncs(ch)); idx = range(acc, acc + k); acc += k
            s_ = next((T0[i] for i in idx if T0[i] is not None), None); e_ = next((T1[i] for i in reversed(idx) if T1[i] is not None), None)
            spans.append([s_, e_])
        # fill unknowns proportionally, clamp to the line's audible span
        for i, sp_ in enumerate(spans):
            if sp_[0] is None: sp_[0] = spans[i - 1][1] + 0.05 if i else first
            if sp_[1] is None: sp_[1] = spans[i + 1][0] - 0.05 if i + 1 < len(spans) and spans[i + 1][0] is not None else last
        spans[0][0] = min(spans[0][0], first + 0.05)
        for ch, (a, b) in zip(cs, spans):
            cues.append([p['t'] + max(0, a - 0.12), p['t'] + b, wrap(ch, lang)])
    cues.sort(key=lambda c: c[0])
    for i in range(len(cues)):
        cues[i][1] = max(cues[i][1] + 0.25, cues[i][0] + 1.0)                    # linger a little, min 1 s
        if i + 1 < len(cues): cues[i][1] = min(cues[i][1], cues[i + 1][0] - 0.04)
    os.makedirs('out/captions', exist_ok=True)
    f = f'out/captions/Simulatium_Ep4_captions_{lang}.srt'
    with open(f, 'w', encoding='utf-8') as fh:
        for i, (a, b, c) in enumerate(cues, 1): fh.write(f'{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n')
    print(lang, len(cues), 'cues ->', f)


if __name__ == '__main__':
    for lang in sys.argv[1].split(','): build(lang)
