"""Cold open v2: per-cut transitions (xfade), overlapping level-matched ambience (no jumps at cuts),
VO-ducked FX + music buses, watch digits composited on the watch display, title + name sting."""
import subprocess, json, numpy as np
FPS = 24
G = ("scale=1920:-2:flags=lanczos,crop=1920:804,eq=contrast=1.06:saturation=1.08:gamma=0.98,"
     "colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.02,vignette=PI/5,noise=alls=5:allf=t")
PAD = "pad=1920:1080:0:138:black,format=yuv420p"
# id, clip, src_in, dur, transition INTO this segment (type, dur), ambience gain (None=auto)
S = [
 ('blk0', None,  0,   2.5, None),
 ('sofa', 'v02', 0.3, 7.0, ('fade', 1.0)),
 ('close','v03', 1.4, 4.8, ('dissolve', 0.6)),
 ('eye',  'v04', 0.8, 4.6, ('cut', 0)),
 ('drone','v05', 0.0, 7.0, ('dissolve', 0.6)),
 ('feet', 'v06', 0.5, 4.0, ('dissolve', 0.6)),
 ('watch','v13', 0.3, 4.5, ('dissolve', 0.5)),
 ('turn', 'v07', 0.3, 5.0, ('cut', 0)),
 ('herd', 'v08', 0.0, 8.0, ('cut', 0)),
 ('meye', 'v09', 1.5, 4.0, ('dissolve', 0.4)),
 ('gulp', 'v10', 1.5, 4.5, ('dissolve', 0.4)),
 ('wide', 'v11', 0.0, 8.0, ('dissolve', 0.8)),
 ('title','v12', 0.0, 7.0, ('fadeblack', 0.8)),
 ('sting',None,  0,   3.4, ('fadeblack', 0.8)),
 ('blk1', None,  0,   0.6, ('cut', 0)),
]
# start times
st = {}; t = 0
for i, (k, c, a, d, tr) in enumerate(S):
    ov = max(tr[1], 1 / FPS) if tr else 0
    t = t - ov if i else 0
    st[k] = t; t += d
TOTAL = round(t, 3); print('total', TOTAL, {k: round(v, 2) for k, v in st.items()})
json.dump({'starts': st, 'total': TOTAL}, open('tl.json', 'w'))

def run(args): subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)

# watch digits: centroid track (source px) -> output px after scale 0.5714 and crop offset
trk = [(0, 2052, 869), (0.5, 2054, 871), (1, 2030, 846), (2, 1985, 845), (3, 1969, 869), (4, 1967, 883), (5, 1960, 874), (6.2, 1954, 863)]
def pw(i, src_in):
    expr = str(trk[-1][i])
    for (t0, *p0), (t1, *p1) in reversed(list(zip(trk, trk[1:]))):
        v0, v1 = p0[i - 1], p1[i - 1]
        expr = f"if(lt(t+{src_in},{t1}),{v0}+({v1}-{v0})*(t+{src_in}-{t0})/({t1}-{t0}),{expr})"
    return expr
sx = 1920 / 3360; sy_off = (round(1440 * sx) - 804) / 2
for i, (k, c, a, d, tr) in enumerate(S):
    o = f'seg/{i:02d}.mp4'
    if c is None:
        if k == 'sting':
            run(['-f', 'lavfi', '-i', f'color=black:s=1920x1080:r={FPS}:d={d}', '-loop', '1', '-framerate', str(FPS), '-i', 'wordmark.png', '-filter_complex',
                 f"[1:v]format=rgba,fade=t=in:st=0.5:d=1.2:alpha=1,fade=t=out:st={d-0.7}:d=0.7:alpha=1,trim=duration={d}[w];[0:v][w]overlay=0:0:shortest=1,format=yuv420p",
                 '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-r', str(FPS), o])
        else:
            run(['-f', 'lavfi', '-i', f'color=black:s=1920x1080:r={FPS}:d={d}', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o])
        continue
    sp = 1.0 if c != 'v12' else 0.94
    srcd = d * sp
    base = f"[0:v]trim=start={a}:duration={srcd},setpts=(PTS-STARTPTS)/{sp},fps={FPS},{G},trim=duration={d}"
    if k == 'watch':
        X = f"({pw(1, a)})*{sx}"; Y = f"({pw(2, a)})*{sx}-{sy_off}"
        txt = "00\\:%{eif\\:floor(max(0\\,t-1.0))\\:d\\:2}"
        fc = (base + f",drawtext=fontfile=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf:text='{txt}':fontsize=78:fontcolor=0x0b2a38:"
              f"x='{X}-text_w/2':y='{Y}-text_h/2':alpha='if(lt(t,1.0),0,if(lt(t,1.4),(t-1.0)/0.4,1))'," + PAD)
        run(['-i', f'clips/{c}.mp4', '-filter_complex', fc, '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', o])
    elif k == 'title':
        run(['-i', f'clips/{c}.mp4', '-loop', '1', '-framerate', str(FPS), '-i', 'title.png', '-filter_complex',
             base + ',' + PAD + "[bg];[1:v]format=rgba,fade=t=in:st=2.0:d=1.6:alpha=1,trim=duration=" + str(d) + "[ti];[bg][ti]overlay=0:0:shortest=1,format=yuv420p",
             '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', o])
    else:
        run(['-i', f'clips/{c}.mp4', '-filter_complex', base + ',' + PAD, '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', o])

# xfade chain
ins = []; [ins.extend(['-i', f'seg/{i:02d}.mp4']) for i in range(len(S))]
fc = []; prev = '[0:v]'; acc = S[0][3]
for i in range(1, len(S)):
    k, c, a, d, (typ, dur) = S[i]
    dur = max(dur, 1 / FPS); typ = 'fade' if typ == 'cut' else typ
    off = acc - dur
    out = f'[x{i}]'
    fc.append(f"{prev}[{i}:v]xfade=transition={typ}:duration={dur:.3f}:offset={off:.3f}{out}")
    prev = out; acc = off + d
run([*ins, '-filter_complex', ';'.join(fc), '-map', prev, '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', 'video.mp4'])
print('video done', acc)
