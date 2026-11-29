"""Assemble Episode 1: cold open v6 + body chunks; body audio = VO + chunk ambience + score, VO-ducked; loudness -14 LUFS.
Usage: python3 assemble.py <last_section> <out.mp4>   (progress cuts stop after <last_section>)"""
import json, subprocess, sys, os
TL = json.load(open('timeline.json')); SECS = TL['sections']; C0 = TL['coldopen']
last = sys.argv[1]; out = sys.argv[2]
idx = [s['sid'] for s in SECS].index(last); use = SECS[:idx + 1]
END = use[-1]['a'] + use[-1]['dur'] + (TL['endscreen'][1] if last == 'end' else 0); BODY = END - C0
CUES = [('m1', 68.233), ('m2', 171.212), ('m3', 245.092), ('m4', 366.996), ('m5', 522.291)]
def sh(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
os.makedirs('mix', exist_ok=True)
# --- video: concat chunks (re-mux to common ts) ---
with open('mix/v.txt', 'w') as f:
    for s in use: f.write(f"file '../chunk/{s['sid']}.mp4'\n")
# --- ambience track from chunk audio ---
sh(['-f', 'concat', '-safe', '0', '-i', 'mix/v.txt', '-map', '0:a', '-ar', '48000', '-ac', '2', 'mix/amb.wav'])
# --- VO track ---
ins, fl = [], []
n = 0
SHIFT = json.load(open('vo2/shift.json'))
for s in use:
    for ln in s['lines']:
        key = os.path.basename(ln['f']).rsplit('.', 1)[0]
        ins += ['-i', f'vo2/{key}.wav']; d = int((ln['a'] + SHIFT.get(key, 0) - C0) * 1000)
        fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d}[l{n}]"); n += 1
