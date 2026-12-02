from PIL import Image, ImageDraw
from lib import *
import hook as HK
import ipo1202 as M
from scenes import stamp_c
c=HK.rays_bg('purple')
place(c,HK.fit_text('17x HYPE?',220,CREAM),540,400)
place(c,HK.band('NOW 7.4% BELOW ISSUE PRICE',84),540,580)
aw,ah=900,620
art=Image.new('RGBA',(aw,ah),(0,0,0,0)); d=ImageDraw.Draw(art)
d.rounded_rectangle((0,0,aw-1,ah-1),28,fill=(253,251,246),outline=INK,width=8)
t=text_img('vs ISSUE PRICE · NSE 1 DEC 2026','type',28,M.GREY,2); art.alpha_composite(t,(aw//2-t.size[0]//2,40))
base=240
d.line((60,base,aw-60,base),fill=INK,width=5)
rows=[('CRYSTAL CROP','17.68x subscribed',-7.4,M.RED),('MAHANADI','1.52x subscribed',-1.6,M.PURP)]
for k,(n,sub,v,col) in enumerate(rows):
    x=250+k*400; hg=int(abs(v)/8*220); d.rounded_rectangle((x-110,base,x+110,base+hg),14,fill=col,outline=INK,width=6)
    t=text_img(f'{v:.1f}%','anton',80,col); art.alpha_composite(t,(x-t.size[0]//2,base+hg+10))
    t=text_img(n,'osw5',40,INK); art.alpha_composite(t,(x-t.size[0]//2,95))
    t=text_img(sub,'type',26,M.GREY,1); art.alpha_composite(t,(x-t.size[0]//2,155))
HK.art_glow(c,art,540,990,1.0,-1.5)
place(c,HK.tag('WHY?',INK,YEL,110,-5,sub='THE UNLOVED IPO FELL LESS'),540,1450)
place(c,HK.pill('IPO LISTING REPORT',YEL,INK,60,maxw=900),540,1680)
HK.finish(c,'../out/ipo1202_thumbnail.jpg')
