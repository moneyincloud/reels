"""IPO listing report 30 Dec 2026: Carlsberg India, Svatantra Microfin, Sillverton Industries, Hotel Polo Towers scoreboard. PCJ paper collage (male VO)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, typed, drop, warn_icon, receipt
from fridge import follow_btn
import saveshare as SS
import defence as DF

SH = ROOT + _os.environ.get('LDIR', 'ipo1230') + '/'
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
    if t <= t0: return
    parts = txt.split(' · ')
    if len(parts) > 1 and text_img(txt, 'type', 24, col, 1).size[0] > 980:
        k = len(parts) // 2
        place_text(c, ' · '.join(parts[:k]), 'type', 24, col, 540, y, t, None, t0, 'fade', track=1)
        place_text(c, ' · '.join(parts[k:]), 'type', 24, col, 540, y + 34, t, None, t0, 'fade', track=1)
    else:
        place_text(c, txt, 'type', 24, col, 540, y, t, None, t0, 'fade', track=1)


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
        place(c, text_img(f'{vv:.2f}x', 'anton', 58, INK), x, ly)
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


# ---------------- 9 Dec 2026 icons ----------------
def tyre(c, cx, cy, s, t):
    d = ImageDraw.Draw(c); a0 = t * 2.4
    R = 150 * s
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(38, 36, 34), outline=INK, width=max(2, int(6 * s)))
    for k in range(20):
        a = a0 + k * math.pi / 10
        x0, y0 = cx + math.cos(a) * R * 0.86, cy + math.sin(a) * R * 0.86
        x1, y1 = cx + math.cos(a + 0.12) * R * 0.98, cy + math.sin(a + 0.12) * R * 0.98
        d.line((x0, y0, x1, y1), fill=(90, 86, 80), width=max(2, int(8 * s)))
    r2 = R * 0.55
    d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=(200, 196, 188), outline=INK, width=max(2, int(5 * s)))
    for k in range(5):
        a = a0 + k * 2 * math.pi / 5
        d.line((cx, cy, cx + math.cos(a) * r2 * 0.9, cy + math.sin(a) * r2 * 0.9), fill=INK, width=max(2, int(8 * s)))
    d.ellipse((cx - 22 * s, cy - 22 * s, cx + 22 * s, cy + 22 * s), fill=RED, outline=INK, width=3)


def tube_icon(c, cx, cy, s, t):
    """cream tube + squeeze blob"""
    d = ImageDraw.Draw(c); wob = math.sin(t * 4) * 4 * s
    d.polygon([(cx - 70 * s, cy - 150 * s), (cx + 70 * s, cy - 150 * s), (cx + 50 * s, cy + 110 * s), (cx - 50 * s, cy + 110 * s)],
              fill=(250, 248, 240), outline=INK)
    d.line((cx - 70 * s, cy - 150 * s, cx + 70 * s, cy - 150 * s), fill=INK, width=max(2, int(10 * s)))
    d.rectangle((cx - 60 * s, cy - 60 * s, cx + 55 * s, cy + 10 * s), fill=TEAL)
    d.rectangle((cx - 26 * s, cy + 110 * s, cx + 26 * s, cy + 160 * s), fill=INK)
    bl = 20 * s + 10 * s * (0.5 + 0.5 * math.sin(t * 3))
    d.ellipse((cx - bl, cy + 170 * s + wob, cx + bl, cy + 170 * s + 1.6 * bl + wob), fill=(245, 245, 250), outline=INK, width=3)
    lb = text_img('CREAM', 'anton', int(36 * s) + 1, CREAM); c.alpha_composite(lb, (int(cx - lb.size[0] / 2), int(cy - 50 * s)))


def transformer_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.rectangle((cx - 120 * s, cy - 90 * s, cx + 120 * s, cy + 110 * s), fill=(110, 120, 130), outline=INK, width=max(2, int(6 * s)))
    for k in range(7):
        x = cx - 105 * s + k * 35 * s
        d.rectangle((x, cy - 70 * s, x + 14 * s, cy + 90 * s), fill=(150, 160, 170), outline=INK)
    for k, x in enumerate((-70, 0, 70)):
        xx = cx + x * s
        d.rectangle((xx - 14 * s, cy - 170 * s, xx + 14 * s, cy - 90 * s), fill=(230, 226, 214), outline=INK, width=3)
        for j in range(4): d.line((xx - 22 * s, cy - 160 * s + j * 18 * s, xx + 22 * s, cy - 160 * s + j * 18 * s), fill=INK, width=3)
    # spark
    if int(t * 6) % 3 == 0:
        d.polygon([(cx + 150 * s, cy - 180 * s), (cx + 120 * s, cy - 120 * s), (cx + 150 * s, cy - 125 * s), (cx + 125 * s, cy - 60 * s), (cx + 185 * s, cy - 140 * s), (cx + 152 * s, cy - 135 * s)], fill=YEL, outline=INK)
    # rail track
    d.line((cx - 260 * s, cy + 150 * s, cx + 260 * s, cy + 150 * s), fill=INK, width=max(2, int(8 * s)))
    for k in range(-6, 7):
        x = cx + k * 40 * s - (t * 60 * s) % (40 * s)
        d.line((x, cy + 140 * s, x, cy + 165 * s), fill=(120, 90, 60), width=max(2, int(8 * s)))


def hotel_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.rectangle((cx - 110 * s, cy - 160 * s, cx + 110 * s, cy + 130 * s), fill=NAVY, outline=INK, width=max(2, int(6 * s)))
    for r_ in range(5):
        for k in range(4):
            x = cx - 85 * s + k * 48 * s; y = cy - 140 * s + r_ * 48 * s
            lit = (int(t * 2 + r_ * 3 + k * 7) % 5) != 0
            d.rectangle((x, y, x + 26 * s, y + 30 * s), fill=YEL if lit else (60, 70, 100))
    d.rectangle((cx - 30 * s, cy + 70 * s, cx + 30 * s, cy + 130 * s), fill=(240, 236, 226), outline=INK, width=3)
    sg = text_img('HOTEL', 'anton', int(34 * s) + 1, INK)
    d.rectangle((cx - sg.size[0] / 2 - 12, cy - 210 * s, cx + sg.size[0] / 2 + 12, cy - 165 * s), fill=CREAM, outline=INK, width=3)
    c.alpha_composite(sg, (int(cx - sg.size[0] / 2), int(cy - 210 * s)))
    # phone with booking tick
    px, py = cx + 190 * s, cy + 20 * s + math.sin(t * 3) * 6 * s
    d.rounded_rectangle((px - 50 * s, py - 90 * s, px + 50 * s, py + 90 * s), int(14 * s), fill=INK)
    d.rectangle((px - 40 * s, py - 70 * s, px + 40 * s, py + 65 * s), fill=(250, 248, 240))
    d.line((px - 20 * s, py, px - 4 * s, py + 18 * s, px + 24 * s, py - 22 * s), fill=GRN, width=max(2, int(9 * s)))




def diaper_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c); bob = math.sin(t * 3) * 5 * s
    P = [(-130, -90), (130, -90), (110, 0), (60, 110), (-60, 110), (-110, 0)]
    P = [(cx + x * s, cy + y * s + bob) for x, y in P]
    d.polygon(P, fill=(250, 250, 255), outline=INK); d.line(P + [P[0]], fill=INK, width=max(2, int(8 * s)))
    for sx in (-1, 1):
        x0 = cx + sx * 115 * s
        d.rounded_rectangle((min(x0, x0 + sx * 50 * s), cy - 88 * s + bob, max(x0, x0 + sx * 50 * s), cy - 50 * s + bob), int(8 * s), fill=(120, 180, 240), outline=INK, width=4)
    d.arc((cx - 60 * s, cy - 70 * s + bob, cx + 60 * s, cy + 10 * s + bob), 20, 160, fill=(120, 180, 240), width=max(2, int(8 * s)))
    for k in range(4):
        a = t * 1.5 + k * 1.6
        x, y = cx + math.cos(a) * 170 * s, cy - 120 * s + math.sin(a * 1.3) * 30 * s - k * 10 * s
        d.ellipse((x - 14 * s, y - 14 * s, x + 14 * s, y + 14 * s), outline=(120, 180, 240), width=max(2, int(4 * s)))



# ---------------- 30 Dec 2026 data ----------------
# NSE daily OHLC via INDmoney (retrieved 30 Dec 2026 06:42 IST). Listing opens cross-checked:
# Carlsberg: Groww (24 Dec) NSE ₹509; Svatantra: Groww (23 Dec) NSE ₹112; Sillverton: 5paisa (23 Dec) NSE ₹71;
# Hotel Polo Towers: Groww + 5paisa (24 Dec) NSE ₹240.
DATA = {
    'CARL': dict(issue=425, open=509.0, close=503.80, now=505.0, sub=64.75, qib=178.00),
    'SVAT': dict(issue=110, open=112.0, close=112.45, now=108.01, sub=2.31, qib=5.06),
    'SILL': dict(issue=72, open=71.0, close=73.39, now=68.71, sub=7.48, qib=3.23),
    'POLO': dict(issue=268, open=240.0, close=242.0, now=229.60, sub=1.09, qib=2.14),
}

def pct(a, b): return f'{(a / b - 1) * 100:+.1f}%'


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


@functools.lru_cache(None)
def rank_tag(n, name, col):
    w, h = 900, 130
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246), outline=INK, width=5)
    d.ellipse((18, 12, 124, 118), fill=col, outline=INK, width=5)
    a = text_img(n, 'anton', 72 if len(n) < 2 else 52, CREAM); im.alpha_composite(a, (71 - a.size[0] // 2, 65 - a.size[1] // 2))
    b = text_img(name, 'anton', 64 if len(name) < 18 else 52, INK); im.alpha_composite(b, (150, 65 - b.size[1] // 2))
    return cutout(im, border=8, shadow=0.4)


def side_facts(c, t, x, y0, rows):
    for k, (txt, t0, big) in enumerate(rows):
        if t > t0:
            place(c, text_img(txt, 'osw5' if big else 'type', 36 if big else 28, INK if big else GREY, 0 if big else 1), x, y0 + k * 52, pp(t, t0))



def bank_icon(c, cx, cy, s, t):
    d = ImageDraw.Draw(c)
    d.polygon([(cx - 170 * s, cy - 70 * s), (cx, cy - 170 * s), (cx + 170 * s, cy - 70 * s)], fill=(214, 206, 190), outline=INK)
    d.line([(cx - 170 * s, cy - 70 * s), (cx, cy - 170 * s), (cx + 170 * s, cy - 70 * s), (cx - 170 * s, cy - 70 * s)], fill=INK, width=max(2, int(6 * s)))
    for k in range(4):
        x = cx - 120 * s + k * 80 * s
        d.rectangle((x - 18 * s, cy - 55 * s, x + 18 * s, cy + 90 * s), fill=(240, 236, 226), outline=INK, width=max(2, int(4 * s)))
    d.rectangle((cx - 185 * s, cy + 90 * s, cx + 185 * s, cy + 125 * s), fill=(214, 206, 190), outline=INK, width=max(2, int(5 * s)))
    rs = text_img('₹', 'anton', max(8, int(60 * s)), RED); c.alpha_composite(rs, (int(cx - rs.size[0] / 2), int(cy - 125 * s)))
    # coin stack growing
    n = 3 + int((t * 2) % 4)
    for k in range(n):
        y = cy + 110 * s - k * 22 * s
        d.ellipse((cx + 200 * s, y - 14 * s, cx + 290 * s, y + 14 * s), fill=GOLD, outline=INK, width=max(2, int(3 * s)))


def paper_icon(c, cx, cy, s, t):
    """paper roll + packaging box + water bottle (drawn, generic)"""
    d = ImageDraw.Draw(c); bob = math.sin(t * 3) * 5 * s
    # box
    d.polygon([(cx - 150 * s, cy - 20 * s), (cx + 30 * s, cy - 20 * s), (cx + 30 * s, cy + 140 * s), (cx - 150 * s, cy + 140 * s)], fill=(196, 150, 96), outline=INK)
    d.line([(cx - 150 * s, cy - 20 * s), (cx + 30 * s, cy - 20 * s), (cx + 30 * s, cy + 140 * s), (cx - 150 * s, cy + 140 * s), (cx - 150 * s, cy - 20 * s)], fill=INK, width=max(2, int(6 * s)))
    d.polygon([(cx - 150 * s, cy - 20 * s), (cx - 110 * s, cy - 70 * s), (cx + 70 * s, cy - 70 * s), (cx + 30 * s, cy - 20 * s)], fill=(214, 172, 116), outline=INK)
    d.polygon([(cx + 30 * s, cy - 20 * s), (cx + 70 * s, cy - 70 * s), (cx + 70 * s, cy + 90 * s), (cx + 30 * s, cy + 140 * s)], fill=(170, 126, 80), outline=INK)
    d.rectangle((cx - 80 * s, cy - 20 * s, cx - 40 * s, cy + 40 * s), fill=(240, 226, 196))
    # paper roll unrolling
    rx, ry = cx - 60 * s, cy - 170 * s + bob
    d.ellipse((rx - 70 * s, ry - 50 * s, rx + 70 * s, ry + 50 * s), fill=(250, 248, 240), outline=INK, width=max(2, int(5 * s)))
    d.ellipse((rx - 22 * s, ry - 16 * s, rx + 22 * s, ry + 16 * s), fill=(160, 150, 136), outline=INK, width=3)
    L = (60 + 40 * (0.5 + 0.5 * math.sin(t * 2))) * s
    d.polygon([(rx + 50 * s, ry + 35 * s), (rx + 50 * s + L * 1.6, ry + 35 * s), (rx + 50 * s + L * 1.6, ry + 60 * s), (rx + 40 * s, ry + 60 * s)], fill=(250, 248, 240), outline=INK)
    # water bottle
    bx, by = cx + 160 * s, cy + 20 * s - bob
    d.rounded_rectangle((bx - 40 * s, by - 90 * s, bx + 40 * s, by + 120 * s), int(18 * s), fill=(170, 215, 245), outline=INK, width=max(2, int(5 * s)))
    d.rectangle((bx - 18 * s, by - 130 * s, bx + 18 * s, by - 90 * s), fill=(170, 215, 245), outline=INK, width=3)
    d.rectangle((bx - 22 * s, by - 150 * s, bx + 22 * s, by - 128 * s), fill=BLUE, outline=INK, width=3)
    d.rectangle((bx - 40 * s, by - 10 * s, bx + 40 * s, by + 40 * s), fill=CREAM)
    wl = by + 60 * s + math.sin(t * 5) * 6 * s
    d.line((bx - 34 * s, wl, bx + 34 * s, wl), fill=BLUE, width=max(2, int(4 * s)))


def beer_icon(c, cx, cy, s, t):
    """generic beer mug with foam + rising bubbles (no brand marks)"""
    d = ImageDraw.Draw(c)
    x0, x1, y0, y1 = cx - 110 * s, cx + 90 * s, cy - 120 * s, cy + 160 * s
    d.rounded_rectangle((x1 - 20 * s, cy - 60 * s, x1 + 80 * s, cy + 90 * s), int(40 * s), outline=INK, width=max(3, int(18 * s)))
    d.rounded_rectangle((x0, y0, x1, y1), int(20 * s), fill=(236, 172, 40), outline=INK, width=max(2, int(7 * s)))
    for k in range(3):
        x = x0 + 45 * s + k * 55 * s
        d.line((x, y0 + 30 * s, x, y1 - 30 * s), fill=(250, 214, 110), width=max(2, int(10 * s)))
    r = random.Random(5)
    for k in range(9):
        ph = (t * 0.7 + r.random()) % 1.0
        bx = x0 + r.uniform(25, 175) * s; byy = y1 - 20 * s - ph * (y1 - y0 - 40 * s)
        rr = r.uniform(5, 10) * s
        d.ellipse((bx - rr, byy - rr, bx + rr, byy + rr), outline=(255, 240, 200), width=max(1, int(3 * s)))
    for k in range(6):
        fx = x0 + k * 40 * s; fr = (34 + 6 * math.sin(t * 3 + k)) * s
        d.ellipse((fx - fr * 0.4, y0 - fr * 1.1, fx + fr * 1.2, y0 + fr * 0.6), fill=(254, 252, 246), outline=INK, width=max(2, int(4 * s)))


# ---------------- scenes ----------------
def s1(c, t):
    i = 0; D = DATA['SILL']
    tb = 0.05
    sc, a2 = slam(t, tb); place(c, stamp_c('BOOKED 7.48x', BLUE, 96, -4, 11), 540, 300, sc, 0, a2)
    jx, jy, jr = jit('bigw', t, 1.5, 0.3)
    v1 = roll_number(t, 0.0, 1.2, 0.0, -4.6)
    place(c, text_img(f'{v1:+.1f}%', 'anton', 240, RED), 540 + jx, 560 + jy, 1.0 + 0.04 * math.sin(t * 5), -3 + jr)
    place(c, text_img('SILLVERTON · issue ₹72, now ₹68.71 (29 Dec)', 'osw5', 40, INK), 540, 740, pp(t, 0.5))
    tv = at(i, 'wrong', -0.25)
    if t > tv:
        sc, a2 = slam(t, tv); place(c, stamp_c('WRONG IPO NUMBER?', RED, 76, -5, 12), 540, 960, sc, 0, a2)
        place(c, text_img('?', 'anton', 220, RED), 860, 1230, 1.0 + 0.06 * math.sin(t * 9), 6 * math.sin(t * 3))
        place(c, qtag('4 IPOs', INK), 360, 1230, pp(t, tv + 0.2, 0.35, 1.3) * 0.7, -4)
    src(c, t, 'NSE prices via INDmoney (29 Dec 2026 close) · subscription: 5paisa (18 Dec 2026)', 1.2, 1480)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    dy, a = drop(t, T0 + 0.05, 300)
    if a > 0:
        hp = round(prog(t, T0 + 0.6, 0.5) * 20) / 20
        place(c, clipping(hp, 'SCOREBOARD', 'IPO LISTING REPORT', 'MAINBOARD LISTINGS · 23-24 DEC 2026 · NSE'), 540, 390 + dy, 0.82, -2, a)
    tc = at(i, 'issue price', -0.1)
    for k, (lab, col) in enumerate((('ISSUE', GREY), ('LISTING DAY', YEL), ('29 DEC', GRN))):
        tk = tc + 0.35 * k
        if t > tk:
            place(c, qtag(lab, INK if k != 1 else RED), 200 + k * 340 if k != 1 else 530, 680, pp(t, tk, 0.35, 1.3) * 0.62, (-3, 2, -2)[k])
            if k < 2: place(c, text_img('>', 'anton', 80, INK), 360 + k * 340, 680, pp(t, tk + 0.15))
    tn = at(i, 'Number four', -0.2)
    if t > tn:
        jx, jy, jr = jit('r4', t, 1.0, 0.2)
        place(c, rank_tag('4', 'HOTEL POLO TOWERS', RED), 540 + jx, 860 + jy, pp(t, tn, 0.35, 1.3), -1.5 + jr)
    td = at(i, 'Northeast', -0.2)
    if t > td:
        q = eo(prog(t, td, 0.5)); hotel_icon(c, 270, 1220, 0.95 * q + 0.01, t)
        side_facts(c, t, 760, 1060, [('hotels + resorts', td + 0.1, True), ('Northeast, East, North India', td + 0.35, False),
                                     ('8 hotels, 459 rooms (Sep 2026)', td + 0.6, False), ('₹418 Cr IPO', td + 0.85, False),
                                     ('listed 24 Dec 2026', td + 1.1, False)])
    src(c, t, 'Business + size: Groww (24 Dec 2026, from the RHP)', T0 + 1.0, 1560)


def s3(c, t):
    i = 2; T0 = STARTS[i]; D = DATA['POLO']
    words_line(c, t, [("HOTEL", RED, T0 + 0.05), ("POLO", RED, T0 + 0.2), ("SCORE", INK, T0 + 0.35)], 'anton', 104, 260, key='po')
    sc, a2 = slam(t, T0 + 0.5); place(c, stamp_c('BOOKED 1.09x · RETAIL 0.35x', BLUE, 54, -4, 31), 540, 400, sc, 0, a2)
    score_line(c, t, at(i, 'Issue price', -0.1), 560, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'opened', -0.2), 740, 'NSE OPEN', 'listing day, 24 Dec 2026', D['open'], pct(D['open'], D['issue']), RED, D['issue'])
    score_line(c, t, at(i, 'ten percent', 0.5), 920, 'DAY-1 CLOSE', 'NSE, 24 Dec 2026', D['close'], pct(D['close'], D['issue']), ORG, D['open'])
    score_line(c, t, at(i, 'Now', -0.2), 1100, 'NOW (29 DEC)', 'NSE close, 29 Dec 2026', D['now'], pct(D['now'], D['issue']), RED, D['close'])
    td = at(i, 'Down fourteen', -0.1)
    if t > td:
        sc, a2 = slam(t, td); place(c, stamp_c('-14.3% vs ISSUE', RED, 96, -6, 33), 540, 1340, sc, 0, a2)
    src(c, t, 'Booked 1.09x (QIB 2.14x, NII 1.48x, retail 0.35x): 5paisa (24 Dec 2026) · prices: NSE via INDmoney', T0 + 1.0, 1560)


def s4(c, t):
    i = 3; T0 = STARTS[i]; D = DATA['SILL']
    words_line(c, t, [("BUT", INK, T0 + 0.05), ("WAIT", RED, T0 + 0.25)], 'anton', 110, 250, key='bw')
    tn = at(i, 'Number three', -0.2)
    if t > tn:
        jx, jy, jr = jit('r3', t, 1.0, 0.2)
        place(c, rank_tag('3', 'SILLVERTON INDUSTRIES', ORG), 540 + jx, 400 + jy, pp(t, tn, 0.35, 1.3), 1.2 + jr)
    tp = at(i, 'paper packaging', -0.2)
    if t > tp:
        q = eo(prog(t, tp, 0.6)); paper_icon(c, 270, 720, 0.85 * q + 0.01, t)
        side_facts(c, t, 760, 560, [('specialty paper', tp + 0.05, True), ('+ paper packaging', tp + 0.3, True), ('+ bottled water plant (UP)', tp + 0.6, False),
                                    ('₹425 Cr IPO', tp + 0.9, False), ('listed 23 Dec 2026', tp + 1.2, False)])
    tb = at(i, 'booked seven', -0.1)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('BOOKED 7.48x', BLUE, 72, -4, 41), 780, 960, sc, 0, a2)
    score_line(c, t, at(i, 'Issue seventy', -0.2), 1130, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'now sixty', -0.2), 1310, 'NOW (29 DEC)', 'open ₹71 (-1.4%) · day-1 close ₹73.39', D['now'], pct(D['now'], D['issue']), RED, D['issue'])
    ts = at(i, 'Still down', -0.1)
    if t > ts:
        sc, a2 = slam(t, ts); place(c, stamp_c('STILL DOWN', RED, 80, 4, 43), 540, 1480, sc, 0, a2)
    src(c, t, 'Booked 7.48x (QIB 3.23x, NII 16.18x, retail 6.09x) · business, size + open: 5paisa (23 Dec 2026)', T0 + 1.0, 1610)


def s5(c, t):
    i = 4; T0 = STARTS[i]; D = DATA['SVAT']
    jx, jy, jr = jit('r2', t, 1.0, 0.2)
    place(c, rank_tag('2', 'SVATANTRA MICROFIN', TEAL), 540 + jx, 260 + jy, pp(t, T0 + 0.05, 0.35, 1.3), -1.2 + jr)
    tl = at(i, 'microloan', -0.2)
    if t > tl:
        q = eo(prog(t, tl, 0.6)); bank_icon(c, 250, 580, 0.8 * q + 0.01, t)
        side_facts(c, t, 760, 450, [('microloans,', tl + 0.05, True), ('mainly to women', tl + 0.3, True), ('AUM ₹25,932.67 Cr (Sep 2026)', tl + 0.6, False),
                                    ('₹2,116.21 Cr IPO', tl + 0.9, False), ('listed 23 Dec 2026', tl + 1.2, False)])
    tb = at(i, 'Booked only', -0.1)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('BOOKED ONLY 2.31x', BLUE, 66, -4, 51), 540, 820, sc, 0, a2)
    score_line(c, t, at(i, 'Issue one', -0.2), 990, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'opened', -0.2), 1170, 'NSE OPEN', 'listing day, 23 Dec 2026', D['open'], pct(D['open'], D['issue']), GRN, D['issue'])
    score_line(c, t, at(i, 'now one', -0.2), 1350, 'NOW (29 DEC)', 'day-1 close ₹112.45 (+2.2%)', D['now'], pct(D['now'], D['issue']), RED, D['open'])
    tw = at(i, 'beat', -0.1)
    if t > tw:
        sc, a2 = slam(t, tw); place(c, stamp_c('BEAT THE 7.48x IPO', ORG, 58, 3, 53), 540, 1520, sc, 0, a2)
    src(c, t, 'Booked 2.31x (QIB 5.06x, NII 1.59x, retail 1.07x) · business, size + open: Groww (23 Dec 2026) · prices: NSE via INDmoney', T0 + 1.0, 1630)


def s6(c, t):
    i = 5; T0 = STARTS[i]; D = DATA['CARL']
    jx, jy, jr = jit('r1', t, 1.0, 0.2)
    place(c, rank_tag('1', 'CARLSBERG INDIA', GRN), 540 + jx, 260 + jy, pp(t, at(i, 'number one', -0.2), 0.35, 1.3), -1 + jr)
    tb = at(i, 'beer', -0.3)
    if t > tb:
        q = eo(prog(t, tb, 0.6)); beer_icon(c, 260, 600, 0.85 * q + 0.01, t)
        side_facts(c, t, 760, 450, [('beer maker', tb + 0.05, True), ('Carlsberg, Tuborg, 1664 Blanc', tb + 0.3, False), ('21.91% market share FY26', tb + 0.6, False),
                                    ('₹3,672.80 Cr IPO, 100% OFS', tb + 0.9, False), ('listed 24 Dec 2026', tb + 1.2, False)])
    tq = at(i, 'Issue four', -0.2)
    if t > tq:
        sc, a2 = slam(t, tq); place(c, stamp_c('BOOKED 64.75x', BLUE, 66, -4, 61), 540, 850, sc, 0, a2)
    score_line(c, t, at(i, 'Issue four', 0.2), 1020, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'opened', -0.2), 1200, 'NSE OPEN', 'listing day, 24 Dec 2026', D['open'], pct(D['open'], D['issue']), GRN, D['issue'])
    tn = at(i, 'nearly twenty', -0.1)
    if t > tn:
        sc, a2 = slam(t, tn); place(c, stamp_c('+19.8% AT THE OPEN', GRN, 76, 4, 63), 540, 1400, sc, 0, a2)
    src(c, t, 'Business, size, open + booked 64.75x: Groww (24 Dec 2026) · prices: NSE via INDmoney', T0 + 1.0, 1580)


def s7(c, t):
    i = 6; T0 = STARTS[i]; D = DATA['CARL']
    words_line(c, t, [("CARLSBERG", GRN, T0 + 0.05), ("SINCE", INK, T0 + 0.2)], 'anton', 100, 250, key='cs')
    place(c, sheet_cut(940, 600), 540, 700, pp(t, T0 + 0.1, 0.35, 1.2))
    vals = [D['issue'], D['open'], D['close'], 503.95, D['now']]
    labs = ['IPO', 'OPEN', '24 DEC', '28 DEC', '29 DEC']
    f = eo(prog(t, T0 + 0.3, max(0.5, at(i, 'up nineteen', 0.0) - T0 - 0.3)))
    hand_chart(c, t, 70, 400, 940, 600, vals, labs, 400, 530, f, GRN, (190, 235, 200))
    d = ImageDraw.Draw(c); y425 = 400 + 600 - 70 - (425 - 400) / 130 * (600 - 140)
    for xx in range(150, 990, 34): d.line((xx, y425, xx + 18, y425), fill=RED, width=3)
    place(c, text_img('issue ₹425', 'type', 26, RED, 1), 900, y425 - 24, pp(t, T0 + 0.5))
    tn = at(i, 'up nineteen', -0.1)
    if t > tn:
        sc, a2 = slam(t, tn); place(c, stamp_c('NOW ₹505 · +18.8%', GRN, 76, -4, 71), 540, 1100, sc, 0, a2)
    to = at(i, 'Only one', -0.1)
    if t > to:
        sc, a2 = slam(t, to); place(c, stamp_c('1 OF 4 ABOVE ISSUE', INK, 70, 3, 73), 540, 1270, sc, 0, a2)
    tw = at(i, 'which number', -0.2)
    if t > tw:
        place(c, qtag('WHICH NUMBER?', RED), 430, 1450, pp(t, tw, 0.35, 1.3) * 0.75, -3)
        place(c, text_img('?', 'anton', 200, RED), 900, 1450, 1.0 + 0.06 * math.sin(t * 9), 6 * math.sin(t * 3))
    src(c, t, 'NSE daily closes via INDmoney (29 Dec 2026)', T0 + 1.0, 1600)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    words_line(c, t, [("THE", INK, T0 + 0.05), ("ANSWER:", INK, T0 + 0.2), ("QIB", RED, at(i, 'QIB', -0.1))], 'anton', 110, 250, key='an')
    place(c, text_img('QIB = big institutions (funds, banks, insurers)', 'osw5', 34, INK), 540, 360, pp(t, at(i, 'Big institution', 0.2)))
    tc = at(i, 'One seventy', -0.4)
    q = pp(t, tc, 0.45, 1.2)
    if t > tc:
        place(c, SS._card(960, 520), 540, 720, q, 0.3)
    if t > tc and q > 0.6:
        hd = [('IPO', 100, 'l'), ('TOTAL', 600, 'r'), ('QIB', 790, 'r'), ('29 DEC', 985, 'r')]
        for txt, x, al in hd:
            im = text_img(txt, 'type', 26, GREY, 2); c.alpha_composite(im, (x if al == 'l' else x - im.size[0], 490))
        ImageDraw.Draw(c).line((90, 528, 990, 528), fill=INK, width=3)
        rows = [('Carlsberg', DATA['CARL']), ('Svatantra', DATA['SVAT']), ('Sillverton', DATA['SILL']), ('Hotel Polo', DATA['POLO'])]
        for k, (nm, D) in enumerate(rows):
            tk = tc + 0.25 + 0.45 * k
            if t < tk: continue
            y = 552 + k * 100
            c.alpha_composite(text_img(nm, 'osw5', 46, INK), (100, y))
            a_ = text_img(f"{D['sub']:.2f}x", 'osw5', 40, GREY); c.alpha_composite(a_, (600 - a_.size[0], y + 4))
            b_ = text_img(f"{D['qib']:.2f}x", 'anton', 52, RED); c.alpha_composite(b_, (790 - b_.size[0], y - 2))
            pc = pct(D['now'], D['issue']); v = text_img(pc, 'anton', 52, GRN if pc[0] == '+' else RED); c.alpha_composite(v, (985 - v.size[0], y - 2))
    ts = at(i, 'exact order', -0.2)
    if t > ts:
        sc, a2 = slam(t, ts); place(c, stamp_c('QIB ORDER = SCOREBOARD ORDER', GRN, 58, -3, 81), 540, 1100, sc, 0, a2)
        place(c, text_img('total booked did NOT match (Sillverton 7.48x, still down)', 'osw5', 32, INK), 540, 1230, pp(t, ts + 0.5))
    tw = at(i, 'Four IPOs', -0.1)
    if t > tw:
        sc, a2 = slam(t, tw); place(c, stamp_c('4 IPOs, ONE WEEK: NOT A RULE', RED, 60, 4, 85), 540, 1400, sc, 0, a2)
    src(c, t, 'Subscription: Groww, 5paisa (Dec 2026) · NSE prices via INDmoney (29 Dec 2026) · past data, not a prediction', T0 + 1.0, 1560)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 860), 540, 600, q, -0.4)
    if q > 0.6:
        place(c, text_img('IPO LISTING REPORT · 30 DEC 2026', 'anton', 52, INK), 540, 230)
        d = ImageDraw.Draw(c); d.line((90, 272, 990, 272), fill=INK, width=4)
        rows = [('Carlsberg: ₹425 > ₹509 > ₹505', '+18.8%', GRN), ('Svatantra: ₹110 > ₹112 > ₹108.01', '-1.8%', RED),
                ('Sillverton: ₹72 > ₹71 > ₹68.71', '-4.6%', RED), ('Hotel Polo: ₹268 > ₹240 > ₹229.60', '-14.3%', RED),
                ('QIB booked: 178x > 5x > 3x > 2x', 'same order', INK), ('Total booked 7.48x', 'still down', RED),
                ('4 IPOs, one week =', 'not a rule', INK)]
        for k, (a_, b_, col) in enumerate(rows):
            tk = T0 + 0.3 + 0.08 * k
            if t < tk: continue
            y = 310 + k * 84
            c.alpha_composite(text_img(a_, 'osw5', 36, INK), (100, y))
            v = text_img(b_, 'anton', 44, col); c.alpha_composite(v, (980 - v.size[0], y - 2))
        SS.save_pulse(c, t, T0 + 1.2, 540, 1080, 'SAVE THIS')
    SS.send_frame(c, t, at(i, 'Send this', -0.3), 'your total-subscription friend', y=1300)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1530, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Data: NSE via INDmoney (29 Dec 2026 close), Groww, 5paisa (23-24 Dec 2026)',
                            'Not a recommendation to apply for any IPO. No GMP. I may hold stocks named.',
                            'Not a buy/sell call. Education only, not investment advice.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1680 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = set()


def slam_times():
    return [0.05, at(0, 'wrong', -0.25), at(2, 'Down fourteen', -0.1), at(3, 'booked seven', -0.1), at(3, 'Still down', -0.1),
            at(4, 'Booked only', -0.1), at(4, 'beat', -0.1), at(5, 'Issue four', -0.2), at(5, 'nearly twenty', -0.1), at(6, 'up nineteen', -0.1),
            at(6, 'Only one', -0.1), at(7, 'exact order', -0.2), at(7, 'Four IPOs', -0.1)] + [STARTS[k] + 0.05 for k in range(1, 8)]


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
