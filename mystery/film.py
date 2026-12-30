"""다큐멘터리 화면 도구: 빛과 그림자로 그리는 배경, 바다, 배, 사람. 모두 코드로 새로 그린다."""
import json
import math
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
import skia

W, H, FPS, BAR = 1920, 1080, 24, 118
ROOT = Path(__file__).resolve().parents[1]
INK, BONE, AMBER, BLOOD, TEAL = "#05080c", "#e9dfc8", "#e2a24a", "#a3231d", "#2c5560"
TAU = math.tau
sin, cos = math.sin, math.cos


def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k


def rgb(h, a=1.0):
    h = h.lstrip("#")
    return skia.Color4f(int(h[:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, clamp(a))


def mix(a, b, k):
    p, q = ([int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)] for c in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * k):02x}" for x, y in zip(p, q))


def fill(col, a=1.0, blur=0, mode=None):
    p = skia.Paint(AntiAlias=True)
    p.setColor4f(rgb(col, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if mode: p.setBlendMode(mode)
    return p


def stroke(col, w, a=1.0, blur=0):
    p = fill(col, a, blur)
    p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def poly(pts, closed=True):
    q = skia.Path(); q.addPoly([skia.Point(float(x), float(y)) for x, y in pts], closed); return q


def smooth(pts, closed=False, n=8):
    p = np.asarray(pts, float)
    q = np.vstack([p[-1], p, p[:2]]) if closed else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    a, b, c, d = (x[:, None] for x in (q[:-3], q[1:-2], q[2:-1], q[3:]))
    t = np.linspace(0, 1, n, endpoint=False)[None, :, None]
    o = (.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)).reshape(-1, 2)
    return o if closed else np.vstack([o, p[-1]])


def rect(c, x, y, w, h, col, a=1.0, r=0, blur=0): c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, fill(col, a, blur))
def line(c, pts, col, w=3, a=1.0, blur=0): c.drawPath(poly(pts, False), stroke(col, w, a, blur))
def shape(c, pts, col, a=1.0, blur=0): c.drawPath(poly(pts), fill(col, a, blur))


def vgrad(c, stops, y0=0, y1=H, x0=0, x1=W):
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [rgb(k).toColor() for _, k in stops], [s for s, _ in stops]))
    c.drawRect(skia.Rect(x0, y0, x1, y1), p)


def glow(c, x, y, r, col, a=1.0, mode=skia.BlendMode.kScreen):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [rgb(col, a).toColor(), rgb(col, a * .35).toColor(), rgb(col, 0).toColor()], [0, .35, 1]))
    p.setBlendMode(mode)
    c.drawRect(skia.Rect(x - r, y - r, x + r, y + r), p)


@lru_cache(None)
def face(): return skia.Typeface.MakeFromFile(str(ROOT / "shorts_factory/assets/fonts/GowunBatang-Bold.ttf"))
@lru_cache(64)
def font(s): f = skia.Font(face(), s); f.setSubpixel(True); return f


LANG = {}                                           # 다른 언어판이면 {"text": 화면 글자, "rules": 숫자가 든 글자}


def tr(s):
    """화면 글자를 그 언어로 바꾼다. (글, 크기 배율)"""
    if not LANG or not re.search("[가-힣]", s): return s, 1
    if s in LANG["text"]:
        v = LANG["text"][s]; return v if isinstance(v, tuple) else (v, 1)
    for p, q in LANG["rules"]:
        if re.fullmatch(p, s): return re.sub(p, q, s), 1
    raise KeyError(f"번역이 없는 화면 글자: {s}")


def text(c, s, x, y, size, col=BONE, a=1.0, align="c", shadow=0, track=0, blur=0):
    s, k = tr(s); size *= k
    f = font(size)
    ws = [f.measureText(ch) + track for ch in s] if track else None
    w = sum(ws) - track if track else f.measureText(s)
    x -= w / 2 if align == "c" else w if align == "r" else 0
    def put(dx, dy, p):
        if not track: c.drawString(s, x + dx, y + dy, f, p); return
        u = x
        for ch, k in zip(s, ws): c.drawString(ch, u + dx, y + dy, f, p); u += k
    if shadow: put(0, 3, fill("#000000", a * .85, shadow))
    put(0, 0, fill(col, a, blur))
    return w


@lru_cache(48)
def layer(fn, *a, w=W, h=H):
    """움직이지 않는 그림은 한 번만 그려 두고 쓴다."""
    s = skia.Surface(w, h); c = s.getCanvas(); fn(c, *a); return s.makeImageSnapshot()


def put(c, img, x=0, y=0, a=1.0):
    p = skia.Paint(); p.setAlphaf(clamp(a)); c.drawImage(img, x, y, skia.SamplingOptions(skia.FilterMode.kLinear), p)


