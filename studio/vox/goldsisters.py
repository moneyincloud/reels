"""Two sisters, ₹1 lakh of gold each in Dec 2016: 22K necklace (12% making + ~2% tax) vs gold ETF (0.69%/yr). ₹25,000 gap hook, send + comment GOLD (collage, male VO)"""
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

SH = ROOT + 'goldsisters/'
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
PINKC = (214, 90, 130)
P_TOT, P_GOLD, P_MAKE, P_TAX = 100000, 87535, 10504, 1961
NECK, ETF, GAP = 3.85, 4.11, 25400


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def hcard(w, h, title, col, tsize=50):
    im = card(w, h).copy(); d = ImageDraw.Draw(im)
    d.rectangle((5, 5, w - 6, 78), fill=col)
    tx = text_img(title, 'anton', tsize, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 40 - tx.size[1] // 2))
    return im


def lakh(v): return f'₹{v:.2f} L'


def necklace(im, cx, cy, s=1.0):
    d = ImageDraw.Draw(im)
    for k in range(15):
        a = math.pi * (0.12 + 0.76 * k / 14)
        x = cx + 120 * s * math.cos(a); y = cy - 40 * s + 95 * s * math.sin(a)
        r = 13 * s
        d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD, outline=INK, width=3)
    d.polygon([(cx, cy + 55 * s), (cx - 26 * s, cy + 92 * s), (cx, cy + 135 * s), (cx + 26 * s, cy + 92 * s)], fill=RED, outline=INK)
    d.line((cx - 26 * s, cy + 92 * s, cx + 26 * s, cy + 92 * s), fill=INK, width=3)


def etf_icon(im, cx, cy, s=1.0):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((cx - 70 * s, cy - 100 * s, cx + 70 * s, cy + 110 * s), 18, fill=(250, 248, 240), outline=INK, width=5)
    d.rectangle((cx - 52 * s, cy - 72 * s, cx + 52 * s, cy + 70 * s), fill=(255, 244, 200), outline=INK, width=3)
    pts = [(cx - 44 * s, cy + 50 * s), (cx - 20 * s, cy + 20 * s), (cx + 2 * s, cy + 32 * s), (cx + 22 * s, cy - 18 * s), (cx + 44 * s, cy - 50 * s)]
    d.line(pts, fill=GRN, width=int(7 * s))
    d.ellipse((cx - 10 * s, cy + 84 * s, cx + 10 * s, cy + 104 * s), outline=INK, width=3)
    tx = text_img('ETF', 'anton', int(34 * s), INK); im.alpha_composite(tx, (int(cx - tx.size[0] / 2), int(cy - 70 * s)))


