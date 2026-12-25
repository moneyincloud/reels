from PIL import Image, ImageDraw
from lib import *
import hook as HK
import edu2040 as M
c=HK.rays_bg('navy')
place(c,HK.fit_text("COLLEGE FEE IN 2040",104,CREAM),540,445)
place(c,HK.band('TODAY'+"'"+'S ₹10 LAKH IIT DEGREE',46),540,580)
place(c,M.card(880,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('₹38 LAKH',M.RED,140,-3,211),540,800,1.0,0)
place(c,M.stamp_c('AT 12%: ₹49 LAKH',M.ORG,74,3,57),540,1015,1.0,0)
place(c,M.stamp_c('SIP ₹8,700/MONTH',M.GRN2,70,-2,77),540,1170,1.0,0)
place(c,HK.tag('START BEFORE THEY WALK',RED,CREAM,64,-4),540,1420)
HK.finish(c,'../out/edu2040_thumbnail.jpg')
