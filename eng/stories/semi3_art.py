"""반도체 3부의 장면 (다큐멘터리, 도트 없음). 공용 그림은 semi1_art, semi2_art, 도구는 eng/film.py.
색 약속: 게르마늄 보라, 실리콘 청록, 유리 옅은 하늘색, 금속 배선 금색, 엔형 파랑, 피형 붉은색. 크기와 개수는 개략 그림이다."""
from ..film import *
from ..film import F as CANVAS
from .semi1_art import WH, big, bust, chap, chip, lab, lamp_room, note, solo
from .semi2_art import GLASS, bucket, likeness, net, plate

DOC = True
AL = "#cfd8e6"


def scope(g, x, y, k, t, on, w=1.0):
    """오실로스코프"""
    g.rr(x - 250 * k, y - 210 * k, 500 * k, 420 * k, 26 * k, sh=lin((x - 250 * k, y - 210 * k), (x + 250 * k, y + 210 * k), ["#6b7688", "#2a303a", "#14171d"]), edge="#8d99ac")
    g.rr(x - 215 * k, y - 175 * k, 320 * k, 270 * k, 24 * k, sh=rad(x - 55 * k, y - 40 * k, 240 * k, ["#0f3a2c", "#062018", "#020a08"]), edge="#0a0c10", ew=6)
    for i in range(1, 8): g.line([(x + (-215 + i * 40) * k, y - 165 * k), (x + (-215 + i * 40) * k, y + 85 * k)], "#2f7a5a", 1.5, .4)
    for i in range(1, 6): g.line([(x - 205 * k, y + (-175 + i * 45) * k), (x + 95 * k, y + (-175 + i * 45) * k)], "#2f7a5a", 1.5, .4)
    X = np.arange(-200, 91, 5); g.line(list(zip(x + X * k, y + (-40 + 82 * on * np.sin(X * .062 * w - t * 5)) * k)), "#8dffb8", 5 * k, 1, 1, True)
    for i in range(3): g.orb(x + 175 * k, y + (-130 + i * 95) * k, 30 * k, "#8d98a8")
    for i in range(4): g.orb(x + (-170 + i * 80) * k, y + 150 * k, 20 * k, "#59626f")


def arc(cam, a, b, h, n=18):
    u = np.linspace(0, 1, n); p = np.array(a)[None] * (1 - u[:, None]) + np.array(b)[None] * u[:, None]; p[:, 1] -= h * 4 * u * (1 - u)
    return cam(p)[:, :2]


def sliver(g, cam, t, wires=1.0, live=0):
    """유리판 위의 게르마늄 조각과 손으로 붙인 금선"""
    g.box(cam, -5.2, 5.2, .55, .75, -2.0, 2.0, GLASS, .35); g.box(cam, -3.4, 3.4, 0, .55, -.62, .62, GE, 1.0, edge=.5)
    S = [(-2.9, -.3), (-2.1, .2), (-1.1, -.2), (-.2, .25), (.9, -.25), (1.9, .2), (2.9, -.1)]
    for x, z in S: g.box(cam, x - .16, x + .16, -.10, 0, z - .16, z + .16, GOLD, 1.0)
    W = [((-2.9, -.1, -.3), (-1.1, -.1, -.2), 1.1), ((-2.1, -.1, .2), (.9, -.1, -.25), 1.7), ((-.2, -.1, .25), (1.9, -.1, .2), 1.2), ((2.9, -.1, -.1), (4.9, .5, .9), .9), ((-2.9, -.1, -.3), (-4.9, .5, .9), .9), ((-.2, -.1, .25), (.2, .5, 1.9), .7)]
    for n, (a, b, h) in enumerate(W):
        q = ease(wires * len(W) - n)
        if q <= 0: continue
        p = arc(cam, a, b, h); p = p[:max(2, int(len(p) * q))]; g.line(p, "#4a3410", 9, .8, sm=True); g.line(p, "#ffe08a", 5, 1, .35 + .6 * live, True)
        if live:
            u = (t * .7 + n * .23) % 1; m = p[int(u * (len(p) - 1))]; g.el(m[0], m[1], 9)


def bench(g, t, s=0, on=0.0):
    g.back("#33291f", "#050404", CX, 380, 1100, False); g.poly([(0, 640), (1920, 640), (1920, 940), (0, 940)], sh=lin((0, 640), (0, 900), ["#5a4030", "#120a07"])); g.glow(CX, 420, 760, "#ffd9a0", .3)


def jungle(g, t, q, bad=None):
    """따로 만든 부품과 손으로 이은 전선 더미"""
    g.back("#2a2018", t=t, dust=False); rng = np.random.default_rng(8); pts = [(150 + c * 180, 200 + r * 170) for r in range(4) for c in range(10)]
    for n in range(int(12 + 120 * q)):
        a, b = pts[rng.integers(40)], pts[rng.integers(40)]; h = 60 + 120 * rng.random(); u = np.linspace(0, 1, 14)
        g.line(list(zip(a[0] + (b[0] - a[0]) * u, a[1] + 60 + (b[1] - a[1]) * u + h * 2.4 * u * (1 - u))), ("#c23a40", "#d9b27a", "#3f7f6a", "#5f7fc0")[n % 4], 4, .8)
    for x, y in pts: g.can(x, y, .42, "#b9c4d4", .5)
    if bad:
        x, y = pts[23]; g.glow(x, y + 60, 220 * (1 + .1 * sin(t * 8)), "#ff3a3a", .8 * bad); g.oval(x, y + 40, 90, 90, None, a=bad, edge="#ff5a6a", ew=8)


def solder(g, t, s):
    """손으로 납땜하는 자리"""
    g.back("#33291f", "#070505", CX, 500, 1100, False); g.rr(180, 560, 1560, 300, 14, sh=lin((0, 560), (0, 860), ["#8a6238", "#3a2614"]))
    n = int(s / 1.5) % 4
    for k in range(5):
        x = 420 + k * 270; g.can(x, 330, .95, "#b9c4d4", 1.2); g.oval(x, 610, 56, 20, sh=lin((x - 56, 0), (x + 56, 0), ["#59626f", "#f4f7fb", "#6b7688"]))
    x = 420 + n * 270; f = s % 1.5; yy = 600 - 70 * (1 - min(1, f / .4)); g.line([(x + 420, yy - 420), (x + 130, yy - 130)], "#8a2f24", 46); g.line([(x + 420, yy - 424), (x + 130, yy - 134)], "#d86a50", 16); g.line([(x + 130, yy - 130), (x + 8, yy - 8)], "#8d98a8", 20); g.line([(x + 60, yy - 60), (x + 4, yy - 4)], "#ffe0b0", 12, 1, 1)
    if f > .4:
        g.glow(x, 600, 150, "#ffb060", .8)
        for j in range(5): u = (t * .5 + j / 5) % 1; g.oval(x + 26 * sin(t + j * 2), 580 - 330 * u, 20 + 60 * u, 16 + 50 * u, "#dfe8f2", a=.2 * sin(u * pi), soft=22)


