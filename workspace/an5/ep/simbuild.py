"""Sim layer, part 1: new cold open = v6 + load-in (watch sigil shot + Isla 'Welcome to Simulatium' + grid rez into the eye shot)
+ HUD readout over the drone reveal. Writes sim/co_sim.mp4 and sim/co_sim.json {X: inserted seconds}."""
import subprocess, json, numpy as np
from PIL import Image
import simfx as fx
from build_ep import watch_patch, FPS, W, H, G
import build_ep
CO = '/home/claude/an5/co2/Simulatium_20k_ColdOpen_v6b.mp4'
S = json.load(open('/home/claude/an5/co2/tl.json'))['starts']
T_EYE = S['eye']; T_DRONE = S['drone']; REZ = 1.2
LEAD = 2.6; VO = 'sim/welcome_fx.wav'   # Isla starts over the sleeping close-up, LEAD s before the cut to the watch
vo_len = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VO], capture_output=True, text=True).stdout)
X = round((vo_len - LEAD + 0.6) * FPS) / FPS           # inserted seconds before the rez starts
def sh(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def frames(path, ss, t, vf):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', path, '-t', f'{t:.4f}', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))
import os, sys
REUSE = os.path.exists('sim/ins_v.mp4') and '--fresh' not in sys.argv
# --- watch shot: graded, slowed if needed to cover X + REZ, sigil composited on the lit display ---
wl = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'sim/W0.mp4'], capture_output=True, text=True).stdout)
USE = 6.0  # Veo take: he stays asleep until ~6 s
need = X + REZ; sp = max(1.0, need / USE)
Wf = frames('sim/W0.mp4', 0.1, need / sp + 0.2, f"setpts={sp:.4f}*PTS,fps={FPS},scale=1920:-2:flags=lanczos,crop=1920:804,{G}")[:int(round(need * FPS))]
# sigil on the display: per-frame display mask (largest bright-cyan blob, filled); sigil centred on it and clipped to it
import scipy.ndimage as ndi
def display_mask(f):
    a = f.astype(np.int16)
    m = (a[:, :, 1] > 215) & (a[:, :, 2] > 220) & ((a[:, :, 2] - a[:, :, 0]) > 25)
    lab, n = ndi.label(m)
    if n == 0: return None
    sizes = ndi.sum(m, lab, range(1, n + 1)); k = int(np.argmax(sizes)) + 1
    if sizes[k - 1] < 400: return None
    return ndi.binary_fill_holes(ndi.binary_closing(lab == k, iterations=6))
SG = fx.sigil(400).getchannel('A')
tr = []
for f in Wf:
    m = display_mask(f)
    if m is None: tr.append(None); continue
    ys, xs = np.nonzero(m); tr.append((xs.mean(), ys.mean(), np.sqrt(len(xs)), m))
last = None
for i, f in enumerate(Wf):
    t = tr[i] if tr[i] is not None else last
    if t is None: continue
    last = t; cx, cy, size, m = t
    al = min(1, max(0, (i / FPS - 1.0) / 0.4))
    if al <= 0: continue
    s_ = max(8, int(size * 0.6)); lay = SG.resize((s_, s_), Image.BICUBIC)
    L = np.zeros((H, W), np.float32); lx, ly = int(cx - s_ / 2), int(cy - s_ / 2)
    x0, y0 = max(0, lx), max(0, ly); x1, y1 = min(W, lx + s_), min(H, ly + s_)
    L[y0:y1, x0:x1] = np.asarray(lay, np.float32)[y0 - ly:y1 - ly, x0 - lx:x1 - lx] / 255
    clip = ndi.gaussian_filter(ndi.binary_erosion(m, iterations=4).astype(np.float32), 2)
    L = L * clip * al
    arr = f.astype(np.float32); ink = np.array([12, 46, 60], np.float32)
    Wf[i] = np.clip(arr * (1 - 0.85 * L[..., None]) + ink * 0.85 * L[..., None], 0, 255).astype(np.uint8)
# --- eye frames for the rez (from v6, letterbox removed) ---
Ef = frames(CO, T_EYE, REZ + 0.1, f"fps={FPS},crop=1920:804:0:138")[:int(round(REZ * FPS))]
nX = int(round(X * FPS)); out = Wf[:nX]
for i in range(len(Ef)):
    p = (i + 1) / len(Ef); p = p * p * (3 - 2 * p)
    out.append(fx.rez(Wf[min(nX + i, len(Wf) - 1)], Ef[i], p))
