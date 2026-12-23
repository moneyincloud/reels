"""BSE, the newest Nifty 50 stock (30 Sep 2026, replaced Wipro). PCJ paper collage, female VO, blue."""
import os as _os; ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + '/'
import math, json, functools, random
import numpy as np, cv2
from PIL import Image, ImageDraw
from lib import *
from scenes import words_line, slam, stamp_c, bgs, drop
from fridge import follow_btn
import saveshare as SS, suzlon as SZ
from smallq100 import pp, src, fitimg, chip, panel, strike, _grain, label, NAVY, GREY, GOLD, ORG, LT
cv2.setNumThreads(1)
SH = ROOT + 'niftynew/'
SCRIPT = json.load(open(SH + 'script.json')); DURS = json.load(open(SH + 'vo/durs.json')); PX = json.load(open(SH + 'px.json'))
BSEP, WIP, NIF = (dict(PX[k]) for k in ('INDS03200', 'INDS00209', 'INDI00012'))
D0, D1, D2 = '2026-08-10', '2026-09-29', '2026-12-23'
chg = lambda p, a, b: (p[b] / p[a] - 1) * 100
R = {'BSE': chg(BSEP, D1, D2), 'WIPRO': chg(WIP, D1, D2), 'NIFTY 50': chg(NIF, D1, D2)}
FALL = chg(BSEP, D0, D1)
LEAD = 0.12; TAILS = [0.2] * 9; TAILS[6] = 2.4
STARTS, VO = [], []; _t = 0.0
for i, d in enumerate(DURS):
    STARTS.append(_t); VO.append(_t + (0.1 if i == 0 else LEAD)); _t = VO[-1] + d + TAILS[i]
DUR = _t + 1.2; B = STARTS[1:]
BLU = (24, 92, 190)


def at(i, phrase, off=0.0):
    s = SCRIPT[i]; k = s.find(phrase); assert k >= 0, phrase
    return VO[i] + DURS[i] * (k / len(s)) + off


