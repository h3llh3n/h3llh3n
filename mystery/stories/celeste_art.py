"""메리 셀레스트호 편 그림. 장면 함수(c, t, L): t 는 장면 시각, L 은 문장 시각"""
from ..film import *
from ..film import _map

NIGHT = ((0, "#0a141b"), (.45, "#1d3a43"), (.62, "#3d6468"), (1, "#0c1a20"))
DAWN = ((0, "#141a22"), (.4, "#3d4348"), (.6, "#9a7a5a"), (1, "#1a2024"))
STORM = ((0, "#070c10"), (.5, "#1a2b32"), (.65, "#2d444a"), (1, "#0a1418"))


def stamp(c, a, b, t, k=1.):
    """왼쪽 아래 날짜와 장소. 타자기처럼"""
    a, b = tr(a)[0], tr(b)[0]; n = int(max(0, t) * 14)
    line(c, [(110, 838), (110, 838 + 78 * ease(t * 2))], BLOOD, 5, k)
    text(c, a[:n], 134, 868, 40, BONE, k, "l", 8); text(c, b[:max(0, n - len(a))], 134, 912, 28, "#b9c4bd", k, "l", 8)


def tag(c, s, a=1.):
    s = tr(s)[0]; w = font(26).measureText(s)
    rect(c, W - 120 - w - 32, 146, w + 32, 44, "#000000", .55 * a, 4); c.drawRect(skia.Rect.MakeXYWH(W - 120 - w - 32, 146, w + 32, 44), stroke(AMBER, 1.5, .7 * a))
    text(c, s, W - 136, 177, 26, AMBER, a, "r")


def note(c, s, x, y, k, size=46, col=BONE, sub=None, align="c"):
    """화면 위 핵심 낱말"""
    if k <= 0: return
    text(c, s, x, y + 14 * (1 - ease(k)), size, col, ease(k), align, 12)
    if sub: text(c, sub, x, y + size * .95 + 14 * (1 - ease(k)), size * .5, "#b9c4bd", ease(k), align, 10)


def open(c, t, L):
    sky(c, t, NIGHT, (1390, 270, 46), 1)
    k = ease(L.q(3, 2.5))
    sea(c, t, 640, glint=1390, start=0)
    ship(c, lerp(1130, 1010, ease(t / 22)), 668 + 8 * sin(t * .8), lerp(.86, 1.14, ease(t / 22)), 5.5 * sin(t * .7) + 3, t, torn=True, rim="#7aa3a8")
    sea(c, t, 640, start=2)
    if L.s(3) > 0: rowboat(c, lerp(-150, 610, k), 812 + 7 * sin(t * 1.5), 1.05, 2 * sin(t * 1.3), 3, t=t)
    fog(c, t, 610, .55)
    stamp(c, "1872년 12월 4일", "대서양", t - .5, 1 - L.q(3, .8))
    if L.s(4) > -.05: deck(c, t, L, 4)


def _deck(c):
    vgrad(c, ((0, "#0b161c"), (.5, "#294850"), (.56, "#1a3037"), (1, "#05090c")))
    glow(c, 960, 500, 760, "#7fa9ac", .35)
    shape(c, [(760, 560), (1160, 560), (2050, 1080), (-130, 1080)], "#13222a")                    # 갑판 널
    for i in range(-14, 15): line(c, [(960 + i * 14, 560), (960 + i * 78, 1080)], "#05090c", 3, .7)
    for s in (-1, 1):
        line(c, [(960 + s * 205, 548), (960 + s * 1090, 990)], "#04070a", 34); line(c, [(960 + s * 205, 534), (960 + s * 1090, 968)], "#5d8086", 3, .6)
        for i in range(7):
            u = (i / 6) ** 1.7; line(c, [(960 + s * lerp(215, 1000, u), lerp(550, 930, u)), (960 + s * lerp(215, 1000, u), lerp(585, 1040, u))], "#04070a", lerp(6, 26, u))
    rect(c, 820, 470, 280, 150, "#060b0f"); line(c, [(806, 470), (1114, 470)], "#5d8086", 5, .7)  # 선실 지붕과 열린 문
    rect(c, 918, 498, 84, 122, "#000000"); shape(c, [(1002, 498), (1048, 512), (1048, 640), (1002, 620)], "#0f1d23")
    line(c, [(960, 0), (960, 470)], "#04070a", 34); line(c, [(977, 0), (977, 470)], "#5d8086", 3, .5)


def deck(c, t, L, i):
    k = L.s(i)
    c.save(); z = 1.02 + .035 * k; c.translate(960, 540); c.scale(z, z); c.rotate(1.6 * sin(t * .7)); c.translate(-960, -540)
    put(c, layer(_deck))
    a = 1.6 * sin(t * 1.1)                                       # 혼자 도는 타륜과 흔들리는 밧줄
    c.save(); c.translate(590, 690); c.rotate(24 * sin(t * .6)); p = stroke("#04070a", 15); c.drawCircle(0, 0, 82, p); c.drawCircle(0, 0, 82, stroke("#5d8086", 2, .7))
    for j in range(8): c.drawLine(0, 0, 118 * cos(j * TAU / 8), 118 * sin(j * TAU / 8), stroke("#04070a", 9))
    c.restore()
    line(c, smooth([(1290, 100), (1296 + 30 * a, 330), (1288 + 60 * a, 520), (1300 + 80 * a, 640)]), "#04070a", 8)
    c.restore()
    fog(c, t, 600, .8)


def title(c, t, L):
    c.clear(rgb("#030507").toColor())
    glow(c, 960, 560, 900, "#2c5560", .42 + .05 * sin(t))
    fog(c, t, 620, .5)
    k = ease(L.q(0, 1.4))
    text(c, "기묘한 기록", 960, 480, 128, BONE, k, "c", 24, 26 - 12 * k)
    line(c, [(960 - 330 * k, 540), (960 + 330 * k, 540)], BLOOD, 3)
    a = ease(L.q(1, 1.2))
    text(c, "첫 번째 이야기", 960, 612, 34, AMBER, k, "c", 10, 8)
    text(c, "유령선 메리 셀레스트호", 960, 704, 66, BONE, a, "c", 18, 4)


