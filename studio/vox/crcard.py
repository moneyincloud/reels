"""Credit card minimum-due trap: ₹50,000 bill -> ₹83,009 paid in 3 yrs and still owe ₹24,161 (collage, male VO, comment CARD)"""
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

SH = ROOT + 'crcard/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.8
B = STARTS[1:]
NAVY = (30, 60, 120); BLUE = (40, 100, 200); GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30)
PURP = (120, 70, 170)
label = TEA.label


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def inr(n):
    s = str(int(round(n)))
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts + [tail])


# ---- the maths (illustration): 3.75%/month + 18% GST, min due = interest + GST + 2% of balance, floor ₹200 ----
def simulate(P=50000, r=0.0375 * 1.18):
    Bal, paid, n, rows = P, 0.0, 0, {}
    while Bal > 1 and n < 600:
        i = Bal * r; p = min(max(i + 0.02 * Bal, 200), Bal + i); Bal = Bal + i - p; paid += p; n += 1
        if n in (12, 36, 60): rows[n] = (paid, Bal)
    rows['end'] = (paid, n)
    return rows
SIM = simulate()
P36, O36 = SIM[36]; PEND, NEND = SIM['end']


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


@functools.lru_cache(None)
def ccard_img(amount='₹50,000'):
    w, h = 640, 400
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=PURP, outline=INK, width=8)
    d.rectangle((8, 70, w - 8, 130), fill=(60, 30, 90))
    d.rounded_rectangle((60, 170, 160, 245), 12, fill=GOLD, outline=INK, width=4)
    d.line((60, 207, 160, 207), fill=INK, width=3); d.line((110, 170, 110, 245), fill=INK, width=3)
    im.alpha_composite(text_img('•••• •••• •••• 4521', 'osw5', 40, CREAM), (60, 270))
    tx = text_img(amount, 'anton', 80, YEL); im.alpha_composite(tx, (w - 50 - tx.size[0], 160))
    im.alpha_composite(text_img('BILL DUE', 'type', 28, CREAM, 1), (w - 50 - 150, 128 - 46))
    return cutout(im, border=8, shadow=0.4)


def s1(c, t):
    i = 0
    place(c, label('ON A ₹50,000 CARD BILL', INK), 540, 190, 1.0, -2)
    sc, a = slam(t, -0.15); place(c, stamp_c('₹83,000', RED, 210, -4, 171), 540, 440, sc, 0, a)
    place(c, text_img('PAID IN 3 YEARS', 'anton', 100, INK), 540, 740)
    tc = at(i, 'credit card', -0.2)
    place(c, ccard_img(), 540, 1020 + 10 * math.sin(t * 2), 0.8 + 0.1 * eo(prog(t, tc, 0.4)), -6 + 3 * math.sin(t * 1.5))
    tm = at(i, 'if you only', -0.2)
    if t > tm:
        sc2, a2 = slam(t, tm); place(c, stamp_c('ONLY THE MINIMUM DUE', INK, 76, 3, 157), 540, 1370, sc2, 0, a2)
        place_text(c, 'every month, no new spending', 'mark', 56, RED, 540, 1500, t, 'nn', tm + 0.4, 'slide', rot=-2)
    place(c, text_img('Illustration, not guaranteed. Maths on the last card.', 'type', 24, GREY, 1), 540, 1700)


