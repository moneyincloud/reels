from PIL import Image
from lib import *
import hook as HK
import kaadu_cast as K
import kaadu3 as M
_th = 'teal'; c = HK.rays_bg(_th, cy=900)
place(c, HK.fit_text("KAADU BANK · EP 3", 140, HK.title_ink(_th)), 540, 470)
place(c, HK.band("PONNI'S HIDDEN NUTS", 80, txt=INK, bg=(255, 200, 61)), 540, 650)
HK.art_glow(c, K.ponni('happy', True), 430, 960, 0.75, 0)
place(c, M.nut_pile(18, 420), 820, 1050, 0.75)
place(c, HK.tag('6 MONTHS FOR THE STORM', INK, CREAM, 58, -4, sub='ANIMAL FRIDAY'), 560, 1290)
place(c, HK.follow_sticker(size=50), 330, 1500)
HK.finish(c, '../out/kaadu3_thumbnail.jpg'); print(_th)
