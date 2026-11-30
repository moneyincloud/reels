from PIL import Image, ImageDraw
from lib import *
import hook as HK
import us23h as M
c=HK.rays_bg('purple')
place(c,HK.fit_text('US STOCKS',150,CREAM),540,380)
place(c,HK.band('23 HOURS A DAY',110),540,560)
aw=ah=640
art=Image.new('RGBA',(aw+120,ah+120),(0,0,0,0)); d=ImageDraw.Draw(art); o=60; R=aw//2
d.ellipse((o,o,o+aw,o+ah),fill=(253,251,246),outline=INK,width=10)
for nm,a,b,col,_ in M.SESS:
    d.pieslice((o+18,o+18,o+aw-18,o+ah-18),a/24*360-90,b/24*360-90,fill=col,outline=INK,width=4)
ri=int(R*0.52); d.ellipse((o+R-ri,o+R-ri,o+R+ri,o+R+ri),fill=(253,251,246),outline=INK,width=6)
t=text_img('IN IST','anton',90,INK); art.alpha_composite(t,(o+R-t.size[0]//2,o+R-t.size[1]//2))
HK.art_glow(c,art,540,960,0.92,-2)
place(c,HK.tag('FROM 7 DEC',INK,YEL,110,-5,sub='NIGHT SESSION = 7:30 AM TO 2:25 PM IST'),540,1450)
place(c,HK.pill('SAVE THE TIME TABLE',YEL,INK,62,maxw=900),540,1670)
HK.finish(c,'../out/us23h_thumbnail.jpg')
