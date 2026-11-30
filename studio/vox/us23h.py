"""US stocks 23 hours a day from 7 Dec 2026: Nasdaq 23/5 sessions in IST (collage, male VO)"""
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

SH = ROOT + 'us23h/'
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
NIGHT = (34, 40, 110); PRE = TEAL; REG = GRN; AFT = ORG; PAUSE = RED
# IST hours (Dec-Mar: IST = ET + 10:30)
SESS = [('NIGHT (NEW)', 7.5, 14 + 25 / 60, NIGHT, '7:30 AM TO 2:25 PM'), ('PRE-MARKET', 14.5, 20, PRE, '2:30 PM TO 8:00 PM'),
        ('MAIN SESSION', 20, 26.5, REG, '8:00 PM TO 2:30 AM'), ('AFTER-HOURS', 26.5, 30.5, AFT, '2:30 AM TO 6:30 AM'),
        ('CLOSED', 30.5, 31.5, PAUSE, '6:30 AM TO 7:30 AM')]


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def dial(c, t, cx, cy, r, shows, sweep=None, pulse=None):
    """24h IST clock. shows: list of (session index, time it appears)."""
    S2 = 2; R = r * S2
    im = Image.new('RGBA', (2 * R + 40, 2 * R + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = 20
    d.ellipse((o, o, o + 2 * R, o + 2 * R), fill=(253, 251, 246), outline=INK, width=6 * S2)
    for k, tk in shows:
        if t < tk: continue
        nm, a, b, col, _ = SESS[k]
        q = eo(prog(t, tk, 0.7)); b2 = a + (b - a) * q
        a0, a1 = a / 24 * 360 - 90, b2 / 24 * 360 - 90
        rr = R - 10 * S2
        if pulse is not None and k == 4 and t > pulse: rr = R - 10 * S2 + int(18 * S2 * abs(math.sin((t - pulse) * 5)))
        d.pieslice((o + R - rr, o + R - rr, o + R + rr, o + R + rr), a0, a1, fill=col, outline=INK, width=3 * S2)
    ri = int(R * 0.52)
    d.ellipse((o + R - ri, o + R - ri, o + R + ri, o + R + ri), fill=(253, 251, 246), outline=INK, width=4 * S2)
    im = im.resize((im.size[0] // S2, im.size[1] // S2), Image.LANCZOS)
    place(c, im, cx, cy)
    for h, s in ((0, '12 AM'), (6, '6 AM'), (12, '12 PM'), (18, '6 PM')):
        ang = math.radians(h / 24 * 360 - 90); rx = r + 58
        place(c, text_img(s, 'osw5', 34, GREY), cx + rx * math.cos(ang), cy + rx * math.sin(ang))
    if sweep is not None:
        ang = math.radians(sweep / 24 * 360 - 90)
        stroke(c, [(cx, cy), (cx + (r - 20) * math.cos(ang), cy + (r - 20) * math.sin(ang))], 10, INK)
        ImageDraw.Draw(c).ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=RED, outline=INK, width=4)


def legend(c, t, rows, y0=1290):
    for r, (k, tk) in enumerate(rows):
        if t < tk: continue
        nm, a, b, col, txt = SESS[k]; y = y0 + r * 84; q = pp(t, tk, 0.3, 1.3)
        place(c, card(900, 72), 540, y, q, (-0.6, 0.5)[r % 2])
        if q > 0.6:
            ImageDraw.Draw(c).rounded_rectangle((120, y - 20, 160, y + 20), 8, fill=col, outline=INK, width=3)
            c.alpha_composite(text_img(nm, 'anton', 46, col), (180, int(y - 30)))
            v = text_img(txt, 'anton', 46, INK); c.alpha_composite(v, (int(960 - v.size[0]), int(y - 30)))


def s1(c, t):
    i = 0
    place(c, label('US STOCKS', NAVY), 540, 250, pp(t, 0.1))
    tt = at(i, 'twenty-three', -0.25)
    dial(c, t, 540, 760, 330, [(k, tt + 0.12 * k) for k in range(4)], sweep=(7.5 + 24 * clamp((t - 0.2) / 6)) % 24)
    if t > tt + 0.5:
        sc, a = slam(t, tt + 0.5); place(c, stamp_c('23 HOURS A DAY', RED, 110, -6, 3), 540, 1220, sc, 0, a)
    td = at(i, 'December', -0.3)
    if t > td: place(c, label('FROM 7 DEC 2026 (IST)', NAVY), 540, 1390, pp(t, td), 2)
    ti = at(i, 'India', -0.4)
    if t > ti: place_text(c, 'what it means for you in India', 'mark', 58, INK, 540, 1530, t, 'in', ti, 'slide', rot=-2)


def nybar(c, t, y, t_old, t_new):
    """0-24h New York timeline with the old 16h window and the new night block."""
    x0, x1 = 90, 990; d = ImageDraw.Draw(c); X = lambda h: x0 + (x1 - x0) * h / 24
    d.rounded_rectangle((x0 - 6, y - 6, x1 + 6, y + 126), 14, fill=(253, 251, 246), outline=INK, width=5)
    if t > t_old:
        q = eo(prog(t, t_old, 0.8)); d.rectangle((X(4), y, X(4 + 16 * q), y + 120), fill=GRN, outline=INK, width=3)
        if q > 0.9: place(c, text_img('16 HOURS', 'anton', 58, CREAM), (X(4) + X(20)) / 2, y + 60)
    if t > t_new:
        q = eo(prog(t, t_new, 0.6))
        d.rectangle((X(21), y, X(21 + 3 * q), y + 120), fill=NIGHT, outline=INK, width=3)
        d.rectangle((X(0), y, X(3.92 * q), y + 120), fill=NIGHT, outline=INK, width=3)
        d.rectangle((X(20), y, X(21), y + 120), fill=PAUSE, outline=INK, width=3)
    for h, s in ((0, '12AM'), (4, '4AM'), (9.5, '9:30'), (16, '4PM'), (20, '8PM'), (24, '12AM')):
        place(c, text_img(s, 'osw5', 30, GREY), X(h), y + 160)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    place_text(c, 'NEW YORK TIME', 'anton', 100, INK, 540, 300, t, 'ny', T0 + 0.05, 'pop')
    to = at(i, 'sixteen', -0.3); tn = at(i, 'night session', -0.4)
    nybar(c, t, 560, to, tn)
    if t > tn + 0.4:
        sc, a = slam(t, tn + 0.4); place(c, stamp_c('+ NIGHT SESSION', NIGHT, 96, -5, 7), 540, 960, sc, 0, a)
    td = at(i, 'December sixth', -0.3)
    if t > td: place(c, label('STARTS SUN 6 DEC, 9 PM ET', RED), 540, 1150, pp(t, td), -2)
    if t > to + 0.3:
        place(c, text_img('16 HRS', 'anton', 140, GRN), 230, 1400, pp(t, to + 0.3), -3)
    if t > tn + 0.4:
        marker_line(c, [(400, 1400), (580, 1400)], eo(prog(t, tn + 0.4, 0.5)), RED, 12, head=True, head_size=40)
        n = 16 + int(7 * eo(prog(t, tn + 0.5, 0.45)))
        place(c, text_img(f'{n} HRS', 'anton', 140, NIGHT), 830, 1400, pp(t, tn + 0.6), 3)


def clockcard(c, t, tk, x, y, city, a, b, col, rot):
    q = pp(t, tk, 0.4, 1.3); place(c, card(860, 300), x, y, q, rot)
    if q > 0.6:
        place(c, text_img(city, 'type', 36, GREY, 3), x, y - 95)
        place(c, text_img(a, 'anton', 96, col), x, y + 5)
        place(c, text_img('TO  ' + b, 'anton', 64, INK), x, y + 95)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    place_text(c, 'THE NIGHT SESSION', 'anton', 100, NIGHT, 540, 280, t, 'ns', T0 + 0.05, 'pop')
    clockcard(c, t, T0 + 0.4, 540, 590, 'NEW YORK', '9:00 PM', '3:55 AM', NIGHT, -1.5)
    ti = at(i, 'In India', -0.3)
    clockcard(c, t, ti, 540, 960, 'INDIA (IST)', '7:30 AM', '2:25 PM', GRN, 1.5)
    to = at(i, 'office hours', -0.4)
    if t > to:
        sc, a = slam(t, to); place(c, stamp_c('YOUR OFFICE HOURS', RED, 96, -6, 11), 540, 1300, sc, 0, a)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    place_text(c, 'THE FULL DAY IN IST', 'anton', 96, INK, 540, 270, t, 'fd', T0 + 0.05, 'pop')
    tp, tm, ta = at(i, 'pre-market', -0.3), at(i, 'main session', -0.3), at(i, 'after-hours', -0.3)
    sh = [(0, T0 - 5), (1, tp), (2, tm), (3, ta)]
    hand = 7.5
    for k, tk in sh[1:]:
        if t > tk: hand = SESS[k][1] + (SESS[k][2] - SESS[k][1]) * eo(prog(t, tk, 0.7))
    dial(c, t, 540, 760, 330, sh, sweep=hand % 24)
    legend(c, t, sh)


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place_text(c, 'ONLY 1 HOUR CLOSED', 'anton', 96, RED, 540, 270, t, 'oc', T0 + 0.05, 'pop')
    tc = at(i, 'closed', -0.2)
    dial(c, t, 540, 760, 330, [(0, T0 - 5), (1, T0 - 5), (2, T0 - 5), (3, T0 - 5), (4, tc)], sweep=7.0, pulse=tc + 0.6)
    ts = at(i, 'Six thirty', -0.3)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('6:30 TO 7:30 AM IST', RED, 92, -4, 15), 540, 1260, sc, 0, a)
    src(c, t, 'Every day = 8 to 9 PM in New York (daily pause)', T0 + 0.8, 1440)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    place_text(c, 'DAY ONE', 'anton', 110, INK, 540, 270, t, 'd1', T0 + 0.05, 'pop')
    q = pp(t, T0 + 0.3, 0.4, 1.2); place(c, card(560, 260), 540, 560, q, -2)
    if q > 0.6:
        place(c, text_img('NEW YORK', 'type', 32, GREY, 3), 540, 470)
        place(c, text_img('SUN 6 DEC · 9 PM', 'anton', 72, NIGHT), 540, 570)
    tm = at(i, 'Monday', -0.3)
    if t > tm:
        q2 = pp(t, tm, 0.45, 1.25); place(c, card(760, 560, (255, 250, 236)), 540, 1060, q2, 1.5)
        if q2 > 0.6:
            d = ImageDraw.Draw(c); d.rectangle((175, 800, 905, 900), fill=RED, outline=INK, width=5)
            place(c, text_img('INDIA · MONDAY', 'anton', 64, CREAM), 540, 850)
            place(c, text_img('7 DEC', 'anton', 190, INK), 540, 1040)
    tt = at(i, 'seven thirty', -0.3)
    if t > tt:
        sc, a = slam(t, tt); place(c, stamp_c('7:30 AM IST', GRN, 100, -5, 19), 540, 1250, sc, 0, a)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place_text(c, 'THE CATCH', 'anton', 120, YEL, 540, 280, t, 'ct', T0 + 0.05, 'pop')
    rows = [('FEWER TRADERS AT NIGHT', 'fewer people'), ('PRICES CAN JUMP MORE', 'jump more'), ('WIDER BUY-SELL GAP', 'gap')]
    for r, (txt, ph) in enumerate(rows):
        tk = at(i, ph, -0.4)
        if t < tk: continue
        y = 560 + r * 230; q = pp(t, tk, 0.35, 1.3)
        place(c, card(900, 180, (40, 38, 36)), 540, y, q, (-1.2, 1, -0.8)[r])
        if q > 0.6:
            place(c, warn_icon(YEL), 170, y)
            c.alpha_composite(text_img(txt, 'anton', 64, CREAM), (230, int(y - 40)))
    if t > at(i, 'gap', 0.6):
        d = ImageDraw.Draw(c); y = 1360
        bx = eo(prog(t, at(i, 'gap', 0.6), 0.6))
        d.rounded_rectangle((140, y - 50, 420, y + 50), 14, fill=GRN, outline=CREAM, width=4)
        d.rounded_rectangle((660, y - 50, 940, y + 50), 14, fill=RED, outline=CREAM, width=4)
        place(c, text_img('BUY ₹100', 'anton', 52, CREAM), 280, y); place(c, text_img('SELL ₹98', 'anton', 52, CREAM), 800, y)
        marker_line(c, [(430, y), (650, y)], bx, YEL, 8, head=True)
        src(c, t, 'Example only: a wider gap costs you on every trade', T0 + 2.5, 1480, (200, 190, 175))


def s8(c, t):
    i = 7; T0 = STARTS[i]
    place_text(c, 'BEFORE YOU TRADE', 'anton', 100, INK, 540, 280, t, 'bt', T0 + 0.05, 'pop')
    q = pp(t, T0 + 0.3, 0.45, 1.2)
    d = ImageDraw.Draw(c)
    if q > 0.05:
        s = min(1, q); w, h = int(400 * s), int(700 * s)
        d.rounded_rectangle((540 - w // 2, 820 - h // 2, 540 + w // 2, 820 + h // 2), 50, fill=(253, 251, 246), outline=INK, width=8)
        if q > 0.7:
            d.rounded_rectangle((380, 560, 700, 640), 16, fill=NIGHT)
            place(c, text_img('NIGHT ORDER', 'anton', 44, CREAM), 540, 600)
            place(c, text_img('?', 'anton', 260, RED), 540, 860)
    tc = at(i, 'Check', -0.3)
    if t > tc:
        sc, a = slam(t, tc); place(c, stamp_c('CHECK YOUR APP FIRST', RED, 88, -5, 23), 540, 1260, sc, 0, a)
    tr = at(i, 'launch still', -0.3)
    if t > tr: place_text(c, 'Launch still needs final SEC filing', 'type', 34, GREY, 540, 1400, t, None, tr, 'fade', track=1)
    if t > tr + 0.6: place_text(c, '+ market data-feed (SIP) readiness', 'type', 34, GREY, 540, 1448, t, None, tr + 0.6, 'fade', track=1)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 760), 540, 540, q, -0.4)
    if q > 0.6:
        place(c, text_img('US STOCKS IN IST · FROM 7 DEC', 'anton', 54, INK), 540, 220)
        d = ImageDraw.Draw(c); d.line((90, 262, 990, 262), fill=INK, width=4)
        for k, (nm, a, b, col, txt) in enumerate(SESS):
            tk = T0 + 0.2 + 0.08 * k
            if t < tk: continue
            y = 300 + k * 110
            d.rounded_rectangle((100, y + 10, 145, y + 55), 8, fill=col, outline=INK, width=3)
            c.alpha_composite(text_img(nm, 'anton', 54, col), (170, y))
            v = text_img(txt, 'anton', 54, INK); c.alpha_composite(v, (980 - v.size[0], y))
        place(c, text_img('Mon 7:30 AM to Sat 6:30 AM, IST', 'type', 30, GREY, 1), 540, 870)
    SS.save_pulse(c, t, at(i, 'Save', -0.2), 540, 1100, 'SAVE THIS')
    ts = at(i, 'Send', -0.2)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SEND TO A US-STOCK FRIEND', RED, 70, -4, 29), 540, 1270, sc, 0, a)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1440, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Source: Nasdaq 23/5 Trading hub (Nov 2026). IST = New York + 10h30m', 'until US clocks change on 14 Mar 2027, then 1 hour earlier.', 'Not a buy/sell call. Education only.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1620 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = {6}


def slam_times():
    return [at(0, 'twenty-three', 0.25), at(1, 'night session', 0.0), at(2, 'office hours', -0.4), at(4, 'Six thirty', -0.3),
            at(5, 'seven thirty', -0.3), at(7, 'Check', -0.3), at(8, 'Send', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 9)]

def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('US STOCKS · 23 HOURS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
