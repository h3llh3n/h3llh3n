"""썸네일 1280x720"""
from manim import Scene, tempconfig

from .common import BUILD
from .props import *


class Thumb(Scene):
    def construct(self):
        self.camera.background_color = TEAL
        for i in range(12):
            self.add(paper(Polygon([3.4, -.4, 0], *[[3.4 + 14 * np.cos(a), -.4 + 14 * np.sin(a), 0] for a in (TAU * i / 12, TAU * (i + .5) / 12)]), "#2CC3BD"))
        for s, y, c in (("과자 값은", 2.65, WHITE), ("왜 자꾸", .75, WHITE), ("오를까?", -1.75, YELLOW)):
            t = txt(s, 122 if c == WHITE else 165, c)
            b = t.copy().set_stroke(NAVY, 36).set_fill(NAVY)
            g = VGroup(b, t).move_to([0, y, 0])
            self.add(g.shift((-6.6 - g.get_left()[0]) * RIGHT))
        o = owl(4.7).move_to([4.5, -1.2, 0])
        self.add(o, snack(h=2.3).rotate(.14).move_to([1.75, -.1, 0]), arrow(True, RED, 1.9).move_to([1.7, 2.45, 0]), tag("1,300원", YELLOW, 58).rotate(.08).move_to([4.4, -3.1, 0]))


def run():
    with tempconfig({"pixel_width": 1280, "pixel_height": 720, "media_dir": str(BUILD / "media"), "verbosity": "ERROR", "progress_bar": "none", "save_last_frame": True}):
        s = Thumb()
        s.render()
        s.renderer.camera.get_image().convert("RGB").save(BUILD / "thumbnail.jpg", quality=92)
    return "thumbnail.jpg"
