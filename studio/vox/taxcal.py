"""Money calendar 2027: every deadline. ₹5,000 late ITR fee hook, 7-date calendar fills in, send + comment CALENDAR (collage, male VO)"""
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

SH = ROOT + 'taxcal/'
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
PURP = (120, 70, 170); MANILA = (236, 206, 140); MANILA_D = (214, 180, 110)
@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


# date, label, sub-note, scene, phrase
ITEMS = [('15 MAR', 'LAST ADVANCE TAX', '100% of tax year 2026-27 paid by now', 1, 'March fifteen'),
         ('31 MAR', 'TAX-SAVING DEADLINE', 'PPF ₹500 · SSY ₹250 · NPS ₹1,000 minimum', 1, 'March thirty'),
         ('15 JUN', 'ADVANCE TAX #1', '15% of tax year 2027-28', 2, 'June'),
         ('31 JUL', 'FILE YOUR ITR', 'ITR-1/2 · business (no audit): 31 Aug', 2, 'July'),
         ('15 SEP', 'ADVANCE TAX #2', '45% paid by now', 2, 'September'),
         ('15 DEC', 'ADVANCE TAX #3', '75% paid by now', 3, 'December fifteen'),
         ('31 DEC', 'LAST DATE: LATE ITR', 'belated return for tax year 2026-27', 3, 'December thirty')]
COLS = [RED, GRN, BLUE, RED, BLUE, BLUE, PURP]


def t_of(k):
    return at(ITEMS[k][3], ITEMS[k][4], -0.25)


def tick(c, x, y, p, col=GRN, s=1.0):
    if p <= 0: return
    pts = [(x - 22 * s, y + 2 * s), (x - 6 * s, y + 20 * s), (x + 26 * s, y - 22 * s)]
    marker_line(c, pts, p, col, int(11 * s))


def board(c, t, top=170, bot=1660, done=False):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((70, top, 700, top + 100), 22, fill=MANILA_D, outline=INK, width=6)
    c.alpha_composite(text_img('MONEY CALENDAR 2027', 'anton', 46, INK), (100, top + 16))
    d.rounded_rectangle((60, top + 74, 1020, bot), 26, fill=MANILA, outline=INK, width=6)
    d.rounded_rectangle((86, top + 100, 994, bot - 26), 18, fill=(253, 251, 246), outline=INK, width=4)
    n = len(ITEMS); y0 = top + 200; step = (bot - 120 - y0) / (n - 1)
    for k, (dt, nm, sub, sc, ph) in enumerate(ITEMS):
        y = y0 + k * step; tk = 0 if done else t_of(k)
        on = done or t >= tk
        q = 1.0 if done else eo(prog(t, tk, 0.4))
        # date tile (calendar page)
        d.rounded_rectangle((112, y - 70, 262, y + 70), 14, fill=(255, 255, 255), outline=INK, width=4)
        d.rectangle((114, y - 68, 260, y - 30), fill=COLS[k] if on else (200, 194, 184))
        day, mon = dt.split()
        place(c, text_img(mon, 'anton', 30, CREAM), 187, y - 49)
        place(c, text_img(day, 'anton', 64, INK if on else (200, 194, 184)), 187, y + 18)
        if k < n - 1: d.line((300, y + step / 2, 960, y + step / 2), fill=(220, 212, 198), width=2)
        if on:
            ti = text_img(nm, 'anton', 58, COLS[k])
            place(c, ti, 300 + ti.size[0] / 2 + 20 * (1 - q), y - 22, 1, 0, clamp(q * 2))
            if q > 0.4: c.alpha_composite(text_img(sub, 'type', 27, GREY, 1), (302, int(y + 18)))
            tick(c, 930, y - 22, 1.0 if done else prog(t, tk + 0.15, 0.3), s=0.85)


def s1(c, t):
    i = 0
    sc, a = slam(t, -0.15); place(c, stamp_c('₹5,000', RED, 190, -4, 171), 540, 350, sc, 0, a)
    place(c, text_img('LATE FEE IF YOU MISS YOUR ITR DATE', 'anton', 64, INK), 540, 610)
    place(c, text_img('₹1,000 if total income is up to ₹5 lakh. Sec 428, Income-tax Act 2025', 'type', 23, GREY, 1), 540, 684)
    place(c, text_img('(applies from tax year 2026-27). Plus 1% a month interest on unpaid tax.', 'type', 23, GREY, 1), 540, 716)
    td = at(i, 'every money', -0.3)
    if t > td: place(c, label('EVERY DEADLINE', RED), 540, 860, pp(t, td), -2)
    tw = at(i, '2027', -0.5)
    if t > tw: place_text(c, 'month by month, all of 2027', 'mark', 60, INK, 540, 990, t, 'fy', tw, 'slide', rot=-2)
    pages = [('MAR', RED), ('JUN', BLUE), ('JUL', RED), ('SEP', BLUE), ('DEC', PURP), ('DEC', GRN)]
    for k, (nm, col) in enumerate(pages):
        tk = -0.9 + 0.12 * k
        if t < tk: continue
        q = eo(prog(t, tk, 0.5)); r = random.Random(k)
        x = 210 + (k % 3) * 330 + r.uniform(-20, 20); y = 1260 + (k // 3) * 250 + r.uniform(-20, 20)
        im = card(220, 190).copy(); ImageDraw.Draw(im).rectangle((5, 5, 214, 56), fill=col)
        tx = text_img(nm, 'anton', 40, CREAM); im.alpha_composite(tx, (110 - tx.size[0] // 2, 8))
        dd = text_img(ITEMS[[0, 2, 3, 4, 5, 6][k]][0].split()[0], 'anton', 84, INK); im.alpha_composite(dd, (110 - dd.size[0] // 2, 66))
        place(c, im, x, y - 200 * (1 - q), 1, r.uniform(-14, 14) + 4 * math.sin(t * 2 + k), clamp(q * 2))


def s_board(c, t):
    board(c, t)


def s4(c, t):
    board(c, t)
    tf = at(3, 'Screenshot', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('SCREENSHOT THIS', GRN, 56, 5, 157), 760, 1780, sc, 0, a)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    sub = Image.new('RGBA', (W, H), (0, 0, 0, 0)); board(sub, t, done=True)
    sub = sub.crop((40, 150, 1040, 1680)).resize((640, 979), Image.LANCZOS)
    place(c, sub, 540, 140 + 490 + 10, pp(t, T0 + 0.05, 0.4, 1.3), -1.5)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHO FILES AT MIDNIGHT ON 31 JULY', RED, 40, -3, 163), 540, 1265, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 150, (255, 236, 120)), 540, 1450, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "CALENDAR" FOR THE LIST', 'anton', 58, INK), 540, 1450)
    for k, ln in enumerate(['Advance tax only if tax due is ₹10,000+ (sec 403, 408). Fees: sec 428.', 'Sources: Income Tax Dept, Taxmann, Business Today, Angel One.', 'Not financial advice. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1600 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s_board, s_board, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(3, 'Screenshot', -0.2), at(4, 'Send this', -0.2)] + [t_of(k) for k in range(len(ITEMS))] + [STARTS[k] + 0.05 for k in range(1, 5)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('MONEY CALENDAR 2027', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
