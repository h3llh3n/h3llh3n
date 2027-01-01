"""공대 사건 파일 7호. 기계공학: 바다를 끓인 배 (프로펠러 미끄러짐, 공동현상). 근거는 docs/eng-turbinia.md. 영어 기본, 한국어 더빙과 자막"""
ID, SUBJECT, NO = "turbinia", "Mechanical Engineering", 7
TITLE = "The Ship That Boiled the Sea"
SCENES = [
 ("open", ["November 1894. On the northeast coast of England, a strange little ship heads out for its first speed trial.", "Inside is a new kind of engine, and its inventor expects it to beat everything afloat.", "The engine screams. The propeller spins nearly thirty times a second.", "And the ship barely reaches twenty knots.", "More power doesn't help. Something in the water is eating it.", "The culprit turned out to be boiling water. In a cold sea."]),
 ("title", ["Today's case. The ship that boiled the sea."]),
 ("engine", ["The ship was called Turbinia, and the inventor was Charles Parsons.", "Most ships of the day used piston engines. Heavy rods pounding up and down, shaking the whole hull.", "Parsons had a smoother idea. Let the steam blow through rows of tiny blades, like wind through a windmill.", "That's a steam turbine. He built his first in 1884, and it turned 18,000 times a minute.", "So he put one in a narrow hull, about thirty meters long, to show the world what it could do.", "And the world was not impressed."]),
 ("slip", ["Clue number one. Slip.", "A propeller is a screw. Turn a screw once in wood, and it moves forward by one thread.", "But water isn't wood. It gives way, so a ship always moves a little less than the screw promises.", "That missing distance is called slip. Some of it is normal.", "On Turbinia's first run, the reported slip was almost forty-nine percent. Nearly half of every turn was wasted.", "Parsons tried other propellers. Different blades, different sizes, even three on one shaft. The slip stayed too high."]),
 ("suspect", ["So which one was guilty? The engine, or the propeller?", "Parsons built a device to measure the twist in the spinning shaft.", "The twist tells you how much power is really getting through.", "The answer was clear. The turbine was doing its job.", "The power was reaching the propeller, and vanishing in the water."]),
 ("daring", ["And it had happened before.", "Not long before, a British destroyer called Daring had also fallen short of its speed.", "Its builder, John Thornycroft, and the engineer Sydney Barnaby suspected empty pockets forming around the blades.", "The screw wasn't pushing water anymore. It was spinning in holes.", "Those holes got a name. Cavitation."]),
 ("boil", ["Clue number two. Boiling without heat.", "We think water boils at a hundred degrees. But that's only true at sea level.", "Air presses down on water, and holds it together. Boiling means the water breaks free of that pressure.", "On top of a high mountain, the air is thinner, and water boils at about seventy degrees.", "Keep lowering the pressure, to about a fortieth of normal, and water boils at room temperature.", "No fire. No heat. Just less pressure."]),
 ("blade", ["Clue number three. The fast side.", "But where does low pressure come from, under the sea?", "A propeller blade works like a wing. One side pushes the water. The other side pulls it.", "On the pulling side, the water rushes past faster. And where a flow speeds up, its pressure drops.", "Spin faster, and it drops further. Spin fast enough, and it falls below the boiling point.", "The sea tears open. Cold steam spreads over the blade, and the propeller loses its grip."]),
 ("tunnel", ["But nobody could see it happen. So Parsons built a way to look.", "In 1895, he made a small loop of copper, filled it with water, and put a model propeller inside.", "He lowered the pressure, so the little propeller would misbehave like the big one.", "And with flashes of light timed to the blades, the spinning propeller seemed to stand still.", "There they were. The bubbles.", "It's known as the world's first cavitation tunnel. Navies and shipyards still use its descendants today."]),
 ("fix", ["Clue number four. Share the load.", "Parsons couldn't make the sea stronger. But he could ask less of each blade.", "The same push, spread over more blade area, means a gentler pull on the water.", "So he took out the single turbine, and put in three. Three turbines, on three shafts.", "And on every shaft, three small propellers. Nine in all.", "In April 1897, Turbinia ran at more than 32 knots. Later, it passed 34. About 63 kilometers an hour."]),
 ("review", ["June 26th, 1897. Queen Victoria's Diamond Jubilee.", "The Royal Navy lines up its warships at Spithead, before princes and admirals.", "Then a small, thin ship that isn't on the program cuts between the lines.", "A navy picket boat gives chase. It can't even get close.", "By one account, the fastest destroyers of the day managed about 27 knots. On paper, nothing there could catch her.", "Some say the navy quietly knew. That's never been proven. But everyone saw it."]),
 ("after", ["The next year, the navy ordered a turbine destroyer.", "In 1906 came the battleship Dreadnought, driven by turbines.", "And in 1907, turbines drove the great liners, Lusitania and Mauretania, across the Atlantic."]),
 ("collapse", ["Clue number five. The collapse.", "Beating the slip didn't end the story, because these bubbles don't just float away.", "When they drift back into higher pressure, they cave in. A bubble a centimeter in radius can vanish in about a thousandth of a second.", "All that water slams into one tiny point. Again, and again, and again.", "In 1917, a British naval committee looked at ruined propellers, and blamed the hammering of the water.", "Over time, bubbles can chew pits into solid metal."]),
 ("shrimp", ["Nature found the same trick long ago.", "The snapping shrimp shuts its claw so fast that the jet of water leaves a bubble behind.", "The loud crack isn't the claw. It's the bubble collapsing.", "For an instant, it's at least 4,700 degrees inside. Close to the surface of the sun.", "The shrimp uses it to stun its prey."]),
 ("today", ["Engineers still fight those bubbles in ships, pumps, and dams.", "That's why many big ships use large propellers that turn slowly.", "And sometimes we put the bubbles to work. Ultrasonic cleaners use tiny collapses to scrub jewelry and lenses.", "As for Turbinia, you can still see it, in a museum in Newcastle."]),
 ("close", ["Let's review the case.", "Slip. The screw turns, but the ship falls behind.", "Cold boiling. Lower the pressure, and water boils without heat.", "The fast side. Where the flow speeds up, the pressure drops.", "Share the load. More blade area, less pull on the water.", "The collapse. Bubbles can hammer metal to pieces.", "When more power doesn't help, look at where the power goes.", "See you in the next case file."]),
]
KO = [
 ("open", ["1894년 11월. 영국 북동쪽 바다에서, 이상하게 생긴 작은 배가 첫 속도 시험에 나섭니다.", "안에는 새로운 엔진이 있습니다. 발명가는, 세상 어떤 배보다 빠를 거라고 기대했죠.", "엔진이 울부짖고, 프로펠러는 1초에 서른 번 가까이 돕니다.", "그런데 배는, 겨우 20노트에 머뭅니다.", "힘을 더 줘도 소용없습니다. 물속의 무언가가, 그 힘을 먹어 치우고 있었죠.", "범인은, 끓는 물이었습니다. 차가운 바다에서 말이죠."]),
 ("title", ["오늘의 사건. 바다를 끓인 배."]),
 ("engine", ["배의 이름은 터비니아. 발명가는 찰스 파슨스입니다.", "당시 배는 대부분 피스톤 엔진을 썼습니다. 무거운 막대가 오르내리며, 배 전체를 흔들었죠.", "파슨스의 생각은 달랐습니다. 풍차에 바람이 불듯, 작은 날개 사이로 증기를 불어 넣자.", "이것이 증기 터빈입니다. 1884년에 만든 첫 터빈은, 1분에 1만 8천 번을 돌았습니다.", "그는 길이 30미터쯤 되는 날씬한 배에 터빈을 넣고, 세상에 보여 주려 했습니다.", "하지만 결과는, 실망스러웠죠."]),
 ("slip", ["첫 번째 단서, 미끄러짐입니다.", "프로펠러는 나사입니다. 나무에 박은 나사는, 한 바퀴 돌면 나사산 하나만큼 나아가죠.", "하지만 물은 나무가 아닙니다. 뒤로 밀리기 때문에, 배는 늘 조금 덜 나아갑니다.", "그 모자란 거리가 미끄러짐, 슬립입니다. 어느 정도는 정상이죠.", "그런데 터비니아의 첫 시험에서는, 49퍼센트 가까이 미끄러졌다고 합니다. 거의 절반을 헛돈 셈이죠.", "파슨스는 프로펠러를 바꿔 봤습니다. 모양도, 크기도. 한 축에 세 개까지 달았지만, 여전히 너무 미끄러졌습니다."]),
 ("suspect", ["그렇다면 범인은 누구일까요? 엔진일까요, 프로펠러일까요?", "파슨스는, 도는 축이 얼마나 비틀리는지 재는 장치를 만들었습니다.", "비틀림을 알면, 실제로 전해지는 힘을 알 수 있죠.", "답은 분명했습니다. 터빈은, 제 몫을 하고 있었습니다.", "힘은 프로펠러까지 왔다가, 물속에서 사라지고 있었던 겁니다."]),
 ("daring", ["그런데, 처음 있는 일이 아니었습니다.", "얼마 전, 영국 구축함 데어링도 기대한 속도를 내지 못했습니다.", "배를 만든 존 소니크로프트와 기술자 시드니 바나비는, 날개 둘레에 빈 구멍이 생긴다고 의심했죠.", "프로펠러가 물을 미는 것이 아니라, 구멍 속에서 헛돌고 있었던 겁니다.", "이 현상에 이름이 붙습니다. 공동현상, 캐비테이션."]),
 ("boil", ["두 번째 단서, 열 없이 끓는 물입니다.", "물은 100도에서 끓는다고 알고 있죠. 하지만 그건, 바닷가 높이에서만 맞는 말입니다.", "공기가 물을 누르며 붙잡고 있습니다. 끓는다는 것은, 물이 그 압력을 이기고 나오는 일이죠.", "높은 산꼭대기에서는 공기가 옅어서, 70도쯤에서 끓습니다.", "압력을 더 낮춰 40분의 1쯤으로 만들면, 물은 방 안 온도에서도 끓습니다.", "불도, 열도 필요 없습니다. 압력만 낮으면 되죠."]),
 ("blade", ["세 번째 단서, 빠른 쪽입니다.", "그런데 바닷속에서, 낮은 압력은 어디서 생길까요?", "프로펠러 날개는 비행기 날개와 같습니다. 한쪽은 물을 밀고, 다른 쪽은 당기죠.", "당기는 쪽에서는 물이 더 빨리 흐릅니다. 흐름이 빨라지면, 압력은 떨어집니다.", "빨리 돌수록 더 떨어지고, 아주 빨리 돌면, 물이 끓는 압력보다 낮아집니다.", "바다가 찢어집니다. 차가운 증기가 날개를 덮고, 프로펠러는 물을 놓쳐 버리죠."]),
 ("tunnel", ["하지만 본 사람이 없었습니다. 그래서 파슨스는, 볼 방법을 만듭니다.", "1895년, 구리로 작은 고리 모양 물길을 만들어 물을 채우고, 모형 프로펠러를 넣었습니다.", "압력을 낮춰서, 작은 프로펠러도 큰 것처럼 말썽을 부리게 했죠.", "날개에 맞춰 빛을 번쩍이자, 도는 프로펠러가 멈춘 듯 보였습니다.", "거기 있었습니다. 거품이.", "세계 최초의 공동현상 수조로 알려져 있습니다. 그 후손을, 지금도 해군과 조선소가 쓰고 있죠."]),
 ("fix", ["네 번째 단서, 짐 나누기입니다.", "바다를 더 튼튼하게 만들 수는 없습니다. 하지만 날개 하나의 짐은, 줄일 수 있었죠.", "같은 힘을 더 넓은 날개에 나누면, 물을 더 살살 당기게 됩니다.", "그는 하나뿐이던 터빈을 들어내고, 세 개를 넣었습니다. 축도 세 개로 늘렸죠.", "그리고 축마다 작은 프로펠러를 세 개씩. 모두 아홉 개입니다.", "1897년 4월, 터비니아는 32노트를 넘깁니다. 나중에는 34노트, 시속 63킬로미터쯤을 넘겼죠."]),
 ("review", ["1897년 6월 26일. 빅토리아 여왕의, 즉위 60주년.", "영국 해군이 스핏헤드 앞바다에, 군함을 줄지어 세웁니다. 왕족과 제독들이 지켜보고 있었죠.", "그때, 순서에 없던 작고 날씬한 배 한 척이, 군함 사이로 뛰어듭니다.", "해군 경비정이 뒤쫓지만, 가까이 가지도 못합니다.", "한 기록에 따르면, 당시 가장 빠른 구축함이 27노트쯤. 숫자로만 보면, 따라잡을 배가 없었습니다.", "해군이 미리 알고 있었다는 말도 있지만, 증명된 적은 없습니다. 하지만 모두가 봤죠."]),
 ("after", ["이듬해, 해군은 터빈 구축함을 주문합니다.", "1906년에는, 터빈으로 달리는 전함 드레드노트가 나옵니다.", "1907년에는 거대한 여객선 루시타니아와 모리타니아가, 터빈으로 대서양을 건넜습니다."]),
 ("collapse", ["다섯 번째 단서, 붕괴입니다.", "미끄러짐을 이긴 것으로 끝이 아니었습니다. 거품은, 그냥 떠내려가지 않거든요.", "압력이 높은 곳에 닿으면 무너집니다. 반지름 1센티미터짜리 거품이, 천분의 1초쯤 만에 사라지기도 하죠.", "둘레의 물이, 작은 점 하나로 몰려가 부딪칩니다. 계속, 또 계속.", "1917년, 영국 해군의 위원회는 망가진 프로펠러를 조사하고, 물의 망치질을 원인으로 꼽았습니다.", "시간이 지나면, 거품이 단단한 금속에도 구멍을 팝니다."]),
 ("shrimp", ["자연은, 오래전에 같은 방법을 찾아냈습니다.", "딱총새우는 집게를 아주 빨리 닫아서, 물줄기 뒤에 거품을 남깁니다.", "그 큰 소리는 집게 소리가 아닙니다. 거품이 무너지는 소리죠.", "그 순간 거품 속은, 적어도 4,700도. 태양 표면에 가까운 온도입니다.", "새우는 이것으로, 먹이를 기절시킵니다."]),
 ("today", ["기술자들은 지금도, 배와 펌프와 댐에서 이 거품과 싸웁니다.", "큰 배가 대개, 커다란 프로펠러를 천천히 돌리는 이유죠.", "거품에게 일을 시키기도 합니다. 초음파 세척기는, 작은 거품의 붕괴로 보석과 렌즈를 닦습니다.", "터비니아는, 지금도 뉴캐슬의 박물관에서 볼 수 있습니다."]),
 ("close", ["사건을 정리하죠.", "미끄러짐. 나사는 도는데, 배는 뒤처진다.", "차가운 끓음. 압력이 낮으면, 열 없이도 끓는다.", "빠른 쪽. 흐름이 빨라지면, 압력이 떨어진다.", "짐 나누기. 날개가 넓으면, 물을 덜 당긴다.", "붕괴. 거품의 망치질이, 금속을 부순다.", "힘을 더해도 소용없다면, 그 힘이 어디로 가는지 보세요.", "다음 사건 파일에서, 만나겠습니다."]),
]
SHOW = {}
SOURCES = [
 "https://www.gracesguide.co.uk/Turbinia",
 "https://www.turbomachinerymag.com/view/how-parsons-marine-steam-turbines-powered-ships",
 "https://collection.sciencemuseumgroup.org.uk/people/cp137567/turbinia",
 "https://en.wikipedia.org/wiki/Turbinia",
 "https://en.wikipedia.org/wiki/HMS_Daring_(1893)",
 "https://research.ncl.ac.uk/northerninnovation/exhibits/cavitation",
 "https://historicengland.org.uk/listing/the-list/list-entry/1413978",
 "https://www-g.eng.cam.ac.uk/125/1875-1900/parsons2.html",
 "https://www.nationalhistoricships.org.uk/register/138/turbinia",
 "https://library.imarest.org/record/10380/files/v1b04p05.pdf",
 "https://ocw.tudelft.nl/wp-content/uploads/Chapter-5_02.pdf",
 "https://pubmed.ncbi.nlm.nih.gov/11586346/",
]
INFO = {
 "title": "The Ship That Boiled the Sea | Cavitation and Turbinia, 1894",
 "summary": "In 1894, a little ship with a revolutionary engine could barely reach 20 knots. More power didn't help, because its propeller was boiling the cold sea around it. Follow five clues, from a slipping screw to bubbles that eat metal, and learn how cavitation works and how Turbinia outran the Royal Navy.",
 "chapters": {"open": "A ship that wouldn't go faster", "engine": "The steam turbine", "slip": "Clue 1. Slip", "suspect": "Engine or propeller?", "daring": "It had happened before", "boil": "Clue 2. Boiling without heat", "blade": "Clue 3. The fast side", "tunnel": "The first cavitation tunnel", "fix": "Clue 4. Share the load", "review": "Outrunning the Royal Navy, 1897", "after": "Dreadnought and the liners", "collapse": "Clue 5. The collapse", "shrimp": "The snapping shrimp", "today": "Cavitation today", "close": "Reviewing the case"},
 "tags": ["cavitation", "Turbinia", "Charles Parsons", "steam turbine", "propeller", "mechanical engineering", "fluid mechanics", "naval history", "snapping shrimp"],
 "sources": SOURCES,
}
INFO_KO = {
 "title": "바다를 끓인 배 | 차가운 물이 끓는 공동현상, 터비니아호",
 "summary": "1894년, 혁신적인 엔진을 단 작은 배가 겨우 20노트에 머물렀습니다. 힘을 더 줘도 소용없었죠. 프로펠러가 차가운 바다를 끓이고 있었기 때문입니다. 헛도는 나사부터 금속을 갉아먹는 거품까지, 단서 다섯 개로 공동현상의 원리와 영국 해군을 따돌린 배의 이야기를 추적합니다.",
 "chapters": {"open": "빨라지지 않는 배", "engine": "증기 터빈", "slip": "단서 1. 미끄러짐", "suspect": "엔진일까, 프로펠러일까", "daring": "처음이 아니었다", "boil": "단서 2. 열 없이 끓는 물", "blade": "단서 3. 빠른 쪽", "tunnel": "최초의 공동현상 수조", "fix": "단서 4. 짐 나누기", "review": "1897년, 해군을 따돌리다", "after": "드레드노트와 여객선", "collapse": "단서 5. 붕괴", "shrimp": "딱총새우", "today": "오늘의 공동현상", "close": "사건 정리"},
 "tags": ["기계공학", "공동현상", "캐비테이션", "터비니아", "증기 터빈", "프로펠러", "유체역학", "딱총새우"],
 "sources": SOURCES,
}
