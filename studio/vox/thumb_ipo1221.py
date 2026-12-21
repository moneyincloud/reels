import os; os.environ.setdefault('LDIR', 'ipo1221')
from PIL import Image, ImageDraw
from lib import *
import hook as HK
import ipo1221 as M
c = HK.rays_bg('purple')
place(c, HK.fit_text('1 BUYER = 97%', 150, CREAM), 540, 400)
place(c, HK.band("OF THIS IPO'S REVENUE?!", 96), 540, 570)
aw, ah = 900, 520
art = Image.new('RGBA', (aw, ah), (0, 0, 0, 0)); d = ImageDraw.Draw(art)
d.rounded_rectangle((0, 0, aw - 1, ah - 1), 28, fill=(253, 251, 246), outline=INK, width=8)
for k, (kind, nm, sz, col) in enumerate((('drone', 'SAGAR', '₹3,409 CR', M.NAVY), ('flask', 'SUPREET', '₹400 CR', M.TEAL), ('crane', 'KRISHNA', '₹134.6 CR', M.ORG))):
    x = 160 + k * 290
    ic = M.icon4(kind).resize((190, 190)); art.alpha_composite(ic, (x - 95, 60))
    t = text_img(nm, 'anton', 52, col); art.alpha_composite(t, (x - t.size[0] // 2, 280))
    t = text_img(sz, 'osw5', 40, INK); art.alpha_composite(t, (x - t.size[0] // 2, 360))
HK.art_glow(c, art, 540, 960, 1.0, -1.5)
place(c, HK.tag('3 IPOs THIS WEEK', INK, YEL, 96, -5, sub='OPENING 22–24 DEC 2026'), 540, 1370)
place(c, HK.pill('BAND · LOT · DATES · RHP CHECK', YEL, INK, 52, maxw=900), 540, 1560)
HK.finish(c, '../out/ipo1221_thumbnail.jpg')
