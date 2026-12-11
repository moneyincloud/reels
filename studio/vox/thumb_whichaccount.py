from PIL import Image, ImageDraw
from lib import *
import hook as HK
import whichaccount as M
c=HK.rays_bg('green')
place(c,HK.fit_text('₹2,500 vs ₹6,300',130,CREAM),540,470)
place(c,HK.band('SAME ₹1 LAKH, ONE YEAR',60),540,620)
for k in range(4): place(c,M.row_img(k),540,780+k*140,0.74,(-1 if k%2 else 1))
place(c,HK.tag('WHICH ACCOUNT FOR WHICH GOAL?',RED,CREAM,54,-3),540,1430)
HK.finish(c,'../out/whichaccount_thumbnail.jpg')
