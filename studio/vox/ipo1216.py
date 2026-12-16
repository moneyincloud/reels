"""IPO listing report 16 Dec 2026: Swara Baby, Travelstack, TMC Transformers, Encube Ethicals scoreboard. PCJ paper collage (female VO)"""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, typed, drop, warn_icon, receipt
from fridge import follow_btn
import saveshare as SS
import defence as DF

SH = ROOT + _os.environ.get('LDIR', 'ipo1216') + '/'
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


# ---------------- 16 Dec 2026 data ----------------
# NSE prices via INDmoney daily OHLC (retrieved 16 Dec 2026 06:57 IST); listing opens cross-checked:
# Swara: Groww/YourStory (9 Dec) NSE ₹112.10; Encube: Business Today/Chittorgarh (10 Dec) NSE ₹945;
# TMC + Travelstack: Business Today (11 Dec) NSE ₹700 / ₹173.90.
DATA = {
    'SWARA': dict(issue=111, open=112.10, close=107.27, now=91.51, sub=0.66),
    'TRAVEL': dict(issue=175, open=173.90, close=169.09, now=147.42, sub=0.95),
    'TMC': dict(issue=642, open=700.0, close=770.0, now=687.10, sub=3.50),
    'ENCUBE': dict(issue=657, open=945.0, close=996.75, now=958.70, sub=85.96),
}


def pct(a, b): return f'{(a / b - 1) * 100:+.1f}%'


def pp(t, t0, d=0.35, s=1.6): return eback(prog(t, t0, d), s)


