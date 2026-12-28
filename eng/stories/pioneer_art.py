"""파이어니어 편의 장면. 약속: 태양과 지구는 왼쪽, 우주선은 오른쪽으로 난다. 접시 안테나는 늘 왼쪽을 본다."""
from ..px import *
from .comet_art import CX, FL, clue, cos, formula, lab, pi, sin

VOID, IR = "#070a18", ("#ffb703", "#f3722c", "#e63946")


def space(g, t, v=6, seed=1, c=VOID):
    g.rect(0, 0, W, H, c)
    rng = np.random.default_rng(seed)
    for i in range(110):
        x, y, z = rng.uniform(0, W), rng.uniform(0, FL), rng.uniform(.3, 1)
        x = (x - t * v * z * z) % W
        b = z * (.75 + .25 * sin(t * 3 + i))
        g.rect(x, y, 1 + (z > .93), 1 + (z > .93), mix(c, "#cfe0ff", b))


def sun(g, x, y, r, t):
    for k, c in ((1.5, "#3a2411"), (1.25, "#7a4312")):
        g.oval(x, y, r * k + sin(t * 3) * 1.5, r * k + sin(t * 3) * 1.5, c)
    g.oval(x, y, r, r, AMBER); g.oval(x - r * .2, y - r * .2, r * .6, r * .6, "#ffe08a")


def earth(g, x, y, r, t=0):
    g.oval(x, y, r + 1, r + 1, "#173a66"); g.oval(x, y, r, r, "#2f7fb0")
    if r > 5:
        for a, b, p, q in ((-.35, -.3, .38, .3), (.25, .2, .34, .36), (-.2, .55, .3, .16), (.45, -.4, .22, .18)):
            g.oval(x + a * r, y + b * r, p * r, q * r, "#5fa35a")
        g.oval(x - r * .1, y - r * .8, r * .4, r * .12, WHITE)


def probe(g, x, y, k=1.0, body="#b9c3d0", hot=0, dark=False, off=False):
    """옆에서 본 우주선. hot(0~1) 만큼 전지가 달아오른다."""
    f = (lambda c: mix(c, INK, .8)) if dark else (lambda c: c)
    p = lambda a, b: (x + a * k, y + b * k)
    w = max(1, int(k))
    g.line([p(8, 0), p(22, -34)], f(GRAY), w); g.line([p(8, 0), p(22, 34)], f(GRAY), w); g.line([p(12, 2), p(64, 9)], f("#66758c"), w)
    g.rect(*p(62, 6), 5 * k, 5 * k, f(STEEL))
    for s in (-1, 1):
        a, b = p(16, s * 40 - 7)
        c = mix("#59677c", RED, hot)
        for i in range(4): g.rect(a - 3 * k, b + i * 4 * k, 20 * k, max(1, k), f(mix(c, INK, .3)))
        g.rect(a, b, 14 * k, 14 * k, f(c)); g.rect(a, b, 14 * k, max(1, 2 * k), f(mix(c, WHITE, .5)))
    g.poly([p(0, -11), p(15, -11), p(20, -4), p(20, 5), p(15, 12), p(0, 12)], f(body)); g.poly([p(0, 3), p(20, 3), p(15, 12), p(0, 12)], f(mix(body, INK, .35)))
    g.rect(*p(5, -7), 7 * k, 5 * k, f(AMBER))
    dish = [(-1 - 13 * (v / 26) ** 2, v) for v in range(-26, 27, 4)]
    g.poly([p(a, b) for a, b in dish] + [p(-14, 26), p(-14, -26)], f("#8794a8"))
    g.line([p(a, b) for a, b in dish], f(WHITE), max(2, int(2 * k)))
    for s in (-1, 1): g.line([p(-14, s * 24), p(-27, 0)], f(GRAY), 1)
    g.rect(*p(-30, -3), 5 * k, 6 * k, f(CREAM))


def photon(g, x, y, a, c, n=22, t=0, w=2, amp=3):
    """물결 모양의 빛. a 는 나아가는 각도"""
    u, v = cos(a), sin(a)
    pts = [(x + u * i - v * sin(i * .7 - t * 14) * amp, y + v * i + u * sin(i * .7 - t * 14) * amp) for i in range(0, n, 2)]
    g.line(pts, c, w)


def check(g, x, y, q, c=GREEN):
    if q > 0:
        g.line([(x, y + 5), (x + 4, y + 9)], c, 3)
    if q > .4:
        g.line([(x + 4, y + 9), (x + 13, y - 2)], c, 3)


def paper(g, x, y, w, h):
    g.rect(x + 4, y + 4, w, h, INK); g.rect(x, y, w, h, CREAM)


def stamp(g, s, x, y, a, c=RED, k=2):
    if a > 0:
        n = k if a > .1 else k + 1
        w = g.width(s, 14, n) + 16
        g.rect(x - w / 2, y - 5, w, 15 * n + 10, None, c); g.rect(x - w / 2 + 2, y - 3, w - 4, 15 * n + 6, None, c)
        g.text(s, x, y, c, 14, n, "c")
        g.shake = max(g.shake, .8 - a * 3)


# ---------------------------------------------------------------- 1
def open_(g, t, L):
    if L.i == 0:
        space(g, t, 10)
        sun(g, 40, 120, 5, t)
        g.text("1980년 무렵"[:int(t * 7)], CX, 70, CREAM, 14, 3, "c", INK)
        if t > 1.4: g.tag("태양계 바깥쪽", CX, 132, AMBER, q=(t - 1.4) / .25)
    elif L.i == 1:
        space(g, t, 14)
        x = 130 + L.s(1) * 42
        sun(g, 36, 104, 4, t)
        g.dash(48, 104, x - 50, 104, "#46557a", shift=-t * 10)
        probe(g, x, 104 + sin(t) * 2, 1.1)
    elif L.i == 2:
        q = L.q(2, 1.3)
        lab(g, "#0d2440", "#15345a", t); b = np.asarray(g.im).copy()
        probe(g, 232, 108, 1.75, "#7fb2de")
        g.text("PIONEER", 72, 128, AMBER, 14, 2, "c", INK); g.text("10", 72, 160, AMBER, 14, 2, "c", INK)
        for i, (s, x, y, a, c) in enumerate((("접시 안테나", 118, 62, 206, 84), ("원자력 전지", 372, 40, 288, 42), ("측정 장비", 398, 112, 346, 124))):
            if L.s(2) > 1.3 + i * .35:
                g.line([(x, y + 7), (a, c)], CREAM); g.tag(s, x, y, INK, CREAM)
        a = np.asarray(g.im).copy(); cut = int(W * q); a[:, cut:] = b[:, cut:]
        g.im.paste(Image.fromarray(a)); g.rect(cut, 0, 2, FL, WHITE)
    elif L.i == 3:
        lab(g, t=t)
        g.text("계산한 자리", 334, 124, SKY, 11, 1, "c"); g.text("실제 자리", 226, 152, AMBER, 11, 1, "c")
        q = L.q(3, 1.6)
        g.dash(20, 104, 460, 104, "#4a5f92", shift=-t * 12)
        for i in range(10): g.rect(30 + i * 44, 100, 1, 9, "#4a5f92")
        x = 60 + 270 * ease(q)
        g.oval(x, 104, 13, 13, None, SKY, 2); g.oval(x, 104, 2, 2, SKY)
        probe(g, 60 + 166 * ease(q), 104, .7)
        if q >= 1:
            g.arrow(312, 78, 250, 78, RED, 3); g.text("?", 282, 50 + abs(sin(t * 5)) * 4, RED, 14, 2, "c", INK)
            g.glitch = max(0, .6 - L.s(3) + 1.6)
        g.text("차이는 과장한 그림", 8, 198, GRAY, 9)
    elif L.i == 4:
        space(g, t, 10)
        j = sin(t * 9) * 2
        x = 300 - 18 * L.q(4, 3)
        for i in range(12):                              # 보이지 않는 손
            a = 60 + i * 15
            g.rect(a, 104 + sin(a * .09 + t * 6) * 5, 9, 2, mix(VOID, RED, .3 + i / 16))
        for s in (-1, 0, 1): g.line([(x - 40, 104 + s * 14), (x - 22 + j, 104 + s * 9)], RED, 4)
        g.line([(x - 40, 88), (x - 40, 120)], RED, 5)
        probe(g, x + j, 104, 1.3)
        g.shake = .25; g.glitch = .12 * (int(t * 5) % 4 == 0)
    elif L.i == 5:
        space(g, t, 8)
        probe(g, 330, 106, 1.2)
        g.rect(26, 40, 190, 124, INK, "#4a5f92")
        for i, (s, r, c) in enumerate((("엔진", "꺼짐", GRAY), ("공기", "거의 없음", GRAY), ("이상한 힘", "있음", RED))):
            if L.s(5) > .3 + i * 1.0:
                g.text(s, 42, 58 + i * 34, CREAM); g.tag(r, 166, 55 + i * 34, c, WHITE if i == 2 else INK, q=(L.s(5) - .3 - i) / .2)
    else:
        space(g, t, 4)
        probe(g, CX, 106, 1.9)
        q = L.q(6, 2.6)
        g.light(80 + 210 * ease(q), 150 - 100 * ease(q) + sin(t * 2) * 5, 46, .12)
        if q >= 1: g.text("?", 282, 28, RED, 14, 2 + int(t * 4) % 2, "c", INK)


