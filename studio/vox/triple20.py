"""20 Indian stocks that tripled in 2026 (31 Dec 2025 -> 22 Dec 2026 close, INDmoney). Male VO."""
from d22 import *
R = Reel('triple20', '2026 LIST'); at = R.at; S = R.STARTS
C = json.load(open(R.SH + 'closes.json'))
Q = [  # descending rank; id, spoken cue, name, business
 ('INDS02594', 'Sigma', 'SIGMA ADVANCED', 'Defence, aerospace parts'), ('INDS01977', 'Sterlite', 'STERLITE TECH', 'Optical fibre cables'),
 ('INDS31747', 'Prizor', 'PRIZOR VIZTECH', 'CCTV cameras (SME stock)'), ('INDS01127', 'Bliss', 'BLISS GVS PHARMA', 'Medicines'),
 ('INDS00129', 'Keltech', 'KELTECH ENERGIES', 'Industrial explosives'), ('INDS00876', 'Cupid', 'CUPID', 'Condoms, personal care'),
 ('INDS34596', 'Standard', 'STANDARD ENGG', 'Pharma factory equipment'), ('INDS02555', 'NIN', 'NINTEC SYSTEMS', 'IT services'),
 ('INDS03410', 'Kwality', 'KWALITY PHARMA', 'Medicines'), ('INDS02882', 'Ind-Swift', 'IND-SWIFT LABS', 'Pharma'),
 ('INDS00578', 'Menon', 'MENON BEARINGS', 'Engine bearings'), ('INDS00877', 'Fredun', 'FREDUN PHARMA', 'Medicines'),
 ('INDS01927', 'T B Z', 'TBZ', 'Jewellery stores'), ('INDS37202', 'Monolithisch', 'MONOLITHISCH', 'Furnace lining (SME stock)'),
 ('INDS03044', 'Sansera', 'SANSERA ENGG', 'Auto, aerospace parts'), ('INDS40312', 'K S H', 'KSH INTERNATIONAL', 'Winding wires'),
 ('INDS00467', 'Kabra', 'KABRA EXTRUSION', 'Plastic pipe machines'), ('INDS39156', 'Rubicon', 'RUBICON RESEARCH', 'Medicines, exports'),
 ('INDS32000', 'Utssav', 'UTSSAV CZ GOLD', 'Gold jewellery (SME stock)'), ('INDS04084', 'M TAR', 'MTAR TECH', 'Nuclear, space, energy parts')]
def money(v): return f'₹{v:,.0f}'
def ret(i): c = C[i]; return (c[-1][1] / c[0][1] - 1) * 100
_r = [ret(q[0]) for q in Q]; assert _r == sorted(_r, reverse=True) and min(_r) >= 200, _r
STL = C['INDS01977']; PEAK = max(x[2] for x in STL); NOW = STL[-1][1]
COL = [GRN2, TEAL, NAVY, ORG]
def rowimg(k):
    i, _, n, b = Q[k]; c = C[i]; v = tuple(x[1] for x in c[::6]) + (c[-1][1],)
    return row(k + 1, n, b, f'{money(c[0][1])} to {money(c[-1][1])}', f'+{_r[k]:.0f}%', GRN2, v)
def s1(c, t):
    a = C[Q[0][0]]; end = 1e5 * a[-1][1] / a[0][1]; p = eo(prog(t, 0.0, 1.5)); p = max(p, 0.12)
    place(c, label('1 JAN TO 22 DEC 2026', NAVY), 540, 220, 1, -1.5)
    place(c, text_img('₹1 LAKH BECAME', 'anton', 104, INK), 540, 380)
    im = Image.new('RGBA', (900, 430), (0, 0, 0, 0)); d = ImageDraw.Draw(im); v = [x[1] for x in a]; n = max(2, int(len(v) * p)); lo, hi = min(v), max(v)
    pts = [(20 + 860 * k / (len(v) - 1), 400 - 370 * (y - lo) / (hi - lo)) for k, y in enumerate(v)][:n]
    d.polygon(pts + [(pts[-1][0], 415), (20, 415)], fill=GRN2 + (45,)); d.line(pts, fill=GRN2, width=12, joint='curve'); q = pts[-1]; d.ellipse((q[0] - 18, q[1] - 18, q[0] + 18, q[1] + 18), fill=RED)
    place(c, card(960, 480), 540, 930, 1, 0.5); place(c, im, 540, 930)
    val = 1e5 * v[n - 1] / v[0] / 1e5; place(c, text_img(f'₹{val:.1f} LAKH', 'anton', 190, GRN2), 540, 575)
    ts = at(0, 'nineteen', -0.2)
    if t > ts:
        sc, al = slam(t, ts); place(c, stamp_c('+19 MORE THAT TRIPLED', RED, 88, -3, 171), 540, 1300, sc, 0, al)
    if t > ts + 0.7: SS.save_pulse(c, t, ts + 0.7, 540, 1480, 'SAVE THIS')
