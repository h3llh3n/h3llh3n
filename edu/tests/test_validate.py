import json
import shutil

import pytest

from edu.pipeline import validate as V


@pytest.fixture
def box(tmp_path):
    d = tmp_path / "input"
    shutil.copytree(V.ROOT / "input" / "snack-price", d)

    def edit(name, fn):
        node = json.loads((d / name).read_text("utf-8"))
        fn(node)
        (d / name).write_text(json.dumps(node, ensure_ascii=False), "utf-8")
        return V.validate(d)
    edit.dir = d
    return edit


@pytest.mark.parametrize("folder", sorted(p for p in (V.ROOT / "input").iterdir() if p.is_dir()), ids=lambda p: p.name)
def test_real_input_passes_and_every_claim_is_checked(folder):
    r = V.validate(folder)
    assert r["ok"], r["errors"]
    assert all(c["status"] == "확인" and len(c["reference_ids"]) >= 2 for c in r["claims"].values())


@pytest.mark.parametrize("n,ok", [(199, True), (200, False)])
def test_long_text_stops(box, n, ok):
    assert box("concepts.json", lambda c: c[0]["facts"].append("가" * n))["ok"] is ok


def test_line_breaks_do_not_hide_long_text(box):
    assert not box("concepts.json", lambda c: c[0]["facts"].append("\n".join(["가" * 50] * 5)))["ok"]


@pytest.mark.parametrize("text", ["00:01:02,500 --> 00:01:05,000", "[12:30] 안녕하세요", "MIT OCW 강의 내용"])
def test_transcript_marks_stop(box, text):
    assert not box("concepts.json", lambda c: c[0]["facts"].append(text))["ok"]


@pytest.mark.parametrize("name", ["lecture.srt", "slides.pdf", "lecture01.mp4", "transcript.txt"])
def test_source_files_stop_without_reading(box, name):
    (box.dir / name).write_bytes(b"\xff\xfe not readable")
    r = V.validate(box.dir)
    assert not r["ok"] and name in r["errors"][0] and not r["input_sha256"]


@pytest.mark.parametrize("url", ["https://ocw.mit.edu/x", "https://mit.edu/x", "https://www.youtube.com/@mitocw"])
def test_blocked_reference(box, url):
    assert not box("references.json", lambda r: r[0].update(url=url))["ok"]


def test_reference_count_schema_and_ids(box):
    assert not box("references.json", lambda r: r.__delitem__(slice(1, None)))["ok"]
    assert not box("concepts.json", lambda c: c[0].update(extra="x"))["ok"]
    assert not box("concepts.json", lambda c: c[1].update(id="C1"))["ok"]


def test_missing_file_and_unknown_claim(box):
    assert not box("references.json", lambda r: r[0]["used_for"].append("C9.F1"))["ok"]
    (box.dir / "references.json").unlink()
    assert not V.validate(box.dir)["ok"]


def test_single_source_needs_review(box):
    r = box("concepts.json", lambda c: c[0]["facts"].append("근거 없는 말"))
    assert r["ok"] and r["claims"]["C1.F4"]["status"] == V.REVIEW


def test_long_link_is_fine_but_prose_in_link_stops(box):
    assert box("references.json", lambda r: r[0].update(url="https://example.org/" + "a" * 250))["ok"]
    assert not box("references.json", lambda r: r[0].update(url="https://example.org/ " + "가나 " * 100))["ok"]
