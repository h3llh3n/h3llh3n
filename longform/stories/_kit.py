"""이야기 대본을 짧게 쓰기 위한 도구."""
ZOOM, SLOW = (960, 560, 1.0, 960, 590, 1.14), (960, 560, 1.0, 960, 570, 1.07)
LEFT, RIGHT = (960, 560, 1.0, 860, 590, 1.16), (960, 560, 1.0, 1060, 590, 1.16)
CLOSE = (960, 600, 1.2, 960, 610, 1.34)
WHOLE = (960, 540, 1.0, 960, 540, 1.08)          # 지도
BLUE, RED, GOLD, DARK, GREEN = "#34507e", "#b8453a", "#d9a24a", "#3a3230", "#4f7058"
NOTE = "국경선은 오늘날 기준"


def P(who, x, y=940, s=1.38, **k):
    return dict(who=who, x=x, y=y, s=s, **k)


def row(who, n, x, dx, y, s, **k):
    """같은 옷차림의 사람들을 한 줄로. move 만큼 함께 움직인다."""
    dst = k.pop("move", 0)
    out = []
    for i in range(n):
        a = dict(who=who, x=x + i * dx, y=y + (i * 37) % 13, s=s, crowd=True, seed=i, **k)
        if dst:
            a["to"] = a["x"] + dst
        out.append(a)
    return out


def chapter(no, title, sub, mood="warm"):
    return dict(bg="card", no=no, title=title, sub=sub, min=3.4, chapter=f"{no}. {title}", mood=mood)


def title(name, sub, bgcol="#5a3230", size=112):
    return dict(bg="card", no="그림으로 읽는 역사", title=name, sub=sub, min=4.6, bgcol=bgcol, size=size, mood="hope")


def S(bg, *say, cast=(), cam=SLOW, **k):
    return dict(bg=bg, say=list(say), cast=list(cast), cam=cam, **k)


def big(text, sub, at=0, **k):
    return [dict(text=text, sub=sub, at=at, **k)]


def tip(n, text):
    """마지막 장의 실천 제안."""
    return big(text, ("첫 번째", "두 번째", "세 번째")[n - 1], y=150, size=76, col=BLUE)