def _harbor(c):
    vgrad(c, DAWN); glow(c, 1380, 610, 620, "#e2a24a", .55)
    r = np.random.default_rng(3)
    for d, col, y in ((0, "#4a4a4a", 610), (1, "#2a2e32", 632)):                                 # 멀리 있는 건물과 돛대
        for x in range(-20, W, 74 + 30 * d):
            h = r.uniform(40, 130) * (1 + .4 * d); rect(c, x, y - h, 70 + 28 * d, h + 60, col)
            for _ in range(3 * d):
                if r.random() < .5: rect(c, x + r.uniform(8, 80), y - h + r.uniform(12, h), 7, 11, AMBER, .75)
        for _ in range(9):
            x = r.uniform(0, W); h = r.uniform(170, 330); line(c, [(x, y), (x, y - h)], col, 4)
            for v in (.4, .62, .84): line(c, [(x - 44 * (1.2 - v), y - h * v), (x + 44 * (1.2 - v), y - h * v)], col, 3)


def dock(c, t, L):
    put(c, layer(_harbor), 0, 0)
    sea(c, t, 650, ("#3f4a4c", "#263236", "#141d21", "#0a1013"), 7, glint=1380)
    k = ease(L.s(1) / 11)
    ship(c, lerp(840, 1240, k), 690 + 4 * sin(t), lerp(1.12, .92, k), 1.2 * sin(t * .8), t, rim="#c79a62", sails=ease(L.q(1, 3)), lamp=True, sail="#3b3a37")
    sea(c, t, 650, ("#3f4a4c", "#263236", "#141d21", "#0a1013"), 7, start=2)
    shape(c, [(-10, 872), (700, 872), (740, 1090), (-10, 1090)], "#07090b"); line(c, [(-10, 872), (700, 872)], "#c79a62", 3, .6)   # 부두
    line(c, [(180, 872), (180, 520)], "#07090b", 12); glow(c, 180, 505, 210, AMBER, .75); rect(c, 162, 478, 36, 48, "#ffdf9c", .95, 6)
    for x, h, kind in ((330, 270, "man"), (440, 250, "woman"), (560, 262, "man")): person(c, x, 874, h, kind, side=-1, rim="#c79a62")
    stamp(c, "1872년 11월 7일", "미국 뉴욕 항구", L.s(0) - .3 if L.i < 2 else 9, 1 - L.q(2, .8))
    if L.s(2) > 0:                                                                                # 목적지 작은 지도
        a = ease(L.q(2, .8)) * (1 - L.q(3, .7))
        c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * a)); c.save(); c.clipRect(skia.Rect(240, 190, 1000, 560)); c.translate(-340, -165); v = (-32, 41, 7.4)
        put(c, layer(_map, *v)); e = route(c, v, ((-74, 40.7), (-50, 40), (-25, 37.4), (-9, 36), (-3, 36.2), (4, 40), (8.9, 44.3)), L.q(2, 2.2)); c.drawCircle(*e, 9, fill(BONE)); c.restore()
        c.drawRect(skia.Rect(240, 190, 1000, 560), stroke(BONE, 2, .6)); text(c, "뉴욕", 306, 396, 28, BONE, 1, "c", 6); text(c, "제노바", 912, 318, 28, BONE, 1, "c", 6); c.restore()
    if L.s(3) > 0: note(c, "벤저민 브리그스", 1500, 300, L.q(3, 1), 60, sub="메리 셀레스트호 선장")


def _parlor(c):
    vgrad(c, ((0, "#0d0b0a"), (.6, "#241a13"), (1, "#0a0706"))); glow(c, 960, 470, 860, "#b9782f", .5)
    for x in range(0, W, 120): line(c, [(x, 100), (x, 800)], "#0a0706", 3, .5)
    c.drawCircle(960, 420, 196, fill("#0a0706")); vgrad(c, ((0, "#24444d"), (1, "#0d1c22")), 240, 600, 0, 0)
    c.save(); q = skia.Path(); q.addCircle(960, 420, 172); c.clipPath(q, True); vgrad(c, ((0, "#476a70"), (.55, "#8a9a8a"), (.56, "#1c3a42"), (1, "#0c1a20")), 248, 592); c.restore()
    c.drawCircle(960, 420, 180, stroke("#c79a62", 5, .5)); rect(c, 0, 850, W, 240, "#070504"); line(c, [(0, 850), (W, 850)], "#c79a62", 2, .35)


def family(c, t, L):
    put(c, layer(_parlor)); sw = 5 * sin(t * .9)
    glow(c, 960 + sw * 8, 260, 420 + 12 * sin(t * 8), AMBER, .35)
    a = 1 - ease(L.q(3, 3.2))                                                                      # 가족의 모습이 천천히 지워진다
    crew = ease(L.q(1, 1.6))
    if crew:
        for i in range(7):
            x = (190, 330, 470, 610, 1330, 1480, 1640)[i]; person(c, x, 856, 320 + 14 * (i % 3), "man", col="#0d0906", rim="#7a5a36", side=1 if x < 960 else -1, a=ease(crew * 3 - i * .3) * a)
    for x, h, kind, s, i in ((820, 420, "man", 1, 0), (1110, 390, "woman", -1, 0), (965, 235, "child", 1, 0)): person(c, x, 872, h, kind, side=s, a=ease((t - i) / .9) * a, col="#080504")
    for i, (x, s) in enumerate(((820, "벤저민"), (965, "소피아"), (1110, "세라"))): note(c, s, x, 916, min(L.q(0, 1.2), a), 30, AMBER)
    if L.i == 1: note(c, "10명", 1480, 350, L.q(1, 1) * (1 - L.q(2, .5)), 96, BONE)
    if L.s(2) > 0: person(c, 1790, 864, 268, "man", col="#0d0906", rim="#5d8086", side=-1, a=.75 * L.q(2, 1) * a); note(c, "아들 아서", 1760, 916, min(L.q(2, 1), a), 28, "#9fc4c8")


