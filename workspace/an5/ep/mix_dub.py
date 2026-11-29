"""Build one complete language audio track for Ep 1 v10, sample-aligned to the English master:
cold open (same effects + score, dub lines) + load-in insert (dub welcome with the beats) + body (dub VO over the same
ambience, score and effects) + interface blips, with the same mix chain and loudness as the English.
Usage: python3 mix_dub.py es[,pt,...]  ->  out/Simulatium_Ep1_audio_<lang>.m4a and dub/<lang>/placed.json (for captions)."""
import json, os, subprocess, sys, numpy as np
EP = '/home/claude/an5/ep'; CO2 = '/home/claude/an5/co2'
os.chdir(EP)
TL = json.load(open('timeline.json')); SECS = TL['sections']; C0 = TL['coldopen']
S = json.load(open(f'{CO2}/tl.json'))['starts']; T_EYE = S['eye']; LEAD = 2.6
CS = json.load(open('sim/co_sim.json')); X = CS['X']; SP = CS['speed']
END = SECS[-1]['a'] + SECS[-1]['dur'] + TL['endscreen'][1]; BODY = END - C0
CUES = [('m1', 68.233), ('m2', 171.212), ('m3', 245.092), ('m4', 366.996), ('m5', 522.291)]
CO_V6B = f'{CO2}/Simulatium_20k_ColdOpen_v6b.mp4'
# bug-pulse times of the v10 master (assemble.py PUL), for the interface blips
PUL = [21.150, 75.525, 138.785, 178.504, 252.384, 374.288, 451.718, 529.583, 609.924]
SR = 48000


def sh(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def dec(f):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def welcome_fx(src, dst, room):
    """Same treatment as the English welcome: split at its pauses, even out the soft delivery, add a beat after the
    first sentence and a held pause before the last word, as far as the room allows."""
    x = dec(src); hop = int(0.01 * SR); w = int(0.03 * SR)
    n = (len(x) - w) // hop; c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2]))
    db = 10 * np.log10((c[np.arange(n) * hop + w] - c[np.arange(n) * hop]) / w + 1e-12)
    sp = db > max(-42, np.percentile(db, 95) - 38)
    def find(mg):
        g = []; i = 0
        while i < n:
            if not sp[i]:
                j = i
                while j < n and not sp[j]: j += 1
                if (j - i) * 0.01 >= mg and i > 0 and j < n: g.append((i * 0.01, j * 0.01))
                i = j
            else: i += 1
        return g
    gaps = find(0.3) or find(0.12)
    cuts = [0] + [int((a + b) / 2 * SR) for a, b in gaps] + [len(x)]
    P = [x[cuts[k]:cuts[k + 1]].copy() for k in range(len(cuts) - 1)]
    def act_rms(p):
        a = np.abs(p); m = a > a.max() * 0.05
        return 20 * np.log10(np.sqrt((p[m] ** 2).mean()) + 1e-9) if m.any() else -60
    tgt = -21.0                                   # = the English welcome pieces after welcome_fx
    for k, p in enumerate(P):
        g = tgt - act_rms(p) + (2.5 if (k == len(P) - 1 and len(P) > 1) else 0.0)
        P[k] = p * 10 ** (np.clip(g, -3, 8) / 20)
    extra = max(0.0, room - len(x) / SR)
    pauses = [0.0] * (len(P) - 1)
    if len(P) >= 2:
        pauses[0] = min(0.45, extra * 0.55); pauses[-1] = max(pauses[-1], min(0.40, extra - pauses[0]))
    out = []
    for k, p in enumerate(P):
        f = int(0.01 * SR); p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f); out.append(p)
        if k < len(pauses) and pauses[k] > 0: out.append(np.zeros(int(pauses[k] * SR), np.float32))
    y = np.concatenate(out); pk = np.abs(y).max()
    if pk > 0.89: y *= 0.89 / pk
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', dst],
                   input=y.astype(np.float32).tobytes(), check=True)
    return len(y) / SR, [round(p, 2) for p in pauses]


