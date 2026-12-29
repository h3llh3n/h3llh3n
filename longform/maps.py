"""실제 해안선(Natural Earth, 퍼블릭 도메인)으로 그리는 지도와 깃발."""
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
import skia

from .ink import H, INK, W, Pen, clamp, curve, ease, fill, lerp, mix, oval, path, stroke

BLUE, RED, CREAM, GOLD = "#34507e", "#b8453a", "#efe4c8", "#d8a843"
EMPIRE = {"France", "Belgium", "Netherlands", "Luxembourg"}
SWAY = {"Spain", "Germany", "Italy", "Switzerland", "Poland", "Croatia", "Slovenia"}
VIEWS = {   # 중심 경도, 위도, 1도당 픽셀
    "map_europe": (13, 52.5, 32), "map_west": (9, 47, 44), "map_corsica": (8.4, 43.2, 118), "map_empire": (13, 49.0, 36),
    "map_russia": (30.6, 55.2, 92), "map_med": (17.5, 38.6, 41), "map_atlantic": (3, 17, 10.4), "map_south": (9.2, 46.0, 92),
    "map_levant": (38, 32.4, 72), "map_holy": (35.6, 32.3, 235), "map_crusade": (20, 41, 32),
    "map_eastasia": (129.5, 36.2, 78), "map_korea": (127.8, 36.0, 118), "map_namhae": (127.7, 34.75, 330), "map_uldolmok": (126.55, 34.52, 900),
    "map_colonies": (-76, 38.6, 66), "map_delaware": (-75.2, 40.4, 260), "map_ocean": (-38, 42, 19),
    "map_france": (2.6, 47.6, 104),
    "map_nile": (32.4, 27.0, 72), "map_iraq": (38.6, 32.0, 62), "map_japan": (137.6, 37.0, 58), "map_ezo": (141.6, 40.6, 110), "map_kanto": (140.1, 35.6, 420),
    "map_danube": (17.4, 47.9, 190), "map_gulf": (51.2, 27.6, 82), "map_wright": (-79.8, 38.0, 118), "map_jeju": (127.6, 36.0, 118),
    "map_cherokee": (-90.0, 35.2, 78), "map_appalachia": (-85.2, 34.9, 190),
}
TINT = {   # 지도별로 색을 달리할 나라
    "map_levant": {"Egypt": "#dcb873", "Syria": "#d9a86a"}, "map_eastasia": {"South Korea": "#d9a86a", "North Korea": "#d9a86a", "Japan": "#b9c3c4"},
    "map_korea": {"Japan": "#b9c3c4"}, "map_namhae": {"Japan": "#b9c3c4"},
    "map_colonies": {"United States of America": "#dcc490"}, "map_ocean": {"United Kingdom": "#d9a08c", "United States of America": "#dcc490"},
    "map_danube": {"Austria": "#dcb873", "Hungary": "#c9c08a"}, "map_gulf": {"Iraq": "#dcb873", "Bahrain": "#d08a5c", "Oman": "#cfa86a"}, "map_wright": {"United States of America": "#dcc490"},
    "map_jeju": {"South Korea": "#dcc490", "North Korea": "#dcc490"},
    "map_nile": {"Egypt": "#dcb873"}, "map_iraq": {"Iraq": "#dcb873", "Egypt": "#dcb873"}, "map_japan": {"Japan": "#dcb07a"}, "map_ezo": {"Japan": "#dcb07a"}, "map_kanto": {"Japan": "#dcc490"},
    "map_cherokee": {"United States of America": "#dcc490"}, "map_appalachia": {"United States of America": "#dcc490"},
    "map_france": {"France": "#dcc490", "United Kingdom": "#d9a08c"},
}


@lru_cache(None)
def world():
    d = json.loads((Path(__file__).parent / "world.json").read_text("utf-8"))
    return {k: [np.array(q) for q in v] for k, v in d.items()}


def merc(lat):
    return np.degrees(np.log(np.tan(np.pi / 4 + np.radians(lat) / 2)))


def project(view, lon, lat):
    a, b, k = VIEWS[view]
    return W / 2 + (np.asarray(lon) - a) * k, H / 2 - 20 - (merc(np.asarray(lat, float)) - merc(b)) * k


