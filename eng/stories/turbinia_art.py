"""터비니아 편의 장면. 색 약속: 터비니아 금색, 증기와 거품 흰색, 낮은 압력 보라, 높은 압력 주황, 미끄러짐 빨강, 힘 초록. 화면 글자는 영어만 쓴다."""
from ..px import *
from .bitflip_art import clue, stamp
from .comet_art import CX, FL, cos, lab, pi, sin
from .lander_art import big_text, rot
from .ozone_art import note
from .pioneer_art import check, paper

GOLD, LOW, HIGH, SLIP, POW, BRASS = "#d9a441", "#a78bfa", ORANGE, RED, GREEN, "#c98f3c"


def sea(g, t, y=130, top="#3b4a6b", low="#c9a98a", water="#1d4a63", v=14):
    g.sky((0, top), (.5, low), (1, low)); g.rect(0, y, W, H - y, water); g.rect(0, y, W, 1, mix(water, WHITE, .5))
    for i in range(46):
        d = (i * 37 % 100) / 100; Y = y + 5 + d * (FL - y - 8); n = 5 + d * 18; X = (i * 97 + t * v * (.4 + d)) % (W + 40) - 30
        g.rect(X, Y, n, 1 + (d > .6), mix(water, WHITE if i % 3 else INK, .22))


def under(g, t, c0="#1b5a72", c1="#0a1c34"):
    g.sky((0, c0), (.55, "#123a55"), (1, c1))
    for i in range(5): x = (i * 113 + t * 5) % 560 - 40; g.poly([(x, 0), (x + 16, 0), (x - 30, FL), (x - 62, FL)], mix(c0, "#123a55", .55))


def smoke(g, x, y, t, k=1.0, c="#4a4f5e", n=9, v=1):
    for i in range(n): a = (t * .5 + i / n) % 1; g.oval(x - a * 100 * k * v, y - a * 22 * k + 3 * sin(i * 2 + t), (3 + a * 11) * k, (2 + a * 7) * k, mix(c, "#8f8a90", a))


def turb(g, x, y, k=1.0, t=0, a=0, fast=0, smoky=True):
    """터비니아. 오른쪽으로 간다. (x, y) 는 물금의 가운데"""
    p = lambda pts: rot(pts, x, y, a, k)
    if smoky: smoke(g, *p([(4, -32)])[0], t, k)
    g.poly(p([(-78, -6), (-70, 5), (70, 5), (86, -12), (60, -9), (0, -7)]), "#2a3148", INK); g.poly(p([(-76, -1), (-72, 5), (70, 5), (76, -1)]), "#7a2e2e")
    g.line(p([(-78, -6), (0, -7), (60, -9), (86, -12)]), GOLD, 2)
    g.poly(p([(0, -7), (10, -7), (9, -33), (1, -33)]), GOLD, INK); g.poly(p([(1, -33), (9, -33), (9, -28), (1, -28)]), INK)
    g.poly(p([(20, -8), (34, -8), (34, -17), (20, -17)]), CREAM, INK); g.poly(p([(-46, -6), (-16, -6), (-18, -11), (-44, -11)]), STEEL, INK); g.line(p([(44, -9), (44, -30)]), CREAM)
    if fast:
        for i in range(18): u = (t * 1.9 + i / 18) % 1; q = p([(78 - u * 74, 3 - 17 * fast * sin(pi * min(1, u * 1.25)) * (.45 + i % 3 * .28))])[0]; g.oval(q[0], q[1], (2 + 3.5 * (1 - u)) * k, (1.5 + 2.2 * (1 - u)) * k, WHITE if i % 2 else "#cfe3f2")
        for i in range(16): u = (t * 1.7 + i / 16) % 1; q = p([(-78 - u * 90, 3 + (i % 4) * 2)])[0]; g.rect(q[0], q[1] - 5 * (1 - u), (10 + 10 * u) * k, 3, WHITE if i % 2 else "#cfe3f2")


def warship(g, x, y, k=1.0, c="#5d6678", fun=2, t=0, big=False):
    p = lambda a, b: (x + a * k, y + b * k); h = -16 if big else -10
    for i in range(fun): u = -18 + i * 26; g.poly([p(u, h), p(u + 10, h), p(u + 9, h - 22), p(u + 1, h - 22)], mix(c, INK, .2), INK); smoke(g, *p(u + 4, h - 22), t + i * .3, k * .55, n=5)
    g.poly([p(-92, h), p(-84, 5), p(84, 5), p(96, h - 3)], c, INK); g.poly([p(20, h), p(50, h), p(50, h - 12), p(24, h - 12)], mix(c, WHITE, .2), INK); g.line([p(40, h - 12), p(40, h - 38)], INK, max(1, k * 2))
    for u in ((-62, 66) if big else (70,)): g.poly([p(u - 11, h), p(u + 11, h), p(u + 8, h - 8), p(u - 8, h - 8)], mix(c, WHITE, .12), INK); g.line([p(u, h - 5), p(u + (26 if u > 0 else -26), h - 8)], INK, 2)
    for i in range(7): g.rect(*p(-60 + i * 18, h + 6), 2, 2, AMBER)


def prop(g, x, y, r, a, c=BRASS, n=3, steam=0, t=0):
    """정면에서 본 프로펠러. steam 만큼 날개가 거품에 덮인다"""
    for i in range(n):
        b = a + i * 2 * pi / n; pts = [(u * r, -.30 * r * sin(pi * u ** .8)) for u in np.linspace(.1, 1, 8)] + [(u * r, .20 * r * sin(pi * u ** .8)) for u in np.linspace(1, .1, 8)]
        g.poly(rot(pts, x, y, b), c, INK); g.line(rot([(.25 * r, -.05 * r), (.8 * r, -.06 * r)], x, y, b), mix(c, WHITE, .45), 2)
        for j in range(int(steam * 16)): u = .35 + .62 * (j * .37 % 1); q = rot([(u * r, (-.26 + .36 * (j * .61 % 1)) * r)], x, y, b - .07 * (j % 4))[0]; bub(g, *q, 2 + (j * 7 + int(t * 9)) % 4)
    g.oval(x, y, r * .17, r * .17, mix(c, WHITE, .2), INK)


def side(g, x, y, r, a, c=BRASS, n=3, shaft=60, steam=0, t=0):
    """옆에서 본 프로펠러. 오른쪽으로 축이 이어진다"""
    g.rect(x, y - 3, shaft, 6, STEEL); g.rect(x, y - 3, shaft, 2, WHITE); o = int(a * 6) % 12
    for i in range(0, max(0, int(shaft) - 12), 12): g.rect(x + i + o, y - 3, 2, 6, GRAY)
    for i in range(n): h = r * cos(a + i * 2 * pi / n); w = r * (.13 + .12 * abs(sin(a + i * 2 * pi / n))); g.poly([(x - 2, y), (x - w, y - h * .55), (x - w * .3, y - h), (x + w, y - h * .6), (x + 3, y)], mix(c, INK, .0 if sin(a + i * 2 * pi / n) > 0 else .3), INK)
    g.poly([(x - 11, y), (x - 3, y - 6), (x + 6, y - 6), (x + 6, y + 6), (x - 3, y + 6)], mix(c, WHITE, .2), INK)
    for j in range(int(steam * 34)): u = (t * 1.3 + j * .137) % 1; bub(g, x - 6 - u * 120, y + r * (.95 - .15 * u) * sin(j * 2.4 + t * 9), 2 + j % 4)


def bub(g, x, y, r, c="#dff3fb"):
    if r < 1.5: return g.rect(x, y, 2, 2, c)
    g.oval(x, y, r, r, "#6fa8c4" if r > 3 else c, c); r > 3 and g.rect(x - r * .5, y - r * .5, max(1, r * .3), max(1, r * .3), WHITE)


def man(g, x, y, t, talk=False, k=2):
    person(g, x, y, t, talk, k, "#3a3340", "#5a4632", False); g.rect(x + 14 * k, y + 21 * k, 12 * k, 2 * k, "#5a4632")


