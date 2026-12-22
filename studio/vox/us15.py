"""15 US stocks to save: what each does, price (21 Dec 2026 close) and 1-year change in USD. Female VO."""
from d22 import *
R = Reel('us15', 'US STOCK LIST'); at = R.at; S = R.STARTS
C = json.load(open(R.SH + 'closes.json'))
Q = [('AAPL', 'Apple', 'APPLE', 'iPhone, apps, services'), ('MSFT', 'Microsoft', 'MICROSOFT', 'Windows, Office, cloud'), ('GOOGL', 'Google', 'ALPHABET', 'Google, YouTube, Android'), ('AMZN', 'Amazon', 'AMAZON', 'Shopping, AWS cloud'), ('NVDA', 'Nvidia', 'NVIDIA', 'AI chips'),
     ('META', 'Meta', 'META', 'Instagram, WhatsApp'), ('NFLX', 'Netflix', 'NETFLIX', 'Movies and shows'), ('TSLA', 'Tesla', 'TESLA', 'Electric cars, batteries'), ('AVGO', 'Broadcom', 'BROADCOM', 'Network and AI chips'), ('MU', 'Micron', 'MICRON', 'Memory chips'),
     ('LLY', 'Eli Lilly', 'ELI LILLY', 'Diabetes, obesity drugs'), ('V', 'Visa', 'VISA', 'Card payments'), ('WMT', 'Walmart', 'WALMART', 'Supermarkets, Flipkart'), ('KO', 'Coca-Cola', 'COCA-COLA', 'Soft drinks'), ('BRK.B', 'Berkshire', 'BERKSHIRE B', 'Insurance, rail, stocks')]
def ch(s): return (C[s][-1][1] / C[s][0][1] - 1) * 100
for q in Q: assert C[q[0]][0][0] == '2025-12-22' and C[q[0]][-1][0] == '2026-12-21'
def rowimg(k):
    s, _, n, b = Q[k]; v = ch(s); return row(0, n, b, f'{s}  ${C[s][-1][1]:,.0f}', f'{v:+.0f}%', GRN2 if v > 0 else RED, tuple(x[1] for x in C[s]), '1 year')
def s1(c, t):
    place(c, label('1 YEAR, IN DOLLARS', NAVY), 540, 215, 1, -1.5)
    for y, s, n, col, tk in ((560, 'NVDA', 'NVIDIA', RED, -.4), (1040, 'MU', '???', GRN2, at(0, 'Another', -.2))):
        if t < tk: continue
        q = pp(t, tk); place(c, card(970, 440), 540, y, q, .5 if col == RED else -.5)
        if q < .6: continue
        v = [x[1] for x in C[s]]; p = eo(prog(t, tk + .2, 1.3)); m = max(2, int(len(v) * p)); lo, hi = min(v), max(v); d = ImageDraw.Draw(c)
        d.line([(500 + 480 * k / (len(v) - 1), y + 160 - 310 * (a - lo) / (hi - lo)) for k, a in enumerate(v)][:m], fill=col, width=11, joint='curve')
        left(c, n, 'anton', 92, INK, 90, y - 90); place(c, text_img(f'{ch(s) * p:+.0f}%', 'anton', 140, col), 275, y + 60)
    ts = at(0, 'Save these', -.2)
    if t > ts: SS.save_pulse(c, t, ts, 540, 1380, 'SAVE THIS')
    if t > ts + .4: place(c, text_img('15 US STOCKS, WHAT EACH ONE DOES', 'anton', 62, INK), 540, 1500, pp(t, ts + .4))
def board(i, ks, title, col):
    def f(c, t):
        place(c, label(title, col), 540, 215, pp(t, S[i] - .05), -1)
        for r, k in enumerate(ks):
            tk = at(i, Q[k][1], -.22)
            if t > tk: place(c, rowimg(k), 540, 400 + r * 236, pp(t, tk), (-.6, .5)[r % 2])
        foot(c, ['Price: 21 Dec 2026 close. Change from 22 Dec 2025, in US dollars.', 'Source: INDmoney. Past returns, not a promise. Not a buy/sell call.'], 1585)
    return f
def s5(c, t):
    i = 4; place(c, label('INVESTING FROM INDIA', NAVY), 540, 215, pp(t, S[i] - .05), -1)
    for k, (tk, a, b1, b2, col) in enumerate(((at(i, 'You can send', -.2), '1', '$250,000', 'the most you can send abroad a year (LRS)', BLUE), (at(i, 'above ten', -.2), '2', '20% TCS', 'collected on the part above ₹10 lakh a year', RED), (at(i, 'claim back', -.2), 'OK', 'NOT LOST', 'claim it back in your tax return', GRN2))):
        if t < tk: continue
        y = 480 + k * 370; q = pp(t, tk); place(c, card(960, 320), 540, y, q, (-.7, .6, -.4)[k])
        if q < .6: continue
        d = ImageDraw.Draw(c); d.ellipse((95, y - 85, 265, y + 85), fill=col, outline=INK, width=6); place(c, text_img(a, 'anton', 96, CREAM), 180, y); left(c, b1, 'anton', 118, col, 300, y - 45, 690); left(c, b2, 'osw5', 42, INK, 300, y + 80, 690)
    foot(c, ['Rules for FY 2026-27, per person. Rupee moves and taxes also change your return.', 'Sources: Marketcalls (27 Nov 2026), Navia (18 Dec 2026).'], 1500, 36, 23)
def s6(c, t):
    i = 5; place(c, label('ALL 15 ON ONE PAGE', NAVY), 540, 200, pp(t, S[i] - .05), -1); place(c, card(980, 830), 540, 690, pp(t, S[i], .3, 1.1)); d = ImageDraw.Draw(c)
    for k, q in enumerate(sorted(Q, key=lambda q: -ch(q[0]))):
        if t < S[i] + .15 + .06 * k: continue
        x = 80 + (k // 8) * 475; y = 330 + (k % 8) * 100; v = ch(q[0]); left(c, q[2], 'anton', 50, INK, x, y, 290); right(c, f'{v:+.0f}%', 'anton', 52, GRN2 if v > 0 else RED, x + 440, y)
    d.line((542, 300, 542, 1070), fill=(210, 202, 188), width=4)
    send(c, t, at(i, 'Send this', -.2), ['the friend who wants', 'to buy US stocks'], 1265)
    foot(c, ['I may hold some of the stocks named. Not a buy/sell call. Education only.'], 1672, 34, 23)
R.scenes = [s1, board(1, range(0, 5), 'THE GIANTS', NAVY), board(2, range(5, 10), 'THE MOVERS', ORG), board(3, range(10, 15), 'EVERYDAY NAMES', TEAL), s5, s6]
R.slams = [0.0, at(0, 'Another', -.2)]
R.cues = [('kaching', at(0, 'nearly tripled', 0)), ('ding', at(0, 'Save these', -.1))] + [('pop', at(1 + k // 5, Q[k][1], -.22)) for k in range(15)] + [('kaching', at(2, 'one hundred', 0)), ('pop', at(4, 'You can send', -.2)), ('thud', at(4, 'above ten', -.2)), ('ding', at(4, 'claim back', -.2)), ('whoosh', at(5, 'Send this', 0))]
render = R.render; DUR = R.DUR; STARTS = R.STARTS; VO = R.VO; B = R.B; SH = R.SH; slam_times = R.slam_times