def paint(p, view):
    p.c.drawRect(skia.Rect(-110, -70, W + 110, H + 70), fill("#86abae"))
    p.dry(-110, -70, W + 110, H + 70, "#a9c6c2", 34, .35, 40)
    inside = []
    for name, polys in world().items():
        for q in polys:
            x, y = project(view, q[:, 0], q[:, 1])
            if x.max() < -150 or x.min() > W + 150 or y.max() < -110 or y.min() > H + 110:
                continue
            col = TINT.get(view, {}).get(name, "#e6d6ac")
            if view == "map_empire":
                cx, cy = q[:, 0].mean(), q[:, 1].mean()
                if name in EMPIRE and cy > 40:
                    col = "#7d93b8"
                elif name in SWAY and cy > 41 or (name == "Spain" and cy > 38.5) or (name == "Italy" and cx > 11 and cy > 38.5):
                    col = "#b9c3c4"
            elif view == "map_corsica" and name == "France" and q[:, 1].mean() < 43 and q[:, 0].mean() > 8:
                col = "#d98a5c"
            elif view == "map_russia" and name == "Russia":
                col = "#dcc490"
            inside.append((np.stack([x, y], 1), col))
    for q, col in inside:
        p.c.drawPath(path(q + 5), fill("#5f8a90", .5))
    for q, col in inside:
        p.c.drawPath(path(q), fill(col))
        p.c.drawPath(path(q), stroke(col, 2.5))
    for q, col in inside:                           # 해안선과 국경을 잉크로
        q = np.clip(q, -400, 2400)
        keep = q[np.concatenate([[True], np.hypot(*np.diff(q, axis=0).T) > 1.2])]
        if len(keep) > 2:
            p.line(keep, 2.6, closed=True, amp=.9, a=.8 if view in ("map_corsica", "map_med", "map_atlantic") else .55, double=False)
    p.c.drawRect(skia.Rect(0, 0, W, H), stroke("#6d5a44", 1, .3))
    if view == "map_atlantic":
        return
    x, y = 190, 850                                 # 방위표
    p.shape([(x, y - 74), (x + 15, y), (x, y + 74), (x - 15, y)], CREAM, 3)
    p.shape([(x, y - 74), (x + 15, y), (x, y)], RED, 2.4, dx=0, dy=0)
    p.line([(x - 48, y), (x + 48, y)], 3)


# ---- 깃발
def _stripes(c, cols, vertical):
    n = len(cols)
    for i, col in enumerate(cols):
        c.drawRect(skia.Rect(300 * i / n, 0, 300 * (i + 1) / n, 200) if vertical else skia.Rect(0, 200 * i / n, 300, 200 * (i + 1) / n), fill(col))


@lru_cache(None)
def flag_image(kind):
    s = skia.Surface(300, 200)
    c = s.getCanvas()
    if kind == "france":
        _stripes(c, (BLUE, CREAM, RED), True)
    elif kind == "russia":
        _stripes(c, (CREAM, BLUE, RED), False)
    elif kind == "austria":
        _stripes(c, ("#2f2c2b", GOLD), False)
    elif kind == "prussia":
        _stripes(c, ("#2f2c2b", CREAM, "#2f2c2b"), False)
    elif kind == "genoa":
        c.drawColor(skia.Color(239, 228, 200))
        c.drawRect(skia.Rect(125, 0, 175, 200), fill(RED))
        c.drawRect(skia.Rect(0, 75, 300, 125), fill(RED))
    elif kind == "bourbon":
        c.drawColor(skia.Color(239, 228, 200))
        for x, y in ((60, 50), (150, 50), (240, 50), (105, 110), (195, 110), (150, 165)):
            for dx, r in ((-12, 7), (0, 9), (12, 7)):
                c.drawOval(skia.Rect(x + dx - r * .6, y - 18 - r * .4, x + dx + r * .6, y + 6), fill(GOLD))
            c.drawRect(skia.Rect(x - 15, y + 4, x + 15, y + 9), fill(GOLD))
            c.drawOval(skia.Rect(x - 5, y + 6, x + 5, y + 22), fill(GOLD))
    elif kind == "fleur":                   # 중세 프랑스 왕가
        c.drawColor(skia.Color(52, 80, 126))
        for x, y in ((75, 60), (225, 60), (150, 150)):
            for dx, r in ((-18, 10), (0, 14), (18, 10)):
                c.drawOval(skia.Rect(x + dx - r * .6, y - 30 - r * .5, x + dx + r * .6, y + 10), fill(GOLD))
            c.drawRect(skia.Rect(x - 24, y + 6, x + 24, y + 13), fill(GOLD))
            c.drawOval(skia.Rect(x - 7, y + 8, x + 7, y + 32), fill(GOLD))
    elif kind == "england":
        c.drawColor(skia.Color(239, 228, 200))
        c.drawRect(skia.Rect(130, 0, 170, 200), fill(RED))
        c.drawRect(skia.Rect(0, 80, 300, 120), fill(RED))
    elif kind == "jerusalem":               # 예루살렘 왕국
        c.drawColor(skia.Color(239, 228, 200))
        for x, y, r in ((150, 100, 60), (85, 45, 17), (215, 45, 17), (85, 155, 17), (215, 155, 17)):
            for w, h in ((r, r * .22), (r * .22, r)):
                c.drawRect(skia.Rect(x - w, y - h, x + w, y + h), fill(GOLD))
    elif kind == "ayyubid":                 # 노란 깃발
        c.drawColor(skia.Color(216, 168, 67))
        c.drawRect(skia.Rect(14, 14, 286, 186), stroke("#8a5a2a", 7))
    elif kind == "usa":                     # 별 13개
        for i in range(13):
            c.drawRect(skia.Rect(0, 200 * i / 13, 300, 200 * (i + 1) / 13), fill(CREAM if i % 2 else RED))
        c.drawRect(skia.Rect(0, 0, 130, 200 * 7 / 13), fill(BLUE))
        for i in range(13):
            a = i * math.tau / 13
            c.drawCircle(65 + math.cos(a) * 36, 54 + math.sin(a) * 36, 6, fill(CREAM))
    elif kind == "britain":
        c.drawColor(skia.Color(52, 80, 126))
        for w, col in ((46, CREAM), (18, RED)):
            c.drawLine(0, 0, 300, 200, stroke(col, w))
            c.drawLine(0, 200, 300, 0, stroke(col, w))
        for w, col in ((68, CREAM), (40, RED)):
            c.drawRect(skia.Rect(150 - w / 2, 0, 150 + w / 2, 200), fill(col))
            c.drawRect(skia.Rect(0, 100 - w / 2, 300, 100 + w / 2), fill(col))
    return s.makeImageSnapshot()


