import re
from pathlib import Path

import numpy as np
import pytest

from longform import catalog
from mystery import make, music, voice

STORIES = [p.stem for p in Path("mystery/stories").glob("*.py") if p.stem != "__init__" and not p.stem.endswith(("_art", "_short"))]


@pytest.mark.parametrize("sid", STORIES)
def test_story(sid):
    art, scs = make.art_of(sid), make.plan(sid)
    assert all(voice.path(x, sid).exists() for s in scs for x in s["lines"])
    assert {s["name"] for s in scs} <= set(art.SCENES) and all(art.MOOD[s["name"]] in music.MOODS for s in scs)
    keys = [s["start"] + a for s in scs for x, a in zip(s["lines"], s["at"]) if x.startswith("*")]
    assert keys and np.diff(keys).min() > 8                  # 소름 돋는 음악은 아껴 쓴다
    at = {s["name"]: s for s in scs}
    assert all(i < len(at[n]["at"]) and k for n, i, _, k in art.EVENTS)
    doc = Path(f"docs/mystery-{sid.removesuffix('_en')}.md").read_text("utf-8")
    assert len(set(re.findall(r"https://[^)\s]+", doc))) >= 5
    for s in scs:
        im = make.frame(art, s, s["at"][-1] + .5)
        assert im.shape == (1080, 1920, 4) and im[..., :3].std() > 3


def test_english_matches_korean():
    ko, en = voice.script("celeste"), voice.story("celeste_en")
    assert [(n, len(x), [y[0] == "*" for y in x]) for n, x in ko] == [(n, len(x), [y[0] == "*" for y in x]) for n, x in en.SCENES]
    make.art_of("celeste_en")
    for q in re.findall(r'(?<![f"])"([^"\n]*[가-힣][^"\n]*)"(?!")', Path("mystery/stories/celeste_art.py").read_text("utf-8")):
        assert not re.search("[가-힣]", make.tr(q)[0])
    assert all(make.font(41).measureText(x.lstrip("*")) < 1700 for _, ls in en.SCENES for x in ls)
    make.art_of("celeste")
    assert make.tr("뉴욕") == ("뉴욕", 1)


def test_dub_shares_one_timeline():
    en, ko = make.plan("celeste_en"), make.plan("celeste_en", "celeste")
    for a, b in zip(en, ko, strict=True):
        assert (a["at"], a["start"], a["len"]) == (b["at"], b["start"], b["len"]) and a["lines"] != b["lines"]
        for s in (a, b):                                     # 어느 언어든 다음 문장이나 다음 장면과 겹치지 않는다
            assert all(t + d < n for t, d, n in zip(s["at"], s["dur"], [*s["at"][1:], s["len"]]))
    assert make.srt(ko).count("-->") == sum(len(s["lines"]) for s in ko)


def test_never_auto_uploaded():
    assert not set(STORIES) & {str(x) for x in catalog.waiting()}


def test_other_voice_is_refused(monkeypatch):
    monkeypatch.delenv("MY_VOICE", raising=False)
    with pytest.raises(SystemExit):
        voice.main("celeste")


def test_publish_metadata_and_wrong_channel(monkeypatch, tmp_path):
    from mystery import login, publish
    m = publish.metadata("celeste_en")
    assert m["status"]["privacyStatus"] == "private" and set(m["localizations"]) == {"ko"} and "{chapters}" not in str(m)
    t = [int(a) * 60 + int(b) for a, b in re.findall(r"^(\d+):(\d\d) ", m["snippet"]["description"], re.M)]
    assert t[0] == 0 and len(t) >= 3 and np.diff(t).min() >= 10
    monkeypatch.setattr(publish, "CHANNEL", tmp_path / "c.json"); (tmp_path / "c.json").write_text('{"id": "UCright"}')
    monkeypatch.setattr(publish.youtube, "access_token", lambda: "t"); monkeypatch.setattr(login, "channel", lambda t: ("UCwrong", "다른 채널"))
    with pytest.raises(SystemExit, match="다른 채널"): publish.check_channel()


def test_short(monkeypatch):
    from mystery import publish, short
    st, art, scs = short.prepare("celeste_short")
    assert [s["name"] for s in scs] == list(st.SHOTS) and len(st.KO) == len(scs) and sum(s["len"] for s in scs) < 60
    for s in scs:
        cs = short.chunks(s["lines"][0])
        assert " ".join(cs) == s["lines"][0].lstrip("*") and max(map(len, cs)) < 30 and len(cs[-1]) > 5
    assert all(voice.path(s["lines"][0], "celeste_short").exists() for s in scs)
    monkeypatch.setattr(publish, "state", lambda: {})
    assert "{long}" in str(publish.metadata("celeste_short"))          # 긴 영상이 없으면 올리지 않는다
    monkeypatch.setattr(publish, "state", lambda: {"celeste_en": {"video_id": "abc"}})
    m = publish.metadata("celeste_short")
    assert "https://youtu.be/abc" in m["snippet"]["description"] and "{" not in m["snippet"]["description"]