def barrel(c, x, y, s, lit=1., empty=False, a=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = smooth([(-46, -66), (-60, 0), (-46, 66), (46, 66), (60, 0), (46, -66)], n=6)
    c.drawPath(poly(b), fill(mix("#120c08", "#7a4d25", lit * .8) if not empty else mix("#120c08", "#5d8086", .55), a))
    for u in (-30, -10, 12, 32): line(c, [(u * .8, -65), (u * 1.2, 0), (u * .8, 65)], "#120a05", 2, .7 * a)
    for v, w in ((-44, 52), (-18, 58), (18, 58), (44, 52)): line(c, [(-w, v), (w, v)], mix("#0a0806", "#9a8a72", lit * .5), 6, a)
    c.drawOval(skia.Rect(-46, -76, 46, -56), fill(mix("#0c0805", "#a06a35", lit * .7) if not empty else "#000000", a)); c.restore()


def _hold(c, lit):
    vgrad(c, ((0, "#060504"), (.5, "#150e08"), (1, "#040302")))
    for i in range(9): x = 960 + (i - 4) * 250; line(c, [(960 + (i - 4) * 120, 130), (x, 420), (960 + (i - 4) * 262, 1000)], "#0a0705", 34)
    r = np.random.default_rng(2)
    for row in range(5):
        s = .62 + row * .24; n = int(26 / s / 1.6)
        for i in range(-n, n + 1):
            x = 960 + i * 122 * s + (row % 2) * 60 * s; y = 380 + row * 118 + row * row * 9
            if -120 < x < W + 120: barrel(c, x, y, s, lit * max(.12, 1 - abs(x - 960) / 1050) * r.uniform(.75, 1))


def hold(c, t, L):
    c.save(); z = 1.06 + t * .006; c.translate(960, 560); c.scale(z, z); c.translate(-960, -560); put(c, layer(_hold, 1.)); c.restore()
    x = 960 + 190 * sin(t * .9); red = L.q(3, 1.5)
    glow(c, x, 300, 820 + 20 * sin(t * 11), mix(AMBER, "#c23a1d", red), .62); line(c, [(960, 100), (x, 268)], "#040302", 5); rect(c, x - 20, 268, 40, 56, "#ffe2a6", 1, 8); c.drawRect(skia.Rect(x - 22, 266, x + 22, 326), stroke("#040302", 6))
    n = int(1701 * ease(L.q(0, 2.6)))
    note(c, f"{n:,}통", 960, 560, L.q(0, .5) * (1 - L.q(1, .5)), 150)
    note(c, "공업용 알코올", 960, 560, L.q(1, .8) * (1 - L.q(2, .5)), 100, AMBER)
    if L.i == 2:                                                                                  # 불꽃 하나
        k = L.q(2, .8); f = 1 + .12 * sin(t * 17)
        glow(c, 960, 520, 360 * f, "#e2702a", .9 * k); shape(c, smooth([(960, 400 - 40 * f), (1012, 520), (995, 590), (960, 608), (925, 590), (908, 520)], True), "#f3a53c", k, 6); shape(c, smooth([(960, 480), (985, 550), (960, 598), (935, 550)], True), "#fff0c0", k, 4)


VA = (-38, 38.5, 17)
NY, SM, FOUND, GIB = (-74, 40.7), (-25.1, 37.0), (-17.7, 38.3), (-5.4, 36.1)


def map(c, t, L):
    k = ease(L.s(1) / 6); v0, v1 = VA, (-21.5, 37.6, 58)
    z = lerp(1, v1[2] / v0[2], k); c.save()
    fx, fy = (float(q) for q in proj(v0, v1[0], v1[1])); c.translate(960, 540); c.scale(z, z); c.translate(-lerp(960, fx, k), -lerp(540, fy, k))
    put(c, layer(_map, *v0)); c.restore()
    if k > .3: 
        c.save(); s = z / (v1[2] / v0[2]); c.translate(960 + (fx - lerp(960, fx, k)) * z, 540 + (fy - lerp(540, fy, k)) * z); c.scale(s, s); c.translate(-960, -540); put(c, layer(_map, *v1), a=ease((k - .35) / .3)); c.restore()
    py = lerp(540, fy, k)
    P = lambda q: tuple(float(u) for u in (960 + (float(proj(v0, *q)[0]) - lerp(960, fx, k)) * z, 540 + (float(proj(v0, *q)[1]) - py) * z))
    path = smooth([P(q) for q in (NY, (-58, 39.8), (-42, 38), SM)], n=22)
    n = int(len(path) * ease(t / 3.2)); 
    if n > 1: line(c, path[:n], AMBER, 14, .25, 8); line(c, path[:n], AMBER, 5)
    x, y = P(FOUND); pin(c, x, y, t, k=L.q(0, 1.6))
    a = ease((k - .6) / .3)
    if k < .5: note(c, "뉴욕", *(np.add(P(NY), (20, 58))), 1 - k * 2, 34)
    if a > 0:
        q = P(SM); c.drawCircle(*q, 9, fill(AMBER, a)); text(c, "아조레스 제도 산타마리아섬", q[0] - 10, q[1] + 58, 32, BONE, a, "c", 8); text(c, "발견된 곳", x, y - 40, 38, "#f08a78", a, "c", 8)
        m = L.q(1, 5) * a; line(c, [q, (lerp(q[0], x, m), lerp(q[1], y, m))], BONE, 3, a); text(c, "약 640km", (q[0] + x) / 2, (q[1] + y) / 2 - 34, 46, BONE, ease(L.q(1, 5) * 3 - 1.8) * a, "c", 10)
    stamp(c, "1872년 12월 4일", "데이 그라티아호가 발견", L.s(0) - .3 if L.i < 1 else 9, 1 - L.q(1, .8))
    if L.s(2) > .2: b = ease((L.s(2) - L.d(2) + 1.1) / 1.1); c.drawRect(skia.Rect(0, 0, W, H), fill("#000000", b))


def _cabin(c):
    vgrad(c, ((0, "#0a1115"), (.6, "#1a2a30"), (1, "#070c0f"))); glow(c, 520, 380, 760, "#6f9aa0", .5)
    for y in range(150, 760, 66): line(c, [(0, y), (W, y)], "#070c0f", 3, .6)
    for x in (330, 700):
        c.drawCircle(x, 350, 104, fill("#05090b")); c.save(); q = skia.Path(); q.addCircle(x, 350, 86); c.clipPath(q, True); vgrad(c, ((0, "#7fa3a6"), (.6, "#a9bfb8"), (.61, "#2f5058"), (1, "#16282e")), 264, 436); c.restore(); c.drawCircle(x, 350, 92, stroke("#8aa9aa", 3, .6))
    rect(c, 0, 760, W, 340, "#06090b"); line(c, [(0, 760), (W, 760)], "#5d8086", 2, .5)
    rect(c, 90, 640, 560, 150, "#0b1317", 1, 8); shape(c, smooth([(100, 640), (180, 604), (330, 622), (470, 600), (640, 640), (640, 690), (100, 690)], True), "#33484e")  # 침대와 이불
    line(c, [(880, 250), (1180, 250)], "#05090b", 8)                                                                                                         # 옷걸이의 옷
    for x, col in ((930, "#22343a"), (1030, "#1a282d"), (1125, "#2a3b40")): shape(c, smooth([(x - 10, 256), (x - 52, 300), (x - 44, 510), (x + 44, 510), (x + 52, 300), (x + 10, 256)], True), col)
    rect(c, 820, 660, 420, 22, "#0a1013"); line(c, [(850, 680), (850, 800)], "#0a1013", 16); line(c, [(1210, 680), (1210, 800)], "#0a1013", 16); line(c, [(820, 660), (1240, 660)], "#8aa9aa", 2, .6)
    line(c, smooth([(960, 652), (1000, 650), (1030, 640), (1046, 622)]), "#6b4526", 9); shape(c, smooth([(1032, 628), (1060, 626), (1058, 652), (1038, 654)], True), "#7d522d")      # 담뱃대
    c.drawOval(skia.Rect(1100, 634, 1180, 656), fill("#2b3d43"))


CHECK = (("옷과 담뱃대", "그대로", 1), ("식량과 물", "넉넉함", 2), ("선체", "항해 가능", 3), ("구명정", "사라짐", 4), ("항해 도구", "사라짐", 4))


def cabin(c, t, L):
    c.save(); c.translate(960, 540); z = 1.05 + .004 * t; c.scale(z, z); c.rotate(1.2 * sin(t * .7)); c.translate(-960 - 14 * sin(t * .35), -540)
    put(c, layer(_cabin))
    x = 420 + 380 * (.5 + .5 * sin(t * .5)); glow(c, x, 560, 460, AMBER, .30)
    b = 962 - 86 * ease(L.q(3, 2.5)); w = np.arange(-60, W + 80, 30.)                             # 바닥에 찬 물
    if L.s(3) > 0: shape(c, [*zip(w, b + wave_y(w, t * 1.5, 7, 1.6)), (W + 80, 1150), (-60, 1150)], "#2c5560", .8); line(c, list(zip(w, b + wave_y(w, t * 1.5, 7, 1.6))), "#a9cdd0", 3, .5)
    c.restore()
    k = ease(L.q(1, .8)) * (1 - ease(L.q(5, .8)))
    if k > 0:
        rect(c, 1320, 236, 480, 560, "#000000", .58 * k, 4); text(c, "발견된 상태", 1360, 296, 34, AMBER, k, "l"); line(c, [(1360, 318), (1760, 318)], AMBER, 2, .6 * k)
        for j, (n, v, i) in enumerate(CHECK):
            a = ease((L.s(i) - .5 - (j == 4) * 1.7) / .5) * k; y = 392 + j * 88; gone = i == 4
            text(c, n, 1360, y, 38, BONE, a, "l"); text(c, v, 1760, y, 38, "#f0705c" if gone else "#9fc4a8", a, "r")
    if L.s(5) > -.02:                                                                             # 열린 문과 빈 침대로 다가간다
        a = ease(L.q(5, 1)); c.save(); c.drawRect(skia.Rect(0, 0, W, H), fill("#000000", .5 * a)); z = 1 + .03 * L.s(5); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540)
        rect(c, 1330, 200, 300, 640, "#000000", a); shape(c, [(1330, 200), (1200, 236), (1200, 890), (1330, 840)], "#16262c", a); line(c, [(1330, 200), (1630, 200), (1630, 840)], "#8aa9aa", 4, .6 * a); glow(c, 1480, 500, 260, "#6f9aa0", .35 * a); c.restore()


