from PIL import Image, ImageDraw
from lib import *
import hook as HK
import top10env as M
c=HK.rays_bg('red')
place(c,HK.fit_text("₹1 LAKH BECAME",150,CREAM),540,410)
place(c,HK.band('₹35 LAKH IN 1 YEAR?',118),540,570)
place(c,M.envelope(640,True,'',RED),540,1050,1,-2)
place(c,M.card(700,330,(253,251,246)),540,880,1,-3)
place(c,text_img('TOP 10 STOCKS','anton',120,INK),540,825,1,-3)
place(c,text_img('#1 = ?????','anton',110,RED),540,955,1,-3)
place(c,HK.tag("#1 IS A WARNING",(27,27,27),YEL,92,-4),540,1330)
place(c,HK.pill('FOLLOW FOR THE NEXT 10',YEL,INK,56),540,1530)
HK.finish(c,'../out/top10env_thumbnail.jpg')
