"""Sim layer, part 2: exit — patch the twist chunk so Earth (Z6) de-rezzes into the sofa (Z7) through the grid sweep."""
import subprocess, json, numpy as np, os
import simfx as fx
FPS = 24; W, H = 1920, 804; REZ = 1.2
TL = {s['sid']: s for s in json.load(open('timeline.json'))['sections']}
rows = json.load(open('chunk/twist.json')); z7 = [r for r in rows if r['id'] == 'Z7'][0]
t = round((z7['start'] - TL['twist']['a']) * FPS) / FPS
def sh(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def frames(ss, n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', 'chunk/twist.mp4', '-frames:v', str(n), '-vf', 'crop=1920:804:0:138',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))
A = frames(t - 2 / FPS, 1)[0]; n = int(REZ * FPS); B = frames(t, n)
pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-vf', 'pad=1920:1080:0:138:black,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', 'sim/exit_v.mp4'], stdin=subprocess.PIPE)
for i in range(n):
    p = (i + 1) / n; p = p * p * (3 - 2 * p)
    pr.stdin.write(fx.rez(A, B[i], p).tobytes())
pr.stdin.close(); pr.wait()
sh(['-i', 'chunk/twist.mp4', '-i', 'sim/exit_v.mp4', '-filter_complex',
    f"[0:v]trim=0:{t:.4f},setpts=PTS-STARTPTS[a];[0:v]trim=start={t + REZ:.4f},setpts=PTS-STARTPTS[c];"
    f"[1:v]setpts=PTS-STARTPTS[b];[a][b][c]concat=n=3:v=1:a=0,fps={FPS},format=yuv420p[v]",
    '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-c:a', 'copy', '-f', 'mov', 'chunk/twist.tmp'])
os.replace('chunk/twist.tmp', 'chunk/twist.mp4')
json.dump({'exit_t_abs': TL['twist']['a'] + t}, open('sim/exit.json', 'w')); print('exit at', TL['twist']['a'] + t)
