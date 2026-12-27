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


# ---- 돈과 은행
def coin(r=.3, label="원", color=YELLOW):
    g = VGroup(cut(Circle(r), color, .04), Circle(r * .78, color="#D99A12", stroke_width=max(2, r * 9)))
    return g.add(txt(label, 100, "#9A6500").scale_to_fit_height(r * .75)) if label else g


def bill(s="10,000원", w=2.2):
    g = VGroup(cut(RoundedRectangle(corner_radius=.08, width=2.2, height=1.05), "#7CC58A"), RoundedRectangle(corner_radius=.05, width=1.98, height=.84, color=WHITE, stroke_width=3), txt(s, 38))
    return g.scale(w / 2.2)


def bank(h=3.0, label="은행"):
    g = VGroup(cut(Rectangle(width=3.5, height=.26), "#D9C49A").shift(1.32 * DOWN), paper(Rectangle(width=3.0, height=1.75), "#FBEFD0").shift(.32 * DOWN))
    g.add(*[cut(Rectangle(width=.36, height=1.75), WHITE, .04).move_to([x, -.32, 0]) for x in (-1.25, -.55, .55, 1.25)])
    g.add(paper(RoundedRectangle(corner_radius=.05, width=.55, height=1.1), "#3C7DC4").move_to([0, -.64, 0]))
    g.add(cut(Polygon([-1.95, .55, 0], [1.95, .55, 0], [0, 1.6, 0]), "#3C7DC4"), txt(label, 44, WHITE).move_to([0, .88, 0]))
    return g.scale(h / 3.05)


def piggy(h=1.8):
    P = "#FF9FB0"
    g = VGroup(*[paper(RoundedRectangle(corner_radius=.06, width=.28, height=.5), "#E97F93").move_to([x, -.75, 0]) for x in (-.55, .55)])
    g.add(cut(Ellipse(2.2, 1.6), P), paper(Polygon([.45, .62, 0], [.75, 1.08, 0], [.95, .5, 0]), "#E97F93"), paper(Ellipse(.42, .5), "#FFC2CC").move_to([1.1, -.02, 0]))
    g.add(*[paper(Circle(.045), NAVY).move_to([x, -.02, 0]) for x in (1.03, 1.17)], paper(Circle(.08), NAVY).move_to([.62, .28, 0]),
          paper(RoundedRectangle(corner_radius=.03, width=.6, height=.1), NAVY).move_to([-.15, .72, 0]))
    return g.scale(h / 2.05)


def safe(h=2.2):
    """[2]=문"""
    return VGroup(cut(RoundedRectangle(corner_radius=.15, width=2.2, height=2.2), "#5B6B7A"), paper(RoundedRectangle(corner_radius=.1, width=1.8, height=1.8), "#22323F"),
                  VGroup(paper(RoundedRectangle(corner_radius=.1, width=1.8, height=1.8), GRAY), Circle(.38, color=NAVY, stroke_width=8),
                         *[Line([0, 0, 0], [.38 * np.cos(a), .38 * np.sin(a), 0], color=NAVY, stroke_width=7) for a in (PI / 2, PI * 7 / 6, PI * 11 / 6)])).scale(h / 2.2)


def house(h=1.7, roof=RED, label=None):
    g = VGroup(cut(Rectangle(width=1.6, height=1.15), CREAM).shift(.35 * DOWN), cut(Polygon([-1.05, .2, 0], [1.05, .2, 0], [0, 1.0, 0]), roof),
               paper(RoundedRectangle(corner_radius=.04, width=.36, height=.62), BROWN).move_to([-.35, -.61, 0]), paper(Rectangle(width=.42, height=.4), SKY).move_to([.35, -.3, 0]))
    return (g.add(txt(label, 26, WHITE).move_to([0, .45, 0])) if label else g).scale(h / 1.95)


def bike(color=TEAL, h=1.3):
    """[0],[1]=바퀴"""
    def wheel(x):
        return VGroup(Circle(.5, color=NAVY, stroke_width=9), *[Line([0, 0, 0], [.48 * np.cos(a), .48 * np.sin(a), 0], color=GRAY, stroke_width=3) for a in np.arange(0, TAU, TAU / 6)], paper(Circle(.07), NAVY)).move_to([x, -.35, 0])
    ln = lambda a, b, w=11, c=color: Line([*a, 0], [*b, 0], color=c, stroke_width=w)
    g = VGroup(wheel(-.8), wheel(.8), ln((-.8, -.35), (-.35, .35)), ln((-.35, .35), (.5, .35)), ln((.5, .35), (0, -.35)), ln((0, -.35), (-.35, .35)), ln((-.8, -.35), (0, -.35)),
               ln((.8, -.35), (.45, .6)), ln((.45, .6), (.72, .68), 8, NAVY), ln((-.35, .35), (-.42, .55), 8, NAVY), paper(Ellipse(.45, .15), NAVY).move_to([-.42, .58, 0]))
    f = h / 1.55
    g.scale(f)
    for m in g.get_family():
        m.set_stroke(width=m.get_stroke_width() * f)
    return g


def candy(r=.26, color=PINK):
    pts = [[(r if i % 2 else r * 1.28) * np.cos(TAU * i / 16), (r if i % 2 else r * 1.28) * np.sin(TAU * i / 16), 0] for i in range(16)]
    return VGroup(cut(Polygon(*pts), color, .04), paper(Circle(r * .22), WHITE).move_to([-r * .35, r * .35, 0]))


