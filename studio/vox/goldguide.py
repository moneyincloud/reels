"""Gold buying guide: ₹8,520 24K vs 22K gap on one sovereign (Chennai 16 Dec 2026), 22K916, HUID + BIS CARE, making %, 3% GST, 2x compensation (collage, male VO, comment HUID)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'goldguide/'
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


GRN2 = (40, 140, 80)
# ---- data ----
# Chennai retail rate, 16 Dec 2026 (Goodreturns, indicative, excl. GST/TCS/levies): 24K ₹12,775/g (8 g ₹1,02,200),
#   22K ₹11,710/g (8 g ₹93,680). Gap on one sovereign (8 g) = ₹8,520.
# BIS hallmarking FAQ: since 1 Jul 2021 a hallmark = BIS logo + purity (caratage & fineness, e.g. 22K916) + 6-digit
#   alphanumeric HUID. IS 1417:2016 grades 14K585, 18K750, 20K833, 22K916, 23K958, 24K995.
# Sale without 6-digit HUID not permitted after 31 Mar 2023 (Ministry of Consumer Affairs / vikaspedia).
# BIS consumer protection: verify HUID in BIS CARE app; short purity -> compensation = 2x the shortfall value for the
#   weight sold + testing charges (BIS Rules 2018, rule 49).
# GST on gold jewellery: 3% on the total transaction value, making charges included (CGST 1.5% + SGST 1.5%).
R24, R22 = 12775, 11710
G24, G22 = R24 * 8, R22 * 8
GAP = G24 - G22
MK = 0.12
MAKE = G22 * MK; GST = (G22 + MAKE) * 0.03; TOT = G22 + MAKE + GST
def inr(v):
    s = str(int(round(v)))
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


@functools.lru_cache(None)
def rate_tag(top, rate, sub, col, w=420):
    h = 330
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(253, 250, 240), outline=INK, width=6)
    d.rectangle((6, 6, w - 7, 86), fill=col); d.line((6, 86, w - 7, 86), fill=INK, width=5)
    tx = text_img(top, 'anton', 50, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 46 - tx.size[1] // 2))
    tx = text_img(rate, 'anton', 104, INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 175 - tx.size[1] // 2))
    tx = text_img(sub, 'osw5', 36, GREY); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 280 - tx.size[1] // 2))
    return cutout(im, border=5, shadow=0.3)


@functools.lru_cache(None)
def tick_row(txt, good, w=860, fs=50):
    h = 104
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = GRN2 if good else RED
    d.ellipse((10, 14, 86, 90), fill=col, outline=INK, width=4)
    if good: d.line([(28, 54), (44, 70), (70, 36)], fill=CREAM, width=10, joint='curve')
    else: d.line([(32, 36), (64, 68)], fill=CREAM, width=10); d.line([(64, 36), (32, 68)], fill=CREAM, width=10)
    tx = text_img(txt, 'anton', fs, INK); im.alpha_composite(tx, (112, h // 2 - tx.size[1] // 2))
    return im


def head_tag(c, txt):
    place(c, label(txt, INK), 540, 215, 1.0, -1.5)




@functools.lru_cache(None)
def hallmark(scale=1.0, huid='HU1D23'):
    """Generic drawing of the 3-mark hallmark: BIS-style triangle, purity, 6-char HUID (example code)."""
    w, h = int(760 * scale), int(200 * scale)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(20 * scale), fill=(250, 236, 190), outline=INK, width=max(3, int(6 * scale)))
    cw = w / 3
    for k in (1, 2): d.line((cw * k, 10, cw * k, h - 10), fill=INK, width=max(2, int(4 * scale)))
    cx, cy, r = cw / 2, h / 2, 62 * scale
    d.polygon([(cx, cy - r), (cx + r * 0.95, cy + r * 0.65), (cx - r * 0.95, cy + r * 0.65)], outline=INK, width=max(3, int(7 * scale)))
    tx = text_img('BIS', 'anton', int(40 * scale), INK); im.alpha_composite(tx, (int(cx - tx.size[0] / 2), int(cy + 4 * scale - tx.size[1] / 2)))
    tx = text_img('22K916', 'anton', int(70 * scale), INK); im.alpha_composite(tx, (int(cw * 1.5 - tx.size[0] / 2), int(cy - tx.size[1] / 2)))
    tx = text_img(huid, 'anton', int(70 * scale), INK); im.alpha_composite(tx, (int(cw * 2.5 - tx.size[0] / 2), int(cy - tx.size[1] / 2)))
    return cutout(im, border=5, shadow=0.3)


@functools.lru_cache(None)
def purity_bar(lbl, pct, note, col, w=900):
    h = 120
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    tx = text_img(lbl, 'anton', 64, INK); im.alpha_composite(tx, (0, h // 2 - tx.size[1] // 2))
    x0, x1 = 150, w - 10
    d.rounded_rectangle((x0, 20, x1, h - 20), 14, fill=(253, 251, 246), outline=INK, width=5)
    d.rounded_rectangle((x0 + 5, 25, x0 + 5 + (x1 - x0 - 10) * pct / 100, h - 25), 10, fill=col)
    tx = text_img(f'{pct:g}%  {note}', 'anton', 46, INK); im.alpha_composite(tx, (x0 + 24, h // 2 - tx.size[1] // 2))
    return im


@functools.lru_cache(None)
def phone(w=520, h=640):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 50, fill=INK)
    d.rounded_rectangle((22, 60, w - 23, h - 50), 24, fill=(253, 251, 246))
    d.rectangle((22, 60, w - 23, 150), fill=BLUE)
    tx = text_img('VERIFY HUID', 'anton', 54, CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 105 - tx.size[1] // 2))
    rows = [('PURITY', '22K916'), ('ARTICLE', 'NECKLACE'), ('JEWELLER', 'REG. NO.'), ('CENTRE', 'A&H CENTRE')]
    for k, (a, b) in enumerate(rows):
        y = 200 + k * 95
        tx = text_img(a, 'osw5', 34, GREY); im.alpha_composite(tx, (50, y))
        tx = text_img(b, 'anton', 42, INK); im.alpha_composite(tx, (w - 50 - tx.size[0], y - 4))
        d.line((50, y + 66, w - 50, y + 66), fill=(220, 214, 200), width=2)
    return cutout(im, border=4, shadow=0.35)


def s1(c, t):
    i = 0
    head_tag(c, 'CHENNAI TODAY · 1 SOVEREIGN = 8 G')
    sc, a = slam(t, -0.15); place(c, stamp_c(f'₹{inr(GAP)}', RED, 170, -3, 211), 540, 430, sc, 0, a)
    place(c, text_img('24K vs 22K GAP ON ONE SOVEREIGN', 'anton', 60, INK), 540, 610, 1.0, -1)
    t24 = at(i, 'twenty four carat', -0.2); t22 = at(i, 'twenty two carat', -0.2)
    if t > t24:
        place(c, rate_tag('24 CARAT', f'₹{inr(R24)}/g', f'8 g = ₹{inr(G24)}', GOLD), 290, 940, pp(t, t24, 0.35, 1.5), -3)
    if t > t22:
        sc2, a2 = slam(t, t22); place(c, rate_tag('22 CARAT', f'₹{inr(R22)}/g', f'8 g = ₹{inr(G22)}', ORG), 790, 940, sc2, 3, a2)
    tk = at(i, 'Know which', -0.2)
    if t > tk:
        q = pp(t, tk, 0.35, 1.3); place(c, card(900, 130, (255, 236, 120)), 540, 1250, q, -1)
        if q > 0.6: place(c, text_img("KNOW WHICH ONE YOU'RE PAYING FOR", 'anton', 58, INK), 540, 1250, 1.0, -1)
    foot(c, ['Chennai retail gold rate, 16 Dec 2026 (Goodreturns): 24K ₹12,775/g,',
             '22K ₹11,710/g. Indicative, before GST, making charges and other levies.',
             'Rates change daily.'], 1530)


def s2(c, t):
    i = 1
    head_tag(c, 'CHECK 1: PURITY')
    bars = [('24K', 99.9, 'COINS & BARS', GOLD, 'twenty two carat', -0.6), ('22K', 91.6, 'JEWELLERY', ORG, 'ninety one', -0.2),
            ('18K', 75, 'STONE-SET PIECES', (200, 180, 140), 'ninety one', 0.5)]
    for k, (l, p, n, col, ph, off) in enumerate(bars):
        tk = at(i, ph, off)
        if t > tk: place(c, purity_bar(l, p, n, col), 540, 400 + k * 140, pp(t, tk, 0.3, 1.4), 0)
    t22 = at(i, 'twenty two K', -0.3)
    if t > t22:
        place(c, text_img('THE HALLMARK MUST SAY', 'anton', 56, INK), 540, 900, 1.0, -1)
        sc, a = slam(t, t22); place(c, hallmark(1.0), 540, 1080, sc, -2, a)
        tn = at(i, 'nine one six', -0.1)
        if t > tn: marker_ellipse(c, 540, 1080, 150, 80, eo(prog(t, tn, 0.4)), RED, 9)
    foot(c, ['22K916 = 91.6% gold. BIS purity grades (IS 1417:2016): 14K585, 18K750,',
             '20K833, 22K916, 23K958, 24K995. Bars and coins are usually 24K (99.5-99.9%).',
             'Hallmark drawing is generic; the code shown is an example.'], 1530)


def s3(c, t):
    i = 2
    head_tag(c, 'CHECK 2: THE HUID CODE')
    th = at(i, 'six digit', -0.2)
    if t > STARTS[i] + 0.05:
        place(c, hallmark(0.85), 540, 400, pp(t, STARTS[i] + 0.05, 0.35, 1.3), 0)
    if t > th:
        p = eo(prog(t, th, 0.4)); marker_ellipse(c, 540 + 215, 400, 130, 75, p, RED, 9)
        sc, a = slam(t, th); place(c, stamp_c('6 LETTERS + DIGITS', RED, 60, 3, 41), 770, 560, sc, 0, a)
    tb = at(i, 'B I S Care', -0.4)
    if t > tb:
        place(c, phone(), 330, 1060, pp(t, tb, 0.4, 1.3), -3)
        place_text(c, 'in the free BIS CARE app', 'mark', 50, INK, 540, 680, t, 'bc', tb + 0.2, 'slide', rot=-3)
    tp = at(i, 'purity', -0.2)
    if t > tp:
        place(c, stamp_c('SHOWS PURITY', GRN2, 54, -4, 42), 790, 970, *slam(t, tp)[:1], 0, slam(t, tp)[1])
    tj = at(i, 'jeweller', -0.2)
    if t > tj:
        place(c, stamp_c('SHOWS JEWELLER', GRN2, 54, 3, 43), 790, 1110, *slam(t, tj)[:1], 0, slam(t, tj)[1])
    foot(c, ['BIS: since 1 Jul 2021 a hallmark has 3 marks: BIS logo, purity, 6-digit',
             'alphanumeric HUID. No sale without HUID after 31 Mar 2023. Verify it with',
             '"Verify HUID" in the BIS CARE app. Phone screen is a drawing.'], 1530)


def s4(c, t):
    i = 3
    head_tag(c, 'CHECK 3: THE BILL')
    tm = at(i, 'Ask', -0.2)
    if t > tm:
        sc, a = slam(t, tm); place(c, stamp_c('ASK THE MAKING % FIRST', RED, 72, -3, 51), 540, 360, sc, 0, a)
    q = pp(t, STARTS[i] + 0.3, 0.35, 1.3); place(c, card(900, 760), 540, 900, q, 0.6)
    if q > 0.6:
        tg = at(i, 'three percent', -0.2)
        rows = [('22K GOLD, 8 G', f'₹{inr(G22)}', INK, -1), (f'MAKING {MK * 100:.0f}% (E.G.)', f'₹{inr(MAKE)}', ORG, at(i, 'making', -0.1)),
                ('GST 3% ON ALL', f'₹{inr(GST)}', RED, tg)]
        for k, (n, v, col, tk) in enumerate(rows):
            if t < tk: continue
            y = 640 + k * 130
            place(c, text_img(n, 'anton', 50, col), 340, y)
            place(c, text_img(v, 'anton', 60, INK), 800, y)
        if t > tg + 0.6:
            ImageDraw.Draw(c).line((140, 1030, 940, 1030), fill=INK, width=6)
            sc, a = slam(t, tg + 0.6)
            place(c, text_img('BILL', 'anton', 72, INK), 300, 1130, sc, 0, a)
            place(c, text_img(f'₹{inr(TOT)}', 'anton', 100, RED), 760, 1130, sc, -2, a)
    foot(c, ['GST on jewellery: 3% of the total, making charges included. Making charges',
             'vary by shop and design; 12% is an example. Ask for a bill with weight,',
             'purity, HUID, making and GST shown separately.'], 1530)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('GOLD BUYING CHECKLIST', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 640), 540, 610, q, 0.6)
    if q > 0.6:
        rows = ['HALLMARK SAYS 22K916', '6-DIGIT HUID, CHECKED ON BIS CARE', 'MAKING % ASKED BEFORE DESIGN',
                '3% GST ON THE WHOLE BILL', 'SHORT PURITY? 2X THE GAP BACK']
        for k, r in enumerate(rows):
            place(c, tick_row(r, True, 880, 46), 540, 370 + k * 100)
        place(c, text_img('Compensation: 2x the purity shortfall value + testing charges (BIS Rules 2018).', 'type', 21, GREY, 1), 540, 905)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND BUYING WEDDING GOLD', RED, 46, -3, 163), 540, 1060, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 130, (253, 251, 246)), 540, 1230, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "HUID" FOR THE CHECKLIST', 'anton', 58, INK), 540, 1230)
    foot(c, ['Sources: Goodreturns Chennai rate (16 Dec 2026), BIS hallmarking FAQ and',
             'consumer protection pages. Not financial advice. Education only.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'twenty two carat', -0.2), at(1, 'twenty two K', -0.3), at(2, 'six digit', -0.2),
            at(3, 'Ask', -0.2), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('GOLD BUYING GUIDE', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
