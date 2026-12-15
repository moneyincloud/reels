"""Credit score cheat sheet: ₹13 lakh rate gap on a ₹50 L home loan, CIBIL 300-900, helps/hurts, 15 days / 7 years (collage, male VO, comment SCORE)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'creditscore/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.5
B = STARTS[1:]
GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30); BLUE = (40, 100, 200)
label = TEA.label


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def foot(c, lines, y0=1640, gap=36, size=23):
    for k, ln in enumerate(lines):
        place(c, text_img(ln, 'type', size, GREY, 1), 540, y0 + k * gap)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


# ---- data ----
# Bank of Baroda retail loan rates page (w.e.f. 05.12.2026): Baroda Home Loan floating 7.40% to 9.15%;
#   rate depends on loan limit and the applicant's CIBIL score.
# Illustration: ₹50 lakh, 20 years: EMI ₹39,974 at 7.40% vs ₹45,470 at 9.15%; total interest ₹45.9 L vs ₹59.1 L = ₹13.2 L more.
# CIBIL: score 300-900, "any score greater than 750 is a good CIBIL score", NA/NH = no or little history (CIBIL report guide).
# RBI (Aug 2024, from 1 Jan 2025): lenders report credit data to bureaus every 15 days or shorter.
# Defaults/settlements: credit information retained 7 years (Credit Information Companies Regulations, 2006).
P, N = 5e6, 240
def emi(r):
    i = r / 1200; return P * i * (1 + i) ** N / ((1 + i) ** N - 1)
LO, HI = 7.40, 9.15
E_LO, E_HI = emi(LO), emi(HI)
EXTRA = (E_HI - E_LO) * N
GRN2 = (40, 140, 80)


def inr(v):
    s = str(int(round(v)))
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


@functools.lru_cache(None)
def rate_tag(top, rate, sub, col, w=420):
    h = 330
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(253, 250, 240), outline=INK, width=6)
    d.rectangle((6, 6, w - 7, 86), fill=col); d.line((6, 86, w - 7, 86), fill=INK, width=5)
    tx = text_img(top, 'anton', 50, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 46 - tx.size[1] // 2))
    tx = text_img(rate, 'anton', 104, INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 175 - tx.size[1] // 2))
    tx = text_img(sub, 'osw5', 36, GREY); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 280 - tx.size[1] // 2))
    return cutout(im, border=5, shadow=0.3)


@functools.lru_cache(None)
def tick_row(txt, good, w=860, fs=50):
    h = 104
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = GRN2 if good else RED
    d.ellipse((10, 14, 86, 90), fill=col, outline=INK, width=4)
    if good: d.line([(28, 54), (44, 70), (70, 36)], fill=CREAM, width=10, joint='curve')
    else: d.line([(32, 36), (64, 68)], fill=CREAM, width=10); d.line([(64, 36), (32, 68)], fill=CREAM, width=10)
    tx = text_img(txt, 'anton', fs, INK); im.alpha_composite(tx, (112, h // 2 - tx.size[1] // 2))
    return im


def head_tag(c, txt):
    place(c, label(txt, INK), 540, 215, 1.0, -1.5)


def s1(c, t):
    i = 0
    head_tag(c, 'SAME BANK. SAME ₹50 LAKH HOME LOAN.')
    sc, a = slam(t, -0.15); place(c, stamp_c('₹13 LAKH', RED, 170, -3, 211), 540, 430, sc, 0, a)
    place(c, text_img('EXTRA INTEREST AT THE COSTLIEST RATE', 'anton', 56, INK), 540, 610, 1.0, -1)
    tl = at(i, 'cheapest', -0.2); th = at(i, 'costliest', -0.2)
    if t > tl:
        place(c, rate_tag('CHEAPEST', f'{LO:.2f}%', f'EMI ₹{inr(E_LO)}', GRN2), 290, 940, pp(t, tl, 0.35, 1.5), -3)
    if t > th:
        sc2, a2 = slam(t, th); place(c, rate_tag('COSTLIEST', f'{HI:.2f}%', f'EMI ₹{inr(E_HI)}', RED), 790, 940, sc2, 3, a2)
    tc = at(i, 'CIBIL', -0.2)
    if t > tc:
        q = pp(t, tc, 0.35, 1.3); place(c, card(900, 130, (255, 236, 120)), 540, 1250, q, -1)
        if q > 0.6: place(c, text_img('YOUR CIBIL SCORE HELPS DECIDE WHICH', 'anton', 56, INK), 540, 1250, 1.0, -1)
    foot(c, ['Bank of Baroda home loan, floating: 7.40% to 9.15% (w.e.f. 5 Dec 2026);',
             'the rate depends on loan size and CIBIL score. ₹50 lakh, 20 years:',
             f'total interest ₹{EXTRA / 1e5:.1f} lakh more at 9.15%. Illustration, not a quote.'], 1530)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    head_tag(c, 'THE CIBIL SCORE')
    x0, x1, y = 120, 960, 700
    def X(s): return x0 + (x1 - x0) * (s - 300) / 600
    q = eo(prog(t, T0 + 0.1, 0.9))
    d = ImageDraw.Draw(c)
    segs = [(300, 550, (200, 70, 50)), (550, 650, ORG), (650, 750, (230, 190, 60)), (750, 900, GRN2)]
    xe = x0 + (x1 - x0) * q
    for a_, b_, col in segs:
        xa, xb = X(a_), min(X(b_), xe)
        if xb > xa: d.rectangle((xa, y - 50, xb, y + 50), fill=col)
    if q > 0: d.rounded_rectangle((x0, y - 50, x0 + (x1 - x0) * q, y + 50), 14, outline=INK, width=6)
    t3 = at(i, 'three hundred', -0.15); t9 = at(i, 'nine hundred', -0.15)
    if t > t3: sc, a = slam(t, t3); place(c, text_img('300', 'anton', 110, INK), X(300) + 40, y - 150, sc, -3, a)
    if t > t9: sc, a = slam(t, t9); place(c, text_img('900', 'anton', 110, INK), X(900) - 40, y - 150, sc, 3, a)
    t7 = at(i, 'seven fifty', -0.2)
    if t > t7:
        p = eo(prog(t, t7, 0.4))
        marker_line(c, [(X(750), y - 90), (X(750), y + 90)], p, INK, 10)
        sc, a = slam(t, t7); place(c, stamp_c('750+ = GOOD', GRN2, 92, -3, 75), 650, 930, sc, 0, a)
    tn = at(i, 'N H', -0.2)
    if t > tn:
        q2 = pp(t, tn, 0.35, 1.3); place(c, card(900, 190, (253, 251, 246)), 540, 1190, q2, 1)
        if q2 > 0.6:
            place(c, text_img('NA / NH = NO HISTORY YET', 'anton', 64, INK), 540, 1160, 1.0, 1)
            place(c, text_img('not a bad score, just no record', 'mark', 42, GREY), 540, 1235, 1.0, 1)
    foot(c, ['CIBIL: score range 300 to 900; "any score greater than 750 is a good',
             'CIBIL score". NA/NH = no or very little credit history (CIBIL report guide).',
             'Each lender sets its own cut-off.'], 1530)


def s3(c, t):
    i = 2
    head_tag(c, 'WHAT MOVES YOUR SCORE')
    helps = [('PAY EVERY EMI & BILL ON TIME', 'on time'), ('KEEP CARD USE LOW', 'low card'), ('KEEP OLD ACCOUNTS OPEN', 'old accounts')]
    hurts = [('LATE OR MISSED PAYMENTS', 'late payments'), ('MAXED-OUT CREDIT CARDS', 'maxed'), ('MANY LOAN APPLICATIONS AT ONCE', 'too many')]
    th = at(i, 'What helps', -0.2); tu = at(i, 'What hurts', -0.2)
    if t > th: place(c, stamp_c('HELPS', GRN2, 80, -3, 31), 300, 360, *slam(t, th)[:1], 0, slam(t, th)[1])
    for k, (txt, ph) in enumerate(helps):
        tk = at(i, ph, -0.25)
        if t > tk: place(c, tick_row(txt, True), 540, 480 + k * 110, pp(t, tk, 0.3, 1.4), 0)
    if t > tu: place(c, stamp_c('HURTS', RED, 80, 3, 32), 300, 860, *slam(t, tu)[:1], 0, slam(t, tu)[1])
    for k, (txt, ph) in enumerate(hurts):
        tk = at(i, ph, -0.25)
        if t > tk: place(c, tick_row(txt, False), 540, 980 + k * 110, pp(t, tk, 0.3, 1.4), 0)
    foot(c, ['CIBIL lists payment history, credit use, length of history, credit mix',
             'and new credit. Hard enquiries (loan applications) can lower the score;',
             'checking your own score does not.'], 1530)


def s4(c, t):
    i = 3
    head_tag(c, 'HOW FAST IT MOVES')
    t15 = at(i, 'fifteen', -0.2); t7 = at(i, 'seven years', -0.2)
    if t > STARTS[i] + 0.05:
        q = pp(t, STARTS[i] + 0.05, 0.35, 1.3); place(c, card(860, 330, (253, 251, 246)), 540, 520, q, -1)
        if q > 0.6:
            place(c, text_img('LENDERS UPDATE YOUR DATA', 'anton', 54, INK), 540, 420, 1.0, -1)
            if t > t15: sc, a = slam(t, t15); place(c, text_img('EVERY 15 DAYS', 'anton', 120, GRN2), 540, 560, sc, -1, a)
    if t > t7 - 0.6:
        q = pp(t, t7 - 0.6, 0.35, 1.3); place(c, card(860, 330, (253, 251, 246)), 540, 940, q, 1)
        if q > 0.6:
            place(c, text_img('A DEFAULT CAN STAY', 'anton', 54, INK), 540, 840, 1.0, 1)
            if t > t7: sc, a = slam(t, t7); place(c, text_img('7 YEARS', 'anton', 140, RED), 540, 985, sc, 1, a)
    if t > t7 + 0.8:
        place_text(c, 'so fix it today, not before the loan', 'mark', 46, INK, 540, 1230, t, 'fx', t7 + 0.8, 'slide', rot=-1.5)
    foot(c, ['RBI (Aug 2024): lenders report to credit bureaus every 15 days or sooner,',
             'from 1 Jan 2025. Credit bureaus keep records for 7 years (Credit',
             'Information Companies Regulations, 2006).'], 1530)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('CREDIT SCORE CHEAT SHEET', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 640), 540, 610, q, 0.6)
    if q > 0.6:
        rows = [('RANGE', '300 TO 900', INK), ('GOOD', '750+ (CIBIL)', GRN2), ('NA / NH', 'NO HISTORY YET', BLUE),
                ('UPDATES', 'EVERY 15 DAYS', GRN2), ('DEFAULTS', 'UP TO 7 YEARS', RED), ('FREE REPORT', '1 A YEAR, CIBIL', INK)]
        for k, (n, v, col) in enumerate(rows):
            y = 355 + k * 92
            place(c, text_img(n, 'anton', 48, col), 280, y)
            place(c, text_img(v, 'anton', 52, INK), 720, y)
        place(c, text_img('Cheapest vs costliest rate, one bank, ₹50 L for 20 yrs: ₹13 lakh (illustration).', 'type', 22, GREY, 1), 540, 905)
    ts = at(i, 'Send it', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO PAYS ONLY THE MINIMUM DUE', RED, 40, -3, 163), 540, 1060, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 130, (253, 251, 246)), 540, 1230, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "SCORE" FOR THE SHEET', 'anton', 60, INK), 540, 1230)
    foot(c, ['Sources: Bank of Baroda rates (5 Dec 2026), TransUnion CIBIL, RBI.',
             'Not financial advice. Education only.'], 1580)


SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'costliest', -0.2), at(1, 'seven fifty', -0.2), at(2, 'What hurts', -0.2),
            at(3, 'fifteen', -0.2), at(3, 'seven years', -0.2), at(4, 'Send it', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('CREDIT SCORE CHEAT SHEET', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def _trans(c, t):
    cols = [(GOLD, INK), (YEL, INK), (GRN, CREAM), (YEL, RED), (INK, YEL), (RED, YEL)]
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
        a = _render(t); b = _render(1.4, loop=True); q = eio((t - (DUR - LOOP)) / LOOP)
        return (a * (1 - q) + b * q).astype(np.uint8)
    return _render(t)


def _render(t, loop=False):
    pbg, dbg = bgs()
    i = scene_at(t); dark = i in DARK_SCENES
    c = (dbg if dark else pbg).copy()
    st = STARTS[i]; en = STARTS[i + 1] if i + 1 < len(STARTS) else DUR
    SCENES[i](c, t)
    z = 1.0 + 0.03 * clamp((t - st) / (en - st))
    sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < 0.35:
            k = math.exp(-(t - ts) * 14) * 9
            sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    cw, ch = W / z, H / z
    cx, cy = W / 2 + sx, max(H * 0.47 + sy, ch / 2)
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    header(c, dark, t if not loop else 0); _trans(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
