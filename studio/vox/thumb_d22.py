"""Thumbnails for the d22 set (sunburst hook template)."""
import sys
from PIL import Image, ImageDraw
from lib import *
import hook as HK
from d22 import card, GRN2, NAVY
which = sys.argv[1]
FS = HK.follow_pill('for daily money lists', '@moneyincloud')
if which == 'triple20':
    import triple20 as M; c = HK.rays_bg('emerald')
    place(c, HK.fit_text('20 STOCKS', 190, CREAM), 540, 350); place(c, HK.band('TRIPLED IN 2026', 116), 540, 545)
    for r, k in enumerate((0, 1, 5)): place(c, M.rowimg(k) if k != 0 else M.row(1, '? ? ?', 'Defence, aerospace parts', '₹188 to ₹996', '+430%', GRN2, tuple(x[1] for x in M.C['INDS02594'][::6])), 540, 745 + r * 208, .93, (-1, .8, -.6)[r])
    place(c, HK.tag('AND THE CATCH', RED, CREAM, 92, -2), 540, 1375); place(c, FS, 540, 1550)
elif which == 'plan2027':
    import plan2027 as M; c = HK.rays_bg('orange')
    place(c, HK.fit_text('2027 MONEY PLAN', 170, CREAM), 540, 350); place(c, HK.band('12 MONTHS, 12 JOBS', 104), 540, 520)
    for k in range(9): place(c, M.page(k), 220 + (k % 3) * 320, 715 + (k // 3) * 238, .92, (-1.5, 1, -1)[k % 3])
    place(c, HK.tag('SAVE THIS PAGE', RED, CREAM, 88, -2), 540, 1400); place(c, FS, 540, 1560)
elif which == 'panicsip':
    import panicsip as M; c = HK.rays_bg('purple')
    place(c, HK.fit_text('SAME SIP. SAME FUND.', 150, CREAM), 540, 350); place(c, HK.band('ONE PANICKED', 116), 540, 510)
    HK.art_glow(c, M.meena('cry', 'head'), 300, 915, .98); HK.art_glow(c, M.priya('happy', 'up'), 780, 915, .98)
    place(c, HK.tag(f'-₹{M.ML:,.0f}', RED, CREAM, 104, -4), 300, 1290); place(c, HK.tag(f'+₹{M.PG:,.0f}', GRN2, CREAM, 104, 4), 780, 1290); place(c, FS, 540, 1520)
else:
    import us15 as M; c = HK.rays_bg('navy')
    place(c, HK.fit_text('15 US STOCKS', 180, CREAM), 540, 350); place(c, HK.band('WHAT EACH ONE DOES', 104), 540, 535)
    for r, k in enumerate((0, 4, 9)): place(c, M.rowimg(k), 540, 735 + r * 208, .93, (-1, .8, -.6)[r])
    place(c, HK.tag('SAVE THIS LIST', RED, CREAM, 92, -2), 540, 1370); place(c, FS, 540, 1550)
HK.finish(c, f'../out/{which}_thumbnail.jpg')
