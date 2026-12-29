"""python -m longform <next|list|voice|make|thumb|chapters|stills> [이야기]"""
import json
import sys

from . import catalog


def main():
    cmd = sys.argv[1]
    if cmd == "next":                       # 다음에 올릴 이야기 이름. 없으면 빈 줄
        print(next((n for n in catalog.waiting() if catalog.english_file(n).exists()), ""))      # 영어 대본까지 있는 것만
        return
    if cmd == "list":
        for n, s in catalog.published().items():
            print(f"{s['status']:10} {n}")
        for n in catalog.waiting():
            print(f"{'대기':10} {n:14} [{catalog.load(n).REGION}] {catalog.load(n).TITLE}")
        return
    from . import render, thumb
    name = sys.argv[2]
    story = catalog.film(name)
    lines = [x for s in story.SHOTS for x in [*s.get("say", []), *s.get("ko", [])]]
    if cmd == "voice":
        render.make_voices(name, lines)
        print(f"{len(lines)} 문장, {sum(map(len, lines))}자")
    elif cmd == "make":
        a, b = (float(x) for x in sys.argv[3:5]) if len(sys.argv) > 4 else (0, None)
        print(json.dumps(render.render(story, f"out/{name}.mp4", a, b), ensure_ascii=False))
    elif cmd == "thumb":
        thumb.make(story, f"out/{name}_thumb.jpg")
    elif cmd == "stills":
        from . import stills
        print(*stills.make(story, f"out/{name}_stills"), sep="\n")
    elif cmd == "chapters":
        total = render.timeline(story)[2]
        print(render.chapters(story))
        print(f"총 {int(total) // 60}분 {int(total) % 60}초")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
