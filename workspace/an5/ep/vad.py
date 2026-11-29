import numpy as np
SR = 44100
def env(x, hop=0.01, win=0.03):
    h, w = int(hop*SR), int(win*SR)
    n = max(1, (len(x)-w)//h)
    return np.array([np.sqrt((x[i*h:i*h+w]**2).mean()+1e-12) for i in range(n)]), hop
def gaps(x, thr_db=-42, min_gap=0.14):
    e, hop = env(x); db = 20*np.log10(e)
    ref = np.percentile(db, 95); sp = db > max(thr_db, ref-38)
    out = []; i = 0; n = len(sp)
    while i < n:
        if not sp[i]:
            j = i
            while j < n and not sp[j]: j += 1
            if (j-i)*hop >= min_gap: out.append((i*hop, j*hop))
            i = j
        else: i += 1
    return out
