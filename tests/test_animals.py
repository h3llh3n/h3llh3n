import pytest

from animals import search as s


def video(i=1, d=12, side=1080):
    return {"id": i, "url": "https://www.pexels.com/video/1/", "duration": d, "image": "x", "user": {"name": "A", "url": "u"},
            "video_files": [{"file_type": "video/mp4", "width": w, "height": w * 16 // 9, "link": str(w)} for w in (540, side, 2160)]}


class Reply:
    ok, status_code = True, 200

    def __init__(self, v): self.v = v

    def json(self): return {"videos": self.v}


def test_smallest_full_hd_file():
    assert s.candidate(video())["file"] == "1080"
    assert s.candidate(video(d=3)) is None
    assert s.pick_file({"video_files": []}) is None


def test_run_dedupes_and_keeps_credit():
    got = s.run("baby", "k", lambda *a, **k: Reply([video(1), video(1), video(2)]))
    assert [x["rank"] for x in got] == [5, 4, 3, 2, 1]
    assert [c["id"] for c in got[0]["candidates"]] == [1, 2]
    assert got[0]["candidates"][0]["creator"] == "A"


def test_error_hides_key():
    class Bad(Reply):
        ok, status_code = False, 401
    with pytest.raises(SystemExit) as e:
        s.search("q", "secret-key", "portrait", lambda *a, **k: Bad([]))
    assert "secret-key" not in str(e.value) and "401" in str(e.value)