@functools.lru_cache(None)
def rank_tag(n, name, col):
    w, h = 900, 130
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=(254, 252, 246), outline=INK, width=5)
    d.ellipse((18, 12, 124, 118), fill=col, outline=INK, width=5)
    a = text_img(n, 'anton', 72, CREAM); im.alpha_composite(a, (71 - a.size[0] // 2, 65 - a.size[1] // 2))
    b = text_img(name, 'anton', 64 if len(name) < 18 else 54, INK); im.alpha_composite(b, (150, 65 - b.size[1] // 2))
    return cutout(im, border=8, shadow=0.4)


def side_facts(c, t, x, y0, rows):
    for k, (txt, t0, big) in enumerate(rows):
        if t > t0:
            place(c, text_img(txt, 'osw5' if big else 'type', 36 if big else 28, INK if big else GREY, 0 if big else 1), x, y0 + k * 52, pp(t, t0))


# ---------------- scenes ----------------
def s1(c, t):
    i = 0
    words_line(c, t, [("2", GRN, 0.05), ("WINNERS", GRN, 0.15), ("2", RED, at(i, 'two losers', -0.1)), ("LOSERS", RED, at(i, 'losers', -0.05))], 'anton', 96, 270, key='h1')
    jx, jy, jr = jit('bigw', t, 1.5, 0.3)
    v1 = roll_number(t, 0.0, 1.2, 0, 45.9)
    place(c, text_img(f'+{v1:.1f}%', 'anton', 200, GRN), 540 + jx, 500 + jy, 1.0 + 0.04 * math.sin(t * 5), -3 + jr)
    place(c, text_img('ENCUBE ETHICALS · issue to 15 Dec', 'osw5', 36, INK), 540, 640, pp(t, 0.5))
    v2 = roll_number(t, 0.3, 1.2, 0, -17.6)
    place(c, text_img(f'{v2:.1f}%', 'anton', 200, RED), 540 - jx, 850 - jy, 1.0 + 0.04 * math.sin(t * 5 + 1), 3 - jr)
    place(c, text_img('SWARA BABY PRODUCTS · issue to 15 Dec', 'osw5', 36, INK), 540, 990, pp(t, 0.8))
    tc = at(i, 'Your clue', -0.1)
    if t > tc:
        p = prog(t, tc, 0.32); jx2, jy2, jr2 = jit('q1', t, 1.5, 0.4)
        place(c, qtag('THE CLUE?', INK), 420 + jx2, 1180 + jy2, 0.55 + 0.45 * eback(p), -4 + jr2, clamp(p * 3))
        place(c, text_img('?', 'anton', 220, RED), 840, 1220, 1.0 + 0.06 * math.sin(t * 9), 6 * math.sin(t * 3))
    tb = at(i, 'before listing', -0.1)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('PUBLIC BEFORE DAY 1', RED, 66, -5, 11), 540, 1400, sc, 0, a2)
    src(c, t, 'NSE closes 15 Dec 2026 via INDmoney · vs final IPO price', 1.2, 1560)


def s2(c, t):
    i = 1; T0 = STARTS[i]
    dy, a = drop(t, T0 + 0.05, 300)
    if a > 0:
        hp = round(prog(t, T0 + 0.6, 0.5) * 20) / 20
        place(c, clipping(hp, 'SCOREBOARD', 'IPO LISTING REPORT', 'MAINBOARD LISTINGS · 9-11 DEC 2026 · NSE'), 540, 390 + dy, 0.82, -2, a)
    tc = at(i, 'issue price', -0.1)
    for k, (lab, col) in enumerate((('ISSUE', GREY), ('LISTING DAY', YEL), ('15 DEC', GRN))):
        tk = tc + 0.35 * k
        if t > tk:
            place(c, qtag(lab, INK if k != 1 else RED), 200 + k * 340 if k != 1 else 530, 680, pp(t, tk, 0.35, 1.3) * 0.62, (-3, 2, -2)[k])
            if k < 2: place(c, text_img('>', 'anton', 80, INK), 360 + k * 340, 680, pp(t, tk + 0.15))
    tn = at(i, 'Number four', -0.2)
    if t > tn:
        jx, jy, jr = jit('r4', t, 1.0, 0.2)
        place(c, rank_tag('4', 'SWARA BABY PRODUCTS', RED), 540 + jx, 860 + jy, pp(t, tn, 0.35, 1.3), -1.5 + jr)
    td = at(i, 'diaper', -0.2)
    if t > td:
        q = eo(prog(t, td, 0.5)); diaper_icon(c, 300, 1180, 0.95 * q + 0.01, t)
        side_facts(c, t, 760, 1080, [('diapers · baby care', td + 0.1, True), ('4 plants, Madhya Pradesh', td + 0.4, False),
                                     ('listed 9 Dec 2026', td + 0.7, False), ('₹631.7 Cr IPO (cut from ₹800 Cr)', td + 1.0, False)])
    src(c, t, 'Business: RHP via Chittorgarh · issue size: YourStory (9 Dec 2026)', T0 + 1.0, 1560)


def s3(c, t):
    i = 2; T0 = STARTS[i]; D = DATA['SWARA']
    words_line(c, t, [("SWARA", RED, T0 + 0.05), ("BABY", INK, T0 + 0.2)], 'anton', 110, 260, key='sw')
    score_line(c, t, T0 + 0.3, 480, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'opened', -0.2), 660, 'NSE OPEN', 'listing day, 9 Dec 2026', D['open'], pct(D['open'], D['issue']), YEL, D['issue'])
    score_line(c, t, at(i, 'closed day', -0.2), 840, 'DAY-1 CLOSE', 'NSE, 9 Dec 2026', D['close'], pct(D['close'], D['issue']), ORG, D['open'])
    score_line(c, t, at(i, 'now', -0.2), 1020, 'NOW (15 DEC)', 'NSE close, 15 Dec 2026', D['now'], pct(D['now'], D['issue']), RED, D['close'])
    td = at(i, 'Down', -0.1)
    if t > td:
        sc, a2 = slam(t, td); place(c, stamp_c('-17.6% vs ISSUE', RED, 96, -6, 31), 540, 1280, sc, 0, a2)
    src(c, t, 'NSE prices via INDmoney · listing open: Groww (9 Dec 2026)', T0 + 1.0, 1560)


def s4(c, t):
    i = 3; T0 = STARTS[i]
    tw = at(i, 'But', 0.0)
    words_line(c, t, [("THE", INK, tw), ("CLUE", RED, tw + 0.15)], 'anton', 150, 300, key='bw')
    tm = at(i, 'not even', -0.2)
    if t > tm:
        fill_meter(c, t, tm, 540, 600, 860, 0.66, RED, 'SWARA IPO: SHARES BOOKED', 'box = 100% of shares on offer')
    tz = at(i, 'zero point', -0.2)
    if t > tz:
        sc, a2 = slam(t, tz); place(c, stamp_c('0.66x · NOT FULLY BOOKED', RED, 60, -4, 41), 540, 820, sc, 0, a2)
    sub_bars(c, t, [('INSTITUTIONS', 1.60, BLUE), ('RICH (NII)', 0.31, GRN), ('RETAIL', 0.28, ORG)], 1390, 230, 310, 1.8, 360,
             [tm + 0.9, tm + 1.2, tm + 1.5])
    src(c, t, 'Final day 4 Dec 2026, 7 PM: Groww · 0.66x also YourStory (9 Dec 2026)', T0 + 1.0, 1570)


def s5(c, t):
    i = 4; T0 = STARTS[i]; D = DATA['TRAVEL']
    jx, jy, jr = jit('r3', t, 1.0, 0.2)
    place(c, rank_tag('3', 'TRAVELSTACK TECH', PURP), 540 + jx, 260 + jy, pp(t, T0 + 0.05, 0.35, 1.3), -1.2 + jr)
    if t > T0 + 0.3:
        q = eo(prog(t, T0 + 0.3, 0.6)); hotel_icon(c, 260, 560, 0.8 * q + 0.01, t)
        side_facts(c, t, 760, 460, [('TravelPlus app', at(i, 'TravelPlus', 0.0), True), ('hotel stays for companies', at(i, 'hotel', 0.0), False),
                                    ('listed 11 Dec 2026', at(i, 'hotel', 0.4), False), ('₹662.65 Cr IPO', at(i, 'hotel', 0.8), False)])
    tz = at(i, 'zero point', -0.2)
    if t > tz:
        fill_meter(c, t, tz - 0.3, 540, 870, 860, 0.95, ORG, 'SHARES BOOKED: 0.95x', 'final day 8 Dec 2026')
    score_line(c, t, at(i, 'Issue one', -0.2), 1110, 'ISSUE PRICE', 'open ₹173.90 (-0.6%) on 11 Dec 2026', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'now', -0.2), 1290, 'NOW (15 DEC)', 'NSE close, 15 Dec 2026', D['now'], pct(D['now'], D['issue']), RED, D['issue'])
    td = at(i, 'Down', -0.1)
    if t > td:
        sc, a2 = slam(t, td); place(c, stamp_c('-15.8%', RED, 96, 6, 51), 800, 1500, sc, 0, a2)
    src(c, t, 'Subscription: IPO Guru (8 Dec 2026) · NSE prices via INDmoney · open: Business Today (11 Dec 2026)', T0 + 1.0, 1650)


def s6(c, t):
    i = 5; T0 = STARTS[i]; D = DATA['TMC']
    jx, jy, jr = jit('r2', t, 1.0, 0.2)
    place(c, rank_tag('2', 'TMC TRANSFORMERS', BLUE), 540 + jx, 260 + jy, pp(t, T0 + 0.05, 0.35, 1.3), 1.2 + jr)
    if t > T0 + 0.3:
        q = eo(prog(t, T0 + 0.3, 0.6)); transformer_icon(c, 250, 560, 0.75 * q + 0.01, t)
        side_facts(c, t, 760, 460, [('power transformers', T0 + 0.6, True), ('railways ~88% of order book', at(i, 'railways', 0.0), False),
                                    ('listed 11 Dec 2026', at(i, 'railways', 0.4), False), ('₹550 Cr IPO', at(i, 'railways', 0.8), False)])
    tb = at(i, 'three and', -0.2)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('BOOKED 3.50x', BLUE, 70, -4, 61), 540, 800, sc, 0, a2)
    tc = at(i, 'Day one', -0.2)
    if t > tc:
        place(c, sheet_cut(900, 520), 540, 1150, pp(t, tc, 0.35, 1.2))
        vals = [D['issue'], D['open'], D['close'], 756.5, D['now']]
        labs = ['IPO ₹642', 'OPEN', '11 DEC', '14 DEC', '15 DEC']
        f = eo(prog(t, tc + 0.3, at(i, 'Now up', 0.0) - tc - 0.3))
        hand_chart(c, t, 90, 890, 900, 520, vals, labs, 600, 800, f, BLUE, (190, 215, 245))
        d = ImageDraw.Draw(c); y642 = 890 + 520 - 70 - (642 - 600) / 200 * (520 - 140)
        for xx in range(170, 950, 34): d.line((xx, y642, xx + 18, y642), fill=GREY, width=3)
        if f > 0.5: place(c, text_img('+19.9% day-1 close ₹770', 'osw5', 32, GRN), 600, 950, pp(t, tc + 1.2))
    tn = at(i, 'Now up', -0.1)
    if t > tn:
        sc, a2 = slam(t, tn); place(c, stamp_c('NOW +7.0% (₹687.10)', GRN, 52, 3, 63), 540, 1520, sc, 0, a2)
    src(c, t, 'Subscription: Chittorgarh (8 Dec 2026) · NSE OHLC via INDmoney · open ₹700: Business Today (11 Dec 2026)', T0 + 1.0, 1650)


