"""대본과 인용구 은행의 데이터 형식, 그리고 검증."""
import json
import re
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field, model_validator

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
SCRIPTS = CONTENT / "scripts"
SceneName = Literal["walk", "grow", "rain", "climb", "boat", "desk", "stargaze", "beach", "forest",
                    "train", "library", "snow", "mirror", "talk", "clock", "crowd", "balloon"]
CITATION = re.compile(r"[「」『』《》“”\"]")


class Quote(BaseModel):
    id: str
    ko: str
    source: str                     # 화면에 표시되는 출처
    original: str = Field(min_length=2)  # 설명란에 표시되는 원문. 우리말은 원문에서 직접 옮긴다
    ref: str                        # 장/절/쪽
    rights: Literal["public_domain"]     # 수익용 채널이라 저작권이 끝난 고전만 허용한다


class Beat(BaseModel):
    role: Literal["hook", "quote", "item", "insight", "action", "close"]
    text: str = Field(min_length=4, max_length=110)
    scene: SceneName

    @property
    def plain(self):
        """강조 표시(*핵심어*)를 뺀 문장. 음성과 설명란에 쓴다."""
        return self.text.replace("*", "")

    @model_validator(mode="after")
    def _marks(self):
        if self.text.count("*") % 2 or (self.role == "quote" and "*" in self.text):
            raise ValueError(f"강조 표시 *핵심어* 가 잘못됨: {self.text}")
        return self


ORDINALS = ["첫째", "둘째", "셋째", "넷째", "다섯째", "여섯째", "일곱째", "여덟째"]


class Script(BaseModel):
    id: str = Field(pattern=r"^[a-z0-9-]+$")
    quote_id: Optional[str] = None  # None 이면 '깨달음' 유형
    title: str = Field(min_length=4, max_length=60)
    summary: str
    question: str                   # 설명란에서 댓글을 부르는 질문
    mood: Literal["warm", "night", "hope"]
    tags: list[str]
    beats: list[Beat] = Field(min_length=4, max_length=11)


def load_quotes():
    items = [Quote(**q) for q in json.loads((CONTENT / "quotes.json").read_text("utf-8"))]
    out = {q.id: q for q in items}
    if len(out) != len(items):
        raise ValueError("quotes.json 에 중복 id 가 있습니다")
    return out


def check(script, quotes):
    """인용 문장이 은행의 문장과 글자 그대로 같은지 확인한다 (가짜 인용 방지)."""
    shown = [b.text for b in script.beats if b.role == "quote"]
    expected = [quotes[script.quote_id].ko] if script.quote_id else []
    if shown != expected:
        raise ValueError(f"{script.id}: 인용 문장이 quotes.json 과 다릅니다: {shown} != {expected}")
    for text in [script.title, script.summary, script.question] + [b.text for b in script.beats if b.role != "quote"]:
        if CITATION.search(text):
            raise ValueError(f"{script.id}: 인용 화면이 아닌 곳에 책 제목이나 따옴표 인용이 있습니다: {text}")
    if script.beats[0].role != "hook":
        raise ValueError(f"{script.id}: 첫 장면은 hook 이어야 합니다")
    items = [b.plain for b in script.beats if b.role == "item"]
    for word, text in zip(ORDINALS, items):
        if not text.startswith(word + ","):
            raise ValueError(f"{script.id}: 목록 순서가 어긋남: {text}")
    promised = re.search(r"(\d+)가지", script.title)
    if items and (not promised or int(promised[1]) != len(items)):
        raise ValueError(f"{script.id}: 제목의 개수와 목록 개수({len(items)})가 다릅니다")
    return script


def load_scripts(quotes=None):
    quotes = quotes or load_quotes()
    out = {}
    for path in sorted(SCRIPTS.glob("*.json")):
        s = check(Script(**json.loads(path.read_text("utf-8"))), quotes)
        if s.id in out:
            raise ValueError(f"중복 대본 id: {s.id}")
        out[s.id] = s
    return out


def load_config():
    return json.loads((ROOT / "config.json").read_text("utf-8"))
