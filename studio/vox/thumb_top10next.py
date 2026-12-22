from PIL import Image, ImageDraw
from lib import *
import hook as HK
import top10next as M
c=HK.rays_bg('emerald')
place(c,HK.fit_text("THE NEXT 10 STOCKS",140,CREAM),540,410)
place(c,HK.band('₹1 LAKH BECAME ₹4 LAKH?',104),540,560)
for k,(x,rot) in enumerate(((225,-6),(540,2),(855,6))): place(c,M.envelope(300,False,('16','14','11')[k],(RED,M.ORG,M.GRN2)[k]),x,850+20*(k%2),1,rot)
place(c,HK.tag("ONE MADE A LOSS",RED,CREAM,104,-4),540,1240)
place(c,HK.pill('FOLLOW · GUESS WHICH ONE',YEL,INK,56),540,1470)
HK.finish(c,'../out/top10next_thumbnail.jpg')
