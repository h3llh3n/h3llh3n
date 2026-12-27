"""종이 오리기 느낌의 소품과 진행자 쏘쏘. 모두 코드로 그린다."""
import manimpango
import numpy as np
from manim import (DOWN, LEFT, ORIGIN, PI, RIGHT, TAU, UP, Annulus, Arc, ArcBetweenPoints, Circle, Dot, Ellipse, Line, Polygon,
                   Rectangle, RoundedRectangle, Star, Text, Triangle, VGroup, VMobject)

from .common import FONT, load, ROOT

manimpango.register_font(str(FONT))
C = load("style.json", ROOT / "input")["colors"]
TEAL, YELLOW, ORANGE, CREAM, NAVY = C["teal"], C["yellow"], C["orange"], C["cream"], C["navy"]
RED, PINK, WHITE, SKY, LEAF, BROWN, GRAY = "#D6402B", "#FF9F9B", "#FFFFFF", "#BDEBE6", "#4FA85B", "#8A5A35", "#B9C4CC"


def txt(s, size=60, color=NAVY):
    return Text(s, font="Jua", font_size=size, color=color)


def paper(m, color, edge=None, w=0):
    return m.set_fill(color, 1).set_stroke(edge or color, w, 1 if w else 0)


def cut(m, color, d=.07):
    """그림자가 있는 종이 조각"""
    m = paper(m, color)
    sh = m.copy().set_fill(NAVY, .22).set_stroke(width=0).shift(d * (RIGHT + DOWN))
    return VGroup(sh, m)


def card(s, color=CREAM, size=60, ink=NAVY, pad=.35):
    t = txt(s, size, ink)
    return VGroup(cut(RoundedRectangle(corner_radius=.18, width=t.width + 2 * pad, height=max(t.height, .5) + 1.5 * pad), color), t)


def tag(s, color=YELLOW, size=44):
    """가격표"""
    t = txt(s, size)
    w, h = t.width + .9, t.height + .45
    body = Polygon([-w / 2, 0, 0], [-w / 2 + .35, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2, 0], [-w / 2 + .35, -h / 2, 0])
    hole = paper(Circle(.07), NAVY).move_to([-w / 2 + .33, 0, 0])
    return VGroup(cut(body, color), hole, t.move_to([.2, 0, 0]))


def snack(color=ORANGE, h=1.8):
    w, n = 1.25, 8
    top = [[-w / 2 + w * i / n, .9 + (.08 if i % 2 else 0), 0] for i in range(n + 1)]
    bot = [[w / 2 - w * i / n, -.9 - (.08 if i % 2 else 0), 0] for i in range(n + 1)]
    bag = cut(Polygon(*top, *bot), color)
    band = paper(Rectangle(width=w, height=.12), CREAM).shift(.68 * UP)
    star = paper(Star(5, outer_radius=.42, inner_radius=.2), YELLOW).shift(.05 * UP)
    return VGroup(bag, band, star, txt("바삭", 26, WHITE).shift(.62 * DOWN)).scale(h / 1.96)


def note(color=TEAL, h=1.5):
    g = VGroup(cut(RoundedRectangle(corner_radius=.08, width=1.15, height=1.5), color), paper(Rectangle(width=.14, height=1.5), NAVY).shift(.45 * LEFT),
               paper(RoundedRectangle(corner_radius=.05, width=.62, height=.4), CREAM).shift(.12 * RIGHT + .3 * UP))
    return g.scale(h / 1.5)


def bus(h=1.2):
    g = VGroup(cut(RoundedRectangle(corner_radius=.2, width=2.3, height=1.05), LEAF))
    for x in (-.75, -.15, .45):
        g.add(paper(RoundedRectangle(corner_radius=.06, width=.46, height=.4), SKY).move_to([x, .18, 0]))
    g.add(paper(Rectangle(width=.26, height=.7), CREAM).move_to([.92, -.05, 0]))
    for x in (-.65, .65):
        g.add(paper(Circle(.22), NAVY).move_to([x, -.55, 0]), paper(Circle(.09), CREAM).move_to([x, -.55, 0]))
    return g.scale(h / 1.3)


def scissors(h=1.4):
    g = VGroup()
    for k in (-1, 1):
        g.add(paper(Polygon([-.08, -.1, 0], [.08, -.1, 0], [.02, .95, 0]), GRAY, NAVY, 2).rotate(k * .22, about_point=ORIGIN),
              Annulus(.14, .25, color=ORANGE).set_fill(ORANGE, 1).set_stroke(width=0).move_to([k * .24, -.4, 0]))
    return g.add(Dot(ORIGIN, .06, color=NAVY)).scale(h / 1.6)


