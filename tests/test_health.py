"""건강 채널 대본과 시간표 검사 (3D 는 그리지 않는다)."""
import json
import re

import numpy as np
import pytest

import bilingual
from health import publish, timeline, tunes

TOPICS = json.loads(publish.PLAN.read_text("utf-8"))["order"]
VIEWS = {"spine", "disc", "body", "muscle", "figure", "knee", "joint", "kneebody", "leg", "neck", "neckdisc", "neckbody", "neckmuscle", "liver", "liverbody", "livercell", "cup"}


@pytest.mark.parametrize("name", TOPICS)
def test_script(name):
    t = timeline.topic(name)
    assert t.NAME == name
    for kind, (lo, hi) in publish.RANGE.items():
        shots, _, total = timeline.plan(name, kind)
        assert lo <= total <= hi, (kind, total)
        for s in shots:
            assert s["say"] and s["keys"][0][0] < 0 and "cam" in s["keys"][0][1]
            assert [k for k, _ in s["keys"]] == sorted(k for k, _ in s["keys"])
    said = " ".join(x for s in t.LONG for x in s["ko"])
    assert "진단과 치료는 의사와 상의" in said and "응급실" in said          # 안내와 응급 신호는 반드시 넣는다
    assert "응급실" in " ".join(x for s in t.SHORT for x in s["ko"])
    en = " ".join(x for s in t.LONG for x in s["say"])
    assert "talk to a doctor" in en and "emergency room" in en and "ER" in " ".join(x for s in t.SHORT for x in s["say"])
    assert not bilingual.korean(en) and not re.search(r"cure|miracle|guarantee", en, re.I)
    for bad in ("완치", "100%", "기적", "반드시 낫", "무조건"):
        assert bad not in said


@pytest.mark.parametrize("name", TOPICS)
def test_metadata_and_sources(name):
    i = publish.info(name)
    for c in i["claims"]:
        assert all(u.startswith("https://") for u in c["sources"]) and (len(c["sources"]) >= 2 or c.get("study")), c["claim"]
    for kind in ("long", "short"):
        m = publish.metadata(name, kind, "https://youtu.be/00000000000")
        s, k = m["snippet"], m["localizations"]["ko"]
        assert "진단이나 처방을 대신하지 않습니다" in k["description"] and len(k["title"]) <= 100 and not bilingual.korean(s["title"] + s["description"])
        assert 0 < len(s["title"]) <= 100 and len(s["description"].encode()) <= 5000 and not set("<>") & set(s["title"] + s["description"])
        assert "BodyParts3D" in s["description"] and "does not replace diagnosis" in s["description"]
    ch = re.findall(r"^(\d+):(\d\d) ", publish.metadata(name, "long")["snippet"]["description"], re.M)
    t = [int(a) * 60 + int(b) for a, b in ch]
    assert t[0] == 0 and len(t) >= 3 and all(b - a >= 10 for a, b in zip(t, t[1:]))        # YouTube 장 규칙


@pytest.mark.parametrize("name", TOPICS)
def test_frames_are_shared_between_jobs(name):
    a, b = timeline.frames(name), timeline.frames(name)
    assert a == b and len({k for k, *_ in a}) == len(a)
    assert {s[0] for _, _, s in a} <= VIEWS
    keys = {k for k, *_ in a}
    for kind in timeline.SIZE:                      # 합성할 때 찾을 그림이 모두 목록에 있다
        for s in timeline.plan(name, kind)[0]:
            for n in range(int(s["dur"] * timeline.FPS) + 1):
                pair = timeline.bracket(s, n / timeline.FPS)[:2]
                for q in pair:
                    assert timeline.key(timeline.state(s, q), kind) in keys, (kind, s["view"], n)


