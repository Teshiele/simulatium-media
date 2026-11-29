"""Build one Ep 1 Short: 1080x1920, 24 fps. Cuts follow Isla's words; native clip ambience under the voice; a score bed
whose tail is folded into its head so the loop point is seamless; pop-on word captions; the sim chip (sigil + clock).
Usage: python3 make_short.py lion|wake|ancestor|night"""
import json, os, subprocess, sys, numpy as np
sys.path.insert(0, '/home/claude/an5/ep')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import simfx
SR = 48000; FPS = 24; W, H = 1080, 1920
EP = '/home/claude/an5/ep'
os.chdir('/home/claude/an5/shorts'); os.makedirs('build', exist_ok=True); os.makedirs('out', exist_ok=True)

# (clip, clip_in, out_dur, speed)   timeline is the running sum of out_dur
EDL = {
 'lion': [('A1', 0.0, 2.85, 1), ('A2', 0.5, 3.0, 1), ('A3b', 0.0, 3.75, 1), ('A2', 3.5, 2.25, 1), ('A3b', 3.75, 2.25, 1),
          ('A7', 0.3, 5.3, 1), ('A4', 0.0, 4.5, 1), ('A5', 0.0, 4.3, 1), ('A4', 4.5, 1.4, 1), ('A6', 0.0, 4.0, 1.5)],
 'wake': [('B1', 0.0, 3.6, 1), ('B2', 0.0, 5.3, 1), ('B3', 0.0, 1.8, 1), ('B3', 4.6, 1.4, 1), ('B1', 3.6, 2.3, 1),
          ('B4', 0.8, 3.8, 1), ('B7', 0.0, 3.7, 1), ('B5', 0.0, 2.2, 1), ('A1', 0.3, 2.5, 1), ('B6', 0.0, 4.3, 1)],
 'ancestor': [('C1', 0.0, 4.1, 1), ('C2', 0.0, 4.1, 1), ('C5', 0.0, 3.0, 1), ('C3', 0.0, 3.3, 1), ('C2', 4.1, 3.9, 1),
              ('C4', 0.0, 3.0, 1), ('C3', 3.3, 2.3, 1), ('C4', 3.0, 3.1, 1), ('C5', 3.0, 2.0, 1), ('C6', 3.5, 2.5, 1)],
 'night': [('D0', 0.0, 4.7, 1), ('D6', 0.0, 4.6, 1), ('D1', 0.0, 3.3, 1), ('D1', 3.3, 2.7, 1), ('D2', 0.0, 2.6, 1),
           ('D3', 0.0, 4.6, 1), ('D7', 0.0, 1.9, 1), ('D4', 0.0, 4.0, 0.5), ('D5', 0.0, 4.8, 1)],
}
MUSIC = {'lion': ('m3', 0.0), 'wake': ('m1', 0.0), 'ancestor': ('m5', 0.0), 'night': ('m2', 0.0)}
CHIP = {'lion': '−20,000 · DAY 3', 'wake': '−20,000 · 00:03', 'ancestor': '−20,000 → TODAY', 'night': '−20,000 · NIGHT 1'}
LOOPFADE = {'wake': 0.30, 'lion': 0.15, 'ancestor': 0.15, 'night': 0.0}   # blend into the first frame at the loop point
VO_T0 = 0.05


def sh(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def clip_path(c): return f'clips/{c}.mp4'


def has_audio(p):
    return bool(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', p],
                               capture_output=True, text=True).stdout.strip())


