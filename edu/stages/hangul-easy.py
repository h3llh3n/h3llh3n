"""한글은 왜 배우기 쉬울까?"""
from edu.pipeline.stage import *

HANJI, INK, BLUE, VIO, SKIN = "#FBF1DA", "#2B2B3A", "#3C7DC4", "#7B6BD6", "#F6CBA3"


def tile(s, color=WHITE, h=1.6, ink=INK):
    """글자 타일"""
    t = txt(s, 200, ink)
    t.scale(min(1.0 / t.height, 1.0 / t.width))
    return VGroup(cut(RoundedRectangle(corner_radius=.2, width=1.6, height=1.6), color), t).scale(h / 1.6)


def king(h=4.0):
    """붉은 옷에 검은 관을 쓴 임금. 실제 초상이 아니라 새로 그린 모습"""
    g = VGroup(*[paper(Ellipse(.5, .2), NAVY).move_to([x, -1.9, 0]) for x in (-.3, .3)])
    g.add(cut(Polygon([-.55, .3, 0], [.55, .3, 0], [.95, -1.85, 0], [-.95, -1.85, 0]), RED))
    g.add(*[cut(Polygon([k * .5, .3, 0], [k * 1.15, -.75, 0], [k * .72, -1.0, 0], [k * .35, -.3, 0]), "#B93524", .03) for k in (-1, 1)])
    g.add(paper(Rectangle(width=1.22, height=.16), NAVY).move_to([0, -.75, 0]), paper(Circle(.3), YELLOW).move_to([0, -.2, 0]), Circle(.2, color="#C98A12", stroke_width=4).move_to([0, -.2, 0]))
    g.add(*[paper(Ellipse(.22, .6), INK).rotate(-k * .35).move_to([k * .38, 1.75, 0]) for k in (-1, 1)])
    g.add(paper(Circle(.52), SKIN).move_to([0, .85, 0]), paper(RoundedRectangle(corner_radius=.15, width=1.1, height=.4), INK).move_to([0, 1.28, 0]), paper(RoundedRectangle(corner_radius=.2, width=.75, height=.5), INK).move_to([0, 1.55, 0]))
    g.add(*[paper(Circle(.055), INK).move_to([x, .9, 0]) for x in (-.18, .18)], Arc(.15, PI * 1.15, PI * .7, color=RED, stroke_width=5).move_to([0, .66, 0]))
    g.add(*[Line([k * .05, .72, 0], [k * .25, .66, 0], color=INK, stroke_width=5) for k in (-1, 1)], paper(Polygon([-.12, .46, 0], [.12, .46, 0], [0, .12, 0]), INK))
    return g.scale(h / 4.0)


def path(pts, color, w):
    m = VMobject().set_points_smoothly([np.array([*p, 0.]) for p in pts])
    return m.set_stroke(color, w).set_fill(opacity=0)


def mouth(kind, h=3.4):
    """왼쪽을 보는 옆얼굴 속. kind: 'g' 혀뿌리가 막음, 'n' 혀끝이 윗잇몸에 닿음. parts['tongue']=혀, parts['shape']=본뜬 글자 선"""
    face_ = VMobject().set_points_smoothly([np.array([*p, 0.]) for p in ((-1.35, 1.7), (.4, 2.0), (1.75, 1.2), (1.8, -.4), (1.45, -1.9), (.2, -1.95), (-1.2, -1.75), (-1.75, -1.15), (-1.55, -.75), (-1.8, -.45),
                                                                                (-1.5, -.1), (-1.75, .15), (-1.6, .4), (-2.15, .65), (-1.6, 1.1), (-1.35, 1.7))])
    g = VGroup(cut(face_, SKIN), paper(Circle(.09), INK).move_to([-1.05, 1.15, 0]))
    cave = VMobject().set_points_smoothly([np.array([*p, 0.]) for p in ((-1.6, -.1), (-1.0, .42), (.1, .5), (.85, .25), (1.05, -.5), (1.05, -1.75), (.65, -1.75), (.45, -1.05), (-.6, -1.1), (-1.35, -.7), (-1.6, -.1))])
    g.add(paper(cave, "#8E2B34"))
    g.add(paper(RoundedRectangle(corner_radius=.05, width=.2, height=.36), WHITE).move_to([-1.2, .08, 0]), paper(RoundedRectangle(corner_radius=.05, width=.2, height=.3), WHITE).move_to([-1.2, -.72, 0]))
    tongue = {"g": [(-.75, -.72), (-.35, -.2), (.2, .22), (.68, .12), (.78, -.5), (.75, -1.1)], "n": [(-.86, .25), (-.88, -.2), (-.7, -.62), (0, -.72), (.6, -.75), (.8, -1.15)]}[kind]
    t = path(tongue, "#F07C86", 44)
    line = {"g": [[-.65, .12, 0], [.72, .12, 0], [.72, -1.05, 0]], "n": [[-.88, .3, 0], [-.88, -.72, 0], [.55, -.72, 0]]}[kind]
    s = VMobject().set_points_as_corners(line).set_stroke(YELLOW, 20).set_fill(opacity=0)
    g.add(t, s)
    f = h / 4.0
    g.scale(f)
    for m in (t, s):
        m.set_stroke(width=m.get_stroke_width() * f)
    g.parts = dict(tongue=t, shape=s)
    return g