def title(g, t, L):
    space(g, t, 30, c=INK)
    g.text("공대 사건 파일", CX, 46, TEAL, 14, 2, "c")
    g.rect(CX - 150 * ease(t / .5), 86, 300 * ease(t / .5), 2, AMBER)
    if t > .35: g.text("우주선은 왜", CX, 104, CREAM, 14, 3, "c", "#5a1420")
    if t > .9: g.text("느려졌는가", CX, 156, AMBER, 14, 3, "c", "#5a1420")
    if t > 1.6: g.tag("002  물리학 · 빛의 반동", CX, 220, RED, WHITE, q=(t - 1.6) / .25)
    g.glitch = max(0, .7 - t) + max(0, .35 - abs(t - 1.0)) * .9 + (.3 if int(t * 7) % 19 == 0 else 0)
    g.flash = max(0, .6 - t * 2)


# ---------------------------------------------------------------- 3
def rock(g, x, y, r, i, a):
    rng = np.random.default_rng(i)
    n = [rng.uniform(.7, 1.1) * r for _ in range(8)]
    g.poly([(x + cos(a + k * pi / 4) * m, y + sin(a + k * pi / 4) * m) for k, m in enumerate(n)], "#6d6258")
    g.oval(x - r * .2, y - r * .25, r * .4, r * .3, "#8a7d70"); g.oval(x + r * .3, y + r * .2, r * .2, r * .2, "#4b433c")


def jupiter(g, x, y, r, t):
    m = Image.new("1", (W, H)); ImageDraw.Draw(m).ellipse((x - r, y - r, x + r, y + r), 1)
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    cs = ["#8a5a3c", "#d9b48a", "#b57a4e", "#ead2ad", "#c08a5c", "#f0dcc0", "#a9683f", "#dcb88f", "#8f6244"]
    for i, c in enumerate(cs):
        a = y - r + i * 2 * r / 9
        d.rectangle((x - r, a, x + r, a + 2 * r / 9 + 1), rgb(c))
        for j in range(12):
            b = (j * 41 + i * 23 + t * (9 + i % 3 * 5)) % (2 * r + 40) + x - r - 20
            d.rectangle((b, a - 1, b + 16, a + 2), rgb(cs[i - 1]))
    s = x - r * .5 + (t * 6) % (r * .9)
    d.ellipse((s - r * .2, y + r * .22, s + r * .2, y + r * .45), rgb("#c4452c"), rgb("#f0dcc0"))
    g.im.paste(im, (0, 0), m)
    g.arc(x, y, r, 300, 60, INK, 3)


def solar(g, t, q, two=1):
    """위에서 본 태양계. q 만큼 두 배가 나아간다."""
    space(g, 0, 0)
    cx, cy = 190, 108
    for r, c, v, z in ((14, "#5fa8d8", 1.9, 2), (34, "#d9a066", .8, 4), (58, "#e4cf8e", .5, 4), (84, "#8fd3d8", .3, 3), (112, "#4d74d8", .2, 3)):
        g.oval(cx, cy, r, r, None, "#26345c")
        g.oval(cx + cos(v * t * .5 + r) * r, cy + sin(v * t * .5 + r) * r, z, z, c)
    sun(g, cx, cy, 4, t)
    for k, (s, c, f) in enumerate((("10호", AMBER, lambda u: (cx + 14 + u * 250, cy + 12 - 46 * u - 14 * sin(u * 2.4))), ("11호", TEAL, lambda u: (cx - 14 - u * 170, cy - 8 + 60 * sin(u * 2.2))))):
        if k and two <= 0: continue
        pts = [f(u) for u in np.linspace(0, max(.02, q * (1 if not k else two)), 40)]
        g.line(pts, c, 2)
        x, y = pts[-1]
        g.oval(x, y, 3 + int(t * 5) % 3, 3 + int(t * 5) % 3, None, WHITE); g.rect(x - 1, y - 1, 3, 3, WHITE)
        g.tag(s, max(24, min(W - 24, x)), y + 9, c, INK, 9)
    g.text("개략도", 8, 198, GRAY, 9)


def launch(g, t, L):
    if L.i == 0:
        g.sky((0, "#050816"), (.55, "#132048"), (.8, "#3b3560"))
        for i in range(60): g.rect(i * 83 % W, i * 37 % 150, 1, 1, "#9fb4e0")
        g.rect(0, 186, W, 40, INK); s = max(0, t - 1.0)
        y = 176 - 26 * s ** 2.1
        g.rect(290, 70, 8, 118, "#5a3b3b"); [g.line([(290, 74 + i * 16), (298, 88 + i * 16)], "#8a5a5a") for i in range(7)]
        if t > .6:
            for i in range(44):
                a = (t * 1.6 + i * .137) % 1
                g.oval(CX + sin(i * 9.1) * 90 * a, 188 - 6 * a + cos(i * 5) * 5, 5 + 13 * a, 4 + 8 * a, mix("#ffd9a0", "#4a4a66", a))
            for i in range(5): g.poly([(CX - 8 + i, y), (CX + 8 - i, y), (CX + sin(t * 40 + i) * 3, y + 58 - i * 9)], (RED, ORANGE, AMBER, "#ffe08a", WHITE)[i])
            g.shake = max(0, .8 - s * .25)
        g.rect(CX - 8, y - 72, 16, 72, WHITE); g.rect(CX - 8, y - 44, 16, 5, RED); g.rect(CX + 3, y - 72, 5, 72, STEEL); g.poly([(CX - 8, y - 72), (CX, y - 94), (CX + 8, y - 72)], CREAM); g.poly([(CX - 8, y - 12), (CX - 16, y), (CX - 8, y)], RED); g.poly([(CX + 8, y - 12), (CX + 16, y), (CX + 8, y)], RED)
        g.tag("1972년 3월", 96, 28, AMBER, INK, 14, q=(t - .4) / .25)
    elif L.i == 1:
        space(g, t, 40)
        for i in range(16):
            z = .4 + (i * 37 % 60) / 60
            rock(g, (i * 131 - t * 70 * z) % (W + 80) - 40, (i * 67) % 196 + 6, 4 + 9 * z, i, t * (.5 + z) * (-1) ** i)
        probe(g, 200, 106 + sin(t * 1.6) * 14, 1)
        for i in range(3): rock(g, (i * 260 - t * 210) % (W + 160) - 80, 40 + i * 74, 22, 40 + i, t)
        g.tag("소행성대 첫 통과", CX, 16, TEAL, q=L.s(1) / .3)
    elif L.i == 2:
        space(g, t, 16)
        q = L.q(2, L.d(2))
        jupiter(g, 330 - 40 * q, 130, 92 + 14 * q, t)
        probe(g, 70 + 170 * q, 66 - 14 * sin(q * pi), .85)
        g.tag("1973년 12월  목성", 84, 178, AMBER, q=L.s(2) / .3)
        if .45 < L.s(2) % 1.4 < .52: g.flash = .5
    else:
        a, b = L.s(3) / L.d(3), L.q(4, 3.4)
        solar(g, t, .62 + .1 * ease(a) + .28 * ease(b), ease(min(1, a * 1.4)))
        if L.i == 4: g.tag("임무 완료", 90, 24, GREEN, q=L.s(4) / .25); g.tag("그래도 계속 간다", 380, 176, AMBER, q=(L.s(4) - 1.8) / .25)


