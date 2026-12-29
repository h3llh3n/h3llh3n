"""중동, 아시아, 북미, 유럽 편에 나오는 인물, 모자, 갑옷, 소품. people.py 가 불러 쓴다."""
import math

from .ink import INK, curve, mix, oval

BLUE, RED, WHITE, GOLD, GREY = "#34507e", "#b8453a", "#f1ead8", "#d8a843", "#8f8c84"
STEEL, BUFF, HANJI = "#a9b0b4", "#e0c48e", "#f3ecd9"

WHO = {
    # 중동
    "saladin": dict(kind="robe", coat="#c79a3f", trim="#7a4a2a", legs=WHITE, hair="side", hairc="#3a2d26", hat="turban", hatc=WHITE, nose=18, beard="#3a2d26", stole="#8a4a3a"),
    "saladin_old": dict(kind="robe", coat="#8a7a5a", trim="#5a4632", legs=WHITE, hair="side", hairc="#8b857b", hat="turban", hatc=WHITE, nose=18, beard="#a8a298"),
    "yusuf": dict(kind="robe", coat="#6f9a94", trim="#466a66", legs=WHITE, hair="short", hairc="#2f2622", hat="turban", hatc="#e6d3a2", nose=14, size=.9),
    "emir": dict(kind="robe", coat="#4f7a70", trim=GOLD, legs=WHITE, hair="side", hairc="#2f2622", hat="turban", hatc="#d9b45a", nose=21, beard="#2f2622"),
    "ayyubid": dict(kind="great", coat="#d0a24a", under="#6d6a64", trim="#7a4a2a", legs="#7a5a42", boots=True, hair="side", hairc="#2f2622", hat="spike", nose=17, beard="#2f2622", rope=True),
    "guy": dict(kind="plate", coat="#efe6d0", cross=GOLD, trim=GREY, legs=GREY, boots=True, hair="long", hairc="#a87a44", hat="crown", nose=15),
    "raynald": dict(kind="plate", coat="#8a3f3a", trim=GREY, legs=GREY, boots=True, hair="side", hairc="#8b857b", nose=23, beard="#8b857b"),
    "crusader": dict(kind="plate", coat=WHITE, cross=RED, trim=GREY, legs=GREY, boots=True, hair="side", hairc="#8a6a44", hat="nasal", nose=17),
    "balian": dict(kind="plate", coat="#5c7ba6", cross=WHITE, trim=GREY, legs=GREY, boots=True, hair="side", hairc="#5a4232", nose=19, beard="#5a4232"),
    "richard": dict(kind="plate", coat="#b8453a", cross=GOLD, trim=GREY, legs=GREY, boots=True, hair="long", hairc="#b5683a", hat="crown", nose=16, beard="#b5683a", size=1.06),
    "towns": dict(kind="dress", coat="#9a7f9a", trim=INK, legs=WHITE, hair="side", hairc="#5a4232", hat="veil", hatc="#e9dcc0", nose=13, size=.93),
    "townm": dict(kind="great", coat="#8f7a55", legs="#6f6152", boots=True, hair="side", hairc="#8b857b", nose=20, beard="#a8a298", rope=True, size=.96),
    # 조선
    "yi": dict(kind="great", coat="#9c3b35", under="#d8a843", trim=GOLD, legs="#4a4643", boots=True, studs=GOLD, hair="side", hairc="#2f2622", hat="yihelm", nose=13, beard="#3a302b", scarf="#3f5f7a"),
    "yi_plain": dict(kind="robe", coat=HANJI, trim="#8a8478", legs=WHITE, hair="topknot", hairc="#4a423d", nose=13, beard="#5a514b", sash="#6d6a64"),
    "yi_young": dict(kind="great", coat="#4f6f8a", under=HANJI, trim=HANJI, legs=WHITE, boots=True, hair="topknot", hairc="#2f2622", nose=13, rope=True),
    "captain": dict(kind="great", coat="#3f5f7a", under="#d8a843", trim=GOLD, legs="#4a4643", boots=True, studs="#d9d2c0", hair="side", hairc="#2f2622", hat="yihelm", nose=16, beard="#2f2622"),
    "sailor": dict(kind="great", coat="#e6dcc4", under="#3f5f7a", trim="#3f5f7a", legs=WHITE, hair="side", hairc="#2f2622", hat="jeonrip", nose=15, rope=True),
    "seonjo": dict(kind="robe", coat="#a8332f", trim=GOLD, legs=WHITE, hair="side", hairc="#2f2622", hat="ikseon", nose=13, beard="#2f2622", star=True),
    "official": dict(kind="robe", coat="#4a6a5a", trim="#2f2c2b", legs=WHITE, hair="side", hairc="#2f2622", hat="samo", nose=17, beard="#4a423d", star=True),
    "mother": dict(kind="dress", coat="#d9cfb8", trim="#7a8f94", legs=WHITE, hair="bun", hairc="#c9c4ba", nose=11, size=.88),
    "folk": dict(kind="great", coat=HANJI, under="#cfc4a8", trim="#cfc4a8", legs=WHITE, hair="topknot", hairc="#2f2622", nose=15, rope=True),
    "folkw": dict(kind="dress", coat="#8fa27a", trim=HANJI, legs=WHITE, hair="bun", hairc="#2f2622", nose=11, apron=True, size=.92),
    "wako": dict(kind="great", coat="#4a4a5c", under="#8a3f3a", trim="#8a3f3a", legs="#3a3a44", hair="side", hairc="#2f2622", hat="jingasa", nose=15),
    # 북미
    "washington": dict(kind="tail", coat="#34507e", trim=BUFF, legs=BUFF, boots=True, hair="side", hairc="#cfc8b8", hat="tricorne", nose=20, collar=BUFF, epaul=True, size=1.1),
    "washington_bare": dict(kind="tail", coat="#34507e", trim=BUFF, legs=BUFF, boots=True, hair="queue", hairc="#d9d3c6", nose=20, collar=BUFF, epaul=True, size=1.1),
    "washington_specs": dict(kind="tail", coat="#34507e", trim=BUFF, legs=BUFF, boots=True, hair="queue", hairc="#d9d3c6", nose=20, collar=BUFF, epaul=True, glasses=True, size=1.1),
    "washington_civil": dict(kind="tail", coat="#6b5a48", trim="#4a3d32", legs="#e6dcc4", boots=True, hair="queue", hairc="#e4e0d6", nose=20, size=1.1),
    "george": dict(kind="tail", coat="#8a6a44", trim=INK, legs="#e6dcc4", boots=True, hair="queue", hairc="#8a5a36", nose=17, size=1.02),
    "continental": dict(kind="tail", coat="#4a6490", trim=RED, legs="#e6dcc4", gaiter=True, hair="side", hairc="#5a4232", hat="tricorne", nose=17, belts=True),
    "barefoot": dict(kind="great", coat="#85796a", legs="#8a7f70", hair="side", hairc="#5a4232", hat="tricorne", nose=17, scarf="#94604f", beard="#6b5a4c"),
    "officer": dict(kind="tail", coat="#3d4c70", trim=GOLD, legs=WHITE, boots=True, hair="queue", hairc="#8a7a66", nose=18, epaul=True),
    "redcoat": dict(kind="tail", coat="#b8453a", trim=WHITE, legs=WHITE, gaiter=True, hair="side", hairc="#e4e0d6", hat="tricorne", nose=21, belts=True),
    "delegate": dict(kind="tail", coat="#7a5a4a", trim=INK, legs="#cfc8b6", hair="queue", hairc="#d9d3c6", nose=22, fat=9),
    "delegate2": dict(kind="tail", coat="#5f7a6a", trim=INK, legs="#cfc8b6", hair="queue", hairc="#8a6a44", nose=16),
    "martha": dict(kind="dress", coat="#b9a0a8", trim=WHITE, legs=WHITE, hair="bun", hairc="#d9d3c6", hat="veil", hatc=WHITE, nose=12, size=.88),
    "worker": dict(kind="great", coat="#a89878", under="#6d6455", legs="#6f6152", hair="short", hairc="#2a2320", skin="#8a5f45", nose=13),
    "workerw": dict(kind="dress", coat="#7f8a94", trim=INK, legs=WHITE, hair="bun", hairc="#2a2320", hat="veil", hatc="#d9b98a", skin="#8a5f45", nose=11, apron=True, size=.93),
    "george3": dict(kind="robe", coat="#8a3f4a", trim=GOLD, legs=WHITE, hair="queue", hairc="#efeae0", nose=16, fat=14, fur=True, star=True),
    # 유럽(중세)
    "joan_girl": dict(kind="dress", coat="#a8574a", trim="#5a3a2a", legs=WHITE, hair="long", hairc="#3a2a22", nose=11, apron=True, size=.9),
    "joan": dict(kind="plate", coat=None, trim=GREY, legs=STEEL, boots=False, hair="bob", hairc="#3a2a22", nose=11, size=.93),
    "joan_travel": dict(kind="tail", coat="#5a5f58", trim="#3a3a38", legs="#4a4643", boots=True, hair="bob", hairc="#3a2a22", nose=11, size=.93, hat="hood", hatc="#5a5f58"),
    "joan_prison": dict(kind="great", coat="#8f8878", under="#5a5348", legs="#6b6459", boots=True, hair="bob", hairc="#3a2a22", nose=11, size=.92),
    "dauphin": dict(kind="robe", coat="#3f5a94", trim=GOLD, legs=WHITE, hair="side", hairc="#6b4a34", hat="chaperon", hatc="#8a3f3a", nose=24, size=.98),
    "charles7": dict(kind="robe", coat="#3f5a94", trim=GOLD, legs=WHITE, hair="side", hairc="#6b4a34", hat="crown", nose=24, fur=True, size=.98),
    "courtier": dict(kind="robe", coat="#7a5a7a", trim=GOLD, legs=WHITE, hair="side", hairc="#8a5a36", hat="chaperon", hatc="#4f7058", nose=19),
    "courtier2": dict(kind="robe", coat="#c08a4a", trim="#5a3a2a", legs=WHITE, hair="side", hairc="#3a2d26", hat="chaperon", hatc="#34507e", nose=22, fat=10),
    "knight": dict(kind="plate", coat="#3f5a94", trim=GREY, legs=STEEL, hair="side", hairc="#5a4232", nose=18, stache=True),
    "manatarms": dict(kind="plate", coat="#6f7f9a", trim=GREY, legs=GREY, boots=True, hair="side", hairc="#5a4232", hat="kettle", nose=18),
    "english": dict(kind="plate", coat=WHITE, cross=RED, trim=GREY, legs=GREY, boots=True, hair="side", hairc="#a87a44", hat="kettle", nose=20),
    "bishop": dict(kind="robe", coat="#7a2f45", trim=GOLD, legs=WHITE, hair="side", hairc="#8b857b", hat="mitre", nose=24, stole=GOLD),
    "judge": dict(kind="robe", coat="#3a3638", trim=INK, legs=INK, hair="side", hairc="#8b857b", hat="skull", nose=23),
    "clerk": dict(kind="robe", coat="#6a5a48", trim=INK, legs=INK, hair="side", hairc="#5a4232", nose=17),
    "villager": dict(kind="great", coat="#8a7a55", legs="#6f6152", boots=True, hair="side", hairc="#5a4232", hat="hood", hatc="#5f6f55", nose=20, rope=True),
    "villagew": dict(kind="dress", coat="#6f8294", trim=INK, legs=WHITE, hair="side", hairc="#5a4232", hat="veil", hatc=WHITE, nose=13, apron=True, size=.93),
    # 이븐 알하이삼 편
    "alhazen": dict(kind="robe", coat="#4f7a86", trim="#d8b45a", legs=WHITE, hair="side", hairc="#3a2d26", hat="turban", hatc="#f1ead8", nose=17, beard="#3a2d26"),
    "alhazen_mad": dict(kind="great", coat="#a39678", under="#7d7360", trim="#7d7360", legs="#8a7f6a", hair="mop", hairc="#3a2d26", nose=17, beard="#3a2d26"),
    "alhazen_old": dict(kind="robe", coat="#7d8f8a", trim="#5a6a62", legs=WHITE, hair="side", hairc="#8b857b", hat="turban", hatc="#e6dcc0", nose=17, beard="#b4aea4"),
    "vizier": dict(kind="robe", coat="#7a4a5c", trim=GOLD, legs=WHITE, hair="side", hairc="#2f2622", hat="turban", hatc="#c98a4a", nose=21, beard="#2f2622", fat=8),
    "palace_guard": dict(kind="great", coat="#8a5a3a", under="#d8c08a", trim=GOLD, legs="#e0d2b0", boots=True, hair="side", hairc="#2f2622", hat="turban", hatc="#6f8f7a", nose=16, beard="#2f2622", rope=True),
    "nileman": dict(kind="great", coat="#d9c9a2", under="#a88f62", trim="#a88f62", legs="#d9c9a2", hair="side", hairc="#2f2622", hat="turban", hatc="#b8745a", nose=16, rope=True, skin="#b07d57"),
    "student": dict(kind="robe", coat="#8fa27a", trim="#5f7a55", legs=WHITE, hair="short", hairc="#2f2622", hat="turban", hatc="#e6d3a2", nose=13, size=.92),
    "friar": dict(kind="robe", coat="#7a6550", trim=INK, legs=INK, hair="thin", hairc="#6b4a34", nose=22, rope=True),
    "scholar17": dict(kind="tail", coat="#3f4a58", trim=INK, legs="#5a5348", hair="side", hairc="#5a4232", nose=20, beard="#5a4232", collar=WHITE),
    # 이노 다다타카 편
    "ino_boy": dict(kind="great", coat="#7a8fa0", under=HANJI, trim=HANJI, legs="#e6d3b4", hair="mop", hairc="#2f2622", nose=10, size=.68, head=1.2, rope=True),
    "ino_merchant": dict(kind="robe", coat="#4a5f7a", trim=HANJI, legs=WHITE, hair="topknot", hairc="#2f2622", nose=15, sash="#8a5a3a"),
    "ino": dict(kind="robe", coat="#6d6a72", trim=HANJI, legs=WHITE, hair="topknot", hairc="#9a948a", nose=15, sash="#4a5f7a"),
    "ino_walk": dict(kind="great", coat="#4f6a80", under=HANJI, trim=HANJI, legs="#8a8272", boots=False, gaiter=True, hair="side", hairc="#9a948a", hat="jingasa", nose=15, rope=True),
    "ino_old": dict(kind="robe", coat="#8f897c", trim=HANJI, legs=WHITE, hair="topknot", hairc="#d9d4ca", nose=15, size=.94),
    "takahashi": dict(kind="robe", coat="#5a7a6a", trim=HANJI, legs=WHITE, hair="topknot", hairc="#2a2320", nose=12, sash="#3a3a44"),
    "takahashi_jr": dict(kind="robe", coat="#7a6a8a", trim=HANJI, legs=WHITE, hair="topknot", hairc="#2a2320", nose=13),
    "surveyor": dict(kind="great", coat="#8a6f52", under=HANJI, trim=HANJI, legs="#8a8272", gaiter=True, hair="side", hairc="#2f2622", hat="jingasa", nose=14, rope=True),
    "pupil": dict(kind="robe", coat="#8a6f52", trim=HANJI, legs=WHITE, hair="topknot", hairc="#2a2320", nose=14, sash="#5a6a5a"),
    "navy": dict(kind="tail", coat="#33456b", trim=GOLD, legs="#e6dcc4", hair="side", hairc="#8a6240", hat="bicorne", nose=20, beard="#8a6240"),
    "samurai_off": dict(kind="robe", coat="#3f4658", trim="#c9b98a", legs=WHITE, hair="topknot", hairc="#2a2320", nose=18, sash="#c9b98a"),
    "edo_m": dict(kind="great", coat="#9a7a5a", under=HANJI, trim=HANJI, legs="#e6d3b4", hair="topknot", hairc="#2a2320", nose=16, rope=True),
    "edo_w": dict(kind="robe", coat="#a86a6a", trim=HANJI, legs=WHITE, hair="bun", hairc="#2a2320", nose=11, sash="#d9b45a", size=.9),
    "ei": dict(kind="robe", coat="#7a8f6a", trim=HANJI, legs=WHITE, hair="bun", hairc="#2a2320", nose=11, sash="#8a4a5a", size=.9),
    # 세쿼이아 편
    "sequoyah": dict(kind="great", coat="#5f7a94", under="#e6d6ac", trim=RED, legs="#a88a5f", boots=True, hair="side", hairc="#2a2320", hat="turban", hatc="#c8604a", nose=18, skin="#c8946c", rope=True),
    "sequoyah_young": dict(kind="great", coat="#8a7050", under="#e6d6ac", trim="#5a4632", legs="#a88a5f", boots=True, hair="long", hairc="#2a2320", nose=17, skin="#c8946c", rope=True),
    "sequoyah_old": dict(kind="great", coat="#6f7f8a", under="#e6d6ac", trim=RED, legs="#8f7a5a", boots=True, hair="side", hairc="#b4aea4", hat="turban", hatc="#b8705a", nose=18, skin="#c08e68", rope=True),
    "ayoka": dict(kind="dress", coat="#c8804a", trim="#5f3a2a", legs="#c8946c", hair="long", hairc="#2a2320", nose=9, skin="#c8946c", size=.66, head=1.2),
    "chermother": dict(kind="dress", coat="#7a8f8a", trim="#a8473e", legs="#c8946c", hair="long", hairc="#2a2320", nose=12, skin="#c8946c", size=.92),
    "cherwife": dict(kind="dress", coat="#a8574a", trim="#e6d6ac", legs="#c8946c", hair="long", hairc="#2a2320", nose=12, skin="#c8946c", size=.92, apron=True),
    "cherman": dict(kind="great", coat="#7a8a5a", under="#e6d6ac", trim="#a8473e", legs="#a88a5f", boots=True, hair="side", hairc="#2a2320", hat="turban", hatc="#d9b45a", nose=17, skin="#c08a62", rope=True),
    "cherman2": dict(kind="great", coat="#7a6a8a", under="#e6d6ac", trim=GOLD, legs="#a88a5f", boots=True, hair="long", hairc="#2a2320", nose=15, skin="#c8946c", rope=True),
    "cherchief": dict(kind="great", coat="#8a4f3f", under="#d9b45a", trim=GOLD, legs="#a88a5f", boots=True, hair="side", hairc="#5a5048", hat="turban", hatc="#5f7f86", nose=20, skin="#c08a62", rope=True),
    "editor": dict(kind="tail", coat="#3f4a5a", trim=INK, legs="#8a8272", boots=True, hair="short", hairc="#2a2320", nose=15, skin="#c8946c", collar=WHITE),
    "settler": dict(kind="tail", coat="#6f5a42", trim=INK, legs="#b8a888", boots=True, hair="side", hairc="#a87a44", nose=21, collar=WHITE),
    "ussoldier": dict(kind="tail", coat="#3f5a86", trim=WHITE, legs="#c9ccd0", boots=True, hair="side", hairc="#7a5a3a", hat="shako", plume=WHITE, nose=19, belts=True),
    # 제멜바이스 편
    "semmel": dict(kind="tail", coat="#4a4f5e", trim=INK, legs="#6a6660", hair="thin", hairc="#5a4232", nose=16, stache=True, collar=WHITE, fat=4),
    "semmel_coat": dict(kind="great", coat="#e6e0d0", under="#4a4f5e", trim="#c9c2ae", legs="#6a6660", hair="thin", hairc="#5a4232", nose=16, stache=True, fat=4),
    "semmel_old": dict(kind="tail", coat="#5a5a5c", trim=INK, legs="#6a6660", hair="thin", hairc="#a8a298", nose=16, beard="#a8a298", collar=WHITE, fat=8),
    "klein": dict(kind="tail", coat="#3a3a44", trim=INK, legs="#4a4643", hair="side", hairc="#c4beb2", nose=24, collar=WHITE, glasses=True, fat=12),
    "doctor_a": dict(kind="tail", coat="#5f4a3a", trim=INK, legs="#5a5650", hair="side", hairc="#3a2d26", nose=20, beard="#3a2d26", collar=WHITE),
    "doctor_b": dict(kind="tail", coat="#3f5a56", trim=INK, legs="#5a5650", hair="short", hairc="#a87a44", nose=17, collar=WHITE),
    "kolletschka": dict(kind="tail", coat="#5a6a86", trim=INK, legs="#6a6660", hair="side", hairc="#7a5a3a", nose=15, collar=WHITE, glasses=True),
    "midwife": dict(kind="dress", coat="#6f86a0", trim=WHITE, legs=WHITE, hair="bun", hairc="#4a3a30", nose=12, apron=True, size=.93),
    "mother_v": dict(kind="dress", coat="#a8705a", trim="#7a4a3c", legs=WHITE, hair="long", hairc="#5a4232", nose=11, scarf="#d9c08a", size=.92),
    "mother_v2": dict(kind="dress", coat="#7a8a6a", trim="#5a6a4a", legs=WHITE, hair="bun", hairc="#8a5a36", nose=11, scarf="#c8a0a0", size=.92),
    "wife_s": dict(kind="dress", coat="#5f6f86", trim=WHITE, legs=WHITE, hair="bun", hairc="#7a5a3a", nose=11, size=.92),
    # 에아나시르 편
    "eanasir": dict(kind="robe", coat="#a8603a", trim=GOLD, legs="#e6d3b4", hair="long", hairc="#2a2320", nose=20, beard="#2a2320", longbeard=True, fat=12, skin="#c08e68"),
    "nanni": dict(kind="robe", coat="#4f7a72", trim="#e6d6ac", legs="#e6d3b4", hair="short", hairc="#2a2320", nose=17, beard="#2a2320", skin="#c8946c"),
    "ur_runner": dict(kind="great", coat="#d9c08a", under="#b89a62", trim="#8a5a3a", legs="#c8946c", hair="mop", hairc="#2a2320", nose=14, skin="#c08a62", rope=True, size=.95),
    "scribe": dict(kind="robe", coat="#e6dcc0", trim="#a8473e", legs="#c8946c", hair="none", hairc="#2a2320", nose=15, skin="#c08e68"),
    "merchant2": dict(kind="robe", coat="#7a5a7c", trim="#e6d6ac", legs="#e6d3b4", hair="long", hairc="#3a2d26", nose=18, beard="#3a2d26", skin="#c8946c"),
    "ur_woman": dict(kind="robe", coat="#b8784f", trim=GOLD, legs="#c8946c", hair="long", hairc="#2a2320", nose=12, skin="#c8946c", size=.93),
    "digger": dict(kind="great", coat="#cfc4a2", under="#8a7a5a", trim="#8a7a5a", legs="#e6dcc4", hair="side", hairc="#2a2320", hat="skull", hatc="#e6dcc4", nose=17, stache=True, skin="#b07d57", rope=True),
    "digchief": dict(kind="tail", coat="#b89a6a", trim="#8a6f4a", legs="#cfc4a2", boots=True, hair="side", hairc="#7a5a3a", nose=20, collar=WHITE),
    # 김만덕 편
    "mandeok_girl": dict(kind="dress", coat="#c9a07a", trim=HANJI, legs=WHITE, hair="long", hairc="#2a2320", nose=9, size=.66, head=1.2),
    "mandeok_young": dict(kind="dress", coat="#a8574a", trim=HANJI, legs=WHITE, hair="bun", hairc="#2a2320", nose=11, sash="#4f7058", size=.93),
    "mandeok": dict(kind="dress", coat="#4f7a72", trim=HANJI, legs=WHITE, hair="bun", hairc="#4a4440", nose=11, sash="#d9b45a", size=.95),
    "mandeok_old": dict(kind="dress", coat="#8a7a9a", trim=HANJI, legs=WHITE, hair="bun", hairc="#b4aea4", nose=11, sash="#d9b45a", size=.92),
    "jejuw": dict(kind="dress", coat="#c0a878", trim="#7a6a4a", legs=WHITE, hair="bun", hairc="#2a2320", nose=12, apron=True, size=.92),
    "jejum": dict(kind="great", coat="#b08a5c", under=HANJI, trim=HANJI, legs="#cfc4a8", hair="topknot", hairc="#2a2320", nose=16, rope=True),
    "jejukid": dict(kind="great", coat="#cfb48a", under=HANJI, trim=HANJI, legs="#e6d3b4", hair="mop", hairc="#2a2320", nose=9, size=.62, head=1.2, rope=True),
    "jeongjo": dict(kind="robe", coat="#a8332f", trim=GOLD, legs=WHITE, hair="side", hairc="#2f2622", hat="ikseon", nose=15, beard="#2f2622", star=True, fat=6),
    "chae": dict(kind="robe", coat="#7a4a5c", trim="#2f2c2b", legs=WHITE, hair="side", hairc="#d9d4ca", hat="samo", nose=16, beard="#d9d4ca", star=True),
    # 라이트 형제 편
    "wilbur": dict(kind="tail", coat="#4a4a50", trim=INK, legs="#4a4a50", hair="thin", hairc="#5a4232", nose=20, collar=WHITE),
    "orville": dict(kind="tail", coat="#5f5a50", trim=INK, legs="#5f5a50", hair="side", hairc="#4a3426", nose=17, stache=True, collar=WHITE),
    "wrightboy": dict(kind="tail", coat="#6f86a0", trim=INK, legs="#5a5650", hair="mop", hairc="#5a4232", nose=11, size=.7, head=1.2),
    "wrightboy2": dict(kind="tail", coat="#a8784f", trim=INK, legs="#5a5650", hair="mop", hairc="#4a3426", nose=10, size=.62, head=1.2),
    "bishop": dict(kind="tail", coat="#33343c", trim=INK, legs="#33343c", hair="side", hairc="#c4beb2", nose=18, beard="#d9d4ca", collar=WHITE),
    "katharine": dict(kind="dress", coat="#6a7a9a", trim=WHITE, legs=WHITE, hair="bun", hairc="#4a3426", nose=12, glasses=True, size=.93),
    "charlie": dict(kind="great", coat="#7f8a72", under="#b8a888", trim="#5a6250", legs="#5a5650", hair="side", hairc="#3a2d26", nose=18, stache=True, apron=True),
    "surfman": dict(kind="great", coat="#4f6478", under=WHITE, trim=INK, legs="#5a5650", boots=True, hair="side", hairc="#7a5a3a", nose=18, stache=True),
    "langley": dict(kind="tail", coat="#5a4a3f", trim=INK, legs="#6a6660", hair="side", hairc="#c4beb2", nose=18, beard="#d9d4ca", collar=WHITE, fat=10),
    "reporter": dict(kind="tail", coat="#8a7a5c", trim=INK, legs="#5a5650", hair="short", hairc="#5a4232", nose=19, collar=WHITE),
    "frenchman": dict(kind="tail", coat="#7a4a4a", trim=INK, legs="#4a4643", hair="side", hairc="#2f2622", nose=22, stache=True, collar=WHITE, fat=6),
    "frenchwoman": dict(kind="dress", coat="#c89a5c", trim=WHITE, legs=WHITE, hair="bun", hairc="#8a4a2c", nose=12, scarf="#7a8f8a", size=.93),
}


