"""Post-process sim/welcome.wav (run after gen_vo.py + proc_vo.py): split at the real pauses, lift the soft delivery,
add a beat after 'Welcome to Simulatium.' and a held breath before 'now'."""
import numpy as np, subprocess, json
from vad import gaps
SR = 48000
src = 'sim/welcome.wav'
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'],
                  capture_output=True).stdout, np.int16).astype(np.float32) / 32768
import vad; vad.SR = SR
g = [(a, b) for a, b in gaps(x, min_gap=0.3)]           # expect 3 pauses: after Welcome, after science, before now
assert len(g) == 3, g
cuts = [0] + [int((a + b) / 2 * SR) for a, b in g] + [len(x)]
P = [x[cuts[i]:cuts[i + 1]].copy() for i in range(4)]   # Welcome | Every…science | This one starts… | now
gain = [3.5, 2.0, 2.0, 6.0]                              # dB
pause = [0.45, 0.0, 0.40]                                # extra silence after pieces 0, 1, 2
out = []
for i, p in enumerate(P):
    p *= 10 ** (gain[i] / 20)
    f = int(0.01 * SR); p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
    out.append(p)
    if i < 3 and pause[i]: out.append(np.zeros(int(pause[i] * SR), np.float32))
y = np.concatenate(out); pk = np.abs(y).max()
if pk > 0.89: y *= 0.89 / pk
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', 'sim/welcome_fx.wav'],
               input=y.astype(np.float32).tobytes(), check=True)
print('gaps', [(round(a, 2), round(b, 2)) for a, b in g], 'len', round(len(y) / SR, 2), 'peak', round(float(np.abs(y).max()), 2))
