from PIL import Image, ImageDraw
from lib import *
import hook as HK, sc250 as M
c = HK.rays_bg('maroon')
place(c, HK.fit_text('TATA ELXSI', 260, HK.title_ink('maroon'), 930), 540, 425)
place(c, HK.band('NOW IN SMALL CAP INDEX?', 112, maxw=850), 540, 650)
aw, ah = 900, 600; art = Image.new('RGBA', (aw, ah), (0, 0, 0, 0)); d = ImageDraw.Draw(art); d.rounded_rectangle((0, 0, aw - 1, ah - 1), 28, fill=(253, 251, 246), outline=INK, width=8)
def mid(im, x, y): art.alpha_composite(im, (int(x - im.size[0] / 2), int(y - im.size[1] / 2)))
def tag(s, col, y): 
    im = M.tile(s, col, 800, 150, 92, CREAM); mid(im, 450, y)
tag('NIFTY MIDCAP 150', M.NAVY, 115); tag('NIFTY SMALLCAP 250', M.MAR, 485)
marker_line(art, [(100, 215), (100, 375)], 1, RED, 24, True, 70); marker_line(art, [(800, 375), (800, 215)], 1, GRN, 24, True, 70)
mid(text_img('8 DOWN', 'anton', 100, RED), 290, 295); mid(text_img('? UP', 'anton', 100, GRN), 665, 295)
HK.art_glow(c, art, 540, 1045, 1.0, -1.2)
place(c, HK.follow_sticker(size=48, rot=-2), 295, 1500); place(c, HK.tag('33 IN, 33 OUT', RED, CREAM, 72, 3, sub='SMALLCAP 250'), 785, 1505)
HK.finish(c, '../out/sc250_thumbnail.jpg')
i = Image.open('../out/sc250_thumbnail.jpg'); s = Image.new('RGB', (1100, 960)); s.paste(i.resize((540, 960)), (0, 0)); s.paste(i.crop((0, 240, 1080, 1680)).resize((540, 720)), (560, 0)); s.save('../frames/th.jpg')