def build(lang):
    D = f'dub/{lang}'; tmp = f'{D}/mix'; os.makedirs(tmp, exist_ok=True); os.makedirs('out', exist_ok=True)
    placed = []
    # 1. cold open mix with the dub lines
    env = dict(os.environ, VO_DIR=f'{EP}/{D}', OUT=f'{EP}/{tmp}/co.wav', STEM=f'{EP}/{tmp}/')
    subprocess.run(['python3', 'audio2.py'], cwd=CO2, env=env, check=True, capture_output=True)
    for k, t, d in json.load(open(f'{tmp}/co_vo.json')):
        tt = t if t < T_EYE - LEAD else t + X           # lines after the load-in insert move by X
        placed.append(dict(key=k, t=tt, d=d))
    # 2. load-in insert with the dub welcome (window = LEAD + X - 0.6 s before the rez)
    room = LEAD + X - 0.6 - 0.15
    wl, pauses = welcome_fx(f'{D}/welcome.wav', f'{D}/welcome_fx.wav', room)
    L = LEAD + X; cut = int(LEAD * 1000)
    sh(['-ss', f'{T_EYE - LEAD:.4f}', '-t', f'{LEAD:.4f}', '-i', CO_V6B, '-i', 'sim/W0.mp4', '-i', 'sim/boot.mp3', '-i', f'{D}/welcome_fx.wav',
        '-i', 'sim/sweep.mp3', '-filter_complex',
        f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=duration={LEAD:.4f}[t];"
        f"[1:a]atempo={1/SP:.4f},volume=-16dB,aresample=48000,aformat=channel_layouts=stereo,afade=in:d=0.4,adelay={cut}|{cut}[r];"
        f"[2:a]volume=-10dB,aresample=48000,aformat=channel_layouts=stereo,adelay={cut}|{cut}[b];"
        f"[3:a]acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,volume=2.5,alimiter=limit=0.95:level=disabled,aresample=48000,aformat=channel_layouts=stereo,asplit=2[v][vsc];"
        f"[4:a]volume=-6dB,aresample=48000,aformat=channel_layouts=stereo,adelay={int((L-0.6)*1000)}|{int((L-0.6)*1000)}[s];"
        f"[t][r][b][s]amix=inputs=4:normalize=0[bed];[bed][vsc]sidechaincompress=threshold=0.015:ratio=8:attack=15:release=600[bd];"
        f"[bd][v]amix=inputs=2:normalize=0,apad,atrim=duration={L:.4f}[a]", '-map', '[a]', '-c:a', 'pcm_s16le', f'{tmp}/ins.wav'])
    placed.append(dict(key='welcome', t=T_EYE - LEAD, d=round(wl, 3)))
    co_len = dur('sim/co_sim.mp4')
    sh(['-t', f'{T_EYE - LEAD:.4f}', '-i', f'{tmp}/co.wav', '-i', f'{tmp}/ins.wav', '-ss', f'{T_EYE:.4f}', '-i', f'{tmp}/co.wav', '-filter_complex',
        f"[0:a][1:a][2:a]concat=n=3:v=0:a=1,aresample=48000,apad,atrim=duration={co_len:.4f}[a]", '-map', '[a]', '-c:a', 'pcm_s16le', f'{tmp}/co_full.wav'])
    # 3. body: dub VO placed on the English timeline (later only where a longer line needs room)
    EN = json.load(open('vo2/shift.json')); DL = {l['key']: l for l in json.load(open(f'{D}/lines.json'))}
    ins, fl = [], []; n = 0; prev_end = -1.0
    for s in SECS:
        for ln in s['lines']:
            k = os.path.basename(ln['f']).rsplit('.', 1)[0]
            t = max(ln['a'] + EN.get(k, 0), prev_end + 0.25); d = DL[k]['dur']; prev_end = t + d
            placed.append(dict(key=k, t=round(t - C0 + co_len, 3), d=d))
            ins += ['-i', f'{D}/{k}.wav']; dl = int((t - C0) * 1000)
            fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={dl}|{dl}[l{n}]"); n += 1
    fl.append(''.join(f'[l{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0,apad,atrim=duration={BODY:.3f}[vo]')
    sh([*ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', f'{tmp}/vo.wav'])
    if not os.path.exists('mix/amb_body.flac'):
        sh(['-f', 'concat', '-safe', '0', '-i', 'mix/v.txt', '-map', '0:a', '-ar', '48000', '-ac', '2', '-c:a', 'flac', 'mix/amb_body.flac'])
    if not os.path.exists('mix/mus_body.flac'):
        ins2, fl2 = [], []; k2 = 0
        for c, t in CUES:
            ins2 += ['-i', f'mus/{c}.mp3']; dl = int((t - C0) * 1000)
            fl2.append(f"[{k2}:a]aresample=48000,aformat=channel_layouts=stereo,afade=in:d=1.5,adelay={dl}|{dl}[m{k2}]"); k2 += 1
        fl2.append(''.join(f'[m{i}]' for i in range(k2)) + f'amix=inputs={k2}:normalize=0,apad,atrim=duration={BODY:.3f},afade=out:st={BODY-2.5:.3f}:d=2.5[mus]')
        sh([*ins2, '-filter_complex', ';'.join(fl2), '-map', '[mus]', '-c:a', 'flac', 'mix/mus_body.flac'])
        EXIT = json.load(open('sim/exit.json'))['exit_t_abs']; dl = int((EXIT - 0.5 - C0) * 1000)
        sh(['-i', 'sim/sweep.mp3', '-filter_complex', f"[0:a]volume=-6dB,aresample=48000,aformat=channel_layouts=stereo,adelay={dl}|{dl},apad,atrim=duration={BODY:.3f}[s]",
            '-map', '[s]', '-c:a', 'flac', 'mix/sfx_body.flac'])
    fc = ("[0:a]asplit=3[vo][sc1][sc2];"
          "[1:a]volume=-10dB,lowpass=f=9000[a1];[a1][sc1]sidechaincompress=threshold=0.015:ratio=8:attack=25:release=900[amb];"
          "[2:a]volume=-15dB[m1];[m1][sc2]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=700[mus];"
          "[vo][amb][mus][3:a]amix=inputs=4:normalize=0,apad,loudnorm=I=-14:TP=-1.5:LRA=11,"
          f"atrim=duration={BODY:.3f},aresample=48000[out]")
    sh(['-i', f'{tmp}/vo.wav', '-i', 'mix/amb_body.flac', '-i', 'mix/mus_body.flac', '-i', 'mix/sfx_body.flac', '-filter_complex', fc, '-map', '[out]',
        '-c:a', 'pcm_s16le', f'{tmp}/body.wav'])
    # 4. whole programme + blips + limiter
    tot = co_len + BODY
    if not os.path.exists('mix/blips_v10.flac'):
        bf = ';'.join(f"[{j}:a]highpass=f=300,volume=-10dB,aresample=48000,aformat=channel_layouts=stereo,adelay={int(a*1000)}|{int(a*1000)}[b{j}]" for j, a in enumerate(PUL))
        sh([*sum([['-i', 'sim/blip1.mp3'] for _ in PUL], []), '-filter_complex', bf + ';' + ''.join(f'[b{j}]' for j in range(len(PUL)))
            + f"amix=inputs={len(PUL)}:normalize=0,apad,atrim=duration={tot:.3f}[o]", '-map', '[o]', '-c:a', 'flac', 'mix/blips_v10.flac'])
    out = f'out/Simulatium_Ep1_audio_{lang}.m4a'
    sh(['-i', f'{tmp}/co_full.wav', '-i', f'{tmp}/body.wav', '-i', 'mix/blips_v10.flac', '-filter_complex',
        '[0:a][1:a]concat=n=2:v=0:a=1[c];[c][2:a]amix=inputs=2:normalize=0,alimiter=limit=' + os.environ.get('LIMIT', '0.89') + ':level=disabled[a]',
        '-map', '[a]', '-c:a', 'aac', '-b:a', '256k', out])
    json.dump(dict(lang=lang, placed=sorted(placed, key=lambda p: p['t']), welcome_pauses=pauses), open(f'{D}/placed.json', 'w'), indent=0, ensure_ascii=False)
    for f in os.listdir(tmp): os.remove(f'{tmp}/{f}')
    os.rmdir(tmp)
    print(lang, 'done', out, round(dur(out), 3), 'welcome', round(wl, 2), 'pauses', pauses, flush=True)


if __name__ == '__main__':
    for lang in sys.argv[1].split(','): build(lang)
