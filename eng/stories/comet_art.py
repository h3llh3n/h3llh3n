"""코멧 편의 장면. 함수마다 (그림판 g, 장면 시각 t, 문장 시각 L) 을 받는다.
L.q(i, 길이) 는 i번째 문장이 시작된 뒤의 진행(0~1), L.s(i) 는 지난 초."""
from functools import lru_cache

import numpy as np

from ..px import *

SEA = ((0, "#101a33"), (.35, "#24365e"), (.6, "#4f6d97"), (.72, "#8fa9c4"))
CX, FL = W // 2, 212                      # 화면 가운데, 대화창이 시작되는 높이
sin, cos, pi = np.sin, np.cos, np.pi


def sea(g, t, y=140, c=NAVY):
    g.rect(0, y, W, H - y, c)
    for i in range(26):
        yy = y + 3 + i * 3
        x = (i * 97 + t * (6 + i)) % (W + 60) - 60
        g.rect(x, yy, 14 + i, 1, mix(c, SKY, .45))
        g.rect((x + 250) % W, yy + 1, 8 + i, 1, mix(c, SKY, .25))


def lab(g, c="#0f1a2e", line="#182843", t=0):
    """모눈 배경"""
    g.rect(0, 0, W, H, c)
    o = int(t * 4) % 20
    for x in range(-o, W, 20):
        g.rect(x, 0, 1, FL, line)
    for y in range(o, FL, 20):
        g.rect(0, y, W, 1, line)


def clue(g, L, i, n, s, c=AMBER):
    """단서 번호가 쾅 찍히고 왼쪽 위로 올라간다"""
    a, q = L.s(i), ease((L.t - L.at[i + 1] + .3) / .3)
    if a < 0:
        return
    if a < .18:
        g.shake, g.flash = 1, .5 - a * 2.5
    if q < 1:
        g.tag(f"단서 {n}  {s}", CX, 70 - q * 30, c, INK, 14, 2, a / .15)
    else:
        g.tag(f"단서 {n}  {s}", 76, 24, c)


def formula(g, s, x, y, q, c=CREAM, k=2):
    f, n = 11 if "σ" in s else 14, int(len(s) * max(0, min(1, q)) + .01)        # 14 글꼴에는 σ 가 없다
    g.text(s[:n], x - g.width(s, f, k) / 2, y, c, f, k, edge=INK)


# ---------------------------------------------------------------- 1
def open_(g, t, L):
    if L.i <= 1:
        g.sky(*SEA)
        clouds(g, t, 40, "#5f7ba3", 7, 1)
        clouds(g, t, 88, "#8fa9c4", 13, 2, 5, .8)
        sea(g, t)
        if L.i < 1:
            g.text("1954.01.10"[:int(t * 9)], CX, 84, CREAM, 14, 3, "c", INK)
            if t > 1.4:
                g.tag("이탈리아 앞바다", CX, 138, AMBER, q=(t - 1.4) / .25)
        else:
            s, cut = L.s(1), L.d(1) * .72
            x = 520 - s * 95
            if s < cut:
                comet(g, x, 74 - s * 2 + sin(t * 3), .9)
                for i in range(12):
                    g.rect(x + 72 + i * 9, 74 - s * 2 + i % 3, 6, 1, mix(WHITE, "#5f7ba3", i / 12))
                g.glitch = max(0, (s - cut + .5)) * .8
            else:
                a = s - cut
                g.flash = max(0, 1 - a * 3)
                g.shake = max(0, .8 - a)
                g.noise = max(0, .5 - a * .3)
                g.text("신호 끊김", CX, 90, RED if int(t * 5) % 2 else CREAM, 14, 2, "c", INK)
    elif L.i == 2:
        lab(g, "#0d2440", "#15345a", t)
        q = L.q(2, 1.4)
        comet(g, CX, 98, 1.75, "#7fb2de", dark=False)
        a = np.asarray(g.im).copy()
        cut = int(W * q)
        lab(g, "#0d2440", "#15345a", t)
        b = np.asarray(g.im).copy()
        a[:, cut:] = b[:, cut:]
        g.im.paste(Image.fromarray(a))
        g.rect(cut, 0, 2, FL, WHITE)
        g.dash(100, 150, 382, 150, SKY)
        g.text("세계 최초의 제트 여객기", CX, 156, CREAM, 11, 1, "c")
        g.text("COMET", CX, 14, AMBER, 14, 2, "c", INK)
    elif L.i == 3:
        g.rect(0, 0, W, H, "#16324f")
        sea(g, t, 0, "#16324f")
        boot = [(150, 10), (205, 6), (232, 26), (214, 40), (232, 62), (262, 84), (292, 100), (318, 122), (308, 128), (290, 118), (298, 140), (286, 166), (276, 160), (280, 140), (262, 120), (238, 108), (214, 92), (196, 70), (184, 48), (160, 40), (140, 34)]
        for dx in (3, 0):
            g.poly([(x + dx + 20, y + dx + 10) for x, y in boot], INK if dx else "#5c7f5a", None if dx else "#87ab7b")
        g.poly([(262, 184), (296, 176), (290, 200), (268, 196)], "#5c7f5a"); g.poly([(140, 116), (158, 112), (160, 150), (144, 154)], "#5c7f5a")
        for i, (x, y, s, w) in enumerate(((190, 74, "1월 10일  엘바섬 근처", 1), (248, 150, "4월 8일  나폴리 앞바다", 1))):
            a = L.s(3) - i * 1.3
            if a > 0:
                r = 26 * (1 - back(a / .3)) + 7
                g.line([(x - r, y - r), (x + r, y + r)], RED, 3); g.line([(x - r, y + r), (x + r, y - r)], RED, 3)
                g.oval(x, y, (a * 24) % 34, (a * 24) % 34, None, RED)
                g.tag(s, 388, 60 + i * 60, CREAM, q=(a - .2) / .2)
                g.line([(x + 10, y), (322, 70 + i * 60)], CREAM)
                if a < .15: g.shake = .7
        g.text("개략도", 8, 198, GRAY, 9)
    elif L.i == 4:
        g.rect(0, 0, W, H, INK)
        n = int(56 * L.q(4, 1.8) + .5)
        for i in range(n):
            x, y = 92 + i % 14 * 23, 62 + i // 14 * 32
            f = int(t * 6 + i * 1.7) % 3
            g.oval(x, y, 7 + f, 7 + f, "#2a1d10")
            g.rect(x - 1, y + 2, 3, 7, CREAM); g.rect(x - 1, y - 3 - f % 2, 3, 5, AMBER); g.rect(x, y - 1, 1, 2, WHITE)
    elif L.i == 5:
        lab(g, "#1b1622", "#241d2e", t)
        g.rect(CX - 112, 36, 100, 14, "#b98d4f"); g.rect(CX - 112, 46, 224, 140, "#d3a866"); g.rect(CX - 96, 60, 192, 112, CREAM)
        for i in range(6):
            g.rect(CX - 84, 74 + i * 13, 150 - i * 17 % 60, 3, "#b7ad95")
        a = L.s(5) - .9
        if a > 0:
            k = 2 if a > .12 else 3
            g.text("원인 불명", CX, 100, RED, 14, k, "c", CREAM)
            g.shake = max(0, .8 - a * 3)
    else:
        g.rect(0, 0, W, H, "#3b4a5e")
        for x in range(0, W, 60):
            g.rect(x, 0, 1, FL, "#2d394a")
            for y in range(8, FL, 16):
                g.rect(x + 5, y, 3, 3, "#66788f"); g.rect(x + 6, y + 1, 2, 2, "#222c3a")
        g.line([(312, 88), (318, 93), (321, 101), (328, 104), (331, 112), (339, 116)], INK, 1)
        q = L.q(6, 2.6)
        g.light(90 + 235 * ease(q), 60 + 42 * ease(q) + sin(t * 2) * 5, 52, .16)
        if q >= 1:
            g.oval(325, 102, 24 + int(t * 4) % 2, 24, None, RED, 2)


def title(g, t, L):
    g.rect(0, 0, W, H, INK)
    for i in range(60):
        x, y = (i * 83 + t * 9) % W, i * 47 % 262
        g.rect(x, y, 1 + i % 2, 1 + i % 2, NAVY if i % 3 else BLUE)
    g.text("공대 사건 파일", CX, 46, TEAL, 14, 2, "c")
    g.rect(CX - 150 * ease(t / .5), 86, 300 * ease(t / .5), 2, AMBER)
    if t > .35:
        k = 3
        g.text("금속은 왜", CX, 104, CREAM, 14, k, "c", "#5a1420")
        if t > .9: g.text("지치는가", CX, 156, AMBER, 14, k, "c", "#5a1420")
    if t > 1.6:
        g.tag("001  재료역학 · 피로 파괴", CX, 220, RED, WHITE, q=(t - 1.6) / .25)
    g.glitch = max(0, .7 - t) + max(0, .35 - abs(t - 1.0)) * .9 + (.3 if int(t * 7) % 19 == 0 else 0)
    g.flash = max(0, .6 - t * 2)


