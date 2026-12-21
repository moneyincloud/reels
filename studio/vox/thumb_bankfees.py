from PIL import Image, ImageDraw
from lib import *
import hook as HK
import bankfees as M
c=HK.rays_bg('teal')
place(c,HK.fit_text('5 BANK CHARGES',120,CREAM),540,430)
place(c,HK.band('YOU PAY WITHOUT KNOWING',48),540,570)
place(c,M.rate_tag('#4  ATM','₹23','each, after free ones',INK),300,850,0.85,-4)
place(c,M.rate_tag('#2  DEBIT CARD','₹300','every year + tax',M.ORG),780,850,0.85,4)
place(c,M.card(860,300,(253,251,246)),540,1160,1.0,-2)
place(c,M.stamp_c('₹6,000',RED,180,-3,211),540,1160,1.0,0)
place(c,HK.tag('A YEAR (MAX) JUST FOR A LOW BALANCE',INK,CREAM,50,-2),540,1400)
HK.finish(c,'../out/bankfees_thumbnail.jpg')