# ---------------------------------------------------------------- 하늘과 바다
def _clouds(c, seed, col, n, a, y0, y1):
    r = np.random.default_rng(seed)
    for _ in range(n):
        x, y, s = r.uniform(-200, 2600), r.uniform(y0, y1), r.uniform(120, 420)
        for _ in range(7):
            c.drawOval(skia.Rect.MakeXYWH(x + r.uniform(-s, s), y + r.uniform(-s * .1, s * .1), s * r.uniform(.7, 1.5), s * r.uniform(.12, .28)), fill(col, a, 32))


def clouds(c, t, seed=1, col="#0a1118", n=26, a=.3, y0=60, y1=520, v=9): put(c, layer(_clouds, seed, col, n, a, y0, y1, w=2600), -200 - (t * v) % 400)


def sky(c, t, stops, moon=None, seed=1, cloud="#0a1118", ca=.3):
    vgrad(c, stops)
    if moon:
        x, y, r = moon
        glow(c, x, y, r * 7, "#9fc4c8", .5)
        c.drawCircle(x, y, r, fill("#e8eee2", .95, 2))
    clouds(c, t, seed, cloud, a=ca)


def wave_y(x, t, amp, k): return amp * (np.sin(x / 210 * k + t * .9) * .6 + np.sin(x / 97 * k - t * 1.3 + 1) * .3 + np.sin(x / 41 * k + t * 2.1) * .12)


def sea(c, t, y, cols=("#16323b", "#0f252d", "#0a1a21", "#060f14"), amp=14, glint=None, start=0):
    """앞으로 올수록 크고 어두운 물결"""
    x = np.arange(-40, W + 60, 20.)
    for i in range(start, len(cols)):
        q = y + i ** 1.35 * 62
        w = q + wave_y(x + i * 531, t * (1 - i * .08), amp * (.45 + i * .62), 1.5 - i * .22)
        shape(c, [*zip(x, w), (W + 60, H + 40), (-40, H + 40)], cols[i])
        line(c, list(zip(x, w)), mix(cols[i], "#a9cdd0", .35), 2 + i * .7, .45)
    if glint and start == 0:
        r = np.random.default_rng(5)
        for i in range(70):
            d = r.uniform(0, 1) ** 1.4
            s = (10 + 90 * d) * (.5 + .5 * sin(t * 1.7 + i * 2.1))
            gx, gy = glint + r.uniform(-1, 1) * (40 + 260 * d), y + 14 + d * 250
            if s > 4: line(c, [(gx - s, gy), (gx + s, gy)], "#cfe3dc", 2 + 2 * d, .32)


def rain(c, t, n=150, a=.22):
    r = np.random.default_rng(9)
    p = stroke("#b7ced2", 1.6, a)
    for x, y, v in zip(r.uniform(-100, W + 300, n), r.uniform(0, H, n), r.uniform(1300, 2100, n)):
        yy = (y + t * v) % (H + 100) - 50
        c.drawLine(x - yy * .16, yy, x - yy * .16 - 9, yy + 52, p)


def fog(c, t, y=560, a=.35, col="#8fb0b3"):
    put(c, layer(_clouds, 77, col, 20, .22, y - 60, y + 90, w=2600), -200 - (t * 24) % 420, 0, a)
    put(c, layer(_clouds, 78, col, 16, .2, y, y + 140, w=2600), -600 + (t * 15) % 520, 0, a)


