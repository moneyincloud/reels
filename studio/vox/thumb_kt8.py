from PIL import Image
from lib import *
import hook as HK
_th='purple'; c=HK.rays_bg(_th, cy=950)
place(c,HK.fit_text('NEVER TRUST A',150,HK.title_ink(_th)),540,420)
place(c,HK.fit_text('GUARANTEED DOUBLE',120,HK.title_ink(_th)),540,560)
place(c,HK.band("KING'S TREASURY · EP 8",80),540,690)
art=Image.open('../kt8/art.png').convert('RGBA').crop((60,640,1020,1260))
HK.art_glow(c,art,540,1010,0.66,-1)
place(c,HK.tag('₹22,495 CR LOST IN 2025',(226,58,44),CREAM,72,-4,sub='CYBER FRAUD · MHA DATA VIA THEPRINT, 21 FEB 2026'),540,1420)
place(c,HK.follow_sticker(size=34),540,1740)
HK.finish(c,'../out/kt8_thumbnail.jpg')
