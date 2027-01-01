"""반도체 4부의 장면 (다큐멘터리, 도트 없음). 공용 그림은 semi1~3_art, 도구는 eng/film.py.
색 약속: 설계 그림의 층은 초록(실리콘), 빨강(게이트), 파랑(금속). 신호 금색. 크기와 개수는 개략 그림이다."""
from ..film import *
from ..film import F as CANVAS
from .semi1_art import WH, big, bust, chap, chip, lab, lamp_room, note, solo
from .semi2_art import likeness, plate, sym, wire
from .semi3_art import AL, bench, die, dip, line_, valley, wafer

DOC = True
LG, LR, LB = "#3fc06a", "#e8505a", "#4a90e8"
WALL = "#33302c"
ST = ["#59626f", "#f4f7fb", "#8d98a8", "#2a303a"]


def lay(g, x, y, k, a=1.0, q=1.0, n=2, ink=False):
    """게이트 하나의 설계 그림. (x, y) 가운데, 크기 약 320x400. q: 그려진 정도"""
    R = [(-160, -200, 320, 40, LB), (-160, 160, 320, 40, LB), (-120, -130, 240, 80, LG), (-120, 60, 240, 70, LG)] + [(-70 + j * 110 - (0 if n == 2 else -55), -160, 26, 320, LR) for j in range(n)] + [(-110, -190, 30, 100, LB), (-110, 80, 30, 110, LB), (90, -110, 30, 220, LB)]
    for j, (u, v, w, h, c) in enumerate(R):
        b = ease(q * len(R) - j) * a
        if b <= 0: continue
        g.rr(x + u * k, y + v * k, w * k, h * k, 2, c, a=(.62 if not ink else .3) * b, edge=mix(c, "#ffffff", .45) if not ink else c, ew=max(1, 3 * k), ea=b)
    if q >= 1 and k > .12:
        for u, v in ((-95, -100), (-95, 95), (105, -90), (105, 90)): g.rr(x + (u - 9) * k, y + (v - 9) * k, 18 * k, 18 * k, 1, "#f4f7fb" if not ink else "#2a2418", a=a)


def cad(g, t, c="#0e1c2a"):
    g.back(c, "#03060b", t=t, dust=False)
    for k in range(33): g.line([(k * 60, 80), (k * 60, 920)], "#5f86b0", 1, .13)
    for k in range(15): g.line([(0, 80 + k * 60), (1920, 80 + k * 60)], "#5f86b0", 1, .13)