# ---------------------------------------------------------------- 3
def sky(g, t, L):
    if L.i <= 1:
        up = L.q(1, 2.2)
        g.sky((0, mix("#3f78b5", "#0c1733", up)), (.5, mix("#7db4dd", "#2c5a94", up)), (1, mix("#d8ecf5", "#7db4dd", up)))
        clouds(g, -t * 5, 60 + up * 130, "#eaf4fb", -34, 3)
        clouds(g, -t * 8, 150 + up * 90, WHITE, -60, 4, 5, 1.2)
        x = CX - 10 + (1 - ease(t / 1.4)) * 330
        comet(g, x, 104 + sin(t * 2) * 3, 1.25)
        for i in range(9):
            g.rect(x + 92 + (i * 37 + t * 200) % 180, 82 + i * 5, 26, 1, WHITE)
        if L.i == 0:
            g.tag("1952.05.02  첫 여객 비행", CX, 20, AMBER, q=(t - 1) / .3)
        else:
            km = 12.2 * ease(up)
            g.rect(438, 20, 10, 170, INK); g.rect(440, 188 - 166 * km / 13, 6, 166 * km / 13, AMBER)
            for i in range(0, 13, 3):
                y = 188 - 166 * i / 13
                g.rect(434, y, 4, 1, CREAM); g.text(str(i), 431, y - 5, CREAM, 9, at="r", edge=INK)
            g.text(f"{km:.1f} km", 60, 22, WHITE, 14, 2, edge=INK)
    elif L.i == 2:
        lab(g, t=t)
        q = L.q(2, 1.5)
        for x, v, s, c in ((150, 1, "땅 위", TEAL), (330, .185, "12 km 상공", SKY)):
            g.rect(x - 46, 40, 92, 124, NAVY, GRAY)
            g.rect(x - 45, 163 - 122 * v * ease(q), 90, 122 * v * ease(q), mix(c, INK, .55))
            rng = np.random.default_rng(4)
            for i in range(int(90 * v)):
                a, b = rng.uniform(0, 88), rng.uniform(0, 116)
                a, b = abs((a + t * rng.uniform(-50, 50)) % 176 - 88), abs((b + t * rng.uniform(-50, 50)) % 232 - 116)
                g.rect(x - 44 + a, 42 + b, 2, 2, c)
            g.text(s, x, 172, CREAM, 11, 1, "c")
            g.text(f"{v * 101 * ease(q):.0f} kPa", x, 188, c, 11, 1, "c")
        g.text("기압", CX, 14, AMBER, 14, 1, "c")
    else:
        g.sky((0, "#0c1733"), (.6, "#2c5a94"), (1, "#7db4dd"))
        clouds(g, -t * 5, 190, "#cfe4f2", -30, 6)
        puff = 0 if L.i == 3 else 9 * back(L.s(4) / .8) + sin(t * 5) * .8
        q = L.q(3, 1.6)
        comet(g, CX, 100, 2.0, puff=puff)
        rng = np.random.default_rng(2)
        for i in range(int(70 * q)):
            a, b = rng.uniform(-100, 50), rng.uniform(4, 15 + puff * 1.6)
            g.rect(CX + a + sin(t * 6 + i) * 3, 100 + b + cos(t * 7 + i) * 2, 2, 2, AMBER)
        if L.i == 3:
            for i in range(3):
                x = 420 - (t * 60 + i * 34) % 100
                g.arrow(x + 26, 106, x, 106, AMBER, 3)
            g.tag("공기를 눌러 담는다", CX, 22, AMBER, q=q * 3)
        else:
            a = 8 + 14 * ease(L.s(4) / .8) + sin(t * 5) * 3
            for x in range(-100, 61, 32):
                g.arrow(CX + x, 100 - 24 - puff * 2, CX + x, 100 - 26 - puff * 2 - a, RED, 3)
                g.arrow(CX + x, 100 + 24 + puff * 2, CX + x, 100 + 26 + puff * 2 + a, RED, 3)


# ---------------------------------------------------------------- 4
def stress(g, t, L):
    lab(g, t=t)
    if L.i <= 1:
        if L.i == 1:
            q = L.q(1, 1.2)
            formula(g, "응력 = 힘 ÷ 면적", CX, 48, q)
            formula(g, "σ = F / A", CX, 90, L.q(1, 1) * (L.s(1) > .5) if L.s(1) < 1 else 1, AMBER, 3)
            for i in range(9):
                x = CX - 100 + i * 25
                g.arrow(x, 146, x, 146 + 24 * ease(L.s(1) - .8) + sin(t * 6 + i) * 2, RED, 3)
            g.rect(CX - 116, 176, 232, 10, STEEL)
    elif L.i == 2:
        q = L.q(2, 1.3)
        for x, w in ((140, 86), (340, 86 - 66 * ease(q))):
            hot = 1 - w / 90
            g.rect(x - w / 2, 104, w, 86, mix(TEAL, RED, hot * 1.3))
            for y in range(110, 190, 8):
                g.rect(x - w / 2, y, w, 1, mix(NAVY, RED, hot))
            g.rect(x - 34, 58 + (sin(t * 30) if hot > .6 else 0), 68, 46, GRAY, INK)
            g.text("힘 F", x, 74, INK, 11, 1, "c")
            g.text("응력", x - 14, 196, CREAM, 9, at="r")
            g.rect(x - 8, 198, 60, 7, INK); g.rect(x - 8, 198, min(60, 13 * 86 / w), 7, mix(TEAL, RED, hot * 1.3))
        g.text("같은 힘", CX, 22, AMBER, 14, 1, "c")
        g.shake = .25 * (q > .9)
    elif L.i == 3:
        dn = abs(sin(t * 2.6)) * 16
        for x, n in ((140, 0), (340, 1)):
            y = 150 - dn
            if n:
                g.poly([(x - 34, y - 26), (x - 14, y - 40), (x + 6, y - 26), (x + 44, y - 4), (x + 44, y), (x + 14, y), (x - 20, y - 18)], RED)
                g.poly([(x - 34, y - 26), (x - 22, y - 22), (x - 28, y), (x - 32, y)], "#9c2530")
            else:
                g.poly([(x - 36, y - 40), (x - 8, y - 40), (x + 2, y - 26), (x + 40, y - 14), (x + 40, y - 5), (x - 36, y - 5)], TEAL)
                g.rect(x - 38, y - 6, 80, 6, WHITE)
                for i in range(3): g.rect(x + i * 8 - 2, y - 26 + i * 3, 6, 2, WHITE)
            g.rect(x - 60, 150, 120, 30, "#e8b48c")
            if dn < 4:
                pts = [(x - 30, 8)] if n else [(x - 20, 2), (x, 2), (x + 20, 2)]
                for a, r in pts:
                    g.rect(a - r / 2, 150, r + 2, r * 1.6, mix(SKIN, INK, .35))
                if n: sparks(g, x - 30, 150, (t * 2.6 / pi % 1) * .5, 10, 3, 60)
            g.text("넓게" if not n else "좁게", x, 188, CREAM, 11, 1, "c")
    else:
        q = L.q(5, 1.8)
        g.poly([(110, 150), (250, 178), (250, 60), (110, 32)], STEEL, INK)
        for i in range(1, 5):
            g.line([(110 + i * 28, 32 + i * 5.6), (110 + i * 28, 150 + i * 5.6)], mix(STEEL, INK, .2))
            g.line([(110, 32 + i * 23.6), (250, 60 + i * 23.6)], mix(STEEL, INK, .2))
        a = 26 + 16 * ease(q) + sin(t * 7) * 3
        for i in range(3):
            for j in range(3):
                x, y = 134 + i * 46, 60 + j * 36 + i * 9
                g.arrow(x, y, x - a, y + 1, RED if L.i == 5 else AMBER, 3)
        g.text("1 m × 1 m", 180, 184, CREAM, 11, 1, "c")
        if L.i == 4:
            g.text("안팎 압력 차", 350, 58, CREAM, 11, 1, "c")
            g.text(f"{57 * L.q(4, 1.6):.0f} kPa", 350, 78, AMBER, 14, 2, "c", INK)
        else:
            g.text(f"{5.8 * ease(q):.1f}톤", 350, 74, RED, 14, 3, "c", INK)
            g.text("만큼의 힘", 350, 124, CREAM, 11, 1, "c")
            g.shake = .3 * (q > .95 and L.s(5) < 2.2)
    clue(g, L, 0, 1, "응력")