# ---------------------------------------------------------------- 배와 사람
def ship(c, x, y, s=1.0, roll=0., t=0, torn=False, col="#05090c", rim="#5d8086", lamp=False, sails=1.0, sail=None):
    """두 돛대 범선(브리건틴). (x, y) 는 배 가운데 물에 닿는 곳"""
    sail = sail or mix(col, rim, .22)
    c.save(); c.translate(x, y); c.rotate(roll); c.scale(s, s)
    hull = smooth([(-300, -62), (-150, -44), (60, -44), (250, -70), (300, -88)], n=6)
    shape(c, [*hull, (262, -22), (225, 34), (-255, 34), (-292, -10)], col)
    line(c, hull, rim, 3, .8); line(c, [(-290, -34), (-140, -20), (70, -20), (268, -42)], rim, 2, .4)
    line(c, [(280, -84), (430, -138)], col, 9)                                     # 앞으로 뻗은 돛대
    for m, h in ((120, -505), (-95, -540)):
        line(c, [(m, -40), (m, h)], col, 9); line(c, [(m, -300), (m, h)], rim, 1.5, .5)
    rig = stroke(col, 2.2, .9)
    for a, b in (((120, -500), (428, -138)), ((120, -390), (350, -112)), ((-95, -535), (120, -500)), ((-95, -535), (-295, -62)), ((120, -500), (60, -44)), ((120, -500), (180, -52)), ((-95, -535), (-150, -44)), ((-95, -535), (-40, -44))):
        c.drawLine(*a, *b, rig)
    b = 14 + 5 * sin(t * 1.4)
    if sails > 0:
        c.save(); c.clipRect(skia.Rect(-600, lerp(-60, -620, sails), 600, 100))
        for i, (yy, w0, w1, h) in enumerate(((-485, 62, 76, 88), (-388, 80, 98, 100), (-278, 100, 116, 128))):   # 가로돛
            if torn and i == 1: continue
            q = [(120 - w0, yy), (120 + w0, yy), (120 + w1 + b, yy + h * .5), (120 + w1, yy + h)]
            low = [(120 + w1 * (1 - k / 4), yy + h + (12 if k % 2 else -6) * (3.2 if torn else 1) * (1 if 0 < k < 8 else 0)) for k in range(9)]
            shape(c, q + low + [(120 - w1 + b, yy + h * .5)], sail); line(c, [(120 - w0 - 12, yy), (120 + w0 + 12, yy)], col, 6)
        shape(c, [(-100, -440), (-100, -90), (-330, -84 + (0 if not torn else 14)), (-232 + b, -300), (-215, -470)], sail)                   # 뒤쪽 큰 돛
        if torn:
            shape(c, [(-240, -230), (-170, -262), (-190, -170), (-225, -120)], "#1b2f37")
        for p in (((130, -470), (415, -138), (262, -118 + b)), ((130, -360), (335, -112), (190, -100 + b))):
            if not torn or p[0][1] > -400: shape(c, p, sail, .9)
        c.restore()
    if lamp:
        glow(c, -270, -96, 120 + 8 * sin(t * 9), AMBER, .8); c.drawCircle(-270, -96, 6, fill("#ffe2a6"))
    c.restore()


def rowboat(c, x, y, s=1.0, roll=0, people=3, col="#05090c", rim="#5d8086", oars=True, t=0):
    c.save(); c.translate(x, y); c.rotate(roll); c.scale(s, s)
    for i in range(people):
        px = -100 + 200 * (i + .5) / people
        sm = .68 if people > 6 and i == 4 else 1
        shape(c, smooth([(px - 17, 2), (px - 15, -38 * sm), (px, -48 * sm), (px + 15, -38 * sm), (px + 17, 2)], n=5), col)
        c.drawCircle(px, -59 * sm, 12, fill(col)); c.drawArc(skia.Rect(px - 12, -59 * sm - 12, px + 12, -59 * sm + 12), 200, 110, False, stroke(rim, 2, .8))
    shape(c, smooth([(-150, -18), (-70, -4), (70, -4), (152, -20), (112, 30), (-108, 30)], True, 6), col); line(c, smooth([(-150, -18), (-70, -4), (70, -4), (152, -20)]), rim, 3, .8)
    if oars:
        for ox in (-40, 45):
            line(c, [(ox, -8), (ox - 95 + 22 * sin(t * 2.4), 44)], col, 6)
    c.restore()


def person(c, x, y, h, kind="man", col="#060a0d", rim=AMBER, side=1, a=1.0, arm=0.):
    """서 있는 사람의 그림자. (x, y) 는 발. 한쪽에 빛 테두리"""
    c.save(); c.translate(x, y); c.scale(h / 400 * side, h / 400)
    p = fill(col, a)
    if kind == "man":
        body = smooth([(-46, 0), (-50, -120), (-62, -230), (-58, -305), (-24, -330), (24, -330), (58, -305), (62, -230), (50, -120), (46, 0)], n=6)
    elif kind == "woman":
        body = smooth([(-98, 0), (-72, -110), (-34, -205), (-44, -290), (-20, -320), (20, -320), (44, -290), (34, -205), (72, -110), (98, 0)], n=6)
    else:
        body = smooth([(-78, 0), (-56, -120), (-40, -230), (-16, -262), (16, -262), (40, -230), (56, -120), (78, 0)], n=6)
    c.drawPath(poly(body), p)
    hy, r = (-366, 34) if kind == "man" else (-354, 32) if kind == "woman" else (-306, 46)
    c.drawOval(skia.Rect(-r * .88, hy - r, r * .88, hy + r * 1.05), p)
    if kind == "man":
        c.drawPath(poly([(-46, hy - 16), (56, hy - 16), (48, hy - 8), (-44, hy - 6)]), p); c.drawPath(poly(smooth([(-36, hy - 14), (-38, hy - 42), (0, hy - 52), (38, hy - 42), (36, hy - 14)])), p)
        if arm: c.drawPath(poly([(40, -290), (150, -290 - 60 * arm), (156, -270 - 60 * arm), (48, -245)]), p)
    elif kind == "woman":
        c.drawCircle(-20, hy - 24, 20, p)
    else:
        for q in (-40, 40): c.drawCircle(q, hy - 4, 15, p)
    n = len(body) // 2
    line(c, body[n + 2:-4], rim, 4, .85 * a); c.drawArc(skia.Rect(-r * .88, hy - r, r * .88, hy + r), -55, 105, False, stroke(rim, 4, .85 * a))
    c.restore()