def test_wrong_channel_stops(monkeypatch, tmp_path):
    st, ch = tmp_path / "s.json", tmp_path / "c.json"
    st.write_text(json.dumps({"lumbar_disc": {"status": "uploading"}}))
    ch.write_text(json.dumps({"name": "건강", "channel_id": "UCright"}))
    monkeypatch.setattr(publish, "STATE", st)
    monkeypatch.setattr(publish, "CHANNEL", ch)
    calls = []
    monkeypatch.setattr(publish.youtube, "upload", lambda p, m: calls.append(m) or {"id": "x", "snippet": {"channelId": "UCother"}})
    with pytest.raises(SystemExit):
        publish.upload("lumbar_disc")
    assert len(calls) == 1 and json.loads(st.read_text())["lumbar_disc"]["status"] == "wrong_channel"


def test_short_links_to_long(monkeypatch, tmp_path):
    st, ch = tmp_path / "s.json", tmp_path / "c.json"
    st.write_text(json.dumps({"lumbar_disc": {"status": "uploading"}}))
    ch.write_text(json.dumps({"name": "건강", "channel_id": ""}))
    monkeypatch.setattr(publish, "STATE", st)
    monkeypatch.setattr(publish, "CHANNEL", ch)
    monkeypatch.setattr(publish, "CAPTIONS", tmp_path / "captions")
    monkeypatch.setattr(publish, "video", lambda n, k: tmp_path / f"{n}-{k}.mp4")
    for k in ("long", "short"):
        bilingual.write_srt(tmp_path / f"lumbar_disc-{k}", [(0, 1, "Hi")], [(0, 1, "안녕")])
    monkeypatch.setenv("PUBLISH_AT", "2099-01-01T07:00:00Z")
    monkeypatch.setattr(publish.requests, "post", lambda *a, **k: (_ for _ in ()).throw(OSError("no net")))
    calls = []
    monkeypatch.setattr(publish.youtube, "upload", lambda p, m: calls.append(m) or {"id": f"vid{len(calls)}", "snippet": {"channelId": "UCnew", "channelTitle": "건강"}, "status": {"privacyStatus": "private"}})
    publish.upload("lumbar_disc")
    r = json.loads(st.read_text())["lumbar_disc"]
    assert r["status"] == "published" and r["long"] == "vid1" and r["short"] == "vid2" and r["publish_at"] == "2099-01-01T07:00:00Z"
    assert r["captions"] == "pending" and set(r["srt"]) == {"vid1", "vid2"}
    assert "https://youtu.be/vid1" in calls[1]["snippet"]["description"]
    assert all(c["status"]["publishAt"] and c["status"]["privacyStatus"] == "private" for c in calls)
    assert json.loads(ch.read_text())["channel_id"] == "UCnew"


def test_only_missing_pictures_are_redrawn(tmp_path):
    from health import draw3d
    f = timeline.frames("lumbar_disc")
    for k, *_ in f[:900]:
        (tmp_path / f"{k}.webp").touch()
    left = draw3d.missing(f, tmp_path)
    parts = [x for n in range(6) for x in draw3d.part(left, n, 6)]
    assert left == f[900:] and len(parts) == len(left) and {k for k, *_ in parts} == {k for k, *_ in left}


def test_music_is_softer_during_emergency_signs():
    shots = [dict(start=0, dur=20), dict(start=20, dur=20, bg="red"), dict(start=40, dur=20)]
    x, y = tunes.bed(shots, 60), tunes.compose(60)
    size = lambda z, a, b: np.sqrt((z[int(a * tunes.SR):int(b * tunes.SR)] ** 2).mean())
    assert len(x) == 60 * tunes.SR + 1 and .1 < np.abs(x).max() < .5
    assert abs(size(x, 21, 39) / size(y, 21, 39) - .4) < .01 and abs(size(x, 5, 15) / size(y, 5, 15) - 1) < .01


