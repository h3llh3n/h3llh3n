"""니티놀 편의 장면. 색 약속: 따뜻하면 주황, 차가우면 하늘색. 니켈은 노랑, 티타늄은 청록. 원자 배열은 평면으로 줄인 개략 그림이다."""
from ..px import *
from .comet_art import CX, FL, clue, cos, lab, pi, sin
from .ozone_art import note
from .pioneer_art import check, space, stamp

HOT, COLD, STEELD = ORANGE, SKY, "#6b7789"
BG2, LN2 = "#1b1622", "#241d2e"


def strip(g, x, y, q, n=10, seg=26, c=STEEL, w=4, amp=1.0):
    """접힌 띠. q=0 접힘, 1 곧게 펴짐. 가운데 x 기준"""
    a = (1 - q) * 1.32 * amp
    dx, dy = seg * cos(a), seg * sin(a)
    pts = [(x + (i - n / 2) * dx, y + (dy / 2 if i % 2 else -dy / 2)) for i in range(n + 1)]
    g.line([(p, r + 3) for p, r in pts], INK, w + 1); g.line(pts, c, w); g.line([(p, r - 1) for p, r in pts], mix(c, WHITE, .55), 1)
    return pts


def flame(g, x, y, t, k=1.0):
    f = sin(t * 23) * 2 * k
    g.poly([(x - 8 * k, y), (x + 8 * k, y), (x + 5 * k + f, y - 16 * k), (x + f * 1.5, y - 32 * k), (x - 6 * k + f, y - 14 * k)], ORANGE)
    g.poly([(x - 4 * k, y), (x + 4 * k, y), (x + f, y - 18 * k)], AMBER); g.rect(x - 2 * k, y - 5 * k, 4 * k, 5 * k, SKY)


def lighter(g, x, y, t, on=True):
    if on: flame(g, x, y - 6, t)
    g.rect(x - 7, y - 8, 14, 9, STEELD, INK); g.rect(x - 11, y, 22, 40, RED, INK); g.rect(x - 8, y + 3, 4, 34, "#ff9aa2")


def lat(g, x, y, nc, nr, s, tilt=0.0, r=None, bond=GRAY, heat=0.0, t=0, shift=None, hl=None, mid=True):
    """원자 격자. x,y 는 왼쪽 아래. tilt: 수 하나 또는 층마다(아래부터) 기울기. shift: 층마다 옆으로 미끄러진 칸. 꼭짓점 위치를 돌려준다."""
    r = r or max(2, s * .2)
    ti = [tilt] * nr if np.isscalar(tilt) else list(tilt)
    sh = shift or [0] * (nr + 1)
    off = [0.0]
    for a in ti: off.append(off[-1] + a * s)
    j = lambda i, k: ((sin(t * 31 + i * 7 + k * 3) * heat, cos(t * 27 + i * 5 + k * 11) * heat) if heat else (0, 0))
    P = [[(x + i * s + off[k] + sh[k] * s + j(i, k)[0], y - k * s * (1 - abs(ti[max(0, k - 1)]) * .12) + j(i, k)[1]) for i in range(nc + 1)] for k in range(nr + 1)]
    for k in range(nr + 1): g.line([P[k][0], P[k][-1]], bond)
    for k in range(nr):
        if sh[k] == sh[k + 1]:
            for i in range(nc + 1): g.line([P[k][i], P[k + 1][i]], bond)
    if mid:
        for k in range(nr):
            for i in range(nc):
                a, b = (P[k][i][0] + P[k + 1][i + 1][0]) / 2, (P[k][i][1] + P[k + 1][i + 1][1]) / 2
                g.oval(a, b, r * .8, r * .8, AMBER, INK if r > 3 else None)
    for k in range(nr + 1):
        for i in range(nc + 1):
            a, b = P[k][i]; c = hl.get((i, k), TEAL) if hl else TEAL
            g.oval(a, b, r, r, c, INK if r > 3 else None)
            if r > 4: g.rect(a - r * .45, b - r * .5, 2, 2, WHITE)
    return P


def thermo(g, x, y, h, q, s=""):
    c = mix(COLD, RED, q)
    g.rrect(x - 5, y, 10, h, 5, CREAM); g.oval(x, y + h + 4, 9, 9, CREAM); g.oval(x, y + h + 4, 7, 7, c)
    g.rect(x - 2, y + 4 + (h - 4) * (1 - q), 5, (h - 4) * q + 4, c)
    if s: g.text(s, x, y + h + 18, CREAM, 11, 1, "c", INK)


def bar(g, x, y, a, c, n=70, w=13):
    u, v = cos(a), sin(a)
    p = [(x + u * i - v * k, y + v * i + u * k) for i, k in ((-n / 2, -w / 2), (n / 2, -w / 2), (n / 2, w / 2), (-n / 2, w / 2))]
    g.poly([(p_ + 2, q_ + 3) for p_, q_ in p], INK); g.poly(p, c, INK); g.line([(p[0][0] + u * 4 - v * 3, p[0][1] + v * 4 + u * 3), (p[1][0] - u * 4 - v * 3, p[1][1] - v * 4 + u * 3)], mix(c, WHITE, .6), 2)


def room(g, t):
    g.rect(0, 0, W, H, "#2b3550")
    for i in range(0, W, 40): g.rect(i, 0, 2, 150, "#242d45")
    g.rect(150, 22, 180, 74, "#17303a", "#8a6d4a"); g.line([(170, 82), (200, 60), (232, 68), (262, 44), (306, 38)], TEAL, 2)
    for i, (c, h, gl) in enumerate((("#3b4f7a", "#2b2118", True), ("#6d5a3c", "#8d8d8d", False), ("#3f6b5c", "#5a3a20", True), ("#5a4a6e", "#2b2118", False))):
        person(g, 22 + i * 120, 82, t + i * 1.3, k=2, coat=c, hair=h, glasses=gl, look=(1, 0, -1, -1)[i])
    g.rect(0, 152, W, 62, "#6b4630"); g.rect(0, 150, W, 5, "#a06f48"); g.rect(0, 206, W, 8, "#4c3122")


def floor(g, t=0):
    g.rect(0, 0, W, H, "#26364a"); g.rect(0, 172, W, 42, "#59636f"); g.rect(0, 170, W, 3, "#8794a8")
    for i in range(14): g.rect(i * 73 % W, 178 + i * 13 % 30, 20, 1, "#4a535e")


def ring(g, x, y, a, c, n=4, r=26):
    for i in range(n):
        b = a * 90 - i * 16
        if 0 < b < r * n: g.arc(x, y, 14 + b, 205, 335, mix(c, "#26364a", b / (r * n)), 3)


def missile(g, x, y, k=1.0, hot=False):
    """왼쪽을 향한 미사일"""
    g.poly([(x + 150 * k, y - 16 * k), (x + 196 * k, y - 40 * k), (x + 196 * k, y + 40 * k), (x + 150 * k, y + 16 * k)], STEELD, INK)
    g.rect(x + 50 * k, y - 17 * k, 146 * k, 34 * k, STEEL); g.rect(x + 50 * k, y + 5 * k, 146 * k, 12 * k, mix(STEEL, INK, .3)); g.rect(x + 110 * k, y - 17 * k, 7 * k, 34 * k, RED)
    g.poly([(x, y), (x + 24 * k, y - 11 * k), (x + 50 * k, y - 17 * k), (x + 50 * k, y + 17 * k), (x + 24 * k, y + 11 * k)], ORANGE if hot else AMBER, INK)


