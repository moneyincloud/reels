from PIL import Image, ImageDraw
from lib import *
import hook as HK
import diefolder as M
c=HK.rays_bg('red')
place(c,HK.fit_text('IF YOU DIE TOMORROW',130,CREAM),540,500)
place(c,HK.band('WOULD YOUR FAMILY FIND YOUR MONEY?',70),540,650)
sub=Image.new('RGBA',(W,H),(0,0,0,0)); M.folder(sub,0,done=True)
art=sub.crop((40,160,1040,1660)).resize((460,690),Image.LANCZOS)
HK.art_glow(c,art,540,1050,1.0,-2)
place(c,HK.tag('₹1.84 LAKH CRORE UNCLAIMED',RED,CREAM,70,-5,sub='SCREENSHOT THIS CHECKLIST'),540,1470)
HK.finish(c,'../out/diefolder_thumbnail.jpg')
