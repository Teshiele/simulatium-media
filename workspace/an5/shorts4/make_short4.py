"""Build one Ep 4 Short: 1080x1920, 24 fps. Cuts on Isla's words; native clip audio + designed hits (Hollywood weight,
sub drops never ducked); trailer score folded tail->head for a seamless loop; pop-on word captions; sim chip.
Usage: python3 make_short4.py pangaea,oxygen,family,redgiant"""
import json, os, subprocess, sys, numpy as np
sys.path.insert(0, '/home/claude/an5/ep')
from PIL import Image, ImageDraw, ImageFont
import simfx
SR = 48000; FPS = 24; W, H = 1080, 1920
SD = '/home/claude/an5/ep3/sfx/sd'; CL = '/home/claude/an5/ep3/clean/sfx/sd'
os.chdir('/home/claude/an5/shorts4')
EDL = {
 'pangaea': [('P1', 0, 2.4), ('P2', 0, 5.2), ('P5', 0, 1.8), ('P3', 0, 4.0), ('P4', 0, 4.0), ('P1', 2.4, 3.4), ('P5', 1.8, 2.8), ('P4', 3.9, 1.9), ('P6', 2.2, 3.8)],
 'oxygen': [('O1', 0, 3.2), ('O2', 0, 5.6), ('O4', 0, 3.4), ('O3', 0, 4.8), ('O4', 3.4, 3.0), ('O5', 0, 5.5), ('O6', 3.4, 2.55)],
 'family': [('L1', 0, 4.4), ('L2', 0, 6.0), ('L3', 0, 4.4), ('L4', 0, 4.0), ('L3', 4.4, 2.0), ('L5', 0, 5.85), ('L6', 1.0, 5.0)],
 'redgiant': [('R1', 0, 2.2), ('R4', 0, 3.8), ('R2', 0, 6.2), ('R3', 0, 6.2), ('R4', 3.8, 2.6), ('R1', 2.2, 2.4), ('R5', 3.0, 2.4), ('R6', 3.55, 2.45)],
}
HITS = {
 'pangaea': [(0.05, 'h_boom_cine', -2, True), (2.4, 'h_whoosh_big', -6, False), (7.95, 'h_boom_cine', -2, True), (9.4, 'h_thunder_close', -6, False),
             (11.5, 'h_eruption_big', -6, False), (17.4, 'h_whoosh_big', -10, False), (24.6, 'h_riser', -10, False), (26.35, 'h_boom_cine', 0, True)],
 'oxygen': [(0.05, 'h_boom_cine', -4, True), (3.2, 'h_whoosh_big', -6, False), (12.2, 'h_tree_crash', -10, False), (14.3, 'h_boom_cine', -2, True),
            (17.0, 'h_whoosh_big', -10, False), (22.6, 'h_riser', -10, False), (24.7, 'h_boom_cine', 0, True)],
 'family': [(0.05, 'h_boom_cine', -6, True), (4.4, 'h_whoosh_big', -10, False), (10.4, 'x_glint', -4, False), (14.8, 'x_glint', -2, False),
            (21.35, 'h_boom_cine', -5, True), (29.85, 'h_boom_cine', -3, True)],
 'redgiant': [(0.05, 'h_flash_boom', 0, True), (2.2, 'h_quake', -8, False), (6.0, 'h_whoosh_big', -6, False), (7.4, 'h_boom_cine', -2, True),
              (12.2, 'h_whoosh_big', -8, False), (18.85, 'h_boom_cine', -2, True), (23.4, 'h_riser', -8, False), (25.6, 'h_impact', 0, True)],
}
BED = {'pangaea': [('e_heat_wind', 0, -10), ('e_sand_blow', 0, -16)], 'oxygen': [('e_warm_wind', 0, -10), ('e_steam_vent', 0, -18)],
       'family': [('e_ash_wind', 0, -14), ('e_bubbles_soft', 4.4, -16)], 'redgiant': [('e_crackle_embers', 0, -12), ('e_lava_bubble', 0, -16)]}
CHIP = {'pangaea': '+250 Ma', 'oxygen': '+1 Ga', 'family': '+2.8 Ga', 'redgiant': '+7.6 Ga'}
FIX = {'kilometers': 'kilometres', 'meters': 'metres', 'pajamas': 'pyjamas', 'armor': 'armour', 'ton,': 'tonne,'}
LOOPFADE = 0.2; VO_T0 = 0.05
VOEND = {'pangaea': 29.25, 'oxygen': 28.03, 'family': 31.62, 'redgiant': 28.22}   # no pause after the last word


