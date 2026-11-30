import sys, subprocess, os, re
sid, xmax = sys.argv[1], float(sys.argv[2])
src = open('build3.py').read(); T = dict(re.findall(r"'(\w+)': \(([\d.]+, [\d.]+)\)", src[src.index('TRIM = {'):src.index('}', src.index('TRIM = {'))]))
c = f'build/clips/{sid}.mp4'; o = f'build/ext/{sid}_orig.mp4'
if not os.path.exists(o): os.replace(c, o)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', o], capture_output=True, text=True).stdout)
tin, tout = map(float, T[sid].split(', ')) if sid in T else (0.0, dur - 0.08)
x = f'build/ext/{sid}_x.mp4'
fc = (f'[0:v]trim={tin}:{tout},setpts=PTS-STARTPTS,fps=24,scale=1920:1080,setsar=1[a];'
      f'[1:v]trim=0.042:{xmax},setpts=PTS-STARTPTS,fps=24,scale=1920:1080,setsar=1[b];[a][b]concat=n=2:v=1[v]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o, '-i', x, '-filter_complex', fc, '-map', '[v]', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', c], check=True)
print(sid, tin, tout, '+', xmax)