def open_(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: town(g, t); note(g, "Illustration"); g.place("September 12, 1958", "Texas Instruments, Dallas", s - .3, 110, 150); return
    if i == 1:
        lamp_room(g, t, "#33302c"); g.glow(CX, 540, 520, "#ffd9a0", .5)
        for k in range(5): bust(g, 360 + k * 300, 560 + 30 * abs(k - 2), 1.05, t, "#ffcf94", 1, k * 2, .5 - .25 * k)
        g.rr(260, 740, 1400, 40, 6, sh=lin((0, 740), (0, 780), ["#a87a50", "#3a2616"])); g.rr(300, 780, 1320, 200, 2, "#0b0705"); note(g, "Illustration"); return
    bench(g, t)
    if i in (2, 3): sliver(g, Cam(.35 + .03 * t, -.62, 150 + (22 * s if i == 2 else 120), CX, 520, 3000), t); note(g, "Illustration")
    elif i == 4:
        sliver(g, Cam(.3, -.6, 120, 720, 560, 3000), t); v = ease((s - 1.7) / .15); g.rr(1390, 420, 200, 280, 24, sh=lin((0, 420), (0, 700), ["#4a5160", "#15181f"]), edge="#8d99ac"); g.line([(1490, 560), (1490, 560 + (90 - 180 * v))], "#dfe6f0", 34); g.orb(1490, 560 + (90 - 180 * v), 26, AL)
        g.line([(1300, 640), (1390, 600)], "#c23a40", 7); note(g, "Illustration")
    elif i == 5: scope(g, CX, 470, 1.75, t, ease((s - .5) / 1.2)); note(g, "Illustration")
    else: sliver(g, Cam(.35, -.62, 165, 760, 540, 3000), t, 1, 1); scope(g, 1560, 330, .72, t, 1); note(g, "Illustration")


def town(g, t):
    """넓은 평지의 낮은 연구동, 해 질 녘"""
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 760), ["#1a2444", "#8a5a6a", "#f2a860"]))); g.glow(1430, 700, 520, "#ffd08a", .8); g.oval(1430, 690, 66, 66, "#fff0c8")
    g.poly([(0, 700), (1920, 700), (1920, 940), (0, 940)], sh=lin((0, 700), (0, 920), ["#3a2a24", "#0a0706"])); cam = Cam(.38 + t * .005, -.10, 105, 820, 710, 3400)
    for x0, x1, h, z0, z1 in ((-6.5, 6.5, 1.8, 0, 3), (-2.2, 1.6, 2.7, .3, 2.6)):
        g.box(cam, x0, x1, -h, 0, z0, z1, "#a08a78", edge=.2)
        for r in range(2 if h < 2 else 1):
            for c in range(int((x1 - x0) / .56)):
                x, y = x0 + .18 + c * .56, -h + .25 + r * .78; q = cam([(x, y, z0), (x + .38, y, z0), (x + .38, y + .42, z0), (x, y + .42, z0)])[:, :2]; on = (c * 5 + r * 3) % 7 == 2; g.poly(q, "#ffe2a0" if on else "#2a3450")
    for k in range(5): x = 120 + k * 420; g.line([(x, 560), (x, 720)], "#1a1210", 7); g.line([(x - 40, 580), (x + 40, 580)], "#1a1210", 6)
    for dy in (580, 596): g.line([(u, dy + 14 * sin(((u - 120) % 420) / 420 * pi)) for u in range(0, 1921, 30)], "#1a1210", 2.5)


def title(g, t, L):
    cam = Cam(.35 + t * .06, -.66, 190 + 6 * t, CX, 560, 3000); g.back("#2a1c3a", t=t); sliver(g, cam, t, 1, 1); g.c.drawPaint(K(Color=col("#03060b", .66)))
    g.hd("Semiconductor", CX, 270, 190, WH, "serif", "c", ease((t - .4) / .9)); w = 760 * ease((t - .9) / 1); g.bar(CX - w / 2, 560, w, 3, GOLD); g.hd("Part 3   Everything on One Chip", CX, 600, 58, "#ffd98a", "serif", "c", ease((t - 1.4) / .8))


def tyranny(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: g.back(t=t); net(g, t); plate(g) if 0 else None
    elif i == 1: solder(g, t, s); note(g, "Illustration")
    elif i == 2: jungle(g, t, L.q(2, 4)); note(g, "Illustration")
    elif i == 3: jungle(g, t, 1, ease((s - .4) / .4)); g.c.drawPaint(K(Color=col("#05070c", .7 * ease((s - 2.0) / .5)))); lab(g, "Everything stops", CX, 400, 120, "#ff9aa9", kind="serif", a=ease((s - 2.1) / .5)); note(g, "Illustration")
    elif i == 4: jungle(g, t, 1); g.c.drawPaint(K(Color=col("#05070c", .82))); g.hd("The tyranny of numbers", CX, 370, 130, "#ffd98a", "serif", "c", ease((s - 3.6) / .6)); g.hd("Jack Morton, Bell Labs, 1958", CX, 570, 40, WH, "body", "c", ease((s - .4) / .5))
    else:
        g.back("#12263a", t=t); g.rr(330, 190, 1260, 560, 10, sh=lin((330, 190), (1590, 750), ["#1d4a7a", "#0f2c50"]), edge="#7fb0e8")
        for k in range(24): g.line([(330 + k * 54, 190), (330 + k * 54, 750)], "#7fb0e8", 1, .2)
        for k in range(10): g.line([(330, 190 + k * 58), (1590, 190 + k * 58)], "#7fb0e8", 1, .2)
        q = L.q(5, 2.5); rng = np.random.default_rng(3)
        for k in range(int(70 * q)): x, y, w, h = 370 + rng.integers(20) * 54, 220 + rng.integers(8) * 58, 60 + rng.integers(3) * 54, 58; g.line([(x, y), (min(1560, x + w), y), (min(1560, x + w), y + h)], "#dff0ff", 3, .8)
        lab(g, "Designed", 620, 780, 60, "#bfe0ff", kind="serif", a=ease(s / .5)); lab(g, "Not buildable", 1300, 780, 60, "#ff9aa9", kind="serif", a=ease((s - 2.6) / .4))


def kilby(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: solo(g, t); likeness(g, True); g.name("Jack Kilby", "Engineer, Texas Instruments, 1958", s - .4, 1130, 420)
    elif i in (1, 2):
        lamp_room(g, t, "#33302c"); g.glow(620, 330, 520, "#ffd9a0", .4)
        for k in range(5):
            q = 1 - ease((s - .6 - k * .45) / .9) if i == 1 else 0; bust(g, 1000 + k * 200, 560, .8, t, "#ffcf94", q, k) if q > .02 else None
        bust(g, 600, 600, 1.3, t, "#ffcf94", 1, 2); g.rr(0, 730, 1920, 34, 4, sh=lin((0, 730), (0, 764), ["#a87a50", "#3a2616"])); g.rr(0, 764, 1920, 200, 2, "#0b0705")
        for k in range(4): x = 1060 + k * 210; g.rr(x - 60, 640, 120, 16, 6, "#59626f"); g.rr(x - 6, 650, 12, 84, 2, "#39414f")
        note(g, "Illustration")
    elif i == 3: jungle(g, t * 2, .5 + .5 * L.q(3, 1)); note(g, "Illustration")
    else:
        g.back(t=t); q = ease((s - 2.6) / 1.6)
        for k, c in enumerate(("#b9c4d4", "#d9b27a", "#8fc4d8")): x = CX + (k - 1) * 460 * (1 - q); g.can(x, 330, 1.3, c, .8 * (1 - q))
        if q > .9: g.glow(CX, 340, 420, GE, .5)
        lab(g, "Why are they separate?", CX, 660, 96, "#ffd98a", kind="serif", a=ease((s - 1.6) / .5))


def bar_(g, cam, a, b, c=GE): g.box(cam, a, b, 0, 1.1, -.9, .9, c, 1.0, edge=.4)


def parts(g, t, which, show=(1, 1, 1), y=470, k=130, labels=True, cx=CX):
    """한 덩어리 게르마늄 속의 트랜지스터, 저항, 축전기"""
    cam = Cam(0, -.4, k, cx, y, 5200); g.box(cam, -6, 6, 0, 1.3, -.9, .9, GE, 1.0, edge=.4); P = lambda x, y_, z=.92: cam([(x, y_, z)])[0]
    if show[0]:
        for a, b, d, c in ((-5.4, -2.4, .95, "#b84a5c"), (-4.6, -3.2, .5, N)): g.box(cam, a, b, -.004, d, -.9, .91, c, 1.0, edge=.5)
    if show[1]:
        g.box(cam, -1.6, 1.6, -.004, .4, -.9, .91, mix(GE, "#ffffff", .3), 1.0, edge=.5)
        for j in range(7 if k > 60 else 0): u = (j / 7 + t * .12) % 1; q = P(-1.5 + 3 * u, .2); g.el(q[0], q[1] + 6 * sin(t * 9 + j), 11)
    if show[2]:
        g.box(cam, 2.4, 5.4, -.004, .5, -.9, .91, "#b84a5c", 1.0, edge=.5); g.box(cam, 2.4, 5.4, .5, 1.0, -.9, .91, N, 1.0, edge=.5)
        for j in range(6 if k > 60 else 0): q = P(2.8 + j * .45, .38); g.hole(q[0], q[1], 9); q = P(2.8 + j * .45, .64); g.el(q[0], q[1], 9)
    if labels:
        for m, x, v, n in (("Transistor", -3.9, show[0], 0), ("Resistor", 0, show[1], 1), ("Capacitor", 3.9, show[2], 2)):
            if v: lab(g, m, P(x, 0)[0], y + 250, 60, "#ffd98a" if which in (n, None) else WH, kind="serif", a=float(v))


def mono(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#241a34", t=t)
    if i == 1: g.can(CX, 300, 1.0, "#b9c4d4", .5) if s < 1.6 else None; (parts(g, t, 0, (1, 0, 0)) if s >= 1.6 else None)
    elif i == 2: parts(g, t, 1, (1, 1, 0)); X = np.array([-150, -110, -80, -40, 0, 40, 80, 110, 150]); g.line(list(zip(CX + X, 280 + np.array([0, 0, -36, 36, -36, 36, -36, 0, 0]))), "#ffd98a", 7, ease((s - 2.4) / .5), .4)
    elif i == 3:
        parts(g, t, 2, (1, 1, 1)); a = ease((s - 2.6) / .5); x = CX + 3.9 * 130
        for d in (-1, 1): g.line([(x + d * 18, 240), (x + d * 18, 330)], "#ffd98a", 9, a, .4); g.line([(x + d * 18, 285), (x + d * 120, 285)], "#ffd98a", 7, a)
    elif i == 4: parts(g, t, None); lab(g, "One piece", CX, 220, 90, "#ffd98a", kind="serif", a=ease((s - 2.2) / .5))
    elif i == 5: parts(g, t, None, labels=False); g.c.drawPaint(K(Color=col("#05070c", .74))); big(g, "Integrated circuit", 350, 160, a=ease((s - .3) / .6), sub="many parts, one piece of semiconductor")
    if 0 < i < 5: note(g)
    chap(g, L, 1, "One Material")


def flaw(g, t, L):
    i, s = L.i, L.s(L.i); bench(g, t)
    if i <= 2:
        z = (150, 190, 300)[i] + 8 * s; sliver(g, Cam(.35 + .02 * t, -.62, z, CX, 540, 3000), t, 1 if i != 2 else .4 + .6 * ease(s / 2.6)); note(g, "Illustration")
        if i == 1: lab(g, "One piece", 1420, 740, 64, "#d9c8ff", kind="serif", a=ease((s - .2) / .4)); lab(g, "Loose wires", 420, 170, 64, "#ffd98a", kind="serif", a=ease((s - 1.6) / .4))
        if i == 2: x = 1230 + 40 * sin(t); g.line([(x + 330, 90), (x, 430)], "#8d98a8", 16); g.line([(x + 390, 90), (x + 6, 432)], "#dfe6f0", 14)
    elif i == 3:
        g.back(t=t)
        for k, (n, r, d) in enumerate((("10", 10, .1), ("10,000", 900, 1.7))):
            a = ease((s - d) / .4); x0 = 200 + k * 860; rng = np.random.default_rng(k); g.rr(x0, 170, 660, 430, 16, sh=lin((x0, 170), (x0 + 660, 600), ["#2f2546", "#120d1e"]), a=a, edge="#6a5a9a")
            for j in range(int(r * a * (1 if k == 0 else .35))): p, q, u, v = rng.random(4); u, v = x0 + 40 + p * 580, 200 + q * 370; w = 60 + 160 * rng.random(); h = np.linspace(0, 1, 8); e = min(x0 + 640, u + w); g.line(list(zip(u + (e - u) * h, v - 60 * h * (1 - h) * 2)), "#ffe08a", 3 if k else 5, .7)
            lab(g, n, x0 + 330, 640, 110, "#ffd98a" if k == 0 else "#ff9aa9", kind="serif", a=a)
    else: jungle(g, t, 1); g.c.drawPaint(K(Color=col("#05070c", .3))); q = ease(s / 2); g.c.drawPaint(K(Color=col("#05070c", .5 * q))); w = 1920 * (1 - .72 * q); sliver(g, Cam(.35, -.62, 60 + 130 * q, CX, 520, 3000), t); note(g, "Illustration")


def valley(g, t):
    """캘리포니아의 과수원과 낮은 언덕"""
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 760), ["#3f78b8", "#a8d0e8", "#ffe8c0"]))); g.glow(1050, 230, 420, "#fff0c0", .8)
    for n, (c, y, a) in enumerate((("#7a94a8", 520, 70), ("#8a9a6a", 590, 50), ("#a8a45a", 650, 28))): g.poly([(-10, 940)] + [(x, y - a * sin(x * .003 + n * 2) - a * .4 * sin(x * .009 + n)) for x in range(-10, 1941, 30)] + [(1930, 940)], c)
    for r in range(4):
        for k in range(16 - r): x = -40 + k * (128 + r * 14) + r * 40; y = 690 + r * 58; z = .7 + r * .22; g.rr(x - 4 * z, y, 8 * z, 40 * z, 2, "#4a3222"); g.oval(x, y - 14 * z, 36 * z, 32 * z, sh=rad(x - 10 * z, y - 26 * z, 50 * z, ["#ffe0ea", "#e8a8bc", "#8a5a70"]))
    cam = Cam(-.35, -.08, 90, 1330, 650, 3400); g.box(cam, -3.4, 3.4, -1.2, 0, 0, 2, "#e8dcc8", edge=.3)
    for c in range(9): q = cam([(-3.1 + c * .7, -.9, 0), (-2.65 + c * .7, -.9, 0), (-2.65 + c * .7, -.4, 0), (-3.1 + c * .7, -.4, 0)])[:, :2]; g.poly(q, "#3a4a66")


