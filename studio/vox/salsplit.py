"""₹1 lakh salary split: pay yourself first, where every rupee goes, ₹20k SIP -> ₹1.84 Cr (collage, female VO)"""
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

SH = ROOT + 'salsplit/'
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
import math
PURP = (120, 70, 170)
# label, amount, colour, scene index where it appears, phrase
S = [('SIP', 20000, GRN, 2, 'Twenty thousand'), ('EMERGENCY FUND', 5000, TEAL, 2, 'Five thousand'), ('INSURANCE', 4000, PURP, 3, 'Four thousand'),
     ('RENT / EMI', 30000, BLUE, 4, 'Thirty thousand'), ('GROCERIES & BILLS', 15000, ORG, 5, 'Fifteen thousand'), ('TRANSPORT', 6000, NAVY, 5, 'Six thousand'),
     ('KIDS & SCHOOL', 8000, GOLD, 5, 'Eight thousand'), ('PARENTS', 5000, RED, 6, 'Five thousand'), ('FUN, GUILT-FREE', 7000, (230, 120, 160), 6, 'seven thousand')]


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def shown(t, k):
    lab, amt, col, sc, ph = S[k]
    tk = at(sc, ph, -0.3) if ph in SCRIPT[sc] else STARTS[sc]
    return tk


def note_bar(c, t, y=1180, h=150):
    """₹1,00,000 'note' split into coloured blocks as each item appears."""
    x0, W = 70, 940
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((x0 - 8, y - 8, x0 + W + 8, y + h + 8), 18, fill=(196, 222, 190), outline=INK, width=5)
    x = x0
    for k, (lab, amt, col, sc, ph) in enumerate(S):
        tk = shown(t, k)
        w = W * amt / 100000
        if t > tk:
            q = eo(prog(t, tk, 0.4)); ww = max(1, w * q)
            d.rectangle((x, y, x + ww, y + h), fill=col, outline=INK, width=3)
            if w > 70 and q > 0.9:
                tx = text_img(f'{amt // 1000}K', 'anton', 44, CREAM); c.alpha_composite(tx, (int(x + w / 2 - tx.size[0] / 2), int(y + h / 2 - tx.size[1] / 2)))
        x += w
    left = 100000 - sum(a for (_, a, _, _, _), i in zip(S, range(9)) if t > shown(t, i))
    c.alpha_composite(text_img(f'LEFT: ₹{left:,}', 'osw5', 40, INK), (x0, y + h + 24))


def item_cards(c, t, idxs, y0=520):
    for r, k in enumerate(idxs):
        lab, amt, col, sc, ph = S[k]; tk = shown(t, k)
        if t < tk: continue
        y = y0 + r * 170; q = pp(t, tk, 0.35, 1.25)
        place(c, card(900, 140), 540, y, q, (-1, 1, -0.6)[r % 3])
        if q > 0.6:
            c.alpha_composite(text_img(lab, 'anton', 56, col), (130, int(y - 34)))
            v = text_img(f'₹{amt:,}', 'anton', 64, INK); c.alpha_composite(v, (int(950 - v.size[0]), int(y - 38)))


