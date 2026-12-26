"""1960년대 복사 셀 애니메이션 풍: 거친 잉크 선 + 선에서 살짝 어긋난 납작한 색면."""
import math
from functools import lru_cache

import numpy as np
import skia

W, H = 1920, 1080
TAU = math.tau
INK = "#26211f"


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


@lru_cache(4096)
def rgb(h, a=1.0):
    h = h.lstrip("#")
    return skia.Color4f(int(h[:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)


@lru_cache(4096)
def mix(a, b, k):
    p, q = ([int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)] for c in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * k):02x}" for x, y in zip(p, q))


def fill(col, a=1.0, blur=0, mode=None):
    p = skia.Paint(AntiAlias=True)
    p.setColor4f(rgb(col, a))
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if mode:
        p.setBlendMode(mode)
    return p


def stroke(col, w, a=1.0):
    p = fill(col, a)
    p.setStyle(skia.Paint.kStroke_Style)
    p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def curve(pts, closed=False, n=8):
    """점들을 지나는 부드러운 곡선 (Catmull-Rom)."""
    p = np.asarray(pts, float)
    if len(p) < 3:
        return p
    q = np.vstack([p[-1], p, p[:2]]) if closed else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    a, b, c, d = q[:-3], q[1:-2], q[2:-1], q[3:]
    t = np.linspace(0, 1, n, endpoint=False)[None, :, None]
    a, b, c, d = (x[:, None] for x in (a, b, c, d))
    out = .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
    out = out.reshape(-1, 2)
    return out if closed else np.vstack([out, p[-1]])


def oval(x, y, rx, ry, a0=0.0, a1=TAU, n=26, rot=0.0):
    a = np.linspace(a0, a1, n, endpoint=abs(a1 - a0) < TAU - 1e-6)
    px, py = np.cos(a) * rx, np.sin(a) * ry
    c, s = math.cos(rot), math.sin(rot)
    return np.stack([x + px * c - py * s, y + px * s + py * c], 1)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def _resample(p, step):
    d = np.hypot(*np.diff(p, axis=0).T)
    s = np.concatenate([[0], np.cumsum(d)])
    n = max(2, int(s[-1] / step) + 1)
    u = np.linspace(0, s[-1], n)
    return np.stack([np.interp(u, s, p[:, 0]), np.interp(u, s, p[:, 1])], 1), s[-1]


@lru_cache(2048)
def _noise(seed, n, smooth):
    r = np.random.default_rng(seed)
    k = max(2, n // smooth + 2)
    return np.interp(np.linspace(0, k - 1, n), np.arange(k), r.uniform(-1, 1, k))


def path(pts, closed=True):
    q = skia.Path()
    q.addPoly([skia.Point(float(x), float(y)) for x, y in pts], closed)
    return q


class Pen:
    """seed 를 바꾸면 같은 그림이 조금씩 떨려 손으로 그린 느낌이 난다."""

    def __init__(self, c, seed=0, u=1.0):
        self.c, self.seed, self.k, self.u = c, seed, 0, u      # u: 확대 배율(선 굵기 보정)

    def _s(self):
        self.k += 1
        return self.seed * 7919 + self.k * 13

    def line(self, pts, w=4.0, col=INK, closed=False, amp=1.5, a=1.0, double=True, smooth=False):
        s = self._s()
        p = curve(pts, closed) if smooth else np.asarray(pts, float)
        if closed:
            p = np.vstack([p, p[:1]])
        u = self.u
        p, total = _resample(p, 9 / u)
        n = len(p)
        if total < .5:
            return
        g = np.gradient(p, axis=0)
        ln = np.hypot(g[:, 0], g[:, 1]) + 1e-6
        nrm = np.stack([-g[:, 1] / ln, g[:, 0] / ln], 1)
        p = p + nrm * (_noise(s, n, 5) * amp / u)[:, None]
        wd = w / u * (.72 + .38 * _noise(s + 1, n, 6)) * .5
        if not closed:                      # 붓끝처럼 양 끝이 가늘어진다
            e = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / 2.5 + .3)
            wd = wd * e
        self.c.drawPath(path(np.vstack([p + nrm * wd[:, None], (p - nrm * wd[:, None])[::-1]])), fill(col, a))
        if double and total * u > 60:       # 복사 셀 특유의 겹선
            off = (_noise(s + 2, n, 9) * 2.4 + 1.2)[:, None] / u
            self.c.drawPath(path(p + nrm * off, False), stroke(col, w * .22 / u, .5 * a))

    def block(self, pts, col, dx=4, dy=3, a=1.0, smooth=False, closed=True):
        p = curve(pts, True) if smooth else np.asarray(pts, float)
        u = self.u
        self.c.drawPath(path(p + np.array([dx, dy]) / u), fill(col, a))

    def shape(self, pts, col=None, w=4.0, smooth=False, dx=4, dy=3, amp=1.5, line=INK, a=1.0):
        if col:
            self.block(pts, col, dx, dy, a, smooth)
        if w:
            self.line(pts, w, line, True, amp, 1.0, True, smooth)

    def hatch(self, x0, y0, x1, y1, n=8, w=2.0, slope=.5, col=INK, a=.6):
        for i in range(n):
            k = (i + .5) / n
            x = lerp(x0, x1, k)
            self.line([(x, y0), (x + (y1 - y0) * slope, y1)], w, col, a=a, double=False)

    def dry(self, x0, y0, x1, y1, col, n=16, a=.25, th=26):
        """마른 붓 자국."""
        r = np.random.default_rng(self._s())
        for _ in range(n):
            y, x = r.uniform(y0, y1), r.uniform(x0, x1)
            ln = r.uniform(.12, .4) * (x1 - x0)
            for j in range(4):
                yy = y + r.uniform(-th / 2, th / 2)
                q = [(x + r.uniform(0, 40), yy), (x + ln / 2, yy + r.uniform(-4, 4)), (min(x1, x + ln * r.uniform(.7, 1)), yy)]
                self.c.drawPath(path(curve(q), False), stroke(col, r.uniform(1.5, 7), a))


@lru_cache(None)
def paper():
    r = np.random.default_rng(3)
    big = r.normal(0, 1, (68, 120)).astype(np.float32)
    y, x = np.linspace(0, 66.9, H), np.linspace(0, 118.9, W)
    yi, xi = y.astype(int), x.astype(int)
    fy, fx = (y - yi)[:, None], (x - xi)[None]
    b = lambda i, j: big[yi + i][:, xi + j]
    cloud = (b(0, 0) * (1 - fy) + b(1, 0) * fy) * (1 - fx) + (b(0, 1) * (1 - fy) + b(1, 1) * fy) * fx
    n = (247 + cloud * 2.4 + r.normal(0, 5, (H, W))).clip(200, 255).astype(np.uint8)
    px = np.dstack([n, (n * .992).astype(np.uint8), (n * .965).astype(np.uint8), np.full_like(n, 255)])
    return skia.Image.fromarray(px.copy(), colorType=skia.kRGBA_8888_ColorType)
