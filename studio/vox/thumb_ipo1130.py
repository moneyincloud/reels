from PIL import Image, ImageDraw
from lib import *
import hook as HK
import ipo1130 as M
c = HK.rays_bg('purple')
place(c, HK.fit_text('3 IPOs THIS WEEK', 140, CREAM), 540, 400)
place(c, HK.band('ONE NEEDS 1 CUSTOMER', 96), 540, 570)
aw, ah = 900, 520
art = Image.new('RGBA', (aw, ah), (0, 0, 0, 0)); d = ImageDraw.Draw(art)
d.rounded_rectangle((0, 0, aw - 1, ah - 1), 28, fill=(253, 251, 246), outline=INK, width=8)
for k, (kind, nm, sz, col) in enumerate((('diaper', 'SWARA', '₹800 CR', M.PUR), ('gear', 'MONOMARK', '₹175 CR', M.TEAL), ('tyre', 'MATANGI', '₹125 CR', M.ORG))):
    x = 160 + k * 290
    ic = M.icon(kind).resize((190, 190)); art.alpha_composite(ic, (x - 95, 60))
    t = text_img(nm, 'anton', 52, col); art.alpha_composite(t, (x - t.size[0] // 2, 280))
    t = text_img(sz, 'osw5', 40, INK); art.alpha_composite(t, (x - t.size[0] // 2, 360))
t = text_img('?', 'anton', 160, RED); art.alpha_composite(t, (aw - 90, ah - 230))
HK.art_glow(c, art, 540, 960, 1.0, -1.5)
place(c, HK.tag('WHICH ONE?', INK, YEL, 110, -5, sub='OPEN 1–4 DEC 2026'), 540, 1370)
place(c, HK.pill('PRICE BAND · DATES · BUSINESS', YEL, INK, 52, maxw=900), 540, 1560)
HK.finish(c, '../out/ipo1130_thumbnail.jpg')
