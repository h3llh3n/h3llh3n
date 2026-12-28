"""오존 편의 장면. 원자 색 약속: 산소 빨강, 염소 초록, 탄소 회색, 플루오린 하늘색. 분자 크기와 개수는 개략 그림이다."""
from ..px import *
from .comet_art import CX, FL, clue, cos, formula, lab, pi, sin
from .pioneer_art import check, earth, paper, photon, space, stamp, sun

ICE, SNOW, UV = "#a9d6e8", "#e6f2f8", "#a86bf0"
ATOM = {"O": (RED, "#ff9aa2"), "Cl": (GREEN, "#c9f5c4"), "C": ("#66718a", "#a9b4c8"), "F": (SKY, "#d2e8fb")}


def note(g, s="분자 크기와 개수는 개략 그림", c=GRAY):
    g.text(s, 8, 198, c, 9, edge=INK)


def atom(g, x, y, r, kind, name=False, face=0, t=0):
    c, l = ATOM[kind]
    g.oval(x, y, r, r, c, INK); g.oval(x - r * .35, y - r * .38, r * .28, r * .24, l)
    if face:
        for s in (-1, 1): g.rect(x + s * r * .36 - 2, y - r * .05, 4, 5 if t % 3 > .15 else 1, INK)
        g.line([(x - r * .55, y - r * .32), (x - r * .15, y - r * .14)], INK, 2); g.line([(x + r * .55, y - r * .32), (x + r * .15, y - r * .14)], INK, 2)
        g.line([(x - r * .3, y + r * .5), (x + r * .3, y + r * .5)], INK, 2)
    elif name:
        g.text(kind, x + 1, y - 6, INK, 11, 1, "c")


def o3(g, x, y, r=8, a=0.0, name=False, gone=False):
    """가운데 원자가 위로 꺾인 오존"""
    for s in (-1, 1):
        dx, dy = s * r * 1.35, r * .75
        if gone and s > 0: continue
        atom(g, x + dx * cos(a) - dy * sin(a), y + dx * sin(a) + dy * cos(a), r, "O", name)
    atom(g, x + r * .5 * sin(a), y - r * .5 * cos(a), r, "O", name)


def o2(g, x, y, r=8, a=0.0, name=False):
    for s in (-1, 1): atom(g, x + s * r * .8 * cos(a), y + s * r * .8 * sin(a), r, "O", name)


def clo(g, x, y, r=9, a=0.0, name=False):
    atom(g, x + r * 1.3 * cos(a), y + r * 1.3 * sin(a), r * .85, "O", name); atom(g, x, y, r, "Cl", name)


