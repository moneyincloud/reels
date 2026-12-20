from PIL import Image, ImageDraw
from lib import *
import hook as HK
import licvssip as M
c=HK.rays_bg('teal')
place(c,HK.fit_text("DAD'S LIC VS SON'S SIP",104,CREAM),540,445)
place(c,HK.band('SAME ₹1 LAKH A YEAR x 20 YEARS',46),540,580)
place(c,M.card(860,600,(255,236,120)),540,975,1.0,-2)
place(c,M.stamp_c('₹72 LAKH',M.GRN2,120,-3,211),540,810,1.0,0)
place(c,text_img('VS','anton',70,RED),540,940,1.0,-2)
place(c,M.stamp_c('₹33 LAKH',M.GREY,96,3,57),540,1065,1.0,0)
place(c,text_img('12% VS 5% (ILLUSTRATION)','anton',48,INK),540,1215,1.0,-2)
place(c,HK.tag('WHICH WOULD YOU PICK?',RED,CREAM,76,-4),540,1420)
HK.finish(c,'../out/licvssip_thumbnail.jpg')
