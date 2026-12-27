"""썸네일 1280x720. 글은 초안의 thumb, 소품은 영상 장면 파일의 thumb_props."""
from manim import Scene, tempconfig

from .common import BUILD, load
from .props import *
from .render import video_class

RAYS = {"경제": (TEAL, "#2CC3BD"), "과학": ("#3C7DC4", "#5592D6"), "철학": ("#7B6BD6", "#9082E2"), "국어": ("#E0574A", "#EC7266"), "수학": ("#2F9E63", "#47B57A"),
        "AI": ("#3B4BA8", "#5262C0"), "메카트로닉스공학": ("#C96A12", "#DD8230")}


class Thumb(Scene):
    lines, props, subject = [], [], None

    def construct(self):
        base, ray = RAYS.get(self.subject, RAYS["경제"])
        self.camera.background_color = base
        for i in range(12):
            self.add(paper(Polygon([3.4, -.4, 0], *[[3.4 + 14 * np.cos(a), -.4 + 14 * np.sin(a), 0] for a in (TAU * i / 12, TAU * (i + .5) / 12)]), ray))
        for s, y, c in zip(self.lines, (2.65, .75, -1.75), (WHITE, WHITE, YELLOW)):
            t = txt(s, 122 if c == WHITE else 165, c)
            if t.width > 7.6:
                t.scale_to_fit_width(7.6)
            b = t.copy().set_stroke(NAVY, 36).set_fill(NAVY)
            g = VGroup(b, t).move_to([0, y, 0])
            self.add(g.shift((-6.6 - g.get_left()[0]) * RIGHT))
        self.add(owl(4.7).move_to([4.5, -1.2, 0]), *self.props)


def run():
    from . import schedule
    from .common import VIDEO
    slot = next((s for s, v in schedule.plan().items() if v == VIDEO), None)
    with tempconfig({"pixel_width": 1280, "pixel_height": 720, "media_dir": str(BUILD / "media"), "verbosity": "ERROR", "progress_bar": "none", "save_last_frame": True}):
        Thumb.lines, Thumb.props = load("script.json")["thumb"], video_class().thumb_props(None)
        Thumb.subject = schedule.subject(schedule.when(slot).date()) if slot else None
        s = Thumb()
        s.render()
        s.renderer.camera.get_image().convert("RGB").save(BUILD / "thumbnail.jpg", quality=92)
    return "thumbnail.jpg"
