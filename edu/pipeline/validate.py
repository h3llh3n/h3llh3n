"""Step 1. 입력 검증기.

python -m edu.pipeline.validate [입력 폴더] [산출물 폴더]
오류가 하나라도 있으면 종료 코드 1 로 멈추고 다음 단계로 넘어가지 않는다.
"""
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from pydantic import BaseModel, ConfigDict, Field, TypeAdapter, ValidationError

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {"concepts.json", "references.json"}
STYLE = ROOT / "input" / "style.json"             # 모든 영상이 함께 쓴다
OPTIONAL = {"original_notes_hash.json"}
MAX_RUN = 200                                   # 이 길이 이상 이어진 글은 원본 대본으로 의심한다
MIN_REFS = 2
REVIEW = "[검토 필요]"
BLOCKED = ("mit.edu", "youtube.com", "youtu.be")
BLOCKED_TEXT = re.compile(r"mit\s*ocw|opencourseware|mitocw", re.I)
TIMECODE = re.compile(r"\d{1,2}:\d{2}(:\d{2})?[.,]\d{3}|-->|^\s*\[?\d{1,2}:\d{2}(:\d{2})?\]?\s+\S", re.M)


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Concept(Strict):
    id: str = Field(pattern=r"^C\d+$")
    name: str = Field(min_length=1)
    definition: str = Field(min_length=1)
    formula: str
    facts: list[str] = Field(min_length=1)


class Reference(Strict):
    title: str = Field(min_length=1)
    url: str = Field(pattern=r"^https://")
    license: str = Field(min_length=1)
    used_for: list[str] = Field(min_length=1)    # 확인한 항목: C1.definition, C1.formula, C1.F1 ...


class Style(Strict):
    channel: str
    audience: str
    character: dict[str, str] = Field(min_length=1)
    colors: dict[str, str] = Field(min_length=1)
    tone: str = Field(min_length=1)


SCHEMAS = {"concepts.json": TypeAdapter(list[Concept]), "references.json": TypeAdapter(list[Reference]),
           "style.json": TypeAdapter(Style)}


def strings(node, path=""):
    if isinstance(node, str):
        yield path, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from strings(v, f"{path}.{k}" if path else k)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from strings(v, f"{path}[{i}]")


def claims(concepts):
    """확인해야 할 항목과 내용: {'C1.definition': ..., 'C1.F1': ...}"""
    out = {}
    for c in concepts:
        out[f"{c.id}.definition"] = c.definition
        if c.formula:
            out[f"{c.id}.formula"] = c.formula
        out |= {f"{c.id}.F{i}": f for i, f in enumerate(c.facts, 1)}
    return out


def blocked_host(url):
    host = (urlparse(url).hostname or "").lower()
    return any(host == b or host.endswith("." + b) for b in BLOCKED)


def validate(folder):
    folder, errors, data, hashes = Path(folder), [], {}, {}
    present = {p.name: p for p in sorted(folder.iterdir())} if folder.is_dir() else {}
    # 허용한 파일만: 자막, 슬라이드, 영상 같은 원본 자료는 열어 보지도 않고 멈춘다
    errors += [f"허용되지 않은 입력: {n} (열지 않고 중단)" for n in present if n not in REQUIRED | OPTIONAL]
    errors += [f"필수 입력 없음: {n}" for n in sorted(REQUIRED - present.keys())]
    if errors:
        return result(errors, [], {}, {})
    for name, path in (present | {"style.json": STYLE}).items():
        raw = path.read_bytes()
        hashes[name] = hashlib.sha256(raw).hexdigest()
        try:
            node = json.loads(raw)
        except ValueError as e:
            errors.append(f"{name}: JSON 형식 오류 ({e})")
            continue
        for where, text in strings(node):
            run = max((len(re.sub(r"\s+", " ", p).strip()) for p in re.split(r"\n\s*\n", text)), default=0)
            link = name == "references.json" and where.endswith(".url") and not re.search(r"\s", text)
            if run >= MAX_RUN and not link:             # 띄어쓰기 없는 웹 주소는 글이 아니다
                errors.append(f"{name} {where}: {run}자가 이어진 글. 원본 대본으로 의심되어 중단")
            if TIMECODE.search(text):
                errors.append(f"{name} {where}: 자막 시간 표시가 있어 중단")
            if BLOCKED_TEXT.search(text):
                errors.append(f"{name} {where}: MIT OCW 자료 언급이 있어 중단")
        if name in SCHEMAS:
            try:
                data[name] = SCHEMAS[name].validate_python(node)
            except ValidationError as e:
                errors += [f"{name} {'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors()]
    concepts, refs = data.get("concepts.json", []), data.get("references.json", [])
    if "concepts.json" in data:
        if not concepts:
            errors.append("concepts.json: 개념이 없음")
        ids = [c.id for c in concepts]
        errors += [f"concepts.json: id 중복 {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    if "references.json" in data:
        if len({r.url for r in refs}) < MIN_REFS:
            errors.append(f"references.json: 서로 다른 참고자료가 {MIN_REFS}개 이상 필요")
        errors += [f"references.json: 사용할 수 없는 출처 {r.url}" for r in refs if blocked_host(r.url)]
    known, support = claims(concepts), {}
    for i, r in enumerate(refs, 1):
        for key in r.used_for:
            if key not in known:
                errors.append(f"references.json R{i}: 없는 항목 {key}")
            else:
                support.setdefault(key, set()).add(f"R{i}")
    checked = {k: {"text": t, "reference_ids": sorted(support.get(k, ())),
                   "status": "확인" if len(support.get(k, ())) >= MIN_REFS and REVIEW not in t else REVIEW}
               for k, t in known.items()}
    warnings = [f"{k}: 참고자료가 {MIN_REFS}개 미만이거나 검토 표시가 있음 {REVIEW}" for k, v in checked.items()
                if v["status"] == REVIEW]
    if "original_notes_hash.json" not in present:
        warnings.append("original_notes_hash.json 없음: 유사도 n-gram 검사는 '검사 안 함'으로 기록하고 사람이 확인해야 함")
    return result(errors, warnings, checked, hashes)


def result(errors, warnings, checked, hashes):
    return {"step": 1, "ok": not errors, "errors": errors, "warnings": warnings, "claims": checked,
            "input_sha256": hashes, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "input" / (os.environ.get("EDU_VIDEO") or "snack-price")
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / folder.name
    r = validate(folder)
    out.mkdir(parents=True, exist_ok=True)
    (out / "validation.json").write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", "utf-8")
    for x in r["errors"]:
        print("오류:", x)
    for x in r["warnings"]:
        print("주의:", x)
    n = sum(c["status"] == "확인" for c in r["claims"].values())
    print(f"{'통과' if r['ok'] else '중단'}: 확인 {n}/{len(r['claims'])}개, 결과 {out / 'validation.json'}")
    raise SystemExit(0 if r["ok"] else 1)


if __name__ == "__main__":
    main()
