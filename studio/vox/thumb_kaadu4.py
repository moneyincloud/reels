from PIL import Image
from lib import *
import hook as HK
import kaadu_cast as K
import kaadu4 as M
_th = 'navy'; c = HK.rays_bg(_th, cy=900)
place(c, HK.fit_text("KAADU BANK · EP 4", 140, HK.title_ink(_th)), 540, 470)
place(c, HK.band("ONE FUND, TWO PRICES?", 76, txt=INK, bg=(255, 200, 61)), 540, 650)
HK.art_glow(c, K.aandhai('calm', True), 380, 960, 0.7, 0)
place(c, M.magnifier(90), 720, 930, 0.95)
place(c, M.tag_card('REGULAR', '1.30%', RED, 400, 250, (255, 236, 230)), 790, 1080, 0.72, 5)
place(c, HK.tag('AANDHAI READS THE LABEL', INK, CREAM, 54, -4, sub='ANIMAL FRIDAY'), 560, 1290)
place(c, HK.follow_sticker(size=50), 330, 1500)
HK.finish(c, '../out/kaadu4_thumbnail.jpg'); print(_th)
