from PIL import Image, ImageDraw
from lib import *
import hook as HK
c=HK.rays_bg('green')
place(c,HK.fit_text('₹1 LAKH EVERY MONTH',140,CREAM),540,370)
place(c,HK.band('FROM DIVIDENDS',100),540,540)
art=Image.new('RGBA',(820,560),(0,0,0,0)); d=ImageDraw.Draw(art)
for k in range(15):
    x=90+(k%5)*150; y=440-(k//5)*110
    d.ellipse((x,y,x+120,y+120),fill=YEL,outline=INK,width=8)
    t=text_img('₹','anton',80,INK); art.alpha_composite(t,(x+60-t.size[0]//2,y+60-t.size[1]//2))
HK.art_glow(c,art,540,930,1.0,-2)
place(c,HK.tag('HOW MUCH TO INVEST?',INK,YEL,96,-4,sub='REAL MATHS WITH NIFTY 50 TOP PAYERS'),540,1400)
place(c,HK.pill('SAVE THIS',YEL,INK,70,maxw=900),540,1640)
HK.finish(c,'../out/divlakh_thumbnail.jpg')
