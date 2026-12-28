"""채널 배너. python -m branding.banner → out/banner.png (2560x1440) 와 기기별 미리보기.

글자는 모든 기기에서 보이는 가운데 1546x423 안에만 둔다. PC 는 가운데 띠(높이 423)만, TV 는 전체를 보여 준다."""
from pathlib import Path

from shorts_factory.props import *

BW, BH = 2560, 1440
SAFE = (507, 508, 2053, 931)


def page_y(x):
    """펼친 책의 윗면. 가운데가 접힌 곳이다."""
    u = abs(x - 1280) / 1280
    return 916 - 46 * sin(pi * min(1, u * 1.02) ** .55) + 26 * u


def arches(c, x, y, w, h, n, col, hole):
    rect(c, x, y - h, x + w, y, col)
    s = w / n
    for i in range(n):
        a, b = x + s * (i + .24), x + s * (i + .76)
        rect(c, a, y - h * .62, b, y, hole)
        oval(c, (a + b) / 2, y - h * .62, (b - a) / 2, (b - a) / 2, hole)


def america(c):
    y = 950
    for x, w, h in ((-40, 112, 214), (62, 70, 268), (126, 92, 166)):     # 붉은 바위산
        shape(c, [(x - 16, y), (x + 8, y - h * .55), (x + 14, y - h), (x + w - 10, y - h), (x + w, y - h * .5), (x + w + 22, y)], "#c4674c")
        shape(c, [(x + w * .55, y), (x + w * .6, y - h), (x + w - 10, y - h), (x + w, y - h * .5), (x + w + 22, y)], "#96474a", .8)
        for j in (.3, .52, .74):
            line(c, [(x + 6, y - h * j), (x + w, y - h * j)], "#e29368", 5, .7)
    x, y = 372, 916                                                        # 돔이 있는 의사당
    rect(c, x - 116, y - 66, x + 116, y, "#f6ead2")
    for i in range(12):
        rect(c, x - 106 + i * 18.6, y - 54, x - 98 + i * 18.6, y - 4, "#c9ab98")
    shape(c, [(x - 52, y - 66), (x, y - 94), (x + 52, y - 66)], "#fff7e4")
    rect(c, x - 40, y - 128, x + 40, y - 84, "#f6ead2")
    for i in range(5):
        rect(c, x - 33 + i * 15, y - 122, x - 27 + i * 15, y - 90, "#c9ab98")
    c.save()
    c.clipRect(skia.Rect(x - 60, y - 240, x + 60, y - 128))
    oval(c, x, y - 128, 44, 62, "#fff7e4")
    oval(c, x + 16, y - 128, 26, 58, "#dcc4ac", .6)
    c.restore()
    rect(c, x - 8, y - 212, x + 8, y - 186, "#f6ead2")
    line(c, [(x, y - 212), (x, y - 236)], "#f6ead2", 5)


def europe(c):
    x, y = 606, 900                                                        # 그리스 신전
    for i in range(3):
        rect(c, x - 100 - i * 8, y - 24 + i * 8, x + 100 + i * 8, y - 16 + i * 8, ("#fff3dc", "#ecd9bd", "#d9c0a4")[i])
    for i in range(6):
        rect(c, x - 92 + i * 34, y - 116, x - 76 + i * 34, y - 24, "#fff3dc")
        rect(c, x - 81 + i * 34, y - 116, x - 76 + i * 34, y - 24, "#d3b59d")
    rect(c, x - 100, y - 130, x + 98, y - 114, "#ecd9bd")
    shape(c, [(x - 108, y - 130), (x, y - 180), (x + 106, y - 130)], "#fff3dc")
    shape(c, [(x - 72, y - 137), (x, y - 168), (x + 70, y - 137)], "#d3b59d")


