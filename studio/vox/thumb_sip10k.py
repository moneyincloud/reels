from PIL import Image, ImageDraw
from lib import *
import hook as HK
import sip10k as M
c=HK.rays_bg('navy')
place(c,HK.fit_text("₹10,000 A MONTH SIP",104,CREAM),540,445)
place(c,HK.band('5 TO 25 YEARS · 12% ILLUSTRATION',46),540,580)
place(c,M.card(880,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('₹1.9 CRORE',M.GRN2,140,-3,211),540,820,1.0,0)
place(c,M.stamp_c('YOU PUT IN ₹30 L',M.RED,90,3,57),540,1050,1.0,0)
place(c,M.stamp_c('NOT GUARANTEED',INK,56,-2,77),540,1200,1.0,0)
place(c,HK.tag('WHEN DO YOU START?',RED,CREAM,58,-4),540,1420)
HK.finish(c,'../out/sip10k_thumbnail.jpg')
