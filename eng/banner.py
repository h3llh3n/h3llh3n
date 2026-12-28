"""python -m eng.banner   확정한 프로필 사진(800x800)과 채널 배너(2560x1440)를 out/eng/channel 에 만든다.
배너는 640x360 도트를 4배로 키운다. TV 는 전체, 컴퓨터는 가운데 띠(높이 423), 휴대폰은 가운데 1546x423 만 보인다."""
from .logo import cos, gear, lens, pi, sin
from .px import *
from .stories import ozone_art as oz, pioneer_art as pi_

OUT, BW, BH = Path("out/eng/channel"), 640, 360
SAFE = (127, 128, 513, 232)
PW, PH = 76, 54


def plane(g): g.sky((0, "#0c1733"), (.2, "#8fa9c4")); comet(g, 38, 28, .42, WHITE); g.line([(33, 20), (36, 25), (33, 29), (37, 34)], RED, 2)
def probe(g): oz.space(g, 0, 0, 3); pi_.probe(g, 38, 28, .55, "#d5dde8")
def fridge(g): g.rect(0, 0, PW, PH, "#8a5a34"); g.rect(0, 46, PW, 8, "#4a2e22"); oz.fridge_(g, 27, 5, .6)
def pole(g): oz.space(g, 0, 0, 5); oz.globe(g, 0, 38, 27, 23, 1.0)
def cfc(g): g.rect(0, 0, PW, PH, "#10243a"); oz.cfc(g, 38, 27, 8, .4)
def gears(g): g.rect(0, 0, PW, PH, "#163a4a"); gear(g, 28, 31, 12, AMBER, "#163a4a"); gear(g, 53, 18, 8, STEEL, "#163a4a", 8, .35)


def chip(g):
    g.rect(0, 0, PW, PH, "#14503f")
    for i in range(5):
        p = 22 + i * 7
        g.rect(p, 7, 3, 40, STEEL); g.rect(12, p - 11, 52, 3, STEEL)
    g.rect(19, 11, 38, 32, INK); g.rect(29, 18, 18, 18, TEAL); g.rect(33, 22, 10, 10, NAVY)


def bolt(g):
    g.rect(0, 0, PW, PH, "#1b1436")
    g.poly([(43, 4), (25, 30), (37, 30), (31, 50), (52, 22), (40, 22), (47, 4)], AMBER)


def curve(g):
    g.rect(0, 0, PW, PH, "#0f1a2e"); g.line([(10, 6), (10, 46), (68, 46)], GRAY)
    g.line([(10, 46), (26, 16), (32, 19), (46, 11), (58, 13), (64, 20)], RED, 2)
    for a, b in ((-4, -4), (4, -4)): g.line([(64 - a, 20 - b), (64 + a, 20 + b)], AMBER, 2)


def arm(g):
    g.rect(0, 0, PW, PH, "#2a3550"); g.rect(0, 46, PW, 8, INK); g.rect(14, 40, 18, 6, STEEL)
    g.line([(23, 40), (31, 17)], ORANGE, 6); g.line([(31, 17), (55, 20)], ORANGE, 5)
    for p in ((23, 40), (31, 17), (55, 20)): g.oval(*p, 4, 4, CREAM, INK)
    g.line([(55, 24), (50, 32)], STEEL, 2); g.line([(55, 24), (60, 32)], STEEL, 2); g.rect(51, 35, 9, 9, TEAL)


def wave(g):
    g.rect(0, 0, PW, PH, "#0c2a2e"); g.rect(5, 26, 66, 1, "#2c5a5c")
    g.line([(5 + i, 27 - 15 * sin(i / 66 * 4 * pi)) for i in range(67)], GREEN, 2)


def code(g):
    g.rect(0, 0, PW, PH, INK); g.rect(0, 0, PW, 7, "#2a3550")
    for i, c in enumerate((RED, AMBER, GREEN)): g.rect(4 + i * 6, 2, 3, 3, c)
    for i, (x, w, c) in enumerate(((6, 22, AMBER), (12, 34, TEAL), (12, 18, CREAM), (18, 40, GREEN), (12, 26, TEAL), (6, 10, AMBER))): g.rect(x, 12 + i * 7, w, 3, c)