def turbine(g, x, y, k, a, n=5, glow=1):
    """배를 가른 터빈: 작은 날개가 줄지어 돈다"""
    g.poly([(x - 90 * k, y - 22 * k), (x + 90 * k, y - 44 * k), (x + 90 * k, y + 44 * k), (x - 90 * k, y + 22 * k)], "#3a4358", INK); g.rect(x - 108 * k, y - 4 * k, 216 * k, 8 * k, STEEL)
    for i in range(n * 2):
        X = x - 78 * k + i * 17.3 * k; h = (20 + 21 * (i / (n * 2 - 1))) * k
        for j in range(7): v = ((j / 7 + (a * .16 if i % 2 == 0 else 0)) % 1) * 2 - 1; g.line([(X - 3 * k, y + v * h - 3 * k), (X + 3 * k, y + v * h + 3 * k)], BRASS if i % 2 == 0 else GRAY, max(1, int(2 * k)))
    for j in range(14 * glow): u = (a * .11 + j / 14) % 1; g.rect(x - 88 * k + u * 176 * k, y + sin(j * 2.1) * (16 + 22 * u) * k, 5, 2, WHITE)


def dials(g, x, y, s, v, top, c=AMBER, n="KNOTS"):
    gauge(g, x, y, 42, v / top, "", RED); g.text(f"{v:.0f}", x, y + 8, INK, 14, 1, "c"); g.tag(n, x, y + 48, c)


def bars(g, x, y, w, rows, q=1):
    for i, (n, v, c, s) in enumerate(rows): Y = y + i * 42; g.text(n, x, Y, CREAM, 11, 1, "l", INK); g.rect(x, Y + 15, w, 14, INK, GRAY); g.rect(x + 2, Y + 17, (w - 4) * v * q, 10, c); g.text(s, x + w + 8, Y + 14, c, 14, 1, "l", INK)


def flask(g, x, y, t, boil=0, fire=False, hot=0, k=1.0):
    g.poly([(x - 11 * k, y - 62 * k), (x + 11 * k, y - 62 * k), (x + 11 * k, y - 32 * k), (x + 38 * k, y + 20 * k), (x - 38 * k, y + 20 * k), (x - 11 * k, y - 32 * k)], "#22344e", STEEL); g.poly([(x - 23 * k, y - 8 * k), (x + 23 * k, y - 8 * k), (x + 36 * k, y + 18 * k), (x - 36 * k, y + 18 * k)], "#3a86b0")
    for i in range(int(16 * boil)): u = (t * 1.2 + i / 16) % 1; bub(g, x + sin(i * 2.7) * (28 - 10 * u) * k, y + (16 - 25 * u) * k, 1 + 3 * u)
    for i in range(int(6 * boil)): u = (t * .6 + i / 6) % 1; g.oval(x + 6 * sin(i + t * 3), y - (64 + 34 * u) * k, 3 + 6 * u, 3 + 4 * u, mix(WHITE, "#22344e", u))
    if fire:
        for i in range(5): h = (16 + 7 * sin(t * 17 + i * 2)) * k; g.poly([(x - 26 * k + i * 11 * k, y + 42 * k), (x - 14 * k + i * 11 * k, y + 42 * k), (x - 20 * k + i * 11 * k, y + 42 * k - h)], ORANGE if i % 2 else AMBER)


# ---- 장면
def open_(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i)
    if i == 0:
        sea(g, t, 128, v=-26); g.poly([(0, 128), (0, 104), (70, 98), (130, 112), (210, 128)], "#4a4f5e"); turb(g, 90 + 24 * s, 150 + 2 * sin(t * 2), 1.25, t); g.text("November 1894"[:int(t * 13)], 470, 20, CREAM, 14, 2, "r", INK); note(g, "Illustration", CREAM)
    elif i == 1:
        lab(g, "#1a1526", "#2a2238", t); turbine(g, 300, 100, 1.5, t * 7); man(g, 30, 132, t, k=2); g.tag("New engine", 300, 22, AMBER, q=(s - .4) / .2); note(g, "Schematic")
    elif i == 2:
        under(g, t); side(g, 250, 104, 74, t * 22, shaft=240, steam=min(1, s / d), t=t); g.shake = .25; big_text(g, "29 turns a second", 250, 168, AMBER, 1) if s > d * .5 else None
    elif i == 3:
        sea(g, t, 128, v=-50); turb(g, 190, 152 + 2 * sin(t * 3), 1.4, t, fast=.3); v = 19.6 * ease(s / (d * .55)) + .25 * sin(t * 9); dials(g, 410, 62, s, v, 40)
    elif i == 4:
        under(g, t, "#124a5f"); side(g, 300, 104, 66, t * 26, shaft=190, steam=1, t=t); q = ease(s / (d * .4))
        g.rect(28, 30, 180, 16, INK, POW); g.rect(30, 32, 176 * q, 12, POW); g.text("POWER", 28, 14, POW, 11, 1, "l", INK); g.rect(28, 76, 180, 16, INK, SKY); g.rect(30, 78, 88, 12, SKY); g.text("SPEED", 28, 60, SKY, 11, 1, "l", INK)
        if s > d * .5: g.text("?", 120, 112 + 4 * abs(sin(t * 5)), RED, 14, 4, "c", INK)
    else:
        under(g, t, "#1b5a72", "#071226"); q = ease(s / (d * .5)); prop(g, CX, 104, 84, t * 3, steam=q, t=t); g.light(CX, 104, 110, .3)
        big_text(g, "BOILING", CX, 60, WHITE, 3) if d * .32 < s < d * .62 else None; big_text(g, "in a cold sea", CX, 84, SKY, 2) if s > d * .66 else None


def title(g, t, L):
    under(g, t, "#123a55", "#060d1c"); prop(g, CX, 118, 128, t * 2.2, "#5a4a34", steam=.8, t=t); g.rect(CX - 186, 40, 372, 166, INK)
    g.text("Engineering Case Files", CX, 46, TEAL, 14, 2, "c"); g.rect(CX - 150 * ease(t / .5), 86, 300 * ease(t / .5), 2, AMBER)
    if t > .35: g.text("The Ship That", CX, 98, CREAM, 14, 2, "c", "#5a1420")
    if t > .8: g.text("Boiled the Sea", CX, 136, AMBER, 14, 3, "c", "#5a1420")
    if t > 1.7: g.tag("007  Mechanical Engineering: Cavitation", CX, 226, RED, WHITE, q=(t - 1.7) / .25)
    for j in range(26): u = (t * .35 + j * .139) % 1; bub(g, (j * 71) % W, 264 - u * 270, 2 + j % 4) if not 52 < (j * 71) % W < 428 else None
    g.glitch = max(0, .6 - t) + max(0, .3 - abs(t - 1)) * .8; g.flash = max(0, .6 - t * 2)


