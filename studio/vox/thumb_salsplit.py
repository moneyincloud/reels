from PIL import Image, ImageDraw
from lib import *
import hook as HK
import salsplit as M
c=HK.rays_bg('green')
place(c,HK.fit_text('₹1 LAKH SALARY?',150,CREAM),540,390)
place(c,HK.band('WHERE EVERY RUPEE GOES',96),540,570)
aw,ah=900,560
art=Image.new('RGBA',(aw,ah),(0,0,0,0)); d=ImageDraw.Draw(art)
d.rounded_rectangle((0,0,aw-1,ah-1),28,fill=(253,251,246),outline=INK,width=8)
x=40; W=820
for lab,amt,col,_,_ in M.S:
    w=W*amt/100000; d.rectangle((x,60,x+w,200),fill=col,outline=INK,width=3)
    if w>70:
        t=text_img(f'{amt//1000}K','anton',44,CREAM); art.alpha_composite(t,(int(x+w/2-t.size[0]/2),105))
    x+=w
for k,(lab,amt,col,_,_) in enumerate([M.S[j] for j in (0,3,4,8)]):
    y=240+k*75; d.rounded_rectangle((40,y+8,76,y+44),8,fill=col,outline=INK,width=3)
    art.alpha_composite(text_img(lab,'osw5',40,INK),(96,y)); v=text_img(f'₹{amt:,}','anton',46,INK); art.alpha_composite(v,(860-v.size[0],y-16))
HK.art_glow(c,art,540,960,1.0,-1.5)
place(c,HK.tag('SCREENSHOT THIS',INK,YEL,110,-5,sub='PAY YOURSELF FIRST'),540,1440)
place(c,HK.pill('₹20K SIP = ₹1.8 CR IN 20 YRS*',YEL,INK,58,maxw=900),540,1660)
HK.finish(c,'../out/salsplit_thumbnail.jpg')
