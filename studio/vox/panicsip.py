"""Mutual fund story: Meena vs Priya, same Rs 10,000 Nifty 50 SIP in 2026 (real index closes). Male VO."""
from d22 import *
from paperchars import person
R = Reel('panicsip', 'MUTUAL FUND STORY'); at = R.at; S = R.STARTS
N = json.load(open(R.SH + 'nifty.json')); N = [(a, b) for a, b, _ in N]; D = dict(N); LAST = N[-1][1]
buys = []; seen = set()
for a, b in N:
    if a >= '2026' and a[:7] not in seen: seen.add(a[:7]); buys.append((a, b))
LOWD = '2026-10-08'; LOW = D[LOWD]; b9 = [x for x in buys if x[0] < '2026-10']; assert len(b9) == 9 and len(buys) == 12
# Meena: 9 instalments, stops, and sells all at the 8 Oct close. Priya: 12 instalments, still holding on 22 Dec. Index only: no costs, dividends or tax.
# Meena stopped before the 1 Oct instalment (paid Jan-Sep).
MV = sum(1e4 / p for _, p in b9) * LOW; PV = sum(1e4 / p for _, p in buys) * LAST; ML = 9e4 - MV; PG = PV - 12e4
print('Meena', round(MV), round(-ML), 'Priya', round(PV), round(PG), 'fall', LOW / buys[0][1] - 1)
PINKS, BLUES = (232, 120, 150), (90, 150, 220)
def meena(m, p='down'): return person('woman', m, p, shirt=PINKS, saree=True, scale=.8)
def priya(m, p='down'): return person('woman', m, p, shirt=BLUES, saree=True, scale=.8)
X0, X1, Y0, Y1 = 100, 980, 560, 1080
def X(k): return X0 + (X1 - X0) * k / (len(N) - 1)
def Y(v): return Y1 - (Y1 - Y0) * (v - 21600) / (26900 - 21600)
IDX = {a: k for k, (a, _) in enumerate(N)}; LK = IDX[LOWD]
def chart(c, n, dots=0):
    place(c, card(990, 640), 540, 820); d = ImageDraw.Draw(c); n = max(2, min(len(N), n)); P = [(X(k), Y(N[k][1])) for k in range(n)]
    d.line(P[:LK + 1], fill=RED, width=9, joint='curve')
    if n > LK + 1: d.line(P[LK:], fill=GRN2, width=9, joint='curve')
    q = P[-1]; d.ellipse((q[0] - 14, q[1] - 14, q[0] + 14, q[1] + 14), fill=INK); return P
def nm(c, s, x, y, col): place(c, label(s, col), x, y)
def s1(c, t):
    place(c, label('SAME FUND. SAME SIP.', NAVY), 540, 220, 1, -1.5)
    d = ImageDraw.Draw(c); d.line((540, 320, 540, 1180), fill=INK, width=5); b = 6 * math.sin(t * 5)
    place(c, meena('cry', 'head'), 285, 850 + b); place(c, priya('happy', 'up' if t > at(0, 'Her friend') else 'down'), 795, 850 - b)
    sc, a = slam(t, -.3); place(c, stamp_c(f'-₹{ML:,.0f}', RED, 104, -4, 171), 285, 430, sc, 0, a); th = at(0, 'is up', -.1)
    if t > th: sc, a = slam(t, th); place(c, stamp_c(f'+₹{PG:,.0f}', GRN2, 104, 4, 57), 795, 430, sc, 0, a)
    else: place(c, text_img('?', 'anton', 190, INK), 795, 430, 1 + .05 * math.sin(t * 8))
    place(c, text_img('PANICKED', 'anton', 78, RED), 285, 1260); place(c, text_img('DID NOTHING', 'anton', 78, GRN2), 795, 1260)
    foot(c, ['Fictional people, real Nifty 50 closes, 1 Jan to 22 Dec 2026.'], 1400)