def hat(p, o):
    k, col = o["hat"], o.get("hatc", WHITE)
    if k == "turban":
        p.shape([(-52, -4), (-58, -34), (-34, -66), (4, -76), (42, -62), (56, -32), (48, -10), (6, -26)], col, 3.8, smooth=True)
        for a, b, d in ((-50, -16, 46), (-44, -36, 50), (-26, -56, 44)):
            p.line([(a, b), (a + d * .8, b - 20), (a + d * 1.9, b - 4)], 2.4, smooth=True, double=False)
        p.shape(oval(8, -76, 10, 8), RED, 2.4)
    elif k == "spike":
        p.shape([(-46, -14), (-42, -50), (-16, -78), (4, -112), (20, -78), (44, -50), (46, -14), (0, -26)], STEEL, 3.8, dx=3)
        p.line([(-46, -20), (0, -32), (46, -20)], 5, GOLD, smooth=True)
        p.shape([(-46, -14), (-54, 34), (-28, 40), (-26, -6)], "#8b9094", 3)
    elif k == "nasal":
        p.shape([(-46, -10), (-42, -52), (2, -84), (42, -52), (46, -10), (0, -24)], STEEL, 3.8, dx=3)
        p.shape([(18, -28), (28, -28), (30, 8), (22, 10)], STEEL, 2.8, dx=1)
        p.shape([(-46, -10), (-52, 40), (-24, 46), (-26, -4)], "#8b9094", 3)
    elif k == "kettle":
        p.shape([(-40, -26), (-34, -58), (2, -76), (38, -56), (42, -26)], STEEL, 3.6)
        p.shape([(-66, -14), (-40, -34), (42, -34), (72, -12), (30, -22), (-30, -22)], mix(STEEL, INK, .15), 3.4)
    elif k == "crown":
        p.shape([(-42, -26), (-48, -64), (-26, -46), (-12, -74), (4, -48), (22, -74), (32, -46), (50, -62), (44, -24), (0, -34)], GOLD, 3.4)
    elif k == "tricorne":
        p.shape([(-36, -34), (-30, -70), (6, -80), (38, -66), (42, -34)], "#33302f", 3.6, smooth=True)
        p.shape([(-78, -34), (-44, -56), (-12, -36), (30, -30), (62, -52), (82, -26), (30, -14), (-36, -14)], "#2b2827", 3.8, smooth=True)
        p.line([(-74, -34), (-42, -50), (-10, -31), (30, -25), (60, -45)], 2.2, "#d9c9a0", smooth=True, double=False)
        p.block(oval(-30, -44, 8, 8, n=12), "#2f2c2b", 0, 0)
    elif k == "jeonrip":
        p.shape([(-34, -34), (-28, -78), (4, -90), (34, -76), (38, -34)], "#3a3432", 3.6, smooth=True)
        p.shape(oval(2, -30, 84, 15), "#2f2a29", 3.6)
        p.shape([(4, -90), (-14, -112), (-36, -100), (-14, -96)], RED, 2.6, smooth=True)
    elif k == "yihelm":
        p.shape([(-46, -12), (-44, -52), (-14, -86), (16, -86), (44, -52), (46, -14), (0, -26)], "#4a4648", 3.8, smooth=True)
        p.line([(0, -26), (2, -86)], 5, GOLD, double=False)
        p.shape([(-50, -14), (0, -30), (62, -14), (50, -6), (0, -20), (-46, -4)], GOLD, 3)
        p.line([(1, -86), (2, -124)], 5, GOLD, double=False)
        p.shape([(2, -124), (-16, -100), (-20, -78), (0, -92), (22, -78), (20, -102)], RED, 3, smooth=True, amp=3)
        p.shape([(-48, -6), (-60, 42), (-30, 48), (-28, 0)], "#7a2f2b", 3.2)
        for i in range(3):
            p.block(oval(-44, 8 + i * 13, 3, 3, n=8), GOLD, 0, 0)
    elif k == "ikseon":
        p.shape([(-42, -16), (-46, -50), (-10, -64), (40, -50), (44, -20), (0, -30)], "#2f2a2c", 3.6, smooth=True)
        p.shape([(-40, -40), (-38, -92), (-12, -96), (6, -56)], "#3a3437", 3.4, smooth=True)
        p.shape([(-44, -58), (-64, -104), (-46, -108), (-30, -66)], "#2f2a2c", 3, smooth=True)
    elif k == "samo":
        p.shape([(-42, -16), (-46, -52), (-8, -64), (40, -48), (44, -20), (0, -30)], "#2b2829", 3.6, smooth=True)
        p.shape([(-40, -46), (-34, -86), (0, -88), (12, -54)], "#33302f", 3.4, smooth=True)
        for s in (-1, 1):
            p.shape(oval(-20 + s * 62, -30, 34, 9, rot=s * .12), "#2b2829", 2.8)
    elif k == "jingasa":
        p.shape([(-78, -14), (0, -78), (80, -12), (0, -24)], "#4a4038", 3.8)
        p.line([(-40, -40), (4, -26), (44, -40)], 2.2, double=False)
        p.block(oval(6, -46, 9, 9, n=12), GOLD, 0, 0)
    elif k == "mitre":
        p.shape([(-40, -24), (-48, -70), (2, -138), (50, -70), (42, -24), (0, -34)], WHITE, 3.8)
        p.line([(2, -134), (2, -36)], 7, GOLD, double=False)
        p.line([(-42, -46), (0, -56), (44, -46)], 7, GOLD, double=False)
    elif k == "veil":
        p.shape([(-30, 40), (-60, 44), (-58, -20), (-34, -60), (8, -66), (44, -40), (42, -24), (0, -42), (-26, -16)], col, 3.6, smooth=True)
    elif k == "hood":
        p.shape([(-34, 44), (-60, 36), (-62, -14), (-44, -56), (4, -70), (46, -44), (46, -22), (4, -44), (-24, -18), (-26, 24)], col, 3.8, smooth=True)
    elif k == "chaperon":
        p.shape([(-56, -14), (-60, -44), (-20, -60), (34, -56), (56, -32), (48, -14), (0, -26)], col, 3.8, smooth=True)
        p.shape([(-30, -54), (-20, -92), (16, -88), (44, -62), (10, -56)], mix(col, INK, .18), 3.4, smooth=True)
        p.shape([(-50, -26), (-76, 20), (-60, 66), (-46, 30)], mix(col, INK, .18), 3.2, smooth=True)


