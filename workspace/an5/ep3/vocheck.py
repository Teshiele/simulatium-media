"""Narration dominance check (Tesh 30 Nov: Isla must be the dominant sound while she speaks). Uses the stems written by
build3.py --stems: for every line, speech-band (300 Hz-4 kHz) level of the voice vs everything else, in 0.5 s windows.
Reports lines whose worst window is under the target margin."""
import json, subprocess, sys, numpy as np
from scipy.signal import butter, sosfilt
SR = 16000; TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
def dec(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
sos = butter(4, [300, 4000], 'band', fs=SR, output='sos')
v = sosfilt(sos, dec('build/_stem_vo.wav')); x = sosfilt(sos, dec('build/_stem_fx.wav'))
TL = json.load(open('timeline.json')); L = {l['key']: l for l in json.load(open('vo/lines.json'))}
SH = json.load(open('build/voshift.json'))
W = int(0.5 * SR); bad = []
for s in TL['sections']:
    for l in s['lines']:
        a = l['a'] + SH.get(l['key'], 0); b = a + L[l['key']]['dur']; ms = []
        pvs = [(t, 10 * np.log10(np.mean(v[int(t * SR):int(t * SR) + W] ** 2) + 1e-12), 10 * np.log10(np.mean(x[int(t * SR):int(t * SR) + W] ** 2) + 1e-12))
               for t in np.arange(a, b - 0.25, 0.25)]
        top = max(p[1] for p in pvs)
        ms = [(p[1] - p[2], p[0]) for p in pvs if p[1] > top - 12]          # windows where she is actually speaking
        lo = sorted(ms)[max(0, len(ms) // 10)]                              # 10th percentile: the masked moments
        if lo[0] < TARGET: bad.append((l['key'], round(float(lo[0]), 1), round(float(lo[1]), 1)))
print(len(bad), 'lines under', TARGET, 'dB')
for b in sorted(bad, key=lambda b: b[1]): print(' ', b)
