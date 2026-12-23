from PIL import Image, ImageDraw
from lib import *
import hook as HK, niftynew as M
c = HK.rays_bg('blue')
place(c, HK.fit_text('NEW IN NIFTY 50', 215, HK.title_ink('blue'), 930), 540, 425)
place(c, HK.band("IT'S NSE'S OWN RIVAL", 116, maxw=850), 540, 625)
aw, ah = 900, 600; art = Image.new('RGBA', (aw, ah), (0, 0, 0, 0)); d = ImageDraw.Draw(art); d.rounded_rectangle((0, 0, aw - 1, ah - 1), 28, fill=(253, 251, 246), outline=INK, width=8)
def mid(im, x, y): art.alpha_composite(im, (int(x - im.size[0] / 2), int(y - im.size[1] / 2)))
mid(M.tile('BSE', M.BLU, 390, 260, 210, YEL), 235, 180); mid(M.tile('WIPRO', (90, 84, 78), 390, 260, 150), 665, 180)
mid(text_img('IN', 'anton', 150, GRN), 235, 410); mid(text_img('OUT', 'anton', 150, RED), 665, 410); mid(text_img('ONE OF THEM ROSE 35%. THE OTHER?', 'osw', 46, INK), 450, 530)
HK.art_glow(c, art, 540, 1025, 1.0, -1.2)
place(c, HK.follow_sticker(size=48, rot=-2), 295, 1480); place(c, HK.tag('UP OR DOWN?', RED, CREAM, 72, 3, sub='WIPRO WENT'), 780, 1495)
HK.finish(c, '../out/niftynew_thumbnail.jpg')
i = Image.open('../out/niftynew_thumbnail.jpg'); s = Image.new('RGB', (1100, 960)); s.paste(i.resize((540, 960)), (0, 0)); s.paste(i.crop((0, 240, 1080, 1680)).resize((540, 720)), (560, 0)); s.save('../frames/th.jpg')
HK.follow_pill('for daily money truths').save('../src/fp.png')