def queue_hair(p, col, front):
    """18세기식으로 뒤로 묶은 머리."""
    if not front:
        p.shape([(-40, -10), (-64, 16), (-60, 60), (-46, 62), (-38, 18)], col, 3.4, smooth=True)
        p.shape([(-62, 18), (-44, 14), (-42, 26), (-62, 30)], INK, 2.4)
        return
    p.shape([(-40, 14), (-50, -14), (-36, -50), (4, -58), (38, -42), (18, -40), (-12, -34), (-26, -10)], col, 3.4, smooth=True)
    for y in (4, 18):
        p.shape(oval(-34, y, 13, 8), col, 2.8)


def plate_body(p, o, sway, sh, hp):
    """사슬 갑옷이나 판금 갑옷 위에 겉옷."""
    col = o["coat"]
    p.shape([(-34, sh), (6, sh - 6), (36, sh + 2), (42, -240), (44, hp + 22), (-44, hp + 22), (-42, -240)], STEEL, 4)
    if col:
        p.shape([(-26, sh + 2), (6, sh - 2), (28, sh + 4), (34, -200), (46 + sway * .3, -92), (-50 + sway, -90), (-36, -200)], col, 3.8)
        p.line([(-38, -196), (38, -192)], 7, "#6b4a34", double=False)
        if o.get("cross"):
            p.block([(-5, -290), (9, -290), (9, -216), (-5, -216)], o["cross"], 0, 0)
            p.block([(-22, -268), (26, -268), (26, -254), (-22, -254)], o["cross"], 0, 0)
    else:
        p.line([(4, sh), (8, -236)], 2.6)
        for y in (-244, -222, -202):
            p.line([(-40, y), (4, y + 9), (42, y)], 2.6, smooth=True)
        p.shape([(-44, hp + 16), (0, hp + 4), (46, hp + 16), (40, hp + 62), (6, hp + 40), (-40, hp + 62)], STEEL, 3.4)
        p.line([(-28, sh + 24), (-30, -246)], 5, "#dfe5e6", double=False)
    for x in (-34, 36):
        p.shape(oval(x, sh + 6, 20, 17), STEEL, 3.2)


