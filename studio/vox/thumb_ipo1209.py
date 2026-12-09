from PIL import Image, ImageDraw
from lib import *
import hook as HK
import ipo1209 as M
from scenes import stamp_c
c=HK.rays_bg('purple')
place(c,HK.fit_text('218x BIDS',220,CREAM),540,400)
place(c,HK.band('OPENED AT 0% GAIN',84),540,580)
aw,ah=900,620
art=Image.new('RGBA',(aw,ah),(0,0,0,0)); d=ImageDraw.Draw(art)
d.rounded_rectangle((0,0,aw-1,ah-1),28,fill=(253,251,246),outline=INK,width=8)
t=text_img('MATANGI RUBBER · NSE · 8 DEC 2026','type',28,M.GREY,2); art.alpha_composite(t,(aw//2-t.size[0]//2,40))
rows=[('ISSUE PRICE','₹172',INK),('LISTING OPEN','₹172  0.0%',M.RED),('DAY-1 CLOSE','₹180.60  +5%',M.GRN)]
for k,(a,b,col) in enumerate(rows):
    y=120+k*150
    d.rounded_rectangle((50,y,aw-50,y+120),16,fill=(28,30,34),outline=col if col!=INK else (120,112,104),width=6)
    t=text_img(a,'anton',52,CREAM); art.alpha_composite(t,(80,y+30))
    t=text_img(b,'anton',60,YEL if col==INK else col); art.alpha_composite(t,(aw-80-t.size[0],y+26))
HK.art_glow(c,art,540,990,1.0,-1.5)
place(c,HK.tag('HOW?',INK,YEL,110,-5,sub='+ 3 IPOs LISTING THIS WEEK'),540,1450)
place(c,HK.pill('IPO LISTING REPORT',YEL,INK,60,maxw=900),540,1680)
HK.finish(c,'../out/ipo1209_thumbnail.jpg')
