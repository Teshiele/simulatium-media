"""Remove the persistent high-frequency tonal lines (whine / ringing) that the generated music and effects carry
(Tesh 30 Nov: 'high frequency sound ringing in the ears'). The lines sit on fixed grids (music: multiples of ~172 Hz,
effects: multiples of ~200 Hz: generator frame-rate artefacts), so notching a few is whack-a-mole. Instead: STFT, find
bins above 1.5 kHz whose level stands persistently above their spectral neighbourhood, and clamp those bins back to the
neighbourhood level in every frame; then a gentle top-end roll-off. Writes clean/<same path>.wav (48 kHz stereo).
build3.py and sd3.py load clean/<path>.wav when it exists."""
import glob, os, subprocess, sys, numpy as np
from scipy.ndimage import median_filter, uniform_filter1d
from scipy.signal import stft, istft
SR = 48000; NF = 16384; HOP = 4096


def dec(fn):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True).stdout, np.float32).reshape(-1, 2)


def clean_ch(x):
    f, t, Z = stft(x, SR, nperseg=NF, noverlap=NF - HOP)
    M = np.abs(Z) + 1e-9; L = 20 * np.log10(M)
    nb = median_filter(L, size=(81, 1))                      # spectral neighbourhood (about ±120 Hz) per frame
    ex = L - nb
    pers = (ex > 8).mean(1)                                   # how often each bin sticks out
    line = (pers > 0.25) & (f > 1500)
    line = np.convolve(line.astype(float), np.ones(5), "same") > 0     # include two bins either side of a line
    g = np.ones_like(M)
    cut = np.clip(ex - 2, 0, None)                             # pull the bin down to ~2 dB above its neighbourhood
    g[line] = 10 ** (-cut[line] / 20)
    g = uniform_filter1d(g, 3, axis=1)                         # no zipper noise
    _, y = istft(Z * g, SR, nperseg=NF, noverlap=NF - HOP)
    return y[:len(x)], int(line.sum())


def clean_path(fn):
    return 'clean/' + os.path.splitext(fn)[0] + '.wav'


def run(files):
    for fn in files:
        out = clean_path(fn)
        if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(fn): continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        x = dec(fn); y = np.zeros_like(x); nl = 0
        for c in range(2):
            yc, k = clean_ch(x[:, c].astype(np.float64)); y[:len(yc), c] = yc[:len(y)]; nl += k
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                        '-af', 'lowpass=f=13000:p=2,highshelf=f=7000:g=-2', '-c:a', 'pcm_f32le', out],
                       input=y.astype(np.float32).tobytes(), check=True)
        print(fn, 'line bins', nl // 2, flush=True)


if __name__ == '__main__':
    run(sys.argv[1:] or sorted(glob.glob('mus/m*.mp3') + glob.glob('sfx/*.mp3') + glob.glob('sfx/sd/*.mp3')))
