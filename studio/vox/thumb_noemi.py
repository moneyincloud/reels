from PIL import Image, ImageDraw
from lib import *
import hook as HK
import noemi as M
c=HK.rays_bg('red')
place(c,HK.fit_text('NO-COST EMI?',170,CREAM),540,380)
place(c,HK.band('NOT ALWAYS FREE',100),540,560)
art=Image.new('RGBA',(820,640),(0,0,0,0))
M.phone(art,260,320,0.95)
t=HK.tag('+₹4,872',INK,YEL,110,6); art.alpha_composite(t,(830-t.size[0]-10,200))
HK.art_glow(c,art,540,960,1.0,-2)
place(c,HK.tag('SEND TO THE EMI FRIEND',INK,YEL,84,-4,sub='HIDDEN GST + FEES + LOST DISCOUNT'),540,1430)
place(c,HK.pill('SHARE THIS',YEL,INK,70,maxw=900),540,1660)
HK.finish(c,'../out/noemi_thumbnail.jpg')