fl.append(''.join(f'[l{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0,apad,atrim=duration={BODY:.3f}[vo]')
sh([*ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', 'mix/vo.wav'])
# --- music track ---
ins, fl = [], []; k = 0
for c, t in CUES:
    if t >= END - 0.1: continue
    ins += ['-i', f'mus/{c}.mp3']; d = int((t - C0) * 1000)
    fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=in:d=1.5,adelay={d}|{d}[m{k}]"); k += 1
fl.append(''.join(f'[m{i}]' for i in range(k)) + f'amix=inputs={k}:normalize=0,apad,atrim=duration={BODY:.3f},afade=out:st={BODY-2.5:.3f}:d=2.5[mus]')
sh([*ins, '-filter_complex', ';'.join(fl), '-map', '[mus]', 'mix/mus.wav'])
EXIT = json.load(open('sim/exit.json'))['exit_t_abs'] if os.path.exists('sim/exit.json') else None
if EXIT and EXIT < END:
    d = int((EXIT - 0.5 - C0) * 1000)
    sh(['-i', 'sim/sweep.mp3', '-filter_complex', f"[0:a]volume=-6dB,aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d},apad,atrim=duration={BODY:.3f}[s]", '-map', '[s]', 'mix/sfx.wav'])
else:
    sh(['-f', 'lavfi', '-t', f'{BODY:.3f}', '-i', 'anullsrc=r=48000:cl=stereo', 'mix/sfx.wav'])
# --- mix: VO on top; music and ambience ducked by VO ---
fc = ("[0:a]asplit=3[vo][sc1][sc2];"
      "[1:a]volume=-10dB,lowpass=f=9000[a1];[a1][sc1]sidechaincompress=threshold=0.015:ratio=8:attack=25:release=900[amb];"
      "[2:a]volume=-15dB[m1];[m1][sc2]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=700[mus];"
      "[vo][amb][mus][3:a]amix=inputs=4:normalize=0,apad,loudnorm=I=-14:TP=-1.5:LRA=11,"
      f"atrim=duration={BODY:.3f},aresample=48000[out]")
sh(['-i', 'mix/vo.wav', '-i', 'mix/amb.wav', '-i', 'mix/mus.wav', '-i', 'mix/sfx.wav', '-filter_complex', fc, '-map', '[out]', 'mix/body_a.flac'])
for f in ['amb.wav', 'vo.wav', 'mus.wav', 'sfx.wav']: os.remove('mix/' + f)
# --- final: sim cold open + body video (chunks) + body mix + letterbox marker, one encode ---
import simfx
from PIL import Image
CO = 'sim/co_sim.mp4'; cj = json.load(open('sim/co_sim.json')); X = cj['X']
cs = json.load(open('/home/claude/an5/co2/tl.json'))['starts']
CO_LEN = C0 + X
st = {s_['sid']: s_['a'] + X for s_ in SECS}
EXIT_F = (EXIT + X) if EXIT else 1e9
_tw = json.load(open('chunk/twist.json')); _z2 = [r for r in _tw if r['id'] == 'Z2'][0]
Z2A = _z2['start'] + X; Z2B = _z2['start'] + _z2['d'] + X   # count spins only while the procession walks from Ice Age to today
W = [((cs['eye'] + X + cj['rez']), cs['title'] + X, '00:00', False),
     (st['promise'], st['minutes'], '00:00', False), (st['minutes'], st['night'], '00:03', False),
     (st['night'], st['days'], '03:00', False), (st['days'], st['tribe'], '3', True),
     (st['tribe'], st['wound'], '21', True), (st['wound'], st['years'], '40', True),
     (st['years'], Z2A, '1,095', True), (Z2B, EXIT_F, '\u22487,305,000', True)]
mins, mfl = [], []
os.makedirs('sim/mk', exist_ok=True)
from PIL import ImageDraw, ImageFont, ImageFilter
def bug(txt, sun, k=0.0, ring=None):
    """Corner bug. k in 0..1 = attention level (scale pop, cyan text, cyan glow); ring = 0..1 ripple progress."""
    base = Image.new('RGBA', (900, 140), (0, 0, 0, 0)); s_ = 52
    sg = simfx.sigil(s_); base.alpha_composite(sg, (34, 24))
    d = ImageDraw.Draw(base); f = ImageFont.truetype(simfx.FONT, 34); x = 100
    d.ellipse((x, 44, x + 13, 57), fill=(255, 90, 80, 235)); x += 24
    col = tuple(int(a + (b - a) * k) for a, b in zip((240, 248, 255), (130, 240, 255)))
    if sun:
        ic = simfx.icon_sun(34); c = Image.new('RGBA', ic.size, (*col, 0)); c.putalpha(ic); base.alpha_composite(c, (x, 33)); x += 42
    d.text((x, 29), txt, font=f, fill=(*col, 240))
    if k > 0:  # pop: scale about the sigil centre
        sc = 1 + 0.6 * k; cx, cy = 60, 50
        base = base.resize((int(900 * sc), int(140 * sc)), Image.BICUBIC)
        b2 = Image.new('RGBA', (900, 140), (0, 0, 0, 0)); b2.alpha_composite(base.crop((int(cx * sc - cx), int(cy * sc - cy), int(cx * sc - cx) + 900, int(cy * sc - cy) + 140)))
        base = b2
    im = Image.new('RGBA', (1920, 804), (0, 0, 0, 0)); im.alpha_composite(base, (0, 0))
    A = im.getchannel('A')
    sh_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh_.putalpha(A.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.6)))
    out = Image.alpha_composite(sh_, im)
    if k > 0:  # cyan bloom behind the bug
        gl = Image.new('RGBA', im.size, (90, 230, 255, 0)); gl.putalpha(A.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(min(255, v * 3.0 * k))))
        out = Image.alpha_composite(gl, out)
    if ring is not None and ring < 1:  # expanding ripple from the sigil
        r = 30 + 130 * ring; a = int(255 * (1 - ring) ** 1.2); rl = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(rl).ellipse((60 - r, 50 - r, 60 + r, 50 + r), outline=(120, 240, 255, a), width=max(3, int(9 * (1 - ring))))
        rg = rl.filter(ImageFilter.GaussianBlur(6)); out = Image.alpha_composite(Image.alpha_composite(out, rg), rl.filter(ImageFilter.GaussianBlur(1)))
    out.putalpha(out.getchannel('A').point(lambda v: int(v * (0.85 + 0.15 * k)))); return out
PULSE = 1.6
def pulse_clip(txt, sun, path):
    n = int(PULSE * 24)
    for j in range(n):
        t = j / 24
        k = 1.0 if t < 0.35 else max(0.0, 1 - (t - 0.35) / (PULSE - 0.35)) ** 1.6
        ring = t / 0.9 if t < 0.9 else None
        bug(txt, sun, k, ring).save(f'sim/ramp/p{j:04d}.png')
    sh(['-framerate', '24', '-i', 'sim/ramp/p%04d.png', '-c:v', 'qtrle', '-pix_fmt', 'argb', path])
    for f_ in os.listdir('sim/ramp'): os.remove('sim/ramp/' + f_)
