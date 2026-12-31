"""착륙선 편의 장면. 색 약속: 진짜 착륙선 금색, 컴퓨터가 믿는 착륙선 청록 선, 레이더 하늘색, 자이로 보라, 틀린 값 빨강. 화면 글자는 영어만 쓴다."""
from ..px import *
from .bitflip_art import clue, racks, rays, stamp
from .comet_art import CX, FL, cos, lab, pi, sin
from .nitinol_art import BG2, LN2
from .ozone_art import note
from .pioneer_art import VOID, check, earth, paper, photon, probe, space

GOLD, GHOST, RAD, GYRO, BAD = "#d9a441", TEAL, SKY, "#c9a6ff", RED
R = lambda d: d * pi / 180


def rot(pts, x, y, a, k=1.0):
    c, s = cos(a), sin(a)
    return [(x + (p * c - q * s) * k, y + (p * s + q * c) * k) for p, q in pts]


def mars(g, t, y=168, far=True, c0="#3a2434"):
    """화성의 하늘과 땅"""
    g.sky((0, c0), (.45, "#a35f45"), (.8, "#dba272"), (1, "#e6b98a"))
    if far:
        g.poly([(0, y + 2), (0, y - 14), (60, y - 22), (130, y - 8), (200, y - 18), (280, y - 6), (350, y - 24), (420, y - 10), (W, y - 20), (W, y + 2)], "#a9603f")
    g.rect(0, y, W, H - y, "#8a4630"); g.rect(0, y, W, 2, "#b56a48")
    rng = np.random.default_rng(8)
    for i in range(34):
        X, Y, n = rng.uniform(0, W), rng.uniform(y + 5, FL - 3), rng.uniform(2, 9)
        g.rect(X, Y, n, 2, "#6e3424"); g.rect(X, Y - 1, n * .6, 1, "#c07a55")


def high(g, t, v=30, c0="#241a30"):
    """높은 하늘. 땅은 보이지 않는다"""
    g.sky((0, c0), (.6, "#8a4f42"), (1, "#c98a62")); rng = np.random.default_rng(6)
    for i in range(16):
        Y = (rng.uniform(0, 240) - t * v * rng.uniform(.6, 1.2)) % 240 - 14
        g.rect(rng.uniform(0, W), Y, 1, 9, "#e0b08a")


def lander(g, x, y, k=1.0, a=0, ghost=False, fire=0, t=0):
    """착륙선. 아래에 찌그러지는 바닥과 엔진"""
    p = lambda pts: rot(pts, x, y, a, k)
    if fire:
        for i, u in enumerate((-19, 0, 19)):
            n = (13 + 5 * sin(t * 40 + i * 2)) * fire
            g.poly(p([(u - 4, 10), (u + 4, 10), (u, 10 + n)]), ORANGE); g.poly(p([(u - 2, 10), (u + 2, 10), (u, 10 + n * .6)]), WHITE)
    if ghost:
        for pts in ([(-26, 2), (26, 2), (20, 11), (-20, 11)], [(-22, -4), (22, -4), (26, 2), (-26, 2)], [(-10, -12), (10, -12), (13, -4), (-13, -4)]): g.line(p(pts) + p(pts)[:1], ghost if isinstance(ghost, str) else GHOST, 2)
        return
    g.poly(p([(-26, 2), (26, 2), (20, 11), (-20, 11)]), "#6b7789", INK)
    g.poly(p([(-22, -4), (22, -4), (26, 2), (-26, 2)]), STEEL, INK)
    for u in (-19, 15): g.poly(p([(u - 2, -11), (u + 6, -11), (u + 6, -3), (u - 2, -3)]), GOLD, INK)
    g.poly(p([(-10, -12), (10, -12), (13, -4), (-13, -4)]), GOLD, INK)
    g.line(p([(0, -12), (0, -18)]), CREAM, 1)


def shell(g, x, y, k=1.0, a=0, shield=True, hot=0):
    """방열판과 뒷덮개에 싸인 모습"""
    p = lambda pts: rot(pts, x, y, a, k)
    g.poly(p([(-34, 2), (34, 2), (15, -24), (-15, -24)]), "#e0d6c0", INK); g.poly(p([(8, 2), (34, 2), (15, -24), (6, -24)]), "#b9ab90")
    g.poly(p([(-9, -24), (9, -24), (7, -29), (-7, -29)]), STEEL, INK)
    if shield:
        c = mix("#8a5a3a", ORANGE, hot)
        g.poly(p([(-35, 2), (35, 2), (18, 12), (0, 16), (-18, 12)]), c, INK)
        if hot > .4: g.line(p([(-30, 6), (-18, 13), (0, 17), (18, 13), (30, 6)]), WHITE, 2)


def chute(g, x, y, k=1.0, a=0, q=1.0):
    """(x, y) 는 줄이 모이는 곳. a 만큼 기운다"""
    w = 46 * q
    p = lambda pts: rot(pts, x, y, a, k)
    for u in (-1, -.5, 0, .5, 1): g.line(p([(0, 0), (u * w, -62)]), CREAM)
    top = [(w * cos(b), -62 - 27 * sin(b)) for b in np.linspace(0, pi, 13)]
    g.poly(p(top), CREAM, INK)
    for i in (2, 6, 10): g.poly(p([top[i - 1], top[i + 1], (w * cos(pi * (i + 1) / 12) * .98, -62), (w * cos(pi * (i - 1) / 12) * .98, -62)]), ORANGE)
    g.line(p([(-w, -62), (w, -62)]), INK, 2)


def hang(g, x, y, t, sway=.06, k=.9, shield=False, q=1.0):
    """낙하산에 매달린 모습. x, y 는 캡슐"""
    a = sway * sin(t * 4)
    X, Y = x + sin(a) * 60 * k, y
    chute(g, X, Y - 27 * k, k, a, q); shell(g, X, Y, k * .8, a, shield)
    if not shield: lander(g, X, Y + 5 * k, k * .7, a)
    return X, Y


def spin(g, x, y, r, a, c=GYRO, n=0):
    """자이로 표시: 축과 회전 고리"""
    g.oval(x, y, r, r, "#1c1838", c, 2); g.oval(x, y, r * .62, r * .62, None, mix(c, INK, .4))
    for i in range(3): b = a + i * 2 * pi / 3; g.line([(x, y), (x + cos(b) * r * .6, y + sin(b) * r * .6)], c, 2)
    g.oval(x, y, 3, 3, WHITE)


def dial(g, x, y, r, deg, c=GYRO, lab_=None):
    """0도는 위. deg 만큼 시계 방향으로 부채꼴"""
    g.oval(x, y, r, r, "#10172c", "#4a5f92", 2)
    d = max(-359, min(359, deg)); n = max(2, int(abs(d) / 5) + 2)
    if abs(d) > 1: g.poly([(x, y)] + [(x + sin(R(b)) * r * .85, y - cos(R(b)) * r * .85) for b in np.linspace(0, d, n)], mix(c, INK, .45))
    g.line([(x, y), (x, y - r * .9)], GRAY); g.line([(x, y), (x + sin(R(d)) * r * .9, y - cos(R(d)) * r * .9)], c, 3)
    if lab_: g.text(lab_, x, y + r + 4, c, 14, 1, "c", INK)


def split(g, t, a="REAL", b="COMPUTER"):
    """왼쪽은 진짜, 오른쪽은 컴퓨터의 생각"""
    g.rect(240, 0, 240, FL, "#071a1c")
    for x in range(250, W, 20): g.rect(x, 0, 1, FL, "#0f3134")
    for y in range(int(t * 8) % 20, FL, 20): g.rect(240, y, 240, 1, "#0f3134")
    g.rect(238, 0, 4, FL, INK)
    g.tag(a, 120, 8, GOLD); g.tag(b, 318, 8, GHOST)


def panel(g, x, y, w, rows, title="FLIGHT COMPUTER"):
    """판단 화면. rows: (글, 색)"""
    h = 26 + 19 * len(rows)
    g.rect(x + 3, y + 3, w, h, INK); g.rect(x, y, w, h, "#0a1f20", GHOST); g.rect(x, y, w, 17, "#134045"); g.text(title, x + 6, y + 1, CREAM, 11)
    for i, (s, c) in enumerate(rows): g.text(s, x + 8, y + 23 + i * 19, c, 11)


def crater(g, x, y, k=1.0):
    g.oval(x, y, 62 * k, 20 * k, "#4a2418"); g.oval(x, y - 2 * k, 38 * k, 12 * k, "#b56a48"); g.oval(x, y, 33 * k, 9 * k, "#24100c")
    for i in range(14): b = i * .449; g.line([(x + cos(b) * 42 * k, y + sin(b) * 13 * k), (x + cos(b) * (66 + i * 17 % 30) * k, y + sin(b) * (20 + i * 7 % 10) * k)], "#4a2418", 2)