def sh(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def load(path, gain=0, lp=None):
    af = f'aresample={SR},aformat=channel_layouts=stereo' + (f',lowpass=f={lp}' if lp else '')
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-af', af, '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
    return x * 10 ** (gain / 20)


def sub_drop(d=2.2):
    t = np.arange(int(d * SR)) / SR; f = 55 * np.exp(-t * 1.1) + 26
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6) * np.minimum(1, t / 0.01)
    return np.stack([y, y], 1).astype(np.float32) * 0.55


def ass_captions(name, T):
    words = json.load(open(f'vo/{name}_words.json')); toks = []
    for w in words:
        t = w['text']
        for a, b in FIX.items():
            if t.lower() == a or t.lower().rstrip('.,?!') == a.rstrip(','): t = t.replace(a.rstrip(','), b.rstrip(',')).replace(a.rstrip(',').capitalize(), b.rstrip(',').capitalize())
        toks.append([t, w['start'] + VO_T0, w['end'] + VO_T0])
    groups, g = [], []
    for t in toks:
        g.append(t); txt = ' '.join(x[0] for x in g)
        if len(g) >= 3 or len(txt) >= 14 or t[0][-1] in '.,?!:;"': groups.append(g); g = []
    if g: groups.append(g)
    def ts(s):
        s = max(0, s); return f'{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}'
    ev = []
    for gi, g in enumerate(groups):
        g_end = min((groups[gi + 1][0][1] if gi + 1 < len(groups) else T) - 0.02, g[-1][2] + 0.6)
        for wi, (txt, a, b) in enumerate(g):
            end = g[wi + 1][1] if wi + 1 < len(g) else g_end
            parts = ['{\\c&H3FD2FF&}' + t2.upper() + '{\\c&HFFFFFF&}' if wj == wi else t2.upper() for wj, (t2, _, _) in enumerate(g)]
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
    s = simfx.sigil(64); txt = CHIP[name]; tw = d.textlength(txt, font=f); x, y = 48, 150
    pad = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(pad).rounded_rectangle((x - 10, y - 10, x + 64 + 24 + tw + 22, y + 74), 22, fill=(6, 14, 24, 150))
    im.alpha_composite(pad); im.alpha_composite(s, (x, y))
    d.ellipse((x + 64 + 16, y + 28, x + 64 + 28, y + 40), fill=(255, 70, 70, 255))
    d.text((x + 64 + 38, y + 12), txt, font=f, fill=(225, 248, 255, 255)); im.save(f'build/{name}_chip.png')


