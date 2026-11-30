from PIL import Image
from lib import *
import hook as HK
_th='chai'; c=HK.rays_bg(_th, cy=950)
place(c,HK.fit_text('NEVER INVEST ₹1',150,HK.title_ink(_th)),540,420)
place(c,HK.fit_text('BEFORE THIS?',120,HK.title_ink(_th)),540,560)
place(c,HK.band("KING'S TREASURY · EP 4",80),540,690)
art=Image.open('../kt4/art.png').convert('RGBA').crop((80,250,950,840))
HK.art_glow(c,art,540,1010,0.95,-1)
place(c,HK.tag('NIFTY −13% IN 1 DAY',(226,58,44),CREAM,76,-4,sub='WHO HAD TO SELL?'),540,1420)
place(c,HK.follow_sticker(size=34),540,1740)
HK.finish(c,'../out/kt4_thumbnail.jpg')
