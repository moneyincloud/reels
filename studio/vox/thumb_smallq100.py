from PIL import Image, ImageDraw
from lib import *
import hook as HK, smallq100 as M
c = HK.rays_bg('teal')
place(c, HK.fit_text('20 SMALL CAPS', 215, HK.title_ink('teal'), 930), 540, 425)
place(c, HK.band('WHICH 5 ARE ON 2 LISTS?', 112, maxw=850), 540, 625)
aw, ah = 900, 600; art = Image.new('RGBA', (aw, ah), (0, 0, 0, 0)); d = ImageDraw.Draw(art)
d.rounded_rectangle((0, 0, aw - 1, ah - 1), 28, fill=(253, 251, 246), outline=INK, width=8)
def mid(s, size, col, x, y):
    t = text_img(s, 'anton', size, col); art.alpha_composite(t, (int(x - t.size[0] / 2), int(y - t.size[1] / 2)))
mid('20', 220, GRN, 235, 140); mid('20', 220, RED, 665, 140); mid('GOING IN', 62, INK, 235, 290); mid('GOING OUT', 62, INK, 665, 290)
d.line((450, 40, 450, 315), fill=INK, width=6)
for k in range(5):
    q = M.qcard(k); q = q.resize((int(q.size[0] * .92), int(q.size[1] * .92)), Image.LANCZOS); art.alpha_composite(q, (int(106 + k * 172 - q.size[0] / 2), int(460 - q.size[1] / 2)))
HK.art_glow(c, art, 540, 1025, 1.0, -1.2)
place(c, HK.follow_sticker(size=48, rot=-2), 295, 1475)
place(c, HK.tag('31 DEC', RED, CREAM, 92, 3, sub='IN FROM'), 795, 1470)
HK.finish(c, '../out/smallq100_thumbnail.jpg')