def engine(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i)
    if i == 0:
        sea(g, t, 134, v=-14); turb(g, 300, 158 + 2 * sin(t * 2), 1.5, t); man(g, 34, 52, t, k=2); g.rect(18, 132, 112, 80, "#2b3550"); g.rect(18, 132, 112, 3, GRAY)
        g.tag("Charles Parsons", 76, 142, CREAM, q=(s - d * .5) / .2); g.text("TURBINIA", 320, 34, AMBER, 14, 3, "c", INK); note(g, "Illustration", CREAM)
    elif i == 1:
        lab(g, "#221a1a", "#332626", t); g.shake = .22 * abs(sin(t * 5)); g.rect(90, 166, 300, 9, STEEL, INK)
        for j, X in enumerate((140, 240, 340)):
            a = t * 5 + j * 2.1; y = 74 + 20 * sin(a); g.rect(X - 26, 34, 52, 74, None, GRAY); g.rect(X - 23, y - 9, 46, 18, STEEL, INK); cx, cy = X + 17 * cos(a), 166 + 15 * sin(a) * .9; g.line([(X, y + 8), (cx, cy)], GRAY, 7); g.oval(cx, cy, 8, 8, BRASS, INK); g.oval(X, 168, 5, 5, INK)
        g.tag("Piston engine", CX, 12, CREAM); note(g, "Schematic")
    elif i == 2:
        q = ease((s - d * .45) / .6); lab(g, "#101d2a", "#182b3d", t); X = 105
        g.poly([(X - 14, 190), (X + 14, 190), (X + 8, 96), (X - 8, 96)], "#a9603f", INK)
        for j in range(4): a = t * 2.4 + j * pi / 2; g.line([(X, 92), (X + cos(a) * 58, 92 + sin(a) * 58)], CREAM, 5)
        for j in range(6): g.rect((t * 130 + j * 47) % 210 - 20, 36 + j * 20, 20, 2, SKY)
        if q > 0: turbine(g, 340, 104, 1.05, t * 6); g.tag("Steam", 340, 22, WHITE, q=q)
        g.tag("Wind", X, 12, SKY); note(g, "Schematic")
    elif i == 3:
        lab(g, "#101d2a", "#182b3d", t); turbine(g, CX, 72, 1.0, t * 16); v = int(18000 * ease(s / (d * .85))); big_text(g, f"{v:,} rpm", CX, 136, AMBER, 2); g.tag("1884", 56, 30, CREAM, INK, 14, 1)
    elif i == 4:
        sea(g, t, 120, v=-20); turb(g, CX, 140, 2.0, t); g.line([(84, 166), (412, 166)], CREAM, 2); [g.line([(X, 160), (X, 172)], CREAM, 2) for X in (84, 412)]; g.tag("About 30 m", CX, 176, CREAM, q=(s - d * .35) / .2)
    else:
        sea(g, t, 128, "#2a3046", "#7d7480", "#1b3a50", -16); turb(g, 200, 150, 1.3, t); dials(g, 400, 60, s, 19.6, 40); stamp(g, "TOO SLOW", 190, 50, s - .7, RED, 2)


def screw(g, x, y, a, n=9, c=STEEL):
    """왼쪽으로 나아가는 나사"""
    g.rect(x, y - 5, n * 13 + 10, 10, mix(c, INK, .3)); g.poly([(x - 14, y), (x, y - 5), (x, y + 5)], c, INK)
    for i in range(n): X = x + 4 + ((i * 13 + a * 13 / (2 * pi)) % (n * 13)); g.line([(X - 4, y + 11), (X + 4, y - 11)], c, 4)
    g.rect(x + n * 13 + 8, y - 16, 9, 32, c, INK)


def slip(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); lab(g, "#101d2a", "#182b3d", t)
    if i == 1:
        q = L.q(1, d * .9); g.rect(40, 56, 190, 92, "#9a6a3c", INK); [g.line([(40, 68 + j * 17), (230, 64 + j * 17 + 4 * sin(j))], "#7a5230") for j in range(5)]; X = 244 - 110 * q; g.rect(X - 2, 93, 232 - X, 18, "#4a3220"); screw(g, X, 102, -q * 50); g.tag("Wood", 76, 36, "#c98f3c"); g.tag("1 turn = 1 thread", 350, 150, CREAM, q=(s - d * .6) / .2)
    elif i in (2, 3):
        under(g, t); q = (t * .28) % 1; A = 300; X = 390 - A * .78 * q
        for j in range(12): u = (t * .8 + j / 12) % 1; g.rect(X + 14 + u * 80, 104 + (j * 23 % 80 - 40) * .8, 12, 2, "#9fd0e6")
        side(g, X, 104, 42, t * 9, shaft=0); g.line([(90, 40), (90, 168)], GRAY); g.line([(390, 40), (390, 168)], GRAY); X2 = 390 - A * .78
        g.arrow(390, 52, 92, 52, GRAY, 3); g.text("Promised", CX, 34, CREAM, 11, 1, "c", INK); g.arrow(390, 158, X2, 158, POW, 3); g.text("Real", 320, 166, POW, 11, 1, "c", INK)
        if i == 3: g.rect(90, 152, X2 - 92, 12, SLIP, INK); g.tag("SLIP", 92 + (X2 - 92) / 2, 172, RED, WHITE, 11, 1, s / .2)
        note(g, "Schematic")
    elif i == 4:
        q = ease((s - d * .2) / 1.2); g.text("Turbinia, first run", CX, 30, CREAM, 14, 1, "c", INK); g.rect(70, 66, 340, 40, INK, CREAM); g.rect(73, 69, 334 * (1 - .488 * q), 34, POW); g.rect(73 + 334 * (1 - .488 * q), 69, 334 * .488 * q, 34, SLIP); g.text("Moves the ship", 158, 79, INK, 11, 1, "c")
        if q > .9: g.text("Wasted", 326, 79, WHITE, 11, 1, "c"); big_text(g, "49% slip", CX, 124, RED, 3)
        note(g, "Reported figure, rounded")
    elif i == 5:
        under(g, t); k = min(3, int(s / d * 4.4))
        for j, (n, r, X) in enumerate(((2, 34, 66), (4, 34, 166), (3, 44, 270))):
            if j <= k: prop(g, X, 84, r, t * 4 + j, n=n, steam=.3, t=t); g.text("X", X, 134, RED, 14, 2, "c", INK) if s > d * (.2 + j * .17) else None
        if k >= 3: [side(g, 360 + j * 34, 84, 30, t * 9 + j, shaft=34 if j < 2 else 46) for j in range(3)]; g.text("X", 400, 134, RED, 14, 2, "c", INK) if s > d * .8 else None
        g.text("Still too much slip", CX, 176, AMBER, 11, 1, "c", INK) if s > d * .85 else None
    clue(g, L, 0, 1, "SLIP", RED)


def suspect(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); lab(g, "#1a1526", "#2a2238", t)
    if i == 0:
        for j, (n, X) in enumerate((("ENGINE", 130), ("PROPELLER", 350))):
            if s > j * d * .55 + .3: g.rect(X - 84, 34, 168, 140, INK, AMBER); turbine(g, X, 92, .72, t * 5) if j == 0 else prop(g, X, 92, 46, t * 3); g.text(n, X, 148, AMBER, 14, 1, "c")
        g.text("?", CX, 70, RED, 14, 4, "c", INK) if s > d * .8 else None
    elif i in (1, 2):
        w = (.9 if i == 2 else .45) * (1 + .12 * sin(t * 4)); g.rect(50, 84, 380, 40, STEEL, INK)
        for j in range(5): Y = 88 + j * 8; g.line([(56 + u, Y + 0) for u in (0, 368)], mix(STEEL, INK, .18))
        for j in range(8): X = 70 + j * 46; o = (t * 26) % 46; X = 52 + (j * 46 + o) % 360; g.line([(X, 86), (X + 20 * w, 122)], RED, 3)
        for X in (110, 370): g.rect(X - 9, 72, 18, 64, BRASS, INK)
        g.arc(110, 104, 54, 120, 240, POW, 3); g.arc(370, 104, 54, -60, 60, POW, 3); g.tag("Twist in the shaft", CX, 34, CREAM, q=(s - .6) / .2)
        if i == 2: bars(g, 150, 148, 150, [("", .9 * ease(s / 1.5), POW, "POWER")])
        note(g, "Twist exaggerated")
    elif i == 3:
        turbine(g, CX, 92, 1.25, t * 7); stamp(g, "NOT GUILTY", CX, 146, s - d * .45, GREEN, 2)
    else:
        under(g, t); side(g, 210, 104, 60, t * 22, shaft=280, steam=1, t=t)
        for j in range(9): u = (t * .7 + j / 9) % 1; X = 480 - u * 400; g.rect(X, 101, 14, 6, POW) if X > 214 else g.rect(X, 101 + 50 * sin(j * 2) * (214 - X) / 200, 9, 4, mix(POW, "#123a55", (214 - X) / 134))
        g.tag("Lost here", 104, 24, RED, WHITE, 14, 1, (s - d * .55) / .2)


