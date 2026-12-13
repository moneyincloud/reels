"""How to spot a multibagger: 6 checks, 60 stocks screened, 20 passed (PCJ paper collage, male VO)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, typed, drop, warn_icon, receipt
from fridge import follow_btn
import saveshare as SS
import suzlon as SZ
import tea as TEA

SH = ROOT + _os.environ.get('LDIR', 'mb20') + '/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
CL = json.load(open(ROOT + 'mb20/closes.json'))
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.8
B = STARTS[1:]
NAVY = (30, 60, 120); BLUE = (40, 100, 200); GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30)
SOFT = (252, 250, 244); PURP = (120, 70, 170)
label = TEA.label
SRC = 'Screener.in, 12-13 Dec 2026 · 3-yr sales growth FY23-FY26'


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def src(c, t, txt, t0, y=1720, col=GREY):
    if t > t0: place_text(c, txt, 'type', 24, col, 540, y, t, None, t0, 'fade', track=1)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def spark(c, pts, p, col, w=12):
    n = len(pts) - 1; f = p * n; k = int(f); out = pts[:k + 1]
    if k < n: a, b = pts[k], pts[k + 1]; fr = f - k; out = out + [(a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr)]
    if len(out) >= 2: stroke(c, out, w, col)


# six checks: number, short label, threshold, colour
CHECKS = [
 ('1', 'SMALL SIZE', 'MCAP < ₹20,000 CR', BLUE),
 ('2', 'SALES GROWTH', '15%+ A YEAR, 3 YRS', GRN),
 ('3', 'RETURN ON CAPITAL', 'ROCE 20%+', RED),
 ('4', 'LOW DEBT', 'DEBT < 0.4x EQUITY', TEAL),
 ('5', 'PROMOTERS OWN', '50% OR MORE', NAVY),
 ('6', 'FAIR PRICE', 'P/E UNDER 50', ORG),
]

# name (spoken phrase), display, 3-yr sales CAGR %, ROCE %, P/E
STK = [
 ('Manorama', 'MANORAMA INDUSTRIES', 57, 35, 40),
 ('Balu Forge', 'BALU FORGE', 50, 23, 22),
 ('Shilchar', 'SHILCHAR TECH', 33, 51, 24),
 ('Indo Tech', 'INDO TECH TRANSFORMERS', 28, 40, 23),
 ('Tips Music', 'TIPS MUSIC', 26, 118, 43),
 ('Ajax', 'AJAX ENGINEERING', 22, 24, 29),
 ('Transformers and', 'TRANSFORMERS & RECTIFIERS', 22, 23, 29),
 ('Supriya', 'SUPRIYA LIFESCIENCE', 22, 25, 32),
 ('Tinna', 'TINNA RUBBER', 22, 23, 26),
 ('Triveni', 'TRIVENI TURBINE', 20, 34, 47),
 ('Interarch', 'INTERARCH BUILDING', 19, 24, 20),
 ('Newgen', 'NEWGEN SOFTWARE', 17, 25, 17),
 ('Ahluwalia', 'AHLUWALIA CONTRACTS', 17, 20, 17),
 ('e Clerx', 'ECLERX SERVICES', 16, 34, 20),
 ('Vesuvius', 'VESUVIUS INDIA', 16, 21, 29),
 ('Kovai', 'KOVAI MEDICAL', 16, 23, 29),
 ('Elecon', 'ELECON ENGINEERING', 16, 21, 32),
 ('Saksoft', 'SAKSOFT', 15, 26, 17),
 ('Fiem', 'FIEM INDUSTRIES', 15, 29, 20),
 ('Action Construction', 'ACTION CONSTRUCTION EQPT', 15, 32, 33),
]


def check_row(c, t, k, tk, y, big=False):
    n, lab, thr, col = CHECKS[k]
    if t < tk - 0.35: return
    p = pp(t, tk - 0.35, 0.35, 1.3)
    place(c, card(920, 150), 540, y, p, (-1, 1, -0.6, 0.8, -0.8, 0.5)[k])
    if p < 0.6: return
    d = ImageDraw.Draw(c); d.ellipse((110, y - 48, 206, y + 48), fill=col, outline=INK, width=5)
    place(c, text_img(n, 'anton', 64, CREAM), 158, y)
    c.alpha_composite(text_img(lab, 'anton', 50, INK), (240, int(y - 56)))
    c.alpha_composite(text_img(thr, 'osw5', 40, col), (240, int(y + 4)))
    d.rounded_rectangle((900, y - 34, 968, y + 34), 10, outline=INK, width=6)
    if t > tk + 0.2:
        q = clamp((t - tk - 0.2) / 0.25); pts = [(912, y), (930, y + 22), (960, y - 26)]
        if q < 0.5: d.line([pts[0], (pts[0][0] + (pts[1][0] - pts[0][0]) * q * 2, pts[0][1] + (pts[1][1] - pts[0][1]) * q * 2)], fill=GRN, width=11)
        else: d.line([pts[0], pts[1], (pts[1][0] + (pts[2][0] - pts[1][0]) * (q - .5) * 2, pts[1][1] + (pts[2][1] - pts[1][1]) * (q - .5) * 2)], fill=GRN, width=11)


def progress_dots(c, t, done):
    for k in range(6):
        x = 540 + (k - 2.5) * 110; on = k < done
        d = ImageDraw.Draw(c); d.ellipse((x - 30, 220, x + 30, 280), fill=(CHECKS[k][3] if on else (222, 216, 204)), outline=INK, width=4)
        place(c, text_img(str(k + 1), 'anton', 36, CREAM if on else GREY), x, 250)


# ---------------- scenes ----------------
def s_open(c, t):
    i = 0
    dy, a = drop(t, 0.0, 300)
    if a > 0: place(c, SZ.clipping(1.0, 'MULTIBAGGER TEST', 'THE STOCK PAGE', 'SIX CHECKS · NSE SMALL & MID CAPS'), 540, 330 + dy, 0.9, -2, a)
    # big counter 60 -> 20 (moving from frame 0)
    v = 60 if t < at(i, 'Only', -0.2) else int(round(60 - 40 * eo(prog(t, at(i, 'Only', -0.2), 0.9))))
    sc = 1.0 + 0.05 * math.sin(t * 9)
    place(c, text_img(str(v), 'anton', 330, RED if v <= 20 else INK), 540, 760, sc)
    place(c, text_img('STOCKS SCREENED' if v > 20 else 'PASSED', 'anton', 64, INK), 540, 980)
    for k in range(6):
        tk = at(i, 'Six', -0.1) + 0.1 * k
        if t < tk: continue
        x = 540 + (k - 2.5) * 140; col = CHECKS[k][3]
        place(c, card(110, 110, (253, 251, 246)), x, 1130, pp(t, tk, 0.3), (-4, 3, -2, 4, -3, 2)[k])
        place(c, text_img(str(k + 1), 'anton', 70, col), x, 1130, pp(t, tk, 0.3))
    tq = at(i, 'missing', -0.2)
    if t > tq:
        x = 540 - 0.5 * 140
        wob = math.sin((t - tq) * 8) * 6
        place(c, text_img('?', 'anton', 200, RED), x, 1320 + wob, pp(t, tq, 0.35, 2.0), -8)
        place_text(c, 'you skip this one', 'mark', 54, NAVY, 540, 1500, t, 'sk', tq + 0.2, 'slide', rot=-2)
    src(c, t, SRC, 1.0, 1720)


def s_myth(c, t):
    i = 1; T0 = STARTS[i]
    SS.myth_fact(c, t, T0 + 0.1, ['Tips &', 'hot news'], ['Clues in', 'the numbers'], y0=300, y1=1500)
    tt = at(i, 'top', -0.2)
    if t > tt:
        sc, a = slam(t, tt); place(c, stamp_c('BUY AT THE TOP', RED, 60, -6, 11), 300, 1400, sc, 0, a)
    tc = at(i, 'clues', -0.2)
    if t > tc:
        sc, a = slam(t, tc); place(c, stamp_c('CLUES FIRST', GRN, 60, 5, 12), 780, 1400, sc, 0, a)


def s_c12(c, t):
    i = 2; T0 = STARTS[i]
    place(c, text_img('THE MULTIBAGGER CHECKLIST', 'anton', 66, INK), 540, 340, pp(t, T0 + 0.05))
    progress_dots(c, t, (1 if t > at(i, 'Small', 0.3) else 0) + (1 if t > at(i, 'Sales', 0.3) else 0))
    check_row(c, t, 0, at(i, 'Small', 0), 520)
    check_row(c, t, 1, at(i, 'Sales', 0), 700)
    tr = at(i, 'room', -0.2)
    if t > tr: place_text(c, 'room to grow', 'mark', 56, BLUE, 540, 930, t, 'rg', tr, 'slide', rot=-2)
    tf = at(i, 'fifteen', -0.2)
    if t > tf:
        # rising sales bars FY23..FY26 (illustration of 15%/yr)
        base = 1450
        for k in range(4):
            tk = tf + 0.15 * k
            if t < tk: continue
            hgt = int((150 * 1.15 ** k) * eo(prog(t, tk, 0.5)) * 1.4)
            x = 300 + k * 160; d = ImageDraw.Draw(c)
            d.rounded_rectangle((x - 55, base - hgt, x + 55, base), 10, fill=GRN, outline=INK, width=5)
            place(c, text_img(f'FY{23 + k}', 'osw5', 32, GREY), x, base + 30)
        ImageDraw.Draw(c).line((200, base, 880, base), fill=INK, width=5)
        place(c, text_img('+15%/yr', 'anton', 60, GRN), 860, 1150, pp(t, tf + 0.6), -6)
        place(c, text_img('illustration', 'type', 24, GREY), 860, 1215)
    src(c, t, 'Six checks as used in this screen · @moneyincloud', T0 + 0.5, 1720)


def s_c3(c, t):  # dark rehook
    i = 3; T0 = STARTS[i]
    if t > T0 + 0.05:
        p = prog(t, T0 + 0.05, 0.3); lw = text_w('THE ONE MOST PEOPLE SKIP', 'osw', 54, 2); x0 = 540 - (lw + 70) / 2
        place(c, warn_icon(YEL), x0 + 28, 262, 0.6 + 0.4 * eback(p), 0, clamp(p * 3))
        place(c, text_img('THE ONE MOST PEOPLE SKIP', 'osw', 54, YEL, 2), x0 + 70 + lw / 2, 260, 0.6 + 0.4 * eback(p), 0, clamp(p * 3))
    tr = at(i, 'Return', -0.2)
    if t > tr:
        place(c, text_img('CHECK 3', 'anton', 80, CREAM), 540, 430, pp(t, tr))
        sc, a = slam(t, tr + 0.2); place(c, stamp_c('ROCE 20%+', RED, 150, -5, 31), 540, 640, sc, 0, a)
        place_text(c, 'profit made per ₹100 of capital used', 'mark', 46, CREAM, 540, 820, t, 'rc', tr + 0.5, 'slide', rot=-1)
    tg = at(i, 'Growth that', -0.2)
    if t > tg:
        # two companies, same sales growth, different ROCE (illustration)
        for k, (nm, ro, col, tag) in enumerate((('COMPANY A', 28, GRN, 'grows on its own cash'), ('COMPANY B', 6, RED, 'needs new loans to grow'))):
            y = 1040 + k * 220; q = pp(t, tg + 0.2 * k, 0.35, 1.3)
            place(c, cutout(Image.new('RGBA', (900, 180), (40, 38, 36, 255)), border=6, shadow=0.4, bcol=col), 540, y, q, (-0.8, 0.8)[k])
            if q > 0.6:
                c.alpha_composite(text_img(nm, 'anton', 54, CREAM), (130, int(y - 62)))
                c.alpha_composite(text_img(tag, 'osw5', 38, (200, 194, 182)), (130, int(y + 6)))
                v = text_img(f'ROCE {ro}%', 'anton', 66, col); c.alpha_composite(v, (int(950 - v.size[0]), int(y - 38)))
        tt = tg + 0.9
        if t > tt:
            sc, a = slam(t, tt); place(c, stamp_c('TRAP', RED, 110, 8, 33), 700, 1560, sc, 0, a)
        place(c, text_img('illustration', 'type', 24, GREY), 220, 1450)


def s_c456(c, t):
    i = 4; T0 = STARTS[i]
    place(c, text_img('THE MULTIBAGGER CHECKLIST', 'anton', 66, INK), 540, 340, pp(t, T0 + 0.05))
    k4, k5, k6 = at(i, 'Low debt', 0), at(i, 'Promoters', 0), at(i, 'fair price', 0)
    progress_dots(c, t, 3 + (t > k4 + 0.3) + (t > k5 + 0.3) + (t > k6 + 0.3))
    for k in range(3):  # done rows, compact
        y = 470 + k * 80; d = ImageDraw.Draw(c)
        c.alpha_composite(text_img(f'{CHECKS[k][0]}  {CHECKS[k][1]}', 'osw5', 40, GREY), (140, int(y - 24)))
        ImageDraw.Draw(c).line((920, y, 935, y + 14, 965, y - 18), fill=GRN, width=9)
    check_row(c, t, 3, k4, 800)
    check_row(c, t, 4, k5, 980)
    check_row(c, t, 5, k6, 1160)
    tf = at(i, 'P E', -0.2)
    if t > tf:
        sc, a = slam(t, tf + 0.3); place(c, stamp_c('NOT ANY PRICE', NAVY, 70, -4, 41), 540, 1390, sc, 0, a)
    src(c, t, 'Debt & promoter holding: latest filings via Screener.in', T0 + 0.5, 1720)


def s_which(c, t):
    i = 5; T0 = STARTS[i]
    progress_dots(c, t, 6)
    q = pp(t, T0 + 0.05, 0.4, 1.2)
    place(c, text_img('PASS ALL 6?', 'anton', 140, INK), 540, 480, q, -2)
    v = int(round(60 - 40 * eo(prog(t, T0 + 0.4, 1.6))))
    place(c, text_img(str(v), 'anton', 300, RED if v <= 20 else INK), 540, 860, 1 + 0.04 * math.sin(t * 10))
    place(c, text_img('OF 60', 'anton', 70, GREY), 540, 1060)
    tt = at(i, 'twenty', -0.2)
    if t > tt:
        sc, a = slam(t, tt); place(c, stamp_c('20 PASSED', GRN, 110, -5, 51), 540, 1270, sc, 0, a)
    src(c, t, SRC, T0 + 0.3, 1720)


def make_list(part):
    i = 6 + part; rows = STK[part * 10:(part + 1) * 10]

    def s(c, t):
        T0 = STARTS[i]
        place(c, text_img(f'PASSED ALL 6  ·  {part * 10 + 1}-{part * 10 + 10} OF 20', 'anton', 52, INK), 540, 196, pp(t, T0))
        for x, hd in ((720, 'SALES/YR'), (850, 'ROCE'), (960, 'P/E')):
            place(c, text_img(hd, 'type', 24, GREY, 1), x, 262)
        for k, (ph, nm, sg, ro, pe) in enumerate(rows):
            tk = at(i, ph, -0.15)
            if t < tk: continue
            y = 330 + k * 136; q = pp(t, tk, 0.3, 1.4)
            hi = t < tk + 1.2
            place(c, card(960, 118, (255, 246, 200) if hi else (253, 251, 246)), 540, y, q, (-0.6, 0.6)[k % 2])
            if q < 0.6: continue
            place(c, text_img(str(part * 10 + k + 1), 'anton', 50, RED), 104, y)
            nmi = text_img(nm, 'anton', 44 if len(nm) < 20 else 36, INK); c.alpha_composite(nmi, (140, int(y - nmi.size[1] / 2)))
            for j, (v, col) in enumerate(((f'{sg}%', GRN), (f'{ro}%', NAVY), (f'{pe}', ORG))):
                vi = text_img(v, 'anton', 44, col); x = (720, 850, 960)[j]
                c.alpha_composite(vi, (int(x - vi.size[0] / 2), int(y - vi.size[1] / 2)))
        src(c, t, SRC + ' · P/E, ROCE latest', T0 + 0.5, 1740)
    return s


def chart_pts(x0=140, x1=940, yt=620, yb=1080):
    v = CL['closes']; lo, hi = 2900, 5450
    return [(x0 + (x1 - x0) * k / (len(v) - 1), yb - (yb - yt) * (c - lo) / (hi - lo)) for k, c in enumerate(v)]


def s_twist(c, t):  # dark
    i = 8; T0 = STARTS[i]
    place(c, text_img('A CHECKLIST IS NOT A PROMISE', 'anton', 62, YEL), 540, 270, pp(t, T0 + 0.05))
    tn = at(i, 'Shilchar', -0.2)
    if t > tn:
        place(c, cutout(Image.new('RGBA', (940, 700), (40, 38, 36, 255)), border=6, shadow=0.4, bcol=YEL), 540, 860, pp(t, tn, 0.35, 1.2), -0.5)
        c.alpha_composite(text_img('SHILCHAR TECH · WEEKLY', 'osw5', 40, CREAM), (120, 540))
        pts = chart_pts(); p = clamp((t - tn - 0.2) / 2.6)
        spark(c, pts, p, (240, 236, 226), 8)
        k = int(p * (len(pts) - 1)); x, y = pts[k]
        val = CL['closes'][k]
        place(c, text_img(f'₹{val:,.0f}', 'anton', 48, YEL), min(x, 860), y - 50)
        hx, hy = pts[19]
        if p > 19 / 51:
            ImageDraw.Draw(c).ellipse((hx - 12, hy - 12, hx + 12, hy + 12), fill=GRN)
            place(c, text_img('HIGH ₹5,399', 'osw5', 34, GRN), hx, hy - 50)
        tp = at(i, 'passes', -0.2)
        if t > tp: place(c, label('PASSES ALL 6', GRN), 780, 560, pp(t, tp), 3)
    td = at(i, 'thirty', -0.2)
    if t > td:
        sc, a = slam(t, td); place(c, stamp_c('-38% FROM HIGH', RED, 92, -5, 61), 540, 1360, sc, 0, a)
    src(c, t, 'INDmoney weekly closes, 11 Dec 2026 ₹3,337 vs 52-wk high ₹5,399', T0 + 0.5, 1700, (200, 194, 182))
    typed(c, 'Past returns, not a promise.', 'type', 28, (200, 194, 182), 1600, t, T0 + 1.0, T0 + 2.0)


def s_answer(c, t):
    i = 9; T0 = STARTS[i]
    rows = [(f'{n}. {lab}', thr.replace('MCAP ', '').replace(' A YEAR, 3 YRS', '/YR'), col) for n, lab, thr, col in CHECKS]
    SS.cheat_sheet(c, t, T0 + 0.05, 'SHORTLIST, NOT A BUY LIST', rows, y0=180)
    tr = at(i, 'Read the business', -0.2)
    for k, (ph, txt, col) in enumerate((('Read the business', 'READ THE BUSINESS', NAVY), ('buy in parts', 'BUY IN PARTS', GRN), ('years', 'GIVE IT YEARS', ORG))):
        tk = at(i, ph, -0.2)
        if t > tk: place(c, label(txt, col), 540, 1260 + k * 140, pp(t, tk), (-3, 2, -2)[k])


def s_end(c, t):
    i = 10; T0 = STARTS[i]
    SS.send_frame(c, t, T0 + 0.05, 'the friend who buys on tips', y=450)
    SS.save_pulse(c, t, at(i, 'Save', -0.2), 540, 800, 'SAVE THIS')
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1040, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    te = at(i, 'Education', -0.2)
    if t > te:
        sc, a = slam(t, te); place(c, stamp_c('EDUCATION ONLY', RED, 80, -4, 71), 540, 1280, sc, 0, a)
    for k, ln in enumerate(['20 of about 60 NSE stocks screened passed all 6 checks', 'Data: Screener.in 12-13 Dec 2026 · INDmoney prices 11 Dec 2026', 'Not a buy/sell call. I may hold some of the stocks named.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1620 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s_open, s_myth, s_c12, s_c3, s_c456, s_which, make_list(0), make_list(1), s_twist, s_answer, s_end]
DARK_SCENES = {3, 8}


def slam_times():
    return [at(1, 'top', -0.2), at(1, 'clues', -0.2), at(3, 'Return', 0.0), at(3, 'Growth that', 0.7), at(4, 'P E', 0.1),
            at(5, 'twenty', -0.2), at(8, 'thirty', -0.2), at(10, 'Education', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 11)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('MULTIBAGGER CHECKLIST', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def _trans(c, t):
    cols = [(GOLD, INK), (YEL, INK), (RED, YEL), (GRN, CREAM), (YEL, RED), (INK, YEL), (RED, YEL), (YEL, INK)]
    for bi, b in enumerate(B):
        d = 0.62
        if abs(t - b) > d / 2 + 0.12: continue
        for layer, delay in ((0, -0.07), (1, 0.0)):
            p = (t - (b - d / 2) - delay) / d
            if p <= 0 or p >= 1: continue
            p = eio(p); SWd, skew = 2050, 320
            xl = (W + 60) + p * (-(SWd + skew) - (W + 60) - 40)
            r = random.Random(bi * 10 + layer + 999)
            left = [(xl + r.uniform(-14, 14) - skew * (y / H), y) for y in range(0, H + 1, 40)]
            right = [(xl + SWd + r.uniform(-14, 14) - skew * (y / H), y) for y in range(H, -1, -40)]
            if layer == 0: left = [(x - 70, y) for x, y in left]; right = [(x + 70, y) for x, y in right]
            poly_fill(c, left + right, cols[bi % len(cols)][layer], 255, S=1)


def render(t):
    LOOP = 0.6
    if t > DUR - LOOP:
        a = _render(t); b = _render(0.3, loop=True); q = eio((t - (DUR - LOOP)) / LOOP)
        return (a * (1 - q) + b * q).astype(np.uint8)
    return _render(t)


def _render(t, loop=False):
    pbg, dbg = bgs()
    i = scene_at(t); dark = i in DARK_SCENES
    c = (dbg if dark else pbg).copy()
    st = STARTS[i]; en = STARTS[i + 1] if i + 1 < len(STARTS) else DUR
    SCENES[i](c, t)
    z = 1.0 + 0.04 * clamp((t - st) / (en - st))
    sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < 0.35:
            k = math.exp(-(t - ts) * 14) * 9
            sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    cw, ch = W / z, H / z
    cx, cy = W / 2 + sx, H * 0.47 + sy
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    header(c, dark, t if not loop else 0); _trans(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
