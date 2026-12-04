from PIL import Image, ImageDraw
from lib import *
import hook as HK
import endowment as M
c=HK.rays_bg('red')
place(c,HK.fit_text('STOP BUYING ENDOWMENT PLANS',120,CREAM),540,480)
place(c,HK.band('₹50,000 A YEAR FOR 20 YEARS',70),540,640)
art=M.sheet().resize((620,592),Image.LANCZOS)
HK.art_glow(c,art,540,1030,1.0,-2)
place(c,HK.tag('₹10 LAKH GAP',RED,CREAM,90,-5,sub='ENDOWMENT vs TERM + SIP'),540,1450)
HK.finish(c,'../out/endowment_thumbnail.jpg')
