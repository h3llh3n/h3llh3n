import base64
import io
import json
import wave
from types import SimpleNamespace

import numpy as np
import pytest

from shorts_factory import __main__ as cli
from shorts_factory import render, schema, tts, writer, youtube

@pytest.fixture(autouse=True)
def no_voice_keys(monkeypatch):
    for k in ("GOOGLE_TTS_API_KEY", "ELEVENLABS_API_KEY", "ELEVENLABS_VOICE_ID"):
        monkeypatch.delenv(k, raising=False)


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


def test_copyrighted_book_rejected():
    ok = dict(id="x", ko="문장", source="s", original="原文", ref="1")
    schema.Quote(**ok, rights="public_domain")
    with pytest.raises(ValueError):
        schema.Quote(**ok, rights="short_quote")


def test_citation_outside_quote_rejected():
    s = SCRIPTS["002-tao-64"].model_copy(deep=True)
    s.beats[2].text = "『어떤 책』에서는 이렇게 말합니다."
    with pytest.raises(ValueError):
        schema.check(s, QUOTES)


def test_scripts_do_not_repeat_each_other():
    seen = {}
    for s in SCRIPTS.values():
        assert writer.too_similar(s.beats, seen) is None
        seen[s.id] = s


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
    d = writer.Draft(title="제목입니다", summary="요약", question="질문?", mood="warm", tags=["a"], quote_scene="forest", beats=[
        B("hook", "질문입니다?", "rain"), B("insight", "깨달음입니다.", "boat"), B("action", "해보세요.", "desk"), B("close", "끝입니다.", "walk")])
    fake = SimpleNamespace(beta=SimpleNamespace(messages=SimpleNamespace(
        parse=lambda **k: SimpleNamespace(stop_reason="end_turn", parsed_output=d))))
    monkeypatch.setattr(writer.anthropic, "Anthropic", lambda: fake)
    monkeypatch.setattr(writer, "SCRIPTS", tmp_path)
    s = writer.write(QUOTES, SCRIPTS, CFG | {"insight_every": 99})
    assert s.id.startswith("021-") and s.beats[1].text == QUOTES[s.quote_id].ko
    assert (tmp_path / f"{s.id}.json").exists()


def test_list_count_must_match_title():
    s = SCRIPTS["001-marcus-5-16"].model_copy(deep=True)
    s.title = "조용히 무너지는 사람의 습관 6가지"
    with pytest.raises(ValueError):
        schema.check(s, QUOTES)


def test_own_voice_preferred_and_decoded(monkeypatch, tmp_path):
    import subprocess
    mp3 = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "sine=440:d=1", "-f", "mp3", "-"],
                         stdout=subprocess.PIPE, check=True).stdout
    seen = []

    def post(url, **k):
        seen.append((url, k))
        r = Resp()
        r.content = mp3
        return r

    monkeypatch.setattr(tts.requests, "post", post)
    monkeypatch.setenv("GOOGLE_TTS_API_KEY", "g")
    monkeypatch.setenv("ELEVENLABS_API_KEY", "e")
    with pytest.raises(RuntimeError):   # 음성 ID 가 빠지면 Google 로 넘어가지 않는다
        tts.synthesize("안녕", CFG)
    monkeypatch.setenv("ELEVENLABS_VOICE_ID", "me")
    x = tts.synthesize("안녕", CFG)
    assert seen[0][0].endswith("/me") and seen[0][1]["headers"] == {"xi-api-key": "e"}
    assert .95 < len(x) / tts.SR < 1.15


def test_no_moonwalk():
    """땅에 붙은 발은 땅과 같은 속도로 뒤로, 들린 발은 앞으로 움직여야 한다."""
    from shorts_factory import scenes as sc
    d = 1e-4
    for u in np.linspace(.01, .98, 50):
        if abs(u - .5) < .01:
            continue
        (x0, up, _), (x1, _, _) = sc.gait(u), sc.gait(u + d)
        v = (x1 - x0) / d * sc.CADENCE
        if up == 0:
            assert v == pytest.approx(-sc.walk_speed(1))
        else:
            assert v > 0


