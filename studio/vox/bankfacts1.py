"""Bank unknown facts #1: deposit insurance is ₹5 lakh per depositor PER BANK (all accounts + branches added, principal + interest). DICGC. PCJ collage, male VO."""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + _os.environ.get('LDIR', 'bankfacts1') + '/'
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


# ---- data (checked 1 Jan 2027) ----
# DICGC FAQs + "A Guide to Deposit Insurance" (dicgc.org.in): each depositor in a bank insured up to ₹5,00,000 for
#   principal + interest; deposits in different branches of a bank are aggregated; accounts held in the same capacity
#   and right (savings, current, FD, RD) are added together; different capacity (guardian, partner, trustee) and joint
#   accounts with a different set/order of holders are insured separately; deposits in different banks insured separately.
#   Under All-Inclusive Directions DICGC pays within 90 days. Covers commercial, small finance, payments, RRB, co-op banks.
# ₹5 lakh w.e.f. 4 Feb 2020 (DICGC/GoI, Business Standard 4 Feb 2020). Still ₹5 lakh on 31 Dec 2026 (Business Today);
#   a ₹7.5 lakh proposal is only pending (not notified).
GRN2 = (40, 140, 80)
import hook as _HK
ACC = _HK.THEME_ACCENT['navy']


@functools.lru_cache(None)
def tagc(top, big, sub, col, w=440, bs=96, h=300):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(253, 250, 240), outline=INK, width=6)
    d.rectangle((6, 6, w - 7, 80), fill=col); d.line((6, 80, w - 7, 80), fill=INK, width=5)
    tx = text_img(top, 'anton', 42, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 43 - tx.size[1] // 2))
    tx = text_img(big, 'anton', bs, INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 165 - tx.size[1] // 2))
    tx = text_img(sub, 'osw5', 32, GREY); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 255 - tx.size[1] // 2))
    return cutout(im, border=5, shadow=0.3)


@functools.lru_cache(None)
def xmark(s=120):
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((14, 14, s - 14, s - 14), fill=RED, width=20); d.line((s - 14, 14, 14, s - 14), fill=RED, width=20)
    return im


@functools.lru_cache(None)
def chip(txt, col, w=260, h=110):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=col, outline=INK, width=5)
    tx = text_img(txt, 'anton', 52, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, h // 2 - tx.size[1] // 2))
    return cutout(im, border=4, shadow=0.3)


def head_tag(c, txt, col=None):
    place(c, label(txt, col or ACC), 540, 215, 1.0, -1.5)


def s1(c, t):
    i = 0
    head_tag(c, 'BANK UNKNOWN FACTS · #1')
    sc, a = slam(t, -0.15)
    place(c, stamp_c('₹5 LAKH', ACC, 230, -3, 211), 540, 520, sc * (1 + 0.015 * math.sin(t * 3)), 0, a)
    place(c, text_img('MAX INSURED IN ONE BANK', 'anton', 70, INK), 540, 760, 1.0, -1)
    ta = at(i, 'Not per account', -0.15); tb = at(i, 'not per branch', -0.15)
    if t > ta:
        q = pp(t, ta); place(c, tagc('PER ACCOUNT?', 'NO', 'all accounts added', RED), 290, 1020, q, -3)
    if t > tb:
        q = pp(t, tb); place(c, tagc('PER BRANCH?', 'NO', 'all branches added', RED), 790, 1020, q, 3)
    foot(c, ['DICGC deposit insurance: up to ₹5,00,000 per depositor, per bank,',
             'principal + interest. Limit since 4 Feb 2020. Checked 1 Jan 2027.'], 1560)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    head_tag(c, 'WHAT MOST PEOPLE THINK')
    q = pp(t, T0 + 0.05); place(c, card(900, 170, (255, 236, 120)), 540, 400, q, -1)
    if q > 0.6: place(c, text_img('5 ACCOUNTS = 5 COVERS', 'anton', 86, INK), 540, 400, 1.0, -1)
    tn = at(i, 'No.', -0.1)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('WRONG', RED, 110, -8, 31), 800, 545, sc, 0, a)
    ts = at(i, 'savings', -0.15); tf = at(i, 'F Ds', -0.15); tr = at(i, 'R Ds', -0.15)
    for k, (tt, txt, col) in enumerate(((ts, 'SAVINGS', GRN2), (tf, 'FD', ACC), (tr, 'RD', ORG))):
        if t > tt:
            place(c, chip(txt, col), 190 + k * 350, 700, pp(t, tt), (-3, 2, -2)[k])
            if k: place(c, text_img('+', 'anton', 90, INK), 190 + k * 350 - 175, 700, pp(t, tt))
    tb = at(i, 'every branch', -0.15)
    if t > tb:
        q = pp(t, tb); place(c, text_img('AT EVERY BRANCH OF ONE BANK', 'anton', 56, INK), 540, 850, q, -1)
    tu = at(i, 'added up', -0.15)
    if t > tu:
        sc, a = slam(t, tu); place(c, tagc('ADDED UP', 'ONE ₹5 LAKH COVER', 'per depositor, per bank', ACC, 820, 92), 540, 1150, sc, 1, a)
    ti = at(i, 'interest', -0.15)
    if t > ti:
        sc, a = slam(t, ti); place(c, stamp_c('INTEREST COUNTS TOO', RED, 56, -4, 44), 540, 1370, sc, 0, a)
    foot(c, ['DICGC: deposits in all branches of a bank are aggregated; savings, current,',
             'fixed and recurring deposits held in the same capacity are added together.'], 1560)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    head_tag(c, 'EXAMPLE: ONE BANK, TWO BRANCHES')
    ta = at(i, 'four lakh', -0.15); tb = at(i, 'three lakh', -0.15)
    if t > ta:
        sc, a = slam(t, ta); place(c, tagc('BRANCH A · FD', '₹4,00,000', 'fixed deposit', ACC), 290, 480, sc, -3, a)
    if t > tb:
        sc, a = slam(t, tb); place(c, tagc('BRANCH B · SAVINGS', '₹3,00,000', 'savings account', GRN2), 790, 480, sc, 3, a)
    t7 = at(i, 'seven lakh', -0.3)
    if t > t7:
        p = clamp((t - t7) / 0.7); v = int(round(700000 * eo(p) / 1000)) * 1000
        s = f'₹{v // 100000},{(v % 100000) // 1000:02d},000' if v >= 100000 else f'₹{v // 1000},000'
        q = pp(t, t7); place(c, card(900, 190), 540, 800, q, -1)
        if q > 0.6:
            place(c, text_img('TOTAL IN THIS BANK', 'osw5', 38, GREY), 540, 745)
            place(c, text_img(s, 'anton', 110, INK), 540, 825)
    t5 = at(i, 'Only five', -0.15)
    if t > t5:
        p = eo(clamp((t - t5) / 0.6)); x0, x1, y = 110, 970, 1080
        d = ImageDraw.Draw(c); xm = x0 + (x1 - x0) * 5 / 7
        d.rounded_rectangle((x0, y - 60, x0 + (xm - x0) * p, y + 60), 14, fill=GRN2, outline=INK, width=5)
        if p > 0.95:
            d.rounded_rectangle((xm, y - 60, x1, y + 60), 14, fill=RED, outline=INK, width=5)
            place(c, text_img('₹5 L INSURED', 'anton', 56, CREAM), (x0 + xm) / 2, y)
            place(c, text_img('₹2 L', 'anton', 56, CREAM), (xm + x1) / 2, y)
            sc, a = slam(t, t5 + 0.6); place(c, stamp_c('₹2 LAKH NOT INSURED', RED, 76, -3, 71), 540, 1300, sc, 0, a)
    foot(c, ['Illustration. Same person, same bank, same capacity: balances are added.',
             'Insured amount = total up to ₹5 lakh (principal + interest).'], 1560)


def s4(c, t):
    i = 3
    head_tag(c, 'WHAT TO DO', GRN2)
    rows = [('add it up', '1', 'ADD UP EVERYTHING YOU HOLD', 'IN EACH BANK'),
            ('check your bank', '2', 'CHECK YOUR BANK IS ON THE', 'DICGC INSURED LIST · dicgc.org.in'),
            ('Joint', '3', 'JOINT / GUARDIAN ACCOUNTS', 'GET THEIR OWN COVER')]
    for k, (ph, n, l1, l2) in enumerate(rows):
        tt = at(i, ph, -0.2)
        if t <= tt: continue
        y = 430 + k * 290; q = pp(t, tt)
        place(c, card(940, 240), 540, y, q, (-1, 1, -1)[k])
        if q > 0.6:
            place(c, chip(n, (ACC, ACC, GRN2)[k], 110, 110), 150, y)
            place(c, text_img(l1, 'anton', 50, INK), 590, y - 40)
            place(c, text_img(l2, 'anton', 44, (ACC if k < 2 else GRN2)), 590, y + 35)
            if k == 0 or t > tt + 0.5:
                pass
    foot(c, ['Joint accounts with a different set or order of holders, and money',
             'held as guardian, trustee or partner, are insured separately.',
             'If RBI puts a bank under All-Inclusive Directions, DICGC pays',
             'insured deposits within 90 days. Source: DICGC FAQs.'], 1440)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('SAVE THIS · DEPOSIT INSURANCE', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05); place(c, card(960, 720), 540, 640, q, 0.6)
    if q > 0.6:
        rows = [('COVER', '₹5 LAKH', ACC), ('COUNTED', 'PER DEPOSITOR, PER BANK', INK), ('ADDED UP', 'ALL ACCOUNTS + BRANCHES', INK),
                ('INCLUDES', 'PRINCIPAL + INTEREST', INK), ('SEPARATE', 'JOINT / GUARDIAN A/C', GRN2), ('CHECK', 'dicgc.org.in', ACC)]
        for k, (n, v, col) in enumerate(rows):
            y = 355 + k * 96
            place(c, text_img(n, 'anton', 44, GREY), 230, y)
            place(c, text_img(v, 'anton', 50, col), 650, y)
        place(c, text_img('DICGC, limit since 4 Feb 2020. Checked 1 Jan 2027.', 'type', 22, GREY, 1), 540, 965)
    ts = at(i, 'send', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, card(920, 230, (255, 236, 120)), 540, 1170, sc, -1.5, a)
        if sc > 0.6:
            place(c, text_img('SEND THIS TO SOMEONE WITH', 'anton', 60, RED), 540, 1125, 1.0, -1.5)
            place(c, text_img('ALL THEIR SAVINGS IN ONE BANK', 'anton', 60, RED), 540, 1210, 1.0, -1.5)
    foot(c, ['Education only. Rules can change, check with your bank or RBI.',
             'Bank unknown facts #1 · follow for one every Friday'], 1560)


SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'Not per account', -0.15), at(1, 'No.', -0.1), at(1, 'added up', -0.15), at(2, 'four lakh', -0.15),
            at(2, 'three lakh', -0.15), at(2, 'Only five', 0.45), at(4, 'send', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('BANK UNKNOWN FACTS #1', 'type', 30, ACC, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=ACC if not dark else YEL, width=8)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


def _trans(c, t):
    cols = [(ACC, YEL), (YEL, INK), (GRN2, CREAM), (ACC, CREAM), (INK, YEL), (RED, YEL)]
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