def sister(name, col, kind, sub):
    im = hcard(420, 420, name, col, 54).copy()
    (necklace if kind == 'n' else etf_icon)(im, 210, 220, 1.0)
    tx = text_img(sub, 'type', 30, GREY, 1); im.alpha_composite(tx, (210 - tx.size[0] // 2, 370))
    return im


def s1(c, t):
    i = 0
    place(c, label('TWO SISTERS · ₹1 LAKH OF GOLD EACH', NAVY), 540, 220, 1, -2)
    sc, a = slam(t, -0.15); place(c, stamp_c('₹25,000', RED, 210, -4, 171), 540, 460, sc, 0, a)
    place(c, text_img('LOST BY ONE SISTER', 'anton', 84, INK), 540, 680)
    for k, (tk, x, nm, col, kind, sub) in enumerate(((0.2, 285, 'PRIYA', PINKC, 'n', 'gold necklace'), (0.45, 795, 'KAVYA', TEAL, 'e', 'gold ETF'))):
        if t < tk: continue
        place(c, sister(nm, col, kind, sub), x, 1020 + 6 * math.sin(t * 2 + k), pp(t, tk, 0.45, 1.4), -3 + 6 * k)
    if t > 0.7: place(c, text_img('VS', 'anton', 90, RED), 540, 1020, pp(t, 0.7), 0)
    ts = at(i, 'Same gold', -0.3)
    if t > ts: place_text(c, 'same gold, same year: 2016', 'mark', 56, INK, 540, 1320, t, 'sg', ts, 'slide', rot=-2)
    src(c, t, 'Names fictional. Real gold prices.', 0.3, 1700)


def split_bar(c, t, y0, y1, parts, tk):
    d = ImageDraw.Draw(c); x0, x1 = 80, 1000; x = x0
    for k, (v, col, lab) in enumerate(parts):
        tp = tk[k]
        if t < tp: break
        q = eo(prog(t, tp, 0.5)); w = (x1 - x0) * v / P_TOT * q
        d.rectangle((x, y0, x + w, y1), fill=col, outline=INK, width=5)
        if lab and q > 0.8:
            place(c, text_img(lab, 'anton', 46 if w > 250 else 30, CREAM if col != GOLD else INK), x + w / 2, (y0 + y1) / 2)
        x += w


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place(c, hcard(640, 100, 'PRIYA · DEC 2016', PINKC, 60).crop((0, 0, 680, 90)), 540, 220, pp(t, T0 + 0.05), -1)
    place(c, text_img('₹1,00,000', 'anton', 120, INK), 360, 390, pp(t, at(i, 'one lakh', -0.3)), 0)
    tn = at(i, 'necklace', -0.4)
    if t > tn:
        im = card(300, 260).copy(); necklace(im, 150, 120, 0.9); place(c, im, 860, 400, pp(t, tn, 0.4, 1.3), 6)
    tm = at(i, 'Twelve percent', -0.3); tx_ = at(i, 'plus tax', -0.3); tg = at(i, 'Only', -0.3)
    split_bar(c, t, 560, 700, [(P_GOLD, GOLD, 'GOLD'), (P_MAKE, RED, '12%'), (P_TAX, GREY, '')], [tg, tm, tx_])
    rows = [(tm, 'MAKING CHARGES 12%', f'₹{P_MAKE:,}', RED), (tx_, 'TAX ~2% (2016)', f'₹{P_TAX:,}', GREY), (tg, 'ACTUAL GOLD', f'₹{P_GOLD:,}', GOLD)]
    for k, (tk, a, b, col) in enumerate(rows):
        if t < tk: continue
        y = 830 + k * 170; q = pp(t, tk, 0.35, 1.3)
        im = card(900, 140).copy(); dd = ImageDraw.Draw(im); dd.rectangle((5, 5, 40, 134), fill=col)
        im.alpha_composite(text_img(a, 'anton', 50, INK), (70, 38))
        tb = text_img(b, 'anton', 66, RED if k < 2 else INK); im.alpha_composite(tb, (870 - tb.size[0], 30))
        place(c, im, 540, y, q, -1 + k)
    if t > tg + 0.4:
        sc, a = slam(t, tg + 0.4); place(c, stamp_c('₹12,465 GONE ON DAY ONE', RED, 58, -3, 41), 540, 1390, sc, 0, a)
    src(c, t, 'Making: typical 5-25% (ClearTax); 12% used here.', T0 + 0.3, 1620)
    src(c, t, '2016 tax: 1% excise + 1-2% state VAT (IIFL). GST since Jul 2017.', T0 + 0.3, 1660)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    place(c, hcard(640, 100, 'KAVYA · DEC 2016', TEAL, 60).crop((0, 0, 680, 90)), 540, 220, pp(t, T0 + 0.05), 1)
    place(c, text_img('₹1,00,000', 'anton', 120, INK), 360, 390, pp(t, T0 + 0.15), 0)
    im = card(260, 280).copy(); etf_icon(im, 130, 140, 1.0); place(c, im, 870, 410, pp(t, T0 + 0.3, 0.4, 1.3), -6)
    tn = at(i, 'No making', -0.3)
    split_bar(c, t, 560, 700, [(P_TOT, GOLD, 'ALL OF IT IN GOLD')], [T0 + 0.4])
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('NO MAKING CHARGES', GRN, 76, -3, 63), 540, 840, sc, 0, a)
    tf = at(i, 'Just a fee', -0.3)
    if t > tf:
        im = hcard(760, 380, 'YEARLY FEE (EXPENSE RATIO)', TEAL, 46).copy()
        tx = text_img('0.69%', 'anton', 150, INK); im.alpha_composite(tx, (380 - tx.size[0] // 2, 100))
        tx = text_img('Nippon India ETF Gold BeES', 'type', 30, GREY, 1); im.alpha_composite(tx, (380 - tx.size[0] // 2, 320))
        place(c, im, 540, 1230 + 5 * math.sin(t * 2), pp(t, tf, 0.45, 1.3), 1)
    src(c, t, 'Expense ratio: Value Research, Oct 2026. Example ETF,', T0 + 0.3, 1620)
    src(c, t, 'not a recommendation. Brokerage + demat apply.', T0 + 0.3, 1660)


def vbar(c, t, x, base, maxh, v, vmax, col, tk, lab, w=250, fmt=lakh, size=70):
    if t < tk: return 0
    d = ImageDraw.Draw(c); q = eo(prog(t, tk, 0.9)); hg = int(v / vmax * maxh * q)
    d.rounded_rectangle((x - w / 2, base - hg, x + w / 2, base), 14, fill=col, outline=INK, width=6)
    place(c, text_img(fmt(v * q), 'anton', size, INK), x, base - hg - 48)
    place(c, text_img(lab, 'anton', 44, INK), x, base + 44)
    return hg


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place(c, label('10 YEARS LATER · 24K GOLD PER 10 g', NAVY), 540, 210, pp(t, T0 + 0.05), -1)
    # price arrow 2016 -> 2026
    tp = at(i, 'one lakh twenty', -0.4)
    place(c, text_img('₹28,300', 'anton', 84, GREY), 250, 330, pp(t, T0 + 0.1), 0)
    place(c, text_img('2016', 'type', 30, GREY, 1), 250, 400)
    if t > tp:
        q = eo(prog(t, tp, 0.4)); ImageDraw.Draw(c).line((420, 330, 420 + 200 * q, 330), fill=INK, width=8)
        if q > 0.9: ImageDraw.Draw(c).polygon([(630, 330), (600, 312), (600, 348)], fill=INK)
        place(c, text_img('₹1,24,520', 'anton', 84, INK), 830, 330, pp(t, tp + 0.2), 0)
        place(c, text_img('1 Dec 2026', 'type', 30, GREY, 1), 830, 400)
        sc, a = slam(t, tp + 0.3); place(c, stamp_c('4.4X', GRN, 64, 6, 13), 540, 440, sc, 0, a)
    base = 1300
    tn = at(i, 'The necklace', -0.3); te = at(i, 'The E T F', -0.3)
    vbar(c, t, 300, base, 560, NECK, ETF, PINKC, tn, 'NECKLACE')
    vbar(c, t, 780, base, 560, ETF, ETF, TEAL, te, 'GOLD ETF')
    ImageDraw.Draw(c).line((90, base, 990, base), fill=INK, width=6)
    if t > tn: place(c, text_img('full 22K rate, best case', 'type', 28, GREY, 1), 300, base + 96)
    if t > te: place(c, text_img('after 0.69%/yr fee', 'type', 28, GREY, 1), 780, base + 96)
    if t > te + 0.8:
        sc, a = slam(t, te + 0.8); place(c, stamp_c('GAP: ABOUT ₹25,000', RED, 72, -4, 91), 540, 1520, sc, 0, a)
    src(c, t, '24K Delhi: ₹28,300 on 31 Dec 2016 (PTI/Business Standard);', T0 + 0.3, 1640)
    src(c, t, '₹1,24,520 on 1 Dec 2026 (Business Today). Our maths, before tax on sale.', T0 + 0.3, 1680)


def sheet(w=900, h=840):
    im = card(w, h).copy(); d = ImageDraw.Draw(im)
    d.rectangle((5, 5, w - 6, 100), fill=INK)
    tx = text_img('₹1 LAKH OF GOLD · 2016 TO 2026', 'anton', 56, YEL); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 22))
    rows = [('22K NECKLACE', '₹3.85 L', PINKC, 'making + tax lost on day one'),
            ('GOLD ETF', '₹4.11 L', TEAL, 'after 0.69% a year fee'),
            ('THE GAP', '₹25,400', RED, 'but Priya got to wear hers')]
    for k, (a, b, col, s) in enumerate(rows):
        y = 140 + k * 200
        d.rounded_rectangle((30, y, w - 30, y + 170), 16, outline=col, width=6)
        im.alpha_composite(text_img(a, 'anton', 54, col), (60, y + 22))
        tb = text_img(b, 'anton', 76, INK); im.alpha_composite(tb, (w - 60 - tb.size[0], y + 30))
        im.alpha_composite(text_img(s, 'type', 28, GREY, 1), (60, y + 112))
    tx = text_img('Rule: wear jewellery, invest in ETF / digital forms.', 'type', 28, INK, 1); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 755))
    return im


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, sheet(), 540, 610, pp(t, T0 + 0.05, 0.4, 1.3), -1)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO YOUR SISTER', RED, 70, -3, 163), 540, 1150, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 150, (255, 236, 120)), 540, 1360, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "GOLD" FOR THE SHEET', 'anton', 62, INK), 540, 1360)
    for k, ln in enumerate(['Illustration with real prices; not guaranteed. Gold can fall.', 'Jeweller buyback may deduct more. Tax on sale not shown.', 'Not financial advice. Education only.']):
        place_text(c, ln, 'type', 24, GREY, 540, 1540 + k * 38, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'Only', 0.1), at(2, 'No making', -0.3), at(3, 'one lakh twenty', -0.1), at(3, 'The E T F', 0.5),
            at(4, 'Send this', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 5)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('JEWELLERY vs GOLD ETF', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
