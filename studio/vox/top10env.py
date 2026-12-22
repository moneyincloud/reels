"""Top 10 one-year stocks: 1 lakh each in ten sealed envelopes, opened a year later (19 Dec 2025 -> 18 Dec 2026). Male VO, comment NEXT"""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'top10env/'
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


@functools.lru_cache(None)
def onsets(i):
    """times (within the clip) where speech restarts after a pause"""
    import soundfile as sf
    x, sr = sf.read(SH + f'vo/{i}.wav'); n = int(sr * .02)
    e = np.array([np.abs(x[k:k + n]).max() for k in range(0, len(x) - n, n)]) < 0.02
    out = [0.0]; run = 0
    for k, q in enumerate(e):
        if q: run += 1
        else:
            if run >= 6: out.append(k * .02)
            run = 0
    return out


@functools.lru_cache(None)
def raw_at(i, phrase):
    s = SCRIPT[i]; k = s.find(phrase); assert k >= 0, phrase
    est = DURS[i] * (k / len(s))
    if k == 0 or s[k - 2] in '.,:?!':
        n = min(onsets(i), key=lambda o: abs(o - est))
        if abs(n - est) < 0.75: est = n
    return VO[i] + est


def at(i, phrase, off=0.0): return raw_at(i, phrase) + off


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def foot(c, lines, y0=1640, gap=36, size=23):
    for k, ln in enumerate(lines):
        place(c, text_img(ln, 'type', size, GREY, 1), 540, y0 + k * gap)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


GRN2 = (40, 140, 80); PURP = (120, 70, 170)
import saveshare as SS
import cairocffi as cairo
# ---- data: SectorAlpha 1-yr table, closes 19 Dec 2025 (Axis: 15 Dec) -> 18 Dec 2026, market cap >= Rs 500 cr ----
# (rank, name, close a year ago, close now, colour)
ROWS = [(10, 'CUPID', 89.54, 442.85, BLUE), (9, 'PRIZOR VIZTECH', 292.1, 1491.25, TEAL), (8, 'STERLITE TECH', 99.75, 531.85, ORG),
        (7, 'AXIS SOLUTIONS', 82.32, 465.1, PURP), (6, 'SIGMA ADVANCED', 174.76, 1010.5, BLUE), (5, 'PURPLE WAVE', 119.9, 736.55, TEAL),
        (4, 'APTUS PHARMA', 64.08, 460.5, ORG), (3, 'HINDUSTHAN INSULATORS', 141.73, 1472.15, PURP), (2, 'SANCODE TECH', 156.7, 1650.0, GRN2),
        (1, 'MRUGESH TRADING', 5.01, 176.95, RED)]
VAL = [b / a for _, _, a, b, _ in ROWS]      # Rs 1 lakh became, in lakh
KRAFT, KRAFT2, KRAFTD = (222, 184, 130), (206, 164, 108), (150, 108, 60)
SRC = ['Closes 19 Dec 2025 to 18 Dec 2026, companies above ₹500 crore (SectorAlpha).',
       'Past returns, not a promise. Not a buy/sell call. Education only.']


