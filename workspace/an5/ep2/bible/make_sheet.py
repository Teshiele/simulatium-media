"""Ep 2 continuity bible review sheets: every locked master, labelled by chapter."""
from PIL import Image, ImageDraw, ImageFont
import os
B = '/home/claude/an5/ep2/'
F = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf', 22)
FB = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf', 34)
SHEETS = {
 'Ep2_bible_1_home_and_hero.jpg': ('Home, the hero and family', [
   ('Living room, frozen (master)', 'bible/LR1.jpg'), ('Hero, day 1', '/home/claude/an5/char/Hero_Character_Sheet_v2.jpg'),
   ('Hero, day 40', 'bible/10275088.jpg'), ('Hero, year 1', 'bible/10274688.jpg'),
   ('Hero, year 10', 'masters/older.jpg'), ('Twin', 'masters/twin.jpg'), ('The stranger', 'masters/stranger_human2.jpg'),
   ('Shop-window reflection (the cost)', 'bible/10274713.jpg')]),
 'Ep2_bible_2_night_city.jpg': ('His city: a frozen rainy night, 11 pm', [
   ('Rain street, with the stranger', 'kf/N2h.jpg'), ('High street', 'bible/10274638.jpg'), ('Motorway', 'bible/10275316.jpg'),
   ('Museum', 'kf/O1i.jpg'), ('24-hour store', 'bible/10275312.jpg'), ('Park bench', 'bible/10274666.jpg'),
   ('Eight billion statues', 'bible/10275317.jpg'), ('1950s isolation experiment', 'bible/10274687.jpg')]),
 'Ep2_bible_3_world_and_science.jpg': ('Same instant elsewhere, the far side, and the science', [
   ('Earth at night', 'proof/kf/10271342.jpg'), ('Hummingbird', 'masters/hummingbird.jpg'), ('Frozen wave', 'masters/wave3.jpg'),
   ('Sunlight frozen in space', 'bible/10274693.jpg'), ('Lightning over the city', 'masters/lightning.jpg'), ('Airliner', 'kf/N11.jpg'),
   ('Fountain at sunset (day 40)', 'kf/Y2h.jpg'), ('Staircase (year 1)', 'masters/stairs.jpg'),
   ('Desert road', 'kf/Y6.jpg'), ('Mountain pass', 'kf/Y7.jpg'), ('GPS satellite', 'kf/X2.jpg'), ('Space station', 'kf/X4.jpg'), ('Atomic clocks 33 cm apart', 'bible/10275928.jpg')]),
}
for name, (title, items) in SHEETS.items():
    cols = 4; tw, th = 560, 240; rows = (len(items) + cols - 1) // cols
    S = Image.new('RGB', (cols * tw + 40, rows * (th + 44) + 90), (14, 16, 20)); d = ImageDraw.Draw(S)
    d.text((20, 24), title, font=FB, fill=(235, 240, 245))
    for k, (lab, f) in enumerate(items):
        x, y = 20 + (k % cols) * tw, 90 + (k // cols) * (th + 44)
        p = f if f.startswith('/') else B + f
        if os.path.exists(p):
            im = Image.open(p).convert('RGB'); r = min((tw - 12) / im.width, th / im.height)
            im = im.resize((int(im.width * r), int(im.height * r))); S.paste(im, (x + (tw - 12 - im.width) // 2, y))
        else:
            d.rectangle((x, y, x + tw - 12, y + th), outline=(90, 90, 90)); d.text((x + 10, y + 10), 'coming', font=F, fill=(150, 150, 150))
        d.text((x, y + th + 8), lab, font=F, fill=(200, 210, 220))
    S.save(B + 'bible/' + name, quality=88); print(name)
