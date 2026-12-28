"""장면마다 정지 화면 한 장씩 뽑아 한눈에 보는 표로 저장한다. 대본을 고친 뒤 눈으로 확인할 때 쓴다."""
import skia

from . import render

COLS, ROWS, CW, CH = 4, 5, 480, 270


def make(story, out, at=.85):
    shots = [s for s in render.timeline(story)[0]]
    shown = [s for s in shots if s["bg"] != "card"]
    paths = []
    for p in range(0, len(shown), COLS * ROWS):
        sheet = skia.Surface(COLS * CW, ROWS * CH)
        for i, s in enumerate(shown[p:p + COLS * ROWS]):
            f = skia.Surface(render.W, render.H)
            render.frame(f.getCanvas(), shots, s["start"] + s["dur"] * at)
            x, y = i % COLS * CW, i // COLS * CH
            sheet.getCanvas().drawImageRect(f.makeImageSnapshot(), skia.Rect.MakeXYWH(x, y, CW, CH), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        path = f"{out}_{p // (COLS * ROWS)}.jpg"
        sheet.makeImageSnapshot().save(path, skia.kJPEG)
        paths.append(path)
    return paths