@functools.lru_cache(None)
def envelope(w, opened=False, txt='', col=RED):
    """kraft envelope with wax seal, antialiased"""
    h = int(w * .62); fl = int(h * .5); H2 = h + fl
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, H2); x = cairo.Context(s)
    f = lambda c: x.set_source_rgb(*[v / 255 for v in c]); lw = max(2, w / 110)
    def poly(p, c):
        x.move_to(*p[0]); [x.line_to(*q) for q in p[1:]]; x.close_path(); f(c); x.fill_preserve(); f(KRAFTD); x.set_line_width(lw); x.stroke()
    t, b, l, r = fl, H2 - 2, 2, w - 2
    if opened:
        poly([(l, t), (w / 2, 3), (r, t)], KRAFT2)
        poly([(l, t), (r, t), (r, b), (l, b)], (180, 138, 88))
        poly([(l, t), (w / 2, t + h * .55), (r, t), (r, b), (l, b)], KRAFT)
    else:
        poly([(l, t), (r, t), (r, b), (l, b)], KRAFT)
        poly([(l, t), (w / 2, t + h * .58), (r, t)], KRAFT2)
        x.arc(w / 2, t + h * .55, w * .12, 0, 7); f(col); x.fill()
    im = Image.frombuffer('RGBA', (w, H2), bytes(s.get_data()), 'raw', 'BGRA', s.get_stride(), 1).copy()
    if txt:
        tx = text_img(txt, 'anton', int(w * .14), CREAM); comp(im, tx, w / 2 - tx.size[0] / 2, t + h * .55 - tx.size[1] / 2 - w * .008)
    return cutout(im, border=max(3, w // 60), shadow=0.35)


@functools.lru_cache(None)
def solid(w, h, col): return cutout(Image.new('RGBA', (max(w, 4), h), col + (255,)), border=4, shadow=0.25)


def head_tag(c, txt, col=INK): place(c, label(txt, col), 540, 215, 1.0, -1.5)


REV = [at(2, 'Number ten'), at(2, 'Nine,'), at(2, 'Eight,'), at(3, 'Seven,'), at(3, 'Six,'), at(3, 'Five,'),
       at(4, 'Four,'), at(4, 'Three,'), at(4, 'Two,'), at(5, 'Number one')]
NUM = [at(2, 'four point nine'), at(2, 'five point one'), at(2, 'five point three'), at(3, 'five point six'), at(3, 'five point eight'),
       at(3, 'six point one'), at(4, 'seven point two'), at(4, 'ten point four'), at(4, 'ten point five'), at(5, 'One lakh became')]


def tray(c, t, y=1440):
    """ten small envelopes, opening as the countdown runs"""
    for k in range(10):
        op = t > REV[k]; x = 108 + k * 96
        b = 1 + 0.25 * math.exp(-(t - REV[k]) * 6) if op else 1
        place(c, envelope(84, op, '' if op else str(ROWS[k][0]), ROWS[k][4]), x, y, b)


def row(c, t, k, y):
    rk, name, _, _, col = ROWS[k]; t0 = REV[k] - 0.15
    if t < t0:
        place(c, envelope(210, False, str(rk), col), 190, y - 20, 1, 2 * math.sin(t * 9 + k)); return
    p = pp(t, t0, 0.35, 1.3)
    place(c, card(960, 300), 540, y, p, (-0.8, 0.7, -0.5)[k % 3])
    if p < 0.6: return
    place(c, envelope(170, True, '', col), 165, y - 15, 1, -4)
    place(c, text_img(str(rk), 'anton', 84, INK), 165, y + 52)
    c.alpha_composite(text_img(name, 'anton', 66, INK), (270, int(y - 140)))
    # bar on a shared 0-11 lakh scale, always starting from the 1 lakh mark
    q = eo(prog(t, NUM[k] - 0.15, 0.7)); v = 1 + (VAL[k] - 1) * q; w = int(330 * v / 11)
    place(c, solid(w, 62, col), 282 + w // 2, y + 72)
    if t > NUM[k] - 0.15:
        tx = text_img(f'₹{v:.1f} LAKH', 'anton', 78, col); c.alpha_composite(tx, (int(1000 - tx.size[0]), int(y + 14)))


def trio(c, t, i, ks, title, col=INK):
    head_tag(c, title, col)
    for n, k in enumerate(ks): row(c, t, k, 440 + n * 325)
    tray(c, t); foot(c, SRC, 1590)


def s1(c, t):
    head_tag(c, '₹1 LAKH. ONE YEAR. 10 STOCKS.', RED)
    tn = at(0, 'One stock', 0.0)
    place(c, envelope(620, t > tn, '' if t > tn else '#1', RED), 540, 860, 1 + 0.01 * math.sin(t * 5), 1.5 * math.sin(t * 3))
    if t > tn:
        q = eo(prog(t, tn, 0.45)); place(c, card(720, 250, (255, 236, 120)), 540, 700 - 200 * q, 1, -1.5)
        v = 1 + 34.3 * eo(prog(t, at(0, 'turned', 0), 2.0))
        place(c, text_img(f'₹{v:.0f} LAKH', 'anton', 170, GRN2), 540, 690 - 200 * q, 1, -1.5)
        place(c, text_img('from ₹1 lakh', 'mark', 46, INK), 540, 1070)
    ts = at(0, "And it's")
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('AND THE SCARIEST ONE', RED, 92, -4, 57), 540, 1290, sc, 0, a)
    foot(c, SRC, 1590)


def s2(c, t):
    i = 1; head_tag(c, 'DECEMBER 2025' if t < at(i, 'One year later') else 'DECEMBER 2026', INK if t < at(i, 'One year later') else GRN2)
    t0 = at(i, 'You put')
    for k in range(10):
        x = 160 + (k % 4) * 253 if k < 8 else 413 + (k - 8) * 253; y = 480 + (k // 4) * 270
        tk = t0 + k * 0.17
        if t < tk: continue
        p = pp(t, tk, 0.35, 1.5); dy = -(1 - p) * 160
        place(c, envelope(215, False, str(10 - k), ROWS[k][4]), x, y + dy, 1, (2.5 if k % 2 else -2.5) + (3 * math.sin(t * 22 + k) if t > at(i, 'we open') else 0), clamp((t - tk) * 6))
    tl = at(i, 'ten envelopes')
    if t > tl:
        sc, a = slam(t, tl); place(c, stamp_c('₹1 LAKH IN EACH', BLUE, 84, -2, 41), 540, 1245, sc, 0, a)
    ty = at(i, 'One year later')
    if t > ty:
        sc, a = slam(t, ty); place(c, stamp_c('1 YEAR LATER', GRN2, 84, 2, 43), 540, 1455, sc, 0, a)
    foot(c, SRC, 1590)


def s3(c, t): trio(c, t, 2, (0, 1, 2), '₹1 LAKH BECAME...')
def s4(c, t): trio(c, t, 3, (3, 4, 5), '₹1 LAKH BECAME...')
def s5(c, t): trio(c, t, 4, (6, 7, 8), 'NOW IT JUMPS', RED)


def s6(c, t):
    i = 5; head_tag(c, 'THE LAST ENVELOPE', RED); t1 = REV[9]; tv = NUM[9]
    op = t > t1
    place(c, envelope(520, op, '' if op else '#1', RED), 540, 1090, 1, 0 if op else 3 * math.sin(t * 24))
    if op:
        q = eback(prog(t, t1, 0.5), 1.2); y = 860 - 330 * q
        place(c, card(940, 470, (255, 236, 120)), 540, y, 1, -1)
        place(c, text_img('MRUGESH TRADING', 'anton', 96, INK), 540, y - 140, 1, -1)
        v = 1 + 34.32 * eo(prog(t, tv, 1.5))
        place(c, text_img(f'₹{v:.1f} LAKH', 'anton', 200, RED), 540, y + 40, 1, -1)
        place(c, text_img('₹5.01 to ₹176.95 a share', 'mark', 46, INK), 540, y + 185, 1, -1)
    tray(c, t); foot(c, SRC, 1590)


def s7(c, t):
    i = 6; head_tag(c, 'LOOK INSIDE: MRUGESH TRADING', RED)
    ts, tm, tp = at(i, 'Quarterly sales'), at(i, 'Market value'), at(i, "And it's already")
    for k, (tk, a, b, col) in enumerate(((ts, 'INCOME, JUL-SEP 2026', '₹2.19 CRORE', BLUE), (tm, 'MARKET VALUE, 18 DEC', '₹12,148 CRORE', INK), (tp, 'FROM PEAK ₹228.60 TO ₹159.75', 'DOWN 30%', RED))):
        if t < tk: continue
        y = 420 + k * 260; p = pp(t, tk, 0.35, 1.3); place(c, card(960, 230), 540, y, p, (-0.8, 0.8, -0.5)[k])
        if p > 0.6:
            place(c, text_img(a, 'osw5', 40, GREY), 540, y - 66); place(c, text_img(b, 'anton', 112, col), 540, y + 30)
    if t > tp + 1.0:
        sc, a = slam(t, tp + 1.0); place(c, label('22 DEC: STUCK AT LOWER CIRCUIT, 842 SHARES TRADED', INK), 540, 1130, sc * 0.86, 0, a)
    tw = at(i, "That's a warning")
    if t > at(i, "That's not a tip"):
        sc, a = slam(t, at(i, "That's not a tip")); place(c, stamp_c('NOT A TIP', INK, 76, -4, 11), 270, 1340, sc, 0, a)
    if t > tw:
        sc, a = slam(t, tw); place(c, stamp_c('A WARNING', RED, 88, 3, 77), 750, 1340, sc, 0, a)
    foot(c, ['The auditor gave a qualified report for that quarter (Groww).',
             'Under long-term ASM Stage 4 surveillance, reported 7 Dec.',
             'Price: INDmoney, 22 Dec 2026. Not a buy/sell call. Education only.'], 1530, 40, 23)


def s8(c, t):
    i = 7; T0 = STARTS[i]; p = pp(t, T0 + 0.05, 0.4, 1.2)
    head_tag(c, '₹1 LAKH BECAME, IN 1 YEAR', RED)
    place(c, card(960, 830), 540, 700, p, 0)
    if p > 0.6:
        d = ImageDraw.Draw(c)
        for n in range(10):
            k = 9 - n
            if t < T0 + 0.2 + n * 0.06: continue
            y = 325 + n * 79; rk, nm, _, _, col = ROWS[k]
            c.alpha_composite(text_img(f'{rk}', 'anton', 48, GREY), (95, y - 14)); c.alpha_composite(text_img(nm + (' (WARNING)' if k == 9 else ''), 'anton', 48, RED if k == 9 else INK), (165, y - 14))
            tx = text_img(f'₹{VAL[k]:.1f} L', 'anton', 48, RED if k == 9 else GRN2); c.alpha_composite(tx, (985 - tx.size[0], y - 14))
            if n < 9: d.line((95, y + 60, 985, y + 60), fill=(220, 214, 200), width=2)
    if t > at(i, 'which are') - 0.1:
        tn = at(i, 'which are') - 0.1
        for n in range(10):
            q = pp(t, tn + n * 0.07, 0.3, 1.5)
            if t > tn + n * 0.07:
                place(c, solid(84, 84, YEL), 108 + n * 96, 1335, q, (-3, 3)[n % 2]); place(c, text_img(str(11 + n), 'anton', 44, INK), 108 + n * 96, 1335, q, (-3, 3)[n % 2])
        place(c, text_img('WHICH ARE THE NEXT 10?', 'anton', 58, INK), 540, 1425, pp(t, tn, 0.3))
    SS.save_pulse(c, t, at(i, 'So save') + 0.15, 540, 1215, 'SAVE THIS')
    tc = at(i, 'Comment NEXT')
    if t > tc:
        sc, a = slam(t, tc); place(c, stamp_c('COMMENT "NEXT"', RED, 70, -1.5, 163), 540, 1545, sc, 0, a)
    foot(c, SRC, 1650)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, "And it's"), at(1, 'ten envelopes'), at(1, 'One year later'), REV[9], at(6, "That's not a tip"), at(6, "That's a warning"), at(7, 'Comment NEXT')]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('₹1 LAKH, 10 STOCKS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
