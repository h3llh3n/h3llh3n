"""비트 플립 편의 장면. 색 약속: 전자 하늘색, 알파 입자 주황, 중성자 흰색, 1 은 노랑, 0 은 파랑. 화면 글자는 영어만 쓴다."""
from ..px import *
from .comet_art import CX, FL, cos, lab, pi, sin
from .nitinol_art import BG2, LN2
from .ozone_art import note
from .pioneer_art import VOID, check, earth, paper, photon, probe, space, stamp as ink

ONE, ZERO, EL, ALPHA = AMBER, "#4a6fb5", SKY, ORANGE
CER, ROCK = "#d8cbb4", ["#5b4a3c", "#6d5a48", "#4c3f36", "#7d6a55"]


def stamp(g, s, x, y, a, c=RED, k=2):
    """뒤 그림이 비치지 않는 도장"""
    if a > 0:
        n = k if a > .1 else k + 1; w = g.width(s, 14, n) + 16
        g.rect(x - w / 2, y - 5, w, 15 * n + 10, INK)
    ink(g, s, x, y, a, c, k)


def clue(g, L, i, n, s, c=AMBER):
    a, q = L.s(i), ease((L.t - L.at[i + 1] + .3) / .3)
    if a < 0: return
    if a < .18: g.shake, g.flash = 1, .5 - a * 2.5
    if q < 1: g.tag(f"CLUE {n}  {s}", CX, 70 - q * 30, c, INK, 14, 2, a / .15)
    else: g.text(f"CLUE {n}  {s}", 10, 5, c, 9, 1, "l", INK)


def bit(g, x, y, v, k=2, c=None, box=True):
    c = c or (ONE if v else ZERO)
    w = 9 * k
    if box: g.rect(x - w / 2 - 2, y - 2, w + 4, 15 * k + 4, INK, c)
    g.text(str(v), x + 1, y + 1, c, 14, k, "c")


