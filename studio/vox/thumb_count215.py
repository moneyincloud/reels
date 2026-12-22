from PIL import Image
from lib import *
import hook as HK, count215 as M
from d22 import card
c = HK.rays_bg('red')
place(c, HK.fit_text('4,289 STOCKS', 180, CREAM), 540, 350); place(c, HK.band('ONLY 215 DOUBLED', 116), 540, 540)
place(c, card(760, 770), 540, 1000); place(c, M.dots('up'), 540, 1000, .78)
place(c, HK.tag('1 IN 20', INK, YEL, 150, -4), 540, 1000); place(c, HK.tag('SEE THE LIST', YEL, INK, 84, -2), 540, 1400)
place(c, HK.follow_pill('for daily money lists', '@moneyincloud'), 540, 1555); HK.finish(c, '../out/count215_thumbnail.jpg')
