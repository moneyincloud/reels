# Doubled in 2026, outside the Nifty 500, low-priced stocks removed. Usage: carousel_rest215_price.py [min price]
import json, sys, os
from d22 import *
from PIL import Image, ImageDraw
CUT = float(sys.argv[1]) if len(sys.argv) > 1 else 100
W2, H2, TOT = 1080, 1350, 10
A = json.load(open('../rest215/list.json'))['stocks']
S = sorted([s for s in A if s['last'] >= CUT], key=lambda s: s['last']); N = len(S); X = len(A) - N
OUT = '/home/claude/carousel_out/'; os.makedirs(OUT, exist_ok=True)
for s in S: assert abs((s['last'] / s['base'] - 1) * 100 - s['ret']) < .15 and s['ret'] >= 100, s
def base(n):
    c = bgs()[0].crop((0, 0, W2, H2)).copy()
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, INK), (52, 50))
    b = text_img(f'{n}/{TOT}', 'type', 30, RED); c.alpha_composite(b, (W2 - 52 - b.size[0], 50))
    ImageDraw.Draw(c).line((60, 100, W2 - 60, 100), fill=INK, width=2); return c
def save(c, k): c.convert('RGB').save(f'{OUT}doubled-2026-above-rs{CUT:.0f}-slide{k:02d}.jpg', quality=93)
C = lambda c, t, f, s, col, y, mw=960, rot=0: place(c, fit(t, f, s, col, mw), 540, y, 1, rot)
def R(c, t, f, s, col, x, y): a = text_img(t, f, s, col); c.alpha_composite(a, (x - a.size[0], int(y - a.size[1] / 2)))
c = base(1)
C(c, 'THEY DOUBLED IN 2026', 'anton', 120, INK, 220)
C(c, f'NO STOCKS UNDER RS {CUT:.0f}', 'anton', 92, RED, 345)
place(c, card(880, 470), 540, 640, 1, -1)
C(c, str(N), 'anton', 330, NAVY, 590)
C(c, 'stocks listed by price, each up 100% or more', 'osw5', 46, INK, 815, 800)
C(c, 'All of them are outside the Nifty 500.', 'osw5', 46, INK, 945)
C(c, 'Low-priced names are removed.', 'osw5', 46, INK, 1005)
C(c, 'find your price range >>', 'mark', 66, NAVY, 1115, rot=-2)
C(c, 'NSE/BSE close, 31 Dec 2025 to 22 Dec 2026', 'type', 27, GREY, 1220)
C(c, 'A list, not a buy call. Education only.', 'type', 27, GREY, 1262); save(c, 1)
q, r = divmod(N, TOT - 2); i = 0; p = lambda v: f'{int(v):,}'
for k in range(TOT - 2):
    m = q + (k < r); rows = S[i:i + m]; c = base(k + 2)
    C(c, f"RS {p(rows[0]['last'])} TO RS {p(rows[-1]['last'])}", 'anton', 74, INK, 162)
    cd = card(960, 1026); c.alpha_composite(cd, (540 - cd.size[0] // 2, 184)); d = ImageDraw.Draw(c); h = 1010 / (m + 1); y0 = 234
    for t, x in (('price, Rs', 805), ('2026 gain', 975)): R(c, t, 'type', 24, GREY, x, y0 + h / 2)
    for j, s in enumerate(rows, 1):
        y = y0 + j * h + h / 2; d.line((95, y - h / 2, 985, y - h / 2), fill=(226, 220, 208), width=2)
        R(c, str(i + j), 'type', 26, GREY, 150, y)
        a = fit(s['name'], 'osw5', 42, INK, 425 if s['thin'] else 500); c.alpha_composite(a, (172, int(y - a.size[1] / 2)))
        if s['thin']: b = text_img('THIN', 'type', 22, RED); c.alpha_composite(b, (172 + a.size[0] + 8, int(y - b.size[1] / 2)))
        R(c, p(s['last']), 'osw5', 40, INK, 805, y); R(c, f"+{p(s['ret'])}%", 'anton', 40, GRN2, 975, y)
    C(c, 'THIN = usually under Rs 50 lakh traded a day. Hard to sell fast.', 'type', 24, GREY, 1295)
    C(c, 'Close 31 Dec 2025 to 22 Dec 2026. Not a buy/sell call.', 'type', 24, GREY, 1326); save(c, k + 2); i += m
nt = sum(s['thin'] for s in S); c = base(TOT)
C(c, 'BEFORE YOU CHASE ANY', 'anton', 100, INK, 200); C(c, 'READ THIS', 'anton', 130, RED, 330)
for k, (a, b) in enumerate([('A HIGH PRICE IS NOT SAFETY', 'Share price alone says nothing about quality.'), (f'{nt} OF THESE {N} ARE THIN', 'Under Rs 50 lakh traded on a typical day.'), ('ABOUT 64% OF STOCKS FELL', 'Same year, same market.')]):
    y = 510 + k * 190; place(c, card(900, 165), 540, y, 1, (-.6, .6, -.4)[k]); C(c, a, 'anton', 54, NAVY, y - 28, 840); C(c, b, 'osw5', 38, INK, y + 38, 840)
C(c, 'Save this. Send it to a friend chasing small caps.', 'mark', 50, NAVY, 1035, rot=-1)
for k, t in enumerate(['64% down: Moneycontrol, 22 Dec 2026. Prices: INDmoney.', f'Not every doubled stock: we price-checked {len(A)}, removed {X} under Rs {CUT:.0f}.', 'Stocks listed during 2026 are left out.', 'Past returns, not a promise. Not a buy/sell call. Education only.', 'I may hold some of the stocks named.']): C(c, t, 'type', 26, GREY, 1130 + k * 40)
save(c, TOT); import glob; F = sorted(glob.glob(OUT + f'*rs{CUT:.0f}-*.jpg'))
for n, fs in (('a', F[:4]), ('b', F[4:8]), ('c', F[8:])):
    sh = Image.new('RGB', (900 * 2, 1125 * ((len(fs) + 1) // 2)))
    for k, f in enumerate(fs): sh.paste(Image.open(f).resize((900, 1125)), (k % 2 * 900, k // 2 * 1125))
    sh.save(f'/home/claude/sheet_{n}.jpg')
print(N, X, nt, [s['name'] for s in A if s['last'] < CUT], 'under50:', [s['name'] for s in A if s['last'] < 50], len(F), max(S, key=lambda s: s['ret'])['name'])
