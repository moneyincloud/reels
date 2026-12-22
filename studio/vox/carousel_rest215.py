# Carousel: stocks that at least doubled in 2026 and are NOT in the Nifty 500 (names we could price-check)
import json, sys
from d22 import *
from PIL import Image, ImageDraw
W2, H2 = 1080, 1350; TOT = 10
D = json.load(open('../rest215/list.json')); S = D['stocks']; N = len(S)
def base(n):
    c = bgs()[0].crop((0, 0, W2, H2)).copy()
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, INK), (52, 50))
    b = text_img(f'{n}/{TOT}', 'type', 30, RED); c.alpha_composite(b, (W2 - 52 - b.size[0], 50))
    ImageDraw.Draw(c).line((60, 100, W2 - 60, 100), fill=INK, width=2)
    return c
def save(c, k): c.convert('RGB').save(f'../out/carousel/rest215_slide{k}.jpg', quality=92)
import os; os.makedirs('../out/carousel', exist_ok=True)
C = lambda c, t, f, s, col, y, mw=960, rot=0: place(c, fit(t, f, s, col, mw), 540, y, 1, rot)
c = base(1)
C(c, 'THEY DOUBLED IN 2026', 'anton', 120, INK, 220)
C(c, 'AND ARE NOT IN THE NIFTY 500', 'anton', 84, RED, 345)
place(c, card(880, 470), 540, 640, 1, -1)
C(c, str(N), 'anton', 330, NAVY, 590)
C(c, 'stocks listed inside, each up 100% or more', 'osw5', 46, INK, 815, 800)
C(c, '215 stocks doubled this year.', 'osw5', 46, INK, 945)
C(c, 'Only 21 of them are in the Nifty 500.', 'osw5', 46, INK, 1005)
C(c, 'swipe for the names >>', 'mark', 66, NAVY, 1115, rot=-2)
C(c, 'NSE/BSE close, 31 Dec 2025 to 22 Dec 2026', 'type', 27, GREY, 1220)
C(c, 'A list, not a buy call. Education only.', 'type', 27, GREY, 1262)
save(c, 1)
q, r = divmod(N, TOT - 2); i = 0
for k in range(TOT - 2):
    m = q + (k < r); rows = S[i:i + m]; c = base(k + 2); lo, hi = rows[-1]['ret'], rows[0]['ret']
    f = lambda v: f'{int(v):,}%'
    C(c, f'UP {f(hi)} TO {f(lo)}', 'anton', 74, INK, 162)
    c.alpha_composite(card(960, 1026), (540 - card(960, 1026).size[0] // 2, 184)); d = ImageDraw.Draw(c); h = 1010 / 15; y0 = 234
    for j, s in enumerate(rows):
        y = y0 + j * h + h / 2
        if j: d.line((95, y - h / 2, 985, y - h / 2), fill=(226, 220, 208), width=2)
        a = text_img(str(i + j + 1), 'type', 26, GREY); c.alpha_composite(a, (150 - a.size[0], int(y - a.size[1] / 2)))
        a = fit(s['name'], 'osw5', 42, INK, 540); c.alpha_composite(a, (172, int(y - a.size[1] / 2)))
        if s['thin']: b = text_img('THIN', 'type', 22, RED); c.alpha_composite(b, (172 + a.size[0] + 14, int(y - b.size[1] / 2)))
        a = text_img(f"+{int(s['ret']):,}%", 'anton', 42, GRN2); c.alpha_composite(a, (975 - a.size[0], int(y - a.size[1] / 2)))
    C(c, 'THIN = usually under Rs 50 lakh traded a day. Hard to sell fast.', 'type', 24, GREY, 1295)
    C(c, 'Close 31 Dec 2025 to 22 Dec 2026. Not a buy/sell call.', 'type', 24, GREY, 1326)
    save(c, k + 2); i += m
nt = sum(s['thin'] for s in S)
c = base(TOT)
C(c, 'BEFORE YOU CHASE ANY', 'anton', 100, INK, 200); C(c, 'READ THIS', 'anton', 130, RED, 330)
for k, (a, b) in enumerate([(f'{nt} OF THESE {N} ARE THIN', 'Under Rs 50 lakh traded on a typical day.'),
        ('MRUGESH TRADING: +2,742%', 'Its auditor gave a qualified opinion for FY26.'),
        ('ABOUT 64% OF STOCKS FELL', 'Same year, same market.')]):
    y = 510 + k * 190; place(c, card(900, 165), 540, y, 1, (-.6, .6, -.4)[k]); C(c, a, 'anton', 54, NAVY, y - 28, 840); C(c, b, 'osw5', 38, INK, y + 38, 840)
C(c, 'Save this. Send it to a friend chasing small caps.', 'mark', 50, NAVY, 1035, rot=-1)
for k, t in enumerate(['215 of 4,289 and 64% down: Moneycontrol, 22 Dec 2026.', f'We could name and price-check {N}. We found no names for the rest.', 'Prices: INDmoney. Stocks listed during 2026 are left out.',
        'Past returns, not a promise. Not a buy/sell call. Education only.', 'I may hold some of the stocks named.']):
    C(c, t, 'type', 26, GREY, 1130 + k * 40)
save(c, TOT)
sh = Image.new('RGB', (432 * 5, 540 * 2))
for k in range(TOT): sh.paste(Image.open(f'../out/carousel/rest215_slide{k+1}.jpg').resize((432, 540)), (k % 5 * 432, k // 5 * 540))
sh.save('/home/claude/rest215_sheet.jpg'); print(N, nt)