# ---------------------------------------------------------------- 5
def hoop(g, t, L):
    lab(g, "#14202b", "#1c2c3a", t)
    if L.i <= 2:
        x, y, r = 118, 108, 58 + sin(t * 3) * 3
        g.oval(x, y, r + 5, r + 5, STEEL); g.oval(x, y, r, r, "#1d3a4f")
        for a in np.arange(0, 2 * pi, pi / 6):
            n = r - 26 + (t * 26 + a * 40) % 20
            g.arrow(x + cos(a) * (n - 16), y + sin(a) * (n - 16), x + cos(a) * n, y + sin(a) * n, AMBER, 2)
        q = L.q(0, 2)
        for a in (0, pi / 2, pi, pi * 1.5):
            for s in (1, -1):
                u, v = cos(a), sin(a)
                g.arrow(x + u * (r + 14) - v * s * 4, y + v * (r + 14) + u * s * 4, x + u * (r + 14) - v * s * (6 + 24 * q), y + v * (r + 14) + u * s * (6 + 24 * q), RED, 3)
        if L.i == 0:
            g.tag("둘레 방향으로 당겨진다", 330, 90, RED, WHITE, q=(q - .5) * 4)
        if L.i >= 1:
            formula(g, "σ = p × r ÷ t", 340, 30, L.q(1, 1.4), AMBER)
            for i, s in enumerate(("p  안팎 압력 차", "r  반지름", "t  껍질 두께")):
                if L.s(1) > 1 + i * .5: g.text(s, 268, 72 + i * 16, CREAM)
        if L.i == 2:
            q = L.q(2, 1)
            for i, (s, v, c) in enumerate((("둘레", 2, RED), ("길이", 1, TEAL))):
                g.text(s, 262, 134 + i * 26, CREAM)
                g.rect(296, 134 + i * 26, 70 * v * ease(q), 14, c)
                g.text(f"×{v}", 302 + 70 * v * ease(q), 135 + i * 26, c)
    elif L.i == 3:
        g.rect(0, 150, W, 62, "#2b2b33"); g.oval(CX, 158, 170, 24, "#15151b"); g.oval(CX, 154, 160, 19, "#3d3d49")
        q, j = L.q(3, 2.2), sin(t * 22) * (L.s(3) > .8)
        y = 116 + j
        g.rrect(CX - 100, y - 22, 200, 46, 22, "#a33b2a"); g.rrect(CX - 94, y - 20, 188, 18, 9, "#c75a3f")
        if q > .5:
            w = 150 * ease((q - .5) * 2)
            g.poly([(CX - w / 2, y), (CX - w / 4, y - 7), (CX + w / 4, y - 7), (CX + w / 2, y), (CX + w / 4, y + 8), (CX - w / 4, y + 8)], "#f0b38a", "#6d2015")
        for i in range(12):
            a = (t * 1.3 + i * .37) % 1
            g.oval(CX - 110 + i * 20, 104 - a * 80, 4 + a * 7, 3 + a * 5, None, mix("#6d7788", "#14202b", a))
        for i in range(14):
            g.rect(CX - 120 + (i * 53) % 240, 148 - (t * 90 + i * 31) % 40, 2, 2, AMBER)
    elif L.i == 4:
        th = 3 - 2 * L.q(4, 2.4)
        s = 57e3 * 1.5 / (th * 1e-3) / 1e6
        g.oval(120, 110, 70, 70, mix(TEAL, RED, (s - 28) / 57)); g.oval(120, 110, 70 - th * 6, 70 - th * 6, "#14202b")
        g.text("두께", 236, 40, CREAM); g.text(f"{th:.1f} mm", 236, 54, CREAM, 14, 2, edge=INK)
        g.text("응력", 236, 98, CREAM); g.text(f"{s:.0f} MPa", 236, 112, mix(AMBER, RED, (s - 28) / 57), 14, 2, edge=INK)
        g.rect(236, 150, 200, 12, INK); g.rect(238, 152, 196 * s / 90, 8, mix(TEAL, RED, (s - 28) / 57))
        g.text("계산 예: p 57 kPa, r 1.5 m", 236, 172, GRAY, 9)
    else:
        a = sin(t * 1.7) * .16
        g.poly([(CX - 16, 190), (CX + 16, 190), (CX, 96)], GRAY, INK)
        for s, n, c in ((-1, "가벼움", SKY), (1, "튼튼함", AMBER)):
            x, y = CX + s * 130 * cos(a), 92 + s * 130 * sin(a)
            g.line([(CX, 92), (x, y)], "#a5764a", 6)
            g.line([(x, y), (x - 24, y + 36)], CREAM); g.line([(x, y), (x + 24, y + 36)], CREAM)
            g.poly([(x - 32, y + 36), (x + 32, y + 36), (x + 20, y + 48), (x - 20, y + 48)], c)
            g.tag(n, x, y + 14, c)
        g.oval(CX, 92, 6, 6, CREAM, INK)
        person(g, CX - 20, 28, t)


