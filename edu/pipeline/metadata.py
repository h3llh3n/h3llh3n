"""Step 8. 제목, 설명, 태그, 참고자료, AI 음성 표기."""
from .common import ROOT, load, save, stop


def run():
    script, scenes, refs = load("script.json"), load("scenes.json"), load("references.json", ROOT / "input")
    names = {c["id"]: c["name"] for c in load("concepts.json", ROOT / "input")}
    used = sorted({int(r[1:]) for s in scenes for r in s["reference_ids"]})
    clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    ch = ["0:00 과자 값의 비밀"] + [f"{clock(s['start'])} {names[s['concept_id']]}" for s in scenes if s["part"] == "question"] \
        + [f"{clock(s['start'])} 정리" for s in scenes if s["part"] == "outro"]
    desc = "\n".join(["과자 값은 왜 자꾸 오를까요? 부엉이 쏘쏘와 함께 수요와 공급, 물가, 인플레이션을 쉽게 알아봐요.",
                      "초등 고학년(만 10~12세)을 위한 영상이에요.", "", *ch, "", "참고자료 (사실 확인용)",
                      *[f"- {refs[i - 1]['title']}\n  {refs[i - 1]['url']}" for i in used], "",
                      "영상 속 과자 가격과 숫자 문제는 설명을 위해 만든 예시예요.",
                      "내레이션은 AI 음성이고, 대본은 AI 의 도움을 받아 썼어요. 그림과 음악은 직접 만들었어요. 글꼴: Jua (SIL OFL)", "",
                      "#경제교육 #초등경제 #인플레이션"])
    m = {"snippet": {"title": f"{script['title']} | 수요와 공급, 물가, 인플레이션", "description": desc,
                     "tags": ["초등 경제", "어린이 경제교육", "수요와 공급", "물가", "인플레이션", "쏘이지", "It's So Easy", "교육 애니메이션"],
                     "categoryId": "27", "defaultLanguage": "ko", "defaultAudioLanguage": "ko"},
         "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": True, "containsSyntheticMedia": False}}
    e = []
    if len(m["snippet"]["title"]) > 100 or len(desc.encode()) > 5000 or set("<>") & set(desc + m["snippet"]["title"]):
        e.append("제목이나 설명이 YouTube 형식에 맞지 않음")
    stop(e, "8 메타데이터")
    save("metadata.json", m)
    return m["snippet"]["title"]
