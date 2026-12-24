from PIL import Image, ImageDraw
from lib import *
import hook as HK
import onecrore as M
c=HK.rays_bg('navy')
place(c,HK.fit_text("IS ₹1 CRORE ENOUGH?",104,CREAM),540,445)
place(c,HK.band('TO RETIRE IN INDIA · THE 4% RULE',46),540,580)
place(c,M.card(880,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('₹33,333/MONTH',M.GRN2,100,-3,211),540,800,1.0,0)
place(c,M.stamp_c('AT 3%: ₹25,000',M.RED,92,3,57),540,1000,1.0,0)
place(c,M.stamp_c('6% INFLATION',M.ORG,84,-2,77),540,1180,1.0,0)
place(c,HK.tag('THE FINISH LINE MOVES',RED,CREAM,70,-4),540,1420)
HK.finish(c,'../out/onecrore_thumbnail.jpg')
