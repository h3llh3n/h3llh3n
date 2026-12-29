import copy
import json

import pytest

from edu.pipeline import common, metadata, publish, schedule, scenes, script, similarity, voice


DRAFTS = sorted((common.ROOT / "drafts").glob("*.json"))


@pytest.fixture
def draft():
    return json.loads((common.ROOT / "drafts" / "snack-price.json").read_text("utf-8"))


@pytest.fixture
def val():
    return common.load("validation.json")


@pytest.fixture
def built():
    return common.load("script.json")


@pytest.mark.parametrize("path", DRAFTS, ids=lambda p: p.stem)
def test_draft_passes(path):
    v = json.loads((common.ROOT / "build" / path.stem / "validation.json").read_text("utf-8"))
    assert script.check(json.loads(path.read_text("utf-8")), v) == []


@pytest.mark.parametrize("path", DRAFTS, ids=lambda p: p.stem)
def test_every_scene_has_animation(path, monkeypatch):
    pytest.importorskip("manim")
    from edu.pipeline import render
    monkeypatch.setattr(render, "STAGE", common.ROOT / "stages" / f"{path.stem}.py")
    v = render.video_class()
    assert all(s["scene_id"].lower() in vars(v) for s in json.loads(path.read_text("utf-8"))["segments"])


def test_metaphors_are_not_reused(draft, val):
    other = json.loads((common.ROOT / "drafts" / "bank-interest.json").read_text("utf-8"))
    draft["metaphors"]["물가"] = other["metaphors"]["이자"]
    assert any("같은 비유" in x for x in script.check(draft, val))


def test_schedule(monkeypatch):
    from datetime import date, datetime
    names = [schedule.subject(date(2026, 12, 28 + i) if i < 4 else date(2027, 1, i - 3)) for i in range(8)]
    assert names == ["경제", "과학", "철학", "국어", "수학", "AI", "메카트로닉스공학", "경제"]
    assert schedule.check() == []
    monkeypatch.setattr(schedule, "plan", lambda: {"2026-12-28 18:00": "a", "2026-12-29 08:00": "b"})
    assert schedule.publish_at("a") == "2026-12-28T09:00:00Z" and schedule.publish_at("zzz") is None
    now = datetime(2026, 12, 28, 10, tzinfo=schedule.KST)
    assert schedule.empty(3, now) == [("2026-12-30 08:00", "철학")]
    monkeypatch.setattr(schedule, "plan", lambda: {"2026-12-29 18:00": "a"})
    assert len(schedule.check()) == 1
    monkeypatch.setattr(schedule, "plan", lambda: {"2026-12-28 09:00": "a", "2026-12-29 08:00": "a"})
    assert len(schedule.check()) == 2


@pytest.mark.parametrize("change, word", [
    (lambda d: d["segments"][0]["sentences"].append("가" * 26), "26자"),
    (lambda d: d["segments"].pop(2), "구성"),
    (lambda d: d["segments"][3]["claims"].append("C9.F1"), "없는 근거"),
    (lambda d: d["segments"][3].update(claims=[]), "근거 없음"),
    (lambda d: d["metaphors"].update(물가=d["metaphors"]["수요"]), "같은 비유"),
    (lambda d: d["segments"][0]["sentences"].append("漢字예요"), "글꼴"),
    (lambda d: d["segments"][0]["sentences"].append(d["segments"][1]["sentences"][1]), "반복"),
])
def test_bad_draft_stops(draft, val, change, word):
    change(draft)
    assert any(word in x for x in script.check(draft, val))


def test_scenes_meet_spec(built):
    sc = scenes.build(built)
    assert scenes.check(sc) == []
    for s in sc:
        assert {"scene_id", "narration", "visual_description", "motion", "duration_sec", "concept_id", "reference_ids"} <= set(s)


def test_bad_scenes_stop(built):
    sc = scenes.build(built)
    sc[0]["duration_sec"], sc[1]["reference_ids"], sc[2]["motion"] = 25, [], sc[3]["motion"]
    e = " ".join(scenes.check(sc))
    assert "S01" in e and "S02" in e and "모션" in e


def test_voice_and_caption_lengths_match(built):
    for s in scenes.build(built):
        for x in s["lines"]:
            assert abs(len(voice.cached(x["text"])) / common_sr() - x["dur"]) < .05