def bucket(g, x, y, w, h, q, t=0, c=STEEL, dots=True):
    """전자를 담는 양동이. x 가운데, y 위"""
    q, b = max(0, min(1, q)), w * .36
    g.poly([(x - w / 2, y), (x + w / 2, y), (x + b, y + h), (x - b, y + h)], "#0c1226")
    if q > .02:
        yy = y + h * (1 - q * .88); a = w / 2 - (w / 2 - b) * (yy - y) / h
        g.poly([(x - a, yy), (x + a, yy), (x + b, y + h), (x - b, y + h)], "#1f4f86")
        g.rect(x - a, yy, 2 * a, max(1, h // 24), EL)
        if dots:
            for i in range(int(w * h * q / 150) + 1):
                u, v = (i * .618) % 1, (i * .755 + i * i * .131 + .1) % 1
                g.rect(x + (u - .5) * 2 * b * .85 + sin(t * 3 + i) * 1.5, yy + 4 + v * (y + h - yy - 7), 2, 2, "#cfe8ff")
    g.line([(x - w / 2, y), (x - b, y + h), (x + b, y + h), (x + w / 2, y)], c, 2 if w > 24 else 1)


def electron(g, x, y, r=3):
    g.oval(x, y, r, r, EL, "#cfe8ff"); g.rect(x - r / 2, y, r, 1, INK)


def alpha(g, x, y, r=5):
    """양성자 둘, 중성자 둘"""
    for a, b, c in ((-1, -1, RED), (1, 1, RED), (1, -1, STEEL), (-1, 1, STEEL)): g.oval(x + a * r * .62, y + b * r * .62, r * .8, r * .8, c, INK if r > 4 else None)


def neutron(g, x, y, r=4):
    g.oval(x, y, r, r, WHITE, GRAY); g.rect(x - r * .5, y - r * .5, 2, 2, "#cfd8e6")


def chip(g, x, y, k=1.0, c="#232a3c", glow=None, name=""):
    w, h = 60 * k, 30 * k
    for i in range(6):
        for s in (-1, 1): g.rect(x - w / 2 + (i + .5) * w / 6 - 2 * k, y + s * h / 2 - (6 * k if s < 0 else 0), 4 * k, 6 * k, STEEL)
    if glow: g.rect(x - w / 2 - 3, y - h / 2 - 3, w + 6, h + 6, None, glow)
    g.rect(x - w / 2, y - h / 2, w, h, c, INK); g.rect(x - w / 2, y - h / 2, w, 2, mix(c, WHITE, .3)); g.oval(x - w / 2 + 6 * k, y, 2 * k, 2 * k, INK)
    if name: g.text(name, x + 3, y - 7, CREAM, 11, 1, "c")


def pc(g, x, y, t, s="", c=AMBER, k=1):
    g.rect(x - 52, y, 104, 74, "#c9c2ae", INK); g.rect(x - 45, y + 6, 90, 56, "#0a1a16", INK)
    g.rect(x - 14, y + 74, 28, 7, "#a49c86"); g.rect(x - 34, y + 81, 68, 5, "#c9c2ae")
    for i in range(0, 54, 4): g.rect(x - 44, y + 8 + i, 88, 1, "#0f2620")
    g.text(s, x, y + 24, c, 14, k, "c")


def hall(g, t, dark=True):
    """선거 날 밤의 사무실"""
    g.sky((0, "#141a33"), (.6, "#24304f"), (1, "#30405f"))
    for x in (30, 380):
        g.rect(x, 26, 70, 76, INK); g.rect(x + 4, 30, 62, 68, "#0c1330")
        for i in range(12): g.rect(x + 8 + i * 37 % 54, 66 + i * 13 % 28, 3, 3, AMBER if (i + int(t)) % 5 else "#6b5a2a")
        g.rect(x + 33, 26, 3, 76, INK); g.rect(x, 62, 70, 3, INK)
    g.rect(0, 160, W, 52, "#5b4030"); g.rect(0, 160, W, 4, "#7a5842")


def card(g, x, y, c=CREAM):
    g.rect(x + 2, y + 2, 44, 26, INK); g.rect(x, y, 44, 26, c, GRAY); g.rect(x, y + 5, 44, 6, "#3a3f4d"); g.rect(x + 5, y + 17, 20, 2, GRAY)


def digits(n): return f"{int(n):,}"


# ---- 장면
def open_(g, t, L):
    if L.i <= 1:
        hall(g, t); pc(g, CX, 74, t, "COUNTING" if L.i == 0 else "ERROR?", TEAL if L.i == 0 else (RED if int(t * 5) % 2 else AMBER))
        for i in range(4): card(g, 70 + i * 7, 150 - i * 4); card(g, 350 + i * 7, 150 - i * 4)
        if L.i == 0:
            g.text("May 18, 2003"[:int(t * 14)], CX, 12, CREAM, 14, 2, "c", INK); g.tag("Belgium", CX, 50, AMBER, q=(t - 1.6) / .25)
        else:
            g.tag("Schaerbeek, Brussels", CX, 18, AMBER, q=(L.s(1) - .3) / .25)
            if L.s(1) > 2.4: g.glitch = max(0, .6 - (L.s(1) - 2.4)); g.shake = g.glitch
    elif L.i == 2:
        lab(g, "#151a30", "#1f2745", t)
        q = ease(L.q(2, 1.6)); r = ease((L.s(2) - 1.2) / 1.6)
        g.text("Whole list", 60, 134, CREAM, 11, 1); g.rect(60, 152, 130 * q, 22, TEAL)
        g.text("One candidate", 60, 64, CREAM, 11, 1); g.rect(60, 82, 340 * r, 22, RED)
        if r > .98: stamp(g, "IMPOSSIBLE", 300, 134, L.s(2) - 2.8, RED, 2)
        note(g, "Not to scale")
    elif L.i == 3:
        lab(g, "#151a30", "#1f2745", t); pc(g, 360, 52, t, "READING" if L.q(3, 2.4) < 1 else "NEW TOTAL", TEAL if L.q(3, 2.4) < 1 else AMBER)
        for i in range(6): x = (t * 150 + i * 60) % 360 - 50; card(g, x, 88) if x < 268 else None
        g.rect(276, 78, 36, 46, "#4a5568", INK); g.rect(276, 98, 36, 4, INK)
        g.tag("Voting cards", 130, 146, CREAM)
    elif L.i == 4:
        lab(g, "#1d1220", "#2a1a2c", t); q = min(1, L.s(4) / 1.8)
        g.text(digits(4096 * ease(q)), CX, 62, AMBER, 14, 5, "c", INK); g.text("extra votes", CX, 156, CREAM, 14, 2, "c", INK)
        if q >= 1: g.shake = max(0, .9 - (L.s(4) - 1.8) * 2.5); g.flash = max(0, .4 - (L.s(4) - 1.8) * 2)
    else:
        hall(g, t); pc(g, CX, 74, t, "4,096", RED, 2); g.light(CX, 108, 74 + 4 * sin(t * 2), .15)
        if L.s(5) > 1.6: g.text("?", 392, 60 + abs(sin(t * 5)) * 5, AMBER, 14, 5, "c", INK)


def title(g, t, L):
    g.rect(0, 0, W, H, INK)
    for i in range(20):
        x = 12 + i * 24
        for j in range(12):
            y = (j * 24 + t * (14 + i % 3 * 5) + i * 7) % 290 - 16
            g.text(str((i * 7 + j * 3 + int(t * 2 + i) // 3) % 2), x, y, "#1c2c55" if (i + j) % 4 else "#28457d", 14, 1, "c")
    g.rect(CX - 178, 38, 356, 210, INK)
    g.text("Engineering Case Files", CX, 44, TEAL, 14, 2, "c")
    g.rect(CX - 150 * ease(t / .5), 84, 300 * ease(t / .5), 2, AMBER)
    if t > .35: g.text("Who Flipped", CX, 100, CREAM, 14, 4 if g.width("Who Flipped", 14, 4) < 350 else 3, "c", "#5a1420")
    if t > .9: g.text("the Bit?", CX, 158, AMBER, 14, 4, "c", "#5a1420")
    if t > 1.6: g.tag("005  Semiconductors: Soft Errors", CX, 226, RED, WHITE, q=(t - 1.6) / .25)
    g.glitch = max(0, .7 - t) + max(0, .35 - abs(t - 1.0)) * .9 + (.3 if int(t * 7) % 19 == 0 else 0)
    g.flash = max(0, .6 - t * 2)


BASE = 300                                              # 보기로 든 수
ROW = [int(c) for c in f"{BASE:013b}"]


def row(g, y, bits, hot=None, t=0, lab_=True, n=13):
    """13자리. 오른쪽 끝이 1의 자리"""
    for i, v in enumerate(bits):
        if 12 - i >= n: continue
        x = 36 + i * 34
        bit(g, x, y, v, 2, RED if i == hot and int(t * 6) % 2 else None)
        if lab_: g.text(digits(2 ** (12 - i)), x, y + 40, RED if i == hot else GRAY, 9, 1, "c")


def bits_(g, t, L):
    lab(g, t=t)
    if L.i <= 1:
        if L.i == 1:
            row(g, 84, ROW, None, t, False); g.text(f"= {BASE}", CX, 140, CREAM, 14, 2, "c", INK) if L.s(1) > 1.6 else None
            note(g, "An example number")
        clue(g, L, 0, 1, "THE BIT")
        return
    if L.i == 2:
        n = min(4, 1 + int(max(0, L.s(2) - L.d(2) * .5) / (L.d(2) * .11)))
        for i in range(n):
            x = 372 - i * 88; v = 2 ** i
            for k in range(v): g.rect(x - 14 + k % 4 * 8, 136 - k // 4 * 8, 6, 6, ONE)
            g.text(str(v), x, 150, AMBER, 14, 2, "c", INK)
            if i: g.arrow(x + 62, 60, x + 24, 60, TEAL, 2); g.text("x2", x + 43, 40, TEAL, 11, 1, "c")
    elif L.i == 3:
        q = L.q(3, L.d(3) * .6); n = 4 + int(q * 9.01)
        row(g, 66, [0] * 13, 0 if n >= 13 else None, t, True, n)
        if n >= 13: g.text("13th place = 4,096", CX, 140, AMBER, 14, 2, "c", INK); g.shake = max(0, .6 - (L.s(3) - L.d(3) * .6) * 2)
    elif L.i == 4:
        f = L.s(4) > L.d(4) * .42; b = [1 if f else 0] + ROW[1:]
        row(g, 60, b, 0, t); s = L.s(4) - L.d(4) * .42
        g.text(digits(BASE + 4096 * (ease(s / .7) if f else 0)), CX, 132, RED if f else CREAM, 14, 3, "c", INK)
        if f: g.flash = max(0, .5 - s * 2); g.shake = max(0, .9 - s * 2); sparks(g, 36, 76, s, 18, 4, 90); g.tag("+4,096", 400, 146, RED, WHITE, 11, 1, (s - .6) / .2)
        note(g, "An example number")
    elif L.i == 5:
        for i, (s, x) in enumerate((("Computer", 130), ("Software", 350))):
            g.rect(x - 70, 44, 140, 120, INK, "#4a5f92"); g.text(s, x, 50, CREAM, 11, 1, "c")
            if i == 0: chip(g, x, 98, 1.3)
            else:
                for k in range(6): g.rect(x - 48, 74 + k * 8, 30 + k * 37 % 60, 3, TEAL if (k + int(t * 6)) % 6 else WHITE)
            check(g, x - 38, 142, (L.s(5) - 1 - i * 1.1) / .4)
            if L.s(5) > 1.4 + i * 1.1: g.text("No fault", x - 14, 141, GREEN, 11)
        glasslens(g, 130 + 220 * ease((L.s(5) - .8) / 1.2), 96 + sin(t * 3) * 6, 18)
    else:
        f = L.s(6) > L.d(6) * .6; s = L.s(6) - L.d(6) * .6
        bit(g, CX, 50, 1 if f else 0, 6)
        g.tag("By itself?", CX, 160, RED, WHITE, 14, 1, s / .25)
        if f: g.flash = max(0, .5 - s * 2); g.glitch = max(0, .6 - s)
    clue(g, L, 0, 1, "THE BIT")


def grid(g, t, x0, y0, nx, ny, w, h, hot=None, q=0, seed=3):
    rng = np.random.default_rng(seed)
    for j in range(ny):
        for i in range(nx):
            v = rng.random() > .5
            if (i, j) == hot: v = q
            bucket(g, x0 + i * (w + 10), y0 + j * (h + 14), w, h, .85 * v, t + i, AMBER if (i, j) == hot else STEEL, w > 14)


def cell(g, t, L):
    lab(g, "#0e1c30", "#16294a", t)
    if L.i <= 1:
        if L.i == 1:
            chip(g, CX, 106, 3.2, name=""); g.text("DRAM", CX, 90, CREAM, 14, 2, "c")
            for i in range(10): bit(g, 30 + (i * 42 + t * 26) % 420, 172, i * 5 % 3 % 2, 1, None, False)
    elif L.i == 2:
        bucket(g, CX, 62, 96, 110, .85 * ease(L.s(2) / L.d(2) * 1.1), t)
        for i in range(6): a = (t * 1.4 + i / 6) % 1; electron(g, CX + sin(i * 9) * 26, 16 + a * 54, 3)
        g.tag("1 cell", 110, 100, CREAM); g.arrow(140, 110, 184, 110, CREAM, 2); g.tag("Electrons", 370, 40, EL)
    elif L.i == 3:
        s = L.s(3); bucket(g, 150, 50, 84, 96, .86 if s > .2 else 0, t); bucket(g, 330, 50, 84, 96, 0, t)
        if s > .4: g.text("Full", 150, 156, EL, 14, 2, "c", INK)
        if s > L.d(3) * .55: g.text("Empty", 330, 156, GRAY, 14, 2, "c", INK)
    elif L.i == 4:
        k = ease(L.q(4, 2.6)); w = 34 - 24 * k
        nx, ny = int(W / (w + 10)) + 1, int(200 / (w * 1.1 + 14)) + 1
        grid(g, t, 10, 20, nx, ny, w, w * 1.1)
        g.rect(CX - 100, 78, 200, 44, INK, AMBER); g.text("Billions", CX, 84, AMBER, 14, 2, "c")
    else:
        f = max(0, L.s(5) - L.d(5) * .15); q = min(1, f / 1.0) if L.i == 5 else 1
        grid(g, t, 66, 36, 7, 3, 44, 38, (3, 1), q)
        g.rect(66 + 3 * 54 - 27, 36 + 52 - 5, 54, 48, None, RED if int(t * 5) % 2 else AMBER)
        if L.i == 5:
            for i in range(7):
                a = (f * 2 - i * .12)
                if 0 < a < 1: electron(g, CX - 100 + 88 * a + i * 2, 4 + 84 * a, 2)
            if L.s(5) > L.d(5) * .6: g.tag("Nothing is broken", CX, 184, GREEN)
        else: stamp(g, "SOFT ERROR", CX, 84, L.s(6) - .9, RED, 3) if L.s(6) > .9 else None
    clue(g, L, 0, 2, "ELECTRIC CHARGE", EL)


def bench(g, t):
    g.sky((0, "#1a2136"), (1, "#33405c")); g.rect(0, 156, W, 56, "#4a5568"); g.rect(0, 156, W, 3, STEEL)
    g.rect(24, 40, 120, 80, "#26304a", INK); g.rect(336, 40, 120, 80, "#26304a", INK)
    for i in range(12): g.rect(34 + i % 6 * 18, 50 + i // 6 * 30, 10, 18, [TEAL, AMBER, RED, GRAY][i * 7 % 4]); g.rect(346 + i % 6 * 18, 50 + i // 6 * 30, 10, 18, [GRAY, TEAL, AMBER][i * 5 % 3])


def intel(g, t, L):
    if L.i == 0:
        lab(g, BG2, LN2, t); q = ease(L.q(0, 1.4))
        g.line([(60, 110), (420, 110)], GRAY, 2); x = 400 - 270 * q
        for a, s in ((130, "1970s"), (400, "2003")): g.rect(a - 1, 102, 3, 17, CREAM); g.text(s, a, 126, CREAM, 14, 2, "c", INK)
        g.poly([(x - 7, 84), (x + 7, 84), (x, 98)], RED)
    elif L.i == 1:
        bench(g, t); chip(g, CX, 116, 2.4); g.tag("Intel, late 1970s", CX, 24, AMBER, q=L.s(1) / .25)
        if L.s(1) > 1.4: g.text("?", CX, 90 + abs(sin(t * 5)) * 4, AMBER, 14, 3, "c", INK)
    elif L.i == 2:
        lab(g, t=t); h = L.d(2) * .55; b = [1, 0, 1, 1, 0, 0, 1, 0]
        if L.s(2) < h:
            k = int(L.s(2) * 1.6) * 5 % 8; b[k] ^= 1
            for i, v in enumerate(b): bit(g, 92 + i * 42, 70, v, 2, RED if i == k else None)
            g.text("ERROR", CX, 130, RED, 14, 2, "c", INK); g.glitch = .25 if int(L.s(2) * 1.6 * 4) % 4 == 0 else 0
        else:
            for i, v in enumerate(b): bit(g, 92 + i * 42, 70, v, 2)
            g.text("Same chip: OK", CX, 130, GREEN, 14, 2, "c", INK)
    elif L.i == 3:
        bench(g, t); person(g, 130, 66, t, False, 2, "#5a4a3c", "#3a2a1c", True, 1); person(g, 270, 66, t + 1.3, False, 2, "#3c5a5a", "#1c1c22", False, -1)
        g.tag("Timothy May", 170, 164, CREAM); g.tag("Murray Woods", 312, 164, CREAM); note(g, "Illustration, not an actual likeness")
    else:
        lab(g, t=t); q = ease((L.s(4) - 1.4) / 1.0); a = 34 * q
        g.rect(CX - 90, 116 + a * .6, 180, 34, CER, INK); g.rect(CX - 34, 100 - a * .2, 68, 14, "#2c6f77", INK); g.rect(CX - 90, 66 - a, 180, 30, mix(CER, WHITE, .2), INK)
        if L.s(4) < 1.6: check(g, CX - 8, 101, 1)
        if q > .9:
            c = RED if int(t * 5) % 2 else AMBER
            g.rect(CX - 94, 62 - a, 188, 38, None, c); g.rect(CX - 94, 112 + a * .6, 188, 42, None, c); g.tag("Package", 390, 34, RED, WHITE); g.tag("Chip: fine", 390, 94, GREEN)


def section(g, t, x, y, k=1.0):
    """포장 속의 칩을 옆에서 자른 그림"""
    g.rect(x - 120 * k, y - 48 * k, 240 * k, 26 * k, CER, INK); g.rect(x - 120 * k, y + 14 * k, 240 * k, 34 * k, CER, INK)
    g.rect(x - 120 * k, y - 22 * k, 26 * k, 36 * k, CER); g.rect(x + 94 * k, y - 22 * k, 26 * k, 36 * k, CER)
    g.rect(x - 94 * k, y - 22 * k, 188 * k, 36 * k, "#0b1020"); g.rect(x - 60 * k, y, 120 * k, 14 * k, "#2c6f77", INK); g.rect(x - 60 * k, y, 120 * k, 2, TEAL)


DOTS = [(-100, -36), (-62, -30), (-30, -40), (4, -32), (40, -38), (76, -30), (104, -40), (-104, 2), (106, 4), (-80, 30), (-20, 34), (50, 28), (92, 36)]


def package(g, t, L):
    lab(g, "#151a26", "#1e2638", t)
    if L.i == 0:
        q = ease(L.q(0, 1.6)); section(g, t, CX, 106, 1.5); g.rect(CX - 200, 20, 400, 14 + 40 * 0, "#151a26")
        g.tag("Ceramic package", CX, 14, CER); g.text("Chip", CX, 110, WHITE, 11, 1, "c", INK)
    elif L.i == 1:
        section(g, t, CX, 106, 1.5); n = int(len(DOTS) * min(1, L.s(1) / 2))
        for i, (a, b) in enumerate(DOTS[:n]): g.oval(CX + a * 1.5, 106 + b * 1.5, 4, 4, GREEN if i % 3 else "#c6f36a", "#234a1c"); g.oval(CX + a * 1.5, 106 + b * 1.5, 6 + int(t * 4 + i) % 3, 6 + int(t * 4 + i) % 3, None, GREEN)
        g.tag("Uranium", 170, 12, GREEN, q=(L.s(1) - 1.4) / .2); g.tag("Thorium", 310, 12, "#c6f36a", q=(L.s(1) - 2.0) / .2)
    elif L.i <= 3:
        g.sky((0, "#5a7ba8"), (.5, "#c9b48a"), (1, "#d8c090")); g.poly([(0, 130), (0, 70), (60, 46), (120, 74), (190, 50), (260, 86), (340, 60), (420, 92), (W, 70), (W, 130)], "#8a5f45")
        g.rect(0, 118, W, 94, "#a9805a")
        g.poly([(110, 118), (150, 118), (210, 150), (330, 160), (W, 186), (W, 212), (300, 190), (170, 172)], "#4f8f86")
        for i in range(18): a = (i / 18 + t * .06) % 1; g.rect(130 + a * 340, 124 + a * 66 + sin(i * 5) * 5, 8, 1, "#8fd0c4")
        g.poly([(50, 118), (80, 76), (110, 118)], "#5a4030"); g.rect(70, 98, 20, 20, INK); g.rect(66, 94, 28, 4, "#7a5842")
        g.rect(340, 104, 90, 48, "#8d99ae", INK); g.rect(352, 84, 12, 22, "#6b7789", INK); g.rect(376, 90, 12, 16, "#6b7789", INK)
        for i in range(4): g.rect(350 + i * 20, 118, 10, 10, AMBER)
        for i in range(3): a = (t * .4 + i / 3) % 1; g.oval(358 + a * 16, 78 - a * 30, 5 + 5 * a, 4 + 4 * a, "#b9b4ac")
        g.tag("Old uranium mine", 86, 48, GREEN, q=(L.s(2) - L.d(2) * .55) / .2); g.tag("Ceramic factory", 386, 58, CER); g.tag("Green River, Colorado", CX - 10, 14, AMBER, q=(L.s(2) - 1) / .2)
        if L.i == 3:
            for i in range(14):
                a = (i / 14 + t * .16) % 1; x, y = (110 + a * 250, 122 + a * 44) if a < .85 else (322 + (a - .85) * 300, 160 - (a - .85) * 200)
                g.oval(x, y + sin(i * 4) * 4, 3, 3, GREEN, "#234a1c")
        note(g, "Illustration", CREAM)
    else:
        section(g, t, CX, 106, 1.5)
        for i, (a, b) in enumerate(DOTS): g.oval(CX + a * 1.5, 106 + b * 1.5, 4, 4, GREEN, "#234a1c")
        for i, (a, b) in enumerate(DOTS[:7]):
            q = (t * 1.5 + i * .37) % 1; x0, y0 = CX + a * 1.5, 106 + b * 1.5; x1, y1 = CX + a * .7, 108
            x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q; g.line([(x0 + (x - x0) * .6, y0 + (y - y0) * .6), (x, y)], ALPHA, 2); g.oval(x, y, 3, 3, ALPHA, AMBER)
            if q > .88: g.oval(x1, y1, 7, 7, WHITE)
        g.shake = .25 if int(t * 6) % 4 == 0 else 0


def silicon(g, t, y=70):
    g.rect(0, y, W, FL - y, "#153c44"); g.rect(0, y, W, 2, TEAL)
    for j in range(5):
        for i in range(21): g.oval(12 + i * 23 + j % 2 * 11, y + 20 + j * 26, 4, 4, "#215a63")


def track(g, t, x0, y0, x1, y1, q, seed=0, n=40, top=40):
    x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q
    g.line([(x0, y0), (x, y)], mix(ALPHA, INK, .3), 2)
    rng = np.random.default_rng(seed)
    for i in range(int(n * q)):
        a, r = i / n, rng.uniform(4, 22); th = rng.uniform(0, 6.28); d = min(1, (q - a) * 4)
        X, Y = x0 + (x1 - x0) * a + cos(th) * r * d, y0 + (y1 - y0) * a + sin(th) * r * d
        if Y > top + 4: electron(g, X, Y, 2)
    return x, y


def ion(g, t, L):
    lab(g, "#1a1420", "#261c30", t)
    if L.i == 1:
        s = L.s(1); g.oval(90, 100, 34, 34, GREEN, "#234a1c", 2); g.text("U", 90, 86, INK, 14, 2, "c")
        q = min(1, max(0, (s - L.d(1) * .3) / .8)); x = 124 + 190 * back(q); alpha(g, x, 100, 9 + 9 * q)
        if q < 1: g.line([(110, 100), (x - 14, 100)], ALPHA, 2)
        g.tag("Alpha particle", 316, 44, ALPHA, q=(s - L.d(1) * .3) / .2)
        if s > L.d(1) * .55: g.text("2 protons", 356, 84, RED, 11, 1, "l", INK)
        if s > L.d(1) * .7: g.text("2 neutrons", 356, 104, STEEL, 11, 1, "l", INK)
    elif L.i == 2:
        s = L.s(2); h = L.d(2) * .42
        if s < h:
            g.rect(300, 40, 5, 140, CREAM); x = min(292, 60 + s * 300); alpha(g, x, 106, 10)
            if x >= 292: g.shake = max(0, .5 - (s - .78) * 2); g.tag("Stopped", 380, 96, GREEN)
            g.tag("Paper", 302, 18, CREAM)
        else:
            section(g, t, CX, 106, 1.5); g.oval(CX - 20, 58, 6, 6, GREEN, "#234a1c"); a = (s * 2) % 1; alpha(g, CX - 20 + 8 * a, 64 + 40 * a, 4)
            g.tag("Right next to the chip", CX, 12, RED, WHITE, q=(s - h) / .2)
    elif L.i in (3, 4):
        silicon(g, t); q = ease(L.q(3, L.d(3) * .8)) if L.i == 3 else 1
        x, y = track(g, t, 60, 30, 400, 190, q, 2, 80, 70); alpha(g, x, y, 7)
        if L.i == 3: g.tag("Silicon", 430, 78, TEAL)
        else: g.rect(CX - 128, 18, 256, 50, INK, EL); g.text(f"{digits(ease(L.q(4, L.d(4) * .7)) * 1e6)}+", CX, 20, EL, 14, 2, "c"); g.text("free electrons", CX, 55, CREAM, 9, 1, "c")
    elif L.i == 5:
        silicon(g, t, 40); q = ease(L.q(5, .8)); track(g, t, 80, 6, 390, 150, q, 5, 40)
        f = min(1, max(0, L.s(5) - .7) / (L.d(5) * .45)); bucket(g, CX, 84, 74, 84, .9 * f, t, AMBER if f >= 1 else STEEL)
        for i in range(8):
            a = (t * 1.6 + i / 8) % 1
            if .05 < f < 1: electron(g, CX + (i - 3.5) * 22 * (1 - a), 60 + 40 * a, 2)
        if f >= 1: g.text("0", 356, 90, GRAY, 14, 3, "c", INK); g.arrow(380, 114, 404, 114, RED, 3); g.text("1", 430, 90, ONE, 14, 3, "c", INK); g.flash = max(0, .4 - (L.s(5) - .7 - L.d(5) * .45) * 2)
        note(g, "Simplified. Which state counts as 1 depends on the chip.", CREAM)
    clue(g, L, 0, 3, "IONIZATION", ALPHA)


def fix(g, t, L):
    lab(g, "#101d2a", "#182b3d", t)
    if L.i == 0:
        g.rect(80, 40, 320, 124, "#7a5842", INK); g.rect(86, 46, 308, 112, "#b08a5c")
        for x, y, s, c in ((122, 80, "Errors", RED), (CX, 130, "Package", CER), (360, 80, "Uranium", GREEN)): g.tag(s, x, y, c)
        g.line([(136, 98), (222, 132)], RED, 2); g.line([(260, 132), (350, 98)], RED, 2); stamp(g, "SOLVED", CX, 60, L.s(0) - 1.2, GREEN, 2) if L.s(0) > 1.2 else None
    elif L.i == 1:
        s = L.s(1); section(g, t, CX, 112, 1.5)
        for i, (a, b) in enumerate(DOTS):
            if s < i * .13 + .3: g.oval(CX + a * 1.5, 112 + b * 1.5, 4, 4, GREEN, "#234a1c")
        g.tag("Purer materials", 130, 12, CER, q=(s - .4) / .2)
        q = ease((s - L.d(1) * .5) / .6)
        if q > 0: g.rect(CX - 92 * q, 101, 184 * q, 9, AMBER, INK); g.tag("Shielding layer", 290, 12, AMBER, q=q)
    elif L.i == 2:
        q = ease(L.q(2, 1.4)); g.rect(90, 36, 300, 134, INK, "#4a5f92"); g.text("Errors", 90, 20, GRAY, 9)
        n = max(2, int(60 * q)); g.line([(94 + i * 4.9, 50 + 92 * (1 / (1 + np.exp(-(i - 26) / 4))) + sin(i * 1.7) * 3) for i in range(n)], RED, 3)
        if L.s(2) > 1.4: stamp(g, "CASE CLOSED?", CX, 66, L.s(2) - 1.4, AMBER, 2)
        note(g, "Schematic")
    else:
        s = L.s(3); space(g, t, 3, 6); section(g, t, 310, 140, 1.0); g.dash(304, -20, 316, 140, WHITE, 6, 6, -t * 60)
        g.oval(316, 140, 6 + int(t * 8) % 4, 6 + int(t * 8) % 4, None, WHITE, 2)
        g.poly([(70, 170), (76, 110), (92, 92), (112, 92), (128, 110), (134, 170)], "#2b2f4a"); g.oval(102, 76, 17, 18, "#2b2f4a"); g.text("?", 103, 62, RED, 14, 2, "c")
        g.tag("Suspect no. 2", 102, 176, RED, WHITE, q=(s - 1) / .2)
        g.shake = max(0, .6 - s * 2)


def cascade(g, t, q, x=CX, y=26, seed=4, depth=5):
    """대기에서 쏟아지는 입자 소나기"""
    rng = np.random.default_rng(seed); pts = [(x, y, pi / 2)]
    for k in range(depth):
        new = []; a = min(1, max(0, q * depth - k))
        if a <= 0: break
        for px_, py, th in pts:
            for s in (-1, 1):
                r = th + s * rng.uniform(.1, .42); n = rng.uniform(26, 38); X, Y = px_ + cos(r) * n * a * 1.2, py + sin(r) * n * a
                g.line([(px_, py), (X, Y)], (WHITE, AMBER, EL, RED)[int(rng.integers(4))]); new.append((X, Y, r))
        pts = new
    return pts


def ground(g, t, night=True):
    g.sky((0, "#050816"), (.55, "#14254f"), (1, "#3f5f8f")); rng = np.random.default_rng(3)
    for i in range(50): g.rect(rng.uniform(0, W), rng.uniform(0, 90), 1, 1, "#9fb4d8")
    g.rect(0, 188, W, 24, "#2c4a3a")


def house(g, x, y):
    g.rect(x, y, 60, 38, "#8a6a52", INK); g.poly([(x - 6, y), (x + 30, y - 22), (x + 66, y)], "#5a3a30", INK); g.rect(x + 10, y + 10, 14, 12, AMBER, INK); g.rect(x + 38, y + 14, 12, 24, "#4a3022")


def cosmic(g, t, L):
    if L.i <= 1:
        space(g, t, 5, 8)
        if L.i == 1:
            s = L.s(1); r = 8 + 46 * ease(s / 1.6)
            for k, c in ((1.6, "#3a1e3a"), (1.25, "#7a3a4a"), (.9, ORANGE), (.5, AMBER), (.25, WHITE)): g.oval(110, 100, r * k + sin(t * 9 + k * 4) * 2, r * k + cos(t * 8 + k * 3) * 2, c)
            for i in range(26):
                a = i * 2.4; d = (s * (90 + i * 13 % 80) + i * 11) % 420; x, y = 110 + cos(a) * d, 100 + sin(a) * d
                g.line([(x - cos(a) * 14, y - sin(a) * 14), (x, y)], (WHITE, AMBER, EL)[i % 3], 2) if d > r and y < FL else None
            g.flash = max(0, .6 - s * 1.4); earth(g, 420, 60, 16, t)
    elif L.i == 2:
        ground(g, t); s = L.s(2); a = min(1, s / 1.2); g.line([(CX - 40, -10), (CX - 40 + 40 * a, -10 + 46 * a)], WHITE, 3)
        if a >= 1:
            cascade(g, t, min(1, (s - 1.2) / 2.2), CX, 36); g.flash = max(0, .4 - (s - 1.2) * 2); g.oval(CX, 36, 6, 6, WHITE, AMBER)
        house(g, 60, 150); g.tag("Air", 420, 40, SKY); g.tag("Particle shower", 380, 160, CREAM, q=(s - 2.6) / .2)
    elif L.i == 3:
        lab(g, t=t); g.rect(230, 24, 34, 166, "#7d6a5a", INK)
        for j in range(12): g.rect(230, 24 + j * 14, 34, 1, INK); g.rect(240 + j % 2 * 12, 24 + j * 14, 1, 14, INK)
        for i in range(5): x = (t * 130 + i * 110) % 560 - 40; g.line([(x - 26, 50 + i * 28), (x, 50 + i * 28)], GRAY); neutron(g, x, 50 + i * 28, 6)
        g.tag("Neutron: no charge", 116, 22, WHITE, q=(L.s(3) - .4) / .2); chip(g, 400, 106, 1.5, glow=AMBER if int(t * 4) % 2 else None)
    elif L.i == 4:
        ground(g, t); cascade(g, t, 1, CX + 20, 20, 4); chip(g, CX, 176, 1.2, glow=RED if int(t * 5) % 2 else None)
        g.tag("1979", 70, 24, AMBER, INK, 14, 2, L.s(4) / .2); g.tag("James Ziegler", 90, 70, CREAM, q=(L.s(4) - 1) / .2); g.tag("William Lanford", 90, 94, CREAM, q=(L.s(4) - 1.6) / .2)
    else:
        lab(g, BG2, LN2, t); [person(g, 60 + i * 130, 82, t + i * 1.7, False, 2, ("#4a5a72", "#5a4a3c", "#3c5a5a")[i], "#2b2118", i % 2 == 0, 0) for i in range(3)]
        for i in range(3):
            if L.s(5) > .2 + i * .4: g.text("?", 102 + i * 130, 40 + sin(t * 4 + i) * 4, AMBER, 14, 3, "c", INK)
    clue(g, L, 0, 4, "COSMIC RAYS", "#c9a6ff")


SITES = [("Vermont", "near sea level", 92, 172, .22), ("Boulder", "1.6 km", 232, 122, .5), ("Leadville", "3.1 km", 372, 62, 1.0)]


def mountain(g, t):
    g.sky((0, "#0a1330"), (.6, "#35538a"), (1, "#8fa9c4"))
    g.poly([(0, FL), (0, 188), (130, 186), (190, 140), (270, 136), (330, 78), (372, 68), (420, 84), (W, 120), (W, FL)], "#4a5a6a")
    g.poly([(330, 78), (372, 68), (420, 84), (404, 92), (384, 84), (360, 94), (346, 86)], WHITE)
    g.poly([(0, FL), (0, 196), (150, 194), (300, 176), (W, 170), (W, FL)], "#3a4a4a")


def mine(g, t, q=1.0):
    """소금 광산 단면. q 만큼 내려간다"""
    g.sky((0, "#24365e"), (1, "#5b7fb0")); g.rect(0, 40, W, 172, ROCK[0])
    for j in range(5):
        for i in range(12): g.rect((i * 47 + j * 23) % W, 46 + j * 23, 22, 7, ROCK[1 + (i + j) % 3])
    g.rect(60, 24, 44, 18, "#6b7789", INK); g.rect(78, 40, 8, 130, INK); g.rect(78, 150, 340, 52, "#d9d2cc"); g.rect(82, 154, 332, 48, "#2a2734")
    for i in range(9): g.poly([(90 + i * 37, 154), (104 + i * 37, 154), (97 + i * 37, 162)], "#efe8e2")
    g.rect(75, 40 + 118 * q, 14, 12, AMBER, INK)


def rays(g, t, y1, n=9, x0=0, x1=W, c=WHITE):
    for i in range(n):
        x = x0 + (i * 71 + 30) % (x1 - x0); a = (t * 1.5 + i * .37) % 1; y = -20 + a * (y1 + 20)
        g.line([(x - 5, y - 18), (x, y)], c, 1); g.rect(x - 1, y - 1, 3, 3, c)


def test(g, t, L):
    if L.i <= 2:
        mountain(g, t); rays(g, t, 60 if L.i < 2 else 90)
        for i, (n, h, x, y, v) in enumerate(SITES):
            if L.i == 0 and L.s(0) < .8 + i * .5: continue
            if L.i == 1 and L.s(1) < L.d(1) * (0, .33, .55)[i]: g.oval(x, y - 6, 3, 3, CREAM, INK); continue
            chip(g, x, y - 8, .7, glow=AMBER if L.i == 1 else None)
            if L.i >= 1:
                X, Y = (x - 74, y - 24) if i == 2 else (x, y - 66) if L.i == 1 else (x + 74, y - 18) if i == 0 else (x, y + 8)
                g.tag(n, X, Y, CREAM); g.text(h, X, Y + 21, WHITE, 9, 1, "c", INK)
            if L.i == 2: b = 30 * v * ease(L.s(2) / 1.4); g.rect(x - 7, y - 24 - b, 14, b, RED, INK)
        if L.i == 0: g.tag("IBM's test", 90, 24, AMBER, q=L.s(0) / .2)
        if L.i == 2: g.tag("More errors", 100, 28, RED, WHITE, q=(L.s(2) - 1) / .2); note(g, "Bars are schematic", CREAM)
    elif L.i == 3:
        q = ease(L.q(3, L.d(3) * .75)); mine(g, t, q); g.tag("Salt mine, Kansas", 300, 16, AMBER, q=(L.s(3) - 1.5) / .2); g.text(f"{int(200 * q)} m", 130, 80, WHITE, 14, 2, "l", INK)
    else:
        mine(g, t); rays(g, t, 74, 10)
        for i in range(5): chip(g, 150 + i * 56, 184, .7, glow=GREEN if L.i >= 5 else None)
        if L.i == 4:
            a = t * 1.6; g.oval(CX, 100, 32, 32, CREAM, INK, 3); g.line([(CX, 100), (CX + sin(a * 3) * 24, 100 - cos(a * 3) * 24)], INK, 2); g.line([(CX, 100), (CX + sin(a / 2) * 15, 100 - cos(a / 2) * 15)], RED, 3)
            g.light(CX, 130, 130, .3)
        elif L.i == 5:
            g.rect(CX - 74, 56, 148, 80, INK, GREEN); g.text("0", CX, 58, GREEN, 14, 4, "c"); g.text("soft errors", CX, 118, CREAM, 9, 1, "c"); g.flash = max(0, .4 - L.s(5) * 2)
        else:
            for i in range(8): g.oval(30 + i * 60, 74, 4 + int(t * 9 + i) % 4, 4 + int(t * 9 + i) % 4, None, AMBER)
            g.tag("Blocked by rock", CX, 96, GREEN, q=(L.s(6) - .8) / .2)


def hit(g, t, L):
    if L.i <= 2:
        silicon(g, t, 40); s = L.s(L.i); nx, ny = 200, 100
        if L.i == 0:
            h = L.d(0) * .6
            if s < h: y = 10 + (s * 90) % 200; g.line([(300, y - 20), (300, y)], GRAY); neutron(g, 300, y, 5); g.oval(nx, ny, 11, 11, "#3f8f9a", TEAL); g.tag("Neutron", 220, 14, WHITE)
            else:
                a = min(1, (s - h) / .6); g.oval(nx, ny, 11, 11, "#3f8f9a", TEAL); neutron(g, nx - 60 + 50 * a, 10 + 80 * a, 5); g.tag("Silicon nucleus", 320, 92, TEAL)
                if a >= 1: g.shake = max(0, 1 - (s - h - .6) * 1.6); g.flash = max(0, .7 - (s - h - .6) * 2); sparks(g, nx, ny, s - h - .6, 30, 3, 130)
        elif L.i == 1:
            q = ease(s / 1.6)
            for i, (a, b) in enumerate(((430, 176), (90, 196), (330, 60))): x, y = track(g, t, nx, ny, a, b, q, i + 3, 26); g.oval(x, y, 5, 5, TEAL, WHITE)
        else:
            q = min(1, s / 1.0); bucket(g, 160, 74, 70, 84, .9 * q, t, AMBER); f = s > L.d(2) * .55
            bit(g, 330, 82, int(f), 4); g.flash = max(0, .4 - (s - L.d(2) * .55) * 2) if f else 0
            for i in range(6): electron(g, 160 + (i - 2.5) * 12, 44 + (t * 60 + i * 9) % 40, 2) if q < 1 else None
    else:
        space(g, t, 2, 11); s = L.s(L.i)
        if L.i == 3:
            probe(g, 300, 96, 1.7); g.tag("Voyager 2, 2010", 100, 20, AMBER, q=s / .2); g.glitch = .35 if int(t * 5) % 4 == 0 else 0
            for i in range(8): a = (t * .5 + i / 8) % 1; g.text("#%&@?!*$"[i], 230 - a * 200, 100 + a * 60 + sin(i * 3) * 8, RED if i % 2 else CREAM, 14, 1, "c")
            note(g, "Illustration")
        elif L.i == 4:
            rng = np.random.default_rng(5); f = s > L.d(4) * .55
            for j in range(7):
                for i in range(18):
                    v = int(rng.integers(2)); h = (i, j) == (10, 3)
                    g.text(str(int(f) if h else v), 40 + i * 23, 24 + j * 24, (RED if h and s > 1 else "#5b76a8"), 14, 1, "c")
            if s > 1: g.rect(40 + 230 - 11, 24 + 72 - 4, 22, 24, None, RED); glasslens(g, 270, 104, 26, AMBER)
            if f: g.tag("0 > 1", 380, 186, RED, WHITE, 14, 1, (s - L.d(4) * .55) / .2)
        else:
            earth(g, 60, 150, 34, t); probe(g, 410, 72, .8); a = (s * .5) % 1; [photon(g, 90 + ((s * 110 + k * 70) % 280), 138 - ((s * 110 + k * 70) % 280) * .2, -.2, TEAL, 20, t) for k in range(4)]
            g.text("~14 billion km", CX, 150, CREAM, 14, 2, "c", INK) if s > 1.4 else None
            if s > L.d(5) * .8: check(g, 446, 40, 1)


CIR = {"A": (206, 78), "B": (274, 78), "C": (240, 136)}
DATA = {"ABC": (240, 100, 1), "AB": (240, 62, 0), "AC": (208, 116, 1), "BC": (272, 116, 1)}
PAR = {"A": (172, 62), "B": (308, 62), "C": (240, 168)}


def parity(d): return {c: sum(v for k, (_, _, v) in d.items() if c in k) % 2 for c in "ABC"}


def hamming(g, t, show=99, flip=None, par=True, bad=False):
    d = {k: (x, y, v ^ (k == flip)) for k, (x, y, v) in DATA.items()}; p = parity(DATA); now = parity(d)
    odd = [c for c in "ABC" if now[c] != p[c]]
    for c, col in (("A", TEAL), ("B", ORANGE), ("C", "#c9a6ff")): g.oval(*CIR[c], 58, 58, None, (RED if int(t * 5) % 2 else WHITE) if bad and c in odd else col, 3 if bad and c in odd else 2)
    for i, (k, (x, y, v)) in enumerate(d.items()):
        if i < show: bit(g, x, y - 8, v, 1, RED if k == flip else None)
    if par:
        for c, (x, y) in PAR.items(): bit(g, x, y - 8, p[c], 1, GREEN)
    return odd


def relaybox(g, t):
    """릴레이로 만든 계산기 캐비닛"""
    g.rect(270, 30, 150, 128, "#5d6675", INK); g.rect(276, 36, 138, 84, "#2a303c", INK)
    for j in range(5):
        for i in range(9): g.rect(281 + i * 15, 41 + j * 16, 10, 11, "#b0703c", INK); g.rect(281 + i * 15, 41 + j * 16, 10, 2, STEEL)
    on = int(t * 3) % 2; g.rect(300, 126, 90, 24, INK, RED); g.text("STOPPED", 345, 131, RED if on else "#6b2430", 11, 1, "c"); g.oval(286, 138, 6, 6, RED if on else "#5a1a22", INK)


def ecc(g, t, L):
    lab(g, "#0f1a2e", "#182843", t); s = L.s(L.i)
    if L.i == 1:
        for i in range(7): a = (t * .9 + i / 7) % 1; x = 60 + i * 60; y = -10 + a * 150; neutron(g, x, y, 4) if y < 124 else None
        chip(g, CX, 150, 2.6, glow=GREEN); g.text("Self-repair", CX, 143, GREEN, 11, 1, "c")
    elif L.i == 2:
        hamming(g, t, int(s / (L.d(2) * .3) * 4 + 1), None, s > L.d(2) * .5)
        g.tag("4 data bits", 82, 100, AMBER, q=(s - .4) / .2); g.tag("3 check bits", 398, 100, GREEN, q=(s - L.d(2) * .5) / .2)
        if s > L.d(2) * .75: g.tag("Even in every circle", 400, 170, CREAM)
    elif L.i == 3:
        f = s > L.d(3) * .22; hamming(g, t, 9, "BC" if f else None, True, s > L.d(3) * .45)
        if f: g.shake = max(0, .6 - (s - L.d(3) * .22) * 2.5)
        if s > L.d(3) * .45: g.tag("Odd", 356, 40, RED, WHITE); g.tag("Odd", 170, 176, RED, WHITE)
        if s > L.d(3) * .65: g.arrow(388, 122, 290, 118, AMBER, 3); g.tag("This bit", 420, 113, AMBER)
    elif L.i == 4:
        f = s > .7; hamming(g, t, 9, None if f else "BC", True, not f)
        if f: check(g, 372, 96, (s - .7) / .4); g.tag("Fixed", 408, 122, GREEN, q=(s - 1) / .2); g.flash = max(0, .3 - (s - .7)); g.flash_color = GREEN
    elif L.i == 5:
        bench(g, t); person(g, 96, 66, t, False, 2, "#5a4a3c", "#5a5148", True, 1); relaybox(g, t)
        g.tag("Richard Hamming", 136, 164, CREAM, q=(s - .3) / .2); g.tag("Bell Labs", CX, 18, AMBER, q=(s - 1.4) / .2); note(g, "Illustration, not an actual likeness")
    elif L.i == 6:
        for i in range(136):
            x, y = 66 + i % 17 * 21, 44 + i // 17 * 15; c = i % 17 == 16
            if s * 60 > i: g.rect(x, y, 15, 10, GREEN if c else "#35538a", INK)
        g.text("128 data bits", 220, 172, SKY, 14, 1, "c", INK); g.text("+ 8", 410, 172, GREEN, 14, 1, "c", INK); g.text("DDR5", CX, 14, CREAM, 14, 1, "c", INK)
    clue(g, L, 0, 5, "ERROR CORRECTION", GREEN)


def racks(g, t, bad=False):
    g.sky((0, "#0c1222"), (1, "#1a2540"))
    for i in range(8):
        x = 6 + i * 60; g.rect(x, 26, 52, 162, "#1a2032", "#3a4766")
        for j in range(12): g.rect(x + 5, 32 + j * 13, 42, 9, "#0d1220"); [g.rect(x + 9 + k * 7, 35 + j * 13, 3, 3, (RED if bad and (i * 5 + j * 3 + k) % 23 == 0 else GREEN if (i * 3 + j + k + int(t * 5)) % 4 else "#23463a")) for k in range(5)]


def wild(g, t, L):
    s = L.s(L.i)
    if L.i == 0:
        lab(g, BG2, LN2, t); chip(g, 130, 100, 2); chip(g, 350, 100, 2); g.line([(330, 72), (344, 92), (336, 104), (360, 128)], RED, 3)
        neutron(g, 130, 34 + (t * 80) % 40, 6); g.tag("Particle", 130, 158, WHITE); g.tag("Faulty part", 350, 158, RED, WHITE, q=(s - 1) / .2)
    elif L.i == 1:
        racks(g, t, True); g.rect(100, 70, 280, 74, INK, "#4a5f92"); q = ease(s / 1.8); g.text("Most errors: hardware faults", CX, 78, CREAM, 11, 1, "c"); g.rect(118, 104, 244, 20, "#1c2640"); g.rect(118, 104, 200 * q, 20, RED); g.rect(118 + 200, 104, 44 * q, 20, SKY)
        note(g, "Google study, 2009. Split is schematic.", CREAM)
    elif L.i == 2:
        lab(g, t=t); n = 8 if s > 1.2 else 0
        for i in range(100): x, y = 60 + i % 20 * 18, 36 + i // 20 * 22; c = i * 37 % 100 < n; g.rect(x, y, 14, 16, RED if c else "#2f6f5a", INK); g.rect(x + 2, y + 3, 10, 4, INK)
        g.text("8%+ every year", CX, 158, RED if n else GRAY, 14, 2, "c", INK)
    else:
        racks(g, t); g.rect(240, 0, 240, FL, VOID); [g.rect(250 + i * 53 % 226, i * 37 % 206, 1, 1, "#cfe0ff") for i in range(40)]; probe(g, 350, 96, 1.2)
        for i, x in enumerate((120, 360)): stamp(g, "CHECKED", x, 150, s - 1.6 - i * .5, GREEN, 1) if s > 1.6 + i * .5 else None


def solve(g, t, L):
    s = L.s(L.i)
    if L.i == 0: hall(g, t); pc(g, CX, 74, t, "4,096", AMBER, 2); g.light(CX, 108, 60 + 120 * ease(s / 1.6), .2)
    elif L.i == 1:
        lab(g, t=t); row(g, 40, [1] + ROW[1:], 0, t, False); h = L.d(1) * .5
        g.tag("Which bit: known", 130, 104, GREEN, q=(s - .8) / .2); check(g, 214, 106, (s - 1) / .3)
        g.tag("What did it: unknown", 330, 140, RED, WHITE, q=(s - h) / .2)
    elif L.i == 2:
        space(g, t, 4, 8); q = (t * .9) % 1; g.line([(420 - 260 * q, -20 + 150 * q), (440 - 260 * q, -32 + 150 * q)], WHITE, 3)
        paper(g, 170, 36, 140, 150); g.text("SUSPECT", CX, 42, RED, 14, 1, "c"); g.rect(188, 64, 104, 70, VOID, INK); g.oval(CX, 98, 9, 9, WHITE, AMBER, 2); [g.line([(CX + 14, 88 - k * 5), (CX + 40, 74 - k * 5)], AMBER) for k in range(3)]
        g.text("Cosmic ray", CX, 142, INK, 11, 1, "c")
        if s > L.d(2) * .6: g.tag("No proof", CX, 162, RED, WHITE, 11, 1, (s - L.d(2) * .6) / .2)
    else:
        lab(g, "#151a30", "#1f2745", t); paper(g, 130, 24, 220, 160)
        for i, (n, w) in enumerate((("List total", 60), ("One candidate", 150))): g.text(n, 148, 42 + i * 46, INK, 11); g.rect(148, 60 + i * 46, w, 12, TEAL if i == 0 else RED)
        glasslens(g, 300 - 30 * ease(s / 1.4), 112, 30, STEEL)
        if s > L.d(3) * .6: stamp(g, "CHECKED", CX, 142, s - L.d(3) * .6, GREEN, 2)


def close(g, t, L):
    if L.i <= 5:
        lab(g, "#101626", "#182138", t); g.text("Reviewing the Case", CX, 12, AMBER, 14, 1, "c")
        for i, (n, a, b, c) in enumerate((("The Bit", "one place,", "thousands", AMBER), ("Charge", "a bucket of", "electrons", EL), ("Ionization", "a million", "set free", ALPHA), ("Cosmic Ray", "more when", "you go up", "#c9a6ff"), ("Correction", "extra bits", "find it", GREEN))):
            q = back(L.s(i + 1) / .4)
            if q <= 0: continue
            x, y = 50 + i * 95, 38 + (1 - q) * 170; cy = y + 78
            g.rect(x - 41, y + 4, 88, 156, INK); g.rect(x - 44, y, 88, 156, NAVY, c)
            if L.i == i + 1: g.rect(x - 46, y - 2, 92, 160, None, WHITE)
            g.tag(n, x, y + 10, c)
            if i == 0: bit(g, x, cy - 24, int(t * 1.2) % 2, 3)
            elif i == 1: bucket(g, x, cy - 24, 46, 50, .6 + .25 * sin(t * 2), t)
            elif i == 2: alpha(g, x - 26 + (t * 30) % 52, cy - 24 + (t * 30) % 52 * .8, 6); [electron(g, x + cos(k * 2.4) * (12 + k * 2), cy + sin(k * 2.4) * (10 + k * 2), 2) for k in range(8)]
            elif i == 3: g.poly([(x - 36, cy + 28), (x + 4, cy - 14), (x + 36, cy + 28)], "#4a5a6a"); [g.rect(x - 28 + k * 12, cy - 30 + (t * 40 + k * 17) % 34, 2, 8, WHITE) for k in range(5)]
            else: [g.oval(x + a_, cy + b_, 18, 18, None, k_, 2) for a_, b_, k_ in ((-10, -8, TEAL), (10, -8, ORANGE), (0, 9, "#c9a6ff"))]; g.rect(x - 2, cy - 4, 5, 5, WHITE)
            g.text(a, x, y + 122, CREAM, 11, 1, "c"); g.text(b, x, y + 137, CREAM, 11, 1, "c")
    elif L.i == 6:
        lab(g, t=t); chip(g, CX, 100, 3.6, glow=GREEN); s = L.s(6); k = int(s * 4) % 8
        for i in range(8): v = [1, 0, 1, 1, 0, 1, 0, 0][i]; bit(g, 172 + i * 20, 92, v, 1, WHITE if i == k else None, i == k)
        g.tag("Self-check: OK", CX, 178, GREEN, q=(s - 1.6) / .2)
    else:
        space(g, t, 5, 8); earth(g, CX, 250, 110, t); rays(g, t, 130, 12); g.tag("CASE FILE 005  CLOSED", CX, 80, RED, WHITE, 14, 1, L.s(7) / .3)


SCENES = {"open": open_, "title": title, "bit": bits_, "cell": cell, "intel": intel, "package": package, "ion": ion, "fix": fix, "cosmic": cosmic, "test": test, "hit": hit, "ecc": ecc, "wild": wild, "solve": solve, "close": close}
MOOD = {"open": [(0, "dread"), (2, "suspense")], "title": "title", "bit": "pulse", "cell": "mystery", "intel": "mystery", "package": [(0, "mystery"), (3, "suspense")], "ion": "tense", "fix": [(0, "hope"), (3, "suspense")], "cosmic": "tense",
        "test": [(0, "pulse"), (3, "suspense"), (5, "hope")], "hit": [(0, "suspense"), (3, "mystery")], "ecc": "pulse", "wild": "mystery", "solve": [(0, "suspense"), (3, "hope")], "close": "hope"}
EVENTS = [("open", 0, .2, "typing"), ("open", 1, 2.4, "static"), ("open", 2, 2.8, "stamp"), ("open", 3, .2, "paper"), ("open", 3, 1.4, "paper"), ("open", 4, .1, "tick"), ("open", 4, 1.8, "boom"), ("open", 5, 1.6, "ding"),
          ("bit", 0, 0, "boom"), ("bit", 1, .2, "relays"), ("bit", 2, lambda d: d * .5, "tick"), ("bit", 3, .2, "relays"), ("bit", 3, lambda d: d * .6, "thud"), ("bit", 4, lambda d: d * .42, "snap"), ("bit", 4, lambda d: d * .42 + .1, "rise"), ("bit", 5, 1.2, "ding"), ("bit", 5, 2.3, "ding"), ("bit", 6, lambda d: d * .6, "relay"), ("bit", 6, lambda d: d * .6 + .05, "static"),
          ("cell", 0, 0, "boom"), ("cell", 2, .3, "drip"), ("cell", 3, .2, "drip"), ("cell", 4, 0, "whoosh"), ("cell", 5, .3, "drip"), ("cell", 6, .9, "stamp"),
          ("intel", 0, 0, "whoosh"), ("intel", 1, 1.4, "ding"), ("intel", 2, .3, "static"), ("intel", 2, lambda d: d * .55, "ding"), ("intel", 3, 0, "paper"), ("intel", 4, 1.4, "creak"), ("intel", 4, 2.4, "thud"),
          ("package", 0, 0, "thud"), ("package", 1, .3, "tick"), ("package", 2, 0, "whoosh"), ("package", 3, 0, "steam"), ("package", 4, .2, "relays"), ("package", 4, 0, "current"),
          ("ion", 0, 0, "boom"), ("ion", 1, lambda d: d * .3, "whoosh"), ("ion", 2, .75, "paper"), ("ion", 2, lambda d: d * .42, "thud"), ("ion", 3, 0, "sizzle"), ("ion", 4, 0, "rise"), ("ion", 5, .6, "drip"), ("ion", 5, lambda d: d * .45 + .7, "snap"),
          ("fix", 0, 1.2, "stamp"), ("fix", 1, .3, "sizzle"), ("fix", 1, lambda d: d * .5, "relay"), ("fix", 2, 0, "down"), ("fix", 2, 1.4, "stamp"), ("fix", 3, 0, "boom"),
          ("cosmic", 0, 0, "boom"), ("cosmic", 1, 0, "fire"), ("cosmic", 2, .4, "whoosh"), ("cosmic", 2, 1.2, "snap"), ("cosmic", 2, 1.4, "sizzle"), ("cosmic", 3, .3, "whoosh"), ("cosmic", 4, 0, "stamp"), ("cosmic", 5, .2, "tick"),
          ("test", 0, .8, "relay"), ("test", 0, 1.3, "relay"), ("test", 0, 1.8, "relay"), ("test", 1, 0, "ding"), ("test", 1, lambda d: d * .33, "ding"), ("test", 1, lambda d: d * .55, "ding"), ("test", 2, 0, "rise"), ("test", 3, 0, "down"), ("test", 3, 1.6, "creak"), ("test", 4, 0, "tick"), ("test", 5, 0, "thud"), ("test", 6, .8, "ding"),
          ("hit", 0, lambda d: d * .6 + .6, "boom"), ("hit", 1, 0, "sizzle"), ("hit", 2, 0, "drip"), ("hit", 2, lambda d: d * .55, "relay"), ("hit", 3, .4, "static"), ("hit", 4, 1, "tick"), ("hit", 4, lambda d: d * .55, "relay"), ("hit", 5, 0, "whoosh"), ("hit", 5, lambda d: d * .8, "ding"),
          ("ecc", 0, 0, "boom"), ("ecc", 1, .3, "sizzle"), ("ecc", 2, .1, "relays"), ("ecc", 2, lambda d: d * .5, "relay"), ("ecc", 3, lambda d: d * .22, "snap"), ("ecc", 3, lambda d: d * .65, "ding"), ("ecc", 4, .7, "relay"), ("ecc", 4, .9, "ding"), ("ecc", 5, .5, "static"), ("ecc", 6, .1, "relays"),
          ("wild", 0, .9, "creak"), ("wild", 1, 0, "current"), ("wild", 2, 1.2, "thud"), ("wild", 3, 1.6, "stamp"), ("wild", 3, 2.1, "stamp"),
          ("solve", 0, 0, "lamp"), ("solve", 1, .8, "ding"), ("solve", 1, lambda d: d * .5, "thud"), ("solve", 2, 0, "paper"), ("solve", 2, lambda d: d * .6, "stamp"), ("solve", 3, 0, "paper"), ("solve", 3, lambda d: d * .6, "stamp"),
          *[("close", i, 0, "ding") for i in range(1, 6)], ("close", 6, .2, "relays"), ("close", 6, 1.6, "ding"), ("close", 7, 0, "stamp")]


def thumb(g):
    """썸네일. 왼쪽 위 320x180 만 쓴다."""
    space(g, 0, 0, 5); g.oval(226, 132, 78, 78, "#2a1a3a"); g.oval(226, 132, 54, 54, "#5a2a3a")
    chip(g, 226, 134, 2.2); g.line([(312, 14), (238, 114)], INK, 9); g.line([(312, 14), (238, 114)], WHITE, 5); g.line([(314, 24), (240, 116)], AMBER, 2)
    sparks(g, 232, 122, .22, 34, 3, 190); g.oval(234, 120, 9, 9, WHITE, AMBER, 2)
    g.text("4,096", 8, 2, AMBER, 12, 5, edge=INK); g.text("GHOST VOTES", 10, 74, WHITE, 12, 2, edge=INK)
    bit(g, 34, 124, 0, 2); g.arrow(54, 141, 84, 141, RED, 4); bit(g, 106, 124, 1, 2)