def eight(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: valley(g, t); note(g, "Illustration"); g.place("California", "South of San Francisco", s - .2, 110, 150)
    elif i == 1: solo(g, t, 1300, "#8fb0ea"); note(g, "Illustration, not an actual likeness"); g.name("William Shockley", "Shockley Semiconductor Laboratory", s - .5, 180, 420)
    elif i <= 3:
        lamp_room(g, t, "#33302c" if i == 3 else "#22304a"); q = ease((s - (2.4 if i == 2 else 0)) / 2.4)
        for k in range(8):
            x = 330 + k * 180 if i == 2 else 420 + k * 180 - 40 * q; bust(g, x + (60 * q if i == 2 else 0), 640 + 30 * (k % 2), .9, t, mix("#ffcf94", "#5f7fb0", q) if i == 2 else "#ffcf94", 1, k * 2, .5 * (i == 3))
        if i == 3: g.hd("Fairchild Semiconductor", CX, 130, 84, "#ffd98a", "serif", "c", ease((s - 2.6) / .5)); g.hd("1957", CX, 250, 44, WH, "body", "c", ease((s - 2.8) / .5))
        likeness(g)
    else:
        lamp_room(g, t); [(g.glow(x, 330, 420, "#ffdca8", .3), bust(g, x, 600, 1.3, t, "#ffcf94", 1, k * 3, .8 - 1.6 * k)) for k, x in enumerate((620, 1300))]
        g.name("Jean Hoerni", "Physicist", s - .8, 110, 150); g.name("Robert Noyce", "Physicist", s - 2.8, 1440, 150); likeness(g)


PC = lambda: Cam(0, -.40, 150, CX, 560, 5200)
WIN = ((-4.0, -3.3), (-.45, .45), (1.55, 2.15))


def planar_(g, t, glass=1.0, win=0.0, metal=0.0, etch=1.0, bare=False, cam=None, x0=5.0):
    """플래너 트랜지스터의 단면. glass 유리, win 창, metal 알루미늄이 덮인 정도, etch 필요 없는 금속이 남은 정도(1 전부, 0 배선만)"""
    cam = cam or PC(); B = lambda *a, **k: g.box(cam, *a, **k)
    B(-x0, x0, 0, 1.7, -1.2, 1.2, N, 1.0, edge=.3); B(-2.6, 2.6, -.004, .95, -1.2, 1.21, "#b84a5c", 1.0, edge=.5); B(-1.0, 1.0, -.008, .48, -1.2, 1.22, N, 1.0, edge=.5)
    if bare:
        for x in (-2.6, -1.0, 1.0, 2.6): p = cam([(x, 0, -1.2), (x, 0, 1.2)])[:, :2]; g.line(p, "#ff6a5a", 8, .6 + .4 * sin(t * 4 + x), 1)
    if glass > 0:
        xs = [-x0]
        for a, b in WIN if win > 0 else (): m = (a + b) / 2; xs += [m + (a - m) * win, m + (b - m) * win]
        xs.append(x0)
        for a, b in zip(xs[::2], xs[1::2]): B(a, b, -.26 * glass, 0, -1.2, 1.2, GLASS, .5 * glass, edge=.55 * glass)
    if metal > 0:
        if etch > .02: B(-x0, x0, -.44, -.26, -1.2, 1.2, AL, metal * etch, edge=.55 * metal * etch)
        for a, b in WIN: B(a, b, -.28, 0, -1.2, 1.2, AL, metal, edge=.55 * metal)
        if etch < 1:
            for a, b in ((-4.9, -3.1), (-.65, .65), (1.35, 4.9)): B(a, b, -.44, -.26, -.7, .7, GOLD if etch < .1 else AL, metal)
    return cam


def mesa(g, t, dirt=0):
    cam = PC(); B = lambda *a, **k: g.box(cam, *a, **k); B(-5, 5, .7, 1.7, -1.2, 1.2, N, 1.0, edge=.3); B(-2.4, 2.4, .3, .7, -.9, .9, "#b84a5c", 1.0); B(-1.6, 1.6, 0, .3, -.7, .7, N, 1.0)
    for y, x, z in ((.7, 2.4, .92), (.3, 1.6, .72)): g.line(cam([(-x, y, z), (x, y, z)])[:, :2], "#ff6a5a", 9, .6 + .4 * sin(t * 4), 1)
    for j in range(int(26 * dirt)): u = (t * .22 + j * .137) % 1; X = 460 + (j * 233) % 1000; g.oval(X + 24 * sin(t + j), 130 + 430 * u, 7 + j % 5, 6 + j % 4, "#c8a878", a=.85 * min(1, 6 * u) * min(1, 5 * (1 - u)))


def planar(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    if i == 1: q = ease((s - 3.8) / 1.2); planar_(g, t, 1 - q, .9); lab(g, "Glass" if q < .5 else "Removed", CX, 220, 76, "#dff4ff" if q < .5 else "#ff9aa9", kind="serif")
    elif i == 2: mesa(g, t, ease((s - .5) / 1)); lab(g, "Junctions left bare", CX, 200, 72, "#ff9aa9", kind="serif", a=ease((s - 2.6) / .5))
    elif i == 3: planar_(g, t, ease((s - 1.8) / 1.4), bare=s < 3); lab(g, "Leave it on", CX, 200, 84, "#dff4ff", kind="serif", a=ease((s - 1.8) / .5))
    elif i == 4:
        planar_(g, t, 1, .0)
        for j in range(16): u = (t * .3 + j * .137) % 1; X = 380 + (j * 233) % 1160; g.oval(X, 130 + 330 * u, 8, 7, "#c8a878", a=.8 * min(1, 5 * (1 - u)))
        lab(g, "Flat, and sealed", CX, 190, 84, "#ffd98a", kind="serif", a=ease((s - 2.8) / .5))
    elif i == 5: planar_(g, t, 1); g.c.drawPaint(K(Color=col("#05070c", .72))); big(g, "The planar process", 350, 150, a=ease(s / .5), sub="Jean Hoerni, Fairchild Semiconductor, 1959")
    if 0 < i < 5: note(g)
    chap(g, L, 2, "Leave the Glass On")


def lines_top(g, t, n, q=1.0, x0=300, y0=170, w=1320, h=560):
    """위에서 본 배선. n: 줄 수"""
    g.rr(x0, y0, w, h, 14, sh=lin((x0, y0), (x0 + w, y0 + h), ["#1c4a50", "#0b2226"]), edge="#4fa8a0"); rng = np.random.default_rng(12); d = h / (n + 1)
    for k in range(n):
        y = y0 + (k + 1) * d; a, b = rng.uniform(.04, .30), rng.uniform(.70, .96); m = a + (b - a) * rng.random(); j = d * rng.integers(-1, 2) * .5; e = x0 + w * (a + (b - a) * q)
        P_ = [(x0 + w * a, y), (min(e, x0 + w * m), y), (min(e, x0 + w * m), y + j), (e, y + j)]; g.line(P_, GOLD, max(1.5, d * .42), 1, .25 if n < 30 else 0)
        if n < 30: [g.rr(p[0] - d * .4, p[1] - d * .4, d * .8, d * .8, 3, "#ffe9b0") for p in (P_[0], P_[-1])]


def noyce(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    if i == 1:
        lamp_room(g, t, "#33302c"); g.rr(300, 700, 1320, 34, 6, sh=lin((0, 700), (0, 734), ["#a87a50", "#3a2616"])); g.rr(330, 734, 1260, 200, 2, "#0b0705"); bust(g, 560, 620, 1.05, t, "#8fb0ea", 1, 0, .8); [bust(g, x, 620, 1.0, t, "#ffcf94", 1, x, -.7) for x in (1180, 1430)]
        g.rr(820, 640, 180, 62, 3, "#f4ecda"); [g.rr(838, 654 + k * 14, 130 - 20 * k, 5, 2, "#8a7c62") for k in range(3)]; lab(g, "What else could you do with this?", CX, 160, 66, "#ffd98a", kind="serif", a=ease((s - 2.8) / .5)); note(g, "Illustration, not an actual likeness")
    elif i == 2:
        planar_(g, t, 1); a = ease((s - 2.8) / .5); lab(g, "Glass blocks electricity", CX, 190, 76, "#dff4ff", kind="serif", a=a)
        for j in range(8): u = abs((t * .8 + j / 8) % 1 - .5) * 2; g.el(560 + j * 115, 330 + 120 * (1 - u), 12, a)
    elif i == 3: planar_(g, t, 1, 0, ease((s - .6) / 1)); lab(g, "Metal on top of glass", CX, 190, 76, "#ffd98a", kind="serif", a=ease((s - .8) / .5))
    elif i == 4:
        d = L.d(4); w, m, e = ease((s - .4) / 1), ease((s - d * .46) / 1), 1 - ease((s - d * .74) / 1); planar_(g, t, 1, w, m, e); m_ = "1. Open windows" if m <= 0 else "2. Coat with aluminum" if e >= 1 else "3. Remove the rest"; lab(g, m_, CX, 190, 76, "#ffd98a", kind="serif")
    elif i == 5: planar_(g, t, 1, 1, 1, 0) if s < 1.8 else lines_top(g, t, 9, ease((s - 1.8) / .8)); lab(g, "All at once", CX, 760, 66, "#ffd98a", kind="serif", a=ease((s - 2.2) / .4))
    elif i == 6: n = 10 if s < L.d(6) * .55 else 90; lines_top(g, t, n, ease((s - (0 if n == 10 else L.d(6) * .55)) / .5)); lab(g, "Ten wires" if n == 10 else "Ten thousand", CX, 755, 76, "#ffd98a", kind="serif")
    if i in (2, 3, 4): note(g)
    chap(g, L, 3, "Print the Wires")


def credit(g, t, L):
    i, s = L.i, L.s(L.i)
    if i in (0, 1):
        lamp_room(g, t); [(g.glow(x, 330, 420, "#ffdca8", .3), bust(g, x, 600, 1.3, t, "#ffcf94", 1, k * 3, .8 - 1.6 * k)) for k, x in enumerate((620, 1240))]
        if i: g.name("Jack Kilby", "Parts in one piece", s - .1, 110, 150); g.name("Robert Noyce", "A way to connect them", s - 2.2, 1450, 150)
        else: g.hd("?", CX, 200, 300, "#ffd98a", "serif", "c", ease(s / .5))
        likeness(g)
    elif i == 2:
        g.back(t=t); q = ease((s - 3) / .8)
        for k, (m, y) in enumerate((("Texas Instruments", "Jack Kilby"), ("Fairchild", "Robert Noyce"))):
            x = 520 + k * 880 + (170 - 340 * k) * q; g.rr(x - 250, 250, 500, 420, 8, sh=lin((x - 250, 250), (x + 250, 670), ["#fffaf0", "#cdbf9c"])); g.hd("PATENT", x, 290, 52, "#5a4a30", "serif", "c", 1, False); [g.rr(x - 190, 400 + r * 34, 380 - 60 * (r % 3), 8, 3, "#9a8c6c") for r in range(4)]; g.hd(m, x, 540, 42, "#2a2418", "sub", "c", 1, False); g.hd(y, x, 600, 34, "#5a4a30", "body", "c", 1, False)
        lab(g, "1966   Shared", CX, 740, 76, "#ffd98a", kind="serif", a=q)
    elif i == 3:
        g.back("#33280f", t=t); g.glow(CX, 400, 560, GOLD, .5); g.oval(CX, 400, 210, 210, sh=rad(CX - 70, 320, 340, ["#fff6d0", GOLD, "#8a5a10"])); g.oval(CX, 400, 176, 176, None, a=.8, edge="#fff0c0", ew=5); lab(g, "2000", CX, 325, 110, "#5a3a08", kind="serif"); lab(g, "Nobel Prize in Physics", CX, 670, 76, "#ffd98a", kind="serif", a=ease((s - 1.6) / .5)); lab(g, "Jack Kilby", CX, 780, 46, WH)
    else: solo(g, t, CX, "#8fa8d8", "#1c2436"); g.shade("b"); lab(g, "Robert Noyce   1927 – 1990", CX, 760, 60, WH, kind="serif", a=ease((s - .6) / .6)); g.src("Illustration, not an actual likeness", .6)


def die(g, x, y, w, h, t=0, seed=1, n=10, glow_=0, c="#1f5a5e"):
    """위에서 본 칩: 테두리의 접점, 안쪽의 구역과 배선"""
    if glow_: g.glow(x + w / 2, y + h / 2, max(w, h) * .9, "#4fd8c8", .35 * glow_)
    g.rr(x, y, w, h, 6, sh=lin((x, y), (x + w, y + h), [mix(c, "#ffffff", .25), c, mix(c, "#000000", .5)]), edge="#8fe0d8", ew=2); rng = np.random.default_rng(seed); m = w * .09
    for k in range(9):
        for px, py in ((x + m * .3 + k * (w - m) / 8.4, y + m * .2), (x + m * .3 + k * (w - m) / 8.4, y + h - m * .75), *(((x + m * .2, y + m * .3 + k * (h - m) / 8.4), (x + w - m * .75, y + m * .3 + k * (h - m) / 8.4)) if 0 < k < 8 else ())): g.rr(px, py, m * .5, m * .5, 1, "#ffe08a")
    X = [0] + sorted(rng.uniform(.15, .85, 3)) + [1]; Y = [0] + sorted(rng.uniform(.2, .8, 2)) + [1]; iw, ih = w - 2 * m, h - 2 * m
    for a in range(4):
        for b in range(3):
            u, v, W_, H_ = x + m + X[a] * iw, y + m + Y[b] * ih, (X[a + 1] - X[a]) * iw - 4, (Y[b + 1] - Y[b]) * ih - 4
            if W_ < 6 or H_ < 6: continue
            q = ("#3a7fb0", "#7a5fb8", "#b88a3a", "#3aa07a", "#a84a6a")[rng.integers(5)]; g.rr(u, v, W_, H_, 2, mix(q, "#0a1a1e", .45)); k = max(3, int((W_ if (a + b) % 2 else H_) / max(3, w / (n * 4))))
            for r in range(k):
                e = (r + .5) / k
                g.line([(u + e * W_, v + 2), (u + e * W_, v + H_ - 2)] if (a + b) % 2 else [(u + 2, v + e * H_), (u + W_ - 2, v + e * H_)], mix(q, "#ffffff", .35), max(1, w / (n * 11)), .7)


def wafer(g, x, y, r, n, t=0, a=1.0, c="#2f7f84"):
    """실리콘 판 하나에 나란히 찍힌 칩. n: 한 줄의 칩 수"""
    g.glow(x, y, r * 1.4, "#3fb8b0", .25 * a); g.oval(x, y, r, r, sh=skia.GradientShader.MakeSweep(x, y, [col(v) for v in ("#6fb8c8", "#2a5a70", "#8a7fc0", "#2a6a6a", "#c0a878", "#2a5a70", "#6fb8c8")]), a=a); d = 2 * r / n
    for i in range(n):
        for j in range(n):
            u, v = x - r + i * d, y - r + j * d
            if max(np.hypot(u + p - x, v + q - y) for p in (0, d) for q in (0, d)) < r * .97: g.rr(u + d * .06, v + d * .06, d * .88, d * .88, max(1, d * .04), mix(c, "#ffffff", .10 + .12 * ((i * 7 + j * 5) % 3)), a=a * .85); (g.rr(u + d * .2, v + d * .2, d * .35, d * .5, 1, "#ffe0a0", a=.5 * a) if d > 22 else None)
    g.oval(x, y, r, r, None, a=a, edge="#dff4ff", ew=4)


def dip(g, x, y, k, m="", c="#1b1e26"):
    """다리가 달린 칩 포장"""
    for j in range(8):
        for d in (-1, 1): g.rr(x + (-259 + j * 70) * k, y + (92 if d > 0 else -150) * k, 28 * k, 58 * k, 4 * k, sh=lin((x + (-259 + j * 70) * k, 0), (x + (-231 + j * 70) * k, 0), ["#8d98a8", "#f4f7fb", "#6b7688"]))
    g.rr(x - 300 * k, y - 100 * k, 600 * k, 200 * k, 12 * k, sh=lin((x, y - 100 * k), (x, y + 100 * k), [mix(c, "#ffffff", .3), c, "#07080b"]), edge="#59627a"); g.oval(x - 300 * k, y, 26 * k, 26 * k, "#07080b"); lab(g, m, x, y - 48 * k, int(72 * k), "#e8edf5", kind="sub")


def moon(g, t, x=1360, y=420, r=300):
    g.back("#0a1020", "#010206", CX, 400, 1400, False); rng = np.random.default_rng(4)
    for a, b, c in rng.random((170, 3)): g.oval(a * 1920, 80 + b * 840, .8 + 1.5 * c, .8 + 1.5 * c, "#dfe9ff", a=.3 + .6 * c * abs(sin(t * .7 + a * 30)))
    g.glow(x, y, r * 1.6, "#a8b8d8", .3); g.oval(x, y, r, r, sh=rad(x - r * .4, y - r * .4, r * 1.5, ["#f4f2ea", "#b8b6ae", "#5a5a60", "#101218"], [0, .4, .75, 1]))
    for a, b, c in np.random.default_rng(9).random((26, 3)):
        q, z = a * 6.28, (b ** .5) * .86; X, Y, R = x + r * z * cos(q), y + r * z * sin(q), r * (.025 + .09 * c * c); g.oval(X, Y, R, R * .9, "#6a6a6e", a=.45); g.oval(X + R * .15, Y + R * .2, R * .85, R * .75, "#c4c2ba", a=.35)


def craft(g, x, y, k, a):
    """사령선과 기계선의 단순한 모습"""
    c = g.c; c.save(); c.translate(x, y); c.rotate(a); M = ["#59626f", "#f4f7fb", "#8d98a8", "#2a303a"]
    g.poly([(-150 * k, -20 * k), (-215 * k, -60 * k), (-215 * k, 60 * k), (-150 * k, 20 * k)], sh=lin((0, -60 * k), (0, 60 * k), M)); g.rr(-150 * k, -62 * k, 210 * k, 124 * k, 4 * k, sh=lin((0, -62 * k), (0, 62 * k), M)); g.poly([(62 * k, -62 * k), (150 * k, -14 * k), (150 * k, 14 * k), (62 * k, 62 * k)], sh=lin((0, -62 * k), (0, 62 * k), ["#a89a80", "#fff6e0", "#8a7c62", "#2a2418"])); [g.line([(u * k, -60 * k), (u * k, 60 * k)], "#2a303a", 2, .5) for u in (-90, -20)]; c.restore()


def line_(g, t, n=6):
    """공장의 흐름: 판이 줄지어 지나간다"""
    g.back("#1c2a3a", t=t, dust=False); g.rr(-20, 610, 1960, 60, 4, sh=lin((0, 610), (0, 670), ["#59626f", "#14171d"])); [g.orb((k * 130 + t * 70) % 2080 - 80, 690, 26, "#59626f") for k in range(16)]
    for k in range(n): x = (k * 2200 / n + t * 70) % 2200 - 140; wafer(g, x, 440, 158, 9)


def apollo(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: g.back(t=t); g.rr(560, 230, 800, 460, 20, sh=lin((560, 230), (1360, 690), ["#22314a", "#0b1220"]), edge="#33456b"); dip(g, CX, 430, 1.0); lab(g, "Who would buy it?", CX, 730, 72, "#ffd98a", kind="serif", a=ease((s - .8) / .5))
    elif i == 1:
        g.back(t=t); g.rr(360, 740, 1200, 6, 2, "#59627a")
        for m, x, h, c, d in (("Ordinary parts", 660, 190, "#8fa0bb", .2), ("The same circuit, on a chip", 1260, 470, GOLD, 1.0)): q = ease((s - d) / .7); g.rr(x - 130, 740 - h * q, 260, h * q, 6, sh=lin((x - 130, 0), (x + 130, 0), [mix(c, "#ffffff", .3), mix(c, "#000000", .35)])); lab(g, m, x, 770, 44, a=q)
        lab(g, "Price, around 1961 (illustrative)", CX, 170, 38, "#aeb8c9")
    elif i == 2: moon(g, t, 1500, 330, 190); craft(g, 420 + 70 * s, 600 - 26 * s, 1.0, -20); note(g, "Illustration")
    elif i == 3: moon(g, t); craft(g, 480 + 26 * s, 690 - 9 * s, 1.25, -20); note(g, "Illustration"); [lab(g, m, 480, 190 + k * 86, 66, "#ffd98a", kind="serif", a=ease((s - d * L.d(3)) / .4)) for k, (m, d) in enumerate((("Small", .56), ("Light", .68), ("Reliable", .80)))]
    elif i == 4: g.back("#2a2118", t=t); g.hd("1962", CX, 190, 60, "#ffd98a", "serif", "c"); big(g, "200 chips", 290, 170, a=ease((s - 1.4) / .5)); g.hd("$29.10 each", CX, 560, 110, "#ffd98a", "serif", "c", ease((s - 4.4) / .5))
    elif i == 5:
        g.back(t=t); q = L.q(5, 1); n = int(1100 * q)
        for k in range(n): g.rr(230 + (k % 50) * 29.4, 200 + (k // 50) * 22, 22, 14, 2, "#2a3040" if k % 3 else "#39445c", edge="#8d99ac", ew=1)
        g.c.drawPaint(K(Color=col("#05070c", .55))); big(g, "about 200,000", 370, 170, "#ffd98a", ease((s - 1.4) / .5))
    elif i == 6: line_(g, t); note(g, "Illustration")
    elif i == 7:
        g.back(t=t); q = ease((s - 1.4) / 1.6); y = 330; X = np.linspace(330, 1590, 40); Y = 260 + 420 * (1 - np.exp(-(X - 330) / 420)); m = int(2 + 38 * q); g.line([(330, y + 170), (1590, y + 170)], "#8fa0bb", 5, .9); lab(g, "Building it by hand", 1590, y + 110, 40, "#aeb8c9", "r"); g.line(list(zip(X, Y))[:m], GOLD, 9, 1, .7, True); lab(g, "Chip price", 420, 210, 48, "#ffd98a", "l"); lab(g, "1964", CX, 760, 64, WH, kind="serif"); lab(g, "Illustrative curve", 44, 868, 24, "#8f9bb0", "l")
    else:
        g.back(t=t)
        for k in range(12): x = 330 + (k % 4) * 420; dip(g, x, 270 + k // 4 * 210, .5) if s > k * .12 else None


def moore(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    X = lambda yr: 380 + (yr - 1959) * 72; Y = lambda p: 770 - p * 34
    if 1 <= i <= 3:
        g.line([(380, 200), (380, 770), (1620, 770)], "#8fa0bb", 5); [lab(g, str(y), X(y), 790, 36, "#aeb8c9") for y in (1959, 1965, 1970, 1975)]; lab(g, "Parts on one chip", 400, 160, 36, "#aeb8c9", "l"); [(g.line([(380, Y(p)), (1620, Y(p))], "#59627a", 1.5, .5), lab(g, m, 360, Y(p) - 24, 32, "#aeb8c9", "r")) for p, m in ((0, "1"), (6, "64"), (10, "1,024"), (16, "65,536"))]
        P_ = [(1959, 0), (1962, 3), (1963, 4), (1964, 5), (1965, 6)]
        for k, (y, p) in enumerate(P_): a = ease((s - 1.6 - k * .35) / .3) if i == 1 else 1; g.glow(X(y), Y(p), 60 * a, GOLD, .7); g.orb(X(y), Y(p), 14 * a + .1, GOLD)
        if i >= 2: g.line([(X(1959), Y(0)), (X(1965), Y(6))], GOLD, 6, ease(s / .6) if i == 2 else 1)
        if i == 2: lab(g, "×2 every year", 1180, 330, 96, "#ffd98a", kind="serif", a=ease((s - 1.4) / .5))
        if i == 3:
            q = ease((s - .5) / 2.2); [g.line([(X(1965 + 10 * u), Y(6 + 10 * u)), (X(1965 + 10 * (u + .025)), Y(6 + 10 * (u + .025)))], "#ffe08a", 5) for u in np.arange(0, q, .05)]
            if q > .95: g.glow(X(1975), Y(16), 110, GOLD, .9); g.orb(X(1975), Y(16), 17, GOLD); lab(g, "65,000", X(1975) - 40, Y(16) - 120, 84, "#ffd98a", "r", kind="serif")
        lab(g, "Redrawn, simplified", 1876, 868, 24, "#8f9bb0", "r")
    elif i == 4: wafer(g, CX, 500, 370, 11, t)
    elif i in (5, 6):
        for k, (n, m) in enumerate(((7, "Large parts"), (21, "Small parts"))): x = 560 + k * 800; wafer(g, x, 430, 260, n); lab(g, m if i == 5 else ("fewer, each costs more", "many, each costs less")[k], x, 730, 50, "#ffd98a" if k and i == 6 else WH, kind="serif", a=1 if i == 5 else ease((s - .8 * k) / .4))
        lab(g, "Same cost to process", CX, 810, 60, "#ffd98a", kind="serif", a=ease((s - 1.4) / .5)) if i == 5 else None
        note(g)
    elif i == 7: big(g, "Moore's Law", 300, 190, "#ffd98a", ease((s - 2.6) / .5)); lab(g, "×2 every two years", CX, 620, 72, a=ease((s - 1.2) / .5), kind="serif")
    elif i == 8:
        g.back("#1c2a3a", t=t, dust=False)
        for k in range(14): q = ease((s - k * .28) / .5); x = 160 + k * 118; h = 30 + k * 38; g.rr(x, 800 - h * q, 100, h * q + 200, 4, sh=lin((x, 0), (x + 100, 0), ["#8fc4c8", "#1f5a5e"]))
        n = min(13, s / .32); j = int(n); u = n - j; x = 210 + n * 118; g.glow(x, 690 - n * 38, 160, GOLD, .3); bust(g, x, 760 - n * 38 - 26 - 40 * sin(u * pi) * (n < 13), .16, t, GOLD)
    chap(g, L, 4, "Moore's Law")


def cores(g, t, s=0, a=1.0):
    """자석 고리 기억 장치"""
    g.back("#2a2018", "#070504", t=t, dust=False)
    for k in range(13): x = 180 + k * 130; g.line([(x, 90), (x, 910)], "#c8743a", 6); g.line([(x - 2, 90), (x - 2, 910)], "#ffc890", 2)
    for k in range(7): y = 150 + k * 118; g.line([(40, y), (1880, y)], "#c8743a", 6); g.line([(40, y - 2), (1880, y - 2)], "#ffc890", 2)
    for r in range(7):
        for k in range(13):
            x, y = 180 + k * 130, 150 + r * 118; on = (k * 5 + r * 3 + int(t * 1.2 + k * .3)) % 5 == 0; c = g.c; c.save(); c.translate(x, y); c.rotate(45 if (k + r) % 2 else -45)
            g.oval(0, 0, 42, 20, None, edge="#1a1c22", ew=17); g.oval(-1, -2, 42, 20, None, edge="#ffcf70" if on else "#6b7688", ew=6); c.restore()
            if on: g.glow(x, y, 90, GOLD, .5)


def intel(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: lamp_room(g, t, "#33302c"); [(g.glow(x, 330, 420, "#ffdca8", .3), bust(g, x, 600, 1.3, t, "#ffcf94", 1, k * 3, .5)) for k, x in enumerate((620, 1300))]; g.name("Robert Noyce", "", s - .8, 110, 150); g.name("Gordon Moore", "", s - 1.3, 1440, 150); likeness(g)
    elif i == 1: g.back(t=t); big(g, "Intel", 270, 230, a=ease((s - .8) / .5)); g.hd("integrated electronics", CX, 610, 76, "#ffd98a", "serif", "c", ease((s - 2.2) / .5))
    elif i == 2: g.back(t=t); lab(g, "Computer", 600, 380, 110, "#6f7f98", kind="serif"); g.line([(370, 455), (370 + 460 * ease((s - 1) / .5), 455)], "#ff9aa9", 7); lab(g, "Memory", 1330, 370, 140, "#ffd98a", kind="serif", a=ease((s - 2) / .5))
    elif i == 3: cores(g, t); note(g, "Illustration")
    elif i == 4: g.back(t=t); die(g, 330, 210, 520, 520, t, 5, 12, 1); lab(g, "Intel 1103", 1290, 260, 100, kind="serif", a=ease((s - .6) / .5)); lab(g, "1970", 1290, 400, 60, "#ffd98a", a=ease((s - .8) / .5)); lab(g, "1,024 bits", 1290, 520, 90, "#ffd98a", kind="serif", a=ease((s - 3) / .5)); lab(g, "Chip drawing is illustrative", 44, 868, 24, "#8f9bb0", "l")
    else:
        q = ease((s - 1.8) / 2); cores(g, t); g.c.drawRect(skia.Rect.MakeLTRB(0, 80, 1920 * (.45 + .55 * q), 920), K(Color=col("#0a1626", .93)))
        for k in range(6): bucket(g, 240 + (k % 3) * 300, 190 + k // 3 * 340, .72, .85 if k % 3 != 1 else .1, t)
        note(g, "Illustration")


def calc(g, x, y, k, t, on=1):
    """탁상 계산기"""
    g.oval(x, y + 270 * k, 420 * k, 36 * k, "#000000", a=.6, soft=20); g.poly([(x - 320 * k, y - 200 * k), (x + 320 * k, y - 200 * k), (x + 400 * k, y + 260 * k), (x - 400 * k, y + 260 * k)], sh=lin((0, y - 200 * k), (0, y + 260 * k), ["#f0e8d6", "#a89a80"]))
    g.rr(x - 270 * k, y - 170 * k, 540 * k, 100 * k, 10 * k, "#14100c", edge="#5a4a38"); lab(g, f"{int(t * 137) % 100000:,}" if on else "", x, y - 158 * k, int(62 * k), "#ff9a5a", kind="sub")
    for r in range(4):
        for c in range(6): u = x + (-250 + c * 100) * k * (1 + r * .04); v = y + (-10 + r * 62) * k; d = on and (int(t * 5) * 7) % 24 == r * 6 + c; g.rr(u - 38 * k, v - 22 * k + 5 * d, 76 * k, 46 * k, 8 * k, sh=lin((0, v - 22 * k), (0, v + 24 * k), ["#ffffff", "#c8c0b0"] if c < 4 else ["#8fb0d8", "#3a5a88"]))


def micro(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    if i == 1: g.back("#33291f", "#070504", CX, 480, 1200, False); calc(g, CX, 430, 1.25, t); note(g, "Illustration"); lab(g, "Busicom, Japan", 1640, 180, 52, "#ffd98a", kind="serif", a=ease((s - .8) / .5))
    elif i == 2:
        rng = np.random.default_rng(2); P_ = [(300 + (k % 5) * 330, 240 + k // 5 * 200) for k in range(15)]
        for k in range(34): a, b = P_[rng.integers(15)], P_[rng.integers(15)]; g.line([a, (b[0], a[1]), b], ("#c23a40", "#5f7fc0", "#3f7f6a")[k % 3], 4, .7)
        [dip(g, x, y, .36) for x, y in P_[:int(6 + 9 * L.q(2, 2))]]; lab(g, "Too complicated", CX, 780, 76, "#ff9aa9", kind="serif", a=ease((s - 2.0) / .5))
    elif i == 3:
        dip(g, 560, 450, 1.0); a = ease((s - 3) / .4); g.arrow(1260, 450, 940, 450, GOLD, 10, a)
        for k, m in enumerate(("Calculator", "Cash register", "Traffic light")): q = ease((s - 3 - k * .5) / .4); g.rr(1290, 250 + k * 150, 440, 110, 16, sh=lin((0, 250 + k * 150), (0, 360 + k * 150), ["#22314a", "#0b1220"]), a=q, edge=GOLD if int(t * 1.2) % 3 == k else "#33456b", ew=4, ea=q); lab(g, m, 1510, 272 + k * 150, 48, a=q)
        lab(g, "One general chip", 560, 660, 56, kind="serif"); lab(g, "Software decides the job", 1510, 730, 48, "#ffd98a", kind="serif", a=a)
    elif i == 4:
        lamp_room(g, t); N_ = (("Federico Faggin", "design lead"), ("Ted Hoff", "the concept"), ("Stan Mazor", "the concept"), ("Masatoshi Shima", "Busicom"))
        for k, (m, w) in enumerate(N_): x = 330 + k * 420; bust(g, x, 600, 1.0, t, "#ffcf94", 1, k * 2); g.bar(x - 200, 690, 400, 150, "#05070c", .8); lab(g, m, x, 704, 46, kind="serif"); lab(g, w, x, 774, 32, "#ffd98a")
        g.src("Illustration, not an actual likeness", .6)
    elif i == 5: die(g, 420, 180, 420, 560, t, 11, 9, 1); lab(g, "about 2,300", 1330, 330, 130, "#ffd98a", kind="serif", a=ease((s - .6) / .5)); lab(g, "transistors", 1330, 510, 64, a=ease((s - .9) / .5)); lab(g, "Chip drawing is illustrative", 44, 868, 24, "#8f9bb0", "l")
    elif i == 6: g.c.drawPaint(K(Color=col("#1a0c10", .5))); dip(g, CX, 380, 1.3, "4004"); g.rr(CX - 330, 600, 660, 130, 12, "#7a2430", a=ease((s - 1.4) / .3), edge="#ff9aa9"); lab(g, "Property of Busicom", CX, 626, 60, WH, kind="serif", a=ease((s - 1.4) / .3))
    elif i == 7:
        q = ease((s - 1) / 1.4); lab(g, "Intel", 420, 220, 90, kind="serif"); lab(g, "Busicom", 1500, 220, 90, kind="serif"); g.arrow(620, 430, 620 + 660 * q, 430, "#8fd8a0", 12); lab(g, "$60,000", CX, 330, 72, "#a8f0b8", kind="serif", a=q); r = ease((s - 3.8) / 1.2); g.arrow(1280, 640, 1280 - 660 * r, 640, GOLD, 12, r); lab(g, "Right to sell it", CX, 540, 64, "#ffd98a", kind="serif", a=r); lab(g, "(except for calculators)", CX, 700, 40, "#aeb8c9", a=ease((s - 5.5) / .4))
    elif i == 8: g.glow(CX, 420, 700, GOLD, .25); dip(g, CX, 400, 1.6, "4004"); lab(g, "November 1971", CX, 650, 80, "#ffd98a", kind="serif", a=ease(s / .5)); note(g, "Illustration")
    chap(g, L, 5, "The Microprocessor")


def million(g, t, L):
    i, s = L.i, L.s(L.i); D_ = ((1971, "2,300", 9), (1978, "29,000", 16), (1985, "275,000", 30), (1989, "1,000,000+", 52))
    if i == 4: g.back("#0a1a22", dust=False); chip(g, t, L.q(4, 5)); return
    y, m, n = D_[i]; g.back(t=t); w = 380 + 60 * i; die(g, 560 - w / 2, 470 - w / 2, w, w, t, 20 + i, n, ease(s / .4)); a = ease(s / .35); lab(g, str(y), 1330, 270, 80, "#aeb8c9", kind="serif", a=a); lab(g, m, 1330, 390, 150 if i < 3 else 160, "#ffd98a", kind="serif", a=a); lab(g, "transistors", 1330, 600, 56, a=a); lab(g, "Chip drawings are illustrative", 44, 868, 24, "#8f9bb0", "l")


def close(g, t, L):
    i, s = L.i, L.s(L.i)
    C = [("One Material", "Every part from\nthe same piece", "#c8b4ff"), ("Planar", "Leave the glass on,\nlet it protect", "#dff4ff"), ("Printed Wires", "Connect everything\nin one step", GOLD), ("Moore's Law", "Smaller parts are\ncheaper parts", "#8fe0d8"), ("Processor", "Software gives\nthe chip a job", E)]
    if i <= 5:
        g.back(t=t); g.hd("Reviewing the Record", CX, 130, 60, "#ffd98a", "serif", "c", ease(t / .6))
        for k, (a, b, c) in enumerate(C):
            q = ease(L.s(k + 1) / .5) if i > k else 0
            if q <= 0: continue
            x, on = 56 + k * 366, i == k + 1; y = 260 + 30 * (1 - q); cx, cy = x + 172, y + 170
            if on: g.rr(x, y, 344, 580, 24, c, a=.35, soft=20)
            g.rr(x, y, 344, 580, 24, sh=lin((x, y), (x + 300, y + 580), ["#22314a", "#0b1220"]), a=q, edge=c if on else "#33456b", ew=4 if on else 2, ea=q)
            if k == 0: parts(g, t, None, (1, 1, 1), cy, 24, False, cx)
            elif k == 1: planar_(g, t, 1, cam=Cam(0, -.4, 29, cx, cy - 10, 5200))
            elif k == 2: lines_top(g, t, 7, 1, x + 32, y + 60, 280, 220)
            elif k == 3: wafer(g, cx, cy, 120, 13)
            else: dip(g, cx, cy, .48, "4004")
            lab(g, a, cx, y + 324, 48, kind="serif", a=q); [lab(g, r, cx, y + 430 + j * 48, 31, "#cdd6e6", a=q) for j, r in enumerate(b.split("\n"))]
    elif i == 6: g.back(t=t); q = ease((s - 2.6) / .8); (solder(g, t, s) if q < .5 else lines_top(g, t, 40, ease((s - 3.0) / 1.2))); g.c.drawPaint(K(Color=col("#05070c", 1 - abs(q * 2 - 1))))
    elif i == 7:
        g.back("#33302c", "#060505", CX, 420, 1200, False); g.poly([(300, 170), (1620, 170), (1860, 800), (60, 800)], sh=lin((0, 170), (0, 800), ["#f4f0e4", "#b8b09a"])); n = int(170 * L.q(7, 1)) + 20; rng = np.random.default_rng(6); T = lambda u, v: (300 - 240 * v + u * (1320 + 480 * v), 170 + 630 * v)
        for k in range(n): u, v = rng.random(2) * .92 + .03; w, h = .03 + .06 * rng.random(), .02 + .05 * rng.random(); g.poly([T(u, v), T(min(.98, u + w), v), T(min(.98, u + w), min(.98, v + h)), T(u, min(.98, v + h))], ("#c23a40", "#3a6ab0", "#3f8f5a", "#c89a2a")[k % 4], .55)
        x, y = T(.45 + .2 * sin(t * .9), .5 + .15 * sin(t * 1.4)); g.line([(x + 210, y - 260), (x + 16, y - 20)], "#c89a2a", 26); g.line([(x + 210, y - 264), (x + 16, y - 24)], "#ffe08a", 9); g.line([(x + 16, y - 20), (x, y)], "#2a2418", 12); note(g, "Illustration")
    else: g.back("#0c2b33", t=t); g.hd("Part 4", CX, 330, 64, "#ffd98a", "serif", "c", ease(s / .5)); g.hd("Who Draws a Million Switches?", CX, 440, 100, WH, "serif", "c", ease((s - .3) / .6))


SCENES = {"open": open_, "title": title, "tyranny": tyranny, "kilby": kilby, "mono": mono, "flaw": flaw, "eight": eight, "planar": planar, "noyce": noyce, "credit": credit, "apollo": apollo, "moore": moore, "intel": intel, "micro": micro, "million": million, "close": close}
MOOD = {"open": [(0, "record"), (1, "suspense"), (6, "dawn")], "title": "drive", "tyranny": [(0, "record"), (2, "suspense")], "kilby": [(0, "record"), (3, "doubt")], "mono": "record", "flaw": "doubt", "eight": [(0, "record"), (2, "suspense"), (4, "record")], "planar": "record", "noyce": "drive", "credit": "doubt", "apollo": [(0, "doubt"), (2, "drive")], "moore": "record", "intel": "record", "micro": [(0, "record"), (6, "suspense"), (8, "dawn")], "million": "drive", "close": [(0, "dawn"), (7, "suspense")]}
HUSH = []
EVENTS = [("open", 0, 0, "thud"), ("open", 2, .1, "whoosh"), ("open", 4, 1.7, "relay"), ("open", 5, .5, "current"), ("open", 6, .2, "ding"), ("title", 0, -.8, "boom"),
          ("tyranny", 0, .1, "relays"), ("tyranny", 1, .4, "sizzle"), ("tyranny", 1, 1.9, "sizzle"), ("tyranny", 3, .4, "snap"), ("tyranny", 3, 2.0, "down"), ("tyranny", 4, 3.6, "boom"), ("tyranny", 5, 0, "paper"), ("tyranny", 5, 2.6, "stamp"),
          ("kilby", 0, 0, "whoosh"), ("kilby", 1, .6, "whoosh"), ("kilby", 2, .4, "tick"), ("kilby", 3, 0, "relays"), ("kilby", 4, 3.8, "ding"), ("mono", 0, 0, "thud"), ("mono", 1, 1.6, "whoosh"), ("mono", 2, .3, "current"), ("mono", 3, 2.6, "relay"), ("mono", 4, 2.2, "ding"), ("mono", 5, .3, "boom"),
          ("flaw", 1, 1.6, "relay"), ("flaw", 2, .2, "tick"), ("flaw", 3, 1.7, "thud"), ("flaw", 4, .2, "down"), ("eight", 0, 0, "whoosh"), ("eight", 1, 0, "thud"), ("eight", 2, 2.4, "down"), ("eight", 3, 0, "thud"), ("eight", 3, 2.6, "stamp"),
          ("planar", 0, 0, "thud"), ("planar", 1, 3.8, "whoosh"), ("planar", 2, .5, "static"), ("planar", 3, 1.8, "whoosh"), ("planar", 4, 2.8, "ding"), ("planar", 5, 0, "stamp"), ("noyce", 0, 0, "thud"), ("noyce", 1, .3, "paper"), ("noyce", 2, 2.8, "current"), ("noyce", 3, .6, "whoosh"), ("noyce", 4, .4, "relay"), ("noyce", 4, lambda d: d * .46, "whoosh"), ("noyce", 4, lambda d: d * .74, "steam"), ("noyce", 5, 1.8, "whoosh"), ("noyce", 6, lambda d: d * .55, "relays"),
          ("credit", 0, 0, "thud"), ("credit", 2, .1, "paper"), ("credit", 2, 3.2, "stamp"), ("credit", 3, .2, "ding"), ("apollo", 1, 1.0, "thud"), ("apollo", 2, .2, "rise"), ("apollo", 4, .1, "typing"), ("apollo", 4, 4.4, "stamp"), ("apollo", 5, 1.4, "boom"), ("apollo", 7, 1.4, "down"), ("apollo", 8, .1, "relays"),
          ("moore", 0, 0, "thud"), ("moore", 1, 1.6, "tick"), ("moore", 2, 1.4, "whoosh"), ("moore", 3, .5, "rise"), ("moore", 3, 2.7, "ding"), ("moore", 5, 1.4, "stamp"), ("moore", 7, 2.6, "boom"), ("moore", 8, .2, "relays"), ("intel", 1, .8, "stamp"), ("intel", 2, 1, "paper"), ("intel", 3, .2, "relays"), ("intel", 4, .5, "ding"), ("intel", 5, .2, "drip"), ("intel", 5, 1.8, "whoosh"),
          ("micro", 0, 0, "thud"), ("micro", 1, .3, "typing"), ("micro", 2, 2.0, "thud"), ("micro", 3, 3, "ding"), ("micro", 5, .6, "whoosh"), ("micro", 6, 1.4, "stamp"), ("micro", 7, 1, "whoosh"), ("micro", 7, 3.8, "whoosh"), ("micro", 8, 0, "boom"),
          ("million", 0, 0, "thud"), ("million", 1, 0, "thud"), ("million", 2, 0, "thud"), ("million", 3, 0, "boom"), ("close", 0, 0, "paper"), ("close", 1, 0, "stamp"), ("close", 2, 0, "stamp"), ("close", 3, 0, "stamp"), ("close", 4, 0, "stamp"), ("close", 5, 0, "stamp"), ("close", 6, .5, "sizzle"), ("close", 6, 3.0, "whoosh"), ("close", 7, -2.1, "rise"), ("close", 8, 0, "boom")]


def thumb(g):
    g.back("#0f3a3e", "#030506", 1420, 480, 1200, dust=False); die(g, 1010, 130, 760, 760, 0, 21, 22, 1)
    g.over.append(("bar", 66, 118, 690, 96, GOLD, 1)); g.hd("SEMICONDUCTORS 3", 90, 130, 64, "#10141c", "sub", shadow=False)
    for k, (s, c) in enumerate((("1,000,000", "#ffd34d"), ("Switches,", WH), ("One Chip", WH))): g.hd(s, 80, 290 + k * 230, 190, c, "sub")
