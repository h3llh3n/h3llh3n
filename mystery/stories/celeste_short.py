"""메리 셀레스트호 쇼츠(영어). 긴 영상의 그림을 세로로 다시 잡아 쓴다. 사실은 긴 영상과 같은 근거(docs/mystery-celeste.md)만 쓴다."""
LANG, LONG = "en", "celeste_en"
TOP = ("10 PEOPLE VANISHED", "The Mary Celeste, 1872")
SCENES = [
    ("ship", ["This ship was found drifting in the Atlantic."]),
    ("deck", ["*And no one was on board."]),
    ("cargo", ["Her cargo was still in the hold."]),
    ("food", ["There was plenty of food and water."]),
    ("people", ["The captain, his wife, their two-year-old daughter, and seven crewmen."]),
    ("gone", ["*All ten of them, gone."]),
    ("log", ["The last entry in the ship's log was nine days old."]),
    ("sword", ["A sword on board had reddish stains."]),
    ("rust", ["Was it blood? No. It was rust."]),
    ("lifeboat", ["But the lifeboat was missing."]),
    ("why", ["So why would ten people leave a ship that could still sail?"]),
    ("barrels", ["One clue was in the cargo: 1,701 barrels of alcohol."]),
    ("empty", ["And nine of them were empty."]),
    ("card", ["See the full story, on Mr. Mysterious."]),
]
# 장면: (긴 영상의 장면, 문장 번호, 그 문장에서 몇 초 뒤부터, 화면 중심 x 처음, 끝, 바탕 음악)
SHOTS = {
    "ship": ("open", 1, 0, 1090, 1040, "sea"), "deck": ("open", 4, .2, 960, 960, "sea"),
    "cargo": ("hold", 0, .6, 900, 1000, "case"), "food": ("cabin", 2, 0, 800, 960, "case"),
    "people": ("family", 1, 1.2, 900, 1000, "case"), "gone": ("family", 3, -.3, 965, 965, "case"),
    "log": ("log", 1, 1.2, 480, 640, "case"), "sword": ("court", 2, .9, 620, 1000, "case"), "rust": ("court", 4, -1.3, 1000, 1080, "case"),
    "lifeboat": ("boat", 0, .8, 700, 640, "sea"), "why": ("boat", 2, .2, 1000, 1400, "sea"),
    "barrels": ("hold", 1, .3, 960, 960, "case"), "empty": ("vapor", 2, 1.6, 860, 1060, "case"), "card": ("end", 0, 1, 960, 960, "sea"),
}
EVENTS = [("food", 0, 0, "creak"), ("sword", 0, 0, "hit"), ("barrels", 0, 0, "hit")]
MARK = {"lifeboat": "RECONSTRUCTION", "why": "RECONSTRUCTION"}
KO = ["이 배는 대서양을 떠다니는 채로 발견됐습니다.", "그리고 배에는 아무도 없었습니다.", "짐은 창고에 그대로 있었습니다.", "식량과 물도 넉넉했습니다.",
      "선장과 아내, 두 살배기 딸, 그리고 선원 일곱 명.", "열 명 모두 사라졌습니다.", "항해 기록은 아흐레 전에 끊겨 있었습니다.", "배에 있던 칼에는 붉은 얼룩이 있었습니다.",
      "피였을까요? 아니요. 녹이었습니다.", "하지만 구명정이 없었습니다.", "아직 항해할 수 있는 배를, 열 명은 왜 떠났을까요?", "단서 하나는 짐에 있었습니다. 알코올 1,701통.",
      "그중 아홉 통이 비어 있었습니다.", "전체 이야기는 Mr. Mysterious에서 보세요."]
