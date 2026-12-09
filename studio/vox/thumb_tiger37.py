from PIL import Image
from lib import *
import hook as HK
import tiger37 as M
c=HK.rays_bg('orange') if 'orange' in getattr(HK,'PALETTES',{}) else HK.rays_bg('red')
place(c,HK.fit_text('VANDALUR TIGER',140,CREAM),540,360)
place(c,HK.band('A MONEY LESSON',100),540,530)
HK.art_glow(c,M.tiger(1.25),540,980,1.0,-3)
place(c,HK.tag("DON'T PANIC-SELL",INK,YEL,100,-4,sub='FEAR SPREADS FASTER THAN FACTS'),540,1440)
place(c,HK.pill('SEND TO THE FRIEND WHO PANICS',YEL,INK,56,maxw=920),540,1660)
HK.finish(c,'../out/tiger37_thumbnail.jpg')
