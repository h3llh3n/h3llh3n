"""python -m branding.inside_your_body <파일.png>  Inside Your Body 채널 로고. 유튜브 프로필은 둥글게 잘리므로 가운데 원 안에 그린다."""
import sys

import skia

N = 1600
MINT, AQUA, IVORY = "#5fe3a6", "#45c4e0", "#fff4df"
C = lambda h, a=1.0: skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), int(255 * a))


def fill(*cols, box=(0, 0, N, N), a=1.0):
    p = skia.Paint(AntiAlias=True, Dither=True)
    if len(cols) == 1:
        p.setColor(C(cols[0], a))
    else:
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(*box[:2]), skia.Point(*box[2:])], [C(c, a) for c in cols]))
    return p


def line(p, w):
    p.setStyle(skia.Paint.kStroke_Style)
    p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def ground(c, a, b):
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(N * .5, N * .42), N * .72, [C(a), C(b)]))
    c.drawPaint(p)


def person(c):
    """두 팔을 벌린 사람 i. 팔이 몸을 감싸는 하트 모양의 선이 된다."""
    ground(c, "#2a6fa0", "#0a1a30")
    x = N / 2
    c.drawCircle(x, 462, 128, fill(IVORY))
    q = skia.Path()                                      # 하트처럼 올라간 두 팔
    q.moveTo(x, 1290)
    q.cubicTo(x - 700, 900, x - 560, 330, x - 330, 420)
    q.moveTo(x, 1290)
    q.cubicTo(x + 700, 900, x + 560, 330, x + 330, 420)
    c.drawPath(q, line(fill(MINT, AQUA, box=(300, 400, 1300, 1290)), 112))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 92, 660, 184, 440), 92, 92, fill(IVORY))


def picture(draw):
    s = skia.Surface(N, N)
    draw(s.getCanvas())
    return s.makeImageSnapshot()


if __name__ == "__main__":
    im = picture(person)
    im.resize(800, 800, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(sys.argv[1], skia.kPNG)
