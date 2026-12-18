from PIL import Image
from lib import *
import hook as HK
import kaadu_cast as K
import kaadu5 as M
_th = 'maroon'; c = HK.rays_bg(_th, cy=900)
place(c, HK.fit_text("KAADU BANK · EP 5", 140, HK.title_ink(_th)), 540, 470)
place(c, HK.band("10% DIP. ALL HIS NUTS GONE?", 70, txt=INK, bg=(255, 200, 61)), 540, 650)
HK.art_glow(c, K.mani('cry', 'head', 0, 1.0, False), 380, 960, 0.62, 0)
place(c, M.tag_card('NUT PRICE', '−10%', RED, 400, 250, (255, 236, 230)), 770, 880, 0.72, 5)
place(c, M.stamp_c('MARGIN CALL!', (255, 214, 80), 74, -6, 7), 770, 1080, 1.0)
place(c, HK.tag("MANI'S MARGIN CALL", INK, CREAM, 54, -4, sub='ANIMAL FRIDAY'), 560, 1290)
place(c, HK.follow_sticker(size=50), 330, 1500)
HK.finish(c, '../out/kaadu5_thumbnail.jpg'); print(_th)
