"""Claude 로 새 대본을 쓴다. 인용문은 모델이 아니라 quotes.json 이 채운다."""
import json
import re
from collections import Counter
from difflib import SequenceMatcher

import anthropic
from pydantic import BaseModel

from .schema import SCRIPTS, Beat, SceneName, Script, check
from typing import Literal

SCENE_GUIDE = {
    "walk": "노을 언덕을 걷기. 시작, 여정, 오늘",
    "grow": "씨앗이 나무로 자람. 꾸준함, 변화, 성장",
    "rain": "비가 그치고 빛이 듦. 고난, 실수, 회복",
    "climb": "별을 향한 계단. 노력, 도전, 단계",
    "boat": "밤바다의 등불 배. 방향, 막막함, 중심 잡기",
    "desk": "밤 책상에서 읽고 쓰기. 실천, 기록, 계획",
    "stargaze": "별자리 잇기. 성찰, 꿈, 밤의 생각",
    "beach": "새벽 바닷가. 휴식, 비움, 혼자 있는 시간",
    "forest": "빛이 드는 숲길. 탐색, 선택, 길 찾기",
    "train": "노을 속 기차 창가. 지나간 일, 흐르는 시간, 추억",
    "library": "책이 떠오르는 도서관. 지식, 독서, 호기심",
    "snow": "눈 오는 밤거리와 발자국. 외로움, 버티기, 쌓이는 흔적",
    "mirror": "거울 속의 나. 자존감, 자기 이해, 어제의 나",
    "talk": "찻집에서 나누는 대화. 관계, 경청, 질문, 말",
    "clock": "거대한 시계 앞. 시간, 우선순위, 늦었다는 마음",
    "crowd": "지나가는 사람들 속의 나. 비교, 남의 시선, 나만의 속도",
    "balloon": "풍선을 놓아줌. 내려놓기, 용서, 자유",
}
TOPICS = {
    "자기계발": "습관, 시간, 실행처럼 오늘 바꿀 수 있는 행동",
    "깨달음": "관계, 감정, 후회처럼 살면서 뒤늦게 알게 되는 것",
    "배움": "공부, 독서, 질문, 실수에서 배우는 태도",
    "지식": "누구나 아는 일반 원리를 생활에 적용하는 법. 수치, 연구, 학자 이름은 쓰지 않는다",
    "성장": "느리지만 계속 나아지는 과정, 도전, 회복",
}
TOO_SIMILAR = .75

SYSTEM = """당신은 한국어 자기계발 쇼츠 채널의 작가입니다. 30~45초 분량의 내레이션 대본을 씁니다.

문체: 따뜻하고 담담한 존댓말. 짧은 문장. 소리 내어 읽었을 때 자연스러워야 합니다.
- 첫 beat(hook)는 시청자가 자기 이야기라고 느낄 한 문장(25자 안팎)입니다.
- [이야기형] 이어서 insight 2~3개, 오늘 바로 할 수 있는 구체적인 action 1개, 여운을 남기는 close 1개.
- [목록형] 이어서 item 4~6개, close 1개. item 은 "첫째," "둘째," "셋째," "넷째," "다섯째," "여섯째," 로 시작하고, 제목에는 개수를 "5가지"처럼 꼭 넣습니다. 추상적인 말 대신 눈에 그려지는 행동을 씁니다.
- 인용문이 아닌 beat 마다 핵심어 하나를 *별표* 로 감쌉니다. 별표는 어절 전체를 감쌉니다.
- beat 하나는 1~2문장, 전체 60자 이내.
- 책, 인물, 연구, 통계를 새로 지어내거나 인용하지 마세요. 인용구가 주어지면 그 문장은 자동으로 들어가니 다시 쓰지 말고, 그 뜻을 일상의 장면으로 풀어 주세요.
- 저작권: 모든 문장을 새로 씁니다. 책, 강연, 노래 가사, 드라마 대사, 광고 문구, 다른 영상의 문장을 옮기거나 살짝 바꿔 쓰지 마세요. 유명한 말처럼 들리면 다른 표현으로 바꾸세요. 책 제목, 작가 이름, 상표, 따옴표 인용도 쓰지 않습니다.
- 이미 만든 영상과 같은 전개나 비유를 반복하지 않고, 영상마다 새로운 장면과 관점을 하나 이상 담습니다.
- 의학적, 재정적 조언이나 성공을 보장하는 표현은 쓰지 않습니다.
- 제목은 25자 이내. 영상 내내 화면 위에 고정됩니다. 결과나 이유가 궁금해지게 쓰되, 본문이 지키지 못할 약속이나 특정 계층, 나이, 성별을 깎아내리는 말은 쓰지 않습니다.
- question 은 시청자가 댓글로 자기 경험을 답할 수 있는 한 문장 질문.

장면(scene) 고르기: 문장의 뜻이 그림으로 바로 보이는 장면을 고릅니다. 예를 들어 시간 이야기는 clock, 대화와 관계는 talk, 비교와 남의 시선은 crowd, 내려놓기는 balloon 입니다. 한 영상 안에서 같은 장면을 두 번 쓰지 않고, 인용 화면에 쓸 quote_scene 도 겹치지 않게 고르세요. 뜻이 비슷하게 맞는 장면이 여럿이면 최근에 덜 쓴 것을 고릅니다.
""" + "\n".join(f"- {k}: {v}" for k, v in SCENE_GUIDE.items())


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