def s2(c, t):
    i = 1
    place(c, label('YOUR CARD CHARGES', INK), 540, 220, 1.0, -2)
    t1 = at(i, 'three point', -0.2)
    sc, a = slam(t, t1)
    if t > t1: place(c, stamp_c('3.75%', RED, 230, -3, 41), 540, 470, sc, 0, a)
    place(c, text_img('EVERY MONTH', 'anton', 92, INK), 540, 750)
    t2 = at(i, 'forty-five', -0.2)
    if t > t2:
        q = pp(t, t2, 0.4); place(c, card(860, 230, (255, 236, 120)), 540, 1000, q, 2)
        if q > 0.6: place(c, text_img('= 45% A YEAR', 'anton', 120, INK), 540, 1000)
    t3 = at(i, 'plus eighteen', -0.2)
    if t > t3:
        sc3, a3 = slam(t, t3); place(c, stamp_c('+ 18% GST ON IT', PURP, 100, 4, 77), 540, 1280, sc3, 0, a3)
    place(c, text_img('Standard retail rate at SBI Card, HDFC Bank, BOBCARD:', 'type', 24, GREY, 1), 540, 1660)
    place(c, text_img('3.75% a month (Upstox, 7 Dec 2026). Some cards charge less.', 'type', 24, GREY, 1), 540, 1700)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    q = pp(t, T0 + 0.05, 0.4, 1.3)
    place(c, card(900, 760), 540, 640, q, -1)
    if q > 0.6:
        place(c, text_img('YOUR MINIMUM DUE', 'anton', 64, INK), 540, 340)
        place(c, text_img('₹3,213', 'anton', 140, INK), 540, 470)
        d = ImageDraw.Draw(c)
        rows = [('Interest 3.75%', '₹1,875', RED, 'mostly'), ('GST 18% on interest', '₹338', RED, 'mostly'),
                ('Your debt goes down', '₹1,000', GRN, 'Only two')]
        for k, (l, v, col, ph) in enumerate(rows):
            tk = at(i, ph, -0.3 + 0.25 * k)
            if t < tk: continue
            y = 640 + k * 95; a = clamp(prog(t, tk, 0.3))
            c.alpha_composite(text_img(l, 'osw5', 46, col), (150, int(y - 30)))
            vi = text_img(v, 'anton', 60, col); c.alpha_composite(vi, (930 - vi.size[0], int(y - 36)))
        # stacked bar: share of the payment
        tb = at(i, 'mostly', -0.2)
        if t > tb:
            p = eo(prog(t, tb, 0.8)); x0, x1, y = 150, 930, 940
            xr = x0 + (x1 - x0) * 2213 / 3213 * p
            d.rounded_rectangle((x0, y - 34, x1, y + 34), 14, fill=(230, 222, 208), outline=INK, width=4)
            d.rectangle((x0 + 4, y - 30, xr, y + 30), fill=RED)
            tg = at(i, 'Only two', -0.2)
            if t > tg:
                xg = xr + (x1 - 4 - xr) * eo(prog(t, tg, 0.5)); d.rectangle((xr, y - 30, xg, y + 30), fill=GRN)
            if p > 0.8: place(c, text_img('69% INTEREST + GST', 'anton', 38, CREAM), (x0 + xr) / 2, y)
    tg = at(i, 'Only two', -0.2)
    if t > tg:
        sc, a = slam(t, tg); place(c, stamp_c('ONLY 2% OF YOUR DEBT A MONTH', GRN, 64, -3, 9), 540, 1180, sc, 0, a)
    place(c, text_img('On ₹50,000. Min due = interest + GST + fees + 2% of the', 'type', 23, GREY, 1), 540, 1620)
    place(c, text_img('balance (SBI Card formula, Business Standard, 17 Jun 2025).', 'type', 23, GREY, 1), 540, 1655)
    place(c, text_img('Other banks use other formulas.', 'type', 23, GREY, 1), 540, 1690)


def bars(c, t, rows, base, maxh, vmax, x0=230, gap=310, w=200):
    d = ImageDraw.Draw(c)
    for k, (lab, v, col, tk) in enumerate(rows):
        if t < tk: continue
        x = x0 + k * gap; q = eo(prog(t, tk, 0.8)); hg = int(v / vmax * maxh * q)
        d.rounded_rectangle((x - w / 2, base - hg, x + w / 2, base), 14, fill=col, outline=INK, width=6)
        place(c, text_img('₹' + inr(v * q), 'anton', 64, col if col != GREY else INK), x, base - hg - 44)
        place(c, text_img(lab, 'anton', 46, INK), x, base + 50)
    d.line((70, base, 1010, base), fill=INK, width=6)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place(c, label('AFTER 3 YEARS OF MINIMUM DUE', INK), 540, 220, 1.0, -2)
    rows = [('THE BILL', 50000, GREY, T0 + 0.1), ('YOU PAID', P36, RED, at(i, 'eighty-three', -0.2)),
            ('STILL OWE', O36, ORG, at(i, 'still owe', -0.2))]
    bars(c, t, rows, 1300, 760, 86000)
    tw = at(i, 'still owe', 0.6)
    if t > tw:
        place_text(c, 'and the card is still not clear', 'mark', 58, RED, 540, 1480, t, 'cl', tw, 'slide', rot=-2)
    place(c, text_img('Illustration, not guaranteed: 3.75%/month + GST, no new spends, no late fees.', 'type', 22, GREY, 1), 540, 1700)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('KEEP PAYING ONLY THE MINIMUM', INK), 540, 220, 1.0, -2)
    tl = at(i, 'one point', -0.2)
    if t > tl:
        sc, a = slam(t, tl); place(c, stamp_c('₹1.56 LAKH', RED, 200, -4, 33), 540, 460, sc, 0, a)
        place(c, text_img('for a ₹50,000 bill', 'anton', 80, INK), 540, 720)
    # years track
    p = eo(prog(t, T0 + 0.2, max(0.5, at(i, 'fourteen', 0.3) - T0 - 0.2)))
    yrs = int(round(14 * p)); d = ImageDraw.Draw(c)
    x0, x1, y = 120, 960, 980
    d.rounded_rectangle((x0, y - 40, x1, y + 40), 20, fill=(230, 222, 208), outline=INK, width=5)
    d.rounded_rectangle((x0 + 5, y - 35, x0 + 5 + (x1 - x0 - 10) * p, y + 35), 16, fill=ORG)
    for k in range(0, 15, 2):
        xx = x0 + (x1 - x0) * k / 14; d.line((xx, y + 44, xx, y + 64), fill=INK, width=3)
        place(c, text_img(str(2026 + k), 'type', 24, GREY, 1), xx, y + 88)
    place(c, text_img(f'{yrs} YEARS', 'anton', 150, INK), 540, 1260, 1.0 + 0.05 * math.sin(t * 5) * (1 - p))
    place(c, text_img('Illustration, not guaranteed. Assumes no new spending and', 'type', 22, GREY, 1), 540, 1660)
    place(c, text_img('a ₹200 minimum due floor. Your bank\'s rules may differ.', 'type', 22, GREY, 1), 540, 1695)


