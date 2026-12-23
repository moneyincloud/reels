from PIL import Image, ImageDraw
from lib import *
import hook as HK
import goldnifty as M
c=HK.rays_bg('navy')
place(c,HK.fit_text("₹1 LAKH IN 2016",110,CREAM),540,445)
place(c,HK.band('GOLD vs NIFTY vs FD · 10 YEARS',46),540,580)
place(c,M.card(880,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('GOLD ₹4.6 L',M.GOLDD,104,-3,211),540,770,1.0,0)
place(c,M.stamp_c('NIFTY ₹3.2 L',M.BLUE,92,3,57),540,965,1.0,0)
place(c,M.stamp_c('FD ₹1.95 L',M.GRN2,84,-2,77),540,1160,1.0,0)
place(c,HK.tag('WHO WON THE DECADE?',RED,CREAM,70,-4),540,1420)
HK.finish(c,'../out/goldnifty_thumbnail.jpg')
