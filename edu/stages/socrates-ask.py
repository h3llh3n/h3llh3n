"""소크라테스는 왜 자꾸 물어봤을까?"""
from edu.pipeline.stage import *

VIO, BLUE, SAND, STONE, SEA = "#7B6BD6", "#3C7DC4", "#F0D79A", "#E9E3D3", "#5BB8DC"


def sage(h=3.4, robe=WHITE, beard="#D9DEE2", label=None):
    """옛 그리스 옷을 입은 철학자. 실제 초상이 아니라 새로 그린 모습"""
    g = VGroup(*[paper(Ellipse(.42, .18), BROWN).move_to([x, -1.86, 0]) for x in (-.28, .28)])
    g.add(cut(Polygon([-.5, .35, 0], [.5, .35, 0], [.78, -1.8, 0], [-.78, -1.8, 0]), robe))
    g.add(paper(Polygon([-.5, .35, 0], [-.05, .35, 0], [.74, -1.4, 0], [.4, -1.8, 0]), VIO))
    g.add(*[Line([x, -.6, 0], [x * 1.35, -1.75, 0], color="#C9CFD4", stroke_width=4) for x in (-.4, -.15)])
    g.add(paper(RoundedRectangle(corner_radius=.1, width=.24, height=1.0), "#F3C79B").rotate(-.75).move_to([.72, .05, 0]))
    g.add(paper(Circle(.55), "#F3C79B").move_to([0, .95, 0]), paper(Ellipse(.95, .85), beard).move_to([0, .58, 0]), paper(Ellipse(.78, .5), "#F3C79B").move_to([0, 1.0, 0]))
    g.add(*[paper(Circle(.19), beard).move_to([x, 1.05, 0]) for x in (-.55, .55)], *[paper(Circle(.06), NAVY).move_to([x, 1.02, 0]) for x in (-.18, .18)])
    g.add(*[Line([x - .1, 1.17, 0], [x + .1, 1.19, 0], color=beard, stroke_width=9) for x in (-.18, .18)])
    g.add(paper(Ellipse(.17, .22), "#E3AE7C").move_to([0, .87, 0]), Arc(.14, PI * 1.15, PI * .7, color=RED, stroke_width=6).move_to([0, .66, 0]))
    if label:
        g.add(card(label, CREAM, 30, NAVY, .18).move_to([0, -2.25, 0]))
    return g.scale(h / 3.5)


def column(h=4.0):
    return VGroup(paper(Rectangle(width=.8, height=h), STONE), *[Line([x, -h / 2, 0], [x, h / 2, 0], color="#CFC7B2", stroke_width=5) for x in (-.2, 0, .2)],
                  paper(Rectangle(width=1.15, height=.25), "#D8D0BB").move_to([0, h / 2, 0]), paper(Rectangle(width=1.15, height=.25), "#D8D0BB").move_to([0, -h / 2, 0]))


def bubble(s, color=WHITE, size=44, left=True, ink=NAVY):
    """말풍선. left 면 꼬리가 왼쪽 아래"""
    c = card(s, color, size, ink)
    k = -1 if left else 1
    x, y = c[0][1].get_corner(D + (L if left else R_))[:2]
    tail = paper(Polygon([x - k * .35, y + .06, 0], [x - k * .85, y + .06, 0], [x - k * .15, y - .42, 0]), color)
    return VGroup(c[0], tail, c[1])


def treasure(h=1.2):
    return VGroup(cut(RoundedRectangle(corner_radius=.08, width=1.7, height=.8), BROWN).shift(.25 * D), cut(RoundedRectangle(corner_radius=.2, width=1.7, height=.55), "#A36B40").shift(.4 * U),
                  paper(Rectangle(width=1.7, height=.1), YELLOW).shift(.14 * U), paper(RoundedRectangle(corner_radius=.05, width=.3, height=.36), YELLOW).shift(.05 * U)).scale(h / 1.35)


def shovel(h=2.0):
    return VGroup(paper(Rectangle(width=.13, height=1.4), BROWN).shift(.35 * U), paper(RoundedRectangle(corner_radius=.06, width=.55, height=.15), BROWN).shift(1.05 * U),
                  cut(Polygon([-.33, -.3, 0], [.33, -.3, 0], [.3, -.8, 0], [0, -1.12, 0], [-.3, -.8, 0]), GRAY, .04)).scale(h / 2.25)