def s2(c, t):
    i = 1; place(c, label('MEET THE TWO', NAVY), 540, 215, pp(t, S[i] - .05), -1)
    for x, f, n, col in ((290, meena, 'MEENA', PINK), (790, priya, 'PRIYA', BLUE)):
        tk = at(i, n.title(), -.15)
        if t > tk: place(c, f('happy'), x, 640, pp(t, tk)); nm(c, n, x, 1000, col)
    tk = at(i, 'ten thousand', -.2)
    if t > tk:
        q = pp(t, tk); place(c, card(940, 330, (255, 222, 80)), 540, 1260, q, -.8)
        if q > .6: place(c, text_img('₹10,000 EVERY MONTH', 'anton', 96, INK), 540, 1200); place(c, text_img('Nifty 50 index fund, from 1 January 2026', 'osw5', 46, INK), 540, 1320)
    foot(c, ['Names are made up. The market numbers are real.'], 1500)
def s3(c, t):
    i = 2; place(c, label('THEN THE MARKET FALLS', RED), 540, 215, pp(t, S[i] - .05), -1.5); p = eio(prog(t, S[i] + .1, 3.0)); n = int((LK + 1) * p); P = chart(c, n)
    v = N[max(1, n - 1)][1]; place(c, text_img(f'NIFTY {v:,.0f}', 'anton', 120, INK), 540, 385)
    left(c, 'JAN', 'osw', 38, GREY, 100, 1115); 
    th = at(i, 'fifteen', -.2)
    if t > th: sc, a = slam(t, th); place(c, stamp_c(f'{(LOW / buys[0][1] - 1) * 100:.0f}% BY 8 OCTOBER', RED, 100, -4, 173), 540, 1290, sc, 0, a)
    foot(c, ['Nifty 50 closes, 1 Jan and 8 Oct 2026. Source: INDmoney.'], 1500)
def moneyrow(c, t, t0, y, l, v, col):
    if t < t0: return
    q = pp(t, t0); place(c, card(940, 170), 540, y, q)
    if q > .6: left(c, l, 'anton', 62, INK, 110, y, 480); right(c, v, 'anton', 88, col, 970, y, 440)
def s4(c, t):
    i = 3; place(c, label('MEENA', PINK), 540, 215, pp(t, S[i] - .05), -1); sh = 5 * math.sin(t * 34) if t > at(i, 'sells') else 0
    place(c, meena('cry' if t > at(i, 'sells') else 'wow', 'head'), 540 + sh, 580); ts = at(i, 'sells', -.2)
    if t > ts: sc, a = slam(t, ts); place(c, stamp_c('SIP STOPPED. ALL SOLD.', RED, 90, -5, 171), 540, 780, sc, 0, a)
    moneyrow(c, t, at(i, 'put in', -.2), 1010, 'SHE PUT IN', '₹90,000', INK); moneyrow(c, t, at(i, 'gets back', -.2), 1210, 'SHE GETS BACK', f'₹{MV:,.0f}', RED)
    tl = at(i, 'eighty two', .5)
    if t > tl: place(c, text_img(f'LOSS LOCKED: ₹{ML:,.0f}', 'anton', 84, RED), 540, 1385, pp(t, tl))
    foot(c, ['9 instalments, Jan to Sep. Sold at the 8 Oct close. Before costs and tax.'], 1520)
def s5(c, t):
    i = 4; place(c, label('PRIYA', BLUE), 540, 215, pp(t, S[i] - .05), -1); place(c, priya('happy'), 540, 580, 1 + .01 * math.sin(t * 4))
    for k, m in enumerate(('October', 'November', 'December')):
        tk = at(i, m, -.15)
        if t < tk: continue
        q = pp(t, tk, .3, 1.5); x = 210 + k * 330; place(c, card(300, 300), x, 1080, q, (-2, 1, -1)[k])
        if q > .6: place(c, text_img(m[:3].upper(), 'anton', 84, NAVY), x, 1010); place(c, text_img('₹10,000', 'anton', 58, GRN2), x, 1105); place(c, text_img('PAID', 'osw', 44, GREY), x, 1175)
    foot(c, ['Same amount, same date, every month.'], 1400, 36, 32)
