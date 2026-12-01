from PIL import Image, ImageDraw
from lib import *
import hook as HK
import tmpvvote as M
c=HK.rays_bg('navy')
place(c,HK.fit_text('TATA MOTORS PV',150,CREAM),540,360)
place(c,HK.band('POSTAL BALLOT EXPLAINED',90),540,530)
art=Image.new('RGBA',(820,560),(0,0,0,0))
M.envelope(art,410,280,1.3,0.0)
t=M.stamp_c('VOTE BY 28 DEC',RED,90,-6,7); art.alpha_composite(t,(410-t.size[0]//2,280-t.size[1]//2))
HK.art_glow(c,art,540,920,1.0,-2)
place(c,HK.tag('₹2 SHARES FOR STAFF?',INK,YEL,96,-4,sub='50 LAKH PSUs · 0.13% DILUTION · HOW TO VOTE'),540,1380)
place(c,HK.pill('SHAREHOLDERS, SAVE THIS',YEL,INK,62,maxw=900),540,1620)
HK.finish(c,'../out/tmpvvote_thumbnail.jpg')
