from PIL import Image, ImageDraw
from lib import *
import hook as HK
from PIL import ImageFilter
GN=(22,150,90)
def pose(pid, h):
    im = Image.open(ROOT + f'host/poses_x4/p{pid:02d}.png').convert('RGBA')
    w = int(im.size[0] * h / im.size[1]); im = im.resize((w, h), Image.LANCZOS)
    out = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 255)); sh.putalpha(im.getchannel('A').point(lambda v: v * 80 // 255))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)), (14, 18)); out.alpha_composite(im, (0, 0))
    return out
def card_pro(title, sub, accent, w=900, h=180):
    im = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 12, w + 7, h + 11), 26, fill=(0, 0, 0, 40))
    im = im.filter(ImageFilter.GaussianBlur(6)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=(255, 255, 255), outline=(205, 235, 215), width=2)
    d.rounded_rectangle((0, 0, 14, h - 1), 7, fill=accent)
    im.alpha_composite(text_img(title, 'anton', 64, INK), (44, 24))
    im.alpha_composite(text_img(sub, 'osw5', 36, (110, 100, 110)), (46, h - 64))
    return im
th='green'
c=HK.rays_bg(th, cy=1000)
place(c,HK.band('DIVIDEND WEEK AHEAD · 7–11 DEC',62,INK,YEL,940,-1),540,380)
place(c,HK.fit_text('ONLY 1 BIG STOCK',150,HK.title_ink(th)),540,540)
place(c,HK.fit_text('GOES EX-DIVIDEND',130,YEL),540,700)
place(c,card_pro('6 THAT PAID UP TO 6.06%','Castrol · HCLTech · Hero · GAIL · Union Bank · HZL',GN,860,170),540,900,1,-2)
place(c,pose(2,420),540,1230,1,-2)
place(c,HK.tag('+ THE EX-DATE RULE',INK,YEL,80,-4,sub='INDmoney 12-month payouts, 4 Dec 2026 close'),540,1500)
place(c,HK.follow_sticker(size=44),540,1740)
HK.finish(c,'../out/divwk_1206_thumbnail.jpg')