# ---------------------------------------------------------------- 4
def inertia(g, t, L):
    if L.i <= 1:
        space(g, t, 0)
        if L.i == 1:
            x = 30 + L.s(1) * 92 % 440
            for i in range(int((x - 30) / 34) + 1): g.oval(30 + i * 34, 106, 9, 9, None, "#3d4f7c")
            g.oval(x, 106, 14, 14, AMBER); g.oval(x - 4, 102, 5, 5, "#ffe08a"); g.arrow(x + 18, 106, x + 52, 106, GREEN, 4)
            g.text("같은 시간에 같은 거리", CX, 152, CREAM, 11, 1, "c")
            g.tag("힘 = 0", CX, 52, TEAL, INK, 14, 1, L.s(1) / .3)
    elif L.i == 2:
        g.sky((0, "#4b86bd"), (.7, "#cfe8f2"))
        clouds(g, t, 40, WHITE, 6, 4, 4)
        g.rect(0, 160, W, 60, "#5f9150"); g.rect(0, 160, W, 3, "#86b872")
        q = L.q(2, 3)
        x = 60 + 290 * (1 - (1 - q) ** 2)
        g.oval(x, 146, 14, 14, WHITE, INK)
        for i in range(3): g.rect(x + cos(x * .07 + i * 2.1) * 7 - 2, 146 + sin(x * .07 + i * 2.1) * 7 - 2, 5, 5, INK)
        v = 1 - q
        if v > .05: g.arrow(x + 18, 146, x + 18 + 60 * v, 146, GREEN, 4); g.arrow(x - 4, 168, x - 40, 168, RED, 4)
        g.tag("마찰", x - 22, 178, RED, WHITE)
        if q >= 1: g.tag("멈춤", x, 106, INK, CREAM, q=(L.s(2) - 3) / .2)
    elif L.i == 3:
        lab(g, t=t)
        for x, s, n, c in ((140, "땅 위의 공기", 230, SKY), (340, "우주", 2, SKY)):
            g.rect(x - 66, 48, 132, 116, NAVY if n > 9 else INK, GRAY)
            rng = np.random.default_rng(4)
            for i in range(n):
                a, b = abs((rng.uniform(0, 126) + t * rng.uniform(-60, 60)) % 252 - 126), abs((rng.uniform(0, 110) + t * rng.uniform(-60, 60)) % 220 - 110)
                g.rect(x - 64 + a, 50 + b, 3, 3, c)
            g.text(s, x, 172, CREAM, 11, 1, "c")
        g.text("알갱이 수는 예시", 8, 198, GRAY, 9)
    elif L.i == 4:
        space(g, t, 60)
        probe(g, 200, 104, 1.3)
        g.arrow(312, 104, 384, 104, GREEN, 6)
        g.text("속도 유지", 348, 122, GREEN, 11, 1, "c", INK)
        g.tag("엔진 꺼짐", 200, 180, GRAY, q=L.s(4) / .25)
    else:
        lab(g, "#1b1622", "#241d2e", t)
        a = L.s(5)
        for i, (s, c) in enumerate((("속도가 예상과 다르다", AMBER), ("모르는 힘이 있다", RED))):
            g.tag(s, CX, 52 + i * 58, c, INK if not i else WHITE, 14, 1, (a - .2 - i * 1.7) / .25)
        if a > 1.5: g.arrow(CX, 80, CX, 104, CREAM, 4)
        formula(g, "힘 = 질량 × 가속도", CX, 156, (a - 2.4) / .8, CREAM, 1)
        g.shake = max(0, .6 - abs(a - 2.0) * 3)
    clue(g, L, 0, 1, "관성")


# ---------------------------------------------------------------- 5
def sheet(g, L, rows, first):
    """계산에 넣은 힘 목록"""
    lab(g, "#1b1622", "#241d2e", L.t)
    paper(g, CX - 130, 14, 260, 190)
    g.text("계산에 넣은 힘", CX, 26, INK, 14, 1, "c"); g.rect(CX - 110, 46, 220, 1, INK)
    for i, (s, li, d) in enumerate(rows):
        a = L.s(li) - d
        y = 60 + i * 28
        g.rect(CX - 110, y, 14, 14, None, INK)
        g.text(s, CX - 86, y + 1, INK if a > 0 else "#b7ad95")
        check(g, CX - 109, y + 1, a / .3, "#2a8c3f")


def gravity(g, t, L):
    if L.i == 0:
        g.rect(0, 0, W, H, "#5b6478")
        for i in range(7): g.rect(0, 24 + i * 28, W, 1, "#7d879c"); g.text(str(7 - i), 12, 14 + i * 28, "#aab4c8", 9)
        x, y = CX, 104 + 200 * (1 - back(t / .8))
        sun(g, x, y, 50, t)
        for s in (-1, 1): g.rect(x + s * 17 - 5, y - 14, 10, 12 if t % 3 > .15 else 2, INK); g.rect(x + s * 17 - 3, y - 12, 3, 3, WHITE)
        g.line([(x - 12, y + 20), (x + 12, y + 20)], INK, 3)
        g.rect(x - 78, 168, 156, 34, INK, CREAM); g.text("용의자 1  태양의 중력", x, 179, CREAM, 11, 1, "c")
        if .6 < t < .8 or 1.6 < t < 1.75: g.flash = .7
    elif L.i == 1:
        space(g, t, 6)
        sun(g, 20, 104, 62, t)
        x = 350 + sin(t) * 3
        for i in range(5):
            a = (t * 60 + i * 44) % 210
            g.arc(x - 40, 104, a, 150, 210, mix(VOID, AMBER, .7 - a / 330), 2)
        probe(g, x, 104, 1.1)
        g.arrow(x - 44, 104, x - 120 - sin(t * 5) * 4, 104, RED, 6); g.text("중력", x - 84, 116, RED, 11, 1, "c", INK)
        g.arrow(x + 80, 70, x + 112, 70, GREEN, 3); g.text("나는 방향", x + 74, 48, GREEN, 9, 1, "c")
    elif L.i == 2:
        space(g, t, 0)
        sun(g, 34, 104, 24, t)
        for i, (d, s) in enumerate(((1, "1"), (2, "1/4"), (3, "1/9"))):
            if L.s(2) < i * 1.5: continue
            q = back((L.s(2) - i * 1.5) / .4)
            x = 50 + d * 122
            g.dash(34, 172 - i * 0, x, 172, "#46557a"); g.rect(x, 166, 1, 12, CREAM); g.text(f"거리 {d}배" if i else "거리", x, 182, CREAM, 11, 1, "c")
            g.oval(x, 104, 7, 7, STEEL, WHITE)
            g.arrow(x - 11, 104, x - 11 - max(6, 72 / d ** 2) * q, 104, RED, 5 if d == 1 else 3)
            g.text(s, x, 58, (AMBER, ORANGE, RED)[i], 14, 2, "c", INK)
        g.text("중력의 크기", 60, 34, GRAY, 9, 1, "c")
    else:
        sheet(g, L, (("태양의 중력", 3, .4), ("행성들의 중력", 4, .1), ("햇빛이 미는 힘", 4, 1.5)), 3)
        if L.i == 5:
            a = L.s(5)
            g.rect(CX - 110, 144, 220, 1, INK)
            g.text("설명할 수 없는 힘", CX - 78, 158, RED, 11)
            g.text("?", CX - 104, 150, RED, 14, 2)
            if a > 1.2: g.rect(CX - 116, 148, 232, 32, None, RED if int(t * 5) % 2 else CREAM)
            g.shake = max(0, .7 - abs(a - 1.2) * 3)


# ---------------------------------------------------------------- 6
def doppler(g, t, L):
    if L.i == 0: space(g, t, 6)
    elif L.i == 1:
        g.sky((0, "#1b2347"), (.7, "#5b4a78")); g.rect(0, 150, W, 70, "#2a2c38"); [g.rect((i * 60 - 0) % W, 176, 30, 3, "#c9b25a") for i in range(8)]
        s = L.s(1); x = 30 + s * 105
        for i in range(24):
            te = i * .22
            if te < s:
                r = (s - te) * 170
                if r < 330: g.oval(30 + te * 105, 128, r, r, None, mix("#5b4a78", WHITE, max(.1, .7 - r / 420)))
        g.rect(x - 34, 112, 58, 34, WHITE, INK); g.rect(x + 24, 122, 16, 24, WHITE, INK); g.rect(x + 27, 125, 9, 9, SKY); g.rect(x - 14, 118, 6, 18, "#2a8c3f"); g.rect(x - 20, 124, 18, 6, "#2a8c3f")
        g.rect(x - 2, 106, 10, 6, RED if int(t * 8) % 2 else BLUE)
        for a in (-20, 24): g.oval(x + a, 148, 8, 8, INK, GRAY)
        px = 300
        person(g, px, 122, t, k=1)
        g.rect(px - 4, 162, 48, 8, "#2a2c38")
        near = x < px
        g.tag("높은 소리" if near else "낮은 소리", px + 20, 84, AMBER if near else SKY)
        photon(g, px - 14, 66, 0, AMBER if near else SKY, 70, t, 2, 6) if near else g.line([(px - 14 + i, 66 + sin(i * .22 - t * 8) * 6) for i in range(0, 70, 2)], SKY, 2)
    elif L.i <= 3:
        space(g, t, 10)
        s = t - L.at[2]
        x = 250 + min(110, s * 14)
        earth(g, 34, 104, 22)
        for i in range(60):                               # 멀어지는 배가 내는 물결: 간격이 넓어진다
            te = i * .3
            if te < s + 6:
                r = (s + 6 - te) * 46
                xe = 250 + min(110, max(-40, (te - 6) * 14))
                if 24 < r < xe - 56: g.arc(xe - 30, 104, r, 168, 192, mix(AMBER, RED, min(1, r / 220)), 2)
        probe(g, x, 104, 1.0)
        g.arrow(x + 76, 60, x + 106, 60, GREEN, 4)
        if L.i == 2:
            g.text("보낸 신호", 324, 158, AMBER, 9, 1, "c"); g.line([(290 + i, 178 + sin(i * .55 - t * 9) * 6) for i in range(0, 70, 1)], AMBER, 2)
            g.text("받은 신호", 100, 158, RED, 9, 1, "c"); g.line([(66 + i, 178 + sin(i * .36 - t * 6) * 6) for i in range(0, 70, 1)], RED, 2)
            g.text("변화는 과장한 그림", 8, 198, GRAY, 9)
        else:
            formula(g, "진동수의 변화 → 속도", CX, 24, L.q(3, 1), AMBER, 1)
            gauge(g, 180, 164, 24, .55 + .04 * sin(t * 4)); g.text("멀어지는 빠르기", 212, 158, CREAM, 11)
    else:
        lab(g, "#0a1a1a", "#10302e", t)
        g.rect(40, 50, 400, 72, INK, TEAL)
        d = 0 if L.i == 4 else min(pi * .9, max(0, L.s(5) - .6) * .9)
        for o, c in ((0, SKY),) + (((1, AMBER),) if L.i == 5 else ()):
            g.line([(44 + i, 86 + sin(i * (.12 + .012 * o * min(1, d)) - t * 7) * 26) for i in range(0, 392, 2)], c, 2)
        if L.i == 4:
            n = int(2293000000 * ease(L.q(4, 2.4)))
            g.text(f"{n:,}", CX, 132, AMBER, 14, 2, "c", INK); g.text("1초에 진동하는 횟수 (약)", CX, 170, CREAM, 11, 1, "c")
        else:
            g.text("파랑: 예상", 436, 130, SKY, 11, 1, "r"); g.text("노랑: 실제", 436, 146, AMBER, 11, 1, "r")
            a = L.s(5) - 2.6
            if a > 0: g.text("+2.7번", CX, 128, RED, 14, 3 if a > .1 else 4, "c", INK); g.shake = max(0, .9 - a * 2); g.flash = max(0, .4 - a * 2)
            g.text("1초에", CX - 90, 150, CREAM, 11, 1, "r") if a > .2 else None
            g.text("물결 차이는 과장한 그림", 8, 198, GRAY, 9)
    clue(g, L, 0, 2, "도플러 효과", TEAL)