# ---------------------------------------------------------------- 1
def open_(g, t, L):
    if L.i == 0:
        room(g, t); g.text("1961년"[:int(t * 6)], CX, 34, CREAM, 14, 3, "c", INK)
        g.tag("미국 해군 연구소", CX, 172, AMBER, q=(t - 1.4) / .25)
    elif L.i == 1:
        room(g, t); q = ease(L.q(1, 3.4)); x = 70 + q * 330
        strip(g, x, 140 - abs(sin(q * pi * 3)) * 22, 0, 8, 26, STEEL, 3); g.tag("접은 금속 띠", x, 170, CREAM, q=(L.s(1) - .5) / .2)
    elif L.i <= 5:
        lab(g, t=t)
        if L.i == 2:
            u = .5 - .5 * cos(L.s(2) * 5); strip(g, CX, 100, .25 + .4 * u, 10, 26)
            g.text(f"{int(L.s(2) * 5 / 6.283 + .5) + 1}번", CX, 150, AMBER, 14, 2, "c", INK)
        elif L.i == 3:
            q = ease(L.q(3, 1.2)); strip(g, CX, 86, 0, 10, 30); lighter(g, CX + 150 * (1 - q), 156, t, L.s(3) > 1.4)
            if L.s(3) > 1.4: g.flash = max(0, .4 - (L.s(3) - 1.4) * 2); g.flash_color = AMBER
        elif L.i == 4:
            q = back(L.s(4) / 1.3) if L.s(4) > 0 else 0; strip(g, CX, 86, min(1.0, q), 10, 38, mix(STEEL, ORANGE, .5)); lighter(g, CX, 156, t)
            g.shake = max(0, 1 - L.s(4) * .7); sparks(g, CX, 90, L.s(4), 36, 2, 170)
        else:
            strip(g, CX, 86, 1, 10, 38, mix(STEEL, ORANGE, .5 - .5 * L.q(5, 1.5)))
            g.dash(46, 78, 434, 78, AMBER, shift=t * 20); g.dash(46, 100, 434, 100, AMBER, shift=-t * 20); g.tag("원래 모양", CX, 122, AMBER, q=(L.s(5) - .8) / .25)
    else:
        lab(g, BG2, LN2, t); strip(g, CX, 160, 1, 10, 34)
        x, y = CX, 78; k = 1 + .04 * sin(t * 4)
        for a, b, r in ((-26, 4, 24), (24, 4, 24), (-10, -14, 24), (12, -14, 22), (0, 10, 26)): g.oval(x + a * k, y + b * k, r * k, r * .85 * k, "#d98c9a")
        for i in range(5): g.arc(x - 34 + i * 17, y + (i % 2) * 8 - 6, 11, 20, 200, "#a85a70", 2)
        if L.s(6) > 1.0: g.line([(CX - 52, 34), (CX + 52, 122)], RED, 7); g.line([(CX + 52, 34), (CX - 52, 122)], RED, 7); g.shake = max(0, .8 - (L.s(6) - 1) * 2)
        if L.s(6) > 2.0: g.text("?", 370, 48 + abs(sin(t * 5)) * 5, AMBER, 14, 4, "c", INK)


def title(g, t, L):
    g.rect(0, 0, W, H, INK)
    a = .35 * sin(t * 1.4)
    for x, y in ((14, 80), (392, 80), (14, 250), (392, 250)): lat(g, x, y, 4, 3, 18, a, 3, "#24365e")
    g.text("공대 사건 파일", CX, 46, TEAL, 14, 2, "c")
    g.rect(CX - 150 * ease(t / .5), 86, 300 * ease(t / .5), 2, AMBER)
    if t > .35: g.text("금속은 어떻게", CX, 104, CREAM, 14, 3, "c", "#5a1420")
    if t > .9: g.text("기억하는가", CX, 156, AMBER, 14, 3, "c", "#5a1420")
    if t > 1.6: g.tag("004  신소재공학 · 형상기억합금", CX, 222, RED, WHITE, q=(t - 1.6) / .25)
    g.glitch = max(0, .7 - t) + max(0, .35 - abs(t - 1.0)) * .9 + (.3 if int(t * 7) % 19 == 0 else 0)
    g.flash = max(0, .6 - t * 2)


