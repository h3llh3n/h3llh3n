"""AI는 왜 가끔 틀린 말을 할까?"""
from edu.pipeline.stage import *

BLUE, VIO, GREEN, STEEL, CRUST = "#3C7DC4", "#7B6BD6", "#2F9E63", "#66788A", "#D9964A"


def robot(h=3.0, color=TEAL):
    """g.eyes, g.mouth, g.lamp 로 표정을 바꾼다"""
    ant = VGroup(Line([0, 1.25, 0], [0, 1.65, 0], color=NAVY, stroke_width=8), paper(Circle(.16), YELLOW, NAVY, 3).move_to([0, 1.75, 0]))
    ears = VGroup(*[paper(RoundedRectangle(corner_radius=.08, width=.25, height=.6), ORANGE).move_to([x, .5, 0]) for x in (-1.25, 1.25)])
    head = cut(RoundedRectangle(corner_radius=.35, width=2.4, height=1.6), color).move_to([0, .5, 0])
    scr = paper(RoundedRectangle(corner_radius=.25, width=1.95, height=1.15), NAVY).move_to([0, .5, 0])
    eyes = VGroup(*[paper(Circle(.16), YELLOW).move_to([x, .65, 0]) for x in (-.45, .45)])
    mouth = Arc(.32, PI * 1.15, PI * .7, color=YELLOW, stroke_width=8).move_to([0, .25, 0])
    arms = VGroup(*[paper(RoundedRectangle(corner_radius=.11, width=.24, height=.85), ORANGE).rotate(s * .35).move_to([s * 1.0, -.85, 0]) for s in (-1, 1)])
    body = cut(RoundedRectangle(corner_radius=.25, width=1.5, height=1.15), color).move_to([0, -.95, 0])
    lamp = paper(Circle(.2), CREAM).move_to([0, -.9, 0])
    feet = VGroup(*[paper(RoundedRectangle(corner_radius=.08, width=.5, height=.26), NAVY).move_to([x, -1.62, 0]) for x in (-.38, .38)])
    g = VGroup(ant, ears, arms, feet, body, head, scr, eyes, mouth, lamp)
    f = h / g.height
    g.scale(f)
    for m in g.get_family():
        m.set_stroke(width=m.get_stroke_width() * f)
    g.eyes, g.mouth, g.lamp = eyes, mouth, lamp
    return g


def bubble(s, color=WHITE, size=44, ink=NAVY, side=-1):
    """side: 꼬리가 아래 왼쪽(-1) 또는 오른쪽(1)"""
    t = txt(s, size, ink)
    w, h = t.width + .8, t.height + .6
    x = side * w * .28
    return VGroup(paper(Polygon([x - .2, -h / 2 + .05, 0], [x + .25, -h / 2 + .05, 0], [x + side * .35, -h / 2 - .45, 0]), color), cut(RoundedRectangle(corner_radius=.25, width=w, height=h), color), t)


def cat(h=1.2):
    c = "#F2A65A"
    g = VGroup(*[paper(Polygon([s * .72, .25, 0], [s * .68, 1.0, 0], [s * .15, .62, 0]), c) for s in (-1, 1)], cut(Ellipse(1.7, 1.4), c),
               *[paper(Ellipse(.17, .25), NAVY).move_to([x, .12, 0]) for x in (-.36, .36)], paper(Triangle(), RED).scale(.1).rotate(PI).move_to([0, -.12, 0]),
               *[Line([s * .35, -.15 + k * .1, 0], [s * 1.05, -.1 + k * .22, 0], color=NAVY, stroke_width=3) for s in (-1, 1) for k in (-1, 1)],
               *[Arc(.13, PI, PI, color=NAVY, stroke_width=4).move_to([x, -.3, 0]) for x in (-.13, .13)])
    return g.scale(h / g.height)


def photo(m, w=1.7, h=1.7, bg="#DFF1FA"):
    m = m.copy()
    m.scale(min(w * .68 / m.width, h * .68 / m.height))
    return VGroup(cut(RoundedRectangle(corner_radius=.1, width=w, height=h), WHITE), paper(Rectangle(width=w * .86, height=h * .86), bg), m.move_to(ORIGIN))


def bun(r=.5):
    return VGroup(cut(Circle(r), CRUST), paper(Ellipse(r * 1.5, r * 1.3), "#EDB56C").shift(.1 * r * U), *[paper(Ellipse(r * .12, r * .2), CREAM).rotate(a).move_to([r * x, r * y, 0]) for x, y, a in ((-.35, .3, .4), (0, .48, -.3), (.35, .25, .6), (-.1, .1, 1), (.25, -.1, .1))])