# ---------------------------------------------------------------- 7
def tiny(g, t, L):
    if L.i == 0:
        lab(g, t=t)
        q = ease(L.q(0, 1.2))
        g.rect(86, 190 - 150 * q, 90, 150 * q, TEAL); g.text("지구 중력", 131, 194, CREAM, 11, 1, "c")
        g.rect(330, 188, 2, 2, RED); g.text("이상한 가속도", 331, 194, CREAM, 11, 1, "c")
        if L.s(0) > 1.2: g.arrow(331, 140 + sin(t * 6) * 4, 331, 180 + sin(t * 6) * 4, RED, 4)
        n = int(1.1e10 ** min(1, L.q(0, 3) + .0001))
        g.text("1", 331, 48, CREAM, 14, 1, "c"); g.rect(258, 66, 146, 2, CREAM); g.text(f"{n:,}", 331, 74, RED, 14, 1, "c")
        g.text("약 110억분의 1", 331, 100, AMBER, 11, 1, "c") if L.q(0, 3) >= 1 else None
    elif L.i == 1:
        lab(g, "#1b1622", "#241d2e", t)
        q = L.q(1, 2.8)
        d = int(365 * q)
        paper(g, 60, 44, 110, 120); g.rect(60, 44, 110, 24, RED); g.text("날짜", 115, 50, WHITE, 11, 1, "c")
        g.text(str(d), 115, 86, INK, 14, 3, "c"); g.text("일째", 115, 138, INK, 11, 1, "c")
        g.rect(220, 128, 210, 26, "#d9b26a", INK)
        for i in range(31): g.rect(228 + i * 6, 128, 1, 12 if i % 10 == 0 else 6, INK)
        for i in range(4): g.text(str(i), 228 + i * 60, 141, INK, 9, 1, "c")
        g.arrow(228, 116, 228 + 60 * 2.8 * q, 116, RED, 5)
        g.text(f"초속 {2.8 * q:.1f} cm", 325, 66, AMBER, 14, 2, "c", INK); g.text("1년 동안 변한 속도", 325, 48, GRAY, 9, 1, "c")
    elif L.i == 2:
        space(g, t, 160)
        for i in range(40):
            z = i * 53 % 200
            g.rect((i * 97 - t * 500) % (W + 80) - 80, z + 4, 50, 1, "#5f77b0")
        probe(g, CX - 10, 122, 1.1)
        g.text(f"{1980 + int(L.s(2) * 5)}년", CX, 18, CREAM, 14, 2, "c", INK)
    elif L.i == 3:
        lab(g, t=t)
        q = L.q(3, 2.8)
        X, Y = (lambda y: 86 + y * 33), (lambda k: 176 - k * 3.1)
        g.rect(86, 176, 340, 2, CREAM); g.rect(85, 32, 2, 146, CREAM)
        g.text("어긋난 거리 (km)", 24, 14, AMBER, 11); g.text("해", 434, 172, AMBER, 11)
        for i in range(0, 11, 2): g.text(str(i), X(i), 181, GRAY, 9, 1, "c")
        for v in (1, 2, 3, 4): g.text(f"{v}만", 80, Y(v * 10) - 6, GRAY, 9, 1, "r"); g.rect(87, Y(v * 10), 338, 1, "#22345a")
        ys = np.linspace(0, 10 * q, 50)
        g.poly([(X(y), Y(.435 * y * y)) for y in ys] + [(X(10 * q), 176), (86, 176)], "#4a2030") if q > .05 else None
        g.line([(X(y), Y(.435 * y * y)) for y in ys], RED, 3)
        g.oval(X(10 * q), Y(43.5 * q * q), 4 + int(t * 6) % 3, 4 + int(t * 6) % 3, None, WHITE, 2)
        g.text(f"{int(43500 * q * q):,} km", 250, 52, AMBER, 14, 2, "c", INK)
        g.text("힘이 일정하다고 본 어림값", 250, 88, GRAY, 9, 1, "c")
    elif L.i == 4:
        space(g, t, 4)
        earth(g, 130, 106, 58)
        q = L.q(4, 2)
        g.arc(130, 106, 70, -90, -90 + 360 * min(1, q * 1.0), AMBER, 4)
        a = -pi / 2 + 2 * pi * q
        g.oval(130 + cos(a) * 68, 106 + sin(a) * 68, 5, 5, WHITE)
        for i, (s, v, c) in enumerate((("지구 한 바퀴", 40.0, AMBER), ("10년 동안 어긋난 거리", 43.5, RED))):
            y = 58 + i * 58
            g.text(s, 236, y, CREAM); g.rect(236, y + 18, 200 * v / 43.5 * ease(q), 18, c)
        g.rect(236 + 200 * 40 / 43.5, 66, 1, 96, CREAM)
    else:
        space(g, t, 3)
        q = L.q(5, 2.8)
        for i in range(2):
            pts = [(40 + u * 380, 150 - u * 90 + i * 74 * u * u) for u in np.linspace(0, max(.02, q), 40)]
            (g.line(pts, RED, 3) if i else [g.rect(x, y, 3, 2, SKY) for x, y in pts[::2]])
            x, y = pts[-1]
            g.oval(x, y, 5, 5, RED if i else None, WHITE)
        g.oval(420, 60, 14, 14, None, GREEN, 2); g.oval(420, 60, 8, 8, None, GREEN, 2)
        g.tag("예상한 곳", 360, 30, SKY, q=(q - .8) * 8); g.tag("실제로 닿은 곳", 380, 152, RED, WHITE, q=(q - .9) * 12)
        g.text("차이는 과장한 그림", 8, 198, GRAY, 9)


# ---------------------------------------------------------------- 8
def cardbox(g, x, y, w, h, s, c, q):
    if q <= 0: return False
    h2 = h * min(1, q)
    g.rect(x - w / 2 + 3, y + 3, w, h2, INK); g.rect(x - w / 2, y, w, h2, NAVY, c)
    if q > .8: g.tag(s, x, y + h - 22, c)
    return q > .8


