"""Which account for which goal: ₹1 lakh earned ₹2,500 in savings vs ₹6,300 in a liquid fund; goal ladder chart (collage, female VO, comment GOAL)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'whichaccount/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.8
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


# ---- the ladder chart ----
ROWS = [('ANY DAY', 'SAVINGS + LIQUID FUND', 'emergency fund · tax at your slab', GRN),
        ('1-3 YEARS', 'BANK FD', 'insured up to ₹5 lakh per bank', TEAL),
        ('3-5 YEARS', 'HYBRID FUND', 'part stocks, part bonds', ORG),
        ('5+ YEARS', 'NIFTY 50 INDEX FUND', 'grows most, falls most', RED)]
RISK = ['LOW RISK', 'LOW RISK', 'MEDIUM', 'HIGH RISK']


@functools.lru_cache(None)
def row_img(k, hi=False):
    when, acct, sub, col = ROWS[k]
    w, h = 960, 188
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=(253, 251, 246), outline=YEL if hi else INK, width=10 if hi else 6)
    d.rounded_rectangle((14, 14, 254, h - 15), 18, fill=col, outline=INK, width=4)
    tx = text_img(when, 'anton', 50, CREAM); im.alpha_composite(tx, (134 - tx.size[0] // 2, 52))
    tx = text_img(RISK[k], 'osw5', 26, CREAM); im.alpha_composite(tx, (134 - tx.size[0] // 2, 118))
    tx = text_img(acct, 'anton', 56 if len(acct) < 16 else 50, INK); im.alpha_composite(tx, (282, 34))
    tx = text_img(sub, 'osw5', 34, GREY); im.alpha_composite(tx, (284, 116))
    return cutout(im, border=5, shadow=0.3)


ROW_Y = [430, 650, 870, 1090]


def ladder(c, t, n, hi=None, t_hi=None, y_off=0):
    place(c, label('WHICH ACCOUNT FOR WHICH GOAL', INK), 540, 250 + y_off, 1.0, -1.5)
    for k in range(n):
        sc, rot = 1.0, (-0.6 if k % 2 else 0.5)
        if k == hi and t_hi is not None:
            q = pp(t, t_hi, 0.35, 1.5)
            if q <= 0: continue
            sc = 0.6 + 0.43 * q
        place(c, row_img(k, k == hi), 540, ROW_Y[k] + y_off, sc, rot)


def s1(c, t):
    i = 0
    place(c, label('₹1 LAKH, PARKED FOR 1 YEAR, EARNED', INK), 540, 210, 1.0, -2)
    sc, a = slam(t, -0.15); place(c, stamp_c('₹2,500 vs ₹6,300', RED, 120, -3, 211), 540, 400, sc, 0, a)
    base, maxh, vmax = 1330, 560, 6300 * 1.12
    d = ImageDraw.Draw(c)
    bars = [('SAVINGS A/C', 2500, GREY, '2.50% a year', 0.25),
            ('LIQUID FUND', 6300, GRN, '6.3% last 1 year', 0.85)]
    for k, (lab, v, col, sub, tk) in enumerate(bars):
        x = 330 + k * 420
        q = eo(prog(t, tk, 0.7)) if t > tk else 0.0
        hg = int(v / vmax * maxh * q)
        if hg > 0:
            d.rounded_rectangle((x - 130, base - hg, x + 130, base), 16, fill=col, outline=INK, width=6)
            place(c, text_img('₹' + f'{int(v * q):,}', 'anton', 76, col if col != GREY else INK), x, base - hg - 52)
        place(c, text_img(lab, 'anton', 52, INK), x, base + 52)
        place(c, text_img(sub, 'osw5', 32, GREY), x, base + 108)
    d.line((90, base, 990, base), fill=INK, width=6)
    foot(c, ['Savings: SBI 2.50% on all balances (Business Today, 10 Sep 2026).',
             'Liquid funds: category average 1-yr return 6.3% (INDmoney, 9 Dec 2026).',
             'Past returns, before tax. Not guaranteed.'], 1580)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    ladder(c, t, 1, 0, T0 + 0.05)
    ts = at(i, 'Savings', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('EMERGENCY FUND', GRN, 100, -3, 51), 540, 1320, sc, 0, a)
        place_text(c, 'liquid fund: usually back next working day', 'mark', 42, INK, 540, 1490, t, 'ef', ts + 0.3, 'slide', rot=-1.5)
    foot(c, ['Liquid fund gains (bought after 1 Apr 2023) are taxed at your slab rate.'], 1660)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    ladder(c, t, 2, 1, T0 + 0.05)
    tr = at(i, 'six point', -0.2)
    if t > tr:
        sc, a = slam(t, tr); place(c, stamp_c('~6.4% FD', TEAL, 110, -3, 77), 540, 1310, sc, 0, a)
    ti = at(i, 'insured', -0.2)
    if t > ti:
        place_text(c, 'DICGC cover: ₹5 lakh per depositor per bank', 'mark', 38, INK, 540, 1490, t, 'fd', ti, 'slide', rot=-1.5)
    foot(c, ['SBI FD: 6.25% (1-2 yrs), 6.40% (2-3 yrs), ratescan.in, checked 10 Dec 2026.',
             'RBI raised repo to 6% on 4 Dec; FD rates may change. Interest taxed at slab.'], 1630)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    ladder(c, t, 3, 2, T0 + 0.05)
    tp = at(i, 'Part stocks', -0.2)
    if t > tp:
        sc, a = slam(t, tp); place(c, stamp_c('STOCKS + BONDS', ORG, 104, -3, 93), 540, 1320, sc, 0, a)
        place_text(c, 'smaller swings than a pure equity fund', 'mark', 40, INK, 540, 1490, t, 'hy', tp + 0.3, 'slide', rot=-1.5)
    foot(c, ['Hybrid tax depends on equity share: 65%+ equity is taxed like equity;',
             'under 35% equity is taxed like debt (slab). Check the fund factsheet.'], 1630)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    ladder(c, t, 4, 3, T0 + 0.05)
    tr = at(i, 'Ten point', -0.2)
    if t > tr:
        sc, a = slam(t, tr); place(c, stamp_c('+10.6% A YEAR, 10 YRS', GRN, 66, -2, 19), 540, 1262, sc, 0, a)
    tf = at(i, 'fell', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('-38% IN 2020', RED, 66, 2, 23), 540, 1410, sc, 0, a)
        place_text(c, 'only for money you won\'t touch for 5+ years', 'mark', 40, INK, 540, 1525, t, 'ix', tf + 0.4, 'slide', rot=-1.5)
    foot(c, ['Nifty 50 price CAGR 10.61% (Aug 2016-Aug 2026), fall of 38.44% from',
             '14 Jan to 23 Mar 2020: RupeeCase, NSE data. Past returns, not guaranteed.',
             'Equity tax: 20% under 1 yr; 12.5% on gains above ₹1.25 lakh a year after.'], 1605)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    ladder(c, t, 4, None, None, y_off=-30)
    tr = T0 + 0.1
    q = pp(t, tr, 0.35, 1.3); place(c, card(940, 110, (255, 236, 120)), 540, 1205, q, -1)
    if q > 0.6: place(c, text_img('SOONER YOU NEED IT = SAFER THE ACCOUNT', 'anton', 52, INK), 540, 1205, 1.0, -1)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO KEEPS IT ALL IN SAVINGS', RED, 44, -3, 163), 540, 1345, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 130, (253, 251, 246)), 540, 1480, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "GOAL" FOR THE CHART', 'anton', 58, INK), 540, 1480)
    foot(c, ['Sources: SBI, INDmoney, ratescan.in, DICGC, RupeeCase (NSE data).',
             'Rule of thumb, not a rule. Not financial advice. Education only.'], 1630)


SCENES = [s1, s2, s3, s4, s5, s6]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'Savings', -0.2), at(2, 'six point', -0.2), at(3, 'Part stocks', -0.2),
            at(4, 'Ten point', -0.2), at(4, 'fell', -0.2), at(5, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('WHICH ACCOUNT', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
