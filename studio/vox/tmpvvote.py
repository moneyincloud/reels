"""Tata Motors PV postal ballot (SLTI Scheme 2026) explained: PSUs, dilution, vesting, how to vote (collage, female VO)"""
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

SH = ROOT + 'tmpvvote/'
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
# Source: TMPVL Notice of Postal Ballot (dispatched 28 Nov 2026). Price: NSE ₹260.85 on 30 Nov 2026 (INDmoney).


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def envelope(c, x, y, s, open_q=0.0):
    w, h = int(520 * s), int(340 * s)
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 10 + w, 10 + h), fill=(253, 251, 246), outline=INK, width=6)
    fy = 10 + int(h * 0.55 * (1 - 2 * open_q))
    d.line((10, 10, 10 + w // 2, fy), fill=INK, width=6); d.line((10 + w, 10, 10 + w // 2, fy), fill=INK, width=6)
    place(c, im, x, y)


def textcard(c, t, tk, y, lines, w=940, fill=(253, 251, 246), rot=0, h=None):
    if t < tk: return
    h = h or 70 + 72 * len(lines); q = pp(t, tk, 0.35, 1.25)
    place(c, card(w, h, fill), 540, y, q, rot)
    if q > 0.6:
        for k, (txt, f, sz, col) in enumerate(lines):
            place(c, text_img(txt, f, sz, col), 540, y - h / 2 + 70 + 72 * k)


def s1(c, t):
    i = 0
    place(c, label('TATA MOTORS PV SHAREHOLDERS', NAVY), 540, 240, pp(t, 0.1))
    te = at(i, 'postal ballot', -0.4)
    q = eo(prog(t, 0.3, 0.6))
    if q > 0: envelope(c, 540, 640, 1.2 * q, clamp((t - te) / 0.6) if t > te else 0)
    if t > te:
        sc, a = slam(t, te + 0.3); place(c, stamp_c('POSTAL BALLOT', RED, 104, -6, 101), 540, 640, sc, 0, a)
    tw = at(i, 'what you are voting', -0.3)
    if t > tw: place_text(c, 'what are you voting on?', 'mark', 66, INK, 540, 1000, t, 'wv', tw, 'slide', rot=-2)
    tp = at(i, 'plain words', -0.3)
    if t > tp: place(c, label('VOTING OPEN TILL 28 DEC', RED), 540, 1180, pp(t, tp), 2)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place_text(c, '2 SPECIAL RESOLUTIONS', 'anton', 96, INK, 540, 270, t, 'sr', T0 + 0.05, 'pop')
    textcard(c, t, at(i, 'One', -0.3), 560, [('1', 'anton', 70, RED), ('NEW EMPLOYEE SHARE SCHEME', 'anton', 64, INK), ('"TMPVL SLTI SCHEME 2026"', 'type', 36, GREY)], rot=-1)
    textcard(c, t, at(i, 'Two', -0.3), 980, [('2', 'anton', 70, RED), ('EXTEND IT TO SUBSIDIARIES', 'anton', 64, INK), ('+ TMGSL & TMDALL (50:50 WITH TATA MOTORS LTD)', 'type', 30, GREY)], rot=1)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    place_text(c, 'WHY NOW?', 'anton', 120, INK, 540, 270, t, 'wn', T0 + 0.05, 'pop')
    td = at(i, 'demerger', -0.3)
    if t > td:
        q = pp(t, td, 0.4, 1.2); place(c, card(900, 220), 540, 520, q, -1)
        if q > 0.6:
            place(c, text_img('OLD TATA MOTORS SPLIT IN TWO', 'anton', 60, INK), 540, 470)
            place(c, text_img('effective 1 Oct 2025', 'type', 34, GREY, 1), 540, 560)
    tc = at(i, 'commercial vehicles', -0.3)
    if t > tc:
        q = pp(t, tc, 0.35, 1.25); place(c, card(440, 220), 290, 820, q, -2)
        if q > 0.6:
            place(c, text_img('TRUCKS & BUSES', 'anton', 50, ORG), 290, 780); place(c, text_img('TATA MOTORS LTD', 'anton', 50, INK), 290, 860)
    if t > tc + 0.5:
        q = pp(t, tc + 0.5, 0.35, 1.25); place(c, card(440, 220), 790, 820, q, 2)
        if q > 0.6:
            place(c, text_img('CARS', 'anton', 54, GRN), 790, 780); place(c, text_img('TATA MOTORS PV', 'anton', 50, INK), 790, 860)
    to = at(i, 'old twenty', -0.3)
    if t > to:
        sc, a = slam(t, to); place(c, stamp_c('2024 SCHEME: NO NEW GRANTS', RED, 70, -4, 103), 540, 1150, sc, 0, a)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'WHAT EMPLOYEES GET', 'anton', 100, INK, 540, 270, t, 'eg', T0 + 0.05, 'pop')
    textcard(c, t, at(i, 'performance share', -0.3), 520, [('PERFORMANCE SHARE UNIT', 'anton', 64, NAVY), ('(PSU)', 'type', 40, GREY)])
    tb = at(i, 'buy one share', -0.3)
    if t > tb:
        sc, a = slam(t, tb); place(c, stamp_c('1 SHARE FOR ₹2', GRN, 110, -4, 107), 540, 780, sc, 0, a)
    tp = at(i, "today's price", -0.3)
    if t > tp:
        q = pp(t, tp, 0.4, 1.2); place(c, card(760, 300, (255, 250, 236)), 540, 1100, q, 1)
        if q > 0.6:
            place(c, text_img('SHARE PRICE TODAY', 'type', 36, GREY, 2), 540, 1000)
            n = 2 + 258.85 * eo(prog(t, tp + 0.2, 0.9))
            place(c, text_img(f'₹{n:,.0f}', 'anton', 140, INK), 540, 1120)
    src(c, t, 'NSE close ₹260.85, 30 Nov 2026', tp + 0.5, 1300)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place_text(c, 'THE CAP', 'anton', 120, INK, 540, 270, t, 'cp', T0 + 0.05, 'pop')
    tl = at(i, 'fifty lakh', -0.3)
    if t > tl:
        n = int(50 * eo(prog(t, tl, 0.8))); place(c, text_img(f'{n} LAKH PSUs', 'anton', 140, NAVY), 540, 560, pp(t, tl, 0.3, 1.2))
    tw = at(i, 'worth', -0.2)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('UP TO ₹129 CRORE', RED, 110, -5, 109), 540, 850, sc, 0, a)
    ts = at(i, 'spread over', -0.3)
    if t > ts: place_text(c, 'in total, spread over years', 'mark', 58, INK, 540, 1050, t, 'so', ts, 'slide', rot=-2)
    src(c, t, '50 lakh x (₹260.85 - ₹2) = about ₹129 Cr', tw + 0.5, 1240)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    place_text(c, 'WHAT ABOUT YOU?', 'anton', 106, INK, 540, 250, t, 'wy', T0 + 0.05, 'pop')
    tn = at(i, 'brand-new', -0.3)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('BRAND-NEW SHARES', NAVY, 92, -3, 139), 540, 420, sc, 0, a)
    if t > tn + 0.8: place_text(c, 'not bought from the market', 'mark', 48, INK, 540, 540, t, 'nb', tn + 0.8, 'slide', rot=-2)
    textcard(c, t, at(i, 'share count', -0.3), 680, [('YOUR SHARES: SAME', 'anton', 66, GRN)], h=140)
    td = at(i, 'diluted', -0.3)
    if t > td:
        sc, a = slam(t, td); place(c, stamp_c('MAX DILUTION 0.13%', ORG, 96, -4, 113), 540, 870, sc, 0, a)
    tk = at(i, 'thousand shares', -0.4)
    if t > tk:
        q = pp(t, tk, 0.4, 1.2); place(c, card(900, 220, (255, 250, 236)), 540, 1100, q, 1)
        if q > 0.6:
            place(c, text_img('1,000', 'anton', 96, INK), 290, 1100)
            marker_line(c, [(420, 1100), (570, 1100)], eo(prog(t, tk + 0.3, 0.4)), RED, 10, head=True, head_size=34)
            if t > tk + 0.6: place(c, text_img('LIKE 999', 'anton', 90, RED), 790, 1100)
    tl = at(i, 'no lock-in', -0.3)
    if t > tl:
        sc, a = slam(t, tl); place(c, stamp_c('NO LOCK-IN: CAN SELL AT ONCE', RED, 66, 3, 149), 540, 1330, sc, 0, a)
    src(c, t, 'Max 0.14% including all older outstanding PSUs (notice)', td + 0.6, 1470)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place_text(c, 'WHEN DO THEY VEST?', 'anton', 100, INK, 540, 260, t, 'wv', T0 + 0.05, 'pop')
    chips = [('MARKET SHARE', 'market share'), ('EBITDA %', 'EBITDA'), ('CASH FLOW', 'cash flow'), ('QUALITY', 'quality'), ('SERVICE SCORE', 'service')]
    for k, (txt, ph) in enumerate(chips):
        tk = at(i, ph, -0.3)
        if t < tk: continue
        x = (300, 780)[k % 2] if k < 4 else 540; y = 450 + (k // 2) * 140
        place(c, HK_pill(txt, (GRN, TEAL, NAVY, ORG, GRN)[k]), x, y, pp(t, tk, 0.3, 1.3), (-2, 2)[k % 2])
    tn = at(i, 'Not to the share', -0.3)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('NOT SHARE PRICE', RED, 100, -5, 127), 540, 920, sc, 0, a)
    th = at(i, 'half still', -0.4)
    if t > th:
        textcard(c, t, at(i, 'Even below', -0.3), 1200, [('BELOW 80% OF TARGET', 'anton', 58, INK), ('50% STILL VESTS', 'anton', 72, RED)], rot=1)
    src(c, t, '3-year performance · min 1 yr, max 4 yrs after grant', T0 + 1.5, 1420)


