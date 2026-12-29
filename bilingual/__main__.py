import sys

from . import __doc__, read, stamp, table, texts


def source(kind, name):
    """(영어 파일, 옮길 한국어 줄)"""
    if kind == "longform":
        from longform import catalog as m
    elif kind == "health":
        from health import timeline as m
    elif kind == "shorts":
        from shorts_factory import english as m
    else:
        raise SystemExit(__doc__)
    return m.english_file(name), m.source(name)


def main(cmd, kind, name):
    path, src = source(kind, name)
    if cmd == "lines":
        print(*(f"{i + 1}\t{s!r}" for i, s in enumerate(src)), sep="\n")
    elif cmd == "stamp":
        t = path.read_text("utf-8")
        n = len(read(path)["lines"])
        if n != len(src):
            raise SystemExit(f"영어 {n}줄, 한국어 {len(src)}줄: 먼저 줄 수를 맞추세요")
        t = "\n".join(l for l in t.splitlines() if not l.startswith("[check]"))
        path.write_text(f"[check] {stamp(src)}\n{t.strip()}\n", "utf-8")
    elif cmd == "check":
        table(path, src)
        print("통과", len(src), "줄")
    else:
        raise SystemExit(__doc__)


main(*sys.argv[1:])
