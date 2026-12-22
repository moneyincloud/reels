import sys
from PIL import Image, ImageDraw
from lib import *
import hook as HK
for m in ('triple20','plan2027','panicsip','us15'):
    c=Image.open(f'../out/{m}_thumbnail.jpg').convert('RGBA'); place(c,HK.pill('NEW REEL OUT NOW',YEL,INK,56),540,235)
    p=HK.pill('WATCH IT ON @moneyincloud',INK,CREAM,56,900); place(c,p,540,1700); c.convert('RGB').save(f'../out/{m}_story.jpg',quality=92)
