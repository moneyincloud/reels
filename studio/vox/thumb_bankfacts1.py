from PIL import Image, ImageDraw
from lib import *
import hook as HK
import bankfacts1 as M
c=HK.rays_bg('navy')
place(c,HK.band('BANK UNKNOWN FACTS · #1',52),540,400)
place(c,HK.fit_text('ONLY ₹5 LAKH',150,CREAM),540,560)
place(c,HK.fit_text('IS INSURED PER BANK',84,CREAM),540,700)
place(c,M.tagc('PER ACCOUNT?','NO','all accounts added',RED),310,970,0.9,-4)
place(c,M.tagc('PER BRANCH?','NO','all branches added',RED),770,970,0.9,4)
place(c,HK.tag('YOUR ₹7 LAKH? ONLY ₹5 LAKH COVERED',INK,CREAM,48,-2),540,1215)
place(c,HK.follow_sticker('ONE BANK FACT EVERY FRIDAY',size=48),540,1430)
HK.finish(c,'../out/bankfacts1_thumbnail.jpg')
