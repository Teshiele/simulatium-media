"""Local graphic clips: Y8 score cards (icons + numbers, language-neutral) and ES end screen. Output 1920x804 @24 into clips/."""
import subprocess, json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FPS = 24; W, H = 1920, 804
FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
def frame_of(clip, t):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f'clips/{clip}.mp4', '-frames:v', '1',
                    '-vf', 'scale=1920:-2,crop=1920:804', '/tmp/bg.png'], check=True)
    return Image.open('/tmp/bg.png').convert('RGB')

def icon(kind, s):
    im = Image.new('L', (s, s), 0); d = ImageDraw.Draw(im); c = s / 2; w = max(3, s // 16)
    if kind == 'snow':
        for k in range(6):
            a = k * np.pi / 3; x, y = c + 0.44 * s * np.cos(a), c + 0.44 * s * np.sin(a)
            d.line((c, c, x, y), fill=255, width=w)
            for f in (0.6,):
                bx, by = c + f * 0.44 * s * np.cos(a), c + f * 0.44 * s * np.sin(a)
                for da in (0.6, -0.6):
                    d.line((bx, by, bx + 0.14 * s * np.cos(a + da), by + 0.14 * s * np.sin(a + da)), fill=255, width=w)
    elif kind == 'moon':
        d.ellipse((s * .12, s * .12, s * .88, s * .88), fill=255); d.ellipse((s * .32, s * .04, s * 1.02, s * .74), fill=0)
    elif kind == 'sun':
        r = s * .2; d.ellipse((c - r, c - r, c + r, c + r), fill=255)
        for k in range(8):
            a = k * np.pi / 4; d.line((c + s * .3 * np.cos(a), c + s * .3 * np.sin(a), c + s * .45 * np.cos(a), c + s * .45 * np.sin(a)), fill=255, width=w)
    return im

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3

def y8(dur, reveals):
    bg = frame_of('M7', 2.0).filter(ImageFilter.GaussianBlur(14))
    bg = Image.blend(bg, Image.new('RGB', (W, H), (8, 12, 20)), 0.55)
    cards = [('snow', '3 h'), ('moon', '1–2'), ('sun', '21,900')]
    f = ImageFont.truetype(FONT, 86); cw = 480; gap = 90; x0 = (W - 3 * cw - 2 * gap) // 2
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', 'clips/Y8.mp4'], stdin=subprocess.PIPE)
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS; z = 1 + 0.03 * t / dur
        b = bg.resize((int(W * z), int(H * z))).crop((int(W * (z - 1) / 2), int(H * (z - 1) / 2), int(W * (z - 1) / 2) + W, int(H * (z - 1) / 2) + H))
        im = b.convert('RGBA'); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k, ((kind, txt), tr) in enumerate(zip(cards, reveals)):
            a = ease((t - tr) / 0.6)
            if a <= 0: continue
            x = x0 + k * (cw + gap); y = 210 + int(30 * (1 - a)); al = int(255 * a)
            hl = (255, 196, 90) if k == 2 and t > reveals[2] + 0.8 else (235, 242, 250)
            d.rounded_rectangle((x, y, x + cw, y + 380), 28, fill=(255, 255, 255, int(22 * a)), outline=(*hl, int(120 * a)), width=3)
            ic = icon(kind, 150); col = Image.new('RGBA', ic.size, (*hl, 0)); col.putalpha(ic.point(lambda v: v * al // 255))
            lay.alpha_composite(col, (x + (cw - 150) // 2, y + 50))
            tw = d.textlength(txt, font=f); d.text((x + (cw - tw) / 2, y + 230), txt, font=f, fill=(*hl, al))
        im.alpha_composite(lay); p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); p.wait()

def es(dur):
    bg = frame_of('Z6', 3.0).filter(ImageFilter.GaussianBlur(6))
    bg = Image.blend(bg, Image.new('RGB', (W, H), (4, 6, 12)), 0.45)
    wm = Image.open('/home/claude/an5/co2/wordmark.png').convert('RGBA')
    bb = wm.getbbox(); wm = wm.crop(bb); sc = 560 / wm.width; wm = wm.resize((560, int(wm.height * sc)))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', 'clips/ES.mp4'], stdin=subprocess.PIPE)
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS; z = 1.06 - 0.06 * t / dur
        b = bg.resize((int(W * z), int(H * z))).crop((int(W * (z - 1) / 2), int(H * (z - 1) / 2), int(W * (z - 1) / 2) + W, int(H * (z - 1) / 2) + H))
        im = b.convert('RGBA'); a = ease((t - 1.0) / 1.2)
        if a > 0:
            w2 = wm.copy(); w2.putalpha(w2.getchannel('A').point(lambda v: int(v * a))); im.alpha_composite(w2, ((W - wm.width) // 2, 40))
            d = ImageDraw.Draw(im)
            # guides where YouTube end-screen video tiles sit (left / right), subtle
            for x in (210, 1110):
                d.rounded_rectangle((x, 250, x + 600, 250 + 338), 18, outline=(255, 255, 255, int(70 * a)), width=2)
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    if sys.argv[1] == 'es': es(float(sys.argv[2]))
    else: y8(float(sys.argv[2]), [float(x) for x in sys.argv[3:6]])
