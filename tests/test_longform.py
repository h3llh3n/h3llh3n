import pytest

import bilingual
from longform import catalog, maps, people, render, sets
from longform import publish as P

STORIES = catalog.names()


@pytest.fixture(scope="module", params=STORIES)
def story(request):
    return catalog.load(request.param)


def test_story_uses_known_pieces(story):
    for s in story.SHOTS:
        assert s["bg"] == "card" or s["bg"] in sets.SETS or s["bg"] in maps.VIEWS, s["bg"]
        n = len(s.get("say", []))
        for f in s.get("fx", []):
            assert f[0] in sets.FX
        for g in s.get("flags", []):
            maps.flag_image(g["kind"])
        for k in ("pins", "flags", "words", "routes", "big"):
            assert all(g.get("at", 0) < n for g in s.get(k, []))
        for a in s.get("cast", []):
            assert a["who"] in people.WHO, a["who"]
            for st in [a] + [c for _, c in a.get("acts", [])]:
                assert st.get("arms", "down") in people.ARMS and st.get("mood", "calm") in people.FACES
                assert not st.get("prop") or hasattr(people, st["prop"])
            assert all(i < n for i, _ in a.get("acts", []))


def test_length_and_subtitles(story):
    shots, voices, total = render.timeline(catalog.film(story.NAME))
    # 음성이 없을 때의 추정은 실제보다 8% 쯤 길게 나온다. 10분 아래로 내려가지 않게 여유를 둔다
    assert (600 if voices else 660) <= total <= 900
    for s in shots:
        for x in s.get("say", []):
            parts = render.split(x)
            assert " ".join(parts) == x
            assert all(len(render._lines(p)) <= 2 for p in parts)


def test_real_voices_still_reach_ten_minutes(story, monkeypatch):
    """실제 음성은 추정보다 짧다 (첫 영어판은 713초로 추정, 실제 604초). 그래도 업로드 하한 600초를 넘어야 한다."""
    if not catalog.english_file(story.NAME).exists():
        return
    real = render.tts.estimate
    monkeypatch.setattr(render, "cached", lambda *a: None)
    monkeypatch.setattr(render.tts, "estimate", lambda *a: real(*a) * .80)
    shots, _, total = render.timeline(catalog.film(story.NAME))
    assert 615 <= total <= 900
    for s in shots:
        assert all(a + d <= b for (a, d), (b, _) in zip(s["marks"], s["marks"][1:]))


def test_story_is_ready_to_publish(story, tmp_path):
    from longform import thumb
    assert story.NAME in STORIES and story.REGION in catalog.REGIONS
    m = P.metadata(story.NAME)
    en = catalog.english_file(story.NAME).exists()
    assert en or story.NAME in catalog.published(), "영어 대본이 없다"
    assert m["status"]["privacyStatus"] == "public" and m["snippet"]["defaultLanguage"] == ("en" if en else "ko")
    title = m["localizations"]["ko"]["title"] if en else m["snippet"]["title"]
    assert title == story.TITLE and len(m["snippet"]["title"]) <= 100
    if en:
        assert not bilingual.korean(m["snippet"]["title"] + m["snippet"]["description"])
        story = catalog.film(story.NAME)
    d = m["snippet"]["description"]
    assert "{" not in d and "\n0:00 " in d and 3 <= len(m["snippet"]["tags"]) <= 15
    assert P.Path(f"docs/longform-{story.NAME}.md").exists()
    thumb.make(story, tmp_path / "t.jpg")
    assert 0 < (tmp_path / "t.jpg").stat().st_size < 2_000_000


def test_regions_take_turns(monkeypatch):
    fake = {"e1": "유럽", "e2": "유럽", "m1": "중동", "a1": "아시아", "a2": "아시아", "n1": "북미"}
    monkeypatch.setattr(catalog, "names", lambda: sorted(fake))
    monkeypatch.setattr(catalog, "load", lambda n: type("S", (), {"REGION": fake[n]}))
    monkeypatch.setattr(catalog, "published", lambda: {"e1": {"at": "1"}})
    assert catalog.waiting() == ["m1", "a1", "n1", "e2", "a2"]
    monkeypatch.setattr(catalog, "published", lambda: {n: {"at": "1"} for n in fake})
    assert catalog.waiting() == []


def test_maps_have_needed_countries():
    w = maps.world()
    assert max(q[:, 0].max() for q in w["Russia"]) > 60 and "France" in w and len(w["South Korea"]) > 10


def test_publish_once(tmp_path, monkeypatch):
    monkeypatch.setattr(catalog, "STATE", tmp_path / "s.json")
    monkeypatch.setattr(P.sys, "argv", ["x", "upload", "napoleon"])
    with pytest.raises(SystemExit):
        P.main()                            # 예약 없이는 올리지 않는다
    P.save("napoleon", status="published")
    monkeypatch.setattr(P.sys, "argv", ["x", "reserve", "napoleon"])
    with pytest.raises(SystemExit):
        P.main()                            # 두 번 올리지 않는다