def suitcase(h=2.0):
    g = VGroup(*[Line([x, .8, 0], [x, 1.35, 0], color=NAVY, stroke_width=9) for x in (-.3, .3)], Line([-.36, 1.35, 0], [.36, 1.35, 0], color=NAVY, stroke_width=14))
    g.add(cut(RoundedRectangle(corner_radius=.16, width=1.35, height=1.75), ORANGE), *[Line([x, -.65, 0], [x, .65, 0], color="#C9560F", stroke_width=6) for x in (-.35, 0, .35)])
    return g.add(*[VGroup(paper(Circle(.17), NAVY), paper(Circle(.06), CREAM)).move_to([x, -1.02, 0]) for x in (-.45, .45)]).scale(h / 2.6)


def claim(s="모두", r=1.5, color=RED):
    return VGroup(cut(Circle(r), color), paper(Triangle(), color).scale(.2).move_to([0, -r - .05, 0]), paper(Ellipse(r * .4, r * .25), "#F08A78").move_to([-r * .45, r * .55, 0]).rotate(.6), txt(s, 100, WHITE).scale(r / 1.5))


def needle(w=2.0):
    return VGroup(paper(Polygon([-1, .03, 0], [.8, .09, 0], [1, 0, 0], [.8, -.09, 0], [-1, -.03, 0]), "#8795A1", NAVY, 2), Circle(.07, color=NAVY, stroke_width=4).set_fill(CREAM, 1).move_to([.75, 0, 0])).scale(w / 2)


def paper_map(w=6.4):
    """[1]=땅 조각들 [2]=빈칸"""
    base = VGroup(cut(RoundedRectangle(corner_radius=.1, width=6.4, height=3.7), "#F3DFB4"), *[Line([x, -1.8, 0], [x, 1.8, 0], color="#DDC48E", stroke_width=5) for x in (-1.6, 0, 1.6)])
    land = VGroup(paper(Ellipse(2.2, 1.3), "#9CC98A").move_to([-1.9, .8, 0]), paper(Ellipse(1.7, 1.0), "#9CC98A").move_to([-1.6, -1.0, 0]), paper(Ellipse(1.9, .9), "#9CC98A").move_to([1.8, 1.15, 0]),
                  *[paper(Triangle(), "#6FA45E").scale(.25).move_to(p) for p in ([-2.3, .85, 0], [-1.7, .95, 0], [-1.6, -.95, 0], [1.6, 1.15, 0])])
    blank = VGroup(paper(RoundedRectangle(corner_radius=.3, width=2.5, height=1.7), WHITE), RoundedRectangle(corner_radius=.3, width=2.5, height=1.7, color=RED, stroke_width=6))
    return VGroup(base, land, blank.move_to([1.5, -.6, 0])).scale(w / 6.4)


def bulb(h=1.0):
    return VGroup(paper(Circle(.4), YELLOW, NAVY, 4).shift(.15 * U), paper(RoundedRectangle(corner_radius=.05, width=.36, height=.28), ORANGE, NAVY, 3).shift(.36 * D)).scale(h / 1.05)


def litter(h=.5):
    return VGroup(cut(Polygon([-.4, -.2, 0], [-.25, .3, 0], [.1, .18, 0], [.38, .32, 0], [.42, -.15, 0], [.05, -.33, 0]), "#DDE3E8", .04), Line([-.2, .05, 0], [.2, -.05, 0], color=GRAY, stroke_width=4)).scale(h / .65)


def mark(ok=True, s=.3):
    if ok:
        return VMobject().set_points_as_corners([[-s, 0, 0], [-s * .25, -s * .7, 0], [s, s * .8, 0]]).set_stroke(LEAF, 11)
    return VGroup(Line([-s, -s, 0], [s, s, 0]), Line([-s, s, 0], [s, -s, 0])).set_stroke(RED, 13)


