"""디아틀로프 고개 쇼츠(영어). 긴 영상의 그림을 세로로 다시 잡아 쓴다. 사실은 docs/mystery-dyatlov.md 만 쓴다."""
LANG, LONG = "en", "dyatlov_en"
TOP = ("CUT FROM THE INSIDE", "The Dyatlov Pass, 1959")
SCENES = [
    ("tent", ["In 1959, searchers found this tent on a frozen mountain."]),
    ("cut", ["*It had been cut open, from the inside."]),
    ("shoes", ["The hikers' shoes were still there."]),
    ("prints", ["But footprints led down, toward the forest."]),
    ("bare", ["*Some of them were barefoot."]),
    ("night", ["Nine people had left that tent, on a freezing night."]),
    ("cedar", ["The first two were found under a tree, by a small fire."]),
    ("cold", ["Six of the nine had died of the cold."]),
    ("force", ["But three had terrible injuries, like in a car crash."]),
    ("slab", ["Was it an avalanche? In 2021, scientists said it was possible."]),
    ("open", ["But they could not explain everything."]),
    ("card", ["See the full story, on Mr. Mysterious."]),
]
# 장면: (긴 영상의 장면, 문장 번호, 그 문장에서 몇 초 뒤부터, 화면 중심 x 처음, 끝, 바탕 음악)
SHOTS = {
    "tent": ("open", 1, 0, 1230, 1160, "sea"), "cut": ("open", 4, .1, 900, 960, "sea"), "shoes": ("open", 3, .7, 760, 1100, "case"),
    "prints": ("tracks", 0, .8, 860, 1060, "case"), "bare": ("tracks", 3, .3, 965, 965, "case"), "night": ("camp", 4, 1, 700, 560, "sea"),
    "cedar": ("cedar", 2, .4, 900, 980, "sea"), "cold": ("medical", 1, .3, 700, 860, "court"), "force": ("medical", 4, .1, 960, 960, "court"),
    "slab": ("model", 4, -.4, 780, 960, "case"), "open": ("doubt", 4, .6, 960, 1020, "sea"), "card": ("end", 0, 1, 960, 960, "tale"),
}
MARK = {"slab": "MODEL · NOT TO SCALE"}
EVENTS = [("cut", 0, 0, "rip"), ("force", 0, 0, "hit"), ("slab", 0, .8, "rumble")]
KO = ["1959년, 수색대가 얼어붙은 산에서 이 천막을 찾았습니다.", "천막은 안쪽에서 찢겨 있었습니다.", "신발은 그대로 남아 있었습니다.", "하지만 발자국은 숲으로 이어져 있었습니다.",
      "맨발인 사람도 있었습니다.", "몹시 추운 밤에 아홉 명이 그 천막을 떠났습니다.", "처음 두 사람은 나무 아래, 작은 모닥불 곁에서 발견됐습니다.", "아홉 명 중 여섯 명은 추위로 숨졌습니다.",
      "하지만 세 명은 자동차 사고를 당한 듯 심하게 다쳤습니다.", "눈사태였을까요? 2021년, 과학자들은 그럴 수 있다고 했습니다.", "하지만 모든 것을 설명하지는 못했습니다.", "전체 이야기는 Mr. Mysterious에서 보세요."]