def s6(c, t):
    i = 5; place(c, label('22 DECEMBER', GRN2), 540, 215, pp(t, S[i] - .05), -1); p = eio(prog(t, S[i] + .1, 2.4)); n = int(LK + (len(N) - LK) * p); chart(c, n); place(c, text_img(f'NIFTY {N[n - 1][1]:,.0f}', 'anton', 120, INK), 540, 385)
    left(c, 'MEENA SOLD HERE', 'osw', 38, RED, X(LK) - 360, Y(LOW) + 4)
    moneyrow(c, t, at(i, 'put in', -.2), 1240, 'PRIYA PUT IN', '₹1,20,000', INK); a = f'{PV:.0f}'; moneyrow(c, t, at(i, 'Today', -.1), 1430, 'NOW WORTH', f'₹1,{a[1:3]},{a[3:]}', GRN2)
    foot(c, ['12 instalments, index closes only, before costs, dividends and tax. INDmoney.'], 1570)
def s7(c, t):
    i = 6; place(c, label('THE LESSON', NAVY), 540, 215, pp(t, S[i] - .05), -1.5); t1 = at(i, 'The panic', -.15)
    place(c, text_img('THE FUND', 'anton', 150, INK), 540, 420, pp(t, S[i]))
    if t > S[i] + .7: q = prog(t, S[i] + .7, .4); marker_line(c, [(250, 440), (830, 405)], q, RED, 16)
    if t > t1: sc, a = slam(t, t1); place(c, stamp_c('THE PANIC', RED, 190, -4, 171), 540, 690, sc, 0, a)
    for k, (tx, tk) in enumerate((('Recovery is never guaranteed', at(i, 'Recovery', -.1)), ('Use money you won\'t need for years', at(i, 'invest only', -.1)), ('Keep an emergency fund first', at(i, 'invest only', 1.1)))):
        if t > tk:
            q = pp(t, tk); place(c, card(940, 150), 540, 980 + k * 180, q, (.6, -.6, .5)[k])
            if q > .6: place(c, fit(tx, 'osw', 54, INK, 860), 540, 980 + k * 180)
def s8(c, t):
    i = 7; place(c, label('NOVEMBER 2026, ALL INDIA', NAVY), 540, 215, pp(t, S[i] - .05), -1)
    d = ImageDraw.Draw(c)
    for k, (l, v, col) in enumerate((('SIPs ENDED', 50.87, RED), ('SIPs STARTED', 49.62, GRN2))):
        y = 470 + k * 270; p = eo(prog(t, S[i] + .15 + .25 * k, .9)); left(c, l, 'anton', 66, INK, 90, y - 80); d.rounded_rectangle((90, y - 25, 90 + int(880 * v / 52 * p) + 12, y + 95), 10, fill=col, outline=INK, width=5)
        if p > .5: place(c, text_img(f'{v} LAKH', 'anton', 82, CREAM), 330, y + 34)
    send(c, t, at(i, 'Send this', -.2), ['the friend who wants', 'to stop their SIP'], 1120)
    foot(c, ['AMFI, Nov 2026 (released 10 Dec). "Ended" includes SIPs that finished their term.', 'Fictional story, real index. Mutual funds carry market risk. Not investment advice.'], 1560, 36, 22)
R.scenes = [s1, s2, s3, s4, s5, s6, s7, s8]
R.slams = [0.0, at(0, 'is up', -.1), at(2, 'fifteen', -.2), at(3, 'sells', -.2), at(6, 'The panic', -.15)]
R.cues = [('pop', at(1, 'Meena', -.15)), ('pop', at(1, 'Priya', -.15)), ('kaching', at(1, 'ten thousand', -.1)), ('rumble', S[2] + .2), ('thud', at(2, 'fifteen', -.2)), ('thud', at(3, 'eighty two', .5))] + [('ding', at(4, m, -.1)) for m in ('October', 'November', 'December')] + [('riser', S[5] + .3), ('kaching', at(5, 'Today', 0)), ('pop', at(6, 'Recovery', -.1)), ('pop', at(6, 'invest only', -.1)), ('whoosh', at(7, 'Send this', 0))]
render = R.render; DUR = R.DUR; STARTS = R.STARTS; VO = R.VO; B = R.B; SH = R.SH; slam_times = R.slam_times
