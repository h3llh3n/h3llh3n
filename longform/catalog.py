"""어떤 이야기를 언제 올릴지 정한다. 유럽 → 중동 → 아시아 → 북미 순서로 하루에 한 편."""
import importlib
import json
from pathlib import Path
from types import SimpleNamespace

import bilingual

STATE = Path(__file__).parent / "published.json"
STORIES = Path(__file__).parent / "stories"
ENGLISH = Path(__file__).parent / "en"
REGIONS = ("유럽", "중동", "아시아", "북미")


def published():
    return json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}


def load(name):
    if name not in names():
        raise SystemExit(f"없는 이야기입니다: {name}")
    return importlib.import_module(f"longform.stories.{name}")


def english_file(name):
    return ENGLISH / f"{name}.txt"


def source(name):
    """영어로 옮길 한국어 줄 (화면 글자와 내레이션, 나온 순서대로)."""
    s = load(name)
    return bilingual.texts([s.THUMB, s.SHOTS])


def film(name):
    """영어 영상으로 만들 이야기. 문장마다 한국어 원문(ko)을 함께 둔다. 이미 한국어로 올린 이야기는 그대로."""
    s = load(name)
    if not english_file(name).exists():
        if name in published():
            return s
        raise SystemExit(f"{name}: 영어 대본이 없습니다 ({english_file(name)})")
    t, en = bilingual.table(english_file(name), source(name))
    shots = [dict(bilingual.swap(x, t), ko=x.get("say", []), chapter_ko=x.get("chapter")) for x in s.SHOTS]
    thumb = dict(bilingual.swap(s.THUMB, t), wide=980)
    thumb["cast"] = [(w, dict(k, x=max(k["x"], 1420))) if len(thumb["cast"]) == 1 else (w, k) for w, k in thumb["cast"]]      # 영어 글자는 길어서 인물을 오른쪽으로
    return SimpleNamespace(NAME=s.NAME, REGION=s.REGION, TITLE=en["title"], THUMB=thumb, SHOTS=shots, EN=en)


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