def camera(h=1.1):
    return VGroup(cut(RoundedRectangle(corner_radius=.12, width=1.5, height=.95), NAVY), paper(RoundedRectangle(corner_radius=.05, width=.4, height=.2), NAVY).move_to([-.35, .54, 0]), paper(Circle(.33), GRAY), paper(Circle(.24), BLUE), paper(Circle(.08), WHITE).move_to([-.08, .08, 0]),
                  paper(Circle(.08), YELLOW).move_to([.55, .3, 0])).scale(h / 1.15)


def photo(m, label, h=3.0):
    """사진 틀 안에 그림과 이름"""
    fr = cut(RoundedRectangle(corner_radius=.08, width=2.7, height=3.2), WHITE)
    return VGroup(fr, paper(Rectangle(width=2.4, height=2.2), "#CFE6F5").shift(.35 * U), m.scale_to_fit_height(1.95).shift(.35 * U - m.get_center()), txt(label, 62, INK).move_to([0, -1.17, 0])).scale(h / 3.2)


def chili(h=.7):
    body = VMobject().set_points_smoothly([np.array([*p, 0.]) for p in ((-.2, .5), (.18, .52), (.24, .1), (.1, -.4), (-.25, -.75), (-.08, -.3), (-.2, .1), (-.2, .5))])
    return VGroup(paper(body, RED), paper(Ellipse(.5, .22), LEAF).move_to([0, .52, 0]), Line([0, .55, 0], [.12, .82, 0], color=LEAF, stroke_width=7)).scale(h / 1.6)


def ricecake(w=2.6):
    g = VGroup(*[paper(RoundedRectangle(corner_radius=.11, width=.75, height=.24), "#F0653B", "#C9401B", 3).rotate(a).move_to([x, y, 0]) for x, y, a in ((-.6, .2, .3), (0, .28, -.2), (.6, .2, .4), (-.25, .42, 0), (.35, .45, -.4))])
    return VGroup(g, bowl(2.4)).scale(w / 2.4)


def eyes(gap=.3, r=.055, y=0.):
    return VGroup(*[paper(Circle(r), INK).move_to([x, y, 0]) for x in (-gap / 2, gap / 2)], Arc(gap * .35, PI * 1.15, PI * .7, color=INK, stroke_width=4).move_to([0, y - gap * .45, 0]))


def sun(r=.42):
    return VGroup(cut(Circle(r), YELLOW, .04), eyes(r * .75, r * .12, r * .15))


def ground(w=3.0):
    return VGroup(cut(RoundedRectangle(corner_radius=.12, width=w, height=.42), LEAF, .04), eyes(.4, .05, .06))


def man(h=3.0):
    return VGroup(cut(RoundedRectangle(corner_radius=.12, width=.46, height=h), BLUE, .04), eyes(.24, .045, h * .3))


def wind(n=3, s=1.0):
    return VGroup(*[path([(0, .3 * i), (.4 * s, .3 * i + .1), (.8 * s, .3 * i - .08), (1.2 * s, .3 * i)], BLUE, 9) for i in range(n)])