def fire(h=1.0):
    def drop(s, color):
        m = VMobject()
        m.set_points_smoothly([np.array(p) * s for p in ([0, 1, 0], [.22, .55, 0], [.42, .15, 0], [.28, -.25, 0], [0, -.38, 0], [-.28, -.25, 0], [-.42, .15, 0], [-.16, .5, 0], [0, 1, 0])])
        return paper(m, color)
    return VGroup(drop(1, RED), drop(.7, ORANGE).shift(.09 * DOWN), drop(.4, YELLOW).shift(.17 * DOWN)).scale(h / 1.38)


def sandbag(h=.6):
    b = cut(RoundedRectangle(corner_radius=.2, width=.75, height=.7), BROWN, .04)
    return VGroup(b, paper(Triangle(), BROWN).scale(.2).rotate(PI).shift(.12 * UP), txt("공급", 20, CREAM)).scale(h / .8)


def balloon():
    """[0]=풍선 [1]=줄 [2]=바구니 [3]=불꽃. 크기 약 2.6 x 3.6"""
    env = VGroup(cut(Circle(1.25), ORANGE))
    env.add(paper(Ellipse(1.5, 2.5), YELLOW), paper(Ellipse(.6, 2.5), ORANGE), paper(Star(5, outer_radius=.38, inner_radius=.18), CREAM))
    env.add(paper(Polygon([-.72, -1.02, 0], [.72, -1.02, 0], [.36, -1.5, 0], [-.36, -1.5, 0]), RED))
    env.shift(.9 * UP)
    ropes = VGroup(*[Line([x * .36, -.6, 0], [x * .45, -1.45, 0], color=NAVY, stroke_width=4) for x in (-1, 1)])
    basket = VGroup(paper(RoundedRectangle(corner_radius=.05, width=4.1, height=.11), NAVY).shift(.2 * UP), cut(RoundedRectangle(corner_radius=.1, width=1.05, height=.65), BROWN, .05), txt("가격", 26, CREAM)).shift(1.75 * DOWN)
    return VGroup(env, ropes, basket, fire(.62).move_to([0, -1.08, 0]))


def face(color=YELLOW, r=.42, mouth=.16):
    e = VGroup(*[paper(Circle(r * .13), NAVY).move_to([x * r * .4, r * .18, 0]) for x in (-1, 1)])
    return VGroup(cut(Circle(r), color, .05), e, paper(Ellipse(r * .55, mouth), RED).move_to([0, -r * .4, 0]))


def child(color=TEAL, hair=BROWN, h=1.7):
    body = cut(Polygon([-.32, 0, 0], [.32, 0, 0], [.48, -.95, 0], [-.48, -.95, 0]), color, .05)
    legs = VGroup(*[paper(RoundedRectangle(corner_radius=.06, width=.17, height=.42), NAVY).move_to([x, -1.12, 0]) for x in (-.18, .18)])
    arm = paper(RoundedRectangle(corner_radius=.08, width=.17, height=.75), color).rotate(-.6).move_to([.52, .12, 0])
    head = VGroup(paper(Circle(.45), hair).shift(.07 * UP), paper(Circle(.4), "#FFD9B0").shift(.04 * DOWN),
                  *[paper(Circle(.05), NAVY).move_to([x, -.02, 0]) for x in (-.14, .14)],
                  Arc(.13, PI * 1.1, PI * .8, color=NAVY, stroke_width=4).move_to([0, -.2, 0])).shift(.42 * UP)
    return VGroup(legs, arm, body, head).scale(h / 2.25)


def spoon(h=2.6):
    bowl = VGroup(cut(Ellipse(1.15, .85), YELLOW, .05), paper(Ellipse(.8, .52), "#FFE08A"), txt("돈", 34))
    handle = cut(RoundedRectangle(corner_radius=.09, width=1.75, height=.2), YELLOW, .05).shift(1.3 * RIGHT)
    return VGroup(handle, bowl).scale(h / 2.75)


def jelly(color, r=.2):
    b = paper(RoundedRectangle(corner_radius=r * .55, width=2 * r, height=1.8 * r), color, NAVY, 2)
    return VGroup(b, paper(Ellipse(r * .5, r * .28), WHITE).shift(.35 * r * (UP * 1.2 + LEFT)))


