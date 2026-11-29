"""Assemble Ep 2 review cut: chunks + VO (timeline) + score + clip ambience, VO-ducked, -14 LUFS, corner clock bug with blips.
Usage: python3 assemble2.py out.mp4"""
import json, subprocess, sys, os
sys.path.insert(0, '/home/claude/an5/ep')
import simfx
from PIL import Image, ImageDraw, ImageFont, ImageFilter
out = sys.argv[1]
TLJ = json.load(open('timeline.json')); SECS = TLJ['sections']; TOT = TLJ['total']; ST = {s['sid']: s['a'] for s in SECS}
def sh(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
os.makedirs('mix', exist_ok=True)
with open('mix/v.txt', 'w') as f:
    for s in SECS: f.write(f"file '../chunk/{s['sid']}.mp4'\n")
sh(['-f', 'concat', '-safe', '0', '-i', 'mix/v.txt', '-map', '0:a', '-ar', '48000', '-ac', '2', '-c:a', 'flac', 'mix/amb.flac'])
# VO: each line at its timeline position
ins, fl = [], []
lines = [l for s in SECS for l in s['lines']]
for n, l in enumerate(lines):
    ins += ['-i', f"vo/{l['key']}.wav"]; d = int(l['a'] * 1000)
    fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d}[l{n}]")
fl.append(''.join(f'[l{i}]' for i in range(len(lines))) + f'amix=inputs={len(lines)}:normalize=0,apad,atrim=duration={TOT:.3f}[vo]')
sh([*ins, '-filter_complex', ';'.join(fl), '-map', '[vo]', '-c:a', 'flac', 'mix/vo.flac'])
# score
CUES = [('m1', 0.0), ('m2', ST['min']), ('m3', ST['day']), ('m4', ST['cost'])]
ins, fl = [], []
for k, (c, t) in enumerate(CUES):
    ins += ['-i', f'mus/{c}.mp3']; d = int(t * 1000)
    fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=in:d={0.05 if k == 0 else 1.2},adelay={d}|{d}[m{k}]")
fl.append(''.join(f'[m{i}]' for i in range(len(CUES))) + f'amix=inputs={len(CUES)}:normalize=0,apad,atrim=duration={TOT:.3f},afade=out:st={TOT-3:.3f}:d=3[mus]')
sh([*ins, '-filter_complex', ';'.join(fl), '-map', '[mus]', '-c:a', 'flac', 'mix/mus.flac'])
# corner clock bug: one state per section, blip on every change
BUG = [('welcome', '0.000', False), ('sec', '0:00:30', False), ('min', '0:01:00', False), ('hour', '1:00:00', False),
       ('day', '1', True), ('year', '40', True), ('cost', '365', True), ('restart', '0.000', False)]
END_BUG = ST['outro']
def bug(txt, sun):
    base = Image.new('RGBA', (900, 140), (0, 0, 0, 0)); base.alpha_composite(simfx.sigil(52), (34, 24))
    d = ImageDraw.Draw(base); f = ImageFont.truetype(simfx.FONT, 34); x = 100
    d.ellipse((x, 44, x + 13, 57), fill=(255, 90, 80, 235)); x += 24
    if sun:
        ic = simfx.icon_sun(34); c = Image.new('RGBA', ic.size, (240, 248, 255, 0)); c.putalpha(ic); base.alpha_composite(c, (x, 33)); x += 42
    d.text((x, 29), txt, font=f, fill=(240, 248, 255, 240))
    sh_ = Image.new('RGBA', base.size, (0, 0, 0, 0)); sh_.putalpha(base.getchannel('A').filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.6)))
    b = Image.alpha_composite(sh_, base).resize((600, 93), Image.BICUBIC)
    im = Image.new('RGBA', (1280, 720), (0, 0, 0, 0)); im.alpha_composite(b, (18, 16)); return im
win = []
for i, (sid, txt, sun) in enumerate(BUG):
    a = ST[sid] + 0.6; b = ST[BUG[i + 1][0]] + 0.6 if i + 1 < len(BUG) else END_BUG
    p = f'mix/bug{i}.png'; bug(txt, sun).save(p); win.append((a, b, p))
bins = sum([['-loop', '1', '-framerate', '24', '-i', p] for _, _, p in win], [])
# fade=in on a looped still starts at its own t=0: shift each bug stream to its window
vf = []
chain = '[0:v]'
for j, (a, b, p) in enumerate(win):
    vf.append(f"[{3 + j}:v]format=rgba,setpts=PTS+{a:.3f}/TB,fade=in:st={a:.3f}:d=0.35:alpha=1[bg{j}];"
              f"{chain}[bg{j}]overlay=0:0:eof_action=pass:enable='between(t,{a:.3f},{b:.3f})'[o{j}]")
    chain = f'[o{j}]'
blips = [a for a, _, _ in win]
bins_a = sum([['-i', '/home/claude/an5/ep/sim/blip1.mp3'] for _ in blips], [])
# audio mix (separate pass, flac)
sh(['-i', 'mix/vo.flac', '-i', 'mix/amb.flac', '-i', 'mix/mus.flac', *bins_a, '-filter_complex',
    "[0:a]asplit=3[vo][sc1][sc2];[1:a]volume=-9dB,lowpass=f=9000[a1];[a1][sc1]sidechaincompress=threshold=0.015:ratio=8:attack=25:release=900[amb];"
    "[2:a]volume=-13dB[m1];[m1][sc2]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=700[mus];"
    + ';'.join(f"[{3 + k}:a]highpass=f=300,volume=-12dB,aresample=48000,aformat=channel_layouts=stereo,adelay={int(t*1000)}|{int(t*1000)}[b{k}]" for k, t in enumerate(blips)) + ';'
    + f"[vo][amb][mus]{''.join(f'[b{k}]' for k in range(len(blips)))}amix=inputs={3 + len(blips)}:normalize=0,apad,atrim=duration={TOT:.3f},"
      "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89:level=disabled,aresample=48000[out]",
    '-map', '[out]', '-c:a', 'flac', 'mix/mix.flac'])
for f_ in ['amb.flac', 'vo.flac', 'mus.flac']: os.remove('mix/' + f_)
sh(['-f', 'concat', '-safe', '0', '-i', 'mix/v.txt', '-i', 'mix/mix.flac', '-f', 'lavfi', '-i', 'anullsrc', *bins, '-filter_complex',
    ';'.join(vf) + f';{chain}format=yuv420p[v]', '-map', '[v]', '-map', '1:a', '-t', f'{TOT:.3f}',
    '-c:v', 'libx264', '-crf', '22', '-preset', 'faster', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out + '.tmp.mp4'])
os.replace(out + '.tmp.mp4', out); os.remove('mix/mix.flac')
print('done', out, TOT)
