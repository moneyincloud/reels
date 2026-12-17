"""Insurance decoder: \"₹60 lakh for ₹3,000 a month\" - 5 questions before any policy (cover vs maturity, accident-only, endowment 5% = ₹12.5 L, ULIP 5-yr lock-in, 30-day free look, ₹1 Cr term ≈ ₹1,057/mo). Female VO, comment DECODE"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs
import tea as TEA

SH = ROOT + 'insdecode/'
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
# Example agent pitch (hypothetical): "₹60 lakh for ₹3,000 a month".
# Endowment IRR typically 4-6% (CNBCTV18 via GoCredit, 23 Jun 2026; used in our 4 Dec endowment reel).
#   ₹36,000/yr paid at the start of each year for 20 years at 5% = ₹12.50 lakh (our calculation). Paid in: ₹7.2 lakh.
# PMSBY (Dept of Financial Services): ₹20/yr, ₹2 lakh on accidental death or permanent total disability, age 18-70.
# ULIP lock-in 5 years (policyholder.gov.in, IRDAI). Free-look period 30 days, up from 15 (IRDAI master circular,
#   June 2024; Business Today 12 Jun 2024).
# Term: ICICI Pru iProtect Smart Plus ₹1 Cr to age 60, male 30 non-smoker: ₹12,683/yr = ₹1,057/month (Ditto, Oct 2026).
PM = 3000; YRS = 20; RT = 0.05
PAID = PM * 12 * YRS
FV = PM * 12 * ((1 + RT) ** YRS - 1) / RT * (1 + RT)
TERM_M = 12683 / 12
def inr(v):
    s = str(int(round(v)))
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2: parts.insert(0, h[-2:]); h = h[:-2]
    if h: parts.insert(0, h)
    return ','.join(parts) + ',' + t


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


@functools.lru_cache(None)
def qcard(n, q, a, b, col, w=940):
    """Question card: numbered circle, question, two answer chips."""
    h = 330
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=(253, 251, 246), outline=INK, width=6)
    d.ellipse((24, 24, 124, 124), fill=col, outline=INK, width=5)
    tx = text_img(str(n), 'anton', 70, CREAM); im.alpha_composite(tx, (74 - tx.size[0] // 2, 74 - tx.size[1] // 2))
    tx = text_img(q, 'anton', 62, INK); im.alpha_composite(tx, (150, 74 - tx.size[1] // 2))
    for k, s in enumerate((a, b)):
        x0, x1 = ((40, w // 2 - 45), (w // 2 + 45, w - 40))[k]
        d.rounded_rectangle((x0, 170, x1, 290), 16, fill=(255, 236, 120) if k == 0 else (210, 230, 250), outline=INK, width=4)
        tx = text_img(s, 'anton', 46, INK); im.alpha_composite(tx, ((x0 + x1) // 2 - tx.size[0] // 2, 230 - tx.size[1] // 2))
    tx = text_img('OR', 'anton', 40, RED); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, 230 - tx.size[1] // 2))
    return cutout(im, border=5, shadow=0.3)


@functools.lru_cache(None)
def padlock(s=1.0):
    w, h = int(260 * s), int(300 * s)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((int(50 * s), int(10 * s), int(210 * s), int(190 * s)), 180, 360, fill=INK, width=int(26 * s))
    d.line((int(63 * s), int(100 * s), int(63 * s), int(140 * s)), fill=INK, width=int(26 * s))
    d.line((int(197 * s), int(100 * s), int(197 * s), int(140 * s)), fill=INK, width=int(26 * s))
    d.rounded_rectangle((int(10 * s), int(130 * s), w - int(10 * s), h - 4), int(24 * s), fill=GOLD, outline=INK, width=int(8 * s))
    tx = text_img('5 YRS', 'anton', int(70 * s), INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, int(215 * s) - tx.size[1] // 2))
    return cutout(im, border=5, shadow=0.3)


@functools.lru_cache(None)
def calendar(s=1.0):
    w, h = int(300 * s), int(300 * s)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(20 * s), fill=(253, 251, 246), outline=INK, width=int(7 * s))
    d.rectangle((int(6 * s), int(6 * s), w - int(7 * s), int(80 * s)), fill=RED)
    tx = text_img('FREE LOOK', 'anton', int(44 * s), CREAM); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, int(43 * s) - tx.size[1] // 2))
    tx = text_img('30', 'anton', int(130 * s), INK); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, int(170 * s) - tx.size[1] // 2))
    tx = text_img('DAYS', 'anton', int(44 * s), GREY); im.alpha_composite(tx, (w // 2 - tx.size[0] // 2, int(255 * s) - tx.size[1] // 2))
    return cutout(im, border=5, shadow=0.3)


def head_tag(c, txt):
    place(c, label(txt, INK), 540, 215, 1.0, -1.5)


def dots(c, n):
    for k in range(5):
        x = 540 + (k - 2) * 70; on = k < n
        d = ImageDraw.Draw(c); d.ellipse((x - 22, 1440 - 22, x + 22, 1440 + 22), fill=RED if on else (230, 222, 205), outline=INK, width=4)


def s1(c, t):
    i = 0
    head_tag(c, "THE AGENT'S PITCH (EXAMPLE)")
    sc, a = slam(t, -0.15); place(c, stamp_c('₹60 LAKH', RED, 190, -3, 211), 540, 470, sc, 0, a)
    place(c, text_img('FOR ₹3,000 A MONTH', 'anton', 92, INK), 540, 700, 1.0, -1)
    tb = at(i, 'Before', -0.2)
    if t > tb:
        q = pp(t, tb, 0.35, 1.3); place(c, card(900, 300, (255, 236, 120)), 540, 1020, q, -1)
        if q > 0.6:
            place(c, text_img('5 QUESTIONS', 'anton', 110, INK), 540, 975, 1.0, -1)
            place(c, text_img('BEFORE YOU SIGN ANY POLICY', 'anton', 54, RED), 540, 1095, 1.0, -1)
    tq = at(i, 'five questions', -0.1)
    if t > tq:
        place(c, stamp_c('?', RED, 150, 8, 7), 900, 1260, *slam(t, tq)[:1], 0, slam(t, tq)[1])
    foot(c, ['Example pitch, not a real product. Five questions to ask before any',
             'life insurance policy: term, accident, ULIP or endowment.'], 1560)


def s2(c, t):
    i = 1
    head_tag(c, 'QUESTIONS 1 & 2')
    t1 = STARTS[i] + 0.05
    place(c, qcard(1, 'THE ₹60 LAKH IS...', 'PAID ON DEATH', 'PAID BACK TO ME', RED), 540, 470, pp(t, t1, 0.35, 1.3), -1)
    t2 = at(i, 'Two', -0.2)
    if t > t2:
        place(c, qcard(2, 'IT PAYS ON...', 'ANY DEATH', 'ONLY ACCIDENT', BLUE), 540, 900, pp(t, t2, 0.35, 1.3), 1)
    ta = at(i, 'only an accident', -0.1)
    if t > ta:
        sc, a = slam(t, ta); place(c, stamp_c('ACCIDENT-ONLY IS NOT LIFE COVER', RED, 56, -3, 51), 540, 1180, sc, 0, a)
    dots(c, 2 if t > t2 else 1)
    foot(c, ['A big number can be life cover (paid only on death) or a maturity value.',
             'Accident-only cover pays only for accidental death. Example: PMSBY,',
             '₹20 a year for ₹2 lakh on accidental death or total disability (DFS).'], 1530)


def s3(c, t):
    i = 2
    head_tag(c, 'QUESTION 3: WHAT IF I LIVE?')
    place(c, qcard(3, 'IF I LIVE, I GET...', '₹60 LAKH?', 'MUCH LESS?', GRN2), 540, 470, pp(t, STARTS[i] + 0.05, 0.35, 1.3), -1)
    tf = at(i, 'At five percent', -0.2)
    if t > tf:
        q = pp(t, tf, 0.35, 1.3); place(c, card(900, 470), 540, 1000, q, 0.6)
        if q > 0.6:
            place(c, text_img('₹3,000 × 12 × 20 YEARS', 'anton', 58, INK), 540, 840)
            place(c, text_img(f'YOU PAY  ₹{PAID / 1e5:.1f} LAKH', 'anton', 64, GREY), 540, 940)
            ttw = at(i, 'twelve and a half', -0.3)
            if t > ttw:
                v = FV * eo(prog(t, ttw, 0.7))
                place(c, text_img(f'YOU GET ~₹{v / 1e5:.1f} LAKH', 'anton', 84, RED), 540, 1070)
                place(c, text_img('at 5% (typical endowment: 4-6%)', 'mark', 44, INK), 540, 1170, 1.0, -1)
    tn = at(i, 'is only', -0.1)
    if t > tn:
        sc, a = slam(t, tn); place(c, stamp_c('NOT ₹60 LAKH', RED, 70, 4, 33), 790, 1310, sc, 0, a)
    dots(c, 3)
    foot(c, ['Illustration, not guaranteed: ₹36,000 a year paid at the start of each year,',
             '5% a year compounded = ₹12.5 lakh after 20 years (our calculation).',
             'Endowment returns typically 4-6% (CNBCTV18, Jun 2026).'], 1530)


def s4(c, t):
    i = 3
    head_tag(c, 'QUESTIONS 4 & 5')
    place(c, text_img('4. IS MY MONEY LOCKED?', 'anton', 72, INK), 540, 360, pp(t, STARTS[i] + 0.05, 0.3, 1.3), -1)
    tu = at(i, 'U L I Ps', -0.2)
    if t > tu:
        place(c, padlock(1.0), 210, 620, pp(t, tu, 0.35, 1.4), -4)
        place_text(c, 'ULIPs: 5-year lock-in', 'mark', 56, RED, 690, 620, t, 'ul', tu + 0.2, 'slide', rot=-3)
    t5 = at(i, 'Five', -0.2)
    if t > t5:
        place(c, text_img('5. CAN I RETURN IT?', 'anton', 72, INK), 540, 900, pp(t, t5, 0.3, 1.3), -1)
    t30 = at(i, 'thirty days', -0.3)
    if t > t30:
        sc, a = slam(t, t30); place(c, calendar(1.0), 830, 1170, sc, 4, a)
        place_text(c, 'cancel in the free-look', 'mark', 44, INK, 345, 1130, t, 'fl', t30 + 0.2, 'slide', rot=-3)
        place_text(c, 'period, get money back*', 'mark', 44, INK, 345, 1195, t, 'fl2', t30 + 0.35, 'slide', rot=-3)
    dots(c, 5 if t > t5 else 4)
    foot(c, ['ULIP lock-in: 5 years (IRDAI, policyholder.gov.in). Free-look: 30 days',
             'from receiving the policy, up from 15 (IRDAI master circular, Jun 2024).',
             '*Refund minus stamp duty, medical costs and cover for the days used.'], 1530)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place(c, label('ASK BEFORE ANY POLICY', RED), 540, 215, 1.0, -1.5)
    q = pp(t, T0 + 0.05, 0.35, 1.3); place(c, card(960, 640), 540, 610, q, 0.6)
    if q > 0.6:
        rows = ['PAID ON DEATH OR PAID BACK?', 'ANY DEATH OR ONLY ACCIDENT?', 'WHAT DO I GET IF I LIVE?',
                'HOW LONG IS MY MONEY LOCKED?', 'CAN I RETURN IT IN 30 DAYS?']
        for k, r in enumerate(rows):
            place(c, tick_row(f'{k + 1}. {r}', True, 880, 46), 540, 370 + k * 100)
        place(c, text_img(f'Pure cover: ₹1 crore term about ₹{inr(TERM_M)}/month (male, 30, non-smoker, to 60).', 'type', 21, GREY, 1), 540, 905)
    tp = at(i, 'One crore', -0.2)
    if t > tp:
        sc, a = slam(t, tp); place(c, stamp_c(f'₹1 CR TERM: ~₹{inr(TERM_M)}/MONTH', GRN2, 56, -2, 77), 540, 1030, sc, 0, a)
    ts = at(i, 'Send this', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c("SEND TO THE FRIEND WHOSE AGENT JUST CALLED", RED, 42, -3, 163), 540, 1180, sc, 0, a)
    tc = at(i, 'Comment', -0.2)
    if t > tc:
        q2 = pp(t, tc, 0.35, 1.25); place(c, card(900, 130, (253, 251, 246)), 540, 1340, q2, 1)
        if q2 > 0.6: place(c, text_img('COMMENT "DECODE" FOR THE LIST', 'anton', 58, INK), 540, 1340)
    foot(c, ['Term premium: ICICI Pru iProtect Smart Plus ₹12,683/yr (Ditto, Oct 2026);',
             'yours depends on age, health, insurer. Not financial advice. Education only.'], 1580)
SCENES = [s1, s2, s3, s4, s5]
DARK_SCENES = set()


def slam_times():
    return [0.0, at(0, 'five questions', -0.1), at(1, 'only an accident', -0.1), at(2, 'is only', -0.1),
            at(3, 'thirty days', -0.3), at(4, 'One crore', -0.2), at(4, 'Send this', -0.2)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('POLICY DECODER', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
