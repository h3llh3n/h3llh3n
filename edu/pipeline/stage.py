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

    def bar(self, tr, x, color):
        def make():
            h = (tr.get_value() - 90) * .19
            r = paper(Rectangle(width=1.35, height=h), color).move_to([x, -1.75 + h / 2, 0])
            return VGroup(r, txt(f"{tr.get_value():.0f}", 72, NAVY).next_to(r, U, .15))
        return always_redraw(make)