for i, (a_, b_, txt, sun) in enumerate(W):
    p = f'sim/mk/m{i}.png'; bug(txt, sun).save(p)
    mins += ['-loop', '1', '-framerate', '24', '-i', p]
# animated count-up 1,095 -> 7,305,000 over the Z2 procession (ease-in, so most of the change lands as modern eras appear)
os.makedirs('sim/ramp', exist_ok=True); nR = int(round((Z2B - Z2A) * 24))
for j in range(nR):
    u = j / max(1, nR - 1); e = u ** 2.2
    v = int(round(1095 + (7305000 - 1095) * e, -2 if 0 < u < 1 else 0)) if u < 1 else 7305000
    bug(f'{v:,}', True, 0.7 if u < 1 else 0.7).save(f'sim/ramp/r{j:04d}.png')
sh(['-framerate', '24', '-i', 'sim/ramp/r%04d.png', '-c:v', 'qtrle', '-pix_fmt', 'argb', 'sim/ramp.mov'])
for f_ in os.listdir('sim/ramp'): os.remove('sim/ramp/' + f_)
RIDX = 3 + len(W)
mins += ['-itsoffset', f'{Z2A:.3f}', '-i', 'sim/ramp.mov']
PUL = []
for i, (a_, b_, txt, sun) in enumerate(W):
    if a_ >= b_: continue
    if i > 0 and W[i - 1][1] == a_ and W[i - 1][2] == txt: continue   # no change, no pulse
    p = f'sim/mk/p{i}.mov'; pulse_clip(txt, sun, p); PUL.append((a_, p))
PIDX = RIDX + 1
for a_, p in PUL: mins += ['-itsoffset', f'{a_:.3f}', '-i', p]
chain = '[vb]'
for i, (a_, b_, txt, sun) in enumerate(W):
    if a_ >= b_: continue
    a2 = a_ + PULSE - 0.05 if any(abs(pa - a_) < 1e-6 for pa, _ in PUL) else a_
    mfl.append(f"{chain}[{3+i}:v]overlay=0:0:shortest=1:enable='between(t,{a2:.3f},{min(b_, 1e5):.3f})'[o{i}]"); chain = f'[o{i}]'
mfl.append(f"{chain}[{RIDX}:v]overlay=0:0:eof_action=pass:enable='between(t,{Z2A:.3f},{Z2B:.3f})'[oR]"); chain = '[oR]'
for j, (a_, p) in enumerate(PUL):
    mfl.append(f"{chain}[{PIDX + j}:v]overlay=0:0:eof_action=pass:enable='between(t,{a_:.3f},{a_ + PULSE - 0.05:.3f})'[op{j}]"); chain = f'[op{j}]'
# soft interface blip on every bug pulse (first appearance + each change), whole-programme track
TOT = CO_LEN + BODY
bl = ''.join(f"[b{j}]" for j in range(len(PUL)))
bf = ';'.join(f"[{j}:a]highpass=f=300,volume=-10dB,aresample=48000,aformat=channel_layouts=stereo,adelay={int(a_*1000)}|{int(a_*1000)}[b{j}]" for j, (a_, p) in enumerate(PUL))
sh([*sum([['-i', 'sim/blip1.mp3'] for _ in PUL], []), '-filter_complex', bf + f";{bl}amix=inputs={len(PUL)}:normalize=0,apad,atrim=duration={TOT:.3f}[o]", '-map', '[o]', '-c:a', 'flac', 'mix/blips.flac'])
BIDX = PIDX + len(PUL)
sh(['-i', CO, '-f', 'concat', '-safe', '0', '-i', 'mix/v.txt', '-i', 'mix/body_a.flac', *mins, '-i', 'mix/blips.flac', '-filter_complex',
    '[0:v]fps=24,format=yuv420p,setsar=1[v0];[1:v]fps=24,format=yuv420p,setsar=1[v1];'
    '[0:a]aresample=48000[a0];[2:a]aresample=48000[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[vl][ac];[vl]crop=1920:804:0:138[vb];'
    + f'[ac][{BIDX}:a]amix=inputs=2:normalize=0,alimiter=limit=0.89:level=disabled[a];'
    + ';'.join(mfl) + f';{chain}format=yuv420p[v]',
    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-maxrate', '6500k', '-bufsize', '13M', '-preset', 'faster', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out + '.tmp.mp4'])
os.replace(out + '.tmp.mp4', out)
os.remove('mix/body_a.flac'); os.remove('mix/blips.flac')
print('done', out, END)
