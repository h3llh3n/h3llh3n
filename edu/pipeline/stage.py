"""장면별 움직임. scenes.json 의 문장 시각에 맞춰 움직인다."""
import numpy as np
from manim import (DOWN, LEFT, ORIGIN, PI, RIGHT, TAU, UP, AnimationGroup, Circle, Create, Ellipse, FadeIn, FadeOut, FadeTransform, GrowFromCenter,
                   Indicate, LaggedStart, Line, MoveAlongPath, Polygon, Rectangle, ReplacementTransform, Rotate, RoundedRectangle, Scene, Succession,
                   VGroup, ValueTracker, VMobject, Wiggle, always_redraw, linear, rate_functions as rf, there_and_back)

from .props import *

L, R_, U, D = LEFT, RIGHT, UP, DOWN
FLOOR = -2.35


class Stage(Scene):
    data = None                                 # render.py 가 scenes.json 의 한 항목을 넣는다
    now = 0.0

    def play(self, *a, **k):
        super().play(*a, **k)
        self.now = self.renderer.time

    def until(self, t):
        d = round((t - self.renderer.time) * 30) / 30
        if d >= 1 / 30:
            self.wait(d)

    def at(self, i, *anims, t=.8, delay=0.0, **k):
        """i번째 문장이 시작할 때 움직인다. 다음 문장을 넘기지 않게 길이를 줄인다."""
        ln = self.data["lines"]
        a = ln[i]["at"] + delay
        self.until(a)
        limit = (ln[i + 1]["at"] if i + 1 < len(ln) else self.data["duration_sec"]) - self.renderer.time - 1 / 30
        self.play(*anims, run_time=max(1 / 30, min(t, limit)), **k)

    def back(self, color, hill, hill2=None):
        self.camera.background_color = color
        for y, col, ph in ((-2.0, hill2 or hill, 0), (-2.6, hill, 2)):
            m = VMobject()
            pts = [[x, y + .28 * np.sin(x * .7 + ph), 0] for x in np.linspace(-7.6, 7.6, 30)]
            m.set_points_as_corners([[-7.6, -4.6, 0], *pts, [7.6, -4.6, 0], [-7.6, -4.6, 0]])
            self.add(paper(m, col))

    def host(self, pos, h=2.6):
        """쏘쏘: 말할 때 부리가 움직이고 가끔 눈을 깜빡인다."""
        o = owl(h).move_to(pos)
        m, e = o.parts["mouth"], o.parts["eyes"]
        clock, h0, e0 = [0.0], m.height, e.height

        def live(g, dt):
            clock[0] += dt
            t = clock[0]
            say = any(x["at"] <= t <= x["at"] + x["dur"] for x in self.data["lines"])
            k = .45 + .55 * abs(np.sin(t * 11)) if say else .25
            m.stretch_to_fit_height(k * h0, about_edge=U)
            e.stretch_to_fit_height((.08 if t % 3.1 < .12 else 1.0) * e0)
        o.add_updater(live)
        o.set_z_index(1)
        self.add(o)
        return o

    def flap(self, o, n=2, a=.5):
        f = lambda t: np.sin(t * PI * 2 * n) * a
        wl, wr = o.parts["wl"], o.parts["wr"]
        return AnimationGroup(Rotate(wl, -a, about_point=wl.get_corner(U + R_), rate_func=lambda t: abs(np.sin(PI * n * t))),
                              Rotate(wr, a, about_point=wr.get_corner(U + L), rate_func=lambda t: abs(np.sin(PI * n * t))))

    def hop(self, o, h=.5):
        return o.animate(rate_func=there_and_back).shift(h * U)

    def pop(self, *ms):
        return LaggedStart(*[GrowFromCenter(m, rate_func=rf.ease_out_back) for m in ms], lag_ratio=.25)

    def think(self, i, pos):
        """i번째 문장(질문)이 끝나고 정답 전까지 말없이 생각할 시간"""
        ln, nxt = self.data["lines"][i], self.data["lines"][i + 1]["at"]
        self.until(ln["at"] + ln["dur"] + .1)
        g = VGroup(paper(Circle(.75), CREAM, ORANGE, 12), txt("?", 92, ORANGE)).move_to(pos)
        self.play(GrowFromCenter(g, rate_func=rf.ease_out_back), run_time=.3)
        n = 3
        d = (nxt - self.renderer.time - .3) / n
        for k in range(n):
            self.play(Rotate(g[1], (.35, -.35, .35)[k], rate_func=there_and_back), g[0].animate(rate_func=there_and_back).scale(1.1), run_time=d)
        self.play(FadeOut(g, scale=.4), run_time=.2)

    def curtain(self):
        """장면 사이를 색종이로 넘긴다. 방향과 모양은 장면마다 다르다."""
        n, end, clock = int(self.data["scene_id"][1:]), self.data["duration_sec"], [0.0]
        pal = (TEAL, YELLOW, ORANGE, "#7B6BD6", RED)
        ways = (L, U, R_, D)

        def panel(k, start):
            m = paper(Rectangle(width=14.8, height=8.6), pal[k % 5]).set_z_index(50)
            way = np.array(ways[k % 4]) * np.array([15, 8.8, 0])

            def move(x, dt=0):
                t = clock[0]
                q = min(1, t / .42) if start else max(0, (t - end + .36) / .33)
                x.move_to(way * rf.ease_in_out_sine(q) if start else -way * (1 - rf.ease_in_out_sine(min(1, q))))
            m.add_updater(move)
            move(m)
            return m
        tick = VMobject()
        tick.add_updater(lambda m, dt: clock.__setitem__(0, clock[0] + dt))
        self.add(tick)
        if n > 1:
            self.add(panel(n, True))
        if n < 14:
            self.add(panel(n + 1, False))

    def construct(self):
        self.curtain()
        getattr(self, self.data["scene_id"].lower())()
        self.until(self.data["duration_sec"])

    # ---- 시작
    def s01(self):
        self.back(SKY, LEAF, "#8CCB8F")
        shop = VGroup(cut(Rectangle(width=4.6, height=3.4), CREAM), paper(Rectangle(width=4.0, height=.16), BROWN).shift(.62 * D))
        roof = VGroup(*[paper(Polygon([x, 0, 0], [x + .77, 0, 0], [x + .77, -.7, 0], [x, -.7, 0]), RED if i % 2 else WHITE) for i, x in enumerate(np.arange(-2.7, 2.6, .77))])
        shop = VGroup(shop, roof.move_to([0, 1.75, 0]), card("과자 가게", YELLOW, 40).move_to([0, 2.45, 0])).move_to([3, .15, 0])
        self.add(shop)
        o = self.host([-8.4, -.75, 0], 3.1)
        self.play(o.animate(rate_func=rf.ease_out_bounce).move_to([-3.6, -.75, 0]), run_time=.65)
        self.at(0, self.flap(o), t=1.6)
        bag = snack(h=1.6).move_to([1.65, -.17, 0])
        p1, p2 = tag("1,000원").move_to([3.75, -.2, 0]), tag("1,300원", RED).move_to([3.75, -.2, 0])
        self.at(1, self.pop(bag, p1), t=1)
        self.at(2, Wiggle(p1), t=.6)
        self.play(ReplacementTransform(p1, p2), self.hop(o, .7), run_time=.6)
        self.at(3, Indicate(bag, 1.15, color=ORANGE), t=1.1)
        q = txt("?", 170, ORANGE).move_to([-1.1, 1.6, 0])
        self.at(4, self.pop(q), Rotate(o, .1, rate_func=there_and_back), t=.9)
        self.at(5, FadeOut(q), LaggedStart(*[GrowFromCenter(card(str(i + 1), c, 60).move_to([-5.2 + i * 1.6, 2.6, 0])) for i, c in enumerate((TEAL, YELLOW, ORANGE))], lag_ratio=.35), t=1.4)

    # ---- 수요와 공급
    def s02(self):
        self.back("#FFE3A3", "#F6B95C", "#FACB7D")
        o = self.host([0, -.9, 0], 2.7)
        self.play(FadeIn(card("비밀 1", TEAL, 56, WHITE).move_to([0, 3.05, 0]), shift=D), run_time=.6)
        bag = VGroup(snack(h=1.9), tag("? 원").scale(.8).shift(1.35 * D)).move_to([-4.2, .2, 0])
        self.at(1, FadeIn(bag, shift=2 * R_), t=.7)
        boss = child(RED, NAVY, 2.4).move_to([4.2, -.4, 0])
        hat = cut(RoundedRectangle(corner_radius=.15, width=.95, height=.42), WHITE).move_to(boss.get_top() + .08 * U)
        self.at(2, FadeIn(VGroup(boss, hat), shift=2 * L), t=.7)
        self.at(3, boss.animate.set_opacity(.35), hat.animate.set_opacity(.35), Rotate(o, .12, rate_func=there_and_back), t=.7)
        a, b = card("수요", ORANGE, 84, WHITE).move_to([-10, 1.25, 0]), card("공급", TEAL, 84, WHITE).move_to([10, 1.25, 0])
        self.add(a, b)
        self.at(4, a.animate(rate_func=rf.ease_out_back).move_to([-1.55, 1.42, 0]), b.animate(rate_func=rf.ease_out_back).move_to([1.55, 1.42, 0]),
                FadeOut(boss), FadeOut(hat), t=1.0)
        self.play(self.flap(o, 1), run_time=.6)

    def sky(self):
        self.back(SKY, LEAF, "#8CCB8F")
        for x, y, s in ((-5.6, 2.7, .8), (5.4, 1.2, 1), (.5, 3.1, .6)):
            c = VGroup(*[paper(Circle(r), WHITE).move_to([dx, dy, 0]) for r, dx, dy in ((.4, -.45, 0), (.55, 0, .12), (.4, .5, 0))]).scale(s).move_to([x, y, 0])
            c.add_updater(lambda m, dt, v=s: m.shift(R_ * .12 * v * dt))
            self.add(c)

    def meter(self, x):
        g = VGroup(paper(RoundedRectangle(corner_radius=.1, width=.24, height=4.9), CREAM, NAVY, 3).move_to([x, .55, 0]))
        for y in np.arange(-1.6, 3, .55):
            g.add(Line([x - .12, y, 0], [x + .12, y, 0], color=NAVY, stroke_width=3))
        g.add(txt("비싸요", 34, RED).move_to([x + 1.0, 2.8, 0]), txt("싸요", 34, TEAL).move_to([x + .8, -1.7, 0]))
        return g

    def s03(self):
        self.sky()
        o = self.host([-5.2, -1.1, 0], 2.4)
        b = balloon().scale(.92).move_to([1.1, -.5, 0])
        f = b[3]
        self.play(FadeIn(b, shift=U), run_time=.6)
        mt = self.meter(4.3)
        self.at(1, FadeIn(mt), b.animate.shift(1.0 * U), t=1.2)
        lab = card("불꽃 = 수요", ORANGE, 44, WHITE).move_to([-3.3, 1.9, 0])
        self.at(2, self.pop(lab), Indicate(f, 1.5, color=YELLOW), t=.9)
        kids = VGroup(*[child(c, h=1.25) for c in (TEAL, RED, "#7B6BD6")]).arrange(R_, buff=.12).move_to([-2.35, -1.95, 0])
        self.at(3, LaggedStart(*[FadeIn(k, shift=.6 * U) for k in kids], lag_ratio=.25), f.animate.scale(1.55, about_edge=D), t=.8)
        self.play(b.animate.shift(.45 * U), run_time=.6)
        lab2 = card("모래주머니 = 공급", BROWN, 44, WHITE).move_to([-3.3, .9, 0])
        s = [sandbag(.62) for _ in range(4)]
        for k, m in enumerate(s):
            m.move_to(b[2].get_center() + np.array([(-1.0, 1.0, -1.6, 1.6)[k], -.16, 0]))
        self.at(4, self.pop(lab2), self.pop(*s[:2]), t=.9)
        self.at(5, self.pop(*s[2:]), t=.6)
        self.play(VGroup(b, *s).animate(rate_func=rf.ease_in_out_sine).shift(1.35 * D), run_time=1)

    def s04(self):
        self.sky()
        o = self.host([-5.4, -1.2, 0], 2.2)
        b = balloon().scale(.85).move_to([1.2, -.75, 0])
        f = b[3]
        bags = VGroup(*[sandbag(.58).move_to(b[2].get_center() + np.array([x, -.1, 0])) for x in (-1.45, -.92, .92, 1.45)])
        g = VGroup(b, bags)
        self.add(self.meter(4.6), g)
        self.play(FadeIn(g), run_time=.4)
        self.at(0, g.animate(rate_func=there_and_back).shift(.12 * U), t=1.2)
        kids = VGroup(*[child(c, h=1.15) for c in (TEAL, RED, "#7B6BD6", LEAF)]).arrange(R_, buff=.1).move_to([-2.4, -2.0, 0])
        self.at(1, LaggedStart(*[FadeIn(k, shift=.6 * U) for k in kids], lag_ratio=.2), t=.9)
        t1 = card("수요 늘면 가격 오름", ORANGE, 42, WHITE).move_to([-3.6, 2.6, 0])
        self.at(2, f.animate.scale(1.5, about_edge=D), t=.4)
        self.play(g.animate.shift(.85 * U), self.pop(t1), run_time=1)
        fall = VGroup(bags[0], bags[3])
        self.at(3, Wiggle(fall), t=.9)
        t2 = card("공급 줄면 가격 오름", TEAL, 42, WHITE).move_to([-3.6, 1.6, 0])
        g.remove(bags)
        up = VGroup(b, bags[1], bags[2])
        self.at(4, fall.animate(rate_func=rf.ease_in_quad).shift(4.2 * D), t=.5)
        self.play(up.animate.shift(.75 * U), self.pop(t2), run_time=.9)
        box = VGroup(cut(Rectangle(width=1.5, height=1.0), BROWN), txt("재료", 40, CREAM)).move_to([-2.9, .25, 0])
        ar = arrow(True, RED, 1.1).next_to(box, R_, .25)
        self.at(5, FadeIn(box, shift=U), GrowFromCenter(ar), t=.8)
        few = VGroup(*[snack(h=.95) for _ in range(3)]).arrange(R_, buff=.15).next_to(ar, R_, .3)
        self.at(6, FadeIn(few), t=.4)
        self.play(FadeOut(few[2], shift=D), FadeOut(few[1], shift=D), run_time=.5)

    def s05(self):
        self.back("#CDEBD0", TEAL, "#5CCDC6")
        o = self.host([-5.5, -1.0, 0], 2.4)
        self.play(FadeIn(card("한 줄 퀴즈", ORANGE, 60, WHITE).move_to([0, 2.8, 0]), scale=.5), run_time=.6)
        sn = VGroup(*[snack(h=1.5) for _ in range(3)]).arrange(R_, buff=.35).move_to([.9, .95, 0])
        self.at(1, self.pop(*sn), t=.9)
        cs = (TEAL, RED, "#7B6BD6", LEAF, ORANGE, "#3C7DC4")
        kids = VGroup(*[child(c, h=1.55) for c in cs]).arrange(R_, buff=.28).move_to([1.1, -1.35, 0])
        first = VGroup(*kids[1:4])
        self.add(first)
        self.at(2, LaggedStart(*[GrowFromCenter(kids[i], rate_func=rf.ease_out_back) for i in (0, 4, 5)], lag_ratio=.3), t=1.1)
        u, d = arrow(True, RED, 1.5).move_to([4.7, 1.2, 0]), arrow(False, TEAL, 1.5).move_to([5.9, 1.2, 0])
        self.at(3, self.pop(u, d), t=.8)
        self.think(3, [5.3, 2.9, 0])
        self.at(4, FadeOut(d), u.animate.scale(1.5).move_to([5.3, 1.2, 0]), self.hop(o, .8), t=.8)

    # ---- 물가
    def s06(self):
        self.back("#E3DAF7", "#A998DE", "#C2B5EA")
        o = self.host([0, -.75, 0], 2.8)
        ttl = card("비밀 2", "#7B6BD6", 56, WHITE).move_to([0, 3.0, 0])
        self.play(FadeIn(ttl, shift=D), run_time=.6)
        items = [snack(h=1.45), note(h=1.35), bus(h=1.1), scissors(h=1.5)]
        ph = ValueTracker(0)
        self.add(ph)
        ph.add_updater(lambda m, dt: m.increment_value(.42 * dt))
        for k, m in enumerate(items):
            m.add_updater(lambda x, dt=0, k=k: x.move_to([4.3 * np.cos(ph.get_value() + PI * .95 - k * TAU / 4 * .9), .35 + 1.35 * np.sin(ph.get_value() + PI * .95 - k * TAU / 4 * .9), 0]))
            m.update()
        self.at(1, FadeIn(items[0]), t=.6)
        self.at(2, FadeIn(items[1]), FadeIn(items[2]), t=.9)
        self.at(3, FadeIn(items[3]), t=.6)
        self.at(4, self.hop(o, .3), t=.8)
        for m in items:
            m.clear_updaters()
        w = card("물가", "#7B6BD6", 120, WHITE).move_to([0, 1.75, 0])
        self.at(5, FadeOut(ttl), *[m.animate.move_to(w).scale(.1) for m in items], t=.55)
        self.remove(*items)
        self.play(GrowFromCenter(w, rate_func=rf.ease_out_back), run_time=.6)

    def s07(self):
        self.back("#5B4B8A", "#7A4B2E", "#8F5B3A")
        self.add(paper(Ellipse(12, 5), "#7766AE").move_to([1, .9, 0]))
        o = self.host([-5.3, -.9, 0], 2.7)
        cols = (ORANGE, TEAL, LEAF, YELLOW, PINK, "#6FA8DC", RED, "#C2B5EA")
        names = ("과자", "공책", "버스", "머리", "우유", "양말", "연필", "사과")
        ch = VGroup()
        for i, (c, n) in enumerate(zip(cols, names)):
            m = VGroup(face(c, .52), card(n, CREAM, 26, pad=.16).shift(.82 * D))
            ch.add(m.move_to([-1.5 + (i % 4) * 1.75 + (.35 if i > 3 else 0), 1.15 - (i // 4) * 1.95, 0]))
        order = [ch[i] for i in range(8)]
        self.play(LaggedStart(*[FadeIn(m, shift=.6 * U) for m in order], lag_ratio=.08), run_time=.65)
        sway = [0.0]

        def sing(g, dt):
            sway[0] += dt
            for i, m in enumerate(g):
                m.shift(U * .22 * np.cos(sway[0] * 4 + i * .8) * dt)
        ch.add_updater(sing)
        self.at(0, LaggedStart(*[Wiggle(m) for m in order], lag_ratio=.06), t=1.4)
        self.at(1, Indicate(ch[7], 1.3, color=None), t=1.0)
        self.at(2, Indicate(ch[0], 1.3, color=None), t=.8)
        self.play(Indicate(ch[1], 1.3, color=None), run_time=.7)
        wave = lambda k, n: VGroup(*[Circle(.9 + .75 * i, color=YELLOW, stroke_width=k).move_to(ch).set_opacity(.75 - .1 * i).set_fill(opacity=0) for i in range(n)])
        t = card("물가 = 모두의 소리", YELLOW, 50).move_to([1.2, 3.05, 0])
        self.at(3, self.pop(t), t=.9)
        r = VGroup(*[Circle(.7 + .3 * i, color=YELLOW, stroke_width=6).move_to(ch[0]) for i in range(2)])
        self.at(4, ch[0].animate(rate_func=there_and_back).scale(1.45), LaggedStart(*[Create(x) for x in r], lag_ratio=.3), t=1.3)
        self.play(FadeOut(r), run_time=.25)
        big = wave(10, 6)
        self.at(5, *[m.animate(rate_func=there_and_back).scale(1.3) for m in ch], LaggedStart(*[FadeIn(x, scale=.6) for x in big], lag_ratio=.15), t=1.6)
        self.play(FadeOut(big), run_time=.3)

    def bar(self, tr, x, color):
        def make():
            h = (tr.get_value() - 90) * .19
            r = paper(Rectangle(width=1.35, height=h), color).move_to([x, -1.75 + h / 2, 0])
            return VGroup(r, txt(f"{tr.get_value():.0f}", 72, NAVY).next_to(r, U, .15))
        return always_redraw(make)

    def s08(self):
        self.back("#D9F0F7", "#8EC9DB", "#AFDBE8")
        o = self.host([-5.4, -1.1, 0], 2.5)
        self.play(FadeIn(card("물가를 숫자로!", TEAL, 54, WHITE).move_to([0, 2.9, 0]), shift=D), run_time=.6)
        base = Line([-3.0, -1.75, 0], [2.6, -1.75, 0], color=NAVY, stroke_width=6)
        a, b = ValueTracker(90.5), ValueTracker(90.5)
        ba = self.bar(a, -1.6, "#6FA8DC")
        self.at(1, Create(base), t=.4)
        self.add(ba)
        n1 = txt("기준", 38).move_to([-1.6, -2.12, 0])
        self.play(a.animate.set_value(100), FadeIn(n1), run_time=1)
        bb = self.bar(b, 1.3, ORANGE)
        self.until(self.data["lines"][2]["at"])
        self.add(bb)
        small = txt("변화가 잘 보이게 크게 그렸어요", 26).move_to([4.75, -1.3, 0])
        self.add(small)
        self.at(2, b.animate.set_value(103), FadeIn(txt("지금", 38).move_to([1.3, -2.12, 0])), t=1.4)
        up = VGroup(arrow(True, RED, 1.3), txt("3% 오름", 60, RED)).arrange(R_, buff=.25).move_to([4.7, .9, 0])
        self.at(3, self.pop(*up), t=.9)
        rng = np.random.default_rng(3)
        g = VGroup(*[paper(RoundedRectangle(corner_radius=.04, width=.36, height=.3), (ORANGE, TEAL, LEAF, YELLOW, PINK, "#6FA8DC")[rng.integers(6)]) for _ in range(20 * 21)])
        g.arrange_in_grid(20, 21, buff=.075).scale_to_fit_height(3.8).move_to([1.4, .2, 0])
        rows = [VGroup(*g[i * 21:(i + 1) * 21]) for i in range(20)]
        ba.clear_updaters(), bb.clear_updaters()
        self.at(4, *[FadeOut(m) for m in self.mobjects if m in (ba, bb, base, n1, up)] , *[FadeOut(m) for m in self.mobjects if getattr(m, "text", "") == "지금"], FadeOut(up), FadeOut(small), t=.4)
        self.play(LaggedStart(*[FadeIn(r, shift=.2 * R_) for r in rows], lag_ratio=.12), run_time=1.5)
        c = card("400가지 넘게!", ORANGE, 84, WHITE).move_to([1.4, .3, 0])
        self.at(5, GrowFromCenter(c, rate_func=rf.ease_out_back), t=.8)

    def s09(self):
        self.back("#CDEBD0", TEAL, "#5CCDC6")
        o = self.host([-5.3, -.9, 0], 2.7)
        self.play(FadeIn(card("한 줄 퀴즈", ORANGE, 60, WHITE).move_to([0, 3.1, 0]), scale=.5), run_time=.6)
        k = lambda n, c: VGroup(cut(RoundedRectangle(corner_radius=.25, width=3.1, height=2.4), c), txt(n, 130, WHITE))
        a, b = k("100", "#6FA8DC").move_to([-.9, 0, 0]), k("105", ORANGE).move_to([3.6, 0, 0])
        self.at(1, FadeIn(a, shift=U), t=.7)
        ar = card("1년 뒤", CREAM, 38).move_to([1.35, 1.8, 0])
        self.at(2, self.pop(ar), t=.5)
        b.stretch(.02, 0)
        self.play(b.animate.stretch(50, 0), run_time=.6)
        q = card("몇 % 올랐을까?", YELLOW, 50).move_to([1.35, -1.95, 0])
        self.at(3, self.pop(q), t=.7)
        self.think(3, [6.0, 2.6, 0])
        an = card("5% 올랐어요!", RED, 70, WHITE).move_to([1.35, -1.9, 0])
        self.at(4, ReplacementTransform(q, an), self.hop(o, .8), t=.7)

    # ---- 인플레이션
    def s10(self):
        self.back("#FFD9C2", "#E9916B", "#F2AE8C")
        path = VMobject().set_points_smoothly([np.array(p) for p in ([-7.8, -1.9, 0], [-4, -1.5, 0], [-1, -.6, 0], [2, .5, 0], [5, 1.5, 0], [8, 2.7, 0])])
        road = path.copy().set_stroke(BROWN, 34).set_fill(opacity=0)
        o = self.host([-5.2, .75, 0], 2.2)
        self.add(road, path.set_stroke(CREAM, 4))
        self.play(FadeIn(card("비밀 3", RED, 56, WHITE).move_to([0, 3.0, 0]), shift=D), run_time=.6)
        ts = [VGroup(*m).arrange(U, buff=.02) for m in ([snack(h=1.0)], [note(h=.9)], [bus(h=.8)], [scissors(h=1.0)])]
        pr = [ValueTracker(-.05 - .13 * i) for i in range(4)]
        for m, t in zip(ts, pr):
            m.add_updater(lambda x, t=t: x.move_to(path.point_from_proportion(float(np.clip(t.get_value(), 0, 1))) + .72 * U))
            self.add(m)
        self.at(1, *[t.animate(rate_func=linear).increment_value(.42) for t in pr], t=2.2)
        self.at(2, *[t.animate(rate_func=linear).increment_value(.38) for t in pr], t=2.2)
        w = card("인플레이션", RED, 104, WHITE).move_to([1.2, -1.2, 0])
        self.at(3, FadeIn(w, scale=.4), *[t.animate(rate_func=linear).increment_value(.12) for t in pr], t=1.0)
        purse = VGroup(cut(RoundedRectangle(corner_radius=.35, width=1.9, height=1.35), "#7B6BD6"), paper(Circle(.13), YELLOW).shift(.32 * U), txt("용돈", 40, WHITE).shift(.18 * D)).move_to([-2.4, 1.6, 0])
        self.at(4, self.pop(purse), t=.6)
        self.play(Wiggle(purse), run_time=1)

    def s11(self):
        self.back("#FFF0C9", "#F4B860", "#F9CF8A")
        o = self.host([-5.4, -1.0, 0], 2.5)
        sp = spoon(3.3).move_to([1.2, 2.0, 0])
        self.play(FadeIn(sp, shift=D), run_time=.6)
        cols = (RED, LEAF, "#7B6BD6", ORANGE, TEAL)
        box = VGroup(cut(RoundedRectangle(corner_radius=.15, width=2.7, height=1.5), "#E8F6F5"), txt("젤리", 34).shift(1.0 * D)).move_to([-1.6, -1.05, 0])
        pile = VGroup(*[jelly(cols[i % 5], .19).move_to(box[0].get_center() + np.array([-1 + (i % 6) * .4, -.45 + (i // 6) * .36, 0])) for i in range(18)])
        b1, b2 = bowl(2.1).move_to([2.2, -1.45, 0]), bowl(2.1).move_to([5.0, -1.45, 0])
        self.at(0, Rotate(sp, .25, rate_func=there_and_back), t=1)
        self.add(box, pile, b1)
        self.at(1, FadeIn(box), FadeIn(pile), FadeIn(b1), t=.3)

        def scoop(n, tgt, start, size, T):
            js = VGroup(*pile[start:start + n])
            home = sp.get_center().copy()
            head = lambda: sp[1].get_center()
            self.play(sp.animate.shift(np.array([-1.6, -.55, 0]) - head()), run_time=T * .28)
            self.play(js.animate.arrange_in_grid(cols=3, buff=.02).scale(size).move_to(head() + .18 * U), run_time=T * .12)
            v = np.array([tgt.get_x(), .25, 0]) - head()
            self.play(VGroup(sp, js).animate.shift(v), run_time=T * .35)
            self.play(js.animate(rate_func=rf.ease_in_quad).move_to(tgt.get_center() + .42 * U), run_time=T * .25)
            tgt.add(js)
        scoop(6, b1, 12, 1, 1.75)
        self.at(2, sp.animate.scale(.52, about_point=sp.get_center()), t=1.1)
        one = card("숟가락은 그대로 1개", CREAM, 40).move_to([2.6, 2.95, 0])
        self.at(3, self.pop(one), t=.7)
        self.add(b2)
        self.at(4, FadeIn(b2), t=.15)
        scoop(2, b2, 10, 1, 1.75)
        c = card("용돈", "#7B6BD6", 50, WHITE).move_to([-1.6, 1.4, 0])
        self.at(5, self.pop(c), t=.6)
        self.play(Indicate(c, 1.2, color=None), Indicate(sp, 1.2, color=None), run_time=.8)

    def s12(self):
        self.back("#D9F0F7", "#8EC9DB", "#AFDBE8")
        o = self.host([-5.4, -1.1, 0], 2.5)
        u = VGroup(arrow(True, RED, 2.0), txt("물가", 50)).arrange(D, buff=.2).move_to([-1.9, -.1, 0])
        d = VGroup(arrow(False, "#3C7DC4", 2.0), txt("돈의 힘", 50)).arrange(D, buff=.2).move_to([1.3, -.1, 0])
        self.play(FadeIn(u), FadeIn(d), run_time=.5)
        self.at(0, u[0].animate.shift(1.1 * U), d[0].animate(rate_func=there_and_back).shift(.35 * D), t=1.3)
        row = VGroup(*[snack(h=1.0) for _ in range(4)]).arrange(R_, buff=.18).move_to([4.9, .2, 0])
        self.at(1, FadeIn(row), t=.35)
        self.play(FadeOut(row[3], shift=.5 * D), FadeOut(row[2], shift=.5 * D), run_time=.8)
        q = card("왜 생길까?", YELLOW, 60).move_to([.8, 2.75, 0])
        self.at(2, FadeOut(u), FadeOut(d), FadeOut(row[0]), FadeOut(row[1]), FadeIn(q, shift=D), t=.7)
        gs = [gear(ORANGE, "사려는 힘", 1.12), gear(TEAL, "만드는 비용", 1.12), gear("#7B6BD6", "돈의 양", 1.12)]
        for k, (g, p) in enumerate(zip(gs, ([-1.9, .25, 0], [.62, -.55, 0], [3.14, .25, 0]))):
            g.move_to(p)
            g[0].add_updater(lambda m, dt, s=(1, -1, 1)[k]: m.rotate(s * .7 * dt, about_point=m[1].get_center()))
        for k in range(3):
            self.at(3 + k, FadeIn(gs[k], scale=.3), t=.5)
            self.play(gs[k][1].animate(rate_func=there_and_back).scale(1.12), gs[k][2].animate(rate_func=there_and_back).scale(1.12), run_time=.5)

    def s13(self):
        self.back("#26475F", "#1B3549", "#1F3C52")
        o = self.host([-5.4, -1.1, 0], 2.5)
        self.play(FadeIn(card("마지막 퀴즈", ORANGE, 60, WHITE).move_to([0, 2.9, 0]), scale=.5), run_time=.6)
        its = VGroup(note(h=1.4), snack(h=1.8), bus(h=1.1), scissors(h=1.5)).arrange(R_, buff=.75).move_to([1.4, -.9, 0])
        cone = paper(Polygon([-.35, 2.35, 0], [.05, 2.35, 0], [1.3, -2.0, 0], [-1.6, -2.0, 0]), YELLOW).set_fill(opacity=.28)
        cone.shift((its[1].get_x() - cone.get_bottom()[0]) * R_ + .15 * R_)
        self.add(its)
        self.at(1, FadeIn(cone), its[1].animate.scale(1.25), *[its[i].animate.set_opacity(.35) for i in (0, 2, 3)], t=.7)
        p = tag("+300원", RED, 38).next_to(its[1], U, .15)
        self.play(FadeIn(p, shift=U), run_time=.4)
        q = card("인플레이션일까?", YELLOW, 50).move_to([4.5, 1.6, 0])
        self.at(2, self.pop(q), t=.7)
        self.think(2, [6.0, 2.8, 0])
        no = VGroup(RoundedRectangle(corner_radius=.2, width=4.1, height=1.5).set_stroke(RED, 14).set_fill(CREAM, 1), txt("아니에요!", 80, RED)).rotate(.14).move_to([4.1, 1.6, 0])
        no.scale(2.4)
        self.at(3, FadeOut(q), no.animate(rate_func=rf.ease_in_quad).scale(1 / 2.4), t=.35)
        self.play(self.hop(o, .4), run_time=.4)
        rest = VGroup(its[0], its[2], its[3])
        ps = VGroup(*[arrow(True, RED, .75).next_to(m, U, .15) for m in rest])
        self.at(4, FadeOut(cone), FadeOut(no), rest.animate.set_opacity(1), LaggedStart(*[FadeIn(x, shift=.4 * U) for x in ps], lag_ratio=.2), t=1.0)

    # ---- 마무리
    def s14(self):
        self.back(SKY, LEAF, "#8CCB8F")
        o = self.host([0, -1.0, 0], 2.7)
        self.play(FadeIn(card("오늘의 세 가지 비밀", ORANGE, 56, WHITE).move_to([0, 3.0, 0]), shift=D), run_time=.6)
        cho = VGroup(*[face(c, .42) for c in (ORANGE, TEAL, YELLOW)]).arrange(R_, buff=.1)
        pics = [balloon().scale(.62), cho, spoon(2.2)]
        for i, (m, n, x) in enumerate(zip(pics, ("수요와 공급", "물가", "인플레이션"), (-4.6, 4.6, 4.6))):
            pass
        spots = ([-4.7, .75, 0], [4.7, 1.45, 0], [4.7, -.75, 0])
        for i, n in enumerate(("수요와 공급", "물가", "인플레이션")):
            m = pics[i].move_to([10 if i else -10, spots[i][1], 0])
            lab = card(n, (ORANGE, "#7B6BD6", RED)[i], 38, WHITE)
            self.add(m)
            self.at(i + 1, m.animate(rate_func=rf.ease_out_back).move_to(spots[i]), t=.7)
            lab.next_to(m, D, .12)
            self.play(FadeIn(lab, scale=.5), run_time=.35)
        self.at(4, self.hop(o, .6), t=.8)
        rng = np.random.default_rng(5)
        cf = VGroup(*[paper(Rectangle(width=.2, height=.12), (RED, YELLOW, TEAL, ORANGE, "#7B6BD6")[i % 5]).rotate(rng.uniform(0, 3)).move_to([rng.uniform(-7, 7), rng.uniform(4.2, 8), 0]) for i in range(70)])
        cf.add_updater(lambda g, dt: [m.shift((2.2 + (i % 7) * .22) * dt * D).rotate(2.5 * dt) for i, m in enumerate(g)])
        self.add(cf)
        self.at(5, self.flap(o, 3), t=2.2)