WRITE = ((), (), ("11월 25일", "산타마리아섬 부근"))      # 앞쪽 기록은 내용을 지어내지 않고, 읽을 수 없는 필기로만 그린다


def _book(c):
    vgrad(c, ((0, "#0b0806"), (1, "#050403"))); glow(c, 960, 480, 1000, "#a8682c", .5)
    c.save(); c.translate(960, 560); c.rotate(-2)
    rect(c, -800, -400, 1600, 850, "#000000", .6, 10, 24); rect(c, -770, -390, 1540, 800, "#2a1a10", 1, 10)
    for s in (-1, 1):
        shape(c, smooth([(s * 4, -350), (s * 380, -376), (s * 745, -362)], n=8).tolist() + smooth([(s * 745, 372), (s * 380, 362), (s * 4, 386)], n=8).tolist(), "#d9c7a0")
        for i in range(9): line(c, [(s * 60, -250 + i * 66), (s * 700, -256 + i * 66)], "#8a7350", 1.6, .55)
    for i in range(26): rect(c, -i * 2.2, -350, 2.2, 734, "#3a2614", .32 * (1 - i / 26)); rect(c, i * 2.2, -350, 2.2, 734, "#3a2614", .32 * (1 - i / 26))
    text(c, "항해 기록", -380, -285, 40, "#4a321c"); c.restore()