def flag(c, kind, x, y, w, t, pole=True):
    """(x, y) 는 깃발 왼쪽 위. 깃대에 매여 펄럭인다."""
    t = math.floor(t * 12) / 12
    h, n, img = w * 2 / 3, 24, flag_image(kind)
    off = lambda q: math.sin(q * 6.5 - t * 5.5) * w * .045 * min(1, q * 2.5)
    if pole:
        Pen(c, 3).line([(x - 6, y + h * 2.1), (x - 6, y - 16)], max(5, w * .035), "#6f4e38")
    for i in range(n):
        a, b = i / n, (i + 1) / n
        c.drawImageRect(img, skia.Rect(300 * a, 0, 300 * b, 200), skia.Rect(x + w * a, y + off(a), x + w * b + 1, y + h + off(a)),
                        skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
        sh = math.cos(a * 6.5 - t * 5.5)
        if sh > 0:
            c.drawRect(skia.Rect(x + w * a, y + off(a), x + w * b + 1, y + h + off(a)), fill("#1e1712", .16 * sh))
    e = [(x + w * i / n, y + off(i / n)) for i in range(n + 1)]
    Pen(c, int(t * 6) % 3).line(e + [(a, b + h) for a, b in e[::-1]], max(3, w * .018), closed=True, amp=.8, double=False)


# ---- 지도 위 움직이는 표시
def marker(c, x, y, name, k, font, big=False, side=1):
    if k <= 0:
        return
    r = (13 if big else 9) * (1 + .6 * (1 - ease(k)))
    p = Pen(c, 7)
    p.shape(oval(x, y, r, r, n=14), RED, 3, dx=2, dy=2)
    f = font(40 if big else 32)
    w = f.measureText(name)
    tx = x + 24 if side > 0 else x - 24 - w
    ty = y + 11
    c.drawRoundRect(skia.Rect(tx - 10, ty - f.getSize() * .95, tx + w + 10, ty + f.getSize() * .35), 8, 8, fill("#f6eed8", .9 * ease(k)))
    c.drawString(name, tx, ty, f, fill(INK, ease(k)))


def route(c, view, pts, k, w0=8, w1=8, col=RED, dash=False):
    """pts: (경도, 위도[, 굵기]). k 만큼 그려진다."""
    if k <= 0:
        return None
    q = np.array([(p[0], p[1], p[2] if len(p) > 2 else lerp(w0, w1, i / max(1, len(pts) - 1))) for i, p in enumerate(pts)], float)
    x, y = project(view, q[:, 0], q[:, 1])
    m = curve(np.stack([x, y], 1), n=14)
    wd = np.interp(np.linspace(0, len(q) - 1, len(m)), np.arange(len(q)), q[:, 2])
    n = max(2, int(len(m) * ease(k)))
    m, wd = m[:n], wd[:n]
    if dash:
        for i in range(0, n - 4, 8):
            c.drawPath(path(m[i:i + 5], False), stroke(col, w0))
    else:
        g = np.gradient(m, axis=0)
        nr = np.stack([-g[:, 1], g[:, 0]], 1) / (np.hypot(*g.T)[:, None] + 1e-6)
        poly = np.vstack([m + nr * wd[:, None] / 2, (m - nr * wd[:, None] / 2)[::-1]])
        c.drawPath(path(poly), fill(col, .92))
        c.drawPath(path(poly), stroke(INK, 2.4, .8))
    d = m[-1] - m[max(0, n - 5)]
    a = math.atan2(d[1], d[0])
    s = max(16, wd[-1] * .5 + 13)
    tip = [(m[-1][0] + math.cos(a + b) * s * r, m[-1][1] + math.sin(a + b) * s * r) for b, r in ((0, 1.1), (2.3, 1), (-2.3, 1))]
    c.drawPath(path(tip), fill(col))
    c.drawPath(path(tip), stroke(INK, 2.6))
    return m[-1]