def tiles(g, x, y, w, h, nx, ny, q=1.0, a=1.0):
    """같은 게이트를 줄지어 찍어 낸 모습"""
    k = min(w / nx / 340, h / ny / 420); m = int(nx * ny * q)
    for j in range(m): lay(g, x + (j % nx + .5) * w / nx, y + (j // nx + .5) * h / ny, k, a, 1, 1 + (j * 7) % 2)


def parcel(g, t, s):
    bench(g, t); g.rr(560, 360, 800, 420, 10, sh=lin((560, 360), (1360, 780), ["#c89a62", "#7a5630"]), edge="#e8c890"); g.rr(900, 360, 120, 420, 2, "#d8c098", a=.8); q = ease((s - .8) / 1.4)
    g.poly([(560, 360), (960, 360), (960 - 420 * q, 360 - 150 * q), (560 - 210 * q, 360 - 70 * q)], "#b88a52", edge="#e8c890"); g.poly([(1360, 360), (960, 360), (960 + 420 * q, 360 - 150 * q), (1360 + 210 * q, 360 - 70 * q)], "#a87a46", edge="#e8c890"); g.glow(960, 350, 420, "#fff0c8", .6 * q)


def board(g, t, x, y, k, on=1.0, power=False, leak=0.0, lbl=False):
    """시험용 기판 위의 칩. leak: 신호선으로 들어오는 전류"""
    g.rr(x - 560 * k, y - 300 * k, 1120 * k, 600 * k, 18 * k, sh=lin((x - 560 * k, y - 300 * k), (x + 560 * k, y + 300 * k), ["#2f7a54", "#0f3a28"]), edge="#7fd0a0", ew=3)
    for j in range(8):
        u = -231 + j * 70; d = -1 if j % 2 else 1; X = x + u * k; yy = y + d * 130 * k; ye = y + d * (210 + 9 * (j % 3)) * k; xe = x + (-500 if j < 4 else 500) * k
        pw = j == 7; P_ = [(X, yy), (X, ye), (xe, ye)]
        if pw and not power: P_ = [(X, yy), (X, ye), (x + 330 * k, ye)]; g.line([(x + 420 * k, ye), (xe, ye)], "#b8862a", 9 * k)
        g.line(P_, "#b8862a", 9 * k)
        if pw and not power and lbl: z = 1 + .12 * sin(t * 6); g.oval(x + 375 * k, ye, 62 * k * z, 50 * k * z, None, edge="#ff5a6a", ew=7 * k)
        if leak and not pw:
            g.line(P_, E, 5 * k, .5 * leak, 1)
            L_ = [np.hypot(P_[i + 1][0] - P_[i][0], P_[i + 1][1] - P_[i][1]) for i in (0, 1)]
            for m in range(3):
                z = (1 - (t * .35 + m / 3 + j * .13) % 1) * sum(L_); i = 0 if z < L_[0] else 1; z = (z - (L_[0] if i else 0)) / L_[i]; g.el(P_[i][0] + (P_[i + 1][0] - P_[i][0]) * z, P_[i][1] + (P_[i + 1][1] - P_[i][1]) * z, 9 * k, leak)
    dip(g, x, y, k, "", "#1b1e26"); g.rr(x - 74 * k, y - 62 * k, 148 * k, 124 * k, 6 * k, sh=lin((0, y - 62 * k), (0, y + 62 * k), ["#d8b060", "#7a5a20"])); die(g, x - 56 * k, y - 46 * k, 112 * k, 92 * k, t, 41, 7, on)
    if on: g.glow(x, y, 300 * k, "#6fe8d0", .22 * on * (1 + .3 * sin(t * 5)))


def screen(g, x, y, k, t, rows, s=99, c="#8dffb8"):
    """옛 컴퓨터 화면. rows: 글자 줄"""
    g.rr(x - 420 * k, y - 300 * k, 840 * k, 600 * k, 36 * k, sh=lin((x, y - 300 * k), (x, y + 300 * k), ["#e6dcc4", "#8f8468"])); g.rr(x - 360 * k, y - 245 * k, 720 * k, 470 * k, 34 * k, sh=rad(x, y - 20 * k, 480 * k, [mix(c, "#04100c", .84), "#04100c", "#010403"]), edge="#3a3428", ew=8 * k)
    n = s * 16
    for j, r in enumerate(rows):
        m = r[:max(0, int(n))]; n -= len(r); lab(g, m, x - 315 * k, y + (-205 + j * 72) * k, int(50 * k), c, "l", kind="sub")


def open_(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        g.c.drawPaint(K(Shader=lin((0, 80), (0, 760), ["#3a4a64", "#8fa0b0", "#d8d0c0"]))); g.glow(1400, 300, 500, "#fff0d0", .4)
        g.poly([(0, 720), (1920, 720), (1920, 940), (0, 940)], sh=lin((0, 720), (0, 920), ["#4a6a42", "#121c10"]))
        for x, w, h in ((1130, 210, 330), (1660, 210, 330)):
            g.rr(x - w / 2, 720 - h, w, h, 2, sh=lin((x - w / 2, 0), (x + w / 2, 0), ["#d8c8a0", "#8a7850"]))
            for u in (-1, 1): X = x + u * w * .42; g.rr(X - 18, 720 - h - 90, 36, h + 90, 2, "#b8a478"); g.poly([(X - 22, 630 - h), (X + 22, 630 - h), (X, 540 - h)], "#8a7850")
        g.rr(1230, 480, 330, 240, 2, sh=lin((0, 480), (0, 720), ["#cbb98e", "#8a7850"])); [(g.rr(1262 + k * 76, 540, 40, 110, 20, "#2a3450"), g.rr(1262 + k * 76, 600, 40, 60, 1, "#2a3450")) for k in range(4)]
        for k in range(7): x = 60 + k * 150; g.rr(x - 6, 640, 12, 90, 2, "#2a2018"); g.oval(x, 610, 74, 84, sh=rad(x - 20, 570, 120, ["#8ab06a", "#3a5a34", "#1a2a18"]))
        note(g, "Illustration"); g.place("April 26, 1985", "Cambridge, England", s - .3, 110, 150)
    elif i == 1: parcel(g, t, s); note(g, "Illustration"); lab(g, "Acorn Computers", CX, 150, 64, "#ffd98a", kind="serif", a=ease((s - 2.2) / .5))
    elif i == 2: bench(g, t); g.glow(CX, 470, 520, "#ffe0a0", .4); dip(g, CX, 470, 1.35 + .02 * s); g.rr(CX - 100, 386, 200, 168, 8, sh=lin((0, 386), (0, 554), ["#d8b060", "#7a5a20"])); die(g, CX - 76, 408, 152, 124, t, 41, 7); note(g, "Illustration")
    elif i == 3: bench(g, t); on = ease((s - 1.2) / .5); board(g, t, 640, 480, .95, on, False); screen(g, 1560, 440, .7, t, ["READY", "> RUN", "OK"], s - 1.2); note(g, "Illustration")
    elif i in (4, 5):
        bench(g, t); k = 0 if i == 4 else ease(s / 2); board(g, t, 560 - 200 * k, 500, .85, 1, False); x = 1400 - 200 * k; z = 1.15 + .55 * k; g.line([(900 - 200 * k, 660), (1080, 790), (x, 480 + 130 * z)], "#c23a40", 9, sm=True); g.line([(900 - 200 * k, 700), (1060, 850), (x + 60, 480 + 130 * z)], "#14161c", 9, sm=True)
        g.meter(x, 470, z, .012 * abs(sin(t * 2))); note(g, "Illustration"); lab(g, "0", x, 470 - 104 * z, int(70 * z), "#a82a30", kind="sub", a=ease((s - L.d(5) * .6) / .3) if i == 5 else 0)
    else:
        bench(g, t); g.c.drawPaint(K(Color=col("#05070c", .45))); board(g, t, CX, 480, 1.25, 1, False); q = ease((s - L.d(6) * .55) / .4); g.c.drawPaint(K(Color=col("#05070c", .6 * q))); g.hd("?", CX, 220, 420, "#ffd98a", "serif", "c", q)
        note(g, "Illustration")


def title(g, t, L):
    cad(g, t); z = 1 + .04 * t; c = g.c; c.save(); c.translate(CX, 500); c.scale(z, z); c.translate(-CX, -500); tiles(g, 0, 60, 1920, 880, 12, 5, 1, .8); c.restore(); g.c.drawPaint(K(Color=col("#03060b", .72)))
    g.hd("Semiconductor", CX, 270, 190, WH, "serif", "c", ease((t - .4) / .9)); w = 900 * ease((t - .9) / 1); g.bar(CX - w / 2, 560, w, 3, GOLD); g.hd("Part 4   Who Draws a Million Switches?", CX, 600, 56, "#ffd98a", "serif", "c", ease((t - 1.4) / .8))


TB = lambda u, v: (330 - 250 * v + u * (1260 + 500 * v), 190 + 620 * v)


def quad(g, u, v, w, h, c, a=1.0, edge=None): g.poly([TB(u, v), TB(u + w, v), TB(u + w, v + h), TB(u, v + h)], c, a, edge=edge, ew=3)


def sheet(g, t, n, film=False):
    """제도판 위의 큰 설계 그림. film: 붉은 필름"""
    g.back(WALL, "#060505", CX, 420, 1200, False); g.poly([TB(0, 0), TB(1, 0), TB(1, 1), TB(0, 1)], sh=lin((0, 190), (0, 810), ["#f4f0e4", "#b8b09a"]))
    for k in range(1, 30): g.line([TB(k / 30, 0), TB(k / 30, 1)], "#8fb0a8", 1, .5)
    for k in range(1, 18): g.line([TB(0, k / 18), TB(1, k / 18)], "#8fb0a8", 1, .5)
    rng = np.random.default_rng(6)
    if film: g.poly([TB(0, 0), TB(1, 0), TB(1, 1), TB(0, 1)], "#b01c28", .86)
    for k in range(n):
        u, v = .03 + (k % 9) * .105, .05 + (k // 9 % 5) * .185; w, h = (.07, .03) if k % 3 else (.025, .14)
        quad(g, u + .01 * rng.random(), v, w, h, "#fbeee0" if film else (LR, LB, LG)[k % 3], .95 if film else .5, None if film else (LR, LB, LG)[k % 3])


def hand(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: bench(g, t); board(g, t, 560, 480, .8, 1); g.meter(1400, 440, 1.2, 0); g.c.drawPaint(K(Color=col("#05070c", .72 * ease((s - 1.4) / .8)))); q = ease((s - 1.6) / .8); lay(g, CX, 480, 1.5, q, q); note(g, "Illustration")
    elif i == 1: lamp_room(g, t, WALL); g.glow(CX, 420, 620, "#ffd9a0", .4); g.poly([(300, 640), (1620, 640), (1780, 760), (140, 760)], sh=lin((0, 640), (0, 760), ["#f4f0e4", "#a89e84"])); [bust(g, x, 560, .95, t, "#ffcf94", 1, x, z) for x, z in ((560, .6), (960, 0), (1360, -.6))]; g.poly([(140, 760), (1780, 760), (1780, 940), (140, 940)], "#1a120c"); g.place("Early 1970s", "Drawn by hand", s - .3, 110, 140); note(g, "Illustration")
    elif i == 2:
        sheet(g, t, int(44 * L.q(2, .8))); x, y = TB(.5 + .25 * sin(t * .9), .5 + .2 * sin(t * 1.5)); g.line([(x + 210, y - 260), (x + 16, y - 20)], "#c89a2a", 26); g.line([(x + 210, y - 264), (x + 16, y - 24)], "#ffe08a", 9); g.line([(x + 16, y - 20), (x, y)], "#2a2418", 12); note(g, "Illustration")
    elif i == 3:
        n = int(40 * L.q(3, .6)); sheet(g, t, n, True); k = n; u, v = .03 + (k % 9) * .105, .05 + (k // 9 % 5) * .185; x, y = TB(u, v); z = (s * 2) % 1
        g.poly([(x, y), (x + 100, y - 10), (x + 150, y - 90 * z - 20), (x + 50, y - 110 * z - 10)], "#d8303c", .95, edge="#ff8a8a"); g.line([(x + 190, y - 250), (x + 10, y - 14)], "#8d98a8", 18); g.line([(x + 24, y - 32), (x, y)], "#f4f7fb", 8); note(g, "Illustration"); lab(g, "Red film, cut with a knife", CX, 840 - 30, 46, "#ffd98a", kind="serif", a=ease((s - 1) / .5))
    elif i == 4:
        g.back(t=t); q = ease((s - .9) / (L.d(4) * .7)); w = 760 * (1 - q) + 60 * q; x = 560 * (1 - q) + 1380 * q; y = 470
        for d in (-1, 1): g.line([(560, 470 + d * 300), (1380, 470 + d * 26)], "#ff8a7a", 3, .35)
        g.oval(1000, 470, 30, 230, sh=lin((970, 0), (1030, 0), [col("#bfe4ff", .5), col("#ffffff", .75), col("#8fc4e8", .4)]), edge="#dff4ff", ew=4); g.rr(x - w / 2, y - w * .39, w, w * .78, 4, "#8a1822", edge="#ff8a8a"); nx = 7
        for j in range(35): u, v = j % 7, j // 7; g.rr(x - w / 2 + (u + .2) * w / 7, y - w * .39 + (v + .2) * w * .78 / 5, w / 7 * (.6 if j % 3 else .25), w * .78 / 5 * (.25 if j % 3 else .7), 1, "#fbeee0")
        if q > .9: g.glow(1380, 470, 130, GOLD, .5)
        lab(g, "Hundreds of times smaller", CX, 770, 60, "#ffd98a", kind="serif", a=ease((s - 1.8) / .5)); note(g)
    else:
        sheet(g, t, 44); v = (s * .22) % 1; x, y = TB(.5 + .35 * sin(t * 1.3), .1 + .8 * v); g.poly([TB(0, .1 + .8 * v), TB(1, .1 + .8 * v), TB(1, .13 + .8 * v), TB(0, .13 + .8 * v)], GOLD, .35); g.glow(x, y, 190, "#fff6d8", .7); g.oval(x, y, 110, 110, None, edge="#3a3f4a", ew=18); g.line([(x + 78, y + 78), (x + 210, y + 210)], "#3a2616", 30); note(g, "Illustration")


def cal(g, x, y, k, n, t):
    g.rr(x - 150 * k, y - 160 * k, 300 * k, 330 * k, 12 * k, sh=lin((0, y - 160 * k), (0, y + 170 * k), ["#fffaf0", "#cfc6b0"])); g.rr(x - 150 * k, y - 160 * k, 300 * k, 90 * k, 12 * k, "#a8303a"); lab(g, "Year", x, y - 148 * k, int(50 * k), WH, kind="sub"); lab(g, str(n), x, y - 50 * k, int(150 * k), "#2a2418", kind="serif")


def wall(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i)
    if i == 0:
        cad(g, t)
        for k, (m, n, e) in enumerate((("2,000", 16, .2), ("1,000,000", 60, .55))):
            a = ease((s - d * e) / .5); x = 220 + k * 800; w = 680
            if a <= 0: continue
            g.rr(x, 190, w, 440, 8, "#0a1626", a=a, edge="#5f86b0")
            for u in range(n):
                for v in range(int(n * .62)): g.rr(x + 20 + u * 640 / n, 208 + v * 404 / int(n * .62), 640 / n * .6, 404 / int(n * .62) * .6, 1, (LG, LR, LB)[(u * 3 + v) % 3], a=.85 * a)
            lab(g, m, x + w / 2, 670, 110, "#ffd98a" if not k else "#ff9aa9", kind="serif", a=a)
        note(g, "Schematic, not an exact count")
    elif i == 1:
        cad(g, t); g.oval(560, 450, 250, 250, sh=rad(500, 380, 420, ["#fffaf0", "#d8ccb0"]), edge="#8a7850", ew=12)
        for k in range(12): a = k * pi / 6; g.line([(560 + 205 * sin(a), 450 - 205 * cos(a)), (560 + 230 * sin(a), 450 - 230 * cos(a))], "#2a2418", 8)
        for a, r, w, c in ((t * .9, 200, 9, "#2a2418"), (t * .075 + 1, 130, 15, "#2a2418")): g.line([(560, 450), (560 + r * sin(a), 450 - r * cos(a))], c, w)
        lay(g, 1340, 400, .9, 1, (s % 1.6) / 1.1); lab(g, "1 per minute", 1340, 640, 84, "#ffd98a", kind="serif", a=ease((s - 1) / .5)); lab(g, "8 hours a day", 1340, 760, 52, a=ease((s - d * .65) / .5))
    elif i == 2:
        g.back("#2a2118", t=t); n = min(8, 1 + int(s / (d * .05)))
        for k in range(n): cal(g, 420 + k % 4 * 360, 300 + k // 4 * 330, .78, k + 1, t)
        q = ease((s - d * .62) / .5); g.c.drawPaint(K(Color=col("#05070c", .92 * q))); lab(g, "And then check them", CX, 400, 120, "#ff9aa9", kind="serif", a=q)
    elif i == 3:
        q = ease((s - d * .55) / .6)
        if q < .5: line_(g, t); note(g, "Illustration")
        else: lamp_room(g, t, WALL); g.poly([(300, 640), (1620, 640), (1780, 760), (140, 760)], sh=lin((0, 640), (0, 760), ["#f4f0e4", "#a89e84"])); g.poly([(140, 760), (1780, 760), (1780, 940), (140, 940)], "#1a120c"); g.rr(890, 520, 140, 20, 6, "#59626f"); g.rr(948, 540, 24, 100, 4, "#39414f"); note(g, "Illustration")
        g.c.drawPaint(K(Color=col("#05070c", 1 - abs(q * 2 - 1))))
    else:
        g.back(t=t); x, y = CX, 430; q = ease((s - d * .55) / .5); c = g.c; c.save(); c.translate(x, y); c.rotate(-24)
        g.rr(-430, -44, 720, 88, 6, sh=lin((0, -44), (0, 44), ["#ffe08a", "#e0a020", "#8a5a10"])); g.rr(-520, -44, 92, 88, 16, "#d86a7a"); g.rr(-440, -46, 40, 92, 2, "#b9c4d4"); g.poly([(290, -44), (430, 0), (290, 44)], "#f0d8b0"); g.poly([(390, -13), (430, 0), (390, 13)], "#2a2418"); c.restore()
        for z in (-1, 1): g.line([(x - 330, y - 250 * z), (x - 330 + 660 * q, y - 250 * z + 500 * z * q)], "#ff5a6a", 22, q)


def handbook(g, x, y, k, c, m=""):
    g.rr(x - 150 * k, y - 190 * k, 330 * k, 400 * k, 6, "#000000", a=.5, soft=14); g.poly([(x + 150 * k, y - 190 * k), (x + 200 * k, y - 165 * k), (x + 200 * k, y + 225 * k), (x + 150 * k, y + 200 * k)], "#e8dcc0"); [g.line([(x + (155 + j * 9) * k, y + (-185 + j * 5) * k), (x + (155 + j * 9) * k, y + (200 + j * 5) * k)], "#a89a78", 1.5) for j in range(5)]
    g.rr(x - 150 * k, y - 190 * k, 300 * k, 390 * k, 5, sh=lin((x - 150 * k, y - 190 * k), (x + 150 * k, y + 200 * k), [mix(c, "#ffffff", .2), mix(c, "#000000", .4)])); g.rr(x - 150 * k, y - 190 * k, 24 * k, 390 * k, 3, mix(c, "#000000", .5)); lab(g, "RULES", x + 10 * k, y - 120 * k, int(66 * k), "#f4ecda", kind="sub"); lab(g, m, x + 10 * k, y + 60 * k, int(42 * k), "#f4ecda")


def factory(g, x, y, k, c="#5f7fb0", t=0):
    for j in range(3): g.poly([(x + (-180 + j * 120) * k, y - 60 * k), (x + (-180 + j * 120) * k, y - 130 * k), (x + (-60 + j * 120) * k, y - 60 * k)], mix(c, "#ffffff", .2))
    g.rr(x - 180 * k, y - 62 * k, 360 * k, 182 * k, 3, sh=lin((0, y - 60 * k), (0, y + 120 * k), [c, mix(c, "#000000", .55)])); [g.rr(x + (-150 + j * 80) * k, y - 20 * k, 50 * k, 44 * k, 2, "#ffe2a0", a=.7 + .3 * ((j * 3 + int(t)) % 2)) for j in range(4)]


def lam(g, t, k, q=1.0, cx=CX, y0=250):
    """람다로 잰 두 선. k: 람다 하나의 화면 길이"""
    for j in range(-9, 10): g.line([(cx + j * k, y0 - 40), (cx + j * k, y0 + 330)], "#8fb0d8", 1.5, .35) if abs(j * k) < 800 else None
    g.rr(cx - 5 * k, y0, 4 * k, 290, 3, LB, a=.8, edge="#bfe0ff"); g.rr(cx + 2 * k, y0, 4 * k, 290, 3, LB, a=.8, edge="#bfe0ff")
    for a, b, m in ((-5, -1, "4λ"), (-1, 2, "3λ"), (2, 6, "4λ")):
        g.arrow(cx + (a + b) / 2 * k, y0 + 350, cx + a * k + 3, y0 + 350, GOLD, 5, q); g.arrow(cx + (a + b) / 2 * k, y0 + 350, cx + b * k - 3, y0 + 350, GOLD, 5, q); lab(g, m, cx + (a + b) / 2 * k, y0 + 372, 60, "#ffd98a", a=q)


def rules(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back(t=t)
    if i == 1: g.back("#2a2118", t=t, dust=False); [handbook(g, 420 + k * 520, 440 + 30 * (1 - ease((s - .3 - k * .5) / .4)), 1.1, c, f"Factory {'ABC'[k]}") for k, c in enumerate(("#7a2a34", "#2a4a6a", "#3a5a34")) if s > .3 + k * .5]; note(g, "Illustration")
    elif i == 2: [(factory(g, 440 + k * 520, 400, 1.15, c, t), bust(g, 440 + k * 520, 720, .42, t, "#ffcf94", 1, k)) for k, c in enumerate(("#a8525c", "#4a78a8", "#5a8a54"))]; note(g, "Illustration")
    elif i == 3: lamp_room(g, t, WALL); [(g.glow(x, 330, 420, "#ffdca8", .3), bust(g, x, 600, 1.3, t, "#ffcf94", 1, k * 3, .8 - 1.6 * k)) for k, x in enumerate((620, 1300))]; g.name("Lynn Conway", "Xerox PARC", s - .9, 110, 200); g.name("Carver Mead", "Caltech", s - 2.2, 1480, 200); likeness(g)
    elif i == 4: cad(g, t); lam(g, t, 92, ease((s - d * .45) / .5)); lab(g, "λ  lambda", CX, 150, 64, WH, kind="serif", a=ease((s - d * .25) / .5)); note(g)
    elif i == 5:
        cad(g, t); q = ease((s - .6) / (d * .6)); lam(g, t, 92 - 58 * q, 1); lab(g, "Same rules, smaller λ", CX, 150, 72, "#ffd98a", kind="serif", a=ease((s - d * .55) / .5)); note(g)
    elif i == 6:
        g.back("#2a2118", t=t, dust=False); handbook(g, 420, 450, 1.0, "#7a2a34", "Hundreds of pages" if 0 else "Before"); g.arrow(680, 450, 900, 450, GOLD, 12)
        for k in range(3): x = 1090 + k * 120; g.rr(x - 130, 250 + k * 24, 270, 360, 4, sh=lin((0, 250), (0, 640), ["#fffaf0", "#cfc6b0"]), edge="#8a7c62"); [g.rr(x - 100, 300 + k * 24 + r * 44, 200 - 40 * (r % 3), 9, 3, "#6a6f7c") for r in range(6)]
        lab(g, "A few pages", 1230, 710, 70, "#ffd98a", kind="serif", a=ease((s - .8) / .5)); note(g, "Illustration")
    chap(g, L, 1, "Simple Rules")


def shared(g, t, x, y, r, q=1.0):
    """여러 사람의 작품이 함께 놓인 판"""
    wafer(g, x, y, r, 7, t); rng = np.random.default_rng(3)
    C = ("#e8505a", "#4a90e8", "#3fc06a", "#f2b84b", "#a48be0", "#ff9a4d", "#6fd8ff", "#e88ac0"); d = 2 * r / 7; n = 0
    for i in range(7):
        for j in range(7):
            u, v = x - r + i * d, y - r + j * d
            if max(np.hypot(u + p - x, v + z - y) for p in (0, d) for z in (0, d)) >= r * .97: continue
            for m in range(6):
                n += 1
                if n / 222 > q: return
                w = d * .28; g.rr(u + d * .08 + m % 3 * d * .29, v + d * .1 + m // 3 * d * .42, w, d * .38, 1, C[rng.integers(8)], a=.85)


def mpc(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back(t=t)
    if i == 0:
        g.back("#2a2118", t=t, dust=False); g.rr(CX - 200, 180, 440, 560, 8, "#000000", a=.6, soft=18); g.rr(CX - 215, 165, 430, 560, 6, sh=lin((CX - 215, 165), (CX + 215, 725), ["#3a6a9a", "#12283e"])); g.rr(CX - 215, 165, 26, 560, 4, "#0c1c2c"); [lab(g, m, CX + 12, 240 + k * 84, 66, "#f4ecda", kind="serif") for k, m in enumerate(("Introduction", "to VLSI", "Systems"))]; lab(g, "Mead  ·  Conway", CX + 12, 600, 40, "#ffd98a"); note(g, "Illustration, not the actual cover")
    elif i == 1:
        P_ = [(250 + (k * 367) % 1300, 210 + (k * 193) % 480) for k in range(12)]; h = (1560, 450)
        for k, (x, y) in enumerate(P_): x = x * .8; g.line([(x, y), ((x + h[0]) / 2, y), h], "#4a6a9a", 3, .7, sm=True); g.orb(x, y, 20, E); [g.el(x + (h[0] - x) * u, y + (h[1] - y) * max(0, u * 1.6 - .6), 9) for u in [(t * .35 + k * .17) % 1]]
        g.rr(1470, 330, 220, 260, 14, sh=lin((1470, 0), (1690, 0), ST)); [g.rr(1495, 360 + r * 50, 170, 24, 4, "#14202e") for r in range(4)]; g.glow(1580, 450, 260, GOLD, .3); g.place("Fall 1979", "About a dozen universities", s - .3, 110, 690); note(g, "Schematic")
    elif i == 2: shared(g, t, 560, 500, 350, L.q(2, .6)); lab(g, "82 projects", 1380, 300, 120, "#ffd98a", kind="serif", a=ease((s - .2) / .5)); lab(g, "124 designers", 1380, 480, 90, kind="serif", a=ease((s - 1.4) / .5)); lab(g, "shared silicon", 1380, 640, 52, "#aeb8c9", a=ease((s - d * .65) / .5)); note(g, "Schematic")
    elif i == 3:
        n = min(29, int(s / (d * .55) * 29) + 1); [g.rr(400 + (k % 10) * 114, 190 + k // 10 * 130, 98, 112, 8, sh=lin((0, 190 + k // 10 * 130), (0, 302 + k // 10 * 130), ["#fffaf0", "#cfc6b0"])) or lab(g, str(k + 1), 449 + (k % 10) * 114, 212 + k // 10 * 130, 52, "#2a2418", kind="serif") for k in range(n)]; lab(g, "29 days", CX, 640, 130, "#ffd98a", kind="serif", a=ease((s - .2) / .4))
    elif i == 4: [bust(g, 260 + k * 200, 560, .62, t, "#ffcf94", 1, k) for k in range(8)]; [dip(g, 260 + k * 200, 800, .22) for k in range(8)]; note(g, "Illustration")
    elif i == 5:
        q = ease((s - 1) / 1.2)
        for k, m in enumerate(("Design", "Make")):
            x = CX + (k * 2 - 1) * (230 + 220 * q); g.rr(x - 260, 260, 520, 400, 20, sh=lin((x, 260), (x, 660), ["#22314a", "#0b1220"]), edge=(LB, GOLD)[k], ew=4); lay(g, x, 420, .6) if not k else wafer(g, x, 420, 130, 8); lab(g, m, x, 570, 66, (LB, "#ffd98a")[k] if k else "#9fc8ff", kind="serif")
        g.line([(CX, 200), (CX, 740)], "#ffffff", 4, q * .6)


def adderbox(g, x, y, w, h, m, c, a=1.0):
    g.rr(x - w / 2, y - h / 2, w, h, 14, sh=lin((x, y - h / 2), (x, y + h / 2), [mix(c, "#0b1220", .35), mix(c, "#0b1220", .78)]), a=a, edge=mix(c, "#ffffff", .3), ew=4, ea=a); lab(g, m, x, y - 30, min(48, int(w / 4.6)), a=a, kind="serif")


def blocks(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); cad(g, t)
    if i == 1: lay(g, 560, 480, 1.35, 1, s / 2); q = ease((s - d * .6) / .6); g.arrow(860, 480, 860 + 200 * q, 480, GOLD, 12, q); sym(g, "AND", 1340, 480, 2.0 * max(.01, q), int(t * 1.5) % 2) if q > .05 else None; note(g, "Schematic")
    elif i == 2:
        if s < d * .5: lay(g, CX, 460, 1.3); g.glow(CX, 460, 420, "#8fe8b0", .25 * ease((s - 1) / .4)); lab(g, "Tested", CX, 760, 70, "#a8f0b8", kind="serif", a=ease((s - 1) / .4))
        else: tiles(g, 60, 100, 1800, 780, 24, 9, ease((s - d * .5) / (d * .4))); plate(g)
    elif i == 3:
        for k, (m, u, c) in enumerate((("Gates", .0, LG), ("Adder", .25, LB), ("Processor", .6, GOLD))):
            a = ease((s - d * u - .1) / .5); x = 380 + k * 580
            if a <= 0: continue
            if k: g.arrow(x - 330, 430, x - 250, 430, GOLD, 9, a)
            if k == 0: [sym(g, ("AND", "OR", "NOT")[j % 3], x - 100 + j % 2 * 200, 330 + j // 2 * 200, .7, (j + int(t * 2)) % 2) for j in range(4)]
            elif k == 1: g.rr(x - 190, 250, 380, 360, 16, "#0f2238", a=a, edge=LB, ew=4); [sym(g, ("AND", "OR")[j % 2], x - 110 + j % 3 * 110, 330 + j // 3 * 100, .34, (j + int(t * 2)) % 2) for j in range(9)]
            else: g.rr(x - 220, 230, 440, 400, 16, "#2a2210", a=a, edge=GOLD, ew=4); adderbox(g, x - 105, 330, 180, 130, "Adder", LB, a); adderbox(g, x + 105, 330, 180, 130, "Control", LR, a); adderbox(g, x, 520, 390, 160, "Memory", LG, a)
            lab(g, m, x, 690, 64, "#ffd98a", kind="serif", a=a)
        note(g, "Schematic")
    elif i == 4:
        q = L.q(4, .4); k = 1 + 9 * (1 - q) ** 2.4; c = g.c; c.save(); c.translate(CX, 480); c.scale(k, k); c.translate(-CX, -480); z = ease((q - .45) / .3); tiles(g, 660, 180, 600, 600, 9, 7, 1, 1 - z) if z < 1 else None
        if z > 0: g.rr(660, 180, 600, 600, 10, "#0c1a2a", a=z, edge=GOLD); [g.rr(u, v, w, h, 6, sh=lin((u, v), (u + w, v + h), [mix(e, "#0b1220", .3), mix(e, "#0b1220", .75)]), a=z, edge=mix(e, "#ffffff", .3)) for u, v, w, h, e in ((690, 210, 260, 240, LB), (970, 210, 260, 240, LR), (690, 470, 540, 280, LG))]
        c.restore(); [lab(g, m, u, v, 52, a=ease((q - .8) / .15), kind="serif") for m, u, v in (("Adder", 820, 290), ("Control", 1100, 290), ("Memory", 960, 570))]; note(g, "Schematic")
    elif i == 5:
        g.back("#2a2118", t=t); d0 = (.22, .34, .46)
        for k, (m, z) in enumerate((("a   r   s   t", 90), ("star", 120), ("She looked up at the stars.", 100))): lab(g, m, CX, 200 + k * 190, z, ("#aeb8c9", WH, "#ffd98a")[k], kind="serif", a=ease((s - d * d0[k]) / .4))
    chap(g, L, 2, "Build with Blocks")


def code(g, t, x, y, k, s=99):
    g.rr(x - 400 * k, y - 250 * k, 800 * k, 500 * k, 18 * k, "#0a1220", edge="#4a6a9a", ew=3); g.rr(x - 400 * k, y - 250 * k, 800 * k, 52 * k, 18 * k, "#1c2c44"); [g.oval(x + (-370 + j * 34) * k, y - 224 * k, 10 * k, 10 * k, c) for j, c in enumerate(("#ff6a5a", "#f2b84b", "#3fc06a"))]
    n = s * 20
    for j, (r, c) in enumerate((("module add (", "#9fc8ff"), ("  input  a, b,", WH), ("  output sum);", WH), ("assign sum = a + b;", "#ffd98a"), ("endmodule", "#9fc8ff"))): m = r[:max(0, int(n))]; n -= len(r); lab(g, m.strip(), x + (-350 + (50 if r[0] == " " else 0)) * k, y + (-170 + j * 76) * k, int(52 * k), c, "l", kind="sub")


def gates(g, t, x0, y0, nx, ny, q, k=.5, dx=150, dy=130):
    """저절로 놓이고 이어지는 게이트"""
    n = nx * ny
    for j in range(n):
        if j / n > q: break
        x, y = x0 + j % nx * dx, y0 + j // nx * dy; z = (j * 5 + int(t * 2 + j * .3)) % 3 != 0
        v = (j // nx + j % 3 - 1) % ny
        if j % nx < nx - 1 and (v * nx + j % nx + 1) / n <= q: y1 = y0 + v * dy; wire(g, [(x, y), (x + dx * .5, y), (x + dx * .5, y1), (x + dx, y1)], z, 4)
    for j in range(n):
        if j / n > q: break
        x, y = x0 + j % nx * dx, y0 + j // nx * dy; sym(g, ("AND", "OR", "NOT")[(j * 7 + j // nx) % 3], x, y, k, (j * 5 + int(t * 2 + j * .3)) % 3 != 0)


def words(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back(t=t)
    if i == 1: cad(g, t); gates(g, t, 190, 180, 12, 6, 1, .4, 140, 125); x, y = 700 + 380 * sin(t * .8), 470 + 190 * sin(t * 1.3); g.glow(x, y, 130, "#ffffff", .5); g.poly([(x, y), (x, y + 74), (x + 20, y + 56), (x + 34, y + 86), (x + 48, y + 79), (x + 34, y + 50), (x + 58, y + 48)], "#ffffff", edge="#10141c", ew=3); plate(g); note(g, "Schematic")
    elif i == 2: big(g, "Verilog", 330, 200, "#ffd98a", ease((s - d * .6) / .5), sub="a hardware description language")
    elif i == 3:
        q = ease((s - d * .32) / .5)
        if q < 1: gates(g, t, 560, 250, 6, 4, 1, .5, 160, 150); g.line([(520, 200), (520 + 880 * ease(s / .8), 200 + 560 * ease(s / .8))], "#ff5a6a", 18)
        if q > 0: g.c.drawPaint(K(Color=col("#060c16", q))); code(g, t, CX, 470, 1.15, max(0, s - d * .36)) if q > .6 else None
        note(g, "Simplified example")
    elif i == 4: g.back("#2a2118", t=t); lab(g, "1986", CX, 210, 90, "#ffd98a", kind="serif"); lab(g, "Synopsys", CX, 360, 190, kind="serif", a=ease((s - d * .6) / .5)); lab(g, "from a team at General Electric", CX, 640, 46, "#aeb8c9", a=ease((s - d * .3) / .5))
    elif i == 5: code(g, t, 480, 480, .92); q = ease((s - d * .35) / .4); g.arrow(880, 480, 1010, 480, GOLD, 12, q); gates(g, t, 1110, 220, 5, 5, ease((s - d * .4) / (d * .5)), .42, 165, 130); note(g, "Simplified example")
    elif i == 6:
        if s < d * .45: chip(g, t, s / d); g.c.drawPaint(K(Color=col("#05070c", .55))); big(g, "Nobody", 370, 210, a=ease((s - d * .25) / .3))
        else: q = s - d * .45; lab(g, "People describe", CX, 280, 130, "#9fc8ff", kind="serif", a=ease(q / .4)); lab(g, "Software draws", CX, 510, 130, "#ffd98a", kind="serif", a=ease((s - d * .74) / .4))
    chap(g, L, 3, "Describe It")


def test(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back(t=t)
    if i == 0: cad(g, t); gates(g, t, 190, 180, 12, 6, 1, .4, 140, 125); g.c.drawPaint(K(Color=col("#05070c", .6))); g.hd("?", CX, 220, 420, "#ffd98a", "serif", "c", ease((s - .6) / .5))
    elif i == 1:
        code(g, t, 500, 420, .8); lab(g, "Can be fixed", 500, 690, 64, "#a8f0b8", kind="serif", a=ease((s - .5) / .4)); a = ease((s - d * .42) / .5); die(g, 1210, 210, 420, 420, t, 9, 12, .5); q = ease((s - d * .6) / .4); g.glow(1480, 360, 170, "#ff3a3a", .8 * q); g.oval(1480, 360, 66, 66, None, a=q, edge="#ff5a6a", ew=8); lab(g, "Cannot", 1420, 690, 64, "#ff9aa9", kind="serif", a=a); note(g, "Schematic")
    elif i == 2: lamp_room(g, t, "#22304a"); g.glow(1330, 430, 520, "#8fc4ff", .5); screen(g, 1380, 430, .85, t, ["4195835", "/ 3145727", "= 1.33373..."], s - 1.0, "#9fc8ff"); bust(g, 640, 680, 1.3, t, "#8fc4ff", 1, 2, .8); g.name("Thomas Nicely", "Math professor, 1994", s - .8, 110, 140); note(g, "Illustration. Example of a wrong division")
    elif i == 3:
        die(g, 200, 190, 560, 560, t, 15, 16, .5); lab(g, "Pentium", 480, 780, 56, "#ffd98a", kind="serif"); g.line([(600, 400), (980, 200)], GOLD, 3, .7); g.line([(600, 440), (980, 760)], GOLD, 3, .7); g.rr(980, 200, 700, 560, 8, "#0c1828", edge=GOLD, ew=3); q = ease((s - d * .55) / .4)
        for r in range(8):
            for c in range(10): m = (r, c) in ((1, 7), (2, 5), (4, 8), (5, 3), (6, 6)); g.rr(1000 + c * 67, 220 + r * 66, 56, 54, 4, mix("#3a6a9a", "#2a0a10", q) if m else "#3a6a9a", a=.9, edge="#ff5a6a" if m and q > .3 else "#6f9fd0", ew=4 if m and q > .3 else 1.5)
        note(g, "Schematic, not the real table")
    elif i == 4: lamp_room(g, t, "#33302c"); [bust(g, 240 + k * 290, 620 + 40 * (k % 2), .8, t, mix("#ffcf94", "#5f7fb0", ease((s - d * .6) / .8)), 1, k, .5 - .2 * k) for k in range(6)]; lab(g, "Trust", CX, 170, 130, "#ff9aa9", kind="serif", a=ease((s - d * .68) / .4)); note(g, "Illustration")
    elif i == 5: g.back("#3a1620", t=t); dip(g, CX, 270, .8, "Pentium"); big(g, "$475,000,000", 430, 190, "#ffd98a", ease((s - d * .5) / .5)); lab(g, "pretax charge, announced January 1995", CX, 770, 38, "#aeb8c9", a=ease((s - d * .6) / .5))
    else:
        cad(g, t)
        for k in range(5): x = 250 + k * 350; g.rr(x - 120, 190, 240, 560, 12, sh=lin((x - 120, 0), (x + 120, 0), ["#2a3342", "#5a6678", "#1a212c"])); [(g.rr(x - 95, 215 + r * 58, 190, 40, 4, "#0c131c"), g.oval(x + 70, 235 + r * 58, 7, 7, "#8dffb8" if sin(t * (3 + r) + k * 2 + r) > -.2 else "#ff6a5a")) for r in range(9)]
        die(g, CX - 150, 320, 300, 300, t, 33, 10, 1, "#274a6a"); x = CX + 110 * sin(t * 1.3); y = 470 + 90 * sin(t * 1.9); g.oval(x, y, 74, 74, None, edge=GOLD, ew=10); g.line([(x + 52, y + 52), (x + 130, y + 130)], GOLD, 16); note(g, "Illustration")


def desert(g, t):
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 760), ["#3a78c0", "#a8d0e8", "#ffe0a8"]))); g.glow(1560, 230, 420, "#fff6d0", .9); g.oval(1560, 230, 54, 54, "#fffbe8")
    g.poly([(0, 640), (180, 560), (420, 610), (640, 520), (900, 620), (1240, 560), (1500, 625), (1920, 560), (1920, 940), (0, 940)], "#a8705a"); g.poly([(0, 690), (1920, 680), (1920, 940), (0, 940)], sh=lin((0, 690), (0, 920), ["#e0b078", "#6a4428"]))
    for x, k in ((240, 1.2), (1680, 1.0), (1440, .6)): g.line([(x, 790), (x, 790 - 250 * k)], "#3f6a3a", 46 * k); g.line([(x, 700), (x - 74 * k, 690), (x - 74 * k, 690 - 90 * k)], "#3f6a3a", 28 * k); g.line([(x, 660), (x + 70 * k, 650), (x + 70 * k, 650 - 80 * k)], "#3f6a3a", 28 * k)


def bungalow(g, x, y, k):
    g.rr(x - 330 * k, y - 170 * k, 660 * k, 200 * k, 2, sh=lin((0, y - 170 * k), (0, y + 30 * k), ["#f4e8d0", "#b89a74"])); g.poly([(x - 380 * k, y - 165 * k), (x - 260 * k, y - 270 * k), (x + 260 * k, y - 270 * k), (x + 380 * k, y - 165 * k)], sh=lin((0, y - 270 * k), (0, y - 165 * k), ["#a8604a", "#6a3424"])); g.rr(x - 40 * k, y - 110 * k, 80 * k, 140 * k, 2, "#5a3a26"); [g.rr(x + u * k, y - 110 * k, 110 * k, 70 * k, 2, "#ffe8a8", edge="#8a6a44", ew=5) for u in (-240, 130)]


def acorn(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back(t=t)
    if i == 0: bench(g, t); g.meter(1260, 460, 1.7, 0); note(g, "Illustration"); g.place("Cambridge, England", "Acorn Computers", s - .3, 110, 690)
    elif i == 1:
        for k in range(4): a = ease((s - d * .2 - k * .35) / .3); x = 360 + k * 400; dip(g, x, 400, .55); z = ease((s - d * .66 - k * .2) / .2); [g.line([(x - 90, 400 - 90 * q), (x + 90, 400 + 90 * q)], "#ff5a6a", 16, z) for q in (-1, 1)]
        lab(g, "1983", CX, 160, 76, "#ffd98a", kind="serif"); lab(g, "None of them fit", CX, 640, 90, "#ff9aa9", kind="serif", a=ease((s - d * .7) / .4)); note(g, "Illustration")
    elif i == 2:
        q = L.q(2, .3); g.c.drawPaint(K(Shader=lin((0, 80), (0, 900), ["#16305a", "#5f8fc8", "#f0c8a0"]))); [g.oval((k * 331 - t * 40) % 2200 - 140, 620 + (k * 97) % 240, 210, 46, "#ffffff", a=.35, soft=18) for k in range(9)]
        x, y = 500 + 820 * q, 560 - 160 * q; c = g.c; c.save(); c.translate(x, y); c.rotate(-7); g.poly([(-40, 0), (60, 0), (-60, 150), (-120, 150)], "#8d98a8"); g.rr(-260, -38, 500, 76, 38, sh=lin((0, -38), (0, 38), ["#ffffff", "#c8d0dc", "#6b7688"])); g.poly([(-250, -20), (-190, -20), (-240, -130), (-285, -130)], "#c23a40"); g.poly([(-20, -20), (50, -20), (-50, -110), (-90, -110)], "#b9c4d4"); [g.oval(-170 + j * 34, -8, 7, 8, "#22304a") for j in range(11)]; c.restore()
        g.name("Sophie Wilson", "Acorn", s - .4, 110, 140); g.name("Steve Furber", "Acorn", s - 1.3, 560, 140); note(g, "Illustration")
    elif i == 3: desert(g, t); q = ease((s - d * .4) / .6); cam = Cam(.35, -.1, 120, CX, 720, 3200); (g.box(cam, -6, 6, -4, 0, 0, 3, "#c8d4e4", a=.5 * (1 - q)) if q < .97 else None); bungalow(g, CX, 760, 1.05) if q > .4 else None; lab(g, "Expected" if q < .5 else "Found", CX, 150, 84, WH, kind="serif", a=ease((s - .6) / .4)); note(g, "Illustration")
    elif i == 4: lamp_room(g, t, "#22304a"); [bust(g, x, 730, 1.35, t, "#8fb0ea", 1, k * 3, .7 - 1.4 * k) for k, x in enumerate((600, 1320))]; lab(g, "Maybe we can, too.", CX, 120, 96, "#ffd98a", kind="serif", a=ease((s - d * .6) / .5)); likeness(g)
    elif i == 5:
        for k, (m, n, c) in enumerate((("Many complex instructions", 90, "#6f7f98"), ("A small, simple set", 24, GOLD))): x0 = 210 + k * 860; a = ease((s - d * (.25 + .35 * k)) / .5); g.rr(x0, 200, 640, 420, 14, "#0b1422", a=a, edge=c, ew=3, ea=a); nx = 15 if not k else 6; [g.rr(x0 + 24 + j % nx * 592 / nx, 224 + j // nx * (372 / (n / nx)), 592 / nx - 7, 372 / (n / nx) - 7, 4, mix(c, "#0b1422", .25 + .1 * (j % 3)), a=a) for j in range(n)]; lab(g, m, x0 + 320, 660, 48, c if k else "#aeb8c9", kind="serif", a=a)
        note(g, "Schematic, not an exact count")
    elif i == 6:
        lamp_room(g, t, WALL); [bust(g, x, 600, 1.2, t, "#ffcf94", 1, k * 3, .8 - 1.6 * k) for k, x in enumerate((560, 1360))]; g.name("Sophie Wilson", "What it should do", s - .2, 110, 150); g.name("Steve Furber", "How it would be built", s - d * .5, 1570, 150); likeness(g)
    else:
        bench(g, t); screen(g, CX, 400, 1.02, t, ["10 REM PROCESSOR", "20 FETCH", "30 DECODE", "40 EXECUTE", "50 GOTO 20"], s - .5); g.poly([(520, 740), (1400, 740), (1500, 880), (420, 880)], sh=lin((0, 740), (0, 880), ["#e6dcc4", "#8f8468"])); [g.rr(520 + c * 76 - r * 14, 756 + r * 38, 62, 28, 5, "#2a2622" if r else "#a8404a") for r in range(3) for c in range(11 + (r > 0))]; note(g, "Illustration, not the real program")


def zero(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i)
    if i == 0: line_(g, t); lab(g, "Made by VLSI Technology", CX, 150, 66, "#ffd98a", kind="serif", a=ease((s - .8) / .5)); note(g, "Illustration")
    elif i == 1: g.back(t=t); die(g, 280, 200, 520, 520, t, 41, 7, 1); lab(g, "about 25,000", 1330, 290, 120, "#ffd98a", kind="serif", a=ease((s - .3) / .5)); lab(g, "transistors", 1330, 450, 60, a=ease((s - .6) / .5)); lab(g, "Worked the first time", 1330, 600, 64, "#a8f0b8", kind="serif", a=ease((s - d * .65) / .5)); lab(g, "Chip drawing is illustrative", 44, 868, 24, "#8f9bb0", "l")
    elif i == 2: bench(g, t); g.meter(CX, 470, 1.9 + .03 * s, .01 * abs(sin(t * 2))); note(g, "Illustration")
    elif i == 3: bench(g, t); q = ease((s - 1) / 1.2); board(g, t, CX - 440 * q, 470 + 230 * q, 1.2 + .5 * q, 1, False, 0, s > d * .5); lab(g, "No main power", 1160, 125, 72, "#ff9aa9", kind="serif", a=ease((s - d * .62) / .4)); note(g, "Schematic")
    elif i == 4: bench(g, t); g.c.drawPaint(K(Color=col("#05070c", .4))); board(g, t, CX, 490, 1.28, 1, False, ease((s - .6) / .8), True); note(g, "Schematic")
    elif i == 5:
        g.back(t=t); q = ease((s - d * .5) / .5); die(g, 300, 260, 400, 400, t, 41, 7, .8); lab(g, "Simple", 500, 700, 76, kind="serif"); g.arrow(780, 460, 1080, 460, GOLD, 14, q); g.rr(1180, 330, 440, 260, 20, None, edge="#dfe6f0", ew=10); g.rr(1620, 410, 34, 100, 8, "#dfe6f0"); g.rr(1200, 350, 400, 220, 10, "#3fc06a", a=q); lab(g, "Low power", 1400, 700, 76, "#a8f0b8", kind="serif", a=q); note(g)
    else:
        g.back("#0e2c34", t=t); [lab(g, m, CX, 210 + k * 120, 100, WH, kind="serif", a=ease((s - .4 - k * .45) / .4) * (1 - .45 * ease((s - d * .7) / .4))) for k, m in enumerate(("Acorn", "RISC", "Machine"))]; lab(g, "Arm", CX, 590, 190, "#ffd98a", kind="serif", a=ease((s - d * .72) / .4))


def barn(g, t):
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 760), ["#3a5a88", "#a8b8c8", "#f0d8b0"]))); g.poly([(0, 700), (1920, 700), (1920, 940), (0, 940)], sh=lin((0, 700), (0, 920), ["#5a7a42", "#141e10"])); g.glow(CX, 600, 560, "#ffd08a", .4)
    g.rr(560, 420, 800, 330, 2, sh=lin((0, 420), (0, 750), ["#6a4630", "#2a1a10"])); [g.line([(560 + k * 40, 420), (560 + k * 40, 750)], "#1a100a", 3, .6) for k in range(21)]; g.poly([(500, 430), (700, 230), (1220, 230), (1420, 430)], sh=lin((0, 230), (0, 430), ["#a86a4a", "#5a3020"])); g.rr(860, 520, 200, 230, 2, "#ffe0a0"); g.line([(960, 520), (960, 750)], "#4a2e1c", 8); [g.rr(x, 530, 110, 90, 2, "#ffe8b0", edge="#3a2416", ew=7) for x in (640, 1170)]


def sell(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back(t=t)
    if i == 1:
        for k, (m, c, e) in enumerate((("Acorn", "#3fc06a", .12), ("Apple", "#cfd8e6", .22), ("VLSI Technology", "#4a90e8", .32))): a = ease((s - d * e) / .4); x = 380 + k * 580; g.rr(x - 250, 190, 500, 140, 18, sh=lin((0, 190), (0, 330), [mix(c, "#0b1220", .5), "#0b1220"]), a=a, edge=c, ew=4, ea=a); lab(g, m, x, 222, 58, kind="serif", a=a); q = ease((s - d * .62) / .6); g.line([(x, 335), (x, 430), (CX, 430), (CX, 560)], GOLD, 5, q, .5)
        q = ease((s - d * .68) / .4); g.glow(CX, 640, 360, GOLD, .4 * q); g.rr(CX - 260, 560, 520, 170, 20, sh=lin((0, 560), (0, 730), ["#4a3a10", "#171206"]), a=q, edge=GOLD, ew=5, ea=q); lab(g, "Arm   1990", CX, 598, 76, "#ffd98a", kind="serif", a=q)
    elif i == 2:
        if s < d * .68: lab(g, "$3 million", 560, 330, 130, "#a8f0b8", kind="serif", a=ease((s - .4) / .4)); lab(g, "Apple", 560, 530, 52, "#aeb8c9", a=ease((s - .4) / .4)); a = ease((s - d * .34) / .4); [bust(g, 1120 + k % 6 * 120, 400 + k // 6 * 190, .3, t, "#ffcf94", a, k) for k in range(12)] if a > 0 else None; lab(g, "12 engineers", 1420, 730, 70, "#ffd98a", kind="serif", a=a); lab(g, "Acorn", 1420, 160, 52, "#aeb8c9", a=a)
        else: barn(g, t); lab(g, "The first office", CX, 120, 60, WH, kind="serif", a=ease((s - d * .7) / .4))
        note(g, "Illustration")
    elif i == 3: factory(g, 560, 480, 1.5, "#5f7fb0", t); dip(g, 1360, 470, .9); q1, q2 = ease((s - d * .25) / .4), ease((s - d * .72) / .4); [g.line([(x - 260, 470 - 220 * z), (x + 260, 470 + 220 * z)], "#ff5a6a", 22, q) for x, q in ((560, q1), (1360, q2)) for z in (-1, 1)]; note(g, "Illustration")
    elif i == 4:
        g.rr(170, 250, 440, 380, 10, sh=lin((170, 250), (610, 630), ["#1d4a7a", "#0f2c50"]), edge="#7fb0e8", ew=4); lay(g, 390, 440, .78); lab(g, "The design", 390, 660, 54, kind="serif"); q1, q2 = ease((s - d * .33) / .5), ease((s - d * .62) / .5); g.arrow(1180, 340, 720, 340, "#8fe0a0", 12, q1); lab(g, "Fee", 950, 240, 60, "#a8f0b8", kind="serif", a=q1); g.arrow(1180, 560, 720, 560, GOLD, 12, q2); lab(g, "Royalty per chip", 950, 590, 54, "#ffd98a", kind="serif", a=q2)
        [dip(g, 1330 + k % 3 * 180, 310 + k // 3 * 130, .26) for k in range(min(9, int(s * 2.2)))]; lab(g, "The chip maker", 1510, 660, 54, kind="serif")
    elif i == 5:
        g.back("#2a1c3a", t=t); y = lambda k: 340 + k * 44; [g.line([(200, y(k)), (1720, y(k))], "#cfc0ea", 3, .6) for k in range(5)]
        for k in range(14):
            x = 1720 - (t * 130 + k * 118) % 1560; v = y(0) + 22 * ((k * 5) % 9); on = abs(x - 620) < 60; g.glow(x, v, 90, GOLD, .7 if on else 0); c = GOLD if on else "#f4ecff"; g.oval(x, v, 22, 16, c); g.line([(x + 19, v), (x + 19, v - 110)], c, 5)
        n = int(t * 130 / 118); g.oval(620, 700, 58, 58, sh=rad(600, 680, 100, ["#fff6d0", GOLD, "#8a5a10"])); lab(g, "$", 620, 662, 64, "#5a3a08", kind="serif"); note(g, "Illustration")
    chap(g, L, 4, "Sell the Design")


def phone_(g, x, y, k, t, on=1):
    """단추가 있던 시절의 휴대전화 (특정 제품을 그대로 그리지 않는다)"""
    g.rr(x - 40 * k + 110 * k, y - 430 * k, 44 * k, 120 * k, 16 * k, "#1a2030"); g.rr(x - 160 * k, y - 340 * k, 320 * k, 720 * k, 80 * k, sh=lin((x - 160 * k, 0), (x + 160 * k, 0), ["#1a2438", "#4a5f86", "#26324a", "#0e1420"]), edge="#7f93b8", ew=3); g.rr(x - 120 * k, y - 250 * k, 240 * k, 170 * k, 14 * k, "#a8c86a" if on else "#4a5a3a", edge="#0a0e16", ew=8 * k)
    if on: [g.rr(x + (-104 + j * 15) * k, y + (-120 - j * 7) * k, 10 * k, (14 + j * 7) * k, 1, "#2a3a14") for j in range(5)]; g.rr(x + 40 * k, y - 236 * k, 56 * k, 24 * k, 3, None, edge="#2a3a14", ew=3); g.rr(x + 44 * k, y - 232 * k, 34 * k, 16 * k, 1, "#2a3a14")
    g.rr(x - 50 * k, y - 50 * k, 100 * k, 40 * k, 18 * k, "#8fa0bb"); [g.rr(x + (-118 + c * 84) * k, y + (20 + r * 76) * k, 68 * k, 48 * k, 22 * k, sh=lin((0, y + (20 + r * 76) * k), (0, y + (68 + r * 76) * k), ["#dfe6f0", "#8d98a8"])) for r in range(4) for c in range(3)]


def phone(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back(t=t)
    if i == 0:
        for k, m in enumerate(("Make your own?", "Rent one?")): a = ease((s - d * (.5, .12)[k]) / .4); x = 540 + k * 840; lab(g, m, x, 220, 80, ("#aeb8c9", "#ffd98a")[k], kind="serif", a=a); (cal(g, x - 170, 520, .8, 1, t), cal(g, x + 130, 520, .8, 2, t)) if k == 0 and a > 0 else (die(g, x - 150, 370, 300, 300, t, 41, 7, a) if a > 0 else None)
        note(g, "Illustration")
    elif i == 1: phone_(g, 540, 510, .88, t); [lab(g, m, 1260, 280 + k * 180, 88, c, kind="serif", a=ease((s - d * e) / .4)) for k, (m, c, e) in enumerate((("Small battery", "#a8f0b8", .28), ("Cheap parts", "#ffd98a", .62)))]; note(g, "Illustration, not a specific model")
    elif i == 2:
        for k, (m, w, n) in enumerate((("32 bits each", 1, 6), ("16 bits each", .5, 6))):
            a = ease((s - d * (.05 + .25 * k)) / .5); y = 230 + k * 260
            for j in range(n): g.rr(330 + j * 210 * w, y, 210 * w - 10, 110, 8, sh=lin((0, y), (0, y + 110), [mix((LB, GOLD)[k], "#ffffff", .2), mix((LB, GOLD)[k], "#000000", .4)]), a=a)
            lab(g, m, 330, y + 126, 44, ("#9fc8ff", "#ffd98a")[k], "l", a=a)
        q = ease((s - d * .68) / .5); g.rr(1000, 490, 590, 110, 8, None, edge="#8fe0a0", ew=5) if q > .5 else None; lab(g, "Memory saved", 1295, 515, 54, "#a8f0b8", kind="serif", a=q); note(g, "Simplified")
    elif i == 3:
        for k, (m, e) in enumerate((("Arm", 0), ("Texas Instruments", .1), ("Nokia", .7))): a = ease((s - d * e) / .4); x = 340 + k * 620; lab(g, m, x, 680, 60, "#ffd98a", kind="serif", a=a); (lay(g, x, 430, .85, a) if k == 0 else dip(g, x, 430, .75) if k == 1 else phone_(g, x, 430, .58, t)) if a > .3 else None; g.arrow(x - 380, 430, x - 260, 430, GOLD, 12, a) if k else None
        note(g, "Illustration")
    elif i == 4: g.glow(1340, 480, 520, "#8fb0ea", .4); phone_(g, 1340, 510, .92, t); lab(g, "Nokia 6110", 560, 350, 130, kind="serif", a=ease((s - .2) / .5)); lab(g, "announced December 1997", 560, 530, 44, "#ffd98a", a=ease((s - .8) / .5)); note(g, "Illustration, not the actual phone")
    else:
        if s < d * .42: [cal(g, 480 + k * 480, 420, 1.1, k + 1, t) for k in range(3)]; q = ease((s - .9) / .6); [g.line([(300, 420 - 190 * z), (300 + 1320 * q, 420 - 190 * z + 380 * z * q)], "#8fe0a0", 16, q) for z in (1,)]; lab(g, "Years saved", CX, 690, 84, "#a8f0b8", kind="serif", a=q)
        else:
            q = s - d * .42; [(die(g, 300 + k * 520, 440, 280, 280, t, 41 + k, 7 + k * 4, .5), g.arrow(CX + (k - 1) * 60, 330, 440 + k * 520, 425, GOLD, 8, ease((q - .5 - k * .4) / .4))) for k in range(3)]; g.rr(CX - 260, 190, 520, 130, 14, "#0a1220", edge=GOLD, ew=4); lab(g, "Same program", CX, 218, 62, "#ffd98a", kind="serif")
        note(g, "Illustration")


Q4 = (("Design software", LG), ("Ready-made blocks", "#c8b4ff"), ("Chip designer", "#9fc8ff"), ("Foundry", GOLD))


def icon(g, k, x, y, z, t):
    if k == 0: code(g, t, x, y, .38 * z)
    elif k == 1: [g.rr(x + (u - 75) * z, y + (v - 75) * z, 70 * z, 70 * z, 8, sh=lin((x, y - 75 * z), (x, y + 75 * z), ["#c8b4ff", "#5a4490"]), edge="#e8dcff") for u in (0, 80) for v in (0, 80)]
    elif k == 2: lay(g, x, y, .46 * z)
    else: wafer(g, x, y, 100 * z, 8)


def split(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back(t=t)
    if i == 1: lay(g, 400, 420, .9); g.arrow(600, 420, 840, 420, GOLD, 12, ease((s - .6) / .5)); dip(g, 1130, 420, .7); factory(g, 1580, 430, .7, "#5f7fb0", t); q = ease((s - d * .55) / .4); [g.line([(1430, 430 - 130 * z), (1730, 430 + 130 * z)], "#ff5a6a", 16, q) for z in (-1, 1)]; lab(g, "No factory needed", CX, 700, 84, "#ffd98a", kind="serif", a=q); note(g, "Illustration")
    elif i == 2: big(g, "Fabless", 330, 200, "#9fc8ff", ease((s - d * .72) / .4), sub="designs and sells chips, without a factory"); lab(g, "Xilinx, 1984", CX, 200, 64, a=ease((s - .4) / .5), kind="serif")
    elif i == 3:
        line_(g, t); g.c.drawPaint(K(Color=col("#05070c", .76))); big(g, "Foundry", 330, 200, "#ffd98a", ease((s - d * .72) / .4), sub="makes chips that others design"); lab(g, "TSMC, Taiwan, 1987", CX, 200, 64, a=ease((s - .4) / .5), kind="serif"); note(g, "Illustration")
    elif i == 4:
        q = ease((s - d * .4) / 1); m = (1 - q)
        for k, (_, c) in enumerate(Q4): x = CX + (k - 1.5) * (215 + 215 * q); g.rr(x - 107 - 70 * q, 300, 214 + 140 * q, 330, 4 + 20 * q, sh=lin((0, 300), (0, 630), [mix(mix("#5f7fb0", c, q), "#0b1220", .45), "#0b1220"]), edge=mix("#7f93b8", c, q), ew=4); icon(g, k, x, 465, 1, t) if q > .8 else None
        lab(g, "One company" if q < .5 else "Four kinds", CX, 160, 84, WH if q < .5 else "#ffd98a", kind="serif")
    elif i == 5:
        for k, (m, c) in enumerate(Q4): a = ease((s - d * (.02, .3, .6, .82)[k]) / .4); x = CX + (k - 1.5) * 430; g.rr(x - 177, 250, 354, 400, 24, sh=lin((0, 250), (0, 650), [mix(c, "#0b1220", .5), "#0b1220"]), a=.35 + .65 * a, edge=c, ew=5 if a > .5 else 2); icon(g, k, x, 410, 1.05, t); lab(g, m, x, 560, 36, c, kind="serif", a=.3 + .7 * a)
        note(g, "Schematic")
    elif i == 6:
        P_ = [(CX - 560, 300), (CX + 560, 300), (CX - 560, 690), (CX + 560, 690)]
        for k, (x, y) in enumerate(P_): g.line([(x, y), (CX, 480)], Q4[k][1], 6, .8, .6); [g.el(x + (CX - x) * u, y + (480 - y) * u, 11) for u in [(t * .4 + k * .25) % 1]]
        for k, (x, y) in enumerate(P_): g.rr(x - 180, y - 95, 360, 190, 20, sh=lin((0, y - 95), (0, y + 95), [mix(Q4[k][1], "#0b1220", .55), "#0b1220"]), edge=Q4[k][1], ew=4); lab(g, Q4[k][0], x, y - 26, 36, kind="serif")
        die(g, CX - 140, 340, 280, 280, t, 77, 16, 1)
    chap(g, L, 5, "Split the Work")


def smart(g, x, y, k, t, j=0):
    g.rr(x - 90 * k, y - 180 * k, 180 * k, 360 * k, 28 * k, "#0a0e16", edge="#8d99ac", ew=4 * k); g.rr(x - 78 * k, y - 166 * k, 156 * k, 332 * k, 18 * k, sh=lin((x - 78 * k, y - 166 * k), (x + 78 * k, y + 166 * k), [("#3a6ab0", "#7a4a9a", "#2a8a7a")[j % 3], "#101a34"])); [g.rr(x + (-62 + c * 44) * k, y + (-130 + r * 50) * k, 34 * k, 34 * k, 9 * k, ("#6fd8ff", "#f2b84b", "#ff8a9a", "#a8f0b8")[(r + c + j) % 4], a=.85) for r in range(4) for c in range(3)]


def today(g, t, L):
    i, s = L.i, L.s(L.i); d = L.d(i); g.back("#0e2c34", t=t)
    if i == 0: [(smart(g, 200 + k * 254, 470 + 30 * sin(t * .8 + k), 1.15, t, k), g.glow(200 + k * 254, 560, 120, GOLD, .5 + .3 * sin(t * 3 + k))) for k in range(7)]; note(g, "Illustration")
    elif i == 1: chip(g, t, L.q(1, .5)); g.c.drawPaint(K(Color=col("#05070c", .6))); big(g, "350,000,000,000+", 340, 180, "#ffd98a", ease((s - d * .55) / .5), sub="Arm-based chips shipped, as of March 31, 2026"); g.src("Source: Arm", .8)
    elif i == 2:
        lab(g, "$4.92 billion", CX, 190, 120, kind="serif", a=ease((s - d * .35) / .4)); lab(g, "revenue, fiscal year ended March 31, 2026", CX, 360, 38, "#aeb8c9", a=ease((s - d * .35) / .4)); q = ease((s - d * .7) / .8); W = 1300; g.rr(310, 470, W, 130, 14, "#3a6a9a"); g.rr(310, 470, max(30, W * .531 * q), 130, 14, sh=lin((0, 470), (0, 600), ["#ffe08a", "#b8801a"])); lab(g, "Royalties  53%", 310 + W * .265, 500, 52, "#2a1c04", kind="sub", a=q); lab(g, "Licenses and other", 310 + W * .765, 505, 44, WH, a=q); g.src("Source: Arm, Form 20-F", .8)
    elif i == 3: q = ease((s - d * .3) / .5); g.glow(520, 470, 460, GOLD, .4 * q); g.rr(300, 250, 440, 440, 16, sh=lin((300, 250), (740, 690), ST)); die(g, 350, 300, 340, 340, t, 91, 20, q, "#2a4a5a"); lab(g, "Arm's own chip", 1300, 270, 110, "#ffd98a", kind="serif", a=q); lab(g, "for data centers", 1300, 430, 56, a=ease((s - d * .55) / .4)); lab(g, "First customer: Meta", 1300, 560, 60, kind="serif", a=ease((s - d * .8) / .4)); lab(g, "March 2026", 1300, 690, 44, "#aeb8c9", a=q); note(g, "Chip drawing is illustrative")
    elif i == 4: lay(g, 560, 430, 1.0); q = ease((s - d * .55) / .5); lab(g, "The drawing", 560, 700, 70, "#9fc8ff", kind="serif"); g.arrow(800, 430, 1020, 430, GOLD, 12, q); (dip(g, 1380, 430, .9), lab(g, "The finished chip", 1380, 700, 70, "#ffd98a", kind="serif", a=q)) if q > .1 else None; note(g, "Illustration")
    else:
        lamp_room(g, t, "#33302c"); [bust(g, x, 620, 1.3, t, c, 1, k * 3, .8 - 1.6 * k) for k, (x, c) in enumerate(((560, "#ffcf94"), (1360, "#8fb0ea")))]; lab(g, "Customer", CX, 300, 90, "#a8f0b8", kind="serif", a=ease((s - d * .2) / .4)); lab(g, "and rival", CX, 430, 90, "#ff9aa9", kind="serif", a=ease((s - d * .62) / .4)); note(g, "Illustration")


def close(g, t, L):
    i, s = L.i, L.s(L.i)
    C = [("Simple Rules", "Anyone can learn\nto design", "#9fc8ff"), ("Blocks", "Draw it once,\nand reuse it", "#a8f0b8"), ("Description", "Say what it does,\nsoftware draws", E), ("Licensing", "A design can be\na product", "#c8b4ff"), ("Split Work", "One designs,\nanother makes", GOLD)]
    if i <= 5:
        g.back(t=t); g.hd("Reviewing the Record", CX, 130, 60, "#ffd98a", "serif", "c", ease(t / .6))
        for k, (a, b, c) in enumerate(C):
            q = ease(L.s(k + 1) / .5) if i > k else 0
            if q <= 0: continue
            x, on = 56 + k * 366, i == k + 1; y = 260 + 30 * (1 - q); cx, cy = x + 172, y + 170
            if on: g.rr(x, y, 344, 580, 24, c, a=.35, soft=20)
            g.rr(x, y, 344, 580, 24, sh=lin((x, y), (x + 300, y + 580), ["#22314a", "#0b1220"]), a=q, edge=c if on else "#33456b", ew=4 if on else 2, ea=q)
            if k == 0: g.rr(cx - 120, cy - 90, 90, 190, 3, LB, a=.8, edge="#bfe0ff"); g.rr(cx + 30, cy - 90, 90, 190, 3, LB, a=.8, edge="#bfe0ff"); lab(g, "3λ", cx, cy - 20, 36, "#ffd98a")
            elif k == 1: tiles(g, x + 40, y + 60, 264, 230, 4, 3)
            elif k == 2: code(g, t, cx, cy, .36)
            elif k == 3: lay(g, cx - 70, cy, .42); g.arrow(cx + 15, cy, cx + 70, cy, GOLD, 6); lab(g, "$", cx + 105, cy - 52, 80, "#a8f0b8", kind="serif")
            else: lay(g, cx - 82, cy, .36); g.line([(cx, cy - 100), (cx, cy + 100)], "#ffffff", 3, .5); wafer(g, cx + 82, cy, 64, 7)
            lab(g, a, cx, y + 324, 48, kind="serif", a=q); [lab(g, r, cx, y + 430 + j * 48, 31, "#cdd6e6", a=q) for j, r in enumerate(b.split("\n"))]
    elif i == 6: chip(g, t, L.q(6, .3)); g.c.drawPaint(K(Color=col("#05070c", .35)))
    elif i == 7:
        d = L.d(7); q = ease((s - d * .5) / .8); cad(g, t); lay(g, CX, 480, 1.5, 1 - q)
        if q > 0: g.c.drawPaint(K(Color=col("#1c130a", .9 * q))); g.poly([(-20, 940)] + [(x, 760 - 330 * np.exp(-((x - CX) / 420) ** 2)) for x in range(-20, 1941, 20)] + [(1940, 940)], a=q, sh=lin((0, 420), (0, 940), ["#f0d09a", "#a8783a", "#3a2410"])); rng = np.random.default_rng(3); [g.oval(x, y, 3, 2.5, "#fff0c8", a=.7 * q) for x, y in ((CX + (a - .5) * 900 * b, 470 + 420 * b) for a, b in rng.random((240, 2)))]; [g.oval(CX + 6 * sin(j), 90 + ((t * 420 + j * 40) % 340), 4, 5, "#ffe8b8", a=q) for j in range(9)]
        note(g, "Illustration")
    else: g.back("#33230f", t=t); g.hd("Part 5", CX, 330, 64, "#ffd98a", "serif", "c", ease(s / .5)); g.hd("From Sand to Chip", CX, 440, 120, WH, "serif", "c", ease((s - .3) / .6))


SCENES = {"open": open_, "title": title, "hand": hand, "wall": wall, "rules": rules, "mpc": mpc, "blocks": blocks, "words": words, "test": test, "acorn": acorn, "zero": zero, "sell": sell, "phone": phone, "split": split, "today": today, "close": close}
MOOD = {"open": [(0, "record"), (3, "suspense")], "title": "drive", "hand": [(0, "mystery"), (1, "record")], "wall": [(0, "doubt"), (3, "suspense")], "rules": "record", "mpc": "drive", "blocks": "record", "words": [(0, "record"), (5, "drive")], "test": [(0, "doubt"), (2, "suspense"), (6, "record")], "acorn": [(0, "mystery"), (1, "record"), (4, "dawn")], "zero": [(0, "drive"), (2, "suspense"), (5, "dawn")], "sell": "record", "phone": "drive", "split": "record", "today": [(0, "dawn"), (3, "doubt")], "close": [(0, "dawn"), (7, "suspense")]}
HUSH = []
D = lambda q, a=0: lambda d: d * q + a
EVENTS = [("open", 0, 0, "thud"), ("open", 1, .7, "paper"), ("open", 3, 1.1, "relay"), ("open", 3, 1.4, "ding"), ("open", 4, .6, "current"), ("open", 5, D(.6), "thud"), ("open", 6, D(.55), "boom"), ("title", 0, -.8, "boom"),
          ("hand", 0, 1.5, "whoosh"), ("hand", 2, .3, "paper"), ("hand", 3, .5, "snap"), ("hand", 3, 2.4, "snap"), ("hand", 4, .9, "whoosh"), ("hand", 5, .3, "tick"), ("wall", 0, D(.55), "rise"), ("wall", 1, .2, "tick"), ("wall", 1, 1.2, "tick"), ("wall", 1, 2.2, "tick"), ("wall", 2, .1, "typing"), ("wall", 2, D(.62), "thud"), ("wall", 3, D(.55), "down"), ("wall", 4, D(.55), "stamp"),
          ("rules", 0, 0, "thud"), ("rules", 1, .3, "thud"), ("rules", 1, .8, "thud"), ("rules", 1, 1.3, "thud"), ("rules", 3, .3, "whoosh"), ("rules", 4, D(.45), "ding"), ("rules", 5, .6, "whoosh"), ("rules", 6, .2, "paper"), ("mpc", 0, 0, "paper"), ("mpc", 1, .3, "typing"), ("mpc", 2, .2, "relays"), ("mpc", 3, .1, "typing"), ("mpc", 5, 1, "whoosh"),
          ("blocks", 0, 0, "thud"), ("blocks", 1, D(.6), "relay"), ("blocks", 2, 1, "ding"), ("blocks", 2, D(.5), "relays"), ("blocks", 3, D(.25), "whoosh"), ("blocks", 3, D(.6), "whoosh"), ("blocks", 4, .2, "sweep"), ("blocks", 5, D(.46), "ding"), ("words", 0, 0, "thud"), ("words", 1, .2, "relays"), ("words", 2, D(.6), "ding"), ("words", 3, D(.36), "typing"), ("words", 4, D(.6), "stamp"), ("words", 5, D(.4), "relays"), ("words", 6, D(.25), "boom"),
          ("test", 1, D(.6), "thud"), ("test", 2, 1, "typing"), ("test", 3, D(.55), "down"), ("test", 5, D(.5), "boom"), ("test", 6, .2, "relays"), ("acorn", 1, D(.66), "thud"), ("acorn", 2, .1, "sweep"), ("acorn", 3, D(.4), "whoosh"), ("acorn", 4, D(.6), "ding"), ("acorn", 5, D(.6), "whoosh"), ("acorn", 7, .5, "typing"),
          ("zero", 1, D(.65), "ding"), ("zero", 2, .1, "thud"), ("zero", 3, D(.5), "snap"), ("zero", 4, .6, "current"), ("zero", 5, D(.5), "rise"), ("zero", 6, D(.72), "boom"), ("sell", 0, 0, "thud"), ("sell", 1, D(.68), "stamp"), ("sell", 2, D(.68), "creak"), ("sell", 3, D(.25), "thud"), ("sell", 3, D(.72), "thud"), ("sell", 4, D(.33), "whoosh"), ("sell", 4, D(.62), "ding"),
          ("phone", 1, .1, "ding"), ("phone", 2, D(.3), "whoosh"), ("phone", 3, D(.1), "whoosh"), ("phone", 3, D(.7), "whoosh"), ("phone", 4, .2, "ding"), ("phone", 5, .9, "whoosh"), ("split", 0, 0, "thud"), ("split", 2, D(.72), "stamp"), ("split", 3, D(.72), "stamp"), ("split", 4, D(.4), "snap"), ("split", 6, .2, "current"),
          ("today", 1, D(.55), "boom"), ("today", 2, D(.7), "whoosh"), ("today", 3, D(.3), "rise"), ("today", 5, D(.62), "thud"), ("close", 0, 0, "paper"), ("close", 1, 0, "stamp"), ("close", 2, 0, "stamp"), ("close", 3, 0, "stamp"), ("close", 4, 0, "stamp"), ("close", 5, 0, "stamp"), ("close", 7, D(.5), "whoosh"), ("close", 8, 0, "boom")]


def thumb(g):
    cad(g, 0, "#123048"); g.glow(1420, 480, 640, E, .25); lay(g, 1490, 490, 1.85)
    g.over.append(("bar", 66, 118, 690, 96, GOLD, 1)); g.hd("SEMICONDUCTORS 4", 90, 130, 64, "#10141c", "sub", shadow=False)
    for k, (s, c) in enumerate((("WHO DRAWS", WH), ("1,000,000", "#ffd34d"), ("SWITCHES?", WH))): g.hd(s, 80, 290 + k * 200, 170, c, "sub")