# ---- 손에 드는 것
def sword(p, x, y):
    p.shape([(x + 2, y - 14), (x + 40, y - 168), (x + 52, y - 188), (x + 50, y - 160), (x + 14, y - 10)], "#c9d0d2", 3)
    p.line([(x - 14, y - 20), (x + 28, y - 8)], 6, GOLD, double=False)


def cup(p, x, y):
    p.shape([(x - 4, y - 50), (x + 40, y - 50), (x + 32, y - 14), (x + 4, y - 14)], GOLD, 3)
    p.line([(x + 18, y - 14), (x + 18, y + 4)], 5, GOLD, double=False)
    p.shape(oval(x + 18, y - 50, 22, 6), "#dff0f2", 2.4)


def spear(p, x, y):
    p.line([(x - 6, y + 130), (x + 10, y - 250)], 7, "#7a5638", double=False)
    p.shape([(x + 10, y - 300), (x + 22, y - 256), (x + 10, y - 240), (x - 2, y - 256)], "#c9d0d2", 2.8)


def banner(p, x, y):
    """잔 다르크의 흰 깃발."""
    p.line([(x - 6, y + 150), (x + 8, y - 260)], 7, "#7a5638")
    w = lambda q: math.sin(q * .03 + p.seed * 1.7) * 9
    a, b = x + 8, x + 200
    p.shape([(a, y - 260), (a + 90, y - 258 + w(90)), (b, y - 236 + w(190)), (b - 40, y - 200 + w(160)), (b, y - 160 + w(190)), (a + 90, y - 142 + w(90)), (a, y - 140)], HANJI, 3.6)
    for i in range(3):
        for dx, r in ((-9, 6), (0, 9), (9, 6)):
            p.block(oval(a + 34 + i * 44 + dx, y - 200 + w(40 + i * 44), r * .6, r * 1.5, n=10), GOLD, 0, 0)


