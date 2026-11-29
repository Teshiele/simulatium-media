import subprocess, json, os, numpy as np
VO_DIR = os.environ.get('VO_DIR', 'aud2'); OUT = os.environ.get('OUT', 'mix.wav'); STEM = os.environ.get('STEM', '')
tl = json.load(open('tl.json')); S = tl['starts']; T = tl['total']; SR = 48000
from build2_segs import SEGS  # (key, clip, src_in, dur, speed)
def dec(f, ss=None, dur=None, speed=1.0):
    args = ['ffmpeg', '-v', 'error']
    if ss is not None: args += ['-ss', str(max(0, ss))]
    args += ['-i', f]
    if dur is not None: args += ['-t', str(dur)]
    af = 'aresample=48000,aformat=channel_layouts=stereo' + (f',atempo={speed}' if speed != 1 else '')
    p = subprocess.run(args + ['-vn', '-af', af, '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.float32).reshape(-1, 2).copy()
def rms_db(a): return 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-9)
N = int((T + 1) * SR)
amb = np.zeros((N, 2), np.float32)
H = 0.45  # handle: ambience leads/trails each cut, crossfading with neighbours
for k, c, a, d, sp in SEGS:
    if c is None: continue
    pre = min(H, a)
    x = dec(f'clips/{c}.mp4', a - pre, (d * sp) + pre + H, sp)
    if len(x) == 0: continue
    target = {'close': None, 'title': -34}.get(k, -30)
    if target is not None:
        x *= 10 ** ((target - rms_db(x)) / 20)
    n = len(x); f = int(H * SR)
    env = np.ones(n, np.float32); env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
    x *= env[:, None]
    i0 = int((S[k] - pre / sp) * SR); i1 = min(N, i0 + n)
    amb[i0:i1] += x[:i1 - i0]
def place(buf, f, t, gain=1.0, fin=0.0, fout=0.0, maxdur=None):
    x = dec(f) * gain
    if maxdur: x = x[:int(maxdur * SR)]
    if fin: m = int(fin * SR); x[:m] *= np.linspace(0, 1, m)[:, None]
    if fout: m = int(fout * SR); x[-m:] *= np.linspace(1, 0, m)[:, None]
    i0 = int(t * SR); i1 = min(len(buf), i0 + len(x)); buf[i0:i1] += x[:i1 - i0]
fx = amb.copy()
place(fx, 'sfx/tick.mp3', 0.0, 0.22, fin=1.5, fout=1.5, maxdur=S['eye'] - 0.6)
place(fx, 'sfx/windhit.mp3', S['eye'] - 0.05, 0.9, fout=1.0)
wb = dec('sfx/wind.mp3'); wb = np.concatenate([wb] * 5)[:int((S['title'] + 1.5 - S['eye']) * SR)] * 0.22
m = int(1.0 * SR); wb[:m] *= np.linspace(0, 1, m)[:, None]; wb[-m:] *= np.linspace(1, 0, m)[:, None]
i0 = int((S['eye'] + 0.3) * SR); fx[i0:i0 + len(wb)] += wb[:len(fx) - i0]
place(fx, 'sfx/chirp.mp3', S['watch'] + 1.0, 0.5)
place(fx, 'sfx/rumble.mp3', S['turn'] - 0.9, 0.8, fin=0.8)
place(fx, 'sfx/heart.mp3', S['gulp'] + 0.3, 0.9)
place(fx, 'sfx/icecrack.mp3', S['title'] + 1.0, 0.5)
place(fx, 'sfx/boom.mp3', S['title'] + 2.0, 0.85)
place(fx, 'sfx/icecrack.mp3', S['sting'] + 0.6, 0.25)
vo = np.zeros((N, 2), np.float32)
placed = []; prev_end = 0.0
for f, t in [('l1', S['sofa'] + 1.0), ('l2', S['eye'] + 1.1), ('l3', S['drone'] + 0.5), ('l4', S['herd'] + 1.0),
             ('l5', S['gulp'] + 0.4), ('l6', S['wide'] + 1.0), ('sting', S['sting'] + 0.8)]:
    p = f'{VO_DIR}/{f}.wav' if f != 'sting' else f'aud/{f}.mp3'
    if f != 'sting':
        t = max(t, prev_end + 0.25); d = len(dec(p)) / SR; prev_end = t + d; placed.append((f, round(t, 3), round(d, 3)))
    place(vo, p, t, 1.0)
json.dump(placed, open(OUT.replace('.wav', '_vo.json'), 'w'))
mus = np.zeros((N, 2), np.float32)
sc = dec('aud/score.mp3'); shift = int((66.0 - (S['title'] + 2.0)) * SR)
sc = sc[shift:] if shift > 0 else np.concatenate([np.zeros((-shift, 2), np.float32), sc])
mus[:min(N, len(sc))] = sc[:N]
pts = [(0, .35), (S['eye'] - .4, .35), (S['eye'] - .05, 0), (S['eye'] + 1.8, 0), (S['drone'] + .4, .45), (S['herd'] - .5, .45), (S['herd'] + .5, .85),
       (S['meye'] + 2, .85), (S['gulp'] - .4, .15), (S['wide'], .15), (S['wide'] + .8, .6), (S['title'] + 1.6, .6), (S['title'] + 2.0, 1.0),
       (S['sting'] + .5, .5), (T - .3, 0), (T + 1, 0)]
tt = np.arange(N) / SR; env = np.interp(tt, [p[0] for p in pts], [p[1] for p in pts]).astype(np.float32)
mus *= env[:, None]
for name, arr in [('vo', vo), ('fx', fx), ('mus', mus)]:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', f'{STEM}{name}.wav'], input=arr.tobytes(), check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{STEM}vo.wav', '-i', f'{STEM}fx.wav', '-i', f'{STEM}mus.wav', '-filter_complex',
  "[0:a]acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,volume=1.7,asplit=3[v][k1][k2];"
  "[1:a][k1]sidechaincompress=threshold=0.015:ratio=6:attack=60:release=700:knee=4[f];"
  "[2:a][k2]sidechaincompress=threshold=0.015:ratio=4:attack=60:release=800:knee=4[m];"
  f"[v][f][m]amix=inputs=3:normalize=0,apad=pad_dur=4,loudnorm=I=-14:TP=-1.5:LRA=14,aresample=48000,atrim=0:{T}[o]",
  '-map', '[o]', '-c:a', 'pcm_s16le', OUT], check=True)
for n_ in ['vo', 'fx', 'mus']: os.remove(f'{STEM}{n_}.wav')
a = dec(OUT); w = a[:len(a) // SR * SR, 0].reshape(-1, SR)
print(' '.join(f"{i}:{20*np.log10(np.sqrt((r**2).mean())+1e-9):.0f}" for i, r in enumerate(w)))
