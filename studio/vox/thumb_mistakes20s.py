from PIL import Image, ImageDraw
from lib import *
import hook as HK
import mistakes20s as M
c=HK.rays_bg('navy')
place(c,HK.fit_text("5 MONEY MISTAKES",110,CREAM),540,440)
place(c,HK.band('IN YOUR 20s · COUNTDOWN',50),540,580)
place(c,M.card(880,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('₹2.97 CRORE',M.RED,140,-3,211),540,820,1.0,0)
place(c,M.stamp_c('MISTAKE #1',INK,90,3,57),540,1050,1.0,0)
place(c,M.stamp_c('#2: UP TO ₹13 LAKH',M.BLUE,60,-2,77),540,1200,1.0,0)
place(c,HK.tag('ARE YOU MAKING #1?',M.RED,CREAM,58,-4),540,1420)
HK.finish(c,'../out/mistakes20s_thumbnail.jpg')
