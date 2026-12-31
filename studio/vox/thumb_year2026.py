from PIL import Image, ImageDraw
from lib import *
import hook as HK
import year2026 as M
c=HK.rays_bg('navy')
place(c,HK.fit_text("2026 IN 35 SEC",120,CREAM),540,440)
place(c,HK.band('₹1 LAKH ON 1 JAN · WHO WON?',50),540,580)
place(c,M.card(880,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('$  ₹1,04,228',M.GRN2,104,-3,211),540,800,1.0,0)
place(c,M.stamp_c('NIFTY  ₹95,978',M.RED,90,3,57),540,980,1.0,0)
place(c,M.stamp_c('GOLD  ₹91,772',M.RED,90,-2,77),540,1150,1.0,0)
place(c,HK.tag('DID YOU BEAT THE DOLLAR?',M.RED,CREAM,54,-4),540,1420)
HK.finish(c,'../out/year2026_thumbnail.jpg')
