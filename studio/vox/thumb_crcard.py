from PIL import Image, ImageDraw
from lib import *
import hook as HK
import crcard as M
c=HK.rays_bg('purple')
place(c,HK.fit_text('₹83,000',150,CREAM),540,480)
place(c,HK.band('PAID ON A ₹50,000 CARD BILL',60),540,640)
HK.art_glow(c,M.ccard_img(),540,930,0.95,-6)
place(c,HK.tag('MINIMUM DUE TRAP',RED,CREAM,62,-4,sub='AND YOU STILL OWE ₹24,161'),540,1300)
HK.finish(c,'../out/crcard_thumbnail.jpg')
