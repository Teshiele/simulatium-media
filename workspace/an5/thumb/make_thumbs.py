import sys; sys.path.insert(0, '/home/claude/an5/ep')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import simfx
FONT = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
def text(im, s, xy, size, fill=(255, 210, 63)):
    f = ImageFont.truetype(FONT, size)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text(xy, s, font=f, fill=(0, 0, 0, 200), stroke_width=size // 9, stroke_fill=(0, 0, 0, 200))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(size / 10)))
    d = ImageDraw.Draw(im); d.text(xy, s, font=f, fill=fill, stroke_width=size // 16, stroke_fill=(15, 18, 30))
def put_sigil(im, cx, cy, s, sq=1.0):
    g = simfx.sigil(s).resize((s, int(s * sq)))
    im.alpha_composite(g, (int(cx - s / 2), int(cy - s * sq / 2)))
def base(f):
    return Image.open(f).convert('RGBA').resize((1280, 714)).crop((0, 0, 1280, 714)).resize((1280, 720))
# T1: lion eyes behind the hero
a = base('n1.jpg'); k = 1280 / 1376
put_sigil(a, 813 * k, 548 * k, 34, 1.0)
text(a, '−20,000', (60, 50), 150); a.convert('RGB').save('Ep1_thumb_A_lion.jpg', quality=92)
# T2: close-up, mammoth in his eyes; real sigil on the watch display
b = base('n2.jpg')
dc = Image.new('RGBA', b.size, (0, 0, 0, 0)); ImageDraw.Draw(dc).ellipse((1165 * k - 62, 630 * k - 44, 1165 * k + 62, 630 * k + 44), fill=(8, 30, 40, 235))
b.alpha_composite(dc.filter(ImageFilter.GaussianBlur(4)))
put_sigil(b, 1165 * k, 630 * k, 104, 0.72)
text(b, '−20,000', (50, 60), 150); b.convert('RGB').save('Ep1_thumb_B_eyes.jpg', quality=92)
# T3: tiny hero vs giant mammoth
c = base('n3.jpg')
text(c, '−20,000', (40, 36), 112); c.convert('RGB').save('Ep1_thumb_C_mammoth.jpg', quality=92)
