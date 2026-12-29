"""반도체 1부의 장면 (다큐멘터리). 색 약속: 전자 하늘색, 정공 주황, 실리콘 청록, 게르마늄 보라, 엔형 파랑, 피형 붉은색.
글자는 고화질(g.hd)로, 그림은 도트로. 원자와 전하의 크기, 개수, 움직임은 개략 그림이다."""
from ..doc import PW
from ..px import *

DOC = True
CX = W // 2
sin, cos, pi = np.sin, np.cos, np.pi
E, HO, SI, GE, NT, PT = "#7fd1ff", ORANGE, TEAL, "#a78bdb", "#2c5fa8", "#a83a4a"
BG, LN = "#0c1322", "#121c30"


def tx(g, s, x, y, size=40, c=WHITE, at="c", a=1.0, kind="body"):
    """도트 좌표에 고화질 글자"""
    g.hd(s, x * 4, y * 4, size, c, kind, at, a)


def bg(g, t=0, c=BG, ln=LN):
    g.rect(0, 0, W, H, c)
    for x in range(-int(t * 3) % 24 - 24, W, 24): g.rect(x, 0, 1, H, ln)
    for y in range(0, H, 24): g.rect(0, y, W, 1, ln)


def note(g, s="크기와 개수는 개략 그림"):
    g.hd(s, 44, 872, 24, "#9aa6bb")


def chap(g, L, i, n, s):
    """단서 제목: 가운데 크게 나왔다가 왼쪽 위에 남는다"""
    a = L.t - L.at[i]
    e = L.at[i + 1] - L.t if i + 1 < len(L.at) else 9
    if L.i == i:
        k = min(1, e / .4)
        g.hd(f"단서 {n}", PW / 2, 350, 40, AMBER, "body", "c", min(ease(a / .4), k))
        g.hd(s, PW / 2, 420, 116, WHITE, "serif", "c", min(ease((a - .15) / .6), k))
        w = 420 * ease(a / .8); g.bar(PW / 2 - w / 2, 600, w, 4, AMBER, k)
    elif L.i > i:
        g.bar(44, 118, 5, 40, AMBER); g.hd(f"단서 {n}  {s}", 64, 114, 32, "#dfe6f2", "body")


def ball(g, x, y, r, c, s="", tc=INK):
    g.oval(x, y, r, r, c, INK)
    if r > 3: g.oval(x - r * .35, y - r * .38, r * .28, r * .24, mix(c, WHITE, .6))
    if s: tx(g, s, x, y - r * .62, int(r * 4 * .95), tc, "c", 1, "sub")


def el(g, x, y, r=3):
    """전자"""
    g.oval(x, y, r, r, E, INK if r > 2 else None)
    if r > 2: g.rect(x - 1, y, 3, 1, INK)


def ho(g, x, y, r=4):
    """정공: 빈자리"""
    g.oval(x, y, r, r, INK, HO, 1); g.rect(x - 1, y, 3, 1, HO); g.rect(x, y - 1, 1, 3, HO)


def lamp(g, x, y, on):
    if on > 0:
        for k, c in ((26, .12), (20, .22), (15, .4)): g.oval(x, y, k, k, mix(BG, AMBER, c * on))
    g.oval(x, y, 10, 10, mix("#39435a", "#ffe08a", on), INK); g.rect(x - 4, y + 9, 9, 7, STEEL, INK)


def tcan(g, x, y, c=STEEL, k=1.0):
    """다리 셋 달린 트랜지스터"""
    for i in (-1, 0, 1): g.line([(x + i * 5 * k, y + 8 * k), (x + i * 7 * k, y + 26 * k)], "#d9b25f", max(1, k))
    g.rrect(x - 11 * k, y - 10 * k, 22 * k, 17 * k, 5 * k, mix(c, INK, .15), INK); g.rect(x - 13 * k, y + 5 * k, 26 * k, 4 * k, c, INK); g.rect(x - 7 * k, y - 7 * k, 3 * k, 9 * k, mix(c, WHITE, .6))


def wave(g, x0, x1, y, amp, t, c=TEAL, f=.11, w=2):
    p = [(x, y + sin(x * f - t * 9) * amp * (.55 + .45 * sin(x * .037 + t * 2))) for x in range(int(x0), int(x1), 2)]
    if len(p) > 1: g.line(p, c, w)


def player(g, x, y, t, on):
    """축음기: 도는 판과 바늘"""
    g.rect(x - 54, y, 108, 30, "#6b4630", INK); g.rect(x - 54, y, 108, 5, "#8f6243"); g.rect(x - 46, y + 12, 40, 12, "#3b2618")
    for i in range(6): g.rect(x - 43 + i * 6, y + 14, 3, 8, "#a5835f")
    g.oval(x, y - 4, 44, 11, INK); g.oval(x, y - 5, 40, 9, "#23262f"); g.oval(x, y - 5, 12, 3, RED)
    for r in (34, 26, 19): g.oval(x, y - 5, r, r * .22, None, "#3a3f4d")
    a = t * 5 if on else 0; g.rect(x + cos(a) * 30, y - 5 + sin(a) * 6, 3, 1, GRAY)
    g.line([(x + 48, y - 18), (x + 22, y - 8)], STEEL, 3); g.rect(x + 45, y - 22, 7, 18, STEEL, INK)


def oil(g, x, y, t, c=None, dip=0, col=STEEL):
    """뜨거운 기름 비커. dip 0 밖, 1 잠김"""
    g.oval(x, y + 66, 44, 5, "#05070d")
    for i in range(5):
        f = sin(t * 17 + i) * 3; g.poly([(x - 24 + i * 11, y + 66), (x - 14 + i * 11, y + 66), (x - 19 + i * 11 + f, y + 52)], ORANGE)
    ty = y - 34 + 52 * dip
    g.line([(x, 0), (x, ty - 8)], "#d9b25f"); g.line([(x + 4, 0), (x + 4, ty - 8)], "#b98f3f")
    tcan(g, x + 2, ty, col, 1.0)
    im = g.im.crop((int(x - 34), int(y), int(x + 34), int(y + 50))); g.im.paste(Image.blend(im, Image.new("RGB", im.size, rgb("#c98a1e")), .55), (int(x - 34), int(y)))
    g.rect(x - 36, y - 14, 72, 66, None, "#b9d3e6"); g.rect(x - 34, y, 68, 1, "#ffd98a")
    for i in range(9):
        q = (t * .7 + i * .137) % 1; g.oval(x - 26 + (i * 37) % 54, y + 46 - q * 44, 2, 2, None, "#ffe6a8")
    for i in range(4):
        q = (t * .35 + i * .25) % 1; g.oval(x - 18 + i * 12 + sin(t * 2 + i) * 4, y - 18 - q * 34, 3 + q * 4, 3 + q * 3, mix("#4a5468", "#0f1526", q))


def hall(g, t):
    """어두운 학회장"""
    g.rect(0, 0, W, H, "#0d101c"); g.poly([(200, 0), (280, 0), (370, 170), (110, 170)], "#1b2135"); g.poly([(222, 0), (258, 0), (322, 170), (158, 170)], "#283150")
    g.rect(0, 166, W, 104, "#1a1420"); g.rect(110, 164, 260, 6, "#4c3a3a")
    for r in range(3):
        for i in range(13):
            x, y = 6 + i * 39 + (r % 2) * 18, 196 + r * 15 + sin(t * .9 + i * 2 + r) * .8
            c = mix("#0a0c15", "#141827", r / 3); g.oval(x, y, 8, 9, c); g.oval(x, y + 19, 15, 12, c)