def daring(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i)
    if i == 0: lab(g, "#1d1220", "#2a1a2c", t); paper(g, 130, 24, 220, 160); g.text("EARLIER CASE", CX, 42, RED, 14, 1, "c"); warship(g, CX, 124, .95, t=t); g.light(CX, 104, 50 + 150 * ease(s / 1.3), .2)
    elif i == 1: sea(g, t, 130, "#3a4a5e", "#9aa4ac", "#25485a", -40); warship(g, 190, 156, 1.4, t=t); g.text("HMS Daring", 380, 24, CREAM, 14, 2, "c", INK); g.tag("Below target speed", 380, 66, RED, WHITE, 11, 1, (s - d * .55) / .2); note(g, "Illustration", CREAM)
    elif i == 2:
        under(g, t); prop(g, 330, 100, 72, t * 1.5, steam=ease(s / d), t=t); person(g, 24, 56, t, False, 2, "#4a4038", "#8d8578", False); person(g, 120, 72, t + 1, True, 2, "#33445a", "#2b2118", False); g.rect(10, 134, 206, 78, "#2b2233"); g.text("Thornycroft", 64, 150, CREAM, 11, 1, "c"); g.text("Barnaby", 160, 150, CREAM, 11, 1, "c"); note(g, "Illustration, not a likeness", CREAM)
    elif i == 3: under(g, t); g.oval(150, 104, 124, 84, "#071226", "#dff3fb", 2); side(g, 210, 104, 62, t * 28, shaft=270, steam=.7, t=t); g.tag("Empty", 96, 98, CREAM, q=(s - d * .5) / .2)
    else: under(g, t, "#123a55", "#060d1c"); prop(g, CX, 104, 100, t * 2, "#5a4a34", steam=1, t=t); big_text(g, "CAVITATION", CX, 78, WHITE, 3) if s > d * .5 else None


def boil(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); lab(g, "#101d2a", "#182b3d", t)
    if i == 1:
        g.rect(0, 178, W, 34, "#1d4a63"); flask(g, 160, 118, t, 1, True, k=1.1); g.text("100°C", 340, 62, AMBER, 14, 3, "c", INK); g.tag("Sea level", 340, 126, SKY, q=(s - d * .6) / .2)
    elif i == 2:
        g.rect(90, 120, 300, 70, "#3a86b0", INK); q = L.q(2, d)
        for j in range(9): X = 110 + j * 33; g.arrow(X, 46 + 4 * sin(t * 5 + j), X, 114, HIGH, 3)
        if s > d * .55:
            for j in range(16): u = (t * .8 + j / 16) % 1; bub(g, 100 + (j * 61 % 280), 184 - u * 60, 2 + 3 * u); u > .8 and g.arrow(100 + (j * 61 % 280), 116, 100 + (j * 61 % 280), 88, WHITE, 2)
        g.tag("Air pressure", CX, 22, HIGH); note(g, "Schematic")
    elif i == 3:
        g.sky((0, "#2b4a86"), (1, "#a9c8e6")); g.poly([(0, FL), (100, 120), (150, 150), (230, 50), (320, 140), (380, 110), (W, FL)], "#5d6678"); g.poly([(230, 50), (200, 88), (222, 82), (234, 94), (250, 80), (266, 86)], WHITE); flask(g, 230, 26 + 14, t, 0) if 0 else None
        flask(g, 90, 84, t, .8, True, k=.8); g.text("70°C", 380, 34, AMBER, 14, 3, "c", INK); g.tag("Thin air", 380, 90, SKY, q=(s - .6) / .2); note(g, "Illustration", CREAM)
    elif i == 4:
        q = ease(s / (d * .7)); g.rect(64, 28, 170, 160, None, STEEL); g.rect(67, 31, 164, 154, mix("#4a5470", "#0a0e1c", q)); flask(g, 150, 130, t, max(0, (q - .85) / .15)); p = 1 - .977 * q
        gauge(g, 300, 76, 36, p, "Pressure", HIGH); g.text("1/43" if q > .97 else f"{p * 100:.0f}%", 300, 130, HIGH, 14, 2, "c", INK); g.text("20°C", 408, 62, SKY, 14, 3, "c", INK); g.text("Room temperature", 408, 112, CREAM, 9, 1, "c", INK)
    elif i == 5:
        flask(g, CX, 118, t, 1, k=1.35); [(g.text(n, X, 60, c, 14, 2, "c", INK), g.line([(X - 44, 92), (X + 44, 58)], RED, 4)) if s > a * d else None for n, X, c, a in (("FIRE", 80, ORANGE, .02), ("HEAT", 400, AMBER, .28))]
        g.tag("Less pressure", CX, 176, LOW, INK, 14, 1, (s - d * .6) / .2)
    clue(g, L, 0, 2, "BOILING COLD", LOW)


def foil(g, x, y, k, c=BRASS):
    top = [(-80, 4), (-66, -12), (-40, -22), (0, -25), (40, -16), (84, 6)]; bot = [(40, 4), (0, 2), (-40, 5), (-66, 9)]
    g.poly([(x + a * k, y + b * k) for a, b in top + bot], c, INK); g.line([(x - 50 * k, y - 15 * k), (x + 30 * k, y - 14 * k)], mix(c, WHITE, .45), 2)


def blade(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); under(g, t)
    if i == 1: side(g, 290, 100, 62, t * 5, shaft=190); g.text("?", 140, 66 + 4 * sin(t * 4), LOW, 14, 4, "c", INK)
    elif i in (2, 3, 4, 5):
        x, y, k = CX, 116, 1.5; v = (1, 1.3, 1.3 + 1.5 * ease(s / d), 3)[i - 2]; st = max(0, (s / d - .7) / .3) if i == 4 else ease(s / (d * .35)) if i == 5 else 0
        if i > 2: [g.oval(x - 16, y - 34, 130 - j * 24, 42 - j * 9, mix("#123a55", LOW, min(1, .12 + .13 * j * v / 1.3))) for j in range(4)]
        for r in range(4):
            for j in range(6): u = (t * .42 * v + j / 6 + r * .13) % 1; X = 20 + u * 440; b = 26 * np.exp(-((X - x + 10) / 105) ** 2); g.rect(X, y - 52 - r * 13 - b + 12, 16 + 8 * (b > 9), 2, "#cfe9f5")
        for j in range(6): u = (t * .26 * v + j / 6) % 1; [g.rect(20 + u * 440, y + 24 + r * 14, 12, 2, "#cfe9f5") for r in range(3)]
        foil(g, x, y, k)
        for j in range(int(44 * st)): u = (j * .173 + t * .3) % 1; bub(g, x - 90 + 220 * u, y - 24 - 14 * sin(pi * u) - (j * 5 % 16), 2 + j % 5)
        if i == 2: [g.arrow(x + o, y + 62, x + o, y + 22, HIGH, 4) for o in (-50, 0, 50)]; g.tag("Pushes", x + 122, y + 46, HIGH); s > d * .7 and ([g.arrow(x + o, y - 42, x + o, y - 78, LOW, 4) for o in (-50, 0, 50)], g.tag("Pulls", x + 122, y - 80, LOW))
        if i == 3: g.tag("Faster flow", 110, 24, CREAM, q=(s - d * .25) / .2); g.tag("Lower pressure", 370, 24, LOW, q=(s - d * .7) / .2)
        if i == 4:
            p = 1 - .95 * ease(s / (d * .9)); g.rect(440, 46, 16, 134, INK, CREAM); g.rect(442, 48 + 130 * (1 - p), 12, 130 * p, LOW); g.rect(432, 160, 32, 2, WHITE); g.tag("Boils", 408, 152, WHITE); g.tag("Pressure", 440, 24, LOW)
        if i == 5: g.shake = .2; g.tag("Grip lost", 380, 24, RED, WHITE, 14, 1, (s - d * .75) / .2)
        note(g, "Blade cross-section, schematic", CREAM)
    clue(g, L, 0, 3, "THE FAST SIDE", LOW)


