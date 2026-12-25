"""Your child's college fee in 2040: ₹10 lakh IIT B.Tech today -> ₹38 lakh at 10%/yr education inflation (₹49 lakh at 12%). SIP ₹8,700/month now vs ₹19,500 if you wait 5 yrs. Male VO, send + COLLEGE sheet ending."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'edu2040/'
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
PURP = (120, 70, 170)
GOLDD = (200, 140, 20)

# ---- data ----
# IIT Delhi B.Tech 4-yr total Rs 10,34,550 (tuition Rs 8 lakh), IIT Bombay Rs 11,79,600 (News24, 21 Apr 2026)
# Education inflation ~10-12% a year vs CPI 5-6% (Kotak Mutual Fund blog, 12 Feb 2026). Our maths, 2026 -> 2040 = 14 yrs.
L = 1e5
F10 = 10 * L * 1.10 ** 14      # 37.97 L
F12 = 10 * L * 1.12 ** 14      # 48.87 L
def sipm(fv, n, r=0.01): return fv / (((1 + r) ** n - 1) / r * (1 + r))
SIP_NOW = sipm(F10, 168)       # 8,702
SIP_LATE = sipm(F10, 108)      # 19,492


def inr(v):
    v = int(round(v)); s = str(v)
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


@functools.lru_cache(None)
def bar(w, h, col):
    return Image.new('RGBA', (max(w, 2), max(h, 2)), col + (255,))


def head_tag(c, txt, col=INK):
    place(c, label(txt, col), 540, 215, 1.0, -1.5)


def vbar(c, t, t0, x, v, vmax, col, name, base=1330, H0=640, w=230):
    if t < t0: return
    p = eo(prog(t, t0 + 0.05, 0.8)); h = int(H0 * v * p / vmax)
    place(c, cutout(bar(w, h, col), border=4, shadow=0.25), x, base - h // 2)
    place(c, text_img('₹%.0f L' % (v * p / L), 'anton', 66, INK), x, base - h - 50, pp(t, t0, 0.35, 1.3), 0)
    place(c, text_img(name, 'anton', 46, INK), x, base + 55, 1.0, 0)


@functools.lru_cache(None)
def gradcap(s=1.0):
    w = int(420 * s); im = Image.new('RGBA', (w, int(w * 0.75)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = w // 2
    d.polygon([(cx, 10), (w - 10, int(w * 0.22)), (cx, int(w * 0.36)), (10, int(w * 0.22))], fill=INK)
    d.rectangle((int(w * 0.25), int(w * 0.27), int(w * 0.75), int(w * 0.5)), fill=INK)
    d.ellipse((int(w * 0.25), int(w * 0.43), int(w * 0.75), int(w * 0.58)), fill=INK)
    d.line((w - 40, int(w * 0.21), w - 40, int(w * 0.55)), fill=GOLD, width=10)
    d.ellipse((w - 58, int(w * 0.53), w - 22, int(w * 0.62)), fill=GOLD)
    return cutout(im, border=6, shadow=0.3)


def s1(c, t):
    i = 0
    sc, a = slam(t, -0.3); place(c, stamp_c('₹38 LAKH', RED, 170, -4, 151), 540, 470, sc, 0, a)
    place(c, text_img('for a ₹10 lakh IIT degree', 'mark', 76, INK), 540, 690, 1.0, -2)
    tb = at(i, 'twenty forty', -0.3)
    if t > tb:
        q = pp(t, tb, 0.35, 1.3); place(c, card(620, 170, (255, 236, 120)), 540, 890, q, 1.5)
        if q > 0.6: place(c, text_img('IN 2040', 'anton', 100, INK), 540, 890, 1.0, 1.5)
    if t > 0.5:
        place(c, gradcap(1.0), 540, 1250, pp(t, 0.5, 0.4, 1.4), -6)
    foot(c, ['IIT Delhi B.Tech, 4 years: about ₹10.3 lakh in 2026.',
             '+10% a year for 14 years. Illustration, not guaranteed.'], 1600)


def ratecard(c, t, t0, y, left, right, col, rot, ls=66):
    if t < t0: return
    q = pp(t, t0, 0.35, 1.3); place(c, card(940, 200), 540, y, q, rot)
    if q > 0.6:
        place(c, text_img(left, 'anton', ls, INK), 300, y, 1.0, rot)
        place(c, text_img(right, 'anton', 76, col), 760, y, 1.0, rot)


def s2(c, t):
    i = 1
    head_tag(c, 'TODAY: IIT DELHI B.TECH')
    q0 = pp(t, STARTS[i] + 0.05, 0.35, 1.3); place(c, card(900, 330, (255, 236, 120)), 540, 520, q0, -0.8)
    if q0 > 0.6:
        place(c, text_img('₹10.3 LAKH', 'anton', 130, INK), 540, 490, 1.0, -0.8)
        place(c, text_img('for all 4 years (fees, 2026)', 'mark', 46, INK), 540, 610, 1.0, -0.8)
    ratecard(c, t, at(i, 'education costs', -0.3), 900, 'EDUCATION COSTS', '10-12%/YR', RED, 1, 54)
    ratecard(c, t, at(i, 'double normal', -0.3), 1140, 'NORMAL INFLATION', '5-6%/YR', GRN2, -1, 54)
    td = at(i, 'double normal', 0.3)
    if t > td:
        sc, a = slam(t, td); place(c, stamp_c('2X FASTER', RED, 96, -3, 41), 540, 1360, sc, 0, a)
    foot(c, ['IIT Delhi ₹10,34,550 total, General/OBC (News24, 21 Apr 2026).',
             'Education inflation ~10-12% vs CPI 5-6% (Kotak Mutual Fund, 12 Feb 2026).'], 1600, size=22)


def s3(c, t):
    i = 2
    head_tag(c, 'THE SAME DEGREE IN 2040', RED)
    vmax = F12 * 1.05
    vbar(c, t, STARTS[i] + 0.05, 230, 10 * L, vmax, GREY, 'TODAY')
    vbar(c, t, at(i, 'thirty eight', -0.3), 540, F10, vmax, ORG, 'AT 10%')
    vbar(c, t, at(i, 'forty nine', -0.3), 850, F12, vmax, RED, 'AT 12%')
    foot(c, ['₹10 lakh x 1.10^14 = ₹38 lakh. x 1.12^14 = ₹48.9 lakh.',
             'Fees only: hostel, coaching and abroad not included. Illustration, not guaranteed.'], 1600, size=22)


def s4(c, t):
    i = 3
    head_tag(c, 'TO HAVE ₹38 LAKH BY 2040')
    ratecard(c, t, STARTS[i] + 0.05, 560, 'START NOW', '₹' + inr(round(SIP_NOW, -2)) + '/MO', GRN2, -1, 70)
    tw = at(i, 'Wait five', -0.3)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('WAIT 5 YEARS?', INK, 88, -2, 33), 540, 840, sc, 0, a)
    ratecard(c, t, at(i, 'over nineteen', -0.3), 1090, 'START 2031', '₹' + inr(round(SIP_LATE, -2)) + '/MO', RED, 1, 70)
    tn = at(i, 'over nineteen', 0.4)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('2.2X THE SIP', RED, 104, 3, 71), 540, 1340, sc, 0, a)
    foot(c, ['Monthly SIP at 12% a year (1% a month), invested at the start of each month.',
             'Returns are not guaranteed. Illustration, before tax. Not a fund suggestion.'], 1600, size=22)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('COLLEGE FEE IN 2040', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 600), 540, 610, q, 0.6)
    if q > 0.6:
        place(c, text_img('₹10 LAKH IIT DEGREE TODAY', 'anton', 60, INK), 540, 400)
        place(c, text_img('2040 AT 10%: ₹38 LAKH', 'anton', 66, ORG), 540, 495)
        place(c, text_img('2040 AT 12%: ₹49 LAKH', 'anton', 66, RED), 540, 590)
        place(c, text_img('SIP NOW: ₹8,700 A MONTH', 'anton', 62, GRN2), 540, 685)
        place(c, text_img('WAIT 5 YRS: ₹19,500 A MONTH', 'anton', 58, BLUE), 540, 775)
        place(c, text_img('12% SIP is an illustration. Fees only.', 'mark', 34, GREY), 540, 850)
    tk = at(i, 'Comment', -0.2)
    if t > tk:
        place(c, TEA.label('COMMENT "COLLEGE" FOR THE SHEET', INK), 540, 1010, pp(t, tk, 0.35, 1.3), 1.5)
    ts = at(i, 'send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO THE FRIEND WHOSE CHILD WAS BORN THIS YEAR', RED, 38, -3, 163), 540, 1220, sc, 0, a)
    foot(c, ['Sources: News24 (21 Apr 2026), Kotak Mutual Fund (12 Feb 2026). Our maths.',
             'Illustration, not guaranteed. Not financial advice. Education only.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(1, 'double normal', 0.3), at(3, 'Wait five', -0.3), at(3, 'over nineteen', 0.4), at(4, 'send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('COLLEGE FEE IN 2040', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
