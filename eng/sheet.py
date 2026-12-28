"""python -m eng.sheet <이야기> <저장할 앞이름> [장면…]   문장마다 중간과 끝 화면을 모아 본다"""
import importlib
import sys
from concurrent.futures import ProcessPoolExecutor

from PIL import Image

from . import make


def one(a):
    return make.stills(a[0], [a[1]])


if __name__ == "__main__":
    sid, out = sys.argv[1:3]
    names = sys.argv[3:] or [n for n, _ in importlib.import_module(f"eng.stories.{sid}").SCENES]
    with ProcessPoolExecutor(4) as ex:
        rows = sum(ex.map(one, [(sid, n) for n in names]), [])
    for k in range(0, len(rows), 7):
        part = rows[k:k + 7]
        im = Image.new("RGB", (max(r.width for r in part), sum(r.height for r in part)))
        y = 0
        for r in part:
            im.paste(r, (0, y)); y += r.height
        im.save(f"{out}-{k // 7}.png")
        print(f"{out}-{k // 7}.png")
