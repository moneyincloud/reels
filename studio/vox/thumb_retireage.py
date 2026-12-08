from PIL import Image, ImageDraw
from lib import *
import hook as HK
import retireage as M
c=HK.rays_bg('navy')
place(c,HK.fit_text('₹13.8 CRORE',150,CREAM),540,480)
place(c,HK.band('TO RETIRE AT 60',76),540,640)
sub=Image.new('RGBA',(W,H),(0,0,0,0)); M.board(sub,0,done=True)
art=sub.crop((40,150,1040,1620)).resize((450,662),Image.LANCZOS)
HK.art_glow(c,art,540,1040,1.0,-2)
place(c,HK.tag('AGE 30 · 40 · 50 · 60',RED,CREAM,62,-5,sub='SCREENSHOT THIS'),540,1460)
HK.finish(c,'../out/retireage_thumbnail.jpg')
