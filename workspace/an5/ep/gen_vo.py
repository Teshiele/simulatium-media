"""Re-record Isla's English narration as a few continuous takes (one voice, one setting, one seed) so it sounds like one
uncut session. Each take is generated with timestamps and split at the pauses between lines; every line keeps its
locked start time on the timeline. Lines that would run into the next one get a gentle tempo trim (<=6%).
Outputs: vo2/<line>.wav (body), sim/welcome.wav, /home/claude/an5/co2/aud2/l1..l6.wav (cold open)."""
import requests, json, base64, os, subprocess, numpy as np, sys
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
V = 'VQsuBbuxLjnKBgYLa5sd'; SR = 44100; SEED = 20000
os.makedirs('vo2', exist_ok=True); os.makedirs('/home/claude/an5/co2/aud2', exist_ok=True); os.makedirs('vo2/takes', exist_ok=True)
S = json.load(open('script_final.json')); TL = json.load(open('timeline.json'))
co = json.load(open('co_lines.json'))
cs = json.load(open('/home/claude/an5/co2/tl.json'))['starts']
# ---- line list in programme order: (key, text, out_path, window_seconds)
L = []
CO = [('l1', '[softly] ' + co['l1'], cs['sofa'] + 1.0),
      ('welcome', '[softly, intimate] Welcome to Simulatium. Every simulation runs on real science. [pause] This one starts... [whispers] now.', None),
      ('l2', '[hushed] ' + co['l2'], cs['eye'] + 1.1), ('l3', '[awed, quietly] ' + co['l3'].replace('pajamas', 'pyjamas'), cs['drone'] + 0.5),
      ('l4', '[slow, reverent] ' + co['l4'], cs['herd'] + 1.0), ('l5', '[low, serious] ' + co['l5'], cs['gulp'] + 0.4),
      ('l6', '[warm, determined] ' + co['l6'], cs['wide'] + 1.0)]
co_win = {'l1': 7.4, 'welcome': 8.6, 'l2': (cs['drone'] + 0.5) - (cs['eye'] + 1.1) - 0.3, 'l3': (cs['herd'] + 1.0) - (cs['drone'] + 0.5) - 0.4,
          'l4': (cs['gulp'] + 0.4) - (cs['herd'] + 1.0) - 0.4, 'l5': (cs['wide'] + 1.0) - (cs['gulp'] + 0.4) - 0.45, 'l6': 9.5}
for k, t, _ in CO:
    out = 'sim/welcome.wav' if k == 'welcome' else f'/home/claude/an5/co2/aud2/{k}.wav'
    L.append(dict(key=k, text=t, out=out, win=co_win[k], take='A'))
body = []
for sec in TL['sections']:
    texts = [s for s in S['sections'] if s['sid'] == sec['sid']][0]['lines']
    for ln, tx in zip(sec['lines'], texts): body.append((sec['sid'], ln, tx if isinstance(tx, str) else tx['text']))
for i, (sid, ln, tx) in enumerate(body):
    nxt = body[i + 1][1]['a'] if i + 1 < len(body) else ln['a'] + ln['d'] + 3
    take = {'promise': 'B', 'where': 'B', 'minutes': 'B', 'night': 'C', 'days': 'C', 'lion': 'D', 'tribe': 'D', 'wound': 'E', 'years': 'F', 'twist': 'F', 'end': 'F'}[sid]
    L.append(dict(key=os.path.basename(ln['f']).replace('.mp3', ''), text=tx, out='vo2/' + os.path.basename(ln['f']).replace('.mp3', '.wav'),
                  win=nxt - ln['a'] - 0.3, take=take))