def s7(c, t):
    i = 6; T0 = STARTS[i]; D = DATA['ENCUBE']
    jx, jy, jr = jit('r1', t, 1.0, 0.2)
    place(c, rank_tag('1', 'ENCUBE ETHICALS', GRN), 540 + jx, 260 + jy, pp(t, T0 + 0.05, 0.35, 1.3), -1 + jr)
    if t > T0 + 0.3:
        q = eo(prog(t, T0 + 0.3, 0.6)); tube_icon(c, 240, 560, 0.75 * q + 0.01, t)
        side_facts(c, t, 740, 460, [('creams · gels · patches', at(i, 'Soframycin', -0.3), True), ('owns Soframycin brand', at(i, 'Soframycin', 0.2), False),
                                    ('listed 10 Dec 2026', at(i, 'Soframycin', 0.6), False), ('₹2,830 Cr IPO, 100% OFS', at(i, 'Soframycin', 1.0), False)])
    tb = at(i, 'eighty six', -0.2)
    if t > tb:
        sc, a2 = slam(t, tb); place(c, stamp_c('BOOKED 85.96x', GRN, 70, -4, 71), 540, 800, sc, 0, a2)
    ti = at(i, 'institutions', -0.2)
    if t > ti:
        place(c, score_row('INSTITUTIONS 237.95x', 'QIB, ex-anchor, final day 7 Dec 2026', BLUE), 540, 960, pp(t, ti, 0.35, 1.3), 0.6)
    score_line(c, t, at(i, 'Issue six', -0.2), 1140, 'ISSUE PRICE', 'final IPO price', D['issue'], None, GREY, 0)
    score_line(c, t, at(i, 'Issue six', 0.6), 1310, 'NSE OPEN', 'listing day, 10 Dec 2026', D['open'], pct(D['open'], D['issue']), YEL, D['issue'])
    tn = at(i, 'Now up', -0.2)
    if t > tn:
        score_line(c, t, tn, 1480, 'NOW (15 DEC)', 'NSE close, 15 Dec 2026', D['now'], pct(D['now'], D['issue']), GRN, D['open'])
    src(c, t, 'Subscription + open: Chittorgarh, Business Today (10 Dec 2026) · NSE prices via INDmoney', T0 + 1.0, 1640)


