from PIL import Image, ImageDraw
from lib import *
import hook as HK
import upiscam as M
c=HK.rays_bg('navy')
place(c,HK.fit_text("6 UPI SCAMS",120,CREAM),540,440)
place(c,HK.band('IN 2026 · HOW TO STAY SAFE',50),540,580)
place(c,M.card(880,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('₹1,701 CRORE',M.RED,130,-3,211),540,820,1.0,0)
place(c,M.stamp_c('IN JUST 8 MONTHS',INK,72,3,57),540,1020,1.0,0)
place(c,M.stamp_c('#1: "PIN TO RECEIVE"',M.BLUE,58,-2,77),540,1185,1.0,0)
place(c,HK.tag('WHICH ONE HIT YOU?',M.RED,CREAM,58,-4),540,1420)
HK.finish(c,'../out/upiscam_thumbnail.jpg')
