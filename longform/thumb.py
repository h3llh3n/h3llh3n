"""썸네일 (1280x720). 이야기의 THUMB 값으로 그린다."""
from pathlib import Path

import skia

from . import people, render as R, sets
from .ink import INK, W, H, Pen, fill, paper, stroke


def make(story, out):
    """THUMB: bg, cast[(인물, {person 인자})], lines[(글, 색)], tag, fx[(효과, 인자)]"""
    th = story.THUMB
    s = skia.Surface(1280, 720)
    c = s.getCanvas()
    c.scale(1280 / W, 720 / H)
    c.save()
    c.translate(*th.get("shift", (0, 0)))
    sets.SETS[th["bg"]](Pen(c, 5))
    for name, k in th.get("fx", ()):
        sets.FX[name](c, 1.0, 9, **k)
    c.restore()
    for who, k in th["cast"]:
        k = dict(k)
        prop = k.pop("prop", None)
        people.person(c, who, k.pop("x"), k.pop("y"), k.pop("s"), t=.5, prop=getattr(people, prop) if prop else None, **k)
    size = th.get("size", 178)
    f = R.font(min(R.fitted(t, size, th.get("wide", 1060)) for t, _ in th["lines"]))
    for i, (t, col) in enumerate(th["lines"]):
        y = 330 + i * 230
        c.drawString(t, 70, y, f, stroke(INK, 34))
        c.drawString(t, 70, y, f, fill(col))
    g = R.font(R.fitted(th["tag"], 66, 900))
    w = g.measureText(th["tag"])
    Pen(c, 9).shape([(70, 690), (144 + w, 682), (138 + w, 806), (76, 812)], "#f3e8cb", 6, dx=9, dy=8)
    c.drawString(th["tag"], 106, 768, g, fill(INK))
    c.drawImage(paper(), 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kMultiply))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    s.makeImageSnapshot().save(str(out), skia.kJPEG, 92)
