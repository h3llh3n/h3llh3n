"""영상마다 새로 그리는 장면(custom/)에서 쓰는 붓과 소품. 배경은 장면마다 새로 짠다."""
import math
import random
import re
from functools import lru_cache
from pathlib import Path

import skia

from .scenes import (BOOKS, COAT, H, INK, SCARF, SKIN, TAU, W, _limb, _shelf, birds, clamp, cloud, ease, fill, glow, grass, hill,
                     hill_y, lerp, mix, motes, out_back, person, poly, rgb, sky, stars, stroke, walk_speed)

sin, cos, pi = math.sin, math.cos, math.pi


def step(t, a, d=1.0):
    """a 초부터 d 초 동안 0 -> 1."""
    return ease((t - a) / d)


def rect(c, x0, y0, x1, y1, col, r=0, a=1.0, w=0):
    c.drawRoundRect(skia.Rect(x0, y0, x1, y1), r, r, stroke(col, w, a) if w else fill(col, a))


def oval(c, x, y, rx, ry, col, a=1.0, blur=0, w=0):
    c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), stroke(col, w, a) if w else fill(col, a, blur))


def line(c, pts, col, w, a=1.0):
    c.drawPath(poly(pts), stroke(col, w, a))


def shape(c, pts, col, a=1.0, blur=0):
    c.drawPath(poly(pts, True), fill(col, a, blur))


def curve(pts):
    """점들을 부드럽게 잇는다."""
    p = skia.Path()
    p.moveTo(*pts[0])
    for a, b in zip(pts[1:], pts[2:]):
        p.quadTo(*a, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    p.lineTo(*pts[-1])
    return p


def grad(c, x0, y0, x1, y1, *cols, r=0):
    p = skia.Paint(AntiAlias=True, Dither=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [rgb(k).toColor() for k in cols]))
    c.drawRoundRect(skia.Rect(x0, y0, x1, y1), r, r, p)


def shade(c, x, y, rx, ry, a=.35):
    oval(c, x, y, rx, ry, "#0c0716", a, blur=10)


@lru_cache(None)
def _font(size):
    return skia.Font(skia.Typeface.MakeFromFile(str(Path(__file__).parent / "assets/fonts/GowunBatang-Bold.ttf")), size)


# 그림 속 한국어 글자. 영어로 만드는 007편부터는 새 장면의 글자도 여기에 있어야 한다
SIGNS = {"월": "M", "화": "T", "수": "W", "목": "T", "금": "F", "토": "S", "일": "S", "회의": "meeting", "약속": "dinner", "마감": "deadline", "장보기": "shopping", "전화": "call",
         "운동": "workout", "언제?": "when?", "1등": "1st", "어제": "yesterday", "오늘": "today", "하나 더": "one more", "질문 있나요?": "Any questions?",
         "비가 온다": "It's raining", "난 끝났다": "I'm finished", "답장이 늦다": "Late reply", "날 싫어한다": "hates me", "사실": "Fact", "내 생각": "Thought",
         "실패": "FAILED", "이쪽": "THIS WAY", "거절": "REJECTED", "배운 점": "Lesson", "나": "me", "해볼 일 하나": "One thing to try"}


def sign(s):
    if s in SIGNS:
        return SIGNS[s]
    if m := re.fullmatch(r"(\d+)시간", s):
        return f"{m[1]} hours"
    return s


def text(c, s, x, y, size, col, a=1.0):
    wide = _font(size).measureText(s)
    if s != (s := sign(s)):                     # 영어가 길면 원래 자리의 1.35배 안으로 줄인다
        while size > 20 and _font(size).measureText(s) > max(wide * 1.35, size * 1.5):
            size -= 1
    f = _font(size)
    if 0 in f.textToGlyphs(s):
        raise ValueError(f"글꼴에 없는 글자: {s}")
    c.drawString(s, x - f.measureText(s) / 2, y + size * .35, f, fill(col, a))