# ---------------------------------------------------------------- 3
def search(g, t, L):
    if L.i == 0:
        room(g, t); q = ease(L.q(0, 2)); g.rect(CX - 80, 18, 160, 46, INK, AMBER); g.text(f"{1961 - int(3 * q + .01)}년", CX, 26, AMBER, 14, 2, "c")
        g.glitch, g.noise = .4 * (1 - q), .12 * (1 - q)
    elif L.i == 1:
        lab(g, t=t); person(g, 24, 116, t, k=2, coat="#dfe6ee"); g.text("윌리엄 뷸러", 64, 98, CREAM, 11, 1, "c")
        missile(g, 176 + 60 * (1 - ease(L.q(1, 1))), 96, 1.3)
        a = L.s(1) - 2
        if a > 0: g.oval(206, 96, 44, 36, None, RED, 3) if int(t * 4) % 3 else None; g.tag("이 부분의 재료는?", 214, 148, RED, WHITE, q=a / .25)
        note(g, "미사일 모양은 상상한 그림")
    elif L.i == 2:
        g.sky((0, "#1a1030"), (.6, "#6e2a3c"), (1, "#c9603c")); s = L.s(2)
        for i in range(40):
            u = (t * 2.2 + i * .137) % 1; x = 100 + u * 420; y = 104 + sin(i * 9) * (22 + u * 46)
            g.rect(x, y, 26 - u * 14, 4 - u * 2, (AMBER, ORANGE, RED)[i % 3])
        missile(g, 130 + sin(t * 40), 104, 1.25, True); g.arc(150, 104, 40, 110, 250, AMBER, 5); g.arc(150, 104, 50, 120, 240, RED, 3)
        g.tag("열", 76, 60, ORANGE, q=s / .2); g.tag("충격", 76, 136, RED, WHITE, q=(s - .7) / .2); g.shake = .35
    elif L.i == 3:
        lab(g, t=t); g.rect(0, 160, W, 54, "#5a4636"); g.rect(0, 158, W, 4, "#8a6d4a")
        s, st = L.s(3), max(.5, (L.d(3) - .6) / 6); n = int(max(0, s) / st); u = max(0, s) / st - n
        for i in range(6):
            x, hit = 70 + i * 68, i < n or (i == n and u > .55)
            c = (GRAY, "#b98a5a", STEEL, "#9a86b0", "#7fa08c", TEAL)[i]
            if hit and i < 5:
                for d in (-1, 1): g.poly([(x + d * 3, 157), (x + d * 19, 157), (x + d * 17, 148), (x + d * 5, 146)], c, INK)
            else: g.oval(x, 152, 16, 7, c, INK); g.oval(x - 4, 150, 6, 2, mix(c, WHITE, .5))
        if n < 6:
            x = 70 + n * 68; a = -.2 - 1.1 * (1 - min(1, u / .55)) if u < .55 else -.2 - .5 * (u - .55)
            hx, hy = x + 60, 128; ex, ey = hx - cos(a) * 60, hy - sin(-a) * 60 + 10
            g.line([(hx, hy), (ex, ey)], "#8a5a30", 6); g.rect(ex - 10, ey - 16, 20, 32, STEELD, INK)
            if .55 < u < .75: sparks(g, x, 146, (u - .55) * st, 14, n, 120); g.shake = .5
    elif L.i == 4:
        lab(g, t=t); q = ease(L.q(4, 1.6))
        for s, c, n, f in ((-1, AMBER, "니켈", "Ni"), (1, TEAL, "티타늄", "Ti")):
            for i in range(12):
                x, y = CX + s * (190 - 130 * q) + (i % 4 - 1.5) * 20 * (1 - q), 70 + (i // 4) * 22
                if q < 1: g.oval(x, y, 9, 9, c, INK)
            g.tag(n, CX + s * 150, 142, c)
        if q >= 1:
            for i in range(24): a = (i % 8, i // 8); g.oval(CX - 77 + a[0] * 22, 70 + a[1] * 22, 10, 10, AMBER if (a[0] + a[1]) % 2 else TEAL, INK)
            g.tag("거의 반반", CX, 142, CREAM, q=(L.s(4) - 1.8) / .2)
        g.flash = max(0, .4 - abs(L.s(4) - 1.65) * 2)
    else:
        lab(g, t=t); q = ease((L.s(5) - 1) / .8)
        for s, x0, x1, c in (("NI", 90, 161, AMBER), ("TI", 200, 215, TEAL), ("NOL", 350, 293, RED)):
            g.text(s, x0 + (x1 - x0) * q, 52, c, 14, 3, "c", INK)
        for s, x, c in (("니켈", 90, AMBER), ("티타늄", 200, TEAL), ("해군 병기 연구소", 350, RED)):
            if q < .3: g.text(s, x, 108, c, 11, 1, "c")
        if q >= 1: g.text("니티놀", CX, 108, CREAM, 14, 3, "c", INK); g.shake = max(0, .6 - (L.s(5) - 1.8) * 2)


# ---------------------------------------------------------------- 4
def drop(g, t, s, x, warm, y0=36):
    """막대가 떨어져 튄다. 닿은 뒤 지난 초를 돌려준다."""
    f = .45; c = HOT if warm else COLD
    if s < f: bar(g, x, y0 + (160 - y0) * (max(0, s) / f) ** 2, .3, c); return -1
    u = s - f; b = abs(sin(u * 9)) * 26 * np.exp(-u * (3 if warm else 7)); bar(g, x, 160 - b, .3 * np.exp(-u * 4) * cos(u * 20), c)
    if warm: ring(g, x, 150, u % 1.3, AMBER, 5)
    else: ring(g, x, 156, u * .6, GRAY, 2, 20)
    return u


def sound(g, t, L):
    floor(g, t)
    if L.i == 0:
        g.text("1959년", CX, 26, CREAM, 14, 3, "c", INK); g.rect(80, 142, 320, 8, "#8a6d4a", INK)
        for x in (100, 374): g.rect(x, 150, 8, 40, "#6b4630")
        for i in range(6): bar(g, 114 + i * 50, 133, 0, HOT if i > 2 else COLD, 42)
        for i in range(3): [g.rect(264 + i * 50 + sin(t * 5 + k) * 4, 118 - (t * 20 + k * 9) % 30, 2, 5, ORANGE) for k in range(3)]
        g.tag("식은 막대", 164, 160, COLD, q=(L.s(0) - .8) / .2); g.tag("따뜻한 막대", 314, 160, HOT, q=(L.s(0) - 1.2) / .2)
    elif L.i <= 2:
        w = L.i == 2; s = L.s(L.i) - (1.2 if not w else .4); u = drop(g, t, s, CX, w)
        g.tag("따뜻한 막대" if w else "식은 막대", 80, 30, HOT if w else COLD)
        if u >= 0:
            g.shake = max(0, (.4 if w else .7) - u)
            if w: g.text("댕~", 360, 54, AMBER, 14, 4, "c", INK)
            else: g.text("툭", 360, 62, GRAY, 14, 3, "c", INK)
    elif L.i <= 4:
        w = L.i == 4; k = L.i; d = L.d(k) * .5; s = L.s(k); q = min(1, max(0, s) / d)
        x = 118
        g.rect(x - 52, 112, 104, 60, STEELD, INK); g.rect(x - 48, 118 + (sin(t * 9) * 1.5 if w else 0), 96, 50, "#2f7fb0")
        c = mix(COLD, HOT, q if w else 1 - q)
        if s < d: bar(g, x, 134 + sin(t * 5) * 2, 0, c, 66)
        if w:
            for i in range(14): g.oval(x - 42 + i * 31 % 86, 164 - (t * 60 + i * 13) % 44, 2 + i % 2, 2 + i % 2, None, WHITE)
            for i in range(5): flame(g, x - 40 + i * 20, 186, t + i, .5)
            for i in range(6): g.oval(x - 36 + i * 15 + sin(t * 2 + i) * 5, 106 - (t * 26 + i * 17) % 60, 5, 4, "#4c6076")
        else:
            for i in range(4): g.rect(x - 34 + i * 24, 124 + (t * 12 + i * 11) % 34, 6, 6, "#cfe8f4")
        g.tag("끓는 물" if w else "찬물", x, 190, HOT if w else COLD)
        if s >= d:
            u = drop(g, t, s - d, 320, w)
            if u >= 0: g.text("댕~" if w else "툭", 420 if w else 320, 46, AMBER if w else GRAY, 14, 3, "c", INK); g.shake = max(0, .5 - u)
    else:
        lab(g, t=t)
        for i, (n, c, a) in enumerate((("식었을 때", COLD, [.35, -.35] * 2), ("따뜻할 때", HOT, 0.0))):
            x = 130 + i * 220; q = back((L.s(5) - .3 - i * .9) / .4)
            bar(g, x, 172, 0, c, 120)
            if q > 0:
                g.line([(x - 10, 164), (x - 44 * q, 118)], CREAM); g.line([(x + 10, 164), (x + 44 * q, 118)], CREAM)
                g.oval(x, 84, 56 * q, 56 * q, "#132540", c, 3)
                if q > .8: lat(g, x - 32, 118, 4, 4, 16, a, 4, GRAY, .8 * i, t)
            g.tag(n, x, 186, c)
        [g.rect(CX - 11, 78 + k * 10, 22, 4, RED) for k in (0, 1)]; g.line([(CX - 7, 98), (CX + 7, 70)], RED, 3)


# ---------------------------------------------------------------- 5
def crystal(g, t, L):
    lab(g, t=t)
    if L.i == 1:
        q = ease(L.q(1, 1.6)); s = 5 + 25 * q; n = int(13 - 6 * q)
        w = n * s; lat(g, CX - w / 2, 106 + 2.2 * s, n, 4, s, 0, None, "#4a5f92")
        g.oval(CX, 106, 60 + 190 * q, 60 + 190 * q, None, STEEL, 4)
    elif L.i == 2:
        q = ease(L.q(2, 2.0)); rng = np.random.default_rng(4)
        for i in range(60):
            a, b = rng.uniform(40, 440), rng.uniform(54, 200); c, d = 142 + i % 10 * 22, 60 + i // 10 * 22
            g.oval(a + (c - a) * q + sin(t * 9 + i) * 3 * (1 - q), b + (d - b) * q + cos(t * 8 + i) * 3 * (1 - q), 8, 8, TEAL if (i + i // 10) % 2 else AMBER, INK)
        g.tag("결정", 410, 100, AMBER, INK, 14, 2, (L.s(2) - 2) / .2)
    elif L.i == 3:
        for i, (n, c) in enumerate((("흑연", GRAY), ("다이아몬드", SKY))):
            x = 130 + i * 220; a = L.s(3) - 1.2 - i * 1.3; m = "#aab4c4"
            if a < 0:
                for k in range(16): g.oval(x - 45 + k % 4 * 30, 66 + k // 4 * 26, 8, 8, "#66718a", INK)
                continue
            if i == 0:
                for lv in range(3):
                    y = 78 + lv * 42; p = [(x - 80 + k * 20, y + (9 if k % 2 else -4)) for k in range(9)]
                    g.line(p, m, 2); [g.oval(*v, 6, 6, "#66718a", INK) for v in p]
                    if lv: g.dash(x - 40, y - 34, x - 40, y - 8, m); g.dash(x + 40, y - 34, x + 40, y - 8, m)
            else:
                P = {(u, v): (x - 60 + u * 30 + (15 if v % 2 else 0), 62 + v * 25) for v in range(5) for u in range(5) if not (v % 2 and u == 4)}
                for (u, v), p in P.items():
                    for w in ((u, v + 1), (u - 1 + 2 * (v % 2), v + 1)):
                        if w in P: g.line([p, P[w]], m, 2)
                for p in P.values(): g.oval(*p, 6, 6, SKY, INK)
                for k in range(3): z = (t * 1.5 + k / 3) % 1; b = (x - 40 + k * 42, 60 + k * 30); g.line([(b[0] - 6 * z, b[1]), (b[0] + 6 * z, b[1])], WHITE); g.line([(b[0], b[1] - 6 * z), (b[0], b[1] + 6 * z)], WHITE)
            g.tag(n, x, 184, c, q=a / .2)
        g.text("같은 탄소", CX, 42, CREAM, 11, 1, "c", INK)
    elif L.i == 4:
        for i, (a, b, c) in enumerate((("무엇으로", "만들었나", AMBER), ("어떻게", "놓였나", TEAL))):
            q = back((L.s(4) - i * 1.5) / .4)
            if q <= 0: continue
            x = 130 + i * 220; g.rect(x - 84, 58, 168, 124 * min(1, q), NAVY, c)
            if q < .7: continue
            if i == 0: [g.oval(x - 38 + k * 38, 100, 14, 14, (AMBER, TEAL, GRAY)[k], INK) for k in range(3)]
            else: lat(g, x - 48, 126, 4, 2, 24, .3 * sin(t * 2), 6)
            g.text(f"{a} {b}", x, 152, CREAM, 14, 1, "c")
    clue(g, L, 0, 1, "결정 구조", AMBER)


# ---------------------------------------------------------------- 6
def phase(g, t, L):
    lab(g, t=t)
    if L.i in (1, 2):
        q = 0 if L.i == 1 else ease((L.s(2) - .5) / 1.2)
        x = 130 - 20 * q; lat(g, x, 184, 5, 4, 32, .28 * q, None, mix(HOT, COLD, q), 1.3 * (1 - q), t)
        thermo(g, 60, 62, 92, .9 - .7 * q, "따뜻함" if q < .5 else "식음")
        n, m, c = ("오스테나이트", "반듯한 정육면체", HOT) if L.i == 1 else ("마르텐사이트", "비스듬히 기운 배열", COLD)
        a = L.s(L.i) - 2.0
        g.tag(n, 394, 88, c, INK, 11, 1, a / .25)
        if a > .2: g.text(m, 394, 118, CREAM, 11, 1, "c", INK)
        note(g, "원자 배열은 평면으로 줄인 그림")
    elif L.i == 3:
        q = L.q(3, 2.6); n = 12; fx = 60 + 380 * q
        r = 5
        for k in range(5):
            for i in range(n + 1):
                x0, y = 78 + i * 26, 182 - k * 26; m = x0 < fx - 20; x = x0 + (k * 7 - 14 if m else 0)
                if k < 4:
                    x1 = x0 + ((k + 1) * 7 - 14 if m else 0); g.line([(x, y), (x1, y - 26)], COLD if m else HOT)
                if i < n: g.line([(x, y), (x + 26, y)], COLD if m else HOT)
                g.oval(x, y, r, r, TEAL, INK)
        g.line([(fx, 66), (fx, 192)], WHITE, 3); g.line([(fx + 5, 66), (fx + 5, 192)], COLD, 1)
        g.tag("고체인 채로 바뀐다", CX, 48, CREAM, q=(L.s(3) - .8) / .25)
    elif L.i == 4:
        h = {(2, 2): RED, (1, 2): AMBER, (3, 2): AMBER, (2, 1): AMBER, (2, 3): AMBER}
        for i, (a, c, n) in enumerate(((0, HOT, "따뜻할 때"), (.28, COLD, "식었을 때"))):
            P = lat(g, 48 + i * 208, 178, 4, 4, 30, a, 7, "#4a5f92", 0, t, None, h, False)
            for b in ((1, 2), (3, 2), (2, 1), (2, 3)): g.line([P[2][2], P[b[1]][b[0]]], AMBER, 3)
            for b in ((1, 2), (3, 2), (2, 1), (2, 3), (2, 2)): g.oval(*P[b[1]][b[0]], 7, 7, h[b], INK)
            g.tag(n, 108 + i * 224, 188, c)
        g.arrow(188, 116, 238, 116, CREAM, 4)
        g.tag("이웃은 그대로", 218, 82, AMBER, q=(L.s(4) - 1.6) / .25)
    clue(g, L, 0, 2, "상변태", TEAL)


# ---------------------------------------------------------------- 7
def twin(g, t, L):
    lab(g, t=t); z = [.3, -.3, .3, -.3, .3, -.3]
    if L.i == 1:
        q = ease(L.q(1, 1.6)); P = lat(g, 150, 184, 6, 5, 26, [v * q for v in z[:5]], 5, mix(HOT, COLD, q))
        if L.s(1) > 1.8: g.dash(144, 50, 144, 192, AMBER, shift=t * 14); g.dash(320, 50, 320, 192, AMBER, shift=-t * 14); g.tag("겉모양 그대로", 400, 104, AMBER, q=(L.s(1) - 1.8) / .25)
        thermo(g, 70, 70, 88, .9 - .7 * q)
    elif L.i == 2:
        P = lat(g, 158, 186, 5, 4, 34, z[:4], 6, COLD)
        for k in range(4):
            a = L.s(2) - .3 - k * .45
            if a > 0:
                y = (P[k][0][1] + P[k + 1][0][1]) / 2; r = k % 2 == 0; c = RED if r else TEAL
                g.arrow(*((370, y, 414, y) if r else (414, y, 370, y)), c, 5); g.text("오른쪽" if r else "왼쪽", 424, y - 6, c, 11)
        if L.s(2) > 3: g.text("합치면 제자리", 76, 116, AMBER, 11, 1, "c", INK)
    elif L.i == 3:
        P = lat(g, 108, 186, 5, 4, 34, [.3, .3, -.3, -.3], 6, COLD); y = P[2][0][1]
        g.dash(76, y, 344, y, WHITE, 6, 4, t * 16); g.text("거울", 356, y - 7, WHITE, 11)
        g.tag("쌍정", 400, 62, AMBER, INK, 14, 2, (L.s(3) - 1.6) / .2)
    elif L.i == 4:
        q = L.q(4, 2.6) * 2; ti = [.3, -.3 + .6 * ease(q), .3, -.3 + .6 * ease(q - 1)]
        P = lat(g, 130, 188, 5, 4, 34, ti, 6, COLD)
        x, y = P[4][0]; g.arrow(x - 62 + sin(t * 8) * 3, y + 4, x - 12, y + 4, RED, 7); g.text("힘", x - 74, y - 3, RED, 14, 1, "c", INK)
        g.tag("한쪽으로", 414, 130, RED, WHITE, q=(L.s(4) - 2.6) / .2)
    elif L.i == 5:
        a = .5 - .5 * cos(L.s(5) * 2.6); pts = [(CX + (i - 10) * 15, 130 - 60 * a * (1 - ((i - 10) / 10) ** 2)) for i in range(21)]
        g.line([(x, y + 4) for x, y in pts], INK, 9); g.line(pts, COLD, 8); g.line([(x, y - 3) for x, y in pts], WHITE, 1)
        for s in (0, -1): x, y = pts[s]; g.arrow(x, 176, x, y + 12, RED, 5)
        g.tag("쉽게 구부러진다", CX, 160, COLD, q=(L.s(5) - 1) / .2)
    clue(g, L, 0, 3, "쌍정", GREEN)


# ---------------------------------------------------------------- 8
def slip(g, t, L):
    lab(g, BG2, LN2, t); H4 = {(2, 2): RED, (2, 3): AMBER}
    if L.i <= 2:
        q = ease(L.q(1, 1.6)) if L.i == 1 else (0 if L.i == 0 else 1); a = .16 * sin(min(1, L.q(1, .6) if L.i == 1 else 0) * pi) if L.i == 1 else 0
        d = 0 if L.i == 0 else round(q * 2, 2) if q < 1 else 2
        P = lat(g, 130, 186, 5, 4, 32, a, 7, STEELD, 2.0 if L.i == 2 else 0, t, [0, 0, 0, d, d], H4 if L.i else None, False)
        if L.i == 0: g.tag("보통 금속", CX, 24, STEEL)
        if L.i == 1:
            x, y = P[4][0]; g.arrow(x - 58, y + 12, x - 12, y + 12, RED, 7); g.dash(100, 106, 400, 106, WHITE, 6, 4)
            g.tag("이웃이 바뀐다", 400, 160, RED, WHITE, q=(L.s(1) - 1.8) / .2); g.shake = .3 if .2 < q < .95 else 0
        if L.i == 2:
            for i in range(9): flame(g, 136 + i * 20, 210, t + i, .6)
            g.dash(P[2][2][0], P[2][2][1], P[2][2][0], P[2][2][1] - 32, AMBER, 4, 3, t * 12); g.oval(P[2][2][0], P[2][2][1] - 32, 11, 11, None, AMBER)
            g.text("내 자리는?", 96, 60, AMBER, 14, 1, "c", INK); g.tag("돌아오지 못한다", 402, 160, RED, WHITE, q=(L.s(2) - 1.6) / .2)
    elif L.i == 3:
        for i, (n, c) in enumerate((("보통 금속", STEEL), ("니티놀", COLD))):
            x = 42 + i * 226; P = lat(g, x, 164, 4, 4, 27, .3 * i, 6, "#4a5f92", 0, t, None if i else [0, 0, 0, 1, 1], H4, False)
            p, r = P[2][2], P[3][2]; g.line([p, r], RED if not i else GREEN, 3) if i else g.dash(*p, *r, RED, 4, 3)
            for v, k in ((p, RED), (r, AMBER)): g.oval(*v, 6, 6, k, INK)
            g.tag(n, x + 60, 24, c); g.tag("이웃이 바뀜" if not i else "이웃 그대로", x + 64, 178, RED if not i else GREEN, WHITE if not i else INK, q=(L.s(3) - .3 - i * 1.4) / .2)
    else:
        q = ease((L.s(4) - 1.2) / 3.4); v = 10.5 * q; X = lambda p: 70 + p * 32
        g.rect(70, 116, 352, 22, INK, "#4a5f92"); g.rect(71, 117, 192, 20, "#1f5a3a"); g.rect(X(6), 117, 64, 20, "#7a5a18"); g.rect(X(8), 117, 95, 20, "#6e1f2a")
        for p in (0, 2, 4, 6, 8, 10): g.rect(X(p), 138, 1, 6, CREAM); g.text(f"{p}%", X(p), 146, CREAM, 11, 1, "c")
        x = X(v); g.poly([(x, 114), (x - 7, 102), (x + 7, 102)], WHITE)
        w = 180 + v * 9; c = GREEN if v < 6 else AMBER if v < 8 else RED
        g.rect(CX - w / 2 + 2, 63, w, 18, INK); g.rect(CX - w / 2, 60, w, 18, COLD, c); [g.arrow(CX + s * (w / 2 + 6), 69, CX + s * (w / 2 + 36), 69, RED, 5) for s in (-1, 1)]
        g.tag("돌아온다" if v < 6 else "한계" if v < 8 else "다 돌아오지 못한다", CX, 172, c, WHITE if c == RED else INK)
        g.text("늘린 정도", 70, 88, GRAY, 9)
        if v > 8: g.shake = .25


# ---------------------------------------------------------------- 9
def lens_(g, x, y, r, tilt, c, heat=0, t=0):
    g.oval(x, y, r, r, "#132540", c, 4); s = r * .3; k = tilt if np.isscalar(tilt) else 0
    lat(g, x - s * 2 - k * s * 2, y + s * 2, 4, 4, s, tilt, max(3, s * .22), "#4a5f92", heat, t)


def solve(g, t, L):
    if L.i == 0:
        room(g, t); strip(g, CX, 142, 0, 8, 26, STEEL, 3); g.light(CX, 130, 70 + 200 * (1 - ease(L.q(0, 1.4))), .25)
    elif L.i <= 2:
        lab(g, t=t); hot = L.i == 2; q = ease((L.s(2) - .8) / 2.2) if hot else 0
        strip(g, 140, 86, q, 8, 28, mix(STEEL, ORANGE, q))
        lighter(g, 140, 160, t) if hot else None
        a = 170 + 86 * q; g.line([(a, 84), (280, 68)], CREAM); g.line([(a, 92), (284, 146)], CREAM)
        lens_(g, 350, 106, 78, .3 * (1 - q), mix(COLD, HOT, q), 1.6 * q, t)
        g.tag("마르텐사이트" if q < .6 else "오스테나이트", 350, 188, COLD if q < .6 else HOT, q=(L.s(1) - .8) / .25 if L.i == 1 else 1)
        if hot: g.shake = .3 * (0 < q < 1)
    elif L.i == 3:
        lab(g, t=t); q = ease((L.s(3) - 1) / 1.6)
        for k in range(5):
            for i in range(6): g.oval(144 + i * 36, 184 - k * 34, 10, 10, None, AMBER)
        lat(g, 144, 184, 5, 4, 34 + 2 * 0, .28 * (1 - q), 7, mix(COLD, HOT, q), 0, t) if q < 1 else [g.oval(144 + i * 36, 184 - k * 34, 7, 7, TEAL, INK) for k in range(5) for i in range(6)]
        g.tag("돌아갈 자리", 66, 84, AMBER, q=L.s(3) / .25)
        if q >= 1: g.tag("딱 맞는다", 412, 104, GREEN, q=(L.s(3) - 2.6) / .2); g.flash = max(0, .4 - (L.s(3) - 2.6) * 2)
    else:
        lab(g, t=t); a = L.s(4)
        lat(g, 184, 154, 4, 4, 28, .28 * sin(t * 1.6), 6, HOT, .6, t)
        for i in range(3): g.oval(CX, 98, (t * 40 + i * 40) % 120 + 60, (t * 40 + i * 40) % 120 + 60, None, mix(AMBER, "#0f1a2e", ((t * 40 + i * 40) % 120) / 120))
        if a > 1.6: g.text("기억 = 원자의 배열", CX, 176, AMBER, 14, 2, "c", INK); g.shake = max(0, .7 - (a - 1.6) * 2)


# ---------------------------------------------------------------- 10
def spring(g, x0, x1, y, n, r, c=STEEL, w=3):
    p = [(x0 + (x1 - x0) * i / (n * 12) + 0, y + sin(i / 12 * 2 * pi) * r) for i in range(n * 12 + 1)]
    g.line([(a, b + 3) for a, b in p], INK, w); g.line(p, c, w)


def teach(g, t, L):
    lab(g, BG2 if L.i < 2 else "#0f1a2e", LN2 if L.i < 2 else "#182843", t)
    if L.i == 0:
        for i in range(24): a, b = i % 8, i // 8; g.oval(CX - 84 + a * 24, 72 + b * 24, 10, 10, "#ffd34d" if (a + b) % 2 else "#b9c3d0", INK)
        g.tag("금 Au", 90, 96, "#ffd34d"); g.tag("카드뮴 Cd", 392, 96, "#b9c3d0"); g.text("1932년", CX, 24, CREAM, 14, 2, "c", INK); g.tag("금-카드뮴 합금", CX, 156, AMBER, q=(L.s(0) - 1.6) / .25)
    elif L.i == 1:
        a = .22 * ease(L.q(1, 1)); g.rect(CX - 3, 70, 6, 110, STEELD); g.rect(CX - 34, 180, 68, 8, STEELD)
        L_, R_ = (CX - 110 * cos(a), 74 + 110 * sin(a)), (CX + 110 * cos(a), 74 - 110 * sin(a)); g.line([L_, R_], CREAM, 4)
        for (x, y), n, k in ((L_, "금 합금", 1), (R_, "니티놀", 0)):
            g.line([(x, y), (x - 28, y + 40)], GRAY); g.line([(x, y), (x + 28, y + 40)], GRAY); g.rect(x - 34, y + 40, 68, 5, STEEL)
            for i in range(9 if k else 2): g.oval(x - 16 + i % 3 * 16, y + 35 - i // 3 * 9, 8, 5, AMBER, INK)
            g.text(n, x, y + 50, CREAM, 11, 1, "c")
        g.tag("값", CX, 40, RED, WHITE)
    elif L.i == 2:
        q = ease((L.s(2) - 1) / 1.2); person(g, 24, 116, t, k=2, coat="#dfe6ee")
        x = CX + 50; g.rect(x - 120, 40, 240, 110, "#17303a", "#8a6d4a")
        spring(g, x - 90, x + 90, 94, 6, 26 * q + 1, STEEL); g.tag("가르칠 새 모양" if q > .05 else "곧은 철사", x, 160, AMBER)
    elif L.i == 3:
        g.rect(110, 36, 260, 150, "#59636f", INK); g.rect(130, 54, 220, 112, "#3a1712"); h = ease(L.q(3, 2.6))
        for i in range(11): flame(g, 140 + i * 20, 166, t + i * .7, .5 + .5 * h)
        g.rect(146, 92, 188, 26, STEELD, INK); spring(g, 156, 324, 105, 7, 21, mix(STEEL, ORANGE, h), 4)
        for x in (150, 322): g.rect(x, 78, 8, 54, STEEL, INK)
        g.text(f"{int(20 + 480 * h)}°C" if h < 1 else "약 500°C", 422, 92, AMBER, 14, 1, "c", INK); g.tag("단단히 묶기", 56, 92, STEEL, q=(L.s(3) - .4) / .2)
    else:
        s = L.s(4); pull = ease((s - .5) / .8); q = ease((s - 1.9) / .9); w = 70 + 120 * pull * (1 - q)
        spring(g, CX - w, CX + w, 86, 7, 24 - 14 * pull * (1 - q), mix(STEEL, ORANGE, max(0, q) * .6), 4)
        if s > 1.5: lighter(g, CX, 160, t)
        if s < 1.7: [g.arrow(CX + k * (w + 6), 86, CX + k * (w + 34), 86, RED, 5) for k in (-1, 1)]
        else: g.tag("새 기억", 400, 120, GREEN, q=(s - 2.4) / .2)


# ---------------------------------------------------------------- 11
def recipe(g, t, L):
    lab(g, t=t)
    if L.i == 1:
        u = .5 + .5 * sin(L.s(1) * 1.8 - 1.5); x = 90 + 200 * u
        g.text("니켈의 비율", 190, 78, AMBER, 11, 1, "c"); g.rect(90, 112, 200, 6, "#4a5f92"); g.oval(x, 115, 10, 10, AMBER, INK); g.text("적게", 90, 132, GRAY, 11, 1, "c"); g.text("많이", 290, 132, GRAY, 11, 1, "c")
        thermo(g, 390, 52, 108, 1 - .85 * u); g.text("깨어나는 온도", 390, 180, CREAM, 11, 1, "c"); g.dash(306, 115, 372, 115, CREAM, shift=-t * 24)
        note(g, "모양을 보여 주는 그림")
    elif L.i == 2:
        for i in range(1000):
            x, y = 34 + i % 50 * 5.6, 58 + i // 50 * 6.6
            if i != 624: g.rect(x, y, 3, 3, TEAL if i % 2 else "#a87a10")
        x, y = 34 + 24 * 5.6 + 1, 58 + 12 * 6.6 + 1; a = L.s(2) - .8
        if a > 0: g.oval(x, y, 12 + 3 * sin(t * 6), 12 + 3 * sin(t * 6), None, RED, 2); g.oval(x, y, 4, 4, WHITE); g.tag("1000개 중 1개", x, y + 18, RED, WHITE, q=a / .2)
        if L.s(2) > 2.2: g.text("약 10°C", 398, 86, AMBER, 14, 2, "c", INK); g.text("깨어나는 온도 차이", 398, 126, CREAM, 11, 1, "c"); g.shake = max(0, .6 - (L.s(2) - 2.2) * 2)
    elif L.i == 3:
        for i in range(2):
            if L.s(3) < (0, 2.0)[i]: continue
            x = 40 + i * 206; g.rect(x, 52, 194, 128, ("#24468a", "#5a2430")[i], (COLD, HOT)[i])
            if i == 0:
                for k in range(26): g.rect(x + 4 + (k * 37 - t * 40) % 186, 58 + (k * 23 + t * 20) % 116, 2, 2, WHITE)
                comet(g, x + 100, 108, .8, STEEL); g.tag("추운 하늘", x + 97, 158, COLD)
            else:
                g.oval(x + 97, 88, 17, 19, SKIN); g.rrect(x + 64, 110, 66, 66, 14, SKIN); k = 1 + .12 * abs(sin(t * 4)); hx, hy = x + 104, 128
                for s in (-1, 1): g.oval(hx + s * 4 * k, hy, 5 * k, 5 * k, RED)
                g.poly([(hx - 9 * k, hy + 2), (hx + 9 * k, hy + 2), (hx, hy + 13 * k)], RED); g.tag("체온 약 37°C", x + 97, 158, HOT)
    clue(g, L, 0, 4, "조성", GREEN)


# ---------------------------------------------------------------- 12
def fighter(g, x, y, k=1.0, c="#8b97a8"):
    """꼬리 날개가 둘인 전투기를 옆에서 (상상한 모양)"""
    p = lambda a, b: (x + a * k, y + b * k)
    g.poly([p(70, -6), p(98, -44), p(116, -44), p(112, -4)], mix(c, INK, .25)); g.poly([p(-110, 3), p(-70, -9), p(-40, -13), p(110, -10), p(120, 0), p(108, 11), p(-20, 13), p(-74, 9)], c)
    g.poly([p(-66, -10), p(-46, -24), p(-24, -23), p(-6, -12)], "#2b5a78", INK); g.poly([p(-20, 13), p(108, 11), p(60, 4), p(-30, 5)], mix(c, INK, .35))
    g.poly([p(-10, 3), p(46, 3), p(86, 26), p(60, 27)], mix(c, INK, .45)); g.rect(*p(-40, 6), 20 * k, 9 * k, INK)
    g.poly([p(64, -8), p(90, -48), p(108, -48), p(104, -8)], mix(c, WHITE, .15))


def pipes(g, gap=0, c="#9aa7b8"):
    for x, w in ((0, 232 - gap), (248 + gap, 240)): g.rect(x, 96, w, 34, c); g.rect(x, 100, w, 5, mix(c, WHITE, .5)); g.rect(x, 121, w, 9, mix(c, INK, .3))


def jet(g, t, L):
    if L.i == 0:
        g.sky((0, "#12224a"), (.5, "#4f7fb5"), (1, "#f0c9a0")); clouds(g, t, 160, "#e6edf5", 60, 4)
        q = ease(L.q(0, 1.2)); fighter(g, 560 - 320 * q, 104 + sin(t * 2) * 4, 1.25)
        for i in range(12): g.rect(395 + i * 9 + t * 90 % 9, 104 + sin(t * 2) * 4 + (i % 3 - 1) * 4, 6, 3, mix(AMBER, "#7a9cc0", i / 12)) if q >= 1 else None
        g.tag("1969년 무렵", 84, 26, AMBER, INK, 14, 1); note(g, "전투기 모양은 상상한 그림", CREAM)
    elif L.i == 1:
        lab(g, t=t); pipes(g)
        for i in range(12): x = (i * 44 + t * 120) % W; g.rect(x, 111, 14, 4, AMBER)
        for i in range(12):
            a = (t * 1.6 + i / 12) % 1; g.oval(240 + sin(i * 5) * 40 * a, 112 + (i % 2 * 2 - 1) * 60 * a, 4, 4, AMBER)
        g.tag("압력 높은 기름", 110, 62, AMBER, q=L.s(1) / .2); g.tag("여기를 이어야 한다", 330, 156, RED, WHITE, q=(L.s(1) - 1.4) / .25); g.shake = .2
    elif L.i <= 4:
        lab(g, t=t); s = L.s(2) if L.i == 2 else 99
        q = ease((s - 1.4) / .8); put = ease((s - 2.6) / 1.0); shr = ease((L.s(3) - .7) / 1.4) if L.i >= 3 else 0
        pipes(g, 10 - 10 * min(1, put) if L.i == 2 else 0)
        h = 20 + 9 * q * (1 - shr); x = 90 + 150 * put if L.i == 2 else CX; y = 113
        c = mix(COLD, HOT, shr * .7)
        if L.i == 2 and s < 2.6:
            g.rect(38, 44, 110, 128, "#24365e", STEEL); g.rect(42, 70, 102, 98, "#6fb7dc"); x = 93
            for i in range(9): g.oval(48 + i * 12, 64 - (t * 16 + i * 9) % 26, 7, 5, "#cfe8f4")
            g.tag("액체 질소", 93, 180, COLD)
        for sg in (-1, 1): g.rect(x - 34, y + (sg * h if sg < 0 else 17 + (h - 20)), 68, h - 17 + 3 if sg < 0 else 6, c, INK)
        g.rect(x - 34, y - h, 68, 2 * h, c, INK); g.rect(x - 34, y - h + 4, 68, 4, mix(c, WHITE, .5)); [g.rect(x - 26 + i * 16, y - h, 3, 2 * h, mix(c, INK, .3)) for i in range(4)]
        if L.i == 2: g.tag("넓힌다", 240, 40, AMBER, q=(s - 1.4) / .2) if s < 2.6 else g.tag("끼운다", CX, 40, AMBER, q=(s - 2.6) / .2)
        if L.i == 3:
            if 0 < shr < 1:
                for sg in (-1, 1): [g.arrow(CX - 22 + i * 22, y + sg * 74, CX - 22 + i * 22, y + sg * (h + 6), RED, 4) for i in range(3)]
            g.tag("따뜻해지면 조인다", 84, 52, HOT, q=(L.s(3) - .4) / .2); g.shake = max(0, .5 - abs(L.s(3) - 2.1) * 2)
        if L.i == 4:
            for i in range(12): g.rect((i * 44 + t * 120) % W, 111, 12, 4, AMBER) if not 200 < (i * 44 + t * 120) % W < 270 else None
            for i, (n, ok) in enumerate((("용접 불꽃", 0), ("금속의 기억", 1))):
                a = L.s(4) - .2 - i * 1.2; x = 150 + i * 190; g.tag(n, x, 164, GREEN if ok else STEEL, q=a / .2)
                if a > .3: check(g, x + 54, 170, a) if ok else (g.line([(x - 40, 162), (x + 40, 184)], RED, 4), g.line([(x + 40, 162), (x - 40, 184)], RED, 4))


# ---------------------------------------------------------------- 13
def elastic(g, t, L):
    lab(g, t=t)
    if L.i in (1, 2):
        q = ease((L.s(1) - .8) / 1.4) if L.i == 1 else 1 - ease((L.s(2) - .5) / .35)
        if L.i == 2 and L.s(2) > .85: q = .35 * np.exp(-(L.s(2) - .85) * 3) * sin(L.s(2) * 16)
        P = lat(g, 136, 188, 5, 4, 34, .3 * q, 7, HOT, .6, t); x, y = P[4][0]
        if L.i == 1: g.arrow(x - 70, y + 4, x - 14, y + 4, RED, 7); g.text("힘", x - 80, y - 4, RED, 14, 1, "c", INK); g.tag("데우지 않아도", 414, 120, AMBER, q=(L.s(1) - 1.8) / .2)
        elif L.s(2) > .5: g.tag("제자리!", 414, 120, GREEN, q=(L.s(2) - .9) / .15); g.shake = max(0, .5 - abs(L.s(2) - .9) * 2)
    elif L.i == 3:
        for i, (n, w, c, d) in enumerate((("스테인리스강", 10, STEEL, .5), ("니티놀", 230, TEAL, 2.4))):
            y = 76 + i * 56; q = ease((L.s(3) - d) / 1.1); g.text(n, 108, y + 5, CREAM, 11, 1, "r"); g.rect(120, y, 60, 22, mix(c, INK, .35)); g.rect(180, y, w * q, 22, c)
            if q >= 1: g.text("약 0.3%" if not i else "20배 넘게", 188 + w * (i == 0) if not i else 295, y + 5, CREAM if not i else INK, 11, 1, "l" if not i else "c")
        g.text("늘었다가 돌아오는 정도", 180, 56, GRAY, 9); g.dash(180, 70, 180, 166, CREAM); note(g, "진한 부분은 원래 길이, 길이는 개략 그림")
        if L.s(3) > 3.5: g.shake = max(0, .6 - (L.s(3) - 3.5) * 2)
    clue(g, L, 0, 5, "초탄성", SKY)


# ---------------------------------------------------------------- 14
def vessel(g, t, w):
    """w: 좁아진 곳의 반지름"""
    g.rect(0, 0, W, H, "#4a1420")
    f = lambda x: 52 - (52 - w) * np.exp(-((x - CX) / 74) ** 2)
    up, dn = [(x, 106 - f(x)) for x in range(0, W + 8, 8)], [(x, 106 + f(x)) for x in range(0, W + 8, 8)]
    g.poly(up + dn[::-1], "#a02c3a"); g.line(up, "#e88a90", 5); g.line(dn, "#e88a90", 5)
    b = [(x, y) for x, y in up if 150 < x < 330]; g.poly(b + [(330, 54), (150, 54)], "#e0b45c"); b = [(x, y) for x, y in dn if 150 < x < 330]; g.poly(b + [(330, 158), (150, 158)], "#e0b45c")
    v = 30 + w * 2.2
    for i in range(20):
        x = (i * 53 + t * v * (1 + i % 3 * .2)) % (W + 20) - 10; y = 106 + sin(i * 8) * (f(x) - 11)
        if f(x) > 11: g.oval(x, y, 7, 5, "#e63946", "#7a1622"); g.oval(x, y, 3, 2, "#b02532")


def mesh(g, x, y, l, r, c=STEEL):
    n = 9
    for s in (0, 1):
        for k in range(3):
            g.line([(x - l / 2 + i * l / n, y - r + (k + (i + s) % 2) * 2 * r / 3) for i in range(n + 1)], c, 2 if r > 14 else 1)


def stent(g, t, L):
    if L.i <= 2:
        op = ease((L.s(2) - 1.0) / 1.4) if L.i == 2 else 0; vessel(g, t, 14 + 32 * op)
        if L.i == 0: g.tag("좁아진 곳", CX, 178, "#e0b45c", q=(L.s(0) - .6) / .2)
        if L.i == 1:
            x = -100 + (CX + 50) * ease(L.q(1, 3)); x = min(CX - 50 + 40, x + 90); g.rect(0, 100, x + 50, 12, "#cfe0ee"); g.rect(0, 102, x + 50, 2, WHITE); mesh(g, x, 106, 90, 4, INK); g.poly([(x + 50, 100), (x + 60, 106), (x + 50, 112)], "#cfe0ee")
            g.tag("접은 그물", max(60, x), 24, STEEL, q=(L.s(1) - .6) / .2)
        if L.i == 2:
            b = ease(L.q(2, 1.0)); mesh(g, CX, 106, 130, 5 + 39 * op, CREAM)
            if b < 1: g.rect(0, 100, (CX + 60) * (1 - b), 12, "#cfe0ee")
            g.tag("스텐트", CX, 178, GREEN, INK, 14, 1, (L.s(2) - 2.6) / .2)
        note(g, "크기와 모양은 개략 그림", CREAM)
    else:
        g.rect(0, 0, W, H, "#c9586a"); g.rect(0, 150, W, 64, "#7a2436"); q = ease(L.q(3, 3))
        g.poly([(0, 50)] + [(x, 62 + 8 * sin(x / 28)) for x in range(0, W + 8, 8)] + [(W, 0), (0, 0)], "#e88a94")
        xs = []
        for i in range(7):
            k = 1 - q; x, y = 60 + i * 60 + (-10, 8, -6, 10, -8, 6, -4)[i] * k, 112 + (14, -12, 10, -14, 12, -8, 10)[i] * k
            g.rrect(x - 26, y - 44, 52, 84, 13, "#fff8e6", "#cbb98f", 2); g.rect(x - 8, y - 9, 16, 16, STEELD, INK); xs.append((x, y - 1))
        g.line([(0, xs[0][1])] + xs + [(W, xs[-1][1])], INK, 5); g.line([(0, xs[0][1])] + xs + [(W, xs[-1][1])], STEEL, 3)
        g.tag("니티놀 철사", CX, 180, STEEL, q=(L.s(3) - .8) / .2)


# ---------------------------------------------------------------- 15
def marsbg(g, t, v=0):
    g.sky((0, "#7a3b2a"), (.45, "#c9805a"), (.8, "#e8b48c"))
    for i in range(7): x = (i * 97 - t * v * .3) % (W + 140) - 70; g.poly([(x - 70, 158), (x - 18, 112 + i % 3 * 10), (x + 24, 118 + i % 2 * 12), (x + 74, 158)], "#a35638")
    g.rect(0, 156, W, 58, "#9a4a2e")
    for i in range(22): g.rect((i * 71 - t * v) % W, 162 + i * 17 % 46, 8 + i % 4 * 5, 2, "#7d3a24")


def wheel(g, x, y, r, a=0, dent=0.0, c=STEEL):
    """니티놀 용수철 그물 바퀴. dent 만큼 아래가 눌린다."""
    def f(b, k): X, Y = cos(b) * r * k, sin(b) * r * k; return x + X * (1 + dent * .12), y + min(Y, r * (1 - dent * (1 - min(1, abs(X) / (r * .8)))))
    n = 40
    for s in (-1, 1):
        for i in range(n): b = a + i * 2 * pi / n; g.line([f(b, 1), f(b + s * .3, .74)], mix(c, INK, .15), 1)
    for k, w in ((1, 3), (.74, 2)): p = [f(i * 2 * pi / 48, k) for i in range(49)]; g.line(p, c, w)
    g.oval(x, y - r * dent * .1, r * .42, r * .42, STEELD, INK)
    for i in range(6): b = a + i * pi / 3; g.line([(x, y - r * dent * .1), (x + cos(b) * r * .4, y - r * dent * .1 + sin(b) * r * .4)], CREAM, 2)


def rover(g, x, y, t, a):
    g.line([(x - 40, y - 4), (x, y - 26), (x + 40, y - 4)], STEELD, 4); g.rect(x - 38, y - 46, 76, 22, CREAM, INK); g.rect(x - 38, y - 46, 76, 5, AMBER); g.rect(x + 22, y - 78, 4, 32, STEELD); g.rect(x + 14, y - 88, 22, 12, CREAM, INK); g.rect(x + 28, y - 85, 6, 6, INK)
    for k in (-42, 0, 42): wheel(g, x + k, y, 17, a)


def mars(g, t, L):
    if L.i == 0:
        marsbg(g, t, 30); rover(g, 200, 160, t, t * 1.8); g.tag("화성", CX, 26, RED, WHITE, 14, 2, L.s(0) / .2)
        for i in range(30): g.rect((i * 67 - t * 110) % W, 90 + i * 29 % 110, 5, 1, "#f3cfae")
    elif L.i == 1:
        lab(g, t=t); q = ease(L.q(1, 1.4)); spring(g, 26, 26 + 110 * q, 106, 5, 16) if q > .1 else None; g.text("용수철", 82, 136, CREAM, 11, 1, "c"); g.arrow(152, 106, 196, 106, AMBER, 5)
        wheel(g, 300, 106, 76 * back((L.s(1) - .9) / .5), t * .5) if L.s(1) > .95 else None; g.tag("공기 없는 바퀴", 418, 170, AMBER, q=(L.s(1) - 2) / .2)
    elif L.i == 2:
        marsbg(g, L.s(2), 60); x = 420 - (L.s(2) * 80) % 520; d = max(0, 1 - abs(x - CX) / 66); d = ease(d)
        g.poly([(x - 44, 190), (x - 24, 160), (x + 6, 150), (x + 30, 164), (x + 44, 190)], "#5f2c1e", INK)
        wheel(g, CX, 124, 66, L.s(2) * 1.2, .42 * d); g.tag("움푹" if d > .3 else "둥글게", 96, 60, RED if d > .3 else GREEN, WHITE if d > .3 else INK, 14, 1); g.shake = .3 * (d > .5)
    else:
        g.rect(0, 0, W, H, "#3a4a60")
        for i in range(0, W, 60): g.rect(i, 0, 3, 150, "#2f3d50"); g.rect(i + 14, 16, 34, 6, CREAM)
        g.rect(0, 150, W, 64, "#9a4a2e")
        for i in range(12): x = i * 47 % W; g.poly([(x, 172 + i * 7 % 30), (x + 8, 162 + i * 7 % 30), (x + 18, 172 + i * 7 % 30)], "#6e3322")
        rover(g, 60 + L.s(3) * 46, 156, t, L.s(3) * 2.6); person(g, 380, 110, t, k=1, coat="#dfe6ee"); g.tag("지구의 시험장", CX, 44, AMBER, q=L.s(3) / .25)


# ---------------------------------------------------------------- 16
def close(g, t, L):
    if L.i <= 5:
        lab(g, "#101626", "#182138", t); g.text("사건 정리", CX, 12, AMBER, 14, 1, "c")
        for i, (n, a, b, c) in enumerate((("결정 구조", "원자는", "줄을 선다", AMBER), ("상변태", "온도가", "배열을 바꾼다", TEAL), ("쌍정", "이웃을 지키며", "기울어진다", GREEN), ("조성", "비율이", "온도를 정한다", ORANGE), ("초탄성", "힘만 빼도", "돌아온다", SKY))):
            q = back(L.s(i + 1) / .4)
            if q <= 0: continue
            x, y = 50 + i * 95, 38 + (1 - q) * 170; cy = y + 78
            g.rect(x - 41, y + 4, 88, 156, INK); g.rect(x - 44, y, 88, 156, NAVY, c)
            if L.i == i + 1: g.rect(x - 46, y - 2, 92, 160, None, WHITE)
            g.tag(n, x, y + 10, c)
            if i == 0: lat(g, x - 24, cy + 24, 3, 3, 16, 0, 4)
            elif i == 1: u = .5 + .5 * sin(t * 2); lat(g, x - 24 - 8 * u, cy + 24, 3, 3, 16, .3 * u, 4, mix(HOT, COLD, u))
            elif i == 2: lat(g, x - 26, cy + 28, 3, 4, 14, [.35, -.35] * 2, 3, COLD)
            elif i == 3: thermo(g, x + 16, cy - 28, 44, .5 + .4 * sin(t * 2)); g.oval(x - 16, cy - 10, 10, 10, AMBER, INK); g.oval(x - 16, cy + 14, 10, 10, TEAL, INK)
            else: w = 24 + 12 * max(0, sin(t * 5)); spring(g, x - w, x + w, cy, 5, 12, STEEL, 2)
            g.text(a, x, y + 122, CREAM, 11, 1, "c"); g.text(b, x, y + 137, CREAM, 11, 1, "c")
    elif L.i == 6:
        lab(g, t=t); h = {(2, 2): RED, (1, 2): AMBER, (3, 2): AMBER, (2, 1): AMBER, (2, 3): AMBER}; a = .25 * sin(t * 1.5)
        P = lat(g, 174 - a * 50, 172, 4, 4, 33, a, 8, "#4a5f92", 0, t, None, h, False)
        for b in ((1, 2), (3, 2), (2, 1), (2, 3)): g.line([P[2][2], P[b[1]][b[0]]], AMBER, 4)
        for b in h: g.oval(*P[b[1]][b[0]], 8, 8, h[b], INK)
        g.tag("기억의 정체: 이웃", CX, 184, RED, WHITE, q=(L.s(6) - 1.4) / .25)
    else:
        room(g, t); q = ease(L.q(7, 1.2)); strip(g, CX, 140, q, 10, 36, mix(STEEL, ORANGE, 1 - q))
        g.tag("사건 파일 004  종결", CX, 174, RED, WHITE, 14, 1, L.s(7) / .3)


SCENES = {"open": open_, "title": title, "search": search, "sound": sound, "crystal": crystal, "phase": phase, "twin": twin, "slip": slip, "solve": solve, "teach": teach, "recipe": recipe, "jet": jet, "elastic": elastic, "stent": stent, "mars": mars, "close": close}
MOOD = {"open": "dread", "title": "title", "search": "mystery", "sound": "mystery", "crystal": "pulse", "phase": "pulse", "twin": "mystery", "slip": "tense", "solve": "tense", "teach": "mystery", "recipe": "pulse", "jet": "tense", "elastic": "pulse", "stent": "hope", "mars": "hope", "close": "hope"}
EVENTS = [("open", 3, 1.4, "snap"), ("open", 4, 0, "boom"), ("open", 5, .8, "ding"), ("open", 6, 1.0, "snap"), ("open", 6, 2.0, "ding"),
          ("search", 0, 0, "static"), ("search", 1, 2, "ding"), ("search", 2, 0, "static"), ("search", 4, 1.6, "boom"), ("search", 5, 1.8, "boom"),
          ("sound", 1, 1.65, "snap"), ("sound", 2, .85, "ding"), ("sound", 3, lambda d: d * .5 + .45, "snap"), ("sound", 4, lambda d: d * .5 + .45, "ding"), ("sound", 5, .3, "ding"),
          ("crystal", 0, 0, "boom"), ("crystal", 2, 2, "ding"), ("crystal", 3, 1.2, "snap"), ("crystal", 3, 2.5, "ding"), ("crystal", 4, 0, "snap"), ("crystal", 4, 1.5, "snap"),
          ("phase", 0, 0, "boom"), ("phase", 1, 2, "ding"), ("phase", 2, .5, "creak"), ("phase", 3, 0, "static"), ("phase", 4, 1.6, "ding"),
          ("twin", 0, 0, "boom"), ("twin", 1, 1.8, "ding"), ("twin", 3, 1.6, "ding"), ("twin", 4, .4, "creak"), ("slip", 1, .4, "creak"), ("slip", 1, 1.6, "snap"), ("slip", 2, 1.6, "boom"), ("slip", 3, .3, "snap"), ("slip", 3, 1.7, "ding"), ("slip", 4, 3.6, "creak"),
          ("solve", 0, 0, "static"), ("solve", 2, .8, "creak"), ("solve", 3, 2.6, "ding"), ("solve", 4, 1.6, "boom"), ("teach", 0, 1.6, "ding"), ("teach", 1, .8, "creak"), ("teach", 3, 2.6, "ding"), ("teach", 4, 2.8, "ding"),
          ("recipe", 0, 0, "boom"), ("recipe", 2, .8, "snap"), ("recipe", 2, 2.2, "boom"), ("recipe", 3, 0, "snap"), ("recipe", 3, 2, "snap"),
          ("jet", 0, 0, "static"), ("jet", 2, 1.4, "creak"), ("jet", 2, 2.6, "snap"), ("jet", 3, 2.1, "boom"), ("jet", 4, 1.4, "ding"),
          ("elastic", 0, 0, "boom"), ("elastic", 1, .8, "creak"), ("elastic", 2, .85, "ding"), ("elastic", 3, 3.5, "boom"), ("stent", 0, .6, "snap"), ("stent", 2, 1.0, "creak"), ("stent", 2, 2.6, "ding"), ("stent", 3, .8, "ding"),
          ("mars", 0, 0, "boom"), ("mars", 1, .95, "ding"), ("mars", 3, 0, "snap"), ("close", 1, 0, "ding"), ("close", 2, 0, "ding"), ("close", 3, 0, "ding"), ("close", 4, 0, "ding"), ("close", 5, 0, "ding"), ("close", 6, 1.4, "boom"), ("close", 7, 0, "boom")]


def thumb(g):
    """썸네일. 왼쪽 위 320x180 만 쓴다."""
    lab(g, "#101a33", "#1a2748"); g.oval(212, 176, 86, 60, "#3a2411"); g.oval(212, 176, 60, 42, "#7a4312")
    a = [(14 + i * 19, 122 + (18 if i % 2 else -18)) for i in range(8)] + [(166, 122)]
    for c, w, d in ((INK, 9, 4), (STEEL, 7, 0)): g.line([(x, y + d) for x, y in a], c, w)
    for c, w, d in ((INK, 9, 4), (ORANGE, 7, 0), (AMBER, 2, -2)): g.line([(164, 122 + d), (308, 122 + d)], c, w)
    flame(g, 222, 180, .3, 1.6); g.arrow(262, 104, 304, 104, AMBER, 4)
    g.text("기억하는", 10, 6, WHITE, 14, 3, edge=INK); g.text("금속", 10, 52, AMBER, 14, 3, edge=INK)
