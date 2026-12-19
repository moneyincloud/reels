from PIL import Image, ImageDraw
from lib import *
import hook as HK
import weddingsip as M
c=HK.rays_bg('maroon')
place(c,HK.fit_text('₹20 LAKH WEDDING',110,CREAM),540,420)
place(c,HK.band('LEFT INVESTED FOR 20 YEARS',48),540,560)
place(c,M.card(860,480,(255,236,120)),540,900,1.0,-2)
place(c,text_img('COULD BECOME','anton',80,INK),540,720,1.0,-2)
place(c,M.stamp_c('₹1.9 CRORE',M.GRN2,125,-3,211),540,900,1.0,0)
place(c,text_img('AT 12% (ILLUSTRATION)','anton',56,INK),540,1085,1.0,-2)
place(c,HK.tag('SPEND OR INVEST?',RED,CREAM,84,-4),540,1320)
HK.finish(c,'../out/weddingsip_thumbnail.jpg')