def room(c, top, bottom, floor, y=1480, boards=True):
    grad(c, 0, 0, W, y, top, bottom)
    grad(c, 0, y, W, H, floor, mix(floor, "#0a0612", .55))
    rect(c, 0, y - 16, W, y, mix(floor, "#ffffff", .12))
    if boards:
        for i in range(-6, 13):
            line(c, [(540 + (i - 3) * 130, y), (540 + (i - 3) * 330, H)], mix(floor, "#0a0612", .35), 4, .6)


def window(c, x, y, w, h, cols, frame="#8a6448", inner=None, cross=True, sill=True):
    c.save()
    c.clipRect(skia.Rect(x, y, x + w, y + h), True)
    grad(c, x, y, x + w, y + h, *cols)
    if inner:
        inner()
    c.restore()
    if cross:
        rect(c, x + w / 2 - 6, y, x + w / 2 + 6, y + h, frame)
        rect(c, x, y + h * .45, x + w, y + h * .45 + 10, frame)
    rect(c, x, y, x + w, y + h, frame, 6, w=20)
    if sill:
        rect(c, x - 34, y + h + 4, x + w + 34, y + h + 32, mix(frame, "#ffffff", .14), 6)


def shelves(c, x0, x1, y0, rows, gap=170, seed=1, wood="#6e4a3c", dark="#1c1730", dim=.25):
    rect(c, x0 - 18, y0 - gap, x1 + 18, y0 + (rows - 1) * gap + 18, mix(wood, dark, .55))
    for i in range(rows):
        y = y0 + i * gap
        for x, w, h, col in _shelf(seed * 100 + i, x0 + 6, x1 - 6, gap - 26):
            rect(c, x, y - h, x + w, y, mix(col, dark, dim), 3)
            rect(c, x + 4, y - h + 16, x + w - 4, y - h + 21, "#ffdf9c", a=.35)
        rect(c, x0 - 18, y, x1 + 18, y + 16, wood)


def book(c, x, y, w, t, flips=(), cover="#8c3f3f", paper="#fff3d6", seed=1, tilt=0, lines=9, s=.62):
    """펼친 책. (x, y) 는 책등의 가운데, w 는 한쪽 너비. flips 는 책장이 넘어가기 시작하는 시각들."""
    h = w * 1.16 * s
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    sk = w * .13

    def page(q, col, ink, back=False):
        """q=0 오른쪽에 펼쳐짐, q=1 왼쪽."""
        ang = pi * q
        tx, lift = cos(ang) * w, sin(ang) * w * .62
        bow = w * (.09 + .2 * sin(ang))
        near = tx + (sk if tx >= 0 else -sk) * abs(cos(ang))
        p = skia.Path()
        p.moveTo(0, -h / 2)
        p.quadTo(tx * .45, -h / 2 - lift * .55 - bow, tx, -h / 2 - lift)
        p.lineTo(near, h / 2 - lift)
        p.quadTo(near * .45, h / 2 - lift * .55 - bow, 0, h / 2)
        p.close()
        c.drawPath(p, fill(col))
        if ink and abs(cos(ang)) > .25:
            r = random.Random(ink)
            for i in range(lines):
                k = (i + 1.3) / (lines + 1.4)
                e = lerp(tx, near, k)
                yy = lerp(-h / 2, h / 2, k)
                end = r.uniform(.72, .9) if (i % 5) == 4 else .9
                q0, q1 = (.12, end) if tx > 0 else (.9, 1 - end + .02)
                pt = lambda m: (e * m, yy - lift * m - bow * 1.9 * m * (1 - m))
                c.drawPath(curve([pt(lerp(q0, q1, j / 6)) for j in range(7)]), stroke("#8a7358", max(2, w * .012), .55 * abs(cos(ang))))
        c.drawPath(p, stroke(mix(col, "#6b4a35", .45), 2, .6))

    b = w * .05
    shape(c, [(-w - b, -h / 2 - b), (w + b, -h / 2 - b), (w + sk + b * 1.4, h / 2 + b * 1.5), (-w - sk - b * 1.4, h / 2 + b * 1.5)], cover)
    for i in range(3):                  # 겹친 책장
        c.save()
        c.translate(0, (3 - i) * w * .014)
        page(0, mix(paper, "#b89f78", .18 * (3 - i)), 0)
        page(1, mix(paper, "#b89f78", .18 * (3 - i)), 0)
        c.restore()
    n = sum(t > f + .45 for f in flips)
    page(0, paper, seed * 10 + sum(t > f for f in flips) + 1)
    page(1, paper, seed * 10 + n)
    for f in flips:
        q = (t - f) / .95
        if 0 < q < 1:
            page(ease(q), mix(paper, "#e8cf9f", .35 * sin(pi * q)), seed * 7 + int(f * 10))
    line(c, [(0, -h / 2), (0, h / 2)], "#a98a62", 4, .6)
    c.restore()


