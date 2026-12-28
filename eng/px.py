"""도트 그림 도구. 480x270 에 계단 현상 그대로 그리고 4배로 키운다."""
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SCALE = 480, 270, 30, 4
A = Path(__file__).parent / "assets"
INK, NIGHT, NAVY, BLUE, SKY, TEAL = "#080b16", "#10172c", "#1d2947", "#34508c", "#6fa8dc", "#2ec4b6"
AMBER, RED, CREAM, GRAY, STEEL, GREEN, ORANGE, SKIN, WHITE = "#ffb703", "#e63946", "#f1e9d2", "#8d99ae", "#c3ccd9", "#6bd968", "#f3722c", "#e8b48c", "#ffffff"
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c, str) else tuple(int(v) for v in c)


def mix(a, b, q):
    a, b, q = np.array(rgb(a)), np.array(rgb(b)), max(0, min(1, q))
    return tuple(int(v) for v in a + (b - a) * q)


def ease(q):
    q = max(0, min(1, q))
    return q * q * (3 - 2 * q)


def back(q):
    q = max(0, min(1, q)) - 1
    return 1 + 2.7 * q ** 3 + 1.7 * q * q


@lru_cache(None)
def font(size):
    return ImageFont.truetype(str(A / {9: "Galmuri9.ttf", 11: "Galmuri11.ttf", 12: "Galmuri11-Bold.ttf", 14: "Galmuri14.ttf"}[size]), {9: 10, 11: 12, 12: 12, 14: 15}[size])


@lru_cache(4000)
def mask(s, size, k):
    f = font(size)
    x0, y0, x1, y1 = f.getbbox(s)
    im = Image.new("1", (max(1, x1 + 1), max(1, f.size + 4)))
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    d.text((0, 0), s, 1, font=f)
    return im.resize((im.width * k, im.height * k), 0) if k > 1 else im


@lru_cache(64)
def dither(stops, h=H, w=W):
    """세로 색 단계를 디더링으로 잇는다. stops: ((위치, 색), ...)"""
    y = np.linspace(0, 1, h)[:, None]
    thr = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]
    pos, col = [p for p, _ in stops], np.array([rgb(c) for _, c in stops], np.uint8)
    lv = np.interp(y, pos, range(len(pos))) + thr * .999
    return col[np.clip(np.broadcast_to(lv, (h, w)).astype(int), 0, len(col) - 1)]


HEAT = ["#14213d", "#1f4e79", "#2a9d8f", "#8ab17d", "#e9c46a", "#f4a261", "#e76f51", "#e63946", "#ffffff"]


