from PIL import Image
from lib import *
import hook as HK
_th='maroon'; c=HK.rays_bg(_th, cy=950)
place(c,HK.fit_text('3% A MONTH',150,HK.title_ink(_th)),540,420)
place(c,HK.fit_text('= DEBT ×2?',120,HK.title_ink(_th)),540,560)
place(c,HK.band("KING'S TREASURY · EP 5",80),540,690)
art=Image.open('../kt5/art.png').convert('RGBA').crop((20,120,980,720))
HK.art_glow(c,art,540,1010,0.95,-1)
place(c,HK.tag('CARD: 40.2% A YEAR',(226,58,44),CREAM,76,-4,sub='SBI CARD TERMS · 7 DEC 2026'),540,1420)
place(c,HK.follow_sticker(size=34),540,1740)
HK.finish(c,'../out/kt5_thumbnail.jpg')