def ass_captions(name, T):
    words = json.load(open(f'vo/{name}_words.json'))
    fix = {'pajamas': 'pyjamas', 'Pajamas': 'Pyjamas'}
    toks = []
    for w in words:
        t = w['text']
        for a, b in fix.items(): t = t.replace(a, b)
        toks.append([t, w['start'] / 1 + VO_T0, w['end'] + VO_T0])
    if name == 'night' and toks[-1][0].endswith('?'): toks[-1][0] = toks[-1][0][:-1] + '…'
    # groups: <=3 words / <=16 chars, break after punctuation
    groups, g = [], []
    for t in toks:
        g.append(t)
        txt = ' '.join(x[0] for x in g)
        if len(g) >= 3 or len(txt) >= 14 or t[0][-1] in '.,?!:;"':
            groups.append(g); g = []
    if g: groups.append(g)
    def ts(s):
        s = max(0, s); h = int(s // 3600); m = int(s % 3600 // 60); return f'{h}:{m:02d}:{s % 60:05.2f}'
    ev = []
    for gi, g in enumerate(groups):
        g_end = (groups[gi + 1][0][1] if gi + 1 < len(groups) else T) - 0.02
        g_end = min(g_end, g[-1][2] + 0.6)
        for wi, (txt, a, b) in enumerate(g):
            end = g[wi + 1][1] if wi + 1 < len(g) else g_end
            parts = []
            for wj, (t2, _, _) in enumerate(g):
                u = t2.upper().replace('"', '')
                parts.append('{\\c&H3FD2FF&}' + u + '{\\c&HFFFFFF&}' if wj == wi else u)
            pop = '{\\fscx86\\fscy86\\t(0,90,\\fscx100\\fscy100)}' if wi == 0 else ''
            ev.append(f"Dialogue: 0,{ts(a)},{ts(end)},Cap,,0,0,0,,{pop}{' '.join(parts)}")
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,96,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,7,3,2,90,90,640,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    open(f'build/{name}.ass', 'w').write(head + '\n'.join(ev) + '\n')


def chip(name):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 38)
    s = simfx.sigil(64); txt = CHIP[name]; tw = d.textlength(txt, font=f)
    x, y = 48, 150
    pad = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(pad).rounded_rectangle((x - 10, y - 10, x + 64 + 24 + tw + 22, y + 74), 22, fill=(6, 14, 24, 150))
    im.alpha_composite(pad); im.alpha_composite(s, (x, y))
    d.ellipse((x + 64 + 16, y + 28, x + 64 + 28, y + 40), fill=(255, 70, 70, 255))
    d.text((x + 64 + 38, y + 12), txt, font=f, fill=(225, 248, 255, 255))
    im.save(f'build/{name}_chip.png')


