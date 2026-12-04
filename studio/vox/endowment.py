"""STOP buying endowment plans: ₹50k/yr for 20 yrs, endowment @5% vs ₹1 Cr term + index SIP @12% (illustration). ₹10 lakh gap hook, send + comment POLICY (collage, female VO)"""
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

SH = ROOT + 'endowment/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.8
B = STARTS[1:]
NAVY = (30, 60, 120); BLUE = (40, 100, 200); GREY = (120, 112, 104); TEAL = (20, 140, 130); GOLD = (214, 160, 40); ORG = (230, 120, 30)
SOFT = (252, 250, 244)
label = TEA.label


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def src(c, t, txt, t0, y=1720, col=GREY):
    if t > t0: place_text(c, txt, 'type', 24, col, 540, y, t, None, t0, 'fade', track=1)


def bars(c, t, rows, base, maxh, vmax, x0=200, gap=230, w=150, unit='₹', suffix=' CR', neg_base=None):
    d = ImageDraw.Draw(c)
    for k, (lab, v, col, tk) in enumerate(rows):
        if t < tk: continue
        x = x0 + k * gap; q = eo(prog(t, tk, 0.8)); hg = int(abs(v) / vmax * maxh * q)
        if v >= 0:
            d.rounded_rectangle((x - w / 2, base - hg, x + w / 2, base), 12, fill=col, outline=INK, width=5)
            place(c, text_img(f'{unit}{int(v * q):,}{suffix}', 'anton', 46, INK), x, base - hg - 34)
        else:
            d.rounded_rectangle((x - w / 2, base, x + w / 2, base + hg), 12, fill=col, outline=INK, width=5)
            place(c, text_img(f'-{unit}{int(-v * q):,}{suffix}', 'anton', 46, RED), x, base + hg + 34)
        place(c, text_img(lab, 'osw5', 34, GREY), x, base + (40 if v >= 0 else -30))
    d.line((80, base, 1000, base), fill=INK, width=5)