def middle_east(c):
    x, y = 1970, 902                                                       # 푸른 돔과 첨탑
    for e in (-1, 1):
        rect(c, x + e * 98 - 9, y - 178, x + e * 98 + 9, y, "#f0d6ac")
        rect(c, x + e * 98 - 15, y - 146, x + e * 98 + 15, y - 136, "#c99a68")
        shape(c, [(x + e * 98 - 13, y - 178), (x + e * 98, y - 224), (x + e * 98 + 13, y - 178)], "#2f8f9f")
    rect(c, x - 74, y - 84, x + 74, y, "#f0d6ac")
    for i in (-1, 0, 1):
        w, h = (17, 40) if i else (22, 54)
        rect(c, x + i * 48 - w * .8, y - h, x + i * 48 + w * .8, y, "#7a4f5a")
        oval(c, x + i * 48, y - h, w * .8, w, "#7a4f5a")
    rect(c, x - 46, y - 104, x + 46, y - 84, "#c99a68")
    c.drawPath(curve([(x - 42, y - 104), (x - 56, y - 136), (x - 30, y - 168), (x, y - 196), (x + 30, y - 168), (x + 56, y - 136), (x + 42, y - 104)]), fill("#2f8f9f"))
    c.drawPath(curve([(x - 28, y - 110), (x - 38, y - 136), (x - 14, y - 166)]), stroke("#8fd6d2", 7, .8))
    line(c, [(x, y - 194), (x, y - 214)], "#ffd84d", 5)


def asia(c):
    x, y = 2204, 922                                                       # 겹처마 누각
    rect(c, x - 104, y - 20, x + 104, y, "#c9b8a4")
    rect(c, x - 84, y - 80, x + 84, y - 20, "#b5483c")
    for i in range(5):
        rect(c, x - 82 + i * 40, y - 80, x - 74 + i * 40, y - 20, "#7a2f34")
    rect(c, x - 14, y - 66, x + 14, y - 20, "#4a2430")

    def roof(yy, w, h):
        p = curve([(x - w, yy - 12), (x - w * .72, yy + 2), (x, yy + 5), (x + w * .72, yy + 2), (x + w, yy - 12)])
        p.lineTo(x + w * .5, yy - h)
        p.lineTo(x - w * .5, yy - h)
        p.close()
        c.drawPath(p, fill("#35566a"))
        line(c, [(x - w * .5, yy - h), (x + w * .5, yy - h)], "#f0d6ac", 7)
        c.drawPath(curve([(x - w, yy - 10), (x - w * .7, yy + 5), (x, yy + 8), (x + w * .7, yy + 5), (x + w, yy - 10)]), stroke("#5fae8c", 7))
    roof(y - 82, 134, 32)
    rect(c, x - 58, y - 152, x + 58, y - 112, "#b5483c")
    for i in range(4):
        rect(c, x - 50 + i * 28, y - 144, x - 34 + i * 28, y - 118, "#ffe0a0")
    roof(y - 154, 100, 38)
    pts = [(2336, 910), (2392, 858), (2450, 836), (2510, 790), (2580, 770)]   # 산성
    shape(c, [(2300, 930)] + [(a, b + 6) for a, b in pts] + [(2580, 950)], "#6f8f6c")
    line(c, pts, "#d9c4a4", 25)
    for (a, b), (e, f) in zip(pts, pts[1:]):
        for j in range(4):
            xx, yy = lerp(a, e, j / 4), lerp(b, f, j / 4)
            rect(c, xx, yy - 21, xx + 9, yy - 8, "#d9c4a4")
    for a, b in ((2402, 842), (2516, 784)):
        rect(c, a - 22, b - 50, a + 22, b + 12, "#ecd9bd")
        for j in range(3):
            rect(c, a - 24 + j * 18, b - 62, a - 12 + j * 18, b - 48, "#ecd9bd")
        rect(c, a - 6, b - 30, a + 6, b - 12, "#5a4454")