def loopbox(g, t, steam=0, lit=1, still=False, k=1.0):
    """구리 수조"""
    g.rrect(110, 28, 260, 150, 40, "#b8693a", INK, 2); g.rrect(122, 40, 236, 126, 32, "#1b5a72" if lit else "#0c2a3a"); g.rrect(166, 78, 148, 50, 18, "#b8693a", INK); g.rrect(178, 88, 124, 30, 10, "#1a1526")
    for j in range(14):
        u = (t * .22 + j / 14) % 1; P = [(140, 58), (340, 58), (340, 148), (140, 148), (140, 58)]; q = u * 4; a = int(q); f = q - a; X = P[a][0] + (P[a + 1][0] - P[a][0]) * f; Y = P[a][1] + (P[a + 1][1] - P[a][1]) * f; g.rect(X, Y, 8, 2, "#9fd0e6")
    side(g, 226, 59, 16, .5 if still else t * 17, shaft=0); g.rect(190, 42, 84, 34, None, CREAM)
    for j in range(int(18 * steam)): u = (t * (.3 if still else 1) + j / 18) % 1; bub(g, 222 - u * 44, 59 + 13 * sin(j * 2.4), 1 + j % 3)


def tunnel(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); lab(g, "#1a1526", "#2a2238", t)
    if i == 0: g.sky((0, "#0a1c34"), (1, "#060d1c")); [g.text("?", 90 + j * 150, 60 + 30 * sin(j * 2 + t), LOW, 14, 4, "c", INK) for j in range(3)]; man(g, 200, 132, t, k=2); g.light(CX, 150, 80, .3)
    elif i in (1, 2, 3):
        on = i != 3 or int(t * 7) % 2 == 0; loopbox(g, t, .0 if i == 1 else ease(s / d) if i == 2 else 1, on, i == 3)
        if i == 1: g.tag("1895", 54, 30, AMBER, INK, 14, 1); g.tag("Propeller", 426, 52, CREAM, q=(s - d * .6) / .2); g.tag("Copper", 420, 130, "#b8693a", q=(s - d * .2) / .2)
        elif i == 2: gauge(g, 54, 90, 34, 1 - .85 * ease(s / (d * .7)), "Pressure", LOW); g.arrow(426, 60, 426, 130, LOW, 5)
        else:
            g.poly([(60, 50), (60, 70), (190, 76), (190, 42)], "#f8e7a0") if on else None; g.rect(34, 46, 28, 28, CREAM if on else GRAY, INK); g.tag("Flashes", 54, 110, AMBER, q=(s - .4) / .2)
        note(g, "Illustration")
    elif i == 4: under(g, t); g.oval(CX, 104, 104, 104, None, CREAM, 4); prop(g, CX, 104, 88, .4 + t * .1, steam=1, t=t); g.flash = max(0, .7 - s * 1.5)
    else:
        under(g, t); g.rect(40, 60, 400, 88, "#22344e", STEEL); g.rect(44, 64, 392, 80, "#1b5a72"); side(g, 210, 104, 32, t * 15, shaft=226, steam=.8, t=t); g.tag("Cavitation tunnel", CX, 30, AMBER, q=s / .2); [g.rect(44 + (t * 120 + j * 57) % 380, 70 + j * 9, 10, 1, "#9fd0e6") for j in range(8)]; note(g, "Illustration")


def fix(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); under(g, t)
    if i == 1: prop(g, CX, 100, 74, t * 3, steam=1 - .8 * ease(s / d), t=t); g.tag("Ask less of each blade", CX, 180, AMBER, q=(s - d * .55) / .2)
    elif i == 2:
        for X, n, c in ((120, 1, RED), (350, 3, POW)):
            if X > 200 and s < d * .35: continue
            [prop(g, X + (j - (n - 1) / 2) * 62, 92, 44 if n == 1 else 29, t * 3 + j, n=3, steam=.9 if n == 1 else .05, t=t) for j in range(n)]; [g.arrow(X + (j - (n - 1) / 2) * 62, 176, X + (j - (n - 1) / 2) * 62, 146 if n == 3 else 140, c, 9 if n == 1 else 3) for j in range(n)]
        g.text("Same total push", CX, 184, CREAM, 11, 1, "c", INK); g.rect(CX - 1, 34, 2, 130, GRAY)
    elif i in (3, 4):
        g.poly([(70, 104), (110, 36), (380, 30), (462, 104), (380, 178), (110, 172)], "#2a3148", INK); q = (s / .9 if i == 3 else 9)
        for j in range(3):
            y = 104 + (j - 1) * 42; on = i == 4 or s > d * (.5 + .1 * j)
            if on: turbine(g, 330, y, .42, t * 7 + j); g.rect(96, y - 2, 192, 4, STEEL)
            if i == 4:
                for m in range(3):
                    if s > d * (.15 + .06 * (j * 3 + m)): side(g, 62 + m * 34, y, 19, t * 14 + m, shaft=20)
        if i == 3 and s < d * .45: turbine(g, 300 + 260 * ease((s - d * .15) / (d * .3)), 104, 1.0, t * 3)
        big_text(g, "3 shafts" if i == 3 else "3 x 3 = 9", 214, 86, AMBER, 2) if s > d * .8 else None; note(g, "Seen from above, schematic")
    elif i == 5:
        sea(g, t, 128, "#4a78b0", "#cfe3f2", "#1d5a78", -130); turb(g, 190, 152 + 2 * sin(t * 7), 1.4, t, -.05, fast=1); v = 32.6 * ease(s / (d * .45)) + 1.8 * ease((s - d * .6) / .5); dials(g, 410, 62, s, v, 40); s > d * .8 and g.tag("63 km/h", 410, 138, CREAM, INK, 14, 1)
    clue(g, L, 0, 4, "SHARE THE LOAD", GREEN)


def review(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); sea(g, t, 104, "#5b8fc4", "#cfe3f2", "#2a6a88", -30 if i in (2, 3) else 8)
    fl = lambda y, k, o=0, n=4: [warship(g, 60 + j * 200 * k + o, y, k, "#3a4050", 2, t, True) for j in range(n)]
    if i == 0:
        fl(112, .5, 0, 5)
        for j in range(14): X = 14 + j * 35; g.line([(X, 20), (X + 35, 20)], CREAM); g.poly([(X + 4, 21), (X + 28, 21), (X + 16, 38)], (RED, WHITE, "#34508c")[j % 3])
        g.text("June 26, 1897"[:int(s * 14)], CX, 50, INK, 14, 2, "c", CREAM); g.rect(180, 146, 120, 44, "#5a1f3a", AMBER); g.text("60 YEARS", CX, 160, AMBER, 14, 1, "c")
    elif i == 1: fl(112, .5, 0, 5); fl(164, .95, 30, 3); g.tag("Spithead", CX, 20, CREAM, q=(s - d * .4) / .2); note(g, "Illustration", CREAM)
    elif i == 2: fl(108, .5, 0, 5); X = -130 + 420 * ease(s / d); turb(g, X, 148, .95, t, -.04, 1); warship(g, 120, 206, 1.25, "#2b3040", 2, t, True); warship(g, 430, 206, 1.25, "#2b3040", 2, t, True)
    elif i == 3:
        fl(108, .5, -t * 20 % 100 - 100, 7); turb(g, 340 + 30 * ease(s / d), 146, 1.05, t, -.05, 1); X = 130 - 60 * ease(s / d); g.poly([(X - 30, 172), (X - 26, 182), (X + 30, 182), (X + 38, 170)], "#22344e", INK); g.rect(X - 6, 156, 7, 15, BRASS, INK); smoke(g, X - 2, 156, t, .5); g.rect(X + 10, 160, 5, 11, "#1d2947"); g.oval(X + 12, 157, 3, 3, SKIN); g.text("!", X + 13, 134, RED, 14, 1, "c", INK); g.tag("Picket boat", X + 10, 188, CREAM, q=(s - .5) / .2)
    elif i == 4:
        g.rect(0, 0, W, FL, "#101d2a"); bars(g, 60, 48, 260, [("Fastest destroyers (one account)", 27 / 36, GRAY, "27 knots"), ("Turbinia, top speed in trials", 34 / 36, GOLD, "34 knots")], ease(s / 1.4)); turb(g, 60 + 250 * ease(s / 1.6), 170, .6, t, fast=.7)
    else: fl(108, .5, 0, 5); [person(g, 20 + j * 92, 120, t + j * .7, j == 2, 2, ("#1d2947", "#2b2b3a", "#1d2947", "#3a2a3a", "#1d2947")[j], "#3a2f28", False, 1) for j in range(5)]; g.tag("Did they know?", CX, 24, AMBER, q=(s - .3) / .2); g.tag("Never proven", CX, 52, RED, WHITE, q=(s - d * .45) / .2)


