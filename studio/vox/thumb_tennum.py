from PIL import Image, ImageDraw
from lib import *
import hook as HK
import tennum as M
c=HK.rays_bg('navy')
place(c,HK.fit_text('10 MONEY NUMBERS',140,CREAM),540,390)
place(c,HK.band('EVERY INDIAN MUST KNOW',96),540,570)
aw,ah=900,560
art=Image.new('RGBA',(aw,ah),(0,0,0,0)); d=ImageDraw.Draw(art)
d.rounded_rectangle((0,0,aw-1,ah-1),28,fill=(253,251,246),outline=INK,width=8)
for k,j in enumerate((0,2,3,9)):
    r=M.N[j]; y=40+k*125
    art.alpha_composite(text_img(r[0],'anton',72,r[3]),(40,y))
    art.alpha_composite(text_img(r[1],'osw5',40,INK),(380,y+22))
HK.art_glow(c,art,540,960,1.0,-1.5)
place(c,HK.tag('SAVE THIS',INK,YEL,130,-5,sub="YOU'LL NEED IT ONE DAY"),540,1440)
place(c,HK.pill('TAX · INSURANCE · EMI · FRAUD',YEL,INK,58,maxw=900),540,1660)
HK.finish(c,'../out/tennum_thumbnail.jpg')
