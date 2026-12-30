import json

import pytest

from eng import make, publish, voice
from eng.stories import comet, nitinol, ozone, pioneer, semi1

STORIES = [comet, pioneer, ozone, nitinol, semi1]


@pytest.mark.parametrize("s", STORIES)
def test_ready(s):
    assert all(voice.path(x, s.ID, lang).exists() for lang, scenes in voice.scripts(s) for _, lines in scenes for x in lines)
    m = publish.metadata(s.ID)
    assert len(m["snippet"]["title"]) <= 100 and len(m["snippet"]["description"].encode()) <= 5000
    assert m["snippet"]["description"].split("\n")[2].startswith("0:00 ")
    assert set(s.INFO["chapters"]) <= {n for n, _ in s.SCENES}


def test_two_languages():
    """영어가 기본이고 자막 두 개가 같은 시각에 놓인다. 앞서 올린 한국어 편은 그대로다"""
    import re
    story, scs = make.plan("semi1")
    m = publish.metadata("semi1")
    assert m["snippet"]["defaultAudioLanguage"] == "en" and not re.search("[가-힣]", m["snippet"]["title"] + m["snippet"]["description"])
    assert re.search("[가-힣]", m["localizations"]["ko"]["title"])
    en, ko = (make.srt(story, scs, x) for x in ("en", "ko"))
    starts = lambda s: re.findall(r"(\S+) -->", s)
    assert starts(en) == starts(ko) and len(starts(en)) == sum(len(x) for _, x in story.SCENES)
    assert "TR-1" in en and "N형" in ko
    old = publish.metadata("nitinol")
    assert "localizations" not in old and old["snippet"]["defaultLanguage"] == "ko"


def test_documentary_never_goes_to_this_channel(monkeypatch):
    assert any("다른 채널" in e for e in publish.reasons("semi1"))
    monkeypatch.setenv("ENG_CHANNEL", "docu")
    assert not any("다른 채널" in e for e in publish.reasons("semi1")) and any("다른 채널" in e for e in publish.reasons("comet"))
    assert "공대" not in json.dumps(publish.metadata("semi1"), ensure_ascii=False)


def test_blocks(tmp_path, monkeypatch):
    monkeypatch.setattr(publish, "STATE", tmp_path / "p.json")
    monkeypatch.setattr(publish, "CHANNEL", tmp_path / "c.json")
    monkeypatch.setattr(publish, "PLAN", tmp_path / "s.json")
    (tmp_path / "c.json").write_text(json.dumps({"name": "공대 사건 파일", "channel_id": ""}))
    (tmp_path / "s.json").write_text(json.dumps({"comet": "now", "pioneer": "2020-01-01T08:00:00+09:00"}))
    assert any("너무 가까움" in e for e in publish.reasons("pioneer"))
    assert any("채널 ID" in e for e in publish.reasons("comet"))
    publish.record("comet", status="uploaded")
    assert any("이미 처리됨" in e for e in publish.reasons("comet"))
    with pytest.raises(SystemExit):              # 예약 기록 없이는 올리지 않는다
        publish.upload("comet")


@pytest.mark.parametrize("title,ok", [("공대 사건 파일", True), ("다른 채널", False)])
def test_first_upload_checks_channel(tmp_path, monkeypatch, title, ok):
    for n, v in {"STATE": {"pioneer": {"status": "uploading"}}, "CHANNEL": {"name": "공대 사건 파일", "channel_id": ""}, "PLAN": {"comet": "now", "pioneer": "2099-01-01T08:00:00+09:00"}}.items():
        (tmp_path / n).write_text(json.dumps(v))
        monkeypatch.setattr(publish, n, tmp_path / n)
    sent = []
    cid = "UC" + "a" * 22
    monkeypatch.setattr(publish.youtube, "upload", lambda f, m: sent.append(m) or {"id": "x", "snippet": {"channelId": cid, "channelTitle": title}, "status": m["status"]})
    monkeypatch.setattr(publish.youtube, "access_token", lambda: "t")
    monkeypatch.setattr(publish, "thumbnail", lambda sid: tmp_path / "STATE")
    monkeypatch.setattr(publish.requests, "post", lambda *a, **k: type("R", (), {"ok": True})())
    if ok:
        publish.upload("pioneer")
        assert publish.channel() == cid and publish.status("comet")["privacyStatus"] == "public"
    else:
        with pytest.raises(SystemExit):
            publish.upload("pioneer")
        assert publish.channel() == "" and publish.state()["pioneer"]["status"] == "wrong_channel"
    assert sent[0]["status"]["privacyStatus"] == "private" and sent[0]["status"]["publishAt"] == "2098-12-31T23:00:00Z"


