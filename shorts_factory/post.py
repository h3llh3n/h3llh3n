"""python -m shorts_factory.post <대본 id>  쇼츠 내용을 유튜브 게시물용 영어 그림(옆으로 넘기는 정사각형)과 글로 만든다.

첫 장은 인용문과 저자, 책 소개이고 다음 장부터 내용을 그림으로 푼다. 책 소개는 content/works.json.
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
COVER = skia.Rect.MakeXYWH(170, 560, 740, 430)
WORKS = Path(__file__).parent / "content" / "works.json"
STATE = Path(__file__).parent / "state" / "published.json"
WHITE, GOLD, INK = "#ffffff", render.GOLD, "#0a0714"


def text(c, s, y0, y1, sizes, col=WHITE, width=940, x0=SIDE / 2):
    """*강조* 는 금색. y0 과 y1 사이 한가운데에 놓는다."""
    marks = iter(re.sub(r"\*([^*]+)\*", lambda m: " ".join(w + "\0" for w in m[1].split()), s).split())
    plain = s.replace("*", "")
    for size in sizes:
        f = render.font("GowunBatang-Bold.ttf", size)
        try:
            lines = render.wrap(plain, f, width)
        except ValueError:                  # 한 낱말이 폭보다 길면 글자를 줄인다
            continue
        lh = size * 1.3
        if lh * len(lines) <= y1 - y0:
            break
    else:
        raise ValueError(f"글이 너무 깁니다: {plain}")
    y = (y0 + y1) / 2 - lh * (len(lines) - 1) / 2 + size * .34
    for words in lines:
        x = x0 - f.measureText(" ".join(words)) / 2
        for w in words:
            hot = "\0" in next(marks)
            c.drawString(w, x + 1, y + 4, f, fill(INK, .7, blur=8))
            c.drawString(w, x, y, f, fill(GOLD if hot else col))
            x += f.measureText(w + " ")
        y += lh


def small(c, s, x, y, size=30, col=WHITE, a=.85, align=.5):
    f = render.font("GowunDodum.ttf", size)
    c.drawString(s, x - f.measureText(s) * align, y, f, fill(col, a))


def picture(c, shot, at, top, box=CARD):
    """흐린 바탕과 가운데 그림 카드."""
    def scene():
        render.painter(shot)(c, shot.dur * at + .6, shot.dur + .6)
    c.save()
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(46, 46, skia.TileMode.kClamp)))
    c.translate(-90, -min(top, 720) * 1.17 - 60)
    c.scale(1.17, 1.17)
    scene()
    c.restore()
    c.restore()
    c.drawRect(skia.Rect(0, 0, SIDE, SIDE), fill(INK, .5))
    c.drawRoundRect(box.makeOffset(0, 10), 34, 34, fill(INK, .5, blur=24))
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(box, 34, 34), skia.ClipOp.kIntersect, True)
    k = box.width() / W
    c.translate(box.left(), box.top() - top * k)
    c.scale(k, k)
    scene()
    c.restore()
    c.drawRoundRect(box, 34, 34, stroke(WHITE, 3, .55))


def work(source):
    """'Marcus Aurelius, Meditations 10.16' -> (책 이름, 소개)"""
    for name, w in json.loads(WORKS.read_text("utf-8")).items():
        if name in source:
            return name, w
    raise ValueError(f"content/works.json 에 책 소개가 없습니다: {source}")


def book(c, x, y, w, h, name, author, color):
    """비스듬히 선 책 한 권. 표지에 책 이름과 저자."""
    c.save()
    c.translate(x + w / 2, y + h / 2)
    c.rotate(-5)
    c.translate(-w / 2, -h / 2)
    c.drawRoundRect(skia.Rect(8, 14, w + 22, h + 20), 10, 10, fill(INK, .55, blur=16))
    c.drawRoundRect(skia.Rect(6, 6, w + 12, h + 8), 6, 6, fill("#efe3c8"))            # 책장
    for k in range(4):
        c.drawLine(w + 2 + k * 3, 10, w + 2 + k * 3, h + 6, stroke("#c9b88f", 1, .8))
    c.drawRoundRect(skia.Rect(0, 0, w, h), 8, 8, fill(color))
    c.drawRect(skia.Rect(0, 0, 22, h), fill(INK, .28))
    c.drawRect(skia.Rect(38, 18, w - 18, h - 18), stroke("#e8c877", 3, .9))
    text(c, name, 34, h - 96, (46, 40, 36, 32, 28, 24), "#f3dba0", w - 80, (w + 20) / 2)
    text(c, author, h - 92, h - 26, (24, 22, 20, 18), "#f3dba0", w - 76, (w + 20) / 2)
    c.restore()


def slides(script, shots, spec):
    """그림마다 그리는 함수. 인용문이 있으면 첫 장은 인용문과 책 소개, 둘째 장이 제목이다."""
    order = sorted(range(len(shots)), key=lambda i: (shots[i].role != "quote", i))
    n, number, out = len(shots), 0, []
    for page, i in enumerate(order, 1):
        s, own = shots[i], spec.get(str(i + 1), {})         # posts.json 의 번호는 쇼츠의 문장 순서
        number += s.role == "item"

        def draw(c, page=page, s=s, number=number, own=own):
            if s.role == "quote":
                name, w = work(s.source)
                picture(c, s, own.get("at", .8), own.get("top", 1130), COVER)
                text(c, f"“{s.text}”", 44, 366, (80, 74, 68, 62, 56, 50, 45), "#ffe7b8", 960)
                f = render.font("GowunBatang-Bold.ttf", 54)
                c.drawString(w["author"], SIDE / 2 - f.measureText(w["author"]) / 2, 444, f, fill(GOLD))
                small(c, w["who"], SIDE / 2, 492, 36, a=1)
                small(c, f"{name}: {w['about']}", SIDE / 2, 536, 32)
                book(c, 92, 640, 262, 350, name, w["author"], w["color"])
                small(c, s.source.replace(w["author"] + ", ", ""), 60, 1046, 28, align=0)
            else:
                picture(c, s, own.get("at", .8), own.get("top", TOP))
                small(c, "Life is learning", 60, 1046, 28, align=0)
                if s.role == "hook":
                    text(c, script.title, 30, 164, (62, 56, 50, 46), GOLD)
                    text(c, s.text, 172, 334, (58, 52, 48, 44, 40, 36))
                else:
                    if s.role == "item":
                        c.drawCircle(SIDE / 2, 74, 40, fill(GOLD))
                        f = render.font("GowunBatang-Bold.ttf", 50)
                        c.drawString(str(number), SIDE / 2 - f.measureText(str(number)) / 2, 91, f, fill(INK))
                    line = own.get("text") or re.sub(r"^(First|Second|Third|Fourth|Fifth|Sixth|Seventh|Last|Finally),\s*", "", s.text)
                    line = line[0].upper() + line[1:]
                    text(c, line, 126 if s.role == "item" else 44, 326, (72, 66, 60, 54, 48, 42))
            if page == 1:
                small(c, "Swipe  →", SIDE / 2, 1046, 36, GOLD, 1)
            small(c, f"{page} / {n}", SIDE - 60, 1046, 28, align=1)
        out.append(draw)
    return out


def words(script, sid, source):
    """게시물에 함께 붙일 글."""
    plain = lambda s: s.replace("*", "")
    vid = json.loads(STATE.read_text("utf-8")).get(sid, {}).get("video_id") if STATE.exists() else None
    tags = " ".join("#" + re.sub(r"[^A-Za-z0-9]", "", t.title()) for t in script.tags[:3])
    quote = next((f"“{b.text}”\n— {source}" for b in script.beats if b.role == "quote"), "")
    return "\n\n".join(x for x in (quote, script.title, f"👉 {script.question}",
                                   f"Watch the Short: https://youtube.com/shorts/{vid}" if vid else "Watch the Short on our channel, Life is learning.", tags) if x) + "\n"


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
    (out / "text.txt").write_text(words(script, sid, source), "utf-8")
    return out


if __name__ == "__main__":
    print(make(sys.argv[1]))