# ---------------------------------------------------------------- 장면
def open_(g, t, L):
    i = L.i
    if i <= 1:
        hall(g, t); player(g, CX, 136, t, i == 1)
        if i == 0: g.place("1954년 5월 10일", "미국 오하이오주 데이턴", t - .5, y=150)
        else: wave(g, 40, 440, 66, 14 * ease(L.q(1, 1.5)), t, AMBER)
    elif i <= 5:
        bg(g, t, "#0f1119", "#151926"); q = {2: ease((L.s(2) - 1.6) / 1.6), 3: 1, 4: 0, 5: 1}[i]
        if i == 4: q = 1 - ease(L.q(4, .8)) if L.s(4) < 1.3 else ease((L.s(4) - 1.6) / 1.2)
        ge = i < 4 or i == 4 and L.s(4) < 1.0
        play = i == 2 or i == 5 or i == 4 and L.s(4) > 1.2
        player(g, 130, 150, t, play); oil(g, 350, 130, t, dip=q, col=GE if ge else SI); g.line([(184, 164), (250, 190), (300, 30), (350, 24)], "#4a5468")
        amp = 0 if not play else 14
        if i == 3 and L.s(3) < .35: amp = 14 * (1 - L.s(3) / .35)
        wave(g, 30, 236, 70, amp, t, AMBER if play or amp else GRAY)
        if i == 3: g.hd("정적", 130 * 4, 330, 64, "#c4ccda", "serif", "c", ease((L.s(3) - .5) / .5)); g.shake = max(0, .4 - L.s(3))
        if i == 5: g.hd("음악은 계속된다", 130 * 4, 370, 52, "#ffd98a", "serif", "c", ease((L.s(5) - .8) / .6))
    elif i == 6:
        bg(g, t, "#120f1c", "#19152a"); tcan(g, CX, 96, GE, 3.4); tx(g, "게르마늄  Ge", CX, 190, 72, "#d6c8f5", a=ease(L.s(6) / .8), kind="serif")
    elif i == 7:
        g.rect(0, 0, W, H, "#171310"); rng = np.random.default_rng(3)
        for k in range(520):
            x, v, z = rng.uniform(0, W), rng.uniform(50, 120), rng.uniform(.3, 1); y = (rng.uniform(0, 260) + t * v) % 230
            g.rect(x + sin(t + k) * 3, y, 1 + (z > .7), 1 + (z > .7), mix("#171310", ("#e8cf9a", "#c9a463", "#f3e6c4")[k % 3], z))
        for k in range(40): g.oval(k * 13, 236 + sin(k * 1.7) * 6, 16, 14, ("#b08d52", "#c9a463", "#9c7a44")[k % 3])
    else:
        bg(g, t, "#0b1a1c", "#10262a"); tcan(g, CX, 96, SI, 3.4); g.flash = max(0, .35 - L.s(8)); tx(g, "실리콘  Si", CX, 188, 88, "#bff3ec", a=ease(L.s(8) / .7), kind="serif")


def title(g, t, L):
    g.rect(0, 0, W, H, "#05070d"); rng = np.random.default_rng(8)
    for k in range(260):
        x, y0 = rng.uniform(60, 420), rng.uniform(30, 220); q = ease((t - .3 - k * .003) / 2.2); gx, gy = 120 + k % 20 * 12, 62 + k // 20 * 11
        g.rect(x + (gx - x) * q, y0 + (gy - y0) * q, 2, 2, mix("#6d5a36", "#1f5f66", q))
    g.hd("반도체", PW / 2, 300, 150, WHITE, "serif", "c", ease((t - .4) / .9)); w = 640 * ease((t - .9) / 1); g.bar(PW / 2 - w / 2, 530, w, 4, AMBER)
    g.hd("1부   모래는 어떻게 스위치가 되었나", PW / 2, 570, 54, "#ffd98a", "serif", "c", ease((t - 1.4) / .8))
    g.hd("공대 사건 파일  다큐멘터리", PW / 2, 690, 30, "#9aa6bb", "body", "c", ease((t - 2) / .8))


def switch(g, x, y, on, c=AMBER, t=0):
    """전구가 달린 스위치"""
    g.line([(x - 90, y), (x - 24, y)], c if on else GRAY, 3); g.line([(x + 24, y), (x + 80, y)], c if on else GRAY, 3)
    a = 0 if on else -.62; g.line([(x - 22, y), (x - 22 + 46 * cos(a), y + 46 * sin(a))], STEEL, 4); g.oval(x - 22, y, 4, 4, CREAM, INK); g.oval(x + 24, y, 4, 4, CREAM, INK)
    if on:
        for k in range(5): el(g, x - 86 + (k * 34 + t * 60) % 162, y)
    lamp(g, x + 94, y - 8, 1.0 if on else 0)


def today(g, t, L):
    i = L.i
    if i == 0:
        bg(g, t); k = 1 + .15 * L.q(0, 4); w, h = 190 * k, 104 * k; x, y = CX - w / 2, 118 - h / 2
        g.rrect(x, y, w, h, 9, "#1a2030", STEEL, 2); g.rect(x + 8, y + 8, w - 16, h - 16, "#0f2436")
        player(g, CX, 130, t, True); wave(g, x + 14, x + w - 14, 92, 7, t, AMBER)
    elif i == 1:
        g.rect(0, 0, W, H, "#0a1018"); z = 1 + L.q(1, 4) * 5; n = int(24 / z) + 2; s = 7 * z
        for a in range(-40, 41):
            for b in range(-20, 21):
                x, y = CX + a * s, 124 + b * s
                if -s < x < W + s and 10 < y < 240: g.rect(x - s * .36, y - s * .36, max(1, s * .72), max(1, s * .72), mix("#0a1018", TEAL, (1 - .72 * ease((L.s(1) - 1.2) / .6)) * (.35 + .65 * (sin(a * 1.7 + b * 2.3 + t * 5) > .2))))
        g.dim = 0; g.hd("100억 개 이상", PW / 2, 400, 120, WHITE, "serif", "c", ease((L.s(1) - 1.4) / .7)); g.hd("칩 하나에 든 트랜지스터 (최신 스마트폰)", PW / 2, 570, 36, "#ffd98a", "body", "c", ease((L.s(1) - 1.8) / .7))
    elif i == 2:
        bg(g, t); tcan(g, CX, 88, SI, 3); tx(g, "트랜지스터", CX, 172, 92, a=ease(L.s(2) / .6), kind="serif"); tx(g, "transistor", CX, 202, 34, "#9aa6bb", a=ease((L.s(2) - .5) / .6))
    elif i == 3:
        bg(g, t); on = L.s(3) > 2 and int((L.s(3) - 2) / 1.1) % 2 == 0; switch(g, CX, 120, on, t=t); tx(g, "흘린다" if on else "막는다", CX, 172, 60, "#ffd98a" if on else "#aeb8c9", kind="serif")
    else: g.photo("trio", L.q(4, 6), (.5, .45, 1.0), (.5, .4, 1.18), .25)


def tubeart(g, x, y, t, k=1.0, grid=True):
    """진공관 속: 아래 뜨거운 음극에서 위 양극으로 전자가 난다"""
    g.rrect(x - 44 * k, y - 74 * k, 88 * k, 140 * k, 40 * k, "#16233a", "#9fc4de", 2); g.rect(x - 34 * k, y + 60 * k, 68 * k, 16 * k, "#3a2d28", INK)
    g.rect(x - 24 * k, y - 50 * k, 48 * k, 7 * k, STEEL, INK); g.oval(x, y + 40 * k, 24 * k, 12 * k, "#5a2412"); g.rect(x - 20 * k, y + 38 * k, 40 * k, 5 * k, mix(ORANGE, "#ffe08a", .5 + .5 * sin(t * 6)))
    gate = .5 + .5 * sin(t * 2.2) if grid else 1
    if grid:
        for j in range(7): g.rect(x + (-24 + j * 8) * k, y + 6 * k, 3 * k, 2 * k, AMBER)
    for j in range(16):
        q = (t * .8 + j * .0625) % 1
        if q < .4 or j / 16 < gate: el(g, x + (((j * 29) % 38) - 19) * k, y + (34 - 76 * q) * k, 2)