def build(name):
    edl = EDL[name]; T = round(sum(e[2] for e in edl), 3); N = int(T * SR)
    vo = f'vo/{name}_t.wav'
    global VO_T0
    VO_T0 = 0.0 if name in VOEND else 0.05
    if name in VOEND:
        e = VOEND[name]; sh(['-i', vo, '-af', f'atrim=0:{e},afade=out:st={e-0.03}:d=0.03', f'build/{name}_vo.wav']); vo = f'build/{name}_vo.wav'
    vo_len = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vo], capture_output=True, text=True).stdout)
    assert vo_len + VO_T0 <= T + 0.001, (name, vo_len, T)
    ins, vf, af = [], [], []
    for i, (c, a, d) in enumerate(edl):
        ins += ['-ss', f'{a:.3f}', '-t', f'{d + 0.1:.3f}', '-i', f'clips/{c}.mp4']
        vf.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,trim=duration={d:.4f},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
        af.append(f"[{i}:a]aresample={SR},aformat=channel_layouts=stereo,apad,atrim=duration={d:.4f},afade=in:d=0.04,afade=out:st={d-0.06:.4f}:d=0.06[a{i}]")
    n = len(edl)
    sh([*ins, '-filter_complex', ';'.join(vf) + ';' + ''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[vc]', '-map', '[vc]', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', f'build/{name}_v.mp4'])
    sh([*ins, '-filter_complex', ';'.join(af) + ';' + ''.join(f'[a{i}]' for i in range(n)) + f'concat=n={n}:v=0:a=1[ac]', '-map', '[ac]', f'build/{name}_amb.wav'])
    # ---- FX bus (ducked under VO above 150 Hz) and SUB bus (never ducked)
    fx = np.zeros((N + SR * 4, 2), np.float32); sub = np.zeros_like(fx)
    for f, t0, g in BED[name]:
        p = f'{CL}/{f}.wav' if os.path.exists(f'{CL}/{f}.wav') else f'{SD}/{f}.mp3'
        x = load(p, g, 9000); L = N - int(t0 * SR); x = np.tile(x, (L // len(x) + 1, 1))[:L]
        r = np.minimum(1, np.arange(L) / (0.5 * SR))[:, None]; fx[int(t0 * SR):N] += x * r
    for t0, f, g, s in HITS[name]:
        p = f'{CL}/{f}.wav' if os.path.exists(f'{CL}/{f}.wav') else f'{SD}/{f}.mp3'
        x = load(p, g, 11000); i0 = int(max(0, t0 - 0.12) * SR); L = min(len(x), len(fx) - i0); fx[i0:i0 + L] += x[:L]
        if s: y = sub_drop(); i1 = int(max(0, t0 - 0.05) * SR); L = min(len(y), len(sub) - i1); sub[i1:i1 + L] += y[:L]
    # fold whatever rings past the loop point back into the head, so the seam is seamless
    tail = fx[N:N + SR * 4]; fx[:len(tail)] += tail * 0.7; tail = sub[N:N + SR * 4]; sub[:len(tail)] += tail * 0.7
    for nm, arr in (('fx', fx[:N]), ('sub', sub[:N])):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', f'build/{name}_{nm}.wav'], input=arr.tobytes(), check=True)
    # ---- music: tail folded into head over 1.5 s
    F = 1.5; x = load(f'mus/{name}.mp3'); k = int(F * SR)
    if len(x) < N + k: x = np.concatenate([x, np.zeros((N + k - len(x), 2), np.float32)])
    ramp = np.linspace(0, 1, k)[:, None]; bed = x[:N].copy(); bed[:k] = x[:k] * np.sqrt(ramp) + x[N:N + k] * np.sqrt(1 - ramp)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', f'build/{name}_mus.wav'], input=bed.tobytes(), check=True)
    dl = int(VO_T0 * 1000)
    sh(['-i', vo, '-i', f'build/{name}_amb.wav', '-i', f'build/{name}_mus.wav', '-i', f'build/{name}_fx.wav', '-i', f'build/{name}_sub.wav', '-filter_complex',
        f"[0:a]aresample={SR},aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,volume=1.7,adelay={dl}|{dl},apad,atrim=duration={T:.3f},asplit=4[v][s1][s2][s3];"
        f"[1:a]volume=-8dB[a1];[a1][s1]sidechaincompress=threshold=0.015:ratio=5:attack=20:release=450[amb];"
        f"[2:a]volume=-9dB[m1];[m1][s2]sidechaincompress=threshold=0.02:ratio=3.5:attack=30:release=600[mus];"
        f"[3:a]volume=-3dB,asplit[fa][fb];[fa]lowpass=f=150[flo];[fb]highpass=f=150[fhi];[fhi][s3]sidechaincompress=threshold=0.02:ratio=4:attack=15:release=400[fhd];[flo][fhd]amix=inputs=2:normalize=0[fxm];"
        f"[4:a]volume=0dB[sb];"
        f"[v][amb][mus][fxm][sb]amix=inputs=5:normalize=0,aresample={SR},atrim=duration={T:.3f}[o]", '-map', '[o]', '-c:a', 'pcm_f32le', f'build/{name}_pre.wav'])
    I = float(json.loads(subprocess.run(['ffmpeg', '-hide_banner', '-i', f'build/{name}_pre.wav', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Parsed_loudnorm')[-1].split('\n', 1)[1].rsplit('}', 1)[0] + '}')['input_i'])
    sh(['-i', f'build/{name}_pre.wav', '-af', f'volume={-13.0 - I:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled', '-c:a', 'pcm_s16le', f'build/{name}_a.wav'])
    ass_captions(name, T); chip(name)
    sh(['-i', f'build/{name}_v.mp4', '-frames:v', '1', f'build/{name}_first.png'])
    out = f'out/Simulatium_Short_{name}.mp4'
    f = (f"[0:v][2:v]overlay=0:0:shortest=1[c0];[3:v]format=rgba,fade=in:st={T-LOOPFADE:.3f}:d={LOOPFADE:.3f}:alpha=1[lp];[c0][lp]overlay=0:0:shortest=1[c1];"
         f"[c1]ass=build/{name}.ass,trim=duration={T:.3f}[vo]")
    sh(['-i', f'build/{name}_v.mp4', '-i', f'build/{name}_a.wav', '-loop', '1', '-framerate', str(FPS), '-i', f'build/{name}_chip.png',
        '-loop', '1', '-framerate', str(FPS), '-i', f'build/{name}_first.png', '-filter_complex', f, '-map', '[vo]', '-map', '1:a',
        '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k',
        '-movflags', '+faststart', '-t', f'{T:.3f}', out + '.tmp.mp4'])
    os.replace(out + '.tmp.mp4', out)
    for s in ['_v.mp4', '_amb.wav', '_mus.wav', '_fx.wav', '_sub.wav', '_pre.wav']: os.remove(f'build/{name}{s}')
    print(name, 'T', T, 'vo', round(vo_len, 2), 'I_pre', I, '->', out, flush=True)


if __name__ == '__main__':
    for nm in sys.argv[1].split(','): build(nm)