def common_sr():
    from shorts_factory import tts
    return tts.SR


def test_similarity_hash_gate(built):
    x = built["segments"][0]["sentences"][0]
    w = x.split()
    r = similarity.compare(built, {"n": 3, "ngram_sha256": [common.sha(common.norm("".join(w[:3])))],
                                   "example_sha256": [common.sha(common.norm(built["examples"][0]))]})
    assert r["hits"][0][1] == x and r["same_examples"] == [built["examples"][0]]
    assert similarity.compare(built, {"n": 3, "ngram_sha256": []})["overlap"] == 0


def test_approval_is_tied_to_content(built, tmp_path, monkeypatch):
    monkeypatch.setattr(similarity, "ROOT", tmp_path)
    (tmp_path / "approvals").mkdir()
    assert similarity.approval(built) is None
    (tmp_path / "approvals" / "snack-price.json").write_text(json.dumps({"subject_sha256": similarity.subject(built), "at": "x"}))
    assert similarity.approval(built)
    changed = copy.deepcopy(built)
    changed["segments"][0]["sentences"][0] = "바뀐 문장"
    assert similarity.approval(changed) is None


def test_upload_blocked_without_approval(monkeypatch, tmp_path):
    monkeypatch.setattr(publish, "STATE", tmp_path / "p.json")
    monkeypatch.setattr(publish, "approval", lambda s: None)
    monkeypatch.setattr(publish.schedule, "publish_at", lambda v: None)
    assert any("확인하지 않았" in x for x in publish.reasons(final=False))
    monkeypatch.setattr(publish, "approval", lambda s: {"at": "x"})
    assert publish.reasons(final=False) == []
    publish.record(status="uploading")
    assert any("이미 처리됨" in x for x in publish.reasons(final=False))


def test_standing_instruction_needs_a_future_slot(monkeypatch, tmp_path):
    monkeypatch.setattr(publish, "STATE", tmp_path / "p.json")
    monkeypatch.setattr(publish, "approval", lambda s: None)
    monkeypatch.setattr(publish.schedule, "publish_at", lambda v: "2099-01-01T00:00:00Z")
    assert publish.reasons(final=False) == []
    monkeypatch.setattr(publish, "standing", lambda: None)
    assert publish.reasons(final=False)
    monkeypatch.setattr(publish.schedule, "publish_at", lambda v: "2020-01-01T00:00:00Z")
    assert any("시각" in x for x in publish.reasons(final=False))


def test_upload_needs_reserve_and_right_channel(monkeypatch, tmp_path):
    monkeypatch.setattr(publish, "STATE", tmp_path / "p.json")
    monkeypatch.setattr(publish.youtube, "upload", lambda *a: {"id": "x", "snippet": {"channelId": "other"}, "status": {"privacyStatus": "private"}})
    with pytest.raises(SystemExit):
        publish.upload()
    publish.record(status="uploading")
    with pytest.raises(SystemExit, match="다른 채널"):
        publish.upload()
    assert publish.state()["snack-price"]["status"] == "wrong_channel"


def test_metadata(monkeypatch):
    out = {}
    monkeypatch.setattr(metadata, "save", lambda n, m: out.update(m))
    metadata.run()
    d = out["snippet"]["description"]
    assert out["status"]["privacyStatus"] == "private" and out["status"]["selfDeclaredMadeForKids"] is True
    assert "AI 음성" in d and "참고자료" in d and "0:00" in d


def test_english_subtitles_required_for_new_videos():
    import copy
    from edu.pipeline import script
    from edu.pipeline.common import ROOT, load
    from edu.pipeline.validate import validate
    d = load("socrates-ask.json", ROOT / "drafts")
    val = validate(ROOT / "input" / "socrates-ask")
    assert not script.check(d, val)
    new = copy.deepcopy(d) | {"id": "new-video"}
    assert any("영어 자막 수" in x for x in script.check(new, val)) and any("영어 정보 없음" in x for x in script.check(new, val))
    for s in new["segments"]:
        s["en"] = ["Hello there."] * len(s["sentences"])
    new["en"] = {"title": "T", "opening": "O", "summary": "S", "note": "N", "names": ["a", "b", "c"]}
    assert not any("영어" in x for x in script.check(new, val))