def HK_pill(txt, col):
    t = text_img(txt, 'anton', 56, CREAM); w, h = t.size[0] + 70, 104
    im = Image.new('RGBA', (w + 10, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((5, 5, 5 + w, 5 + h), 50, fill=col, outline=INK, width=5)
    im.alpha_composite(t, (5 + 35, 5 + (h - t.size[1]) // 2)); return im


def s8(c, t):
    i = 7; T0 = STARTS[i]
    place_text(c, 'HOW TO VOTE', 'anton', 120, INK, 540, 260, t, 'hv', T0 + 0.05, 'pop')
    steps = [('HELD SHARES ON 23 NOV 2026?', 'November'), ('E-VOTE TILL 28 DEC, 5 PM', 'December'), ('NSDL OR YOUR BROKER APP', 'NSDL'), ('PICK: FOR  /  AGAINST', 'Vote for')]
    for r, (txt, ph) in enumerate(steps):
        tk = at(i, ph, -0.4)
        if t < tk: continue
        y = 480 + r * 190; q = pp(t, tk, 0.35, 1.25)
        place(c, card(940, 160), 540, y, q, (-1, 0.8, -0.6, 0.7)[r])
        if q > 0.6:
            d = ImageDraw.Draw(c); d.rounded_rectangle((100, y - 40, 180, y + 40), 14, fill=NAVY, outline=INK, width=4)
            place(c, text_img(str(r + 1), 'anton', 64, CREAM), 140, y)
            c.alpha_composite(text_img(txt, 'anton', 56, INK), (210, int(y - 38)))
    tp = at(i, 'No proxy', -0.3)
    if t > tp: place(c, label('NO PROXY VOTING', NAVY), 540, 1230, pp(t, tp), -2)
    tt = at(i, 'three times', -0.4)
    if t > tt:
        sc, a = slam(t, tt); place(c, stamp_c('PASSES IF FOR = 3x AGAINST', RED, 64, -4, 131), 540, 1370, sc, 0, a)
    tr = at(i, 'result comes', -0.3)
    if t > tr: place(c, label('RESULT BY 30 DEC, 5 PM', RED), 540, 1510, pp(t, tr), 2)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 780), 540, 550, q, -0.4)
    if q > 0.6:
        place(c, text_img('TMPV POSTAL BALLOT · CHEAT SHEET', 'anton', 52, INK), 540, 220)
        d = ImageDraw.Draw(c); d.line((90, 262, 990, 262), fill=INK, width=4)
        rows = [('WHAT', 'EMPLOYEE PSU SCHEME 2026'), ('PRICE TO EMPLOYEE', '₹2 A SHARE'), ('CAP', '50 LAKH NEW SHARES'), ('MAX DILUTION', '0.13%'),
                ('VESTING LINKED TO', 'BUSINESS, NOT PRICE'), ('LOCK-IN', 'NONE'), ('VOTE BY', '28 DEC, 5 PM')]
        for k, (a, b) in enumerate(rows):
            if t < T0 + 0.2 + 0.07 * k: continue
            y = 285 + k * 88
            c.alpha_composite(text_img(a, 'anton', 42, GREY), (110, y + 6))
            v = text_img(b, 'anton', 50, NAVY if k != 6 else RED); c.alpha_composite(v, (975 - v.size[0], y))
    SS.save_pulse(c, t, at(i, 'Save', -0.2), 540, 1080, 'SAVE THIS')
    ts = at(i, 'share it', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO A TATA MOTORS HOLDER', RED, 62, -4, 137), 540, 1240, sc, 0, a)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1400, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Source: TMPVL Postal Ballot Notice (Nov 2026). Price: NSE, 30 Nov.',
                            'Not a vote recommendation. Not a buy/sell call. Education only.', 'I may hold some of the stocks named.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1600 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = set()


def slam_times():
    return [at(0, 'postal ballot', 0.0), at(2, 'old twenty', -0.3), at(3, 'buy one share', -0.3), at(4, 'worth', -0.2),
            at(5, 'brand-new', -0.3), at(5, 'diluted', -0.3), at(5, 'no lock-in', -0.3), at(6, 'Not to the share', -0.3), at(7, 'three times', -0.4), at(8, 'share it', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 9)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('POSTAL BALLOT', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
