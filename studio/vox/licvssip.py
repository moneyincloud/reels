"""LIC vs SIP: Dad (Ravi, fictional) ₹1 L/yr x 20 yrs endowment @5% ≈ ₹33 L vs son same ₹1 L/yr Nifty 50 index SIP @12% ≈ ₹72 L (illustration). Male VO, comment LIC"""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'licvssip/'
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
PINK = (214, 60, 110)
# ---- data ----
# Endowment: traditional LIC endowment plans realise about 4-6% IRR; LIC New Endowment (Table 714) about 4.1-4.3% under
#   LIC's 8% illustration (Dealplexus, 30 Jun 2026; GoCredit/CNBCTV18 23 Jun 2026 also 4-6%). 5% used (upper-middle, generous).
# SIP: Nifty 50 TRI 20-year return about 12.4% (Dealplexus 30 Jun 2026); Nifty 500 TRI 20-yr SIP return 13.19%
#   (Business Today 14 Feb 2026). 12% used. Illustration, not guaranteed.
# Same ₹1 lakh a year for 20 years, paid at the end of each year (same convention as Dealplexus: ₹33 L at 5%, ₹72 L at 12%).
P = 1e5; N = 20
fv = lambda r: P * ((1 + r) ** N - 1) / r
V_LIC = fv(0.05); V_SIP = fv(0.12); PAID = P * N   # 33.07 L, 72.05 L, 20 L
GAP = V_SIP - V_LIC   # 38.98 L


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


def head_tag(c, txt, col=INK):
    place(c, label(txt, col), 540, 215, 1.0, -1.5)


