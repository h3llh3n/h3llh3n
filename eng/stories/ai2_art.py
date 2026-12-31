"""AI 2부의 장면 (다큐멘터리, 도트 없음). 공용 그림은 semi1_art, ai1_art, 도구는 eng/film.py.
색 약속은 1부와 같다: 예는 금색, 아니요는 파란색, 가중치는 청록(더하기)과 분홍(빼기). 거꾸로 가는 탓(오차)은 붉은빛. 손글씨는 모두 새로 그린 것이다."""
from ..film import *
from ..film import F as CANVAS
from .semi1_art import WH, big, bust, chap, lab, lamp_room, note, solo
from .semi2_art import lever, likeness
from .ai1_art import MINUS, NO_, PLUS_, YES, cabinet, dot, knob, lab_winter, net, plane

DOC = True
ERR = "#ff5a5f"

# ---- 손글씨 숫자: 0~1 상자 안의 획. 같은 숫자의 다른 모양은 뒤에 a, b 를 붙인다
def arc(cx, cy, rx, ry, a, b, n=18):
    return [(cx + rx * cos(u), cy + ry * sin(u)) for u in np.linspace(a, b, n)]


DIG = {
    "0": [arc(.5, .5, .27, .42, -pi / 2, 1.5 * pi, 30)], "1": [[(.38, .2), (.54, .08), (.52, .92)]],
    "2": [arc(.5, .3, .25, .22, -pi, .5, 16) + [(.26, .9), (.78, .88)]], "2b": [arc(.5, .28, .25, .2, -pi, .6, 16) + [(.42, .74)] + arc(.34, .8, .1, .09, -.6, -2 * pi, 14) + [(.5, .86), (.82, .8)]],
    "3": [arc(.47, .29, .25, .2, -2.6, 1.4, 16) + arc(.47, .7, .28, .22, -1.4, 2.6, 16)],
    "4": [[(.36, .1), (.24, .56), (.78, .54)], [(.66, .3), (.62, .92)]], "4b": [[(.62, .92), (.64, .08), (.22, .62), (.82, .6)]],
    "5": [[(.74, .1), (.36, .12), (.32, .44)] + arc(.48, .66, .26, .24, -1.9, 2.4, 18)], "6": [[(.66, .08), (.4, .34)] + arc(.5, .68, .23, .23, -pi, pi, 24)],
    "7": [[(.24, .14), (.76, .12), (.42, .92)]], "7b": [[(.24, .14), (.76, .12), (.42, .92)], [(.34, .52), (.72, .5)]],
    "8": [arc(.5, .29, .19, .19, pi / 2, 2.5 * pi, 22) + arc(.5, .7, .24, .22, -pi / 2, 1.5 * pi, 24)], "9": [arc(.49, .32, .22, .22, 0, 2 * pi, 22) + [(.7, .36), (.6, .92)]],
    "49": [[(.43, .13), (.31, .3), (.27, .5), (.42, .55), (.67, .5)], [(.5, .09), (.68, .11), (.67, .5), (.61, .93)]],
}


def strokes(d, seed=0, j=1.0):
    """조금씩 다르게 기울고 흔들린 획"""
    r = np.random.default_rng(seed * 101 + sum(map(ord, d))); sl, sx, sy, ph = r.uniform(-.2, .12) * j, 1 + r.uniform(-.14, .14) * j, 1 + r.uniform(-.1, .08) * j, r.uniform(0, 6)
    return [[(.5 + (x - .5) * sx + sl * (.5 - y) + .014 * j * sin(y * 9 + ph), .5 + (y - .5) * sy + .014 * j * cos(x * 8 + ph)) for x, y in s] for s in DIG[d]]


def ink(g, d, x, y, h, c="#1c2440", w=None, seed=0, a=1.0, j=1.0, q=1.0):
    """손글씨 숫자 하나. x, y 는 가운데, q 는 쓴 만큼"""
    for s in strokes(d, seed, j):
        n = max(2, int(len(s) * q)); g.line([(x + (u - .5) * h, y + (v - .5) * h) for u, v in s][:n], c, w or h * .075, a, 0, len(s) > 4)


@lru_cache(200)
def grid(d, seed=0, n=16, dx=0.0, j=1.0):
    """숫자를 n x n 격자의 진하기(0~1)로"""
    c = (np.arange(n) + .5) / n; X, Y = np.meshgrid(c, c); m = np.full((n, n), 9.)
    for s in strokes(d, seed, j):
        p = np.array(s) * .86 + .07 + [dx, 0]
        for a, b in zip(p, p[1:]):
            v = b - a; u = np.clip(((X - a[0]) * v[0] + (Y - a[1]) * v[1]) / (v @ v + 1e-9), 0, 1); m = np.minimum(m, np.hypot(X - a[0] - u * v[0], Y - a[1] - u * v[1]))
    return np.clip(1.5 - m * n * .95, 0, 1)


def pix(g, m, x, y, s, a=1.0, c="#fff0c4", nums=False, neg=None, gap=2):
    """격자 그림. x, y 는 왼쪽 위, s 는 한 칸"""
    for r in range(m.shape[0]):
        for k in range(m.shape[1]):
            v = float(m[r, k]); f = mix("#152036", c if v >= 0 else neg or MINUS, min(1, abs(v))); g.rr(x + k * s, y + r * s, s - gap, s - gap, 2, f, a=a)
            if nums: g.hd(f"{int(round(v * 9))}", x + (k + .5) * s, y + r * s + s * .1, int(s * .6), "#10182a" if v > .55 else "#8fa0bb", "sub", "c", a, False)


def envelope(g, x, y, k, zp, seed=0, tilt=0.0, a=1.0):
    c = g.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(tilt)); c.scale(k, k)
    g.rr(-300, -170, 620, 360, 8, "#000000", a=.5 * a, soft=16); g.rr(-310, -180, 620, 360, 6, sh=lin((-310, -180), (310, 180), ["#fbf4e2", "#d6c8a6"]), a=a)
    g.rr(200, -156, 84, 100, 3, sh=lin((200, -156), (284, -56), ["#5f86c8", "#2f4a80"]), a=a, edge="#fff8e8", ew=4)
    for r in range(3): g.line([(210 - r * 34 + u * 6, -100 + 7 * sin(u * .8 + r)) for u in range(18)], "#3a3a44", 3, .55 * a)
    for r, w in enumerate((230, 280)): g.line([(-130 + u * w / 26, -20 + r * 46 + (9 - r) * sin(u * 1.7 + r * 2 + seed) * (.5 + .5 * sin(u * .7 + seed))) for u in range(27)], "#2a3560", 5, .85 * a, 0, True)
    for n, d in enumerate(zp): ink(g, d, -110 + n * 58, 108, 64, "#2a3560", 6, seed + n, a)
    c.restore()


ZIPS = [("1", "4", "2", "0", "7b"), ("9", "4b", "3", "0", "1"), ("6", "0", "2b", "8", "5"), ("3", "7", "4", "1", "9"), ("8", "5", "2", "6", "0")]


def mail(g, t, n=9, dim=0):
    lamp_room(g, t, "#33425c", False); g.poly([(0, 640), (1920, 560), (1920, 940), (0, 940)], sh=lin((0, 600), (0, 920), ["#2a3342", "#0a0d13"]))
    for r in range(3):
        y = 330 + r * 215; g.poly([(0, y + 80), (1920, y + 46), (1920, y + 96), (0, y + 134)], sh=lin((0, y + 50), (0, y + 134), ["#4a5464", "#12161d"]))
        for k in range(5): x = (k * 470 + t * (120 + 40 * r) + r * 190) % 2350 - 200; envelope(g, x, y - x * .018 + 4 * sin(t * 6 + k * 2 + r), .52, ZIPS[(k + r) % 5], k + r * 5, -1.2 + 3 * sin(k * 2 + r))
    if dim: g.c.drawPaint(K(Color=col("#05070c", dim)))