@functools.lru_cache(None)
def sheet_card():
    w, h = 940, 800
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=(253, 251, 246), outline=INK, width=7)
    d.rounded_rectangle((0, 0, w - 1, 130), 30, fill=PURP, outline=INK, width=7); d.rectangle((7, 90, w - 8, 128), fill=PURP)
    tx = text_img('₹50,000 BILL, MINIMUM DUE ONLY', 'anton', 58, CREAM); im.alpha_composite(tx, ((w - tx.size[0]) // 2, 28))
    hd = [('AFTER', 60), ('YOU PAID', 360), ('STILL OWE', 680)]
    for s, x in hd: im.alpha_composite(text_img(s, 'osw5', 38, GREY), (x, 160))
    data = [('1 year', *SIM[12]), ('3 years', *SIM[36]), ('5 years', *SIM[60]), (f'{round(NEND / 12)} years', PEND, 0)]
    for k, (lab, pd, ow) in enumerate(data):
        y = 240 + k * 105
        d.line((40, y - 12, w - 40, y - 12), fill=(225, 218, 205), width=3)
        im.alpha_composite(text_img(lab, 'anton', 58, INK), (60, y))
        im.alpha_composite(text_img('₹' + inr(pd), 'anton', 58, RED), (360, y))
        im.alpha_composite(text_img('₹' + inr(ow) if ow > 1 else 'CLEAR', 'anton', 58, ORG if ow > 1 else GRN), (680, y))
    tx = text_img('3.75%/month + 18% GST · min due = interest + GST + 2%', 'type', 26, GREY, 1)
    im.alpha_composite(tx, ((w - tx.size[0]) // 2, 680))
    tx = text_img('FIX: PAY THE TOTAL DUE, NOT THE MINIMUM', 'anton', 50, GRN)
    im.alpha_composite(tx, ((w - tx.size[0]) // 2, 720))
    return cutout(im, border=6, shadow=0.35)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    place(c, sheet_card(), 540, 600, 0.98 * pp(t, T0 + 0.05, 0.4, 1.3), -1.2)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO PAYS ONLY THE MINIMUM', RED, 38, -3, 163), 540, 1150, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 140, (255, 236, 120)), 540, 1320, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "CARD" FOR THE PAYOFF SHEET', 'anton', 54, INK), 540, 1320)
    for k, ln in enumerate(['Rate: Upstox, 7 Dec 2026. Min due: SBI Card formula,',
                            'Business Standard, 17 Jun 2025. RBI card directions 2022.',
                            'Illustration, not guaranteed. Not financial advice. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1590 + k * 36, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'if you only', -0.2), at(1, 'three point', -0.2), at(1, 'plus eighteen', -0.2),
            at(2, 'Only two', -0.2), at(4, 'one point', -0.2), at(5, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('CARD TRAP', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
        a = _render(t); b = _render(1.4, loop=True); q = eio((t - (DUR - LOOP)) / LOOP)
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
    cx, cy = W / 2 + sx, max(H * 0.47 + sy, ch / 2)
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    header(c, dark, t if not loop else 0); _trans(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
