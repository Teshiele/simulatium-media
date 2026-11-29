"""Episode 1 body build: per-shot graded segments (with watch digits + number badges), per-section xfade chunks,
ambience from clip audio (level-matched, crossfaded). Usage: python3 build_ep.py sec1 sec2 ... (or 'all')."""
import subprocess, json, sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from edl import E
FPS = 24; W, H = 1920, 804
G = ("eq=contrast=1.06:saturation=1.08:gamma=0.98,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.02,"
     "vignette=PI/5,noise=alls=5:allf=t")
_T = json.load(open('timeline.json'))
TL = {s['sid']: dict(s) for s in _T['sections']}
TL['end']['dur'] += _T['endscreen'][1]  # end screen rides on the 'end' section
TD = {'d': 0.5, 'D': 0.9, 'c': 1 / FPS, 'w': 0.25}
os.makedirs('seg', exist_ok=True); os.makedirs('chunk', exist_ok=True); os.makedirs('ov', exist_ok=True)
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
FONT_L = '/usr/share/fonts/opentype/inter/InterDisplay-Light.otf' if os.path.exists('/usr/share/fonts/opentype/inter/InterDisplay-Light.otf') else FONT
DIGIT = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'

def sh(a): subprocess.run(a, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def clip_path(c): return c + '.mp4' if c.startswith('/') else f'clips/{c}.mp4'
def has_audio(p): return 'audio' in subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout

# ---------------- number badges (language-neutral) ----------------
OV = {
 'ice': ['3 km'], 'sea': ['−125 m'], 'wind': ['−20 °C  ·  30 km/h', '= −33 °C / −27 °F'],
 'minus10': ['↓ 10 °C / 18 °F'], 'snowhole': ['≈ 0 °C / 32 °F', '−30 °C / −22 °F'],
 'kcal': ['3,500 kcal'], 'people': ['≈ 25'], 'gens': ['× 800'], 'km100': ['100 km'], 'pop': ['8,200,000,000'],
}
def badge(key):
    p = f'ov/{key}.png'
    if os.path.exists(p): return p
    lines = OV[key]; img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    sizes = [78] + [52] * (len(lines) - 1); y = H - 120 - sum(s + 18 for s in sizes[1:])
    x = 120
    d.line((x, y - 26, x + 160, y - 26), fill=(160, 220, 255, 230), width=3)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    for ln, s in zip(lines, sizes):
        f = ImageFont.truetype(FONT, s)
        gd.text((x, y), ln, font=f, fill=(0, 0, 0, 170)); d.text((x, y), ln, font=f, fill=(245, 248, 252, 255))
        y += s + 18
    glow = glow.filter(ImageFilter.GaussianBlur(10))
    out = Image.alpha_composite(glow, img); out.save(p); return p

# ---------------- watch digits ----------------
def sun_icon(sz):
    im = Image.new('L', (sz, sz), 0); d = ImageDraw.Draw(im); c = sz / 2; r = sz * 0.2
    d.ellipse((c - r, c - r, c + r, c + r), fill=255)
    for k in range(8):
        a = k * np.pi / 4; r1, r2 = sz * 0.3, sz * 0.46
        d.line((c + r1 * np.cos(a), c + r1 * np.sin(a), c + r2 * np.cos(a), c + r2 * np.sin(a)), fill=255, width=max(2, sz // 14))
    return im

def watch_layer(txt, size):
    if txt.startswith('sun:'):
        n = txt[4:]; fs = int(size * (0.42 if len(n) < 3 else 0.34)); font = ImageFont.truetype(DIGIT, fs)
        bb = font.getbbox(n); tw, th = bb[2], bb[3]; ic = int(fs * 0.95)
        L = Image.new('L', (ic + tw + 60, max(ic, th) + 40), 0)
        L.paste(sun_icon(ic), (20, (L.height - ic) // 2)); ImageDraw.Draw(L).text((ic + 30, 20 - bb[1] // 2), n, font=font, fill=255)
        return L
    fs = int(size * 0.42); font = ImageFont.truetype(DIGIT, fs); bb = font.getbbox(txt)
    L = Image.new('L', (bb[2] + 40, bb[3] + 40), 0); ImageDraw.Draw(L).text((20, 20 - bb[1] // 2), txt, font=font, fill=255)
    return L

def watch_patch(frames, txt, t_on=0.6, thr=(160, 170, 45)):
    """frames: list of HxWx3 uint8. Track the lit cyan display; composite LCD digits."""
    track = []; prev = None
    for f in frames:
        a = f.astype(np.int16)
        m = (a[:, :, 1] > thr[0]) & (a[:, :, 2] > thr[1]) & ((a[:, :, 2] - a[:, :, 0]) > thr[2])
        if prev is not None:
            yy, xx = np.ogrid[:H, :W]; m &= ((xx - prev[0]) ** 2 + (yy - prev[1]) ** 2) < 260 ** 2
        ys, xs = np.nonzero(m)
        if len(xs) < 200: track.append(track[-1] if track else None); continue
        if prev is None:  # keep the densest cluster: median-centred window
            mx, my = np.median(xs), np.median(ys); keep = (abs(xs - mx) < 260) & (abs(ys - my) < 260); xs, ys = xs[keep], ys[keep]
        cx, cy = xs.mean(), ys.mean()
        cov = np.cov(np.vstack([xs - cx, ys - cy])); ev, evec = np.linalg.eigh(cov)
        ang = np.degrees(np.arctan2(evec[1, 1], evec[0, 1])); ang = ((ang + 45) % 90) - 45
        track.append((cx, cy, ang, np.sqrt(len(xs)))); prev = (cx, cy)
    first = next((t for t in track if t is not None), None)
    if first is None: print('  ! watch not found'); return frames
    track = [t if t is not None else first for t in track]
    tr = np.array(track); k = 5; pad = np.pad(tr, ((k // 2, k // 2), (0, 0)), mode='edge')
    sm = np.array([pad[i:i + k].mean(0) for i in range(len(tr))])
    size0 = np.median(sm[:, 3]); out = []
    base = watch_layer(txt, size0)
    for i, f in enumerate(frames):
        t = i / FPS; alpha = 0 if t < t_on else min(1, (t - t_on) / 0.25)
        if alpha <= 0: out.append(f); continue
        cx, cy, ang, size = sm[i]; sc = size / size0
        lay = base.resize((max(1, int(base.width * sc)), max(1, int(base.height * sc))), Image.BICUBIC)
        lay = lay.rotate(-ang, resample=Image.BICUBIC, expand=True).filter(ImageFilter.GaussianBlur(0.8))
        Lm = np.zeros((H, W), np.float32); lx, ly = int(cx - lay.width / 2), int(cy - lay.height / 2)
        la = np.asarray(lay, np.float32) / 255 * alpha
        x0, y0 = max(0, lx), max(0, ly); x1, y1 = min(W, lx + lay.width), min(H, ly + lay.height)
        if x1 > x0 and y1 > y0: Lm[y0:y1, x0:x1] = la[y0 - ly:y1 - ly, x0 - lx:x1 - lx]
        arr = f.astype(np.float32); ink = np.array([12, 46, 60], np.float32)
        arr = arr * (1 - 0.88 * Lm[:, :, None]) + ink * (0.88 * Lm[:, :, None])
        out.append(np.clip(arr, 0, 255).astype(np.uint8))
    return out

# ---------------- plan durations ----------------
def plan(sid):
    shots = E[sid]; T = TL[sid]['dur']; rows = []
    for (sh_id, c, a, b, tr, ex) in shots:
        p = clip_path(c); L = dur(p); b = (L - 0.15) if b is None else min(b, L - 0.05)
        rows.append(dict(id=sh_id, path=p, a=a, u=b - a, tr=tr, ex=ex))
    rows[0]['tr'] = 'c'  # section start: chunk boundary
    ov = sum(TD[r['tr']] for r in rows[1:])
    need = T + ov; have = sum(r['u'] for r in rows)
    if have >= need:
        # trim: take time first from the longest shots (keeps short punchy shots intact)
        d = [r['u'] for r in rows]; excess = have - need
        for _ in range(200):
            if excess < 1e-4: break
            mx = max(d); idx = [i for i, x in enumerate(d) if x > mx - 0.25]
            take = min(excess / len(idx), 0.25)
            for i in idx: d[i] -= take
            excess = sum(d) - need
        for r, x in zip(rows, d): r['d'] = x; r['speed'] = 1.0
    else:
        k = need / have
        print(f'  {sid}: stretching by {k:.3f}')
        for r in rows: r['d'] = r['u'] * k; r['speed'] = k
    t = TL[sid]['a']
    for i, r in enumerate(rows):
        if i: t -= TD[r['tr']]
        r['start'] = t; t += r['d']
    return rows

# ---------------- render one shot segment ----------------
def render_seg(sid, i, r):
    o = f'seg/{sid}_{i:02d}.mp4'
    sp = r['speed']; srclen = r['d'] / sp
    vf = f"fps={FPS},scale=1920:-2:flags=lanczos,crop=1920:804,{G}"
    if sp != 1.0: vf = f"setpts={sp:.4f}*PTS," + vf
    vf += ",tpad=stop_mode=clone:stop_duration=0.3"
    DL = r['d'] + 0.15  # tail handle so every xfade window is fully covered
    ex = r['ex']; tmp = o.replace('.mp4', '.tmp.mp4')
    # audio level-match to -30 dBFS (ambience bed)
    if has_audio(r['path']):
        mv = subprocess.run(['ffmpeg', '-ss', f"{r['a']:.3f}", '-t', f'{srclen:.3f}', '-i', r['path'], '-af', 'volumedetect', '-vn', '-f', 'null', '-'],
                            capture_output=True, text=True).stderr
        try: mean = float(mv.split('mean_volume:')[1].split('dB')[0])
        except Exception: mean = -30
        gain = max(-20, min(12, -30 - mean))
        af = f"atempo={1/sp:.4f}," if sp != 1.0 else ""
        af += f"volume={gain:.1f}dB,aresample=48000,aformat=channel_layouts=stereo,apad"
        ain = ['-ss', f"{r['a']:.3f}", '-t', f'{srclen:.3f}', '-i', r['path']]; amap = ['-map', '1:a', '-af', af]
    else:
        ain = ['-f', 'lavfi', '-t', f"{r['d']+1:.3f}", '-i', 'anullsrc=r=48000:cl=stereo']; amap = ['-map', '1:a']
    if 'watch' in ex or 'ov' in ex:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f"{r['a']:.3f}", '-t', f'{srclen:.3f}', '-i', r['path'], '-vf', vf,
                              '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        F = list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))
        if 'watch' in ex: F = watch_patch(F, ex['watch'])
        if 'ov' in ex:
            B = np.asarray(Image.open(badge(ex['ov'])), np.float32); rgb, al = B[:, :, :3], B[:, :, 3:] / 255
            n = len(F); fi, fo = int(0.6 * FPS), int(0.5 * FPS); t_in = int(0.5 * FPS)
            for j in range(n):
                k = min(1, max(0, (j - t_in) / fi), max(0, (n - 1 - j) / fo))
                if k > 0: F[j] = np.clip(F[j] * (1 - al * k) + rgb * al * k, 0, 255).astype(np.uint8)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              *ain, '-map', '0:v', *amap, '-t', f"{DL:.3f}", '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast',
                              '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', tmp.replace('.mp4', '.mov')], stdin=subprocess.PIPE)
        for f in F: p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait(); os.replace(tmp.replace('.mp4', '.mov'), o.replace('.mp4', '.mov'))
        sh(['ffmpeg', '-v', 'error', '-y', '-i', o.replace('.mp4', '.mov'), '-c:v', 'copy', '-c:a', 'pcm_s16le', '-f', 'mov', tmp]); os.replace(tmp, o)
        os.remove(o.replace('.mp4', '.mov'))
    else:
        sh(['ffmpeg', '-v', 'error', '-y', '-ss', f"{r['a']:.3f}", '-t', f'{srclen:.3f}', '-i', r['path'], *ain, '-map', '0:v', *amap,
            '-vf', vf, '-t', f"{DL:.3f}", '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
            '-c:a', 'pcm_s16le', '-f', 'mov', tmp]); os.replace(tmp, o)
    return o

# ---------------- chunk: xfade chain ----------------
def build_section(sid):
    rows = plan(sid); segs = [render_seg(sid, i, r) for i, r in enumerate(rows)]
    T = TL[sid]['dur']; o = f'chunk/{sid}.mp4'
    ins = sum([['-i', s] for s in segs], []); fv, fa = [], []
    vprev, acc = '0:v', rows[0]['d']
    for i in range(1, len(rows)):
        tr = rows[i]['tr']; td = TD[tr]; off = acc - td
        typ = {'d': 'dissolve', 'D': 'dissolve', 'c': 'fade', 'w': 'fadewhite'}[tr]
        fv.append(f"[{vprev}][{i}:v]xfade=transition={typ}:duration={td:.4f}:offset={off:.4f}[v{i}]")
        vprev = f'v{i}'; acc = off + rows[i]['d']
    # ambience: each segment placed at its exact start, short overlapping fades (no drift)
    t0 = TL[sid]['a']
    for i, r in enumerate(rows):
        nxt = TD[rows[i + 1]['tr']] if i + 1 < len(rows) else 0
        L = r['d'] + max(nxt, 0.2); fi = max(TD[r['tr']], 0.2) if i else 0.01
        dl = int(round((r['start'] - t0) * 1000))
        fa.append(f"[{i}:a]atrim=duration={L:.4f},afade=in:d={fi:.3f},afade=out:st={L-max(nxt,0.2):.4f}:d={max(nxt,0.2):.3f},adelay={dl}|{dl}[s{i}]")
    fa.append(''.join(f'[s{i}]' for i in range(len(rows))) + f"amix=inputs={len(rows)}:normalize=0[am]")
    aprev = 'am'
    fv.append(f"[{vprev}]trim=duration={T:.4f},setpts=PTS-STARTPTS,pad=1920:1080:0:138:black,"
              f"fade=in:st=0:d=0.25,fade=out:st={T-0.25:.4f}:d=0.25,format=yuv420p[vo]")
    fa.append(f"[{aprev}]apad,atrim=duration={T:.4f},afade=in:d=0.3,afade=out:st={T-0.3:.4f}:d=0.3[ao]")
    sh(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fv + fa), '-map', '[vo]', '-map', '[ao]',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-r', str(FPS), '-c:a', 'pcm_s16le', '-f', 'mov', o + '.tmp']); os.replace(o + '.tmp', o)
    print(sid, 'chunk', round(dur(o), 3), 'target', round(T, 3))
    json.dump([{k: v for k, v in r.items() if k != 'ex'} for r in rows], open(f'chunk/{sid}.json', 'w'), indent=0)
    for s in segs: os.remove(s)  # temp segments: free disk once the chunk exists

if __name__ == '__main__':
    secs = list(E) if sys.argv[1:] == ['all'] else sys.argv[1:]
    for s in secs: build_section(s)
