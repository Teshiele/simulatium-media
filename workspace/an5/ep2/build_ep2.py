"""Ep 2 body build (review resolution): per-shot graded segments, per-section xfade chunks, clip ambience bed.
Shots come from shots.py in order; sections are fitted to timeline.json. Short sections are filled by slowing
K/G/H shots (camera moves and graphics) first, never the acting (V) shots unless unavoidable.
Usage: python3 build_ep2.py [--res 1280x720] sec1 sec2 ... | all"""
import subprocess, json, sys, os
import shots as SH
FPS = 24
RES = '1280x720'
if '--res' in sys.argv: i = sys.argv.index('--res'); RES = sys.argv[i + 1]; del sys.argv[i:i + 2]
W, H = map(int, RES.split('x'))
G = ("eq=contrast=1.05:saturation=1.06:gamma=0.99,colorbalance=rs=-0.015:bs=0.025:rh=0.025:bh=-0.015,"
     "vignette=PI/5.5,noise=alls=4:allf=t")
TL = {s['sid']: s for s in json.load(open('timeline.json'))['sections']}
TD = {'d': 0.5, 'D': 0.9, 'c': 1 / FPS}
ROWS = [v for v in vars(SH).values() if isinstance(v, list) and v and isinstance(v[0], tuple)][0]
DROPPED = {'N10', 'Y12'}
IN = {'D9': 0.0, 'O10': 0.0}
os.makedirs('seg', exist_ok=True); os.makedirs('chunk', exist_ok=True)

