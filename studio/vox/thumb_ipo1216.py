from PIL import Image, ImageDraw
from lib import *
import hook as HK
import ipo1216 as M
from scenes import stamp_c
c=HK.rays_bg('purple')
place(c,HK.fit_text('+46% vs -18%',200,CREAM),540,400)
place(c,HK.band('SAME WEEK. WHAT SPLIT THEM?',72),540,580)
aw,ah=900,700
art=Image.new('RGBA',(aw,ah),(0,0,0,0)); d=ImageDraw.Draw(art)
d.rounded_rectangle((0,0,aw-1,ah-1),28,fill=(253,251,246),outline=INK,width=8)
t=text_img('ISSUE PRICE vs NSE CLOSE 15 DEC 2026','type',28,M.GREY,2); art.alpha_composite(t,(aw//2-t.size[0]//2,36))
rows=[('ENCUBE','+45.9%',M.GRN),('TMC','+7.0%',M.GRN),('TRAVELSTACK','-15.8%',M.RED),('SWARA BABY','-17.6%',M.RED)]
for k,(a,b,col) in enumerate(rows):
    y=100+k*145
    d.rounded_rectangle((50,y,aw-50,y+120),16,fill=(28,30,34),outline=col,width=6)
    t=text_img(a,'anton',56,CREAM); art.alpha_composite(t,(80,y+26))
    t=text_img(b,'anton',64,col); art.alpha_composite(t,(aw-80-t.size[0],y+22))
HK.art_glow(c,art,540,960,0.8,-1.5)
place(c,HK.tag('THE CLUE?',INK,YEL,90,-4,sub='4 NEW IPOs · LISTING REPORT'),540,1400)
place(c,HK.pill('IPO LISTING REPORT',YEL,INK,60,maxw=900),540,1680)
HK.finish(c,'../out/ipo1216_thumbnail.jpg')