def s8(c, t):
    i = 7; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 600), 540, 560, q, -0.4)
    if q > 0.6:
        place(c, text_img('BOOKED  vs  15 DEC (vs issue)', 'anton', 50, INK), 540, 290)
        d = ImageDraw.Draw(c); d.line((90, 330, 990, 330), fill=INK, width=4)
        rows = [('Encube Ethicals', '85.96x', '+45.9%', GRN), ('TMC Transformers', '3.50x', '+7.0%', GRN),
                ('Travelstack Tech', '0.95x', '-15.8%', RED), ('Swara Baby Products', '0.66x', '-17.6%', RED)]
        tr = at(i, 'two fully', -0.3)
        for k, (a_, b_, c_, col) in enumerate(rows):
            tk = tr + (0 if k < 2 else at(i, "weren't", -0.3) - tr) + 0.15 * (k % 2)
            if t < tk: continue
            y = 380 + k * 100
            c.alpha_composite(text_img(a_, 'osw5', 40, INK), (100, y))
            v = text_img(b_, 'anton', 50, col); c.alpha_composite(v, (690 - v.size[0], y - 4))
            v2 = text_img(c_, 'anton', 50, col); c.alpha_composite(v2, (980 - v2.size[0], y - 4))
        if t > tr + 0.1:
            marker_ellipse(c, 540, 458, 480, 105, prog(t, tr + 0.1, 0.5), GRN, 7, seed=8)
    tw = at(i, 'One week', -0.1)
    if t > tw:
        sc, a2 = slam(t, tw); place(c, stamp_c('ONE WEEK, NOT A RULE', RED, 70, -5, 81), 540, 990, sc, 0, a2)
    tp = at(i, 'the pop', -0.2)
    if t > tp:
        q2 = pp(t, tp, 0.35, 1.3)
        place(c, score_row('LISTING-DAY OPEN BUYERS', 'NSE open to 15 Dec close: Encube +1.4% · TMC -1.8%', ORG), 540, 1180, q2, -0.5)
    src(c, t, 'Same sources as above · past data, not a prediction', T0 + 1.0, 1340)