def cfc(g, x, y, r=10, a=0.0, name=False, cut=0):
    """CF2Cl2. cut 만큼 염소 하나가 떨어져 나간다."""
    for i, k in enumerate(("Cl", "F", "Cl", "F")):
        b = a - pi / 4 + i * pi / 2
        d = r * 2.1 + (cut if i == 0 else 0)
        if i or not cut: g.line([(x, y), (x + cos(b) * d, y + sin(b) * d)], CREAM, max(1, r // 4))
        if i or not cut: atom(g, x + cos(b) * d, y + sin(b) * d, r * (1.05 if k == "Cl" else .8), k, name)
    atom(g, x, y, r * .95, "C", name)
    if cut: atom(g, x + cos(a - pi / 4) * (r * 2.1 + cut), y + sin(a - pi / 4) * (r * 2.1 + cut), r * 1.05, "Cl", name)


def antarctica(g, x, y, k, c=SNOW):
    p = [(-10, -44), (14, -46), (36, -34), (50, -12), (52, 10), (40, 30), (18, 42), (-2, 40), (-14, 26), (-26, 22), (-40, 6), (-52, -14), (-62, -34), (-56, -38), (-44, -22), (-30, -28)]
    g.poly([(x + a * k + 2, y + b * k + 2) for a, b in p], "#4b7fa3"); g.poly([(x + a * k, y + b * k) for a, b in p], c)


def globe(g, t, x, y, r, hole=0.0, land=1.0):
    """남극에서 본 지구. hole(0~1) 만큼 오존이 옅은 곳이 넓어진다."""
    g.oval(x, y, r + 3, r + 3, "#2c4f86"); g.oval(x, y, r, r, "#2f7fb0")
    for a, d, p, q in ((-.9, .93, .16, .2), (2.5, .9, .2, .16), (.75, .92, .2, .18)):
        g.oval(x + cos(a) * r * d * .9, y + sin(a) * r * d * .9, p * r * .8, q * r * .8, "#5fa35a")
    antarctica(g, x, y, r / 105 * land)
    if hole > 0:
        a = np.asarray(g.im).copy(); yy, xx = np.mgrid[:H, :W]
        d = np.hypot((xx - x) / 1.05, yy - y) / (r * .62 * hole + 1) + .05 * np.sin(np.arctan2(yy - y, xx - x) * 3 + t)
        thr = np.tile(BAYER, (H // 4 + 1, W // 4))[:H, :W]
        m = (np.clip(1.25 - d, 0, .62) > thr) & (d < 1.15)
        a[m] = rgb("#6a35b8"); g.im.paste(Image.fromarray(a))
        g.oval(x, y, r * .65 * hole, r * .62 * hole, None, UV)


def base(g, t, night=False, sunny=False):
    """남극 기지"""
    if night: g.sky((0, "#050816"), (.6, "#12224a"), (.8, "#2b3f70"))
    else: g.sky((0, "#2c5a94"), (.5, "#7db4dd"), (.75, "#f6d9b0"))
    if night:
        for i in range(70): g.rect(i * 83 % W, i * 37 % 140, 1, 1, mix("#12224a", WHITE, .5 + .4 * sin(t * 3 + i)))
    if sunny: sun(g, 60, 146, 12, t)
    s = "#6f88b5" if night else SNOW
    g.rect(0, 158, W, 60, s)
    for i in range(12): g.rect((i * 71) % W, 166 + i * 4 % 42, 34, 1, mix(s, BLUE, .3))
    b = "#7a2a35" if night else "#d64550"
    for i in range(3):
        x = 282 + i * 56
        for d in (6, 38): g.rect(x + d, 146, 4, 18, INK)
        g.rect(x, 116, 50, 32, b); g.rect(x, 116, 50, 4, mix(b, WHITE, .4)); g.rect(x + 50, 126, 6, 14, STEEL)
        g.rect(x + 8, 126, 12, 9, AMBER if night else INK); g.rect(x + 28, 126, 12, 9, AMBER if night else INK)


def snowfall(g, t, n=70, v=60, c=WHITE):
    for i in range(n): g.rect((i * 97 - t * v * (1 + i % 3 * .4)) % W, (i * 53 + t * 40 * (1 + i % 4 * .3)) % FL, 1 + i % 2, 1 + i % 2, c)


def dobson(g, x, y, t, c="#8a6d4a", beam=True):
    """하늘의 오존을 재는 긴 상자 모양 기계"""
    g.line([(x - 26, y + 12), (x - 34, y + 44)], INK, 3); g.line([(x + 26, y + 12), (x + 34, y + 44)], INK, 3)
    g.rect(x - 52, y - 8, 104, 22, c, INK); g.rect(x - 52, y - 8, 104, 4, mix(c, WHITE, .4)); g.oval(x + 30, y + 4, 7, 7, CREAM, INK); g.rect(x - 32, y - 18, 10, 11, INK)
    if beam:
        for i in range(4):
            a = (t * 60 + i * 34) % 130
            g.rect(x - 28 - (130 - a) * .5, y - 18 - (130 - a), 2, 6, AMBER)


def plot(g, x, y, w, h, xs="", ys=""):
    g.rect(x, y, w, h, INK, "#4a5f92")
    for i in range(1, 5): g.rect(x + 1, y + h * i // 5, w - 2, 1, "#1b2747")
    g.text(ys, x, y - 14, GRAY, 9); g.text(xs, x + w, y + h + 4, GRAY, 9, 1, "r")


OLD = [300, 312, 296, 308, 290, 305, 298, 286, 292, 274, 262, 248, 232, 214, 200]


# ---------------------------------------------------------------- 1
def open_(g, t, L):
    if L.i == 0:
        base(g, t, sunny=True); snowfall(g, t)
        g.text("1980년대 초"[:int(t * 7)], CX, 38, CREAM, 14, 3, "c", INK)
        if t > 1.4: g.tag("남극 핼리 기지", 130, 100, AMBER, q=(t - 1.4) / .25)
    elif L.i == 1:
        base(g, t, sunny=True); dobson(g, 180, 130, t)
        person(g, 232, 122, t, k=1, coat="#d0532f")
        q = L.s(1)
        for i in range(9): o3(g, 40 + i * 48, 34 + sin(t * 2 + i) * 7 + i % 2 * 22, 5, sin(t + i) * .5) if q > .4 + i * .12 else None
        g.tag("오존", 60, 78, RED, WHITE, q=(q - 1.4) / .2)
    elif L.i <= 3:
        lab(g, t=t); plot(g, 60, 34, 360, 142, "해마다 봄", "하늘의 오존")
        q = L.q(2, 2.4) if L.i == 2 else 1
        n = max(1, int((9 if L.i == 2 else 15) * q))
        if L.i == 3: n = 9 + int(6 * L.q(3, 1.6))
        pts = [(78 + i * 23, 170 - (v - 150) * .75) for i, v in enumerate(OLD[:n])]
        if n > 1: g.line(pts, TEAL if n < 10 else RED, 2)
        for i, (x, y) in enumerate(pts): g.rect(x - 2, y - 2, 5, 5, AMBER if i < 9 else RED)
        if L.i == 2 and L.s(2) > 1.8: g.text("?", 340, 74 + abs(sin(t * 5)) * 4, RED, 14, 3, "c", INK)
        if L.i == 3:
            a = L.s(3) - 1.7
            if a > 0: g.arrow(436, 58, 436, 138, RED, 6); g.shake = max(0, .7 - a * 2)
            g.glitch = max(0, .4 - abs(L.s(3) - 1.6))
        note(g, "흐름을 보여 주는 그림")
    elif L.i == 4:
        lab(g, "#1b1622", "#241d2e", t)
        new = L.s(4) > L.d(4) * .45
        dobson(g, 130, 92, t, beam=False); g.text("오래된 기계", 130, 144, CREAM, 11, 1, "c")
        if new: dobson(g, 350, 92, t, "#4f8f9a", False); g.text("새 기계", 350, 144, CREAM, 11, 1, "c")
        a = L.s(4) - L.d(4) * .7
        for x in (130, 350): g.tag("줄었음", x, 48, RED, WHITE, q=(L.s(4) - .5 if x < 200 else a) / .2)
        if a > .3: stamp(g, "같은 결과", CX, 168, a - .3, AMBER, 1)
    elif L.i == 5:
        base(g, t, True); snowfall(g, t, 40)
        x = 80 + L.s(5) * 26
        g.oval(x, 112, 13, 15, INK); g.rrect(x - 19, 126, 38, 62, 10, INK); g.rect(x - 24, 102, 48, 4, INK); g.rect(x - 13, 90, 26, 13, INK)
        for i in range(int((x - 60) / 14)): g.rect(60 + i * 14, 190 + i % 2 * 5, 6, 3, "#4a5f92")
        g.text("?", x, 104, RED, 14, 1, "c")
        for i in range(8):
            if i * .4 > L.s(5): o3(g, 60 + i * 52, 46 + i % 2 * 18, 6)
            elif L.s(5) - i * .4 < .3: g.oval(60 + i * 52, 46 + i % 2 * 18, 6 + (L.s(5) - i * .4) * 40, 6 + (L.s(5) - i * .4) * 40, None, RED)
    else:
        kitchen(g, t); q = L.q(6, 2.2)
        g.light(90 + 246 * ease(q), 150 - 44 * ease(q) + sin(t * 2) * 5, 62, .14)
        if q >= 1: g.text("?", 336, 14, RED, 14, 2 + int(t * 4) % 2, "c", INK)


def fridge_(g, x, y, k=1.0, c="#dfe6e4", door=0):
    g.rect(x + 3, y + 3, 64 * k, 124 * k, INK); g.rect(x, y, 64 * k, 124 * k, c); g.rect(x, y, 64 * k, 4 * k, WHITE); g.rect(x + 56 * k, y, 8 * k, 124 * k, mix(c, INK, .2))
    g.rect(x, y + 38 * k, 64 * k, 2, mix(c, INK, .5)); g.rect(x + 6 * k, y + 20 * k, 4 * k, 12 * k, GRAY); g.rect(x + 6 * k, y + 48 * k, 4 * k, 20 * k, GRAY)
    for a in (4, 50): g.rect(x + a * k, y + 124 * k, 8 * k, 8 * k, INK)


def kitchen(g, t):
    g.rect(0, 0, W, H, "#c98f5a")
    for i in range(0, W, 24): g.rect(i, 0, 12, FL, "#c08550")
    g.rect(0, 176, W, 40, "#5c3b2e")
    for i in range(0, W, 40): g.rect(i, 176, 20, 18, "#6f4a39"); g.rect(i + 20, 194, 20, 18, "#6f4a39")
    g.rect(60, 34, 74, 58, SKY, CREAM); g.rect(96, 34, 2, 58, CREAM); g.rect(60, 62, 74, 2, CREAM)
    g.rect(20, 126, 190, 52, "#7a9a92"); g.rect(16, 120, 198, 8, CREAM)
    for i in range(3): g.rect(28 + i * 62, 136, 52, 36, "#8fb0a7", "#5f7d76"); g.oval(72 + i * 62, 154, 2, 2, INK)
    fridge_(g, 304, 46)


def title(g, t, L):
    g.rect(0, 0, W, H, INK)
    for i in range(26):
        x, y = (i * 83 + t * 12) % (W + 40) - 20, i * 47 % 262
        if not (30 < y < 215 and 80 < x < 400): o3(g, x, y, 5, t * .5 + i)
        g.rect((i * 59 + t * 5) % W, i * 31 % 262, 1, 1, BLUE)
    g.text("공대 사건 파일", CX, 46, TEAL, 14, 2, "c")
    g.rect(CX - 150 * ease(t / .5), 86, 300 * ease(t / .5), 2, AMBER)
    if t > .35: g.text("오존은 왜", CX, 104, CREAM, 14, 3, "c", "#5a1420")
    if t > .9: g.text("사라졌는가", CX, 156, AMBER, 14, 3, "c", "#5a1420")
    if t > 1.6: g.tag("003  화학 · 촉매 반응", CX, 220, RED, WHITE, q=(t - 1.6) / .25)
    g.glitch = max(0, .7 - t) + max(0, .35 - abs(t - 1.0)) * .9 + (.3 if int(t * 7) % 19 == 0 else 0)
    g.flash = max(0, .6 - t * 2)


# ---------------------------------------------------------------- 3
def shield(g, t, L):
    if L.i <= 1:
        lab(g, t=t)
        q = back(L.s(0) / .5)
        x = CX if L.i == 0 else CX - 110 * ease(L.q(1, .6))
        o3(g, x, 98, 26 * q, sin(t * 1.5) * .12, True)
        g.tag("오존  산소 원자 3개", x, 158, RED, WHITE, q=(t - 1) / .3)
        if L.i == 1:
            o2(g, CX + 110, 98, 26 * back((L.s(1) - .4) / .5), sin(t * 1.3) * .15, True)
            g.tag("산소  산소 원자 2개", CX + 110, 158, TEAL, q=(L.s(1) - .9) / .3)
    elif L.i == 2:
        g.sky((0, "#0a1030"), (.35, "#24468a"), (.75, "#7db4dd"), (1, "#d8ecf5"))
        q = L.q(2, 2.2)
        Y = lambda km: 200 - km * 3.5
        rng = np.random.default_rng(3)
        for i in range(int(90 * q)):
            km = 10 + abs(rng.normal(14, 9))
            if km < 50: o3(g, (rng.uniform(0, W) + t * 6) % W, Y(km), 3, i + t * .3)
        g.poly([(330, 212), (372, 171), (392, 184), (420, 212)], "#5b6b80"); g.poly([(362, 181), (372, 171), (383, 178)], WHITE)
        comet(g, 200 - t * 4, Y(10.5), .35, WHITE, win=False)
        for km in (0, 10, 30, 50): g.rect(0, Y(km), 8, 1, CREAM); g.text(f"{km} km", 12, Y(km) - 6, CREAM, 9, edge=INK)
        g.rect(452, Y(50), 3, Y(11) - Y(50), AMBER); g.tag("성층권", 418, Y(33), AMBER, q=(L.s(2) - 1.5) / .25)
    elif L.i == 3:
        lab(g, t=t)
        q = ease(L.q(3, 2.4))
        h = 128 * (1 - q) + 6 * q
        rng = np.random.default_rng(5)
        for i in range(60): o3(g, 50 + rng.uniform(0, 180), 172 - h * rng.uniform(0, 1), 3, i)
        g.rect(38, 176, 206, 8, "#5f9150"); g.rect(38, 166 - h, 206, 5, STEEL); g.arrow(141, 134 - h + 8 * sin(t * 6) + 10, 141, 162 - h, AMBER, 5) if h < 110 else None
        g.text(f"{'3 mm' if q >= 1 else '…'}", 350, 60, AMBER, 14, 4, "c", INK)
        g.rect(300, 140, 100, 22, "#d9b26a", INK)
        for i in range(21): g.rect(305 + i * 4.5, 140, 1, 10 if i % 10 == 0 else 5, INK)
        g.text("자의 눈금 세 칸쯤", 350, 168, CREAM, 11, 1, "c")
    else:
        space(g, t, 2)
        sun(g, 50, 40, 22, t); earth(g, 420, 230, 110, t)
        for i in range(12):
            a = pi + .12 + i * .115
            o3(g, 420 + cos(a) * 138, 230 + sin(a) * 138, 6, a + pi / 2)
        for i in range(6):
            u = (t * .55 + i / 6) % 1
            x, y = 84 + u * 250, 40 + i * 13 + u * (48 + i * 8)
            r = np.hypot(420 - x, 230 - y)
            if r > 152: photon(g, x, y, .3, UV, 20, t)
            elif r > 130: g.oval(x, y, 9, 9, None, WHITE); sparks(g, x, y, .15, 6, i, 60, (UV, WHITE))
        g.tag("자외선", 150, 20, UV, WHITE, q=L.s(4) / .25); g.tag("오존층", 230, 172, RED, WHITE, q=(L.s(4) - .8) / .25)


# ---------------------------------------------------------------- 4
def hole(g, t, L):
    if L.i == 0:
        lab(g, t=t)
        for i, (s, v, c, d) in enumerate((("예전", 1, TEAL, .2), ("1984년", 2 / 3, RED, 1.2))):
            x = 140 + i * 170; q = ease((L.s(0) - d) / .8)
            g.rect(x - 38, 40, 76, 132, INK, "#4a5f92")
            n = int(24 * v * q + .01)
            for k in range(n): o3(g, x - 24 + k % 4 * 16, 162 - k // 4 * 21, 5, .2 * sin(t * 2 + k))
            g.text(s, x, 180, c, 11, 1, "c")
        if L.s(0) > 2.2: g.dash(100, 40, 380, 40, CREAM); g.text("3분의 2", 410, 88, AMBER, 14, 2, "c", INK); g.shake = max(0, .6 - (L.s(0) - 2.2) * 2)
    elif L.i == 1:
        lab(g, "#1b1622", "#241d2e", t)
        y = 16 + 220 * (1 - back(L.s(1) / .5))
        paper(g, CX - 90, y, 180, 188); g.text("1985", CX, y + 12, RED, 14, 2, "c"); g.rect(CX - 74, y + 48, 148, 1, INK)
        g.text("남극 오존의 큰 손실", CX, y + 58, INK, 11, 1, "c")
        pts = [(CX - 64 + i * 9, y + 150 - (v - 180) * .45) for i, v in enumerate(OLD)]
        n = int(15 * L.q(1, 2.4)); g.rect(CX - 72, y + 156, 144, 1, INK)
        if n > 1: g.line(pts[:n], RED, 2)
        for i, c in enumerate(("#4a5a72", "#6d5a3c", "#3f6b5c")): person(g, 18 + i * 44, 150, t + i, coat=c, glasses=i != 1, hair=("#2b2118", "#8d8d8d", "#7a4a20")[i])
        g.text("논문 모습은 상상한 그림", 472, 198, GRAY, 9, 1, "r")
    elif L.i == 2:
        space(g, t, 2); globe(g, t, 330, 112, 88, .85 * ease(L.q(2, 3)))
        a = -2.5 + L.s(2) * .22; x, y = 330 + cos(a) * 148, 112 + sin(a) * 100
        g.poly([(x, y), (300, 90), (360, 140)], None, TEAL)
        g.rect(x - 7, y - 6, 14, 12, STEEL, INK)
        for s in (-1, 1): g.rect(x + (10 if s > 0 else -32), y - 5, 22, 10, BLUE, SKY)
        g.tag("위성의 기록", 90, 164, TEAL, q=L.s(2) / .25); note(g, "구멍 모양은 개략 그림")
    elif L.i == 3:
        space(g, t, 1); q = L.q(3, 2.2)
        globe(g, t, 168, 106, 98, ease(q))
        for i, (s, v, c) in enumerate((("남극 대륙", 14, SNOW), ("구멍", 20, UV))):
            y = 56 + i * 56; g.text(s, 296, y, CREAM); g.rect(296, y + 18, 160 * v / 20 * ease((L.s(3) - .5 - i * .8) / .8), 18, c)
            if L.s(3) > 1.2 + i * .9: g.text(f"약 {v}00만 km²", 300, y + 21, INK if not i else WHITE, 11)
        note(g, "1980년대 넓이, 모양은 개략 그림")
    else:
        space(g, t, 1); u = (L.s(4) % 2.4) / 2.4
        globe(g, t, CX, 106, 98, 1.05 * sin(u * pi))
        ms = ("8월", "9월", "10월", "11월", "12월"); g.tag(ms[min(4, int(u * 5))], 80, 40, AMBER, INK, 14, 1)
        g.text("남극의 봄" if .2 <= u < .8 else "겨울 끝" if u < .2 else "여름", 80, 74, CREAM, 11, 1, "c")
        g.shake = .15


# ---------------------------------------------------------------- 5
def skull(g, x, y, c=CREAM):
    g.oval(x, y, 9, 8, c); g.rect(x - 5, y + 5, 10, 6, c)
    for s in (-1, 1): g.rect(x + s * 4 - 2, y - 2, 4, 4, INK)
    for i in range(3): g.rect(x - 3 + i * 3, y + 7, 1, 4, INK)


def fridge(g, t, L):
    if L.i <= 2:
        kitchen(g, t)
        if L.i == 0:
            n = 1985 - int(55 * ease(L.q(0, 2)))
            g.rect(146, 8, 148, 40, INK, AMBER); g.text(f"{n}년", 220, 14, AMBER, 14, 2, "c")
            g.glitch = .35 * (1 - L.q(0, 2)); g.noise = .12 * (1 - L.q(0, 2))
        else:
            g.rect(312, 98, 42, 64, INK, RED if L.i == 2 else AMBER)
            for i in range(9): g.oval(333 + sin(t * 2 + i * 2.1) * 14, 130 + cos(t * 1.7 + i * 1.3) * 24, 4, 4, "#c7d95a")
            g.tag("암모니아", 333, 22, "#c7d95a", q=(L.s(1)) / .25 if L.i == 1 else 1)
        if L.i == 2:
            for i in range(26):
                a = (t * .5 + i / 26) % 1
                g.oval(306 - a * 190, 152 + sin(i * 7) * 34 * a - a * 30, 4 + a * 13, 4 + a * 9, mix("#c7d95a", "#8c9a3c", a))
            a = L.s(2); person(g, 60 - min(30, a * 16), 126, t, k=1); skull(g, 200, 70 + sin(t * 4) * 3); g.shake = .2
    elif L.i == 3:
        lab(g, "#12202a", "#1a2e3a", t)
        g.rect(0, 166, W, 48, "#5a4636"); g.rect(0, 164, W, 4, "#8a6d4a")
        person(g, 60, 88, t, k=2, coat="#dfe6ee")
        for i, (c, h) in enumerate(((SKY, 20), (AMBER, 30), (GREEN, 14))):
            x = 210 + i * 54; g.poly([(x - 6, 118), (x + 6, 118), (x + 6, 134), (x + 20, 164), (x - 20, 164), (x - 6, 134)], NAVY, CREAM); g.poly([(x - 18 + (h * .4), 164 - h), (x + 18 - h * .4, 164 - h), (x + 19, 163), (x - 19, 163)], c)
            for k in range(4): b = (t * .8 + k * .27 + i * .2) % 1; g.oval(x + sin(k * 5 + t) * 5, 160 - b * 60, 2 + k % 2, 2 + k % 2, None, c)
        a = back((L.s(3) - 1.4) / .4)
        if a > 0: cfc(g, 410, 90, 13 * a, t * .4); g.tag("새 기체", 410, 136, GREEN, q=(L.s(3) - 1.9) / .2)
    elif L.i == 4:
        g.rect(0, 0, W, H, "#1a1420"); g.rect(0, 170, W, 44, "#4a2f28")
        s, d = L.s(4), L.d(4)
        blow = s > d * .5; out = s > d * .72
        person(g, 90, 92, t, k=2, coat="#2b2f45")
        for i in range(18):
            a = (t * 1.1 + i / 18) % 1
            if not blow: g.oval(300 - a * 130, 140 + sin(i * 3) * 10 * (1 - a), 4, 3, mix("#1a1420", TEAL, .3 + .6 * a))
            elif s < d * .86: g.oval(172 + a * 170, 142 + sin(i * 5) * 12 * a, 3 + a * 5, 3 + a * 3, mix(TEAL, "#1a1420", a * .7))
        g.rect(352, 134, 14, 38, CREAM); g.rect(358, 126, 2, 8, INK); g.rect(344, 170, 30, 5, AMBER)
        if not out:
            f = 9 * (sin(t * 30) * .5 + .5) if blow else 0
            for r, c in ((26, "#33222a"), (18, "#4a2c24")): g.oval(359, 114, r, r, c)
            g.poly([(353, 126), (365, 126), (359 + 3 + f, 100)], ORANGE); g.poly([(356, 126), (363, 126), (359 + 1 + f * .6, 110)], AMBER)
        else:
            for i in range(10): a = (s - d * .72) * .8 + i * .05; g.oval(359 + sin(i + t * 3) * 6, 122 - a * 50 + i * 3, 3, 3, mix("#1a1420", GRAY, .6))
        g.tag("위험! 절대 따라 하지 마세요", CX, 14, RED, WHITE)
    else:
        lab(g, t=t)
        cfc(g, 120, 102, 20, t * .3)
        for i, s in enumerate(("독성이 매우 약하다", "불붙지 않는다")):
            a = L.s(5) - .2 - i * .9
            g.rect(236, 40 + i * 34, 16, 16, INK, GREEN); check(g, 237, 41 + i * 34, a / .3); g.text(s, 262, 42 + i * 34, CREAM)
        a = L.s(5) - 2.4
        if a > 0: g.text("프레온", 330, 118, AMBER, 14, 3, "c", INK); g.text("CFC, 염화플루오린화탄소", 330, 170, GRAY, 11, 1, "c"); g.shake = max(0, .5 - a * 2)


# ---------------------------------------------------------------- 6
def bond(g, t, L):
    lab(g, t=t)
    if L.i == 1:
        a = sin(t * .8) * .15; q = back(L.s(1) / .5)
        cfc(g, 170, 106, 26 * q, a, True)
        for i, (s, k) in enumerate((("탄소 C", "C"), ("염소 Cl", "Cl"), ("플루오린 F", "F"))):
            if L.s(1) > .6 + i * .7: atom(g, 330, 54 + i * 44, 12, k); g.text(s, 352, 48 + i * 44, CREAM)
    elif L.i == 2:
        q = ease(L.q(2, 1.6)); d = 150 - 92 * q
        for s, k in ((-1, "C"), (1, "Cl")):
            x = CX + s * d / 1.25; g.oval(x, 100, 56, 56, None, ATOM[k][0], 2); atom(g, x, 100, 22, k, True)
        if q >= 1:
            for s in (-1, 1):
                y = 100 + s * 9 + sin(t * 5 + s) * 3; g.oval(CX + cos(t * 4 + s * 1.5) * 4, y, 5, 5, AMBER, WHITE)
            g.tag("함께 쓰는 전자 두 개", CX, 172, AMBER, q=(L.s(2) - 1.7) / .25)
        else:
            for s in (-1, 1): x = CX + s * d / 1.25; g.oval(x - s * 56, 100, 5, 5, AMBER, WHITE)
        g.tag("공유 결합", CX, 16, CREAM, INK, 14, 1, (L.s(2) - L.d(2) * .7) / .2)
        note(g, "나머지 전자는 생략한 그림")
    elif L.i == 3:
        cfc(g, CX, 104, 20, t * .25)
        for i, (s, c) in enumerate((("물", SKY), ("산소", RED), ("세균", GREEN), ("비", TEAL))):
            a = (L.s(3) * .55 + i * .25) % 1; r = 230 - 200 * a if a < .5 else 130 + (a - .5) * 200
            b = (0, .75, pi - .75, pi)[i]
            x, y = CX + cos(b) * r, 104 + sin(b) * r * .62; g.oval(x, y, 15, 13, c, INK); g.text(s, x, y - 6, INK, 11, 1, "c")
        for r in (60, 64): g.oval(CX, 104, r, r * .95, None, mix(NAVY, CREAM, .5 + .4 * sin(t * 6)))
        g.tag("반응 없음", CX, 180, GRAY, q=(L.s(3) - 1) / .2)
    elif L.i == 4:
        for i, (s, x) in enumerate((("냉장고", 90), ("에어컨", 240), ("스프레이", 390))):
            q = back((L.s(4) - i * .7) / .35)
            if q <= 0: continue
            g.rect(x - 58, 48, 116, 126 * q, NAVY, (AMBER, TEAL, SKY)[i])
            if q < .8: continue
            if i == 0: fridge_(g, x - 24, 58, .75)
            elif i == 1:
                g.rect(x - 40, 60, 80, 34, CREAM, INK); [g.rect(x - 34, 80 + k * 4, 68, 1, GRAY) for k in range(3)]
                for k in range(5): g.line([(x - 30 + k * 15 + sin(t * 6 + j * .8) * 3, 98 + j * 5) for j in range(8)], ICE)
            else:
                g.rect(x - 14, 76, 28, 66, RED, INK); g.rect(x - 14, 94, 28, 14, CREAM); g.rect(x - 6, 64, 12, 12, STEEL)
                for k in range(12): a = (t * 1.5 + k / 12) % 1; g.rect(x - 10 - a * 44, 68 + sin(k * 5) * 16 * a, 2, 2, CREAM)
            g.text(s, x, 180, CREAM, 11, 1, "c")
    elif L.i == 5:
        g.sky((0, "#10203f"), (1, "#3f6a96"))
        n = int(8 + 70 * L.q(5, L.d(5)))
        for i in range(n): cfc(g, (i * 97 + t * 9) % (W + 20) - 10, 14 + i * 61 % 186, 4, i + t * .3)
        g.text("그대로 남는다", CX, 86, AMBER, 14, 2, "c", INK) if L.s(5) > 2.2 else None
    clue(g, L, 0, 1, "화학 결합")


# ---------------------------------------------------------------- 7
def ship(g, x, y):
    g.poly([(x - 60, y), (x + 66, y), (x + 50, y + 22), (x - 48, y + 22)], "#8c2f39"); g.rect(x - 60, y, 126, 3, CREAM)
    g.rect(x - 36, y - 22, 50, 22, CREAM); g.rect(x - 28, y - 36, 26, 14, CREAM); [g.rect(x - 30 + i * 11, y - 16, 6, 6, NAVY) for i in range(4)]
    g.rect(x + 2, y - 40, 9, 18, AMBER); g.line([(x + 34, y), (x + 34, y - 44)], INK, 2)


def drift(g, t, L):
    from .comet_art import sea
    if L.i <= 2:
        rain = L.i == 2
        g.sky((0, "#24365e" if rain else "#2c5a94"), (.65, "#7a8aa5" if rain else "#cfe4f2"))
        clouds(g, t, 34, "#5f7ba3" if rain else WHITE, 9, 2, 6)
        n = 0 if L.i == 0 else int(26 * (L.q(1, 1.6) if L.i == 1 else 1))
        for i in range(n): cfc(g, (i * 71 + t * 12) % (W + 20) - 10, 18 + i * 47 % 122, 5, i + t * .4)
        if rain:
            for i in range(110): x, y = (i * 37 - t * 60) % W, (i * 71 + t * 300) % 146; g.line([(x, y), (x - 2, y + 7)], SKY)
        sea(g, t, 150, "#1f4e79")
        x = 90 + (L.t - L.at[0]) * 16; y = 146 + sin(t * 2) * 2
        ship(g, x, y)
        if L.i == 0:
            g.tag("1970년대 초", 80, 14, AMBER, q=t / .3)
            for k in range(5): a = (t * .9 + k / 5) % 1; g.oval(x + 34 + (1 - a) * 60, y - 46 - (1 - a) * 14, 2, 2, WHITE)
        elif L.i == 1: g.tag("공기 속 프레온: 있음", CX, 176, GREEN, q=(L.s(1) - 1) / .25)
        else: g.tag(f"{1 + int(59 * L.q(2, 3))}년째", 400, 176, AMBER)
        note(g)
    elif L.i == 3:
        lab(g, "#1b1622", "#241d2e", t)
        for i, (x, s, c) in enumerate(((60, "롤런드", "#4a5a72"), (330, "몰리나", "#6b4a3c"))):
            person(g, x, 74, t + i, k=2, coat=c, hair=("#8d8d8d", "#1d1714")[i], glasses=i == 1, look=1 - 2 * i if i else 1); g.tag(s, x + 40, 168, CREAM)
        cfc(g, CX, 128 + sin(t * 2) * 4, 13, t * .5)
        g.text("?", CX, 26 + abs(sin(t * 4)) * 5, AMBER, 14, 3, "c", INK)
        g.text("얼굴은 실제 모습이 아닌 그림", 472, 198, GRAY, 9, 1, "r")
    else:
        q = L.q(4, L.d(4))
        g.sky((0, "#0a1030"), (.4, "#24468a"), (.8, "#7db4dd"), (1, "#d8ecf5"))
        for i in range(16): o3(g, (i * 61 + t * 5) % W, 26 + i * 17 % 44, 4, i + t * .3)
        g.dash(0, 104, W, 104, CREAM); g.text("성층권", 470, 88, CREAM, 11, 1, "r", INK); g.text("대류권", 470, 112, CREAM, 11, 1, "r", INK)
        for i in range(12):
            u = max(0, min(1, q * 1.5 - i * .04)); cfc(g, 60 + i * 32 + sin(u * 9 + i) * 24, 190 - 150 * u + i % 3 * 8, 6, t + i)
        for i in range(3): g.arrow(140 + i * 100, 178, 140 + i * 100, 150 - 6 * sin(t * 5), AMBER, 3)
        note(g)


# ---------------------------------------------------------------- 8
def uv(g, t, L):
    if L.i <= 2: space(g, t, 2, c="#0c0a1c")
    if L.i == 1:
        sun(g, 20, 104, 44, t)
        for i in range(12):
            a = (t * 90 + i * 34) % 400; x, y = 76 + a, 44 + i * 41 % 120
            g.oval(x, y, 5, 5, AMBER, WHITE); photon(g, x - 26, y, 0, ORANGE, 20, t, 1, 2)
        g.tag("광자: 빛 알갱이", 330, 176, AMBER, q=(L.s(1) - 1.6) / .25)
    elif L.i == 2:
        for i, (s, c, w, e) in enumerate((("적외선", RED, .10, .2), ("보이는 빛", GREEN, .22, .45), ("자외선", UV, .5, 1))):
            y = 76 + i * 46
            if L.s(2) < i * .6: continue
            g.text(s, 20, y - 5, CREAM); g.line([(100 + k, y + sin(k * w - t * 9) * 12) for k in range(0, 190, 1)], c, 2)
            g.rect(316, y - 9, 140, 18, INK, "#3d4f7c"); g.rect(317, y - 8, 138 * e * ease((L.s(2) - i * .6) / .8), 16, c)
        g.text("파장", 194, 44, GRAY, 9, 1, "c"); g.text("광자 하나의 에너지", 386, 44, GRAY, 9, 1, "c")
        note(g, "막대 길이는 어림 그림")
    elif L.i == 3:
        g.sky((0, "#0a1030"), (.45, "#24468a"), (.8, "#7db4dd"), (1, "#d8ecf5"))
        for i in range(34): o3(g, (i * 43 + t * 4) % W, 84 + i * 29 % 40, 4, i + t * .3)
        for i in range(14):
            x = 16 + i * 34; a = (t * 90 + i * 37) % 130
            photon(g, x, a - 20, pi / 2, UV, 18, t, 2, 3) if a < 108 else g.oval(x, 104, (a - 104) * .5, (a - 104) * .4, None, WHITE)
        g.rect(0, 196, W, 20, "#5f9150"); g.tag("강한 자외선", 240, 20, UV, WHITE); g.tag("여기서 막힌다", 380, 136, RED, WHITE, q=(L.s(3) - 1.2) / .2)
    elif L.i >= 4:
        g.rect(0, 0, W, H, "#0c0a1c"); lab(g, "#120d26", "#1c1538", t)
        s = L.s(4); hit = 1.7
        x, y = 210, 124
        if s < hit:
            cfc(g, x, y, 24, 0, True)
            q = s / hit; photon(g, 440 - 172 * q, 6 + 74 * q, pi - .41, UV, 30, t, 3, 5)
        else:
            a = s - hit
            g.shake, g.flash, g.flash_color = max(0, 1 - a * 1.5), max(0, .8 - a * 2), "#d9b8ff"
            c = min(74, a * 90) if L.i == 4 else 74
            cfc(g, x, y, 24, 0, L.i == 4, c)
            sparks(g, x + 38, y - 38, a, 26, 3, 100, (UV, WHITE, AMBER))
            if L.i == 5:
                e = 24 * 2.1 + c; atom(g, x + e * .707, y - e * .707, 25 + 2 * sin(t * 6), "Cl", face=1, t=t)
                g.tag("염소 원자, 탈출", 380, 100, GREEN, INK, 14, 1, (L.s(5) - .5) / .2)
                for r in (32, 38): g.oval(x + e * .707, y - e * .707, r + sin(t * 8) * 2, r + sin(t * 8) * 2, None, GREEN)
            else: g.tag("결합이 끊어졌다", 370, 164, UV, WHITE, q=(a - .4) / .2)
    clue(g, L, 0, 2, "광분해", TEAL)


# ---------------------------------------------------------------- 9
def catalyst(g, t, L):
    lab(g, "#0f1f22", "#17302f", t)
    if L.i in (1, 2):
        s = L.s(1); q = ease((s - .4) / 1.2)
        x = 90 + 118 * q if L.i == 1 else 208 - 60 * ease(L.q(2, .9))
        took = s > 2.0
        ox = 300 + (40 * ease(L.q(2, .9)) if L.i == 2 else 0)
        if not took: o3(g, ox, 104, 24, 0, True); atom(g, x, 112, 26, "Cl", face=1, t=t)
        else:
            g.shake = max(g.shake, .6 - (s - 2.0) * 2); g.flash = max(0, .4 - (s - 2) * 2)
            o2(g, ox + 14, 104, 24, .5, True); atom(g, x + 34, 112, 20, "O", True); atom(g, x, 112, 26, "Cl", face=1, t=t)
        if L.i == 2:
            g.tag("일산화염소 ClO", x + 14, 160, GREEN, q=(L.s(2) - L.d(2) * .55) / .2); g.tag("평범한 산소", ox + 14, 160, RED, WHITE, q=(L.s(2) - .5) / .2)
        elif not took: g.tag("오존", ox, 160, RED, WHITE); g.tag("염소", x, 160, GREEN)
    elif L.i == 3:
        s = L.s(3); q = ease((s - 1.2) / 1.2)
        if q <= 0: clo(g, 180, 104, 26, 0, True); atom(g, 320 - 40 * min(1, max(0, s)), 104, 21, "O", True)
        else:
            atom(g, 180 - 40 * q, 104, 26, "Cl", face=1, t=t); o2(g, 262 + 60 * q, 104, 22, 0, True); g.flash = max(0, .4 - (s - 1.2) * 2)
            g.tag("다시 염소", 140, 154, GREEN, q=(q - .7) * 5); g.tag("산소", 322, 154, RED, WHITE, q=(q - .7) * 5)
        g.text("다른 산소 원자를 만나면", CX, 30, CREAM, 11, 1, "c") if s < 1.8 else None
    elif L.i == 4:
        cx, cy, r = 176, 116, 62; a = L.s(4) * 1.9
        g.oval(cx, cy, r, r, None, "#2f5a56", 8)
        for k in range(2): b = a + k * pi; g.poly([(cx + cos(b + .28) * r, cy + sin(b + .28) * r), (cx + cos(b) * (r - 9), cy + sin(b) * (r - 9)), (cx + cos(b) * (r + 9), cy + sin(b) * (r + 9))], AMBER)
        b = (a / 2) % 1
        atom(g, cx, cy, 24, "Cl", face=1, t=t)
        if int(a) % 2: atom(g, cx + 31, cy, 15, "O")
        for k in range(3):
            u = (a / 2 + k / 3) % 1
            o3(g, cx - 160 + u * 90, cy - 40 + u * 24, 6, t); o2(g, cx + 66 + u * 60, cy + 34 + u * 30, 6, t)
        g.text("오존", 34, 104, CREAM, 11, 1, "c", INK); g.text("산소", 276, 186, CREAM, 11, 1, "c", INK)
        g.text("촉매", 382, 60, AMBER, 14, 3, "c", INK) if L.s(4) > L.d(4) * .7 else None
        for i, z in enumerate(("자신은 그대로", "반응은 되풀이")): g.tag(z, 382, 112 + i * 30, (GREEN, TEAL)[i], q=(L.s(4) - .6 - i * 1.4) / .25)
    elif L.i == 5:
        q = L.q(5, 2.8); n = int(10 ** (5 * q))
        for i in range(108):
            x, y = 24 + i % 18 * 25.5, 24 + i // 18 * 30
            if x < 145 and y < 50: continue
            if (i * 47 % 108) / 108 > q: o3(g, x, y, 6, .2 * sin(t * 3 + i))
            elif (i * 47 % 108) / 108 > q - .06: g.oval(x, y, 11, 11, None, WHITE)
        g.rect(CX - 118, 62, 236, 88, INK, GREEN)
        atom(g, CX - 86, 104, 17, "Cl", face=1, t=t)
        g.text(f"{n:,}" if q < 1 else "약 10만 개", CX + 24, 78, AMBER, 14, 2, "c", INK); g.text("없앤 오존", CX + 24, 122, CREAM, 11, 1, "c")
        if q >= 1: g.shake = max(0, .8 - (L.s(5) - 2.8) * 2)
    clue(g, L, 0, 3, "촉매", GREEN)


# ---------------------------------------------------------------- 10
def doubt(g, t, L):
    lab(g, "#1b1622", "#241d2e", t)
    if L.i == 0:
        y = 16 + 220 * (1 - back(L.s(0) / .5))
        paper(g, CX - 90, y, 180, 188); g.text("1974", CX, y + 12, RED, 14, 2, "c"); g.rect(CX - 74, y + 48, 148, 1, INK)
        g.text("염소가 오존을", CX, y + 58, INK, 11, 1, "c"); g.text("없앨 수 있다", CX, y + 74, INK, 11, 1, "c")
        if L.s(0) > .5: cfc(g, CX - 40, y + 134, 9, t * .4); g.arrow(CX - 8, y + 134, CX + 14, y + 134, INK, 3); atom(g, CX + 40, y + 134, 14, "Cl", face=1, t=t)
        g.text("논문 모습은 상상한 그림", 472, 198, GRAY, 9, 1, "r")
    elif L.i <= 2:
        plot(g, 60, 34, 360, 142, "시간", "오존의 양")
        q = L.q(1, 2)
        g.line([(70, 56), (70 + 340 * q, 56 + 16 * q)], SKY, 3); g.text("예상", 412, 80, SKY, 11, 1, "r", INK)
        if L.i == 2:
            q = L.q(2, 2.2); xs = np.linspace(0, max(.02, q), 160)
            g.line([(70 + 340 * u, 56 + 16 * u + (22 + 62 * u) * max(0, sin(u * 5 * 2 * pi)) ** 3) for u in xs], RED, 2)
            g.text("남극", 412, 154, RED, 11, 1, "r", INK); g.shake = .2 * (q < 1)
        note(g, "모양을 보여 주는 그림")
    elif L.i == 3:
        space(g, t, 1); g.oval(CX, 108, 92, 92, "#2f7fb0", SKY)
        for a, b, p, r in ((-34, -40, 34, 22), (28, -52, 40, 18), (40, -14, 18, 24), (-26, 18, 16, 28)): g.oval(CX + a, 108 + b, p, r, "#5fa35a")
        g.poly([(CX - 48, 186), (CX + 48, 186), (CX + 28, 196), (CX - 28, 196)], SNOW); g.dash(CX - 92, 108, CX + 92, 108, CREAM)
        for i in range(10): u = (t * .6 + i / 10) % 1; g.oval(CX - 60 + i * 13, 52 - u * 26 + abs(i - 5) * 3, 2 + u * 4, 2 + u * 3, mix(GREEN, "#2f7fb0", u))
        g.tag("대부분 여기서 썼는데", 90, 40, GREEN, q=(L.s(3) - .3) / .2)
        if L.s(3) > 1.8: g.oval(CX, 190, 46 + int(t * 5) % 2 * 3, 13, None, RED, 2); g.tag("왜 여기?", 372, 176, RED, WHITE, 14, 1, (L.s(3) - 1.8) / .2)
    elif L.i == 4:
        for i, (s, c, r) in enumerate((("여름", GREEN, 0), ("가을", ORANGE, 0), ("겨울", SKY, 0), ("봄", RED, 1))):
            x = 84 + i * 104; k = 6 * abs(sin(t * 6)) if r else 0
            g.rect(x - 44, 50 - k, 88, 104, NAVY if not r else "#5a1420", c); g.text(s, x, 76 - k, c, 14, 2, "c"); g.text("구멍" if r else "없음", x, 124 - k, CREAM, 11, 1, "c")
    else:
        a = L.s(5)
        for i in range(3):
            y = 52 + i * 44; g.rect(CX - 150, y, 300, 32, NAVY, "#4a5f92")
            if i == 0: atom(g, CX - 100, y + 16, 9, "Cl"); g.text("+", CX - 74, y + 10, CREAM); o3(g, CX - 48, y + 16, 7); g.arrow(CX - 16, y + 16, CX + 14, y + 16, AMBER, 3); clo(g, CX + 44, y + 16, 8); g.text("+", CX + 72, y + 10, CREAM); o2(g, CX + 100, y + 16, 7)
            elif i == 1: clo(g, CX - 100, y + 16, 8); g.text("+", CX - 70, y + 10, CREAM); atom(g, CX - 48, y + 16, 7, "O"); g.arrow(CX - 16, y + 16, CX + 14, y + 16, AMBER, 3); atom(g, CX + 44, y + 16, 9, "Cl"); g.text("+", CX + 72, y + 10, CREAM); o2(g, CX + 100, y + 16, 7)
            elif a < 1.2: g.text("?", CX, y + 2, RED if int(t * 4) % 2 else CREAM, 14, 2, "c")
        if a > 1.2: stamp(g, "설명 불가", CX, 141, a - 1.2, RED, 2)


# ---------------------------------------------------------------- 11
def grain(g, x, y, r, t):
    n = [r * (1 + .07 * sin(k * 2.3)) for k in range(14)]
    p = [(x + cos(k * pi / 7) * m, y + sin(k * pi / 7) * m) for k, m in enumerate(n)]
    g.poly(p, ICE, WHITE); g.poly([(x + (a - x) * .7 - r * .08, y + (b - y) * .7 - r * .08) for a, b in p], "#c8e8f4")


def psc(g, t, y=60, a=1.0):
    for i in range(7):
        pts = [(x, y + i * 7 + sin(x * .013 + i * .5 + t * .4) * 12) for x in range(0, W + 1, 12)]
        g.line(pts, mix("#12224a", ("#f0a6ca", "#f6d6a8", "#b8f0d0", "#a6d8f0", "#cdb4f0")[i % 5], a * .8), 5)


def cloud(g, t, L):
    if L.i == 0: lab(g, "#12203a", "#1a2c4e", t)
    elif L.i == 1:
        base(g, t, True); q = L.q(1, 3)
        x = 40 + 400 * q; g.oval(x, 166 + 8 * sin(q * pi), 9, 9, "#5a3420"); g.rect(0, 158, W, 54, "#6f88b5"); snowfall(g, t, 40)
        g.tag(("5월", "6월", "7월", "8월")[min(3, int(q * 4))], 380, 40, INK, CREAM, 14, 1); g.text("해가 뜨지 않는 겨울", 380, 72, CREAM, 11, 1, "c", INK)
    elif L.i == 2:
        space(g, t, 1); globe(g, t, CX, 106, 98)
        for i in range(90):
            a = i * .7 + t * (2.2 + i % 3 * .3); r = 70 + i % 9 * 3
            g.line([(CX + cos(a - k * .06) * r, 106 + sin(a - k * .06) * r * .97) for k in range(4)], mix("#2f7fb0", WHITE, .4 + i % 5 * .12))
        g.tag("소용돌이", 74, 70, SKY, q=(L.s(2) - .6) / .2); g.tag("갇힌 찬 공기", 404, 166, ICE, q=(L.s(2) - 1.6) / .2)
        g.arrow(352, 160, 290, 128, ICE, 3) if L.s(2) > 1.8 else None
    elif L.i == 3:
        base(g, t, True); q = L.q(3, 2.2)
        if q > .6: psc(g, t, 34, (q - .6) * 2.5)
        v = -40 - 45 * ease(q)
        g.rrect(424, 24, 16, 118, 8, CREAM, INK); g.oval(432, 148, 13, 13, SKY, INK); h = 104 * (v + 90) / 60; g.rect(428, 142 - h, 8, h, SKY)
        g.rect(418, 142 - 104 * 12 / 60, 28, 2, RED); g.text(f"{v:.0f}°C" if v > -78 else "-78°C 아래", 410, 99, CREAM if v > -78 else RED, 14, 1, "r", INK)
        g.tag("성층권 구름", 100, 108, "#f0a6ca", q=(L.s(3) - 2) / .25); g.text("약 20 km 높이", 100, 130, CREAM, 9, 1, "c", INK) if L.s(3) > 2.2 else None
    elif L.i == 4:
        lab(g, "#12203a", "#1a2c4e", t)
        for i, (s, x) in enumerate((("염화수소", 140), ("질산염소", 340))):
            g.oval(x, 102, 54, 48, None, GRAY, 2); y = 102 + sin(t * 2 + i) * 3
            if i == 0: atom(g, x + 26, y, 11, "F"); g.oval(x + 26, y, 11, 11, WHITE, INK); g.text("H", x + 27, y - 6, INK, 11, 1, "c"); atom(g, x - 4, y, 24, "Cl")
            else:
                atom(g, x + 6, y + 4, 12, "O"); g.oval(x + 26, y, 12, 12, "#5a78d8", INK); g.text("N", x + 27, y - 6, WHITE, 11, 1, "c"); atom(g, x + 38, y - 16, 10, "O"); atom(g, x + 38, y + 17, 10, "O"); atom(g, x - 20, y, 22, "Cl")
            cx = x - 4 if i == 0 else x - 20
            for d in (-7, 7): g.line([(cx + d - 4, y - 2), (cx + d + 3, y - 2)], INK, 2)
            g.text("z", cx + 14, y - 34 - (t * 8) % 8, CREAM, 11); g.tag(s, x, 158, GRAY, q=(L.s(4) - .8 - i * .5) / .2)
        g.text("오존을 해치지 않는 상태", CX, 24, CREAM, 11, 1, "c")
    elif L.i == 5:
        lab(g, "#12203a", "#1a2c4e", t)
        grain(g, 150, 190, 130, t); s = L.s(5)
        for i in range(7):
            u = (s * .42 + i / 7) % 1; a = -1.65 + i * .17
            x, y = 150 + cos(a) * 128, 190 + sin(a) * 128
            if u < .45: d = 90 * (1 - u / .45); atom(g, x + cos(a) * d - 5, y + sin(a) * d, 7, "Cl"); g.oval(x + cos(a) * d + 6, y + sin(a) * d, 4, 4, WHITE if i % 2 else "#5a78d8", INK)
            else:
                v = (u - .45) / .55; X, Y = x + (300 - x + i * 14) * v, y + (40 + i * 16 - y) * v
                atom(g, X, Y, 7, "Cl"); atom(g, X + 10, Y + 3, 7, "Cl")
        n = min(24, int(s * 5))
        for i in range(n): x, y = 330 + i % 6 * 22, 150 - i // 6 * 26; atom(g, x, y, 6, "Cl"); atom(g, x + 9, y + 2, 6, "Cl")
        g.tag("구름 알갱이", 150, 176, CREAM); g.tag("쌓이는 염소 분자", 386, 174, GREEN, q=(s - 1.4) / .2)
    elif L.i == 6:
        q = L.q(6, 2.4); s = L.s(6)
        g.sky((0, mix("#050816", "#2c5a94", q)), (.55, mix("#12224a", "#7db4dd", q)), (.8, mix("#2b3f70", "#f6c98a", q)))
        sun(g, 90, 214 - 66 * ease(q), 24, t); g.rect(0, 168, W, 50, mix("#6f88b5", SNOW, q))
        for i in range(18):
            x, y = 160 + i % 6 * 54 + i // 6 * 14, 34 + i // 6 * 42 + i % 2 * 14; wake = s > 1.3 + i * .03
            if wake: k = 6 * sin(t * 9 + i); atom(g, x - 13 + k, y, 11, "Cl", face=1, t=t); atom(g, x + 15 - k, y + 5, 11, "Cl", face=1, t=t)
            else: atom(g, x, y, 7, "Cl"); atom(g, x + 10, y + 2, 7, "Cl")
        for i in range(8): photon(g, 120 + (t * 130 + i * 44) % 340, 150 - (t * 60 + i * 21) % 130, -.4, AMBER, 18, t, 1, 2) if s > .8 else None
        g.tag("봄", 400, 176, RED, WHITE, 14, 1, s / .2); g.shake = .5 * (1.3 < s < 2.2)
    clue(g, L, 0, 4, "표면 반응", ICE)


# ---------------------------------------------------------------- 12
def expedition(g, t, L):
    if L.i == 0:
        g.sky((0, "#0c1733"), (.7, "#4f6d97")); snowfall(g, t, 90, 160)
        g.rect(0, 170, W, 48, "#8fa9c9"); x = CX + 30 - L.s(0) * 8
        g.poly([(x - 90, 92), (x - 70, 78), (x + 70, 78), (x + 112, 60), (x + 122, 60), (x + 104, 98), (x - 66, 106)], STEEL, INK); g.poly([(x - 14, 78), (x + 34, 78), (x + 52, 70), (x - 2, 70)], GRAY)
        for i in range(2): g.oval(x - 30 + i * 34, 92, 13, 6, GRAY, INK); g.line([(x - 44 + i * 34, 92 - 15 * sin(t * 40)), (x - 44 + i * 34, 92 + 15 * sin(t * 40))], CREAM, 2)
        for i in range(5): g.rect(x - 60 + i * 28, 80, 5, 4, AMBER)
        g.tag("1986년 8월", 84, 24, AMBER, INK, 14, 1, L.s(0) / .3)
    elif L.i == 1:
        base(g, t, True); snowfall(g, t, 60, 120)
        g.oval(110, 46, 15, 15, CREAM); g.oval(105, 42, 4, 4, "#cfc6ad")
        dobson(g, 180, 134, t, "#4f8f9a", False); person(g, 226, 122, t, coat="#d0532f", hair="#5a3420", glasses=False)
        for k in range(6): u = (t * .8 + k / 6) % 1; g.rect(116 + 34 * u, 60 + 56 * u, 3, 3, CREAM)
        g.tag("달빛과 햇빛을 분석", 372, 40, INK, CREAM, q=(L.s(1) - 1) / .25)
    elif L.i == 2:
        lab(g, t=t); q = L.q(2, 1.6)
        for i in range(340):
            c = HEAT_BAND[min(6, i * 7 // 340)]; g.rect(70 + i, 40, 1, 44, c)
        for x, w in ((112, 5), (138, 3), (164, 6), (196, 4)): g.rect(x, 40, w, 44 * q, INK)
        for i, (s, v, c) in enumerate((("예상", .12, SKY), ("관측", 1, GREEN))): g.text(s, 70, 112 + i * 36, CREAM); g.rect(110, 110 + i * 36, 290 * v * ease((L.s(2) - .8) / 1), 18, c)
        g.text("빛에 남은 흔적으로 물질을 알아낸다", CX, 18, GRAY, 9, 1, "c"); note(g, "모양을 보여 주는 그림")
    else:
        lab(g, "#1b1622", "#241d2e", t); a = L.s(3)
        g.text("범인 후보", CX, 16, AMBER, 14, 1, "c")
        g.rect(CX - 60, 44, 120, 124, CREAM, INK); g.rect(CX - 52, 52, 104, 84, NAVY); atom(g, CX, 94, 28, "Cl", face=1, t=t); g.text("염소", CX, 146, INK, 11, 1, "c")
        for i, (s, c) in enumerate((("수법: 촉매", GREEN), ("장소: 구름", ICE), ("현장: ?", RED))): g.tag(s, (92, 388, 388)[i], (100, 74, 126)[i], c, WHITE if i == 2 else INK, q=(a - .2 - i * .6) / .2)
        g.light(CX, 100, 240 + sin(t * 3) * 6, .35)


HEAT_BAND = ["#7a4ad0", "#3f5fd8", "#2f9fd0", "#4fbf6a", "#d8d04a", "#e8923a", "#d8443a"]


# ---------------------------------------------------------------- 13
def er2(g, x, y, k=1.0, c=STEEL):
    """오른쪽으로 나는 날개 긴 관측기"""
    p = lambda a, b: (x + a * k, y + b * k)
    g.poly([p(-46, -3), p(-60, -24), p(-50, -24), p(-32, -4)], mix(c, INK, .25))
    g.poly([p(-54, 0), p(-40, -5), p(20, -7), p(44, -3), p(56, 2), p(40, 6), p(-40, 5)], c); g.poly([p(18, -7), p(26, -12), p(36, -9), p(42, -4)], NAVY)
    g.poly([p(-8, 1), p(12, 1), p(-24, 26), p(-32, 26)], mix(c, INK, .3)); g.poly([p(-4, -5), p(10, -5), p(-10, -20), p(-16, -20)], mix(c, WHITE, .3)); g.oval(*p(-14, 13), 8 * k, 3 * k, GRAY, INK)


def lines(g, L, q, both=True):
    plot(g, 50, 30, 380, 140, "남극 쪽으로", "")
    f = lambda u: 1 / (1 + np.exp(-(u - .62) * 26))
    wob = lambda u: .03 * np.sin(u * 47) + .025 * np.sin(u * 83)
    xs = np.linspace(0, max(.02, q), 150)
    ox = [(56 + 368 * u, 50 + 92 * (f(u) + wob(u)) * 1.0) for u in xs]; cl = [(56 + 368 * u, 156 - 104 * (f(u) + wob(u))) for u in xs]
    return cl, ox


def flight(g, t, L):
    if L.i == 0:
        g.sky((0, "#24365e"), (.5, "#8a6f8f"), (.8, "#f0b37a")); g.poly([(0, 172), (60, 128), (110, 160), (180, 112), (250, 162), (330, 124), (400, 164), (W, 132), (W, 180), (0, 180)], "#3b4a66")
        g.rect(0, 172, W, 44, "#2a2c38"); [g.rect((i * 60 - t * 160) % (W + 60) - 30, 192, 30, 3, CREAM) for i in range(9)]
        s = L.s(0); q = s / L.d(0); er2(g, 60 + q * 320, 156 - 100 * max(0, q - .3) ** 1.6 / .7 ** 1.6, 1.1)
        g.tag("1987년 9월 16일", 100, 20, AMBER, q=s / .3)
    elif L.i == 1:
        g.sky((0, "#050816"), (.6, "#1f3f80"), (1, "#8fc0e0")); q = L.q(1, L.d(1))
        clouds(g, -t * 4, 196, WHITE, -40, 3, 7); comet(g, 380 - t * 6 + 60, 158, .4, WHITE, win=False)
        for i in range(24):
            x = (i * 53 - t * 40) % (W + 300)
            if x < 330 - q * 160: o3(g, x, 40 + i * 31 % 80, 5, i + t)
        x0 = 340 - q * 170; g.dash(x0, 0, x0, FL, UV, shift=t * 20); g.tag("구멍", min(430, x0 + 50), 130, UV, WHITE)
        er2(g, 90 + 110 * q, 78 + sin(t * 2) * 3, 1.2); g.tag("약 18 km", 70, 134, INK, CREAM); g.text("여객기", 420, 172, CREAM, 9, 1, "c", INK)
    elif L.i == 2:
        lab(g, "#0d2440", "#15345a", t); er2(g, CX - 10, 62, 1.7, "#7fb2de")
        for i, (s, x, c) in enumerate((("오존", 130, RED), ("일산화염소", 350, GREEN))):
            if L.s(2) > .9 + i * .7:
                g.rect(x - 60, 118, 120, 66, INK, c); (o3 if not i else clo)(g, x - 30, 150, 11, sin(t * 2) * .2); g.text(s, x + 20, 128, CREAM, 11, 1, "c")
                g.line([(x - 6 + k, 164 + sin(k * .3 - t * 9) * 6) for k in range(0, 56)], c)
    else:
        lab(g, t=t)
        cl, ox = lines(g, L, L.q(3, 2.6) if L.i == 3 else 1)
        g.line(cl, GREEN, 3); g.text("일산화염소", 60, 126, GREEN, 11, 1, "l", INK)
        if L.i == 3: x, y = cl[-1]; g.oval(x, y, 4 + int(t * 6) % 3, 4 + int(t * 6) % 3, None, WHITE, 2)
        if L.i >= 4:
            n = max(2, int(150 * (L.q(4, 2.2) if L.i == 4 else 1))); g.line(ox[:n], RED, 3); g.text("오존", 60, 62, RED, 11, 1, "l", INK)
            if L.i == 4: g.shake = .4 * (.5 < L.q(4, 2.2) < .9)
        g.dash(284, 30, 284, 170, UV); g.text("여기부터 구멍 안", 290, 15, UV, 11, 1, "l", INK)
        if L.i == 5 and L.s(5) > L.d(5) * .6: stamp(g, "결정적 증거", CX - 80, 84, L.s(5) - L.d(5) * .6, AMBER, 2); g.flash = max(0, .4 - (L.s(5) - L.d(5) * .6) * 2)
        note(g, "모양을 보여 주는 그림")


# ---------------------------------------------------------------- 14
def treaty(g, t, L):
    if L.i <= 1:
        g.rect(0, 0, W, H, "#2a2238"); [g.rect(i * 60, 0, 30, 150, "#332a45") for i in range(8)]
        for i in range(9):
            x = 34 + i * 52; g.rect(x, 24, 2, 62, GRAY); y = sin(t * 3 + i) * 2
            for k in range(3): g.rect(x + 2, 26 + k * 7 + y, 28, 7, (TEAL, CREAM, RED, AMBER, SKY, GREEN)[(i * 5 + k * (i % 4 + 1)) % 6])
        for i in range(8): x = 24 + i * 58; person(g, x, 98 + i % 2 * 5, t + i * .7, coat=("#4a5a72", "#6b4a3c", "#3f6b5c", "#5a3f6b")[i % 4], hair=("#2b2118", "#8d8d8d", "#1d1714", "#7a4a20")[i * 3 % 4], glasses=i % 3 == 0)
        g.rect(0, 142, W, 70, "#7a5230"); g.rect(0, 142, W, 4, "#a8794a")
        if L.i == 0: g.tag("1987년 9월  몬트리올", CX, 166, AMBER, INK, 14, 1, L.s(0) / .3)
        else:
            y = 30 + 200 * (1 - back(L.s(1) / .5)); paper(g, CX - 92, y, 184, 160); g.text("몬트리올 의정서", CX, y + 14, INK, 14, 1, "c"); g.rect(CX - 74, y + 36, 148, 1, INK)
            for i in range(5): g.rect(CX - 74, y + 48 + i * 12, 148 - i * 37 % 60, 3, "#b7ad95")
            q = L.q(1, 2.6); g.line([(CX - 60 + k, y + 132 + sin(k * .35) * 8 * (1 - k / 130)) for k in range(0, int(4 + 110 * q), 2)], BLUE, 2)
    elif L.i == 2:
        space(g, t, 2); earth(g, CX, 106, 74, t); q = L.q(2, 1.8)
        for i in range(int(48 * q)):
            a = i * pi / 24 - pi / 2; g.rect(CX + cos(a) * 92 - 3, 106 + sin(a) * 92 - 3, 7, 7, (GREEN, TEAL, AMBER, SKY)[i % 4])
        g.text("유엔 회원국 전체", CX, 84, WHITE, 14, 1, "c", INK) if q >= 1 else None
        g.text("참여", CX, 104, AMBER, 14, 2, "c", INK) if q >= 1 else None
    elif L.i == 3:
        lab(g, t=t); q = L.q(3, 2.4); n = 100 - int(99 * ease(q))
        for i in range(100):
            x, y = 40 + i % 20 * 13, 40 + i // 20 * 26
            if i < n: g.rect(x, y, 9, 18, GREEN, INK); g.rect(x + 2, y - 3, 5, 3, STEEL)
            else: g.rect(x, y, 9, 18, None, "#2a3d66")
        g.text(f"{100 - n}%", 390, 66, AMBER, 14, 3, "c", INK); g.text("퇴출", 390, 118, CREAM, 11, 1, "c")
    else:
        g.rect(0, 0, W, H, "#1c1430"); s = L.s(4)
        for i in range(50): g.rect((i * 71) % W, (i * 43 + t * 24) % FL, 2, 3, (AMBER, TEAL, RED, CREAM)[i % 4])
        g.oval(CX, 74, 46, 46, "#a87414"); g.oval(CX, 74, 42, 42, AMBER); g.oval(CX, 74, 34, 34, None, "#a87414"); g.text("1995", CX, 56, INK, 14, 1, "c"); g.text("화학상", CX, 76, INK, 11, 1, "c")
        x = CX - 46 + (t * 40) % 92; g.line([(x, 60), (x + 6, 50)], WHITE, 2) if abs(x - CX) < 30 else None
        for i, z in enumerate(("롤런드", "몰리나", "크뤼천")): g.tag(z, 120 + i * 120, 146, CREAM, INK, 14, 1, (s - .8 - i * .6) / .2)


# ---------------------------------------------------------------- 15
def now(g, t, L):
    if L.i <= 2: space(g, t, 1)
    if L.i == 0: globe(g, t, CX, 106, 98, .75 + .1 * sin(t * 3)); g.text("?", CX, 82, WHITE, 14, 3, "c", INK)
    elif L.i == 1:
        globe(g, t, 150, 106, 94, 1.0); g.tag("아직", 60, 20, RED, WHITE, 14, 1, L.s(1) / .2)
        g.text("2026", 366, 40, AMBER, 14, 3, "c", INK)
        if L.s(1) > 1.6: g.text("2015년 뒤로", 366, 100, CREAM, 11, 1, "c"); g.text("가장 큰 구멍", 366, 120, RED, 14, 1, "c", INK); g.shake = max(0, .6 - (L.s(1) - 1.6) * 2)
        note(g, "구멍 모양은 개략 그림")
    elif L.i == 2:
        globe(g, t, CX, 106, 98, 1.0)
        for i in range(110):
            a = i * .7 + t * (3 + i % 3 * .4); r = 66 + i % 9 * 3
            g.line([(CX + cos(a - k * .07) * r, 106 + sin(a - k * .07) * r) for k in range(4)], mix("#2f7fb0", WHITE, .4 + i % 5 * .12))
        g.tag("강한 소용돌이", 80, 36, SKY, q=L.s(2) / .2)
    elif L.i == 3:
        lab(g, t=t)
        for i, (s, v, d) in enumerate((("가장 많던 때", 1, .1), ("지금", 2 / 3, 1.2))):
            x = 150 + i * 150; g.rect(x - 42, 38, 84, 134, INK, "#4a5f92")
            for k in range(int(24 * v * ease((L.s(3) - d) / .8) + .01)): atom(g, x - 27 + k % 4 * 18, 162 - k // 4 * 21, 8, "Cl")
            g.text(s, x, 180, CREAM, 11, 1, "c")
        if L.s(3) > 2.2: g.arrow(396, 60, 396, 100, GREEN, 6); g.text("3분의 1", 408, 112, GREEN, 14, 1, "c", INK); g.text("줄었다", 408, 132, GREEN, 11, 1, "c", INK)
    else:
        lab(g, t=t); plot(g, 60, 34, 360, 142, "2100년", "남극 봄의 오존"); q = L.q(4, 3)
        g.text("1980년 수준", 412, 40, TEAL, 11, 1, "r", INK); g.dash(62, 58, 418, 58, TEAL)
        f = lambda u: 58 + 92 * (min(1, u / .17) ** 1.5 if u < .17 else 1 - ease((u - .17) / .75) * .99)
        xs = np.linspace(0, max(.02, q), 120); n = [(64 + 350 * u, f(u) + (3 * np.sin(u * 90) if u < .4 else 0)) for u in xs]
        a = [p for p, u in zip(n, xs) if u <= .385]; b = [p for p, u in zip(n, xs) if u > .385]
        if len(a) > 1: g.line(a, RED, 3)
        for p in b[::3]: g.rect(p[0], p[1], 4, 3, GREEN)
        g.text("1980", 64, 181, GRAY, 9); g.text("지금", 199, 181, GRAY, 9, 1, "c"); g.dash(199, 36, 199, 176, GRAY)
        if q >= 1: g.tag("이번 세기 후반", 350, 118, GREEN)
        note(g, "모양을 보여 주는 그림")


# ---------------------------------------------------------------- 16
def close(g, t, L):
    if L.i <= 4:
        lab(g, "#101626", "#182138", t); g.text("사건 정리", CX, 12, AMBER, 14, 1, "c")
        for i, (n, s, c) in enumerate((("화학 결합", "튼튼하면 오래 남는다", AMBER), ("광분해", "빛은 결합을 끊는다", TEAL), ("촉매", "반응을 되풀이한다", GREEN), ("표면 반응", "구름이 염소를 푼다", ICE))):
            q = back(L.s(i + 1) / .4)
            if q <= 0: continue
            x, y = 64 + i * 117, 38 + (1 - q) * 170
            g.rect(x - 51, y + 4, 110, 156, INK); g.rect(x - 55, y, 110, 156, NAVY, c)
            if L.i == i + 1: g.rect(x - 57, y - 2, 114, 160, None, WHITE)
            g.tag(n, x, y + 10, c); cy = y + 78
            if i == 0: cfc(g, x, cy, 13, t * .4)
            elif i == 1: photon(g, x + 40 - (t * 30) % 24, cy - 32 + (t * 20) % 16, pi - .6, UV, 16, t); cfc(g, x - 8, cy + 8, 10, 0, False, 8 + 5 * sin(t * 3))
            elif i == 2: g.oval(x, cy, 30, 30, None, "#2f5a56", 5); atom(g, x, cy, 14, "Cl", face=1, t=t); o3(g, x + cos(t * 2) * 30, cy + sin(t * 2) * 30, 5)
            else: grain(g, x, cy + 6, 24, t); [atom(g, x - 24 + k * 16, cy - 22 - (t * 14 + k * 7) % 14, 6, "Cl") for k in range(4)]
            a, b = s.rsplit(" ", 1); g.text(a, x, y + 120, CREAM, 11, 1, "c"); g.text(b, x, y + 136, CREAM, 11, 1, "c")
    elif L.i == 5:
        kitchen(g, t); g.light(336, 106, 92, .18)
        for i in range(10): a = (t * .35 + i / 10) % 1; cfc(g, 330 + sin(i * 4 + t) * 26, 100 - a * 100, 4 + 2 * a, t + i)
        g.tag("범인: 가장 안전하다던 기체", 170, 24, RED, WHITE, q=(L.s(5) - 1.4) / .25)
    else:
        base(g, t)
        for i in range(int(12 + 8 * L.s(6))): o3(g, (i * 83 + t * 8) % W, 16 + i * 37 % 84, 5, i + t * .4)
        sun(g, 70, 140, 16, t); g.rect(0, 158, 280, 54, SNOW); snowfall(g, t, 40)
        g.tag("사건 파일 003  종결", CX, 178, RED, WHITE, 14, 1, L.s(6) / .3)


SCENES = {"open": open_, "title": title, "shield": shield, "hole": hole, "fridge": fridge, "bond": bond, "drift": drift, "uv": uv, "catalyst": catalyst, "doubt": doubt, "cloud": cloud, "expedition": expedition, "flight": flight, "treaty": treaty, "now": now, "close": close}
MOOD = {"open": "dread", "title": "title", "shield": "mystery", "hole": "tense", "fridge": "mystery", "bond": "pulse", "drift": "mystery", "uv": "tense", "catalyst": "pulse", "doubt": "mystery", "cloud": "dread", "expedition": "tense", "flight": "tense", "treaty": "hope", "now": "mystery", "close": "hope"}
EVENTS = [("open", 2, 1.8, "ding"), ("open", 3, 1.6, "static"), ("open", 4, lambda d: d * .7 + .3, "snap"), ("open", 5, .4, "snap"), ("open", 6, 2.2, "ding"),
          ("shield", 1, .4, "ding"), ("shield", 3, 2.4, "ding"), ("hole", 0, 2.2, "boom"), ("hole", 1, 0, "snap"), ("hole", 3, 1.3, "boom"),
          ("fridge", 0, 0, "static"), ("fridge", 2, 0, "creak"), ("fridge", 3, 1.4, "ding"), ("fridge", 4, lambda d: d * .72, "snap"), ("fridge", 5, 2.4, "boom"),
          ("bond", 0, 0, "boom"), ("bond", 2, 1.6, "ding"), ("bond", 4, 0, "snap"), ("bond", 4, .7, "snap"), ("bond", 4, 1.4, "snap"), ("drift", 1, 1, "ding"), ("drift", 3, 0, "snap"),
          ("uv", 0, 0, "boom"), ("uv", 4, 1.7, "boom"), ("uv", 4, 1.7, "snap"), ("uv", 5, .5, "ding"), ("catalyst", 0, 0, "boom"), ("catalyst", 1, 2.0, "snap"), ("catalyst", 3, 1.2, "snap"), ("catalyst", 4, lambda d: d * .7, "ding"), ("catalyst", 5, 2.8, "boom"),
          ("doubt", 0, 0, "snap"), ("doubt", 3, 1.8, "ding"), ("doubt", 5, 1.2, "boom"), ("cloud", 0, 0, "boom"), ("cloud", 2, 0, "static"), ("cloud", 3, 2, "ding"), ("cloud", 6, 1.3, "boom"),
          ("expedition", 0, 0, "static"), ("expedition", 2, 1.8, "ding"), ("expedition", 3, 1.4, "creak"), ("flight", 0, 1.4, "boom"), ("flight", 2, .9, "ding"), ("flight", 2, 1.6, "ding"), ("flight", 3, 1.4, "creak"), ("flight", 4, 1.3, "boom"), ("flight", 5, lambda d: d * .6, "boom"),
          ("treaty", 1, 0, "snap"), ("treaty", 2, 1.8, "ding"), ("treaty", 3, 2.4, "ding"), ("treaty", 4, .8, "ding"), ("now", 1, 1.6, "boom"), ("now", 3, 2.2, "ding"), ("now", 4, 3, "ding"),
          ("close", 1, 0, "ding"), ("close", 2, 0, "ding"), ("close", 3, 0, "ding"), ("close", 4, 0, "ding"), ("close", 5, 1.4, "boom"), ("close", 6, 0, "boom")]


def thumb(g):
    """썸네일. 왼쪽 위 320x180 만 쓴다."""
    space(g, 0, 0, 3)
    globe(g, 0, 240, 118, 74, 1.0)
    fridge_(g, 218, 88, .55); g.oval(240, 122, 48, 48, None, RED, 3)
    g.text("하늘을 뚫은", 10, 8, WHITE, 14, 2, edge=INK); g.text("냉장고", 10, 42, AMBER, 14, 3, edge=INK)