@functools.lru_cache(None)
def tile(name, col, w=400, h=220, sz=130, fg=CREAM):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=col, outline=INK, width=7)
    t = fitimg(name, 'anton', sz, fg, w - 50); im.alpha_composite(t, ((w - t.size[0]) // 2, (h - t.size[1]) // 2 - 3))
    return cutout(im, border=8, shadow=.38, blur=9)


@functools.lru_cache(None)
def building(name, col):
    w, h = 380, 440; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(10, 130), (w / 2, 10), (w - 10, 130)], fill=col, outline=INK, width=7)
    d.rectangle((30, 130, w - 30, 215), fill=(253, 251, 246), outline=INK, width=7)
    for k in range(4): d.rectangle((52 + k * 78, 215, 94 + k * 78, 385), fill=(253, 251, 246), outline=INK, width=6)
    d.rectangle((10, 385, w - 10, h - 8), fill=col, outline=INK, width=7)
    t = text_img(name, 'anton', 74, INK); im.alpha_composite(t, ((w - t.size[0]) // 2, 172 - t.size[1] // 2 - 4))
    return cutout(im, border=8, shadow=.38, blur=9)


def chart(c, t, t0, dur, px, a, b, col, x0=110, x1=970, y0=1130, y1=470, lab=True):
    """real daily closes a..b, drawn left to right"""
    pts = [(d, v) for d, v in sorted(px.items()) if a <= d <= b]; vs = [v for _, v in pts]; lo, hi = min(vs), max(vs); pad = (hi - lo) * .12; lo -= pad; hi += pad
    X = lambda k: x0 + 60 + (x1 - x0 - 120) * k / (len(pts) - 1); Y = lambda v: y0 - (v - lo) / (hi - lo) * (y0 - y1)
    d = ImageDraw.Draw(c)
    for k in range(5): d.line((x0 + 20, y0 - k * (y0 - y1) / 4, x1 - 20, y0 - k * (y0 - y1) / 4), fill=(214, 207, 192), width=2)
    q = eio(prog(t, t0, dur)) * (len(pts) - 1)
    if q <= 0: return None
    n = int(q); fr = q - n; P = [(X(k), Y(vs[k])) for k in range(n + 1)]; v = vs[n]
    if n < len(pts) - 1: v = vs[n] + (vs[n + 1] - vs[n]) * fr; P.append((X(n + fr), Y(v)))
    if len(P) > 1:
        ov = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).polygon(P + [(P[-1][0], y0), (P[0][0], y0)], fill=col + (38,)); c.alpha_composite(ov); stroke(c, P, 9, col)
    ex, ey = P[-1]; d = ImageDraw.Draw(c); d.ellipse((ex - 15, ey - 15, ex + 15, ey + 15), fill=col, outline=INK, width=4)
    return ex, ey, v, (X(0), Y(vs[0]), vs[0])


@functools.lru_cache(256)
def ptag(v, col, sz=56):
    t = text_img(f'₹{v:,}', 'anton', sz, col); im = Image.new('RGBA', (t.size[0] + 18, t.size[1] + 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), 14, fill=(253, 251, 246, 235), outline=col, width=4); im.alpha_composite(t, (9, 0)); return im


# ---------------- scenes ----------------
def s1(c, t):
    z = 1 + .1 * math.exp(-t * 5)
    place(c, label('NEWEST NIFTY 50 STOCK', BLU), 540, 215, 1.25 * z, -1)
    place(c, tile('BSE', BLU, 760, 430, 390, YEL), 540, 555 + 8 * math.sin(t * 3), z, -2 + 1.2 * math.sin(t * 2.2))
    tr = at(0, "NSE's", -.25)
    if t > tr:
        sc, a = slam(t, tr); place(c, stamp_c("NSE'S OWN RIVAL", RED, 112, -4, 3), 540, 905, sc, 0, a)
    tw = at(0, 'And what', -.1)
    if t > tw:
        place(c, text_img('AND THE STOCK IT REPLACED?', 'anton', 78, INK), 540, 1080, pp(t, tw)); place(c, tile('???', (90, 84, 78), 440, 230, 150), 540, 1290, pp(t, tw + .3), 3 * math.sin(t * 5))
    ww = at(0, 'Wait', -.1)
    if t > ww: place_text(c, 'wait for it...', 'mark', 60, RED, 540, 1480, t, 'wf', ww, 'slide', rot=-2)
    src(c, t, 'Source: NSE Indices press release, 10 Aug 2026', 1.0, 1590)


def s2(c, t):
    i = 1; T0 = STARTS[i]; tb = at(i, 'BSE', -.25); tw = at(i, 'Wipro', -.2)
    words_line(c, t, [('30', RED, T0 + .05), ('SEPTEMBER', RED, T0 + .12), ('2026', INK, T0 + .25)], 'anton', 120, 260, key='dt')
    d = ImageDraw.Draw(c); slot = 27
    for k in range(50):
        x = 135 + (k % 10) * 90; y = 420 + (k // 10) * 90; tk = T0 + .1 + .008 * k
        if t < tk: continue
        s = 37 * eback(prog(t, tk, .25), 1.2); col = BLU if k == slot and t > tb + .45 else (253, 251, 246)
        if k == slot and t > tw + .1 and t < tb + .4: col = (226, 58, 44)
        d.rounded_rectangle((x - s, y - s, x + s, y + s), 10, fill=col, outline=INK, width=4)
    sx, sy = 135 + (slot % 10) * 90, 420 + (slot // 10) * 90
    if t > tb: 
        q = eio(prog(t, tb, .45)); mx = 300 + (sx - 300) * (1 - q); my = 1060 + (sy - 1060) * (1 - q); place(c, tile('BSE', BLU, 400, 200, 130, YEL), mx, my, .25 + .75 * q, -2)
        place(c, text_img('IN', 'anton', 90, GRN), 300, 1225, pp(t, tb + .4)); place(c, text_img('from Nifty Midcap 150', 'osw5', 36, INK), 300, 1310, pp(t, tb + .55))
    if t > tw:
        q = eio(prog(t, tw, .45)); mx = 780 + (sx - 780) * (1 - q); my = 1060 + (sy - 1060) * (1 - q); place(c, tile('WIPRO', (90, 84, 78), 400, 200, 120), mx, my, .25 + .75 * q, 2)
        place(c, text_img('OUT', 'anton', 90, RED), 780, 1225, pp(t, tw + .4)); place(c, text_img('to Nifty Next 50', 'osw5', 36, INK), 780, 1310, pp(t, tw + .55))
    tm = at(i, 'The March', -.2)
    if t > tm: place(c, chip('MARCH 2026 REVIEW: NO CHANGE', GOLD, 880, 104, 54), 540, 1450, pp(t, tm), -.8)
    src(c, t, 'NSE Indices, 10 Aug 2026 · March review: Bajaj Broking', T0 + .8)


def s3(c, t):
    i = 2; T0 = STARTS[i]
    words_line(c, t, [('RIVAL', RED, T0 + .05), ('IN THE', INK, T0 + .2), ('HOUSE', INK, T0 + .32)], 'anton', 130, 265, key='rv')
    a = at(i, 'Nifty is', -.2); b = at(i, 'BSE is', -.2)
    if t > a:
        place(c, building('NSE', GOLD), 290, 610, pp(t, a)); place(c, text_img('runs the Nifty 50', 'osw', 42, INK), 290, 875, pp(t, a + .3))
    if t > b:
        place(c, building('BSE', BLU), 790, 610, pp(t, b)); place(c, text_img('runs the Sensex*', 'osw', 42, INK), 790, 875, pp(t, b + .3))
        place(c, text_img('VS', 'anton', 100, RED), 540, 620, pp(t, b + .2), -6)
    n = at(i, 'An exchange', -.2)
    if t > n:
        q = pp(t, n); place(c, panel(920, 150, RED), 540, 1030, q, -.8)
        if q > .7: place(c, text_img("AN EXCHANGE CAN'T LIST ON ITSELF", 'anton', 60, RED), 540, 1026)
    s = at(i, 'So BSE', -.2)
    for k, (tx, col, dt) in enumerate((('BSE SHARES TRADE ON NSE', BLU, 0), ('NSE SHARES TRADE ON BSE', (150, 105, 10), .7))):
        if t > s + dt: place(c, chip(tx, col, 880, 124, 68), 540, 1220 + k * 150, pp(t, s + dt), (-.8, .8)[k])
    if t > s + 1.2: place_text(c, 'since 2017 and since 24 Sept 2026', 'mark', 46, INK, 540, 1500, t, 'si', s + 1.2, 'slide', rot=-1.5)
    src(c, t, '*through its index arm · 5paisa, Kotak Neo, Upstox', T0 + .8)


def s4(c, t):
    i = 3; T0 = STARTS[i]; tr = at(i, 'one and a half', -.3); tb = at(i, 'BSE had', -.2)
    words_line(c, t, [('THE', INK, T0 + .05), ('1.5X', RED, T0 + .15), ('RULE', INK, T0 + .3)], 'anton', 150, 270, key='ru')
    place(c, text_img('6-MONTH AVERAGE FREE FLOAT VALUE (₹ CRORE)', 'type', 30, GREY, 1), 540, 395)
    base, mh, vm = 1190, 620, 140879; d = ImageDraw.Draw(c)
    for x, nm, v, col, tk in ((320, 'WIPRO', 55930, (90, 84, 78), T0 + .5), (760, 'BSE', 140879, BLU, tb)):
        if t < tk: continue
        q = eo(prog(t, tk, .9)); hg = v / vm * mh * q; d.rounded_rectangle((x - 125, base - hg, x + 125, base), 14, fill=col, outline=INK, width=6)
        place(c, text_img({55930: '55,930', 140879: '1,40,879'}[v] if q > .98 else f'{int(v * q):,}', 'anton', 66, INK), x, base - hg - 48); place(c, text_img(nm, 'anton', 64, col), x, base + 52)
    d.line((90, base, 990, base), fill=INK, width=6)
    if t > T0 + 1.2: place(c, text_img('smallest in the index', 'osw5', 34, GREY), 320, base + 110)
    if t > tr:
        y = base - 83895 / vm * mh; q = eio(prog(t, tr, .5)); x = 90
        while x < 90 + 900 * q: d.line((x, y, min(x + 26, 990), y), fill=RED, width=8); x += 42
        if q > .9: place(c, label('ENTRY LINE: 83,895', RED), 320, y - 52, pp(t, tr + .45))
    if t > tb + 1:
        sc, a = slam(t, tb + 1); place(c, stamp_c('2.5X WIPRO', GRN, 110, -4, 9), 540, 1470, sc, 0, a)
    src(c, t, 'NSE Indices, 10 Aug 2026 · F&O and other rules also apply', T0 + .8)


def pxcard(c, t, T0, title, col):
    place(c, panel(960, 830), 540, 790, pp(t, T0 + .02, .35, 1.1)); place(c, text_img(title, 'type', 30, GREY, 1), 540, 415)


def s5(c, t):
    i = 4; T0 = STARTS[i]; tn = at(i, 'No.', -.15); tf = at(i, 'From the', -.1); te = at(i, 'fell', -.1)
    if t < tn: words_line(c, t, [('DID IT', INK, T0 + .05), ('SHOOT UP?', GRN, T0 + .3)], 'anton', 130, 265, key='su')
    else: words_line(c, t, [('NOPE.', RED, tn), ('IT FELL.', RED, tn + .15)], 'anton', 150, 265, key='no')
    pxcard(c, t, T0, 'BSE DAILY CLOSE, 10 AUG TO 29 SEPT 2026', RED)
    r = chart(c, t, tn, te - tn + .4, BSEP, D0, D1, RED, y0=1070, y1=500)
    if r:
        ex, ey, v, (fx, fy, fv) = r; place(c, ptag(round(fv), INK), fx + 70, fy - 62); place(c, ptag(round(v), RED), min(ex, 880), ey + 75 if t < te + .2 else ey - 175)
    place(c, text_img('ANNOUNCED', 'osw', 36, INK), 210, 1135); place(c, text_img('DAY BEFORE ENTRY', 'osw', 36, INK), 830, 1135)
    if t > te:
        sc, a = slam(t, te + .2); place(c, stamp_c(f'{FALL:.0f}% BEFORE JOINING', RED, 98, -4, 11), 540, 1380, sc, 0, a)
    src(c, t, 'NSE closing prices via INDmoney', T0 + .5)


def s6(c, t):
    i = 5; T0 = STARTS[i]; ts = at(i, 'Since', -.1); tu = at(i, 'about thirty', -.1); tp = at(i, 'Its September', -.2)
    words_line(c, t, [('THEN IT', INK, T0 + .05), ('TURNED', GRN, T0 + .25)], 'anton', 150, 265, key='tt')
    pxcard(c, t, T0, 'BSE DAILY CLOSE, 29 SEPT TO 23 DEC 2026', GRN)
    r = chart(c, t, ts - .3, tu - ts + .9, BSEP, D1, D2, GRN, y0=1070, y1=500)
    if r:
        ex, ey, v, (fx, fy, fv) = r; place(c, ptag(round(fv), INK), fx + 45, fy - 125); place(c, ptag(round(v), GRN), min(max(ex, 440), 870), ey - 62)
        g = (v / fv - 1) * 100; place(c, text_img(f'{g:+.1f}%', 'anton', 130, GRN), 340, 590)
    place(c, text_img('DAY BEFORE ENTRY', 'osw', 36, INK), 250, 1135); place(c, text_img('23 DEC', 'osw', 36, INK), 890, 1135)
    if t > tp:
        q = pp(t, tp); place(c, panel(920, 220, BLU), 540, 1380, q, -.8)
        if q > .7:
            place(c, text_img('SEPT QUARTER PROFIT: +45%', 'anton', 72, BLU), 540, 1340); place(c, text_img('₹558 crore to ₹809 crore, year on year', 'osw5', 42, INK), 540, 1430)
    src(c, t, 'NSE prices via INDmoney · Profit: IIFL, 5 Nov 2026', T0 + .5)


def s7(c, t):
    T0 = STARTS[6]; words_line(c, t, [('AND', INK, T0 + .05), ('WIPRO?', RED, T0 + .2)], 'anton', 190, 310, key='aw')
    place(c, tile('WIPRO', (90, 84, 78), 620, 300, 200), 540, 600, pp(t, T0 + .15), 3 * math.sin(t * 5)); place(c, text_img('OUT OF THE NIFTY 50', 'osw', 48, RED), 540, 795, pp(t, T0 + .5))
    a = at(6, 'after', -.2)
    for k, (tx, col) in enumerate((('A. IT FELL', RED), ('B. IT ROSE', GRN))):
        if t > a + .25 * k: place(c, chip(tx, col, 440, 150, 78), 300 + 480 * k, 960, pp(t, a + .25 * k) * (1 + .025 * math.sin(t * 8 + k * 3)))
    SS.countdown_ring(c, t, B[6] - 3.15, 3, 540, 1260, 140)
    if t > a + .6: place_text(c, 'comment A or B before the timer', 'mark', 50, INK, 540, 1475, t, 'ab', a + .6, 'slide', rot=-1.5)


def s8(c, t):
    i = 7; T0 = STARTS[i]; tn = at(i, 'Even', -.1); tj = at(i, 'So joining', -.2); tl = at(i, 'Leaving', -.2); tb = at(i, 'Look', -.2)
    place(c, text_img('BOTH WENT UP', 'anton', 150, YEL), 540, 260, pp(t, T0 + .02)); place(c, text_img('29 SEPT TO 23 DEC 2026, NSE CLOSE', 'type', 30, LT, 1), 540, 370)
    d = ImageDraw.Draw(c)
    for k, (nm, v, col, tk) in enumerate((('WIPRO', R['WIPRO'], ORG, T0 + .15), ('NIFTY 50', R['NIFTY 50'], (150, 144, 134), tn), ('BSE', R['BSE'], (60, 140, 240), tn + .9))):
        if t < tk: continue
        y = 480 + k * 165; q = eo(prog(t, tk, .8)); c.alpha_composite(text_img(nm, 'anton', 62, CREAM), (70, y - 50)); d.rounded_rectangle((330, y - 46, 330 + max(30, v / 36 * 440 * q), y + 46), 12, fill=col)
        c.alpha_composite(text_img(f'+{v * q:.1f}%', 'anton', 70, YEL), (int(345 + v / 36 * 440 * q), y - 56))
    if t > tn + 1.8: place(c, text_img('From 10 Aug instead: BSE +19.9%, Nifty +3.8%, Wipro +0.8%', 'osw5', 36, LT), 540, 945, pp(t, tn + 1.8))
    for k, (tx, tk, col) in enumerate((('JOINING IS NOT A BUY SIGNAL', tj, RED), ('LEAVING IS NOT A SELL SIGNAL', tl, RED), ('LOOK AT THE BUSINESS', tb, GRN))):
        if t < tk: continue
        q = pp(t, tk); y = 1080 + k * 158; place(c, panel(920, 128, col), 540, y, q, (-.7, .7, -.4)[k])
        if q > .7:
            place(c, text_img(tx, 'anton', 66, INK), 580, y - 4)
            if k < 2: marker_line(c, [(118, y - 26), (168, y + 26)], prog(t, tk + .1, .15), RED, 12); marker_line(c, [(168, y - 26), (118, y + 26)], prog(t, tk + .2, .15), RED, 12)
            else: marker_line(c, [(114, y), (134, y + 24), (174, y - 28)], prog(t, tk + .1, .25), GRN, 13)
    src(c, t, 'NSE prices via INDmoney · past moves, not a promise', T0 + .5, 1600, LT)


def s9(c, t):
    i = 8; T0 = STARTS[i]; q = pp(t, T0, .4, 1.2); place(c, panel(980, 850), 540, 575, q)
    if q > .7:
        place(c, text_img('WHO JOINED THE NIFTY 50?', 'anton', 78, BLU), 540, 215); d = ImageDraw.Draw(c); d.line((90, 285, 990, 285), fill=INK, width=4)
        for x, h in ((95, 'WHEN'), (330, 'IN'), (690, 'OUT')): c.alpha_composite(text_img(h, 'type', 30, GREY, 2), (x, 295))
        rows = [('SEPT 2026', ['BSE'], ['WIPRO']), ('MAR 2026', ['NO CHANGE'], ['']), ('SEPT 2025', ['INDIGO', 'MAX HEALTHCARE'], ['HERO MOTOCORP', 'INDUSIND BANK']), ('MAR 2025', ['JIO FINANCIAL', 'ZOMATO (ETERNAL)'], ['BPCL', 'BRITANNIA'])]; y = 350
        for k, (w, a, b) in enumerate(rows):
            h = 66 * len(a) + 36
            if t > T0 + .2 + .1 * k:
                if k == 0: d.rounded_rectangle((78, y - 2, 1002, y + h - 14), 10, fill=YEL)
                c.alpha_composite(text_img(w, 'osw', 40, INK), (95, y + (h - 14) // 2 - 36))
                for j, s in enumerate(a): c.alpha_composite(fitimg(s, 'anton', 48, GRN if s != 'NO CHANGE' else GREY, 330), (330, y + 5 + j * 66))
                for j, s in enumerate(b):
                    if s: c.alpha_composite(fitimg(s, 'anton', 48, RED, 290), (690, y + 5 + j * 66))
            y += h + 8
        place(c, text_img('Regular reviews only. Next review: March 2027', 'osw5', 34, INK), 540, 935)
    SS.save_pulse(c, t, at(i, 'Save', .1), 540, 1080); SS.send_frame(c, t, at(i, 'Send', -.2), 'your Nifty SIP friend', 1290)
    f = at(i, 'Follow', -.2)
    if t > f: place(c, follow_btn(), 540, 1530, pp(t, f))
    src(c, t, 'Education only. Not a buy/sell call. I may hold some of these.', T0 + .2, 1640, INK); src(c, t, 'Source: NSE Indices, Business Standard, Bajaj Broking', T0 + .3, 1680)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9]; DARK_SCENES = {7}
def slam_times(): return [at(0, "NSE's", -.15), at(3, 'BSE had', .9), at(4, 'fell', .15), at(7, 'So joining', -.1)] + [s + .05 for s in STARTS[1:]]


def header(c, dark, t):
    col = CREAM if dark else INK; c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64)); b = text_img('NIFTY 50 NEW ENTRY', 'type', 30, YEL if dark else BLU, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
    d = ImageDraw.Draw(c); d.line((60, 118, W - 60, 118), fill=col, width=2); d.line((60, 118, 60 + (W - 120) * clamp(t / DUR), 118), fill=YEL if dark else BLU, width=8)


def scene_at(t): return max(k for k, s in enumerate(STARTS) if t >= s)
COLS = [(BLU, YEL), (RED, INK), (GOLD, INK), (RED, YEL), (GRN, CREAM), (YEL, INK), (INK, YEL), (YEL, BLU)]


def _trans(a, t):
    for bi, b in enumerate(B):
        d = .5
        for layer, delay in ((0, -.05), (1, 0.)):
            p = (t - (b - d / 2) - delay) / d
            if p <= 0 or p >= 1: continue
            p = eio(p); SW, sk = 1700, 320; xl = (W + 60) + p * (-(SW + sk) - (W + 60) - 40); r = random.Random(bi * 10 + layer + 77); o = 70 * (1 - layer)
            pts = [(xl - o + r.uniform(-14, 14) - sk * (y / H), y) for y in range(0, H + 1, 40)] + [(xl + o + SW + r.uniform(-14, 14) - sk * (y / H), y) for y in range(H, -1, -40)]
            cv2.fillPoly(a, [np.int32(np.array(pts) * 16)], COLS[bi][layer], cv2.LINE_AA, 4)


def render(t):
    L = .5
    if t > DUR - L: q = eio((t - (DUR - L)) / L); return cv2.addWeighted(_render(t), 1 - q, _render(1.4), q, 0)
    return _render(t)


def _render(t):
    i = scene_at(t); dark = i in DARK_SCENES; c = bgs()[1 if dark else 0].copy(); SCENES[i](c, t)
    st = STARTS[i]; en = STARTS[i + 1] if i < 8 else DUR; z = 1 + .03 * clamp((t - st) / (en - st)); sx = sy = 0
    for ts in slam_times():
        if 0 <= t - ts < .35: k = math.exp(-(t - ts) * 14) * 9; sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
    a = np.ascontiguousarray(np.asarray(c.convert('RGB'))); M = np.float32([[z, 0, W / 2 * (1 - z) - sx], [0, z, H * .47 * (1 - z) - sy]]); a = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    h = Image.fromarray(a).convert('RGBA'); header(h, dark, t); a = np.array(h.convert('RGB')); _trans(a, t); p, m = _grain()[int(t * FPS) % 6]
    return cv2.subtract(cv2.add(a, p), m)
