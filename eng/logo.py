"""python -m eng.logo   채널 로고 후보. 80x80 도트를 800x800 으로 키운다 (유튜브 프로필은 원으로 잘린다)"""
from pathlib import Path

from .px import *

OUT, N, C = Path("out/eng/logo"), 80, 40
sin, cos, pi = np.sin, np.cos, np.pi


def gear(g, x, y, r, c, hole, teeth=8, turn=0.0):
    for i in range(teeth):
        a = turn + i * 2 * pi / teeth
        u, v = cos(a), sin(a)
        w0, w1, r1 = r * .30, r * .20, r * 1.34
        g.poly([(x + u * r * .8 - v * w0, y + v * r * .8 + u * w0), (x + u * r1 - v * w1, y + v * r1 + u * w1), (x + u * r1 + v * w1, y + v * r1 - u * w1), (x + u * r * .8 + v * w0, y + v * r * .8 - u * w0)], c)
    g.oval(x, y, r, r, c); g.oval(x, y, r * .42, r * .42, hole)


def back(g, a, b):
    g.im.paste(Image.fromarray(dither(((0, a), (.55, b), (1, b)), N, N)))


def lens(g):
    """1. 돋보기 속 톱니바퀴"""
    back(g, "#24365e", NIGHT)
    g.line([(52, 52), (66, 66)], INK, 11); g.line([(53, 53), (65, 65)], ORANGE, 8); g.line([(54, 52), (66, 64)], AMBER, 2)
    g.oval(35, 35, 25, 25, INK); g.oval(35, 35, 24, 24, CREAM); g.oval(35, 35, 20, 20, "#163a4a")
    gear(g, 35, 35, 11, AMBER, "#163a4a")
    g.arc(35, 35, 17, 195, 250, WHITE, 2)


def folder(g):
    """2. 사건 파일 폴더와 톱니바퀴 도장"""
    back(g, "#1f6f78", "#123c4a")
    g.rrect(12, 19, 27, 14, 3, INK); g.rrect(11, 24, 58, 40, 3, INK)
    g.rrect(13, 21, 24, 12, 2, "#c98a1e"); g.rect(18, 22, 47, 20, CREAM); g.rect(22, 25, 26, 2, "#b7ad95")
    g.rrect(13, 29, 54, 33, 2, AMBER); g.rect(14, 30, 53, 2, "#ffd76a"); g.rect(14, 59, 53, 3, "#c98a1e")
    gear(g, 40, 46, 9, RED, AMBER)


def agent(g):
    """3. 진행자 얼굴, 안경에 비친 톱니바퀴"""
    back(g, "#2ec4b6", "#1c8f8c")
    hair, coat = "#2b2118", "#34466b"
    g.poly([(6, 80), (10, 68), (28, 62), (52, 62), (70, 68), (74, 80)], coat)
    g.poly([(28, 62), (52, 62), (40, 80)], CREAM); g.poly([(37, 65), (43, 65), (45, 80), (35, 80)], RED); g.rect(33, 56, 14, 9, mix(SKIN, INK, .25))
    g.rrect(20, 18, 40, 41, 8, SKIN); g.rect(16, 34, 5, 10, SKIN); g.rect(60, 34, 5, 10, SKIN); g.rect(54, 24, 6, 28, mix(SKIN, INK, .15))
    g.rrect(18, 9, 44, 15, 6, hair); g.rect(18, 18, 6, 14, hair); g.rect(56, 18, 6, 14, hair); g.rect(24, 22, 14, 4, hair)
    for x in (30, 50):
        g.oval(x, 38, 9, 9, INK); g.oval(x, 38, 7, 7, "#163a4a" if x == 50 else WHITE)
    g.rect(38, 37, 4, 2, INK); g.rect(29, 35, 4, 6, INK); gear(g, 50, 38, 4, AMBER, "#163a4a")
    g.rect(24, 26, 11, 2, hair); g.rect(45, 26, 11, 2, hair); g.rect(34, 52, 12, 2, "#7a2e2e")


def word(g):
    """4. 도장처럼 찍은 이름"""
    back(g, NAVY, INK)
    gear(g, C, C, 28, RED, RED, 12)
    g.oval(C, C, 25, 25, CREAM); g.oval(C, C, 23, 23, None, RED, 1)
    g.text("공대", C + 1, 21, INK, 14, 1, "c"); g.text("사건", C + 1, 42, RED, 14, 1, "c"); g.rect(24, 39, 33, 1, INK)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ims = []
    for k, f in enumerate((lens, folder, agent, word), 1):
        g = G(); f(g)
        im = g.im.crop((0, 0, N, N)).resize((800, 800), 0)
        im.save(OUT / f"logo-{k}.png"); ims.append(im)
    # 비교판: 원으로 잘린 모습, 그 아래는 휴대폰 댓글 크기
    o = Image.new("RGB", (1800, 700), "#f4f4f2")
    for k, im in enumerate(ims):
        x = 230 + k * 446
        for s, y in ((380, 280), (96, 575)):
            m = Image.new("L", (s * 4, s * 4)); ImageDraw.Draw(m).ellipse((0, 0, s * 4 - 1, s * 4 - 1), 255)
            o.paste(im.resize((s, s), 1), (x - s // 2, y - s // 2), m.resize((s, s), 1))
        t = mask(str(k + 1), 14, 4); o.paste(rgb(INK), (x - t.width // 2, 14), t)
    o.save(OUT / "compare.png")


if __name__ == "__main__":
    main()