def sh(a): subprocess.run(a, check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def has_audio(p): return 'audio' in subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout

def edl(sid):
    out = [dict(id='WG', kind='G', path='clips/WG.mp4', a=0.0, tr='c')] if sid == 'welcome' else []
    for t in ROWS:
        if t[0] != sid or t[1] in DROPPED: continue
        kind = 'K' if t[1] in ('C4', 'O3', 'Y14', 'T5', 'O2', 'Y11', 'Y1') else t[2]
        tr = 'd' if kind in 'KGH' else 'c'
        out.append(dict(id=t[1], kind=kind, path=f'clips/{t[1]}.mp4', a=IN.get(t[1], 0.15), tr=tr))
    return out

def plan(sid):
    rows = edl(sid); T = TL[sid]['dur']
    for r in rows: r['u'] = dur(r['path']) - r['a'] - 0.12; r['speed'] = 1.0
    rows[0]['tr'] = 'c'
    need = T + sum(TD[r['tr']] for r in rows[1:]); have = sum(r['u'] for r in rows)
    if have >= need:   # trim the longest shots first
        d = [r['u'] for r in rows]; excess = have - need
        for _ in range(400):
            if excess < 1e-4: break
            mx = max(d); idx = [i for i, x in enumerate(d) if x > mx - 0.25]
            take = min(excess / len(idx), 0.25)
            for i in idx: d[i] -= take
            excess = sum(d) - need
        for r, x in zip(rows, d): r['d'] = x
    else:              # slow the scenery/graphics first (cap 3x), then everything
        flex = [r for r in rows if r['kind'] in 'KGH']; short = need - have
        fu = sum(r['u'] for r in flex)
        k = min(3.0, 1 + short / fu) if fu else 1.0
        for r in flex: r['speed'] = k
        rest = need - sum(r['u'] * r['speed'] for r in rows)
        if rest > 1e-3:
            k2 = need / sum(r['u'] * r['speed'] for r in rows)
            for r in rows: r['speed'] *= k2
            print(f'  {sid}: acting shots also slowed x{k2:.2f}')
        for r in rows: r['d'] = r['u'] * r['speed']
    t = TL[sid]['a']
    for i, r in enumerate(rows):
        if i: t -= TD[r['tr']]
        r['start'] = t; t += r['d']
    return rows

def render_seg(sid, i, r):
    o = f'seg/{sid}_{i:02d}.mp4'; tmp = o + '.tmp.mov'
    sp = r['speed']; srclen = r['d'] / sp + 0.2; DL = r['d'] + 0.15
    vf = f"setpts={sp:.4f}*PTS,fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,{G},tpad=stop_mode=clone:stop_duration=0.4"
    if has_audio(r['path']):
        mv = subprocess.run(['ffmpeg', '-ss', f"{r['a']:.3f}", '-t', f'{srclen:.3f}', '-i', r['path'], '-af', 'volumedetect', '-vn', '-f', 'null', '-'],
                            capture_output=True, text=True).stderr
        try: mean = float(mv.split('mean_volume:')[1].split('dB')[0])
        except Exception: mean = -30
        gain = max(-20, min(12, -30 - mean))
        af = (f"atempo={max(0.5, 1/sp):.4f}," if sp != 1.0 else "") + f"volume={gain:.1f}dB,aresample=48000,aformat=channel_layouts=stereo,apad"
        ain = ['-ss', f"{r['a']:.3f}", '-t', f'{srclen:.3f}', '-i', r['path']]; amap = ['-map', '1:a', '-af', af]
    else:
        ain = ['-f', 'lavfi', '-t', f"{DL + 1:.3f}", '-i', 'anullsrc=r=48000:cl=stereo']; amap = ['-map', '1:a']
    sh(['ffmpeg', '-v', 'error', '-y', '-ss', f"{r['a']:.3f}", '-t', f'{srclen:.3f}', '-i', r['path'], *ain, '-map', '0:v', *amap,
        '-vf', vf, '-t', f"{DL:.3f}", '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
        '-c:a', 'pcm_s16le', '-f', 'mov', tmp]); os.replace(tmp, o)
    return o

def build_section(sid):
    rows = plan(sid); segs = [render_seg(sid, i, r) for i, r in enumerate(rows)]
    T = TL[sid]['dur']; o = f'chunk/{sid}.mp4'
    ins = sum([['-i', s] for s in segs], []); fv, fa = [], []
    vprev, acc = '0:v', rows[0]['d']
    for i in range(1, len(rows)):
        tr = rows[i]['tr']; td = TD[tr]; off = acc - td
        typ = {'d': 'dissolve', 'D': 'dissolve', 'c': 'fade'}[tr]
        fv.append(f"[{vprev}][{i}:v]xfade=transition={typ}:duration={td:.4f}:offset={off:.4f}[v{i}]")
        vprev = f'v{i}'; acc = off + rows[i]['d']
    t0 = TL[sid]['a']
    for i, r in enumerate(rows):
        nxt = TD[rows[i + 1]['tr']] if i + 1 < len(rows) else 0
        L = r['d'] + max(nxt, 0.2); fi = max(TD[r['tr']], 0.2) if i else 0.01
        dl = int(round((r['start'] - t0) * 1000))
        fa.append(f"[{i}:a]atrim=duration={L:.4f},afade=in:d={fi:.3f},afade=out:st={L-max(nxt,0.2):.4f}:d={max(nxt,0.2):.3f},adelay={dl}|{dl}[s{i}]")
    fa.append(''.join(f'[s{i}]' for i in range(len(rows))) + f"amix=inputs={len(rows)}:normalize=0[am]")
    fv.append(f"[{vprev}]trim=duration={T:.4f},setpts=PTS-STARTPTS,fade=in:st=0:d=0.2,fade=out:st={T-0.2:.4f}:d=0.2,format=yuv420p[vo]")
    fa.append(f"[am]apad,atrim=duration={T:.4f},afade=in:d=0.3,afade=out:st={T-0.3:.4f}:d=0.3[ao]")
    sh(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fv + fa), '-map', '[vo]', '-map', '[ao]',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-r', str(FPS), '-c:a', 'pcm_s16le', '-f', 'mov', o + '.tmp']); os.replace(o + '.tmp', o)
    json.dump([{k: v for k, v in r.items()} for r in rows], open(f'chunk/{sid}.json', 'w'), indent=0)
    for s in segs: os.remove(s)
    print(sid, 'chunk', round(dur(o), 2), 'target', round(T, 2), ' '.join(f"{r['id']}{'x%.2f' % r['speed'] if r['speed'] != 1 else ''}" for r in rows), flush=True)

if __name__ == '__main__':
    secs = list(TL) if sys.argv[1:] == ['all'] else sys.argv[1:]
    for s in secs: build_section(s)