class Video(Stage):
    def greece(self, color="#D8ECF8"):
        self.back(color, "#DDCB9A", "#C7D6A0")

    def s01(self):
        self.greece()
        for x in (-1.6, 6.3):
            self.add(column(4.4).move_to([x, .1, 0]))
        self.add(paper(Polygon([-2.6, 2.4, 0], [7.4, 2.4, 0], [2.35, 3.9, 0]), "#D8D0BB"))
        o = self.host([-5.2, -1.0, 0], 2.9)
        self.at(0, self.flap(o), t=1.5)
        self.at(1, self.hop(o, .4), t=.8)
        s = sage(3.8).move_to([9.5, -.7, 0])
        self.add(s)
        self.at(2, s.animate(rate_func=rf.ease_out_sine).move_to([2.6, -.7, 0]), t=1.6)
        n = card("소크라테스", VIO, 46, WHITE).move_to([2.6, -3.1, 0])
        self.at(3, self.pop(n), t=.7)
        q = VGroup(*[bubble("?", c, 70).move_to(p) for c, p in ((YELLOW, [4.7, 1.5, 0]), (WHITE, [.3, 1.4, 0]), (PINK, [4.9, -.2, 0]))])
        self.at(4, self.pop(*q), t=1.5)
        self.at(5, LaggedStart(*[GrowFromCenter(card(str(i + 1), c, 56, WHITE).move_to([-6.2 + i * 1.3, 2.6, 0])) for i, c in enumerate((BLUE, ORANGE, VIO))], lag_ratio=.35), t=1.3)

    def s02(self):
        self.greece("#EDE4FA")
        o = self.host([-5.4, -1.1, 0], 2.5)
        t = self.title("비밀 1", BLUE)
        b = VGroup(cut(RoundedRectangle(corner_radius=.08, width=2.0, height=1.4), BROWN), paper(Rectangle(width=1.75, height=1.2), CREAM), txt("플라톤", 40)).move_to([-1.9, -.9, 0])
        self.at(1, FadeIn(b, shift=U), t=.7)
        s = sage(3.7).move_to([1.9, -.8, 0])
        self.at(2, FadeIn(s, shift=L), t=.8)
        bub = bubble("나는 모른다는 걸 알아", WHITE, 46).move_to([3.95, 1.65, 0])
        dots = VGroup(*[paper(Circle(r), WHITE).move_to(p) for r, p in ((.12, [2.9, .8, 0]), (.17, [3.2, 1.1, 0]))])
        self.at(3, LaggedStart(FadeIn(dots), GrowFromCenter(bub[0]), FadeIn(bub[2]), lag_ratio=.3), t=1.0)
        q = txt("?", 150, ORANGE).move_to([5.4, -.4, 0])
        self.at(4, self.pop(q), t=.7)
        w = card("무지의 자각", BLUE, 84, WHITE).move_to([2.6, 2.0, 0])
        self.at(5, FadeOut(bub[0]), FadeOut(bub[2]), FadeOut(dots), FadeOut(t), FadeOut(q), GrowFromCenter(w, rate_func=rf.ease_out_back), t=.8)

    def s03(self):
        self.back("#DFF1E4", "#8CC29A", "#B4DABE")
        o = self.host([-5.5, -1.1, 0], 2.4)
        m = paper_map(7.0).move_to([1.6, .1, 0])
        m.save_state()
        m.stretch(.03, 0)
        self.at(0, m.animate(rate_func=rf.ease_out_sine).restore(), t=1.1)
        self.at(1, Indicate(m[2], 1.12, color=None), t=1.2)
        q = txt("?", 110, RED).move_to(m[2])
        self.at(2, self.pop(q), t=.7)
        a, z = m[1][0].get_center() + [.2, -.2, 0], m[2].get_center()
        flag = VGroup(Line([0, 0, 0], [0, .9, 0], color=NAVY, stroke_width=8), paper(Polygon([0, .9, 0], [.6, .68, 0], [0, .46, 0]), RED)).move_to(a)
        road = DashedLine(a, z + [-1.0, .3, 0], color=NAVY, stroke_width=9)
        self.at(3, FadeIn(flag), t=.3)
        self.play(Create(road), flag.animate.move_to(z + [-.75, .35, 0]), run_time=1.3)
        self.at(4, self.pop(card("무지의 자각", BLUE, 56, WHITE).move_to([1.6, 2.95, 0])), t=.8)
        self.at(5, q.animate(rate_func=there_and_back).scale(1.35), self.hop(o, .5), t=1.2)

    def s04(self):
        self.greece("#FBEBD3")
        o = self.host([-5.7, -1.2, 0], 2.2)
        c = VGroup(column(2.6).move_to([-3.3, -.7, 0]), card("아테네", BLUE, 42, WHITE).move_to([-3.3, 1.2, 0]))
        s = sage(3.0).move_to([-1.3, -.9, 0])
        self.at(0, FadeIn(c, shift=U), FadeIn(s, shift=U), t=.9)
        bk = VGroup(cut(Polygon([-1.1, .65, 0], [0, .5, 0], [1.1, .65, 0], [1.1, -.65, 0], [0, -.8, 0], [-1.1, -.65, 0]), CREAM), Line([0, .5, 0], [0, -.8, 0], color=NAVY, stroke_width=5)).move_to([1.3, .9, 0])
        no = txt("쓴 책 없음", 34, RED).move_to([1.3, -.1, 0])
        self.at(1, FadeIn(bk, scale=.6), FadeIn(no), t=.8)
        p = sage(2.8, "#CFE6F5", BROWN).move_to([4.6, -1.0, 0])
        lines = VGroup(*[Line([x, y, 0], [x + .75, y, 0], color=NAVY, stroke_width=5) for x in (.4, 1.45) for y in (1.25, 1.0, .75, .5)])
        self.at(2, FadeIn(p, shift=L), FadeIn(card("플라톤", ORANGE, 38, WHITE).move_to([4.6, .95, 0])), t=.6)
        self.play(FadeOut(no), LaggedStart(*[Create(x) for x in lines], lag_ratio=.12), run_time=1.2)
        self.at(3, self.pop(bubble("왜?", YELLOW, 46).move_to([-.7, 1.75, 0])), t=.7)
        ch = VGroup(card("모름을 앎", BLUE, 42, WHITE), arrow(True, NAVY, .55).rotate(-PI / 2), card("질문", ORANGE, 42, WHITE), arrow(True, NAVY, .55).rotate(-PI / 2), card("배움", LEAF, 42, WHITE)).arrange(R_, buff=.3).move_to([1.4, 3.05, 0])
        self.at(4, self.pop(ch[0]), t=.7)
        self.at(5, LaggedStart(*[GrowFromCenter(x, rate_func=rf.ease_out_back) for x in ch[1:]], lag_ratio=.25), t=1.3)

    def s05(self):
        self.camera.background_color = "#CDEBF6"
        self.water(-.4, "#8FD0E8")
        self.water(-1.0, SEA)
        self.add(paper(Rectangle(width=15.2, height=2.2), SAND).move_to([0, -3.3, 0]))
        o = self.host([-5.6, -1.0, 0], 2.4)
        self.title("한 줄 퀴즈", ORANGE, 3.05, 60)
        q = card("바다는 왜 짤까?", YELLOW, 50).move_to([3.6, 1.75, 0])
        self.at(1, self.pop(q), t=.8)
        a, b = child(ORANGE, h=2.3).move_to([-1.4, -1.5, 0]), child(VIO, NAVY, 2.3).move_to([3.2, -1.5, 0])
        na, nb = card("별이", CREAM, 34).move_to([-1.4, -3.1, 0]), card("달이", CREAM, 34).move_to([3.2, -3.1, 0])
        self.at(2, FadeIn(a, na), t=.4)
        self.play(self.pop(bubble("다 알아!", WHITE, 40).move_to([.1, .35, 0])), run_time=.5)
        self.play(FadeIn(b, nb), run_time=.3)
        self.play(self.pop(bubble("모르겠어", WHITE, 40).move_to([4.8, .35, 0])), run_time=.5)
        self.think(3, [6.4, 3.05, 0])
        self.at(4, b.animate(rate_func=there_and_back).shift(.7 * U), Indicate(nb, 1.4, color=None), self.hop(o, .6), t=1.0)
        self.at(5, FadeOut(q), self.pop(bubble("왜 짠지 궁금해!", YELLOW, 46).move_to([4.0, 1.75, 0])), t=.8)

    def s06(self):
        self.back("#FBE3DC", "#E79C86", "#F2BFAF")
        o = self.host([-5.4, -1.1, 0], 2.5)
        t = self.title("비밀 2", ORANGE)
        s, k = sage(3.0).move_to([-2.3, -1.2, 0]), child(TEAL, h=2.1).move_to([5.8, -1.7, 0])
        self.play(FadeIn(s, k), run_time=.4)
        b1 = bubble("친구란 뭘까?", YELLOW, 44).move_to([1.2, 1.55, 0])
        b2 = bubble("같이 노는 사람!", WHITE, 44, False).move_to([2.9, .43, 0])
        b3 = bubble("못 놀면 친구 아냐?", YELLOW, 44).move_to([1.5, -.7, 0])
        b4 = bubble("음, 그래도 친구!", WHITE, 44, False).move_to([2.7, -1.85, 0])
        for i, (b, d) in enumerate(((b1, R_), (b2, L), (b3, R_), (b4, L)), 1):
            self.at(i, FadeIn(b, shift=.6 * d), t=.6)
        w = card("문답법", ORANGE, 120, WHITE).move_to([1.7, .2, 0]).set_z_index(5)
        self.at(5, FadeOut(t), *[b.animate.set_opacity(.25) for b in (b1, b2, b3, b4)], GrowFromCenter(w, rate_func=rf.ease_out_back), t=.8)

    def s07(self):
        self.camera.background_color = "#CDEBF6"
        self.add(paper(Circle(.6), YELLOW).move_to([6.0, 3.0, 0]))
        self.water(.55, "#8FD0E8", bottom=-1)
        self.add(paper(Rectangle(width=15.2, height=4.8), SAND).move_to([0, -2.2, 0]), paper(Rectangle(width=15.2, height=2.6), "#E3C27C").move_to([0, -3.3, 0]))
        o = self.host([-5.4, .5, 0], 2.4)
        X = 1.6
        box = treasure(1.15).move_to([X, -2.55, 0])
        dep = ValueTracker(.02)
        hole = always_redraw(lambda: paper(Polygon([X - 1.5, .2, 0], [X + 1.5, .2, 0], [X + 1.5 - dep.get_value() * .16, .2 - dep.get_value(), 0], [X - 1.5 + dep.get_value() * .16, .2 - dep.get_value(), 0]), "#B98F4E"))
        self.at(0, FadeIn(box), t=.4)
        self.play(box.animate(rate_func=there_and_back).scale(1.1), run_time=.6)
        self.play(FadeOut(box), run_time=.3)
        self.add(hole)
        sh = shovel(2.2).move_to([X, 2.1, 0]).set_z_index(3)
        self.play(FadeIn(sh, shift=D), run_time=.3)
        pile = [0]

        def dig(i, to, **k):
            self.at(i, sh.animate(rate_func=rf.ease_in_quad).move_to([X, 1.1 - dep.get_value(), 0]), t=.4)
            lump = paper(Ellipse(1.0, .55), SAND, "#D3B067", 3).move_to([X, .2 - dep.get_value(), 0]).set_z_index(3)
            pile[0] += 1
            self.play(dep.animate.set_value(to), sh.animate.move_to([X, 2.1, 0]), MoveAlongPath(lump, ArcBetweenPoints(lump.get_center(), np.array([4.7 + (pile[0] % 2) * .5, .1 + pile[0] * .22, 0]), angle=-1.2)), run_time=.9)
        dig(1, .9)
        dig(2, 1.7)
        self.at(3, self.pop(card("삽 = 질문", ORANGE, 56, WHITE).move_to([-1.6, 2.9, 0])), t=.8)
        self.play(FadeIn(txt("왜?", 40, WHITE).move_to([X, -1.0, 0])), run_time=.4)
        dig(4, 3.3)
        box.move_to([X, -2.5, 0]).set_z_index(2)
        rays = VGroup(*[Line([X + .95 * np.cos(a), -2.4 + .85 * np.sin(a), 0], [X + 1.35 * np.cos(a), -2.4 + 1.2 * np.sin(a), 0], color=YELLOW, stroke_width=9) for a in np.linspace(.3, PI - .3, 6)]).set_z_index(2)
        self.at(5, FadeIn(box, scale=.5), self.hop(o, .5), t=.6)
        self.play(LaggedStart(*[Create(r) for r in rays], lag_ratio=.1), run_time=.7)

    def s08(self):
        self.greece("#E4F0DC")
        o = self.host([-5.6, -1.2, 0], 2.2)
        s, k = sage(3.6).move_to([-1.6, -.9, 0]), child(ORANGE, h=2.4).move_to([4.2, -1.5, 0])
        self.play(FadeIn(s, k), run_time=.4)
        ans = card("답", CREAM, 70).move_to([1.2, .6, 0])
        self.at(0, FadeIn(ans), t=.4)
        self.play(FadeIn(mark(False, .65).move_to(ans)), run_time=.4)
        x = self.mobjects[-1]
        qs = VGroup(*[bubble(w, YELLOW, 42).move_to([-.2, 1.75, 0]) for w in ("왜?", "정말?", "예를 들면?")])
        self.at(1, FadeOut(ans, x), LaggedStart(*[FadeIn(q, scale=.4) for q in qs], lag_ratio=.3), qs[0].animate.move_to([1.0, .3, 0]), qs[1].animate.move_to([1.6, 1.35, 0]), qs[2].animate.move_to([.9, 2.4, 0]), t=1.5)
        self.at(2, FadeIn(card("산파", VIO, 60, WHITE).move_to([-1.6, 2.2, 0]), shift=D), FadeOut(qs[2]), t=.8)
        lab = card("산파: 아기 낳기를 돕는 사람", CREAM, 38).move_to([2.9, 3.15, 0])
        self.at(3, self.pop(lab), t=.8)
        self.at(4, LaggedStart(*[q.animate(rate_func=rf.ease_in_quad).move_to([4.2, -.1, 0]).scale(.2) for q in qs[:2]], lag_ratio=.3), t=1.0)
        self.remove(*qs)
        b = bulb(1.3).move_to([4.2, .75, 0])
        ray = VGroup(*[Line([4.2 + .85 * np.cos(a), .9 + .85 * np.sin(a), 0], [4.2 + 1.2 * np.cos(a), .9 + 1.2 * np.sin(a), 0], color=ORANGE, stroke_width=9) for a in np.linspace(-.2, PI + .2, 7)])
        self.at(5, GrowFromCenter(b, rate_func=rf.ease_out_back), k.animate(rate_func=there_and_back).shift(.3 * U), t=.7)
        self.play(LaggedStart(*[Create(r) for r in ray], lag_ratio=.08), FadeIn(card("내 생각!", LEAF, 40, WHITE).move_to([1.8, 1.2, 0])), run_time=.8)

    def s09(self):
        self.back("#D5DEEA", "#8FA6BD", "#B2C3D4")
        rng = np.random.default_rng(3)
        rain = VGroup(*[Line([0, 0, 0], [-.07, -.35, 0], color="#8DB4D8", stroke_width=5).move_to([rng.uniform(-7, 7), rng.uniform(-4, 4), 0]) for _ in range(40)])
        rain.add_updater(lambda g, dt: [m.shift(5 * dt * D) if m.get_y() > -4.2 else m.shift(8.4 * U) for m in g])
        self.add(rain)
        o = self.host([-5.6, -1.1, 0], 2.4)
        self.title("한 줄 퀴즈", ORANGE, 3.05, 60)
        k = child(BLUE, h=2.2).move_to([-2.4, -1.7, 0])
        self.at(0, FadeIn(k, shift=U), t=.4)
        self.play(self.pop(bubble("비 오는 날 싫어!", WHITE, 42).move_to([-.6, 1.5, 0])), run_time=.6)
        c1 = VGroup(card("1", TEAL, 50, WHITE), card("아니야. 비는 좋아!", CREAM, 46)).arrange(R_, buff=.2).move_to([3.0, .1, 0])
        c2 = VGroup(card("2", VIO, 50, WHITE), card("왜 그렇게 생각해?", CREAM, 46)).arrange(R_, buff=.2).move_to([3.0, -1.5, 0])
        self.at(1, FadeIn(c1, shift=2 * L), t=.8)
        self.at(2, FadeIn(c2, shift=2 * L), t=.8)
        self.think(3, [6.4, 3.05, 0])
        ring = RoundedRectangle(corner_radius=.3, width=c2.width + .4, height=c2.height + .4, color=RED, stroke_width=13).move_to(c2)
        self.at(4, Create(ring), c1.animate.set_opacity(.35), self.hop(o, .6), t=.9)
        self.at(5, self.pop(bubble("신발이 젖어서!", YELLOW, 42).move_to([3.8, 1.5, 0])), t=.8)

    def s10(self):
        self.back("#EDE4FA", "#A998DE", "#C6BAEC")
        o = self.host([-5.5, -1.1, 0], 2.4)
        t = self.title("비밀 3", VIO)
        b = bubble("착한 일은 모두 칭찬받아!", WHITE, 48).move_to([1.6, 1.5, 0])
        self.at(1, self.pop(b), t=.8)
        q = txt("정말?", 72, ORANGE).move_to([5.9, 2.9, 0])
        self.at(2, self.pop(q), t=.7)
        night = paper(RoundedRectangle(corner_radius=.3, width=7.6, height=3.4), "#2A2F5B").move_to([2.0, -1.35, 0])
        beam = paper(Polygon([2.4, .35, 0], [.6, -2.7, 0], [4.2, -2.7, 0]), "#FFE9A0").set_opacity(.35)
        k, l = child(TEAL, h=1.9).move_to([-1.0, -1.75, 0]), litter(.55).move_to([2.9, -2.45, 0])
        self.at(3, FadeIn(night), t=.3)
        self.play(FadeIn(beam, k, l), run_time=.3)
        self.play(k.animate(rate_func=rf.ease_in_out_sine).move_to([2.0, -1.75, 0]), run_time=.9)
        self.play(l.animate.move_to([2.75, -1.55, 0]), run_time=.4)
        self.at(4, FadeIn(card("본 사람 0명", CREAM, 38).move_to([4.3, -.25, 0])), t=.7)
        w = card("반례", VIO, 110, WHITE).move_to([1.6, 1.85, 0]).set_z_index(5)
        self.at(5, FadeOut(b, q, t), GrowFromCenter(w, rate_func=rf.ease_out_back), t=.8)

    def s11(self):
        self.back("#D6F1FA", "#7CC58A", "#A9DBB2")
        o = self.host([-5.5, -1.1, 0], 2.4)
        s = VMobject().set_points_smoothly([np.array(p) for p in ([1.2, -.9, 0], [1.4, -1.6, 0], [1.0, -2.2, 0], [1.2, -2.9, 0])]).set_stroke(NAVY, 6)
        b = claim("", 1.75).move_to([1.2, .85, 0])
        self.at(0, GrowFromCenter(b, rate_func=rf.ease_out_back), Create(s), t=1.2)
        self.bob(b, .08, 2)
        w = txt("모두", 120, WHITE).move_to([1.2, .9, 0]).set_z_index(2)
        self.at(1, self.pop(w), t=.8)
        n = needle(2.0).move_to([6.1, .9, 0]).set_z_index(3)
        lab = card("반례", VIO, 50, WHITE).move_to([5.6, 1.9, 0])
        self.at(2, FadeIn(n, shift=L), self.pop(lab), t=.8)
        self.at(3, n.animate(rate_func=rf.ease_in_out_sine).move_to([4.2, .9, 0]), t=1.1)
        self.until(self.data["lines"][4]["at"])
        n.move_to([3.6, .9, 0])
        b.clear_updaters()
        rng = np.random.default_rng(7)
        bits = VGroup(*[paper(Polygon(*[[.3 * np.cos(a) * rng.uniform(.6, 1.4), .3 * np.sin(a) * rng.uniform(.6, 1.4), 0] for a in np.linspace(0, 5, 5)]), RED).move_to([1.2, .85, 0]) for _ in range(22)])
        boom = paper(Star(12, outer_radius=2.6, inner_radius=1.5), YELLOW).move_to([1.2, .85, 0])
        self.remove(b, w)
        self.add(boom, bits)
        pw = txt("펑!", 150, RED).move_to([1.2, .85, 0]).set_z_index(4)
        self.play(GrowFromCenter(pw), boom.animate.scale(1.15).set_opacity(0), *[m.animate(rate_func=rf.ease_out_sine).shift([3.6 * np.cos(i * TAU / 22), 2.4 * np.sin(i * TAU / 22), 0]).rotate(i) for i, m in enumerate(bits)], run_time=.8)
        self.play(*[m.animate.shift(5 * D).set_opacity(0) for m in bits], run_time=.8)
        self.at(5, FadeOut(pw, n), self.pop(card("하나면 충분!", VIO, 70, WHITE).move_to([1.2, .9, 0])), self.hop(o, .6), t=.9)

    def s12(self):
        self.back("#FFF0C9", "#F0B544", "#F6CC78")
        o = self.host([-5.6, -1.1, 0], 2.3)
        self.add(cut(RoundedRectangle(corner_radius=.15, width=6.0, height=4.3), WHITE).move_to([.6, -.2, 0]))
        P = [[-1.95 + (i % 8) * .73, 1.35 - (i // 8) * .78, 0] for i in range(40)]
        oks = VGroup(*[mark(True, .2).move_to(p) for p in P])
        self.at(0, LaggedStart(*[FadeIn(m, scale=.3) for m in oks], lag_ratio=.03), t=1.4)
        a = card("모두?", CREAM, 64).move_to([5.4, 1.3, 0])
        self.at(1, self.pop(a), t=.8)
        x = mark(False, .27).move_to(P[21])
        self.at(2, FadeOut(oks[21]), GrowFromCenter(x), t=.5)
        self.play(Create(Circle(.5, color=RED, stroke_width=9).move_to(P[21])), run_time=.5)
        all_ = card("모두", RED, 72, WHITE).move_to([5.4, 1.3, 0])
        self.at(3, FadeOut(a), FadeIn(all_), t=.3)
        ln = Line([4.4, .95, 0], [6.4, 1.65, 0], color=NAVY, stroke_width=14)
        self.play(Create(ln), run_time=.4)
        ar = arrow(False, NAVY, .9).move_to([5.4, 0, 0])
        self.at(4, FadeIn(ar, shift=D), t=.6)
        self.at(5, self.pop(card("어떤", LEAF, 84, WHITE).move_to([5.4, -1.3, 0])), self.hop(o, .5), t=.9)

    def s13(self):
        self.camera.background_color = "#3A3470"
        self.add(paper(Rectangle(width=15.2, height=2.4), "#28234F").move_to([0, -3.1, 0]))
        o = self.host([-5.5, -.9, 0], 2.4)
        self.title("마지막 퀴즈", ORANGE, 3.05, 60)
        c = card("바퀴가 있으면 모두 탈것이다", CREAM, 50).move_to([1.6, 1.65, 0])
        self.at(1, self.pop(c), t=.9)
        self.at(2, Indicate(c, 1.06, color=None), t=.9)
        b, s = bike(TEAL, 1.9).move_to([9, -1.0, 0]), suitcase(2.3).move_to([10, -.85, 0])
        self.add(b, s)
        self.at(3, b.animate(rate_func=rf.ease_out_sine).move_to([-.6, -1.0, 0]), Rotate(b[0], .01), t=1.0)
        self.play(s.animate(rate_func=rf.ease_out_sine).move_to([3.9, -.85, 0]), run_time=.8)
        self.think(3, [6.2, 1.0, 0])
        self.at(4, s.animate(rate_func=rf.ease_out_back).scale(1.25).shift(.2 * U), b.animate.set_opacity(.35), self.hop(o, .6), t=.8)
        self.at(5, self.pop(card("바퀴 O  탈것 X", LEAF, 46, WHITE).move_to([.5, .45, 0])), t=.8)

    def s14(self):
        self.greece("#EDE4FA")
        self.outro([(paper_map(2.3), "무지의 자각", BLUE), (shovel(1.35).rotate(.4), "문답법", ORANGE), (VGroup(claim("모두", .6), needle(.9).move_to([1.15, 0, 0])), "반례", VIO)])

    def thumb_props(self):
        return [bubble("?", WHITE, 150, True, ORANGE).move_to([3.2, 2.6, 0]), bubble("왜?", YELLOW, 80, False).move_to([5.6, 2.7, 0])]