def big_text(g, s, x, y, c, k=3, bg=INK):
    w = g.width(s, 14, k) + 14
    g.rect(x - w / 2, y - 4, w, 15 * k + 9, bg, c); g.text(s, x, y, c, 14, k, "c")


# ---- 장면
def open_(g, t, L):
    s = L.s(L.i)
    if L.i == 0:
        space(g, t, 3, 6); g.oval(330, 250, 170, 170, "#7a3c2a"); g.oval(330, 252, 166, 166, "#b5623f")
        for a, b, r in ((280, 140, 14), (360, 170, 20), (330, 120, 8), (410, 190, 12)): g.oval(a, b, r, r * .5, "#99502f")
        x, y = 40 + 38 * s, 40 + 16 * s; g.line([(x - 70, y - 30), (x - 12, y - 5)], ORANGE, 3); shell(g, x, y, .7, -.9 - .2, True, 1)
        g.text("October 19, 2016"[:int(t * 14)], 470, 24, CREAM, 14, 2, "r", INK)
    elif L.i == 1:
        high(g, t); X, Y = hang(g, 150, 130, t)
        g.text("3.7 km", 340, 54, AMBER, 14, 4, "c", INK) if g.width("3.7 km", 14, 4) < 260 else g.text("3.7 km", 340, 60, AMBER, 14, 3, "c", INK)
        g.text("above the ground", 340, 120, CREAM, 11, 1, "c", INK)
        if s > L.d(1) * .6: g.text("?", 214, 96 + abs(sin(t * 5)) * 4, RED, 14, 3, "c", INK)
    elif L.i == 2:
        high(g, t, 60); d = L.d(2); f = d * .3 < s < d * .72
        if s < d * .3 + 1: chute(g, 170 - s * 26, 100 - s * 60, .8, -.2); shell(g, 170 - s * 26, 126 - s * 60, .65, -.2, False)
        y = 120 + (0 if s < d * .72 else (s - d * .72) * 40); lander(g, 170, y, 1.7, .03 * sin(t * 9), fire=1.6 if f else 0, t=t)
        n = min(3, max(0, (s - d * .3) / (d * .42) * 3)); g.text(f"{n:.1f} s", 360, 60, AMBER if f else RED, 14, 3, "c", INK)
        if s > d * .72: g.tag("ENGINES OFF", 360, 124, RED, WHITE, 11, 1, (s - d * .72) / .2); g.flash = max(0, .3 - (s - d * .72))
    elif L.i == 3:
        high(g, t, 110); lander(g, 130, 100, 1.5, .1 * sin(t * 3))
        panel(g, 236, 48, 224, [(a, GREEN) for i, a in enumerate(("Status: LANDED", "Engines: OFF", "Ground systems: ON")) if s > .3 + i * .6])
    elif L.i == 4:
        q = ease((s - .5) / 1.6); g.rect(0, 0, W, FL, "#071a1c"); y0 = 104 - 30 * q
        g.rect(0, y0, W, FL, "#4a2418"); g.rect(0, y0, W, 3, "#b56a48")
        for i in range(40): g.rect(i * 53 % W, y0 + 10 + i * 31 % 130, 10, 3, "#6e3424")
        lander(g, 150, y0 - 20 + 78 * q, 1.4, 0, True); g.text("Surface", 420, y0 - 18, "#dba272", 11, 1, "c", INK)
        if s > L.d(4) * .5: g.tag("Height: below zero", 330, 140, RED, WHITE, 14, 1, (s - L.d(4) * .5) / .2); g.glitch = max(0, .5 - (s - L.d(4) * .5))
        note(g, "What the computer believed", CREAM)
    else:
        high(g, t, 130); a = t * 1.3; lander(g, CX, 104, 1.9, .3 * sin(a)); g.light(CX, 104, 84 + 5 * sin(t * 2), .15)
        for i in range(3):
            if s > .4 + i * .5: g.text("?", (96, 384, 440)[i], (60, 40, 104)[i] + abs(sin(t * 4 + i)) * 4, AMBER, 14, 3, "c", INK)


def title(g, t, L):
    g.rect(0, 0, W, H, INK); g.rect(0, 92, W, 178, "#3a1c14"); g.rect(0, 92, W, 2, "#b56a48")
    for i in range(60): g.rect(i * 71 % W, 100 + i * 37 % 160, 12, 3, "#4f281b")
    for i in range(6): r = (t * 40 + i * 34) % 200; g.oval(CX, 176, r, r * .5, None, "#164a4c")
    g.rect(CX - 186, 40, 372, 180, INK)
    g.text("Engineering Case Files", CX, 46, TEAL, 14, 2, "c")
    g.rect(CX - 150 * ease(t / .5), 86, 300 * ease(t / .5), 2, AMBER)
    if t > .35: g.text("The Lander That", CX, 96, CREAM, 14, 2, "c", "#5a1420")
    if t > .7: g.text("Thought It Was", CX, 130, CREAM, 14, 2, "c", "#5a1420")
    if t > 1.1: g.text("Underground", CX, 164, AMBER, 14, 4 if g.width("Underground", 14, 4) < 364 else 3, "c", "#5a1420")
    if t > 1.7: g.tag("006  Mechatronics: Sensor Fusion", CX, 226, RED, WHITE, q=(t - 1.7) / .25)
    g.glitch = max(0, .7 - t) + max(0, .35 - abs(t - 1.2)) * .9; g.flash = max(0, .6 - t * 2)


def loopfig(g, t, on=9, x=CX, y=110, k=1.0):
    """느끼고, 판단하고, 움직인다"""
    P = [(x - 130 * k, y, "SENSE", RAD), (x, y, "DECIDE", GHOST), (x + 130 * k, y, "ACT", ORANGE)]
    for i in range(2):
        if on > i + 1: g.arrow(P[i][0] + 42 * k, y, P[i + 1][0] - 42 * k, y, CREAM, 3)
    if on > 3:
        yy = y + 62 * k; g.line([(P[2][0], y + 34 * k), (P[2][0], yy), (P[0][0], yy)], CREAM, 3); g.arrow(P[0][0], yy, P[0][0], y + 36 * k, CREAM, 3)
        a = (t * .5) % 1; g.oval(P[2][0] - 260 * k * a, yy, 4, 4, AMBER)
    for i, (a, b, n, c) in enumerate(P):
        if on <= i: continue
        g.rect(a - 38 * k, b - 32 * k, 76 * k, 64 * k, NAVY, c); g.text(n, a, b + 13 * k, c, 11, 1, "c")
        if i == 0: g.oval(a, b - 10 * k, 15, 9, WHITE, INK); g.oval(a + 4 * sin(t * 2), b - 10 * k, 5, 5, RAD, INK)
        elif i == 1:
            g.rect(a - 13, b - 22 * k, 26, 24, "#134045", GHOST); [g.rect(a + s * 16 - 2, b - 19 * k + j * 7, 4, 3, STEEL) for s in (-1, 1) for j in range(3)]
            g.rect(a - 6 + int(t * 6) % 3 * 5, b - 12 * k, 3, 3, WHITE)
        else: g.poly([(a - 8, b - 24 * k), (a + 8, b - 24 * k), (a + 12, b - 10 * k), (a - 12, b - 10 * k)], STEEL, INK); g.poly([(a - 9, b - 9 * k), (a + 9, b - 9 * k), (a, b + 6 + 5 * sin(t * 30))], ORANGE)


def loop(g, t, L):
    s = L.s(L.i); lab(g, "#101d2a", "#182b3d", t)
    if L.i == 1:
        mars(g, t); lander(g, 150, 146, 2.0); d = L.d(1)
        g.tag("Pilot: none", 340, 50, RED, WHITE, 14, 1, (s - d * .3) / .2); g.tag("Remote control: no", 340, 90, RED, WHITE, 14, 1, (s - d * .6) / .2); note(g, "Illustration", CREAM)
    elif L.i == 2:
        space(g, t, 2, 9); earth(g, 56, 110, 28, t); g.oval(428, 100, 20, 20, "#b5623f", "#7a3c2a"); g.oval(422, 94, 6, 3, "#99502f")
        q = L.q(2, L.d(2) * .85); x = 92 + 290 * q; g.dash(92, 108, 402, 101, GRAY, 3, 6); photon(g, x, 107 - 7 * q, 0, RAD, 24, t)
        g.text(f"{10 * q:.0f} min", CX, 136, AMBER, 14, 3, "c", INK); note(g, "Not to scale")
    elif L.i == 3:
        d = L.d(3); loopfig(g, t, 1 + (s > d * .3) + (s > d * .45) + (s > d * .65) * 2)
    elif L.i == 4:
        loopfig(g, t, 9); i = min(2, int(s / L.d(4) * 3)); x = CX - 130 + 130 * i; g.rect(x - 41, 75, 82, 70, None, WHITE)
    elif L.i == 5:
        for i, (n, x, y, c) in enumerate((("Machines", 170, 84, ORANGE), ("Electronics", 310, 84, RAD), ("Software", CX, 142, GHOST))):
            if s > .2 + i * .6: g.oval(x, y, 64, 44, None, c, 3); g.text(n, x + (-22 if i == 0 else 22 if i == 1 else 0), y - (14 if i < 2 else -14), c, 11, 1, "c", INK)
        if s > L.d(5) * .65: big_text(g, "MECHATRONICS", CX, 88, AMBER, 2)
    elif L.i == 6:
        paper(g, 96, 26, 288, 150); g.text("mecha + tronics", CX, 40, INK, 14, 2, "c"); g.rect(120, 78, 240, 2, "#b9ab90")
        g.text("Mechanism + electronics", CX, 88, "#5a4a3c", 11, 1, "c"); g.text("Tetsuro Mori, Yaskawa", CX, 112, INK, 11, 1, "c")
        if s > L.d(6) * .7: stamp(g, "1969", CX, 138, s - L.d(6) * .7, RED, 2)
    clue(g, L, 0, 1, "THE LOOP", GHOST)


