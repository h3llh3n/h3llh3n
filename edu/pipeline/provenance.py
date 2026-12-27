"""증빙: 무엇으로, 언제, 어떻게 만들었는지."""
from .common import BUILD, ROOT, load, now, save, sha


def run():
    script = load("script.json")
    save("provenance.json", {
        "at": now(), "video": script["id"],
        "input_sha256": {p.name: sha(p.read_bytes()) for p in sorted((ROOT / "input").glob("*.json"))},
        "script": {"author": script["author"], "prompt_version": script["prompt_version"],
                   "model": "Claude (대화형 세션에서 작성, API 호출 없음)" if "대화" in script["author"] else load("config.json", ROOT.parent / "shorts_factory")["llm_model"],
                   "concepts": "운영자의 요청으로 AI 가 초안을 쓰고 운영자가 확정함"},
        "voice": load("voice.json"), "renderer": "Manim Community 0.22.1",
        "references": load("references.json", ROOT / "input"),
        "reference_check": "검색 결과 발췌로 확인. 원문 페이지는 직접 열지 못함",
        "claims": load("validation.json")["claims"], "assets_log": load("assets_log.json"),
        "similarity": load("similarity.json"), "original_material_used": False,
        "final_sha256": sha((BUILD / "final.mp4").read_bytes())})
    return "저장"
