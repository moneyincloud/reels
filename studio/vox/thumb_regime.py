from PIL import Image, ImageDraw
from lib import *
import hook as HK
import regime as M
c=HK.rays_bg('navy')
place(c,HK.fit_text("OLD VS NEW TAX REGIME",104,CREAM),540,445)
place(c,HK.band('₹15 LAKH SALARY · FY 2026-27',46),540,580)
place(c,M.card(880,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('NEW: ₹97,500',M.GRN2,120,-3,211),540,795,1.0,0)
place(c,M.stamp_c('OLD: ₹2.03 LAKH',M.RED,100,3,57),540,1040,1.0,0)
place(c,M.stamp_c('80C + 80D ONLY',INK,60,-2,77),540,1195,1.0,0)
place(c,HK.tag('WHICH ONE SAVES YOU MORE?',RED,CREAM,58,-4),540,1420)
HK.finish(c,'../out/regime_thumbnail.jpg')
