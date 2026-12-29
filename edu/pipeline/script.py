"""Step 2. 대본.

초안(edu/drafts)을 검사해 script.json 으로 확정한다. ANTHROPIC_API_KEY 가 있으면 --generate 로 초안을 새로 쓸 수 있다.
"""
import json
import os
import re
import sys

from .common import FONT, INPUT, ROOT, VIDEO, load, save, stop

PROMPT_VERSION = "edu-script-1"
PARTS = ["question", "metaphor", "explain", "quiz"]
MAX_CHARS = 25
MAX_EN = 80                         # 영어 자막 한 문장
NO_ENGLISH = {"snack-price", "bank-interest", "ship-float", "socrates-ask"}      # 영어 자막을 넣기로 하기 전에 만든 영상


def check(d, val):
    from fontTools.ttLib import TTFont
    e, seg = [], d["segments"]
    glyphs = TTFont(FONT).getBestCmap()
    concepts = list(dict.fromkeys(k.split(".")[0] for k in val["claims"]))
    for c in concepts:
        parts = [s["part"] for s in seg if s["concept_id"] == c and s["part"] in PARTS]
        if parts != PARTS:
            e.append(f"{c}: 구성이 질문→비유→설명→퀴즈가 아님 {parts}")
    ids = [s["scene_id"] for s in seg]
    if len(set(ids)) != len(ids):
        e.append("scene_id 중복")
    for s in seg:
        for x in s["sentences"]:
            if len(x) > MAX_CHARS:
                e.append(f"{s['scene_id']}: {len(x)}자 문장 '{x}'")
            if bad := [ch for ch in x if ch != " " and ord(ch) not in glyphs]:
                e.append(f"{s['scene_id']}: 글꼴에 없는 글자 {bad}")
        if d["id"] not in NO_ENGLISH:
            if len(s.get("en", [])) != len(s["sentences"]):
                e.append(f"{s['scene_id']}: 영어 자막 수가 문장 수와 다름")
            e += [f"{s['scene_id']}: 영어 자막에 한글이 있거나 너무 긺 '{x}'" for x in s.get("en", []) if re.search("[가-힣]", x) or len(x) > MAX_EN]
        for k in s["claims"]:
            if k not in val["claims"]:
                e.append(f"{s['scene_id']}: 없는 근거 {k}")
        if not s["claims"]:
            e.append(f"{s['scene_id']}: 근거 없음")
    if d["id"] not in NO_ENGLISH:
        e += [f"영어 정보 없음: en.{k}" for k in ("title", "opening", "summary", "note", "names") if not d.get("en", {}).get(k)]
    m = d["metaphors"]
    if len(set(m.values())) != len(m):
        e.append("같은 비유를 두 용어에 씀")
    for p in sorted((ROOT / "drafts").glob("*.json")):
        o = json.loads(p.read_text("utf-8"))
        if o["id"] != d["id"]:
            e += [f"{o['id']} 영상과 같은 비유: {x}" for x in set(m.values()) & set(o["metaphors"].values())]
            e += [f"{o['id']} 영상과 같은 예시: {x}" for x in set(d["examples"]) & set(o["examples"])]
    said = " ".join(x for s in seg if s["part"] == "metaphor" for x in s["sentences"])
    e += [f"비유 장면에 용어가 없음: {t}" for t in m if t not in said]
    lines = [x for s in seg for x in s["sentences"] if not "퀴즈" in x]
    e += [f"같은 문장 반복: {x}" for x in {x for x in lines if lines.count(x) > 1}]
    return e


def generate(concepts, style):
    """Claude 로 초안을 쓴다. 입력은 개념 목록과 스타일뿐이다."""
    import anthropic
    from pydantic import BaseModel

    class Term(BaseModel):
        term: str
        metaphor: str

    class Segment(BaseModel):
        scene_id: str
        concept_id: str
        part: str
        claims: list[str]
        motion: list[str]
        visual_description: str
        sentences: list[str]

    class Draft(BaseModel):
        title: str
        terms: list[Term]
        examples: list[str]
        segments: list[Segment]

    ask = ("만 10~12세용 3~5분 교육 영상 대본을 쓰세요. 아래 개념 목록만 근거로 쓰고 없는 사실은 넣지 마세요. "
           "강의나 책의 비유, 예시, 순서를 따라 하지 말고 새로 만드세요. 처음 intro 1개와 끝 outro 1개, 개념마다 "
           "question, metaphor, explain, quiz 를 이 순서로 1개씩. 문장은 공백 포함 25자 이내, 장면마다 5~7문장. "
           "전문용어마다 비유는 정확히 하나. claims 는 C1.definition, C1.formula, C1.F1 형식입니다.\n"
           + json.dumps({"concepts": concepts, "style": style}, ensure_ascii=False))
    r = anthropic.Anthropic().beta.messages.parse(
        model=load("config.json", ROOT.parent / "shorts_factory")["llm_model"], max_tokens=16000,
        messages=[{"role": "user", "content": ask}], output_format=Draft,
        betas=["server-side-fallback-2026-07-01"], fallbacks="default")
    if r.stop_reason != "end_turn" or r.parsed_output is None:
        raise RuntimeError(f"대본 생성 실패: {r.stop_reason}")
    d = r.parsed_output.model_dump()
    return {"id": VIDEO, "title": d["title"], "author": "Claude API", "metaphors": {t["term"]: t["metaphor"] for t in d["terms"]},
            "examples": d["examples"], "segments": d["segments"]}


def run():
    val, path = load("validation.json"), ROOT / "drafts" / f"{VIDEO}.json"
    if "--generate" in sys.argv:
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise SystemExit("ANTHROPIC_API_KEY 가 필요합니다")
        d = generate(load("concepts.json", INPUT), load("style.json", ROOT / "input"))
        path.write_text(json.dumps(d, ensure_ascii=False, indent=2), "utf-8")
    d = json.loads(path.read_text("utf-8"))
    stop(check(d, val), "2 대본")
    for s in d["segments"]:
        s["reference_ids"] = sorted({r for k in s["claims"] for r in val["claims"][k]["reference_ids"]}, key=lambda r: int(r[1:]))
        s["review"] = [k for k in s["claims"] if val["claims"][k]["status"] != "확인"]
    save("script.json", d | {"prompt_version": PROMPT_VERSION})
    return f"장면 {len(d['segments'])}개, 문장 {sum(len(s['sentences']) for s in d['segments'])}개, 모두 {MAX_CHARS}자 이내"
