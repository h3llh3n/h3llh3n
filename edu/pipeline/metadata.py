"""Step 8. 제목, 설명, 태그, 참고자료, AI 음성 표기. 영어 제목과 설명도 함께 만든다."""
from . import schedule
from .common import INPUT, VIDEO, load, save, stop

WORDS = {
    "ko": ("정리", "초등 고학년(만 10~12세)을 위한 영상이에요.", "참고자료 (사실 확인용)",
           "내레이션은 AI 음성이고, 대본은 AI 의 도움을 받아 썼어요. 그림과 음악은 직접 만들었어요. 글꼴: Jua (SIL OFL)"),
    "en": ("Wrap-up", "Made for curious kids, ages 10 to 12. Korean narration with English subtitles.", "References (for fact-checking)",
           "The narration is AI-generated, and the script was written with AI assistance. Animation and music are original. Font: Jua (SIL OFL)"),
}


def describe(info, names, g, tags):
    """info: opening, summary, note / names: 개념 번호 → 이름 / g: 언어"""
    scenes, refs, (outro, who, ref, ai) = load("scenes.json"), load("references.json", INPUT), WORDS[g]
    used = sorted({int(r[1:]) for s in scenes for r in s["reference_ids"]})
    clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    ch = [f"0:00 {info['opening']}"] + [f"{clock(s['start'])} {names[s['concept_id']]}" for s in scenes if s["part"] == "question"] \
        + [f"{clock(s['start'])} {outro}" for s in scenes if s["part"] == "outro"]
    return "\n".join([info["summary"], who, "", *ch, "", ref, *[f"- {refs[i - 1]['title']}\n  {refs[i - 1]['url']}" for i in used], "",
                      info["note"], ai, "", " ".join("#" + t.replace(" ", "") for t in tags[:3])])


def run():
    script = load("script.json")
    info, en = script["info"], script.get("en")
    names = {c["id"]: c["name"] for c in load("concepts.json", INPUT)}
    ko = {"title": f"{script['title']} | {', '.join(names.values())}", "description": describe(info, names, "ko", info["tags"])}
    m = {"snippet": ko | {"tags": info["tags"] + ["쏘이지", "It's So Easy", "교육 애니메이션", "초등 교육"],
                          "categoryId": "27", "defaultLanguage": "ko", "defaultAudioLanguage": "ko"},
         "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": True, "containsSyntheticMedia": False}}
    texts = [ko]
    if en:
        n = dict(zip(names, en["names"], strict=True))
        texts.append({"title": f"{en['title']} | {', '.join(n.values())}", "description": describe(en, n, "en", ["LearnForKids", "KidsEducation", "ItsSoEasy"])})
        m["localizations"] = {"en": texts[1]}
    if at := schedule.publish_at(VIDEO):
        m["status"]["publishAt"] = at               # 이 시각에 YouTube 가 공개로 바꾼다
    stop([f"제목이나 설명이 YouTube 형식에 맞지 않음: {t['title']}" for t in texts
          if len(t["title"]) > 100 or len(t["description"].encode()) > 5000 or set("<>") & set(t["description"] + t["title"])], "8 메타데이터")
    save("metadata.json", m)
    return ko["title"]
