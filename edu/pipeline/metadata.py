"""Step 8. 제목, 설명, 태그, 참고자료, AI 음성 표기."""
from . import schedule
from .common import INPUT, VIDEO, load, save, stop


def run():
    script, scenes, refs = load("script.json"), load("scenes.json"), load("references.json", INPUT)
    info = script["info"]
    names = {c["id"]: c["name"] for c in load("concepts.json", INPUT)}
    used = sorted({int(r[1:]) for s in scenes for r in s["reference_ids"]})
    clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    ch = [f"0:00 {info['opening']}"] + [f"{clock(s['start'])} {names[s['concept_id']]}" for s in scenes if s["part"] == "question"] \
        + [f"{clock(s['start'])} 정리" for s in scenes if s["part"] == "outro"]
    desc = "\n".join([info["summary"],
                      "초등 고학년(만 10~12세)을 위한 영상이에요.", "", *ch, "", "참고자료 (사실 확인용)",
                      *[f"- {refs[i - 1]['title']}\n  {refs[i - 1]['url']}" for i in used], "",
                      info["note"],
                      "내레이션은 AI 음성이고, 대본은 AI 의 도움을 받아 썼어요. 그림과 음악은 직접 만들었어요. 글꼴: Jua (SIL OFL)", "",
                      " ".join("#" + t.replace(" ", "") for t in info["tags"][:3])])
    m = {"snippet": {"title": f"{script['title']} | {', '.join(names.values())}", "description": desc,
                     "tags": info["tags"] + ["쏘이지", "It's So Easy", "교육 애니메이션", "초등 교육"],
                     "categoryId": "27", "defaultLanguage": "ko", "defaultAudioLanguage": "ko"},
         "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": True, "containsSyntheticMedia": False}}
    if at := schedule.publish_at(VIDEO):
        m["status"]["publishAt"] = at               # 이 시각에 YouTube 가 공개로 바꾼다
    e = []
    if len(m["snippet"]["title"]) > 100 or len(desc.encode()) > 5000 or set("<>") & set(desc + m["snippet"]["title"]):
        e.append("제목이나 설명이 YouTube 형식에 맞지 않음")
    stop(e, "8 메타데이터")
    save("metadata.json", m)
    return m["snippet"]["title"]