def board(i, ks, title):
    def f(c, t):
        place(c, label(title, COL[i - 1]), 540, 215, pp(t, S[i] - 0.05), -1)
        for r, k in enumerate(ks):
            tk = at(i, Q[k][1], -0.22)
            if t > tk: place(c, rowimg(k), 540, 400 + r * 236, pp(t, tk), (-0.6, 0.5)[r % 2])
        foot(c, ['31 Dec 2025 close to 22 Dec 2026 close. Source: INDmoney.', 'Past returns, not a promise. Not a buy/sell call.'], 1585)
    return f
def s6(c, t):
    i = 5; place(c, label('THE CATCH', RED), 540, 215, pp(t, S[i] - 0.05), -1.5)
    place(c, text_img('STERLITE TECH IN 2026', 'anton', 78, INK), 540, 330)
    place(c, card(980, 560), 540, 690, pp(t, S[i], 0.3, 1.1), 0.4)
    v = [x[1] for x in STL]; p = eo(prog(t, S[i] + 0.2, 2.6)); n = max(2, int(len(v) * p)); lo, hi = 60, PEAK
    X = lambda k: 90 + 900 * k / (len(v) - 1); Y = lambda y: 930 - 450 * (y - lo) / (hi - lo)
    pk = max(range(len(v)), key=lambda k: v[k]); d = ImageDraw.Draw(c); pts = [(X(k), Y(v[k])) for k in range(n)]
    d.line(pts[:pk + 1], fill=GRN2, width=11, joint='curve')
    if n > pk + 1: d.line(pts[pk:], fill=RED, width=11, joint='curve')
    q = pts[-1]; d.ellipse((q[0] - 16, q[1] - 16, q[0] + 16, q[1] + 16), fill=INK)
    left(c, f'JAN ₹{v[0]:.0f}', 'osw', 38, INK, 100, 815)
    if n > pk: right(c, f'6 OCT PEAK ₹{PEAK:,.0f}', 'osw', 42, INK, X(pk) - 24, Y(PEAK) + 24)
    if p > 0.97: right(c, f'₹{NOW:.0f}', 'osw', 44, RED, 985, Y(NOW) + 52)
    th = at(i, 'halved', -0.2)
    if t > th: sc, a = slam(t, th); place(c, stamp_c(f'{(NOW / PEAK - 1) * 100:.0f}% FROM THE TOP', RED, 92, -4, 173), 540, 1090, sc, 0, a)
    tl = at(i, 'One lakh', -0.2)
    if t > tl:
        q = pp(t, tl); place(c, card(940, 250, (255, 222, 80)), 540, 1370, q, 0.8)
        if q > .6:
            place(c, text_img('₹1 LAKH PUT IN AT THE TOP', 'anton', 58, INK), 540, 1305)
            if t > at(i, 'fifty one', -0.3): place(c, text_img(f'IS NOW ₹{1e5 * NOW / PEAK / 1000:.0f},000', 'anton', 104, RED), 540, 1412, pp(t, at(i, 'fifty one', -0.3)))
    foot(c, ['STERLITE TECH, INDmoney daily prices. Peak = intraday high, 6 Oct 2026.'], 1585)
def s7(c, t):
    i = 6; place(c, label('HOW RARE IS IT?', NAVY), 540, 215, pp(t, S[i] - 0.05), -1)
    place(c, card(900, 580), 540, 590, pp(t, S[i], 0.3, 1.1)); d = ImageDraw.Draw(c); tf = at(i, 'only five', -0.1)
    hot = {37, 128, 246, 333, 451}
    for k in range(500):
        x = 132 + (k % 25) * 34; y = 340 + (k // 25) * 26
        on = k in hot and t > tf; r = 15 if on else 8
        d.ellipse((x - r, y - r, x + r, y + r), fill=RED if on else (196, 188, 174))
    if t > tf: sc, a = slam(t, tf); place(c, stamp_c('ONLY 5 OF THE NIFTY 500', RED, 84, -3, 57), 540, 960, sc, 0, a)
    send(c, t, at(i, 'Send this', -0.2), ['the friend who chases', 'winners after the rally'], 1200)
    foot(c, ['Nifty 500 count: Oquilia, 21 Dec 2026. Our 20 are stocks we checked,', 'not a full-market ranking. Very thinly traded names left out.', 'I may hold some stocks named, incl. Cupid. Not a buy/sell call. Education only.'], 1602, 34, 22)
R.scenes = [s1, board(1, [19, 18, 17, 16, 15], '20 TO 16'), board(2, [14, 13, 12, 11, 10], '15 TO 11'), board(3, [9, 8, 7, 6, 5], '10 TO 6'), board(4, [4, 3, 2, 1, 0], 'THE TOP 5'), s6, s7]
R.slams = [at(0, 'nineteen', -0.2), at(5, 'halved', -0.2), at(6, 'only five', -0.1)]
R.cues = [('kaching', 1.4)] + [('pop', at(1 + (19 - k) // 5, Q[k][1], -0.22)) for k in range(20)] + [('kaching', at(4, 'Sigma', -0.1)), ('rumble', S[5]), ('thud', at(5, 'fifty one', -0.3)), ('whoosh', at(6, 'Send this', 0))]
render = R.render; DUR = R.DUR; STARTS = R.STARTS; VO = R.VO; B = R.B; SH = R.SH; slam_times = R.slam_times
