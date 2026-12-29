import importlib
import re
from pathlib import Path

import numpy as np
import pytest

from longform import catalog
from mystery import make, music, voice

STORIES = [p.stem for p in Path("mystery/stories").glob("*.py") if p.stem != "__init__" and not p.stem.endswith("_art")]


@pytest.mark.parametrize("sid", STORIES)
def test_story(sid):
    art, scs = importlib.import_module(f"mystery.stories.{sid}_art"), make.plan(sid)
    assert all(voice.path(x, sid).exists() for s in scs for x in s["lines"])
    assert {s["name"] for s in scs} <= set(art.SCENES) and all(art.MOOD[s["name"]] in music.MOODS for s in scs)
    keys = [s["start"] + a for s in scs for x, a in zip(s["lines"], s["at"]) if x.startswith("*")]
    assert keys and np.diff(keys).min() > 8                  # 소름 돋는 음악은 아껴 쓴다
    at = {s["name"]: s for s in scs}
    assert all(i < len(at[n]["at"]) and k for n, i, _, k in art.EVENTS)
    doc = Path(f"docs/mystery-{sid}.md").read_text("utf-8")
    assert len(set(re.findall(r"https://[^)\s]+", doc))) >= 5
    for s in scs:
        im = make.frame(art, s, s["at"][-1] + .5)
        assert im.shape == (1080, 1920, 4) and im[..., :3].std() > 3


def test_never_auto_uploaded():
    assert not set(STORIES) & {str(x) for x in catalog.waiting()}


def test_other_voice_is_refused(monkeypatch):
    monkeypatch.delenv("MY_VOICE", raising=False)
    with pytest.raises(SystemExit):
        voice.main("celeste")
