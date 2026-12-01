"""Dialogue rider (Tesh 30 Nov: Isla must be the dominant sound whenever she speaks; big effects land in the gaps).
Inputs: the effects+music stem and the narration stem (any language). The effects stem is split at 120 Hz:
  - below 120 Hz (sub, rumble body) passes untouched: it gives the home-theatre weight and does not mask speech;
  - above 120 Hz it is ridden down wherever she speaks, by exactly as much as needed for her speech band
    (300 Hz-4 kHz) to sit MARGIN dB above everything else, with a 120 ms look-ahead and a 450 ms release, plus a
    baseline dip of BASE dB under every word. Between her lines the effects come back at full force.
Output: the summed mix (float) for loudness normalisation; optional stems for checks."""
import subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, sosfilt
from scipy.ndimage import maximum_filter1d, uniform_filter1d
SR = 48000; MARGIN = 6.0; BASE = 0.0; MAXCUT = 18.0; HOP = 240; HITCUT = None   # v5: Tesh 30 Nov 'lost the impact, Isla over-dominant'            # 5 ms control rate


def rd(f, ch):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True).stdout, np.float32).reshape(-1, ch)


def env_db(x, win):
    p = uniform_filter1d(x.astype(np.float64) ** 2, win)[::HOP]
    return 10 * np.log10(p + 1e-12)


def mix(fx_path, vo_path, out_path, stems=False):
    fx = rd(fx_path, 2); vo = rd(vo_path, 1)[:, 0]; n = min(len(fx), len(vo)); fx = fx[:n]; vo = vo[:n]
    lp = butter(2, 120, 'low', fs=SR, output='sos'); hp = butter(2, 120, 'high', fs=SR, output='sos')   # LR4 via filtfilt
    low = sosfiltfilt(lp, fx, axis=0).astype(np.float32); high = (fx - low).astype(np.float32)
    sb = butter(4, [300, 4000], 'band', fs=SR, output='sos')
    vs = sosfilt(sb, vo); xs = sosfilt(sb, high.mean(1))
    W = int(0.3 * SR)
    pv = env_db(vs, W); px = env_db(xs, W)
    act = pv > (np.percentile(pv[pv > -80], 90) - 25)                           # she is speaking (or within a breath)
    need = np.where(act, np.clip(MARGIN - (pv - px), 0, MAXCUT) + BASE, 0.0)
    k = int(0.12 * SR / HOP)                                                    # look-ahead: start the dip just before the word
    need = maximum_filter1d(need, k * 2 + 1, origin=-k)
    import json, os                                                             # big hits keep their punch: cut at most HITCUT dB
    if HITCUT is not None and os.path.exists('build/hits.json'):
        for t0, t1 in json.load(open('build/hits.json')):
            a, b = int(t0 * SR / HOP), int(t1 * SR / HOP); need[a:b] = np.minimum(need[a:b], HITCUT)
    g = np.zeros_like(need); rel = np.exp(-HOP / (0.45 * SR)); att = np.exp(-HOP / (0.04 * SR))
    for i in range(len(need)):                                                  # fast attack, slow release (in dB)
        prev = g[i - 1] if i else 0.0
        g[i] = need[i] if need[i] > prev else prev * rel + need[i] * (1 - rel)
        if need[i] > prev: g[i] = prev * att + need[i] * (1 - att) if need[i] - prev < 1 else max(need[i], prev)
    gain = 10 ** (-np.repeat(g, HOP)[:n] / 20)
    high *= gain[:, None]
    mixd = low + high + vo[:, None]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', out_path],
                   input=mixd.astype(np.float32).tobytes(), check=True)
    if stems:
        for nm, a in (('build/_stem_fx.wav', low + high), ('build/_stem_vo.wav', np.stack([vo, vo], 1))):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', nm],
                           input=a.astype(np.float32).tobytes(), check=True)
    print('rider: mean cut while speaking %.1f dB, max %.1f dB' % (float(g[act].mean()) if act.any() else 0, float(g.max())))
