from longform import maps, people, render, sets
from longform.stories import napoleon as N


def test_story_uses_known_pieces():
    for s in N.SHOTS:
        assert s["bg"] == "card" or s["bg"] in sets.SETS or s["bg"] in maps.VIEWS
        n = len(s.get("say", []))
        for a in s.get("cast", []):
            assert a["who"] in people.WHO
            for st in [a] + [c for _, c in a.get("acts", [])]:
                assert st.get("arms", "down") in people.ARMS and st.get("mood", "calm") in people.FACES
                assert not st.get("prop") or hasattr(people, st["prop"])
            assert all(i < n for i, _ in a.get("acts", []))


def test_length_and_subtitles():
    shots, _, total = render.timeline(N)
    assert 600 <= total <= 900
    for s in shots:
        for x in s.get("say", []):
            parts = render.split(x)
            assert " ".join(parts) == x
            assert all(len(render._lines(p)) <= 2 for p in parts)


def test_map_has_russia_and_france():
    w = maps.world()
    assert max(q[:, 0].max() for q in w["Russia"]) > 60 and "France" in w


def test_publish_once(tmp_path, monkeypatch):
    import pytest
    from longform import publish as P
    monkeypatch.setattr(P, "STATE", tmp_path / "s.json")
    monkeypatch.setattr(P.sys, "argv", ["x", "upload", "napoleon"])
    with pytest.raises(SystemExit):
        P.main()                            # 예약 없이는 올리지 않는다
    P.save("napoleon", status="published")
    monkeypatch.setattr(P.sys, "argv", ["x", "reserve", "napoleon"])
    with pytest.raises(SystemExit):
        P.main()                            # 두 번 올리지 않는다
    assert P.metadata("napoleon")["status"]["privacyStatus"] == "public"
