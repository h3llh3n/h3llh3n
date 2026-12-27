"""은행은 왜 내 돈에 이자를 줄까?"""
from manim import UpdateFromAlphaFunc

from edu.pipeline.stage import *

BLUE, VIO = "#3C7DC4", "#7B6BD6"


class Video(Stage):
    def ride(self, m, w, dx, t, **k):
        """자전거가 바퀴를 굴리며 dx 만큼 간다"""
        a = -dx / (w[0].width / 2)
        sp = [x.get_center() - m.get_center() for x in w]
        base, start = [x.copy() for x in w], m.get_center().copy()

        def go(g, q):
            g.move_to(start + dx * q * R_)
            for x, b, s in zip(w, base, sp):
                x.become(b.copy().rotate(a * q).move_to(g.get_center() + s))
        return UpdateFromAlphaFunc(m, go, run_time=t, **k)

    def rider(self, color=TEAL, shirt=RED):
        b = bike(color, 1.35)
        c = child(shirt, h=1.5).move_to(b.get_center() + np.array([-.22, .82, 0]))
        return VGroup(c, b), b[0:2]

    def s01(self):
        self.back("#DDF1E4", "#7FC79A", "#A5D9B6")
        o = self.host([-5.2, -.95, 0], 2.8)
        p, b = piggy(1.9).move_to([-.9, -1.0, 0]), bank(2.9).move_to([4.2, -.55, 0])
        self.play(FadeIn(p, shift=U), FadeIn(b, shift=U), run_time=.6)
        self.at(0, self.flap(o), t=1.4)
        c1, c2 = bill(w=1.7).move_to([-1.0, 2.9, 0]), bill(w=1.7).move_to([4.2, 3.0, 0])
        self.at(1, FadeIn(c1, shift=D), t=.5)
        self.play(c1.animate(rate_func=rf.ease_out_bounce).move_to([-1.0, .75, 0]), run_time=.8)
        self.at(2, Wiggle(c1), FadeIn(calendar("1년", 1.0).move_to([1.4, 2.6, 0])), t=1.1)
        self.at(3, FadeIn(c2, shift=D), t=.4)
        ex = VGroup(*[coin(.27).move_to([3.5 + i * .7, 2.0, 0]) for i in range(3)])
        self.play(c2.animate.move_to([4.2, 2.85, 0]), LaggedStart(*[GrowFromCenter(x, rate_func=rf.ease_out_back) for x in ex], lag_ratio=.3), run_time=.9)
        q = txt("?", 170, ORANGE).move_to([-3.1, 1.7, 0])
        self.at(4, self.pop(q), self.hop(o, .3), t=.9)
        self.at(5, FadeOut(q), LaggedStart(*[GrowFromCenter(card(str(i + 1), c, 56, WHITE).move_to([-5.9 + i * 1.4, 2.8, 0])) for i, c in enumerate((BLUE, ORANGE, VIO))], lag_ratio=.35), t=1.3)

    def s02(self):
        self.back("#CFE3F7", "#7FA9D6", "#A7C5E6")
        o = self.host([-5.3, -1.0, 0], 2.6)
        t = self.title("비밀 1", BLUE)
        self.at(0, ReplacementTransform(t, card("비밀 1  예금", BLUE, 56, WHITE).move_to([0, 3.0, 0])), t=.6)
        b = bank(3.2).move_to([.4, -.3, 0])
        cs = VGroup(*[coin(.3).move_to([-3.4 - i * .6, .2 + .25 * (i % 2), 0]) for i in range(4)])
        self.at(1, FadeIn(b), LaggedStart(*[c.animate(rate_func=rf.ease_in_out_sine).move_to([.4, -.9, 0]).scale(.4) for c in cs], lag_ratio=.18), t=1.4)
        self.remove(*cs)
        s = safe(2.5).move_to([4.8, -.8, 0])
        self.at(2, FadeIn(s, shift=L), t=.7)
        z = VGroup(*[txt("z", 40 + 16 * i, NAVY).move_to([5.3 + i * .4, 1.0 + i * .5, 0]) for i in range(3)])
        self.at(3, LaggedStart(*[FadeIn(x, shift=.2 * U) for x in z], lag_ratio=.3), t=1.1)
        run = VGroup(*[VGroup(coin(.3, ""), *[paper(Circle(.035), NAVY).move_to([x, .05, 0]) for x in (-.09, .09)]).move_to(s.get_center() + [0, -.3, 0]) for _ in range(5)])
        self.at(4, FadeOut(z), s[2].animate.stretch(.12, 0, about_edge=L), t=.4)
        self.add(run)
        self.play(LaggedStart(*[c.animate(rate_func=rf.ease_out_sine).shift((-2.2 + i * 1.05) * R_ + (2.1 + .35 * (i % 2)) * U) for i, c in enumerate(run)], lag_ratio=.12), run_time=1.1)

    def s03(self):
        self.back(SKY, LEAF, "#8CCB8F")
        o = self.host([-5.5, -1.1, 0], 2.4)
        sh = shed(6.2).move_to([1.6, -.35, 0])
        self.play(FadeIn(sh, shift=D), run_time=.6)
        bs = [bike(c, 1.25).move_to([-9, -1.2, 0]) for c in (TEAL, ORANGE, VIO)]
        self.add(*bs)
        self.at(1, *[self.ride(b, b[0:2], 9 + 3.5 - i * 2.05 - .1, 1.5) for i, b in enumerate(bs)], t=1.5)
        lab = card("맡겨 둔 자전거 = 예금", BLUE, 44, WHITE).move_to([1.6, 2.7, 0])
        self.at(2, self.pop(lab), t=.8)
        k = child(RED, h=1.5).move_to([6.6, -1.0, 0])
        self.at(3, FadeIn(k, shift=L), t=.6)
        self.play(k.animate.move_to(bs[0].get_center() + np.array([-.22, .75, 0])), run_time=.8)
        g = VGroup(k, bs[0])
        self.at(4, self.ride(g, bs[0][0:2], 6.0, 1.5), t=1.5)
        self.at(5, LaggedStart(*[GrowFromCenter(paper(Star(5, outer_radius=.28, inner_radius=.13), YELLOW).move_to([x, .3, 0])) for x in (-.4, 1.4, 3.2)], lag_ratio=.2), self.hop(o, .4), t=1.0)

    def s04(self):
        self.back("#CFE3F7", "#7FA9D6", "#A7C5E6")
        o = self.host([-5.6, -1.2, 0], 2.2)
        b = bank(2.9).move_to([.5, -.6, 0])
        self.play(FadeIn(b, shift=U), run_time=.6)
        ps = VGroup(*[child(c, h=1.15).move_to([-3.4, y, 0]) for c, y in ((TEAL, 2.2), (RED, .75), (VIO, -.7))])
        cs = VGroup(*[coin(.24).next_to(p, R_, .15) for p in ps])
        self.at(1, FadeIn(ps, shift=R_), FadeIn(cs, shift=R_), t=.6)
        self.play(LaggedStart(*[c.animate.move_to([.5, .1, 0]).scale(.5) for c in cs], lag_ratio=.2), run_time=.9)
        self.remove(*cs)
        big = coin(.5).move_to([.5, 1.75, 0])
        self.at(2, GrowFromCenter(big, rate_func=rf.ease_out_back), t=.6)
        shop, home = house(1.7, ORANGE, "가게").move_to([5.0, 1.9, 0]), house(1.7, BLUE, "집").move_to([5.0, -.55, 0])
        for i, h in ((3, shop), (4, home)):
            c = coin(.3).move_to(big)
            self.at(i, FadeIn(h, shift=L), t=.45)
            self.play(c.animate.move_to(h.get_left() + .3 * L), run_time=.7)
        s = safe(1.2).move_to([2.55, -1.3, 0])
        self.at(5, FadeIn(s, scale=.5), t=.6)
        self.at(6, big.animate.scale(.6).move_to(s), t=.7)
        self.play(FadeIn(card("남겨 둔 돈", CREAM, 32).next_to(s, D, .1), scale=.6), run_time=.4)

    def s05(self):
        self.back("#FFE9B8", "#F0B544", "#F6CC78")
        o = self.host([-5.5, -1.0, 0], 2.5)
        self.title("한 줄 퀴즈", ORANGE, 2.95, 60)
        b = bank(1.9).move_to([1.2, .95, 0])
        self.at(1, FadeIn(b, scale=.6), t=.6)
        a1, a2 = safe(1.8).move_to([-1.1, -1.15, 0]), VGroup(coin(.42), arrow(True, TEAL, 1.0).rotate(-PI / 2), house(1.3, ORANGE)).arrange(R_, buff=.25).move_to([3.7, -1.1, 0])
        self.at(2, self.pop(a1), t=.6)
        self.at(3, FadeIn(a2, shift=U), t=.7)
        self.think(3, [6.0, 2.4, 0])
        ring = RoundedRectangle(corner_radius=.3, width=4.6, height=2.0, color=RED, stroke_width=14).move_to(a2)
        self.at(4, Create(ring), a1.animate.set_opacity(.3), self.hop(o, .8), t=.8)
        self.at(5, a1.animate.set_opacity(1), Indicate(a1, 1.1, color=None), t=.8)

    def s06(self):
        self.back("#FBD9DF", "#E58FA0", "#EFB3BF")
        o = self.host([-5.3, -1.0, 0], 2.6)
        ttl = self.title("비밀 2", RED)
        k, b = child(TEAL, h=2.0).move_to([-2.0, -.9, 0]), bank(2.8).move_to([3.6, -.5, 0])
        c = bill(w=1.7).move_to([-1.0, .85, 0])
        self.at(1, FadeIn(k), FadeIn(b), FadeIn(c), t=.45)
        self.play(c.animate(path_arc=-1.0).move_to([3.6, 1.55, 0]), run_time=.9)
        f = card("공짜?", YELLOW, 70).move_to([.9, 1.6, 0])
        self.at(2, self.pop(f), t=.5)
        self.play(Rotate(f, .16, rate_func=lambda t: np.sin(t * TAU * 1.5)), run_time=1.0)
        cs = VGroup(*[coin(.27).move_to([3.0 - i * .4, -.4, 0]) for i in range(3)])
        self.at(3, FadeOut(f, scale=.4), LaggedStart(*[x.animate(path_arc=-1).move_to([-1.0 + i * .6, .4, 0]) for i, x in enumerate(cs)], lag_ratio=.2), t=1.1)
        w = card("이자", RED, 120, WHITE).move_to([.5, 2.0, 0])
        self.at(4, FadeOut(ttl), GrowFromCenter(w, rate_func=rf.ease_out_back), t=.6)
        self.play(Indicate(w, 1.12, color=None), run_time=.7)

    def s07(self):
        self.back(SKY, LEAF, "#8CCB8F")
        o = self.host([-5.5, -1.1, 0], 2.4)
        sh = shed(4.0).move_to([4.4, -.35, 0])
        self.add(sh)
        g, w = self.rider(TEAL, RED)
        g.move_to([-9.5, -.85, 0])
        self.add(g)
        self.at(1, self.ride(g, w, 9.3, 1.4), t=1.4)
        own = child(VIO, h=1.4).move_to([4.6, -1.15, 0])
        self.at(2, FadeIn(own), t=.3)
        s = candy(.3).move_to([.6, .5, 0])
        self.play(GrowFromCenter(s, rate_func=rf.ease_out_back), run_time=.35)
        self.play(s.animate(path_arc=-1.2).move_to([3.4, -.2, 0]), run_time=.7)
        lab = card("별사탕 = 이자", RED, 48, WHITE).move_to([-.4, 2.75, 0])
        self.at(3, self.pop(lab), Indicate(s, 1.6, color=None), t=.9)
        cal = VGroup(*[calendar(f"{i}일", .85).move_to([-2.4 + i * 1.0, 1.55, 0]) for i in (1, 2, 3)])
        more = VGroup(*[candy(.2, c).move_to([3.95 + .52 * i, .5, 0]) for i, c in enumerate((YELLOW, TEAL, ORANGE))])
        self.at(4, LaggedStart(*[AnimationGroup(FadeIn(a, shift=.3 * L), GrowFromCenter(b)) for a, b in zip(cal, more)], lag_ratio=.4), t=1.4)
        b2 = bike(ORANGE, 1.1).move_to([5.3, -1.45, 0])
        more2 = VGroup(*[candy(.2, c).move_to([3.43 + .52 * i, 0.0, 0]) for i, c in enumerate((PINK, VIO, LEAF, RED)) if i])
        self.at(5, FadeIn(b2, shift=L), LaggedStart(*[GrowFromCenter(x) for x in more2], lag_ratio=.25), t=1.2)

    def s08(self):
        self.back("#E6E0F8", "#A998DE", "#C6BAEC")
        o = self.host([-5.5, -1.15, 0], 2.4)
        self.title("이자 계산하기", VIO, 3.0, 54)
        y = 1.55
        a, b, c = card("맡긴 돈", BLUE, 46, WHITE).move_to([-2.4, y, 0]), card("이자율", ORANGE, 46, WHITE).move_to([1.2, y, 0]), card("기간", TEAL, 46, WHITE).move_to([4.6, y, 0])
        x1, x2 = VGroup(Line([-.2, -.2, 0], [.2, .2, 0]), Line([-.2, .2, 0], [.2, -.2, 0])).set_stroke(NAVY, 10).move_to([-.55, y, 0]), VGroup(Line([-.2, -.2, 0], [.2, .2, 0]), Line([-.2, .2, 0], [.2, -.2, 0])).set_stroke(NAVY, 10).move_to([2.95, y, 0])
        self.at(1, LaggedStart(*[GrowFromCenter(m, rate_func=rf.ease_out_back) for m in (a, x1, b, x2, c)], lag_ratio=.25), t=1.6)
        self.at(2, Indicate(b, 1.15, color=None), t=.9)
        va, vc = bill(w=2.1).move_to([-2.4, -.1, 0]), calendar("1년", 1.2).move_to([4.6, -.1, 0])
        self.at(3, FadeIn(va, shift=U), FadeIn(vc, shift=U), t=.7)
        vb = card("3%", CREAM, 66).move_to([1.2, -.1, 0])
        self.at(4, FadeIn(vb, shift=U), t=.7)
        n = ValueTracker(0)
        out = always_redraw(lambda: card(f"이자 {n.get_value():.0f}원", RED, 72, WHITE).move_to([1.2, -1.75, 0]))
        self.at(5, FadeIn(out), t=.2)
        self.play(n.animate.set_value(300), run_time=1.1)
        self.at(6, self.hop(o, .4), t=.8)

    def s09(self):
        self.back("#FFE9B8", "#F0B544", "#F6CC78")
        o = self.host([-5.4, -.95, 0], 2.6)
        self.title("한 줄 퀴즈", ORANGE, 3.05, 60)
        k = lambda s, c, w: VGroup(cut(RoundedRectangle(corner_radius=.25, width=w, height=2.0), c), txt(s, 62, WHITE))
        a, b, y = k("20,000원", BLUE, 4.0).move_to([-1.0, .35, 0]), k("5%", ORANGE, 2.4).move_to([3.0, .35, 0]), calendar("1년", 1.5).move_to([5.7, .35, 0])
        for i, ms in ((1, (a, y)), (2, (b,))):
            for m in ms:
                m.stretch(.02, 0)
            self.at(i, *[m.animate(rate_func=rf.ease_out_back).stretch(50, 0) for m in ms], t=.7)
        q = card("이자는 얼마?", YELLOW, 54).move_to([1.6, -1.65, 0])
        self.at(3, self.pop(q), t=.7)
        self.think(3, [5.8, 2.45, 0])
        an = card("이자 1,000원!", RED, 68, WHITE).move_to([1.6, -1.6, 0])
        self.at(4, ReplacementTransform(q, an), self.hop(o, .8), t=.7)
        self.at(5, ReplacementTransform(a, k("21,000원", BLUE, 4.0).move_to(a)), t=.8)

    def s10(self):
        self.back("#D8EEDD", "#6FB98A", "#9BD0AE")
        o = self.host([-5.4, -1.0, 0], 2.6)
        self.title("비밀 3", "#2F9E63")
        b = bank(3.0).move_to([-1.0, -.45, 0])
        self.at(0, FadeIn(b), t=.5)
        g = glass(2.0).move_to([-3.4, 1.6, 0])
        self.at(1, FadeIn(g), t=.3)
        self.play(g.animate(path_arc=.9).move_to([-.4, .3, 0]), run_time=1.0)
        k = child(ORANGE, h=2.0).move_to([5.2, -.95, 0])
        self.at(2, FadeOut(g), FadeIn(k, shift=L), t=.6)
        cs = VGroup(*[coin(.27).move_to([4.2, -.2, 0]) for _ in range(5)])
        self.at(3, LaggedStart(*[c.animate(path_arc=.8).move_to([.9, -.5 + .05 * i, 0]) for i, c in enumerate(cs)], lag_ratio=.18), t=1.6)
        w = card("대출", "#2F9E63", 110, WHITE).move_to([3.0, 1.6, 0])
        self.at(4, GrowFromCenter(w, rate_func=rf.ease_out_back), t=.7)

    def s11(self):
        self.back(SKY, LEAF, "#8CCB8F")
        o = self.host([-5.7, -1.2, 0], 2.2)
        sh = shed(3.4, "나눔터").move_to([1.1, -.35, 0])
        self.add(sh)
        k = child(RED, h=1.6).move_to([-2.9, -1.0, 0])
        b = bike(TEAL, 1.2).move_to([1.1, -1.3, 0])
        self.add(b)
        self.at(0, FadeIn(k, shift=R_), self.pop(card("자전거 빌리기 = 대출", "#2F9E63", 42, WHITE).move_to([-1.4, 2.95, 0])), t=.8)
        cs = VGroup(*[candy(.25, c).move_to([-3.8 + i * .58, .6, 0]) for i, c in enumerate((PINK, YELLOW, ORANGE, TEAL, VIO))])
        self.at(1, LaggedStart(*[GrowFromCenter(c, rate_func=rf.ease_out_back) for c in cs], lag_ratio=.2), t=1.2)
        self.at(2, LaggedStart(*[c.animate(path_arc=-.9).move_to([-.05 + i * .58, .1, 0]) for i, c in enumerate(cs)], lag_ratio=.12), t=1.2)
        own = child(VIO, h=1.6).move_to([5.7, -1.0, 0])
        self.at(3, FadeIn(own, shift=L), t=.4)
        self.play(LaggedStart(*[c.animate(path_arc=-.9).move_to([4.9 + i * .58, .5, 0]) for i, c in enumerate(cs[2:])], lag_ratio=.15), run_time=1.0)
        self.play(FadeIn(card("주인 3개", VIO, 36, WHITE).move_to([5.45, 1.25, 0]), scale=.6), run_time=.3)
        self.at(4, cs[:2].animate.arrange(R_, buff=.12).move_to([1.1, .1, 0]), FadeIn(card("나눔터 2개", ORANGE, 36, WHITE).move_to([1.1, -2.3, 0]), scale=.6), t=.8)
        self.at(5, Rotate(b, .15, rate_func=lambda t: np.sin(t * TAU * 2)), self.hop(o, .4), t=1.1)

    def s12(self):
        self.back("#D9F0F7", "#8EC9DB", "#AFDBE8")
        o = self.host([-5.4, -1.1, 0], 2.5)
        b = bank(2.0).move_to([-2.2, 1.9, 0])
        self.play(FadeIn(b), run_time=.5)
        base = Line([-1.2, -1.75, 0], [5.6, -1.75, 0], color=NAVY, stroke_width=6)
        self.add(base)
        t1, t2 = ValueTracker(.02), ValueTracker(.02)
        mk = lambda t, x, c: always_redraw(lambda: paper(Rectangle(width=1.7, height=max(.02, t.get_value())), c).move_to([x, -1.72 + t.get_value() / 2, 0]))
        b1, b2 = mk(t1, .4, RED), mk(t2, 3.0, BLUE)
        self.add(b1, b2)
        self.at(1, t1.animate.set_value(3.3), FadeIn(txt("대출 이자", 36).move_to([.4, -2.1, 0])), t=1.2)
        self.at(2, t2.animate.set_value(2.0), FadeIn(txt("예금 이자", 36).move_to([3.0, -2.1, 0])), t=1.0)
        gap = paper(Rectangle(width=1.7, height=1.3), YELLOW).move_to([3.0, .93, 0]).set_opacity(.75)
        gl = card("은행이 버는 돈", YELLOW, 42).move_to([5.0, 2.3, 0])
        self.at(3, FadeIn(gap), self.pop(gl), t=.8)
        self.play(Indicate(gap, 1.08, color=None), run_time=.7)
        self.at(4, *[FadeOut(m) for m in self.mobjects if m in (gap, gl, b1, b2, base) or getattr(m, "text", "") in ("대출이자", "예금이자")], t=.4)
        m1, m2 = VGroup(bill("빌린 돈", 2.6)).move_to([-.4, .1, 0]), VGroup(*[coin(.33) for _ in range(3)], card("이자", RED, 44, WHITE)).arrange(R_, buff=.15).move_to([4.1, .1, 0])
        self.play(FadeIn(m1, shift=U), run_time=.5)
        self.at(5, FadeIn(txt("+", 100).move_to([1.6, .1, 0])), FadeIn(m2, shift=U), t=.7)

    def s13(self):
        self.back("#26475F", "#1B3549", "#1F3C52")
        o = self.host([-5.4, -1.1, 0], 2.5)
        self.title("마지막 퀴즈", ORANGE, 2.95, 60)
        piv = np.array([1.7, -.6, 0])
        plank = paper(RoundedRectangle(corner_radius=.08, width=6.4, height=.2), BROWN).move_to(piv)
        foot = paper(Polygon(piv + [-.6, -1.4, 0], piv + [.6, -1.4, 0], piv + [0, -.05, 0]), GRAY)
        a, b = card("예금", BLUE, 64, WHITE).move_to(piv + [-2.3, .75, 0]), card("대출", RED, 64, WHITE).move_to(piv + [2.3, .75, 0])
        saw = VGroup(plank, a, b)
        self.add(foot)
        self.at(1, FadeIn(saw, shift=D), t=.7)
        self.at(2, Rotate(saw, .1, about_point=piv, rate_func=lambda t: np.sin(t * TAU)), t=1.4)
        self.think(2, [6.1, 2.5, 0])
        self.at(3, Rotate(saw, .2, about_point=piv, rate_func=rf.ease_out_bounce), self.hop(o, .7), t=.9)
        self.at(4, FadeIn(card("그 차이 = 은행의 수입", YELLOW, 46).move_to([1.4, -2.0, 0]), shift=U), t=.7)
        self.at(5, self.flap(o, 3), t=1.4)

    def s14(self):
        self.back("#DDF1E4", "#7FC79A", "#A5D9B6")
        self.outro([(bike(TEAL, 1.7), "예금", BLUE), (VGroup(*[candy(.36, c) for c in (PINK, YELLOW, TEAL)]).arrange(R_, buff=.12), "이자", RED), (VGroup(bill(w=1.5), coin(.36)).arrange(R_, buff=.15), "대출", "#2F9E63")])

    def thumb_props(self):
        return [coin(.62).rotate(.15).move_to([1.7, 2.5, 0]), coin(.42).move_to([2.9, 3.1, 0]), coin(.36).move_to([2.75, 1.75, 0]),
                card("이자", RED, 76, WHITE).rotate(.08).move_to([4.5, -3.0, 0])]