def log(c, t, L):
    k = ease(L.s(1) / 4); far = ease(L.q(4, 1.2)); c.save(); z = 1 + .22 * k; c.translate(960, 540); c.scale(z, z); c.translate(-960 + 250 * k - 520 * ease(L.q(3, 2)) * 1, -540 + 10 * k)
    put(c, layer(_book)); c.save(); c.translate(960, 560); c.rotate(-2)
    for i in range(2):
        for a, b in ((-700, -520), (-480, -330), (-300, -90 - 110 * i)):
            x = np.arange(a, b, 4.); u = x + 300 * i; line(c, list(zip(x, -210 + i * 132 + 13 * np.sin(u / 7) * np.sin(u / 23) + 6 * np.sin(u / 4.1))), "#3a2818", 3.4, .8)
    for i, (d, s) in list(enumerate(WRITE))[2:]:
        n = int(max(0, (L.s(1) + .1) * 16))
        q = (tr(d)[0] + "   " + tr(s)[0])[:n]; text(c, q, -700, -196 + i * 132, 44, "#7a1c14" if i == 2 else "#3a2818", 1, "l")
    if L.s(1) > 1.2: u = L.q(1, 2.4); line(c, [(-705, 92), (-705 + 300 * ease((L.s(1) - 1.2) / .8), 88)], BLOOD, 6, .9)
    c.restore(); c.restore()
    glow(c, 330, 250, 520 + 18 * sin(t * 9), AMBER, .35)
    if L.i == 3: note(c, "기록 없음", 1230, 590, L.q(3, 1.2), 64, "#7a1c14")
    if far > 0:
        c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * far)); empty(c, t, L.s(4)); c.restore()
        d = 25 + min(9, max(0, int(L.s(4) * 3.6))); note(c, f"12월 {d - 30}일" if d > 30 else f"11월 {d}일", 960, 300, far, 76, sub="기록이 끊긴 뒤")


def empty(c, t, s):
    sky(c, t, NIGHT, (520, 260, 38), 4); sea(c, t, 660, glint=520); ship(c, 1180 + s * 5, 690, .72, 6 * sin(t * .7), t, torn=True); sea(c, t, 660, start=2); fog(c, t, 640, .9)


def _court(c):
    vgrad(c, ((0, "#17110b"), (.55, "#3b2a1a"), (1, "#0a0705"))); glow(c, 960, 300, 900, "#d39a4a", .55)
    for x in (150, 480, 1440, 1770):
        rect(c, x - 56, 130, 112, 760, "#1c130c"); 
        for u in (-34, -12, 12, 34): line(c, [(x + u, 170), (x + u, 860)], "#0c0805", 5, .7)
        rect(c, x - 78, 120, 156, 40, "#2a1c11")
    shape(c, [(760, 130), (1160, 130), (1160, 470), (960, 400), (760, 470)], "#e0b870", .16)
    rect(c, 640, 640, 640, 260, "#0c0805"); rect(c, 610, 616, 700, 34, "#1a110a"); line(c, [(610, 616), (1310, 616)], "#d39a4a", 3, .6)
    rect(c, 0, 880, W, 220, "#080504")


def court(c, t, L):
    c.save(); z = 1.03 + .006 * t; c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    put(c, layer(_court)); person(c, 960, 860, 470, "man", rim="#d39a4a", arm=ease(L.q(1, 1.4))); rect(c, 640, 650, 640, 260, "#0c0805")
    for i, x in enumerate((180, 420, 700, 1240, 1500, 1760)): person(c, x, 1090, 400 + 16 * (i % 2), "man", col="#040302", rim="#6a4a26", side=1 if x < 960 else -1)
    c.restore()
    stamp(c, "1872년 12월", "지브롤터 해사 법정", L.s(0) - .2 if L.i < 1 else 9, 1 - L.q(1, .7))
    note(c, "살인 사건?", 960, 250, L.q(1, 1.4) * (1 - L.q(2, .5)), 66, "#f0705c", sub="검찰총장의 의심")
    k = ease(L.q(2, .9)) * (1 - ease(L.q(5, .7)))
    if k > 0:
        c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * k)); vgrad(c, ((0, "#0b0a0a"), (1, "#030303"))); glow(c, 960, 520, 860, "#8d9a9c", .4)
        z = 1 + .03 * L.s(2); c.save(); c.translate(960, 540); c.scale(z, z); c.rotate(-9)
        shape(c, [(-640, -16), (470, -30), (640, 6), (470, 28), (-640, 20)], "#8c999c"); shape(c, [(-640, 2), (640, 6), (470, 28), (-640, 20)], "#56636a"); line(c, [(-640, -16), (470, -30), (640, 6)], "#e6eeee", 3, .8)
        rect(c, -676, -84, 34, 172, "#6b5a38", 1, 12); rect(c, -880, -26, 208, 54, "#2a1a10", 1, 20)
        rust = ease(L.q(4, 2)); col = mix("#8c1410", "#a8622a", rust); r = np.random.default_rng(4)
        for _ in range(60):
            u = r.normal(120, 190); q = r.uniform(3, 26); c.drawOval(skia.Rect.MakeXYWH(u, r.uniform(-20, 12), q * 1.6, q * .6), fill(col, .62))
        c.restore(); note(c, "피?", 960, 300, L.q(3, .5) * (1 - L.q(4, .4)), 130, "#d8281e"); note(c, "녹", 960, 300, L.q(4, 2.2) if L.s(4) > 1.4 else 0, 130, "#d8925a"); c.restore()
    if L.s(5) > .6: note(c, "증거 없음", 960, 300, (L.s(5) - .6) / .9, 100)


def _table(c):
    vgrad(c, ((0, "#0b0a0a"), (.6, "#1d1712"), (1, "#050403"))); glow(c, 860, 420, 820, "#b9782f", .45)
    c.drawOval(skia.Rect(140, 640, 1780, 1180), fill("#2b1b10")); c.drawOval(skia.Rect(140, 640, 1780, 1180), stroke("#c79a62", 3, .4))