def profile(g, t, n, q=1):
    """착륙 계획 곡선. n 단계까지"""
    g.rect(0, 0, W, H, "#0c1330")
    for i in range(6): g.rect(0, 20 + i * 30, W, 1, "#16204a")
    g.rect(0, 184, W, 28, "#8a4630"); g.rect(0, 184, W, 2, "#b56a48")


def plan(g, t, L):
    s = L.s(L.i); i = L.i
    if i == 0:
        mars(g, t, c0="#241a30"); P = [(20, 24), (110, 40), (200, 74), (270, 112), (340, 144), (400, 166)]
        g.line(P, CREAM, 2); [g.oval(*p, 5, 5, (ORANGE, AMBER, CREAM, RAD, ORANGE, GREEN)[k], INK) for k, p in enumerate(P)]
        q = L.q(0, L.d(0)) * 5; k = min(4, int(q)); f = q - k; x = P[k][0] + (P[k + 1][0] - P[k][0]) * f; y = P[k][1] + (P[k + 1][1] - P[k][1]) * f
        shell(g, x, y - 4, .45, 0) if k < 3 else lander(g, x, y - 6, .6, fire=1 if k == 4 else 0, t=t)
        g.text("Schiaparelli", 350, 22, AMBER, 14, 2, "c", INK); g.tag("About 6 minutes", 350, 66, CREAM, q=(s - 2) / .2)
    elif i == 1:
        g.sky((0, "#0a0c1c"), (1, "#6a3a3a")); a = -.75
        for j in range(26): r = 30 + j * 9; w = (j * 17 + t * 90) % 60 - 30; g.rect(215 - r * .74 + w * .5, 96 - r * .66 - w * .5, 7, 4, (ORANGE, AMBER, "#a33b22")[j % 3])
        for k, c in ((62, "#7a2a1c"), (52, ORANGE), (43, AMBER)): g.oval(232, 116, k + 2 * sin(t * 20), k * .8, c)
        shell(g, 214, 98, 1.5, a, True, 1); g.shake = .3
        g.text("21,000 km/h", 350, 150, WHITE, 14, 2, "c", INK); g.tag("Heat shield", 370, 40, ORANGE, q=(s - 1) / .2)
    elif i == 2:
        high(g, t, 60); q = back((s - .4) / .5); hang(g, 170, 150, t, .1, 1.0, True, max(.1, q)) if s > .4 else shell(g, 170, 150, .8)
        if .4 < s < .8: g.flash = .4; g.shake = .8
        g.text("11 km", 350, 80, AMBER, 14, 3, "c", INK)
    elif i == 3:
        high(g, t, 30); X, Y = hang(g, 170, 100, t, .04, .85); y = 112 + s * 60
        if y < 230: g.poly(rot([(-30, 0), (30, 0), (16, 9), (0, 12), (-16, 9)], 170 + s * 14, y, s * .8), "#8a5a3a", INK)
        if s > L.d(3) * .45:
            for k in range(4): a = (t * 1.2 + k / 4) % 1; g.arc(X, Y + 10, 14 + a * 90, 60, 120, RAD, 2)
            g.tag("Radar: height", 350, 100, RAD, q=(s - L.d(3) * .45) / .2)
    elif i == 4:
        high(g, t, 24, "#5a3a3a"); chute(g, 150 - s * 30, 70 - s * 34, .7, -.15); shell(g, 150 - s * 30, 92 - s * 34, .55, -.15, False); lander(g, 200, 130, 1.6, 0, fire=1.7 if s > .8 else 0, t=t)
        g.text("30 s", 370, 76, ORANGE, 14, 3, "c", INK) if s > L.d(4) * .5 else None
    else:
        mars(g, t, 150); d = L.d(5) * .45; q = min(1, max(0, s - d) / .35); y = 78 + 58 * q * q; lander(g, 190, y, 1.6, 0, fire=0 if s > d else 1.2, t=t)
        if q < 1: g.line([(262, 96), (262, 150)], CREAM, 2); g.line([(256, 96), (268, 96)], CREAM, 2); g.text("2 m", 278, 110, CREAM, 14, 2, "l", INK)
        else: g.shake = max(0, .7 - (s - d - .35) * 2); [g.oval(190 + a * (40 + 40 * min(1, s - d - .3)), 152, 12, 5, "#c98a62") for a in (-1, 1)]; g.tag("Crushable base", 350, 116, GREEN, q=(s - d - .5) / .2)


def signal(g, t, L):
    s = L.s(L.i)
    if L.i == 0:
        high(g, t, 40); hang(g, 160, 140, t, .09, 1.0); [(check(g, 280, 64 + k * 34, (s - .8 - k) / .4), g.text(n, 304, 62 + k * 34, CREAM, 11, 1, "l", INK) if s > .8 + k else None) for k, n in enumerate(("Heat shield", "Parachute"))]
    elif L.i == 1:
        lab(g, "#0c1a16", "#143026", t); h = L.d(1) * .72; g.rect(50, 50, 380, 104, INK, GREEN); n = 120
        pts = [(54 + i * 3.1, 102 + (sin(i * .9 + t * 20) * 26 * sin(i * .23 + t * 3) if (s < h or i < 120 - (s - h) * 90) else 0)) for i in range(n)]
        g.line(pts, GREEN, 2); g.text("Radio signal", 56, 32, GREEN, 11)
        if s > h: g.text("NO SIGNAL", CX, 164, RED if int(t * 4) % 2 else "#6b2430", 14, 2, "c", INK); g.noise = max(0, .3 - (s - h) * .5)
    elif L.i in (2, 3):
        if L.i == 2:
            space(g, t, 1, 4); g.rect(0, 130, W, 82, "#a9603f"); [g.oval(i * 67 % W, 140 + i * 29 % 66, 12, 4, "#93502f") for i in range(16)]
            x = 60 + s * 40; probe(g, x + 60, 40, .7); g.poly([(x + 60, 52), (x + 20, 150), (x + 100, 150)], None, RAD); g.oval(300, 168, 13, 6, "#24100c"); g.tag("New mark", 300, 186, RED, WHITE, q=(s - 1.4) / .2); note(g, "Illustration", CREAM)
        else:
            g.rect(0, 0, W, FL, "#a9603f"); [g.oval(i * 67 % W, i * 41 % 206, 16, 6, "#93502f") for i in range(26)]; crater(g, 220, 84, 1.7)
            g.line([(164, 128), (276, 128)], WHITE, 2); g.text("2.4 m wide", 220, 134, WHITE, 14, 1, "c", INK); g.tag("0.5 m deep", 400, 76, CREAM, q=(s - L.d(3) * .5) / .2); note(g, "Illustration", CREAM)
    else:
        space(g, t, 2, 5); g.oval(CX, 520, 390, 390, "#b5623f"); hang(g, 110, 136, t, .06, .62); probe(g, 390, 62, 1.0); g.tag("Mother ship", 390, 98, CREAM)
        for k in range(8): a = (t * .5 + k / 8) % 1; g.text("01"[k % 2], 134 + 222 * a, 118 - 62 * a, GREEN, 14, 1, "c", INK)
        g.tag("Flight data", 240, 128, GREEN, q=(s - L.d(4) * .5) / .2); note(g, "Not to scale", CREAM)


