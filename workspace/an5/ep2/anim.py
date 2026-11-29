"""Ep 2 animatic (gate 4): every storyboard shot timed to its word cue, 2.39:1 picture inside 16:9, narration + score,
two-clock readout, countdown and breath timer, shot IDs for notes. Stills are placeholders with a simple camera move;
LR1 and the park use the real parallax method. Usage: python3 anim.py out.mp4"""
import sys, os, json, subprocess, math, numpy as np, cv2
sys.path.insert(0, '/home/claude/an5/ep')
import simfx
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from sb import SHOTS
from cues import cue
B = '/home/claude/an5/ep2/'; os.chdir(B)
W, H, FPS = 1280, 536, 24; FH = 720; PADY = (FH - H) // 2
TL = json.load(open('timeline.json')); END = TL['total']; ST = {s['sid']: s['a'] for s in TL['sections']}
def t_of(c):
    if isinstance(c, (int, float)): return float(c)
    p = c.split(':'); return cue(p[0], p[1], int(p[2])) if len(p) > 2 else (cue(p[0], p[1]) if len(p) > 1 else cue(p[0]))
rows = []
for k, (c, sid, src, mv, meth, lab) in enumerate(SHOTS):
    a = t_of(c); rows.append(dict(id=sid, a=a, src=src, mv=mv, meth=meth, lab=lab))
for k, r in enumerate(rows): r['b'] = rows[k + 1]['a'] if k + 1 < len(rows) else END
rows[0]['a'] = 0.0
GRADE = lambda f: f  # placeholder: grade applied by ffmpeg at the end
DEPTH = {'bible/LR1.jpg': 'bible/LR1_depth.jpg', 'bible/10274666.jpg': 'bible/PK_depth.jpg'}
FT = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf', 18)

def fit(img):  # cover W x H with 10% headroom
    ih, iw = img.shape[:2]; s = max(W / iw, H / ih) * 1.10
    return cv2.resize(img, (int(iw * s), int(ih * s)), interpolation=cv2.INTER_AREA)

def still_frames(path, n, mv):
    img = cv2.imread(path)
    if img is None: img = np.full((H, W, 3), 40, np.uint8)
    img = fit(img); Hh, Ww = img.shape[:2]; cx, cy = Ww / 2, Hh / 2
    if path in DEPTH and mv in ('push', 'truck', 'crane', 'orbit', 'pull'):
        tmp = f'/tmp/plx_{os.path.basename(path)}_{mv}_{n}.mp4'
        if not os.path.exists(tmp):
            subprocess.run(['python3', 'parallax.py', path, DEPTH[path], tmp, '--dur', f'{n / FPS:.3f}', '--move', 'push' if mv == 'pull' else mv,
                            '--amt', '0.9', '--size', f'{W}x{H}'], check=True, capture_output=True)
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', tmp, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
        F = list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)); F = F[::-1] if mv == 'pull' else F
        while len(F) < n: F.append(F[-1])
        return F[:n]
    out = []
    for i in range(n):
        u = i / max(1, n - 1); e = u * u * (3 - 2 * u) * 0.6 + u * 0.4
        z, tx, ty = 1.0, 0.0, 0.0
        if mv == 'push': z = 1 + 0.06 * e
        elif mv == 'pull': z = 1.06 - 0.06 * e
        elif mv == 'truck': tx = -0.04 * Ww * (e - 0.5)
        elif mv == 'crane': ty = 0.04 * Hh * (e - 0.5)
        elif mv == 'orbit': z = 1 + 0.03 * e; tx = -0.03 * Ww * (e - 0.5)
        M = np.float32([[z, 0, (1 - z) * cx + tx - (Ww - W) / 2], [0, z, (1 - z) * cy + ty - (Hh - H) / 2]])
        out.append(cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
    return out

def clip_frames(spec, n):
    path, tin = spec.split('@'); tin = float(tin)
    L = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout) - tin - 0.05
    sp = max(1.0, (n / FPS) / L)  # slow only if the clip is shorter than the shot
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tin:.3f}', '-i', path, '-vf',
                          f'setpts={sp:.4f}*PTS,fps={FPS},scale={W}:-2:flags=lanczos,crop={W}:{H}', '-frames:v', str(n),
                          '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    F = list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))
    while len(F) < n: F.append(F[-1] if F else np.zeros((H, W, 3), np.uint8))
    return F[:n]

# ---------- HUD ----------
CY = (120, 235, 255)
DG = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def you_txt(t):
    stop = t_of('cold_03:everything')
    if t < ST['min']: s = int(max(0, t - stop)); return f'0:{s // 60:02d}:{s % 60:02d}', False
    if t < ST['hour']: s = 60 + int(t - ST['min']); return f'0:{s // 60:02d}:{s % 60:02d}', False
    if t < ST['day']: return '1:00:00', False
    if t < ST['year']: return '1', True
    if t < t_of('year_04'): return '40', True
    if t < ST['cost']: return '365', True
    if t < ST['restart']: return '3,650', True
    return None, False