def test_man_is_180_cm_and_stands_on_the_floor():
    from health import man
    base = dict(pitch=0, waist=0, chest=0, neck=0, out=0, curl=1, plant=1, bed=0) | {"in": 0} | {k + s: 0 for k in ("hip", "knee", "arm", "elb", "ank") for s in "LR"}
    g = man.shape(base)
    floor = min(g["shoeL"][:, 2].min(), g["shoeR"][:, 2].min())
    assert abs(floor) < 1e-6 and abs(g["skin"][:, 2].max() - 15.1) < .05        # 15 = 180cm, 밑창 1.2cm
    h = man.shape(base | {"pitch": 40, "hipL": 100, "hipR": 100, "kneeL": 90, "kneeR": 90})
    assert h["skin"][:, 2].max() < 13 and all(np.isfinite(v).all() for v in h.values())


def test_between_moves_instead_of_ghosting(tmp_path):
    import cv2
    from health import between
    def dot(x):
        a = np.zeros((200, 300, 4), np.uint8)
        cv2.circle(a, (x, 100), 40, (60, 120, 220, 255), -1)
        cv2.circle(a, (x + 12, 90), 9, (240, 240, 240, 255), -1)
        cv2.imwrite(str(tmp_path / f"{x}.png"), a)
        return str(tmp_path / f"{x}.png")
    m = between.middle(dot(120), dot(132), .5)
    xs = np.where(m[100, :, 3] > 127)[0]
    assert abs((xs[0] + xs[-1]) / 2 - 126) <= 1.5 and abs(len(xs) - 81) <= 3



def test_camera_numbers_do_not_depend_on_the_computer():
    from health import camera
    for left in (-.22, .1, .12, .2):
        c = camera.aim(34, 7, 22, 0, .25, 9.9, 62, left=left, up=.03)
        assert all(x == round(x, 6) for x in c)        # 끝자리 오차가 3D 그림 이름에 들어가지 않는다


def test_finds_a_single_broken_frame():
    from health import glitch
    def f(x, broken=False):
        a = np.full((480, 480, 3), 40, np.uint8)
        a[100:300, x:x + 80] = (200, 60, 90) if broken else (40, 150, 190)
        return a
    run = [f(100 + 2 * i, broken=i == 7) for i in range(15)]
    assert [k for k, _ in glitch.odd(run)] == [7]
    assert not glitch.odd([f(100 + 2 * i) for i in range(8)] + [f(300)] * 6)      # 장면이 바뀌는 것은 괜찮다


def test_pose_change_has_no_jumping_frame():
    for kind in timeline.SIZE:
        for s in timeline.plan("lumbar_disc", kind)[0]:
            for (_, ch) in s["keys"][1:]:
                if "a" in ch:
                    assert ch["over"] == 0             # 자세 이름은 바로 바뀌므로 k 도 바로 바뀌어야 한다


@pytest.mark.parametrize("name", TOPICS)
def test_thumbnail_words_fit(name):
    """썸네일 글자가 왼쪽으로 잘리지 않는다 (오른쪽 끝 1830)."""
    compose = pytest.importorskip("health.compose")
    t = compose.topic(name).THUMB
    for size, words in ((190, [t["top"]]), (160, t["main"])):
        for w in words:
            assert compose.font(size).measureText(w) < 1400, w


def test_between_accepts_pictures_without_transparency(tmp_path):
    """화면을 꽉 채운 그림은 webp 가 투명도를 빼고 저장한다."""
    import numpy as np
    from PIL import Image
    from health import between
    fs = [str(tmp_path / f"{n}.webp") for n in ("full", "part")]
    a = np.full((60, 80, 4), (200, 90, 40, 255), np.uint8)
    Image.fromarray(a, "RGBA").save(fs[0])
    a[:30] = 0
    Image.fromarray(a, "RGBA").save(fs[1])
    for p, q in (fs, fs[::-1], fs[:1] * 2):
        m = between.middle(p, q, .5)
        assert m.shape == (60, 80, 4) and m[50, 40, 3] == 255