def mug(c, x, y, t, s=1.0, col="#d98a5c"):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    oval(c, 46, -38, 24, 24, col, w=12)
    grad(c, -44, -84, 44, 0, mix(col, "#ffffff", .15), mix(col, INK, .2), r=14)
    oval(c, 0, -82, 44, 10, mix(col, INK, .45))
    for i in (-1, 0, 1):
        c.drawPath(curve([(i * 20 + sin(t * 1.6 + i + j * .8) * 9, -96 - j * 24) for j in range(5)]), stroke("#ffffff", 7, .22))
    c.restore()


def lamp(c, x, y, t, s=1.0, col="#d9a05c", on=1.0):
    """책상 스탠드. (x, y) 는 받침."""
    line(c, [(x, y), (x - 20 * s, y - 170 * s), (x + 60 * s, y - 280 * s)], "#4a3a48", 11 * s)
    oval(c, x, y, 62 * s, 14 * s, "#4a3a48")
    if on:
        glow(c, x + 96 * s, y - 200 * s, 620 * s, "#ffc977", (.62 + .02 * sin(t * 6)) * on)
    shape(c, [(x + 30 * s, y - 310 * s), (x + 92 * s, y - 316 * s), (x + 156 * s, y - 226 * s), (x + 22 * s, y - 214 * s)], col)
    oval(c, x + 90 * s, y - 219 * s, 66 * s, 13 * s, "#fff0c0" if on else "#5a4a50")


def bubble(c, x, y, rx, ry, tail, col="#fffaf0", a=1.0, thought=False):
    if a <= 0:
        return
    if thought:
        for i in range(9):
            q = TAU * i / 9
            oval(c, x + cos(q) * rx * .72, y + sin(q) * ry * .66, rx * .42, ry * .5, col, a)
        oval(c, x, y, rx * .8, ry * .8, col, a)
        for i, k in enumerate((.35, .62, .85)):
            oval(c, lerp(x, tail[0], k + .1), lerp(y + ry * .6, tail[1], k), 22 - i * 6, 19 - i * 5, col, a)
        return
    dx = clamp(tail[0] - x, -rx * .5, rx * .5)
    shape(c, [(x + dx - 26, y + ry * .7), (x + dx + 26, y + ry * .7), tail], col, a)
    rect(c, x - rx, y - ry, x + rx, y + ry, col, min(rx, ry) * .7, a)


def scribble(c, x, y, r, t, seed, col, w=6, a=1.0, turns=5):
    q = random.Random(seed)
    k = [q.uniform(.5, 1.1) for _ in range(40)]
    c.drawPath(curve([(x + cos(i * .9 + t * .7) * r * k[i], y + sin(i * 1.13 + t * .5) * r * .8 * k[-i - 1]) for i in range(turns * 7)]), stroke(col, w, a))


