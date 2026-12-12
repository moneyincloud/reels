from PIL import Image, ImageDraw
from lib import *
import hook as HK
import carrule as M
c=HK.rays_bg('maroon')
place(c,HK.fit_text('₹1.79 LAKH/MONTH',130,CREAM),540,480)
place(c,HK.band('SALARY FOR A ₹9 LAKH CAR ON EMI',56),540,630)
place(c,M.car_img(M.RED,560),540,880,1.0,-2)
for k in range(3): place(c,M.rule_img(k),M.RULE_X[k],1170,0.7,(-2,1.5,-1)[k])
place(c,HK.tag('THE 20/4/10 RULE',RED,CREAM,60,-3),540,1430)
HK.finish(c,'../out/carrule_thumbnail.jpg')
