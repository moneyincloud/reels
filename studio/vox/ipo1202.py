"""IPO listing report 2 Dec 2026: Crystal Crop vs Mahanadi Coalfields, Foodlink next. PCJ paper collage (female VO)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, typed, drop, warn_icon, receipt
from fridge import follow_btn
import saveshare as SS
import defence as DF

SH = ROOT + _os.environ.get('LDIR', 'ipo1202') + '/'
SCRIPT = json.load(open(SH + 'script.json'))
DURS = json.load(open(SH + 'vo/durs.json'))
LEAD, TAIL = 0.15, 0.3
STARTS, VO = [], []
_t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAIL
DUR = _t + 1.8
B = STARTS[1:]
NAVY = (30, 60, 120); BLUE = (40, 100, 200); GREY = (120, 112, 104); TEAL = (20, 140, 130); ORG = (230, 120, 30); GOLD = (214, 160, 40)
SOFT = (252, 250, 244)


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase)
    assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


def src(c, t, txt, t0, y=1720, col=GREY):
    if t > t0: place_text(c, txt, 'type', 24, col, 540, y, t, None, t0, 'fade', track=1)


# ---------------- assets ----------------
@functools.lru_cache(16)
def clipping(hp, head='IRFC', top='THE MARKET PAGE', sub='RAILWAY FINANCE · NSE: IRFC'):
    w, h = 880, 360
    im = torn_rect(w, h, (234, 228, 212), seed=7, jag=12)
    d = ImageDraw.Draw(im)
    mt = text_img(top, 'pf', 30, INK, 3); im.alpha_composite(mt, (w // 2 - mt.size[0] // 2, 14))
    d.line((40, 66, w - 40, 66), fill=INK, width=3); d.line((40, 72, w - 40, 72), fill=INK, width=1)
    st = text_img(sub, 'type', 22, (90, 85, 80), 2); im.alpha_composite(st, (w // 2 - st.size[0] // 2, 78))
    hl = text_img(head, 'pf', 104 if len(head) < 14 else 84, INK)
    hx, hy = w // 2 - hl.size[0] // 2, 112
    if hp > 0: highlight(im, hx + 14, hy + 46, hx + hl.size[0] - 14, hy + hl.size[1] - 6, hp, seed=11, alpha=225)
    im.alpha_composite(hl, (hx, hy))
    r = random.Random(4)
    for col in range(3):
        x0 = 44 + col * 270
        for k in range(4):
            y = 272 + k * 18; ln = r.uniform(170, 240) if k < 3 else r.uniform(80, 150)
            d.line((x0, y, x0 + ln, y), fill=(160, 152, 140), width=7)
    return cutout(im, border=0, shadow=0.36, blur=10, off=(8, 14))


@functools.lru_cache(None)
def qtag(txt, col):
    t = text_img(txt, 'anton', 84, CREAM)
    w, h = t.size[0] + 60, t.size[1] + 16
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius=20, fill=col)
    im.alpha_composite(t, (30, 8))
    return cutout(im, border=10, shadow=0.5)


@functools.lru_cache(None)
def ticket(state, line2):
    w, h = 820, 170
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246))
    for y in range(10, h - 10, 18): d.ellipse((150 - 5, y, 150 + 5, y + 10), fill=(225, 218, 204))
    ic = text_img('STEP', 'type', 22, GREY, 2); im.alpha_composite(ic, (75 - ic.size[0] // 2, 30))
    d.rectangle((40, 90, 110, 140), fill=INK); d.polygon([(40, 90), (63, 70), (63, 90), (86, 70), (86, 90), (110, 70), (110, 90)], fill=INK)
    d.rectangle((92, 50, 104, 80), fill=INK)
    a = text_img(state, 'anton', 70, INK); im.alpha_composite(a, (185, 20))
    b = text_img(line2, 'type', 26, GREY, 1); im.alpha_composite(b, (190, 112))
    return cutout(im, border=10, shadow=0.4)


def turbine(c, cx, cy, s, t, col=INK, rpm=1.6):
    d = ImageDraw.Draw(c)
    d.polygon([(cx - 10 * s, cy + 300 * s), (cx + 10 * s, cy + 300 * s), (cx + 4 * s, cy), (cx - 4 * s, cy)], fill=col)
    a0 = t * rpm * 2 * math.pi
    for k in range(3):
        a = a0 + k * 2 * math.pi / 3
        tip = (cx + math.cos(a) * 170 * s, cy + math.sin(a) * 170 * s)
        side = (cx + math.cos(a + 0.12) * 60 * s, cy + math.sin(a + 0.12) * 60 * s)
        side2 = (cx + math.cos(a - 0.05) * 50 * s, cy + math.sin(a - 0.05) * 50 * s)
        d.polygon([(cx, cy), side, tip, side2], fill=col)
    d.ellipse((cx - 14 * s, cy - 14 * s, cx + 14 * s, cy + 14 * s), fill=RED, outline=col, width=max(2, int(4 * s)))


# grid sheet chart
def grid_sheet(w, h):
    im = Image.new('RGBA', (w, h), (252, 250, 244, 255)); d = ImageDraw.Draw(im)
    for x in range(0, w, 30): d.line((x, 0, x, h), fill=(205, 218, 228), width=1)
    for y in range(0, h, 30): d.line((0, y, w, y), fill=(205, 218, 228), width=1)
    return im


@functools.lru_cache(4)
def sheet_cut(w, h): return cutout(grid_sheet(w, h), border=0, shadow=0.3)


def hand_chart(c, t, ox, oy, w, h, vals, labels, vmin, vmax, f, col=INK, fill=YEL):
    """f in 0..1 reveal; returns tip point"""
    n = len(vals)
    def P(i, v): return (ox + 90 + (w - 160) * i / (n - 1), oy + h - 70 - (v - vmin) / (vmax - vmin) * (h - 140))
    d = ImageDraw.Draw(c)
    d.line((ox + 80, oy + h - 70, ox + w - 50, oy + h - 70), fill=INK, width=4)
    for i, lb in enumerate(labels):
        if lb:
            li = text_img(lb, 'type', 24, (90, 85, 80), 1); x, _ = P(i, vmin); c.alpha_composite(li, (int(x - li.size[0] / 2), int(oy + h - 58)))
    pts = []
    for k in range(int(f * (n - 1) * 20) + 1):
        u = k / 20; i = min(int(u), n - 2); s = u - i
        v = vals[i] + (vals[i + 1] - vals[i]) * (s * s * (3 - 2 * s)) + math.sin(k * 1.7) * (vmax - vmin) * 0.006
        pts.append(P(i + s, v))
    if len(pts) > 1:
        poly_fill(c, pts + [(pts[-1][0], oy + h - 70), (pts[0][0], oy + h - 70)], fill, 140)
        stroke(c, pts, 9, col)
        tx, ty = pts[-1]; d.ellipse((tx - 13, ty - 13, tx + 13, ty + 13), fill=RED, outline=INK, width=4)
        return pts[-1]
    return None


# ---------------- IREDA assets ----------------
def sun(c, cx, cy, s, t, col=GOLD):
    d = ImageDraw.Draw(c)
    for k in range(12):
        a = t * 0.8 + k * math.pi / 6
        d.line((cx + math.cos(a) * 70 * s, cy + math.sin(a) * 70 * s, cx + math.cos(a) * 110 * s, cy + math.sin(a) * 110 * s), fill=col, width=max(3, int(10 * s)))
    d.ellipse((cx - 55 * s, cy - 55 * s, cx + 55 * s, cy + 55 * s), fill=YEL, outline=INK, width=max(2, int(5 * s)))


def panel(c, cx, cy, s, col=NAVY):
    d = ImageDraw.Draw(c)
    w, h = 180 * s, 110 * s
    d.polygon([(cx - w / 2, cy), (cx + w / 2, cy), (cx + w / 2 - 30 * s, cy - h), (cx - w / 2 + 30 * s, cy - h)], fill=col, outline=INK)
    for k in range(1, 4):
        x0 = cx - w / 2 + k * w / 4; x1 = cx - w / 2 + 30 * s + k * (w - 60 * s) / 4
        d.line((x0, cy, x1, cy - h), fill=(170, 200, 240), width=max(1, int(3 * s)))
    d.line((cx - w / 2 + 15 * s, cy - h / 2, cx + w / 2 - 15 * s, cy - h / 2), fill=(170, 200, 240), width=max(1, int(3 * s)))
    d.rectangle((cx - 6 * s, cy, cx + 6 * s, cy + 60 * s), fill=INK)


@functools.lru_cache(None)
def step_ticket(num, title, line2, col):
    w, h = 900, 150
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246))
    for y in range(10, h - 10, 18): d.ellipse((140 - 5, y, 140 + 5, y + 10), fill=(225, 218, 204))
    d.ellipse((30, 30, 110, 110), fill=col, outline=INK, width=4)
    nn = text_img(num, 'anton', 56, CREAM); im.alpha_composite(nn, (70 - nn.size[0] // 2, 70 - nn.size[1] // 2))
    a = text_img(title, 'anton', 60, INK); im.alpha_composite(a, (175, 14))
    b = text_img(line2, 'type', 26, GREY, 1); im.alpha_composite(b, (180, 96))
    return cutout(im, border=10, shadow=0.4)


@functools.lru_cache(None)
def risk_card(title, big, sub, col):
    w, h = 900, 230
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246))
    d.rectangle((0, 0, 22, h - 1), fill=col)
    a = text_img(title, 'type', 28, GREY, 2); im.alpha_composite(a, (50, 20))
    b = text_img(big, 'anton', 84, col); im.alpha_composite(b, (50, 60))
    s_ = text_img(sub, 'osw5', 32, INK); im.alpha_composite(s_, (50, 172))
    return cutout(im, border=10, shadow=0.4)


# ---------------- IPO 25 Nov assets ----------------
PURP = (110, 50, 150)


def fill_meter(c, t, t0, cx, cy, w, frac, col, label, sub):
    """quota meter: box = 100% of the quota; fills to frac (can exceed 1 visually capped)"""
    q = eo(prog(t, t0, 1.1)); d = ImageDraw.Draw(c)
    x0, y0, x1, y1 = cx - w // 2, cy - 55, cx + w // 2, cy + 55
    d.rounded_rectangle((x0 + 8, y0 + 10, x1 + 8, y1 + 10), 18, fill=(200, 192, 178))
    d.rounded_rectangle((x0, y0, x1, y1), 18, fill=(254, 252, 246), outline=INK, width=6)
    fw = int((w - 20) * min(frac, 1.0) * q)
    if fw > 6: d.rounded_rectangle((x0 + 10, y0 + 10, x0 + 10 + fw, y1 - 10), 12, fill=col)
    pct = text_img(f'{frac * 100 * q:.0f}%', 'anton', 78, INK); c.alpha_composite(pct, (int(x1 - pct.size[0] - 24), int(cy - pct.size[1] / 2)))
    lb = text_img(label, 'osw5', 34, INK); c.alpha_composite(lb, (int(x0), int(y0 - 56)))
    sb = text_img(sub, 'type', 24, GREY, 1); c.alpha_composite(sb, (int(x0), int(y1 + 18)))


def coal_cart(c, cx, cy, s, t):
    d = ImageDraw.Draw(c); bob = math.sin(t * 6) * 3 * s
    r = random.Random(3)
    for k in range(14):
        x = cx + r.uniform(-120, 120) * s; y = cy - 70 * s + r.uniform(-30, 10) * s + bob
        rr = r.uniform(22, 38) * s
        d.polygon([(x - rr, y), (x - rr * 0.3, y - rr), (x + rr * 0.8, y - rr * 0.6), (x + rr, y + rr * 0.3), (x, y + rr * 0.6)], fill=(40, 38, 36), outline=INK)
    d.polygon([(cx - 170 * s, cy - 60 * s + bob), (cx + 170 * s, cy - 60 * s + bob), (cx + 130 * s, cy + 70 * s + bob), (cx - 130 * s, cy + 70 * s + bob)], fill=ORG, outline=INK, width=max(2, int(6 * s)))
    for wx in (-85, 85):
        a = t * 4
        x, y = cx + wx * s, cy + 90 * s
        d.ellipse((x - 34 * s, y - 34 * s, x + 34 * s, y + 34 * s), fill=INK)
        d.line((x, y, x + math.cos(a) * 26 * s, y + math.sin(a) * 26 * s), fill=CREAM, width=max(2, int(5 * s)))
    d.line((cx - 260 * s, cy + 128 * s, cx + 260 * s, cy + 128 * s), fill=INK, width=max(2, int(8 * s)))


def leaf(c, cx, cy, s, rot, col=GRN):
    d = ImageDraw.Draw(c); pts = []
    for k in range(25):
        u = k / 24; x = (u - 0.5) * 160 * s; y = math.sin(u * math.pi) * 45 * s
        pts.append((x, -y))
    pts += [((0.5 - k / 24) * 160 * s, math.sin((1 - k / 24) * math.pi) * 45 * s) for k in range(25)]
    ca, sa = math.cos(rot), math.sin(rot)
    P = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
    d.polygon(P, fill=col, outline=INK)
    d.line((cx - 80 * s * ca, cy - 80 * s * sa, cx + 80 * s * ca, cy + 80 * s * sa), fill=INK, width=max(2, int(4 * s)))


def sprayer(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((cx - 60 * s, cy - 90 * s, cx + 60 * s, cy + 110 * s), int(26 * s), fill=TEAL, outline=INK, width=max(2, int(6 * s)))
    d.rectangle((cx - 20 * s, cy - 130 * s, cx + 20 * s, cy - 90 * s), fill=INK)
    d.line((cx + 20 * s, cy - 120 * s, cx + 110 * s, cy - 150 * s), fill=INK, width=max(2, int(10 * s)))
    r = random.Random(int(t * 12))
    for k in range(18):
        a = r.uniform(-0.5, 0.4); L = r.uniform(30, 150) * s
        x, y = cx + 115 * s + math.cos(a) * L, cy - 152 * s + math.sin(a) * L
        d.ellipse((x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s), fill=(120, 190, 230))
    lb = text_img('CROP', 'anton', int(40 * s) + 1, CREAM); c.alpha_composite(lb, (int(cx - lb.size[0] / 2), int(cy - 10 * s)))


def sub_bars(c, t, rows, base, x0, gap, maxv, hmax, t_list, onex=True):
    """rows: (label, value, colour); bar heights scale by value (capped), 1x line drawn"""
    d = ImageDraw.Draw(c)
    if onex:
        y1 = base - hmax / maxv * 1.0 if maxv else base
        for xx in range(x0 - 130, x0 + gap * (len(rows) - 1) + 130, 34): d.line((xx, y1, xx + 18, y1), fill=INK, width=4)
        tl = text_img('1x', 'anton', 34, INK); c.alpha_composite(tl, (x0 - 130, int(y1 - 44)))
        lg = text_img('dashed line = 1x, fully booked', 'type', 24, GREY, 1); c.alpha_composite(lg, (540 - lg.size[0] // 2, int(base + 70)))
    for k, (lab, v, col) in enumerate(rows):
        tk = t_list[k]
        if t < tk: continue
        ph = eo(prog(t, tk, 0.7)); hg = int(max(10, min(v, maxv) / maxv * hmax) * ph); x = x0 + k * gap
        d.rounded_rectangle((x - 90, base - hg, x + 90, base), 14, fill=col, outline=INK, width=5)
        vv = v * ph
        ly = base - hg - 46
        if onex and v < 1.0: ly = min(ly, base - hmax / maxv - 46)
        place(c, text_img(f'{vv:.2f}x' if v < 10 else f'{vv:.1f}x', 'anton', 64, INK), x, ly)
        place(c, text_img(lab, 'osw5', 32, INK), x, base + 34)


@functools.lru_cache(None)
def score_row(lab, sub, col):
    w, h = 940, 150
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=(28, 30, 34), outline=col, width=6)
    a = text_img(lab, 'anton', 52, CREAM); im.alpha_composite(a, (34, 18))
    b = text_img(sub, 'type', 24, (190, 184, 172), 1); im.alpha_composite(b, (36, 96))
    return cutout(im, border=6, shadow=0.45)


def score_line(c, t, t0, y, lab, sub, price, pct, col, v0=None):
    q = pp(t, t0, 0.35, 1.3)
    if q <= 0: return
    jx, jy, jr = jit(('sr', lab), t, 1.0, 0.2)
    place(c, score_row(lab, sub, col), 540 + jx, y + jy, q, jr * 0.5)
    if q < 0.6: return
    v = roll_number(t, t0 + 0.1, 0.8, v0 if v0 is not None else price * 0.9, price)
    pi = text_img(f'₹{v:,.2f}', 'anton', 60, YEL); c.alpha_composite(pi, (int(440 + jx), int(y - pi.size[1] / 2 + jy)))
    if pct is not None:
        pc = text_img(pct, 'anton', 60, col); c.alpha_composite(pc, (int(985 - pc.size[0] + jx), int(y - pc.size[1] / 2 + jy)))


def roll_number(t, t0, dur, v0, v1): return v0 + (v1 - v0) * eo(prog(t, t0, dur))


# ---------------- 2 Dec 2026 data (NSE via INDmoney, Chittorgarh) ----------------
CC_ISSUE, CC_OPEN, CC_CLOSE, CC_NOW = 272, 278.0, 277.85, 251.74
MC_ISSUE, MC_OPEN, MC_CLOSE, MC_NOW = 136, 134.0, 132.5, 133.81
# % vs issue, NSE daily closes
CC_PCT = [(0, 2.15), (1, -3.16), (2, -9.01), (3, -7.448)]   # 26 Nov, 27 Nov, 30 Nov, 1 Dec
MC_PCT = [(1, -2.57), (2, -2.51), (3, -1.61)]
XLAB = ['26 NOV', '27 NOV', '30 NOV', '1 DEC']


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


def pct_chart(c, t, t0, ox, oy, w, h):
    """two lines, % vs issue price, dashed zero line = issue price"""
    p = prog(t, t0, 0.45)
    if p <= 0: return
    place(c, sheet_cut(w, h), ox + w / 2, oy + h / 2 + (1 - eo(p)) * 400, 1.0, 0, clamp(p * 3))
    if p < 1: return
    vmin, vmax = -11, 5
    def P(x, v): return (ox + 120 + (w - 200) * x / 3, oy + 40 + (vmax - v) / (vmax - vmin) * (h - 130))
    d = ImageDraw.Draw(c)
    y0 = P(0, 0)[1]
    for xx in range(ox + 40, ox + w - 40, 30): d.line((xx, y0, xx + 16, y0), fill=INK, width=4)
    il = text_img('issue price (0%)', 'type', 24, INK, 1); c.alpha_composite(il, (ox + w - 40 - il.size[0], int(y0 - 34)))
    for k, lb in enumerate(XLAB):
        li = text_img(lb, 'type', 24, (90, 85, 80), 1); x, _ = P(k, vmin); c.alpha_composite(li, (int(x - li.size[0] / 2), int(oy + h - 70)))
    for pts, col, name, tk in ((MC_PCT, PURP, 'MAHANADI', t0 + 0.4), (CC_PCT, GRN, 'CRYSTAL', t0 + 0.4)):
        f = eio(prog(t, tk, 2.2)) * (len(pts) - 1)
        P_ = [P(x, v) for x, v in pts]
        n = int(f); s = f - n
        line = P_[:n + 1]
        if n < len(P_) - 1:
            a, b = P_[n], P_[n + 1]; line.append((a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s))
        if len(line) > 1: stroke(c, line, 9, col)
        for q in P_[:n + 1]: d.ellipse((q[0] - 11, q[1] - 11, q[0] + 11, q[1] + 11), fill=col, outline=INK, width=3)
        if f >= len(pts) - 1 - 1e-6:
            tx, ty = P_[-1]; v = pts[-1][1]
            lb = text_img(f'{name} {v:+.1f}%', 'anton', 44, col)
            ly = oy + (40 if name == 'CRYSTAL' else 95)
            d.ellipse((ox + w - 70 - lb.size[0] - 40, ly + 14, ox + w - 70 - lb.size[0] - 14, ly + 40), fill=col, outline=INK, width=3)
            c.alpha_composite(lb, (int(ox + w - 60 - lb.size[0]), int(ly)))


# ---------------- scenes ----------------
def s1(c, t):
    i = 0
    words_line(c, t, [("NEVER", INK, 0.05), ("TRUST", INK, 0.2), ("17x", RED, 0.35), ("HYPE", RED, 0.5)], 'anton', 112, 270, key='h1')
    # frame 0: big rolling subscription number already moving
    v = roll_number(t, 0.0, 1.1, 0, 17.68)
    jx, jy, jr = jit('big', t, 1.5, 0.3)
    place(c, text_img(f'{v:.2f}x', 'anton', 250, GRN), 540 + jx, 560 + jy, 1.0 + 0.05 * math.sin(t * 5), jr)
    place(c, text_img('SUBSCRIBED · CRYSTAL CROP IPO', 'osw5', 42, INK), 540, 730, pp(t, 0.6))
    ta = at(i, 'This IPO', -0.2)
    if t > ta:
        q = pp(t, ta, 0.4, 1.3)
        place(c, score_row('ISSUE ₹272 · 1 DEC ₹251.74', 'NSE close 1 Dec 2026', RED), 540, 930, q, -0.8)
    tf = at(i, 'seven point', -0.1)
    if t > tf:
        sc, a2 = slam(t, tf); place(c, stamp_c('-7.4%', RED, 150, -7, 11), 720, 1170, sc, 0, a2)
    tw = at(i, 'Why', -0.2)
    if t > tw:
        p = prog(t, tw, 0.32); jx, jy, jr = jit('t1', t, 1.5, 0.4)
        place(c, qtag('WHY?', INK), 290 + jx, 1300 + jy, 0.55 + 0.45 * eback(p), -4 + jr, clamp(p * 3))
    src(c, t, 'Subscription: Chittorgarh (20 Nov 2026) · price: NSE via INDmoney (1 Dec 2026)', 1.2, 1480)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    words_line(c, t, [("CRYSTAL", GRN, T0 + 0.05), ("CROP", GRN, T0 + 0.2)], 'anton', 110, 260, key='cc')
    if t > T0 + 0.3:
        q = eo(prog(t, T0 + 0.3, 0.5))
        sprayer(c, 250, 520, 0.95 * q + 0.01, t)
        for k, (x, y, r_) in enumerate(((620, 470, -0.5), (760, 560, 0.4), (880, 450, -0.2))):
            leaf(c, x, y + math.sin(t * 3 + k) * 6, 0.9 * q + 0.01, r_ + 0.1 * math.sin(t * 2 + k))
        place(c, text_img('herbicides · insecticides · fungicides · seeds', 'type', 28, INK, 1), 540, 700, pp(t, at(i, 'sprays', 0.0)))
    tb = at(i, 'two seventy', -0.2)
    if t > tb:
        place_text(c, 'issue price ₹272 · ₹455 Cr IPO', 'osw5', 40, INK, 540, 780, t, 'cs', tb, 'slide')
    ts = at(i, 'seventeen point', -0.2)
    if t > ts:
        sc, a2 = slam(t, ts); place(c, stamp_c('TOTAL 17.68x', GRN, 72, -4, 21), 540, 890, sc, 0, a2)
    sub_bars(c, t, [('RICH (NII)', 39.16, GRN), ('INSTITUTIONS', 15.81, BLUE), ('RETAIL', 9.71, ORG)], 1390, 230, 310, 40, 380,
             [ts + 0.5, ts + 0.9, ts + 1.3])
    src(c, t, 'Final day 20 Nov 2026: Chittorgarh (Trendlyne 17.1x) · business: RHP', T0 + 1.0, 1530)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    dy, a = drop(t, T0 + 0.05, 300)
    if a > 0:
        hp = round(prog(t, T0 + 0.6, 0.5) * 20) / 20
        place(c, clipping(hp, 'LISTING DAY', 'THE MARKET PAGE', 'CRYSTAL CROP · NSE · THU 26 NOV 2026'), 540, 380 + dy, 0.82, -2, a)
    score_line(c, t, T0 + 0.5, 680, 'ISSUE PRICE', 'final price', CC_ISSUE, None, GREY, 0)
    score_line(c, t, at(i, 'opened', -0.2), 860, 'LISTING OPEN', 'NSE, 26 Nov 2026', CC_OPEN, '+2.2%', YEL, CC_ISSUE)
    score_line(c, t, at(i, 'closed', -0.2), 1040, 'DAY-1 CLOSE', 'NSE, 26 Nov 2026', CC_CLOSE, '+2.2%', GRN, CC_OPEN)
    th = at(i, 'Hype', -0.1)
    if t > th:
        sc, a2 = slam(t, th); place(c, stamp_c('HYPE PAID?', GRN, 80, 5, 31), 540, 1250, sc, 0, a2)
    tq = at(i, 'Or did', -0.2)
    if t > tq:
        place(c, text_img('?', 'anton', 260, RED), 880, 1300, pp(t, tq) * (1.0 + 0.06 * math.sin(t * 9)), 8 * math.sin(t * 3))
    src(c, t, 'NSE via INDmoney · Chittorgarh (BSE open ₹280)', T0 + 1.0, 1480)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    tw = at(i, 'strange', -0.3)
    words_line(c, t, [("THE", INK, tw), ("STRANGE", RED, tw + 0.15), ("PART", INK, tw + 0.3)], 'anton', 120, 300, key='sp')
    ts = at(i, 'nobody', -0.4)
    dy, a = drop(t, ts, 360)
    if a > 0:
        hp = round(prog(t, ts + 0.6, 0.5) * 20) / 20
        place(c, clipping(hp, 'MAHANADI', 'THE UNLOVED IPO', 'MAHANADI COALFIELDS · ₹8,981 CR'), 540, 640 + dy, 0.9, 3, a)
    tb = at(i, 'holding', -0.2)
    if t > tb:
        p = prog(t, tb, 0.32); jx, jy, jr = jit('t4', t, 1.5, 0.4)
        place(c, qtag('HOLDING UP BETTER?', PURP), 540 + jx, 1000 + jy, 0.55 + 0.45 * eback(p), -3 + jr, clamp(p * 3))
    if t > ts + 0.6:
        place(c, text_img('?', 'anton', 240, RED), 540, 1260, 1.0 + 0.06 * math.sin(t * 9), 6 * math.sin(t * 3))


def s5(c, t):
    i = 4; T0 = STARTS[i]
    words_line(c, t, [("MAHANADI", PURP, T0 + 0.05), ("COAL", INK, T0 + 0.25)], 'anton', 104, 260, key='mc')
    if t > T0 + 0.3:
        q = eo(prog(t, T0 + 0.3, 0.6))
        coal_cart(c, 540, 470, 0.8 * q + 0.01, t)
    tn = at(i, 'nearly nine', -0.2)
    if t > tn:
        place_text(c, '₹8,981 Cr · 100% offer for sale by Coal India', 'osw5', 38, INK, 540, 690, t, 'ms', tn, 'slide')
    to = at(i, 'one point five', -0.2)
    if t > to:
        sc, a2 = slam(t, to); place(c, stamp_c('TOTAL 1.52x', PURP, 76, -4, 51), 540, 800, sc, 0, a2)
    sub_bars(c, t, [('INSTITUTIONS', 4.95, BLUE), ('RICH (NII)', 0.66, GRN), ('RETAIL', 0.48, RED)], 1370, 230, 310, 5.5, 400,
             [to + 0.4, to + 0.8, at(i, 'Retail', -0.2)])
    tr = at(i, 'less than half', 0.0)
    if t > tr:
        marker_ellipse(c, 850, 1370 - 400 / 5.5 - 46, 120, 60, prog(t, tr, 0.45), RED, 8, seed=5)
    src(c, t, 'Final day 23 Nov 2026: Chittorgarh (Trendlyne 1.5x)', T0 + 1.0, 1530)


def s6(c, t):
    i = 5; T0 = STARTS[i]
    dy, a = drop(t, T0 + 0.05, 300)
    if a > 0:
        hp = round(prog(t, T0 + 0.6, 0.5) * 20) / 20
        place(c, clipping(hp, 'LISTING DAY', 'THE MARKET PAGE', 'MAHANADI COALFIELDS · NSE · FRI 27 NOV 2026'), 540, 380 + dy, 0.82, 2, a)
    score_line(c, t, T0 + 0.4, 680, 'ISSUE PRICE', 'final price', MC_ISSUE, None, GREY, 0)
    score_line(c, t, at(i, 'listed', -0.2), 860, 'LISTING OPEN', 'NSE, 27 Nov 2026', MC_OPEN, '-1.5%', ORG, MC_ISSUE)
    score_line(c, t, at(i, 'closed day', -0.2), 1040, 'DAY-1 CLOSE', 'NSE, 27 Nov 2026', MC_CLOSE, '-2.6%', RED, MC_OPEN)
    tb = at(i, 'below', -0.1)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('BELOW ISSUE', RED, 80, -5, 41), 540, 1250, sc, 0, a2)
    src(c, t, 'NSE via INDmoney · Chittorgarh (BSE open ₹133.15)', T0 + 1.0, 1480)


def s7(c, t):
    i = 6; T0 = STARTS[i]
    place(c, text_img('SCOREBOARD · vs ISSUE PRICE', 'osw', 54, YEL, 2), 540, 250, pp(t, T0 + 0.05))
    score_line(c, t, at(i, 'Mahanadi', -0.3), 410, 'MAHANADI', 'issue ₹136 · NSE close 1 Dec', MC_NOW, '-1.6%', PURP, MC_ISSUE)
    score_line(c, t, at(i, 'Crystal', -0.3), 590, 'CRYSTAL CROP', 'issue ₹272 · NSE close 1 Dec', CC_NOW, '-7.4%', RED, CC_ISSUE)
    pct_chart(c, t, T0 + 0.6, 70, 730, 940, 720)
    src(c, t, 'NSE daily closes via INDmoney, 26 Nov - 1 Dec 2026', T0 + 1.0, 1520, (190, 184, 172))


def s8(c, t):
    i = 7; T0 = STARTS[i]
    tl = at(i, 'Next up', -0.3)
    SS.myth_fact(c, t, T0 + 0.05, ['17x', 'subscription', '= safe listing'], ['subscription', '= demand,', 'not the price'], y0=230, y1=1150)
    if t > tl:
        q = pp(t, tl, 0.35, 1.3)
        jx, jy, jr = jit('fl', t, 1.2, 0.2)
        place(c, score_row('FOODLINK F&B', 'closed 30 Nov · band ₹181-191 · NSE + BSE', NAVY), 540 + jx, 1290 + jy, q, -0.6 + jr)
        if q > 0.6:
            hi = text_img('LISTS THU 3 DEC', 'anton', 46, YEL); c.alpha_composite(hi, (int(985 - hi.size[0] + jx), int(1250 + jy)))
    tt = at(i, 'three point one', -0.2)
    if t > tt:
        sc, a2 = slam(t, tt); place(c, stamp_c('3.10x', NAVY, 84, 6, 61), 540, 1440, sc, 0, a2)
        place_text(c, 'retail 7.31x · NII 2.98x · QIB 1.77x', 'type', 28, INK, 540, 1565, t, 'fq', tt + 0.3, 'fade', track=1)
    src(c, t, 'Foodlink: Chittorgarh, 30 Nov 2026, 5:54 PM (tentative listing date)', T0 + 1.0, 1640)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 860), 540, 600, q, -0.4)
    if q > 0.6:
        place(c, text_img('IPO LISTING REPORT · 2 DEC 2026', 'anton', 52, INK), 540, 230)
        d = ImageDraw.Draw(c); d.line((90, 272, 990, 272), fill=INK, width=4)
        rows = [('Crystal Crop subscribed', '17.68x', GRN), ('Crystal: open / day-1 close', '+2.2% / +2.2%', GRN),
                ('Crystal 1 Dec vs ₹272', '-7.4%', RED), ('Mahanadi subscribed', '1.52x', PURP),
                ('Mahanadi: open / day-1 close', '-1.5% / -2.6%', RED), ('Mahanadi 1 Dec vs ₹136', '-1.6%', RED),
                ('Foodlink: 3.10x, lists', 'THU 3 DEC', NAVY), ('Subscription =', 'demand, not price', INK)]
        for k, (a_, b_, col) in enumerate(rows):
            tk = T0 + 0.3 + 0.08 * k
            if t < tk: continue
            y = 300 + k * 78
            c.alpha_composite(text_img(a_, 'osw5', 38, INK), (100, y))
            v = text_img(b_, 'anton', 44, col); c.alpha_composite(v, (980 - v.size[0], y - 2))
        SS.save_pulse(c, t, T0 + 1.2, 540, 1080, 'SAVE THIS')
    SS.send_frame(c, t, at(i, 'Send this', -0.3), 'your IPO-chasing friend', y=1300)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1530, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Data: Chittorgarh, Trendlyne, NSE via INDmoney (1 Dec 2026)',
                            'Not a recommendation to apply for any IPO. No GMP. I may hold stocks named.',
                            'Not a buy/sell call. Education only, not investment advice.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1680 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = {6}


def slam_times():
    return [at(0, 'seven point', -0.1), at(1, 'seventeen point', -0.2), at(2, 'Hype', -0.1), at(4, 'one point five', -0.2), at(5, 'below', -0.1), at(7, 'three point one', -0.2)] + [STARTS[k] + 0.05 for k in range(1, 8)]

def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('IPO LISTING REPORT', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    ImageDraw.Draw(c).line((60, 118, W - 60, 118), fill=col, width=2)
    ImageDraw.Draw(c).line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=RED if not dark else YEL, width=8)


def transition(c, t):
    cols = [(RED, INK), (YEL, INK), (INK, RED), (TEAL, YEL), (YEL, RED), (INK, YEL), (RED, YEL), (YEL, INK)]
    for bi, b in enumerate(B):
        d = 0.62
        if abs(t - b) > d / 2 + 0.12: continue
        for layer, delay in ((0, -0.07), (1, 0.0)):
            p = (t - (b - d / 2) - delay) / d
            if p <= 0 or p >= 1: continue
            p = eio(p); SWd, skew = 2050, 320
            xl = (W + 60) + p * (-(SWd + skew) - (W + 60) - 40)
            r = random.Random(bi * 10 + layer + 777)
            left = [(xl + r.uniform(-14, 14) - skew * (y / H), y) for y in range(0, H + 1, 40)]
            right = [(xl + SWd + r.uniform(-14, 14) - skew * (y / H), y) for y in range(H, -1, -40)]
            if layer == 0: left = [(x - 70, y) for x, y in left]; right = [(x + 70, y) for x, y in right]
            poly_fill(c, left + right, cols[bi % len(cols)][layer], 255, S=1)


def scene_at(t):
    k = 0
    for i, s in enumerate(STARTS):
        if t >= s: k = i
    return k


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
    header(c, dark, t if not loop else 0); transition(c, t)
    arr = np.asarray(c.convert('RGB')).astype(np.float32)
    g = grain_frames()[int(t * FPS) % 6]
    fl = 1 + 0.012 * math.sin(t * 37) * math.sin(t * 13)
    return np.clip(arr * fl + g[..., None], 0, 255).astype(np.uint8)