def baguette(w=3.4):
    g = VGroup(cut(RoundedRectangle(corner_radius=.36, width=3.4, height=.75), CRUST), paper(RoundedRectangle(corner_radius=.28, width=3.1, height=.56), "#EDB56C"))
    g.add(*[Line([x - .18, -.2, 0], [x + .18, .22, 0], color=CRUST, stroke_width=11) for x in np.linspace(-1.15, 1.15, 5)])
    return g.scale(w / 3.4)


def apple(color=RED, h=1.2):
    g = VGroup(Line([0, .45, 0], [.08, .85, 0], color=BROWN, stroke_width=9), paper(Ellipse(.5, .24), LEAF if color == RED else "#2C6E3A").rotate(.5).move_to([.38, .72, 0]),
               *[paper(Ellipse(1.0, 1.2), color).move_to([x, 0, 0]) for x in (-.25, .25)], paper(Ellipse(.18, .34), WHITE).rotate(-.3).move_to([-.42, .2, 0]).set_opacity(.75))
    return g.scale(h / g.height)


def umbrella(h=1.6):
    m = VMobject()
    top = [[1.1 * np.cos(a), .95 * np.sin(a), 0] for a in np.linspace(PI, 0, 24)]
    bot = [[1.1 - .55 * (i + k / 6), .16 * np.sin(PI * k / 6), 0] for i in range(4) for k in range(1, 7)]
    m.set_points_as_corners([*top, *bot, top[0]])
    return VGroup(Line([0, .1, 0], [0, -.9, 0], color=BROWN, stroke_width=11), Arc(.16, PI, PI, color=BROWN, stroke_width=11).move_to([.16, -.97, 0]), cut(m, RED), paper(Ellipse(.5, .9), "#F0806E").move_to([0, .5, 0])).scale(h / 2.1)


def fridge(h=1.9):
    return VGroup(cut(RoundedRectangle(corner_radius=.12, width=1.15, height=2.0), "#DDE8EE"), Line([-.57, .3, 0], [.57, .3, 0], color=STEEL, stroke_width=5),
                  *[paper(RoundedRectangle(corner_radius=.04, width=.1, height=q), STEEL).move_to([-.4, y, 0]) for q, y in ((.3, .62), (.6, -.2))], paper(Star(5, outer_radius=.14, inner_radius=.07), ORANGE).move_to([.2, .65, 0])).scale(h / 2)


def book(h=1.8, color=BLUE, label=None):
    g = VGroup(cut(RoundedRectangle(corner_radius=.06, width=2.9, height=1.75), color), *[paper(Polygon([0, -.72, 0], [s * 1.33, -.6, 0], [s * 1.33, .8, 0], [0, .7, 0]), "#FFF9E8") for s in (-1, 1)], Line([0, -.72, 0], [0, .7, 0], color=GRAY, stroke_width=4))
    g.add(*[Line([s * .22, y, 0], [s * 1.1, y + .05, 0], color=GRAY, stroke_width=6) for s in (-1, 1) for y in (-.35, -.05, .25, .5)])
    return (g.add(card(label, color, 34, WHITE, .2)) if label else g).scale(h / 1.8)


def stone(s, w=1.5, color="#AEB9C2"):
    return VGroup(paper(Ellipse(w * 1.05, .78), "#7C8A96").shift(.1 * D), paper(Ellipse(w, .72), color), txt(s, 36) if s else VGroup())


def chef(h=2.8):
    c = child(WHITE, BROWN, 2.25)
    hat = VGroup(*[paper(Circle(.27), WHITE, GRAY, 2).move_to([x, 1.2, 0]) for x in (-.28, .28)], paper(Circle(.32), WHITE, GRAY, 2).move_to([0, 1.3, 0]), paper(RoundedRectangle(corner_radius=.05, width=.78, height=.32), WHITE, GRAY, 2).move_to([0, .98, 0]))
    hat.shift(c[3].get_top() - np.array([0, .98, 0]))
    return VGroup(c, hat).scale(h / 2.9)


def check_mark(s=.5, color=GREEN):
    return VMobject().set_points_as_corners([[-s, 0, 0], [-s * .25, -s * .7, 0], [s, s * .8, 0]]).set_stroke(color, 18)


def cross(s=.45):
    return VGroup(Line([-s, -s, 0], [s, s, 0]), Line([-s, s, 0], [s, -s, 0])).set_stroke(RED, 18)