def open_(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: mail(g, t); g.shade("d", .8); note(g, "Illustration"); g.place("Buffalo, New York", "The 1980s", s - .3, 110, 720)
    elif i == 1:
        g.back("#2a2118", t=t); g.rr(660, 120, 600, 620, 8, "#000000", a=.5, soft=18); g.rr(650, 110, 600, 620, 6, sh=lin((650, 110), (1250, 730), ["#fbf4e2", "#d6c8a6"])); ink(g, "49", 950, 420, 500, "#2a3560", 30, 0, 1, 0, min(1, s / .7))
        d = L.d(1); [lab(g, m, x, 330, 210, "#ffd98a", kind="serif", a=ease((s - d * q) / .3)) for m, x, q in (("4?", 370, .48), ("9?", 1550, .72))]
    elif i == 2:
        g.back(t=t)
        for k in range(4):
            a = ease((s - L.d(2) * (.3 + k * .1)) / .3); w = (760, 680, 820, 700)[k]; g.rr(500, 180 + k * 140, 920, 106, 16, sh=lin((500, 0), (1420, 0), ["#22314a", "#0f192b"]), a=a, edge="#33456b"); g.rr(620, 224 + k * 140, w - 140, 18, 9, "#59709a", a=a); lab(g, str(k + 1), 560, 202 + k * 140, 46, "#ffd98a", a=a)
            if s > L.d(2) * .74 + k * .09: g.line([(600, 233 + k * 140), (1380, 233 + k * 140)], MINUS, 7, .9, .3)
    elif i == 3:
        g.back("#2a2118", t=t); d = L.d(3)
        for k, (p, q, u) in enumerate((("4", "4b", .02), ("7", "7b", .42), ("2", "2b", .7))):
            for n, z in enumerate((p, q)):
                a = ease((s - d * u - n * .55) / .35); x, y = 460 + k * 500, 260 + n * 330
                if a > 0: g.rr(x - 150, y - 145, 300, 300, 8, sh=lin((x - 150, y - 145), (x + 150, y + 155), ["#fbf4e2", "#d6c8a6"]), a=a); ink(g, z, x, y, 230, "#2a3560", 15, k, a, .5)
    elif i == 4:
        g.back("#2a2118", t=t); D_ = ("4", "7b", "2", "9", "4b", "3", "5", "7", "2b", "6", "8", "0")
        for k in range(50):
            a = ease((s - k * .04) / .3); x, y = 240 + k % 10 * 160, 190 + k // 10 * 140; g.rr(x - 62, y - 60, 124, 124, 6, "#efe5cc", a=a); ink(g, D_[(k * 7) % 12], x, y, 98, "#2a3560", 7, k, a) if a > 0 else None
    elif i == 5:
        g.back(t=t); Q = ("7b", "4", "2b", "9", "3"); u = s / .9; n = int(u); d = Q[n % 5]; m = grid(d, n); pix(g, m, 330, 170, 34); y = 170 + (s * 700 % 544); g.rr(320, y, 556, 6, 3, PLUS_); g.glow(600, y, 220, PLUS_, .35)
        g.arrow(960, 440, 1130, 440, "#59627a", 10); lab(g, d[0], 1440, 250, 330, "#ffd98a", kind="serif", a=ease((u % 1 - .25) / .2)); lab(g, "1989", 1440, 700, 60, "#aeb8c9")
    else: g.back("#1a1016", t=t); net(g, t, (5, 7, 7, 4), 300, 1500, 430, 100, 20, .55); g.glow(1500, 430, 240, ERR, .8); lab(g, "Who is to blame?", CX, 370, 140, "#ffd98a", kind="serif", a=ease((s - L.d(6) * .55) / .5))


def xor(g, t, on=(1, 0), mid=1.0, votes=1.0, x0=360, x1=1180, y=455, show=True, act=True):
    """스위치 둘, 숨은 뉴런 하나, 마지막 뉴런"""
    a, b = on; m = a and b; tot = a + b - 2 * m; yes = tot > .5; xm = (x0 + x1) / 2 + 10
    Y = (y - 180, y + 180)
    def flow(p, q, v, c, w): g.line([p, q], c, w, .3 + .6 * v, .5 * v); [g.glow(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, 34, "#ffffff", .7) for u in ((t * .7 + z / 3) % 1 for z in range(3))] if v and act else None
    for v, yy in zip(on, Y):
        flow((x0 + 60, yy), (x1 - 80, y + (yy - y) * .25), v * votes, PLUS_, 9)
        if mid > 0: g.line([(x0 + 60, yy), (xm - 56, y + (yy - y) * .1)], "#8fa0bb", 5, (.3 + .5 * v) * mid)
        lever(g, x0 - 20, yy, .95, v)
    if mid > 0:
        flow((xm + 62, y), (x1 - 90, y), (1 if m else 0) * votes, MINUS, 20); g.glow(xm, y, 200, GOLD, .7 * mid) if m else None
        g.oval(xm, y, 62, 62, sh=rad(xm - 20, y - 20, 95, ["#e8c070" if m else "#5f7fb8", "#6a4a14" if m else "#1c2a44"]), edge=GOLD if m else "#6f86ad", ew=5, a=mid)
    g.glow(x1, y, 260, GOLD, .5) if yes and show else None
    g.oval(x1, y, 90, 90, sh=rad(x1 - 28, y - 28, 135, ["#5f7fb8", "#1c2a44"]), edge=GOLD if yes and show else "#6f86ad", ew=6); lab(g, "+", x1, y - 76, 108, kind="serif")
    if show: g.line([(x1 + 96, y), (x1 + 190, y)], GOLD if yes else "#4a5a7a", 10, 1, .7 if yes else 0); g.bulb(x1 + 280, y - 20, 1.2, 1 if yes else 0); lab(g, "Yes" if yes else "No", x1 + 280, y + 150, 90, YES if yes else NO_, kind="serif")
    return yes


def recap(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#12263f" if i < 3 else "#101f3a", t=t)
    if i == 0:
        g.oval(CX + 60, 420, 110, 110, sh=rad(CX + 20, 380, 170, ["#5f7fb8", "#1c2a44"]), edge=GOLD, ew=7); lab(g, "+", CX + 60, 330, 130, kind="serif"); g.line([(CX + 175, 420), (1500, 420)], GOLD, 10, 1, .6)
        for k in range(3): y = 210 + k * 210; g.line([(560, y), (CX - 46, 420)], (PLUS_, MINUS, PLUS_)[k], 8 + 6 * sin(t * 1.4 + k * 2) ** 2, .8, .3); knob(g, 430, y, .72, 1.6 * sin(t * 1.3 + k * 2), k, .4 * (.5 + .5 * sin(t * 3 + k)))
        lab(g, "Weights", 430, 740, 48, "#aeb8c9", kind="serif", a=ease((s - 2) / .5))
    elif i == 1:
        plane(g); rng = np.random.default_rng(4)
        for k in range(26): yes = k % 2 == 0; u, v = rng.normal(.27 if yes else .73, .09), rng.uniform(.12, .88); u += (v - .5) * .22; dot(g, 560 + 800 * u, 160 + 600 * v, yes, 18)
        q = ease((s - .5) / .9); g.line([(872, 180), (872 + 176 * q, 180 + 560 * q)], WH, 8, 1, .7) if q > 0 else None
    elif i == 2:
        plane(g, 660, 170, 600, 560); [dot(g, x, y, v, 34) for x, y, v in ((760, 640, 0), (760, 260, 1), (1160, 640, 1), (1160, 260, 0))]; a = t * .8; g.line([(CX - 330 * cos(a), 450 - 270 * sin(a)), (CX + 330 * cos(a), 450 + 270 * sin(a))], MINUS, 9, 1, .6)
        lab(g, "Exactly one", 340, 380, 76, "#ffd98a", kind="serif", a=ease((s - L.d(2) * .5) / .4))
    elif i == 3:
        n = min(4, 1 + int(s / .55)); net(g, t, (4, 6, 6, 4)[:max(2, n)], 360, 360 + 400 * (max(2, n) - 1), 430, 105, 26)
    else: net(g, t, (4, 6, 6, 4), 260, 1220, 430, 105, 24, .7); lab(g, "How do you", 1570, 330, 76, kind="serif", a=ease((s - L.d(4) * .5) / .4)); lab(g, "train them?", 1570, 430, 76, "#ffd98a", kind="serif", a=ease((s - L.d(4) * .5) / .4))


def layer(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#101f3a", t=t)
    if i == 1: on = ((1, 0), (0, 1), (1, 1))[min(2, int(s / (L.d(1) / 3)))]; xor(g, t, on, ease(s / .6), 0, 460, 1360, show=False, act=False); lab(g, "Only when both are on", 920, 750, 56, "#ffd98a", kind="serif", a=ease((s - L.d(1) * .5) / .4))
    elif i == 2:
        d = L.d(2); xor(g, t, (1, 1), 1, 1, 460, 1360, show=False); [lab(g, m, x, y, 60, c, kind="serif", a=ease((s - d * q) / .3)) for m, x, y, q, c in (("+1", 900, 190, .36, PLUS_), ("+1", 900, 610, .42, PLUS_), ("-2", 1030, 366, .68, MINUS))]
    elif i == 3: xor(g, t, (1, 0) if s < L.d(3) * .36 else (1, 1))
    elif i == 4: n = int(s / .8) % 4; xor(g, t, ((0, 0), (1, 0), (0, 1), (1, 1))[n])
    elif i == 5:
        net(g, t, (3, 5, 3), 460, 1460, 420, 118, 36, .8); d = L.d(5)
        g.rr(840, 110, 240, 620, 40, "#f2b84b", a=.12 * ease(s / .5), edge=GOLD, ew=3, ea=.7 * ease(s / .5)); [lab(g, m, x, 750, 56, c, kind="serif", a=ease((s - q * d) / .4)) for m, x, q, c in (("Question", 460, .26, WH), ("Hidden", 960, .02, "#ffd98a"), ("Answer", 1460, .4, WH))]
    chap(g, L, 1, "The Hidden Layer")


def bowl(g, x, y, k, t, steam=True):
    if steam:
        for n in range(5): q = (t * .25 + n / 5) % 1; g.oval(x + 50 * sin(t + n * 2) * k, y - (60 + 200 * q) * k, (30 + 50 * q) * k, (26 + 40 * q) * k, "#e6eef8", a=.16 * sin(q * pi), soft=20)
    g.oval(x, y + 128 * k, 210 * k, 26 * k, "#000000", a=.5, soft=14); p = skia.Path(); p.moveTo(x - 190 * k, y); p.cubicTo(x - 170 * k, y + 150 * k, x + 170 * k, y + 150 * k, x + 190 * k, y); p.close()
    g.c.drawPath(p, K(AntiAlias=True, Shader=lin((x - 190 * k, 0), (x + 190 * k, 0), ["#8d99ac", "#f7fafd", "#aab4c4", "#59606e"], [0, .3, .7, 1]))); g.oval(x, y, 190 * k, 44 * k, "#eef3fa"); g.oval(x, y + 3 * k, 172 * k, 36 * k, sh=rad(x - 40 * k, y - 10 * k, 200 * k, ["#ffb35a", "#d8702a", "#8a3a14"]))
    for n in range(6): g.oval(x + 110 * cos(n * 1.9 + .3) * k, y + 3 * k + 20 * sin(n * 1.9 + .3) * k, 12 * k, 5 * k, ("#7fc46a", "#ffe0a0")[n % 2])


def hatp(g, x, y, k, t, hat, rim, seed=0):
    """요리하는 사람 그림자"""
    bust(g, x, y, k, t, rim, 1, seed)
    X = x + 4 * sin(t * .9 + seed) * k
    if hat: [g.oval(X + u * k, y - 372 * k + v * k, 48 * k, 44 * k, "#eef3fa") for u, v in ((-44, 0), (44, 0), (0, -24))]; g.rr(X - 62 * k, y - 366 * k, 124 * k, 70 * k, 6 * k, sh=lin((X - 62 * k, 0), (X + 62 * k, 0), ["#c4ccda", "#ffffff", "#aab4c4"]))


def shaker(g, x, y, k, a=0):
    c = g.c; c.save(); c.translate(x, y); c.rotate(a); g.rr(-44 * k, -60 * k, 88 * k, 150 * k, 14 * k, sh=lin((-44 * k, 0), (44 * k, 0), ["#aab8cc", "#f7fbff", "#8d9ab0"])); g.rr(-48 * k, -96 * k, 96 * k, 44 * k, 14 * k, sh=lin((-48 * k, 0), (48 * k, 0), ["#59606e", "#dfe6f0", "#454d5b"])); [g.oval(u * k, -80 * k, 5 * k, 5 * k, "#1b212b") for u in (-22, 0, 22)]; c.restore(); g.hd("SALT", x, y - 4 * k, int(30 * k), "#2a3448", "sub", "c", 1, False)


def pot(g, x, y, k, t):
    g.oval(x, y + 120 * k, 160 * k, 22 * k, "#ff7a2a", a=.5, soft=16); g.rr(x - 130 * k, y - 60 * k, 260 * k, 180 * k, 20 * k, sh=lin((x - 130 * k, 0), (x + 130 * k, 0), ["#454d5b", "#dfe6f0", "#7d8796", "#2d333f"], [0, .3, .65, 1])); g.oval(x, y - 60 * k, 130 * k, 28 * k, "#cfd8e6"); g.oval(x, y - 57 * k, 118 * k, 22 * k, "#c98a3a"); [g.rr(x + d * 150 * k - 20 * k, y - 20 * k, 40 * k, 22 * k, 8 * k, "#59606e") for d in (-1, 1)]


def chain(g, t, s, back=False, share=False):
    """식탁, 주방장, 육수, 소금"""
    X = (1600, 1170, 740, 310); lamp_room(g, t, "#33302c"); W_ = (0, .55, .3, .15); g.poly([(0, 640), (1920, 640), (1920, 940), (0, 940)], sh=lin((0, 640), (0, 900), ["#3a2a1e", "#0c0806"]))
    for k in range(3):
        a, b = X[k + 1] + 130, X[k] - 160; g.line([(a, 300), (b, 300)], "#59627a", 6, .8)
        if back:
            q = ease((s - .6 - k * .8) / .6); g.arrow(b, 300, b + (a - b) * q, 300, ERR, 12 if not share else 6 + 30 * W_[k + 1], 1) if q > 0 else None
    hatp(g, X[1], 640, .78, t, True, "#ffcf94", 1); pot(g, X[2], 540, 1.0, t); shaker(g, X[3], 520, 1.15); bowl(g, X[0], 520, .72, t)
    for k, m in enumerate(("Table", "Chef", "Stock", "Salt")): lab(g, m, X[k], 700, 54, WH, kind="serif")
    if share: [lab(g, m, X[k], 160 if k == 1 else 262, 90, "#ff9a9e", kind="serif", a=ease((s - 1 - k * .5) / .4)) for k, m in ((1, "55%"), (2, "30%"), (3, "15%"))]


def back_net(g, t, cols, x0, x1, y, gap, r, u, dim=1.0, fade=0.0, wrong=True):
    """끝에서 앞으로 되돌아가는 오차. u 0~1 은 돌아간 만큼, fade 는 앞쪽에서 옅어지는 정도"""
    n = len(cols); X = np.linspace(x0, x1, n); P_ = [[(X[c], y + (k - (m - 1) / 2) * gap) for k in range(m)] for c, m in enumerate(cols)]; w = u * (n - 1)
    for c in range(n - 1):
        d = n - 2 - c; f = max(0, min(1, w - d)); amp = (1 - fade) ** d
        for a, p in enumerate(P_[c]):
            for b, q in enumerate(P_[c + 1]):
                v = abs(sin(a * 2.3 + b * 3.7 + c * 1.9)); g.line([p, q], "#4a6288", .8 + 2.4 * v, .35 * dim)
                if f > 0: e = (q[0] + (p[0] - q[0]) * f, q[1] + (p[1] - q[1]) * f); g.line([q, e], ERR, (1 + 6 * v) * (.3 + .7 * amp), (.2 + .75 * v) * amp * dim, .25 * amp); g.glow(e[0], e[1], 26 * amp + 6, "#ffd0d0", .7 * v * amp) if f < 1 else None
    for c, ps in enumerate(P_):
        d = n - 1 - c; h = max(0, min(1, w - d + 1)) * (1 - fade) ** d if c < n - 1 else 1
        for k, p in enumerate(ps):
            v = (1 if c == n - 1 else .35 + .65 * abs(sin(k * 2.7 + c))) * h; g.glow(p[0], p[1], r * 3.2, ERR, .7 * v * dim) if v > .1 else None; g.orb(p[0], p[1], r, mix("#3a4d72", ERR, v))
    return P_


def blame(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: g.back("#1a1016", t=t)
    elif i == 1:
        lamp_room(g, t, "#33302c"); g.poly([(0, 600), (1920, 600), (1920, 940), (0, 940)], sh=lin((0, 600), (0, 900), ["#5a3d28", "#150d08"])); x = 1900 - 940 * ease(s / 1.4); bowl(g, x, 510, 1.25, t); lab(g, "Too salty!", 960, 150, 120, "#ff9a9e", kind="serif", a=ease((s - L.d(1) * .66) / .25))
    elif i == 2: chain(g, t, s); [lab(g, "?", x, 165, 120, GOLD, kind="serif", a=ease((s - L.d(2) * .62 - k * .25) / .3)) for k, x in enumerate((1170, 740, 310))]
    elif i == 3: chain(g, t, s, True)
    elif i == 4: chain(g, t, s + .9, True, True)
    else:
        g.back("#1a1016", t=t); d = L.d(i); u = min(1, max(0, (s - d * .3) / (d * .6))) if i == 5 else 1; back_net(g, t, (4, 6, 6, 6, 1), 300, 1500, 420, 104, 24, u); lab(g, "Error", 1690, 382, 70, "#ff9a9e", kind="serif", a=1 if i == 5 else 0)
        if i == 6: g.c.drawPaint(K(Color=col("#05070c", .55 * ease((s - 1.4) / .5)))); big(g, "Backpropagation", 340, 180, a=ease((s - L.d(6) * .5) / .5))
        else: g.arrow(1500, 780, 1500 - 1100 * u, 780, ERR, 9) if u > .05 else None
    if i in (2, 3, 4): note(g, "Example numbers" if i == 4 else "Illustration")
    chap(g, L, 2, "Sharing the Blame")


HX = np.linspace(0, 1920, 97)
def hill(x): u = np.asarray(x) / 1920; return 250 + 470 * (1 - np.exp(-((u - .74) / .34) ** 2) * -1) * 0 + 480 * np.exp(-((u - .76) / .30) ** 2) + 22 * np.sin(u * 17) * (1 - np.exp(-((u - .76) / .2) ** 2))


def slope(g, t, xs, fog=0.0, trail=(), axis=False):
    """산비탈. xs 는 사람(공)의 자리"""
    Y = hill(HX); g.poly([(0, 940)] + list(zip(HX, Y)) + [(1920, 940)], sh=lin((0, 250), (0, 900), ["#3f5f86", "#1b2a42", "#080d16"])); g.line(list(zip(HX, Y)), "#a9c6ea", 5, .8, .3)
    for x in trail: g.oval(x, float(hill(x)) - 6, 9, 9, GOLD, a=.65)
    y = float(hill(xs))
    if not axis:
        g.glow(xs, y - 60, 170, "#ffcf70", .6); s = "#0a0e16"; g.line([(xs - 10, y), (xs, y - 46), (xs + 12, y)], s, 13); g.line([(xs, y - 46), (xs + 2, y - 92)], s, 26); g.oval(xs + 3, y - 124, 17, 20, s); g.line([(xs + 6, y - 88), (xs + 34, y - 62), (xs + 40, y)], "#c9a06a", 5); g.c.drawArc(skia.Rect.MakeLTRB(xs - 14, y - 144, xs + 20, y - 104), 180, 180, False, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=3, Color=col("#ffe0a0")))
    else: g.glow(xs, y - 26, 110, GOLD, .8); g.orb(xs, y - 26, 26, GOLD)
    if fog:
        for k in range(26):
            x = (k * 173 + t * (14 + k % 5 * 6)) % 2300 - 190; yy = 160 + (k * 97) % 720; d = abs(x - xs) / 420 + abs(yy - y) / 420; g.oval(x, yy, 300, 120, "#aebfd6", a=fog * .34 * min(1, max(0, d - .35)), soft=50)


def steps_x(n, x0=430, k=.13):
    x, o = x0, [x0]
    for _ in range(n): x += max(3, (1460 - x) * k); o.append(x)
    return o


def down(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#22324a", "#0a101a", CX, 200, 1300, t=t)
    if i == 1: slope(g, t, 540, 1.0)
    elif i == 2: X = steps_x(12, 540, .06); u = max(0, s - 1.6) / .75; n = min(11, int(u)); x = X[n] + (X[n + 1] - X[n]) * ease((u - n) * 1.6) if s > 1.6 else 540; slope(g, t, x, .9, X[:n + 1]); y = float(hill(x)); g.arrow(x + 70, y - 20, x + 190, float(hill(x + 190)) - 30, GOLD, 9, ease((s - .5) / .4))
    elif i == 3:
        q = ease(s / 4); slope(g, t, 560 + 860 * q, 0, axis=True); g.arrow(150, 800, 150, 230, "#aeb8c9", 7); lab(g, "Error", 262, 166, 56, "#ff9a9e", kind="serif"); lab(g, "Fewer mistakes", 1460, 560, 60, "#ffd98a", kind="serif", a=ease((s - L.d(3) * .6) / .4))
    elif i == 4:
        for k in range(12):
            a = -2.2 + 1.5 * sin(k * 2.1) + .9 * ease((s - 1.2 - k * .08) / 1) * (1 if k % 2 else -1); x, y = 360 + k % 6 * 240, 290 + k // 6 * 280; knob(g, x, y, .82, a, k, .35); v = 1 if k % 2 else -1; q = ease((s - .8 - k * .1) / .3)
            if q > 0: g.c.drawArc(skia.Rect.MakeLTRB(x - 116, y - 116, x + 116, y + 116), -90 - (50 if v < 0 else 0), 50, False, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=8, Color=col(PLUS_ if v > 0 else MINUS, q))); b = -pi / 2 + v * .87; X, Y = x + 116 * cos(b), y + 116 * sin(b); tx, ty = -sin(b) * v, cos(b) * v; g.poly([(X + tx * 24, Y + ty * 24), (X - ty * 15, Y + tx * 15), (X + ty * 15, Y - tx * 15)], PLUS_ if v > 0 else MINUS, q)
        note(g, "Schematic")
    elif i == 5:
        X = steps_x(40, 540, .10); n = min(39, int(s * 7)); slope(g, t, X[n], 0, X[:n + 1], True); lab(g, f"Step {min(5000, int((s / 4) ** 3 * 5000)):,}", CX + 380, 200, 84, "#ffd98a", kind="serif"); note(g, "Schematic")
    chap(g, L, 3, "Downhill")


def thesis(g, x, y, year, title_, t, c="#7a2a34"):
    g.rr(x - 200, y - 270, 420, 560, 8, "#000000", a=.6, soft=18); g.rr(x - 210, y - 280, 420, 560, 6, sh=lin((x - 210, y - 280), (x + 210, y + 280), [mix(c, "#ffffff", .12), mix(c, "#000000", .45)])); g.rr(x - 210, y - 280, 30, 560, 4, mix(c, "#000000", .6))
    lab(g, year, x + 10, y - 190, 96, "#ffe9c4", kind="serif"); g.line([(x - 120, y - 40), (x + 140, y - 40)], "#e8c8a0", 3, .7); [lab(g, m, x + 10, y + n * 56, 42, "#f0dcb8") for n, m in enumerate(title_)]


def who(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        g.back("#2a2118", t=t); d = L.d(0)
        for k, y in enumerate(("1970", "1974", "1986")): a = ease((s - .3 - k * .5) / .4); x = 460 + k * 500; lab(g, y, x, 340, 130, "#ffd98a", kind="serif", a=a); g.orb(x, 580, 18, GOLD, a) if a > 0 else None
        g.line([(360, 580), (360 + 1200 * ease(s / 2), 580)], "#8a7850", 5)
    elif i in (1, 2): g.back("#2a2118", t=t); thesis(g, 1350, 440, ("1970", "1974")[i - 1], (("Master's", "thesis", "Helsinki"), ("Doctoral", "thesis", "Harvard"))[i - 1], t, ("#2a4a6a", "#7a2a34")[i - 1]); g.name(("Seppo Linnainmaa", "Paul Werbos")[i - 1], ("Mathematics student, Finland", "Harvard University")[i - 1], s - .5, 200, 400); note(g, "Illustration, not the actual covers")
    elif i == 3: lab_winter(g, t); note(g, "Illustration")
    elif i == 4: solo(g, t, 1300); likeness(g); g.name("David Rumelhart", "Psychologist, San Diego", s - .5, 180, 420)
    else: lamp_room(g, t); g.glow(1150, 330, 560, "#ffdca8", .3); bust(g, 980, 640, 1.2, t, "#4f6ea8", .8, 1, .8); bust(g, 1460, 620, 1.4, t, "#ffcf94", 1, 4, -.8); likeness(g); g.name("Geoffrey Hinton", "He stayed with neural networks", s - .5, 140, 420)


def journal(g, x, y, k, t, page=True):
    c = g.c; c.save(); c.translate(x, y); c.scale(k, k); 
    g.rr(-300, -350, 620, 740, 6, "#000000", a=.5, soft=20); g.rr(-310, -360, 620, 740, 4, sh=lin((-310, -360), (310, 380), ["#fbf8f0", "#d8d2c2"]))
    T = lambda m, v, z, c_, f: g.hd(m, x, y + v * k, int(z * k), c_, f, "c", 1, False)
    for j in range(2):
        for r in range(15): g.rr(-262 + j * 272, -110 + r * 30, 250 - (r * 37 + j * 50) % 60 * (r % 5 == 4), 9, 3, "#6a6f7c", a=.6)
    c.restore(); T("Learning representations", -310, 44, "#1c2230", "serif"); T("by back-propagating errors", -252, 44, "#1c2230", "serif"); T("Rumelhart, Hinton & Williams", -176, 28, "#4a5060", "body")


def nature(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: g.back("#2a2118", t=t); journal(g, 1260, 450, 1.0, t); g.place("October 1986", "Nature, pages 533 to 536", s - .3, 130, 420); note(g, "Illustration, not the actual page")
    elif i == 1:
        lamp_room(g, t); [bust(g, 480 + k * 480, 600, 1.2, t, "#ffcf94", 1, k * 2, (.8, 0, -.8)[k]) for k in (0, 2, 1)]; likeness(g, True)
        for k, m in enumerate(("Rumelhart", "Hinton", "Williams")): lab(g, m, 480 + k * 480, 770, 54, "#ffd98a", kind="serif", a=ease((s - .4 - k * .6) / .4))
    elif i in (2, 3):
        g.back("#101f3a", t=t); P_ = net(g, t, (6, 4, 6), 420, 1500, 420, 104, 26, .7); d = L.d(i)
        for k, (x, y) in enumerate(P_[1]):
            q = ease((s - d * .3 - k * .45) / .5) if i == 3 else 0; g.glow(x, y, 200, GOLD, .7 * q); g.oval(x, y, 47, 47, sh=rad(x - 16, y - 16, 84, [mix("#5f7fb8", "#ffd98a", q), "#1c2a44"]), edge=mix("#6f86ad", GOLD, q), ew=4)
            if q < .5: lab(g, "?", x, y - 34, 50, "#cfe0f7", kind="serif")
            else:
                c = "#10182a"
                if k == 0: g.line([(x - 26, y + 20), (x + 26, y - 20)], c, 10)
                elif k == 1: g.line(arc(x, y + 14, 28, 34, pi, 2 * pi), c, 10)
                elif k == 2: g.line([(x - 22, y - 22), (x - 22, y + 22), (x + 24, y + 22)], c, 10)
                else: g.oval(x, y, 24, 24, None, edge=c, ew=9)
        lab(g, "Hidden neurons", 960, 720, 60, "#ffd98a", kind="serif"); note(g, "Schematic")
    else: g.back("#33291a", t=t); lab(g, "Answers", CX, 230, 110, "#8fa0bb", kind="serif", a=ease(s / .4)); lab(g, "What matters", CX, 450, 190, "#ffd98a", kind="serif", a=ease((s - L.d(4) * .55) / .5))


def talk(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#0f2a33" if i < 4 else "#2a2118", t=t)
    if i == 0:
        W_ = "the cat sat on the mat    "; x0 = 1500 - s * 170
        for k in range(60): x = x0 + k * 62 - 600; ch = W_[k % len(W_)]; f = abs(x - 460) < 217; g.hd(ch, x, 390, 84, "#ffd98a" if f else "#8fa0bb", "body", "c") if 60 < x < 900 and ch != " " else None
        g.rr(240, 360, 440, 140, 16, None, edge=GOLD, ew=5); lab(g, "Text", 460, 270, 50, "#aeb8c9"); net(g, t, (7, 6, 4), 960, 1330, 430, 70, 15, w=.8); g.arrow(1390, 430, 1480, 430, "#59627a", 8); g.wave(1500, 1840, 430, 70, t, GOLD, 6); lab(g, "Sound", 1670, 270, 50, "#aeb8c9"); g.name("NETtalk", "Sejnowski and Rosenberg", s - 1.2, 110, 650)
    elif i == 1: net(g, t, (12, 9, 7), 260, 900, 440, 54, 12, .8, w=.7); lab(g, "309 units", 1370, 280, 100, kind="serif", a=ease((s - .3) / .4)); lab(g, "18,629 weights", 1370, 450, 100, "#ffd98a", kind="serif", a=ease((s - L.d(1) * .45) / .4))
    elif i in (2, 3):
        q = 0 if i == 2 else ease(s / L.d(3)); x = np.arange(240, 1690, 8); r = np.sin(x * .11 + t * 11) * np.sin(x * .043 - t * 7) * np.sin(x * .29 + t * 3); w = np.sin(x * .05 - t * 6) * (.35 + .65 * np.abs(np.sin(x * .0065 - t * .8))) * .95
        k = np.minimum(1, np.minimum(x - 240, 1690 - x) / 120); g.line(list(zip(x, 400 + 190 * k * ((1 - q) * r + q * w))), mix(MINUS, GOLD, q), 8, 1, .8, True)
        if i == 2: [lab(g, m, 520 + n * 440, 660, 84, "#ff9ab0", kind="serif", a=ease((s - .2 - n * .3) / .2)) for n, m in enumerate(("ba", "da-da", "ba-ba"))]
        else: lab(g, "Closer to speech", CX, 660, 70, "#ffd98a", kind="serif", a=ease((s - .8) / .5))
        note(g, "Schematic, not a recording")
    else: d = L.d(4); [lab(g, m, x, y, 104, c, kind="serif", a=ease((s - d * q) / .3)) for m, x, y, q, c in (("though", 480, 210, .1, WH), ("through", 1400, 210, .22, "#ffd98a"), ("tough", 480, 440, .36, "#a9f0e6"), ("cough", 1400, 440, .5, "#ffb3c0"), ("bough", 960, 640, .64, "#cfe0f7"))]


def zip_(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: g.back("#2a2118", t=t); [ink(g, d, 330 + k * 315, 420, 330, "#ffe9c4", 22, k + 3, 1, .8, min(1, max(0, (s - k * .28) / .5))) for k, d in enumerate(("1", "4", "2b", "0", "7b")) if s > k * .28]
    elif i == 1:
        mail(g, t * .5, dim=.7); m = min(1, max(0, (s - 1.5) / 3.5)); g.place("1989", "Bell Labs, Holmdel, New Jersey", s - .3, 110, 130); lab(g, f"{int(9298 * m):,} digits", 1330, 380, 130, "#ffd98a", kind="serif", a=ease((s - 1.3) / .4)); g.name("Yann LeCun", "Bell Labs", s - 2, 110, 660); note(g, "Illustration")
    elif i == 2:
        g.back(t=t); m = grid("7b", 2); q = ease((s - 1.2) / .6); pix(g, m, 220, 150, 40, 1, nums=s > 1.2); lab(g, "16 × 16", 1370, 260, 130, kind="serif", a=ease((s - L.d(2) * .5) / .4)); lab(g, "256 numbers", 1370, 470, 80, "#ffd98a", kind="serif", a=ease((s - L.d(2) * .65) / .4)); note(g, "Example digit")
    elif i == 3:
        g.back(t=t); q = ease((s - .6) / .8); pix(g, grid("7b", 2), 200, 170, 34, nums=True); pix(g, grid("7b", 2, 16, round(3 * q) / 16), 1170, 170, 34, nums=True); g.arrow(820, 440, 1090, 440, GOLD, 10, q); lab(g, "The same 7?", CX, 770, 64, "#ff9a9e", kind="serif", a=ease((s - L.d(3) * .6) / .4))
    else: g.back("#0c2b33", t=t); x, y = CX, 420; p = skia.Path(); p.moveTo(x - 420, y); p.quadTo(x, y - 330, x + 420, y); p.quadTo(x, y + 330, x - 420, y); p.close(); g.c.drawPath(p, K(AntiAlias=True, Shader=lin((0, y - 170), (0, y + 170), ["#dfeaf5", "#ffffff", "#aebfd2"]))); dx = 70 * sin(t * .9); g.oval(x + dx, y, 150, 150, sh=rad(x + dx, y, 150, ["#1c6a72", "#4fd8c0", "#0c3a42"], [0, .7, 1])); g.oval(x + dx, y, 66, 66, "#05080c"); g.oval(x + dx - 40, y - 46, 24, 24, "#ffffff", a=.9); g.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=12, Color=col("#0a1a22")))


def catv(g, x, y, k):
    """고양이 머리 옆모습 대신 앞모습 (간단히)"""
    from .ai1_art import cat
    cat(g, x, y, k, t=0.5)


KER = np.array([[-1, -1, -.3, .6, 1], [-1, -.5, .5, 1, .5], [-.6, .4, 1, .4, -.6], [.5, 1, .5, -.5, -1], [1, .6, -.3, -1, -1]])


@lru_cache(20)
def feat(d, seed=2, kind=0, dx=0.0):
    """창을 밀고 다닌 결과"""
    m = grid(d, seed, 16, dx); k = (KER, KER[::-1], np.array([[-1] * 5, [.5] * 5, [1] * 5, [.5] * 5, [-1] * 5]) * .9, np.array([[-1] * 5, [.5] * 5, [1] * 5, [.5] * 5, [-1] * 5]).T * .9)[kind]; p = np.pad(m, 2)
    o = np.array([[(p[r:r + 5, c:c + 5] * k).sum() for c in range(16)] for r in range(16)]); return np.clip(o / 4.2 - .12, 0, 1)


def scan(g, t, s, dx=0.0, kind=0, speed=26, d="7b"):
    """작은 창이 그림 위를 지나가며 찾은 것을 오른쪽에 적는다"""
    n = min(255, int(s * speed)); r, c = n // 16, n % 16; m, f = grid(d, 2, 16, dx), feat(d, 2, kind, dx).copy(); mask = np.arange(256).reshape(16, 16) <= n; f[~mask] = 0; S_ = 34; pix(g, m, 170, 150, S_); pix(g, f, 1200, 150, S_, c=GOLD)
    x, y = 170 + (c - 2) * S_, 150 + (r - 2) * S_; g.rr(x, y, 5 * S_, 5 * S_, 8, PLUS_, a=.18, edge=PLUS_, ew=5); g.line([(x + 5 * S_, y + 2.5 * S_), (1200 + c * S_ + 17, 150 + r * S_ + 17)], PLUS_, 3, .5); v = float(feat(d, 2, kind, dx)[r, c]); g.glow(1200 + c * S_ + 17, 150 + r * S_ + 17, 70, GOLD, .3 + .7 * v)


def window(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#0f2236" if i != 2 else "#33302c", t=t)
    if i == 1:
        catv(g, 420, 400, 1.05); g.rr(960, 160, 720, 470, 14, sh=lin((960, 160), (1680, 630), ["#dfe8f2", "#aebfd2"])); a = t * .7; h = abs(sin(a)); c, d = cos(a), sin(a); x, y = 1320, 395; g.line([(x - 150 * c, y - 150 * d), (x + 150 * c, y + 150 * d)], "#1c2434", 26); g.oval(x, y, 80, 80, None, edge=ERR, ew=5)
        hit = max(0, 1 - abs(((a / pi) % 1) - .25) * 7); g.line([(700, 330), (1240, 395)], "#59627a", 3, .6)
        for k in range(26): g.line([(970 + k * 27, 790), (970 + k * 27, 790 - (12 + 78 * (hit if abs(k - 13) < 9 and (k * 7) % 3 else 0)))], GOLD, 6, 1, .4)
        lab(g, "Cell response", 780, 758, 40, "#aeb8c9"); g.name("Hubel and Wiesel", "1959", s - .5, 110, 700); note(g, "Schematic")
    elif i == 2:
        lamp_room(g, t); bust(g, 1500, 640, 1.2, t, "#ffcf94", 1, 2, -.8); likeness(g, True)
        for k in range(5):
            z = 130 - k * 18; x = 330 + k * 190
            for n in range(3): g.poly([(x + n * 16, 260 + n * 20), (x + z * .6 + n * 16, 260 - z * .3 + n * 20), (x + z * .6 + n * 16, 260 + z + n * 20 + 90), (x + n * 16, 260 + z * 1.3 + n * 20 + 90)], sh=lin((x, 200), (x + 120, 500), [col("#4fd8c0", .75), col("#1c4a6a", .75)]), edge="#a9f0e6", ew=2)
        g.name("Kunihiko Fukushima", "Neocognitron, 1980", s - .5, 110, 660)
    elif i == 3: back_net(g, t, (7, 6, 5, 4), 300, 1500, 440, 82, 22, min(1, s / L.d(3) * 1.1)); lab(g, "Backpropagation", CX, 760, 60, "#ff9a9e", kind="serif", a=ease((s - L.d(3) * .5) / .4))
    elif i == 4: scan(g, t, s, speed=240 / L.d(4)); pix(g, KER, 860, 230, 40, c=PLUS_); lab(g, "Window", 960, 170, 40, "#aeb8c9"); lab(g, "Found here", 1470, 730, 46, "#ffd98a", kind="serif"); lab(g, "The digit", 440, 730, 46, kind="serif"); note(g, "Schematic")
    elif i == 5:
        dx = round(3 * (.5 + .5 * sin(t * 1.3))) / 16 - .08; pix(g, grid("7b", 2, 16, dx), 170, 150, 34); pix(g, feat("7b", 2, 0, dx), 1200, 150, 34, c=GOLD); g.arrow(780, 420, 1130, 420, PLUS_, 10); pix(g, KER, 870, 160, 36, c=PLUS_); lab(g, "Same weights", 960, 470, 48, "#a9f0e6", kind="serif"); lab(g, "Edge found, wherever it sits", CX, 760, 60, "#ffd98a", kind="serif", a=ease((s - L.d(5) * .5) / .4)); note(g, "Schematic")
    elif i == 6: [pix(g, feat("7b", 2, k), 230 + k * 390, 200, 19, .45, c=(GOLD, PLUS_, "#a9c6ff", "#ffb3c0")[k]) for k in range(4)]; big(g, "Convolutional network", 330, 150, a=ease((s - .5) / .5))
    chap(g, L, 4, "The Small Window")


def part(g, k, x, y, r, c, w=8):
    """모서리와 곡선 조각"""
    P_ = ([(x - r, y - r), (x + r, y - r), (x, y + r)], arc(x, y + r * .4, r, r * 1.2, pi, 2 * pi), [(x - r, y), (x + r, y)], [(x - r, y - r), (x - r, y + r), (x + r, y + r)], arc(x - r * .3, y, r, r, -pi / 2, pi / 2), [(x + r * .6, y - r), (x - r * .6, y + r)])[k]; g.line(P_, c, w, 1, .3)


def steps(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#0f2236", t=t)
    if i in (1, 2, 3):
        d = L.d(i); pix(g, grid("7b", 2), 90, 270, 19); q = [ease((s - v) / .4) if i == 1 else 1 for v in (.4, d * .5)]
        for k in range(4): y = 170 + k * 150; a = q[0]; g.line([(400, 420), (500, y + 60)], "#59709a", 3, .6 * a); pix(g, feat("7b", 2, k), 510, y, 7.6, a, c=GOLD, gap=1)
        for k in range(6):
            y = 165 + k * 100; a = q[1]
            if a <= 0: continue
            [g.line([(636, 230 + m * 150), (836, y + 40)], "#59709a", 2, .35 * a) for m in range(4)]; h = k in (0, 2, 5); g.rr(840, y, 84, 84, 12, "#2a3a58" if not h else "#5a4a20", a=a, edge=GOLD if h else "#59709a"); part(g, k, 882, y + 42, 22, "#ffd98a" if h else "#8fa0bb") if a > .5 else None
        lab(g, "Edges", 572, 780, 46, "#cfe0f7", kind="serif", a=q[0]); lab(g, "Corners, curves", 882, 780, 46, "#cfe0f7", kind="serif", a=q[1])
        if i >= 2:
            for k in range(10):
                y = 146 + k * 62; v = .05 + .1 * abs(sin(k * 2.3)) if k != 7 else .95; v *= ease((s - .5) / 1.2) if i == 2 else 1; g.line([(930, 430), (1236, y + 22)], "#59709a", 2, .35); lab(g, str(k), 1270, y - 6, 42, "#ffd98a" if k == 7 else "#8fa0bb"); g.rr(1310, y + 8, 440, 28, 8, "#1c2638"); g.rr(1310, y + 8, 440 * v, 28, 8, GOLD if k == 7 else "#59709a"); g.glow(1310 + 440 * v, y + 22, 60, GOLD, .6) if k == 7 and v > .5 else None
            lab(g, "Votes", 1530, 780, 46, "#cfe0f7", kind="serif")
        if i == 3: u = min(1, s / d * 1.3); g.arrow(1750, 118, 1750 - 1080 * u, 118, ERR, 10)
        note(g, "Simplified")
    elif i == 4:
        d = L.d(4); [lab(g, m, x, y, z, c, kind="serif", a=ease((s - d * q) / .4)) for m, x, y, z, c, q in (("64,660", 560, 260, 170, WH, .3), ("connections", 560, 500, 56, "#aeb8c9", .3), ("9,760", 1380, 260, 170, "#ffd98a", .62), ("weights", 1380, 500, 56, "#aeb8c9", .62))]; g.arrow(890, 370, 1090, 370, "#59627a", 10, ease((s - d * .55) / .3)); lab(g, "Shared", CX, 680, 80, "#a9f0e6", kind="serif", a=ease((s - d * .1) / .4))
    chap(g, L, 5, "From Simple to Complex")


def check(g, x, y, k, a=1.0, seed=0, amt=("1", "2", "5"), tilt=0.0):
    c = g.c; c.save(); c.translate(float(x), float(y)); c.rotate(tilt); c.scale(k, k); g.rr(-400, -170, 820, 370, 8, "#000000", a=.5 * a, soft=16); g.rr(-410, -180, 820, 360, 8, sh=lin((-410, -180), (410, 180), ["#dff0e4", "#a9cdb8"]), a=a, edge="#4a7a60", ew=3)
    for r in range(9): g.line([(-400 + u * 20, -160 + r * 40 + 8 * sin(u * .7 + r)) for u in range(41)], "#5f9a7a", 1.5, .25 * a)
    g.line([(-370, -60), (130, -60)], "#2a4a3a", 2, .7 * a); g.line([(-240 + u * 9, -76 + 9 * sin(u * 1.3 + seed) * sin(u * .3 + seed)) for u in range(34)], "#2a3560", 5, a, 0, True); g.rr(170, -104, 210, 74, 4, "#f4fbf6", a=a, edge="#2a4a3a"); g.line(arc(204, -76, 9, 9, -.4, -4.4, 10) + arc(204, -58, 9, 9, -1.4, 2.6, 10), "#2a4a3a", 4, a); g.line([(204, -92), (204, -42)], "#2a4a3a", 3, a); [ink(g, d, 250 + n * 46, -67, 56, "#2a3560", 6, seed + n, a) for n, d in enumerate(amt)]
    g.line([(-370, 20), (370, 20)], "#2a4a3a", 2, .6 * a); g.line([(-350 + u * 9, 6 + 8 * sin(u * 1.1 + seed * 2) * sin(u * .23)) for u in range(52)], "#2a3560", 4, .9 * a, 0, True); g.line([(80, 110), (370, 110)], "#2a4a3a", 2, .7 * a); g.line([(110 + u * 7, 94 + 22 * sin(u * .9 + seed) * (1 - u / 40)) for u in range(34)], "#2a3560", 5, a, 0, True); [g.rr(-370 + n * 22, 136, 13, 22, 2, "#2a3a34", a=.8 * a) for n in range(26)]; c.restore()


def bank(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        g.back(t=t); d = L.d(0); D_ = ("7b", "4", "2b", "9", "3", "0", "5", "8", "6", "1", "4b", "2", "7")
        for k in range(100):
            skip, bad = k in (13, 27, 34, 48, 52, 66, 71, 85, 93), k == 57; a = ease((s - k * .02) / .3); x, y = 200 + k % 10 * 74, 140 + k // 10 * 70; q = ease((s - d * .22) / .5) if skip else 0; r = bad and s > d * .75
            g.rr(x, y, 62, 62, 6, mix("#efe5cc", ERR, .75 if r else 0), a=a * (1 - .75 * q)); ink(g, D_[(k * 5) % 13], x + 31, y + 31, 48, "#2a3560", 4.5, k, a * (1 - .7 * q)) if a > .05 else None; g.glow(x + 31, y + 31, 90, ERR, .8) if r else None
        lab(g, "9 set aside", 1400, 290, 100, "#8fb6ff", kind="serif", a=ease((s - d * .35) / .4)); lab(g, "1% of the rest wrong", 1400, 480, 74, "#ff9a9e", kind="serif", a=ease((s - d * .72) / .4)); note(g, "Digits not used in training. Approximate rates, 1989")
    elif i == 1: lamp_room(g, t, "#24433a"); cabinet(g, 1180, 200, 520, 600, t, 1); x = 240 + ((t * .45) % 1) * 900; check(g, x, 500, .8, 1, int(t * .45)); g.rr(1150, 170, 60, 650, 8, sh=lin((1150, 0), (1210, 0), ["#7d8a9c", "#2a313d"])); g.place("1996", "Banks in the United States", s - .3, 110, 130); note(g, "Illustration")
    elif i == 2:
        g.back("#16302a", t=t)
        for r in range(4):
            for k in range(6): x = (k * 420 + t * (260 + 60 * r)) % 2520 - 300; check(g, x, 190 + r * 200, .42, .75, k + r * 6, (("4", "8", "0"), ("2b", "5"), ("9", "1", "7b"))[(k + r) % 3])
        g.c.drawPaint(K(Color=col("#05070c", .5))); lab(g, "Millions a month", CX, 330, 170, "#ffd98a", kind="serif", a=ease((s - L.d(2) * .6) / .4)); lab(g, "LeCun and colleagues, 1998", CX, 590, 38, "#cfd8e6", a=ease((s - L.d(2) * .6) / .4))
    else:
        g.back("#33291a", t=t); d = L.d(3); check(g, 560, 340, .85, ease(s / .4), 4, ("4", "8", "0"), -4); check(g, 1370, 470, .85, ease((s - d * .22) / .4), 9, ("2b", "5"), 5); lab(g, "Rent", 560, 580, 70, "#ffd98a", kind="serif", a=ease(s / .4)); lab(g, "Happy birthday", 1370, 710, 70, "#ffd98a", kind="serif", a=ease((s - d * .22) / .4)); note(g, "Illustration")


def winter(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: d = L.d(0); g.back("#33291a" if s < d * .65 else "#1c2836", t=t); lab(g, "The start of everything", CX, 360, 130, "#ffd98a" if s < d * .65 else "#59627a", kind="serif", a=ease(s / .5)); snow_(g, t, ease((s - d * .65) / .8))
    elif i in (1, 2):
        g.back("#1a1016", t=t); u = 1 if i == 2 else min(1, max(0, (s - L.d(1) * .4) / (L.d(1) * .5))); back_net(g, t, (5, 6, 6, 6, 6, 6, 3), 200, 1700, 390, 92, 19, u, fade=.48); lab(g, "Error", 1700, 640, 54, "#ff9a9e", kind="serif")
        a = ease((s - L.d(1) * .85) / .4) if i == 1 else 1; lab(g, "Almost nothing left", 420, 700, 54, "#8fa0bb", kind="serif", a=a)
        if i == 2: g.name("Sepp Hochreiter", "Diploma thesis, 1991", s - .4, 860, 730)
        note(g, "Schematic")
    elif i == 3:
        g.back(t=t); d = L.d(3); [lab(g, m, 420, 230 + k * 250, 54, c, "c", kind="serif") for k, (m, c) in enumerate((("Simpler methods", "#ffd98a"), ("Neural networks", "#8fa0bb")))]
        for k, v in enumerate((.42, .1)): q = min(1, s * v); g.rr(720, 236 + k * 250, 900, 50, 14, "#1c2638"); g.rr(720, 236 + k * 250, max(20, 900 * q), 50, 14, GOLD if k == 0 else "#59709a"); g.glow(720 + 900 * q, 261 + k * 250, 90, GOLD, .5) if k == 0 else None
        lab(g, "Training progress", 1170, 680, 44, "#aeb8c9"); note(g, "Schematic")
    elif i == 4:
        q = ease(s / L.d(4)); lamp_room(g, t, "#24324a", False)
        for k in range(9): gone = min(1, max(0, q * 11 - (k * 5) % 9 - .5)) if k not in (3, 5) else 0; bust(g, 200 + k * 190, 620 + 40 * (k % 2) + 0, .85, t, "#9fc4ff", 1 - gone, k) if gone < .97 else None
        snow_(g, t, .5 * q); note(g, "Illustration")
    else: lab_winter(g, t); note(g, "Illustration")


def snow_(g, t, q):
    from .ai1_art import snow
    if q > 0: snow(g, t, q)


def close(g, t, L):
    i, s = L.i, L.s(L.i)
    C = [("Hidden Layers", "Solve what one\nneuron can't", GOLD), ("Backpropagation", "Pass it back,\nshare the blame", ERR), ("Downhill", "Small steps,\nfewer mistakes", PLUS_), ("Convolution", "One window,\nused everywhere", NO_)]
    if i <= 4:
        g.back(t=t); g.hd("Reviewing the Record", CX, 130, 60, "#ffd98a", "serif", "c", ease(t / .6))
        for k, (a, b, c) in enumerate(C):
            q = ease(L.s(k + 1) / .5) if i > k else 0
            if q <= 0: continue
            x, on = 90 + k * 440, i == k + 1; y = 260 + 30 * (1 - q); cx, cy = x + 210, y + 170
            if on: g.rr(x, y, 420, 580, 24, c, a=.35, soft=20)
            g.rr(x, y, 420, 580, 24, sh=lin((x, y), (x + 300, y + 580), ["#22314a", "#0b1220"]), a=q, edge=c if on else "#33456b", ew=4 if on else 2, ea=q)
            if k == 0: net(g, t, (2, 3, 1), cx - 130, cx + 130, cy, 88, 22)
            elif k == 1: back_net(g, t, (3, 3, 1), cx - 130, cx + 130, cy, 88, 20, (t * .5) % 1.3 if (t * .5) % 1.3 < 1 else 1)
            elif k == 2: X = np.linspace(-150, 150, 40); Y = lambda v: 90 - 170 * (v / 170 - .35) ** 2 * -1 - 110; P2 = [(cx + v, cy + 80 - .0034 * (v - 70) ** 2 * 1) for v in X]; g.line(P2, "#a9c6ea", 7, .9, .2); u = (t * .3) % 1; v = -150 + 220 * ease(u * 1.2); g.glow(cx + v, cy + 58 - .0034 * (v - 70) ** 2, 70, GOLD, .7); g.orb(cx + v, cy + 58 - .0034 * (v - 70) ** 2, 20, GOLD)
            else: pix(g, grid("7b", 2), cx - 120, cy - 120, 15); n = int(t * 9) % 144; g.rr(cx - 120 + n % 12 * 15, cy - 120 + n // 12 * 15, 75, 75, 6, PLUS_, a=.2, edge=PLUS_, ew=4)
            lab(g, a, cx, y + 328, 46, kind="serif", a=q); [lab(g, r, cx, y + 430 + j * 48, 33, "#cdd6e6", a=q) for j, r in enumerate(b.split("\n"))]
    elif i == 5: g.back("#1a1016", t=t); u = (s * .32) % 1; back_net(g, t, (7, 9, 9, 9, 9, 6), 220, 1700, 400, 72, 14, min(1, u * 1.3)); lab(g, ("Pass it back", "Adjust", "Repeat")[min(2, max(0, int((s / L.d(5) - .55) / .15)))], CX, 760, 76, "#ffd98a", kind="serif", a=ease((s - L.d(5) * .55) / .3))
    elif i == 6:
        g.back("#0f2236", t=t); d = L.d(6); a, b = ease((s - d * .36) / .4), ease((s - d * .62) / .4)
        if a > 0: g.rr(330, 230, 440, 380, 22, sh=lin((330, 230), (770, 610), ["#3a4a66", "#10182a"]), a=a, edge="#8fa0bb"); g.rr(420, 310, 260, 220, 10, sh=lin((420, 310), (680, 530), ["#4fd8c0", "#1c4a5a"]), a=a); [g.line([(330 - 40, 270 + k * 42), (330, 270 + k * 42)], GOLD, 8, a) for k in range(8)]; [g.line([(770, 270 + k * 42), (810, 270 + k * 42)], GOLD, 8, a) for k in range(8)]; lab(g, "Faster machines", 550, 680, 66, "#ffd98a", kind="serif", a=a)
        if b > 0: [g.rr(1110 + k % 8 * 66, 220 + k // 8 * 66, 58, 58, 6, ("#3f7fc0", "#e09a6a", "#5fae7a", "#d9c07a", "#a48be0", "#c9606a")[(k * 5 + k // 8) % 6], a=b * ease((s - d * .62 - k * .02) / .2)) for k in range(48)]; lab(g, "More examples", 1370, 680, 66, "#ffd98a", kind="serif", a=b)
    elif i == 7:
        g.back("#33291a", t=t); lab(g, "2012", CX, 300, 300, "#ffd98a", kind="serif", a=ease(s / .5)); [g.rr(CX - 420 + k * 170, 690 + 8 * sin(t * 2 + k), 140, 110, 8, sh=lin((0, 690), (0, 800), [("#3f7fc0", "#e09a6a", "#5fae7a", "#a48be0", "#c9606a")[k], "#10182a"]), a=ease((s - L.d(7) * .5 - k * .12) / .3), edge="#fff0d8", ew=3) for k in range(5)]
    else: g.back("#0c2b33", t=t); g.hd("Part 3", CX, 320, 64, "#ffd98a", "serif", "c", ease(s / .5)); g.hd("The Picture That", CX, 420, 110, WH, "serif", "c", ease((s - .3) / .6)); g.hd("Changed Everything", CX, 550, 110, WH, "serif", "c", ease((s - .5) / .6))


def title(g, t, L):
    g.back("#2a1218", t=t); back_net(g, t, (7, 9, 9, 9, 5), 60, 1860, 490, 94, 19, min(1, t / 3), .9); g.c.drawPaint(K(Color=col("#03060b", .66)))
    g.hd("Artificial Intelligence", CX, 270, 170, WH, "serif", "c", ease((t - .4) / .9)); w = 760 * ease((t - .9) / 1); g.bar(CX - w / 2, 560, w, 3, GOLD); g.hd("Part 2   Who Is to Blame?", CX, 600, 58, "#ffd98a", "serif", "c", ease((t - 1.4) / .8))


SCENES = {"open": open_, "title": title, "recap": recap, "layer": layer, "blame": blame, "down": down, "who": who, "nature": nature, "talk": talk, "zip": zip_, "window": window, "steps": steps, "bank": bank, "winter": winter, "close": close}
MOOD = {"open": [(0, "drive"), (1, "doubt"), (5, "suspense")], "title": "drive", "recap": [(0, "record"), (3, "suspense")], "layer": "record", "blame": [(0, "record"), (3, "suspense"), (5, "drive")], "down": [(0, "suspense"), (3, "record")], "who": [(0, "doubt"), (4, "dawn")], "nature": "dawn", "talk": "drive", "zip": [(0, "record"), (3, "suspense")],
        "window": "record", "steps": "drive", "bank": "dawn", "winter": [(0, "doubt"), (1, "suspense"), (3, "doubt")], "close": [(0, "dawn"), (6, "suspense"), (8, "dawn")]}
HUSH = []
EVENTS = [("open", 0, 0, "thud"), ("open", 0, .8, "paper"), ("open", 0, 2.4, "paper"), ("open", 1, .1, "paper"), ("open", 2, lambda d: d * .74, "stamp"), ("open", 3, .1, "paper"), ("open", 3, -2.4, "paper"), ("open", 4, .1, "whoosh"), ("open", 5, .2, "relays"), ("open", 6, .1, "rise"), ("title", 0, -.8, "boom"),
          ("recap", 0, .3, "tick"), ("recap", 1, .5, "whoosh"), ("recap", 2, .1, "thud"), ("recap", 3, .3, "whoosh"), ("recap", 4, -1.6, "thud"), ("layer", 0, 0, "thud"), ("layer", 1, .1, "relay"), ("layer", 1, lambda d: d * .67, "lamp"), ("layer", 2, lambda d: d * .36, "relay"), ("layer", 2, lambda d: d * .68, "stamp"), ("layer", 3, .1, "lamp"), ("layer", 3, lambda d: d * .36, "relay"), ("layer", 4, .1, "relays"), ("layer", 5, .2, "whoosh"),
          ("blame", 0, 0, "thud"), ("blame", 1, .1, "whoosh"), ("blame", 1, lambda d: d * .66, "stamp"), ("blame", 2, 0, "steam"), ("blame", 3, .6, "whoosh"), ("blame", 3, 1.4, "whoosh"), ("blame", 3, 2.2, "whoosh"), ("blame", 4, .4, "tick"), ("blame", 5, lambda d: d * .35, "current"), ("blame", 6, -2, "boom"),
          ("down", 0, 0, "thud"), ("down", 1, .1, "steam"), ("down", 2, 1.7, "relay"), ("down", 2, 2.45, "relay"), ("down", 2, 3.2, "relay"), ("down", 3, .2, "down"), ("down", 4, .8, "relays"), ("down", 5, .1, "tick"), ("down", 5, -.8, "ding"), ("who", 0, .3, "thud"), ("who", 1, .1, "paper"), ("who", 2, .1, "paper"), ("who", 3, .1, "steam"), ("who", 4, .2, "ding"), ("who", 5, .2, "whoosh"),
          ("nature", 0, 0, "paper"), ("nature", 0, .5, "stamp"), ("nature", 1, .3, "whoosh"), ("nature", 2, .3, "current"), ("nature", 3, lambda d: d * .3, "lamp"), ("nature", 4, -2, "boom"), ("talk", 0, .2, "typing"), ("talk", 1, .3, "relays"), ("talk", 2, .1, "static"), ("talk", 3, .1, "rise"), ("talk", 4, .5, "paper"),
          ("zip", 0, .1, "paper"), ("zip", 0, .9, "paper"), ("zip", 1, 1.5, "relays"), ("zip", 2, 1.2, "typing"), ("zip", 3, .6, "whoosh"), ("zip", 3, lambda d: d * .6, "thud"), ("zip", 4, .2, "ding"), ("window", 0, 0, "thud"), ("window", 1, 1, "static"), ("window", 2, .3, "whoosh"), ("window", 3, .1, "current"), ("window", 4, .2, "tick"), ("window", 4, 2.6, "tick"), ("window", 5, .2, "whoosh"), ("window", 6, .4, "boom"),
          ("steps", 0, 0, "thud"), ("steps", 1, .4, "whoosh"), ("steps", 1, lambda d: d * .5, "whoosh"), ("steps", 2, 1.6, "ding"), ("steps", 3, .1, "current"), ("steps", 4, lambda d: d * .62, "stamp"), ("bank", 0, .1, "paper"), ("bank", 0, lambda d: d * .75, "stamp"), ("bank", 1, .3, "relays"), ("bank", 2, .1, "paper"), ("bank", 2, lambda d: d * .6, "boom"), ("bank", 3, .1, "paper"), ("bank", 3, 1.4, "paper"),
          ("winter", 0, lambda d: d * .65, "down"), ("winter", 1, lambda d: d * .4, "current"), ("winter", 2, .3, "paper"), ("winter", 3, .2, "tick"), ("winter", 4, .4, "steam"), ("winter", 5, .2, "steam"), ("close", 0, 0, "paper"), ("close", 1, 0, "stamp"), ("close", 2, 0, "stamp"), ("close", 3, 0, "stamp"), ("close", 4, 0, "stamp"), ("close", 5, .2, "current"), ("close", 6, lambda d: d * .36, "ding"), ("close", 7, .1, "thud"), ("close", 8, 0, "boom")]


def thumb(g):
    g.back("#2a1218", "#030507", 1400, 450, 1100, dust=False); back_net(g, 1, (4, 5, 4, 1), 1010, 1800, 470, 150, 34, 1); g.glow(1800, 470, 330, ERR, .9)
    g.over.append(("bar", 66, 118, 760, 96, GOLD, 1)); g.hd("THE STORY OF AI  2", 96, 130, 64, "#10141c", "sub", shadow=False)
    for k, (s, c) in enumerate((("Who Is", WH), ("To", WH), ("Blame?", "#ff7a7f"))): g.hd(s, 80, 290 + k * 220, 190, c, "sub")