def suspects(g, t, L):
    if L.i == 0:
        lab(g, "#1b1622", "#241d2e", t)
        q = back(L.s(0) / .5)
        y = 20 + 220 * (1 - q)
        paper(g, CX - 84, y, 168, 186)
        g.text("1998", CX, y + 12, RED, 14, 2, "c"); g.rect(CX - 68, y + 48, 136, 1, INK)
        g.text("설명되지 않는", CX, y + 58, INK, 11, 1, "c"); g.text("가속도에 대하여", CX, y + 74, INK, 11, 1, "c")
        for i in range(6): g.rect(CX - 68, y + 100 + i * 12, 136 - i * 31 % 50, 3, "#b7ad95")
        person(g, 60, 132, t, k=2); g.text("논문 모습은 상상한 그림", 472, 198, GRAY, 9, 1, "r")
    elif L.i == 1:
        g.rect(0, 0, W, H, "#5b6478")
        for i in range(7): g.rect(0, 24 + i * 28, W, 1, "#7d879c")
        for i in range(4):
            q = back((L.s(1) - i * .3) / .35)
            x, h = 84 + i * 104, (96, 126, 108, 138)[i]
            y = 212 - h * q
            g.oval(x, y, 20, 20, INK); g.rrect(x - 30, y + 20, 60, 140, 14, INK)
            g.text("?", x, y - 14, (AMBER, TEAL, RED, SKY)[i], 14, 2, "c")
        if .2 < L.s(1) % 1.2 < .28: g.flash = .7
    elif L.i == 2:
        space(g, t, 4)
        if cardbox(g, 130, 26, 180, 160, "가스 누출", AMBER, back(L.s(2) / .3)):
            probe(g, 110, 90, .85)
            for i in range(16):
                a = (t * 1.2 + i / 16) % 1
                g.oval(130 + a * 70, 92 + sin(i * 7) * 22 * a, 2 + a * 6, 2 + a * 5, mix(CREAM, NAVY, a))
        if cardbox(g, 350, 26, 180, 160, "암흑 물질", "#b59cf0", back((L.s(2) - 1.6) / .3)):
            for i in range(60):
                a, r = i * 2.4 + t * (.6 - i / 160), 6 + i * 1.0
                g.rect(350 + cos(a) * r * 1.25, 92 + sin(a) * r * .85, 2, 2, mix("#b59cf0", NAVY, i / 75))
            g.oval(350, 92, 10, 8, INK)
    elif L.i == 3:
        lab(g, "#1a1420", "#251c2e", t)
        a = L.s(3)
        y = 40 + min(90, 50 * (a % 1.9) ** 2 * 1.6)
        g.oval(90, y, 13, 12, RED); g.oval(86, y - 4, 4, 3, "#ff9aa2"); g.line([(90, y - 11), (94, y - 18)], "#6b4a2a", 2); g.oval(99, y - 17, 5, 2, GREEN)
        g.rect(50, 144, 80, 4, GRAY)
        formula(g, "F = G M m / r²", 300, 74, L.q(3, 1), CREAM, 2)
        if a > 1.2:
            g.line([(206, 126), (240, 60), (262, 112), (306, 56), (336, 118), (396, 62)], RED, 3)
            stamp(g, "틀렸을까?", 300, 138, a - 1.6, RED, 1); g.glitch = .12 * (a < 1.7)
    elif L.i <= 5:
        space(g, 0, 0)
        cx, cy = CX, 104
        sun(g, cx, cy, 9, t)
        for r, c, s, w in ((90, "#8fd3d8", "천왕성", .32), (180, "#4d74d8", "해왕성", .2)):
            for k in range(72):
                a = k * pi / 36
                g.rect(cx + cos(a) * r, cy + sin(a) * r * .5, 2, 1, "#3d4f7c")
            a = w * t + r
            x, y = cx + cos(a) * r, cy + sin(a) * r * .5
            if L.i == 4:
                u = np.hypot(cx - x, cy - y)
                g.arrow(x, y, x + (cx - x) / u * 42, y + (cy - y) / u * 42, RED, 4)
                for k in range(0, 72, 2):
                    b = k * pi / 36; z = 1 - .13 * L.q(4, 4)
                    g.rect(cx + cos(b) * r * z, cy + sin(b) * r * .5 * z, 2, 1, RED)
            g.oval(x, y, 8, 8, c, WHITE); g.text(s, x, y + 11, CREAM, 9, 1, "c", INK)
        if L.i == 5: stamp(g, "흔적 없음", CX, 166, L.s(5) - 1.0, GREEN, 2)
        g.text("궤도 변화는 과장한 그림", 8, 198, GRAY, 9)
    else:
        space(g, t, 3)
        probe(g, CX, 106, 1.9)
        a = L.s(6)
        g.light(CX + 10 + cos(a * 1.5 + 2) * 130 * max(0, 1 - a / 3), 104 + sin(a * 2) * 50 * max(0, 1 - a / 3), 60 + 30 * min(1, a / 3), .12)
        if a > 2.4: g.tag("다시, 우주선", CX, 14, RED, WHITE, q=(a - 2.4) / .2)


# ---------------------------------------------------------------- 9
def light(g, t, L):
    space(g, t, 2, c="#0c0a1c")
    y = 106
    if L.i == 1:
        s = L.s(1)
        g.poly([(20, 90), (66, 80), (66, 132), (20, 122)], GRAY, INK); g.rect(66, 78, 6, 56, AMBER)
        hit = max(0, s - 1.2)
        x = 330 + 12 * hit
        for i in range(12):
            a = s * 220 - i * 46
            if 72 < a + 72 < x - 24: photon(g, a + 72, y - 12 + i % 3 * 12, 0, AMBER, 26, t)
        g.oval(x, y, 24, 24, STEEL, WHITE); g.oval(x - 7, y - 8, 8, 7, WHITE)
        if hit: [g.line([(x - 26, y - 10 + k * 10), (x - 34 - int(t * 12) % 5, y - 14 + k * 14)], WHITE) for k in range(3)]; g.arrow(x + 28, y, x + 62, y, RED, 5)
        g.text("움직임은 과장한 그림", 8, 198, GRAY, 9)
    elif L.i == 2:
        s = L.s(2); u = s % 2.2
        x = 230 - 18 * ease(min(1, max(0, u - .5) / .6))
        g.rect(x - 34, y - 26, 60, 52, STEEL, WHITE); g.rect(x + 26, y - 10, 8, 20, AMBER)
        if u > .5:
            for k in range(3):
                if (u - .5) * 130 > k * 44: photon(g, x + 40 + (u - .5) * 130 - k * 44, y, 0, AMBER, 34, t, 3, 5)
            g.arrow(x - 40, y, x - 84, y, RED, 5)
            g.flash = max(0, .25 - (u - .5)); g.flash_color = AMBER
        g.tag("빛", 380, 150, AMBER); g.tag("반동", 130, 150, RED, WHITE, q=(s - .6) / .2)
    elif L.i == 3:
        x = CX + 10
        for i in range(40):
            a = (t * 2 + i * .13) % 1
            g.oval(x + 60 + a * 130, y + sin(i * 5) * 26 * a, 3 + a * 6, 3 + a * 5, mix(AMBER, "#3a2a3a", a))
        g.poly([(x - 70, y), (x - 44, y - 18), (x + 50, y - 18), (x + 50, y + 18), (x - 44, y + 18)], WHITE, INK); g.rect(x - 40, y + 4, 90, 14, STEEL); g.oval(x - 24, y - 4, 7, 7, SKY, INK); g.poly([(x + 30, y - 18), (x + 58, y - 38), (x + 58, y - 18)], RED); g.poly([(x + 30, y + 18), (x + 58, y + 38), (x + 58, y + 18)], RED); g.rect(x + 50, y - 11, 10, 22, GRAY)
        g.arrow(x - 82, y, x - 136, y, RED, 6); g.arrow(x + 110, y - 46, x + 160, y - 46, AMBER, 6)
        g.tag("반작용", x - 110, y + 20, RED, WHITE, q=(L.s(3) - 1.6) / .2); g.tag("작용", x + 136, y - 34 - 38, AMBER, q=(L.s(3) - 1.2) / .2); g.shake = .15
    elif L.i == 4:
        person(g, 92, 72, t, k=3)
        g.rect(196, 130, 44, 14, GRAY, INK); g.rect(240, 124, 12, 26, STEEL, INK); g.rect(192, 128, 12, 18, SKIN)
        for i in range(5): g.poly([(254, 136), (W, 60 + i * 12), (W, 212 - i * 12)], mix("#0c0a1c", "#ffe08a", .1 + i * .07))
        for i in range(5): photon(g, 262 + (t * 160 + i * 42) % 190, 116 + i * 10, (i - 2) * .12, WHITE, 18, t, 1, 2)
        g.arrow(250, 164, 226, 164, RED, 3); g.tag("아주 약한 반동", 238, 176, RED, WHITE, q=(L.s(4) - 1) / .2)
        g.rect(0, FL, W, 60, INK)
    elif L.i >= 5:
        formula(g, "힘 = 일률 ÷ 빛의 속력", CX, 44, L.q(5, 1.2), CREAM, 1)
        formula(g, "F = P / c", CX, 70, L.q(5, 1) if L.i > 5 or L.s(5) > .6 else 0, AMBER, 3)
        if L.i == 5:
            for i in range(9): photon(g, (t * 260 + i * 62) % (W + 60) - 40, 150 + i % 3 * 14, 0, (AMBER, CREAM, ORANGE)[i % 3], 28, t)
        else:
            g.text("빛의 속력  초속 약 30만 km", CX, 126, SKY, 11, 1, "c")
            g.rect(CX - 150, 146, 300, 44, INK, RED)
            g.text("1와트의 빛이 미는 힘", CX, 151, GRAY, 9, 1, "c"); g.text("0.0000000033 뉴턴"[:int(L.s(6) * 14)], CX, 168, RED, 14, 1, "c")
    clue(g, L, 0, 3, "빛의 운동량", RED)