def reticle(path, cx, cy, r=70):
    """cyan target brackets (night: the smoke)"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (150, 240, 255, 255); L = r * 0.55
    for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        x0, y0 = cx + sx * r, cy + sy * r
        d.line((x0, y0, x0 - sx * L, y0), fill=c, width=6); d.line((x0, y0, x0, y0 - sy * L), fill=c, width=6)
    g = im.filter(ImageFilter.GaussianBlur(8)); im = Image.alpha_composite(g, im); im.save(path)


def build(name):
    edl = EDL[name]; T = round(sum(e[2] for e in edl), 3)
    vo = f'vo/{name}_t.wav'
    vo_len = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vo], capture_output=True, text=True).stdout)
    assert vo_len + VO_T0 < T - 0.05, (name, vo_len, T)
    # ---- video segments + their native audio
    ins, vf, af = [], [], []
    for i, (c, a, d, spd) in enumerate(edl):
        src_d = d * spd
        ins += ['-ss', f'{a:.3f}', '-t', f'{src_d + 0.1:.3f}', '-i', clip_path(c)]
        vf.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{spd},fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,trim=duration={d:.4f},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
        if has_audio(clip_path(c)):
            at = f',atempo={spd}' if spd != 1 else ''
            af.append(f"[{i}:a]aresample={SR},aformat=channel_layouts=stereo{at},apad,atrim=duration={d:.4f},afade=in:d=0.04,afade=out:st={d-0.06:.4f}:d=0.06[a{i}]")
        else:
            af.append(f"anullsrc=r={SR}:cl=stereo,atrim=duration={d:.4f}[a{i}]")
    n = len(edl)
    fc = ';'.join(vf) + ';' + ''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[vc]'
    sh([*ins, '-filter_complex', fc, '-map', '[vc]', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', f'build/{name}_v.mp4'])
    sh([*ins, '-filter_complex', ';'.join(af) + ';' + ''.join(f'[a{i}]' for i in range(n)) + f'concat=n={n}:v=0:a=1[ac]', '-map', '[ac]', f'build/{name}_amb.wav'])
    # ---- music bed: T + 1.5 s, tail folded into the head over 1.5 s -> seamless at the loop point
    m, off = MUSIC[name]; F = 1.5
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(off), '-t', str(T + F), '-i', f'{EP}/mus/{m}.mp3', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                                     capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
    N = int(T * SR); k = int(F * SR)
    if len(x) < N + k: x = np.concatenate([x, np.zeros((N + k - len(x), 2), np.float32)])
    ramp = np.linspace(0, 1, k)[:, None]
    bed = x[:N].copy(); bed[:k] = x[:k] * np.sqrt(ramp) + x[N:N + k] * np.sqrt(1 - ramp)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', f'build/{name}_mus.wav'], input=bed.tobytes(), check=True)
    # ---- mix: VO on top, ambience and music ducked under it; loudness for Shorts
    dl = int(VO_T0 * 1000)
    sh(['-i', vo, '-i', f'build/{name}_amb.wav', '-i', f'build/{name}_mus.wav', '-filter_complex',
        f"[0:a]aresample={SR},aformat=channel_layouts=stereo,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,volume=1.6,adelay={dl}|{dl},apad,atrim=duration={T:.3f},asplit=3[v][s1][s2];"
        f"[1:a]volume=-9dB[a1];[a1][s1]sidechaincompress=threshold=0.015:ratio=6:attack=20:release=500[amb];"
        f"[2:a]volume=-13dB[m1];[m1][s2]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=600[mus];"
        f"[v][amb][mus]amix=inputs=3:normalize=0,loudnorm=I=-13:TP=-1.5:LRA=9,aresample={SR},atrim=duration={T:.3f},"
        f"alimiter=limit=0.84:level=disabled[o]", '-map', '[o]', '-c:a', 'pcm_s16le', f'build/{name}_a.wav'])
    # ---- overlays: captions, sim chip, (night) reticle on the smoke, loop blend into the first frame
    ass_captions(name, T); chip(name)
    sh(['-i', f'build/{name}_v.mp4', '-frames:v', '1', f'build/{name}_first.png'])
    ov = ['-i', f'build/{name}_v.mp4', '-i', f'build/{name}_a.wav', '-loop', '1', '-framerate', str(FPS), '-i', f'build/{name}_chip.png',
          '-loop', '1', '-framerate', str(FPS), '-i', f'build/{name}_first.png']
    f = "[0:v][2:v]overlay=0:0:shortest=1[c0];"
    lf = LOOPFADE[name]
    if lf > 0:
        f += f"[3:v]format=rgba,fade=in:st={T-lf:.3f}:d={lf:.3f}:alpha=1[lp];[c0][lp]overlay=0:0:shortest=1[c1];"
    else:
        f += "[c0]null[c1];"
    if name == 'night':
        reticle(f'build/{name}_ret.png', 548, 625, 100)
        ov += ['-loop', '1', '-framerate', str(FPS), '-i', f'build/{name}_ret.png']
        f += "[4:v]format=rgba,fade=out:st=4.3:d=0.3:alpha=1[rt];[c1][rt]overlay=0:0:shortest=1[c2];"
    else:
        f += "[c1]null[c2];"
    f += f"[c2]ass=build/{name}.ass,trim=duration={T:.3f}[vo]"
    out = f'out/Simulatium_Short_{name}.mp4'
    sh([*ov, '-filter_complex', f, '-map', '[vo]', '-map', '1:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-profile:v', 'high',
        '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', f'{T:.3f}', out + '.tmp.mp4'])
    os.replace(out + '.tmp.mp4', out)
    for s in ['_v.mp4', '_amb.wav', '_mus.wav', '_a.wav']: os.remove(f'build/{name}{s}')
    print(name, 'T', T, 'vo', round(vo_len, 2), '->', out)


if __name__ == '__main__':
    for nm in sys.argv[1].split(','): build(nm)