def after(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); sea(g, t, 128, *(("#3a4a6b", "#c9a98a"), ("#5a5f72", "#b9b4b0"), ("#2b4a86", "#e0c0a0"))[i], "#1d4a63", -40); k = min(1, s / .5)
    if i == 0: warship(g, CX - 40 + s * 8, 156, 1.4, "#4a5264", 3, t)
    elif i == 1: warship(g, CX - 20 + s * 4, 158, 2.0, "#6b7486", 2, t, True)
    else:
        X = CX - 20 + s * 4; p = lambda a, b: (X + a, 158 + b)
        for j in range(4): smoke(g, *p(-74 + j * 42, -92), t + j * .2, .7, n=5); g.poly([p(-82 + j * 42, -50), p(-64 + j * 42, -50), p(-62 + j * 42, -92), p(-79 + j * 42, -92)], "#c9543a", INK); g.poly([p(-79 + j * 42, -84), p(-63 + j * 42, -84), p(-62 + j * 42, -92), p(-79 + j * 42, -92)], INK)
        g.poly([p(-120, -28), p(104, -28), p(96, -52), p(-108, -52)], CREAM, INK); g.poly([p(-178, -28), p(-164, 8), p(160, 8), p(186, -32)], "#1a1c26", INK); [g.rect(*p(-112 + u * 11, -42), 4, 4, AMBER) for u in range(19)]; [g.rect(*p(-150 + u * 15, -14), 3, 3, AMBER) for u in range(20)]
    y, n = (("1898", "Turbine destroyer ordered"), ("1906", "HMS Dreadnought"), ("1907", "Lusitania, Mauretania"))[i]; g.text(y, 20, 16, AMBER, 14, 2, "l", INK); g.text(n, 96, 27, CREAM, 11, 1, "l", INK); note(g, "Illustration", CREAM)


def pits(g, x, y, r, q):
    prop(g, x, y, r, .5, BRASS)
    for j in range(int(60 * q)): b = .5 + (j % 3) * 2 * pi / 3; u = .45 + .5 * (j * .37 % 1); P = rot([(u * r, (-.18 + .28 * (j * .61 % 1)) * r)], x, y, b)[0]; g.oval(*P, 2 + j % 4, 2 + j % 3, "#3a2616", "#7a5230")


def crush(g, x, y, q, r=54):
    """거품이 줄어들며 물이 한 점으로 몰린다"""
    R_ = r * (1 - q) ** .45 if q < 1 else 0
    for j in range(12): b = j * pi / 6; a = R_ + 34; g.arrow(x + cos(b) * (a + 20), y + sin(b) * (a + 20), x + cos(b) * (R_ + 8), y + sin(b) * (R_ + 8), HIGH, 2)
    if R_ > 2: g.oval(x, y, R_, R_, "#0c2a3a", WHITE, 2); g.oval(x - R_ * .35, y - R_ * .35, R_ * .2, R_ * .15, WHITE)


def collapse(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); under(g, t)
    if i == 1: side(g, 330, 104, 56, t * 14, shaft=160, steam=1, t=t); g.tag("Where do they go?", 130, 30, CREAM, q=(s - d * .5) / .2)
    elif i == 2:
        q = min(1, max(0, (s - d * .2) / (d * .5))); crush(g, 170, 106, q); z = s - d * .7
        if 0 < z < .5: g.flash = max(0, .6 - z * 2); g.oval(170, 106, z * 200, z * 200, None, WHITE, 3)
        g.text("1 cm radius", 170, 24, CREAM, 11, 1, "c", INK) if q < .5 else None; big_text(g, "0.001 s", 370, 84, AMBER, 2) if s > d * .72 else None; note(g, "Slowed down", CREAM)
    elif i == 3:
        g.rect(0, 150, W, 62, BRASS); g.rect(0, 150, W, 3, mix(BRASS, WHITE, .5)); u = (s * 1.3) % 1; X = (150, 240, 330)[int(s * 1.3) % 3]
        crush(g, X, 118, min(1, u / .6), 24); [g.oval(x, 153, 9, 4, "#3a2616") for x in (150, 240, 330)]
        if u > .6: g.poly([(X - 4, 104), (X + 4, 104), (X, 152)], WHITE); g.oval(X, 150, (u - .6) * 90, (u - .6) * 30, None, WHITE, 2); g.shake = max(0, .8 - (u - .6) * 3)
        note(g, "Schematic", CREAM)
    elif i == 4:
        lab(g, "#1d1220", "#2a1a2c", t); paper(g, 40, 30, 190, 150); g.text("Naval committee", 135, 42, INK, 11, 1, "c"); g.text("1917", 135, 62, RED, 14, 2, "c"); [g.rect(60, 104 + j * 12, 150 - j * 22, 4, "#b9ab90") for j in range(4)]; pits(g, 350, 100, 72, .8); stamp(g, "HAMMERING", 135, 128, s - d * .72, RED, 2); note(g, "Illustration")
    elif i == 5: pits(g, CX, 104, 96, ease(s / (d * .8))); g.light(CX + 26, 84, 84, .3)
    clue(g, L, 0, 5, "THE COLLAPSE", ORANGE)


def shrimp_(g, x, y, k, a, t):
    """딱총새우. 왼쪽을 본다. a 는 집게를 벌린 각도"""
    p = lambda pts: [(x + u * k, y + v * k) for u, v in pts]; c, h = "#c9744a", "#e8a070"
    for j in range(5): g.poly(p([(18 + j * 13, -15 + j * 2), (33 + j * 13, -13 + j * 3), (32 + j * 13, 10 + j), (18 + j * 13, 12)]), c if j % 2 else h, INK)
    g.poly(p([(84, -2), (104, -12), (108, 2), (102, 14), (84, 10)]), h, INK); g.poly(p([(-22, -2), (-6, -17), (22, -16), (22, 12), (-8, 11)]), h, INK); g.oval(*p([(-12, -11)])[0], 3.4 * k, 3.4 * k, INK, WHITE)
    for j in range(5): g.line(p([(2 + j * 12, 11), (-4 + j * 12 + 2 * sin(t * 6 + j), 27)]), c, max(1, int(2 * k)))
    for v in (-1, 1): g.line(p([(-20, -7), (-52, -26 + v * 7 + 3 * sin(t * 2 + v))]), c)
    g.line(p([(-10, 6), (-32, 10)]), c, int(7 * k)); g.poly(p([(-30, 0), (-60, 0), (-90, 9), (-60, 21), (-30, 19)]), c, INK); X, Y = p([(-56, 2)])[0]; g.poly(rot([(4, 3), (-2, -9), (-20, -10), (-36, 2), (-18, 4)], X, Y, a, k), h, INK)