def test_new_story_needs_owner_voice(monkeypatch):
    for k in ("MY_VOICE", "ELEVENLABS_API_KEY", "ELEVENLABS_VOICE_ID"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("GOOGLE_TTS_API_KEY", "x")
    monkeypatch.setattr(voice.tts, "synthesize", lambda *a: pytest.fail("만들면 안 됨"))
    with pytest.raises(SystemExit):
        voice.main("new-story")
    monkeypatch.setenv("MY_VOICE", "x")
    with pytest.raises(SystemExit):              # 이미 올린 영상
        voice.main("comet")
    assert voice.path("a", "new-story").name != voice.path("a", "comet").name


def test_login_checks_channel(tmp_path, monkeypatch):
    (tmp_path / "d").write_text('{"name": "DocuDocu", "channel_id": ""}')
    monkeypatch.setattr(publish, "DOCU", tmp_path / "d")
    monkeypatch.setenv("ENG_CHANNEL", "docu")
    monkeypatch.setattr(publish.youtube, "access_token", lambda: "t")
    reply = lambda title: lambda *a, **k: type("R", (), {"status_code": 200, "raise_for_status": lambda s: None, "json": lambda s: {"items": [{"id": "UCx", "snippet": {"title": title}}]}})()
    monkeypatch.setattr(publish.requests, "get", reply("공대 사건 파일"))
    with pytest.raises(SystemExit):
        publish.login()
    assert publish.channel() == ""
    monkeypatch.setattr(publish.requests, "get", reply("DocuDocu"))
    publish.login()
    assert publish.channel() == "UCx"


def test_minutes_after_upload(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    (tmp_path / "p").write_text('{"semi1": "+10m"}')
    monkeypatch.setattr(publish, "PLAN", tmp_path / "p")
    s = publish.status("semi1")
    left = datetime.fromisoformat(s["publishAt"].replace("Z", "+00:00")) - datetime.now(timezone.utc)
    assert s["privacyStatus"] == "private" and 590 < left.total_seconds() <= 600


def test_fill_retries_missing_and_skips_done(monkeypatch, tmp_path):
    from types import SimpleNamespace as N
    from eng import make, publish
    monkeypatch.setattr(make, "OUT", tmp_path); monkeypatch.setattr(publish.time, "sleep", lambda s: None)
    monkeypatch.setattr(publish.youtube, "access_token", lambda: "t"); monkeypatch.setattr(publish, "metadata", lambda s: {"localizations": {}})
    for g in ("en", "ko"): (tmp_path / f"x.{g}.srt").write_text("1")
    calls = []
    def post(*a, **k):
        calls.append(k["data"]); return N(ok=len(calls) > 1, status_code=404, text="no")
    monkeypatch.setattr(publish.requests, "post", post)
    monkeypatch.setattr(publish.requests, "put", lambda *a, **k: N(ok=False, status_code=403, text="no"))
    out = publish.languages("x", "v", {"captions_en": "ok", "captions_ko": "404"})
    assert out["captions_en"] == out["captions_ko"] == "ok" and out["title_ko"].startswith("403")
    assert len(calls) == 2 and all(b'"language": "ko"' in c for c in calls)