def tube(g, t, L):
    i = L.i
    if i == 0: g.photo("tubes", L.q(0, 5), (.5, .5, 1), (.45, .5, 1.2)); g.place("1940년대", "진공관의 시대", t - .5)
    elif i <= 2:
        bg(g, t); tubeart(g, 170 if i == 2 else CX, 132, t, 1.1, i == 2)
        if i == 1:
            tx(g, "뜨겁게 달군 금속", CX + 62, 166, 34, "#ffb48a", "l", ease((L.s(1) - 1.4) / .5)); tx(g, "전자", CX + 62, 118, 34, E, "l", ease((L.s(1) - 2.6) / .5)); tx(g, "공기가 없는 유리관", CX + 62, 60, 34, "#cfe3f2", "l", ease(L.s(1) / .5))
        else:
            wave(g, 24, 112, 140, 4, t, AMBER); wave(g, 232, 456, 86, 26 * (.5 + .5 * ease(L.q(2, 2))), t, E, .06, 3); tx(g, "작은 신호", 66, 152, 34, "#ffd98a"); tx(g, "큰 전기", 344, 126, 40, E)
    elif i == 3:
        g.photo("eniac1", L.q(3, 7), (.5, .5, 1), (.42, .45, 1.2)); g.place("1945년 완성", "컴퓨터 에니악 · 진공관 약 18,000개", L.s(3) - .3)
    elif i == 4:
        g.photo("eniac2", L.q(4, 6), (.4, .5, 1.12), (.62, .5, 1.12), .35)
        for k, (a, b) in enumerate((("약 27톤", "무게"), ("150 kW", "쓰는 전기"))): g.hd(a, 620 + k * 680, 420, 110, WHITE, "serif", "c", ease((L.s(4) - k * 1.6) / .6)); g.hd(b, 620 + k * 680, 570, 36, "#ffd98a", "body", "c", ease((L.s(4) - k * 1.6 - .2) / .6))
    else: g.photo("eniac_tube", L.q(5, 6), (.5, .4, 1), (.5, .45, 1.25)); g.name("고장 난 진공관 찾기", "개량 뒤에도 약 이틀에 한 개", L.s(5) - .4)


def bell(g, t, L):
    i = L.i
    if i == 0: g.photo("call", L.q(0, 6), (.5, .5, 1), (.55, .45, 1.15)); g.name("미국의 전화 회사 AT&T", "벨 연구소의 모회사", L.s(0) - 1.6)
    elif i == 1:
        bg(g, t); g.line([(40, 130), (440, 130)], "#39435a", 2)
        for x in (40, 140, 240, 340, 440): g.line([(x, 130), (x, 176)], "#6b5638", 4); g.line([(x - 9, 136), (x + 9, 136)], "#6b5638", 3)
        for a, b in ((40, 140), (140, 240), (240, 340), (340, 440)):
            for x in range(a, b, 2): g.rect(x, 96 + sin(x * .35 - t * 10) * 17 * (1 - (x - a) / 125), 2, 2, TEAL)
            if a > 40: g.arrow(a, 72, a, 60, AMBER, 3)
        tx(g, "키워 준다", CX, 38, 38, "#ffd98a", a=ease((L.s(1) - 2.4) / .5))
    elif i == 2:
        if L.s(2) < 2: g.photo("tubes", L.q(2, 4), (.7, .5, 1.5), (.65, .5, 1.6))
        else: g.photo("board2", (L.s(2) - 2) / 5, (.45, .5, 1), (.55, .5, 1.15))
    elif i == 3:
        bg(g, t); portrait(g, "kelly", 300, 150, L.s(3)); g.name("머빈 켈리", "벨 연구소 연구 책임자", L.s(3) - .3, 1010, 420)
    elif i == 4:
        bg(g, t)
        for k, s in enumerate(("뜨겁지 않게", "움직이지 않게", "단단한 고체로")):
            a = ease((L.s(4) - k * 1.0) / .4); x = 100 + k * 140
            if a <= 0: continue
            g.rrect(x - 52, 62, 104, 84, 6, "#17223a", "#33456b")
            if k == 0: g.poly([(x - 13, 128), (x + 13, 128), (x + 7 + sin(t * 9) * 2, 102), (x + sin(t * 11) * 3, 78), (x - 8, 104)], ORANGE)
            elif k == 1:
                for j in range(8): b = t + j * pi / 4; g.line([(x, 104), (x + cos(b) * 25, 104 + sin(b) * 25)], STEEL, 6)
                g.oval(x, 104, 17, 17, STEEL, INK); g.oval(x, 104, 6, 6, "#17223a")
            else: g.poly([(x, 80), (x + 26, 94), (x + 26, 120), (x, 134), (x - 26, 120), (x - 26, 94)], SI, INK); g.line([(x - 26, 94), (x, 108), (x + 26, 94)], INK); g.line([(x, 108), (x, 134)], INK)
            if k < 2: g.line([(x - 30, 76), (x + 30, 134)], RED, 5)
            tx(g, s, x, 156, 40, a=a)
    else: bg(g, t, "#0b1a1c", "#10262a"); g.hd("반도체", PW / 2, 380, 170, WHITE, "serif", "c", ease(L.s(5) / .8)); g.hd("semiconductor", PW / 2, 620, 40, "#8fd6cd", "body", "c", ease((L.s(5) - .5) / .8))


def portrait(g, name, x, y, s, hh=560):
    """왼쪽에 세로 사진"""
    from ..doc import photo
    im = photo(name); h = int(hh * (1 + .04 * min(1, s / 6))); w = int(h * im.width / im.height)
    g.over.append(("pic", im.resize((w, h), Image.Resampling.LANCZOS), x, y, ease(s / .6)))
    from ..doc import credits
    g.src("사진: " + credits()[name]["short"])


def wire(g, t, y, kind, n=0, x0=40, x1=440, h=46):
    c = {"cu": "#7a4a2a", "glass": "#35536a", "semi": "#1b5a5c"}[kind]
    g.rrect(x0, y - h / 2, x1 - x0, h, 8, c, mix(c, WHITE, .35))
    for j in range(int((x1 - x0) / 26)): g.oval(x0 + 16 + j * 26, y + (-h if j % 2 else h) * .2, h * .15, h * .15, mix(c, WHITE, .18))
    for j in range(n): el(g, x0 + 6 + (j * 397 / max(1, n) * 1.0 + t * 70 + sin(j * 7) * 9) % (x1 - x0 - 12), y - h / 2 + 7 + (j * 13) % (h - 14), 2)


def what(g, t, L):
    i = L.i; bg(g, t)
    if i == 1:
        wire(g, t, 120, "cu", 46); tx(g, "도체   구리", CX, 58, 60, "#ffc79a", kind="serif"); lamp(g, 456, 116, 1); tx(g, "자유로운 전자", CX, 158, 36, E, a=ease((L.s(1) - 1.5) / .5))
    elif i == 2:
        wire(g, t, 120, "glass", 0); tx(g, "부도체   유리", CX, 58, 60, "#bfe0f5", kind="serif"); lamp(g, 456, 116, 0); tx(g, "움직일 전자가 거의 없다", CX, 158, 36, "#aeb8c9", a=ease((L.s(2) - 1.2) / .5))
    elif i == 3:
        for y in range(3): wire(g, t, 66 + y * 56, ("glass", "semi", "cu")[y], (0, 7, 40)[y], 170, 440, 34); tx(g, ("부도체", "반도체", "도체")[y], 100, 58 + y * 56, 56, ("#bfe0f5", "#a9f0e6", "#ffc79a")[y], kind="serif", a=ease((L.s(3) - (0, .8, .2)[y]) / .4))
    elif i >= 4:
        q = .15 if i == 4 else .5 - .5 * cos(L.s(5) * 1.8); wire(g, t, 90, "semi", int(3 + 50 * q)); lamp(g, 456, 86, q)
        g.oval(CX, 172, 30, 30, "#2a3550", STEEL, 2); a = -pi * .75 + q * pi * 1.5; g.line([(CX, 172), (CX + sin(a) * 24, 172 - cos(a) * 24)], AMBER, 5)
        if i == 5: tx(g, "사람이 바꿀 수 있다", 350, 164, 48, "#ffd98a", kind="serif", a=ease((L.s(5) - .8) / .6))
    chap(g, L, 0, 1, "반도체란 무엇인가")