def bowl(w=2.4):
    m = VMobject()
    m.set_points_as_corners([[-1.2, 0, 0], [1.2, 0, 0]]).add_points_as_corners(
        [[1.2 * np.cos(a), .95 * np.sin(a), 0] for a in np.linspace(0, -PI, 24)])
    return VGroup(cut(m, TEAL), paper(RoundedRectangle(corner_radius=.08, width=2.55, height=.18), CREAM)).scale(w / 2.55)


def gear(color, label, r=.95, n=10):
    pts = []
    for i in range(n):
        for a, q in ((-.30, r), (-.18, r * 1.2), (.18, r * 1.2), (.30, r)):
            t = TAU * (i + a) / n
            pts.append([q * np.cos(t), q * np.sin(t), 0])
    return VGroup(cut(Polygon(*pts), color), paper(Circle(r * .74), CREAM), txt(label, 27))


def arrow(up=True, color=RED, h=1.8):
    s = 1 if up else -1
    pts = [[0, 1, 0], [.62, .3, 0], [.27, .3, 0], [.27, -1, 0], [-.27, -1, 0], [-.27, .3, 0], [-.62, .3, 0]]
    return cut(Polygon(*[[x, s * y, 0] for x, y, _ in pts]), color).scale(h / 2)


def owl(h=3.0):
    """parts: wingL wingR body head(brow, eyes, pupils) beak mouth"""
    k = 1 / 200
    P = lambda x, y: np.array([(x - 512) * k, (616 - y) * k, 0])
    def shape(pts, color, w=5):
        m = VMobject()
        m.set_points_smoothly([P(*p) for p in pts + pts[:1]])
        return paper(m, color, NAVY, w)
    wl = shape([(300, 720), (215, 800), (185, 930), (220, 1000), (310, 960), (345, 830)], "#F28A1E")
    wr = shape([(724, 720), (809, 800), (839, 930), (804, 1000), (714, 960), (679, 830)], "#F28A1E")
    body = VGroup(paper(Ellipse(480 * k, 460 * k), YELLOW, NAVY, 5).move_to(P(512, 830)), paper(Ellipse(300 * k, 300 * k), CREAM).move_to(P(512, 890)))
    feet = VGroup(*[paper(Ellipse(.5, .2), ORANGE, NAVY, 4).move_to(P(x, 1058)) for x in (430, 594)])
    head = VGroup(paper(Ellipse(564 * k, 468 * k), YELLOW, NAVY, 5).move_to(P(512, 616)),
                  *[paper(Circle(146 * k), CREAM).move_to(P(x, 622)) for x in (396, 628)])
    brow = VMobject()
    brow.start_new_path(P(512, 536))
    for a, b, c in (((486, 474), (400, 446), (318, 484)), ((268, 476), (228, 440), (212, 380)), ((290, 420), (420, 372), (512, 446)),
                    ((604, 372), (734, 420), (812, 380)), ((796, 440), (756, 476), (706, 484)), ((624, 446), (538, 474), (512, 536))):
        brow.add_cubic_bezier_curve_to(P(*a), P(*b), P(*c))
    paper(brow, "#F28A1E", NAVY, 5)
    cheek = VGroup(*[paper(Ellipse(64 * k, 38 * k), PINK).move_to(P(x, 752)) for x in (312, 712)])
    glass = VGroup(*[paper(Circle(102 * k), WHITE, NAVY, 7).move_to(P(x, 622)) for x in (396, 628)],
                   ArcBetweenPoints(P(494, 604), P(530, 604), angle=-1.2, color=NAVY, stroke_width=7))
    eyes = VGroup(*[VGroup(paper(Circle(58 * k), NAVY).move_to(P(x, 626)), paper(Circle(20 * k), WHITE).move_to(P(x + 20, 604))) for x in (410, 614)])
    mouth = paper(Ellipse(100 * k, 90 * k), RED, NAVY, 4).move_to(P(512, 768))
    beak = shape([(456, 722), (484, 694), (512, 684), (540, 694), (568, 722), (545, 755), (512, 774), (479, 755)], ORANGE, 4)
    g = VGroup(feet, body, wl, wr, head, brow, cheek, glass, eyes, mouth, beak)
    f = h / g.height
    g.scale(f)
    for m in g.get_family():
        m.set_stroke(width=m.get_stroke_width() * f)
    g.parts = dict(wl=wl, wr=wr, eyes=eyes, mouth=mouth, glass=glass, brow=brow)
    return g
