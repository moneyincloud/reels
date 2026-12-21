"""5 bank charges you pay without knowing: ₹6,000/yr min-balance penalty, debit card ₹300, SMS ₹100/qtr, ATM ₹23, branch cash ₹150 (ICICI Regular Savings schedule; collage, female VO, comment FEES)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'bankfees/'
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
# ICICI Bank service charges, Regular Savings Account (icici.bank.in/service-charges/regular-savings-account, read 21 Dec 2026):
#   MAB metro/urban ₹10,000; non-maintenance "6% of the shortfall in required MAB or Rs. 500 whichever is lower" (monthly) -> max ₹6,000/yr.
#   Debit card annual fee ₹300 (w.e.f. 1 Jul 2025). SMS alerts 15 paise per SMS, upper limit ₹100 per quarter.
#   ATM: ₹23 per financial txn after 5 free at ICICI ATMs; other-bank ATMs in metros ₹23 after 3 (w.e.f. 1 Jul 2025).
#   Branch cash: 3 free a month, then ₹150 per transaction (w.e.f. 1 Jul 2025). Taxes extra.
# Outlook Money 15 Dec 2026: SBI, PNB, Bank of Baroda, Canara do not charge a min-balance penalty on regular savings.
# RBI: Basic Savings Bank Deposit (BSBD) account has no minimum balance requirement.
GRN2 = (40, 140, 80)


@functools.lru_cache(None)
def rate_tag(top, big, sub, col, w=440, bs=104):
    h = 330
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(253, 250, 240), outline=INK, width=6)
    d.rectangle((6, 6, w - 7, 86), fill=col); d.line((6, 86, w - 7, 86), fill=INK, width=5)
    tx = text_img(top, 'anton', 46, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 46 - tx.size[1] // 2))
    tx = text_img(big, 'anton', bs, INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 175 - tx.size[1] // 2))
    tx = text_img(sub, 'osw5', 34, GREY); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 280 - tx.size[1] // 2))
    return cutout(im, border=5, shadow=0.3)


def head_tag(c, txt):
    place(c, label(txt, INK), 540, 215, 1.0, -1.5)


def s1(c, t):
    i = 0
    head_tag(c, '#1  THE MINIMUM BALANCE FINE')
    sc, a = slam(t, -0.15); place(c, stamp_c('₹6,000 A YEAR', RED, 150, -3, 211), 540, 430, sc, 0, a)
    place(c, text_img('MAX PENALTY, ONE BIG BANK, REGULAR SAVINGS', 'anton', 48, INK), 540, 600, 1.0, -1)
    tn = at(i, 'most', -0.2); tt = at(i, 'balance', -0.2)
    if t > tn:
        sc2, a2 = slam(t, tn); place(c, rate_tag('FINE', '₹500', 'a month, at most', RED), 790, 930, sc2, 3, a2)
    if t > tt:
        place(c, rate_tag('KEEP', '₹10,000', 'monthly average', GRN2), 290, 930, pp(t, tt, 0.35, 1.5), -3)
    if t > at(i, 'ten thousand', -0.2):
        q = pp(t, at(i, 'ten thousand', -0.2), 0.35, 1.3); place(c, card(920, 130, (255, 236, 120)), 540, 1250, q, -1)
        if q > 0.6: place(c, text_img('6% OF THE SHORTFALL OR ₹500, WHICHEVER IS LOWER', 'anton', 42, INK), 540, 1250, 1.0, -1)
    foot(c, ['ICICI Bank Regular Savings, metro/urban: ₹10,000 monthly average balance;',
             'shortfall fee 6% or ₹500, whichever is lower, so up to ₹500 x 12 = ₹6,000 a year.',
             'SBI, PNB, Bank of Baroda, Canara: no such penalty on regular savings.'], 1530)


def s2(c, t):
    i = 1
    head_tag(c, '#2 AND #3: THE QUIET ONES')
    tc = at(i, 'debit card', -0.2); ts = at(i, 'SMS', -0.2); te = at(i, 'a quarter', 0.3)
    if t > tc:
        sc, a = slam(t, tc); place(c, rate_tag('#2  DEBIT CARD', '₹300', 'every year + tax', ORG), 290, 560, sc, -3, a)
    if t > ts:
        sc, a = slam(t, ts); place(c, rate_tag('#3  SMS ALERTS', '15 PAISE', 'each, up to ₹100 a quarter', BLUE, 460, 96), 790, 860, sc, 3, a)
    if t > te:
        q = pp(t, te, 0.35, 1.3); place(c, card(900, 190, (255, 236, 120)), 540, 1220, q, -1)
        if q > 0.6:
            place(c, text_img('UP TO ₹700 A YEAR', 'anton', 80, RED), 540, 1190, 1.0, -1)
            place(c, text_img('before you spend a single rupee', 'mark', 42, INK), 540, 1265, 1.0, -1)
    foot(c, ['ICICI Bank Regular Savings: debit card fee ₹300 a year (from 1 Jul 2025);',
             'SMS alerts 15 paise each, capped at ₹100 a quarter. ₹300 + 4 x ₹100 = ₹700.',
             'Taxes extra at prevailing rates. Charges differ by bank and account.'], 1530)


def s3(c, t):
    i = 2
    head_tag(c, '#4 AND #5: EVERY EXTRA VISIT')
    ta = at(i, 'ATM', -0.2); t23 = at(i, 'twenty three', -0.2); tb = at(i, 'branch', -0.2); t15 = at(i, 'one fifty', -0.2)
    if t > ta:
        place(c, rate_tag('#4  ATM', '₹23' if t > t23 else '₹ ?', 'each, after free ones', INK), 290, 560, pp(t, ta, 0.35, 1.5), -3)
    if t > t23:
        sc, a = slam(t, t23); place(c, stamp_c('PER WITHDRAWAL', RED, 44, -6, 31), 300, 780, sc, 0, a)
    if t > tb:
        place(c, rate_tag('#5  BRANCH CASH', '₹150' if t > t15 else '₹ ?', 'after 3 free a month', GOLD), 790, 960, pp(t, tb, 0.35, 1.5), 3)
    if t > t15:
        sc, a = slam(t, t15); place(c, stamp_c('PER VISIT', RED, 44, 5, 32), 790, 1180, sc, 0, a)
    foot(c, ['ICICI Bank: ATM ₹23 per withdrawal after 5 free a month at its own ATMs,',
             'after 3 at other banks in 6 metros (RBI cap ₹23 from 1 May 2025). Branch cash',
             'deposit or withdrawal: 3 free a month, then ₹150 each. Taxes extra.'], 1530)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place(c, label('5 BANK CHARGES CHEAT SHEET', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 640), 540, 610, q, 0.6)
    if q > 0.6:
        rows = [('LOW BALANCE', 'UP TO ₹500/MONTH', RED), ('DEBIT CARD', '₹300/YEAR', ORG), ('SMS ALERTS', 'UP TO ₹100/QTR', BLUE),
                ('ATM', '₹23 AFTER FREE', INK), ('BRANCH CASH', '₹150 AFTER 3', GOLD), ('THE FIX', 'ZERO-BALANCE A/C', GRN2)]
        for k, (n, v, col) in enumerate(rows):
            y = 355 + k * 92
            place(c, text_img(n, 'anton', 46, col), 270, y)
            place(c, text_img(v, 'anton', 50, INK), 710, y)
        place(c, text_img('ICICI Bank Regular Savings schedule. Taxes extra. Your bank may differ.', 'type', 22, GREY, 1), 540, 905)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO WITHDRAWS ₹200 AT A TIME', RED, 40, -3, 163), 540, 1060, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 130, (253, 251, 246)), 540, 1230, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "FEES" FOR THE CHECKLIST', 'anton', 58, INK), 540, 1230)
    foot(c, ['Sources: ICICI Bank service charges (Regular Savings), RBI (ATM charges,',
             'BSBD zero-balance account), Outlook Money (15 Dec 2026).',
             'Not financial advice. Education only.'], 1560)


SCENES = [s1, s2, s3, s4]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'most', -0.2), at(1, 'debit card', -0.2), at(1, 'SMS', -0.2), at(2, 'twenty three', -0.2),
            at(2, 'one fifty', -0.2), at(3, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('5 BANK CHARGES', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
