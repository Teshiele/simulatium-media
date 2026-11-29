"""One processing chain for every narration line (cold open, welcome, body): per-take level match to -13 LUFS,
70 Hz high-pass, the same gentle compressor. Run after gen_vo.py."""
import json, subprocess, re
L = json.load(open('vo2/lines.json'))
lufs = {}
for t in sorted(set(l['take'] for l in L)):
    o = subprocess.run(['ffmpeg', '-v', 'info', '-f', 's16le', '-ar', '44100', '-ac', '1', '-i', f'vo2/takes/{t}.pcm', '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    lufs[t] = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
for l in L:
    g = -13.0 - lufs[l['take']]
    tmp = l['out'] + '.tmp.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', l['out'], '-af',
                    f'volume={g:.2f}dB,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=1',
                    '-c:a', 'pcm_s16le', tmp], check=True)
    subprocess.run(['mv', tmp, l['out']], check=True)
print(lufs)
