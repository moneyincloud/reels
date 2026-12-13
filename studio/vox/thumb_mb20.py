from PIL import Image, ImageDraw
from lib import *
import hook as HK
import mb20 as M
c=HK.rays_bg('teal')
place(c,HK.fit_text('60 STOCKS. 6 CHECKS.',140,CREAM),540,390)
place(c,HK.band('ONLY 20 PASSED',110),540,570)
aw,ah=900,560
art=Image.new('RGBA',(aw,ah),(0,0,0,0)); d=ImageDraw.Draw(art)
d.rounded_rectangle((0,0,aw-1,ah-1),28,fill=(253,251,246),outline=INK,width=8)
art.alpha_composite(text_img('MULTIBAGGER CHECKLIST','anton',52,INK),(40,26))
for k,(n,lab,thr,col) in enumerate(M.CHECKS):
    y=110+k*72
    d.ellipse((40,y,96,y+56),fill=col,outline=INK,width=4)
    t=text_img(n,'anton',40,CREAM); art.alpha_composite(t,(68-t.size[0]//2,y+4))
    art.alpha_composite(text_img(lab,'osw5',40,INK),(116,y+2))
    q=text_img('?' if n=='3' else 'OK','anton',46,M.RED if n=='3' else M.GRN); art.alpha_composite(q,(850-q.size[0],y))
HK.art_glow(c,art,540,960,1.0,-1.5)
place(c,HK.tag('20 STOCKS PASS ALL 6',INK,YEL,96,-5,sub='HOW TO SPOT A MULTIBAGGER'),540,1440)
place(c,HK.pill('MOST PEOPLE SKIP CHECK 3',YEL,INK,58,maxw=900),540,1660)
try: HK.follow_sticker
except AttributeError: pass
HK.finish(c,'../out/mb20_thumbnail.jpg')
