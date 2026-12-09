from PIL import Image, ImageDraw
from lib import *
import hook as HK
import pf6 as M
c=HK.rays_bg('navy')
place(c,HK.fit_text('₹7 LAKH',150,CREAM),540,480)
place(c,HK.band('FREE LIFE COVER IN YOUR PF',64),540,640)
sub=Image.new('RGBA',(W,H),(0,0,0,0)); M.board(sub,0,done=True)
art=sub.crop((40,260,1040,1660)).resize((470,658),Image.LANCZOS)
HK.art_glow(c,art,540,1040,1.0,-2)
place(c,HK.tag('6 PF FACTS',RED,CREAM,62,-5,sub='HOW MANY DID YOU KNOW?'),540,1460)
HK.finish(c,'../out/pf6_thumbnail.jpg')
