from PIL import Image, ImageDraw
from lib import *
import hook as HK
import fdvsdebt as M
c=HK.rays_bg('navy')
place(c,HK.fit_text('₹10 LAKH, 7 YEARS',120,CREAM),540,450)
place(c,HK.band('FD vs DEBT FUND vs RBI BOND, AFTER 30% TAX',46),540,590)
for k,(n,r,v,col) in enumerate(M.OPTS):
    x=(200,540,880)[k]
    place(c,M.doc_img(k,290),x,870,1.0,(-3,2,-2)[k])
    place(c,M.card(290,110),x,1130,1.0,(-2,1,-1)[k])
    place(c,text_img(M.lakh(v),'anton',72,col),x,1130,1.0,(-2,1,-1)[k])
place(c,HK.tag('WHO WINS AFTER TAX?',RED,CREAM,68,-3),540,1370)
HK.finish(c,'../out/fdvsdebt_thumbnail.jpg')
