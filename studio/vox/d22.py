"""Shared engine for the 22 Dec 2026 set (triple20, plan2027, panicsip, us15): PCJ paper-collage look, no subtitles."""
import math, json, functools, random
import numpy as np
from PIL import Image, ImageDraw
from lib import *
from scenes import slam, stamp_c, bgs, follow_btn
import saveshare as SS
import tea as TEA
label = TEA.label
NAVY = (30, 60, 120); BLUE = (40, 100, 200); GREY = (110, 102, 94); TEAL = (20, 130, 120); GOLD = (200, 146, 30); ORG = (220, 110, 25); PINK = (200, 50, 100); GRN2 = (30, 130, 74)
_grain = None


def pp(t, t0, d=0.32, s=1.35): return eback(prog(t, t0, d), s)


@functools.lru_cache(None)
def card(w, h, fill=(253, 251, 246)):
    return cutout(Image.new('RGBA', (w, h), fill + (255,)), border=5, shadow=0.35)


@functools.lru_cache(None)
def fit(s, fn, size, col, maxw):
    while text_w(s, fn, size) > maxw and size > 16: size -= 2
    return text_img(s, fn, size, col)


def left(im, txt, fn, size, col, x, y, maxw=2000):
    tx = fit(txt, fn, size, col, maxw); im.alpha_composite(tx, (int(x - size * 0.12), int(y - tx.size[1] / 2)))


def right(im, txt, fn, size, col, x, y, maxw=2000):
    tx = fit(txt, fn, size, col, maxw); im.alpha_composite(tx, (int(x - tx.size[0] + size * 0.12), int(y - tx.size[1] / 2)))


def foot(c, lines, y0=1600, gap=36, size=25):
    for k, ln in enumerate(lines): place(c, text_img(ln, 'type', size, GREY, 0), 540, y0 + k * gap)


class Reel:
    def __init__(s, slug, tag):
        s.SH = ROOT + slug + '/'; s.tag = tag
        s.SCRIPT = json.load(open(s.SH + 'script.json')); s.DURS = json.load(open(s.SH + 'vo/durs.json'))
        s.STARTS, s.VO = [], []; t = 0.0
        for i, d in enumerate(s.DURS):
            s.STARTS.append(t); s.VO.append(t + (0.1 if i == 0 else 0.15)); t = s.VO[-1] + d + 0.28
        s.DUR = t + 1.4; s.B = s.STARTS[1:]; s.scenes = []; s.slams = []; s.cues = []

    def at(s, i, phrase, off=0.0):
        x = s.SCRIPT[i]; k = x.find(phrase); assert k >= 0, phrase
        return s.VO[i] + s.DURS[i] * (k / len(x)) + off

    def scene_at(s, t):
        k = 0
        for i, b in enumerate(s.STARTS):
            if t >= b: k = i
        return k

    def slam_times(s): return s.slams

    def trans(s, c, t):
        cols = [(GOLD, INK), (YEL, INK), (GRN, CREAM), (RED, YEL), (INK, YEL), (YEL, RED)]
        for bi, b in enumerate(s.B):
            d = 0.6
            if abs(t - b) > d / 2 + 0.12: continue
            for layer, delay in ((0, -0.07), (1, 0.0)):
                p = (t - (b - d / 2) - delay) / d
                if p <= 0 or p >= 1: continue
                p = eio(p); SWd, skew = 2050, 320; xl = (W + 60) + p * (-(SWd + skew) - (W + 60) - 40)
                r = random.Random(bi * 10 + layer + 999)
                L = [(xl + r.uniform(-14, 14) - skew * (y / H), y) for y in range(0, H + 1, 40)]
                R = [(xl + SWd + r.uniform(-14, 14) - skew * (y / H), y) for y in range(H, -1, -40)]
                if layer == 0: L = [(x - 70, y) for x, y in L]; R = [(x + 70, y) for x, y in R]
                poly_fill(c, L + R, cols[bi % len(cols)][layer], 255, S=1)

    def frame(s, t, loop=False):
        global _grain
        i = s.scene_at(t); c = bgs()[0].copy()
        st = s.STARTS[i]; en = s.STARTS[i + 1] if i + 1 < len(s.STARTS) else s.DUR
        s.scenes[i](c, t)
        z = 1.0 + 0.025 * clamp((t - st) / (en - st)); sx = sy = 0
        for ts in s.slams:
            if 0 <= t - ts < 0.35:
                k = math.exp(-(t - ts) * 14) * 9; sx += k * math.sin((t - ts) * 90); sy += k * math.cos((t - ts) * 77)
        cw, ch = W / z, H / z; cx, cy = W / 2 + sx, max(H * 0.47 + sy, ch / 2)
        c = c.convert('RGB').transform((W, H), Image.EXTENT, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), Image.BICUBIC).convert('RGBA')
        c.alpha_composite(text_img('@moneyincloud', 'type', 30, INK, 1), (52, 64))
        b = text_img(s.tag, 'type', 30, RED, 1); c.alpha_composite(b, (W - 52 - b.size[0], 64))
        d = ImageDraw.Draw(c); d.line((60, 118, W - 60, 118), fill=INK, width=2)
        d.line((60, 118, 60 + (W - 120) * clamp((0 if loop else t) / s.DUR), 118), fill=RED, width=8)
        s.trans(c, t)
        a = np.asarray(c.convert('RGB')).astype(np.int16)
        if _grain is None: _grain = [g.astype(np.int16)[..., None] for g in grain_frames()]
        return np.clip(a + _grain[int(t * FPS) % 6], 0, 255).astype(np.uint8)

    def render(s, t):
        L = 0.5
        if t > s.DUR - L:
            q = eio((t - (s.DUR - L)) / L); a = s.frame(t); b = s.frame(1.6, True)
            return (a * (1 - q) + b * q).astype(np.uint8)
        return s.frame(t)