def brush(p, x, y):
    p.line([(x + 6, y + 34), (x + 20, y - 54)], 6, "#7a5638", double=False)
    p.line([(x + 5, y + 34), (x + 2, y + 50)], 6, INK, double=False)


def specs(p, x, y):
    for dx in (4, 34):
        p.line(oval(x + dx, y - 20, 13, 12, n=16), 3, closed=True, double=False)
    p.line([(x + 17, y - 22), (x + 21, y - 22)], 3, double=False)


def bow(p, x, y):
    p.line([(x - 10, y - 110), (x + 26, y - 50), (x + 14, y), (x + 26, y + 50), (x - 10, y + 110)], 7, "#7a5638", smooth=True)
    p.line([(x - 10, y - 110), (x - 10, y + 110)], 2, double=False)


def bonten(p, x, y):
    """측량할 때 세우는, 종이 술을 단 대나무 장대."""
    p.line([(x - 4, y + 150), (x + 8, y - 250)], 7, "#b89a5c", double=False)
    for i in range(5):
        dx = (i - 2) * 13
        p.shape([(x + 6 + dx * .3, y - 250), (x + 14 + dx * .5, y - 250), (x + 14 + dx, y - 168 + abs(dx) * .5), (x + 2 + dx, y - 170 + abs(dx) * .5)], HANJI, 2.4, dx=1, dy=1)