def too_similar(beats, scripts):
    """예전 대본과 거의 같은 문장이 있으면 돌려준다."""
    old = [b.plain for s in scripts.values() for b in s.beats if b.role != "quote"]
    for b in beats:
        for o in old:
            if b.role != "quote" and SequenceMatcher(None, b.plain, o).ratio() > TOO_SIMILAR:
                return b.plain
    return None


def check_scenes(beats):
    twice = [k for k, v in Counter(b.scene for b in beats).items() if v > 1]
    if twice:
        raise ValueError(f"한 영상에서 같은 장면을 두 번 썼습니다: {', '.join(twice)}")


def write(quotes, scripts, cfg, tries=3):
    note = ""
    for left in range(tries - 1, -1, -1):
        try:
            return _draft(quotes, scripts, cfg, note)
        except ValueError as e:         # 규칙을 어긴 대본은 버리고 이유를 알려 다시 쓴다
            if not left:
                raise
            note = f"\n\n직전 대본은 다음 이유로 버려졌습니다. 고쳐서 새로 쓰세요: {str(e)[:300]}"


def _draft(quotes, scripts, cfg, note):
    used = Counter(s.quote_id for s in scripts.values())
    n = len(scripts) + 1
    # 덜 쓴 인용구부터 돌려 쓴다
    quote = None if n % cfg["insight_every"] == 0 else min(quotes.values(), key=lambda q: used[q.id])
    form = "목록형" if n % 2 else "이야기형"
    topic = list(TOPICS)[n % len(TOPICS)]
    ask = f"주제: {topic} ({TOPICS[topic]})\n형식: {form}\n" + (
        f"인용구: {quote.ko}\n출처: {quote.source} {quote.ref}\n이 문장을 중심으로 대본을 써 주세요." if quote
        else "인용구 없이, 이 주제로 대본을 써 주세요.")
    ask += "\n\n이미 만든 영상(주제와 표현이 겹치지 않게):\n" + "\n".join(
        f"- {s.title}: {s.beats[0].text}" for s in list(scripts.values())[-60:])
    recent = Counter(b.scene for s in list(scripts.values())[-5:] for b in s.beats)
    ask += "\n\n최근 5편의 장면 사용 횟수: " + ", ".join(f"{k} {recent[k]}" for k in SCENE_GUIDE) + note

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
    check_scenes(beats)
    if dup := too_similar(beats, scripts):
        raise ValueError(f"이미 만든 영상과 너무 비슷한 문장: {dup}")
    (SCRIPTS / f"{s.id}.json").write_text(json.dumps(s.model_dump(), ensure_ascii=False, indent=2), "utf-8")
    return s
