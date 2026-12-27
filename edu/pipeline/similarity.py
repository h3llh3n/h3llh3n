"""Step 7. 유사도 게이트.

original_notes_hash.json 이 있으면 {"n": 5, "ngram_sha256": [...], "example_sha256": [...]} 형식의 해시만 비교한다.
없으면 검사한 척하지 않고 '검사 안 함' 으로 적고, 사람이 비유와 예시를 확인해야 업로드할 수 있다.
"""
import json

from .common import BUILD, INPUT, ROOT, VIDEO, load, norm, now, save, sha, sha_json, stop

LIMIT = .05


def subject(script):
    """사람이 확인하는 대상. 내용이 바뀌면 확인도 다시 받아야 한다."""
    return sha_json({"metaphors": script["metaphors"], "examples": script["examples"],
                     "segments": [s["sentences"] for s in script["segments"]]})


def approval(script):
    p = ROOT / "approvals" / f"{VIDEO}.json"
    a = json.loads(p.read_text("utf-8")) if p.exists() else {}
    return a if a.get("subject_sha256") == subject(script) else None


def standing():
    """운영자가 자동 업로드를 지시한 기록. 개별 확인과는 다르므로 보고서에 구분해 적는다."""
    p = ROOT / "approvals" / "auto.json"
    return json.loads(p.read_text("utf-8")) if p.exists() else None


def compare(script, h):
    n, grams, ex = h["n"], set(h["ngram_sha256"]), set(h.get("example_sha256", []))
    lines = [(s["scene_id"], x) for s in script["segments"] for x in s["sentences"]]
    hit = []
    for sid, x in lines:
        w = x.split()
        if any(sha(norm("".join(w[i:i + n]))) in grams for i in range(max(1, len(w) - n + 1))):
            hit.append([sid, x])
    same = [x for x in [*script["metaphors"].values(), *script["examples"]] if sha(norm(x)) in ex]
    return {"checked": True, "overlap": len(hit) / len(lines), "hits": hit, "same_examples": same}


def run():
    script, p = load("script.json"), INPUT / "original_notes_hash.json"
    r = compare(script, json.loads(p.read_text("utf-8"))) if p.exists() else {"checked": False, "overlap": None, "hits": [], "same_examples": []}
    a = approval(script)
    s = standing()
    human = f"확인함 ({a['at']})" if a else f"**개별 확인 안 함**. 운영자의 자동 업로드 지시에 따름 ({s['at']}), 공개 전까지 비공개로 검토 가능" if s else "**대기 중** (업로드 차단)"
    ok = not r["checked"] or (r["overlap"] <= LIMIT and not r["same_examples"])
    r |= {"limit": LIMIT, "human_approved": bool(a), "standing_instruction": bool(s), "subject_sha256": subject(script), "ok": ok, "at": now()}
    save("similarity.json", r)
    md = ["# 유사도 보고서", "",
          "| 검사 | 기준 | 결과 |", "|---|---|---|",
          f"| 문장 n-gram 겹침 | {LIMIT:.0%} 이하 | " + (f"{r['overlap']:.1%}" if r["checked"] else "**검사 안 함** (원문과 해시를 입력받지 않음)") + " |",
          "| 비유·예시 중복 | 0건 | " + (f"{len(r['same_examples'])}건" if r["checked"] else "**자동 검사 안 함**, 사람이 확인") + " |",
          f"| 사람 확인 | 개별 확인 또는 자동 업로드 지시 | {human} |", "",
          "원본 강의의 영상, 자막, 자료, 목차는 제작 과정에서 열거나 입력받지 않았다. 그래서 원본과 겹치지 않는다고 단정할 수는 없다.", "",
          "## 비유", *[f"- {k}: {v}" for k, v in script["metaphors"].items()], "", "## 예시", *[f"- {x}" for x in script["examples"]], "",
          "## 재작성 이력", *([f"- 재작성 필요 {s}: {x}" for s, x in r["hits"]] or ["- 없음"]), ""]
    (BUILD / "similarity_report.md").write_text("\n".join(md), "utf-8")
    stop([] if ok else ["기준 초과. similarity_report.md 의 장면을 다시 쓰세요"], "7 유사도")
    return "기준 통과" if r["checked"] else "해시 없음: 검사 안 함으로 기록, 사람 확인 " + ("완료" if a else "자동 지시" if s else "대기")
