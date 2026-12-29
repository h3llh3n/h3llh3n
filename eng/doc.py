"""다큐멘터리 화면 (1920x1080). 기록 사진은 고화질로 천천히 움직이고, 원리는 480x270 도트 그림을 4배로 키워 보여 준다.

장면 함수는 D 를 받는다. 도트 그림은 G 와 똑같이 그리되 위 20줄, 아래 40줄은 검은 띠에 가려진다(보이는 곳 y 20~229).
글자는 아래 도구로 고화질로 얹는다. 좌표는 1920x1080, 보이는 곳은 y 80~920.
"""
import json
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .px import A, FPS, G, H, INK, SCALE, W, WHITE, ease, rgb

PW, PH, TOP, BOT = W * SCALE, H * SCALE, 80, 920
PHOTOS = A.parent / "photos"
FONT = {"sub": "Pretendard-SemiBold.otf", "body": "Pretendard-Medium.otf", "serif": "NanumMyeongjoBold.ttf"}


@lru_cache(None)
def face(kind, size):
    return ImageFont.truetype(str(A / FONT[kind]), size)


@lru_cache(400)
def label(s, kind, size, c, shadow):
    """글자 한 줄을 투명 그림으로. (그림, 왼쪽 여백)"""
    f, p = face(kind, size), 14
    x0, _, x1, _ = f.getbbox(s)
    im = Image.new("RGBA", (x1 - x0 + 2 * p, int(size * 1.35) + 2 * p))
    if shadow:
        ImageDraw.Draw(im).text((p - x0, p + 2), s, (0, 0, 0, 230), f)
        im = im.filter(ImageFilter.GaussianBlur(5))
    ImageDraw.Draw(im).text((p - x0, p), s, rgb(c) + (255,), f)
    return im


@lru_cache(8)
def photo(name):
    """가운데를 16:9 이상으로 쓰도록 준비한 사진"""
    return Image.open(PHOTOS / f"{name}.jpg").convert("RGB")


@lru_cache(1)
def vignette():
    y, x = np.mgrid[-1:1:PH * 1j, -1:1:PW * 1j]
    a = np.clip((x * x * .8 + y * y * .9) - .45, 0, 1) * 190
    im = Image.new("RGBA", (PW, PH)); im.putalpha(Image.fromarray(a.astype(np.uint8)))
    return im


def credits():
    p = PHOTOS / "credits.json"
    return json.loads(p.read_text("utf-8")) if p.exists() else {}


def used(sid):
    """그 편에 쓴 사진의 출처. 장면 파일에 이름이 나오는 것만"""
    src = (A.parent / "stories" / f"{sid}_art.py").read_text("utf-8")
    return [c for k, c in credits().items() if f'"{k}"' in src]


def fade(a, d=.5):
    return ease(a / d)