def hbar(c, t, t0, y, v, vmax, col, txt, name, x0=110, W0=860):
    if t < t0: return
    place(c, text_img(name, 'anton', 54, INK), 540, y - 90, pp(t, t0, 0.35, 1.3), -1)
    p = eo(prog(t, t0 + 0.05, 0.7)); w = int(W0 * v / vmax * p)
    place(c, cutout(bar(w, 100, col), border=4, shadow=0.25), x0 + w // 2, y + 10)
    if p > 0.4:
        tx = text_img(txt, 'anton', 62, CREAM if w > 480 else INK)
        place(c, tx, x0 + w // 2 if w > 480 else x0 + w + 30 + tx.size[0] // 2, y + 12)


def s1(c, t):
    i = 0
    head_tag(c, 'SAME MONEY, 20 YEARS')
    sc, a = slam(t, -0.15); place(c, stamp_c('₹72 LAKH', GRN2, 120, -3, 211), 540, 450, sc, 0, a)
    place(c, text_img("SON'S SIP", 'anton', 64, GRN2), 540, 625)
    place(c, text_img('VS', 'anton', 90, RED), 540, 735, 1.0, -2)
    sc2, a2 = slam(t, -0.15); place(c, stamp_c('₹33 LAKH', GREY, 100, 3, 57), 540, 870, sc2, 0, a2)
    place(c, text_img("DAD'S LIC POLICY", 'anton', 64, INK), 540, 1010)
    ts = at(i, 'Same one lakh', -0.2)
    if t > ts:
        q = pp(t, ts, 0.35, 1.3); place(c, card(900, 260, (255, 236, 120)), 540, 1270, q, -1)
        if q > 0.6:
            place(c, text_img('₹1 LAKH A YEAR', 'anton', 96, PINK), 540, 1225, 1.0, -1)
            place(c, text_img('for 20 years, both of them', 'mark', 48, INK), 540, 1335, 1.0, -1)
    foot(c, ['Ravi and his son are fictional. 5% vs 12% a year:',
             'illustration, not guaranteed. Our calculation.'], 1580)


def s2(c, t):
    i = 1
    head_tag(c, "DAD'S LIC ENDOWMENT")
    t0 = STARTS[i] + 0.05
    q = pp(t, t0, 0.35, 1.3)
    place(c, card(700, 170, (255, 236, 120)), 540, 400, q, -1.5)
    if q > 0.6:
        place(c, text_img('MEET RAVI', 'anton', 80, INK), 540, 380, 1.0, -1.5)
        place(c, text_img('(fictional name)', 'type', 28, GREY, 1), 540, 450, 1.0, -1.5)
    hbar(c, t, at(i, 'paid one lakh', -0.2), 720, PAID, V_SIP, GOLD, '₹20 LAKH', 'HE PAID (₹1 LAKH x 20)')
    hbar(c, t, at(i, 'thirty three', -0.3), 1040, V_LIC, V_SIP, GREY, '₹33 LAKH', 'HE GETS BACK')
    tf = at(i, 'five percent', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('~5% A YEAR', RED, 72, 4, 91), 760, 1290, sc, 0, a)
    foot(c, ['Traditional endowment plans: about 4-6% a year (IRR).',
             'Source: Dealplexus (30 Jun 2026). 5% used. Our calculation.'], 1580)


def s3(c, t):
    i = 2
    head_tag(c, "SON'S INDEX FUND SIP")
    t0 = STARTS[i] + 0.05
    q = pp(t, t0, 0.35, 1.3)
    place(c, card(780, 170, (255, 236, 120)), 540, 400, q, -1.5)
    if q > 0.6:
        place(c, text_img('NIFTY 50 INDEX FUND', 'anton', 72, INK), 540, 380, 1.0, -1.5)
        place(c, text_img('same ₹1 lakh a year', 'type', 30, GREY, 1), 540, 452, 1.0, -1.5)
    hbar(c, t, at(i, 'same amount', -0.2), 720, PAID, V_SIP, GOLD, '₹20 LAKH', 'HE PUTS IN (₹1 LAKH x 20)')
    hbar(c, t, at(i, 'seventy two', -0.3), 1040, V_SIP, V_SIP, GRN2, '₹72 LAKH', 'IT COULD BECOME')
    tf = at(i, 'twelve percent', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('12% A YEAR', BLUE, 72, -4, 41), 760, 1290, sc, 0, a)
    foot(c, ['Nifty 50 TRI, 20 years: about 12.4% a year (Dealplexus, Jun 2026).',
             'Illustration, not guaranteed. Equity returns can be negative.'], 1580)


def s4(c, t):
    i = 3
    head_tag(c, 'THE FAIR PART')
    t0 = STARTS[i] + 0.05
    q = pp(t, t0, 0.35, 1.3); place(c, card(940, 300), 540, 470, q, 0.6)
    if q > 0.6:
        place(c, text_img("DAD'S POLICY", 'anton', 70, INK), 540, 410)
        place(c, text_img('also had LIFE COVER', 'mark', 56, RED), 540, 520)
    tt = at(i, 'term plan', -0.2)
    if t > tt:
        sc, a = slam(t, tt); place(c, stamp_c('TERM PLAN = COVER', BLUE, 70, -3, 33), 540, 800, sc, 0, a)
    ti = at(i, 'invest the rest', -0.2)
    if t > ti:
        sc, a = slam(t, ti); place(c, stamp_c('SIP = GROWTH', GRN2, 80, 3, 77), 540, 1010, sc, 0, a)
        place(c, text_img('keep insurance and investing separate', 'mark', 44, INK), 540, 1200, pp(t, ti + 0.2, 0.35, 1.2), -1)
    foot(c, ['A term plan pays only if you die in the term, and costs far less.',
             'Compare quotes before buying. Not financial advice.'], 1580)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label("DAD'S LIC VS SON'S SIP", RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 500), 540, 560, q, 0.6)
    if q > 0.6:
        place(c, text_img('SAME ₹1 LAKH A YEAR x 20', 'anton', 60, INK), 540, 400)
        place(c, text_img('LIC ~₹33 LAKH', 'anton', 88, GREY), 540, 520)
        place(c, text_img('SIP ~₹72 LAKH', 'anton', 88, GRN2), 540, 630)
        place(c, text_img('5% vs 12% a year (illustration)', 'mark', 38, GREY), 540, 730)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHOSE DAD SAYS "LIC IS SAFEST"', RED, 38, -3, 163), 540, 960, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(940, 150, (255, 236, 120)), 540, 1180, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "LIC" FOR THE SHEET', 'anton', 62, INK), 540, 1180)
    foot(c, ['Endowment 4-6% IRR and Nifty 50 TRI ~12.4%: Dealplexus (Jun 2026).',
             'Our calculation, not guaranteed. Not financial advice. Education only.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'thirty three', -0.2), at(2, 'seventy two', -0.2), at(3, 'term plan', -0.2), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('LIC VS SIP MATHS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