def compass(p, x, y):
    """지팡이 끝에 단 나침반."""
    p.line([(x + 4, y - 30), (x - 2, y + 160)], 7, "#7a5638", double=False)
    p.shape(oval(x + 4, y - 44, 30, 11), GOLD, 3)
    p.line([(x - 14, y - 46), (x + 22, y - 42)], 2.6, RED, double=False)


def oil_lamp(p, x, y):
    p.shape([(x - 24, y - 16), (x + 30, y - 18), (x + 44, y - 30), (x + 34, y + 2), (x - 14, y + 4)], "#b8804a", 3)
    p.shape(oval(x + 44, y - 46, 9, 18, n=10), "#f2a53c", 2.4)


def feather(p, x, y):
    p.line([(x + 2, y + 26), (x + 30, y - 40)], 3, INK, double=False)
    p.shape([(x + 12, y), (x + 24, y - 60), (x + 52, y - 92), (x + 44, y - 40), (x + 22, y - 4)], WHITE, 2.6, smooth=True)


def hammer(p, x, y):
    p.line([(x - 8, y + 30), (x + 18, y - 60)], 7, "#7a5638", double=False)
    p.shape([(x - 8, y - 78), (x + 46, y - 62), (x + 40, y - 40), (x - 14, y - 56)], "#8f9498", 3)