class D(G):
    def __init__(self):
        super().__init__()
        self.pic, self.over, self.fade, self.dim = None, [], 0, 0

    def photo(self, name, q, a=(.5, .5, 1.0), b=(.5, .5, 1.12), dim=0):
        """사진을 a 에서 b 로 움직인다. (가운데 x, 가운데 y, 확대). 출처가 자동으로 붙는다."""
        q = max(0, min(1, q))
        self.pic, self.dim = (name, [u + (v - u) * q for u, v in zip(a, b)]), dim
        self.src(credits()[name]["short"])

    def hd(self, s, x, y, size=44, c=WHITE, kind="body", at="l", a=1.0, shadow=True):
        if s and a > 0:
            self.over.append(("text", s, x, y, size, c, kind, at, min(1, a), shadow))

    def bar(self, x, y, w, h, c, a=1.0):
        if a > 0 and w >= 1:
            self.over.append(("bar", x, y, w, h, c, min(1, a)))

    def src(self, s, a=.8):
        self.hd(s, PW - 44, BOT - 50, 24, "#d5dbe6", "body", "r", a)

    def place(self, when, where, s, x=110, y=690):
        """날짜와 장소. s: 나타난 뒤 지난 초"""
        q = fade(s, .6)
        self.bar(x - 28, y + 6, 6, 132 * q, "#ffb703")
        self.hd(when, x, y, 62, WHITE, "serif", a=q)
        self.hd(where, x, y + 86, 36, "#ffd98a", "body", a=fade(s - .35, .6))

    def name(self, who, what, s, x=110, y=740):
        self.bar(x - 28, y + 4, 6, 100 * fade(s, .5), "#2ec4b6")
        self.hd(who, x, y, 48, WHITE, "serif", a=fade(s, .5)); self.hd(what, x, y + 66, 30, "#cfe9e5", "body", a=fade(s - .25, .5))

    def quote(self, rows, who, s, y=330, size=64):
        self.hd("“", PW / 2, y - 150, 150, "#ffb703", "serif", "c", fade(s, .5))
        for i, r in enumerate(rows):
            self.hd(r, PW / 2, y + i * size * 1.6, size, "#f1e9d2", "serif", "c", fade(s - .2 - i * .35, .7))
        self.hd(who, PW / 2, y + len(rows) * size * 1.6 + 40, 32, "#aeb8c9", "body", "c", fade(s - .9, .6))

    def compose(self, t, TOP=TOP, BOT=BOT):
        if self.pic:
            name, (cx, cy, z) = self.pic
            im = photo(name)
            w = min(im.width, im.height * PW / (BOT - TOP)) / z; h = w * (BOT - TOP) / PW
            x, y = max(0, min(im.width - w, cx * im.width - w / 2)), max(0, min(im.height - h, cy * im.height - h / 2))
            out = Image.new("RGB", (PW, PH))
            out.paste(im.resize((PW, BOT - TOP), Image.Resampling.BILINEAR, box=(x, y, x + w, y + h)), (0, TOP))
            if self.dim: out = Image.blend(out, Image.new("RGB", out.size), self.dim)
        else:
            out = Image.fromarray(self.out(t))
            if out.size != (PW, PH): out = out.resize((PW, PH), Image.Resampling.NEAREST)
        out.paste(vignette(), (0, 0), vignette())
        d = ImageDraw.Draw(out)
        [d.rectangle(b, (0, 0, 0)) for b in ((0, 0, PW, TOP - 1), (0, BOT, PW, PH)) if b[3] > b[1]]
        for o in self.over:
            if o[0] == "pic":
                _, im, x, y, a = o
                if a > 0: out.paste(im, (int(x), int(y)), Image.new("L", im.size, int(255 * a)))
            elif o[0] == "bar":
                _, x, y, w, h, c, a = o
                if h >= 1: out.paste(Image.new("RGB", (int(w), int(h)), rgb(c)), (int(x), int(y)), Image.new("L", (int(w), int(h)), int(255 * a)))
            else:
                _, s, x, y, size, c, kind, at, a, sh = o
                m = label(s, kind, size, c, sh)
                x = x - (m.width / 2 if at == "c" else m.width - 14 if at == "r" else 14)
                out.paste(m, (int(x), int(y - 14)), m.getchannel("A").point(lambda v: int(v * a)) if a < 1 else m)
        if self.fade > 0:
            out = Image.blend(out, Image.new("RGB", out.size), min(1, self.fade))
        return out


@lru_cache(200)
def rows(s, limit=1500):
    f = face("sub", 46)
    if f.getlength(s) <= limit:
        return [s]
    ws = s.split(" ")
    k = min(range(1, len(ws)), key=lambda k: abs(f.getlength(" ".join(ws[:k])) - f.getlength(" ".join(ws[k:]))))
    return [" ".join(ws[:k]), " ".join(ws[k:])]


def frame(art, story, sc, L, t, first, last):
    g = getattr(art, "CANVAS", D)()
    art.SCENES[sc["name"]](g, t, L)
    s = L.s(L.i)
    if not hasattr(story, "KO") and sc["name"] != "title" and 0 <= s <= L.dur[L.i] + .22:
        x = sc["lines"][L.i]
        for a, b in getattr(story, "SHOW", {}).items(): x = x.replace(a, b)      # 읽는 말과 보이는 말이 다를 때
        r = rows(x)
        for i, x in enumerate(r):
            g.hd(x, PW / 2, (972 if len(r) == 1 else 940) + i * 60, 46, WHITE, "sub", "c", 1, False)
    e = sc["len"] - t
    g.fade = max(g.fade, 1 - t / (.9 if first else .35), 1 - e / (1.4 if last else .35))
    return g.compose(t)
