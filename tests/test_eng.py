import json

import pytest

from eng import publish, voice
from eng.stories import comet, pioneer

STORIES = [comet, pioneer]


@pytest.mark.parametrize("s", STORIES)
def test_ready(s):
    assert all(voice.path(x, s.ID).exists() for _, lines in s.SCENES for x in lines)
    m = publish.metadata(s.ID)
    assert len(m["snippet"]["title"]) <= 100 and len(m["snippet"]["description"].encode()) <= 5000
    assert m["status"]["privacyStatus"] == "private"
    assert m["snippet"]["description"].split("\n")[2].startswith("0:00 ")
    assert set(s.INFO["chapters"]) <= {n for n, _ in s.SCENES}


def test_blocks(tmp_path, monkeypatch):
    monkeypatch.setattr(publish, "STATE", tmp_path / "p.json")
    monkeypatch.setattr(publish, "CHANNEL", tmp_path / "c.json")
    (tmp_path / "c.json").write_text(json.dumps({"channel_id": ""}))
    assert any("채널 ID" in e for e in publish.reasons("comet"))
    publish.record("comet", status="uploaded")
    assert any("이미 처리됨" in e for e in publish.reasons("comet"))
    with pytest.raises(SystemExit):              # 예약 기록 없이는 올리지 않는다
        publish.upload("comet")
