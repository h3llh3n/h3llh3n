"""Claude 로 새 대본을 쓴다. 인용문은 모델이 아니라 quotes.json 이 채운다."""
import json
import re
from collections import Counter

import anthropic
from pydantic import BaseModel

from .schema import SCRIPTS, Beat, SceneName, Script, check
from typing import Literal

SYSTEM = """당신은 한국어 자기계발 쇼츠 채널의 작가입니다. 30~45초 분량의 내레이션 대본을 씁니다.

문체: 따뜻하고 담담한 존댓말. 짧은 문장. 소리 내어 읽었을 때 자연스러워야 합니다.
- 첫 beat(hook)는 시청자가 자기 이야기라고 느낄 한 문장(25자 안팎)입니다.
- [이야기형] 이어서 insight 2~3개, 오늘 바로 할 수 있는 구체적인 action 1개, 여운을 남기는 close 1개.
- [목록형] 이어서 item 4~6개, close 1개. item 은 "첫째," "둘째," "셋째," "넷째," "다섯째," "여섯째," 로 시작하고, 제목에는 개수를 "5가지"처럼 꼭 넣습니다. 추상적인 말 대신 눈에 그려지는 행동을 씁니다.
- 인용문이 아닌 beat 마다 핵심어 하나를 *별표* 로 감쌉니다. 별표는 어절 전체를 감쌉니다.
- beat 하나는 1~2문장, 전체 60자 이내.
- 책, 인물, 연구, 통계를 새로 지어내거나 인용하지 마세요. 인용구가 주어지면 그 문장은 자동으로 들어가니 다시 쓰지 말고, 그 뜻을 일상의 장면으로 풀어 주세요.
- 의학적, 재정적 조언이나 성공을 보장하는 표현은 쓰지 않습니다.
- 제목은 25자 이내. 영상 내내 화면 위에 고정됩니다. 결과나 이유가 궁금해지게 쓰되, 본문이 지키지 못할 약속이나 특정 계층, 나이, 성별을 깎아내리는 말은 쓰지 않습니다.
- question 은 시청자가 댓글로 자기 경험을 답할 수 있는 한 문장 질문.

scene 선택지: walk(노을 언덕을 걷기: 시작, 여정), grow(씨앗이 나무로: 꾸준함), rain(비가 그치고 빛이 듦: 고난), climb(별을 향한 계단: 노력), boat(밤바다의 등불 배: 고독, 방향), desk(밤 책상의 독서: 배움, 실천), stargaze(별자리 잇기: 성찰). 연속된 beat 는 서로 다른 scene 을 쓰고, 인용 화면에 쓸 quote_scene 도 고르세요."""


class DraftBeat(BaseModel):
    role: Literal["hook", "item", "insight", "action", "close"]
    text: str
    scene: SceneName


class Draft(BaseModel):
    title: str
    summary: str
    question: str
    mood: Literal["warm", "night", "hope"]
    tags: list[str]
    quote_scene: SceneName
    beats: list[DraftBeat]


def write(quotes, scripts, cfg):
    used = Counter(s.quote_id for s in scripts.values())
    n = len(scripts) + 1
    # 덜 쓴 인용구부터 돌려 쓴다
    quote = None if n % cfg["insight_every"] == 0 else min(quotes.values(), key=lambda q: used[q.id])
    form = "목록형" if n % 2 else "이야기형"
    ask = f"형식: {form}\n" + (
        f"인용구: {quote.ko}\n출처: {quote.source} {quote.ref}\n이 문장을 중심으로 대본을 써 주세요." if quote
        else "인용구 없이, 인생에 대한 작은 깨달음 하나를 주제로 대본을 써 주세요.")
    ask += "\n\n이미 만든 영상(주제와 표현이 겹치지 않게):\n" + "\n".join(
        f"- {s.title}: {s.beats[0].text}" for s in list(scripts.values())[-60:])

    client = anthropic.Anthropic()
    r = client.beta.messages.parse(
        model=cfg["llm_model"], max_tokens=16000, system=SYSTEM,
        messages=[{"role": "user", "content": ask}], output_format=Draft,
        betas=["server-side-fallback-2026-07-01"], fallbacks="default")
    if r.stop_reason != "end_turn" or r.parsed_output is None:
        raise RuntimeError(f"대본 생성 실패: {r.stop_reason}")
    d = r.parsed_output
    beats = [Beat(**b.model_dump()) for b in d.beats]
    if quote:
        # 이야기형은 훅 바로 뒤, 목록형은 마무리 직전에 인용문을 넣는다
        at = len(beats) - 1 if any(b.role == "item" for b in beats) else 1
        beats.insert(at, Beat(role="quote", text=quote.ko, scene=d.quote_scene))
    num = 1 + max((int(m[1]) for s in scripts if (m := re.match(r"(\d+)-", s))), default=0)
    s = check(Script(id=f"{num:03d}-{quote.id if quote else 'insight'}", quote_id=quote and quote.id, title=d.title,
                     summary=d.summary, question=d.question, mood=d.mood, tags=d.tags, beats=beats), quotes)
    (SCRIPTS / f"{s.id}.json").write_text(json.dumps(s.model_dump(), ensure_ascii=False, indent=2), "utf-8")
    return s