def test_writer_retries_repeated_sentence(monkeypatch, tmp_path):
    old = SCRIPTS["002-tao-64"].beats
    calls = []

    def draft(quotes, scripts, cfg, note):
        calls.append(note)
        if len(calls) == 1:
            raise ValueError("이미 만든 영상과 너무 비슷한 문장")
        return "ok"

    assert writer.too_similar(old, SCRIPTS)
    monkeypatch.setattr(writer, "_draft", draft)
    assert writer.write(QUOTES, SCRIPTS, CFG) == "ok" and "비슷한" in calls[1]


def test_scene_lists_agree():
    from typing import get_args
    from shorts_factory.scenes import SCENES
    assert set(get_args(schema.SceneName)) == set(SCENES) == set(writer.SCENE_GUIDE)
    assert all(k in writer.SYSTEM for k in SCENES)


def test_prepared_scripts_use_each_scene_once_per_video():
    for s in SCRIPTS.values():
        if not s.id.startswith("001-"):      # 이미 올라간 영상
            writer.check_scenes(s.beats)
    with pytest.raises(ValueError):
        writer.check_scenes([SCRIPTS["002-tao-64"].beats[0]] * 2)


def test_tts_waits_when_busy(monkeypatch):
    codes, waits = [429, 503, 200, 400], []
    monkeypatch.setattr(tts.requests, "post", lambda *a, **k: type("R", (), {"ok": codes[0] == 200, "status_code": codes.pop(0)}))
    monkeypatch.setattr(tts.time, "sleep", waits.append)
    assert tts._post("x").status_code == 200 and len(waits) == 2
    assert tts._post("x").status_code == 400 and len(waits) == 2    # 설정 오류는 바로 알린다


