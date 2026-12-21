from PIL import Image
from lib import *
import hook as HK
_th='green'; c=HK.rays_bg(_th, cy=950)
place(c,HK.fit_text('NEVER WAIT FOR',150,HK.title_ink(_th)),540,420)
place(c,HK.fit_text('THE PERFECT PRICE',120,HK.title_ink(_th)),540,560)
place(c,HK.band("KING'S TREASURY · EP 7",80),540,690)
art=Image.open('../kt7/art.png').convert('RGBA').crop((60,380,960,900))
HK.art_glow(c,art,540,975,0.8,-1)
place(c,HK.tag('SIPs: ₹31,965 CR IN NOV',(226,58,44),CREAM,72,-4,sub='AMFI MONTHLY NOTE · NOVEMBER 2026'),540,1420)
place(c,HK.follow_sticker(size=34),540,1740)
HK.finish(c,'../out/kt7_thumbnail.jpg')