def draw(c):
    grad(c, 0, 0, BW, 960, "#141944", "#2f3170", "#6d3f78", "#c0607c", "#ffb47c")
    r = random.Random(8)
    for i in range(230):
        x, y = r.uniform(0, BW), r.uniform(0, 640) ** 1.0
        oval(c, x, y, *(2 * [r.uniform(1, 3.2)]), "#fff6dc", (1 - y / 700) * r.uniform(.4, 1))
    glow(c, 1280, 960, 620, "#ffe0a0", .6)
    for x, y, s in ((250, 590, 1.0), (640, 430, 1.25), (150, 300, 1.5), (2330, 600, 1.0), (1990, 440, 1.2), (2400, 310, 1.5)):   # 양옆 구름
        c.saveLayerAlpha(None, 62)
        for dx, dy, q in ((-110, -22, 40), (-52, -52, 62), (28, -66, 78), (104, -30, 50)):
            oval(c, x + dx * s, y + dy * s, q * s, q * s, "#ffd9c4")
        rect(c, x - 180 * s, y - 34 * s, x + 184 * s, y + 18 * s, "#ffd9c4", 26 * s)
        c.restore()
    for i, (b, col) in enumerate(((838, "#c9728a"), (872, "#96567e"))):       # 먼 산
        shape(c, [(0, 1000)] + [(x, b - 60 * abs(sin(x * .0031 + i * 1.4)) - 14 * sin(x * .013 + i)) for x in range(0, BW + 20, 20)] + [(BW, 1000)], col, .75)
    for i in range(6):                                                       # 새
        x, y = 2010 + i * 34, 570 - abs(i - 2) * 11
        c.drawPath(curve([(x - 13, y - 5), (x, y + 4), (x + 13, y - 6)]), stroke("#3a2f5c", 4, .8))
    america(c)
    europe(c)
    middle_east(c)
    asia(c)
    # 땅이 되는 펼친 책
    xs = list(range(-20, BW + 40, 20))
    top = [(x, page_y(x)) for x in xs]
    shape(c, [(-20, BH)] + [(x, y + 60) for x, y in top] + [(BW + 20, BH)], "#2f4f6a")
    for i in range(7, -1, -1):
        shape(c, [(-20, BH)] + [(x, y + i * 7) for x, y in top] + [(BW + 20, BH)], "#fff4d8" if i % 2 == 0 else "#dcc29a")
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([(0, 900), (0, BH)], [skia.Color(255, 244, 216), skia.Color(226, 190, 146)]))
    c.drawPath(poly([(-20, BH)] + top + [(BW + 20, BH)], True), p)
    for e in (-1, 1):                                                        # 접힌 그늘
        for i in range(14):
            line(c, [(1280 + e * i * 9, page_y(1280 + e * i * 9) + 2), (1280 + e * i * 13, BH)], "#a87850", 11, .16 * (1 - i / 14))
    for j in range(9):                                                       # 글줄
        for e in (-1, 1):
            a, b = 1280 + e * 170, 1280 + e * (1130 - (j % 4 == 3) * 420)
            pts = [(lerp(a, b, k / 24), page_y(lerp(a, b, k / 24)) + 78 + j * 50) for k in range(25)]
            c.drawPath(curve(pts), stroke("#b98f68", 9, .42))
    # 책을 읽는 사람과 나무
    gx = 806
    gy = page_y(gx)
    tree(c, gx - 58, gy + 6, .62, 0, "#6fae7c", seed=5)
    person(c, gx + 6, gy - 10, 1.0, 1.02, "sit", wind=.3, coat="#3f4f8a", rim="#ffe6b0")
    bx, by = gx + 62, gy - 66
    glow(c, bx, by, 110, "#fff0b0", .9)
    for e in (-1, 1):
        shape(c, [(bx, by), (bx + e * 31, by - 15), (bx + e * 31, by + 14), (bx, by + 28)], "#fffaf0" if e > 0 else "#ecdcbc")
    line(c, [(bx - 31, by + 16), (bx, by + 31), (bx + 31, by + 16)], "#c0503f", 6)
    for i in range(10):                                                      # 책에서 날아오르는 빛
        z = i / 16
        x, y = bx + 24 + 200 * z + 14 * sin(i * 2.1), by - 40 - 250 * z ** 1.2 + 22 * sin(i * 1.7)
        oval(c, x, y, 5 - 3 * z, 5 - 3 * z, "#fff3c0", .95 * (1 - z * .6))
    # 제목
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 5, 10, 10, skia.Color(40, 12, 50, 235))))
    text(c, "Life is learning", 1354, 632, 138, "#fff8e4")
    text(c, "고전 한 줄, 역사 한 편", 1354, 762, 68, "#ffe9a8")
    c.restore()


def main():
    out = Path("out")
    out.mkdir(exist_ok=True)
    s = skia.Surface(BW, BH)
    draw(s.getCanvas())
    img = s.makeImageSnapshot()
    img.save(str(out / "banner.png"), skia.kPNG)
    m = skia.Surface(1600, 1330)                                             # 기기별 미리보기
    c = m.getCanvas()
    c.clear(skia.Color(246, 246, 248))
    q = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    for label, src, w, y in (("휴대폰", SAFE, 760, 70), ("컴퓨터", (0, 508, 2560, 931), 1520, 350), ("TV", (0, 0, 2560, 1440), 1180, 660)):
        k = w / (src[2] - src[0])
        text(c, label, 90, y - 28, 32, "#4a4454")
        c.drawImageRect(img, skia.Rect(*src), skia.Rect(40, y, 40 + w, y + (src[3] - src[1]) * k), q, None)
    m.makeImageSnapshot().save(str(out / "banner_preview.png"), skia.kPNG)


if __name__ == "__main__":
    main()
