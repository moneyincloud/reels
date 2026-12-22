"""2027 money plan: 12 months, 12 money jobs, one page. Female VO. Dates: guides/money-calendar-2027.md"""
from d22 import *
R = Reel('plan2027', '2027 MONEY PLAN'); at = R.at; S = R.STARTS
COLM = [BLUE, PINK, GRN2, ORG, TEAL, RED, NAVY, GOLD, BLUE, PINK, GRN2, RED]
J = [('JAN', 'LIST EVERY PAYMENT', 'EMIs, SIPs, subscriptions', 'January', 'List payments'), ('FEB', 'EMERGENCY FUND', 'start with 1 month, aim for 6', 'February', 'Emergency fund'),
     ('MAR', 'FINISH TAX SAVING', 'last date: 31 March', 'March', 'Tax saving, 31st'), ('APR', 'RAISE SIP BY 10%', 'the most powerful job here', 'April', 'SIP +10%'),
     ('MAY', 'CHECK YOUR COVER', 'term plan and health plan', 'May', 'Insurance check'), ('JUN', 'CLEAR THE CARD', 'pay the full bill, not the minimum', 'June', 'Clear the card'),
     ('JUL', 'FILE YOUR ITR', 'salaried: due 31 July', 'July', 'File ITR, 31st'), ('AUG', 'ADD A NOMINEE', 'bank, demat, PF, insurance', 'August', 'Add nominees'),
     ('SEP', 'CREDIT SCORE', 'one free full report a year', 'September', 'Credit score'), ('OCT', 'DIWALI BUDGET', 'fix it before you shop', 'October', 'Diwali budget'),
     ('NOV', 'REBALANCE', 'back to your planned mix', 'November', 'Rebalance'), ('DEC', 'OWN MINUS OWE', 'write your net worth', 'December', 'Net worth')]
