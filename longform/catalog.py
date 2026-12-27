"""어떤 이야기를 언제 올릴지 정한다. 유럽 → 중동 → 아시아 → 북미 순서로 하루에 한 편."""
import importlib
import json
from pathlib import Path

STATE = Path(__file__).parent / "published.json"
STORIES = Path(__file__).parent / "stories"
REGIONS = ("유럽", "중동", "아시아", "북미")


def published():
    return json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}


def load(name):
    if name not in names():
        raise SystemExit(f"없는 이야기입니다: {name}")
    return importlib.import_module(f"longform.stories.{name}")


def names():
    return sorted(p.stem for p in STORIES.glob("*.py") if not p.stem.startswith("_"))


def waiting():
    """아직 올리지 않은 이야기를 올릴 순서대로 돌려준다. 어느 지역이 비면 건너뛴다."""
    done = published()
    left = {r: [] for r in REGIONS}
    for n in names():
        s = load(n)
        if n not in done:
            left[s.REGION].append((getattr(s, "ORDER", 100), n))
    left = {r: [n for _, n in sorted(v)] for r, v in left.items()}
    seen = [n for n in sorted(done, key=lambda n: done[n]["at"]) if n in names()]
    i = REGIONS.index(load(seen[-1]).REGION) + 1 if seen else 0
    out = []
    while any(left.values()):
        r = REGIONS[i % len(REGIONS)]
        if left[r]:
            out.append(left[r].pop(0))
        i += 1
    return out