# ---------------- scenes ----------------
PURP = (120, 70, 170)
@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def hcard(w, h, title, col, tsize=50):
    im = card(w, h).copy(); d = ImageDraw.Draw(im)
    d.rectangle((5, 5, w - 6, 78), fill=col)
    tx = text_img(title, 'anton', tsize, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 40 - tx.size[1] // 2))
    return im


def lakh(v): return f'₹{v:.1f} L'


def vbar(c, t, x, base, maxh, v, vmax, col, tk, lab, w=230, fmt=lakh, size=64):
    if t < tk: return 0
    d = ImageDraw.Draw(c); q = eo(prog(t, tk, 0.9)); hg = int(v / vmax * maxh * q)
    d.rounded_rectangle((x - w / 2, base - hg, x + w / 2, base), 14, fill=col, outline=INK, width=6)
    place(c, text_img(fmt(v * q), 'anton', size, INK), x, base - hg - 46)
    place(c, text_img(lab, 'anton', 42, INK), x, base + 44)
    return hg


def s1(c, t):
    i = 0
    place(c, label('STOP BUYING ENDOWMENT PLANS?', RED), 540, 230, 1, -2)
    sc, a = slam(t, -0.15); place(c, stamp_c('₹10 LAKH', RED, 190, -4, 171), 540, 470, sc, 0, a)
    place(c, text_img('THE 20-YEAR GAP', 'anton', 86, INK), 540, 690)
    te = at(i, 'endowment plan', -0.3); tt = min(at(i, 'term plus', -0.3), 0.7)
    for k, (tk, x, title, col, sub) in enumerate(((min(te, 0.35), 280, 'ENDOWMENT', NAVY, 'one policy'), (tt, 800, 'TERM + SIP', GRN, 'two products'))):
        if t < tk: continue
        q = pp(t, tk, 0.45, 1.4)
        im = hcard(420, 300, title, col).copy()
        tx = text_img('₹50,000', 'anton', 84, INK); im.alpha_composite(tx, (210 - tx.size[0] // 2, 120))
        tx = text_img('a year · ' + sub, 'type', 30, GREY, 1); im.alpha_composite(tx, (210 - tx.size[0] // 2, 232))
        place(c, im, x, 1010 + 6 * math.sin(t * 2 + k), q, -3 + 6 * k)
    if t > tt + 0.2: place(c, text_img('VS', 'anton', 90, RED), 540, 1010, pp(t, tt + 0.2), 0)
    tf = at(i, 'fifty thousand', -0.3)
    if t > tf: place_text(c, 'same money, very different result', 'mark', 54, INK, 540, 1290, t, 'fy', tf, 'slide', rot=-2)
    if t > tf + 0.3:
        for k in range(5):  # coin stack rising
            tk = tf + 0.3 + 0.12 * k
            if t < tk: continue
            q = eo(prog(t, tk, 0.4))
            ImageDraw.Draw(c).ellipse((440, 1560 - k * 34 - 60 * (1 - q), 640, 1610 - k * 34 - 60 * (1 - q)), fill=GOLD, outline=INK, width=5)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place(c, hcard(700, 110, 'ENDOWMENT PLAN', NAVY, 64).crop((0, 0, 700 + 40, 100)), 540, 230, pp(t, T0 + 0.05), -1)
    tr = at(i, 'four to six', -0.3)
    if t > tr:
        sc, a = slam(t, tr); place(c, stamp_c('TYPICAL RETURN 4-6% A YEAR', RED, 62, -3, 33), 540, 390, sc, 0, a)
    t5 = at(i, 'At five', -0.3)
    if t > t5: place(c, label('AT 5% (MIDPOINT)', NAVY), 540, 520, pp(t, t5), 2)
    base = 1420
    vbar(c, t, 330, base, 640, 10.0, 17.4, GREY, at(i, 'ten lakh', -0.3), 'YOU PAY', fmt=lambda v: lakh(v))
    hg = vbar(c, t, 750, base, 640, 17.36, 17.4, NAVY, at(i, 'becomes', -0.2), 'YOU GET', fmt=lambda v: lakh(v))
    ImageDraw.Draw(c).line((90, base, 990, base), fill=INK, width=6)
    if t > at(i, 'ten lakh', -0.3): place(c, text_img('₹50,000 × 20 yrs', 'type', 30, GREY, 1), 330, base + 100)
    if t > at(i, 'becomes', -0.2): place(c, text_img('at maturity, year 20', 'type', 30, GREY, 1), 750, base + 100)
    src(c, t, '4-6%: CNBCTV18 via GoCredit, 23 Jun 2026', T0 + 0.3, 1660); src(c, t, '₹17.4 L = our calculation at 5%', T0 + 0.3, 1700)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    place(c, text_img('SPLIT THE SAME ₹50,000', 'anton', 84, INK), 540, 240, pp(t, T0 + 0.05), 0)
    d = ImageDraw.Draw(c); x0, x1, y0, y1 = 80, 1000, 360, 520
    ts = at(i, 'Twelve thousand', -0.3); q = eo(prog(t, ts, 0.6)) if t > ts else 0
    xs = x0 + (x1 - x0) * 12683 / 50000
    if q <= 0:
        d.rounded_rectangle((x0, y0, x1, y1), 16, fill=GOLD, outline=INK, width=6)
        place(c, text_img('₹50,000 A YEAR', 'anton', 70, INK), 540, 440)
    else:
        gap = 40 * q
        d.rounded_rectangle((x0, y0, xs - gap / 2, y1), 16, fill=RED, outline=INK, width=6)
        d.rounded_rectangle((xs + gap / 2, y0, x1, y1), 16, fill=GRN, outline=INK, width=6)
        place(c, text_img('TERM', 'anton', 52, CREAM), (x0 + xs) / 2 - gap / 2, 440, 1, 0, q)
        tsip = at(i, 'Thirty seven', -0.3)
        place(c, text_img('SIP', 'anton', 70, CREAM), (xs + x1) / 2 + gap / 2, 440, 1, 0, q)
    if t > ts:
        im = hcard(440, 500, '₹12,683 / YR', RED, 58).copy(); dd = ImageDraw.Draw(im)
        for k, (s, f, z, col) in enumerate((('₹1 CRORE', 'anton', 96, INK), ('term life cover', 'type', 32, GREY), ('till age 60', 'anton', 54, RED), ('male, 30, non-smoker', 'type', 28, GREY))):
            tx = text_img(s, f, z, col, 1 if f == 'type' else 0); im.alpha_composite(tx, (220 - tx.size[0] // 2, [110, 255, 315, 400][k]))
        place(c, im, 290, 900 + 5 * math.sin(t * 2), pp(t, ts + 0.2, 0.45, 1.3), -3)
    tsip = at(i, 'Thirty seven', -0.3)
    if t > tsip:
        im = hcard(440, 500, '₹37,317 / YR', GRN, 58).copy()
        for k, (s, f, z, col) in enumerate((('INDEX FUND', 'anton', 78, INK), ('SIP', 'anton', 96, GRN), ('about ₹3,110 a month', 'type', 32, GREY))):
            tx = text_img(s, f, z, col, 1 if f == 'type' else 0); im.alpha_composite(tx, (220 - tx.size[0] // 2, [120, 220, 380][k]))
        place(c, im, 790, 900 + 5 * math.sin(t * 2 + 1), pp(t, tsip, 0.45, 1.3), 3)
    if t > tsip + 0.6: place_text(c, 'insurance and investing, kept separate', 'mark', 50, INK, 540, 1290, t, 'sep', tsip + 0.6, 'slide', rot=-2)
    src(c, t, 'Term quote: ICICI Pru iProtect Smart Plus, ₹1 Cr to 60', T0 + 0.3, 1660)
    src(c, t, '(Ditto, updated 13 Oct 2026). Varies by age, health.', T0 + 0.3, 1700)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place(c, text_img('AFTER 20 YEARS', 'anton', 90, INK), 540, 230, pp(t, T0 + 0.05), 0)
    ti = at(i, 'an illustration', -0.3)
    if t > ti:
        sc, a = slam(t, ti); place(c, stamp_c('ILLUSTRATION, NOT GUARANTEED', RED, 52, -3, 77), 540, 370, sc, 0, a)
    base = 1330
    vbar(c, t, 300, base, 700, 17.36, 30.1, NAVY, T0 + 0.1, 'ENDOWMENT', fmt=lakh)
    ts = at(i, 'about thirty', -0.3)
    hg = vbar(c, t, 760, base, 700, 30.11, 30.1, GRN, ts, 'TERM + SIP', fmt=lakh)
    d = ImageDraw.Draw(c); d.line((90, base, 990, base), fill=INK, width=6)
    place(c, text_img('@ 5%', 'type', 30, GREY, 1), 300, base + 96)
    if t > ts: place(c, text_img('@ 12% SIP', 'type', 30, GREY, 1), 760, base + 96)
    ta = at(i, 'Twenty seven', -0.3)
    if t > ta:   # after-tax line on the SIP bar
        q = eo(prog(t, ta, 0.4)); y = base - 700 * 27.44 / 30.1
        d.line((630, y, 630 + 260 * q, y), fill=RED, width=8)
        if q > 0.5: place(c, label('₹27.4 L AFTER TAX', RED), 760, y + 70, pp(t, ta + 0.2), 2)
        sc, a = slam(t, ta + 0.4); place(c, stamp_c('GAP: ₹10 LAKH', RED, 64, 4, 91), 300, 700, sc, 0, a)
    tp = at(i, 'Plus one crore', -0.3)
    if t > tp:
        sc, a = slam(t, tp); place(c, stamp_c('+ ₹1 CRORE COVER', GRN, 66, -4, 55), 540, 1530, sc, 0, a)
    src(c, t, 'SIP ₹37,317/yr at 12% = illustration. LTCG 12.5%', T0 + 0.3, 1650)
    src(c, t, 'above ₹1.25 L. SIP can return less, or lose money.', T0 + 0.3, 1690)


def sheet(w=900, h=860):
    im = card(w, h).copy(); d = ImageDraw.Draw(im)
    d.rectangle((5, 5, w - 6, 100), fill=INK)
    tx = text_img('₹50,000 A YEAR × 20 YEARS', 'anton', 58, YEL); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 22))
    rows = [('ENDOWMENT @ 5%', '₹17.4 L', NAVY, 'typical 4-6%; tax-free maturity*'),
            ('TERM + SIP @ 12%', '₹27.4 L', GRN, 'after tax, illustration'),
            ('+ TERM COVER', '₹1 CRORE', RED, 'till age 60, for ₹12,683/yr')]
    for k, (a, b, col, s) in enumerate(rows):
        y = 140 + k * 200
        d.rounded_rectangle((30, y, w - 30, y + 170), 16, outline=col, width=6)
        im.alpha_composite(text_img(a, 'anton', 52, col), (60, y + 20))
        tb = text_img(b, 'anton', 76, INK); im.alpha_composite(tb, (w - 60 - tb.size[0], y + 30))
        im.alpha_composite(text_img(s, 'type', 28, GREY, 1), (60, y + 110))
    tx = text_img('Rule: buy insurance for cover, invest separately.', 'type', 30, INK, 1); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 760))
    return im


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, sheet(), 540, 620, pp(t, T0 + 0.05, 0.4, 1.3), -1)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WITH AN AGENT', RED, 54, -3, 163), 540, 1180, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 150, (255, 236, 120)), 540, 1380, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "POLICY" FOR THE SHEET', 'anton', 60, INK), 540, 1380)
    for k, ln in enumerate(['*Sec 10(10D): tax-free if yearly premiums', 'total up to ₹5 L (policies from 1 Apr 2023).', 'Not financial advice. Education only.']):
        place_text(c, ln, 'type', 24, GREY, 540, 1560 + k * 38, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'four to six', -0.3), at(2, 'Twelve thousand', -0.3), at(3, 'an illustration', -0.3), at(3, 'Twenty seven', 0.1),
            at(3, 'Plus one crore', -0.3), at(4, 'Send this', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 5)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('ENDOWMENT vs TERM + SIP', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
    cx, cy = W / 2 + sx, H * 0.47 + sy
    c = c.transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC)
    header(c, dark, t if not loop else 0); _trans(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