def legend(c, t, L):
    put(c, layer(_table)); a = 1 - ease(L.q(3, 1))
    if a > 0:
        c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * a)); fade = ease(L.q(2, 2.2)); c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * (1 - .72 * fade)))
        c.drawOval(skia.Rect(690, 720, 1230, 850), fill("#cfc4ac")); c.drawOval(skia.Rect(770, 736, 1150, 824), fill("#a89c84"))
        shape(c, smooth([(780, 520), (800, 690), (880, 776), (1040, 776), (1120, 690), (1140, 520)], n=8), "#e4dac4"); c.drawOval(skia.Rect(780, 484, 1140, 556), fill("#d3c8b0")); c.drawOval(skia.Rect(800, 494, 1120, 548), fill("#5a2f14"))
        line(c, smooth([(1130, 560), (1226, 566), (1212, 676), (1098, 690)]), "#e4dac4", 24)
        for i in range(4):                                                                         # 피어오르는 김
            y = np.linspace(480, 210, 16); u = (480 - y) / 270; line(c, smooth(np.stack([860 + i * 66 + 34 * u * np.sin(u * 7 - t * 1.7 + i), y], 1), n=4), "#dfe6e0", 20, .17 * (1 - fade), 14)
        c.restore(); note(c, "“찻잔이 아직 따뜻했다”", 960, 250, L.q(1, 1) if L.i == 1 else 0, 60)
        if L.s(2) > .8: note(c, "확인되지 않음", 960, 440, (L.s(2) - .8) / .5, 96, "#f0705c")
        c.restore()
    if L.s(3) > 0:
        k = ease(L.q(3, 1)); c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * k)); c.save(); c.translate(700, 530); c.rotate(-5 + t * .06); rect(c, -270, -350, 560, 760, "#000000", .6, 8, 22); rect(c, -290, -370, 560, 740, "#d6c499", 1, 4)
        c.drawRect(skia.Rect(-262, -342, 242, 342), stroke("#4a321c", 3)); text(c, "소설", -10, -262, 34, "#7a1c14"); text(c, "하버쿡 젭슨의", -10, -170, 58, "#3a2414"); text(c, "증언", -10, -96, 58, "#3a2414"); c.save(); c.scale(.42, .42); ship(c, -30, 420, 1.0, 4, t, col="#3a2414", rim="#6a4a26", sail="#a88f62"); line(c, [(-420, 440), (400, 440)], "#3a2414", 6); c.restore(); text(c, "1884", -10, 306, 36, "#4a321c"); c.restore()
        person(c, 1400, 930, 560, "man", col="#070504", rim=AMBER, side=-1, a=ease(L.q(3, 2))); c.restore()
        note(c, "아서 코넌 도일", 1400, 236, L.q(4, 1.2) * (1 - L.q(5, .5)), 58, sub="『셜록 홈스』를 쓰기 전의 젊은 작가")
        note(c, "소설 → 사실?", 1400, 236, L.q(5, 1), 64, "#f0705c")


def vapor(c, t, L):
    ex = L.s(5) - .1; put(c, layer(_hold, .55)); glow(c, 960, 420, 760, "#5f8a90", .35)
    note(c, "단서 1", 960, 260, L.q(1, .8) * (1 - L.q(2, .5)), 90, AMBER, sub="알코올 통")
    if L.s(2) > -.1 and L.s(4) < .8:
        a = ease(L.q(2, .8)) * (1 - ease(L.q(4, .8)))
        for i in range(9):
            q = ease((L.s(2) - .3 - i * .22) / .5) * a; x, y = 560 + (i % 5) * 200 + (i // 5) * 100, 520 + (i // 5) * 210; glow(c, x, y, 160, "#9fc4c8", .5 * q); barrel(c, x, y, 1.15, 1, True, q)
            if L.s(3) > 0:
                for j in range(3): u = (t * .35 + j / 3 + i * .13) % 1; c.drawCircle(x + 30 * sin(u * 6 + i), y - 70 - u * 260, 26 + 60 * u, fill("#b7d6c8", .22 * (1 - u) * L.q(3, 1) * a, 18))
        note(c, "빈 통 9개", 960, 300, L.q(2, 1.2) * a * (1 - L.q(3, .5)), 84); note(c, "증기 폭발?", 960, 300, L.q(3, 1) * a, 90, "#f0905c"); tag(c, "가설", a * L.q(3, .5))
    if L.s(4) > 0:                                                                                 # 실험실 모형과 불길
        a = ease(L.q(4, .8)); c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * a)); vgrad(c, ((0, "#0a1216"), (.7, "#1a2c33"), (.71, "#0b1215"), (1, "#050809"))); glow(c, 960, 480, 700, "#8fb0b3", .35)
        rect(c, 560, 470, 800, 300, "#0b1418", 1, 6); rect(c, 586, 496, 748, 248, "#15262c")
        for i in range(8): barrel(c, 650 + i * 90, 690, .62, .8)
        if ex > 0:
            u = ease(ex / .35) * (1 - ease((ex - 1.1) / 1.2)); f = 1 + .08 * sin(t * 31)
            if ex < .16: c.drawRect(skia.Rect(0, 0, W, H), fill("#fff2d0", .85 * (1 - ex / .16)))
            glow(c, 960, 520, 1000 * f, "#ff8a2a", .95 * u); r = np.random.default_rng(int(t * 14))
            for _ in range(26): x = r.uniform(600, 1320); h = r.uniform(120, 420) * u; shape(c, smooth([(x - 60, 740), (x - 40, 740 - h * .6), (x + r.uniform(-30, 30), 740 - h), (x + 40, 740 - h * .6), (x + 60, 740)], n=5), r.choice(["#ffb347", "#ff7a1f", "#ffe08a"]), .5 * u, 9)
        c.drawRect(skia.Rect(560, 470, 1360, 770), stroke("#8fb0b3", 4, .8)); c.restore()
        stamp(c, "2006년", "영국 런던, 모형 실험", L.s(4) - .3, a * (1 - L.q(6, .6)))
        if ex > 2.2: note(c, "그을음 없음", 960, 330, (ex - 2.2) / .7 * (1 - L.q(6, .5)), 84)
        note(c, "흔적 없는 폭발", 960, 330, L.q(6, 1.2), 100, "#f0705c"); tag(c, "가설", a)


