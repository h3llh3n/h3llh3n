"""python -m longform <voice|make|chapters> <이야기>"""
import importlib
import json
import sys

from . import render


def main():
    cmd, name = sys.argv[1], sys.argv[2]
    story = importlib.import_module(f"longform.stories.{name}")
    lines = [x for s in story.SHOTS for x in s.get("say", [])]
    if cmd == "voice":
        render.make_voices(name, lines)
        print(f"{len(lines)} 문장, {sum(map(len, lines))}자")
    elif cmd == "make":
        a, b = (float(x) for x in sys.argv[3:5]) if len(sys.argv) > 4 else (0, None)
        print(json.dumps(render.render(story, f"out/{name}.mp4", a, b), ensure_ascii=False))
    elif cmd == "chapters":
        shots, _, total = render.timeline(story)
        for s in shots:
            if s.get("chapter"):
                t = int(s["start"])
                print(f"{t // 60}:{t % 60:02d} {s['chapter']}")
        print(f"총 {int(total) // 60}분 {int(total) % 60}초")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
