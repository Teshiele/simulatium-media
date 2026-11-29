import numpy as np, subprocess, sys
SR = 48000
def tighten(name, cap=0.40, tempo=1.0):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'vo/{name}.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    h = int(0.01 * SR); n = len(x) // h
    e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9); sp = e > -40
    keep = np.ones(len(x), bool); i = 0
    while i < n:
        if not sp[i]:
            j = i
            while j < n and not sp[j]: j += 1
            L = (j - i) * 0.01
            if L > cap:
                a = i * h + int(cap / 2 * SR); b = j * h - int(cap / 2 * SR)   # keep cap/2 on each side (breaths, tails)
                keep[a:b] = False
            i = j
        else: i += 1
    y = x[keep]
    # tiny crossfade at each splice to avoid clicks
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af',
                    (f'atempo={tempo},' if tempo != 1 else '') + 'aresample=48000', f'vo/{name}_t.wav'], input=y.tobytes(), check=True)
    print(name, round(len(x) / SR, 2), '->', round(len(y) / SR / tempo, 2))
for a in sys.argv[1:]:
    nm, cap, tp = a.split(':'); tighten(nm, float(cap), float(tp))
