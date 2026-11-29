"""10 money numbers every Indian should know (save-bait cheat sheet) (collage, male VO)"""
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

SH = ROOT + 'tennum/'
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
PURP = (120, 70, 170)
# big number, label, sub, colour, kind(FACT/RULE), source
N = [
 ('₹12.75 L', 'ZERO INCOME TAX', 'salary, new regime, FY 2026-27', GRN, 'FACT', 'Budget 2026: slabs unchanged; ₹75k std deduction + 87A rebate'),
 ('₹1.25 L', 'TAX-FREE EQUITY GAINS', 'per year, on holdings over 1 year', GRN, 'FACT', 'LTCG exemption on listed equity / equity funds'),
 ('₹5 L', 'BANK DEPOSIT INSURANCE', 'per bank, per depositor', BLUE, 'FACT', 'DICGC cover'),
 ('6 MONTHS', 'EMERGENCY FUND', 'of your monthly expenses', ORG, 'RULE', 'Common planner rule of thumb'),
 ('10-15x', 'TERM INSURANCE COVER', 'of your yearly income', PURP, 'RULE', 'Common planner rule of thumb'),
 ('₹10 L', 'FAMILY HEALTH COVER', 'a common minimum today', TEAL, 'RULE', 'Common planner rule of thumb'),
 ('40%', 'MAX EMIs', 'of your take-home pay', RED, 'RULE', 'Common lender / planner rule of thumb'),
 ('30%', 'CREDIT CARD USE', 'of your limit, for a good score', NAVY, 'RULE', 'Credit-score rule of thumb'),
 ('72', 'RULE OF 72', '72 ÷ return = years to double'.replace('÷', '/'), GOLD, 'MATH', '72 / 12% = 6 years'),
 ('1930', 'CYBER FRAUD HELPLINE', 'call at once if money is stolen', RED, 'FACT', 'National cyber crime helpline (also cybercrime.gov.in)'),
]


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def s_open(c, t):
    i = 0
    words_line(c, t, [("10", RED, 0.1), ("MONEY", INK, 0.3), ("NUMBERS", INK, 0.5)], 'anton', 130, 360, key='tm')
    place_text(c, 'every Indian should know', 'pfi', 80, INK, 540, 520, t, 'ev', at(i, 'every Indian', -0.2), 'pop')
    for k, v in enumerate(('₹12.75 L', '₹5 L', '6 MONTHS', '72', '1930')):
        tk = 0.6 + 0.15 * k
        if t > tk: place(c, label(v, (GRN, BLUE, ORG, GOLD, RED)[k]), (250, 540, 830, 380, 700)[k], (760, 720, 780, 900, 920)[k], eback(prog(t, tk, 0.3)), (-6, 4, -3, 5, -4)[k])
    ts = at(i, 'Save this', -0.3)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SAVE THIS', RED, 120, -6, 3), 540, 1180, sc, 0, a)
    tn = at(i, 'need it', -0.3)
    if t > tn: place_text(c, "you'll need it one day", 'mark', 56, INK, 540, 1360, t, 'nd', tn, 'slide', rot=-2)


def make_n(idx):
    big, lab, sub, col, kind, srcl = N[idx]
    i = idx + 1

    def s(c, t):
        T0 = STARTS[i]
        for k in range(10):
            x = 135 + k * 90; on = k <= idx
            ImageDraw.Draw(c).ellipse((x - 20, 230, x + 20, 270), fill=(col if k == idx else (GRN if on else (220, 214, 202))), outline=INK, width=3)
        place(c, text_img(f'#{idx + 1}', 'anton', 64, INK), 540, 350, pp(t, T0 + 0.05))
        q = pp(t, T0 + 0.1, 0.4, 1.25)
        place(c, card(940, 460), 540, 640, q, (-1.5, 1.5)[idx % 2])
        if q > 0.7:
            place(c, text_img(big, 'anton', 210 if len(big) < 6 else 170, col), 540, 610)
            place(c, label(kind, {'FACT': GRN, 'RULE': ORG, 'MATH': GOLD}[kind]), 860, 450)
        tl = T0 + 0.5
        if t > tl: place_text(c, lab, 'anton', 84 if len(lab) < 18 else 70, INK, 540, 1000, t, 'l%d' % idx, tl, 'pop')
        if t > tl + 0.4: place(c, text_img(sub, 'osw5', 46, GREY), 540, 1100, pp(t, tl + 0.4))
        if idx == 8 and t > at(i, 'six years', -0.3):
            sc, a = slam(t, at(i, 'six years', -0.3)); place(c, stamp_c('72 / 12% = 6 YEARS', GOLD, 80, -5, 21), 540, 1300, sc, 0, a)
        if idx == 9 and t > at(i, 'immediately', -0.3):
            sc, a = slam(t, at(i, 'immediately', -0.3)); place(c, stamp_c('CALL IMMEDIATELY', RED, 90, -5, 23), 540, 1300, sc, 0, a)
        src(c, t, srcl, T0 + 0.8, 1720)
    return s


def s_end(c, t):
    i = 11; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 1000), 540, 640, q, -0.4)
    if q > 0.6:
        place(c, text_img('SCREENSHOT THIS', 'anton', 60, INK), 540, 190)
        d = ImageDraw.Draw(c); d.line((90, 232, 990, 232), fill=INK, width=4)
        for k, r in enumerate(N):
            tk = T0 + 0.2 + 0.05 * k
            if t < tk: continue
            y = 252 + k * 82
            v = text_img(r[0], 'anton', 52, r[3]); c.alpha_composite(v, (100, y - 4))
            c.alpha_composite(text_img(r[1], 'osw5', 38, INK), (420, y + 6))
    ts = at(i, 'send it', -0.3)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO YOUR FAMILY', RED, 72, -4, 33), 540, 1215, sc, 0, a)
    SS.save_pulse(c, t, at(i, 'Save', -0.2), 540, 1365, 'SAVE THIS')
    tf = at(i, 'Follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1530, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['FACT = law/official limit (FY 2026-27) · RULE = common rule of thumb', 'Tax: Budget 2026 (slabs unchanged). Not financial or tax advice.', 'Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1680 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s_open] + [make_n(k) for k in range(10)] + [s_end]
DARK_SCENES = set()


def slam_times():
    return [at(0, 'Save this', -0.3), at(9, 'six years', -0.3), at(10, 'immediately', -0.3), at(11, 'send it', -0.3)] + [STARTS[k] + 0.1 for k in range(1, 11)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('10 MONEY NUMBERS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