class Video(Stage):
    def yard(self, color=HANJI, hill="#B9D59B", hill2="#D3E2B4"):
        self.back(color, hill, hill2)

    def quiz(self, s="한 줄 퀴즈"):
        return self.title(s, ORANGE, 3.05, 60)

    def s01(self):
        self.yard("#D8ECF8")
        roof = VGroup(cut(Polygon([-1.2, 2.0, 0], [6.6, 2.0, 0], [5.5, 3.2, 0], [-.1, 3.2, 0]), "#4B5B6B"), *[paper(Rectangle(width=.34, height=4.0), "#B5472F").move_to([x, 0, 0]) for x in (-.4, 5.8)], paper(Rectangle(width=6.6, height=.3), "#2F8F74").move_to([2.7, 1.85, 0]))
        self.add(roof)
        o = self.host([-5.2, -1.0, 0], 2.9)
        self.at(0, self.flap(o), t=1.5)
        k = king(4.0).move_to([2.7, -.75, 0])
        self.at(1, FadeIn(k, shift=U), t=.9)
        n = card("세종대왕", RED, 42, WHITE).move_to([2.7, -3.2, 0])
        y = card("1443년", YELLOW, 50).move_to([-1.9, 2.8, 0])
        self.play(self.pop(n, y), run_time=.9)
        b = VGroup(cut(RoundedRectangle(corner_radius=.05, width=1.7, height=2.2), "#D9B878"), paper(Rectangle(width=.5, height=1.5), CREAM).move_to([-.35, .15, 0]), *[Line([.62, yy, 0], [.85, yy, 0], color=RED, stroke_width=5) for yy in (-.8, -.4, 0, .4, .8)]).move_to([-1.9, .3, 0])
        self.at(2, FadeIn(b, shift=R_), FadeOut(y), FadeIn(card("1446년", YELLOW, 50).move_to([-1.9, 2.8, 0])), t=.8)
        self.at(3, self.pop(card("아침나절", ORANGE, 44, WHITE).move_to([-1.9, -1.45, 0])), t=.8)
        self.at(4, self.pop(card("열흘", VIO, 52, WHITE).move_to([-1.9, -2.6, 0])), t=.8)
        ts = [tile(c, q, .95).move_to(p) for c, q, p in (("ㄱ", YELLOW, [4.7, 1.0, 0]), ("ㅏ", WHITE, [5.1, -.2, 0]), ("ㅎ", PINK, [4.8, -1.4, 0]), ("ㅗ", WHITE, [.6, .95, 0]))]
        self.at(5, LaggedStart(*[GrowFromCenter(t, rate_func=rf.ease_out_back) for t in ts], lag_ratio=.25), t=1.4)

    def s02(self):
        self.yard()
        o = self.host([-5.3, -1.1, 0], 2.6)
        t = self.title("비밀 1", BLUE)
        self.add(cut(RoundedRectangle(corner_radius=.2, width=4.4, height=4.2), WHITE).move_to([1.2, -.25, 0]))
        g = VMobject().set_points_as_corners([[-.1, .95, 0], [2.45, .95, 0], [2.45, -1.7, 0]]).set_stroke(INK, 46)
        self.at(1, Create(g), t=1.2)
        q = VGroup(*[txt("?", 100, c).move_to(p) for c, p in ((ORANGE, [4.6, 1.3, 0]), (RED, [5.5, -.2, 0]), (VIO, [4.6, -1.6, 0]))])
        self.at(2, self.pop(*q), t=1.1)
        x = VGroup(Line([-.5, -.5, 0], [.5, .5, 0]), Line([-.5, .5, 0], [.5, -.5, 0])).set_stroke(RED, 16).move_to([5.0, -.1, 0])
        self.at(3, FadeOut(q), FadeIn(x, scale=.4), t=.6)
        w = card("상형", BLUE, 110, WHITE).move_to([5.05, -.1, 0])
        self.at(4, FadeOut(x), GrowFromCenter(w, rate_func=rf.ease_out_back), t=.8)
        self.play(FadeIn(txt("모양을 본뜨기", 40, NAVY).move_to([5.05, -1.5, 0])), run_time=.5)
        self.at(5, self.hop(o, .5), g.animate(rate_func=there_and_back).scale(1.08), t=.9)

    def s03(self):
        self.yard("#FBE3DC", "#E79C86", "#F2BFAF")
        o = self.host([-5.7, -1.3, 0], 2.1)
        m = mouth("g", 4.6).move_to([-1.0, .1, 0])
        m2 = mouth("n", 4.6).move_to([-1.0, .1, 0])
        for q in (m, m2):
            q.parts["shape"].set_stroke(opacity=0)
        c = camera(.9).move_to([-4.6, 2.6, 0]).set_z_index(3)
        self.at(0, self.pop(c), t=.8)
        self.at(1, FadeIn(m), t=.4)
        self.play(c.animate(rate_func=rf.ease_in_out_sine).move_to([-1.05, -.3, 0]).scale(.55), run_time=.9)
        out = {}
        for i, (old, kind, lab, x) in enumerate(((m, "g", "ㄱ", 2.4), (m2, "n", "ㄴ", 5.3)), 2):
            if i == 3:
                self.at(3, FadeOut(m), FadeIn(m2), t=.3)
                fl = Rectangle(width=16, height=9).set_fill(WHITE, .9).set_stroke(width=0).set_z_index(9)
            else:
                self.until(self.data["lines"][2]["at"] + .5)
                fl = Rectangle(width=16, height=9).set_fill(WHITE, .9).set_stroke(width=0).set_z_index(9)
            self.add(fl)
            self.play(fl.animate.set_opacity(0), run_time=.35)
            self.remove(fl)
            ph = photo(mouth(kind, 3.4), lab, 3.4).move_to([x, .5, 0]).rotate((.05, -.05)[i - 2])
            out[i] = ph
            self.play(FadeIn(ph, shift=1.2 * D), run_time=.6)
        self.at(4, self.pop(card("상형", BLUE, 64, WHITE).move_to([3.85, -2.1, 0])), t=.8)
        self.at(5, *[Indicate(p[3], 1.5, color=None) for p in out.values()], self.hop(o, .5), t=1.2)

    def s04(self):
        self.yard("#E4F0DC")
        a, b = mouth("g", 3.3).move_to([-4.6, .85, 0]), mouth("n", 3.3).move_to([-.6, .85, 0])
        for i, (m, s) in enumerate(((a, "ㄱ"), (b, "ㄴ"))):
            line = m.parts["shape"].copy()
            m.parts["shape"].set_stroke(opacity=0)
            self.at(i, FadeIn(m, shift=U), t=.5)
            self.play(Create(line), run_time=.8)
            self.play(self.pop(tile(s, YELLOW, 1.15).move_to(m.get_center() + [0, -2.45, 0])), run_time=.4)
        lips = VGroup(cut(RoundedRectangle(corner_radius=.25, width=1.5, height=1.25), RED, .04), paper(RoundedRectangle(corner_radius=.12, width=1.0, height=.75), "#7A1F2A"))
        tooth = VGroup(cut(Polygon([-.55, -.6, 0], [0, .65, 0], [.55, -.6, 0], [0, -.3, 0]), WHITE, .05))
        ring = VGroup(paper(Circle(.65), "#E98C8C"), paper(Circle(.38), "#7A1F2A"))
        rows = []
        for i, (pic, s, n) in enumerate(((lips, "ㅁ", "입"), (tooth, "ㅅ", "이"), (ring, "ㅇ", "목구멍"))):
            y = 2.45 - i * 1.75
            rows.append(VGroup(pic.move_to([3.0, y, 0]), txt(n, 36, NAVY).move_to([4.45, y, 0]), tile(s, YELLOW, 1.15).move_to([5.95, y, 0])))
        self.at(2, FadeIn(rows[0], shift=L), t=.6)
        self.play(FadeIn(rows[1], shift=L), run_time=.6)
        self.at(3, FadeIn(rows[2], shift=L), t=.7)
        T = [m for m in self.mobjects if isinstance(m, VGroup) and len(m) == 2 and m.width < 1.3 and m.width > 1.0]
        self.at(4, LaggedStart(*[Indicate(t, 1.25, color=None) for t in [*T, *[r[2] for r in rows]]], lag_ratio=.2), t=1.5)
        o = owl(1.7).move_to([-6.6, -2.0, 0])
        self.at(5, FadeIn(o, shift=U), t=.5)
        self.play(self.flap(o, 2), run_time=.8)

    def s05(self):
        self.yard("#D5E9F7", "#8FB9DD", "#B4D2EA")
        o = self.host([-4.7, -.6, 0], 3.4)
        self.quiz()
        s = VGroup(cut(RoundedRectangle(corner_radius=.3, width=2.0, height=1.5), WHITE), paper(Polygon([-.9, -.3, 0], [-.9, .2, 0], [-1.5, -.2, 0]), WHITE), txt("나!", 90, ORANGE)).move_to([-1.3, .9, 0])
        self.at(1, self.pop(s), t=.7)
        m = mouth("n", 3.6).move_to([2.2, .75, 0])
        m.parts["shape"].set_stroke(opacity=0)
        self.at(2, FadeIn(m, shift=L), t=.7)
        a, b = tile("ㄱ", WHITE, 1.7).move_to([1.1, -2.15, 0]), tile("ㄴ", WHITE, 1.7).move_to([3.7, -2.15, 0])
        self.at(3, self.pop(a), t=.6)
        self.play(self.pop(b), run_time=.6)
        self.think(3, [5.9, 1.3, 0])
        self.at(4, b.animate(rate_func=rf.ease_out_back).scale(1.2), b[0][1].animate.set_fill(YELLOW), a.animate.set_opacity(.3), self.hop(o, .6), t=.9)
        line = m.parts["shape"].copy().set_stroke(YELLOW, 18, 1)
        self.at(5, Create(line), t=1.0)

    def s06(self):
        self.yard("#FFF0C9", "#F0B544", "#F6CC78")
        o = self.host([-5.4, -1.1, 0], 2.5)
        t = self.title("비밀 2", ORANGE)
        self.add(cut(RoundedRectangle(corner_radius=.2, width=4.4, height=4.2), WHITE).move_to([.8, -.3, 0]))
        g = VMobject().set_points_as_corners([[-.5, .9, 0], [2.1, .9, 0], [2.1, -1.8, 0]]).set_stroke(INK, 42)
        brush = VGroup(paper(Rectangle(width=.2, height=1.8), BROWN).shift(1.2 * U), paper(Polygon([-.17, .3, 0], [.17, .3, 0], [0, -.35, 0]), INK)).rotate(-.4).scale(.9)
        self.at(1, Create(g), t=1.3)
        bar = Line([-.5, -.35, 0], [2.0, -.35, 0]).set_stroke(RED, 42)
        brush.move_to([.0, .5, 0]).set_z_index(3)
        self.at(2, FadeIn(brush), t=.3)
        self.play(Create(bar), brush.animate.shift(2.5 * R_), run_time=1.0, rate_func=linear)
        self.play(FadeOut(brush), run_time=.2)
        v = VGroup(tile("ㄱ", CREAM, 1.3), arrow(True, NAVY, .9).rotate(-PI / 2), tile("ㅋ", YELLOW, 1.6)).arrange(R_, buff=.2).move_to([5.0, 1.0, 0]).scale(.9)
        self.at(3, self.pop(*v), t=.9)
        q = txt("왜 닮았지?", 46, ORANGE).move_to([5.0, -.5, 0])
        self.at(4, self.pop(q), t=.7)
        w = card("가획", ORANGE, 100, WHITE).move_to([5.0, -1.1, 0])
        self.at(5, FadeOut(q), GrowFromCenter(w, rate_func=rf.ease_out_back), t=.8)
        self.play(self.hop(o, .5), run_time=.7)

    def s07(self):
        self.camera.background_color = "#FBD9B5"
        self.add(paper(Rectangle(width=15.2, height=1.7), BROWN).move_to([0, -3.4, 0]))
        self.add(*[paper(Rectangle(width=1.3, height=1.0), c).move_to([-6.5 + i * 1.3, 3.7, 0]) for i, c in enumerate((RED, WHITE) * 6)])
        o = self.host([-5.5, -1.3, 0], 2.4)
        r = ricecake(2.5).move_to([-2.4, -1.9, 0])
        self.at(0, FadeIn(r, shift=U), t=.7)
        st = VGroup(*[path([(0, 0), (.12, .3), (-.1, .6), (.05, .95)], WHITE, 9).move_to([-3.0 + i * .6, -.75, 0]) for i in range(3)])
        clock = [0.0]
        base = st.get_center()

        def steam(g, dt):
            clock[0] += dt
            g.move_to(base + [0, .16 * np.sin(clock[0] * 2), 0])
        st.add_updater(steam)
        self.add(st)
        bd = cut(RoundedRectangle(corner_radius=.2, width=7.0, height=4.6), CREAM).move_to([3.2, .45, 0])
        rows = VGroup(*[txt(s, 46).move_to([.9, y, 0]) for s, y in (("순한 맛", 2.0), ("매운맛", .5), ("더 매운맛", -1.0))])
        C = lambda i, y: chili(.95).move_to([2.6 + i * .6, y, 0])
        self.at(1, FadeIn(bd, rows, shift=D), t=.8)
        self.at(2, self.pop(C(0, .5)), Indicate(rows[1], 1.15, color=None), t=.8)
        self.at(3, self.pop(C(0, -1.0), C(1, -1.0)), Indicate(rows[2], 1.15, color=None), t=1.0)
        self.at(4, FadeIn(card("가획", ORANGE, 60, WHITE).move_to([-2.4, 1.6, 0]), scale=.5), t=.7)
        ts = [tile(s, YELLOW, 1.15).move_to([5.45, y, 0]) for s, y in (("ㄴ", 2.0), ("ㄷ", .5), ("ㅌ", -1.0))]
        self.at(5, LaggedStart(*[GrowFromCenter(t, rate_func=rf.ease_out_back) for t in ts], lag_ratio=.35), self.hop(o, .5), t=1.6)

    def s08(self):
        self.yard("#E4F0DC")
        o = self.host([-5.2, -.7, 0], 3.0)
        h = hand(2.0).move_to([-1.6, -.9, 0])
        self.at(0, FadeIn(h, shift=L), t=.7)
        w1, w2 = wind(2, .8).move_to([-3.1, -.6, 0]), wind(4, 1.0).set_stroke(width=14).move_to([-3.1, -.6, 0])
        g1, g2 = tile("ㄱ", WHITE, 1.2).move_to([-3.2, 1.5, 0]), tile("ㅋ", YELLOW, 1.5).move_to([-1.5, 1.6, 0])
        self.at(1, self.pop(g1), LaggedStart(*[Create(x) for x in w1], lag_ratio=.2), t=.7)
        self.play(FadeOut(w1), run_time=.15)
        self.play(self.pop(g2), LaggedStart(*[Create(x) for x in w2], lag_ratio=.1), run_time=.7)
        self.at(2, h.animate(rate_func=there_and_back).shift(.35 * R_), Indicate(g2, 1.2, color=None), t=.9)
        ar = lambda x, y: arrow(True, NAVY, .7).rotate(-PI / 2).move_to([x, y, 0])
        X = (1.3, 3.6, 5.9)
        self.add(cut(RoundedRectangle(corner_radius=.2, width=6.6, height=4.9), CREAM).move_to([3.6, .55, 0]))
        a = [tile(s, c, 1.4).move_to([x, 1.75, 0]) for s, c, x in zip("ㄴㄷㅌ", (WHITE, "#FFE08A", YELLOW), X)]
        self.at(3, FadeIn(a[0]), t=.4)
        self.play(FadeIn(ar(2.45, 1.75)), self.pop(a[1]), run_time=.7)
        self.at(4, FadeIn(ar(4.75, 1.75)), self.pop(a[2]), t=.8)
        b = [tile(s, c, 1.4).move_to([x, -.35, 0]) for s, c, x in zip("ㅁㅂㅍ", (WHITE, "#FFE08A", YELLOW), X)]
        self.at(5, LaggedStart(GrowFromCenter(b[0]), FadeIn(ar(2.45, -.35)), GrowFromCenter(b[1]), FadeIn(ar(4.75, -.35)), GrowFromCenter(b[2]), lag_ratio=.3), t=1.8)

    def s09(self):
        self.yard("#EDE4FA", "#A998DE", "#C6BAEC")
        o = self.host([-5.4, -1.0, 0], 2.6)
        self.quiz()
        b = tile("ㅂ", CREAM, 1.9).move_to([-1.6, .7, 0])
        self.at(1, self.pop(b), t=.7)
        self.play(FadeIn(txt("더 센 글자는?", 44, NAVY).move_to([-1.6, -.75, 0])), run_time=.4)
        c = []
        for i, (s, col, x) in enumerate((("ㅍ", TEAL, 2.0), ("ㄴ", VIO, 5.0))):
            c.append(VGroup(tile(s, WHITE, 2.2).move_to([x, .2, 0]), card(str(i + 1), col, 46, WHITE).move_to([x, 1.75, 0])))
        self.at(2, FadeIn(c[0], shift=2 * L), t=.7)
        self.play(FadeIn(c[1], shift=2 * L), run_time=.7)
        self.think(3, [3.5, -2.1, 0])
        ring = RoundedRectangle(corner_radius=.3, width=2.75, height=2.75, color=RED, stroke_width=14).move_to(c[0][0])
        self.at(4, Create(ring), c[1].animate.set_opacity(.3), self.hop(o, .6), t=.9)
        f = VGroup(*[tile(s, q, .95) for s, q in zip("ㅁㅂㅍ", (WHITE, "#FFE08A", YELLOW))]).arrange(R_, buff=.25).move_to([2.0, -2.15, 0])
        self.at(5, self.pop(*f), t=1.0)

    def s10(self):
        self.yard("#D6F1FA", "#7CC58A", "#A9DBB2")
        o = self.host([-5.5, -1.1, 0], 2.4)
        t = self.title("비밀 3", VIO)
        v = VGroup(*[tile(s, c, 1.3) for s, c in zip("ㅏㅗㅜㅓ", (YELLOW, WHITE, PINK, "#CFE6F5"))]).arrange(R_, buff=.35).move_to([1.7, 1.2, 0])
        self.at(1, self.pop(*v), t=1.3)
        self.at(2, FadeOut(v), t=.4)
        D_ = paper(Circle(.3), INK).move_to([-1.9, .7, 0])
        G = paper(Rectangle(width=2.4, height=.28), INK).move_to([1.6, .7, 0])
        M = paper(Rectangle(width=.28, height=2.4), INK).move_to([5.1, .7, 0])
        self.at(3, GrowFromCenter(D_, rate_func=rf.ease_out_back), t=.5)
        self.play(FadeIn(G, shift=.5 * L), run_time=.6)
        self.play(FadeIn(M, shift=.7 * U), run_time=.6)
        q = VGroup(*[txt("?", 76, ORANGE).move_to([x, -1.3, 0]) for x in (-1.9, 1.6, 5.1)])
        self.at(4, self.pop(*q), t=.9)
        n = [card(s, c, 50, i).move_to([x, -1.3, 0]) for s, c, i, x in (("하늘", YELLOW, NAVY, -1.9), ("땅", LEAF, WHITE, 1.6), ("사람", BLUE, WHITE, 5.1))]
        self.at(5, FadeOut(q), LaggedStart(*[GrowFromCenter(k, rate_func=rf.ease_out_back) for k in n], lag_ratio=.3), t=1.1)
        self.play(FadeOut(t), FadeIn(card("천지인", VIO, 80, WHITE).move_to([1.6, 2.95, 0]), scale=.5), run_time=.6)

    def theater(self):
        """무대. 커튼 두 쪽을 돌려준다"""
        self.camera.background_color = "#4A2440"
        self.add(paper(Rectangle(width=10.4, height=6.2), "#F7E3C4").move_to([1.6, .5, 0]), cut(Rectangle(width=11, height=.8), BROWN).move_to([1.6, -2.75, 0]))
        cs = []
        for k in (-1, 1):
            c = VGroup(*[paper(Rectangle(width=.9, height=6.2), RED if i % 2 else "#B93524").move_to([1.6 + k * (.45 + i * .9 - .35), .5, 0]) for i in range(6)]).set_z_index(4)
            cs.append(c)
        self.add(*cs, paper(Rectangle(width=11.2, height=.7), "#8F2A1C").move_to([1.6, 3.65, 0]).set_z_index(5))
        return cs

    def s11(self):
        cs = self.theater()
        o = self.host([-5.7, -1.2, 0], 2.3)
        o.set_z_index(6)
        for c, k in zip(cs, (-1, 1)):
            c.generate_target()
            c.target.stretch(.14, 0).move_to([1.6 + k * 4.75, .5, 0])
        self.at(0, *[c.animate(rate_func=rf.ease_in_out_sine).become(c.target) for c in cs], t=1.3)
        t = card("천지인", VIO, 60, WHITE).move_to([1.6, 2.6, 0])
        self.at(1, self.pop(t), t=.7)
        s, g, m = sun(.6).move_to([-1.3, .5, 0]), ground(2.6).move_to([1.6, -1.9, 0]), man(2.9).move_to([4.6, -.75, 0])
        self.at(2, GrowFromCenter(s, rate_func=rf.ease_out_back), t=.6)
        self.play(FadeIn(g, shift=U), run_time=.6)
        self.at(3, FadeIn(m, shift=U), t=.7)
        self.at(4, LaggedStart(*[x.animate(rate_func=there_and_back).shift(.35 * U) for x in (s, g, m)], lag_ratio=.25), t=1.2)
        self.at(5, FadeOut(m), s.animate(path_arc=-1).move_to([1.6, -1.0, 0]), t=.8)
        self.play(FadeOut(g), FadeIn(m.move_to([1.2, -.75, 0])), s.animate(path_arc=-1.2).move_to([2.2, -.75, 0]), run_time=.9)

    def s12(self):
        self.yard("#FFF6E2")
        X = (-5.0, -1.65, 1.7, 5.05)
        self.add(*[cut(RoundedRectangle(corner_radius=.2, width=3.05, height=4.9), WHITE).move_to([x, .9, 0]) for x in X])
        Y, r = 1.6, .3
        st = [([0, .55], True), ([0, -.55], True), ([.55, 0], False), ([-.55, 0], False)]
        dots, bars = [], []
        for i, (x, (d, flat)) in enumerate(zip(X, st)):
            bar = paper(Rectangle(width=2.3, height=.3) if flat else Rectangle(width=.3, height=2.3), LEAF if flat else BLUE).move_to([x, Y, 0])
            dot = paper(Circle(r), YELLOW, "#D99A12", 5).move_to([x, Y + (.55 if flat else 0), 0] if i < 2 else [x + .55, Y, 0])
            tgt = np.array([x + d[0], Y + d[1], 0])
            bars.append(bar)
            dots.append(dot)
            self.at(i, FadeIn(bar), GrowFromCenter(dot), t=.4)
            if i in (1, 3):
                self.play(dot.animate(path_arc=2.2).move_to(tgt), run_time=.7)
            self.play(self.pop(card("오우아어"[i], (ORANGE, RED, VIO, TEAL)[i], 60, WHITE).move_to([x, -.75, 0])), run_time=.45)
        self.at(4, LaggedStart(*[Indicate(d, 1.5, color=None) for d in dots], lag_ratio=.15), t=1.2)
        new = []
        for (d, flat), x in zip(st, X):
            v = np.array([*d, 0.]) / .55
            new.append(paper(Rectangle(width=.3 if flat else .8, height=.8 if flat else .3), INK).move_to([x, Y, 0] + v * .5))
        self.at(5, *[ReplacementTransform(a, b) for a, b in zip(dots, new)], *[b.animate.set_fill(INK).set_stroke(INK) for b in bars], t=1.1)
        o = owl(1.8).move_to([0, -2.75, 0])

    def s13(self):
        cs = self.theater()
        for c, k in zip(cs, (-1, 1)):
            c.stretch(.14, 0).move_to([1.6 + k * 4.75, .5, 0])
        o = self.host([-5.7, -1.2, 0], 2.3)
        o.set_z_index(6)
        t = card("마지막 퀴즈", ORANGE, 52, WHITE).move_to([1.6, 2.65, 0])
        self.play(FadeIn(t, shift=D), run_time=.6)
        m = man(3.4).move_to([.6, -.5, 0])
        self.at(1, FadeIn(m, shift=U), t=.7)
        s = sun(.45).move_to([4.6, 1.4, 0])
        self.at(2, FadeIn(s, scale=.4), t=.3)
        self.play(s.animate(path_arc=-1).move_to([1.45, -.5, 0]), run_time=.9)
        self.think(3, [4.0, .1, 0])
        v = tile("ㅏ", YELLOW, 2.4).move_to([4.1, -.4, 0])
        self.at(4, GrowFromCenter(v, rate_func=rf.ease_out_back), self.hop(o, .6), t=.8)
        a = paper(Rectangle(width=.46, height=3.4), INK).move_to([.6, -.5, 0])
        b = paper(Rectangle(width=.95, height=.42), INK).move_to([1.2, -.5, 0])
        self.at(5, FadeOut(m, s), FadeIn(a, b), t=.8)

    def s14(self):
        self.yard("#EDE4FA", "#A998DE", "#C6BAEC")
        a = photo(mouth("g", 3.4), "ㄱ", 2.1)
        b = VGroup(tile("ㄱ", WHITE, 1.0), arrow(True, NAVY, .6).rotate(-PI / 2), tile("ㅋ", YELLOW, 1.2)).arrange(R_, buff=.15)
        c = VGroup(sun(.32), ground(1.1), man(1.3)).arrange(R_, buff=.2)
        self.outro([(a, "상형", BLUE), (b, "가획", ORANGE), (c, "천지인", VIO)], "세 가지 비밀")

    def thumb_props(self):
        return [tile("ㄱ", YELLOW, 1.7).rotate(.12).move_to([2.6, 2.5, 0]), tile("ㅏ", WHITE, 1.5).rotate(-.1).move_to([4.6, 2.75, 0]), tile("ㅎ", PINK, 1.5).rotate(.08).move_to([6.25, 2.3, 0])]
