from PIL import Image, ImageDraw
from lib import *
import hook as HK
import insdecode as M
c=HK.rays_bg('navy')
place(c,HK.fit_text('"₹60 LAKH FOR',120,CREAM),540,420)
place(c,HK.fit_text('₹3,000 A MONTH"',120,CREAM),540,560)
place(c,HK.band('TERM · ACCIDENT · ULIP · ENDOWMENT',44),540,700)
place(c,M.card(860,380,(255,236,120)),540,1020,1.0,-2)
place(c,text_img('ASK THESE','anton',84,INK),540,895,1.0,-2)
place(c,M.stamp_c('5 QUESTIONS',RED,120,-3,211),540,1085,1.0,0)
place(c,HK.tag('BEFORE YOU SIGN ANY POLICY',INK,CREAM,56,-2),540,1340)
HK.finish(c,'../out/insdecode_thumbnail.jpg')