def tablet(p, x, y):
    """쐐기문자 점토판."""
    p.shape(curve([(x - 6, y - 66), (x + 30, y - 72), (x + 62, y - 62), (x + 66, y - 14), (x + 60, y + 26), (x + 26, y + 32), (x - 8, y + 24), (x - 12, y - 20)], True), "#c79a66", 3)
    for i in range(6):
        for j in range(5):
            q, w = x + 2 + j * 11, y - 54 + i * 13
            p.line([(q, w), (q + 6, w + (4 if (i + j) % 2 else -2))], 2.4, "#6f4a30", double=False)


def ingot(p, x, y):
    """구리 덩이."""
    p.shape(curve([(x - 20, y + 4), (x + 6, y - 26), (x + 48, y - 28), (x + 74, y - 2), (x + 50, y + 16), (x + 4, y + 18)], True), "#b8693c", 3)
    p.line([(x + 6, y - 12), (x + 46, y - 14)], 3, "#e0a070", double=False)


def basin(p, x, y):
    p.shape([(x - 26, y - 16), (x + 74, y - 16), (x + 58, y + 22), (x - 8, y + 22)], "#eef0ea", 3.2)
    p.shape(oval(x + 24, y - 16, 50, 10), "#bcd2cc", 2.6)


def tangerine(p, x, y):
    p.shape(oval(x + 14, y - 22, 26, 24), "#e8913a", 3)
    p.shape([(x + 14, y - 46), (x + 30, y - 60), (x + 34, y - 46)], "#6f8f55", 2.2)


def wing(p, x, y):
    """날개 모형."""
    p.shape(curve([(x - 40, y - 26), (x + 20, y - 46), (x + 84, y - 30), (x + 20, y - 34)], True), "#eee4cc", 3)


def toyheli(p, x, y):
    p.line([(x + 6, y + 10), (x + 10, y - 70)], 5, "#b89a5c", double=False)
    p.shape(oval(x + 10, y - 72, 52, 9), "#eee4cc", 2.6)
    p.shape(oval(x + 7, y - 6, 36, 7), "#eee4cc", 2.6)


def rice(p, x, y):
    """쌀자루."""
    p.shape(curve([(x - 22, y + 24), (x - 24, y - 24), (x + 6, y - 44), (x + 44, y - 26), (x + 46, y + 22), (x + 10, y + 32)], True), "#e6d3a2", 3.2)
    p.line([(x - 4, y - 38), (x + 24, y - 38)], 5, "#a8784f", double=False)