def puzzle(u=1.25, n=3):
    """집과 해가 그려진 3x3 퍼즐. (조각들, 가운데 조각 번호 4)"""
    ps = VGroup()
    for j in range(n):
        for i in range(n):
            x, y = (i - 1) * u, (1 - j) * u
            ps.add(VGroup(paper(Rectangle(width=u, height=u), SKY if j < 2 else LEAF, NAVY, 4)).move_to([x, y, 0]))
    ps[0].add(paper(Circle(.3 * u), YELLOW).move_to(ps[0]))
    ps[1].add(paper(Polygon([-.5 * u, .55 * u, 0], [.5 * u, .55 * u, 0], [0, 1.25 * u, 0]), RED))
    ps[2].add(VGroup(*[paper(Circle(r * u), WHITE).move_to([dx * u, 0, 0]) for r, dx in ((.14, -.18), (.2, 0), (.14, .2))]).move_to(ps[2]))
    ps[4][0].set_fill(CREAM)
    ps[4].add(paper(Rectangle(width=.3 * u, height=.55 * u), BROWN).move_to([0, -.22 * u, 0]), paper(Rectangle(width=.22 * u, height=.2 * u), SKY, NAVY, 2).move_to([.3 * u, .2 * u, 0]))
    for k, c in ((6, PINK), (7, "#D9C49A"), (8, YELLOW)):
        p = ps[k].get_center()
        ps[k].add(paper(Rectangle(width=.3 * u, height=u), c).move_to(p) if k == 7 else VGroup(Line(p + [0, -.35 * u, 0], p, color="#2C6E3A", stroke_width=7), paper(Star(6, outer_radius=.2 * u, inner_radius=.11 * u), c).move_to(p + [0, .1 * u, 0])))
    return ps