# ---------------------------------------------------------------- 6
@lru_cache(4)
def kirsch(cx, cy, r, h=FL // 2, w=W // 2):
    """좌우로 당긴 넓은 판의 둥근 구멍 둘레 응력(Kirsch 해), 당기는 방향 성분"""
    y, x = np.mgrid[:h, :w].astype(float)
    x, y = x - cx / 2, y - cy / 2
    R, a = np.hypot(x, y) + 1e-6, r / 2
    th, k = np.arctan2(y, x), (a / np.maximum(R, a)) ** 2
    s = 1 - k * (1.5 * cos(2 * th) + cos(4 * th)) + 1.5 * k * k * cos(4 * th)
    return np.where(R < a, -1, np.clip(s, 0, 3)), R < a


def streams(g, t, cx, cy, r, c, n=15, hot=None, speed=60):
    """구멍을 돌아 흐르는 선"""
    x = np.linspace(-cx, W - cx, 120)
    for y0 in np.linspace(-86, 86, n):
        if abs(y0) < 1: y0 = 1
        y = np.full_like(x, y0)
        for _ in range(30):                         # psi = y (1 - r^2 / R^2) 를 만족하는 y
            y = y0 / 2 + np.sign(y0) * np.sqrt(np.maximum(y0 * y0 / 4 + 0 * x, 0) + r * r * np.clip(y * y / (x * x + y * y), 0, 1))
        near = np.exp(-((np.abs(y0) - 4) / 34) ** 2)
        for i in range(119):
            q = near * np.exp(-(x[i] / r) ** 2)
            g.line([(cx + x[i], cy + y[i]), (cx + x[i + 1], cy + y[i + 1])], mix(c, hot, q * 1.3) if hot else c)
        for j in range(4):
            p = (t * speed * (1 + near * .5) + j * 130 + y0 * 3) % W
            k = min(118, int(p / W * 119))
            g.rect(cx + x[k] - 2, cy + y[k] - 1, 4, 2, WHITE)


def flow(g, t, L):
    cy = 112
    if L.i <= 1:
        g.rect(0, 0, W, H, "#7d8da1")
        for x in range(-int(t * 14) % 24 - 24, W, 24):
            g.rect(x, 48, 2, 2, "#4c596a"); g.rect(x, 176, 2, 2, "#4c596a")
        g.rect(0, 44, W, 1, "#a9b8ca"); g.rect(0, 180, W, 1, "#56657a")
        for i in range(4):
            x = 60 + i * 120
            if L.i == 1 and L.s(1) > i * .28:
                p = back((L.s(1) - i * .28) / .3)
                g.rrect(x - 34 * p, cy - 28 * p, 68 * p, 56 * p, 8, "#b9c7d8"); g.rrect(x - 27 * p, cy - 21 * p, 54 * p, 42 * p, 6, "#142a4a")
                g.line([(x - 14 * p, cy + 12 * p), (x + 8 * p, cy - 12 * p)], SKY, 2)
    elif L.i <= 3:
        g.rect(0, 0, W, H, "#1f5f8b")
        g.poly([(0, 0), (W, 0), (W, 14), (300, 20), (120, 12), (0, 20)], "#4c8a4a"); g.poly([(0, 212), (0, 204), (200, 198), (W, 206), (W, 212)], "#4c8a4a")
        r = 34 * back(L.s(3) / .4) if L.i == 3 else 1
        streams(g, t, CX, cy, max(1, r), "#7fc4e8", 15, WHITE if L.i == 3 else None, 80)
        if L.i == 3:
            g.oval(CX, cy, r, r, "#6b6f78"); g.oval(CX - 6, cy - 8, r * .6, r * .45, "#8b909a")
            g.shake = max(0, .5 - L.s(3))
            if L.s(3) > 1.2:
                g.tag("빨라진다", CX, cy - 66, AMBER); g.tag("빨라진다", CX, cy + 44, AMBER)
    elif L.i <= 5:
        v, hole = kirsch(CX, cy, 34)
        q = L.q(4, 1.6) if L.i == 4 else 1
        im = heat(np.where(hole, 0, np.clip(v / 3, 0, 1) * q))
        g.im.paste(im, (0, 0))
        streams(g, t, CX, cy, 34, "#2b4a6e", 13, AMBER, 30)
        g.oval(CX, cy, 34, 34, INK, CREAM)
        for y in range(40, 200, 32):
            g.arrow(34, y, 8, y, WHITE, 3); g.arrow(W - 34, y, W - 8, y, WHITE, 3)
        if L.i == 5 and L.s(5) > 1.6:
            a = L.s(5) - 1.6
            for s in (-1, 1):
                g.text("×3", CX, cy + s * 58 - 14, WHITE, 14, 2 if a > .12 else 3, "c", RED)
            g.shake = max(0, .8 - a * 2)
        g.tag("계산으로 그린 응력 분포", 392, 24, INK, CREAM, 9)
    else:
        lab(g, t=t)
        q = L.q(6, 3.2)
        b = 40 / (1 + 6 * ease(q))
        k = 1 + 2 * 40 / b
        g.rect(40, 34, 190, 156, "#54677f")
        g.oval(135, cy, b, 40, INK, CREAM)
        for s in (-1, 1):
            n = 5 + k
            for i in range(int(n)):
                g.arc(135, cy + s * 42, 3 + i * 2, 180 if s < 0 else 0, 360 if s < 0 else 180, mix(RED, "#54677f", i / n))
            g.arrow(135 + s * 62, cy, 135 + s * 88, cy, AMBER, 4)
        formula(g, "Kt = 1 + 2 a/b", 352, 46, L.q(6, 1), CREAM, 1)
        g.text("응력 집중 계수", 352, 74, GRAY, 11, 1, "c")
        g.text(f"×{k:.0f}", 352, 94, mix(AMBER, RED, (k - 3) / 10), 14, 4, "c", INK)
        g.shake = .35 * (q > .9 and L.s(6) < 4)
    clue(g, L, 0, 2, "응력 집중", TEAL)


# ---------------------------------------------------------------- 7
def fatigue(g, t, L):
    if L.i <= 1:
        lab(g, "#21161c", "#2d1d26", t)
        if L.i == 1:
            q = L.q(1, 1.2)
            g.rect(70, 96, 340, 20, STEEL); g.rect(70, 96, 340, 4, WHITE)
            for x in range(110, 400, 40):
                g.arrow(x, 40, x, 40 + 48 * ease(q) + sin(t * 12) * 1.5, RED, 4)
            if q >= 1: g.tag("버틴다", CX, 140, GREEN, q=(L.s(1) - 1.2) / .2)
    elif L.i == 2:
        g.rect(0, 0, W, H, INK)
        for i in range(28):
            x, y = 34 + i % 7 * 68, 30 + i // 7 * 44
            on = (int(L.s(2) * 16) - i) % 28 < 9
            g.text("반복", x, y, RED if on else "#3a1820", 14, 1, "c")
        g.text("반복", CX, 74, CREAM, 14, 4, "c", RED)
        g.shake = .3
    elif L.i == 3:
        lab(g, "#21161c", "#2d1d26", t)
        s, end = L.s(3), L.d(3) - .5
        n = 14
        c = min(n, max(0, s - .4) / (end - .4) * n)
        broke = c >= n
        a = 0 if broke else sin(c * pi * 2) * .75
        x, y = CX, 108
        hot = mix(STEEL, RED, c / n)
        off = (s - end) * 60 if broke else 0
        g.line([(x - 120 - off, y), (x - 6 - off, y)], STEEL, 7); g.line([(x - 120 - off, y - 2), (x - 6 - off, y - 2)], WHITE, 1)
        ex, ey = x + cos(a) * 118 + off, y + sin(a) * 118 + off * off * .05
        g.line([(x + 6 * cos(a) + off, y + 6 * sin(a) + off * off * .05), (ex, ey)], STEEL, 7)
        if not broke:
            g.oval(x, y, 6, 6, hot)
            for i in range(int(c / 3)): g.rect(x - 4 + i * 3, y - 5 + i, 1, 7, INK)
        else:
            sparks(g, x, y, s - end, 34, 5, 150); g.flash = max(0, .8 - (s - end) * 4); g.shake = max(0, 1 - (s - end) * 2)
            g.text("뚝!", CX, 40, RED, 14, 3, "c", INK)
        if not broke: g.text(f"{int(c) + 1}번", CX, 36, CREAM, 14, 2, "c", INK)
        g.text("횟수는 예시", 410, 194, GRAY, 9, at="c")
    else:
        g.sky((0, "#17325c"), (.6, "#4b86bd"), (1, "#bfe0f0"))
        sp = 1 if L.i < 6 else 2.6
        ph = (t * .28 * sp) % 1
        base, top = 186, 66
        prof = lambda p: ease(p / .28) if p < .28 else 1 if p < .7 else 1 - ease((p - .7) / .25) if p < .95 else 0
        g.rect(0, base + 8, W, 30, "#4c6b45"); g.rect(0, base + 8, W, 2, "#7ea06e")
        for i in range(60):
            p = i / 60
            g.rect(20 + p * 440, base - prof(p) * (base - top), 3, 1, WHITE)
        h = prof(ph)
        x = 20 + (ph) * 440
        comet(g, W - 20 - (W - 40) * ph, base - h * (base - top) - 8, .55, puff=h * 9, win=False)
        r = 20 + 13 * h
        g.rect(26, 46, 92, 84, INK, CREAM)
        g.oval(72, 88, r, r, mix(TEAL, RED, h), CREAM, 2); g.oval(72, 88, r - 5, r - 5, "#1d3a4f")
        g.text("동체 단면", 72, 134, INK, 9, at="c")
        if L.i == 5:
            g.text("들숨" if h > .5 else "날숨", CX, 28, WHITE, 14, 2, "c", INK)
        if L.i == 6:
            n = int(1290 * L.q(6, L.d(6) * .7))
            g.text(f"{n:,}", 330, 26, AMBER if n < 1290 else RED, 14, 3, "c", INK)
            g.text("번", 412, 50, CREAM, 14, 1)
            g.shake = max(0, .8 - max(0, L.s(6) - L.d(6) * .7) * 2) if n >= 1290 else 0
    clue(g, L, 0, 3, "피로", RED)


# ---------------------------------------------------------------- 8
@lru_cache(1)
def grains():
    rng = np.random.default_rng(11)
    p = rng.uniform(0, 1, (70, 2)) * (W // 2, FL // 2)
    y, x = np.mgrid[:FL // 2, :W // 2]
    d = np.stack([(x - a) ** 2 + (y - b) ** 2 for a, b in p])
    o = np.sort(d, 0)
    c = np.array([rgb(mix("#51657e", "#8fa3ba", v)) for v in rng.uniform(0, 1, 70)], np.uint8)[d.argmin(0)]
    c[(np.sqrt(o[1]) - np.sqrt(o[0])) < 1.1] = rgb("#33435a")
    return Image.fromarray(c.repeat(2, 0).repeat(2, 1))


@lru_cache(1)
def path():
    rng = np.random.default_rng(3)
    pts, x, y = [(70, 60)], 70, 60
    while x < 440:
        x += rng.uniform(4, 9); y += rng.uniform(-7, 9)
        pts.append((x, min(180, max(40, y))))
    return pts


def crack(g, t, L):
    if L.i <= 2 or (L.i == 3 and L.s(3) < 1.7):
        g.im.paste(grains(), (0, 0))
        g.oval(62, 56, 22, 22, INK, CREAM, 2)
        n = {0: 0, 1: 1 + 3 * L.q(1, 2)}.get(L.i, 4 + 24 * L.q(2, L.d(2)) if L.i == 2 else 30)
        beat = abs(sin(t * 5))
        pts = path()[:max(1, int(n))]
        if len(pts) > 1:
            g.line(pts, INK, 3 if L.i == 1 else 3 + beat * 2)
            x, y = pts[-1]
            for r in range(3, 16, 4):
                g.oval(x, y, r + beat * 4, r + beat * 4, None, mix(RED, AMBER, r / 16))
            if L.i == 1: g.oval(x - 8, y, 30, 30, None, WHITE, 2)
        if L.i >= 2:
            for y in range(40, 200, 40):
                a = 10 + 14 * beat
                g.arrow(W - 34, y, W - 34 + a, y, AMBER, 3)
                g.arrow(34, y + 20, 34 - a, y + 20, AMBER, 3)
        if L.i == 2:
            g.text(f"반복 {int(1200 * L.q(2, L.d(2))):,}번", 440, 176, WHITE, 11, 1, "r", INK)
            g.text("횟수는 예시", 440, 192, CREAM, 9, 1, "r", INK)
        if L.i == 0:
            g.light(CX + sin(t * 1.6) * 90, 105 + cos(t * 1.2) * 26, 86, .08)
        else:
            g.tag(f"{L.i}단계  " + ("", "균열 발생", "균열 성장", "최종 파단")[L.i], CX, 14, (0, TEAL, AMBER, RED)[L.i], INK if L.i < 3 else WHITE)
        if L.i == 3: g.shake = .4 * L.s(3) / 1.7
    elif L.i == 3:
        a = L.s(3) - 1.7
        o = min(80, 200 * a)
        g.rect(0, 0, W, H, INK)
        im, pts = grains(), path()
        for s in (-1, 1):
            m = Image.new("1", (W, FL))
            ImageDraw.Draw(m).polygon([(0, 60), *pts, (W, pts[-1][1])] + ([(W, 0), (0, 0)] if s < 0 else [(W, FL), (0, FL)]), 1)
            g.im.paste(im, (0, int(s * o / 2)), m)
        g.rect(0, FL, W, 60, INK)
        sparks(g, CX, 105, a, 60, 8, 230, life=1.4)
        g.flash = max(0, 1 - a * 3); g.shake = max(0, 1.2 - a); g.glitch = max(0, .5 - a)
        g.tag("3단계  최종 파단", CX, 14, RED, WHITE)
    else:
        lab(g, "#10131c", "#191e2b", t)
        g.rrect(70, 26, 340, 166, 10, "#7a8798")
        n = 11 if L.i == 5 else int(1 + 10 * L.q(4, 2))
        for i in range(n, 0, -1):
            r = i * 17
            m = Image.new("1", (W, H)); d = ImageDraw.Draw(m)
            d.ellipse((92 - r, 170 - r, 92 + r, 170 + r), 1)
            box = Image.new("1", (W, H)); ImageDraw.Draw(box).rounded_rectangle((72, 28, 408, 190), 9, 1)
            m = Image.fromarray(np.asarray(m) & np.asarray(box))
            g.im.paste(rgb(mix("#c9d4e2", "#5f6d80", i % 2 * .6)), (0, 0), m)
        rng = np.random.default_rng(6)
        for _ in range(170):
            a, b = rng.uniform(300, 406), rng.uniform(30, 188)
            if np.hypot(a - 92, b - 170) > 196: g.rect(a, b, 3, 3, rng.choice(["#94a1b3", "#566375", "#aab6c6"]))
        if L.i == 4:
            g.tag("균열이 머문 자국", 210, 14, AMBER, q=(L.s(4) - 1) / .2); g.tag("단번에 끊어진 곳", 370, 194, RED, WHITE, 9, q=(L.s(4) - 1.6) / .2)
        else:
            q = L.q(5, 2.6)
            x, y = 330 - 236 * ease(q), 90 + 78 * ease(q)
            g.dash(330, 90, x, y, RED, shift=t * 20)
            glasslens(g, x, y, 24)
            if q >= 1:
                g.oval(92, 170, (t * 40) % 40, (t * 40) % 40, None, RED, 2); g.tag("출발점", 150, 160, RED, WHITE)


# ---------------------------------------------------------------- 9
def curve(g, t, L):
    if L.i == 0:
        g.sky((0, "#c98f5a"), (.5, "#e8c48b"), (1, "#f3e3bd"))
        for i in range(5): g.poly([(i * 120 - 40, 160), (i * 120 + 40, 96), (i * 120 + 120, 160)], "#b07c50")
        g.rect(0, 160, W, 60, "#7a5a3c")
        for x in range(-int(t * 90) % 24 - 24, W, 24): g.rect(x, 182, 14, 5, "#4d3724")
        g.rect(0, 178, W, 3, STEEL)
        x, j = 250 - ease(t / 1.6) * 60 + 20, int(t * 12) % 2
        g.rect(x - 70, 112 + j, 100, 34, INK); g.rect(x + 30, 92 + j, 44, 54, "#5a1e1e"); g.rect(x + 38, 100 + j, 24, 18, AMBER); g.rect(x - 58, 88 + j, 14, 26, INK); g.rect(x + 24, 86 + j, 56, 7, INK)
        g.poly([(x - 70, 146), (x - 70, 170), (x - 92, 172)], RED)
        for i, r in ((-52, 15), (-16, 15), (22, 15), (58, 15)):
            g.oval(x + i, 163, r, r, "#8a2a2a", INK, 3)
            a = -t * 9
            for k in range(4): g.line([(x + i, 163), (x + i + cos(a + k * pi / 2) * r, 163 + sin(a + k * pi / 2) * r)], CREAM)
        for i in range(8):
            a = (t * .8 + i / 8) % 1
            g.oval(x - 50 + a * 160, 80 - a * 60, 6 + a * 16, 5 + a * 11, mix(WHITE, "#e8c48b", a))
        g.tag("아우구스트 뵐러", CX, 20, INK, CREAM, q=(t - .6) / .25)
        if L.s(0) > 3:
            q = back((L.s(0) - 3) / .3)
            g.rect(372 - 60 * q, 60, 120 * q, 64, CREAM, INK)
            if q > .9:
                g.rect(326, 88, 42, 9, GRAY); g.rect(378, 91, 40, 9, GRAY); g.oval(326, 92, 7, 18, INK); g.oval(418, 95, 7, 18, INK)
                g.text("부러진 차축", 372, 108, RED, 9, at="c")
        return
    lab(g, t=t)
    X = lambda n: 78 + (n - 2) / 6 * 340            # n = log10(횟수), 2~8
    Y = lambda s: 178 - s * 136                       # s = 0~1
    st = lambda n: max(.46, 1.02 - .115 * (n - 2)) if n < 6.9 else .46
    al = lambda n: .8 - .088 * (n - 2) - .0 * n
    q = L.q(1, 1.4)
    g.rect(78, 178, 344 * q, 2, CREAM); g.rect(77, 178 - 146 * q, 2, 146 * q, CREAM)
    g.text("응력 S", 40, 30, AMBER, 11, 1, "c"); g.text("반복 횟수 N", 380, 194, AMBER, 11, 1, "c")
    if q >= 1:
        for n, s in ((2, "백"), (4, "만"), (6, "백만"), (8, "1억")): g.text(s, X(n), 182, GRAY, 9, at="c")
    if L.i >= 2:
        q2 = L.q(2, 2.6)
        ns = np.linspace(2, 2 + 6 * q2, 70)
        if L.i >= 3 or q2 < 1 or True: g.line([(X(n), Y(st(n))) for n in ns], SKY, 3)
        for i, n in enumerate(np.linspace(2.3, 7.7, 14)):
            if n < ns[-1]:
                y = Y(st(n)) + (i * 7 % 9 - 4)
                g.rect(X(n) - 2, y - 2, 5, 5, WHITE)
        if L.i == 2:
            n = ns[-1]
            g.oval(X(n), Y(st(n)), 5 + int(t * 8) % 3, 5 + int(t * 8) % 3, None, WHITE)
            g.tag("금방 끊어짐", 170, 28, RED, WHITE, q=L.s(2) / .3); g.tag("수백만 번", 350, 82, TEAL, q=(L.s(2) - 1.8) / .3)
    if L.i >= 3:
        g.dash(X(6), Y(.46), X(8), Y(.46), AMBER, shift=t * 14)
        g.text("강철", X(7.6), Y(.46) - 18, SKY, 11, 1, "c", INK)
        if L.i == 3 and L.s(3) > 1.8:
            g.tag("피로 한도", 200, Y(.46) + 12, AMBER, q=(L.s(3) - 1.8) / .2)
            for x in range(82, 420, 12): g.rect(x, Y(.46) + 2 + (x + int(t * 10)) % 8, 1, 3, AMBER)
    if L.i >= 4:
        q4 = L.q(4, 2.2)
        ns = np.linspace(2, 2 + 6 * q4, 60)
        g.line([(X(n), Y(al(n))) for n in ns], ORANGE, 3)
        if q4 >= 1: g.text("알루미늄 합금", X(7.3), Y(al(7.3)) + 8, ORANGE, 11, 1, "c", INK)
    if L.i == 5:
        a = back(L.s(5) / .5)
        y = -120 + 152 * a
        g.poly([(CX - 62, y), (CX + 62, y)] + [(CX + 62 - i * 124 / 12, y + 132 + (i % 2) * 6) for i in range(13)], CREAM, INK)
        g.text("청구서", CX, y + 10, INK, 14, 1, "c")
        for i, s in enumerate(("작은 힘   × 1", "작은 힘   × 1,000", "작은 힘   × 1,000,000")):
            if L.s(5) > .7 + i * .4: g.text(s, CX - 52, y + 36 + i * 16, "#555555", 9)
        if L.s(5) > 2.1: g.text("합계: 파손", CX, y + 98, RED, 14, 1, "c")
    if L.i in (3, 4, 5): g.text("모양을 보여 주는 그림", 416, 26, GRAY, 9, at="r")


# ---------------------------------------------------------------- 10
def bubbles(g, t, x0, x1, y0, y1, n=26):
    for i in range(n):
        y = y1 - (t * (18 + i % 5 * 7) + i * 37) % (y1 - y0)
        g.oval(x0 + (i * 71) % (x1 - x0) + sin(t * 3 + i) * 3, y, 1 + i % 3, 1 + i % 3, None, "#a9dcf0")


def tank(g, t, L):
    if L.i in (3, 4):
        lab(g, t=t)
        s = L.s(4) - 1.7
        for x, n in ((130, 0), (350, 1)):
            g.text("공기" if not n else "물", x, 20, AMBER if not n else SKY, 14, 1, "c")
            r = 42 + sin(t * 5) * 2
            if s < 0:
                g.oval(x, 104, r, r, "#6a5a3a" if not n else "#2f7fb0", CREAM, 3)
                rng = np.random.default_rng(1)
                for i in range(30):
                    a, d = rng.uniform(0, 6.28) + t, rng.uniform(0, 34)
                    g.rect(x + cos(a) * d, 104 + sin(a) * d, 2, 2, AMBER if not n else "#a9dcf0")
            elif not n:
                sparks(g, x, 104, s, 80, 4, 210, life=1.6, grav=30); g.oval(x, 104, s * 170, s * 170, None, mix(AMBER, INK, s)) if s < .9 else None
                g.flash, g.shake = max(0, .8 - s * 3), max(0, 1 - s)
                g.flash_color = AMBER
                g.text("펑!", x, 84, AMBER, 14, 3, "c", RED)
            else:
                g.oval(x, 104, 42, 42, "#2f7fb0", CREAM, 3); g.line([(x + 30, 126), (x + 40, 138)], INK, 3)
                for i in range(10): g.rect(x + 38 + (t * 20 + i * 3) % 16, 138 + (t * 60 + i * 9) % 54, 2, 4, SKY)
        if L.i == 4:
            g.tag("많이 눌린다", 130, 164, AMBER, q=L.s(4) / .3); g.tag("거의 안 눌린다", 350, 164, SKY, q=(L.s(4) - .4) / .3)
        else:
            g.text("?", CX, 70, WHITE, 14, 4, "c", INK)
        return
    g.rect(0, 0, W, H, "#1a2230")
    for x in range(0, W, 48): g.rect(x, 0, 2, 40, "#28344a")
    q = L.q(1, 2)
    dn = ease(q) if L.i >= 1 else 0
    lv = 66
    y = 126 - 92 * (1 - dn)
    sw = sin(t * 2.4) if L.i >= 2 else 0
    g.rect(36, 52, 408, 146, "#5b6a7e"); g.rect(44, 52, 392, 138, "#0e2a44")
    g.rect(44, lv, 392, 124, "#1f6a96")
    for x in range(44, 436, 8): g.rect(x, lv + int(sin(t * 3 + x * .1) * 1.5), 8, 2, "#8fd0ee")
    if dn < 1:
        for x in (CX - 60, CX + 40): g.line([(x, 0), (x, y - 14)], AMBER, 1)
    g.poly([(CX - 122, y), (CX - 104, y - 18 - sw * 2), (CX + 100, y - 18 - sw * 2), (CX + 132, y), (CX + 100, y + 18 + sw * 2), (CX - 104, y + 18 + sw * 2)], STEEL)
    g.rect(CX - 100, y - 15, 196, 4, WHITE)
    for i in range(9): g.rrect(CX - 86 + i * 20, y - 7, 10, 10, 2, "#142a4a")
    g.rrect(CX - 118 + 18, y - 9, 11, 16, 2, "#142a4a", AMBER)
    if dn > .4: bubbles(g, t, 60, 420, lv + 4, 186)
    if L.i >= 2:
        gauge(g, 410, 38, 19, .5 + .45 * sw)
        for x in (CX - 60, CX, CX + 60):
            n = sw * 12
            g.arrow(x, y - 24 - (0 if n > 0 else 14), x, y - 24 - (14 if n > 0 else 0), RED if n > 0 else SKY, 3)
    if L.i == 2: g.tag("비행 흉내 내기", 90, 18, TEAL, q=L.s(2) / .3)
    if L.i >= 5:
        a, b = int(1221 * L.q(5, 1.3)), int(1836 * L.q(5, 3.4) - 0) if L.s(5) > 1.6 else 0
        g.rect(30, 6, 330, 40, INK, CREAM)
        if L.i == 5:
            g.text(f"비행 {a:,}  +  실험 {b:,}", 195, 18, CREAM, 14, 1, "c")
        else:
            s = L.s(6)
            g.text("3,057번째", 195, 11, RED if int(t * 6) % 2 or s > 2 else AMBER, 14, 2, "c")
            z = s - 1.7
            if z > 0:
                x0 = CX - 88
                n = min(12, int(z * 26) + 1)
                pts = [(x0 + i * 7, y - 9 - (i % 2) * 5 + i * .4) for i in range(n)]
                g.line(pts, INK, 4); g.line(pts, RED, 2)
                sparks(g, x0 + 30, y - 10, z, 40, 9, 120, (WHITE, "#a9dcf0", SKY), 1.5, -30)
                g.shake, g.flash = max(0, 1.2 - z), max(0, .9 - z * 3)
                if z > .7: g.tag("비상 탈출구 창 모서리 근처", 200, 166, AMBER, q=(z - .7) / .2)


# ---------------------------------------------------------------- 11
def truth(g, t, L):
    if L.i == 0:
        g.sky((0, "#0b1a30"), (.4, "#17486b"), (1, "#0d2b45"))
        g.poly([(0, 212), (0, 184), (120, 176), (260, 188), (400, 178), (W, 186), (W, 212)], "#8c7a58")
        bubbles(g, t, 0, W, 6, 200, 40)
        q = ease(L.q(0, 3))
        y = 160 - 96 * q
        g.line([(CX, 0), (CX, y - 16)], AMBER, 1)
        g.poly([(CX - 70, y - 4), (CX - 54, y - 16), (CX - 20, y - 12), (CX + 10, y - 18), (CX + 60, y - 14), (CX + 74, y + 6), (CX + 50, y + 18), (CX + 6, y + 12), (CX - 30, y + 20), (CX - 58, y + 12)], STEEL, INK)
        for i in range(3): g.rrect(CX - 40 + i * 32, y - 6, 16, 13, 3, "#0d2b45", INK)
        g.light(CX, y, 110, .45)
    elif L.i <= 2:
        lab(g, "#182026", "#212d35", t)
        r = 0 if L.i == 1 else 18 * ease(L.s(2) / 1.2)
        g.rect(100, 30, 280, 160, STEEL)
        g.rrect(CX - 62, 46, 124, 122, r + 4, "#94a3b5"); g.rrect(CX - 50, 58, 100, 98, r, "#142a4a", INK)
        g.line([(CX - 30, 134), (CX + 16, 82)], SKY, 3)
        if L.i == 1:
            if L.s(1) > 1.5:
                a = L.s(1) - 1.5
                g.line([(CX - 80, 40), (CX + 80, 176)], RED, 7); g.line([(CX - 80, 176), (CX + 80, 40)], RED, 7); g.shake = max(0, .8 - a * 2.4)
                g.tag("흔한 오해", CX, 14, RED, WHITE, q=a / .2)
        else:
            for sx in (-1, 1):
                for sy in (-1, 1): g.oval(CX + sx * 42, 107 + sy * 41, 13 + int(t * 5) % 3, 13 + int(t * 5) % 3, None, AMBER, 2)
            g.tag("모서리는 둥글었다", CX, 14, GREEN, q=L.s(2) / .3)
    elif L.i <= 4:
        z = ease(L.s(3) / 3.2 - .25) if L.i == 3 else 1
        if z < .5:
            g.sky((0, "#17325c"), (1, "#4b86bd"))
            k = 1 + z * 3
            g.rrect(CX - 200 * k, 106 - 42 * k, 400 * k, 84 * k, 30, STEEL, INK)
            for i in range(-6, 7): g.rect(CX + i * 34 * k, 106 - 42 * k, 1, 84 * k, GRAY)
            g.poly([(CX + 20 * k, 106 - 42 * k), (CX + 90 * k, 106 - 42 * k), (CX + 140 * k, -40), (CX + 80 * k, -40)], GRAY); g.poly([(CX + 20 * k, 106 + 42 * k), (CX + 90 * k, 106 + 42 * k), (CX + 140 * k, 260), (CX + 80 * k, 260)], GRAY)
            for x in (-60, -22): g.rrect(CX + x * k, 106 - 13 * k, 26 * k, 26 * k, 4 * k, "#142a4a", AMBER if int(t * 6) % 2 else INK)
            g.tag("위에서 본 동체", 70, 14, INK, CREAM, 9); g.tag("안테나 창", CX - 22, 106 + 22 * k, AMBER)
        else:
            g.rect(0, 0, W, H, "#9aa9bb")
            for y in range(0, FL, 6): g.rect(0, y, W, 1, "#8f9eb1")
            g.rrect(-120, -90, 330, 190, 34, "#7e8da0"); g.rrect(-120, -90, 290, 160, 26, "#10233d", INK)
            for x, y in ((60, 86), (110, 86), (190, 20)): g.oval(x, y, 7, 7, "#5a6879", INK); 
            hx, hy = 184, 84
            q = L.q(4, 2)
            if L.i == 4:
                for r in range(120, 10, -8):
                    a = r + (t * 20) % 8
                    g.arc(158, 58, a, -10, 100, mix(RED, "#9aa9bb", a / 128), 3)
                if L.s(4) > 1.8:
                    for r in range(44, 10, -6): g.oval(hx, hy, r + (t * 14) % 6, r + (t * 14) % 6, None, mix(WHITE, RED, r / 50), 2)
                    g.shake = max(0, .8 - (L.s(4) - 1.8) * 2)
            g.oval(hx, hy, 11, 11, "#3b4757", INK, 2); g.oval(hx, hy, 6, 6, INK)
            n = min(9, int(max(0, L.s(4) - 2.4) * 6)) if L.i == 4 else 0
            if n > 1: g.line([(hx + 8 + i * 9, hy + 6 + (i % 2) * 5 + i * 3) for i in range(n)], INK, 2)
            g.tag("볼트 구멍", hx + 74, hy - 30, AMBER)
            if L.i == 4:
                g.tag("모서리의 집중", 350, 120, RED, WHITE, q=L.s(4) / .25); g.text("×", 350, 142, INK, 14, 1, "c"); g.tag("구멍의 집중", 350, 162, RED, WHITE, q=(L.s(4) - 1.8) / .25)
    else:
        lab(g, "#1b1622", "#241d2e", t)
        g.rect(CX - 92, 16, 184, 188, INK); g.rect(CX - 96, 12, 184, 188, CREAM)
        g.text("사고 조사 보고서", CX - 4, 26, INK, 14, 1, "c"); g.rect(CX - 76, 46, 144, 1, INK)
        for i in range(8): g.rect(CX - 76, 58 + i * 11, 144 - i * 29 % 50, 3, "#b7ad95")
        a = L.s(5) - 1.2
        if a > 0:
            g.text("출발점:", CX - 74, 152, INK, 11); g.text("단정할 수 없음"[:int(a * 9)], CX - 30, 152, RED, 11)
            g.rect(CX - 32, 168, min(100, a * 70), 2, RED)
        person(g, 34, FL - 80, t, k=2)


# ---------------------------------------------------------------- 12
def trick(g, t, L):
    lab(g, "#1a1d10", "#262b18", t)
    panel = lambda x, y, c=STEEL: (g.rect(x - 60, y - 44, 120, 88, c, INK), g.rrect(x - 26, y - 22, 52, 44, 9, "#10233d", INK))
    if L.i <= 1:
        sw = sin(t * (4 if L.i == 0 else 22))
        panel(140, 108)
        for s in (-1, 1): g.arrow(140 + s * 66, 108, 140 + s * (76 + 12 * abs(sw)), 108, AMBER, 5)
        gauge(g, 140, 28, 18, .5 + .3 * sw)
        n = int(18000 * L.q(1, 2.6)) if L.i else 0
        if L.i: g.text(f"{n:,}", 340, 74, GREEN if n >= 18000 else AMBER, 14, 3, "c", INK); g.text("번 견딤", 340, 126, CREAM, 14, 1, "c")
        if L.i == 0: g.text("?", 340, 66, RED, 14, 5, "c", INK)
        if n >= 18000: g.tag("합격?", 340, 156, GREEN)
    elif L.i == 2:
        g.rect(0, 0, W, H, INK)
        for i, (s, c) in enumerate((("큰 압력", RED), ("반복 시험", TEAL))):
            q = back((L.s(2) - .3 - i * .5) / .35)
            x = 140 + i * 200
            g.rrect(x - 62 * q, 106 - 36 * q, 124 * q, 72 * q, 6, c, CREAM, 2)
            if q > .9: g.text(str(i + 1), x, 78, INK, 14, 2, "c"); g.text(s, x, 116, INK, 14, 1, "c")
        if L.s(2) > 1.0: g.arrow(208, 106, 270, 106, AMBER, 6)
    elif L.i == 3:
        q = L.q(3, 2.4)
        v = 2 * ease(q)
        gauge(g, 350, 92, 54, v / 2.2)
        g.text(f"{v:.1f} P", 350, 160, mix(TEAL, RED, v - 1), 14, 2, "c", INK)
        g.text("P: 평소 압력 차", 350, 192, GRAY, 9, at="c")
        panel(140, 108, mix(STEEL, RED, (v - 1) * .5))
        for s in (-1, 1): g.arrow(140 + s * 62, 108, 140 + s * (66 + 20 * v), 108, RED, 4 + int(v * 2))
        g.shake = max(0, v - 1.2) * .6
    elif L.i == 4:
        g.rect(0, 0, W, H, "#7e8da0")
        g.rrect(-100, -120, 340, 220, 44, "#10233d", INK)
        q = L.q(4, 1.6)
        for i in range(int(16 * q)):
            a = -10 + i * 7
            r = 60 + (i % 3) * 8
            x, y = 196 + cos(np.radians(a)) * r, 56 + sin(np.radians(a)) * r
            g.rect(x - 4, y - 4, 9, 9, TEAL, INK)
        if q >= 1:
            s = back((L.s(4) - 1.6) / .35)
            g.poly([(360 - 34 * s, 70), (360, 60), (360 + 34 * s, 70), (360 + 28 * s, 120), (360, 142), (360 - 28 * s, 120)], TEAL, CREAM)
            g.text("강해짐", 360, 92, INK, 11, 1, "c")
    elif L.i == 5:
        for i, (s, v, c) in enumerate((("먼저 큰 압력을 받은 시험체", 18000, GREEN), ("수조 실험 (실제 비행 포함)", 3057, AMBER), ("첫 번째 사고기", 1290, RED))):
            q = ease((L.s(5) - i * .5) / .9)
            y = 36 + i * 54
            g.text(s, 60, y, CREAM); g.rect(60, y + 16, 300 * v / 18000 * q, 20, c)
            g.text(f"{int(v * q):,}", 68 + 300 * v / 18000 * q, y + 18, c, 14, 1)
    else:
        q = L.s(6)
        g.text("시험", 130, 80, TEAL, 14, 3, "c", INK); g.text("현실", 350, 80, AMBER, 14, 3, "c", INK)
        c = GREEN if q > 1.2 else RED
        g.rect(CX - 20, 92, 40, 7, c); g.rect(CX - 20, 108, 40, 7, c)
        if q < 1.2: g.line([(CX - 14, 122), (CX + 14, 84)], RED, 5)
        elif q < 1.4: g.flash = .4


# ---------------------------------------------------------------- 13
def legacy(g, t, L):
    if L.i <= 1:
        g.sky((0, "#2f6ea8"), (.6, "#7db4dd"), (1, "#e4f3fa"))
        clouds(g, t, 50, "#d5e9f5", 24, 8); clouds(g, t, 170, WHITE, 40, 9, 5)
        if L.i == 0:
            comet(g, 560 - t * 120, 106, 1.5, WHITE)
        else:
            q = ease(L.q(1, 1.6))
            g.rect(54, 34, 150, 150, STEEL, INK); g.rrect(129 - 44 + 8 * q, 109 - 50, 88 - 16 * q, 100, 8 + 28 * q, "#8c9bae"); g.rrect(129 - 34 + 6 * q, 109 - 40, 68 - 12 * q, 80, 4 + 24 * q, "#142a4a", INK)
            w = 10 + 18 * ease(L.q(1, 3) * 2 - 1)
            g.rect(300, 40, w, 130, STEEL, INK); g.rect(302, 42, 3, 126, WHITE)
            g.dash(290, 30, 300 + w, 30, CREAM); g.tag("둥글게", 129, 188, GREEN); g.tag("두껍게", 314, 188, GREEN, q=(L.s(1) - 1.4) / .3)
    elif L.i == 2:
        g.rect(0, 0, W, H, "#8c9bae")
        for x in range(40, W, 100):
            g.rect(x, 0, 16, FL, "#b7c4d4"); g.rect(x, 0, 1, FL, INK); g.rect(x + 16, 0, 1, FL, INK)
            for y in range(8, FL, 14): g.rect(x + 3, y, 3, 3, "#5a6879"); g.rect(x + 10, y, 3, 3, "#5a6879")
        q = L.q(2, 2.2)
        n = int(2 + 11 * q)
        pts = [(168 + i * 6, 100 + (i % 2) * 5) for i in range(n)]
        g.line(pts, INK, 3)
        if q >= 1:
            g.rect(240, 0, 16, FL, "#d8f0dc"); g.oval(248, 102, 14 + (t * 24) % 20, 14 + (t * 24) % 20, None, GREEN, 2); g.tag("멈춤", 290, 60, GREEN)
        if L.s(2) > 2.8:
            a = ease((L.s(2) - 2.8) / 1)
            glasslens(g, 420 - 214 * a, 60 + 42 * a, 30, AMBER)
            if a >= 1: g.tag("정기 검사", 200, 160, AMBER)
    elif L.i == 3:
        lab(g, "#231c14", "#30271b", t)
        g.rect(0, 176, W, 36, "#5a4330")
        person(g, CX - 40, 96, t, k=2, coat="#e8e4d8", hair="#6b5a45", look=1 if int(t) % 2 else 0)
        g.rect(0, 176, W, 36, "#5a4330"); g.rect(0, 176, W, 2, "#8a6a4c")
        g.rect(60, 150, 70, 26, GRAY, INK); g.oval(80, 160, 8, 8, INK, CREAM); g.oval(110, 160, 8, 8, INK, CREAM)
        g.tag("데이비드 워런", CX, 22, AMBER, q=(L.s(3) - 1.6) / .3)
        if L.s(3) > 2.6: g.oval(330, 70, 13, 13, AMBER); g.rect(325, 83, 11, 6, GRAY); [g.line([(330 + cos(a) * 18, 70 + sin(a) * 18), (330 + cos(a) * 25, 70 + sin(a) * 25)], AMBER, 2) for a in np.arange(0, 6.2, .78)]
    else:
        lab(g, "#101a26", "#182636", t)
        q = back(L.s(4) / .4)
        g.poly([(CX - 80 * q, 70), (CX + 60 * q, 70), (CX + 84 * q, 54), (CX - 56 * q, 54)], mix(ORANGE, WHITE, .3)); g.rect(CX - 80 * q, 70, 140 * q, 76, ORANGE, INK); g.poly([(CX + 60 * q, 70), (CX + 84 * q, 54), (CX + 84 * q, 130), (CX + 60 * q, 146)], mix(ORANGE, INK, .3))
        if q > .9: g.text("비행 기록 장치", CX - 10, 82, WHITE, 11, 1, "c"); g.rect(CX - 70, 102, 120, 30, INK)
        for i in range(56): h = abs(sin(i * .7 + t * 9) * sin(i * .23 + t * 3)) * 13; g.rect(CX - 67 + i * 2, 117 - h, 1, h * 2 + 1, GREEN)
        if L.s(4) > 2.6: g.tag("이름은 블랙박스, 색은 주황색", CX, 170, AMBER, q=(L.s(4) - 2.6) / .3)


# ---------------------------------------------------------------- 14
def close(g, t, L):
    if L.i <= 3:
        lab(g, "#101626", "#182138", t)
        g.text("사건 정리", CX, 14, AMBER, 14, 1, "c")
        for i, (n, s, f, c) in enumerate((("응력", "힘 ÷ 면적", "σ = F / A", AMBER), ("응력 집중", "구멍과 모서리", "1 + 2 a/b", TEAL), ("피로", "작은 힘 × 반복", "S-N 곡선", RED))):
            q = back(L.s(i + 1) / .4)
            if q <= 0: continue
            x, y = 92 + i * 148, 44 + (1 - q) * 160
            on = L.i == i + 1
            g.rect(x - 60, y + 4, 128, 148, INK); g.rect(x - 64, y, 128, 148, NAVY, c)
            if on: g.rect(x - 66, y - 2, 132, 152, None, WHITE)
            g.tag(n, x, y + 10, c, INK if i < 2 else WHITE)
            cy = y + 68
            if i == 0:
                g.rect(x - 24, cy + 12, 48, 7, STEEL); [g.arrow(x + a, cy - 18, x + a, cy + 8 + sin(t * 6) * 2, c, 3) for a in (-16, 0, 16)]
            elif i == 1:
                g.oval(x, cy, 12, 12, INK, CREAM); [g.arc(x, cy + s * 14, 5 + k * 5 + int(t * 6) % 4, 200 if s < 0 else 20, 340 if s < 0 else 160, c, 2) for s in (-1, 1) for k in range(3)]
            else:
                g.line([(x - 40 + k * 4, cy + sin(k * .9 + t * 6) * 14) for k in range(21)], c, 2)
            g.text(s, x, y + 104, CREAM, 11, 1, "c"); g.text(f, x, y + 124, c, 11, 1, "c")
    else:
        u = L.q(4, 6)
        g.sky((0, mix("#17264f", "#3e6fb0", u)), (.45, mix("#7a4f7d", "#f0a868", u)), (.8, "#ffd9a0"))
        g.oval(CX, 190 - 50 * u, 34, 34, "#fff1c4")
        clouds(g, t, 70, "#f6c9a0", 10, 12); clouds(g, t, 140, "#ffe8c9", 18, 13, 5)
        g.rect(0, 186, W, 40, "#2b2540")
        for i in range(22): g.rect(i * 23, 186 - (i * 37 % 15), 18, 16, "#2b2540")
        comet(g, 540 - t * 0 - (L.s(4)) * 52, 60 - L.s(4) * 2, .8, WHITE)
        if L.i == 5:
            g.tag("사건 파일 001  종결", CX, 100, RED, WHITE, 14, 1, L.s(5) / .3)


SCENES = {"open": open_, "title": title, "sky": sky, "stress": stress, "hoop": hoop, "flow": flow, "fatigue": fatigue, "crack": crack, "curve": curve, "tank": tank, "truth": truth, "trick": trick, "legacy": legacy, "close": close}
MOOD = {"open": "dread", "title": "title", "sky": "mystery", "stress": "pulse", "hoop": "pulse", "flow": "mystery", "fatigue": "pulse", "crack": "dread", "curve": "mystery", "tank": "tense", "truth": "mystery", "trick": "tense", "legacy": "hope", "close": "hope"}
EVENTS = [("open", 1, lambda d: d * .72, "boom"), ("open", 1, lambda d: d * .72, "static"), ("open", 3, 0, "snap"), ("open", 3, 1.3, "snap"), ("open", 5, .9, "boom"), ("stress", 0, 0, "boom"), ("flow", 0, 0, "boom"), ("fatigue", 0, 0, "boom"),
          ("flow", 3, 0, "snap"), ("flow", 5, 1.6, "ding"), ("fatigue", 3, -.5, "snap"), ("crack", 1, 0, "ding"), ("crack", 2, .3, "creak"), ("crack", 2, 2, "creak"), ("crack", 3, 1.7, "boom"), ("crack", 3, 1.7, "snap"),
          ("tank", 4, 1.7, "boom"), ("tank", 6, 1.7, "snap"), ("tank", 6, 1.7, "boom"), ("truth", 1, 1.5, "snap"), ("truth", 4, 1.8, "ding"), ("trick", 3, .6, "creak"), ("trick", 6, 1.2, "ding"),
          ("legacy", 2, 2.2, "ding"), ("close", 1, 0, "ding"), ("close", 2, 0, "ding"), ("close", 3, 0, "ding"), ("close", 5, 0, "boom")]


def thumb(g):
    """썸네일. 왼쪽 위 320x180 만 쓴다."""
    g.sky((0, "#0c1733"), (.45, "#2c5a94"), (.68, "#8fa9c4"))
    clouds(g, 0, 150, "#cfe0ee", 0, 6, 9)
    comet(g, 214, 128, 1.25, WHITE)
    g.line([(196, 108), (202, 118), (197, 126), (206, 134), (200, 144)], INK, 5); g.line([(196, 108), (202, 118), (197, 126), (206, 134), (200, 144)], RED, 2)
    sparks(g, 200, 122, .3, 40, 5, 150)
    g.text("비행기를", 10, 8, WHITE, 14, 3, edge=INK); g.text("찢은 범인", 10, 54, AMBER, 14, 3, edge=INK)