def latt(g, t, ox=80, oy=58, nx=9, ny=4, s=40, jig=0.0, miss=(), sub=None, c=SI, broke=0):
    """평면으로 편 결정. 이웃과 전자 둘씩 나눠 갖는다. miss: 전자가 빠진 결합 (가로 i,j)"""
    P = lambda i, j: (ox + i * s + sin(t * 23 + i * 5 + j * 3) * jig, oy + j * s + cos(t * 19 + i * 3 + j * 7) * jig)
    for j in range(ny):
        for i in range(nx):
            x, y = P(i, j)
            for di, dj in ((1, 0), (0, 1)):
                if i + di < nx and j + dj < ny:
                    u, v = P(i + di, j + dj); g.line([(x, y), (u, v)], "#2b3a57", 7); mx, my = (x + u) / 2, (y + v) / 2
                    g.oval(mx - 4 * dj, my - 4 * di, 2, 2, E)
                    if (di, i, j) not in miss: g.oval(mx + 4 * dj, my + 4 * di, 2, 2, E)
    for j in range(ny):
        for i in range(nx):
            x, y = P(i, j); k = sub.get((i, j)) if sub else None; ball(g, x, y, 10, k[1] if k else c, k[0] if k else "Si" if c == SI else "Ge")
    return P


def silicon(g, t, L):
    i = L.i; bg(g, t)
    if i == 1:
        q = ease(L.q(1, 1.6)); g.rect(50, 100, 380, 44, "#1c2538", "#3a4868")
        for a, w, c, s in ((50, 175, "#4d7fb3", "산소"), (225, 107, SI, "실리콘"), (332, 98, "#6b5a48", "나머지")):
            g.rect(a, 101, max(0, min(w, 380 * q - (a - 50))), 42, c); tx(g, s, a + w / 2, 113, 44, INK if s != "나머지" else CREAM, a=ease((L.s(1) - 1.2) / .5), kind="sub")
        tx(g, "지각을 이루는 원소의 비율 (무게, 대략)", CX, 72, 38); tx(g, "약 28%", 278, 152, 46, "#a9f0e6", a=ease((L.s(1) - 1.8) / .5))
    elif i == 2:
        g.oval(CX, 122, 72, 72, None, "#33456b", 1); ball(g, CX, 122, 26, SI, "Si")
        for k in range(4):
            if L.s(2) > .8 + k * .3: a = t * .7 + k * pi / 2; el(g, CX + cos(a) * 72, 122 + sin(a) * 72, 5)
        tx(g, "바깥쪽 전자 4개", 356, 112, 44, E, "l", ease((L.s(2) - 1.6) / .5)); note(g)
    elif i in (3, 4, 5):
        s5 = L.s(5) if i == 5 else 0; h = ease(s5 / 1.5) if i == 5 else 0; M = [(1, 2, 1), (0, 4, 2), (1, 5, 0)] if s5 > 1.4 else []
        P = latt(g, t, jig=2.2 * h, miss=M)
        if i == 3 and L.s(3) > .6: x, y = P(3, 1); g.oval(x, y, 17, 17, None, AMBER, 2); [g.oval(*P(3 + a, 1 + b), 15, 15, None, E, 1) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        if i == 4: lamp(g, 452, 196, 0); g.hd("묶여 있다", 1500, 800, 44, "#c4ccda", "serif", "l", ease((L.s(4) - 1.2) / .5))
        for k, (_, a, b) in enumerate(M): u = s5 - 1.4; x, y = P(a, b); el(g, (x + 20 + u * (40 + k * 16)) % W, y + 20 + sin(u * 3 + k) * 16, 4)
        if i == 5: g.rect(0, 0, W, 0, RED); g.hd("온도가 오르면", 1500, 800, 44, "#ffb48a", "serif", "l", ease(s5 / .6))
        note(g)
    elif i >= 6:
        hot = 0 if i == 6 else ease(L.s(7) / 1.6)
        for x, c, s, nm in ((30, GE, "Ge", "게르마늄"), (260, SI, "Si", "실리콘")):
            M = ([(1, 0, 1), (1, 2, 0), (0, 1, 2), (1, 1, 1), (0, 3, 0), (1, 2, 1)] if s == "Ge" else [(1, 1, 1)]) if hot > .5 else []
            P = latt(g, t, x + 24, 76, 4, 3, 46, 2.4 * hot, M, None, c); tx(g, nm, x + 93, 42, 46, mix(c, WHITE, .5), kind="serif")
            for k, _ in enumerate(M): el(g, x + 10 + (k * 47 + t * 40) % 180, 98 + (k * 29) % 90 + sin(t * 4 + k) * 5, 4)
        if i == 6: tx(g, "약하게 붙잡는다", 123, 196, 38, "#d6c8f5", a=ease((L.s(6) - 1) / .5)); tx(g, "더 세게 붙잡는다", 353, 196, 38, "#a9f0e6", a=ease((L.s(6) - 1.5) / .5))
        else: tx(g, "전기가 새어 나온다", 123, 196, 38, "#ffb48a", a=ease((L.s(7) - 1.4) / .5)); tx(g, "버틴다", 353, 196, 38, "#a9f0e6", a=ease((L.s(7) - 1.6) / .5))
    chap(g, L, 0, 2, "실리콘의 결정")


def doping(g, t, L):
    i = L.i; bg(g, t); p, b = ("P", AMBER), ("B", "#ff8fa3")
    if 1 <= i <= 3:
        on = i > 1 or L.s(1) > 1.2; P = latt(g, t, sub={(3, 1): p} if on else None); x, y = P(3, 1)
        if i == 1 and .9 < L.s(1) < 1.2: g.flash = .3
        if on: g.oval(x, y, 17, 17, None, AMBER, 2)
        if i == 2: el(g, x + 21, y - 19, 5); g.hd("인: 바깥쪽 전자 5개", 1310, 800, 44, "#ffd98a", "serif", "l", ease(L.s(2) / .5)); tx(g, "남는 하나", x + 60, y - 25, 30, E, a=ease((L.s(2) - 2.4) / .4))
        if i == 3: u = L.s(3); el(g, (x + 21 + u * 62) % 470, y - 19 + sin(u * 4) * 9, 5); g.hd("N형", 1560, 780, 76, "#9cc8ff", "serif", "l", ease((u - 1.8) / .5))
        note(g)
    elif 4 <= i <= 6:
        u = L.s(5) if i == 5 else 0; k = 0 if i == 4 else min(3, int(u / .9)) if i == 5 else 3 + int(L.s(6) / .8) % 2
        P = latt(g, t, sub={(3, 1): b}, miss=[(1, 3 + k, 1)]); x, y = P(3, 1); g.oval(x, y, 17, 17, None, "#ff8fa3", 2)
        a, c = P(3 + k, 1); ho(g, a + 20, c + 4, 5)
        if i == 4: g.hd("붕소: 바깥쪽 전자 3개", 1310, 800, 44, "#ffb9c5", "serif", "l", ease(L.s(4) / .5)); tx(g, "빈자리", a + 20, c + 13, 30, HO, a=ease((L.s(4) - 2.2) / .4))
        if i == 5: g.hd("정공", 1560, 780, 76, "#ffbf8f", "serif", "l", ease((u - 2.4) / .5))
        if i == 6: g.hd("P형", 1560, 780, 76, "#ff9aa9", "serif", "l", ease((L.s(6) - 1.2) / .5))
        note(g)
    elif i == 7:
        for a in range(60):
            for d in range(30): g.rect(26 + a * 4, 44 + d * 5, 2, 2, "#1f7f78")
        g.rect(26 + 37 * 4 - 1, 44 + 14 * 5 - 1, 4, 4, AMBER); g.oval(175, 115, 9 + sin(t * 5), 9 + sin(t * 5), None, AMBER, 2); tx(g, "100만 개 중 1개", 146, 200, 38, "#ffd98a", a=ease((L.s(7) - .8) / .5))
        q = ease((L.s(7) - 3) / 1.2); g.rect(330, 190, 24, 3, GRAY); g.rect(396, 193 - 126 * q, 24, 126 * q, AMBER); tx(g, "순수", 342, 200, 34); tx(g, "도핑", 408, 200, 34); tx(g, "약 100만 배", 360, 34, 60, WHITE, a=ease((L.s(7) - 3.6) / .5), kind="serif"); note(g, "실온에서 계산한 값, 막대 길이는 개략")
    chap(g, L, 0, 3, "도핑")


def crys(g, x, y, k=1.0, lab=0):
    """금이 간 실리콘 막대"""
    g.poly([(x - 80 * k, y - 18 * k), (x - 2 * k, y - 20 * k), (x - 5 * k, y), (x - 1 * k, y + 19 * k), (x - 78 * k, y + 17 * k)], mix("#4d5668", PT, lab), INK)
    g.poly([(x + 2 * k, y - 20 * k), (x + 80 * k, y - 17 * k), (x + 78 * k, y + 18 * k), (x + 3 * k, y + 19 * k), (x - 1 * k, y)], mix("#59637a", NT, lab), INK)
    g.line([(x - 70 * k, y - 11 * k), (x - 14 * k, y - 13 * k)], mix("#59637a", WHITE, .5), 2); g.line([(x + 14 * k, y - 13 * k), (x + 68 * k, y - 11 * k)], mix("#59637a", WHITE, .5), 2)


def meter(g, x, y, q, r=34):
    g.rrect(x - r - 10, y - r - 8, 2 * r + 20, r + 30, 6, "#2a2a30", STEEL, 2); g.rect(x - r, y - r, 2 * r, r + 6, CREAM)
    for k in range(6): a = -.9 + k * .36; g.line([(x + sin(a) * r * .82, y + 4 - cos(a) * r * .82), (x + sin(a) * r * .95, y + 4 - cos(a) * r * .95)], INK)
    a = -.9 + 1.8 * q; g.line([(x, y + 4), (x + sin(a) * r * .8, y + 4 - cos(a) * r * .8)], RED, 2); g.rect(x - 2, y + 2, 5, 5, INK)


def torch(g, x, y, on, tx_, ty):
    if on: g.poly([(x + 18, y - 9), (tx_ + 28, ty), (tx_ - 28, ty), (x + 18, y + 9)], "#6a5a26"); g.poly([(x + 18, y - 4), (tx_ + 14, ty), (tx_ - 14, ty), (x + 18, y + 4)], "#b59a3e")
    g.rect(x - 30, y - 6, 34, 12, "#3a4256", INK); g.rect(x + 4, y - 10, 14, 20, STEEL, INK); g.rect(x - 16, y - 8, 6, 3, RED)


def ohl(g, t, L):
    i = L.i; g.rect(0, 0, W, H, "#0e1018")
    for k in range(6): g.rect(0, 186 + k * 9, W, 1, "#1c1f2c")
    if i == 0:
        bg(g, t); d = 90 * (1 - ease(L.q(0, 2.6))); g.rect(CX - 120 - d, 88, 120, 66, PT, INK); g.rect(CX + d, 88, 120, 66, NT, INK); tx(g, "P형", CX - 60 - d, 106, 64, kind="serif"); tx(g, "N형", CX + 60 + d, 106, 64, kind="serif")
        for k in range(5): ho(g, CX - 108 - d + k * 24, 144, 4); el(g, CX + 14 + d + k * 24, 144, 3)
        return
    if i == 5: g.quote(["누가 나를 놀리는 줄 알았다."], "월터 브래튼, 1964년 인터뷰의 회상을 옮김", L.s(5)); return
    lit = i == 2 and L.s(2) > 1.2 or i == 3 and L.s(3) > 2.2 or i == 4
    torch(g, 74, 62, lit, 200, 128) if i in (2, 3, 4) else None
    crys(g, 200, 144, 1.0, ease(L.s(6) / 1.5) if i == 6 else 0)
    if i != 6:
        q = {1: 0, 2: .55 * ease((L.s(2) - 1.3) / .4), 3: 0, 4: .95 * back(L.s(4) / .7) if L.s(4) < .7 else .95 + .02 * sin(t * 9)}[i]
        g.line([(146, 160), (146, 206), (380, 206), (380, 142)], "#7a4a2a", 2); meter(g, 380, 120, max(0, q))
    if i == 1: g.name("러셀 올", "벨 연구소, 1940년", L.s(1) - .4, 110, 160); g.hd("금", 800, 420, 44, "#ffd98a", "serif", "c", ease((L.s(1) - 2.6) / .5))
    if i == 3: g.place("1940년 3월 6일", "벨 연구소, 켈리의 사무실", L.s(3) - .2, 110, 640)
    if i == 4: g.hd("약 0.5 V", 380 * 4, 190, 84, WHITE, "serif", "c", ease((L.s(4) - .7) / .4))
    if i == 6:
        tx(g, "P형", 160, 182, 60, "#ff9aa9", kind="serif", a=ease((L.s(6) - .5) / .5)); tx(g, "N형", 240, 182, 60, "#9cc8ff", kind="serif", a=ease((L.s(6) - 1.4) / .5)); g.dash(200, 60, 200, 118, AMBER, shift=t * 12); tx(g, "우연히 생긴 경계", 200, 40, 44, "#ffd98a", a=ease((L.s(6) - 2.6) / .5), kind="serif")


def junc(g, t, w, flow, x0=70, x1=410, y0=80, y1=150):
    """피엔 접합. w: 빈 층의 반폭, flow: 흐름"""
    g.rect(x0, y0, CX - x0, y1 - y0, PT); g.rect(CX, y0, x1 - CX, y1 - y0, NT); g.rect(CX - w, y0, 2 * w, y1 - y0, "#1a2236"); g.rect(x0, y0, x1 - x0, y1 - y0, None, INK)
    for k in range(18):
        r1, r2 = (k * 53) % 97 / 97, (k * 31) % 89 / 89; y = y0 + 8 + r1 * (y1 - y0 - 16)
        if flow: a = (r2 + t * .35) % 1; ho(g, x0 + 6 + a * (CX - x0 - 8), y); el(g, x1 - 6 - a * (x1 - CX - 8), y0 + y1 - y)
        else: s = sin(t * 2 + k) * 2; ho(g, x0 + 6 + r2 * (CX - x0 - w - 12) + s, y); el(g, CX + w + 6 + r2 * (x1 - CX - w - 12) + s, y0 + y1 - y)
    if flow and int(t * 8) % 2: g.oval(CX, (y0 + y1) / 2, 5, 5, "#ffe9b0")


def pn(g, t, L):
    i = L.i; bg(g, t)
    if 1 <= i <= 3:
        w = {1: 24 * ease((L.s(1) - .8) / 1.6), 2: 24 - 20 * ease(L.s(2) / 1.6), 3: 24 + 36 * ease(L.s(3) / 1.4)}[i]; fl = i == 2 and L.s(2) > 1.5
        junc(g, t, w, fl); tx(g, "P형", 88, 50, 48, "#ff9aa9", kind="serif"); tx(g, "N형", 392, 50, 48, "#9cc8ff", kind="serif")
        if i == 1: tx(g, "나를 것이 없는 층", CX, 54, 40, "#ffd98a", a=ease((L.s(1) - 2.4) / .5))
        else:
            c = AMBER if fl else GRAY; g.line([(70, 115), (40, 115), (40, 196), (200, 196)], c, 2); g.line([(280, 196), (440, 196), (440, 115), (410, 115)], c, 2); lamp(g, 440, 166, 1 if fl else 0)
            g.rect(200, 184, 80, 24, "#2a3550", STEEL); a, b = ("+", "−") if i == 2 else ("−", "+"); tx(g, a, 216, 186, 60, "#ffd98a", kind="sub"); tx(g, b, 264, 186, 60, "#9cc8ff", kind="sub")
            tx(g, "흐른다" if i == 2 else "막힌다", CX, 48, 60, "#ffd98a" if i == 2 else "#c4ccda", kind="serif", a=ease((L.s(i) - 1.5) / .4))
        note(g)
    elif i == 4:
        g.rect(60, 78, 360, 3, STEEL); g.rect(60, 166, 360, 3, STEEL); s = L.s(4); fwd = s % 3 < 1.6; a = ease((s % 3) / .4) if fwd else 1 - ease((s % 3 - 1.6) / .3)
        g.line([(CX, 80), (CX + 78 * sin(a * 1.2), 80 + 84 * cos(a * 1.2))], AMBER, 6)
        for k in range(8): q = (s * .5 + k / 8) % 1; el(g, 70 + (340 if fwd else 160) * q, 104 + (k * 17) % 46, 4)
        tx(g, "다이오드", CX, 182, 64, "#ffd98a", kind="serif", a=ease((s - 1.6) / .5))
    elif i == 5:
        g.sky((0, "#24365e"), (.55, "#6f8fc0"), (.75, "#e8b48c")); g.oval(372, 74, 24 + sin(t * 2), 24 + sin(t * 2), "#ffe08a"); g.rect(0, 186, W, 90, "#2f4a34")
        for k in range(3):
            x = 56 + k * 96; g.poly([(x, 176), (x + 24, 110), (x + 104, 110), (x + 80, 176)], "#1b3a78", STEEL)
            for j in (1, 2, 3): g.line([(x + j * 20, 176), (x + 24 + j * 20, 110)], "#5f86c8"); g.line([(x + j * 6, 176 - j * 16.5), (x + 80 + j * 6, 176 - j * 16.5)], "#5f86c8")
            g.line([(x + 46, 176), (x + 46, 200)], STEEL, 3)
        for k in range(5): q = (t * .8 + k * .2) % 1; g.line([(350 - q * 150 - k * 12, 84 + q * 50), (340 - q * 150 - k * 12, 88 + q * 50)], "#fff3c4", 2)
        tx(g, "태양 전지", 412, 124, 48, kind="serif", a=ease((L.s(5) - 1.6) / .5))
    elif i == 6: switch(g, CX, 116, False); tx(g, "?", CX, 146, 140, AMBER, kind="serif", a=ease((L.s(6) - 1) / .5))
    chap(g, L, 0, 4, "PN 접합")


def gate(g, t, L, stuck=0, i0=3):
    """바깥에서 전기의 힘을 거는 첫 구상"""
    g.rect(90, 130, 300, 46, "#1b5a5c", mix(SI, WHITE, .3)); g.rect(130, 70, 220, 14, AMBER, INK); tx(g, "전압을 건 금속판", CX, 50, 36, "#ffd98a"); tx(g, "반도체", CX, 184, 36, "#a9f0e6")
    for k in range(9): x = 144 + k * 24; n = 10 if stuck else 36; g.arrow(x, 90, x, 90 + n + sin(t * 5 + k) * 2, "#ffd98a", 2)
    for k in range(10): el(g, 104 + k * 30 + sin(t * 2 + k) * 3, 160 + (k % 3) * 5, 3)
    if stuck > 1:
        for k in range(17): el(g, 98 + k * 18, 129, 4)


def team(g, t, L):
    i = L.i
    if i == 0: g.photo("murray", L.q(0, 5), (.5, .5, 1), (.5, .45, 1.15)); g.place("1945년 이후", "다시 모인 연구팀", L.s(0) - .3)
    elif i == 1: g.photo("trio", L.q(1, 5), (.5, .62, 1.5), (.5, .6, 1.65)); g.name("윌리엄 쇼클리", "이론 물리학자, 팀을 이끎", L.s(1) - .3)
    elif i == 2:
        a = L.s(2) < L.d(2) * .5; g.photo("trio", L.q(2, 6), (.72, .34, 1.7) if a else (.3, .34, 1.7), (.72, .33, 1.8) if a else (.3, .33, 1.8)); g.name(*(("월터 브래튼", "실험의 손") if a else ("존 바딘", "이론의 머리")), L.s(2) - (0 if a else L.d(2) * .5))
    elif i <= 5:
        bg(g, t); gate(g, t, L, 0 if i == 3 else 1 if i == 4 else 2); note(g)
        if i == 4: tx(g, "움직이지 않는다", 424, 100, 48, "#ff9aa9", kind="serif", a=ease((L.s(4) - 1) / .5))
        if i == 5: tx(g, "표면에 붙잡힌 전자", 240, 104, 44, E, kind="serif", a=ease((L.s(5) - 1.4) / .5))
    else: g.photo("trio", L.q(6, 5), (.5, .4, 1.05), (.5, .55, 1.3))


def wedge_(g, t, x, y, k, cut=1.0, amp=0):
    """플라스틱 쐐기와 금박, 게르마늄"""
    g.rect(x - 90 * k, y + 52 * k, 180 * k, 26 * k, GE, INK); g.rect(x - 100 * k, y + 78 * k, 200 * k, 8 * k, "#8a6a3a", INK)
    g.poly([(x - 50 * k, y - 50 * k), (x + 50 * k, y - 50 * k), (x, y + 52 * k)], "#cfe3f2", INK)
    for s in (-1, 1): g.line([(x + s * 50 * k, y - 50 * k), (x + s * (2 + 0 * k), y + 51 * k)], AMBER, 5 * k)
    if cut < 1: g.rect(x - 4, y + 47 * k, 9, 6 * k, AMBER)


def wedge(g, t, L):
    i = L.i
    if i == 0: g.photo("first", L.q(0, 4), (.5, .5, 1), (.5, .5, 1.1)); g.place("1947년 12월 16일", "벨 연구소, 뉴저지주 머리힐", L.s(0) - .3); return
    if i == 5: g.photo("bell51", L.q(5, 6), (.5, .4, 1.2), (.5, .5, 1.05)); g.place("1947년 12월 23일", "간부들 앞의 시연", L.s(5) - .3); return
    if i == 6: bg(g, t); g.quote(["멋진 크리스마스 선물"], "윌리엄 쇼클리", L.s(6), 400, 84); return
    if i == 2 and L.s(2) > 3.2: g.photo("first", (L.s(2) - 3.2) / 4, (.5, .55, 1.5), (.5, .6, 1.8)); return
    bg(g, t); q = ease((L.s(1) - 3) / .4) if i == 1 else 1; wedge_(g, t, CX, 108, 1.15, q)
    if i == 1:
        tx(g, "플라스틱 쐐기", 322, 60, 36, "#cfe3f2", "l", ease(L.s(1) / .5)); tx(g, "금박", 322, 84, 36, "#ffd98a", "l", ease((L.s(1) - 1.2) / .5)); bx = CX + 60 * (1 - ease((L.s(1) - 2.2) / .9)); g.poly([(bx, 163), (bx + 60, 158), (bx + 60, 168)], STEEL, INK); tx(g, "게르마늄", CX, 173, 34, INK, kind="sub")
    if i == 2: tx(g, "아주 가까운 두 접점", 322, 150, 36, "#ffd98a", "l", ease((L.s(2) - .5) / .5)); g.oval(CX, 166, 12, 12, None, RED, 2); tx(g, "게르마늄", 172, 173, 34, INK, kind="sub")
    if i >= 3:
        k = 26 if i == 4 else 20 * ease((L.s(3) - 1.8) / 1); wave(g, 20, 150, 96, 5, t, AMBER); wave(g, 330, 462, 96, k, t, E, .11, 3); tx(g, "작은 신호", 84, 112, 36, "#ffd98a"); tx(g, "큰 신호", 396, 136, 44, E, a=ease((L.s(3) - 2) / .5) if i == 3 else 1)
        for a in range(6): u = (t * 1.2 + a / 6) % 1; ho(g, CX - 4 + 9 * u, 170 + 6 * sin(u * pi), 3)
    note(g)


def npn(g, t, on, x=100, y=80, w=280, h=66):
    a = w * .42; g.rect(x, y, a, h, NT, INK); g.rect(x + a, y, w - 2 * a, h, PT, INK); g.rect(x + w - a, y, a, h, NT, INK)
    for k in range(16):
        yy = y + 8 + (k * 23) % (h - 16)
        if on: el(g, x + 6 + ((k * 61) % 260 / 260 + t * .5) % 1 * (w - 12), yy)
        else: s = sin(t * 2 + k) * 2; el(g, (x + 8 + (k * 13) % (a - 18) if k % 2 else x + w - a + 10 + (k * 13) % (a - 18)) + s, yy)
    for k in range(3): ho(g, x + w / 2, y + h * (.22 + k * .28), 4)


def junction(g, t, L):
    i = L.i
    if i <= 1: g.photo("shock51" if i else "trio", L.q(i, 5), (.5, .4, 1.1) if i else (.5, .62, 1.9), (.5, .38, 1.25) if i else (.5, .6, 2.1), .15); return
    if i == 2: g.photo("shockbb", L.q(2, 6), (.45, .5, 1.0), (.55, .5, 1.2), .1); g.place("1948년 1월 23일", "쇼클리의 새로운 구상", L.s(2) - .3); return
    bg(g, t)
    if i == 6:
        wedge_(g, t, 120, 104, .8); npn(g, t, True, 260, 84, 180, 60); tx(g, "점접촉", 120, 180, 48, "#aeb8c9", kind="serif"); tx(g, "접합 트랜지스터", 350, 180, 48, "#ffd98a", kind="serif", a=ease((L.s(6) - 2) / .5)); g.arrow(206, 116, 244, 116, AMBER, 4); return
    if i == 5:
        g.rect(40, 92, 230, 26, STEEL, INK); g.rect(236, 92, 30, 54, STEEL, INK); on = .5 + .5 * sin(t * 2); a = on * pi / 2; g.rect(146, 70, 8, 22, STEEL, INK); g.line([(150 - 28 * cos(a), 68 - 9 * sin(a)), (150 + 28 * cos(a), 68 + 9 * sin(a))], RED, 7); w = 18 * on
        g.rect(251 - w / 2, 146, w, 64, SKY); tx(g, "가운데 층 = 손잡이", 372, 104, 44, "#ffd98a", kind="serif", a=ease((L.s(5) - .6) / .5)); return
    on = i == 4 and L.s(4) > 1.4; npn(g, t, on)
    for s, x, c in (("N", 158, "#9cc8ff"), ("P", CX, "#ff9aa9"), ("N", 322, "#9cc8ff")): tx(g, s, x, 48, 72, c, kind="serif", a=ease((L.s(3) - .3) / .5) if i == 3 else 1)
    if i == 4:
        g.arrow(CX, 200, CX, 152, AMBER, 4); tx(g, "작은 전기", CX, 204, 36, "#ffd98a"); lamp(g, 430, 112, 1 if on else 0); tx(g, "큰 전기", 60, 104, 40, E, a=1 if on else 0)
        if on: g.arrow(40, 130, 92, 130, E, 4)
    note(g)


def news(g, t, L):
    i = L.i
    if i == 0: g.photo("point", L.q(0, 6), (.5, .45, 1), (.5, .5, 1.15)); g.place("1948년 6월 30일", "뉴욕, 트랜지스터 발표회", L.s(0) - .3); return
    if i == 1: bg(g, t); g.quote(["진공관이 하는 일은", "거의 다 할 수 있다."], "랠프 바운, 벨 연구소 연구 책임자 (1948년, 뜻을 옮김)", L.s(1), 320, 70); return
    if i == 4:
        g.rect(0, 0, W, H, "#141a28"); g.rect(0, 180, W, 60, "#20283a"); g.rect(196, 74, 88, 74, "#2a3a52", STEEL); tcan(g, CX, 112, AMBER, 1.2); g.rect(224, 148, 32, 32, "#3a2d28")
        for k in range(7): x = (k * 90 + t * (26 + k * 3)) % 560 - 40; c = mix("#0c101a", "#2b3550", k / 9); g.oval(x, 128, 11, 13, c); g.rrect(x - 16, 142, 32, 80, 9, c)
        return
    g.rect(0, 0, W, H, "#1b1714"); z = 1 if i == 2 else 1 + 1.1 * ease(L.s(3) / 1.5); q = lambda x, y: (CX + (x - (CX if z == 1 else CX + 62 * (z - 1) / 1.1)) * z, 124 + (y - (124 if z == 1 else 124 + 42 * (z - 1) / 1.1)) * z)
    def R(x, y, w, h, c): a = q(x, y); g.rect(a[0], a[1], w * z, h * z, c)
    R(120, 24, 240, 212, "#e4dcc6"); R(132, 40, 216, 2, INK); R(132, 60, 216, 1, INK)
    for c in range(4):
        for r in range(26):
            if not (c == 3 and 15 <= r <= 22): R(132 + c * 55, 68 + r * 6, 48 - (r * 7 + c * 5) % 12 * (r % 5 == 4), 2, "#8d8674")
    R(295, 156, 54, 50, "#f3dfa0"); [R(298, 160 + r * 6, 48 if r % 2 else 40, 2, "#4a4436") for r in range(8)]
    if i == 2: g.hd("46면", 1500, 380, 120, WHITE, "serif", "l", ease((L.s(2) - 1.6) / .5)); g.hd("뉴욕 타임스, 1948년 7월 1일", 1480, 250, 30, "#d9cfb6", "body", "l", ease(L.s(2) / .5))
    else: g.hd("네 문단", 1690, 430, 90, WHITE, "serif", "c", ease((L.s(3) - 1.2) / .5))
    note(g, "신문 모양은 새로 그린 그림")


def teal(g, t, L):
    i = L.i
    if i == 0: g.photo("point", L.q(0, 5), (.5, .6, 1.3), (.5, .5, 1.1)); return
    if i <= 1:
        bg(g, t, "#120f1c", "#19152a"); h = ease(L.s(1) / 2); latt(g, t, 72, 66, 8, 3, 48, 2.6 * h, [(1, 1, 1), (0, 3, 0), (1, 5, 1), (0, 6, 2)] if h > .5 else [], None, GE)
        for k in range(int(9 * h)): el(g, (k * 59 + t * 70) % W, 80 + (k * 37) % 100, 4)
        g.hd("뜨거워지면 샌다", PW / 2, 800, 48, "#ffb48a", "serif", "c", ease((L.s(1) - 1.4) / .5)); return
    if i in (2, 3):
        g.rect(0, 0, W, H, "#0d1626"); P = [(60, 60), (120, 48), (210, 54), (300, 62), (352, 78), (420, 58), (436, 66), (404, 96), (398, 126), (376, 156), (384, 200), (372, 204), (356, 176), (300, 178), (276, 206), (258, 190), (236, 180), (206, 176), (166, 176), (96, 164), (66, 130), (54, 92)]
        g.poly(P, "#1f3150", "#4a6596"); q = ease((L.s(2) - 1.6) / 2) if i == 2 else 1; a, b = (406, 88), (258, 160); g.dash(*a, a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, AMBER, 6, 4, t * 20)
        g.oval(*a, 5, 5, E, INK); g.oval(*b, 5, 5, AMBER, INK) if q > .95 else None; g.hd("뉴저지", 1660, 290, 34, E, "body", "l"); g.hd("텍사스", 1060, 680, 34, "#ffd98a", "body", "l", q)
        if i == 2: g.name("고든 틸", "결정을 기르는 화학자", L.s(2) - .2, 110, 740)
        else: g.hd("텍사스 인스트루먼트", PW / 2, 400, 96, WHITE, "serif", "c", ease(L.s(3) / .6))
        note(g, "") ; return
    if i == 4: hall(g, t); person(g, CX - 40, 92, t, True, 2, "#3b4a6a", "#2b2118"); g.rect(CX - 34, 146, 68, 26, "#5a4030", INK); g.place("1954년 5월", "데이턴의 학회", L.s(4) - .2, 110, 150); return
    if i == 5: bg(g, t, "#0b1a1c", "#10262a"); g.quote(["제 주머니에,", "몇 개 들어 있습니다."], "고든 틸, 1954년 5월 10일 (뜻을 옮김)", L.s(5), 320, 78); return
    if i == 6: bg(g, t, "#0f1119", "#151926"); player(g, 130, 150, t, True); oil(g, 350, 130, t, dip=ease((L.s(6) - .5) / 1.2), col=SI); wave(g, 30, 236, 70, 14, t, AMBER); return
    g.rect(0, 0, W, H, "#1c1a24"); g.rect(0, 190, W, 60, "#2d2630"); g.rect(330, 40, 80, 150, "#3a2d28", INK); g.rect(342, 52, 56, 76, "#141a28"); person(g, 160, 92, t, True, 3, "#5a4a3a", "#5a3a20", False); g.line([(272, 130), (300, 152), (336, 150)], INK, 3); g.rrect(262, 128, 14, 44, 6, INK)
    for k in range(3): g.arc(300, 128, 14 + k * 10 + t * 20 % 10, -40, 40, "#ffd98a", 2)
    g.quote(["텍사스가 실리콘 트랜지스터를 해냈다!"], "로비에서 들렸다고 전해지는 말 (IEEE 스펙트럼, 뜻을 옮김)", L.s(7) - 1.2, 235, 50)


def radio(g, t, L):
    i = L.i
    if i == 0: g.photo("tr1", L.q(0, 6), (.5, .5, 1), (.5, .5, 1.15)); g.place("1954년 가을", "리전시 TR-1", L.s(0) - .3)
    elif i == 1:
        g.photo("tr1", L.q(1, 6), (.5, .5, 1.15), (.5, .55, 1.3), .55)
        for k, (a, b) in enumerate((("4개", "트랜지스터"), ("49.95달러", "값"))): g.hd(a, 620 + k * 680, 400, 120, WHITE, "serif", "c", ease((L.s(1) - k * 1.7) / .6)); g.hd(b, 620 + k * 680, 560, 36, "#ffd98a", "body", "c", ease((L.s(1) - k * 1.7 - .2) / .6))
    elif i == 2:
        g.sky((0, "#24365e"), (.5, "#8a5a78"), (.8, "#f0a070")); g.rect(0, 190, W, 80, "#2a2430")
        for k in range(9): x = (k * 74 - t * 22) % 660 - 80; h = 50 + (k * 37) % 60; g.rect(x, 190 - h, 58, h, "#3a2f48"); [g.rect(x + 8 + a * 16, 198 - h + b * 16, 6, 7, "#ffd98a" if (a + b + k) % 3 else "#54466a") for a in range(3) for b in range(int(h / 18))]
        b = abs(sin(t * 5)) * 3; person(g, 200, 122 - b, t, False, 2, "#a83a4a", "#5a3a20", False); g.rrect(276, 168 - b, 18, 28, 3, CREAM, INK); g.oval(285, 176 - b, 6, 6, "#a83a4a")
        for k in range(4): q = (t * .5 + k * .25) % 1; x, y = 290 + q * 90, 158 - q * 70 + sin(t * 3 + k * 2) * 6; g.oval(x, y, 4, 3, AMBER); g.line([(x + 4, y), (x + 4, y - 13), (x + 9, y - 10)], AMBER, 2)
    else:
        bg(g, t, "#141008", "#1d170c")
        for k, (p, n) in enumerate((("shocknob", "윌리엄 쇼클리"), ("bard", "존 바딘"), ("brat", "월터 브래튼"))): portrait(g, p, 350 + k * 440, 200, L.s(3) - k * .5, 420); g.hd(n, 350 + k * 440 + 160, 660, 40, WHITE, "serif", "c", ease((L.s(3) - k * .5) / .6))
        g.hd("1956년 노벨 물리학상", PW / 2, 760, 60, "#ffd98a", "serif", "c", ease((L.s(3) - 1.8) / .6)); g.over = [o for o in g.over if not (o[0] == "text" and o[1].startswith("사진"))]; g.src("사진: 노벨 재단 (공공 영역)")


def close(g, t, L):
    i = L.i; bg(g, t)
    C = [("반도체", "전기가 흐르는 정도를\n사람이 바꾼다", SI), ("도핑", "원자를 조금 섞어\n전기를 나를 것을 만든다", AMBER), ("PN 접합", "한쪽으로만\n열리는 문", "#ff8fa3"), ("트랜지스터", "작은 신호가\n큰 전기를 여닫는다", E)]
    if i <= 4:
        g.hd("기록 정리", PW / 2, 130, 52, "#ffd98a", "serif", "c", ease(t / .6))
        for k, (a, b, c) in enumerate(C):
            q = ease(L.s(k + 1) / .5) if i > k else 0
            if q <= 0: continue
            x = 18 + k * 113; g.rrect(x, 62 + 8 * (1 - q), 105, 150, 5, "#152039", c if i == k + 1 else "#33456b", 2 if i == k + 1 else 1); cx, cy = x + 52, 106
            if k == 0: wire(g, t, cy, "semi", 6, x + 10, x + 96, 26)
            elif k == 1: ball(g, cx - 22, cy, 11, SI, "Si"); ball(g, cx + 6, cy, 11, AMBER, "P"); el(g, cx + 32 + sin(t * 4) * 3, cy - 10, 4)
            elif k == 2: g.rect(cx - 36, cy - 15, 36, 30, PT, INK); g.rect(cx, cy - 15, 36, 30, NT, INK); g.arrow(cx - 24, cy, cx + 24, cy, WHITE, 3)
            else: tcan(g, cx, cy - 8, SI, 1.3)
            tx(g, a, cx, 136, 46, kind="serif", a=q); [tx(g, r, cx, 160 + j * 13, 30, "#cdd6e6", a=q) for j, r in enumerate(b.split("\n"))]
    elif i == 5: g.pic = None; g.photo("first", L.q(5, 5), (.5, .5, 1.3), (.5, .5, 1.05), .1)
    elif i == 6:
        on = int(L.s(6) * 1.6) % 2
        for a in range(8):
            for b in range(4): v = (a * 7 + b * 5 + int(L.s(6) * 3) * 3) % 4 < 2; tx(g, "1" if v else "0", 72 + a * 48, 40 + b * 44, 96, mix(BG, "#ffd98a" if v else "#5f78a8", .9), kind="sub", a=ease((L.s(6) - .8 - a * .08) / .5))
    else: g.rect(0, 0, W, H, "#05070d"); g.hd("2부", PW / 2, 330, 60, "#ffd98a", "serif", "c", ease(L.s(7) / .5)); g.hd("스위치는 어떻게 계산하는가", PW / 2, 440, 90, WHITE, "serif", "c", ease((L.s(7) - .3) / .6))


SCENES = {"open": open_, "title": title, "today": today, "tube": tube, "bell": bell, "what": what, "silicon": silicon, "doping": doping, "ohl": ohl, "pn": pn, "team": team, "wedge": wedge, "junction": junction, "news": news, "teal": teal, "radio": radio, "close": close}
MOOD = {"open": "doubt", "title": "drive", "today": "record", "tube": "record", "bell": "record", "what": "record", "silicon": "record", "doping": "drive", "ohl": "doubt", "pn": "record", "team": "doubt", "wedge": "drive", "junction": "doubt", "news": "record", "teal": "drive", "radio": "dawn", "close": "dawn"}
HUSH = [("open", 3)]
EVENTS = [("open", 0, 0, "boom"), ("open", 3, .3, "snap"), ("open", 8, 0, "boom"), ("title", 0, -.8, "boom"), ("today", 3, 2, "snap"), ("tube", 3, .2, "boom"), ("tube", 5, .3, "snap"), ("bell", 5, 0, "boom"),
          ("what", 0, 0, "boom"), ("silicon", 0, 0, "boom"), ("doping", 0, 0, "boom"), ("doping", 1, 1, "ding"), ("doping", 7, 3.4, "boom"), ("ohl", 2, 1.2, "snap"), ("ohl", 3, 2.2, "snap"), ("ohl", 4, .1, "ding"), ("pn", 0, 0, "boom"), ("pn", 2, 1.5, "ding"), ("pn", 3, 1.2, "snap"),
          ("wedge", 0, 0, "boom"), ("wedge", 1, 3, "snap"), ("wedge", 4, 0, "ding"), ("junction", 2, 0, "boom"), ("junction", 4, 1.4, "ding"), ("news", 0, 0, "boom"), ("teal", 5, .3, "boom"), ("radio", 0, 0, "ding"), ("radio", 3, 1.8, "boom"),
          ("close", 1, 0, "ding"), ("close", 2, 0, "ding"), ("close", 3, 0, "ding"), ("close", 4, 0, "ding"), ("close", 7, 0, "boom")]


def thumb(g):
    g.photo("first", 0, (.5, .5, 1.0), dim=.12); g.over = []
    for k in range(48): g.bar(k * 24, 0, 24, 1080, INK, .92 * (1 - k / 48))
    g.hd("반도체 다큐 1부", 90, 130, 64, INK, "sub", shadow=False); g.over.insert(-1, ("bar", 66, 118, 470, 96, AMBER, 1))
    for k, (s, c) in enumerate((("모래가", WHITE), ("스위치가", "#ffd34d"), ("됐다", WHITE))): g.hd(s, 80, 290 + k * 230, 200, c, "sub")
