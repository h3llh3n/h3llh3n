import json

import numpy as np
import pytest

from edu.pipeline import voice


@pytest.fixture
def fresh(tmp_path, monkeypatch):
    monkeypatch.setattr(voice, "DIR", tmp_path)
    monkeypatch.setattr(voice, "NOTE", tmp_path / "voice.json")
    monkeypatch.setattr(voice, "load", lambda _: {"segments": [{"sentences": ["하나", "둘"]}]})
    calls = []
    def fake(text, cfg):
        calls.append((text, voice.my_voice.on()))
        return np.zeros(44100, np.float32)
    monkeypatch.setattr(voice.tts, "synthesize", fake)
    monkeypatch.delenv("MY_VOICE", raising=False)
    return calls


def test_new_video_uses_my_voice_only_when_secret_exists(fresh, monkeypatch):
    voice.make()
    assert voice.name() == voice.VOICE_CFG["voice"] and not any(on for _, on in fresh)
    # 비밀 값이 나중에 등록돼도 이미 만든 영상은 그대로이고, 섞이지 않는다
    monkeypatch.setenv("MY_VOICE", "x"); fresh.clear()
    voice.make()
    assert not fresh and voice.name() == voice.VOICE_CFG["voice"]
    voice.path("둘").unlink()
    voice.make()
    assert fresh == [("둘", False)]


def test_my_voice_is_recorded_and_never_falls_back(fresh, monkeypatch):
    monkeypatch.setenv("MY_VOICE", "x")
    voice.make()
    assert json.loads(voice.NOTE.read_text("utf-8"))["voice"] == voice.MINE and all(on for _, on in fresh)
    voice.path("둘").unlink(); monkeypatch.delenv("MY_VOICE")
    with pytest.raises(SystemExit):
        voice.make()


def test_old_videos_keep_first_voice():
    assert not voice.NOTE.exists() and voice.name() == voice.VOICE_CFG["voice"]
