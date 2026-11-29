"""Hook thumbnail for the Groww business explainer: centred sunburst, emerald theme, revenue-mix donut (original art, no logo)."""
from PIL import Image, ImageDraw
from lib import *
import hook as HK
_th = 'emerald'; c = HK.rays_bg(_th, cy=950)
place(c, HK.fit_text('HOW GROWW', 150, HK.title_ink(_th)), 540, 400)
place(c, HK.fit_text('MAKES MONEY', 150, HK.title_ink(_th)), 540, 545)
place(c, HK.band('₹725 CR PROFIT IN 3 MONTHS', 84), 540, 690)
aw, ah = 860, 520
art = Image.new('RGBA', (aw, ah), (0, 0, 0, 0)); d = ImageDraw.Draw(art)
d.rounded_rectangle((0, 0, aw - 1, ah - 1), 30, fill=(253, 251, 246), outline=INK, width=8)
mix = [(44.8, (242, 165, 22)), (17.4, (20, 178, 133)), (16.0, (47, 127, 232)), (8.4, (111, 95, 230)), (6.2, (196, 95, 34)), (7.3, (157, 179, 173))]
box = (40, 40, 480, 480); a0 = -90
for p, col in mix:
    a1 = a0 + 360 * p / 100.1; d.pieslice(box, a0, a1, fill=col, outline=(253, 251, 246), width=6); a0 = a1
d.ellipse((150, 150, 370, 370), fill=(253, 251, 246))
q = text_img('?', 'anton', 150, INK); art.alpha_composite(q, (260 - q.size[0] // 2, 260 - q.size[1] // 2))
for k, (a, b, col) in enumerate((('F&O', '44.8%', (200, 125, 0)), ('Stocks', '17.4%', (11, 138, 102)), ('Loans', '16.0%', (47, 127, 232)))):
    y = 110 + k * 110
    art.alpha_composite(text_img(a, 'osw5', 52, INK), (520, y)); v = text_img(b, 'anton', 60, col); art.alpha_composite(v, (830 - v.size[0], y - 6))
HK.art_glow(c, art, 540, 950, 0.74, -1.5)
place(c, HK.tag('HALF FROM ONE THING', INK, YEL, 72, -4, sub='Q2 FY27 · BUSINESS EXPLAINED'), 540, 1290)
place(c, HK.follow_sticker(size=36), 300, 1530)
HK.finish(c, '../out/groww_thumbnail.jpg'); print(_th)