def _pump(c):
    vgrad(c, ((0, "#0a1114"), (.6, "#1b2a2e"), (1, "#070b0d"))); glow(c, 620, 440, 740, "#7f9a98", .45)
    for x in range(0, W, 150): line(c, [(x, 100), (x - 30, 800)], "#070b0d", 4, .6)
    rect(c, 0, 800, W, 300, "#070b0d"); line(c, [(0, 800), (W, 800)], "#7f9a98", 2, .4)


def pump(c, t, L):
    put(c, layer(_pump)); a = 1 - ease(L.q(3, .9))
    note(c, "단서 2", 1330, 330, L.q(0, .8) * (1 - L.q(1, .5)), 90, AMBER, sub="펌프")
    if a > 0:
        c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * a)); d = ease(L.q(1, 2)); X = 620                              # 펌프가 부품으로 나뉜다
        rect(c, X - 52, 430, 104, 420, "#5a4a34", 1, 10); rect(c, X - 60, 470, 120, 20, "#2a2118"); rect(c, X - 60, 760, 120, 20, "#2a2118"); line(c, [(X - 46, 440), (X - 46, 840)], "#c9b489", 3, .5)
        c.save(); c.translate(0, -120 * d); c.rotate(-10 * d, X, 420); line(c, [(X, 440), (X, 260)], "#8a979a", 14); line(c, [(X - 20, 270), (X + 240, 214)], "#5a4a34", 20); c.restore()
        c.save(); c.translate(250 * d, 360 * d); c.rotate(70 * d, X, 430); c.drawOval(skia.Rect(X - 50, 408, X + 50, 452), fill("#8a979a")); c.restore()
        for i in range(4 * (d > 0)): c.drawCircle(X - 150 - 60 * i * d, 850 - 6 * i, 14, fill("#8a979a", d))
        if L.s(2) > 0:
            k = ease(L.q(2, .8)); rect(c, 1180, 250, 320, 560, "#0d1a1f", k, 8); y = 560 + 60 * sin(t * 1.3); w = np.arange(1184, 1500, 12.); shape(c, [*zip(w, y + 8 * np.sin(w / 40 + t * 2)), (1496, 806), (1184, 806)], "#3c727e", .9 * k); c.drawRect(skia.Rect(1180, 250, 1500, 810), stroke("#a9cdd0", 4, .7 * k))
            text(c, "?", 1340, 520 + 14 * sin(t * 1.3), 220, BONE, k, "c", 14)
        c.restore()
    if L.s(3) > 0:
        k = ease(L.q(3, .9)); e = ease(L.q(4, 1)); c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * k * (1 - ease(L.q(5, 1))))); v = (-26.5, 37.5, 250); put(c, layer(_map, *v))
        A, B = P2(v, (-25.4, 37.15)), P2(v, (-27.6, 37.35)); c.drawCircle(*A, 12, fill(AMBER)); text(c, "선장이 계산한 위치", A[0], A[1] + 62, 34, AMBER, 1, "c", 8)
        if e > 0: line(c, [A, (lerp(A[0], B[0], e), lerp(A[1], B[1], e))], BONE, 4); pin(c, *B, t, k=e); text(c, "실제 위치 (추정)", B[0], B[1] + 62, 34, "#f08a78", e, "c", 8); text(c, "약 190km", (A[0] + B[0]) / 2, min(A[1], B[1]) - 46, 60, BONE, e, "c", 10)
        x, y = 1500, 330; c.drawCircle(x, y, 122, fill("#0b0806")); c.drawCircle(x, y, 108, fill("#d9c7a0")); c.drawCircle(x, y, 116, stroke("#c79a62", 10))
        for i in range(12): u = i * TAU / 12; c.drawLine(x + 88 * cos(u), y + 88 * sin(u), x + 100 * cos(u), y + 100 * sin(u), stroke("#3a2818", 5))
        for r, w, u in ((58, 9, t * .25 - 2), (84, 6, t * 1.6 + .25 * sin(t * 9))): c.drawLine(x, y, x + r * cos(u), y + r * sin(u), stroke("#3a2818", w))
        c.restore(); tag(c, "추정", k)
    if L.s(5) > 0:
        k = ease(L.q(5, 1)); c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * k)); sky(c, t, STORM, None, 7); sea(c, t, 640, amp=26); person(c, 760, 1010, 640, "man", rim="#9fc4c8"); line(c, [(-20, 900), (W + 20, 930)], "#04070a", 40); line(c, [(-20, 880), (W + 20, 910)], "#5d8086", 3, .6)
        shape(c, smooth([(1240, 652), (1330, 606), (1440, 582), (1540, 610), (1660, 652)]), "#0c171c"); rain(c, t); c.restore(); tag(c, "추정", k)


def P2(v, q): return tuple(float(u) for u in proj(v, *q))


def boat(c, t, L):
    s = L.s(2); d = ease(s / 7); k3 = ease(L.s(3) / 5); sky(c, t, STORM, None, 8, ca=.4); A = 22 + 14 * d
    sea(c, t, 620, amp=A)
    sx, sy = lerp(1230, 1720, d) + 60 * k3, lerp(672, 640, d); ss = lerp(1.06, .42, d); ship(c, sx, sy, ss, 4 * sin(t * .8), t, rim="#6f979c")
    bx, by = lerp(640, 560, d), lerp(828, 860, d) + 14 * sin(t * 1.2); rx = -300 * ss
    if d < .22: line(c, smooth([(bx + 150, by - 16), ((bx + sx + rx) / 2, by + 26), (sx + rx, sy - 50 * ss)]), "#0a1216", 5)   # 이어 둔 밧줄
    rowboat(c, bx, by, lerp(1.25, 1.0, d) * (1 - .55 * k3), 7 * sin(t * 1.2 + .5), 10, t=t, oars=L.i >= 2)
    x = np.arange(-40, W + 60, 20.); w = by + 34 + 24 * k3 * -1 + wave_y(x + 900, t, A * 1.1, 1.1); shape(c, [*zip(x, w), (W + 60, H + 40), (-40, H + 40)], "#071016"); line(c, list(zip(x, w)), "#7fa3a6", 3, .35)
    rain(c, t, a=.12 + .16 * d); fog(c, t, 600 + 60 * k3, .5 + 1.2 * k3)
    if k3 > 0: c.drawRect(skia.Rect(0, 0, W, H), fill("#0a1418", .82 * ease((L.s(3) - .8) / 3)))
    tag(c, "재구성 · 추정")