def hand(c, x, y, ang=0, s=1.0, sleeve=COAT, tool=None, length=900):
    """화면 밖에서 들어온 손. (x, y) 는 손끝(펜 끝). ang 는 팔이 뻗어 나가는 방향(도, 0=오른쪽)."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    if tool == "pen":
        line(c, [(6, -4), (190, -96)], "#f2c14e", 17)
        line(c, [(0, 0), (22, -12)], INK, 9)
    c.translate(70 if tool else 0, -20 if tool else 0)
    line(c, [(170, 18), (length, 60)], sleeve, 124)
    line(c, [(158, -44), (166, 82)], mix(sleeve, "#ffffff", .25), 26)
    line(c, [(86, 14), (150, 18)], SKIN, 86)
    for i in range(4):
        line(c, [(64, -16 + i * 23), (22 - (i == 0) * 14, -14 + i * 21)], mix(SKIN, "#b97a56", .07 * i), 25)
    line(c, [(96, -24), (34, -38)], mix(SKIN, "#ffffff", .1), 25)
    c.restore()


def tree(c, x, y, s, t, leaf="#5bb07a", trunk="#5a3d36", seed=1, lush=1.0):
    r = random.Random(seed)
    line(c, [(x, y), (x + 4 * s, y - 190 * s)], trunk, 26 * s)
    for d in (-1, 1):
        line(c, [(x + 2 * s, y - 120 * s), (x + d * 70 * s, y - 210 * s)], trunk, 13 * s)
    for _ in range(16):
        q, m = r.uniform(0, TAU), r.uniform(.2, 1)
        rr = r.uniform(42, 74) * s * lush
        ox, oy, k = cos(q) * 105 * s * m, sin(q) * 85 * s * m, r.uniform(-.18, .2)
        if rr > 2:
            oval(c, x + ox + sin(t * 1.2 + q) * 4, y - 270 * s + oy, rr, rr * .9, mix(leaf, "#ffffff" if k > 0 else INK, abs(k)))


def plant(c, x, y, s, t, leaf="#5a9a72", pot="#c9774f", k=1.0):
    for i in range(7):
        a = (i - 3) * .3 + sin(t * 1.1 + i) * .03
        ln = (150 - abs(i - 3) * 16) * s * k
        x2, y2 = x + sin(a) * ln, y - 60 * s - cos(a) * ln
        p = skia.Path()
        p.moveTo(x, y - 60 * s)
        p.quadTo(x + sin(a - .35) * ln * .7, y - 60 * s - cos(a - .35) * ln * .7, x2, y2)
        p.quadTo(x + sin(a + .35) * ln * .7, y - 60 * s - cos(a + .35) * ln * .7, x, y - 60 * s)
        c.drawPath(p, fill(mix(leaf, "#ffffff" if i % 2 else INK, .12)))
    shape(c, [(x - 52 * s, y - 74 * s), (x + 52 * s, y - 74 * s), (x + 38 * s, y), (x - 38 * s, y)], pot)
    rect(c, x - 58 * s, y - 84 * s, x + 58 * s, y - 60 * s, mix(pot, "#ffffff", .15), 5)


def check_mark(c, x, y, s, k, col="#e2574c", w=12):
    if k > 0:
        pts = [(x - 26 * s, y), (x - 6 * s, y + 22 * s), (x + 34 * s, y - 30 * s)]
        m = min(1, k * 2.4)
        out = [pts[0], (lerp(pts[0][0], pts[1][0], m), lerp(pts[0][1], pts[1][1], m))]
        if k > .417:
            q = (k - .417) / .583
            out.append((lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q)))
        line(c, out, col, w * s)


def confetti(c, t, n=60, y0=200, y1=1800, seed=2, a=1.0):
    r = random.Random(seed)
    for i in range(n):
        x, y, sp, col = r.uniform(0, W), r.uniform(0, y1 - y0), r.uniform(130, 260), r.choice(("#ffd84d", "#ff7a59", "#8fc3d8", "#c9a4e0", "#9ad0a0"))
        c.save()
        c.translate(x + sin(t * 2 + i) * 30, y0 + (y + t * sp) % (y1 - y0))
        c.rotate(t * 200 + i * 50)
        c.scale(1, abs(sin(t * 4 + i)) + .2)
        rect(c, -11, -7, 11, 7, col, 2, a)
        c.restore()
