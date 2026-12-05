from PIL import Image, ImageDraw
from lib import *
import hook as HK
import goldsisters as M
c=HK.rays_bg('red')
place(c,HK.fit_text('JEWELLERY vs GOLD ETF',120,CREAM),540,480)
place(c,HK.band('₹1 LAKH OF GOLD EACH IN 2016',70),540,640)
art=M.sheet().resize((620,579),Image.LANCZOS)
HK.art_glow(c,art,540,1030,1.0,-2)
place(c,HK.tag('₹25,000 GAP',RED,CREAM,90,-5,sub='TWO SISTERS, 10 YEARS'),540,1450)
HK.finish(c,'../out/goldsisters_thumbnail.jpg')
