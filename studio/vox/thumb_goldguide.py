from PIL import Image, ImageDraw
from lib import *
import hook as HK
import goldguide as M
c=HK.rays_bg('maroon')
place(c,HK.fit_text('GOLD BUYING GUIDE',120,CREAM),540,430)
place(c,HK.band('22K vs 24K · HUID · MAKING · GST',44),540,570)
place(c,M.rate_tag('24 CARAT','₹12,775/g','8 g = ₹1,02,200',M.GOLD),300,850,0.85,-4)
place(c,M.rate_tag('22 CARAT','₹11,710/g','8 g = ₹93,680',M.ORG),780,850,0.85,4)
place(c,M.card(860,300,(253,251,246)),540,1160,1.0,-2)
place(c,M.stamp_c('₹8,520',RED,170,-3,211),540,1160,1.0,0)
place(c,HK.tag('GAP ON ONE SOVEREIGN · CHENNAI',INK,CREAM,52,-2),540,1400)
HK.finish(c,'../out/goldguide_thumbnail.jpg')
