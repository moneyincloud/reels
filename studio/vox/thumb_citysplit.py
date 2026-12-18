from PIL import Image, ImageDraw
from lib import *
import hook as HK
import citysplit as M
c=HK.rays_bg('emerald')
place(c,HK.fit_text('SAME ₹1 LAKH SALARY',110,CREAM),540,420)
place(c,HK.band('CHENNAI · BANGALORE · COIMBATORE',44),540,560)
place(c,M.card(860,480,(255,236,120)),540,900,1.0,-2)
place(c,text_img('KEEP','anton',84,INK),540,720,1.0,-2)
place(c,M.stamp_c('₹21,000',M.GRN2,125,-3,211),540,900,1.0,0)
place(c,text_img('MORE EVERY MONTH','anton',70,INK),540,1085,1.0,-2)
place(c,HK.tag('WHICH CITY?',RED,CREAM,90,-4),540,1320)
HK.finish(c,'../out/citysplit_thumbnail.jpg')