def banner():
    g = G(); g.im = Image.new("RGB", (BW, BH)); g.d = ImageDraw.Draw(g.im)
    g.im.paste(Image.fromarray(dither(((0, "#0c1326"), (.5, "#1a2747"), (1, "#0c1326")), BH, BW)))
    for x in range(0, BW, 16): g.rect(x, 0, 1, BH, "#1d2a4a")
    for y in range(4, BH, 16): g.rect(0, y, BW, 1, "#1d2a4a")
    # 사진: (그림, 가운데 x, 위 y). 가로줄은 TV 에서만, 양옆 두 장은 컴퓨터에서도 보인다
    row = lambda fs, y: [(f, 64 + i * 128, y + (i % 2) * 8) for i, f in enumerate(fs)]
    top, bot = row((cfc, wave, gears, pole, chip), 24), row((fridge, curve, bolt, arm, code), 258)
    cards = top + [(probe, 576, 144)] + bot[::-1] + [(plane, 64, 144)]
    pins = [(x, y + 1) for _, x, y in cards]
    g.line(pins + pins[:1], "#6e1420", 3); g.line(pins + pins[:1], RED, 1)
    for f, x, y in cards:
        s = G(); f(s)
        g.rect(x - 40, y + 3, PW + 8, PH + 18, "#060914"); g.rect(x - 42, y, PW + 8, PH + 16, CREAM)
        g.im.paste(s.im.crop((0, 0, PW, PH)), (x - 38, y + 4)); g.rect(x - 14, y + PH + 9, 28, 2, "#b7ad95")
    for x, y in pins: g.oval(x, y, 3, 3, RED, INK); g.rect(x - 1, y - 1, 1, 1, WHITE)
    # 가운데 이름
    g.text("공대 사건 파일", 320, 142, INK, 14, 3, "c", INK)
    b = g.width("공대 사건 파일", 14, 3)
    g.text("공대 사건 파일", 320, 140, AMBER, 14, 3, "c", INK)
    g.rect(320 - b // 2, 192, b, 2, RED)
    g.text("실제 사건을 쫓다 보면, 공학이 보인다", 320, 203, CREAM, 14, 1, "c", INK)
    return g.im


def cut(im, d):
    m = Image.new("L", (d * 4, d * 4)); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), 255)
    return im.resize((d, d), 1), m.resize((d, d), 1)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    g = G(); lens(g)
    p = g.im.crop((0, 0, 80, 80)).resize((800, 800), 0); p.save(OUT / "profile.png")
    s = banner(); b = s.resize((2560, 1440), 0); b.save(OUT / "banner.png", optimize=True)
    # 미리보기: 컴퓨터(위)와 휴대폰(아래)에서 잘리는 모습
    o = Image.new("RGB", (1600, 1000), "#ffffff"); d = ImageDraw.Draw(o)
    desk = b.crop((0, 508, 2560, 932)); o.paste(desk.resize((1500, 248), 1), (50, 70))
    o.paste(*[(q := cut(p, 180))[0], (60, 340)], q[1])
    ph = b.crop((508, 508, 2052, 932)); o.paste(ph.resize((640, 176), 1), (480, 620))
    o.paste(*[(q := cut(p, 110))[0], (490, 815)], q[1])
    t = lambda s, x, y, k=2, c=INK: o.paste(rgb(c), (x, y), mask(s, 14, k))
    t("컴퓨터", 50, 24); t("휴대폰", 480, 574); t("공대 사건 파일", 270, 380, 3); t("공대 사건 파일", 620, 850)
    o.save(OUT / "preview.png")
    im = b.copy(); ImageDraw.Draw(im).rectangle([v * 4 for v in SAFE], outline="#00ff00", width=4); im.resize((1280, 720)).save(OUT / "safe-check.png")


if __name__ == "__main__":
    main()