def reef(c, t, L):
    k = ease(L.s(1) / 3.4); v = (-73.2, 18.7, 300)
    vgrad(c, ((0, "#1a1512"), (.4, "#5a3a26"), (.6, "#c07a42"), (1, "#1a1210"))); glow(c, 1340, 590, 700, "#f0a050", .6); clouds(c, t, 12, "#2a1a14", a=.35)
    cols = ("#4a3a34", "#2c2624", "#181616", "#0c0b0b"); sea(c, t, 640, cols, 12, glint=1340)
    hit = L.s(1) - 3.0; q = max(0, hit); jolt = 16 * math.exp(-q * 3) * sin(q * 34) if hit > 0 else 0
    ship(c, lerp(260, 900, ease(t / (L.at[1] + 3.0))) + jolt, 690, 1.05, (1.5 * sin(t) if hit < 0 else 0) + 13 * ease(q / 2.4), t, rim="#d8925a", col="#0a0706", sail="#33251d", torn=hit > .5)
    sea(c, t, 640, cols, 12, start=2)
    for x, y, s in ((1130, 790, 1.2), (1290, 810, .9), (1010, 826, .8)): shape(c, smooth([(x - 110 * s, y + 40), (x - 50 * s, y - 44 * s), (x + 10 * s, y - 20 * s), (x + 46 * s, y - 66 * s), (x + 120 * s, y + 40)], n=6), "#070505"); line(c, smooth([(x - 100 * s, y + 24), (x - 50 * s, y - 44 * s), (x + 10 * s, y - 20 * s)], n=6), "#d8925a", 3, .5)
    if 0 < hit < 1.6:
        r = np.random.default_rng(6)
        for _ in range(40): u = hit * r.uniform(.6, 1.2); c.drawCircle(1120 + r.uniform(-320, 320) * u, 770 - r.uniform(200, 560) * u + 420 * u * u, r.uniform(4, 13), fill("#f0dcc0", .6 * (1 - hit / 1.6)))
    n = 1872 + int(13 * ease(L.q(0, 3.2))); note(c, f"{n}년", 960, 290, 1 - L.q(1, .6), 90)
    stamp(c, "1885년", "아이티 앞바다", L.s(1) - .2, 1 if L.i < 3 else 0)
    note(c, "보험금을 노린 고의 난파", 960, 290, L.q(2, 1), 72, "#f0905c")


def end(c, t, L):
    sky(c, t, NIGHT, (960, 290, 50), 2); sea(c, t, 660, glint=960)
    a = 1 - ease(L.q(1, 2)); 
    if a > 0: c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * a)); ship(c, 960, 690, .7, 3 * sin(t), t, torn=True); c.restore()
    sea(c, t, 660, start=2)
    for i in range(10):                                                                            # 물 위의 등불 열 개가 하나씩 꺼진다
        x, y = 330 + i * 140, 770 + 34 * sin(i * 2.3) + 7 * sin(t * 1.3 + i); on = ease((L.s(1) - .2 - i * .12) / .5) * (1 - ease((L.s(2) - .5 - i * .24) / .5))
        if on > 0: glow(c, x, y, 120, AMBER, .8 * on); rect(c, x - 11, y - 28, 22, 30, "#ffe2a6", on, 5); line(c, [(x - 26, y + 8), (x + 26, y + 8)], AMBER, 4, .5 * on)
    fog(c, t, 640, .7); note(c, "당신의 생각은?", 960, 480, L.q(3, 1.2), 92, sub="댓글로 남겨 주세요")


SCENES = {k: v for k, v in dict(globals()).items() if k in ("open", "title", "dock", "family", "hold", "map", "cabin", "log", "court", "legend", "vapor", "pump", "boat", "reef", "end")}
MOOD = {"open": "sea", "title": "title", "dock": "tale", "family": "tale", "hold": "case", "map": "sea", "cabin": "case", "log": "case", "court": "court", "legend": "tale",
        "vapor": "case", "pump": "case", "boat": "sea", "reef": "court", "end": "sea"}
SEA = {"open", "boat", "reef", "end", "dock"}
EVENTS = [("open", 1, .3, "creak"), ("open", 3, 1.0, "creak"), ("title", 0, 0, "hit"), ("dock", 1, 0, "bell"), ("cabin", 0, .4, "creak"), ("cabin", 3, .8, "creak"),
          ("vapor", 5, .1, "blast"), ("boat", 0, .8, "creak"), ("reef", 1, 3.0, "crash"), ("end", 1, .2, "bell")]


def thumb(c):
    """유튜브 썸네일 (작은 화면에서도 읽히게 글자는 크고 적게)"""
    sky(c, 3, NIGHT, (1490, 250, 74), 1); sea(c, 3, 700, glint=1490); ship(c, 1330, 742, 1.22, 7, 3, torn=True, rim="#a5c6c8"); sea(c, 3, 700, start=2); fog(c, 3, 690, .6)
    c.drawRect(skia.Rect(0, 0, 1040, H), fill("#000000", .28, 90)); text(c, "10명이", 90, 420, 230, BONE, 1, "l", 22); text(c, "사라졌다", 90, 670, 230, "#e8442f", 1, "l", 22); text(c, "유령선 메리 셀레스트호, 1872", 100, 800, 62, BONE, 1, "l", 14)
