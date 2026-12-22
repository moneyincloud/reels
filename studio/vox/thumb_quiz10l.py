from PIL import Image, ImageDraw
from lib import *
import hook as HK
import quiz10l as M
c=HK.rays_bg('blue')
place(c,HK.fit_text("WHICH WOULD YOU TAKE?",104,CREAM),540,445)
place(c,HK.band('MONEY QUIZ · ANSWER AT THE END',46),540,580)
place(c,M.card(860,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('₹10 LAKH NOW',M.GRN2,104,-3,211),540,810,1.0,0)
place(c,text_img('OR','anton',70,RED),540,940,1.0,-2)
place(c,M.stamp_c('₹1 LAKH x 15 YRS',M.BLUE,90,3,57),540,1065,1.0,0)
place(c,text_img('₹10 LAKH vs ₹15 LAKH?','anton',52,INK),540,1215,1.0,-2)
place(c,HK.tag('PICK ONE IN 3 SECONDS',RED,CREAM,70,-4),540,1420)
HK.finish(c,'../out/quiz10l_thumbnail.jpg')