r = .01; FLAT = sum(1e4 * (1 + r) ** (240 - m) for m in range(240)); STEP = sum(1e4 * 1.1 ** (m // 12) * (1 + r) ** (240 - m) for m in range(240))
PF = 1e4 * 240; PS = sum(1e4 * 1.1 ** (m // 12) for m in range(240))
@functools.lru_cache(None)
def page(k, w=290, h=250, done=False):
    m, _, _, _, short = J[k]; im = card(w, h).copy(); d = ImageDraw.Draw(im); ox = (im.size[0] - w) // 2; oy = (im.size[1] - h) // 2
    d.rectangle((ox, oy, ox + w, oy + 84), fill=COLM[k]); t = text_img(m, 'anton', 62, CREAM); im.alpha_composite(t, (ox + (w - t.size[0]) // 2, oy + 42 - t.size[1] // 2))
    for x in (0.25, 0.75): d.ellipse((ox + w * x - 9, oy + 6, ox + w * x + 9, oy + 24), fill=INK)
    ws = short.split(' '); ln = [short] if text_w(short, 'osw', 38) < w - 30 else [' '.join(ws[:-1]), ws[-1]]
    for j, l in enumerate(ln):
        x = fit(l, 'osw', 40, INK, w - 24); im.alpha_composite(x, (ox + (w - x.size[0]) // 2, int(oy + 84 + (h - 84) / 2 + (j - (len(ln) - 1) / 2) * 52 - x.size[1] / 2)))
    return im
@functools.lru_cache(None)
def big(k):
    m, title, sub, _, _ = J[k]; im = card(960, 350).copy(); d = ImageDraw.Draw(im); ox = (im.size[0] - 960) // 2; oy = (im.size[1] - 350) // 2; cy = oy + 175
    d.rectangle((ox, oy, ox + 250, oy + 350), fill=COLM[k]); t = text_img(m, 'anton', 118, CREAM); im.alpha_composite(t, (ox + 125 - t.size[0] // 2, cy - t.size[1] // 2))
    left(im, title, 'anton', 80, INK, ox + 285, cy - 45, 555); left(im, sub, 'osw5', 42, GREY, ox + 285, cy + 58, 555)
    d.rounded_rectangle((ox + 868, cy - 36, ox + 940, cy + 36), 10, outline=INK, width=6); return im
def tick(c, x, y, p):
    if p <= 0: return
    P = [(x - 24, y), (x - 6, y + 22), (x + 34, y - 34)]; d = ImageDraw.Draw(c); q = clamp(p * 2); d.line([P[0], (P[0][0] + (P[1][0] - P[0][0]) * q, P[0][1] + (P[1][1] - P[0][1]) * q)], fill=GRN2, width=14)
    if p > .5: q = p * 2 - 1; d.line([P[1], (P[1][0] + (P[2][0] - P[1][0]) * q, P[1][1] + (P[2][1] - P[1][1]) * q)], fill=GRN2, width=14)
def grid(c, t, f, y0=520, dy=280):
    for k in range(12): place(c, page(k), 205 + (k % 3) * 335, y0 + (k // 3) * dy, f(k), (-1.2, .8, -.6, 1)[k % 4])
def s1(c, t):
    place(c, label('SAVE FOR 1 JANUARY', RED), 540, 200, 1, -1.5); place(c, text_img('12 MONTHS. 12 MONEY JOBS.', 'anton', 92, INK), 540, 310)
    grid(c, t, lambda k: pp(t, -0.25 + 0.09 * k, .3, 1.4) if t > -0.25 + 0.09 * k else 0, 500, 268)
    ts = at(0, 'one page', -0.3)
    if t > ts: sc, a = slam(t, ts); place(c, stamp_c('YOUR 2027 PLAN', RED, 116, -3, 171), 540, 1540, sc, 0, a)
def quarter(i, ks, title):
    def f(c, t):
        place(c, label(title, NAVY), 540, 215, pp(t, S[i] - .05), -1)
        for r_, k in enumerate(ks):
            tk = at(i, J[k][3], -.2)
            if t < tk: continue
            y = 480 + r_ * 400; place(c, big(k), 540, y, pp(t, tk), (-.8, .6, -.5)[r_]); tick(c, 540 + 424, y, prog(t, tk + 1.1, .3))
    return f
def s6(c, t):
    i = 5; place(c, label('WHY APRIL MATTERS', ORG), 540, 215, pp(t, S[i] - .05), -1.5); place(c, text_img('₹10,000 A MONTH, 20 YEARS', 'anton', 80, INK), 540, 335)
    base = 1330; d = ImageDraw.Draw(c); mx = 780
    for x, v, col, tk, a, b in ((300, FLAT, GREY, at(i, 'could become', -.1), 'SAME SIP', f'you put in ₹{PF / 1e5:.0f} lakh'), (780, STEP, GRN2, at(i, 'Raise it', .3), '+10% EVERY YEAR', f'you put in ₹{PS / 1e5:.0f} lakh')):
        if t < tk: continue
        p = eo(prog(t, tk, 1.3)); h = max(4, int(mx * v / STEP * p)); d.rounded_rectangle((x - 140, base - h, x + 140, base), 12, fill=col, outline=INK, width=6)
        place(c, text_img(f'₹{v * p / 1e7:.1f} CR', 'anton', 100, INK), x, base - h - 65); place(c, text_img(a, 'anton', 58, col if col != GREY else INK), x, base + 55); place(c, text_img(b, 'osw5', 40, GREY), x, base + 115)
    d.line((80, base, 1000, base), fill=INK, width=6)
    foot(c, ['Assumes 12% a year, compounded monthly. Illustration only, not guaranteed.', 'Market returns can be lower or negative. The step-up line also invests more.'], 1540, 36, 25)
def s7(c, t):
    i = 6; q = pp(t, S[i] - .05, .3, 1.1)
    place(c, text_img('MY 2027 MONEY PLAN', 'anton', 92, INK), 540, 210); grid(c, t, lambda k: 1, 395, 268)
    SS.save_pulse(c, t, at(i, 'Save', -.1), 540, 1400, 'SAVE THIS')
    ts = at(i, 'send it', -.2)
    if t > ts:
        place(c, card(960, 130, (255, 222, 80)), 540, 1545, pp(t, ts), -.8)
        if pp(t, ts) > .6: place(c, fit('send to the friend who says "this year I will save"', 'mark', 44, NAVY, 900), 540, 1545, 1, -.8)
    foot(c, ['Check due dates again before each one. Not financial advice. Education only.'], 1645, 34, 23)
R.scenes = [s1, quarter(1, [0, 1, 2], 'JANUARY TO MARCH'), quarter(2, [3, 4, 5], 'APRIL TO JUNE'), quarter(3, [6, 7, 8], 'JULY TO SEPTEMBER'), quarter(4, [9, 10, 11], 'OCTOBER TO DECEMBER'), s6, s7]
R.slams = [at(0, 'one page', -.3)]
R.cues = [('pop', max(0, -.25 + .09 * k)) for k in range(12)] + [('pop', at(1 + k // 3, J[k][3], -.2)) for k in range(12)] + [('ding', at(1 + k // 3, J[k][3], .95)) for k in range(12)] + [('riser', at(5, 'Raise it', -.4)), ('kaching', at(5, 'two crore', 0)), ('ding', at(6, 'Save', 0)), ('whoosh', at(6, 'send it', 0))]
render = R.render; DUR = R.DUR; STARTS = R.STARTS; VO = R.VO; B = R.B; SH = R.SH; slam_times = R.slam_times
