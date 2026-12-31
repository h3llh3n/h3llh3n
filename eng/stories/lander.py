"""공대 사건 파일 6호. 메카트로닉스공학: 땅속에 있다고 믿은 착륙선 (센서 포화, 센서 융합). 근거는 docs/eng-lander.md. 영어 기본, 한국어 더빙과 자막"""
ID, SUBJECT, NO = "lander", "Mechatronics", 6
TITLE = "The Lander That Thought It Was Underground"
SCENES = [
 ("open", ["October 19th, 2016. A European lander is falling toward Mars.", "It's still about 3.7 kilometers up, when its computer makes a strange decision.", "It drops the parachute. It fires the engines. And three seconds later, it shuts them off.", "Then it switches on the systems it was meant to use on the ground.", "The computer believed it had already arrived. By its own numbers, it was below the surface of Mars.", "How does a machine get that lost?"]),
 ("title", ["Today's case. The lander that thought it was underground."]),
 ("loop", ["Clue number one. The loop.", "A lander is a robot. Nobody was on board, and nobody could steer it from home.", "That day, a radio signal needed almost ten minutes just to get there.", "So it has to sense, decide, and act, all by itself, again and again.", "Sensors feel the world. A computer decides. Motors and engines do the work.", "That mix of machines, electronics and software is called mechatronics.", "The word is credited to Tetsuro Mori, of the Japanese company Yaskawa, in 1969."]),
 ("plan", ["The lander was called Schiaparelli, and its whole plan took about six minutes.", "Hit the thin air at 21,000 kilometers an hour, behind a heat shield.", "Around eleven kilometers up, open a parachute.", "Drop the shield, and switch on a radar to measure the height.", "Let go of the parachute, and brake with rocket engines for about thirty seconds.", "Two meters above the ground, cut the engines, and drop onto a crushable base."]),
 ("signal", ["At first, it worked. The heat shield held. The parachute opened.", "Then, about fifty seconds before the expected landing, the radio went silent.", "Soon, a NASA orbiter spotted a fresh, dark mark on the surface.", "A crater about two and a half meters wide, and half a meter deep.", "But the investigators had one gift. The lander had been sending data to its mother ship on the way down."]),
 ("gyro", ["Clue number two. The gyroscope.", "Close your eyes in a spinning chair, and you can still feel yourself turn. A gyroscope gives machines that sense.", "It doesn't tell you which way you're facing. It tells you how fast you're turning.", "To get the angle, the computer adds up every little turn. Ten degrees a second, for three seconds, makes thirty degrees.", "That's called integration. And it has a weakness.", "Every mistake gets added in too, and it never goes away by itself."]),
 ("sat", ["Clue number three. Saturation.", "When the parachute snapped open, faster than sound, the lander swung harder than anyone had predicted.", "Every sensor has a limit. Turn faster than that, and it just reports its maximum.", "Think of a bathroom scale that stops at 150 kilos. Past that, every weight looks the same.", "Schiaparelli's sensor hit its limit for about one second.", "But the software took that maximum as real, and kept adding it up.", "One second of bad numbers, and the computer had lost track of which way was down."]),
 ("belief", ["The real lander settled down, hanging under its parachute.", "But inside the computer, it was still tipped over. Past sideways, as if it were upside down.", "Nothing told the computer to start over. So it carried that error all the way down."]),
 ("fusion", ["Clue number four. Sensor fusion.", "Next, the radar switched on. And as far as anyone can tell, it worked just fine.", "But a radar measures distance along its beam. If you're tilted, that isn't your height.", "So the computer combines two sensors. Distance from the radar, angle from the gyroscope.", "Tilt a little, and the height is less than the distance. Tilt ninety degrees, and it comes out as zero.", "Go past ninety, and the math flips its sign. The height turns negative.", "A good radar, plus a bad angle, equals a lander under the ground."]),
 ("decide", ["Now look at it from the computer's side.", "The height is below zero. Low enough to drop the parachute? Yes. Drop it.", "Fire the engines. Low enough to stop? Yes. Engines off.", "Every step followed the rules. But the rules were working on a world that didn't exist.", "The lander fell the rest of the way. One report says it hit the ground at 540 kilometers an hour."]),
 ("sanity", ["Clue number five. The sanity check.", "You can't be below the ground while you're still flying. And you can't hang upside down under a parachute.", "A person would laugh at that number. A computer only doubts what it's been told to doubt.", "And nothing on board checked whether that height was even possible.", "One analysis says a test did catch the radar and the computer disagreeing. The radar numbers were used anyway, because landing without them seemed impossible.", "A careful machine asks three things. Is this possible? Do my other sensors agree? And if not, which one do I trust?"]),
 ("cause", ["The final report came out in May 2017, and it didn't blame a single part.", "The simulations had underestimated the swing. The software handled the saturation badly. And the design wasn't ready for surprises.", "The parachute and the engines had done what they were told."]),
 ("polar", ["And it may not have been the first lander fooled by its own senses.", "In 1999, NASA's Mars Polar Lander vanished on its way down.", "Its legs had sensors to feel the ground. But in tests, just unfolding the legs could set off a false touch.", "The software could remember that touch, and cut the engines about forty meters up.", "Nobody saw it happen. But a review board called it the most probable cause."]),
 ("daily", ["You carry the same idea in your pocket.", "Your phone figures out its tilt by combining a gyroscope with an accelerometer.", "The gyroscope is quick, but it drifts. The accelerometer is jumpy, but over time it knows which way is down.", "Each one covers for the other. That's how a small drone stays level in the wind."]),
 ("legacy", ["Schiaparelli was a test. And even a failed test can teach you something.", "Its mother ship, the Trace Gas Orbiter, reached orbit safely that same day.", "And Europe plans to try again. The Rosalind Franklin rover is due to launch in 2028, and land in 2030."]),
 ("close", ["Let's review the case.", "The loop. Sense, decide, act, repeat.", "The gyroscope. Add up the turns to find the angle.", "Saturation. At its limit, a sensor stops telling the truth.", "Sensor fusion. One bad input can spoil a good one.", "The sanity check. Ask if the answer is even possible.", "A smart machine isn't always right. It knows when to doubt itself.", "See you in the next case file."]),
]
KO = [
 ("open", ["2016년 10월 19일. 유럽의 착륙선이, 화성으로 떨어지고 있습니다.", "아직 높이는 약 3.7킬로미터. 그때 컴퓨터가 이상한 결정을 내립니다.", "낙하산을 버리고, 엔진을 켭니다. 그리고 단 3초 만에 꺼 버리죠.", "이어서, 땅 위에서 쓰려던 장치들을 켭니다.", "컴퓨터는 이미 도착했다고 믿었습니다. 계산으로는, 화성의 땅속에 있었죠.", "기계가 어쩌다, 이렇게까지 길을 잃었을까요?"]),
 ("title", ["오늘의 사건. 땅속에 있다고 믿은 착륙선."]),
 ("loop", ["첫 번째 단서, 되먹임 고리입니다.", "착륙선은 로봇입니다. 탄 사람도 없고, 지구에서 조종할 수도 없었죠.", "그날, 전파가 화성까지 가는 데만 10분 가까이 걸렸습니다.", "그래서 스스로 느끼고, 판단하고, 움직이기를 되풀이해야 합니다.", "센서가 느끼고, 컴퓨터가 판단하고, 모터와 엔진이 일을 합니다.", "기계와 전자, 소프트웨어를 합친 이 분야가, 메카트로닉스입니다.", "1969년, 일본 야스카와 전기의 모리 데쓰로가 만든 말로 알려져 있습니다."]),
 ("plan", ["착륙선의 이름은 스키아파렐리. 전체 계획은 6분 남짓이었습니다.", "방열판을 앞세우고, 시속 2만 1천 킬로미터로 옅은 공기에 뛰어듭니다.", "높이 11킬로미터쯤에서, 낙하산을 폅니다.", "방열판을 버리고, 레이더를 켜서 높이를 잽니다.", "낙하산을 놓고, 로켓 엔진으로 30초쯤 속도를 줄입니다.", "땅 위 2미터에서 엔진을 끄고, 찌그러지는 바닥으로 내려앉습니다."]),
 ("signal", ["처음에는 순조로웠습니다. 방열판은 버텼고, 낙하산도 펴졌죠.", "그런데 착륙 예정 50초쯤 전, 통신이 끊깁니다.", "얼마 뒤, 나사의 궤도선이 땅에 새로 생긴 검은 자국을 찾아냅니다.", "너비 약 2.5미터, 깊이 50센티미터의 구덩이였습니다.", "다행히 단서가 있었습니다. 내려오는 동안, 모선으로 자료를 보내고 있었던 겁니다."]),
 ("gyro", ["두 번째 단서, 자이로스코프입니다.", "눈을 감고 회전의자에 앉아도, 도는 것은 느껴지죠. 기계에 그 감각을 주는 것이 자이로스코프입니다.", "어느 쪽을 보는지는 알려 주지 않습니다. 얼마나 빨리 도는지만 알려 주죠.", "각도를 알려면, 조금씩 돈 것을 모두 더합니다. 1초에 10도씩 3초면, 30도입니다.", "이것이 적분입니다. 그런데 약점이 있습니다.", "틀린 값도 함께 더해지고, 저절로 사라지지 않는다는 것."]),
 ("sat", ["세 번째 단서, 포화입니다.", "소리보다 빠른 속도에서 낙하산이 펴지자, 착륙선은 예상보다 훨씬 거칠게 흔들렸습니다.", "센서에는 한계가 있습니다. 그보다 빨리 돌면, 최댓값만 내놓죠.", "150킬로그램까지만 재는 체중계와 같습니다. 그 위로는 모두 똑같아 보이죠.", "스키아파렐리의 센서는, 1초쯤 한계에 걸렸습니다.", "그런데 소프트웨어는, 그 최댓값을 진짜로 믿고 계속 더했습니다.", "잘못된 숫자 1초. 컴퓨터는, 어디가 아래인지 놓쳐 버렸습니다."]),
 ("belief", ["진짜 착륙선은, 곧 낙하산 아래에서 안정을 되찾았습니다.", "하지만 컴퓨터 속에서는, 여전히 기울어 있었죠. 옆으로 누운 것을 넘어, 거의 뒤집힌 채로.", "처음부터 다시 계산하라고 알려 준 것은 없었고, 오차는 그대로 이어졌습니다."]),
 ("fusion", ["네 번째 단서, 센서 융합입니다.", "이제 레이더가 켜집니다. 레이더는, 알려진 바로는 제대로 작동했습니다.", "그런데 레이더는 빔을 따라 거리를 잽니다. 기울어 있으면, 그건 높이가 아니죠.", "그래서 두 센서를 합칩니다. 거리는 레이더에서, 각도는 자이로스코프에서.", "조금 기울면 높이는 거리보다 작아지고, 90도로 기울면 0이 됩니다.", "90도를 넘으면 부호가 뒤집힙니다. 높이가, 마이너스가 되는 거죠.", "맞는 거리에 틀린 각도를 더하니, 땅속의 착륙선이 나왔습니다."]),
 ("decide", ["이제, 컴퓨터의 눈으로 봅시다.", "높이가 0보다 낮다. 낙하산을 버릴 만큼 낮은가? 그렇다. 버린다.", "엔진을 켠다. 끌 만큼 낮은가? 그렇다. 엔진을 끈다.", "모든 단계가 규칙대로였습니다. 다만, 있지도 않은 세상을 보고 있었죠.", "착륙선은 그대로 떨어졌습니다. 시속 540킬로미터로 부딪혔다는 보도가 있습니다."]),
 ("sanity", ["다섯 번째 단서, 타당성 검사입니다.", "날고 있는데 땅속일 수는 없습니다. 낙하산에 거꾸로 매달릴 수도 없죠.", "사람이라면 웃었을 숫자입니다. 컴퓨터는, 의심하라고 시킨 것만 의심합니다.", "그런데 그 높이가 말이 되는지, 확인하는 장치가 없었습니다.", "한 분석에 따르면, 레이더와 컴퓨터가 어긋난 것은 잡아냈습니다. 하지만 레이더 없이는 착륙할 수 없다고 보고, 그 값을 그대로 썼죠.", "신중한 기계는 세 가지를 묻습니다. 가능한 값인가? 다른 센서와 맞는가? 아니면, 무엇을 믿을까?"]),
 ("cause", ["2017년 5월에 나온 최종 보고서는, 부품 하나를 탓하지 않았습니다.", "모의실험은 흔들림을 얕봤고, 소프트웨어는 포화를 잘못 다뤘고, 설계는 뜻밖의 일에 대비하지 못했습니다.", "낙하산과 엔진은, 시키는 대로 움직였을 뿐입니다."]),
 ("polar", ["자기 감각에 속은 착륙선은, 처음이 아니었을지도 모릅니다.", "1999년, 나사의 화성 극지 착륙선이 내려가던 중 사라집니다.", "다리에는 땅을 느끼는 센서가 있었는데, 시험해 보니 다리를 펴기만 해도 가짜 신호가 나올 수 있었죠.", "소프트웨어가 그 신호를 기억했다가, 40미터쯤 위에서 엔진을 껐을 수 있습니다.", "본 사람은 없지만, 조사단은 이것을 가장 유력한 원인으로 꼽았습니다."]),
 ("daily", ["같은 원리가, 여러분의 주머니에도 있습니다.", "휴대전화는 자이로스코프와 가속도계를 합쳐, 기울기를 알아냅니다.", "자이로스코프는 빠르지만 조금씩 어긋나고, 가속도계는 흔들리지만 길게 보면 아래를 압니다.", "서로의 약점을 메워 주죠. 작은 드론이 바람 속에서 수평을 지키는 비결입니다."]),
 ("legacy", ["스키아파렐리는 시험이었습니다. 실패한 시험도, 가르쳐 주는 것이 있죠.", "모선인 가스 추적 궤도선은, 같은 날 무사히 궤도에 들어갔습니다.", "유럽은 다시 도전합니다. 탐사차 로절린드 프랭클린은, 2028년에 떠나 2030년에 착륙할 예정입니다."]),
 ("close", ["사건을 정리하죠.", "되먹임 고리. 느끼고, 판단하고, 움직이고, 되풀이한다.", "자이로스코프. 돈 만큼 더해서, 각도를 찾는다.", "포화. 한계에 닿은 센서는, 진실을 말하지 못한다.", "센서 융합. 틀린 값 하나가, 맞는 값까지 망친다.", "타당성 검사. 가능한 답인지, 먼저 묻는다.", "똑똑한 기계는, 늘 옳은 기계가 아닙니다. 스스로를 의심할 줄 아는 기계입니다.", "다음 사건 파일에서, 만나겠습니다."]),
]
SHOW = {"나사의": "NASA의"}
SOURCES = [
 "https://sci.esa.int/documents/33431/35950/1567260317467-ESA_ExoMars_2016_Schiaparelli_Anomaly_Inquiry.pdf",
 "https://www.esa.int/Newsroom/Schiaparelli_landing_investigation_completed",
 "https://www.esa.int/articles/schiaparelli-s-landing",
 "https://www.space.com/37015-schiaparelli-mars-lander-crash-investigation-complete.html",
 "https://newatlas.com/esa-schiaparelli-mars-crash-inquiry/49696/",
 "https://spaceflight101.com/?p=36926",
 "https://arxiv.org/pdf/1804.05539",
 "https://www.jpl.nasa.gov/images/pia21131-closer-look-at-schiaparelli-impact-site-on-mars",
 "https://www.cs.washington.edu/homes/leveson/accidents/mpl_report_1.pdf",
 "https://www.digikey.com/en/articles/apply-sensor-fusion-to-accelerometers-and-gyroscopes",
]
INFO = {
 "title": "Why a Mars Lander Thought It Was Underground | Schiaparelli Crash",
 "summary": "In 2016, a European Mars lander shut off its engines while it was still kilometers above the ground. Its computer had decided it was below the surface. Follow five clues, from a gyroscope that hit its limit to a height that turned negative, and learn how robots sense the world and why they need to doubt it.",
 "chapters": {"open": "Engines off, 3.7 km up", "loop": "Clue 1. The loop", "plan": "Six minutes to Mars", "signal": "Silence, and a crater", "gyro": "Clue 2. The gyroscope", "sat": "Clue 3. Saturation", "belief": "What the computer believed", "fusion": "Clue 4. Sensor fusion", "decide": "From the computer's side", "sanity": "Clue 5. The sanity check", "cause": "The final report", "polar": "Mars Polar Lander, 1999", "daily": "Sensor fusion in your pocket", "legacy": "The next try", "close": "Reviewing the case"},
 "tags": ["Schiaparelli", "Mars lander", "mechatronics", "sensor fusion", "gyroscope", "sensor saturation", "ExoMars", "robotics", "engineering"],
 "sources": SOURCES,
}
INFO_KO = {
 "title": "땅속에 있다고 믿은 화성 착륙선 | 센서 포화와 센서 융합, 스키아파렐리",
 "summary": "2016년, 유럽의 화성 착륙선이 아직 몇 킬로미터 위에서 엔진을 껐습니다. 컴퓨터는 이미 땅속에 있다고 판단했죠. 한계에 걸린 자이로스코프부터 마이너스가 된 높이까지, 단서 다섯 개로 기계가 세상을 느끼는 법과 스스로 의심해야 하는 까닭을 추적합니다.",
 "chapters": {"open": "3.7km 위에서 꺼진 엔진", "loop": "단서 1. 되먹임 고리", "plan": "화성까지 6분", "signal": "침묵, 그리고 구덩이", "gyro": "단서 2. 자이로스코프", "sat": "단서 3. 포화", "belief": "컴퓨터가 믿은 것", "fusion": "단서 4. 센서 융합", "decide": "컴퓨터의 눈으로", "sanity": "단서 5. 타당성 검사", "cause": "최종 보고서", "polar": "1999년 화성 극지 착륙선", "daily": "주머니 속의 센서 융합", "legacy": "다음 도전", "close": "사건 정리"},
 "tags": ["메카트로닉스", "스키아파렐리", "화성 착륙선", "센서 융합", "자이로스코프", "센서 포화", "로봇공학"],
 "sources": SOURCES,
}