class Video(Stage):
    def lab(self, color="#E1EEF9", hill="#9CB9DD", hill2="#C0D5EC"):
        self.back(color, hill, hill2)

    def quiz(self, s="한 줄 퀴즈"):
        return self.title(s, ORANGE, 3.1, 60)

    def qmark(self, p, size=130, color=ORANGE):
        return txt("?", size, color).move_to(p)

    def s01(self):
        self.lab()
        o = self.host([-5.0, -1.0, 0], 3.0)
        self.at(0, self.flap(o), t=1.5)
        r = robot(3.6).move_to([3.6, -1.0, 0])
        self.at(1, FadeIn(r, shift=3 * L), t=.8)
        b = bubble("하늘은 왜 파래?", YELLOW, 42, side=-1).move_to([-1.4, 1.9, 0])
        self.play(FadeIn(b, scale=.5), run_time=.4)
        a = VGroup(*[bubble(s, c, 38, WHITE, 1).move_to(p) for s, c, p in (("척!", BLUE, [1.0, .9, 0]), ("척!", GREEN, [5.9, 1.7, 0]), ("척!", VIO, [3.0, 2.5, 0]))])
        self.at(2, FadeOut(b), self.pop(*a), t=1.1)
        w = bubble("고양이는 알을 낳아요!", WHITE, 48, side=1).move_to([1.9, 2.2, 0])
        self.at(3, FadeOut(a), FadeIn(w, scale=.5), t=.5)
        self.play(Wiggle(r), run_time=.7)
        x = cross(.55).move_to([5.9, 2.25, 0])
        self.at(4, r.lamp.animate.set_fill(YELLOW), r.animate(rate_func=there_and_back).scale(1.1), t=.8)
        self.play(FadeIn(x, scale=.4), run_time=.4)
        self.at(5, self.pop(self.qmark([-1.6, .2, 0], 170)), self.hop(o), t=.9)

    def s02(self):
        self.lab("#FFF0D2", "#E9B872", "#F3D09C")
        o = self.host([-5.4, -1.2, 0], 2.5)
        self.title("비밀 1", BLUE)
        r = robot(3.4).move_to([0, -.8, 0])
        self.add(r)
        self.at(0, r.animate.scale(.6).move_to([0, -1.4, 0]), t=1.0)
        n = VGroup(*[self.qmark(p, 64, c) for p, c in (([-1.5, .0, 0], BLUE), ([0, .55, 0], VIO), ([1.5, .0, 0], ORANGE))])
        self.at(1, self.pop(*n), t=.9)
        c = photo(cat(), 2.1, 2.1).move_to([4.6, .7, 0])
        self.at(2, self.pop(c), t=.7)
        q = self.qmark([6.2, 1.5, 0], 90, RED)
        self.play(FadeIn(q, scale=.4), run_time=.3)
        self.at(3, r.animate.scale(1.55).move_to([0, -.95, 0]), FadeOut(n), t=.9)
        self.play(r.lamp.animate.set_fill(YELLOW), run_time=.3)
        k = card("학습 데이터", BLUE, 66, WHITE).move_to([4.5, 2.35, 0])
        self.at(4, FadeOut(q), c.animate.move_to([3.1, .3, 0]).scale(.75), self.pop(k), self.hop(o), t=.8)
        ps = VGroup(photo(apple(), 1.55, 1.55), photo(book(), 1.55, 1.55)).arrange(R_, buff=.25).move_to([5.25, .3, 0])
        self.at(5, self.pop(*ps), t=.6)
        self.play(LaggedStart(*[m.animate(rate_func=rf.ease_in_sine).move_to([0, -.4, 0]).scale(.15) for m in (c, *ps)], lag_ratio=.3), run_time=1.1)
        self.remove(c, *ps)

    def s03(self):
        self.lab("#FCE9D5", "#E0A46B", "#EFC79D")
        o = self.host([-5.8, -1.9, 0], 2.0)
        c = chef(3.6).move_to([-2.5, -.6, 0])
        self.at(0, FadeIn(c, shift=U), t=.8)
        bx = VGroup(cut(RoundedRectangle(corner_radius=.12, width=4.4, height=1.5), "#C98A4B")).move_to([2.4, -1.7, 0])
        bs = VGroup(*[bun(.5).move_to([.95 + i * .97, -.85, 0]) for i in range(4)])
        self.add(bs, bx)
        one = bun(.45).move_to([.95, -.6, 0]).set_z_index(3)
        self.at(1, one.animate(rate_func=rf.ease_out_sine).move_to([-1.5, .55, 0]), t=.9)
        self.play(one.animate.scale(.1).move_to([-2.3, .75, 0]), run_time=.4)
        self.remove(one)
        self.at(2, LaggedStart(*[b.animate(rate_func=there_and_back).shift(.7 * U) for b in bs], lag_ratio=.2), t=1.3)
        th = VGroup(cut(Ellipse(3.1, 1.5), WHITE), txt("빵", 50).move_to([-.75, 0, 0]), txt("=", 50).move_to([0, 0, 0]), bun(.42).move_to([.75, 0, 0])).move_to([.4, 2.3, 0])
        self.at(3, FadeIn(th, scale=.5), *[FadeIn(paper(Circle(q), WHITE).move_to(p)) for q, p in ((.16, [-1.2, 1.55, 0]), (.1, [-1.5, 1.25, 0]))], t=.7)
        g = baguette(3.3).rotate(.35).move_to([8.8, 1.2, 0])
        self.at(4, g.animate(rate_func=rf.ease_out_back).move_to([4.5, 1.25, 0]), t=.7)
        self.play(FadeIn(txt("!", 120, RED).move_to([-3.95, 1.35, 0]), scale=.3), c.animate(rate_func=there_and_back).shift(.35 * U), run_time=.6)
        self.at(5, self.pop(card("학습 데이터", BLUE, 62, WHITE).move_to([2.4, -1.75, 0]).set_z_index(4)), self.hop(o), t=.8)

    def s04(self):
        self.lab()
        o = self.host([-6.0, -2.0, 0], 1.9)
        r = robot(3.3).move_to([0, .3, 0])
        self.add(r)
        kinds = [cat, apple, book, bun, umbrella, cat, baguette, apple]
        ps = VGroup(*[photo(k(), 1.15, 1.15).move_to([-5.9 + (i % 3) * 1.3, 2.4 - (i // 3) * 1.3, 0]) for i, k in enumerate(kinds)])
        self.at(0, self.pop(*ps), t=1.3)
        h = hand(1.3).move_to([3.6, .3, 0])
        self.at(1, FadeIn(h), t=.4)
        self.play(FadeIn(cross(.6).move_to([3.6, .3, 0]), scale=.5), run_time=.4)
        x = self.mobjects[-1]
        self.at(2, FadeOut(h, x), LaggedStart(*[m.animate(rate_func=rf.ease_in_sine).move_to([-.1, .5, 0]).scale(.15) for m in ps], lag_ratio=.12), t=1.2)
        self.remove(*ps)
        rule = VGroup(card("뾰족한 귀 + 수염", WHITE, 36), card("= 고양이", YELLOW, 40)).arrange(D, buff=.2).move_to([4.4, 1.0, 0])
        self.play(r.lamp.animate.set_fill(YELLOW), FadeIn(rule, shift=R_), run_time=.5)
        self.at(3, self.pop(card("기계 학습", VIO, 60, WHITE).move_to([4.4, 2.7, 0])), t=.7)
        few = VGroup(*[photo(apple(), 1.15, 1.15).move_to([-5.9 + i * 1.3, 2.4, 0]) for i in range(3)], photo(cat(), 1.15, 1.15).move_to([-4.6, 1.1, 0]))
        odd = card("사과", RED, 30, WHITE, .18).move_to([-4.6, .35, 0])
        self.at(4, FadeIn(few, shift=D), t=.7)
        self.play(FadeIn(odd, scale=.4), run_time=.3)
        m = Arc(.3, PI * .15, PI * .7, color=YELLOW, stroke_width=7).move_to(r.mouth)
        self.at(5, FadeOut(r.mouth), FadeIn(m), rule.animate.set_opacity(.25), t=.4)
        self.play(FadeIn(cross(.8).move_to([4.4, .95, 0]), scale=.4), run_time=.4)

    def s05(self):
        self.lab("#EDE4FA", "#A998DE", "#C6BAEC")
        o = self.host([-5.3, -1.1, 0], 2.7)
        self.quiz()
        r = robot(3.3).move_to([.4, -1.1, 0])
        self.add(r)
        ps = VGroup(*[photo(apple(), 1.25, 1.25).move_to([-1.6 + i * 1.35, 1.6, 0]) for i in range(4)])
        self.at(1, self.pop(*ps), t=1.1)
        g = photo(apple("#7BBF3A"), 2.2, 2.2, "#FFF3D1").move_to([4.9, -.6, 0])
        self.at(2, FadeIn(g, shift=3 * L), ps.animate.set_opacity(.45), t=.8)
        b = bubble("공인가요?", WHITE, 42, side=-1).move_to([2.9, 1.1, 0])
        self.at(3, r.animate(rate_func=there_and_back).rotate(.12), t=.7)
        self.think(3, [5.0, 1.75, 0])
        self.at(4, self.pop(card("틀릴 수 있어요!", RED, 54, WHITE).move_to([4.5, 2.1, 0])), self.hop(o, .6), t=.8)
        self.play(FadeIn(b.move_to([2.5, .9, 0]), scale=.5), run_time=.4)
        self.at(5, Indicate(g, 1.15, color=None), t=1.0)

    def s06(self):
        self.lab("#E2F3E6", "#8FC79A", "#B8DDBD")
        o = self.host([-5.4, -1.2, 0], 2.5)
        self.title("비밀 2", GREEN)
        r = robot(3.2, VIO).move_to([-1.5, -.9, 0])
        self.at(0, FadeIn(r, shift=U), t=.8)
        b = VGroup(cut(RoundedRectangle(corner_radius=.25, width=5.4, height=1.1), WHITE)).move_to([3.3, 1.5, 0])
        ws = VGroup(*[txt(s, 46) for s in ("토끼는", "풀을", "먹어요")]).arrange(R_, buff=.3).move_to(b)
        self.at(1, FadeIn(b, scale=.6), t=.3)
        self.play(LaggedStart(*[FadeIn(w, shift=.3 * U) for w in ws], lag_ratio=.6), run_time=1.0)
        k = book(2.0, BLUE, "정답?").move_to([3.3, -1.0, 0])
        self.at(2, self.pop(k), t=.7)
        self.at(3, FadeIn(cross(.9).move_to(k), scale=.4), t=.5)
        x = self.mobjects[-1]
        nb = card("?", ORANGE, 46, WHITE).move_to(ws[2])
        self.at(4, FadeOut(k, x, ws[2]), FadeIn(nb), t=.5)
        ar = arrow(True, ORANGE, 1.1).move_to([ws[2].get_x(), .3, 0])
        self.play(FadeIn(ar, shift=.4 * U), FadeIn(txt("다음 말은?", 44, ORANGE).move_to([ws[2].get_x() - .4, -.7, 0])), run_time=.5)
        self.at(5, FadeOut(nb), FadeIn(ws[2]), self.pop(card("언어 모델", GREEN, 74, WHITE).move_to([3.4, -2.0, 0])), self.hop(o), t=.8)

    def s07(self):
        self.back("#D5EEF5", "#5BB8DC", "#5BB8DC")
        self.water(1.0, "#5BB8DC", .08)
        for x, w in ((-6.9, 3.4), (7.2, 2.6)):
            self.add(paper(Ellipse(w, 9), LEAF).move_to([x, -1.2, 0]))
        r = robot(2.3, VIO).move_to([-5.7, .55, 0]).set_z_index(4)
        self.add(r)
        o = self.host([-3.4, 2.6, 0], 1.7)
        self.at(0, r.animate(rate_func=there_and_back).shift(.3 * U), t=.8)
        names = ("오늘은", "날씨가", "참", "좋아요")
        X = [-3.5, -1.1, 1.3, 3.7]
        st = [stone(s, 1.9).move_to([x, -1.0 - .25 * (i % 2), 0]) for i, (s, x) in enumerate(zip(names, X))]

        def drop(i):
            st[i].shift(4 * U)
            return st[i].animate(rate_func=rf.ease_out_bounce).shift(4 * D)

        def step(i):
            q = [X[i], st[i].get_y() + 1.3, 0]
            return MoveAlongPath(r, ArcBetweenPoints(r.get_center(), q, angle=-1.3))
        self.at(1, drop(0), t=.8)
        self.at(2, step(0), t=.7)
        self.at(3, drop(1), t=.5)
        self.play(step(1), run_time=.6)
        self.at(4, *[Indicate(s[2], 1.3, color=RED) for s in st[:2]], t=.9)
        self.play(drop(2), run_time=.35)
        self.play(step(2), run_time=.4)
        self.at(5, drop(3), t=.4)
        self.play(step(3), run_time=.45)
        self.play(self.pop(card("언어 모델", GREEN, 74, WHITE).move_to([1.3, 2.9, 0])), run_time=.6)

    def s08(self):
        self.back("#22365C", "#16264A", "#2C4470")
        rng = np.random.default_rng(3)
        for _ in range(26):
            self.add(paper(Star(5, outer_radius=.09, inner_radius=.04), YELLOW).move_to([rng.uniform(-7, 7), rng.uniform(-.5, 3.9), 0]))
        o = self.host([-6.0, -2.0, 0], 1.9)
        r = robot(3.0, VIO).move_to([-3.3, -.9, 0])
        self.add(r)
        bk = [book(1.1, c).move_to([x, y, 0]) for c, x, y in ((BLUE, -5.6, 1.9), (RED, -3.6, 2.5), (GREEN, -1.6, 1.9))]
        self.at(0, self.pop(*bk), t=1.0)
        self.play(LaggedStart(*[m.animate(rate_func=rf.ease_in_sine).move_to([-3.3, -.5, 0]).scale(.15) for m in bk], lag_ratio=.25), run_time=.9)
        self.remove(*bk)
        W = [card(s, CREAM, 48) for s in ("밤하늘에", "별이")]
        VGroup(*W).arrange(R_, buff=.2).move_to([.6, 2.5, 0])
        q = card("?", ORANGE, 48, WHITE).next_to(W[1], R_, .2)
        self.at(1, r.lamp.animate.set_fill(YELLOW), t=.5)
        self.at(2, self.pop(*W, q), t=1.2)
        x0 = 1.9
        la = txt("반짝여요", 46, CREAM).next_to([x0 - .2, .7, 0], L, 0)
        lb = txt("짖어요", 46, CREAM).next_to([x0 - .2, -.5, 0], L, 0)
        ba = paper(Rectangle(width=4.2, height=.65), YELLOW).move_to([x0 + 2.1, .7, 0])
        bb = paper(Rectangle(width=.25, height=.65), GRAY).move_to([x0 + .125, -.5, 0])
        for m in (ba, bb):
            m.save_state()
            m.stretch_to_fit_width(.02, about_edge=L)
        self.at(3, FadeIn(la, lb), ba.animate.restore(), bb.animate.restore(), t=1.1)
        self.play(FadeIn(txt("그럴듯!", 36, NAVY).move_to([x0 + 2.1, .7, 0]), txt("글쎄?", 36, CREAM).move_to([x0 + 1.1, -.5, 0])), run_time=.3)
        g = card("반짝여요", YELLOW, 48).next_to(W[1], R_, .2)
        self.at(4, FadeOut(q), ReplacementTransform(la.copy(), g), t=.6)
        q2 = card("?", ORANGE, 48, WHITE).next_to(g, R_, .2)
        self.play(FadeIn(q2, scale=.5), run_time=.3)
        pap = VGroup(cut(RoundedRectangle(corner_radius=.08, width=8.0, height=1.25), WHITE).move_to([2.2, -2.3, 0]))
        ln = VGroup(*[Line([-1.5, y, 0], [e, y, 0], color=STEEL, stroke_width=9) for y, e in ((-2.0, 5.9), (-2.3, 5.9), (-2.6, 3.6))])
        self.at(5, FadeIn(pap, shift=U), t=.4)
        self.play(LaggedStart(*[Create(m) for m in ln], lag_ratio=.9), run_time=1.3)

    def s09(self):
        self.lab("#D5E3EE", "#8FA9C4", "#B4C7DA")
        rng = np.random.default_rng(4)
        rain = VGroup(*[Line([0, 0, 0], [-.08, -.4, 0], color=BLUE, stroke_width=5).set_stroke(opacity=.45).move_to([rng.uniform(-7, 7), rng.uniform(-4, 4), 0]) for _ in range(45)])

        def fall(g, dt):
            for m in g:
                m.shift([-.9 * dt, -5 * dt, 0])
                if m.get_y() < -4.3:
                    m.shift([.9 * 1.7, 8.6, 0])
        rain.add_updater(fall)
        self.add(rain)
        o = self.host([-5.3, -1.1, 0], 2.7)
        self.quiz()
        a, c = card("비가 와서", CREAM, 54), card("썼어요", CREAM, 54)
        bl = VGroup(DashedRect(3.0, .95), txt("?", 60, ORANGE))
        row = VGroup(a, bl, c).arrange(R_, buff=.25).move_to([1.75, 1.6, 0])
        self.at(1, self.pop(a, bl, c), t=1.2)
        u, f = umbrella(1.9).move_to([.3, -.9, 0]), fridge(2.1).move_to([4.5, -.9, 0])
        self.at(2, self.pop(card("1", BLUE, 46, WHITE).move_to([-1.35, -.9, 0]), u), t=.8)
        self.play(self.pop(card("2", VIO, 46, WHITE).move_to([3.1, -.9, 0]), f), run_time=.7)
        self.think(3, [2.35, -.9, 0])
        t = txt("우산을", 54, RED).move_to(bl)
        self.at(4, FadeOut(bl[1]), FadeIn(t, scale=.5), Create(Circle(1.35, color=RED, stroke_width=14).move_to(u)), self.hop(o, .6), t=.8)
        self.at(5, FadeIn(card("확률 높음", GREEN, 38, WHITE).move_to([.3, -2.65, 0]), card("확률 낮음", STEEL, 38, WHITE).move_to([4.5, -2.65, 0]), shift=.4 * U), f.animate.set_opacity(.35), t=.7)

    def s10(self):
        self.lab("#FCE4EC", "#E79CB4", "#F2BFD0")
        o = self.host([-5.4, -1.2, 0], 2.5)
        self.title("비밀 3", VIO)
        r = robot(3.0).move_to([-1.8, -1.1, 0])
        self.at(0, FadeIn(r, shift=U), FadeIn(txt("!", 120, RED).move_to([.1, .2, 0])), t=.7)
        ex = self.mobjects[-1]
        a = bubble("토끼는 풀을 먹어요", WHITE, 42).move_to([3.4, 1.7, 0])
        b = bubble("토끼는 바다에 살아요", WHITE, 42).move_to([3.4, -.05, 0])
        self.at(1, FadeOut(ex), self.pop(a, b), t=1.0)
        self.at(2, FadeIn(check_mark(.35).move_to([6.35, 1.75, 0]), scale=.4), t=.35)
        self.play(FadeIn(cross(.35).move_to([6.5, 0, 0]), scale=.4), Wiggle(b), run_time=.7)
        self.at(3, a.animate.set_opacity(.35), b.animate.scale(1.08), r.lamp.animate.set_fill(YELLOW), t=.8)
        self.at(4, self.pop(card("환각", VIO, 90, WHITE).move_to([3.5, -2.1, 0])), t=.8)
        self.at(5, FadeIn(self.qmark([.35, -2.0, 0], 120), scale=.4), self.hop(o), t=.9)

    def s11(self):
        self.lab("#DDF2E3", "#7CC58A", "#A9DBB2")
        o = self.host([-5.5, -1.2, 0], 2.5)
        c = np.array([.0, .35, 0])
        p = puzzle(1.5)
        p.shift(c)
        fr = cut(RoundedRectangle(corner_radius=.1, width=4.9, height=4.9), BROWN).move_to(c)
        hole = paper(Rectangle(width=1.5, height=1.5), "#5E3B21").move_to(c)
        real = p[4]
        self.add(fr, hole)
        oth = [m for i, m in enumerate(p) if i != 4]
        oth = [oth[3], oth[4], oth[5], oth[6], oth[7], oth[0], oth[2], oth[1]]
        self.at(0, LaggedStart(*[FadeIn(m, shift=.5 * D) for m in oth], lag_ratio=.12), t=1.3)
        ring = Circle(1.0, color=RED, stroke_width=12).move_to(c).set_z_index(3)
        self.at(1, Create(ring), t=.7)
        fake = VGroup(paper(Rectangle(width=1.5, height=1.5), CREAM, NAVY, 4), paper(Star(5, outer_radius=.45, inner_radius=.2), VIO)).move_to([4.8, .2, 0]).set_z_index(2)
        sc = scissors(1.3).move_to([4.8, 1.9, 0])
        self.at(2, FadeOut(ring), FadeIn(fake), FadeIn(sc), t=.5)
        self.play(FadeOut(sc), fake.animate(rate_func=rf.ease_out_back).move_to(c), run_time=.8)
        al = VGroup(fr, hole, *oth, fake)
        self.at(3, al.animate.scale(.45), t=1.0)
        self.at(4, al.animate.scale(1 / .45), t=.6)
        g = VGroup(glass(2.6)).move_to(c + [.35, -.35, 0]).set_z_index(4)
        rp = photo(real, 2.1, 2.1).move_to([4.9, 1.9, 0])
        self.play(FadeIn(g, shift=L), FadeIn(rp, shift=D), FadeIn(txt("진짜 조각", 36).move_to([4.9, .55, 0])), run_time=.6)
        self.at(5, FadeOut(g), self.pop(card("환각", VIO, 86, WHITE).move_to([4.9, -1.1, 0])), Indicate(fake, 1.2, color=None), t=.9)

    def s12(self):
        self.lab()
        o = self.host([-5.6, -1.4, 0], 2.3)
        r = robot(3.2).move_to([.2, -.9, 0])
        self.add(r)
        q = bubble("우리 반 친구들 별명은?", YELLOW, 38, side=-1).move_to([-3.6, 1.5, 0])
        self.at(0, FadeIn(q, scale=.5), t=.5)
        self.play(FadeIn(self.qmark([.2, 1.6, 0], 90)), run_time=.3)
        mk = self.mobjects[-1]
        a = bubble("모르겠어요", WHITE, 44, side=-1).move_to([3.6, 1.9, 0])
        self.at(1, FadeIn(a, scale=.5), t=.5)
        self.play(FadeIn(cross(.55).move_to(a), scale=.4), run_time=.4)
        xx = self.mobjects[-1]
        b = bubble("아마 번개와 구름!", PINK, 46, side=-1).move_to([3.7, 1.9, 0])
        self.at(2, FadeOut(a, xx, mk), FadeIn(b, scale=.5), t=.6)
        self.play(FadeIn(card("추측", RED, 48, WHITE).move_to([5.6, .75, 0]), scale=.5), run_time=.4)
        self.at(3, r.animate(rate_func=there_and_back).rotate(.1), t=.9)
        k = book(2.0, GREEN, "자료").move_to([4.4, -1.3, 0])
        self.at(4, FadeOut(q), FadeIn(k, shift=U), t=.7)
        g = glass(1.7).move_to([2.9, -.6, 0]).set_z_index(4)
        self.at(5, FadeIn(g), t=.25)
        self.play(g.animate.move_to([5.2, -1.0, 0]), run_time=.7)
        self.play(FadeIn(check_mark(.55).move_to([6.35, -2.3, 0]).set_z_index(5), scale=.4), self.hop(o), run_time=.6)

    def s13(self):
        self.lab("#D5E9F7", "#8FB9DD", "#B4D2EA")
        o = self.host([-5.3, -1.1, 0], 2.7)
        self.quiz("마지막 퀴즈")
        lib = bank(3.6, "도서관").move_to([-.6, -.75, 0])
        self.at(1, self.pop(lib), t=.8)
        r = robot(2.5).move_to([5.4, -1.3, 0])
        b = bubble("아침 7시에 열어요!", WHITE, 42, side=1).move_to([3.9, 1.5, 0])
        self.at(2, FadeIn(r, shift=2 * L), FadeIn(b, scale=.5), t=.8)
        go, ck = card("바로 가기", RED, 42, WHITE).move_to([2.9, -.35, 0]), card("확인하기", GREEN, 42, WHITE).move_to([2.9, -1.55, 0])
        self.at(3, self.pop(go, ck), t=1.0)
        self.think(3, [-3.0, 1.9, 0])
        self.at(4, go.animate.set_opacity(.25), Indicate(ck, 1.25, color=None), self.hop(o, .6), t=.9)
        s = VGroup(cut(RoundedRectangle(corner_radius=.1, width=3.3, height=1.5), YELLOW), txt("도서관 안내", 36).shift(.4 * U), txt("여는 시간 9시", 46, RED).shift(.22 * D)).move_to([-.6, 1.75, 0])
        self.at(5, FadeIn(s, shift=D), t=.6)
        self.play(FadeIn(cross(.5).move_to(b), scale=.4), run_time=.4)

    def s14(self):
        self.lab("#EDE4FA", "#A998DE", "#C6BAEC")
        a = VGroup(*[bun(.42).move_to([x, .4, 0]) for x in (-.6, .15, .8)], cut(RoundedRectangle(corner_radius=.1, width=2.5, height=.85), "#C98A4B"))
        b = VGroup(*[stone(s, 1.3).move_to([i * 1.0 - 1.0, i * .42 - .42, 0]) for i, s in enumerate(("말", "을", "이어"))])
        p = puzzle(.55)
        p[4].become(VGroup(paper(Rectangle(width=.55, height=.55), CREAM, NAVY, 4), paper(Star(5, outer_radius=.18, inner_radius=.08), VIO)).move_to(p[4]))
        self.outro([(a, "학습 데이터", BLUE), (b, "언어 모델", GREEN), (p, "환각", VIO)], "세 가지 비밀")

    def thumb_props(self):
        return [robot(2.9).move_to([1.35, .1, 0]), bubble("고양이는 알을 낳아요!", WHITE, 46, side=-1).move_to([3.6, 2.9, 0]), cross(.55).move_to([6.1, 1.9, 0])]


def DashedRect(w, h):
    p = [[-w / 2, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2, 0], [-w / 2, -h / 2, 0]]
    return VGroup(*[DashedLine(p[i], p[(i + 1) % 4], dash_length=.16, color=NAVY, stroke_width=6) for i in range(4)])
