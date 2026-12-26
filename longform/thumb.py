"""python -m longform.thumb  나폴레옹 편 썸네일 (1280x720)"""
import skia

from . import render as R, sets
from .ink import INK, W, H, Pen, fill, paper, stroke
from .people import person

s = skia.Surface(1280, 720)
c = s.getCanvas()
c.scale(1280 / W, 720 / H)
c.save()
c.translate(-60, -40)
sets.moscow_fire(Pen(c, 5))
sets.fire(c, 1.0, 9, at=((900, 770), (1260, 775), (1700, 770)), k=1.5)
c.restore()
person(c, "napoleon", 1430, 1330, 2.75, face=-1, t=.5, arms="coat", mood="worry")
f = R.font(178)
for i, (t, col) in enumerate((("이겼는데,", "#fff6df"), ("왜 무너졌나", "#ffcf4a"))):
    y = 330 + i * 230
    c.drawString(t, 70, y, f, stroke(INK, 34))
    c.drawString(t, 70, y, f, fill(col))
g = R.font(66)
p = Pen(c, 9)
p.shape([(70, 690), (880, 682), (874, 806), (76, 812)], "#f3e8cb", 6, dx=9, dy=8)
c.drawString("나폴레옹 · 모스크바 1812", 106, 768, g, fill(INK))
c.drawImage(paper(), 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kMultiply))
s.makeImageSnapshot().save("out/napoleon_thumb.jpg", skia.kJPEG, 92)
