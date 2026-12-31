"""python -m shorts_factory.post <대본 id>  쇼츠 내용을 유튜브 게시물용 영어 그림(옆으로 넘기는 정사각형)과 글로 만든다.

out/post/<id>/1.jpg ... 와 text.txt 가 나온다. 게시물 하나에 그림은 10장까지 넣을 수 있다.
"""
import json
import re
import sys
from pathlib import Path

import skia

from . import english, render, schema
from .scenes import W, fill, stroke

SIDE, SCALE = 1080, 2                       # 2160 x 2160 으로 저장한다
CARD = skia.Rect.MakeXYWH(170, 344, 740, 640)
TOP = 806                                   # 세로 그림에서 잘라 쓸 부분의 위쪽 끝
STATE = Path(__file__).parent / "state" / "published.json"
WHITE, GOLD, INK = "#ffffff", render.GOLD, "#0a0714"


def text(c, s, y0, y1, sizes, col=WHITE, width=940):
    """*강조* 는 금색. y0 과 y1 사이 한가운데에 놓는다."""
    marks = iter(re.sub(r"\*([^*]+)\*", lambda m: " ".join(w + "\0" for w in m[1].split()), s).split())
    plain = s.replace("*", "")
    for size in sizes:
        f = render.font("GowunBatang-Bold.ttf", size)
        lines = render.wrap(plain, f, width)
        lh = size * 1.3
        if lh * len(lines) <= y1 - y0:
            break
    else:
        raise ValueError(f"글이 너무 깁니다: {plain}")
    y = (y0 + y1) / 2 - lh * (len(lines) - 1) / 2 + size * .34
    for words in lines:
        x = SIDE / 2 - f.measureText(" ".join(words)) / 2
        for w in words:
            hot = "\0" in next(marks)
            c.drawString(w, x + 1, y + 4, f, fill(INK, .7, blur=8))
            c.drawString(w, x, y, f, fill(GOLD if hot else col))
            x += f.measureText(w + " ")
        y += lh


def small(c, s, x, y, size=30, col=WHITE, a=.85, align=.5):
    f = render.font("GowunDodum.ttf", size)
    c.drawString(s, x - f.measureText(s) * align, y, f, fill(col, a))


def picture(c, shot, at, top):
    """흐린 바탕과 가운데 그림 카드."""
    def scene():
        render.painter(shot)(c, shot.dur * at + .6, shot.dur + .6)
    c.save()
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(46, 46, skia.TileMode.kClamp)))
    c.translate(-90, -top * 1.17 - 60)
    c.scale(1.17, 1.17)
    scene()
    c.restore()
    c.restore()
    c.drawRect(skia.Rect(0, 0, SIDE, SIDE), fill(INK, .5))
    c.drawRoundRect(CARD.makeOffset(0, 10), 34, 34, fill(INK, .5, blur=24))
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(CARD, 34, 34), skia.ClipOp.kIntersect, True)
    k = CARD.width() / W
    c.translate(CARD.left(), CARD.top() - top * k)
    c.scale(k, k)
    scene()
    c.restore()
    c.drawRoundRect(CARD, 34, 34, stroke(WHITE, 3, .55))


def slides(script, shots, spec):
    """그림마다 그리는 함수. 첫 장은 제목, 마지막 장은 맺음말과 질문."""
    n, number = len(shots), 0
    out = []
    for i, s in enumerate(shots):
        number += s.role == "item"
        own = spec.get(str(i + 1), {})

        def draw(c, i=i, s=s, number=number, own=own):
            picture(c, s, own.get("at", .8), own.get("top", TOP))
            if i == 0:
                text(c, script.title, 44, 324, (92, 84, 76, 68), GOLD)
                small(c, "Swipe  →", SIDE / 2, 1046, 36, GOLD, 1)
            elif s.role == "quote":
                text(c, f"“{s.text}”", 40, 270, (64, 58, 52, 46), "#ffe7b8")
                small(c, s.source, SIDE / 2, 318, 32)
            else:
                if s.role == "item":
                    c.drawCircle(SIDE / 2, 74, 40, fill(GOLD))
                    f = render.font("GowunBatang-Bold.ttf", 50)
                    c.drawString(str(number), SIDE / 2 - f.measureText(str(number)) / 2, 91, f, fill(INK))
                line = own.get("text") or re.sub(r"^(First|Second|Third|Fourth|Fifth|Sixth|Seventh|Last|Finally),\s*", "", s.text)
                line = re.sub(r"[a-z]", lambda m: m[0].upper(), line, count=1) if line[0] != "*" and line[0].islower() else line
                text(c, line, 126 if s.role == "item" else 44, 326, (72, 66, 60, 54, 48))
            small(c, "Life is learning", 60, 1046, 28, align=0)
            small(c, f"{i + 1} / {n}", SIDE - 60, 1046, 28, align=1)
        out.append(draw)
    return out


def words(script, sid):
    """게시물에 함께 붙일 글."""
    plain = lambda s: s.replace("*", "")
    vid = json.loads(STATE.read_text("utf-8")).get(sid, {}).get("video_id") if STATE.exists() else None
    tags = " ".join("#" + re.sub(r"[^A-Za-z0-9]", "", t.title()) for t in script.tags[:3])
    return "\n\n".join(x for x in (script.title, plain(script.beats[0].text), f"👉 {script.question}",
                                   f"Watch the Short: https://youtube.com/shorts/{vid}" if vid else "", tags) if x) + "\n"


def make(sid, out=None):
    quotes = schema.load_quotes()
    script, _, source = english.film(schema.load_scripts(quotes)[sid], quotes)
    shots = render.timeline(script, quotes, schema.load_config() | {"voice": ""}, None, source)[0]
    if not 2 <= len(shots) <= 10:
        raise ValueError(f"{sid}: 게시물 그림은 2~10장이어야 합니다")
    f = Path(__file__).parent / "content" / "posts.json"      # 장면마다 시각(at), 자르는 위치(top), 문장(text)을 바꿀 때만
    spec = json.loads(f.read_text("utf-8")).get(sid, {}) if f.exists() else {}
    out = Path(out or f"out/post/{sid}")
    out.mkdir(parents=True, exist_ok=True)
    for i, draw in enumerate(slides(script, shots, spec), 1):
        surf = skia.Surface(SIDE * SCALE, SIDE * SCALE)
        c = surf.getCanvas()
        c.scale(SCALE, SCALE)
        draw(c)
        surf.makeImageSnapshot().save(str(out / f"{i}.jpg"), skia.kJPEG, 92)
    (out / "text.txt").write_text(words(script, sid), "utf-8")
    return out


if __name__ == "__main__":
    print(make(sys.argv[1]))
