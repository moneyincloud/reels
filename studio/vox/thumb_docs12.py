from PIL import Image, ImageDraw
from lib import *
import hook as HK
import docs12 as M
c=HK.rays_bg('blue')
place(c,HK.fit_text('12 MONEY PAPERS',130,CREAM),540,500)
place(c,HK.band('EVERY FAMILY MUST KEEP READY',70),540,650)
sub=Image.new('RGBA',(W,H),(0,0,0,0)); M.board(sub,0,done=True)
art=sub.crop((40,150,1040,1680)).resize((450,689),Image.LANCZOS)
HK.art_glow(c,art,540,1050,1.0,-2)
place(c,HK.tag('₹1,000 FEE FOR ONE UNLINKED PAN',RED,CREAM,62,-5,sub='SCREENSHOT THIS CHECKLIST'),540,1470)
HK.finish(c,'../out/docs12_thumbnail.jpg')
