from PIL import Image, ImageDraw
from lib import *
import hook as HK
import ipo1230 as M
from scenes import stamp_c
c=HK.rays_bg('purple')
place(c,HK.fit_text('BOOKED 7.48x. STILL DOWN?',150,CREAM),540,400)
place(c,HK.band('4 NEW IPOs: ISSUE vs LISTING vs TODAY',62),540,580)
aw,ah=900,700
art=Image.new('RGBA',(aw,ah),(0,0,0,0)); d=ImageDraw.Draw(art)
d.rounded_rectangle((0,0,aw-1,ah-1),28,fill=(253,251,246),outline=INK,width=8)
t=text_img('ISSUE PRICE vs NSE CLOSE 29 DEC 2026','type',28,M.GREY,2); art.alpha_composite(t,(aw//2-t.size[0]//2,36))
rows=[('CARLSBERG','+18.8%',M.GRN),('SVATANTRA','-1.8%',M.RED),('SILLVERTON','-4.6%',M.RED),('HOTEL POLO','-14.3%',M.RED)]
for k,(a,b,col) in enumerate(rows):
    y=100+k*145
    d.rounded_rectangle((50,y,aw-50,y+120),16,fill=(28,30,34),outline=col,width=6)
    t=text_img(a,'anton',56,CREAM); art.alpha_composite(t,(80,y+26))
    t=text_img(b,'anton',64,col); art.alpha_composite(t,(aw-80-t.size[0],y+22))
HK.art_glow(c,art,540,960,0.8,-1.5)
place(c,HK.tag('WRONG NUMBER?',INK,YEL,90,-4,sub='ONLY 1 OF 4 ABOVE ISSUE'),540,1400)
place(c,HK.pill('IPO LISTING REPORT',YEL,INK,60,maxw=900),540,1680)
HK.finish(c,'../out/ipo1230_thumbnail.jpg')