def test_publish_slot(monkeypatch):
    from datetime import datetime, timedelta, timezone
    from shorts_factory import slot
    t = lambda *a: datetime(2026, 12, *a, tzinfo=timezone.utc)
    assert slot.upcoming(t(28, 6, 10)) == slot.upcoming(t(27, 11, 17)) == slot.upcoming(t(28, 4, 30)) == "2026-12-28T07:00:00Z"
    assert slot.upcoming(t(28, 6, 20)) == "2026-12-29T07:00:00Z"
    utc = lambda m, d, h: datetime(2027, m, d, h, tzinfo=timezone.utc)      # 서머타임: 3월 28일, 10월 31일
    assert [slot.upcoming(utc(3, d, 12))[8:13] for d in (26, 27, 28)] == ["27T07", "28T06", "29T06"]
    assert [slot.upcoming(utc(10, d, 12))[8:13] for d in (29, 30)] == ["30T06", "31T07"]
    assert slot.taken({"a": {"status": "published", "publish_at": "2026-12-28T09:43:00Z"}}, "2026-12-28T07:00:00Z")
    at = "2026-12-28T09:43:00Z"
    assert slot.taken({"a": {"status": "published", "publish_at": at}}, at) and slot.taken({"a": {"status": "uploading", "publish_at": at}}, at)
    assert not slot.taken({"a": {"status": "failed", "publish_at": at}, "b": {"status": "published"}}, at)
    body = {"status": {"privacyStatus": "public"}}
    later = (datetime.now(timezone.utc) + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    monkeypatch.setenv("PUBLISH_AT", later)
    assert slot.apply(body)["status"] == {"privacyStatus": "private", "publishAt": later}
    monkeypatch.setenv("PUBLISH_AT", at.replace("2026", "2020"))
    assert slot.apply(body) == body             # 이미 지난 시각이면 바로 공개
    monkeypatch.delenv("PUBLISH_AT")
    assert slot.apply(body) == body and slot.note() == {}


def test_my_voice(monkeypatch):
    import base64, io, wave
    from shorts_factory import my_voice, tts
    monkeypatch.delenv("MY_VOICE", raising=False)
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    monkeypatch.delenv("ELEVENLABS_VOICE_ID", raising=False)
    monkeypatch.setenv("GOOGLE_TTS_API_KEY", "k")
    v = np.arange(256, dtype=np.float32)
    assert (my_voice.decode(my_voice.encode(v)) == v).all() and my_voice.base().shape == (256,)
    with pytest.raises(RuntimeError):
        my_voice.decode(my_voice.encode(v)[:-8])
    x = np.sin(np.arange(44100) * .05).astype(np.float32)
    assert np.abs(my_voice.resample(my_voice.resample(x, 44100, 22050), 22050, 44100) - x)[500:-500].max() < .02
    b = io.BytesIO()
    with wave.open(b, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
        w.writeframes((np.sin(np.arange(24000) * .05) * 9000).astype(np.int16).tobytes())
    asked, used = [], []
    class R:
        ok = True
        def json(self): return {"audioContent": base64.b64encode(b.getvalue()).decode()}
    monkeypatch.setattr(tts, "_post", lambda *a, **k: asked.append(k["json"]["voice"]["name"]) or R())
    monkeypatch.setattr(my_voice, "apply", lambda x, sr, name: used.append((sr, name)) or x)
    cfg = {"voice": "ko-KR-Chirp3-HD-Leda", "speaking_rate": 1}
    tts.synthesize("안녕", cfg)
    monkeypatch.setenv("MY_VOICE", "x")
    tts.synthesize("안녕", cfg)
    assert asked == ["ko-KR-Chirp3-HD-Leda", my_voice.BASE] and used == [(44100, my_voice.BASE)]


OWN = {k: render.custom_scenes(k) for k in SCRIPTS if render.custom_scenes(k)}


@pytest.mark.parametrize("sid", OWN)
def test_custom_scenes(sid):
    """전용 장면은 문장 수와 맞고, 처음부터 끝까지 그려지며, 멈춘 그림이 아니다."""
    name, fns = OWN[sid]
    assert len(fns) == len(set(fns)) == len(SCRIPTS[sid].beats)
    surf = render.skia.Surface(render.W, render.H)
    for f in fns:
        seen = []
        for d in (2.6, 7.0):
            for k in (.01, .5, 1):
                surf.getCanvas().clear(0xff000000)
                n = surf.getCanvas().getSaveCount()
                f(surf.getCanvas(), d * k, d)
                assert surf.getCanvas().getSaveCount() == n, f.__name__
                seen.append(surf.toarray()[::8, ::8].astype(int))
        assert abs(seen[3] - seen[4]).mean() > .3, f"{f.__name__}: 움직임이 거의 없음"


def test_custom_scenes_are_not_reused():
    names = [f.__name__ for _, fns in OWN.values() for f in fns]
    assert len(names) == len(set(names))


def test_post_pictures_and_text(tmp_path, monkeypatch):
    import skia
    from shorts_factory import post
    monkeypatch.setattr(post, "SCALE", 1)
    out = post.make("007-marcus-10-16", tmp_path)
    pics = sorted(out.glob("*.jpg"))
    assert len(pics) == 7 and all(skia.Image.open(str(p)).width() == skia.Image.open(str(p)).height() == 1080 for p in pics)
    words = (out / "text.txt").read_text("utf-8")
    assert "youtube.com/shorts/BHRwzjn8zqU" in words and "*" not in words and not any("가" <= x <= "힣" for x in words)


def test_every_english_quote_has_author_and_book_for_the_first_picture():
    from shorts_factory import english, post, schema
    q = schema.load_quotes()
    scripts = schema.load_scripts(q)
    for f in english.DIR.glob("*.txt"):
        script, _, source = english.film(scripts[f.stem], q)
        if any(b.role == "quote" for b in script.beats):
            assert {"author", "who", "about", "color"} <= set(post.work(source)[1])
            assert post.words(script, f.stem, source).startswith("“")