def shrimp(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); under(g, t, "#1f7a86", "#0c2a3a"); g.poly([(0, FL), (0, 178), (140, 168), (300, 180), (W, 170), (W, FL)], "#b59a6a"); [g.rect(j * 67 % W, 184 + j * 11 % 22, 5, 2, "#8a7448") for j in range(20)]
    if i == 0: shrimp_(g, 250, 124, 1.5, .5, t); g.light(230, 116, 60 + 130 * ease(s / 1.2), .25); note(g, "Snapping shrimp, illustration", CREAM)
    elif i == 1:
        z = s - d * .45; shrimp_(g, 330, 124, 1.5, .8 if z < 0 else max(0, .8 - z * 10), t)
        if z > 0: [g.rect(180 - min(1, z * 2.5) * (40 + j * 14), 130 + (j % 3 - 1) * 4, 16, 2, WHITE) for j in range(6)]; r = 26 * ease((z - .1) / .6); bub(g, 130, 130, r) if r > 2 else None; g.shake = max(0, .6 - z * 2)
    elif i == 2:
        z = s - d * .6; shrimp_(g, 360, 124, 1.3, 0, t); q = min(1, max(0, s - d * .25) / (d * .35)); crush(g, 130, 112, q, 34)
        if z > 0: g.flash = max(0, .8 - z * 3); [g.oval(130, 112, (z * 130 + j * 22) % 150, (z * 130 + j * 22) % 150, None, WHITE, 2) for j in range(4) if z * 130 > j * 22]; g.text("SNAP!", 130, 30, AMBER, 14, 3, "c", INK)
    elif i == 3:
        g.rect(0, 0, W, FL, "#0a0e1c"); rr = 40 + 3 * sin(t * 12); [g.oval(130, 92, rr - j * 9, rr - j * 9, c) for j, c in enumerate((RED, ORANGE, AMBER, WHITE))]; g.text("In the bubble", 130, 148, CREAM, 11, 1, "c"); g.text("4,700°C+", 130, 166, AMBER, 14, 2, "c")
        if s > d * .5: [g.oval(350, 92, 54 - j * 8, 54 - j * 8, c) for j, c in enumerate((ORANGE, AMBER, "#ffe08a"))]; g.text("Sun's surface", 350, 148, CREAM, 11, 1, "c"); g.text("5,500°C", 350, 166, ORANGE, 14, 2, "c")
    else:
        shrimp_(g, 320, 124, 1.5, 0, t); X = 110; g.poly([(X - 40, 130), (X - 16, 118), (X + 18, 122), (X + 34, 112), (X + 34, 146), (X + 18, 136), (X - 16, 140)], "#8fb7c9", INK); g.text("x", X - 22, 120, INK, 11, 1, "c")
        for j in range(3): a = t * 3 + j * 2.1; g.text("*", X - 14 + 26 * cos(a), 92 + 6 * sin(a), AMBER, 14, 1, "c", INK)
        g.tag("Stunned", X, 60, CREAM, q=(s - d * .5) / .2)


def today(g, t, L):
    i, s, d = L.i, L.s(L.i), L.d(L.i); lab(g, "#101d2a", "#182b3d", t)
    if i == 0:
        for j, n in enumerate(("Ships", "Pumps", "Dams")):
            X = 88 + j * 152
            if s < d * (.25 + .2 * j): continue
            g.rect(X - 66, 34, 132, 140, "#123a55", SKY)
            if j == 0: side(g, X - 10, 92, 36, t * 8, shaft=70); [bub(g, X - 20 - j * 7 % 40, 92 + 30 * sin(j * 2.4 + t * 5), 1 + j % 3) for j in range(9)]
            elif j == 1: g.oval(X, 92, 42, 42, "#5d6678", INK); g.oval(X, 92, 34, 34, "#1b5a72"); prop(g, X, 92, 30, t * 6, STEEL, 5, .15, t); g.rect(X + 20, 46, 28, 16, "#5d6678", INK)
            else: g.poly([(X - 20, 50), (X + 6, 50), (X + 40, 138), (X - 20, 138)], "#8d99ae", INK); g.rect(X - 65, 60, 45, 78, "#3a86b0"); [g.rect(X + 10 + (u := (t + m / 9) % 1) * 46, 56 + u * 80, 6, 3, WHITE) for m in range(9)]
            g.text(n, X, 150, CREAM, 14, 1, "c")
    elif i == 1: under(g, t); g.poly([(W, 0), (210, 0), (236, 46), (W, 60)], "#7a2e2e", INK); prop(g, 170, 112, 86, t * .9, BRASS, 5); g.tag("Large and slow", 370, 120, AMBER, INK, 14, 1, (s - d * .5) / .2); note(g, "Illustration", CREAM)
    elif i == 2:
        g.rect(110, 60, 260, 118, STEEL, INK); g.rect(120, 70, 240, 98, "#2b7a9a"); [bub(g, 126 + (j * 47 % 228), 164 - ((t * 30 + j * 13) % 90), 1 + (j + int(t * 12)) % 3) for j in range(46)]; g.oval(190, 124, 22, 22, None, GOLD, 5); g.poly([(180, 98), (200, 98), (204, 90), (190, 82), (176, 90)], WHITE, SKY); [g.oval(X, 126, 20, 15, "#8fd0e6", INK, 2) for X in (270, 316)]; g.line([(290, 124), (296, 124)], INK, 2)
        sparks(g, 190, 90, s % 1.2, 10, 3, 40, (WHITE, AMBER)); [g.arc(CX, 196, 14 + j * 9, 200, 340, AMBER, 2) for j in range(3)]; g.tag("Ultrasonic cleaner", CX, 24, CREAM, q=(s - d * .35) / .2)
    else:
        g.rect(0, 0, W, FL, "#2b2233"); g.rect(0, 168, W, 44, "#4a3a44"); [g.poly([(X - 8, 0), (X + 8, 0), (X + 60, 168), (X - 60, 168)], "#3a3046") for X in (130, 350)]; turb(g, CX, 146, 2.0, t, smoky=False); [g.rect(X, 154, 12, 16, "#7a5230", INK) for X in (130, 330)]; person(g, 26, 152, t, False, 1, "#4a5a72"); g.tag("Newcastle, England", CX, 24, AMBER, q=(s - d * .6) / .2); note(g, "Illustration", CREAM)


def close(g, t, L):
    s = L.s(L.i)
    if L.i <= 5:
        lab(g, "#101626", "#182138", t); g.text("Reviewing the Case", CX, 12, AMBER, 14, 1, "c")
        for i, (n, a, b, c) in enumerate((("Slip", "turns, but", "falls behind", RED), ("Cold Boil", "boils with", "no heat", LOW), ("Fast Side", "more speed,", "less press.", SKY), ("Share", "more area,", "less pull", GREEN), ("Collapse", "bubbles", "eat metal", ORANGE))):
            q = back(L.s(i + 1) / .4)
            if q <= 0: continue
            x, y = 50 + i * 95, 38 + (1 - q) * 170; cy = y + 78
            g.rect(x - 41, y + 4, 88, 156, INK); g.rect(x - 44, y, 88, 156, NAVY, c)
            if L.i == i + 1: g.rect(x - 46, y - 2, 92, 160, None, WHITE)
            g.tag(n, x, y + 10, c)
            if i == 0: side(g, x - 12, cy, 26, t * 8, shaft=40)
            elif i == 1: flask(g, x, cy + 12, t, 1, k=.62)
            elif i == 2: g.oval(x, cy - 10, 34, 15, mix(NAVY, LOW, .5)); foil(g, x, cy + 6, .42); [g.rect(x - 36 + (t * 50 + j * 24) % 68, cy - 20, 9, 2, WHITE) for j in range(3)]
            elif i == 3: [prop(g, x + u, cy + v, 15, t * 3 + u, steam=0) for u, v in ((-20, 10), (20, 10), (0, -16))]
            else: u = (t * .8) % 1; r = 26 * (1 - u) ** .5; bub(g, x, cy, r); u > .85 and sparks(g, x, cy, (u - .85) * 3, 12, 2)
            g.text(a, x, y + 122, CREAM, 11, 1, "c"); g.text(b, x, y + 137, CREAM, 11, 1, "c")
    elif L.i == 6:
        under(g, t); d = L.d(6); side(g, 210, 104, 58, t * 20, shaft=270, steam=1, t=t); [g.rect(480 - ((t * .7 + j / 9) % 1) * 260, 101, 14, 6, POW) for j in range(9)]
        if s > d * .5: glasslens(g, 130, 96, 50, GOLD)
    else: sea(g, t, 130, "#2b3a5e", "#e0a070", "#1d4a63", -40); g.oval(390, 128, 26, 26, "#ffd98a"); g.rect(0, 130, W, 82, "#1d4a63"); [g.rect(j * 53 % W, 136 + j * 17 % 70, 14, 1, "#4a7a90") for j in range(30)]; turb(g, 170 + s * 22, 156, 1.3, t, -.03, .7); g.tag("CASE FILE 007  CLOSED", CX, 60, RED, WHITE, 14, 1, s / .3)