def chairman(g, x, y, t, a):
    """회전의자. a 는 각도. 앞뒤로 도는 것을 폭으로 보인다"""
    w = cos(a)
    g.rect(x - 3, y + 62, 6, 26, STEEL); g.rect(x - 26, y + 86, 52, 5, GRAY); g.rect(x - 22, y + 56, 44, 8, "#5a3a30", INK)
    g.rect(x - 14, y + 26, 28, 32, "#3c5a5a", INK); g.oval(x, y + 12, 15, 16, SKIN, INK); g.poly([(x - 15, y + 8), (x - 12, y - 4), (x + 12, y - 4), (x + 15, y + 8)], "#2b2118")
    if w > -.2: [g.rect(x + sin(a) * 9 + u * 6 * abs(w) - 2, y + 13, 5, 1, INK) for u in (-1, 1)]
    else: g.oval(x, y + 10, 15, 14, "#2b2118")


def gyro(g, t, L):
    s = L.s(L.i); lab(g, "#171430", "#221e44", t); d = L.d(L.i)
    if L.i == 1:
        chairman(g, 140, 66, t, t * 4); [g.arc(140, 78, 46, b + t * 220 % 360, b + 50 + t * 220 % 360, AMBER, 2) for b in (0, 180)]
        if s > d * .5: spin(g, 340, 100, 46, t * 5); g.tag("Gyroscope", 340, 156, GYRO)
    elif L.i == 2:
        for i, (n, x, ok) in enumerate((("Which way?", 130, False), ("How fast?", 350, True))):
            if s < i * d * .45: continue
            g.rect(x - 76, 50, 152, 112, NAVY, GREEN if ok else RED); g.text(n, x, 58, CREAM, 14, 1, "c")
            if ok: spin(g, x, 112, 26, t * 7); check(g, x + 44, 104, (s - d * .5) / .3)
            else: g.arrow(x, 134, x, 88, GRAY, 3); g.line([(x + 36, 100), (x + 56, 120)], RED, 4); g.line([(x + 56, 100), (x + 36, 120)], RED, 4)
    elif L.i == 3:
        q = max(0, min(3, (s - d * .35) / (d * .5) * 3)); n = int(q + .001)
        dial(g, 120, 104, 58, 10 * q, GYRO, f"{10 * q:.0f} degrees")
        for i in range(3):
            if q > i: h = 36; g.rect(254 + i * 58, 134 - h, 50, h, GYRO if i < n or q > i else NAVY, INK); g.text("10", 279 + i * 58, 134 - h + 10, INK, 14, 1, "c"); g.text(f"{i + 1} s", 279 + i * 58, 138, CREAM, 11, 1, "c")
        if q >= 3: g.text("10 + 10 + 10 = 30", 340, 60, AMBER, 14, 1, "c", INK)
    elif L.i >= 4:
        g.rect(60, 30, 360, 150, INK, "#4a5f92"); n = int(min(1, (s + (0 if L.i == 4 else 9)) / 2.4) * 110) + 2
        tr = [(68 + i * 3.1, 160 - i * .8) for i in range(n)]; g.line(tr, GREEN, 2); g.text("True angle", 330, 120, GREEN, 11, 1, "c", INK) if n > 100 else None
        if L.i == 4: big_text(g, "INTEGRATION", CX, 36, GYRO, 2) if s < 9 else None
        else:
            m = int(min(1, s / (d * .7)) * 110) + 2; g.line([(68 + i * 3.1, 160 - i * .8 - (0 if i < 30 else 34 * min(1, (i - 30) / 8))) for i in range(m)], BAD, 2)
            if m > 32: g.oval(68 + 34 * 3.1, 160 - 34 * .8 - 17, 11, 20, None, AMBER, 2); g.tag("One mistake", 190, 66, AMBER)
            if m > 100: g.text("Computed angle", 330, 40, BAD, 11, 1, "c", INK)
        note(g, "Schematic")
    clue(g, L, 0, 2, "THE GYROSCOPE", GYRO)


def curve(i, n=120):
    """진짜 회전 속도(개략)와 한계. 0~1"""
    u = i / n
    return .16 + 1.05 * np.exp(-((u - .42) / .13) ** 2) - .2 * np.exp(-((u - .72) / .09) ** 2) + .05 * sin(i * .5)


