from PIL import Image, ImageDraw
from lib import *
import hook as HK
import inflation30 as M
c=HK.rays_bg('teal')
place(c,HK.fit_text('YOUR ₹1 CRORE',130,CREAM),540,440)
place(c,HK.band('IN 2046 = WHAT THIS BUYS TODAY',44),540,580)
place(c,M.note_img(700),540,850,0.55,-4)
place(c,M.card(860,300,(253,251,246)),540,1110,1.0,-2)
place(c,M.stamp_c('₹28 LAKH',RED,170,-3,211),540,1110,1.0,0)
place(c,HK.tag('PRICES 2006 vs 2026 INSIDE',INK,CREAM,60,-2),540,1370)
HK.finish(c,'../out/inflation30_thumbnail.jpg')