# ---------------------------------------------------------------- 10
def rtg(g, t, L):
    if L.i == 0:
        space(g, t, 5); probe(g, CX, 106, 1.8)
        y = (t * 90) % 212
        g.rect(0, y, W, 2, TEAL); g.rect(0, y - 6, W, 1, "#1b5a58")
        for i, (a, b) in enumerate(((212, 60), (268, 98), (286, 36), (286, 174))):
            if int(t * 2) % 4 == i: g.oval(a, b, 14, 14, None, AMBER, 2); g.text("?", a, b - 7, AMBER, 14, 1, "c", INK)
    elif L.i == 1:
        space(g, t, 5); sun(g, 26, 34, 3, t)
        g.text("작아진 태양", 38, 40, GRAY, 9)
        probe(g, 210, 110, 1.6, hot=.35 + .2 * sin(t * 4))
        for s in (-1, 1): g.oval(247, 110 + s * 64, 22 + int(t * 4) % 3, 22 + int(t * 4) % 3, None, AMBER, 2)
        g.tag("원자력 전지", 350, 40, AMBER, q=(L.s(1) - 1.8) / .2)
        g.text("목성에 닿는 햇빛은", 392, 96, CREAM, 11, 1, "c"); g.text("지구의 약 27분의 1", 392, 112, AMBER, 11, 1, "c")
    elif L.i == 2:
        lab(g, "#1c1410", "#2a1e17", t)
        g.rrect(40, 44, 210, 124, 10, "#59677c", INK)
        for i in range(9): g.rect(50 + i * 22, 32, 8, 12, "#7c8aa0"); g.rect(50 + i * 22, 169, 8, 12, "#7c8aa0")
        g.rrect(54, 58, 182, 96, 6, "#2a1a16")
        gl = .5 + .3 * sin(t * 5)
        for r in (46, 38, 30): g.oval(118, 106, r, r, mix("#2a1a16", ORANGE, (50 - r) / 34 * gl + .1))
        g.oval(118, 106, 22, 22, mix(ORANGE, AMBER, gl), "#ffe08a")
        rng = np.random.default_rng(int(t * 6))
        for i in range(4):
            a = rng.uniform(0, 6.28); f = (t * 6) % 1
            g.rect(118 + cos(a) * (12 + 34 * f), 106 + sin(a) * (12 + 34 * f), 3, 3, WHITE)
        for i in range(3): g.arrow(166, 84 + i * 22, 192 + sin(t * 6) * 3, 84 + i * 22, RED, 4)
        for i in range(6): g.rect(200, 64 + i * 14, 26, 6, TEAL if i % 2 else SKY)
        g.line([(236, 82), (330, 82), (330, 62)], AMBER, 2); g.line([(236, 130), (380, 130), (380, 62)], AMBER, 2)
        for i in range(6):
            a = (t * 50 + i * 26) % 144
            g.rect(236 + a, 129, 4, 4, WHITE)
        g.rect(320, 30, 100, 36, NAVY, CREAM); g.text("측정 장비", 370, 41, GREEN if int(t * 3) % 2 else CREAM, 11, 1, "c")
        g.tag("플루토늄 238", 118, 184, ORANGE, q=(L.s(2) - .2) / .2); g.tag("열을 전기로", 290, 146, TEAL, q=(L.s(2) - 1.8) / .2)
    elif L.i == 3:
        lab(g, t=t)
        q, r = ease(L.q(3, 1.6)), ease((L.s(3) - 2.6) / .8)
        g.text("열", 50, 52, CREAM, 14); g.rect(84, 44, 340 * q, 34, RED)
        for i in range(0, int(340 * q), 8): g.rect(84 + i, 44 + abs(sin(i + t * 6)) * 6, 4, 2, AMBER)
        g.text(f"약 {int(2500 * q):,} W", 90, 84, RED, 14, 1)
        g.text("전기", 42, 128, CREAM, 14); g.rect(84, 120, 340 * 155 / 2500 * r, 34, TEAL)
        if r > .1: g.text(f"약 {int(155 * r)} W", 90, 160, TEAL, 14, 1)
        g.text("발사 무렵의 값", 424, 194, GRAY, 9, 1, "r")
    elif L.i == 4:
        space(g, t, 4)
        probe(g, 210, 106, 1.5, hot=.7 + .2 * sin(t * 5))
        for s in (-1, 1):
            for i in range(10):
                a = i * pi / 5 + .3; r = 18 + (t * 60 + i * 13) % 60
                photon(g, 244 + cos(a) * r, 106 + s * 60 + sin(a) * r, a, IR[i % 3], 16, t, 1, 2)
        g.tag("적외선", 396, 98, RED, WHITE, 14, 1, (L.s(4) - 1.4) / .25)
    else:
        g.im.paste(heat(np.full((H // 2, W // 2), .06)), (0, 0))
        def glow(x, y, rx, ry, v, n=5):
            for i in range(n): k = 1 - i / n * .75; g.oval(x, y, rx * k, ry * k, HEAT[min(8, int(v * (i + 1) / n * 8))])
        glow(96, 78, 26, 28, .8); glow(96, 170, 46, 58, .6)
        glow(240, 140, 30, 30, 1.0); g.rect(262, 128, 14, 4, HEAT[5]); g.rect(276, 128, 4, 22, HEAT[5]); g.rect(262, 148, 14, 4, HEAT[5])
        for i in range(3): g.line([(226 + i * 14 + sin(j * .5 + t * 4) * 3, 104 - j * 2) for j in range(18)], HEAT[4], 2)
        for s in (-1, 1): glow(394, 106 + s * 52, 17, 17, 1)
        g.rect(388, 60, 2, 90, HEAT[3]); glow(380, 106, 16, 14, .5); g.arc(400, 106, 44, 130, 230, HEAT[2], 5)
        for x, s in ((96, "사람"), (246, "뜨거운 차"), (382, "우주선")): g.tag(s, x, 17, INK, CREAM)
        g.rect(0, (t * 70) % 212, W, 1, WHITE); g.rect(0, FL, W, 60, INK); g.text("열을 색으로 나타낸 개략 그림", 472, 198, WHITE, 9, 1, "r", INK)


# ---------------------------------------------------------------- 11
def recoil(g, t, L):
    space(g, t, 5)
    y = 108
    if L.i == 0:
        r = 22
        g.oval(CX, y, r, r, RED, AMBER, 2)
        for i in range(12):
            a = i * pi / 6; d = 28 + (t * 50) % 44
            photon(g, CX + cos(a) * d, y + sin(a) * d, a, IR[i % 3], 18, t, 2, 2)
        if L.s(0) > 1.8:
            q = ease((L.s(0) - 1.8) / .5)
            for a in (0, pi / 2, pi, 1.5 * pi): g.arrow(CX + cos(a) * 24, y + sin(a) * 24, CX + cos(a) * (24 - 20 * q), y + sin(a) * (24 - 20 * q), WHITE, 3)
            g.tag("합치면 0", 390, 96, TEAL, INK, 14, 1, (L.s(0) - 2.4) / .25)
        return
    x = 236 - (6 * ease(L.q(3, 3)) if L.i >= 3 else 0)
    earth(g, 26, y, 9); g.text("지구", 26, y + 14, SKY, 9, 1, "c")
    if L.i == 1:
        for i in range(3): g.arc(x - 60, y, 20 + (t * 40 + i * 40) % 120, 165, 195, mix(VOID, SKY, .6), 2)
    # 전지에서 나온 열: 왼쪽으로 간 것은 안테나 뒷면에서 되튕긴다
    if L.i >= 2:
        for s in (-1, 1):
            for i in range(5):
                u = (t * .55 + i / 5) % 1
                x0, y0 = x + 32, y + s * 62
                hx, hy = x - 8, y + s * (22 + i * 3)
                c = IR[i % 3]
                if u < .3:
                    k = u / .3; a = np.arctan2(hy - y0, hx - x0)
                    photon(g, x0 + (hx - x0) * k, y0 + (hy - y0) * k, a, c, 12, t, 2, 2)
                else:
                    k = (u - .3) / .7
                    photon(g, hx + k * 250, hy + s * k * 14, s * .06, c, 24, t, 2, 3)
    probe(g, x, y, 1.5, hot=.8 if L.i >= 2 else .2)
    if L.i == 1:
        a = L.s(1)
        g.tag("접시 안테나", x - 40, 40, CREAM, q=(a - .8) / .2); g.tag("전지", x + 78, 38, AMBER, q=(a - 2.6) / .2); g.tag("나는 방향 →", 410, 98, GREEN, q=(a - 1.4) / .2)
    elif L.i == 2:
        g.tag("안테나 뒷면에서 튕김", 126, 24, RED, WHITE, q=(L.s(2) - 2) / .2)
    elif L.i == 3:
        g.arrow(400, 30, 456, 30, AMBER, 6); g.text("빛이 더 많이 나감", 392, 46, AMBER, 11, 1, "c", INK)
        g.arrow(x - 54, y, x - 128 - sin(t * 6) * 5, y, RED, 8); g.tag("반동", x - 92, y + 16, RED, WHITE); g.shake = .2
    elif L.i == 4:
        g.rect(300, 36, 164, 132, INK, AMBER)
        q = L.q(4, 1.4)
        g.text(f"{int(65 * q)} W", 382, 46, AMBER, 14, 3, "c", INK)
        g.rect(316, 104, 132, 14, RED); g.rect(316, 104, 4 if q >= 1 and int(t * 5) % 2 else 3, 14, WHITE); g.text("전체 열", 316, 122, GRAY, 9)
        if L.s(4) > 2.2: g.text("그중 약 3%", 382, 142, WHITE, 11, 1, "c")
        g.arrow(x - 54, y, x - 120, y, RED, 7)
    g.text("열이 나가는 모양은 개략 그림", 8, 198, GRAY, 9)


# ---------------------------------------------------------------- 12
def reel(g, x, y, r, a, c="#3c465a"):
    g.oval(x, y, r, r, c, INK); g.oval(x, y, r * .82, r * .82, "#6b4a34"); g.oval(x, y, r * .5, r * .5, STEEL)
    for i in range(3): g.oval(x + cos(a + i * 2.09) * r * .3, y + sin(a + i * 2.09) * r * .3, r * .11, r * .11, INK)
    g.oval(x, y, r * .08, r * .08, INK)


def box_(g, x, y, w=46, h=30):
    g.rect(x, y, w, h, "#a87b4c", INK); g.rect(x, y, w, 6, "#c4965f"); g.rect(x + w / 2 - 3, y, 6, h, "#8a6238"); g.rect(x + 5, y + 14, 12, 8, CREAM)


def tapes(g, t, L):
    if L.i == 0:
        g.sky((0, "#10131f"), (.7, "#2b2f45")); g.rect(0, 178, W, 40, "#1c1f2b")
        for i in range(12):
            u = (t * .8 + i / 12) % 1
            x, y = 90 + 160 * u, 60 - 70 * sin(u * pi) + 90 * u
            g.poly([(x, y), (x + 15, y + 3 * sin(t * 6 + i)), (x + 13, y + 19), (x - 2, y + 17)], (CREAM, "#c0704a", "#5a7fa8")[i % 3], INK)
        g.poly([(176, 124), (330, 124), (316, 186), (190, 186)], "#3f6f55", INK); g.rect(170, 116, 166, 10, "#58906f", INK)
        for i in range(5): g.rect(200 + i * 26, 132, 4, 46, "#2f5441")
        stamp(g, "폐기 예정", 380, 48, L.s(0) - 2.4, RED, 1)
    elif L.i == 1:
        lab(g, "#1a1d10", "#262b18", t)
        for i in range(24):
            x, y = 40 + i % 8 * 57, 44 + i // 8 * 62
            if L.s(1) > i * .06: reel(g, x, y, 24, t * (1 if i % 2 else -1) + i, ("#3c465a", "#5a3c46", "#3c5a4a")[i % 3])
        g.glitch = .1 * (int(t * 5) % 5 == 0)
    elif L.i == 2:
        g.rect(0, 0, W, H, "#3a3442")
        for i in range(9): g.rect(170 + i * 36, 18 + (8 - i) * 0 + i * 20, 330, 12 + 200, "#5a5064" if i % 2 else "#645a70")
        g.poly([(150, 212), (150, 30), (184, 30), (W, 206), (W, 212)], "#241f2c")
        for i in range(9): g.rect(170 + i * 36, 18 + i * 20, 40, 8, "#8d8099"); g.rect(170 + i * 36, 18 + i * 20, 6, 28, "#77698a")
        for x, y in ((162, 180), (212, 180), (262, 180), (312, 180), (172, 148), (222, 148), (272, 148), (182, 116), (228, 116)): box_(g, x, y)
        q = L.q(2, 1.6)
        g.light(60 + 160 * ease(q), 80 + 70 * ease(q), 74, .22)
        if q >= 1:
            n = int(400 * min(1, (L.s(2) - 1.6) / 1.4))
            g.text(f"{n}여 개" if n >= 400 else str(n), 92, 60, AMBER, 14, 2, "c", INK); reel(g, 92, 130, 26, t * 3)
    elif L.i == 3:
        lab(g, "#231c14", "#30271b", t)
        person(g, 170, 66, t, k=3, coat="#6b5a3f", hair="#c9c4bb", look=1)
        g.rect(0, 182, W, 40, "#5a4330"); g.rect(0, 182, W, 2, "#8a6a4c")
        g.rect(306, 128, 82, 52, INK, GRAY); g.rect(311, 133, 72, 42, "#0d2a2a"); g.rect(296, 180, 102, 6, GRAY)
        for i in range(5): g.rect(316, 139 + i * 7, (i * 29 + int(t * 20)) % 60, 2, GREEN)
        g.poly([(80, 96), (112, 86), (144, 96), (138, 136), (112, 152), (86, 136)], TEAL, CREAM); g.text("보관", 112, 110, INK, 11, 1, "c")
        g.text("인물은 상상한 그림", 8, 198, GRAY, 9, edge=INK)
    else:
        g.rect(0, 0, W, H, INK); g.rrect(50, 18, 380, 188, 10, "#59677c"); g.rect(62, 24, 356, 170, "#04140f")
        q = L.q(4, L.d(4) * .7)
        rng = np.random.default_rng(int(t * 8))
        for i in range(13):
            y = 28 + i * 12
            if i / 13 < q:
                g.text(f"{1973 + i * 2}   {80 - i * 4:>3}   ·   {150 - i * 6} W", 74, y, GREEN, 9)
            else:
                g.text("".join(rng.choice(list("01#%&@?/x")) for _ in range(28)), 74, y, "#2f7a55", 9)
        g.line([(262 + i * 1.44, 70 + i * .75 + sin(i * .7) * 3) for i in range(int(100 * q) + 2)], AMBER, 2); g.rect(260, 40, 1, 132, GREEN); g.rect(260, 172, 148, 1, GREEN)
        g.text("온도", 270, 36, AMBER, 9)
        g.text("화면 속 숫자는 예시", 414, 178, "#2f7a55", 9, 1, "r")
        g.glitch = .3 * (1 - q) * (int(t * 6) % 2)


# ---------------------------------------------------------------- 13
def proof(g, t, L):
    lab(g, "#0f1a2e", "#182843", t)
    if L.i == 1:
        yr = 176 * ease(L.q(1, 3.6))
        rng = np.random.default_rng(5); life = rng.permutation(100)
        n = 100 * .5 ** (yr / 88)
        for i in range(100):
            x, y = 60 + i % 10 * 15, 58 + i // 10 * 15
            on = life[i] < n
            g.oval(x, y, 5, 5, ORANGE if on else "#22304e", "#ffe08a" if on else None)
            if on and rng.random() < .1: g.rect(x + sin(t * 9 + i) * 8, y - 6, 2, 2, WHITE)
        g.text(f"{int(yr)}년", 340, 48, CREAM, 14, 3, "c", INK); g.rect(256, 110, 170, 22, INK, CREAM); g.rect(258, 112, 166 * n / 100, 18, ORANGE)
        g.rect(258 + 83, 106, 1, 30, WHITE); g.text("절반", 341, 138, CREAM, 11, 1, "c"); g.text("플루토늄 238", 341, 162, ORANGE, 11, 1, "c")
    elif L.i == 2:
        q = L.q(2, 4)
        for i, k in enumerate((1, .8, .62)):
            if L.s(2) < i * 1.1: continue
            y = 68 + i * 50
            g.text(("처음", "세월이 흐른 뒤", "더 흐른 뒤")[i], 40, y - 6, CREAM)
            g.oval(190, y, 18 * k, 18 * k, mix("#5a2030", RED, k), AMBER)
            g.text("→", 222, y - 7, GRAY, 11); probe(g, 390, y, .48, hot=k)
            g.arrow(366, y, 366 - 100 * k, y, RED, max(2, int(7 * k)))
        g.text("열", 190, 32, RED, 11, 1, "c"); g.text("붙잡는 힘", 316, 32, RED, 11, 1, "c"); g.text("크기는 예시", 8, 198, GRAY, 9)
    elif L.i == 3:
        g.rect(70, 178, 350, 2, CREAM); g.rect(69, 52, 2, 128, CREAM); g.text("세로: 이상한 가속도", 136, 28, AMBER, 11); g.text("시간", 424, 172, AMBER, 11)
        rng = np.random.default_rng(8); q = L.q(3, 2.6)
        f = lambda u: 60 + 62 * (1 - .5 ** (u * 1.5))
        for i in range(26):
            u = i / 25
            if u < q: y = f(u) + rng.uniform(-11, 11); x = 84 + u * 320; g.rect(x, y - 9, 1, 19, BLUE); g.rect(x - 2, y - 2, 5, 5, SKY)
        if L.s(3) > 2.4: v = ease((L.s(3) - 2.4) / 1); g.line([(84 + u * 320, f(u)) for u in np.linspace(0, max(.03, v), 40)], RED, 3)
        g.tag("2011년", 360, 34, INK, CREAM, 14, 1, L.s(3) / .2); g.text("모양을 보여 주는 그림", 416, 194, GRAY, 9, 1, "r")
    elif L.i == 4:
        q = L.q(4, 4)
        probe(g, 118, 108, 1.4, hot=.5 + .4 * q)
        for i in range(0, 200, 14):
            if i / 200 < q: g.rect(60 + i, 48, 1, 134, "#2b6f7a")
        for i in range(0, 150, 14):
            if i / 150 < q: g.rect(60, 48 + min(i, 134), 190, 1, "#2b6f7a")
        g.tag("2012년  열 계산", 154, 188, INK, CREAM)
        a = L.s(4)
        for i, (s, c, d) in enumerate((("관측한 힘", SKY, 1.6), ("계산한 반동", RED, 2.6))):
            u = ease((a - d) / .8); y = 62 + i * 52
            g.text(s, 290, y - 18, CREAM); g.arrow(452, y + 6, 452 - 150 * u, y + 6, c, 8)
        if a > 4: g.tag("들어맞는다", 372, 156, GREEN, INK, 14, 1, (a - 4) / .2); g.flash = max(0, .35 - (a - 4) * 2)
    elif L.i == 5:
        a = L.s(5)
        paper(g, CX - 140, 48, 280, 154)
        g.text("이상한 가속도", CX - 120, 64, INK, 11); g.text("열의 반동", CX - 120, 96, INK, 11)
        g.rect(CX - 20, 64, 140, 12, "#5a86b8"); g.rect(CX - 20, 96, 140 * ease((a - .4) / 1), 12, RED); g.text("−", CX - 134, 96, INK, 11)
        g.rect(CX - 124, 122, 248, 1, INK); g.text("남은 것", CX - 120, 146, INK, 11)
        stamp(g, "없음", CX + 50, 142, a - 2.6, "#2a8c3f", 2)
    elif L.i == 6:
        a = L.s(6)
        g.oval(80, 100, 26, 24, RED); g.oval(72, 92, 8, 6, "#ff9aa2"); g.line([(80, 78), (87, 64)], "#6b4a2a", 3); g.oval(97, 66, 9, 4, GREEN)
        formula(g, "F = G M m / r²", 300, 78, L.q(6, .9), CREAM, 2)
        if a > 1.3: g.rect(170, 66, 260, 48, None, GREEN); g.tag("그대로", 300, 130, GREEN, INK, 14, 1, (a - 1.3) / .2); check(g, 420, 52, (a - 1.4) / .3)
    clue(g, L, 0, 4, "반감기", ORANGE)


# ---------------------------------------------------------------- 14
def close(g, t, L):
    if L.i <= 3:
        lab(g, "#101626", "#182138", t)
        g.text("사건 정리", CX, 14, AMBER, 14, 1, "c")
        for i, (n, s, f, c) in enumerate((("관성", "속도가 변하면 힘", "힘 = 질량 × 가속도", AMBER), ("도플러 효과", "진동수로 속도를", "멀어지면 낮아진다", TEAL), ("빛의 운동량", "빛도 물체를 민다", "F = P / c", RED))):
            q = back(L.s(i + 1) / .4)
            if q <= 0: continue
            x, y = 92 + i * 148, 44 + (1 - q) * 160
            g.rect(x - 60, y + 4, 128, 148, INK); g.rect(x - 64, y, 128, 148, NAVY, c)
            if L.i == i + 1: g.rect(x - 66, y - 2, 132, 152, None, WHITE)
            g.tag(n, x, y + 10, c, INK if i < 2 else WHITE)
            cy = y + 66
            if i == 0:
                u = (t * 40) % 80 - 40; [g.oval(x - 40 + k * 20, cy, 6, 6, None, "#4a5f92") for k in range(5)]; g.oval(x + u, cy, 8, 8, AMBER)
            elif i == 1:
                [g.arc(x + 30, cy, 14 + k * 11 + (t * 8) % 11, 160, 200, c, 2) for k in range(6)]; g.oval(x + 34, cy, 5, 5, WHITE)
            else:
                photon(g, x - 44 + (t * 50) % 40, cy, 0, AMBER, 26, t); g.oval(x + 32 + (t * 4) % 8, cy, 11, 11, STEEL, WHITE)
            g.text(s, x, y + 104, CREAM, 11, 1, "c"); g.text(f, x, y + 124, c, 11, 1, "c")
    elif L.i == 4:
        space(g, t, 6)
        for r in (96, 78, 60): g.oval(CX + 20, 106, r + sin(t * 3) * 4, (r + sin(t * 3) * 4) * .85, mix(VOID, ORANGE, (110 - r) / 230))
        for i in range(14):
            a = i * pi / 7; d = 60 + (t * 40 + i * 9) % 60
            photon(g, CX + 20 + cos(a) * d, 106 + sin(a) * d * .8, a, IR[i % 3], 14, t, 1, 2)
        probe(g, CX, 106, 1.5, hot=.9)
        g.tag("범인: 자신의 온기", CX, 14, RED, WHITE, 14, 1, (L.s(4) - 1.6) / .25)
    else:
        s = L.t - L.at[5]
        space(g, t, 10, 7)
        for i in range(260):                                 # 은하수
            a = (i * 61.8) % W; b = 150 - a * .22 + sin(i * 12.9) * 24 * sin(i * 3.3)
            g.rect(a, b, 1, 1, mix(VOID, ("#8fa3d8", "#c9a8d8", "#e8d8b0")[i % 3], .35 + .25 * sin(t * 2 + i)))
        sun(g, 30, 160, 2, t)
        k = max(.22, 1.2 - s * .1)
        x, y = 170 + s * 24, 110 - s * 6
        probe(g, x, y, k)
        if s < 6: g.arc(x - 30 * k, y, 10 + (s * 40) % 90, 160, 200, mix(VOID, SKY, max(0, .8 - s / 6)), 2)
        if L.i == 5: g.tag("마지막 신호  2003년 1월", 110, 22, INK, CREAM, q=(s - .4) / .25)
        else: g.tag("사건 파일 002  종결", CX, 140, RED, WHITE, 14, 1, L.s(6) / .3)


SCENES = {"open": open_, "title": title, "launch": launch, "inertia": inertia, "gravity": gravity, "doppler": doppler, "tiny": tiny, "suspects": suspects, "light": light, "rtg": rtg, "recoil": recoil, "tapes": tapes, "proof": proof, "close": close}
MOOD = {"open": "dread", "title": "title", "launch": "hope", "inertia": "pulse", "gravity": "mystery", "doppler": "pulse", "tiny": "mystery", "suspects": "tense", "light": "mystery", "rtg": "pulse", "recoil": "pulse", "tapes": "tense", "proof": "mystery", "close": "hope"}
EVENTS = [("open", 3, 1.6, "static"), ("open", 4, 0, "creak"), ("open", 5, 2.3, "snap"), ("open", 6, 2.6, "ding"), ("launch", 0, .6, "boom"), ("launch", 1, 0, "ding"), ("launch", 2, .45, "snap"), ("launch", 4, 0, "ding"),
          ("inertia", 0, 0, "boom"), ("inertia", 5, 1.9, "boom"), ("gravity", 0, .6, "snap"), ("gravity", 0, 1.6, "snap"), ("gravity", 2, 1.5, "ding"), ("gravity", 2, 3, "ding"), ("gravity", 3, .4, "ding"), ("gravity", 4, .1, "ding"), ("gravity", 4, 1.5, "ding"), ("gravity", 5, 1.2, "boom"),
          ("doppler", 0, 0, "boom"), ("doppler", 5, 2.6, "boom"), ("doppler", 5, 2.6, "static"), ("tiny", 0, 3, "ding"), ("tiny", 3, 2.8, "ding"), ("tiny", 5, 2.6, "snap"),
          ("suspects", 0, .2, "snap"), ("suspects", 1, .2, "snap"), ("suspects", 1, 1.4, "snap"), ("suspects", 3, 1.2, "creak"), ("suspects", 5, 1.0, "boom"), ("suspects", 6, 2.4, "ding"),
          ("light", 0, 0, "boom"), ("light", 1, 1.2, "snap"), ("light", 2, .5, "ding"), ("light", 5, .6, "ding"), ("rtg", 1, 1.8, "ding"), ("rtg", 3, 2.6, "ding"), ("rtg", 4, 1.4, "snap"),
          ("recoil", 0, 2.4, "ding"), ("recoil", 2, 2, "snap"), ("recoil", 3, 0, "boom"), ("recoil", 4, 1.4, "ding"), ("tapes", 0, 2.4, "boom"), ("tapes", 1, 0, "static"), ("tapes", 2, 3, "ding"), ("tapes", 4, 0, "static"),
          ("proof", 0, 0, "boom"), ("proof", 3, 2.4, "ding"), ("proof", 4, 4, "ding"), ("proof", 5, 2.6, "boom"), ("proof", 6, 1.3, "ding"), ("close", 1, 0, "ding"), ("close", 2, 0, "ding"), ("close", 3, 0, "ding"), ("close", 4, 1.6, "boom"), ("close", 6, 0, "boom")]


def thumb(g):
    """썸네일. 왼쪽 위 320x180 만 쓴다."""
    space(g, 0, 0, 3)
    for i in range(9): g.rect(14 + i * 13, 132 + (i % 2) * 3, 9, 4, mix(VOID, RED, .3 + i / 12))
    for s in (-1, 0, 1): g.line([(132, 133 + s * 17), (166, 133 + s * 10)], RED, 6)
    g.line([(132, 112), (132, 154)], RED, 7)
    probe(g, 204, 126, 1.35, "#d5dde8", hot=.6)
    g.text("누가 우주선을", 10, 8, WHITE, 14, 2, edge=INK); g.text("붙잡았나?", 10, 42, AMBER, 14, 3, edge=INK)
