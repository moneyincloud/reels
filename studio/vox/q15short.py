"""15 quality small caps, 45-second cut: 3 boards of 5 with business and P/E (collage, female VO)"""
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

SH = ROOT + 'q15short/'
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
import qual15 as QQ
Q = QQ.Q   # (name, business, colour, P/E, ROCE, badge): same sourced data as the full qual15 reel
PH = ['Sona', 'Anand', 'Karur', 'Lal', 'Angel', 'CDSL', 'Aditya', 'Motherson', 'Himadri', 'Sun TV', 'ZF', 'Gillette', 'Affle', 'Indraprastha', 'Kajaria']


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


def s1(c, t):
    sc, a = slam(t, 0.05); place(c, stamp_c('15 QUALITY SMALL CAPS', GRN, 96, -4, 171), 540, 560, sc, 0, a)
    place_text(c, "that pass NSE's own quality test", 'mark', 62, INK, 540, 760, t, 'qt', 0.6, 'slide', rot=-2)
    for k, ch in enumerate(['HIGH ROE', 'LOW DEBT', 'STEADY EARNINGS']):
        if t > 0.9 + 0.25 * k: place(c, label(ch, (GRN, TEAL, NAVY)[k]), 540, 920 + k * 120, pp(t, 0.9 + 0.25 * k), (-2, 1, -1)[k])
    ts = at(0, 'Save', -0.2)
    if t > ts: SS.save_pulse(c, t, ts, 540, 1360, 'SAVE THIS LIST')


def board(page):
    def sc(c, t):
        i = page + 1
        place(c, label(f'{page * 5 + 1} TO {page * 5 + 5} OF 15', NAVY), 540, 220, pp(t, STARTS[i]))
        for r in range(5):
            k = page * 5 + r; tk = at(i, PH[k], -0.25)
            if t < tk: continue
            nm, biz, col, pe, roce, badge = Q[k]; y = 400 + r * 250; q = pp(t, tk, 0.3, 1.25)
            place(c, card(960, 220), 540, y, q, (-0.8, 0.7)[r % 2])
            if q > 0.6:
                c.alpha_composite(text_img(f'{k + 1}. {nm}', 'anton', 62, col), (90, int(y - 82)))
                c.alpha_composite(text_img(biz, 'type', 30, INK, 1), (94, int(y + 8)))
                chip = text_img(f'P/E {pe:.0f}', 'anton', 50, RED if pe > 60 else INK); c.alpha_composite(chip, (int(990 - chip.size[0]), int(y - 78)))
                rc = text_img(f'ROCE {roce:.0f}%', 'anton', 40, GRN); c.alpha_composite(rc, (int(990 - rc.size[0]), int(y + 2)))
    return sc


def s5(c, t):
    i = 4; T0 = STARTS[i]
    place_text(c, 'QUALITY ≠ CHEAP'.replace('≠', 'IS NOT'), 'anton', 100, INK, 540, 300, t, 'qc', T0 + 0.05, 'pop')
    ts = at(i, 'sixty', -0.3)
    if t > ts:
        sc, a = slam(t, ts); place(c, stamp_c('SOME TRADE AT 60x+ EARNINGS', RED, 68, -4, 173), 540, 560, sc, 0, a)
        for k, (nm, pe) in enumerate([('ANAND RATHI', 89), ('SONA COMSTAR', 68)]):
            place(c, card(820, 120), 540, 760 + k * 140, pp(t, ts + 0.3 + 0.2 * k, 0.3, 1.2), (-1, 1)[k])
            if t > ts + 0.5 + 0.2 * k:
                c.alpha_composite(text_img(nm, 'anton', 56, INK), (170, 722 + k * 140)); v = text_img(f'P/E {pe}', 'anton', 56, RED); c.alpha_composite(v, (910 - v.size[0], 722 + k * 140))
    tf = at(i, 'Send this', -0.2)
    if t > tf:
        sc, a = slam(t, tf); place(c, stamp_c('SEND TO YOUR INVESTING FRIEND', RED, 64, 3, 179), 540, 1180, sc, 0, a)
    q2 = prog(t, tf + 0.6, 0.35)
    if t > tf + 0.6: place(c, follow_btn(), 540, 1380, 0.5 + 0.5 * eback(q2), 0, clamp(q2 * 3))
    for k, ln in enumerate(['15 largest in Nifty Smallcap250 Quality 50 (NSE). Data: Screener.in, 26 Nov 2026.', 'Not a buy/sell call. Education only. I may hold some of the stocks named.']):
        place_text(c, ln, 'type', 22, GREY, 540, 1620 + k * 34, t, None, T0 + 0.3, 'fade', track=1)


SCENES = [s1, board(0), board(1), board(2), s5]
DARK_SCENES = set()


def slam_times():
    return [0.05, at(4, 'sixty', -0.3), at(4, 'Send this', -0.2)] + [at(1 + k // 5, PH[k], -0.25) for k in range(15)] + [STARTS[k] + 0.05 for k in range(1, 5)]


def header(c, dark, t=0):
    col = CREAM if dark else INK
    c.alpha_composite(text_img('@moneyincloud', 'type', 30, col, 1), (52, 64))
    b = text_img('15 SMALL CAPS', 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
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