# ---------------------------------------------------------------- 지도 (해안선: Natural Earth, 퍼블릭 도메인)
@lru_cache(None)
def world(): return [np.array(q) for v in json.loads((ROOT / "longform/world.json").read_text("utf-8")).values() for q in v]


def merc(lat): return np.degrees(np.log(np.tan(np.pi / 4 + np.radians(lat) / 2)))


def proj(v, lon, lat): return W / 2 + (np.asarray(lon, float) - v[0]) * v[2], H / 2 - (merc(np.asarray(lat, float)) - merc(v[1])) * v[2]


def _map(c, *v):
    vgrad(c, ((0, "#0d2028"), (1, "#081319")))
    for lon in range(-180, 181, 10):
        x = float(proj(v, lon, 0)[0]); c.drawLine(x, 0, x, H, stroke("#4d7680", 1, .28))
    for lat in range(-20, 76, 10):
        y = float(proj(v, 0, lat)[1]); c.drawLine(0, y, W, y, stroke("#4d7680", 1, .28))
    for q in world():
        x, y = proj(v, q[:, 0], q[:, 1])
        if x.max() < -50 or x.min() > W + 50 or y.max() < -50 or y.min() > H + 50: continue
        p = np.clip(np.stack([x, y], 1), -3000, 5000)
        c.drawPath(poly(p), fill("#1d3a40")); c.drawPath(poly(p), stroke("#7ea39f", 1.6, .55))


def route(c, v, pts, k, col=AMBER, w=5, dash=False, a=1.0):
    q = np.stack(proj(v, *np.array(pts, float).T), 1)
    q = smooth(q, n=24); m = max(2, int(len(q) * clamp(k))); q = q[:m]
    if dash:
        for i in range(0, m - 5, 9): line(c, q[i:i + 5], col, w, a)
    else: line(c, q, col, w * 3, .25 * a, 8); line(c, q, col, w, a)
    return q[-1]


def pin(c, x, y, t, col=BLOOD, k=1.0):
    if k <= 0: return
    for i in range(2):
        u = (t * .5 + i * .5) % 1; c.drawCircle(x, y, 12 + 60 * u, stroke(col, 3, (1 - u) * .8 * k))
    c.drawCircle(x, y, 10 * k, fill(col)); c.drawCircle(x, y, 4 * k, fill(BONE))


# ---------------------------------------------------------------- 마무리: 비네트, 필름 입자, 긁힘
@lru_cache(None)
def _vignette():
    y, x = np.mgrid[0:H // 4, 0:W // 4]
    d = np.hypot((x / (W / 4) - .5) * 1.05, (y / (H / 4) - .5) * 1.15)
    a = (np.clip((d - .28) / .45, 0, 1) ** 1.6 * 225).astype(np.uint8)
    return skia.Image.fromarray(np.dstack([a * 0, a * 0, a * 0, a]).copy(), colorType=skia.kRGBA_8888_ColorType)


@lru_cache(None)
def _grain(i):
    n = np.random.default_rng(i).normal(128, 21, (H // 2 + 60, W // 2 + 60)).clip(0, 255).astype(np.uint8)
    return skia.Image.fromarray(np.dstack([n, n, n, np.full_like(n, 255)]).copy(), colorType=skia.kRGBA_8888_ColorType)


def finish(c, t, dark=0., red=0.):
    lin = skia.SamplingOptions(skia.FilterMode.kLinear)
    if red > 0:
        c.drawRect(skia.Rect(0, 0, W, H), fill("#5a0d0d", .30 * red, mode=skia.BlendMode.kMultiply))
    c.drawImageRect(_vignette(), skia.Rect(0, 0, W // 4, H // 4), skia.Rect(0, 0, W, H), lin)
    if red > 0: c.drawImageRect(_vignette(), skia.Rect(0, 0, W // 4, H // 4), skia.Rect(0, 0, W, H), lin)
    f = int(t * 12); r = np.random.default_rng(f)
    p = skia.Paint(); p.setBlendMode(skia.BlendMode.kOverlay); p.setAlphaf(.34)
    ox, oy = r.integers(0, 60, 2)
    c.drawImageRect(_grain(f % 5), skia.Rect.MakeXYWH(int(ox), int(oy), W // 2, H // 2), skia.Rect(0, 0, W, H), lin, p)
    if r.random() < .10:
        x = r.uniform(0, W); c.drawLine(x, 0, x + r.uniform(-4, 4), H, stroke(BONE, 1.4, .16))
    if dark > 0: c.drawRect(skia.Rect(0, 0, W, H), fill("#000000", dark))