def heat(v, k=2):
    """값(0~1) 배열을 색 단계로 바꾸고 k 배로 키운다."""
    thr = np.tile(BAYER, (v.shape[0] // 4 + 1, v.shape[1] // 4 + 1))[:v.shape[0], :v.shape[1]]
    pal = np.array([rgb(c) for c in HEAT], np.uint8)
    im = pal[np.clip((v * (len(pal) - 1) + thr * .9).astype(int), 0, len(pal) - 1)]
    return Image.fromarray(im.repeat(k, 0).repeat(k, 1))


class G:
    def __init__(self):
        self.im = Image.new("RGB", (W, H))
        self.d = ImageDraw.Draw(self.im)
        self.shake = self.flash = self.glitch = self.mosaic = self.noise = 0
        self.flash_color = WHITE

    def sky(self, *stops):
        self.im.paste(Image.fromarray(dither(stops)))

    def rect(self, x, y, w, h, c, o=None):
        if w >= 1 and h >= 1:
            self.d.rectangle((int(x), int(y), int(x + w - 1), int(y + h - 1)), rgb(c) if c else None, rgb(o) if o else None)

    def line(self, pts, c, w=1):
        self.d.line([(int(a), int(b)) for a, b in pts], rgb(c), int(w))

    def poly(self, pts, c, o=None):
        self.d.polygon([(int(a), int(b)) for a, b in pts], rgb(c) if c else None, rgb(o) if o else None)

    def oval(self, x, y, rx, ry, c, o=None, w=1):
        if rx >= 1 and ry >= 1:
            self.d.ellipse((int(x - rx), int(y - ry), int(x + rx), int(y + ry)), rgb(c) if c else None, rgb(o) if o else None, w)

    def arc(self, x, y, r, a, b, c, w=1):
        self.d.arc((int(x - r), int(y - r), int(x + r), int(y + r)), a, b, rgb(c), w)

    def rrect(self, x, y, w, h, r, c, o=None, ow=1):
        if w >= 1 and h >= 1:
            self.d.rounded_rectangle((int(x), int(y), int(x + w), int(y + h)), int(r), rgb(c) if c else None, rgb(o) if o else None, ow)

    def width(self, s, size=11, k=1):
        return mask(s, size, k).width

    def text(self, s, x, y, c=CREAM, size=11, k=1, at="l", edge=None):
        if not s:
            return
        m = mask(s, size, k)
        x = int(x - (m.width / 2 if at == "c" else m.width if at == "r" else 0))
        y = int(y)
        if edge:
            for dx, dy in ((-k, 0), (k, 0), (0, -k), (0, k), (k, k)):
                self.im.paste(rgb(edge), (x + dx, y + dy), m)
        self.im.paste(rgb(c), (x, y), m)

    def tag(self, s, x, y, c=AMBER, tc=INK, size=11, k=1, q=1):
        """가운데 정렬 이름표. q 로 펼쳐진다."""
        w, h = self.width(s, size, k) + 10 * k, font(size).size * k + 7
        ww = w * min(1, q)
        if ww < 3:
            return
        self.rect(x - ww / 2 + 2, y + 2, ww, h, INK)
        self.rect(x - ww / 2, y, ww, h, c)
        if q > .85:
            self.text(s, x, y + 3, tc, size, k, "c")

    def arrow(self, x0, y0, x1, y1, c=AMBER, w=3):
        n = np.hypot(x1 - x0, y1 - y0)
        if n < 4:
            return
        u, v = (x1 - x0) / n, (y1 - y0) / n
        hd = min(n * .6, 3 + w * 1.6)
        bx, by = x1 - u * hd, y1 - v * hd
        self.line([(x0, y0), (bx, by)], c, w)
        self.poly([(x1, y1), (bx - v * hd * .75, by + u * hd * .75), (bx + v * hd * .75, by - u * hd * .75)], c)

    def dash(self, x0, y0, x1, y1, c, on=4, off=3, shift=0):
        n = np.hypot(x1 - x0, y1 - y0)
        for a in np.arange(-(shift % (on + off)), n, on + off):
            p, q = max(a, 0) / n, min(a + on, n) / n
            if q > p:
                self.line([(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p), (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q)], c)

    def light(self, x, y, r, dark=.25, rows=212):
        """손전등: 원 밖을 어둡게"""
        a = np.asarray(self.im).copy()
        yy, xx = np.mgrid[:rows, :W]
        d = np.hypot(xx - x, yy - y) / max(1, r) + (np.tile(BAYER, (rows // 4 + 1, W // 4))[:rows, :W] - .5) * .18
        k = np.where(d < .8, 1, np.where(d < 1, .6, dark))[..., None]
        a[:rows] = (a[:rows] * k).astype(np.uint8)
        self.im.paste(Image.fromarray(a))

    def out(self, t):
        a = np.asarray(self.im).copy()
        rng = np.random.default_rng(int(t * 15))
        if self.mosaic > 0:
            n = int(2 + self.mosaic * 22)
            yy, xx = np.arange(H) // n * n + n // 2, np.arange(W) // n * n + n // 2
            a = a[np.clip(yy, 0, H - 1)][:, np.clip(xx, 0, W - 1)]
            a = (a * (1 - .75 * self.mosaic)).astype(np.uint8)
        if self.shake > 0:
            dx, dy = (rng.integers(-1, 2, 2) * round(self.shake * 5)).tolist()
            a = np.roll(a, (dy, dx), (0, 1))
        if self.glitch > 0:
            for _ in range(int(3 + self.glitch * 12)):
                y, h = rng.integers(0, H - 12), rng.integers(2, 12)
                a[y:y + h] = np.roll(a[y:y + h], int(rng.integers(-40, 41) * self.glitch), 1)
            s = int(1 + self.glitch * 5)
            a[..., 0], a[..., 2] = np.roll(a[..., 0], s, 1), np.roll(a[..., 2], -s, 1)
        if self.noise > 0:
            m = rng.random((H // 2, W // 2)).repeat(2, 0).repeat(2, 1) < self.noise
            a[m] = (rng.random((H // 2, W // 2)).repeat(2, 0).repeat(2, 1)[m][:, None] * 220).astype(np.uint8)
        if self.flash > 0:
            a = (a + (np.array(rgb(self.flash_color)) - a) * min(1, self.flash)).astype(np.uint8)
        return a


# ---- 그림
def comet(g, x, y, k=1.0, body=STEEL, puff=0, win=True, dark=False):
    """옆에서 본 제트 여객기(왼쪽으로 난다). puff 만큼 배가 부푼다."""
    b, s, l = (NAVY, INK, NIGHT) if dark else (body, mix(body, INK, .35), mix(body, WHITE, .6))
    p = lambda a, c: (x + a * k, y + c * k)
    h = 9 + puff
    g.poly([p(50, -5), p(62, -30), p(74, -30), p(70, -3)], s)
    g.poly([p(48, -3), p(76, -11), p(82, -11), p(66, 0)], b)
    top = [(-78, 1), (-74, -4), (-64, -h * .8), (-46, -h), (30, -h), (58, -5), (76, -1)]
    bot = [(60, 5), (30, h), (-50, h), (-68, 7)]
    g.poly([p(*q) for q in top + bot], b)
    g.poly([p(-50, h - 1), p(30, h - 1), p(60, 4), p(20, h * .45), p(-60, h * .5)], s)
    g.line([p(-60, -h * .78), p(28, -h + 2)], l, max(1, k))
    g.poly([p(-22, 3), p(14, 2), p(44, 25), p(30, 25)], mix(b, INK, .15))
    g.poly([p(-12, 5), p(8, 5), p(6, 11), p(-10, 11)], INK)
    g.poly([p(-71, -4), p(-63, -8), p(-60, -4)], TEAL if not dark else INK)
    if win:
        for i in range(8):
            a, c = p(-46 + i * 10, -4)
            g.rect(a, c, max(2, 5 * k), max(2, 5 * k), INK if not dark else AMBER)


def clouds(g, t, y0, c, speed, seed=0, n=6, big=1.0):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = (rng.uniform(0, 620) + t * speed * rng.uniform(.8, 1.2)) % 620 - 70
        y = y0 + rng.uniform(-16, 16)
        for dx, dy, r in ((-18, 3, 9), (-6, -3, 13), (10, 0, 11), (22, 4, 7)):
            g.oval(x + dx * big, y + dy * big, r * big * 1.3, r * big * .75, c)


def person(g, x, y, t, talk=False, k=1, coat="#4a5a72", hair="#2b2118", glasses=True, look=0):
    """조사관 상반신 40x40 (왼쪽 위 기준)"""
    r = lambda a, b, w, h, c: g.rect(x + a * k, y + b * k, w * k, h * k, c)
    r(4, 30, 32, 10, coat); r(2, 34, 36, 6, coat)
    r(15, 28, 10, 8, CREAM); r(18, 30, 4, 10, RED); r(11, 29, 4, 11, mix(coat, INK, .35)); r(25, 29, 4, 11, mix(coat, INK, .35))
    r(16, 25, 8, 5, mix(SKIN, INK, .25))
    r(10, 9, 20, 17, SKIN); r(12, 26, 16, 1, SKIN); r(8, 15, 2, 5, SKIN); r(30, 15, 2, 5, SKIN); r(26, 10, 4, 15, mix(SKIN, INK, .15))
    r(9, 4, 22, 6, hair); r(12, 2, 17, 3, hair); r(9, 9, 3, 6, hair); r(28, 9, 3, 6, hair); r(12, 9, 6, 2, hair)
    blink = t % 3.7 < .13
    for a in (13, 22):
        r(a, 13, 5, 1, hair)
        if blink:
            r(a, 17, 5, 1, INK)
        else:
            r(a, 15, 5, 4, WHITE); r(a + 1 + look + (1 if a > 15 else 1), 16, 2, 3, INK)
    if glasses:
        for a in (12, 21):
            g.rect(x + a * k, y + 14 * k, 7 * k, 6 * k, None, INK)
        r(19, 16, 2, 1, INK)
    r(19, 18, 2, 3, mix(SKIN, INK, .3))
    o = talk and int(t * 9) % 3
    r(17, 23, 6, 1 + (o or 0), "#7a2e2e")


def glasslens(g, x, y, r, c=STEEL):
    g.line([(x + r * .7, y + r * .7), (x + r * 1.7, y + r * 1.7)], "#7a5230", 5)
    g.oval(x, y, r, r, None, c, 3)


def sparks(g, x, y, t, n=24, seed=1, v=80, c=(AMBER, WHITE, ORANGE), life=.9, grav=90):
    if 0 <= t < life:
        rng = np.random.default_rng(seed)
        for i in range(n):
            a, s = rng.uniform(0, 6.283), rng.uniform(.3, 1) * v
            g.rect(x + np.cos(a) * s * t, y + np.sin(a) * s * t + grav * t * t / 2, 2, 2, c[i % len(c)]) if rng.random() > t / life * .8 else None


def gauge(g, x, y, r, q, label="", c=RED):
    g.oval(x, y, r, r, CREAM, INK, 2)
    for a in np.linspace(-220, 40, 9):
        ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a))
        g.line([(x + ca * r * .75, y + sa * r * .75), (x + ca * r * .9, y + sa * r * .9)], INK)
    a = np.radians(-220 + 260 * q)
    g.line([(x, y), (x + np.cos(a) * r * .7, y + np.sin(a) * r * .7)], c, 2)
    g.rect(x - 1, y - 1, 3, 3, INK)
    if label:
        g.text(label, x, y + r + 3, CREAM, 9, at="c")
