"""4,289 Indian stocks, 215 more than doubled in 2026 (Moneycontrol, 22 Dec 2026) + the 21 Nifty 500 names (INDmoney closes). Male VO."""
from d22 import *
R = Reel('count215', '2026 COUNT'); at = R.at; S = R.STARTS
C = json.load(open(R.SH + 'closes.json'))
TOTAL, UP, DOWN = 4289, 215, round(4289 * .64)
Q = [('INDS01977', 'Sterlite', 'STERLITE TECH', 'Optical fibre cables'), ('INDS00876', 'Cupid', 'CUPID', 'Condoms, personal care'), ('INDS03044', 'Sansera', 'SANSERA ENGG', 'Auto, aerospace parts'), ('INDS39156', 'Rubicon', 'RUBICON RESEARCH', 'Medicines, exports'), ('INDS04084', 'M TAR', 'MTAR TECH', 'Nuclear, space, energy parts'), ('INDS36409', 'Ather', 'ATHER ENERGY', 'Electric scooters'), ('INDS00603', 'Welspun Corp', 'WELSPUN CORP', 'Steel pipes'),
 ('INDS38032', 'C P Plus', 'ADITYA INFOTECH', 'CP Plus CCTV cameras'), ('INDS01602', 'Acutaas', 'ACUTAAS CHEM', 'Pharma chemicals'), ('INDS04110', 'Laurus', 'LAURUS LABS', 'Medicines'), ('INDS00962', 'H F C L', 'HFCL', 'Telecom cables, gear'), ('INDS28433', 'INOX', 'INOX INDIA', 'Cryogenic tanks'), ('INDS34200', 'Sai Life', 'SAI LIFE SCIENCES', 'Drug research services'), ('INDS04159', 'Aether', 'AETHER INDUSTRIES', 'Speciality chemicals'),
 ('INDS04234', 'Syrma', 'SYRMA SGS', 'Electronics maker'), ('INDS01210', 'Aegis', 'AEGIS LOGISTICS', 'Gas and liquid terminals'), ('INDS03907', 'Black Box', 'BLACK BOX', 'IT, data centre services'), ('INDS03016', 'Divi', "DIVI'S LABS", 'Medicine ingredients'), ('INDS02929', 'Sona', 'SONA BLW', 'EV and auto parts'), ('INDS04094', 'Data', 'DATA PATTERNS', 'Defence electronics'), ('INDS00478', 'Welspun Living', 'WELSPUN LIVING', 'Towels, bedsheets')]
_r = [(C[q[0]][-1][1] / C[q[0]][0][1] - 1) * 100 for q in Q]
assert _r == sorted(_r, reverse=True) and min(_r) >= 100 and all(c[0][0] == '2025-12-31' and c[-1][0] == '2026-12-22' for c in C.values()), _r
def off(i): c = C[i]; return (c[-1][1] / max(x[2] for x in c) - 1) * 100
@functools.lru_cache(None)
def crow(k):
    i, _, n, b = Q[k]; c = C[i]; im = card(976, 152).copy(); d = ImageDraw.Draw(im); ox = (im.size[0] - 976) // 2; cy = im.size[1] // 2
    d.rounded_rectangle((ox + 14, cy - 58, ox + 94, cy + 58), 12, fill=NAVY); r = text_img(str(k + 1), 'anton', 52, CREAM); im.alpha_composite(r, (ox + 54 - r.size[0] // 2, cy - r.size[1] // 2))
    left(im, n, 'anton', 52, INK, ox + 114, cy - 28, 440); left(im, b, 'osw5', 33, GREY, ox + 114, cy + 34, 440)
    spark(im, [x[1] for x in c[::6]] + [c[-1][1]], ox + 580, cy - 45, 150, 90, GRN2); right(im, f'+{int(_r[k] + .5)}%', 'anton', 68, GRN2, ox + 956, cy, 200); return im
NC = 65; PITCH = 14
@functools.lru_cache(None)
def dots(kind):
    im = Image.new('RGBA', (NC * PITCH, 66 * PITCH), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = random.Random(7); o = list(range(TOTAL)); r.shuffle(o); up = set(o[:UP]); dn = set(o[UP:UP + DOWN])
    for k in range(TOTAL):
        x = (k % NC) * PITCH + 7; y = (k // NC) * PITCH + 7
        if kind == 'all': d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(120, 112, 102))
        elif kind == 'down': d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=RED if k in dn else (190, 182, 168))
        elif k in up: d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(20, 150, 80), outline=INK)
        else: d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(205, 198, 184))
    return im
