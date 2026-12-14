from PIL import Image
from lib import *
import hook as HK
_th='purple'; c=HK.rays_bg(_th, cy=950)
place(c,HK.fit_text('LOCKED GOLD',150,HK.title_ink(_th)),540,420)
place(c,HK.fit_text('= HALF GONE?',120,HK.title_ink(_th)),540,560)
place(c,HK.band("KING'S TREASURY · EP 6",80),540,690)
art=Image.open('../kt6/art.png').convert('RGBA').crop((40,305,800,670))
HK.art_glow(c,art,540,960,0.85,-1)
place(c,HK.tag('PRICES +6.09% IN A YEAR',(226,58,44),CREAM,76,-4,sub='MOSPI CPI · OCT 2026 · 12 NOV 2026'),540,1420)
place(c,HK.follow_sticker(size=34),540,1740)
HK.finish(c,'../out/kt6_thumbnail.jpg')
