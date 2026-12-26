import base64
import io
import json
import wave
from types import SimpleNamespace

import numpy as np
import pytest

from shorts_factory import __main__ as cli
from shorts_factory import render, schema, tts, writer, youtube

CFG, QUOTES = schema.load_config(), schema.load_quotes()
SCRIPTS = schema.load_scripts(QUOTES)


class Resp:
    def __init__(self, code=200, body=None, headers=None):
        self.status_code, self._b, self.headers = code, body or {}, headers or {}
        self.ok, self.text = code < 400, json.dumps(self._b)

    def json(self):
        return self._b


@pytest.mark.parametrize("s", SCRIPTS.values(), ids=lambda s: s.id)
def test_script_fits_screen_and_time(s, monkeypatch):
    monkeypatch.delenv("GOOGLE_TTS_API_KEY", raising=False)
    shots, _, total = render.timeline(s, QUOTES, CFG)
    assert 18 < total < 60
    for a, b in zip(shots, shots[1:]):
        assert a.scene != b.scene
    for shot in shots:
        for part in [shot.text] if shot.role == "quote" else render.chunks(shot.text.replace("*", "")):
            render.fit(part, shot.role == "quote")
    c = render.skia.Surface(render.W, render.H).getCanvas()
    for shot in shots:                  # 자막과 강조 표시가 끝까지 짝이 맞는지
        for k in (0, .5, 1):
            render.caption(c, shot, shot.dur * k)
    render.headline(c, s.title)
    m = youtube.metadata(s, QUOTES, CFG)
    assert len(m["snippet"]["title"]) <= 100 and sum(len(t) + 3 for t in m["snippet"]["tags"]) < 500
    assert "*" not in m["snippet"]["description"]


def test_altered_quote_rejected():
    s = SCRIPTS["002-tao-64"].model_copy(deep=True)
    s.beats[1].text = "천 리 길도 한 걸음부터 시작된다."
    with pytest.raises(ValueError):
        schema.check(s, QUOTES)


def test_long_copyrighted_quote_rejected():
    with pytest.raises(ValueError):
        schema.Quote(id="x", ko="가" * 61, source="s", ref="1", rights="short_quote")


def test_tts_decodes_and_trims(monkeypatch):
    buf = io.BytesIO()
    tone = np.concatenate([np.zeros(24000), .5 * np.sin(np.arange(24000) * .1), np.zeros(24000)])
    with wave.open(buf, "wb") as w:
        w.setparams((1, 2, 24000, 0, "NONE", ""))
        w.writeframes((tone * 32767).astype(np.int16).tobytes())
    monkeypatch.setenv("GOOGLE_TTS_API_KEY", "k")
    monkeypatch.setattr(tts.requests, "post", lambda *a, **k: Resp(body={"audioContent": base64.b64encode(buf.getvalue()).decode()}))
    assert .95 < len(tts.synthesize("안녕", CFG)) / tts.SR < 1.2


def test_resumable_upload_recovers(monkeypatch, tmp_path):
    f = tmp_path / "v.mp4"
    f.write_bytes(bytes(range(250)))
    monkeypatch.setattr(youtube, "CHUNK", 100)
    monkeypatch.setattr(youtube, "access_token", lambda: "t")
    monkeypatch.setattr(youtube.time, "sleep", lambda s: None)
    monkeypatch.setattr(youtube.requests, "post", lambda *a, **k: Resp(headers={"Location": "u"}))
    got, calls = bytearray(), []

    def put(url, data=None, headers=None, timeout=None):
        calls.append(headers["Content-Range"])
        if len(calls) == 2:             # 둘째 조각은 50바이트만 받고 끊김
            got.extend(data[:50])
            return Resp(503)
        if data:
            assert int(headers["Content-Range"].split()[1].split("-")[0]) == len(got)
            got.extend(data)
        return Resp(body={"id": "ok"}) if len(got) == 250 else Resp(308, headers={"Range": f"bytes=0-{len(got) - 1}"})

    monkeypatch.setattr(youtube.requests, "put", put)
    assert youtube.upload(f, {})["id"] == "ok"
    assert bytes(got) == f.read_bytes() and "bytes */250" in calls


def test_no_double_upload(monkeypatch, tmp_path):
    monkeypatch.setattr(cli, "STATE", tmp_path / "s.json")
    monkeypatch.setattr(cli, "OUT", tmp_path)
    (tmp_path / "job.json").write_text(json.dumps({"id": "002-tao-64", "video": "x"}))
    ups = []
    monkeypatch.setattr(youtube, "upload", lambda *a: ups.append(a) or {"id": "v", "status": {"privacyStatus": "private"}})
    with pytest.raises(SystemExit):
        cli.cmd_upload(None)
    cli.cmd_reserve(None)
    with pytest.raises(SystemExit):
        cli.cmd_reserve(None)
    cli.cmd_upload(None)
    with pytest.raises(SystemExit):
        cli.cmd_upload(None)
    assert len(ups) == 1 and cli.load_state()["002-tao-64"]["video_id"] == "v"


def test_writer_inserts_exact_quote(monkeypatch, tmp_path):
    B = lambda r, t, s: writer.DraftBeat(role=r, text=t, scene=s)
    d = writer.Draft(title="제목입니다", summary="요약", question="질문?", mood="warm", tags=["a"], quote_scene="walk", beats=[
        B("hook", "질문입니다?", "rain"), B("insight", "깨달음입니다.", "boat"), B("action", "해보세요.", "desk"), B("close", "끝입니다.", "walk")])
    fake = SimpleNamespace(beta=SimpleNamespace(messages=SimpleNamespace(
        parse=lambda **k: SimpleNamespace(stop_reason="end_turn", parsed_output=d))))
    monkeypatch.setattr(writer.anthropic, "Anthropic", lambda: fake)
    monkeypatch.setattr(writer, "SCRIPTS", tmp_path)
    s = writer.write(QUOTES, SCRIPTS, CFG | {"insight_every": 99})
    assert s.id.startswith("015-") and s.beats[1].text == QUOTES[s.quote_id].ko
    assert (tmp_path / f"{s.id}.json").exists()


def test_list_count_must_match_title():
    s = SCRIPTS["001-marcus-5-16"].model_copy(deep=True)
    s.title = "조용히 무너지는 사람의 습관 6가지"
    with pytest.raises(ValueError):
        schema.check(s, QUOTES)
