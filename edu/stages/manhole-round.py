"""맨홀 뚜껑은 왜 동그랄까?"""
from edu.pipeline.stage import *

ROAD, STEEL, DARK, BLUE, VIO, GREEN = "#8D99A5", "#66788A", "#22303C", "#3C7DC4", "#7B6BD6", "#2F9E63"


def reuleaux_pts(w=2.0, n=28):
    """폭이 w 인 뢸로 삼각형의 둘레. 무게중심이 원점"""
    r = w / np.sqrt(3)
    v = [np.array([r * np.cos(a), r * np.sin(a), 0]) for a in (PI / 2, PI / 2 + TAU / 3, PI / 2 + 2 * TAU / 3)]
    out = []
    for i in range(3):
        c, a, b = v[i], v[(i + 1) % 3], v[(i + 2) % 3]
        p, q = np.arctan2(*(a - c)[1::-1]), np.arctan2(*(b - c)[1::-1])
        q = p + (q - p + PI) % TAU - PI
        out += [c + w * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(p, q, n, endpoint=False)]
    return out


def reuleaux(w=2.0):
    p = reuleaux_pts(w)
    return VMobject().set_points_as_corners([*p, p[0]])


def outline(kind, w):
    return {"sq": lambda: Rectangle(width=w, height=w), "o": lambda: Circle(w / 2), "r": lambda: reuleaux(w)}[kind]()


def lid(kind="o", w=2.2, color=STEEL):
    g = VGroup(cut(outline(kind, w), color), outline(kind, w * .82).set_stroke(CREAM, 5).set_fill(opacity=0))
    n = 3
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = i * w * .13, j * w * .13
            if max(abs(i), abs(j)) <= 2 and (kind == "sq" or np.hypot(x, y) < w * .3):
                g.add(paper(RoundedRectangle(corner_radius=.03, width=w * .08, height=w * .035), CREAM).rotate(PI / 4 if (i + j) % 2 else -PI / 4).move_to([x, y, 0]))
    return g


def hole(kind="o", w=2.0):
    return VGroup(paper(outline(kind, w * 1.1), "#C9D1D8"), paper(outline(kind, w), DARK))


def upright(w=2.2):
    """세운 뚜껑을 위에서 본 모습: 길이가 폭과 같은 막대"""
    return cut(RoundedRectangle(corner_radius=.05, width=w, height=.2), YELLOW, .05)


def dbl(a, b, color=RED, w=9, t=.17):
    """양 끝에 금이 있는 길이 표시"""
    a, b = np.array([*a, 0.]), np.array([*b, 0.])
    n = (b - a) / np.linalg.norm(b - a)
    n = np.array([-n[1], n[0], 0]) * t
    return VGroup(Line(a, b), Line(a - n, a + n), Line(b - n, b + n)).set_stroke(color, w)


def bread(w=3.4):
    return VGroup(cut(RoundedRectangle(corner_radius=.12, width=w, height=w), "#C98A4B"), paper(RoundedRectangle(corner_radius=.1, width=w * .9, height=w * .9), "#FBE6BE"))


def knife(h=2.0):
    return VGroup(paper(Polygon([-.16, -.9, 0], [.16, -.55, 0], [.16, .45, 0], [-.16, .45, 0]), "#D7DEE4", STEEL, 3), paper(RoundedRectangle(corner_radius=.08, width=.3, height=.85), BROWN).move_to([0, .87, 0])).scale(h / 2.2)


def plate(r=1.6):
    return VGroup(cut(Circle(r), WHITE), Circle(r * .7, color="#9CC7E8", stroke_width=7), *[paper(Circle(r * .07), TEAL if i % 2 else ORANGE).move_to([r * .85 * np.cos(i * TAU / 10), r * .85 * np.sin(i * TAU / 10), 0]) for i in range(10)])


def heptagon(w=2.0, n=7):
    """폭이 늘 같은 일곱 변 동전"""
    r = w / (2 * np.cos(PI / (2 * n)))
    v = [np.array([r * np.cos(PI / 2 + i * TAU / n), r * np.sin(PI / 2 + i * TAU / n), 0]) for i in range(n)]
    p = []
    for i in range(n):
        a, b, c = v[i], v[(i + 1) % n], v[(i + 4) % n]
        s, e = np.arctan2(*(a - c)[1::-1]), np.arctan2(*(b - c)[1::-1])
        e = s + (e - s + PI) % TAU - PI
        p += [c + w * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(s, e, 10, endpoint=False)]
    return VMobject().set_points_as_corners([*p, p[0]])