def bug(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if t < ST['welcome'] + 1.5 or t >= ST['twist']: return im
    d = ImageDraw.Draw(im); f = ImageFont.truetype(simfx.FONT, 20); sg = simfx.sigil(34); im.alpha_composite(sg, (16, 12))
    d.ellipse((58, 24, 66, 32), fill=(255, 90, 80, 235))
    world = '0.000' if t < t_of('restart_02') else f'{(t - t_of("restart_02")):.3f}'
    d.text((74, 13), world, font=f, fill=(240, 248, 255, 235)); you, sun = you_txt(t)
    if you:
        x = 150
        if sun:
            ic = simfx.icon_sun(20); c = Image.new('RGBA', ic.size, (*CY, 0)); c.putalpha(ic); im.alpha_composite(c, (x, 15)); x += 26
        d.text((x, 13), you, font=f, fill=(*CY, 240))
    return im
def countdown(t):
    a0 = t_of('cold_05:one'); z = a0 + 60
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if not (a0 <= t < z + 1.5): return im
    s = max(0, 60 - int(t - a0)); d = ImageDraw.Draw(im)
    big = t < a0 + 2.2
    txt = f'{s // 60}:{s % 60:02d}'; col = (255, 90, 80) if s <= 10 else CY
    if big: d.text((W / 2, H - 70), txt, font=ImageFont.truetype(DG, 72), fill=(*col, 240), anchor='mm')
    else: d.text((W - 24, 14), txt, font=ImageFont.truetype(DG, 30), fill=(*col, 230), anchor='ra')
    return im
def breath(t):
    a0, b0 = t_of('sec_05'), t_of('sec_06'); im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if not (a0 <= t < b0): return im
    d = ImageDraw.Draw(im); cx, cy, r = W - 90, H - 90, 46; u = t - a0
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*CY, 90), width=4); d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 6 * u, fill=(*CY, 255), width=6)
    d.text((cx, cy), str(int(u)), font=ImageFont.truetype(DG, 44), fill=(*CY, 255), anchor='mm'); return im
def label(sid, lab):
    im = Image.new('RGBA', (W, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20, FH - 46), f'{sid}', font=FT, fill=(255, 215, 90, 255)); d.text((80, FH - 46), lab, font=FT, fill=(190, 195, 200, 255))
    d.text((W - 20, FH - 46), 'STORYBOARD', font=FT, fill=(120, 120, 120, 255), anchor='ra'); return im
def comp(base, ov):
    o = np.asarray(ov, np.float32); a = o[:, :, 3:] / 255
    return (base * (1 - a) + o[:, :, [2, 1, 0]] * a).astype(np.uint8)

p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{FH}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '21', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '/tmp/anim_v.mp4'], stdin=subprocess.PIPE)
fr = 0
for r in rows:
    n = int(round(r['b'] * FPS)) - int(round(r['a'] * FPS))
    F = clip_frames(r['src'], n) if '@' in r['src'] else still_frames(r['src'], n, r['mv'])
    lab = label(r['id'], r['lab'])
    for i, f in enumerate(F):
        t = (fr + i) / FPS
        hud = Image.alpha_composite(Image.alpha_composite(bug(t), countdown(t)), breath(t))
        f = comp(f.astype(np.float32), hud)
        full = np.zeros((FH, W, 3), np.uint8); full[PADY:PADY + H] = f
        full = comp(full.astype(np.float32), lab)
        p.stdin.write(full.tobytes())
    fr += n; print(r['id'], f"{r['a']:.1f}", flush=True)
p.stdin.close(); p.wait()
# ---------- audio: narration + score ----------
lines = [l for s in TL['sections'] for l in s['lines']]
ins, fl = [], []
for k, l in enumerate(lines):
    ins += ['-i', f"vo/{l['key']}.wav"]; dl = int(l['a'] * 1000)
    fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={dl}|{dl}[l{k}]")
fl.append(''.join(f'[l{k}]' for k in range(len(lines))) + f'amix=inputs={len(lines)}:normalize=0,apad,atrim=duration={END:.3f}[vo]')
CUES = [('m1', 0.0), ('m2', ST['min']), ('m3', ST['day']), ('m4', ST['cost'])]
n0 = len(lines)
for j, (c, t) in enumerate(CUES):
    ins += ['-i', f'mus/{c}.mp3']; dl = int(t * 1000)
    fl.append(f"[{n0 + j}:a]aresample=48000,aformat=channel_layouts=stereo,afade=in:d={0.05 if j == 0 else 1.2},adelay={dl}|{dl}[m{j}]")
fl.append(''.join(f'[m{j}]' for j in range(len(CUES))) + f'amix=inputs={len(CUES)}:normalize=0,apad,atrim=duration={END:.3f},volume=-13dB[mu]')
fl.append(f"[vo]asplit=2[v1][sc];[mu][sc]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=700[md];[v1][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5,alimiter=limit=0.89:level=disabled[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-i', '/tmp/anim_v.mp4', '-filter_complex', ';'.join(fl), '-map', f'{n0 + len(CUES)}:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-t', f'{END:.3f}', sys.argv[1]], check=True)
os.remove('/tmp/anim_v.mp4'); print('done', sys.argv[1], END)
