"""5 money mistakes in your 20s that cost lakhs (countdown): #5 card minimum due (₹50k bill -> ₹83,009 paid in 3 yrs, ₹24,161 still owed), #4 7-yr car loan (+₹1.44 L interest vs 4-yr), #3 endowment as investment (~₹10 L less than term + SIP), #2 bad credit score (up to ₹13.2 L more interest on ₹50 L home loan), #1 SIP at 30 not 25 (₹10k/month, 12% illustration, ₹3.53 Cr vs ₹6.50 Cr at 60, ₹2.97 Cr gap). Female VO, send + TWENTIES sheet ending."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'mistakes20s/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.1, 0.15
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.1
B = STARTS[1:]
GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30); BLUE = (40, 100, 200)
GRN2 = (40, 140, 80); PURP = (120, 70, 170)
label = TEA.label


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def foot(c, lines, y0=1640, gap=34, size=23):
    for k, ln in enumerate(lines):
        place(c, text_img(ln, 'type', size, GREY, 1), 540, y0 + k * gap)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


# ---- data (all checked in sourced guides) ----
L = 1e5; CR = 1e7
def fv(years, amt=10000, r=0.01):
    n = years * 12; return amt * ((1 + r) ** n - 1) / r * (1 + r)
def emi(P, r, n):
    r /= 12; return P * r * (1 + r) ** n / ((1 + r) ** n - 1)
SIP25, SIP30 = fv(35), fv(30); GAP = SIP25 - SIP30
CAR = 898083; CAR4 = emi(CAR * 0.8, 0.09, 48) * 48 - CAR * 0.8; CAR7 = emi(CAR * 0.9, 0.09, 84) * 84 - CAR * 0.9
assert round(SIP25 / CR, 2) == 6.50 and round(SIP30 / CR, 2) == 3.53 and round(GAP / CR, 2) == 2.97
assert round(CAR4) == 139729 and round(CAR7) == 284094

MIST = [  # (rank, title, cost stamp, colour)
    (5, 'CARD MINIMUM DUE', '₹83,000 PAID', RED),
    (4, '7-YEAR CAR LOAN', '+₹1.4 LAKH', ORG),
    (3, 'ENDOWMENT AS INVESTMENT', '−₹10 LAKH', PURP),
    (2, 'BAD CREDIT SCORE', '+₹13 LAKH', BLUE),
    (1, 'SIP AT 30, NOT 25', '−₹2.97 CRORE', RED),
]


def rail(c, t, cur):
    # countdown rail 5 4 3 2 1 under the header
    for k, n in enumerate((5, 4, 3, 2, 1)):
        x = 260 + k * 140; on = n == cur; done = cur is not None and n > cur
        col = RED if on else (GREY if done else INK)
        s = 1.0 + (0.12 * math.sin(t * 6) if on else 0)
        place(c, card(104, 104, (255, 236, 120) if on else (253, 251, 246)), x, 200, s, (-1) ** k * 2)
        place(c, text_img(str(n), 'anton', 70, col), x, 196, s, 0)
        if done:
            ImageDraw.Draw(c).line((x - 40, 236, x + 40, 160), fill=RED, width=8)


def title(c, t, t0, n, txt, col):
    q = pp(t, t0, 0.35, 1.4)
    place(c, label('MISTAKE #%d' % n, col), 540, 330, q, -1.5)
    place(c, text_img(txt, 'anton', 84 if len(txt) < 18 else 70, INK), 540, 440, q, 0)


def two_bars(c, t, t0, a, b, la, lb, ca, cb, sa, sb, base=1180, H0=520):
    vmax = max(a, b) * 1.05
    for x, v, col, nm, s, td in ((310, a, ca, la, sa, 0.0), (770, b, cb, lb, sb, 0.35)):
        if t < t0 + td: continue
        p = eo(prog(t, t0 + td, 0.7)); h = int(H0 * v * p / vmax)
        place(c, cutout(bar(280, h, col), border=4, shadow=0.25), x, base - h // 2)
        place(c, text_img(s, 'anton', 62, INK), x, base - h - 46, pp(t, t0 + td, 0.35, 1.3), 0)
        for k, ln in enumerate(nm.split('|')):
            place(c, text_img(ln, 'anton' if k == 0 else 'mark', 42 if k == 0 else 32, INK if k == 0 else GREY), x, base + 44 + k * 44)


def cost(c, t, t0, txt, col, y=1430, size=104):
    if t > t0:
        sc, a = slam(t, t0); place(c, stamp_c(txt, col, size, -3, len(txt) * 7), 540, y, sc, 0, a)


def s1(c, t):
    i = 0
    rail(c, t, None)
    sc, a = slam(t, -0.3); place(c, stamp_c('₹2.97 CRORE', RED, 176, -4, 151), 540, 520, sc, 0, a)
    place(c, text_img('one money mistake', 'mark', 76, INK), 540, 740, 1.0, -2)
    place(c, text_img('in your 20s can cost', 'mark', 76, INK), 540, 830, 1.0, -2)
    tf = at(i, 'Five, counting', -0.25)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('5 MISTAKES · COUNTDOWN', INK, 86, 3, 41), 540, 1040, sc, 0, a)
    # stack of notes draining away
    n = int(14 - 10 * eo(prog(t, 0.4, max(0.5, DURS[0]))))
    for k in range(n):
        place(c, cutout(bar(300, 30, GRN2), border=3, shadow=0.15), 540 + int(8 * math.sin(k * 1.9)), 1500 - k * 32)
    foot(c, ['#1 maths: ₹10,000 a month from 25 vs 30, to age 60,', 'at an assumed 12% a year. Illustration, not guaranteed.'], 1690, size=24)


def s2(c, t):
    i = 1; n, tt, cs, col = MIST[0]
    rail(c, t, n); title(c, t, STARTS[i], n, tt, col)
    two_bars(c, t, at(i, 'Paying only', -0.2), 50000, 83009, 'THE BILL|₹50,000', 'PAID IN 3 YRS|min due only', INK, RED, '₹50,000', '₹83,009')
    tw = at(i, 'still owe', -0.3)
    if t > tw:
        q = pp(t, tw, 0.35, 1.3); place(c, card(760, 120, (255, 236, 120)), 540, 1450, q, 1.0)
        if q > 0.6: place(c, text_img('AND STILL OWE ₹24,161', 'anton', 64, RED), 540, 1446, 1.0, 1.0)
    foot(c, ['3.75% a month interest + 18% GST, min due = interest + GST + 2%', '(SBI Card formula). Upstox 7 Dec 2026, Business Standard. Our maths.'], 1620, size=23)


def s3(c, t):
    i = 2; n, tt, cs, col = MIST[1]
    rail(c, t, n); title(c, t, STARTS[i], n, tt, col)
    two_bars(c, t, at(i, 'seven year', -0.3), CAR4, CAR7, '4-YEAR LOAN|20% down', '7-YEAR LOAN|10% down', GRN2, ORG,
             '₹1.40 L', '₹2.84 L')
    place(c, text_img('interest paid on the same ₹8.98 L car', 'mark', 38, INK), 540, 1335)
    cost(c, t, at(i, 'one point four', -0.3), '+₹1.44 LAKH INTEREST', ORG, 1470, 92)
    foot(c, ['Swift ZXI on-road Chennai ₹8,98,083 (Autocar India, 7 Dec 2026).', 'Car loan 9% used as illustration (SBI 8.55%-9.50%, Upstox 4 Dec 2026).'], 1620, size=23)


def s4(c, t):
    i = 3; n, tt, cs, col = MIST[2]
    rail(c, t, n); title(c, t, STARTS[i], n, tt, col)
    two_bars(c, t, at(i, 'endowment', -0.3), 17.4, 27.4, 'ENDOWMENT|~5% a year', 'TERM + SIP|SIP at 12% illus.', PURP, GRN2,
             '₹17.4 L', '₹27.4 L')
    place(c, text_img('₹50,000 a year for 20 years (₹10 L paid)', 'mark', 38, INK), 540, 1335)
    cost(c, t, at(i, 'About ten', -0.3), 'ABOUT ₹10 LAKH LESS', PURP, 1480, 82)
    foot(c, ['Typical endowment return 4-6% (CNBCTV18). ₹1 Cr term ₹12,683/yr (Ditto,', 'Oct 2026). SIP after 12.5% LTCG. Illustration, not guaranteed.'], 1620, size=23)


def s5(c, t):
    i = 4; n, tt, cs, col = MIST[3]
    rail(c, t, n); title(c, t, STARTS[i], n, tt, col)
    two_bars(c, t, at(i, 'fifty lakh', -0.3), 45.9, 59.1, 'AT 7.40%|good score', 'AT 9.15%|weak score', GRN2, BLUE,
             '₹45.9 L', '₹59.1 L')
    place(c, text_img('interest on a ₹50 L, 20-year home loan', 'mark', 38, INK), 540, 1335)
    cost(c, t, at(i, 'up to thirteen', -0.3), 'UP TO +₹13 LAKH', BLUE, 1470, 100)
    foot(c, ['Bank of Baroda floating home loan 7.40%-9.15% (5 Dec 2026); rate', 'depends on loan size and CIBIL score. EMI maths ours.'], 1620, size=23)


def s6(c, t):
    i = 5; n, tt, cs, col = MIST[4]
    rail(c, t, n); title(c, t, STARTS[i], n, tt, col)
    place(c, text_img('₹10,000 a month till 60', 'mark', 44, INK), 540, 545)
    two_bars(c, t, at(i, 'Ten thousand', -0.3), SIP25, SIP30, 'START AT 25|35 years', 'START AT 30|30 years', GRN2, GREY,
             '₹6.50 CR', '₹3.53 CR', base=1200, H0=520)
    cost(c, t, at(i, 'nearly three', -0.3), '−₹2.97 CRORE', RED, 1440, 130)
    foot(c, ['At an assumed 12% a year (1% a month). Illustration, not guaranteed.', 'Nifty 500 TRI 20-yr SIP return 13.19% (Business Today, Feb 2026).'], 1620, size=23)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place(c, label('5 MONEY MISTAKES IN YOUR 20s', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(980, 640), 540, 640, q, 0.6)
    if q > 0.6:
        for k, (n, tt, cs, col) in enumerate(MIST):
            yy = 395 + k * 112
            place(c, text_img('#%d' % n, 'anton', 64, col), 150, yy)
            place(c, text_img(tt, 'anton', 46, INK), 470, yy)
            place(c, text_img(cs, 'anton', 50, col), 845, yy)
    tk = at(i, 'Comment', -0.2)
    if t > tk:
        place(c, TEA.label('COMMENT "TWENTIES" FOR THE SHEET', INK), 540, 1060, pp(t, tk, 0.35, 1.3), 1.5)
    sc, a = slam(t, T0 + 0.1); place(c, stamp_c('SEND TO A FRIEND IN THEIR 20s', RED, 66, -3, 163), 540, 1260, sc, 0, a)
    foot(c, ['Illustrations from sourced rates; not guaranteed.', 'Not financial advice. Education only.'], 1580, size=24)


SCENES = [s1, s2, s3, s4, s5, s6, s7]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'Five, counting', -0.25), at(2, 'one point four', -0.3), at(3, 'About ten', -0.3),
            at(4, 'up to thirteen', -0.3), at(5, 'nearly three', -0.3), STARTS[6] + 0.1]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('MONEY IN YOUR 20s', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