def s1(c, t):
    i = 0
    place(c, card(900, 360), 540, 470, pp(t, 0.1), -2)
    if t > 0.3:
        place(c, text_img('SALARY CREDITED', 'type', 34, GREY, 3), 540, 360)
        place(c, text_img('₹1,00,000', 'anton', 150, GRN), 540, 480)
    tb = at(i, 'broke', -0.3)
    if t > tb:
        sc, a = slam(t, tb); place(c, stamp_c('BROKE BY THE 25TH?', RED, 96, -6, 3), 540, 820, sc, 0, a)
    tw = at(i, 'every rupee', -0.4)
    if t > tw: place_text(c, 'where every rupee should go', 'mark', 58, INK, 540, 1020, t, 'er', tw, 'slide', rot=-2)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place(c, label('RULE 1', RED), 540, 260, pp(t, T0 + 0.05))
    place_text(c, 'PAY YOURSELF FIRST', 'anton', 104, INK, 540, 380, t, 'py', T0 + 0.2, 'pop')
    tl = at(i, 'salary lands', -0.3)
    if t > tl:
        place(c, card(860, 300), 540, 680, pp(t, tl), -1)
        if t > tl + 0.2:
            place(c, text_img('DAY 1 OF THE MONTH', 'type', 32, GREY, 2), 540, 600)
            place(c, text_img('₹25,000 OUT FIRST', 'anton', 88, GRN), 540, 690)
            place(c, text_img('auto-debit, before any spending', 'type', 30, GREY, 1), 540, 780)
    note_bar(c, t)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    place_text(c, 'FUTURE YOU', 'anton', 110, GRN, 540, 300, t, 'fy', T0 + 0.05, 'pop')
    item_cards(c, t, [0, 1])
    te = at(i, 'six months', -0.3)
    if t > te: place_text(c, 'until it holds 6 months of expenses', 'mark', 46, INK, 540, 900, t, 'sm', te, 'slide', rot=-2)
    note_bar(c, t)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'PROTECTION', 'anton', 110, PURP, 540, 300, t, 'pr', T0 + 0.05, 'pop')
    item_cards(c, t, [2])
    tt = at(i, 'Term', -0.2)
    if t > tt: place(c, label('TERM COVER', PURP), 360, 760, pp(t, tt), -3)
    th = at(i, 'health', -0.2)
    if t > th: place(c, label('HEALTH COVER', TEAL), 720, 760, pp(t, th), 3)
    note_bar(c, t)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place_text(c, 'A ROOF', 'anton', 110, BLUE, 540, 300, t, 'rf', T0 + 0.05, 'pop')
    item_cards(c, t, [3])
    tf = at(i, 'forty percent', -0.3)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('ALL EMIs UNDER 40%', RED, 84, -5, 9), 540, 820, sc, 0, a)
    note_bar(c, t)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    place_text(c, 'RUNNING THE HOME', 'anton', 96, ORG, 540, 300, t, 'rh', T0 + 0.05, 'pop')
    item_cards(c, t, [4, 5, 6], 470)
    note_bar(c, t)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place_text(c, 'PEOPLE & JOY', 'anton', 110, RED, 540, 300, t, 'pj', T0 + 0.05, 'pop')
    item_cards(c, t, [7, 8])
    tg = at(i, 'earned it', -0.3)
    if t > tg:
        sc, a = slam(t, tg); place(c, stamp_c('YOU EARNED IT', GRN, 90, 5, 13), 540, 860, sc, 0, a)
    note_bar(c, t)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    place_text(c, 'NOW THE MAGIC', 'anton', 110, INK, 540, 280, t, 'nm', T0 + 0.05, 'pop')
    place(c, label('₹20,000 SIP · 12% A YEAR (ILLUSTRATION)', GRN), 540, 400, pp(t, T0 + 0.3))
    d = ImageDraw.Draw(c); base = 1300
    for k, (yrs, v, col) in enumerate(((10, 4480718, TEAL), (20, 18397147, GRN))):
        tk = at(i, 'twenty years', -0.6) if k else at(i, 'twelve percent', -0.2)
        if t < tk: continue
        q = eo(prog(t, tk, 1.0)); hg = int(760 * v / 18397147 * q)
        x = 330 + k * 420
        d.rounded_rectangle((x - 120, base - hg, x + 120, base), 14, fill=col, outline=INK, width=5)
        val = v * q
        place(c, text_img(f'₹{val / 1e7:.2f} CR' if val >= 1e7 else f'₹{val / 1e5:.1f} L', 'anton', 64, col), x, base - hg - 50)
        place(c, text_img(f'{yrs} YEARS', 'osw5', 40, GREY), x, base + 40)
    d.line((120, base, 960, base), fill=INK, width=5)
    tc = at(i, 'crore', -0.2)
    if t > tc + 0.4:
        sc, a = slam(t, tc + 0.4); place(c, stamp_c('₹1.84 CRORE', GRN, 100, -6, 17), 360, 600, sc, 0, a)
    src(c, t, 'Illustration: 12% a year is not guaranteed. You put in ₹48 L over 20 years.', T0 + 1.0, 1720)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 960), 540, 610, q, -0.4)
    if q > 0.6:
        place(c, text_img('₹1 LAKH SALARY SPLIT', 'anton', 58, INK), 540, 180)
        d = ImageDraw.Draw(c); d.line((90, 222, 990, 222), fill=INK, width=4)
        for k, (lab, amt, col, sc, ph) in enumerate(S):
            tk = T0 + 0.2 + 0.05 * k
            if t < tk: continue
            y = 246 + k * 92
            d.rounded_rectangle((100, y + 6, 140, y + 46), 8, fill=col, outline=INK, width=3)
            c.alpha_composite(text_img(lab, 'osw5', 42, INK), (160, y))
            v = text_img(f'₹{amt:,}  ·  {amt // 1000}%', 'anton', 46, INK); c.alpha_composite(v, (980 - v.size[0], y - 2))
    ts = at(i, 'Screenshot', -0.3)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SCREENSHOT THIS', RED, 84, -4, 33), 540, 1190, sc, 0, a)
    SS.save_pulse(c, t, at(i, 'Send', -0.2), 540, 1350, 'SAVE + SEND')
    tf = at(i, 'Follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1520, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['A sample split for ₹1 lakh take-home. Adjust to your city and family.', 'SIP growth at 12% a year is an illustration, not a promise.', 'Not financial advice. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1680 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = set()


def slam_times():
    return [at(0, 'broke', -0.3), at(4, 'forty percent', -0.3), at(6, 'earned it', -0.3), at(7, 'crore', 0.2), at(8, 'Screenshot', -0.3)] + [STARTS[k] + 0.05 for k in range(1, 8)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('₹1 LAKH SALARY SPLIT', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
