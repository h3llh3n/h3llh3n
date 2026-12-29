"""영어 기본, 한국어 더빙과 자막."""
import json

import numpy as np
import pytest

import bilingual
from bilingual import captions
from shorts_factory import english, render, schema, youtube
from shorts_factory.__main__ import load_state

CFG, QUOTES = schema.load_config(), schema.load_quotes()
SCRIPTS = schema.load_scripts(QUOTES)
STATE = load_state()


@pytest.mark.parametrize("sid", [k for k in SCRIPTS if k not in STATE])
def test_waiting_shorts_are_english(sid):
    s, ko, src = english.film(SCRIPTS[sid], QUOTES)
    shots, voices, total, dub, rows = render.timeline(s, QUOTES, CFG, ko, src)
    assert len(rows) == len(ko) == len(s.beats) and 20 < total < 58
    m = youtube.metadata(SCRIPTS[sid], QUOTES, CFG)
    en, k = m["snippet"], m["localizations"]["ko"]
    assert not bilingual.korean(en["title"] + "".join(en["tags"])) and len(en["title"]) <= 100
    assert not bilingual.korean(en["description"]), en["description"]
    assert bilingual.korean(k["title"]) and len(k["description"].encode()) <= 5000 and not set("<>") & set(en["description"] + k["description"])
    for i in range(1, len(rows)):               # 다음 문장과 겹치지 않는다
        assert rows[i - 1][0] + rows[i - 1][1] <= rows[i][0]


def test_dub_fits_its_slot():
    sr, x = 44100, np.sin(np.arange(44100 * 3) * .05).astype(np.float32)
    d = bilingual.slot(2.0, 3.0)
    assert 2.0 <= d < 3.0 and len(bilingual.squeeze(x, sr, d)) <= (d + .05) * sr
    assert bilingual.slot(4.0, 3.0) == 4.0


class R:
    def __init__(self, code, body=None):
        self.status_code, self.body, self.text = code, body, ""

    def json(self): return self.body

    def raise_for_status(self): assert self.status_code < 400


def test_captions_wait_for_permission(monkeypatch, tmp_path):
    bilingual.write_srt(tmp_path / "a", [(0, 1, "Hi")], [(0, 1, "안녕")])
    p = tmp_path / "s.json"
    p.write_text(json.dumps({"a": {"status": "published", "captions": "pending", "srt": {"v": str(tmp_path / "a")}}, "old": {"status": "published"}}))
    monkeypatch.setattr(captions.youtube, "access_token", lambda: "t")
    monkeypatch.setattr(captions.requests, "get", lambda *a, **k: R(403))
    captions.main([str(p)])
    assert json.loads(p.read_text())["a"]["captions"] == "pending"
    sent = []
    monkeypatch.setattr(captions.requests, "get", lambda *a, **k: R(200, {"items": [{"snippet": {"language": "en"}}]}))
    monkeypatch.setattr(captions.requests, "post", lambda *a, **k: sent.append(json.loads(k["files"]["metadata"][1])["snippet"]["language"]) or R(200))
    captions.main([str(p)])
    assert sent == ["ko"] and json.loads(p.read_text())["a"]["captions"] == "ok"


@pytest.mark.parametrize("sid", [k for k in SCRIPTS if k not in STATE and render.custom_scenes(k)])
def test_painted_words_are_english(sid, monkeypatch):
    import skia

    from shorts_factory import props
    seen, real = [], props.sign
    monkeypatch.setattr(props, "sign", lambda s: seen.append(real(s)) or seen[-1])
    s, ko, src = english.film(SCRIPTS[sid], QUOTES)
    shots, _, total, *_ = render.timeline(s, QUOTES, CFG, ko, src)
    c = skia.Surface(270, 480).getCanvas()
    c.scale(.25, .25)
    for sh in shots:
        for k in (.1, .4, .7, .95):
            render.draw(c, shots, s.title, sh.start + sh.dur * k, CFG)
    assert not [x for x in seen if bilingual.korean(x)]