# --- write insert video (letterboxed) ---
pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-vf', 'pad=1920:1080:0:138:black,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', 'sim/ins_v.mp4'], stdin=subprocess.PIPE)
for f in out: pr.stdin.write(f.tobytes())
pr.stdin.close(); pr.wait()
# --- audio for [T_EYE-LEAD, T_EYE+X): v6 tail under Isla, then the watch shot's rain, boot chime at the cut, sweep into the rez ---
L = LEAD + X; cut = int(LEAD * 1000)
sh(['-ss', f'{T_EYE - LEAD:.4f}', '-t', f'{LEAD:.4f}', '-i', CO, '-i', 'sim/W0.mp4', '-i', 'sim/boot.mp3', '-i', VO, '-i', 'sim/sweep.mp3', '-filter_complex',
    f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=duration={LEAD:.4f}[t];"
    f"[1:a]atempo={1/sp:.4f},volume=-16dB,aresample=48000,aformat=channel_layouts=stereo,afade=in:d=0.4,adelay={cut}|{cut}[r];"
    f"[2:a]volume=-10dB,aresample=48000,aformat=channel_layouts=stereo,adelay={cut}|{cut}[b];"
    f"[3:a]acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,volume=2.5,alimiter=limit=0.95:level=disabled,aresample=48000,aformat=channel_layouts=stereo,asplit=2[v][vsc];"
    f"[4:a]volume=-6dB,aresample=48000,aformat=channel_layouts=stereo,adelay={int((L-0.6)*1000)}|{int((L-0.6)*1000)}[s];"
    f"[t][r][b][s]amix=inputs=4:normalize=0[bed];[bed][vsc]sidechaincompress=threshold=0.015:ratio=8:attack=15:release=600[bd];"
    f"[bd][v]amix=inputs=2:normalize=0,apad,atrim=duration={L:.4f}[a]", '-map', '[a]', '-c:a', 'pcm_s16le', 'sim/ins_a.wav'])
import simfx
im = Image.new('RGBA', (1920, 804), (0, 0, 0, 0))
from PIL import ImageDraw, ImageFont, ImageFilter
f = ImageFont.truetype(simfx.FONT, 40); d = ImageDraw.Draw(im)
items = [('clock', '−20,000'), ('temp', '−20 °C / −4 °F'), ('pin', '48°N · 40°E')]
pw = max(d.textlength(t, font=f) for _, t in items) + 110
panel = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(panel).rounded_rectangle((80, 70, 80 + pw, 90 + 60 * len(items)), 14, fill=(6, 14, 24, 150))
im.alpha_composite(panel); y = 90
for k, t in items:
    ic = simfx.icon(k, 40); c = Image.new('RGBA', ic.size, (150, 240, 255, 0)); c.putalpha(ic); im.alpha_composite(c, (110, y + 4))
    d.text((166, y), t, font=f, fill=(235, 250, 255, 240)); y += 60
d.line((96, 84, 96, y - 8), fill=(150, 240, 255, 200), width=2)
lay = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); lay.alpha_composite(im, (0, 138)); lay.save('sim/hud.png')
t_on = T_DRONE + X + 1.2; t_off = T_DRONE + X + 5.8
# --- assemble new cold open (separate inputs per part, so nothing is buffered) ---
sh(['-t', f'{T_EYE:.4f}', '-i', CO, '-i', 'sim/ins_v.mp4', '-ss', f'{T_EYE + REZ:.4f}', '-i', CO,
    '-t', f'{T_EYE - LEAD:.4f}', '-i', CO, '-i', 'sim/ins_a.wav', '-ss', f'{T_EYE:.4f}', '-i', CO,
    '-loop', '1', '-framerate', str(FPS), '-i', 'sim/hud.png', '-filter_complex',
    f"[0:v]setpts=PTS-STARTPTS[v0];[1:v]setpts=PTS-STARTPTS[v1];[2:v]setpts=PTS-STARTPTS[v2];"
    f"[3:a]aresample=48000[a0];[4:a]aresample=48000[a1];[5:a]aresample=48000[a2];"
    f"[v0][v1][v2]concat=n=3:v=1:a=0,fps={FPS}[vc];[a0][a1][a2]concat=n=3:v=0:a=1[ac];"
    f"[6:v]format=rgba,fade=in:st={t_on:.3f}:d=0.5:alpha=1,fade=out:st={t_off:.3f}:d=0.6:alpha=1[hud];"
    f"[vc][hud]overlay=0:0:shortest=1,format=yuv420p[vo]",
    '-map', '[vo]', '-map', '[ac]', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-c:a', 'pcm_s16le', '-f', 'mov', 'sim/co_sim.mp4'])
json.dump({'X': X, 'rez': REZ, 'speed': sp}, open('sim/co_sim.json', 'w'))
print('X', X, 'speed', sp)
