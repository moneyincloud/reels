from PIL import Image, ImageDraw
from lib import *
import hook as HK
import creditscore as M
c=HK.rays_bg('purple')
place(c,HK.fit_text('CREDIT SCORE',130,CREAM),540,430)
place(c,HK.band('CHEAT SHEET: 300 TO 900, 750+ GOOD',44),540,570)
place(c,M.rate_tag('CHEAPEST','7.40%','EMI ₹39,974',M.GRN2),300,850,0.85,-4)
place(c,M.rate_tag('COSTLIEST','9.15%','EMI ₹45,470',RED),780,850,0.85,4)
place(c,M.card(860,300,(253,251,246)),540,1160,1.0,-2)
place(c,M.stamp_c('₹13 LAKH',RED,170,-3,211),540,1160,1.0,0)
place(c,HK.tag('THE GAP ON ONE ₹50 L HOME LOAN',INK,CREAM,52,-2),540,1400)
HK.finish(c,'../out/creditscore_thumbnail.jpg')