SCENES = {"open": open_, "title": title, "engine": engine, "slip": slip, "suspect": suspect, "daring": daring, "boil": boil, "blade": blade, "tunnel": tunnel, "fix": fix, "review": review, "after": after, "collapse": collapse, "shrimp": shrimp, "today": today, "close": close}
MOOD = {"open": [(0, "mystery"), (2, "suspense"), (5, "dread")], "title": "title", "engine": "pulse", "slip": [(0, "mystery"), (4, "tense")], "suspect": "tense", "daring": [(0, "mystery"), (3, "suspense")], "boil": "mystery", "blade": [(0, "pulse"), (4, "suspense")],
        "tunnel": [(0, "mystery"), (4, "hope")], "fix": [(0, "pulse"), (5, "drive")], "review": [(0, "hope"), (2, "suspense"), (4, "drive")], "after": "drive", "collapse": [(0, "tense"), (2, "suspense")], "shrimp": [(0, "mystery"), (2, "tense")], "today": "hope", "close": "hope"}
D = lambda q, a=0: (lambda d: d * q + a)
EVENTS = [("open", 0, 0, "whoosh"), ("open", 0, .3, "typing"), ("open", 1, .2, "steam"), ("open", 2, 0, "rise"), ("open", 2, D(.5), "thud"), ("open", 3, D(.5), "down"), ("open", 4, D(.5), "ding"), ("open", 5, .1, "drip"), ("open", 5, D(.32), "boom"), ("open", 5, D(.66), "stamp"),
          ("engine", 0, 0, "whoosh"), ("engine", 0, D(.5), "ding"), ("engine", 1, .1, "thud"), ("engine", 1, D(.3), "thud"), ("engine", 1, D(.55), "thud"), ("engine", 1, D(.8), "creak"), ("engine", 2, .1, "whoosh"), ("engine", 2, D(.45), "steam"), ("engine", 3, .1, "rise"), ("engine", 3, D(.85), "ding"), ("engine", 4, D(.35), "ding"), ("engine", 5, .7, "stamp"),
          ("slip", 0, 0, "boom"), ("slip", 1, .2, "creak"), ("slip", 1, D(.6), "ding"), ("slip", 2, .1, "drip"), ("slip", 3, 0, "stamp"), ("slip", 4, D(.2), "down"), ("slip", 4, D(.2, 1.1), "stamp"), *[("slip", 5, D(.2 + j * .17), "relay") for j in range(3)], ("slip", 5, D(.8), "thud"),
          ("suspect", 0, .3, "thud"), ("suspect", 0, D(.55, .3), "thud"), ("suspect", 1, .2, "creak"), ("suspect", 1, .6, "ding"), ("suspect", 2, .2, "current"), ("suspect", 3, D(.45), "stamp"), ("suspect", 4, .1, "drip"), ("suspect", 4, D(.55), "down"),
          ("daring", 0, 0, "paper"), ("daring", 1, 0, "whoosh"), ("daring", 1, D(.55), "stamp"), ("daring", 2, .4, "drip"), ("daring", 3, .1, "rise"), ("daring", 4, D(.5), "boom"),
          ("boil", 0, 0, "boom"), ("boil", 1, .1, "fire"), ("boil", 1, D(.6), "ding"), ("boil", 2, .1, "whoosh"), ("boil", 2, D(.55), "drip"), ("boil", 3, 0, "whoosh"), ("boil", 3, .8, "steam"), ("boil", 4, .1, "down"), ("boil", 4, D(.65), "drip"), ("boil", 5, .05, "stamp"), ("boil", 5, D(.28), "stamp"), ("boil", 5, D(.6), "ding"),
          ("blade", 0, 0, "boom"), ("blade", 1, .1, "drip"), ("blade", 2, D(.35), "relay"), ("blade", 2, D(.7), "relay"), ("blade", 3, D(.25), "whoosh"), ("blade", 3, D(.7), "down"), ("blade", 4, .1, "rise"), ("blade", 4, D(.72), "drip"), ("blade", 5, .05, "boom"), ("blade", 5, .5, "sizzle"), ("blade", 5, D(.75), "stamp"),
          ("tunnel", 0, .2, "tick"), ("tunnel", 1, 0, "relay"), ("tunnel", 1, D(.2), "ding"), ("tunnel", 1, D(.6), "drip"), ("tunnel", 2, .1, "down"), ("tunnel", 3, .1, "relays"), ("tunnel", 4, 0, "snap"), ("tunnel", 4, .2, "ding"), ("tunnel", 5, 0, "whoosh"),
          ("fix", 0, 0, "boom"), ("fix", 1, D(.55), "ding"), ("fix", 2, D(.35), "relay"), ("fix", 3, D(.15), "creak"), *[("fix", 3, D(.5 + .1 * j), "relay") for j in range(3)], *[("fix", 4, D(.15 + .06 * j), "relay") for j in range(9)], ("fix", 4, D(.8), "ding"), ("fix", 5, 0, "whoosh"), ("fix", 5, .2, "rise"), ("fix", 5, D(.8), "ding"),
          ("review", 0, .1, "typing"), ("review", 1, 0, "boom"), ("review", 2, .2, "whoosh"), ("review", 2, 1, "rise"), ("review", 3, 0, "whoosh"), ("review", 3, .5, "steam"), ("review", 4, .1, "sweep"), ("review", 4, 1.3, "ding"), ("review", 5, .3, "paper"), ("review", 5, D(.45), "stamp"),
          ("after", 0, 0, "whoosh"), ("after", 1, 0, "boom"), ("after", 2, 0, "steam"),
          ("collapse", 0, 0, "boom"), ("collapse", 1, .1, "drip"), ("collapse", 2, D(.2), "rise"), ("collapse", 2, D(.7), "snap"), ("collapse", 2, D(.7, .03), "thud"), *[("collapse", 3, .46 + j / 1.3, "thud") for j in range(4)], ("collapse", 4, 0, "paper"), ("collapse", 4, D(.72), "stamp"), ("collapse", 5, .3, "sizzle"),
          ("shrimp", 0, 0, "drip"), ("shrimp", 1, D(.45), "snap"), ("shrimp", 2, D(.6), "snap"), ("shrimp", 2, D(.6, .03), "thud"), ("shrimp", 3, 0, "sizzle"), ("shrimp", 3, D(.5), "ding"), ("shrimp", 4, D(.5), "ding"),
          *[("today", 0, D(.25 + .2 * j), "relay") for j in range(3)], ("today", 1, .1, "whoosh"), ("today", 2, .2, "sizzle"), ("today", 2, D(.35), "ding"), ("today", 3, D(.6), "ding"),
          *[("close", i, 0, "ding") for i in range(1, 6)], ("close", 6, D(.5), "ding"), ("close", 7, 0, "stamp")]


def thumb(g):
    """썸네일. 왼쪽 위 320x180 만 쓴다."""
    under(g, 1, "#1f7a96", "#071226"); prop(g, 236, 92, 82, .35, GOLD, steam=1, t=.4)
    for j in range(20): bub(g, 150 + j * 47 % 170, 8 + j * 31 % 168, 2 + j % 5)
    g.text("IT BOILED", 10, 8, WHITE, 12, 2, edge=INK); g.text("THE", 10, 40, AMBER, 12, 4, edge=INK); g.text("SEA", 10, 88, AMBER, 12, 4, edge=INK)