def sat(g, t, L):
    s = L.s(L.i); d = L.d(L.i); lab(g, "#1a1420", "#261c30", t)
    if L.i == 1:
        high(g, t, 90); q = back((s - d * .1) / .4); a = max(0, s - d * .1); w = .75 * np.exp(-a * .12) * sin(a * 5)
        chute(g, CX, 96, 1.0, w * .25, max(.08, q)); X, Y = CX - sin(w) * 46, 96 + cos(w) * 46; g.line([(CX, 96), (X, Y - 18)], CREAM, 2); shell(g, X, Y, .85, w * 1.3, True)
        if 0 < a < .5: g.flash = .5 - a; g.shake = 1
        g.tag("Faster than sound", 90, 60, AMBER, q=(s - d * .3) / .2); g.tag("Harder than predicted", 390, 150, RED, WHITE, q=(s - d * .65) / .2); note(g, "Illustration", CREAM)
    elif L.i == 2:
        q = min(1, s / (d * .85)); v = q * 1.35; X, Y, r = 150, 118, 62
        spin(g, X, Y, r, t * (2 + v * 9)); g.tag("Real spin", X, 26, GOLD)
        g.rect(300, 40, 46, 134, INK, GRAY); h = 100 * min(1, v); g.rect(303, 171 - h, 40, h, RED if v >= 1 else GYRO); g.rect(292, 70, 62, 2, AMBER); g.text("LIMIT", 362, 63, AMBER, 11, 1, "l", INK)
        g.text("Sensor says", 323, 20, CREAM, 11, 1, "c", INK)
        if v >= 1: g.text("MAX", 400, 110, RED if int(t * 5) % 2 else AMBER, 14, 2, "c", INK)
    elif L.i == 3:
        for i, (w, x) in enumerate(((160, 90), (220, 240), (400, 390))):
            if s < i * d * .25: continue
            g.rect(x - 34, 152, 68, 24, STEEL, INK); g.rect(x - 22, 155, 44, 18, "#0a1a16"); g.text("150", x, 157, RED, 11, 1, "c")
            k = 27 + i * 11; g.rect(x - k, 150 - k * 1.5, 2 * k, k * 1.5, ("#6b7789", "#5d6675", "#4a5568")[i], INK); g.text(f"{w} kg", x, 150 - k * .75 - 7, CREAM, 11, 1, "c")
        note(g, "Example weights")
    elif L.i in (4, 5):
        g.rect(50, 24, 380, 150, INK, "#4a5f92"); Y = lambda v: 160 - v * 100; n = int(min(1, s / 2.2) * 120) + 2 if L.i == 4 else 120
        g.rect(52, Y(.8), 376, 1, AMBER); g.text("LIMIT", 420, Y(.8) - 16, AMBER, 9, 1, "r")
        r = [(56 + i * 3.08, Y(curve(i))) for i in range(n)]; g.line(r, GOLD, 2); o = [i for i in range(n) if curve(i) > .8]
        if o: g.rect(56 + o[0] * 3.08, Y(.8) - 1, (o[-1] - o[0]) * 3.08 + 2, 4, RED); 
        g.text("Real spin rate", 58, 28, GOLD, 9)
        if L.i == 4 and n > 90: x0, x1 = 56 + o[0] * 3.08, 56 + o[-1] * 3.08; g.line([(x0, 164), (x1, 164)], WHITE, 2); g.text("~1 s", (x0 + x1) / 2, 142, WHITE, 11, 1, "c", INK)
        if L.i == 5:
            q = min(1, s / (d * .8)); x0 = 56 + o[0] * 3.08; w = 170 * q; g.rect(x0, Y(.8), w, 100 * .8, "#5a1a28"); [g.rect(x0 + j * 10, Y(.8), 1, 80, RED) for j in range(int(w // 10) + 1)]; g.line([(x0, Y(.8)), (x0 + w, Y(.8))], RED, 3); g.line(r, GOLD, 2)
            g.tag("Added up as real", 340, 30, RED, WHITE, q=(s - d * .4) / .2)
        note(g, "Schematic, not flight data")
    elif L.i == 6:
        q = ease(s / (d * .6)); g.rect(0, 0, W, FL, "#071a1c"); a = R(150) * q; lander(g, 150, 100, 1.8, a, True)
        c = RED if q > .6 else GHOST; g.arrow(150 - sin(a) * 30, 100 + cos(a) * 30, 150 - sin(a) * 78, 100 + cos(a) * 78, c, 4); g.text("Down?", 350, 78, c, 14, 3, "c", INK); g.glitch = .5 * (q > .3) * max(0, 1 - q) + (.2 if int(t * 5) % 7 == 0 else 0)
    clue(g, L, 0, 3, "SATURATION", RED)


FALSE = 150                                             # 그림용 각도. 90도를 넘는다는 것만 뜻한다


def belief(g, t, L):
    s = L.s(L.i); high(g, t, 26)
    if L.i == 0: a = .5 * np.exp(-s * .9); hang(g, CX, 146, t, a, 1.25); g.tag("Steady", 390, 100, GREEN, q=(s - 1.6) / .2)
    else:
        X, Y = hang(g, 120, 146, t, .03, 1.0); split(g, t); q = ease(s / 1.0) if L.i == 1 else 1
        lander(g, 360, 100, 1.6, R(FALSE) * q, True); g.arrow(360, 100, 360 - sin(R(FALSE) * q) * 66, 100 + cos(R(FALSE) * q) * 66, RED, 3)
        if L.i == 1 and s > L.d(1) * .55: g.tag("Almost upside down", 360, 182, RED, WHITE)
        if L.i == 2: g.text("Error", 300, 40, RED, 14, 1, "c", INK); g.rect(270, 60, 60, 12, INK, RED); g.rect(272, 62, 56, 8, RED if int(t * 3) % 2 else "#a02835"); g.tag("Never reset", 360, 182, AMBER, q=(s - .8) / .2)
        note(g, "Illustration", CREAM)


def tilt(g, t, deg, x=150, y=64, n=84, num=True):
    """기운 착륙선의 레이더 빔과 높이. 거리 100 을 보기로 든다"""
    a = R(deg); ex, ey = x - sin(a) * n, y + cos(a) * n
    g.dash(x, y, ex, ey, RAD, 6, 4, -t * 40); g.oval(ex, ey, 4, 4, RAD, INK); h = 100 * cos(a)
    X = x - 100; g.line([(X, y), (X, ey)], GREEN if h > .5 else RED, 4) if abs(ey - y) > 3 else g.rect(X - 6, y - 1, 13, 3, AMBER)
    g.dash(X, y, x, y, GRAY, 3, 4); g.dash(X, ey, ex, ey, GRAY, 3, 4); lander(g, x, y, 1.0, a, True)
    if num:
        g.text("Distance", 330, 40, RAD, 11, 1, "c", INK); g.text("100", 330, 56, RAD, 14, 2, "c", INK)
        g.text("Tilt", 430, 40, GYRO, 11, 1, "c", INK); g.text(f"{deg:.0f}", 430, 56, GYRO, 14, 2, "c", INK)
        c = GREEN if h > .5 else AMBER if h > -.5 else RED; g.text("Height", 380, 98, c, 11, 1, "c", INK); v = f"{h:.0f}".replace("-0", "0"); g.text(v, 380, 114, c, 14, 4, "c", INK)


def fusion(g, t, L):
    s = L.s(L.i); d = L.d(L.i); lab(g, "#0e1c30", "#16294a", t)
    if L.i == 1:
        mars(g, t, 180, c0="#3a2434"); X, Y = hang(g, 190, 110, t, .03, .9)
        for k in range(5): a = (t * 1.1 + k / 5) % 1; g.arc(X, Y + 8, 12 + a * 62, 55, 125, RAD, 2)
        g.tag("Radar", 340, 60, RAD); check(g, 334, 92, (s - d * .5) / .4)
    elif L.i == 2:
        g.rect(0, 178, W, 34, "#8a4630"); g.rect(0, 178, W, 2, "#b56a48")
        for i, (x, a) in enumerate(((120, 0), (330, .6))):
            if i and s < d * .4: continue
            y = 60; n = 116 / cos(a); lander(g, x, y, 1.1, a); g.dash(x - sin(a) * 14, y + cos(a) * 14, x - sin(a) * n, y + cos(a) * n, RAD, 6, 4, -t * 40)
            if i: g.line([(x, y + 14), (x, 178)], GREEN, 2); g.text("Height", x + 8, 120, GREEN, 11, 1, "l", INK); g.text("Distance", x - 58, 96, RAD, 11, 1, "r", INK)
            else: g.text("Distance = height", x, 20, CREAM, 11, 1, "c", INK)
    elif L.i == 3:
        for i, (n, x, c) in enumerate((("Distance", 100, RAD), ("Angle", CX, GYRO), ("Height", 380, GREEN))):
            if s < (0, d * .55, d * .8)[i] and i: continue
            g.rect(x - 52, 56, 104, 100, NAVY, c); g.text(n, x, 132, c, 14, 1, "c")
            if i == 0: [g.arc(x, 66, 12 + (t * 30 + k * 16) % 48, 50, 130, RAD, 2) for k in range(3)]
            elif i == 1: spin(g, x, 94, 26, t * 4)
            else: g.arrow(x, 116, x, 68, GREEN, 4); g.arrow(x, 78, x, 122, GREEN, 4)
            if i: g.text("+" if i == 1 else "=", x - 70, 90, CREAM, 14, 2, "c", INK)
    elif L.i == 4:
        q = s / d; deg = 35 * ease(q / .3) if q < .5 else 35 + 55 * ease((q - .5) / .3); tilt(g, t, deg, y=76); note(g, "Example: distance fixed at 100")
    elif L.i == 5:
        deg = 90 + 55 * ease(s / (d * .7)); tilt(g, t, deg, y=126, n=70)
        if deg > 95 and s < 1.6: g.shake = .4
        if s > d * .7: g.tag("NEGATIVE", 380, 187, RED, WHITE, q=(s - d * .7) / .2)
        note(g, "Example: distance fixed at 100")
    elif L.i == 6:
        for i, (n, m, x, c) in enumerate((("Radar", "right", 90, GREEN), ("Angle", "wrong", 220, RED), ("Height", "impossible", 370, RED))):
            if s < (0, d * .25, d * .55)[i] and i: continue
            w = 100 if i < 2 else 130; g.rect(x - w / 2, 62, w, 80, NAVY, c); g.text(n, x, 72, CREAM, 14, 1, "c"); g.text(m, x, 104, c, 14 if i < 2 else 11, 1, "c")
            if i: g.text("+" if i == 1 else "=", x - (64 if i == 1 else 79), 86, CREAM, 14, 2, "c", INK)
        if s > d * .6: g.tag("UNDERGROUND", 370, 160, RED, WHITE, 11, 1, (s - d * .6) / .2)
    clue(g, L, 0, 4, "SENSOR FUSION", RAD)


def decide(g, t, L):
    s = L.s(L.i); d = L.d(L.i)
    if L.i == 0:
        g.rect(0, 0, W, FL, "#071a1c"); [g.rect(0, (y * 8 + int(t * 20)) % FL, W, 1, "#0f3134") for y in range(27)]
        lander(g, CX, 114, 2.2, 0, True); g.oval(CX, 112, 70 + 3 * sin(t * 4), 70 + 3 * sin(t * 4), None, GHOST, 2); g.tag("The computer's view", CX, 16, GHOST)
    elif L.i <= 2:
        high(g, t, 50); a = L.i == 1; f = [d * .02, d * .3, d * .62]
        rows = [("Height: below zero", RED), ("Drop parachute?", CREAM), ("YES", GREEN)] if a else [("Engines: ON", ORANGE), ("Height under 2 m?", CREAM), ("YES. Engines OFF", GREEN)]
        panel(g, 236, 46, 226, [r for r, z in zip(rows, f) if s > z]); z = s - d * .62
        if a:
            q = max(0, z)
            if q <= 0: hang(g, 120, 130, t, .04, .9)
            else: chute(g, 120 - q * 40, 104 - q * 70, .9, -.2); shell(g, 120 - q * 40, 128 - q * 70, .72, -.2, False); lander(g, 120, 134 + q * 6, 1.0)
        else: lander(g, 120, 104 + max(0, z) * 46, 1.5, 0, fire=1.7 if z < 0 else 0, t=t)
    elif L.i == 3:
        lab(g, t=t); [(check(g, 60, 52 + i * 34, (s - .2 - i * .4) / .3), g.text(n, 84, 50 + i * 34, CREAM, 11, 1, "l", INK)) for i, n in enumerate(("Drop parachute", "Fire engines", "Engines off", "Start ground work"))]
        q = ease((s - d * .4) / .8)
        if q > 0: g.oval(360, 104, 64 * q, 64 * q, "#071a1c", RED, 3); g.rect(360 - 54 * q, 88, 108 * q, 2, "#b56a48"); lander(g, 360, 118, 1.2 * q, 0, True) if q > .2 else None; g.tag("Wrong world", 360, 176, RED, WHITE, q=(s - d * .55) / .2)
    else:
        h = d * .5; mars(g, t, 176)
        if s < h: y = -20 + (s / h) ** 2 * 200; [g.line([(x, y - 60 - i * 9), (x, y - 20)], "#f0cfa8") for i, x in enumerate((206, 240, 274))]; lander(g, CX, y, 1.3, .2)
        else:
            q = s - h; crater(g, CX, 186, .9); g.flash = max(0, .8 - q * 2); g.shake = max(0, 1 - q); sparks(g, CX, 180, q, 40, 4, 170, ("#c07a55", "#8a4630", "#e6b98a"), 1.4)
            for i in range(9): r = min(1, q / 1.5); g.oval(CX + (i - 4) * 22 * r, 168 - (4 - abs(i - 4)) * 13 * r, 15 * r + 3, 11 * r + 3, "#c98a62")
            g.text("540 km/h", CX, 30, WHITE, 14, 3, "c", INK); g.text("in one report", CX, 85, CREAM, 11, 1, "c", INK)
        note(g, "Illustration", CREAM)


def sanity(g, t, L):
    s = L.s(L.i); d = L.d(L.i); lab(g, "#0f1f1a", "#17302a", t)
    if L.i == 1:
        for i, x in enumerate((124, 356)):
            if i and s < d * .5: continue
            g.rect(x - 96, 26, 192, 152, "#7a4238", INK)
            if i == 0: g.rect(x - 95, 110, 190, 67, "#4a2418"); g.rect(x - 95, 110, 190, 2, "#b56a48"); lander(g, x, 144, 1.2, 0, True)
            else: chute(g, x, 104, .72, 0); lander(g, x, 122, 1.0, pi, True); g.line([(x, 104), (x, 114)], CREAM)
            z = s - (d * .3 if i == 0 else d * .8)
            if z > 0: g.line([(x - 80, 36), (x + 80, 168)], RED, 5); g.line([(x + 80, 36), (x - 80, 168)], RED, 5)
    elif L.i == 2:
        person(g, 70, 66, t, s < d * .45, 2, "#4a5a72", "#2b2118", True, 1); g.tag("Ha!", 180, 50, AMBER, INK, 14, 2, (s - .5) / .2)
        g.rect(300, 60, 120, 80, "#c9c2ae", INK); g.rect(307, 67, 106, 60, "#0a1f20", INK); g.text("OK." if s > d * .45 else "...", 360, 84, GREEN, 14, 2, "c"); g.rect(344, 140, 32, 10, "#a49c86"); g.rect(320, 150, 80, 6, "#c9c2ae")
    elif L.i == 3:
        g.text("Height", 70, 84, CREAM, 14, 1, "c", INK); g.text("below zero", 70, 104, RED, 11, 1, "c", INK); g.arrow(116, 104, 176, 104, CREAM, 3); g.arrow(304, 104, 364, 104, CREAM, 3)
        for i in range(0, 120, 12): [g.rect(180 + i, y, 7, 2, GRAY) for y in (62, 146)]; [g.rect(x, 62 + i * .7, 2, 5, GRAY) for x in (180, 300)]
        g.text("CHECK", CX, 82, GRAY, 14, 2, "c"); g.text("missing", CX, 118, RED, 11, 1, "c"); g.tag("Accepted", 412, 95, AMBER, q=(s - 1.2) / .2)
        a = (t * .5) % 1; g.oval(110 + 260 * a, 104, 5, 5, RED, INK)
    elif L.i == 4:
        for x, n, m, c in ((130, "Radar", "still high", RAD), (350, "Computer", "below zero", GHOST)): g.rect(x - 76, 34, 152, 60, NAVY, c); g.text(n, x, 42, c, 14, 1, "c"); g.text(m, x, 68, CREAM, 11, 1, "c")
        g.text("X" if s > 1 else "?", CX, 50, RED, 14, 2, "c", INK); q = s - d * .2
        g.tag("They disagree", CX, 108, RED, WHITE, 14, 1, q / .2); g.tag("Used anyway", CX, 142, AMBER, INK, 14, 1, (s - d * .5) / .2); note(g, "Schematic")
    elif L.i == 5:
        for i, n in enumerate(("Is it possible?", "Do others agree?", "Which do I trust?")):
            z = s - d * (.25 + i * .22)
            if z > 0: y = 44 + i * 46; g.rect(100, y, 280 * ease(z / .25), 36, NAVY, GREEN); g.text(f"{i + 1}", 122, y + 3, AMBER, 14, 2, "c") if z > .2 else None; g.text(n, 146, y + 10, CREAM, 14, 1) if z > .25 else None
    clue(g, L, 0, 5, "THE SANITY CHECK", GREEN)


def cause(g, t, L):
    s = L.s(L.i); d = L.d(L.i); lab(g, BG2, LN2, t)
    if L.i == 0:
        paper(g, 150, 22, 180, 164); g.text("FINAL REPORT", CX, 34, RED, 14, 1, "c"); g.text("May 2017", CX, 56, INK, 11, 1, "c"); [g.rect(170, 80 + i * 13, 140 - i * 23 % 50, 4, "#b9ab90") for i in range(7)]
        glasslens(g, 190 + 90 * ease(s / d), 112 + 10 * sin(t * 2), 22)
    elif L.i == 1:
        for i, (n, m, c) in enumerate((("Simulation", "swing too small", AMBER), ("Software", "bad handling", RED), ("Design", "not ready", GYRO))):
            z = s - d * i * .33
            if z < 0: continue
            x = 90 + i * 150; y = 40 + (1 - back(z / .3)) * 40; g.rect(x - 66, y, 132, 128, NAVY, c); g.text(n, x, y + 8, c, 14, 1, "c"); g.text(m, x, y + 104, CREAM, 11, 1, "c")
            if i == 0: g.line([(x - 50 + k * 4, y + 62 + sin(k * .7 + t * 3) * 9) for k in range(26)], GREEN, 2); g.line([(x - 50 + k * 4, y + 62 + sin(k * .7 + t * 3) * 28) for k in range(26)], RED, 1)
            elif i == 1: g.text("MAX", x, y + 40, RED, 14, 2, "c"); g.text("= real?", x, y + 76, CREAM, 11, 1, "c")
            else: spin(g, x, y + 62, 28, t * 3); g.text("!", x, y + 46, AMBER, 14, 2, "c", INK)
    else:
        high(g, t, 30); chute(g, 130, 128, 1.0, .04 * sin(t * 2)); lander(g, 350, 100, 1.6, 0, fire=1.5, t=t); check(g, 184, 116, (s - .8) / .3); check(g, 412, 110, (s - 1.4) / .3)
        g.tag("Parachute", 130, 152, CREAM); g.tag("Engines", 350, 162, CREAM)


def leglander(g, x, y, k, q, fire=0, t=0, hot=False):
    """다리 달린 착륙선. q 만큼 다리를 편다"""
    p = lambda a, b: (x + a * k, y + b * k)
    for u in (-1, 1):
        a = (-1.0 + 1.6 * q); fx, fy = u * (20 + 16 * cos(a) + 6), 4 + 26 * sin(a) + 4
        g.line([p(u * 18, 2), p(fx, fy)], STEEL, 3); g.line([p(fx - 6, fy + 1), p(fx + 6, fy + 1)], RED if hot else CREAM, 3)
    if fire:
        for u in (-9, 9): g.poly([p(u - 4, 9), p(u + 4, 9), p(u, 24 + 5 * sin(t * 40 + u))], ORANGE)
    g.poly([p(-22, -4), p(22, -4), p(18, 9), p(-18, 9)], STEEL, INK); g.rect(*p(-10, -13), 20 * k, 9 * k, GOLD, INK); g.poly([p(-24, -8), p(-60, -12), p(-60, -9), p(-24, -5)], "#34508c", INK); g.poly([p(24, -8), p(60, -12), p(60, -9), p(24, -5)], "#34508c", INK)


def polar(g, t, L):
    s = L.s(L.i); d = L.d(L.i)
    if L.i == 0:
        g.rect(0, 0, W, FL, "#1d1220"); paper(g, 130, 24, 220, 160); g.text("CASE 1999", CX, 40, RED, 14, 2, "c"); g.text("Mars Polar Lander", CX, 84, INK, 11, 1, "c"); g.text("?", CX, 104 + abs(sin(t * 4)) * 4, RED, 14, 4, "c"); g.light(CX, 104, 60 + 130 * ease(s / 1.4), .2)
    elif L.i == 1:
        mars(g, t, 178, c0="#2a2a44"); g.poly([(0, 178), (120, 172), (300, 176), (W, 170), (W, 184), (0, 186)], "#e8ecf2"); q = min(1, s / d); y = 20 + 90 * q
        if q < .75 or int(t * 12) % 3 == 0: leglander(g, CX, y, 1.0, 1, 1, t)
        g.tag("1999", 70, 24, AMBER, INK, 14, 2, s / .2); g.noise = .16 * max(0, q - .7) / .3; note(g, "Illustration", CREAM)
    elif L.i == 2:
        lab(g, BG2, LN2, t); z = s - d * .5; q = back(z / .35) if z > 0 else 0; leglander(g, CX, 90, 2.0, q, hot=z > .2 and int(t * 6) % 2)
        if z > 0: g.shake = max(0, .7 - z * 2); g.tag("Touch?!", 400, 150, RED, WHITE, 14, 1, (z - .3) / .2)
        else: g.tag("Leg sensors", CX, 160, CREAM, q=s / .2)
        note(g, "Illustration")
    elif L.i == 3:
        mars(g, t, 178, c0="#2a2a44"); g.rect(0, 178, W, 6, "#e8ecf2"); f = s > d * .5; leglander(g, 170, min(148, 66 + max(0, s - d * .5) ** 2 * 30), 1.2, 1, 0 if f else 1, t)
        g.line([(280, 90), (280, 178)], CREAM, 2); g.line([(274, 90), (286, 90)], CREAM, 2); g.text("40 m", 296, 118, CREAM, 14, 2, "l", INK)
        if f: g.tag("ENGINES OFF", 370, 50, RED, WHITE, q=(s - d * .5) / .2)
        note(g, "Most probable scenario", CREAM)
    else:
        lab(g, "#1d1220", "#2a1a2c", t); paper(g, 84, 40, 312, 126); g.text("Review board, 2000", CX, 54, INK, 11, 1, "c"); [g.rect(140, 78 + i * 12, 200 - i * 30, 4, "#b9ab90") for i in range(2)]; stamp(g, "MOST PROBABLE", CX, 116, s - d * .55, RED, 2) if s > d * .55 else None


def phone(g, x, y, k, a):
    p = lambda pts: rot(pts, x, y, a, k)
    g.poly(p([(-20, -36), (20, -36), (20, 36), (-20, 36)]), "#232a3c", STEEL); g.poly(p([(-17, -30), (17, -30), (17, 30), (-17, 30)]), "#134045"); c = rot([(0, 0)], x, y, a)[0]
    return c


def drone(g, x, y, a, t, k=1.0):
    p = lambda pts: rot(pts, x, y, a, k)
    g.line(p([(-44, -4), (44, -4)]), STEEL, 4); g.poly(p([(-15, -8), (15, -8), (11, 9), (-11, 9)]), "#e0d6c0", INK); g.oval(*p([(0, 5)])[0], 4, 4, INK, RAD)
    for u in (-44, 44): w = 22 * abs(sin(t * 40 + u)) + 5; g.line(p([(u, -4), (u, -12)]), STEEL, 3); g.line(p([(u - w, -13), (u + w, -13)]), WHITE, 2)


def daily(g, t, L):
    s = L.s(L.i); d = L.d(L.i); lab(g, "#101d2a", "#182b3d", t)
    if L.i == 0: g.rect(166, 74, 148, 138, "#34508c", INK); g.rect(180, 100, 120, 112, "#2b437a", "#5b7fc0"); phone(g, CX, 84 - 14 * ease(s / .8), 1.2, .08); g.rect(180, 112, 120, 100, "#2b437a"); g.dash(182, 114, 298, 114, AMBER, 5, 4)
    elif L.i == 1:
        a = .7 * sin(t * 1.6); phone(g, CX, 104, 1.7, a); g.line([(CX - 26, 104), (CX + 26, 104)], GREEN, 3); g.oval(CX, 104, 6, 6, None, WHITE)
        g.tag("Gyroscope", 80, 60, GYRO, q=(s - d * .45) / .2); spin(g, 80, 118, 26, t * 4) if s > d * .45 else None
        if s > d * .7: g.tag("Accelerometer", 400, 60, AMBER); g.rect(374, 92, 52, 52, NAVY, AMBER); g.oval(400 + sin(a) * 15, 124 - abs(sin(a)) * 4, 8, 8, AMBER, INK)
    elif L.i == 2:
        for i, (n, m, c, x) in enumerate((("Gyroscope", "quick, but drifts", GYRO, 125), ("Accelerometer", "jumpy, but true", AMBER, 355))):
            if i and s < d * .42: continue
            g.rect(x - 104, 34, 208, 142, INK, c); g.text(n, x, 40, c, 14, 1, "c"); g.rect(x - 94, 112, 188, 1, GREEN); k = int(min(1, (s - i * d * .42) / 1.8) * 94) + 2
            g.line([(x - 94 + j * 2, 112 - (j * .42 if i == 0 else sin(j * 2.3) * 13 + sin(j * 1.1) * 7)) for j in range(k)], c, 2); g.text(m, x, 152, CREAM, 11, 1, "c")
        note(g, "Schematic. Green: true angle")
    else:
        g.sky((0, "#5b8fc4"), (1, "#cfe3f2")); clouds(g, t, 50, WHITE, 40, 3, 5); g.poly([(0, FL), (0, 184), (160, 172), (330, 186), (W, 174), (W, FL)], "#5f8f55")
        [g.line([((i * 90 + t * 260) % 560 - 50, 70 + i * 17), ((i * 90 + t * 260) % 560, 70 + i * 17)], WHITE) for i in range(7)]; drone(g, CX + 6 * sin(t * 1.3), 108 + 3 * sin(t * 2.1), .12 * sin(t * 2.7), t, 1.5); g.tag("Level", 390, 40, GREEN, q=(s - d * .5) / .2)


def legacy(g, t, L):
    s = L.s(L.i); d = L.d(L.i)
    if L.i == 0:
        mars(g, t, 160); crater(g, 160, 182, .8); g.poly([(300, 170), (300, 80), (304, 80), (304, 170)], STEEL); g.rect(304, 82, 100, 40, NAVY, AMBER); g.text("TEST", 354, 94, AMBER, 14, 1, "c"); g.tag("Lessons kept", 354, 136, GREEN, q=(s - d * .55) / .2); note(g, "Illustration", CREAM)
    elif L.i == 1:
        space(g, t, 1, 7); X, Y = CX, 112; g.oval(X, Y, 150, 62, None, "#4a5f92", 2); a = t * .9; px_, py = X + cos(a) * 150, Y + sin(a) * 62
        if sin(a) < 0: probe(g, px_, py, .7)
        g.oval(X, Y, 52, 52, "#b5623f", "#7a3c2a"); g.oval(X - 14, Y - 14, 16, 7, "#99502f"); g.oval(X + 18, Y + 12, 20, 8, "#99502f")
        if sin(a) >= 0: probe(g, px_, py, .7)
        g.tag("Trace Gas Orbiter", 90, 20, CREAM); check(g, 160, 24, (s - 1) / .3); note(g, "Not to scale")
    else:
        mars(g, t, 166); x = 150 + s * 6; g.rect(x - 34, 132, 68, 16, STEEL, INK); g.poly([(x - 60, 124), (x + 44, 124), (x + 38, 132), (x - 54, 132)], "#34508c", INK); g.rect(x + 22, 88, 4, 38, STEEL); g.rect(x + 14, 80, 22, 11, CREAM, INK); g.rect(x + 28, 83, 5, 5, INK)
        for u in (-30, 0, 30): g.oval(x + u, 158, 11, 11, "#3a3f4d", INK, 2); b = t * 1.2; g.line([(x + u, 158), (x + u + cos(b) * 8, 158 + sin(b) * 8)], STEEL, 2)
        g.tag("Rosalind Franklin", 130, 40, AMBER, q=(s - d * .3) / .2)
        for i, (y, n, m) in enumerate(((44, "2028", "Launch"), (100, "2030", "Landing"))):
            if s > d * (.6 + i * .2): g.text(n, 390, y, WHITE, 14, 2, "c", INK); g.text(m, 390, y + 37, CREAM, 11, 1, "c", INK)
        note(g, "Illustration. Dates are current plans", CREAM)


def close(g, t, L):
    s = L.s(L.i)
    if L.i <= 5:
        lab(g, "#101626", "#182138", t); g.text("Reviewing the Case", CX, 12, AMBER, 14, 1, "c")
        for i, (n, a, b, c) in enumerate((("The Loop", "sense, act,", "repeat", GHOST), ("Gyroscope", "add up", "the turns", GYRO), ("Saturation", "stuck at", "the limit", RED), ("Fusion", "one bad", "input", RAD), ("Sanity", "is it even", "possible?", GREEN))):
            q = back(L.s(i + 1) / .4)
            if q <= 0: continue
            x, y = 50 + i * 95, 38 + (1 - q) * 170; cy = y + 78
            g.rect(x - 41, y + 4, 88, 156, INK); g.rect(x - 44, y, 88, 156, NAVY, c)
            if L.i == i + 1: g.rect(x - 46, y - 2, 92, 160, None, WHITE)
            g.tag(n, x, y + 10, c)
            if i == 0: [g.arc(x, cy, 25, b0 + t * 90 % 360, b0 + 88 + t * 90 % 360, k_, 4) for b0, k_ in ((0, RAD), (120, GHOST), (240, ORANGE))]
            elif i == 1: spin(g, x, cy, 27, t * 5)
            elif i == 2: g.rect(x - 12, cy - 30, 24, 60, INK, GRAY); g.rect(x - 10, cy - 18, 20, 46, RED); g.rect(x - 20, cy - 19, 40, 2, AMBER)
            elif i == 3: lander(g, x + 8, cy - 10, .8, .7); g.dash(x, cy, x - 26, cy + 30, RAD, 4, 3, -t * 30); g.line([(x + 8, cy + 2), (x + 8, cy + 30)], GREEN, 2)
            else: g.oval(x, cy, 25, 25, "#17302a", GREEN, 2); g.text("?", x, cy - 21, AMBER, 14, 3, "c")
            g.text(a, x, y + 122, CREAM, 11, 1, "c"); g.text(b, x, y + 137, CREAM, 11, 1, "c")
    elif L.i == 6:
        mars(g, t, 170); lander(g, CX, 146, 2.4); g.oval(CX + 90, 60, 34, 22, WHITE, INK); g.oval(CX + 56, 92, 6, 5, WHITE, INK); g.text("?" if s < L.d(6) * .6 else "OK", CX + 91, 45, RED if s < L.d(6) * .6 else "#2f8a4a", 14, 2, "c")
    else:
        space(g, t, 3, 6); g.oval(CX, 330, 190, 190, "#b5623f", "#7a3c2a"); g.oval(200, 176, 30, 10, "#99502f"); g.oval(300, 186, 22, 7, "#99502f"); probe(g, 90 + s * 30, 60, .8); g.tag("CASE FILE 006  CLOSED", CX, 96, RED, WHITE, 14, 1, s / .3)


SCENES = {"open": open_, "title": title, "loop": loop, "plan": plan, "signal": signal, "gyro": gyro, "sat": sat, "belief": belief, "fusion": fusion, "decide": decide, "sanity": sanity, "cause": cause, "polar": polar, "daily": daily, "legacy": legacy, "close": close}
MOOD = {"open": [(0, "dread"), (2, "suspense")], "title": "title", "loop": "pulse", "plan": "tense", "signal": [(0, "tense"), (1, "suspense"), (4, "mystery")], "gyro": "mystery", "sat": [(0, "tense"), (4, "suspense")], "belief": [(0, "mystery"), (1, "suspense")], "fusion": "pulse",
        "decide": "suspense", "sanity": "pulse", "cause": "mystery", "polar": [(0, "mystery"), (2, "suspense")], "daily": "hope", "legacy": "hope", "close": "hope"}
D = lambda q, a=0: (lambda d: d * q + a)
EVENTS = [("open", 0, 0, "whoosh"), ("open", 0, .3, "typing"), ("open", 1, D(.6), "ding"), ("open", 2, .1, "snap"), ("open", 2, D(.3), "fire"), ("open", 2, D(.72), "down"), ("open", 3, .3, "relay"), ("open", 3, .9, "relay"), ("open", 3, 1.5, "relay"), ("open", 4, .5, "down"), ("open", 4, D(.5), "static"), ("open", 5, .4, "tick"),
          ("loop", 0, 0, "boom"), ("loop", 1, D(.3), "stamp"), ("loop", 1, D(.6), "stamp"), ("loop", 2, 0, "whoosh"), ("loop", 3, .1, "relay"), ("loop", 3, D(.3), "relay"), ("loop", 3, D(.45), "relay"), ("loop", 4, 0, "current"), ("loop", 5, D(.65), "thud"), ("loop", 6, 0, "paper"), ("loop", 6, D(.7), "stamp"),
          ("plan", 0, 0, "whoosh"), ("plan", 1, 0, "fire"), ("plan", 2, .4, "snap"), ("plan", 2, .45, "thud"), ("plan", 3, 0, "creak"), ("plan", 3, D(.45), "ding"), ("plan", 4, 0, "snap"), ("plan", 4, .8, "fire"), ("plan", 5, D(.45, .35), "thud"),
          ("signal", 0, .8, "ding"), ("signal", 0, 1.8, "ding"), ("signal", 1, D(.72), "static"), ("signal", 2, 0, "whoosh"), ("signal", 2, 1.4, "ding"), ("signal", 3, 0, "boom"), ("signal", 4, D(.5), "relays"),
          ("gyro", 0, 0, "boom"), ("gyro", 1, 0, "whoosh"), ("gyro", 1, D(.5), "ding"), ("gyro", 2, D(.5), "relay"), ("gyro", 3, D(.35), "tick"), ("gyro", 3, D(.85), "ding"), ("gyro", 4, .1, "thud"), ("gyro", 5, .8, "snap"),
          ("sat", 0, 0, "boom"), ("sat", 1, D(.1), "snap"), ("sat", 1, D(.1, .1), "boom"), ("sat", 1, D(.4), "creak"), ("sat", 2, 0, "rise"), ("sat", 2, D(.63), "relay"), ("sat", 3, .1, "thud"), ("sat", 3, D(.25), "thud"), ("sat", 3, D(.5), "thud"), ("sat", 4, 1.2, "static"), ("sat", 5, .2, "relays"), ("sat", 6, 0, "down"),
          ("belief", 0, 0, "creak"), ("belief", 1, .2, "static"), ("belief", 1, D(.55), "stamp"), ("belief", 2, .8, "thud"),
          ("fusion", 0, 0, "boom"), ("fusion", 1, .2, "ding"), ("fusion", 1, D(.5), "ding"), ("fusion", 2, D(.4), "sweep"), ("fusion", 3, .1, "relay"), ("fusion", 3, D(.55), "relay"), ("fusion", 3, D(.8), "ding"), ("fusion", 4, D(.05), "whoosh"), ("fusion", 4, D(.75), "tick"), ("fusion", 5, .2, "down"), ("fusion", 5, D(.7), "stamp"), ("fusion", 6, D(.25), "relay"), ("fusion", 6, D(.6), "stamp"),
          ("decide", 0, 0, "lamp"), ("decide", 1, D(.3), "relay"), ("decide", 1, D(.62), "snap"), ("decide", 2, .05, "fire"), ("decide", 2, D(.62), "down"), ("decide", 3, .2, "relays"), ("decide", 3, D(.55), "stamp"), ("decide", 4, 0, "whoosh"), ("decide", 4, D(.5), "boom"), ("decide", 4, D(.5, .1), "thud"),
          ("sanity", 0, 0, "boom"), ("sanity", 1, D(.3), "stamp"), ("sanity", 1, D(.8), "stamp"), ("sanity", 2, D(.45), "relay"), ("sanity", 3, 1.2, "thud"), ("sanity", 4, D(.2), "static"), ("sanity", 4, D(.5), "stamp"), ("sanity", 5, D(.25), "ding"), ("sanity", 5, D(.47), "ding"), ("sanity", 5, D(.69), "ding"),
          ("cause", 0, 0, "paper"), ("cause", 1, .1, "relay"), ("cause", 1, D(.33), "relay"), ("cause", 1, D(.66), "relay"), ("cause", 2, .8, "ding"), ("cause", 2, 1.4, "ding"),
          ("polar", 0, 0, "paper"), ("polar", 1, .3, "fire"), ("polar", 1, D(.75), "static"), ("polar", 2, D(.5), "relay"), ("polar", 2, D(.5, .35), "ding"), ("polar", 3, .1, "fire"), ("polar", 3, D(.5), "down"), ("polar", 4, D(.55), "stamp"),
          ("daily", 0, .2, "sweep"), ("daily", 1, D(.45), "relay"), ("daily", 1, D(.7), "relay"), ("daily", 2, .2, "rise"), ("daily", 2, D(.42), "relays"), ("daily", 3, 0, "whoosh"), ("daily", 3, D(.5), "ding"),
          ("legacy", 0, D(.55), "ding"), ("legacy", 1, 0, "whoosh"), ("legacy", 1, 1, "ding"), ("legacy", 2, D(.6), "stamp"), ("legacy", 2, D(.8), "stamp"),
          *[("close", i, 0, "ding") for i in range(1, 6)], ("close", 6, D(.6), "ding"), ("close", 7, 0, "stamp")]


def thumb(g):
    """썸네일. 왼쪽 위 320x180 만 쓴다."""
    g.sky((0, "#241a30"), (.3, "#a35f45"), (.55, "#dba272")); g.rect(0, 128, W, 90, "#071a1c"); g.rect(0, 126, W, 4, "#b56a48")
    for i in range(18): g.rect(i * 57 % 320, 134 + i * 23 % 44, 12, 2, "#164a4c")
    lander(g, 244, 70, 1.8, -.12, fire=1.3, t=.3); lander(g, 244, 154, 1.2, 0, True); g.dash(244, 112, 244, 138, WHITE, 4, 3)
    g.text("I'M", 10, 6, WHITE, 12, 3, edge=INK); g.text("UNDER", 10, 42, AMBER, 12, 3, edge=INK); g.text("GROUND", 10, 78, AMBER, 12, 3, edge=INK); g.text("3.7 km up", 10, 142, RED, 12, 2, edge=INK)