class Video(Stage):
    def yard(self, color="#E3F1F8", hill="#8FC79A", hill2="#B8DDBD"):
        self.back(color, hill, hill2)

    def road(self, x=1.9, y=.1, w=8.6, h=5.0):
        self.add(cut(RoundedRectangle(corner_radius=.25, width=w, height=h), ROAD).move_to([x, y, 0]))

    def quiz(self, s="한 줄 퀴즈"):
        return self.title(s, ORANGE, 3.1, 60)

    def cross(self, p, s=.5):
        return VGroup(Line([-s, -s, 0], [s, s, 0]), Line([-s, s, 0], [s, -s, 0])).set_stroke(RED, 18).move_to(p)

    def s01(self):
        self.yard("#D8ECF8")
        o = self.host([-5.0, -1.0, 0], 3.0)
        self.at(0, self.flap(o), t=1.5)
        self.road(2.2, -.2, 8.2, 5.4)
        dash = VGroup(*[paper(Rectangle(width=.9, height=.16), YELLOW).move_to([-1.2 + i * 1.7, -2.45, 0]) for i in range(5)])
        self.add(dash)
        m = lid("o", 3.0).move_to([2.2, .1, 0])
        self.at(1, self.pop(m), t=.8)
        n = card("맨홀 뚜껑", TEAL, 56, WHITE).move_to([2.2, 2.95, 0])
        self.at(2, self.pop(n), t=.7)
        w = VGroup(paper(Polygon([0, .75, 0], [.8, -.6, 0], [-.8, -.6, 0]), YELLOW, NAVY, 8), txt("!", 64, NAVY).move_to([0, -.12, 0]))
        w.move_to([-.75, 1.4, 0])
        self.at(3, self.pop(w), t=.6)
        self.play(FadeIn(card("눈으로만 봐요", RED, 38, WHITE).move_to([2.2, -1.85, 0])), run_time=.4)
        a, b = lid("o", 1.35).move_to([5.2, 1.35, 0]), lid("o", 1.35).move_to([5.2, -1.1, 0])
        self.at(4, self.pop(a, b), t=1.0)
        q = VGroup(*[txt("?", s, c).move_to(p) for s, c, p in ((120, ORANGE, [2.2, .1, 0]), (76, WHITE, [5.2, 1.35, 0]), (76, WHITE, [5.2, -1.1, 0]))])
        self.at(5, self.pop(*q), t=1.0)

    def s02(self):
        self.yard()
        o = self.host([-5.4, -1.2, 0], 2.5)
        t = self.title("비밀 1", BLUE)
        self.road(1.4, -.15, 7.6, 5.0)
        H = hole("sq", 2.4).move_to([1.4, -.15, 0])
        self.add(H)
        m = lid("sq", 2.6).move_to([9, 1.0, 0])
        self.at(0, m.animate(rate_func=rf.ease_out_sine).move_to([3.6, .6, 0]).scale(.8), t=1.0)
        self.at(1, m.animate(rate_func=rf.ease_out_bounce).move_to([1.4, -.15, 0]).scale(1.25), t=1.0)
        ok = card("안전?", LEAF, 48, WHITE).move_to([4.0, 1.7, 0])
        self.at(2, self.pop(ok), t=.6)
        b = upright(2.5).move_to([1.4, -.15, 0])
        self.at(3, FadeOut(ok), ReplacementTransform(m, b), t=.45)
        self.play(Rotate(b, PI / 4), run_time=.55)
        self.play(b.animate.scale(.2).set_opacity(0), run_time=.45)
        d = Line([.2, -1.35, 0], [2.6, 1.05, 0]).set_stroke(RED, 14)
        self.at(4, Create(d), t=.6)
        self.play(self.pop(card("대각선", RED, 76, WHITE).move_to([5.2, 2.0, 0])), run_time=.6)
        self.at(5, self.pop(txt("?", 130, ORANGE).move_to([5.7, -.3, 0])), self.hop(o), t=.9)

    def s03(self):
        self.yard("#FFF0D2", "#E9B872", "#F3D09C")
        o = self.host([-5.5, -1.2, 0], 2.5)
        c = np.array([.2, .15, 0])
        self.add(cut(RoundedRectangle(corner_radius=.3, width=4.9, height=4.7), "#8CCBC4").move_to(c))
        b = bread(3.4).move_to(c)
        self.at(0, self.pop(b), t=.8)
        s = 1.7
        i = 1.53
        tri = lambda k, r, col: paper(Polygon([-r, -r, 0], [r, r, 0], [-r * k, r * k, 0]), col)
        half = [VGroup(tri(k, s, "#C98A4B"), tri(k, i, "#FBE6BE")).shift(c) for k in (1, -1)]
        mini = VGroup(*[VGroup(tri(k, .62, "#C98A4B"), tri(k, .5, "#FBE6BE")) for k in (1, -1)]).arrange(R_, buff=.35).move_to([5.0, 2.35, 0])
        self.at(1, self.pop(mini), t=.8)
        kn = knife(2.0).rotate(-PI / 4).move_to(c + [-1.2, -.9, 0]).set_z_index(4)
        path_ = Line(c + [-s, -s, 0], c + [s, s, 0]).set_stroke(RED, 12)
        self.at(2, FadeIn(kn), t=.25)
        self.play(Create(path_), kn.animate.shift([2 * s, 2 * s, 0]), run_time=1.0, rate_func=linear)
        self.remove(b)
        self.add(*half, path_)
        self.play(FadeOut(kn), half[0].animate.shift([-.22, .22, 0]), half[1].animate.shift([.22, -.22, 0]), run_time=.5)
        self.at(3, Indicate(path_, 1.08, color=YELLOW), t=.9)
        self.at(4, self.pop(card("대각선", RED, 76, WHITE).move_to([5.0, .6, 0])), t=.8)
        side = Line([3.55, -1.0, 0], [6.0, -1.0, 0]).set_stroke(BLUE, 16)
        diag = Line([3.55, -2.2, 0], [3.55 + 2.45 * np.sqrt(2) * .98, -2.2, 0]).set_stroke(RED, 16)
        self.at(5, Create(side), FadeIn(txt("옆면", 38, BLUE).move_to([4.2, -.6, 0])), t=.6)
        self.play(Create(diag), FadeIn(txt("대각선", 38, RED).move_to([4.2, -1.8, 0])), run_time=.8)

    def s04(self):
        self.yard()
        self.host([-6.2, -2.4, 0], 1.7)
        c = np.array([-3.4, .5, 0])
        h = 1.6
        P = [c + [x * h, y * h, 0] for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        self.add(cut(Polygon(*P), WHITE))
        dots = [paper(Circle(.17), ORANGE).move_to(p).set_z_index(3) for p in (P[0], P[2])]
        self.at(0, self.pop(*dots), t=.9)
        d = Line(P[0], P[2]).set_stroke(RED, 13)
        self.at(1, Create(d), t=.8)
        self.play(FadeIn(card("대각선", RED, 44, WHITE).move_to([-3.4, 3.0, 0])), run_time=.4)
        x = -.6
        s = Line([x, 2.1, 0], [x + 3.2, 2.1, 0]).set_stroke(BLUE, 18)
        d2 = d.copy()
        side = Line(P[0], P[1]).set_stroke(BLUE, 13)
        self.add(side)
        L2 = 3.2 * np.sqrt(2)
        self.at(2, ReplacementTransform(side.copy(), s), FadeIn(txt("변", 40, BLUE).move_to([x + .25, 2.55, 0])), t=.7)
        self.play(ReplacementTransform(d2, Line([x, 1.0, 0], [x + L2, 1.0, 0]).set_stroke(RED, 18)), FadeIn(txt("대각선", 40, RED).move_to([x + .65, 1.45, 0])), run_time=.8)
        self.at(3, self.pop(card("약 1.4배", YELLOW, 52).move_to([5.3, 2.05, 0])), t=.8)
        r = np.array([1.75, -1.35, 0])
        H = VGroup(cut(RoundedRectangle(corner_radius=.2, width=5.0, height=3.2), ROAD), hole("sq", 2.1)).move_to(r)
        b = upright(2.2).move_to(r)
        self.at(4, FadeIn(H), FadeIn(b), t=.5)
        self.play(Rotate(b, PI / 4), run_time=.8)
        self.at(5, b.animate(rate_func=rf.ease_in_sine).scale(.15).set_opacity(0), t=.9)
        self.play(FadeIn(card("쏙!", RED, 56, WHITE).move_to([5.5, -1.3, 0]), scale=.4), run_time=.4)

    def s05(self):
        self.yard("#EDE4FA", "#A998DE", "#C6BAEC")
        o = self.host([-5.1, -1.0, 0], 3.0)
        self.quiz()
        c = np.array([.3, -.1, 0])
        h = 1.7
        sq = cut(Rectangle(width=2 * h, height=2 * h), "#FF9F9B").move_to(c)
        self.at(1, self.pop(sq), t=.7)
        side = dbl((c[0] - h, c[1] - h - .35), (c[0] + h, c[1] - h - .35), BLUE)
        self.play(Create(side), FadeIn(card("10cm", BLUE, 40, WHITE).move_to(c + [0, -h - .95, 0])), run_time=.7)
        A, B, C_, D_ = [c + [x * h, y * h, 0] for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        low, up = cut(Polygon(A, B, C_), "#FF9F9B"), paper(Polygon(A, C_, D_), "#FF9F9B")
        ghost = Polygon(A, B, C_, D_, color=NAVY, stroke_width=3).set_stroke(opacity=.35)
        self.at(2, FadeIn(ghost), t=.2)
        self.remove(sq)
        self.add(low, up)
        self.play(ReplacementTransform(up, paper(Polygon(A, C_, B), "#F47C78")), run_time=1.0)
        f = Line(A, C_).set_stroke(RED, 14)
        q = txt("?", 80, RED).move_to(c + [-.85, .75, 0])
        self.at(3, Create(f), FadeIn(q), t=.8)
        self.think(3, [4.7, 1.0, 0])
        self.at(4, self.pop(card("더 길어요!", RED, 66, WHITE).move_to([4.75, 1.5, 0])), FadeOut(q), self.hop(o, .6), t=.8)
        x = 2.75
        self.at(5, Create(Line([x, -.6, 0], [x + 2.6, -.6, 0]).set_stroke(BLUE, 18)), FadeIn(txt("10cm", 40, BLUE).move_to([x + .6, -.15, 0])), t=.5)
        self.play(Create(Line([x, -1.75, 0], [x + 3.68, -1.75, 0]).set_stroke(RED, 18)), FadeIn(txt("약 14cm", 40, RED).move_to([x + .85, -1.3, 0])), run_time=.7)

    def s06(self):
        self.yard("#E2F3E6")
        o = self.host([-5.4, -1.2, 0], 2.5)
        t = self.title("비밀 2", GREEN)
        self.road(1.4, -.15, 7.6, 5.0)
        c = np.array([1.4, -.15, 0])
        self.add(hole("o", 2.4).move_to(c))
        m = lid("o", 2.6).move_to([9, -.15, 0])
        self.until(self.data["lines"][0]["at"])
        self.play(m.animate(rate_func=rf.ease_out_sine).move_to(c).rotate(2.4), run_time=.9)
        b = upright(2.6).move_to(c)
        self.at(1, ReplacementTransform(m, b), t=.4)
        self.play(Rotate(b, PI * .9), run_time=.9)
        self.play(Rotate(b, -PI * .6), run_time=.7)
        ring = Circle(1.3, color=YELLOW, stroke_width=9).move_to(c)
        self.at(2, b.animate(rate_func=there_and_back).scale(.94), Create(ring), t=.9)
        self.play(FadeIn(card("안 빠져요!", GREEN, 52, WHITE).move_to([1.4, 1.75, 0]), scale=.5), run_time=.4)
        q = VGroup(*[txt("?", 100, k).move_to(p) for k, p in ((ORANGE, [6.0, 1.9, 0]), (VIO, [6.3, .3, 0]))])
        self.at(3, self.pop(*q), t=.9)
        self.at(4, FadeOut(q), self.pop(card("지름", GREEN, 84, WHITE).move_to([5.75, 1.2, 0])), self.hop(o), t=.9)

    def s07(self):
        self.yard("#DDF2E3", "#7CC58A", "#A9DBB2")
        o = self.host([-5.4, -1.2, 0], 2.5)
        c, r = np.array([1.2, .2, 0]), 2.55
        pond = VGroup(cut(Circle(r + .22), "#D9BE8C"), paper(Circle(r), "#5BB8DC"))
        pond.move_to(c)
        self.at(0, self.pop(pond), t=.8)
        rip = VGroup(*[Circle(k, color=WHITE, stroke_width=4).set_stroke(opacity=.5).move_to(c) for k in (1.2, 1.9)])
        self.play(LaggedStart(*[GrowFromCenter(x) for x in rip], lag_ratio=.3), run_time=.7)
        isl = VGroup(paper(Circle(.62), "#F0D9A0"), paper(Circle(.46), LEAF)).move_to(c)
        self.at(1, self.pop(isl), t=.7)
        br = VGroup(paper(Rectangle(width=2 * r, height=.42), BROWN, "#5E3B21", 3), *[Line([x, -.21, 0], [x, .21, 0], color="#5E3B21", stroke_width=4) for x in np.linspace(-r + .3, r - .3, 14)]).move_to(c)
        self.at(2, FadeIn(br, shift=1.2 * R_), t=1.0)
        gh = br.copy().set_opacity(.28)
        self.add(gh)
        e, n = card("동쪽", ORANGE, 36, WHITE).move_to(c + [r + .85, 0, 0]), card("북쪽", VIO, 36, WHITE).move_to(c + [0, r + .5, 0])
        self.at(3, self.pop(e), t=.5)
        self.play(Rotate(br, PI / 2), FadeIn(n), run_time=1.1)
        self.at(4, Rotate(br, PI * .75), t=1.4)
        self.at(5, self.pop(card("지름", GREEN, 90, WHITE).move_to([5.6, -1.6, 0])), self.hop(o), t=.9)

    def s08(self):
        self.yard()
        o = self.host([-6.0, -2.0, 0], 1.9)
        c, r = np.array([-3.4, 1.0, 0]), 1.75
        self.add(cut(Circle(r), WHITE).move_to(c))
        A = [0, PI / 4, PI / 2, 3 * PI / 4]
        ds = [Line(c - [r * np.cos(a), r * np.sin(a), 0], c + [r * np.cos(a), r * np.sin(a), 0]).set_stroke(k, 10) for a, k in zip(A, (RED, BLUE, GREEN, VIO))]
        dot = paper(Circle(.13), NAVY).move_to(c).set_z_index(3)
        self.at(0, GrowFromCenter(dot), t=.4)
        self.play(Create(ds[0]), FadeIn(card("지름", RED, 44, WHITE).move_to([-3.4, -1.3, 0])), run_time=.8)
        self.at(1, LaggedStart(*[Create(x) for x in ds[1:]], lag_ratio=.3), t=1.3)
        X, Y = 3.1, -.1
        gnd = lambda k: cut(Polygon(*[[X + k * x, Y + y, 0] for x, y in ((1.75, 0), (3.6, 0), (3.6, -2.6), (1.4, -2.6), (1.4, -.38), (1.75, -.38))]), "#A9825A")
        G = VGroup(gnd(-1), gnd(1), txt("옆에서 본 모습", 36, NAVY).move_to([X, 3.0, 0]))
        lp = cut(Rectangle(width=3.4, height=.34), STEEL, .04).move_to([X, 1.8, 0])
        self.at(2, FadeIn(G, shift=U), FadeIn(lp), t=.6)
        self.play(lp.animate(rate_func=rf.ease_out_bounce).move_to([X, Y - .2, 0]), run_time=.7)
        T = VGroup(*[arrow(False, ORANGE, .8).move_to([X + k * 1.58, Y + .75, 0]) for k in (-1, 1)], txt("턱", 48, ORANGE).move_to([X, Y + .75, 0]))
        self.play(FadeIn(T, shift=.3 * D), run_time=.4)
        hb = dbl((X - 1.4, Y - 1.2), (X + 1.4, Y - 1.2), BLUE)
        self.at(3, FadeOut(T), Create(hb), FadeIn(txt("구멍", 42, BLUE).move_to([X, Y - 1.7, 0])), t=.8)
        self.at(4, lp.animate.move_to([X, 1.0, 0]), t=.4)
        self.play(Rotate(lp, PI, axis=U), run_time=.8)
        lb = dbl((X - 1.7, 1.55), (X + 1.7, 1.55), RED)
        self.at(5, Create(lb), FadeIn(txt("뚜껑", 42, RED).move_to([X, 2.05, 0])), t=.7)
        self.play(lp.animate(rate_func=rf.ease_out_bounce).move_to([X, Y - .2, 0]), run_time=.6)

    def s09(self):
        self.yard("#FFF0D2", "#E9B872", "#F3D09C")
        o = self.host([-5.1, -1.0, 0], 3.0)
        self.quiz()
        c = np.array([.6, -.05, 0])
        p = plate(1.9).move_to(c)
        self.at(0, FadeIn(p, scale=.5), t=.8)
        m = dbl((c[0] - 1.9, c[1]), (c[0] + 1.9, c[1]), RED, 11, .25).set_z_index(3)
        n = card("20cm", RED, 44, WHITE).move_to(c + [0, .6, 0]).set_z_index(3)
        self.at(1, Create(m), FadeIn(n), t=.9)
        q = card("?", ORANGE, 52, WHITE).move_to(c + [0, .6, 0]).set_z_index(3)
        self.at(2, FadeOut(n), Rotate(p, PI * .6), t=1.1)
        self.play(FadeIn(q), run_time=.3)
        a, b = card("더 길다", BLUE, 48, WHITE).move_to([5.1, .75, 0]), card("그대로", GREEN, 48, WHITE).move_to([5.1, -.75, 0])
        self.at(3, self.pop(a, b), t=1.0)
        self.think(3, [5.1, 2.2, 0])
        self.at(4, a.animate.set_opacity(.25), Indicate(b, 1.25, color=None), FadeOut(q), FadeIn(card("20cm", RED, 44, WHITE).move_to(c + [0, .6, 0]).set_z_index(3)), self.hop(o, .6), t=.9)
        self.at(5, Rotate(p, PI * 1.2), t=1.6)

    def s10(self):
        self.yard("#EDE4FA", "#A998DE", "#C6BAEC")
        o = self.host([-5.4, -1.2, 0], 2.5)
        self.title("비밀 3", VIO)
        self.road(.6, -.15, 6.0, 5.0)
        c = np.array([.6, -.15, 0])
        m = lid("o", 2.6).move_to(c)
        self.add(m)
        self.at(0, Indicate(m, 1.1, color=None), t=.9)
        x = self.cross([.6, -.15, 0], .8)
        self.at(1, FadeIn(x, scale=.4), t=.5)
        self.play(FadeOut(x, m), run_time=.3)
        H = hole("r", 2.4).shift(c)
        k = lid("r", 2.65, VIO).shift(c)
        self.at(2, FadeIn(H), FadeIn(k, scale=.5), t=.7)
        P = [Line([-.9, 0, 0], [.9, 0, 0]).set_stroke(YELLOW, 12) for _ in range(2)]
        W = 2.65
        clock = k[0][1]
        mid = lambda: (clock.get_top()[1] + clock.get_bottom()[1]) / 2
        for j, ln in enumerate(P):
            ln.stretch(1.9, 0)
            ln.add_updater(lambda q, s=(1, -1)[j]: q.move_to([c[0], mid() + s * (W / 2 + .06), 0]))
        self.at(3, FadeIn(*P), t=.4)
        self.play(Rotate(k, TAU / 3, about_point=c), run_time=1.7, rate_func=linear)
        self.at(4, self.pop(card("정폭도형", VIO, 58, WHITE).move_to([5.3, 1.3, 0])), t=.8)
        self.at(5, FadeIn(txt("폭이 일정해요", 42, NAVY).move_to([5.3, .1, 0])), Rotate(k, TAU / 3, about_point=c), t=1.4)

    def dancer(self, w=2.7):
        g = VGroup(cut(reuleaux(w), PINK), *[paper(Circle(.13), NAVY).move_to([x, .25, 0]) for x in (-.42, .42)], Arc(.38, PI * 1.12, PI * .76, color=NAVY, stroke_width=9).move_to([0, -.22, 0]),
                   *[paper(Ellipse(.3, .17), "#F47C78").move_to([x, -.1, 0]) for x in (-.72, .72)])
        g.edge = g[0][1]
        return g

    def hallway(self, x, w, h=5.6):
        """복도 두 벽의 안쪽 간격이 w"""
        self.add(paper(Rectangle(width=w, height=h), "#FFF6E2").move_to([x, .2, 0]))
        ws = [cut(Rectangle(width=.7, height=h), BLUE).move_to([x + k * (w / 2 + .35), .2, 0]) for k in (-1, 1)]
        self.add(*ws)
        return ws

    def twirl(self, d, x, y, speed):
        """돌면서도 두 벽 사이에 꼭 맞게 자리를 옮긴다"""
        s = [0.0]

        def up(m, dt):
            s[0] += dt
            m.rotate(speed[0] * dt, about_point=m.edge.get_center())
            m.shift([x - m.edge.get_center()[0], y + .18 * abs(np.sin(s[0] * 3)) * (speed[0] != 0) - m.edge.get_center()[1], 0])
        d.add_updater(up)

    def s11(self):
        self.yard("#FCE4EC", "#E79CB4", "#F2BFD0")
        o = self.host([-5.3, -1.2, 0], 2.5)
        X, W = .6, 2.9
        self.hallway(X, W)
        d = self.dancer(W).move_to([X, 0, 0])
        d.shift([X - d.edge.get_center()[0], 0, 0])
        self.at(0, FadeIn(d, shift=U), t=.9)
        Y = d.edge.get_center()[1]
        T = VGroup(*[arrow(True, ORANGE, .9).rotate(-k * PI / 2).move_to([X + k * 2.75, 1.9, 0]) for k in (-1, 1)])
        self.at(1, FadeIn(T), t=.7)
        self.play(T.animate(rate_func=there_and_back).scale(1.2), run_time=.6)
        sp = [0.0]
        self.twirl(d, X, Y, sp)
        self.until(self.data["lines"][2]["at"])
        sp[0] = 1.5
        nt = VGroup(*[VGroup(paper(Ellipse(.34, .25), k), Line([.15, 0, 0], [.15, .8, 0], color=k, stroke_width=7)).move_to(p) for k, p in ((VIO, [4.3, .2, 0]), (TEAL, [5.4, 1.0, 0]), (ORANGE, [6.3, .1, 0]))])
        self.at(2, self.pop(*nt), t=1.0)
        self.at(3, self.pop(card("딱!", RED, 52, WHITE).move_to([5.3, 2.5, 0])), t=.6)
        sp[0] = 2.2
        self.at(4, self.hop(o, .4), t=.9)
        self.at(5, FadeOut(nt), self.pop(card("정폭도형", VIO, 66, WHITE).move_to([5.05, .2, 0])), t=.8)

    def s12(self):
        self.yard()
        o = self.host([-6.0, -2.0, 0], 1.9)
        W = 3.3
        c = np.array([-2.6, .55, 0])
        big = paper(reuleaux(W), "#CFC6F3").shift(c)
        self.at(0, GrowFromCenter(big), t=.7)
        nm = card("뢸로 삼각형", VIO, 48, WHITE).move_to([-2.6, 3.0, 0])
        self.play(self.pop(nm), run_time=.5)
        r = W / np.sqrt(3)
        V = [c + [r * np.cos(a), r * np.sin(a), 0] for a in (PI / 2, PI / 2 + TAU / 3, PI / 2 + 2 * TAU / 3)]
        tri = Polygon(*V, color=NAVY, stroke_width=7)
        self.at(1, FadeOut(big), FadeIn(tri), t=.6)
        dot = paper(Circle(.16), RED).move_to(V[0]).set_z_index(4)
        self.play(GrowFromCenter(dot, rate_func=rf.ease_out_back), run_time=.5)

        def arc(i):
            p = [q + c for q in reuleaux_pts(W, 28)]
            q = p[i * 28:(i + 1) * 28] + [p[((i + 1) * 28) % 84]]
            return VMobject().set_points_as_corners(q).set_stroke((RED, BLUE, GREEN)[i], 13)
        a = [arc(i) for i in range(3)]
        a0 = a[0]
        arm = Line(V[0], V[1]).set_stroke(ORANGE, 6)
        self.add(arm)
        self.at(2, Create(a0), Rotate(arm, PI / 3, about_point=V[0]), t=1.3, rate_func=linear)
        self.remove(arm)
        self.at(3, dot.animate.move_to(V[1]), t=.2)
        self.play(Create(a[1]), run_time=.45)
        self.play(dot.animate.move_to(V[2]), run_time=.15)
        self.play(Create(a[2]), run_time=.45)
        co = VGroup(cut(heptagon(2.5), "#C9D1D8"), heptagon(2.1).set_stroke(STEEL, 6), txt("50", 84, STEEL)).move_to([3.9, .7, 0])
        self.at(4, FadeOut(dot), FadeIn(co, shift=2 * L), t=.9)
        self.play(FadeIn(txt("영국의 50펜스 모양", 42, NAVY).move_to([3.9, -1.35, 0])), run_time=.4)
        W2 = 2.5
        e = co[0][1]
        bars = [Line([2.2, 0, 0], [5.6, 0, 0]).set_stroke(RED, 11) for _ in range(2)]
        for s, b in zip((1, -1), bars):
            b.add_updater(lambda q, s=s: q.move_to([3.9, (e.get_top()[1] + e.get_bottom()[1]) / 2 + s * (W2 / 2 + .06), 0]))
        self.at(5, FadeIn(*bars), t=.3)
        self.play(Rotate(co, TAU * 3 / 7, about_point=[3.9, .7, 0]), run_time=1.9, rate_func=linear)

    def s13(self):
        self.yard("#D5E9F7", "#8FB9DD", "#B4D2EA")
        o = self.host([-5.3, -1.1, 0], 2.7)
        self.quiz("마지막 퀴즈")
        self.at(1, self.pop(card("폭이 늘 같은 도형?", NAVY, 44, WHITE).move_to([1.95, 1.75, 0])), t=.8)
        a = lid("sq", 1.9, BLUE).move_to([.0, -.35, 0])
        b = lid("r", 2.1, VIO).move_to([3.9, -.35, 0])
        na, nb = card("1", BLUE, 46, WHITE).move_to([-1.6, -.35, 0]), card("2", VIO, 46, WHITE).move_to([1.85, -.35, 0])
        self.at(2, self.pop(na, a), t=.8)
        self.play(self.pop(nb, b), run_time=.8)
        self.think(3, [1.95, -1.9, 0])
        ring = Circle(1.5, color=RED, stroke_width=14).move_to([3.9, -.35, 0])
        self.at(4, Create(ring), self.hop(o, .6), t=.8)
        self.play(Rotate(b, TAU / 3), run_time=.8)
        d = VGroup(Line([-.95, -1.3, 0], [.95, .6, 0]).set_stroke(RED, 13))
        self.at(5, Create(d), t=.7)
        self.play(FadeIn(card("대각선이 더 길어요", RED, 40, WHITE).move_to([0, -2.15, 0])), run_time=.4)

    def s14(self):
        self.yard("#EDE4FA", "#A998DE", "#C6BAEC")
        a = VGroup(bread(1.7), Line([-.85, -.85, 0], [.85, .85, 0]).set_stroke(RED, 11))
        b = VGroup(paper(Circle(.85), "#5BB8DC"), paper(Circle(.24), LEAF), paper(Rectangle(width=1.7, height=.17), BROWN).rotate(.5))
        b.scale(.8)
        c = self.dancer(2.7).scale(.48)
        self.outro([(a, "대각선", RED), (b, "지름", GREEN), (c, "정폭도형", VIO)], "세 가지 비밀")

    def thumb_props(self):
        return [lid("o", 2.0).move_to([-3.3, .72, 0]), lid("sq", 1.6, BLUE).rotate(.2).move_to([-.75, .72, 0]), txt("?", 170, YELLOW).move_to([5.0, 2.6, 0])]