def s9(c, t):
    i = 8; T0 = STARTS[i]
    q = pp(t, T0, 0.45, 1.2)
    place(c, SS._card(960, 860), 540, 600, q, -0.4)
    if q > 0.6:
        place(c, text_img('IPO LISTING REPORT · 16 DEC 2026', 'anton', 52, INK), 540, 230)
        d = ImageDraw.Draw(c); d.line((90, 272, 990, 272), fill=INK, width=4)
        rows = [('Encube: ₹657 to ₹958.70', '+45.9%', GRN), ('TMC: ₹642 to ₹687.10', '+7.0%', GRN),
                ('Travelstack: ₹175 to ₹147.42', '-15.8%', RED), ('Swara Baby: ₹111 to ₹91.51', '-17.6%', RED),
                ('Booked >1x this week', 'both up', GRN), ('Booked <1x this week', 'both down', RED),
                ('One week =', 'not a rule', INK)]
        for k, (a_, b_, col) in enumerate(rows):
            tk = T0 + 0.3 + 0.08 * k
            if t < tk: continue
            y = 310 + k * 84
            c.alpha_composite(text_img(a_, 'osw5', 38, INK), (100, y))
            v = text_img(b_, 'anton', 44, col); c.alpha_composite(v, (980 - v.size[0], y - 2))
        SS.save_pulse(c, t, T0 + 1.2, 540, 1080, 'SAVE THIS')
    SS.send_frame(c, t, at(i, 'Send this', -0.3), 'your listing-day buyer friend', y=1300)
    tf = at(i, 'follow', -0.2)
    if t > tf:
        q2 = prog(t, tf, 0.35); place(c, follow_btn(), 540, 1530, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['Data: NSE via INDmoney (15 Dec 2026), Chittorgarh, Groww, Business Today, IPO Guru',
                            'Not a recommendation to apply for any IPO. No GMP. I may hold stocks named.',
                            'Not a buy/sell call. Education only, not investment advice.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1680 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
DARK_SCENES = set()


def slam_times():
    return [at(0, 'before listing', -0.1), at(2, 'Down', -0.1), at(3, 'zero point', -0.2), at(4, 'Down', -0.1), at(5, 'three and', -0.2),
            at(5, 'Now up', -0.1), at(6, 'eighty six', -0.2), at(7, 'One week', -0.1)] + [STARTS[k] + 0.05 for k in range(1, 8)]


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