# ---- generate each take with timestamps
SEP = '\n\n'
def gen(take, lines):
    p = f'vo2/takes/{take}.json'
    if os.path.exists(p): return json.load(open(p))
    text = SEP.join(l['text'] for l in lines)
    r = requests.post(f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=pcm_44100', headers=H,
                      json={'text': text, 'model_id': 'eleven_v3', 'seed': SEED, 'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8, 'style': 0.0, 'use_speaker_boost': True}})
    d = r.json()
    if 'audio_base64' not in d: print(take, r.status_code, str(d)[:300]); sys.exit(1)
    open(f'vo2/takes/{take}.pcm', 'wb').write(base64.b64decode(d['audio_base64']))
    json.dump({'text': text, 'al': d['alignment']}, open(p, 'w')); return json.load(open(p))
for take in sorted(set(l['take'] for l in L)):
    lines = [l for l in L if l['take'] == take]
    meta = gen(take, lines)
    x = np.frombuffer(open(f'vo2/takes/{take}.pcm', 'rb').read(), np.int16).astype(np.float32) / 32768
    chars = meta['al']['characters']; st = meta['al']['character_start_times_seconds']; en = meta['al']['character_end_times_seconds']
    text = meta['text']
    # char index ranges of each line in the joined text
    pos = 0; spans = []
    for l in lines:
        i0 = text.index(l['text'], pos); i1 = i0 + len(l['text']); spans.append((i0, i1)); pos = i1
    # spoken bounds per line: first/last non-space char outside [tags]
    def spoken(i0, i1):
        idx = [i for i in range(i0, i1) if chars[i].strip() and not inside_tag(i)]
        return st[idx[0]], en[idx[-1]]
    tagmask = np.zeros(len(text), bool); depth = 0
    for i, c in enumerate(text):
        if c == '[': depth = 1
        tagmask[i] = depth == 1
        if c == ']': depth = 0
    def inside_tag(i): return tagmask[i]
    bounds = [spoken(a, b) for a, b in spans]
    # cut points: middle of the pause between lines, refined to the quietest 10 ms in that pause
    def quiet(a, b):
        a, b = int(a * SR), int(b * SR)
        if b - a < 441: return (a + b) / 2 / SR
        w = 441; e = [np.sqrt((x[i:i + w] ** 2).mean()) for i in range(a, b - w, w // 2)]
        return (a + int(np.argmin(e)) * (w // 2) + w // 2) / SR
    # split on the real silences in the audio (alignment timings run late and clipped word onsets)
    from vad import env
    e, hop = env(x); db = 20 * np.log10(e); ref = np.percentile(db, 95); sp = db > max(-42, ref - 38)
    def gap_near(p):
        lo, hi = int((p - 0.7) / hop), int((p + 0.7) / hop); best = None; i = max(lo, 0)
        while i < min(hi, len(sp)):
            if not sp[i]:
                j = i
                while j < len(sp) and not sp[j]: j += 1
                sc = (j - i) * hop - 0.5 * abs((i + j) / 2 * hop - p)
                if best is None or sc > best[2]: best = (i, j, sc)
                i = j
            else: i += 1
        if best is None or (best[1] - best[0]) * hop < 0.05:
            k = int(np.argmin(db[max(lo, 0):hi])) + max(lo, 0); return k * hop, (k + 1) * hop
        return best[0] * hop, best[1] * hop
    on0 = int(np.argmax(sp)) * hop
    starts, ends = [max(0, on0 - 0.08)], []
    for (s0, e0), (s1, e1) in zip(bounds, bounds[1:]):
        g0, g1 = gap_near((e0 + s1) / 2)
        ends.append(min(g0 + 0.22, (g0 + g1) / 2 if g1 - g0 < 0.3 else g1 - 0.08)); starts.append(max(g1 - 0.08, (g0 + g1) / 2 if g1 - g0 < 0.3 else g0))
    last = np.nonzero(sp)[0]; ends.append(min(len(x) / SR, last[-1] * hop + 0.03 + 0.3))
    for j, l in enumerate(lines):
        a, b = starts[j], ends[j]
        seg = x[int(a * SR):int(b * SR)].copy()
        f = int(0.005 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-int(0.06 * SR):] *= np.linspace(1, 0, int(0.06 * SR))
        lead = 0.0; dur = len(seg) / SR
        tempo = 1.0
        if dur - lead > l['win']: tempo = min(1.06, (dur - lead) / l['win'])
        raw = f'vo2/takes/_seg.f32'; seg.tofile(raw)
        af = f'atrim=start={max(0, lead - 0.02):.3f}' + (f',atempo={tempo:.4f}' if tempo > 1 else '')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', raw, '-af', af + ',aresample=48000',
                        '-c:a', 'pcm_s16le', l['out']], check=True)
        d2 = (dur - lead) / tempo
        l.update(dur=round(d2, 3), tempo=round(tempo, 3), over=round(d2 - l['win'], 2))
        flag = '  <-- STILL LONG' if d2 > l['win'] + 0.05 else ''
        print(f"{take} {l['key']:<12} {d2:5.2f}s win {l['win']:5.2f}{' tempo ' + str(round(tempo, 3)) if tempo > 1 else ''}{flag}")
json.dump(L, open('vo2/lines.json', 'w'), indent=0)
