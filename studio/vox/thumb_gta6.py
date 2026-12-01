from PIL import Image, ImageDraw
from lib import *
import hook as HK
import gta6 as M
c=HK.rays_bg('purple')
place(c,HK.fit_text('GTA 6 MONEY LESSON',130,CREAM),540,360)
place(c,HK.band('₹1 CRORE, NO HEIST',100),540,540)
art=Image.new('RGBA',(1080,700),(0,0,0,0)); d=ImageDraw.Draw(art); d.rectangle((0,0,1080,700),fill=(26,18,46))
M.skyline(art,0,690)
t=M.stamp_c('₹10K / MONTH',GRN,110,-5,7); art.alpha_composite(t,(540-t.size[0]//2,120))
HK.art_glow(c,art.resize((860,557)),540,990,1.0,-2)
place(c,HK.tag('HAPPY OR SAD ENDING?',INK,YEL,90,-4,sub='IN REAL LIFE, YOU DECIDE'),540,1440)
place(c,HK.pill('SEND TO YOUR GAMING FRIEND',YEL,INK,58,maxw=900),540,1660)
HK.finish(c,'../out/gta6_thumbnail.jpg')