def calendar(s="1년", h=1.3):
    return VGroup(cut(RoundedRectangle(corner_radius=.1, width=1.3, height=1.3), WHITE), paper(RoundedRectangle(corner_radius=.08, width=1.3, height=.36), RED).shift(.47 * UP), txt(s, 44).shift(.16 * DOWN)).scale(h / 1.3)


def glass(h=2.0):
    return VGroup(Line([.42, -.42, 0], [.95, -.95, 0], color=BROWN, stroke_width=22), Circle(.6, color=NAVY, stroke_width=12).set_fill(WHITE, .35)).scale(h / 1.6)


def shed(w=5.2, label="자전거 나눔터"):
    """기둥과 지붕뿐인 나눔터"""
    h = 2.6
    return VGroup(*[paper(Rectangle(width=.16, height=h), BROWN).move_to([x, 0, 0]) for x in (-w / 2 + .2, w / 2 - .2)],
                  cut(Polygon([-w / 2 - .25, h / 2, 0], [w / 2 + .25, h / 2, 0], [w / 2 - .3, h / 2 + .7, 0], [-w / 2 + .3, h / 2 + .7, 0]), LEAF), txt(label, 38, WHITE).move_to([0, h / 2 + .34, 0]))


# ---- 물과 배
def ship(h=2.6, cut_open=False):
    hull = Polygon([-2.4, .1, 0], [2.6, .1, 0], [2.0, -1.1, 0], [-1.9, -1.1, 0])
    g = VGroup(cut(hull, RED), paper(Rectangle(width=4.98, height=.16), WHITE).move_to([.1, .1, 0]), cut(RoundedRectangle(corner_radius=.08, width=2.4, height=.7), CREAM).move_to([-.2, .5, 0]),
               cut(Rectangle(width=.5, height=.8), "#3C7DC4").move_to([-.4, 1.2, 0]), paper(Rectangle(width=.5, height=.16), YELLOW).move_to([-.4, 1.32, 0]))
    g.add(*[paper(Circle(.13), SKY, NAVY, 3).move_to([x, .5, 0]) for x in (-1.0, -.45, .1, .65)])
    if cut_open:
        g.add(*[paper(RoundedRectangle(corner_radius=.05, width=.95, height=.72), "#FFF9E8").move_to([x, -.5, 0]) for x in (-1.3, -.2, .9)])
    return g.scale(h / 2.75)


def nail(h=1.1):
    return VGroup(paper(RoundedRectangle(corner_radius=.03, width=.42, height=.12), "#7C8A96").shift(.5 * UP), paper(Polygon([-.09, .45, 0], [.09, .45, 0], [.09, -.35, 0], [0, -.6, 0], [-.09, -.35, 0]), "#97A5B0")).scale(h / 1.15)


def hand(h=.8, color="#FFD9B0"):
    """위로 미는 손"""
    g = VGroup(paper(RoundedRectangle(corner_radius=.1, width=.3, height=.6), TEAL).shift(.55 * DOWN), paper(RoundedRectangle(corner_radius=.16, width=.56, height=.5), color).shift(.08 * DOWN),
               *[paper(RoundedRectangle(corner_radius=.06, width=.125, height=.42), color).move_to([-.21 + i * .14, .28 + (.05 if i in (1, 2) else 0), 0]) for i in range(4)],
               paper(RoundedRectangle(corner_radius=.06, width=.13, height=.36), color).rotate(-.7).move_to([.36, 0, 0]))
    return g.scale(h / 1.4)


def pot(h=1.2):
    return VGroup(cut(Polygon([-1, .5, 0], [1, .5, 0], [.88, -.5, 0], [-.88, -.5, 0]), "#8FA0AD"), paper(RoundedRectangle(corner_radius=.05, width=2.15, height=.14), "#66788A").shift(.5 * UP),
                  *[paper(RoundedRectangle(corner_radius=.07, width=.4, height=.15), NAVY).move_to([x, .28, 0]) for x in (-1.12, 1.12)]).scale(h / 1.15)


def log(w=2.6, label=None):
    g = VGroup(cut(RoundedRectangle(corner_radius=.3, width=2.6, height=.75), BROWN), paper(Ellipse(.42, .73), "#D8AE7C").move_to([1.1, 0, 0]), Ellipse(.2, .38, color=BROWN, stroke_width=4).move_to([1.1, 0, 0]))
    return (g.add(txt(label, 36, WHITE).move_to([-.25, 0, 0])) if label else g).scale(w / 2.6)


def sock(color=TEAL, h=.6):
    g = VGroup(paper(RoundedRectangle(corner_radius=.09, width=.28, height=.6), color).shift(.1 * UP), paper(RoundedRectangle(corner_radius=.12, width=.52, height=.27), color).move_to([.12, -.22, 0]), paper(Rectangle(width=.28, height=.1), WHITE).shift(.33 * UP))
    return g.scale(h / .75)


def drawer(w=2.7):
    return VGroup(cut(RoundedRectangle(corner_radius=.08, width=2.7, height=1.9), BROWN), paper(RoundedRectangle(corner_radius=.05, width=2.35, height=1.55), "#F3DFC0")).scale(w / 2.7)


def ball(r=.5, color="#7C8A96", label=None):
    g = VGroup(cut(Circle(r), color, .05), paper(Ellipse(r * .45, r * .28), WHITE).move_to([-r * .35, r * .42, 0]).set_opacity(.8))
    return g.add(txt(label, 40, WHITE)) if label else g