def field(c, a, b, p, y=905):
    place(c, card(970, 984), 540, y); x0, y0 = 540 - NC * PITCH // 2, y - 33 * PITCH; H_ = 66 * PITCH; cut = int(H_ * clamp(p))
    if cut < H_: s_ = dots(a).crop((0, cut, NC * PITCH, H_)); c.alpha_composite(s_, (x0, y0 + cut))
    if cut > 0: c.alpha_composite(dots(b).crop((0, 0, NC * PITCH, cut)), (x0, y0))
def s1(c, t):
    place(c, label('INDIA, 2026', NAVY), 540, 190, 1, -1.5); v = int(TOTAL * max(.35, eo(prog(t, 0, 1.1)))); place(c, text_img(f'{v:,} STOCKS', 'anton', 116, INK), 540, 322); field(c, 'all', 'all', 1)
    ts = at(0, 'Guess', -.2)
    if t > ts: sc, a = slam(t, ts); place(c, card(960, 250, (255, 222, 80)), 540, 905, sc, -3, a); place(c, stamp_c('HOW MANY DOUBLED?', RED, 98, -3, 171), 540, 900, sc, 0, a)
    foot(c, ['Every dot is one stock'], 1455, 36, 36)
def s2(c, t):
    i = 1; place(c, label('THE BAD NEWS FIRST', RED), 540, 190, pp(t, S[i] - .05), -1.5); tk = at(i, 'About', -.1); p = eio(prog(t, tk, 1.6)); place(c, text_img(f'{64 * p:.0f}% ARE DOWN', 'anton', 116, RED), 540, 322); field(c, 'all', 'down', p)
    foot(c, ['64% of 4,289 stocks are in the red this year.', 'Moneycontrol / SquawkNews, 22 Dec 2026'], 1455, 42, 30)
def s3(c, t):
    i = 2; place(c, label('AND THE WINNERS', GRN2), 540, 190, pp(t, S[i] - .05), -1.5); p = eio(prog(t, S[i] + .1, 1.3)); place(c, text_img(f'ONLY {int(UP * p)} DOUBLED', 'anton', 116, GRN2), 540, 322); field(c, 'down', 'up', p)
    ts = at(i, 'one in', -.25)
    if t > ts: sc, a = slam(t, ts); place(c, stamp_c('1 IN 20', RED, 190, -5, 171), 540, 905, sc, 0, a)
    foot(c, ['215 of 4,289 rose more than 100% in 2026. In 2025 it was 141.', 'Moneycontrol / SquawkNews, 22 Dec 2026'], 1455, 42, 30)
def board(i, ks, title, col):
    def f(c, t):
        place(c, label(title, col), 540, 200, pp(t, S[i] - .05), -1)
        if i == 3 and t < at(3, 'Here is', 0):
            place(c, text_img('NIFTY 500', 'anton', 170, INK), 540, 560, pp(t, S[3])); ts = at(3, 'just twenty', -.2)
            if t > ts: sc, a = slam(t, ts); place(c, stamp_c('ONLY 21', RED, 250, -4, 171), 540, 900, sc, 0, a)
            return
        for r, k in enumerate(ks):
            tk = at(i, Q[k][1], -.2)
            if t > tk: place(c, crow(k), 540, 345 + r * 172, pp(t, tk), (-.5, .4)[r % 2])
        foot(c, ['Nifty 500 stocks. 31 Dec 2025 close to 22 Dec 2026 close. Source: INDmoney.', 'Past returns, not a promise. Not a buy/sell call.'], 1530)
    return f