def send(c, t, t0, lines, y=1180):
    """yellow 'send this to' card with a plane, then the follow button"""
    if t < t0: return
    q = pp(t, t0); place(c, card(940, 300, (255, 222, 80)), 540, y, q, -1.2)
    if q > 0.6:
        place(c, text_img('SEND THIS TO', 'anton', 66, INK), 540, y - 84)
        for k, l in enumerate(lines): place(c, fit(l, 'mark', 54, NAVY, 860), 540, y + 8 + k * 68, 1, -1)
    u = prog(t, t0 + 0.3, 1.1)
    if 0 < u < 1: place(c, SS.plane_icon(110), 80 + 920 * eio(u), y - 190 - 150 * math.sin(math.pi * u), 1, 15 - 30 * u)
    q2 = pp(t, t0 + 0.8, 0.35, 1.5)
    if t > t0 + 0.8: place(c, follow_btn(), 540, y + 270, q2)


def spark(im, v, x0, y0, w, h, col):
    lo, hi = min(v), max(v); pts = [(x0 + w * k / (len(v) - 1), y0 + h - h * (a - lo) / (hi - lo)) for k, a in enumerate(v)]
    S = 3; L = Image.new('RGBA', (im.size[0] * S, im.size[1] * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); P = [(a * S, b * S) for a, b in pts]
    d.polygon(P + [((x0 + w) * S, (y0 + h) * S), (x0 * S, (y0 + h) * S)], fill=col + (40,)); d.line(P, fill=col + (255,), width=5 * S, joint='curve')
    d.ellipse((P[-1][0] - 21, P[-1][1] - 21, P[-1][0] + 21, P[-1][1] + 21), fill=col + (255,))
    im.alpha_composite(L.resize(im.size, Image.LANCZOS))


@functools.lru_cache(None)
def row(rank, name, biz, price, pct, col, vals, small=''):
    """list-board row: rank chip, name, business, price line, real price sparkline, big % change"""
    im = card(976, 212).copy(); d = ImageDraw.Draw(im); ox = (im.size[0] - 976) // 2; cy = im.size[1] // 2
    if rank:
        d.rounded_rectangle((ox + 16, cy - 84, ox + 104, cy + 84), 14, fill=NAVY); r = text_img(str(rank), 'anton', 62, CREAM)
        im.alpha_composite(r, (ox + 60 - r.size[0] // 2, cy - r.size[1] // 2))
    x = ox + (126 if rank else 30)
    left(im, name, 'anton', 58, INK, x, cy - 52, 440); left(im, biz, 'osw5', 34, GREY, x, cy + 8, 440); left(im, price, 'osw5', 36, INK, x, cy + 62, 440)
    spark(im, list(vals), ox + 590, cy - 60, 150, 120, col)
    right(im, pct, 'anton', 66, col, ox + 956, cy - (14 if small else 0), 200)
    if small: right(im, small, 'osw5', 27, GREY, ox + 954, cy + 46, 200)
    return im
