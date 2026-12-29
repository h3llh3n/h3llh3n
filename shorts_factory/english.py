"""쇼츠를 영어로 만든다. 한국어 대본은 그대로 두고 content/en/<id>.txt 에 영어를 적는다.

[lines] 순서: 소개, 질문, 문장들(*강조* 표시 포함), 인용 출처
"""
import bilingual

from . import schema

DIR = schema.CONTENT / "en"
TAGS = ["stoicism", "philosophy", "self improvement", "ancient wisdom", "motivation"]


def english_file(name):
    return DIR / f"{name}.txt"


def source(name, scripts=None):
    quotes = schema.load_quotes()
    s = (scripts or schema.load_scripts(quotes))[name]
    return bilingual.texts([s.summary, s.question, [b.text for b in s.beats], quotes[s.quote_id].source if s.quote_id else ""])


def film(script, quotes):
    """(영어 대본, 문장별 한국어, 인용 출처)"""
    t, en = bilingual.table(english_file(script.id), source(script.id, {script.id: script}))
    beats = [b.model_copy(update={"text": t[b.text]}) for b in script.beats]
    for b in beats:
        schema.Beat._marks(b)
    if len(en["title"]) > 60:
        raise ValueError(f"{script.id}: 영어 제목이 깁니다")
    out = script.model_copy(update=dict(title=en["title"], summary=t[script.summary], question=t[script.question], tags=en["tags"], beats=beats))
    return out, [b.plain for b in script.beats], t[quotes[script.quote_id].source] if script.quote_id else ""