def s7(c, t):
    i = 6; place(c, label('LOOK CLOSER', RED), 540, 205, pp(t, S[i] - .05), -1.5); place(c, text_img('HOW FAR BELOW THE PEAK?', 'anton', 92, INK), 540, 320)
    for r, (k, nm, ph) in enumerate(((10, 'HFCL', 'H F C L'), (0, 'STERLITE TECH', 'Sterlite'))):
        tk = at(i, ph, -.2)
        if t < tk: continue
        y = 650 + r * 510; place(c, card(976, 470), 540, y, pp(t, tk), (.4, -.4)[r])
        if pp(t, tk) < .6: continue
        cc = C[Q[k][0]]; v = [x[1] for x in cc]; p = eo(prog(t, tk + .1, 1.4)); n = max(2, int(len(v) * p)); lo, hi = min(v), max(v); pk = v.index(hi); d = ImageDraw.Draw(c)
        P = [(90 + 530 * j / (len(v) - 1), y + 190 - 270 * (a - lo) / (hi - lo)) for j, a in enumerate(v)][:n]; d.line(P[:pk + 1], fill=GRN2, width=9, joint='curve')
        if n > pk + 1: d.line(P[pk:], fill=RED, width=9, joint='curve')
        left(c, nm, 'anton', 70, INK, 90, y - 172, 520); right(c, f'+{int(_r[k] + .5)}%', 'anton', 100, GRN2, 990, y - 95); right(c, 'this year', 'osw5', 36, GREY, 990, y - 30)
        if p > .8: right(c, f'{off(Q[k][0]):.0f}%', 'anton', 120, RED, 990, y + 75); right(c, 'from the 2026 peak', 'osw5', 36, GREY, 990, y + 160)
    foot(c, ['22 Dec 2026 close against the highest price of 2026. Source: INDmoney.'], 1450)
def s8(c, t):
    i = 7; place(c, label('SAVE THE COUNT', NAVY), 540, 205, pp(t, S[i] - .05), -1); place(c, card(976, 760), 540, 670, pp(t, S[i], .3, 1.1))
    for k, (a, b, col) in enumerate((('STOCKS IN ALL', '4,289', INK), ('DOWN THIS YEAR', '64%', RED), ('MORE THAN DOUBLED', '215', GRN2), ('IN THE NIFTY 500', '21', GRN2))):
        if t > S[i] + .15 + .16 * k: y = 385 + k * 190; left(c, a, 'anton', 68, INK, 100, y, 600); right(c, b, 'anton', 120, col, 985, y)
        if k: ImageDraw.Draw(c).line((100, 290 + k * 190, 980, 290 + k * 190), fill=(212, 204, 190), width=4)
    send(c, t, at(i, 'send it', -.2), ['the friend who thinks', 'every stock is going up'], 1240)
    foot(c, ['Counts: Moneycontrol / SquawkNews, 22 Dec 2026. Nifty 500: Oquilia, INDmoney.', 'I may hold some stocks named, incl. Cupid. Not a buy/sell call. Education only.'], 1625, 34, 22)
R.scenes = [s1, s2, s3, board(3, range(20, 13, -1), '21 TO 15', TEAL), board(4, range(13, 6, -1), '14 TO 8', ORG), board(5, range(6, -1, -1), 'THE TOP 7', GRN2), s7, s8]
R.slams = [at(0, 'Guess', -.2), at(2, 'one in', -.25), at(3, 'just twenty', -.2)]
R.cues = [('rumble', S[1] + .2), ('riser', S[2]), ('kaching', S[2] + 1.4)] + [('pop', at(3 + (20 - k) // 7, Q[k][1], -.2)) for k in range(21)] + [('kaching', at(5, 'Sterlite', 0)), ('thud', at(6, 'thirty eight', 0)), ('thud', at(6, 'forty nine', 0)), ('ding', at(7, 'Save', 0)), ('whoosh', at(7, 'send it', 0))]
render = R.render; DUR = R.DUR; STARTS = R.STARTS; VO = R.VO; B = R.B; SH = R.SH; slam_times = R.slam_times
