"""AI 다큐멘터리 1부: 기계는 어떻게 배우기 시작했나. 근거는 docs/eng-ai1.md"""
ID, SUBJECT, NO = "ai1", "Artificial Intelligence", 1
DOC = True
TITLE = "The Machine That Learned"
SCENES = [
 ("open", ["July 1958. Washington, D.C.", "Reporters gather around a computer that fills most of a room.", "Someone feeds it a card with a mark on it. Is the mark on the left, or on the right?", "The computer guesses. It gets it wrong.", "Another card. Another guess. Nobody tells it the rule. They only tell it when it's wrong.", "After fifty cards, it stops making mistakes.", "It had learned left from right."]),
 ("title", ["Artificial Intelligence, Part One. The Machine That Learned."]),
 ("today", ["Today, you can ask a machine almost anything, and it answers in full sentences.", "It writes, it draws, it helps doctors spot tumors in X-rays.", "It can look like magic. It isn't.", "Deep inside, it still works on an idea from that room in 1958.", "To see how, we have to go back to one question."]),
 ("turing", ["In 1950, the British mathematician Alan Turing opened a paper with it. Can machines think?", "Then he set the question aside. Nobody could agree on what thinking means.", "So he proposed a game instead. You type messages to someone you can't see.", "If you can't tell whether it's a person or a machine, does the difference still matter?", "Near the end, he made another suggestion.", "Don't try to build an adult mind. Build something like a child's, and teach it."]),
 ("name", ["Five years later, four researchers asked for money to spend a summer on the problem.", "One of them was Claude Shannon, who had turned logic into switches.", "Another, John McCarthy, needed a name for the project. They called it artificial intelligence.", "In the summer of 1956, they met at Dartmouth College.", "They hoped to make real progress in a single summer. It would take a little longer."]),
 ("rules", ["Clue number one. Rules, or examples.", "The obvious way to make a machine smart is to write down the rules.", "If this, then that. For arithmetic, it works beautifully.", "Now try to write the rules for a cat.", "Four legs? So does a table. Pointed ears? This one's are folded. Fur? This one has none.", "You've never needed rules for a cat. You saw some, and you learned.", "So what if a machine could do the same?"]),
 ("samuel", ["At IBM, Arthur Samuel tried it with a board game.", "His checkers program kept track of the positions it had seen, and whether they led to a win or a loss.", "The more it played, the better it got.", "In 1959, he published the work under a phrase that stuck. Machine learning."]),
 ("neuron", ["Clue number two. The neuron.", "Frank Rosenblatt, a psychologist at Cornell, went looking for his answer in the brain.", "A brain cell collects signals from many others. If they add up to enough, it fires.", "He copied that idea in the simplest way he could.", "Take the inputs. Multiply each one by a number that says how much it matters.", "Add them up. If the total passes a line, answer yes. If not, answer no.", "Those numbers are called weights. He called the machine the perceptron."]),
 ("weights", ["Clue number three. Weights.", "Say you're deciding whether to go to the beach. Sunshine counts for a lot. Wind counts against it.", "Turn up the weight on sunshine, and you'll go more often.", "Turn up the weight on wind, and you'll stay home.", "The inputs are the same. Change the weights, and the decision changes.", "So learning comes down to finding the right weights."]),
 ("learn", ["Clue number four. Learning from mistakes.", "Start with random weights. The first guesses are terrible.", "Show it a card. If the answer is right, change nothing.", "If it's wrong, nudge every weight a little toward the right answer.", "Then the next card, and the next.", "Nobody writes the rule. The rule ends up in the weights.", "That's what happened in Washington in fifty cards."]),
 ("mark", ["Then Rosenblatt built it as a machine. The Mark One Perceptron.", "Its eye was a grid of four hundred light sensors, twenty by twenty.", "Its weights were knobs, and electric motors turned them.", "When it learned, you could see the knobs move."]),
 ("hype", ["The newspapers went wild.", "The New York Times wrote that the Navy expected a machine that would walk, talk, see, write, and be conscious of its existence.", "All of that, from a program that could tell left from right.", "But there was something this machine could never learn. And it looked almost too simple."]),
 ("line", ["Clue number five. The line.", "Picture every example as a dot. Yes is gold, and no is blue.", "All a single perceptron can do is draw one straight line between them.", "Left cards on one side, right cards on the other. Easy.", "Now try this. Two switches. Say yes when exactly one of them is on.", "Here are the four cases. Go ahead, and draw one straight line that separates the colors.", "You can't. Nobody can.", "One perceptron can't learn a rule that a child understands."]),
 ("winter", ["In 1969, Marvin Minsky and Seymour Papert laid out those limits in a book of careful mathematics.", "A network with more layers could get past them. But nobody had a good way to train one.", "Interest faded, and money moved elsewhere.", "In 1973, a report to Britain's Science Research Council judged that the whole field had failed to deliver.", "Funding was cut on both sides of the Atlantic. Later, people would call it the A.I. winter."]),
 ("close", ["Let's review the record.", "Learning. Show examples instead of writing rules.", "The neuron. Weigh the inputs, add them up, and decide.", "Mistakes. Every wrong answer nudges the weights.", "The line. One neuron can only draw one.", "Today's largest models hold billions of weights, and they still learn by being wrong, and being nudged.", "But first, someone had to teach a network with many layers. If the answer is wrong, which of all those knobs is to blame?", "In the middle of the winter, a few people kept working on that question.", "The story continues, in Part Two."]),
]
KO = [
 ("open", ["1958년 7월. 워싱턴.", "방을 거의 채운 컴퓨터 앞에, 기자들이 모였습니다.", "표시가 찍힌 카드를 넣습니다. 표시는 왼쪽일까요, 오른쪽일까요?", "컴퓨터가 답합니다. 틀렸습니다.", "또 한 장, 또 한 번의 답. 아무도 규칙을 알려 주지 않습니다. 틀렸다고만 할 뿐입니다.", "쉰 장이 지나자, 더는 틀리지 않습니다.", "왼쪽과 오른쪽을, 스스로 배운 겁니다."]),
 ("title", ["인공지능, 1부. 배우는 기계."]),
 ("today", ["오늘날 우리는 기계에게 무엇이든 묻고, 기계는 문장으로 답합니다.", "글을 쓰고, 그림을 그리고, 엑스레이에서 종양 찾는 일을 돕습니다.", "마법처럼 보이지만, 마법은 아닙니다.", "그 깊은 곳에서는 아직도, 1958년 그 방의 생각이 움직이고 있습니다.", "그것을 보려면, 한 가지 질문으로 돌아가야 합니다."]),
 ("turing", ["1950년, 영국의 수학자 앨런 튜링은 이 질문으로 논문을 엽니다. 기계는 생각할 수 있는가?", "그리고 곧 그 질문을 내려놓습니다. 생각이 무엇인지부터 의견이 다르니까요.", "대신 놀이를 하나 제안합니다. 보이지 않는 상대와 글로 대화하는 겁니다.", "사람인지 기계인지 가려낼 수 없다면, 그 차이가 여전히 중요할까요?", "논문 끝에서, 그는 한 가지를 더 제안합니다.", "어른의 머리를 만들려 하지 말고, 아이 같은 것을 만들어 가르치자."]),
 ("name", ["5년 뒤, 연구자 네 명이 여름 한 철 이 문제를 풀어 보겠다며 연구비를 신청합니다.", "그중 하나가 클로드 섀넌. 논리를 스위치로 바꾼 사람입니다.", "존 매카시에게는 이름이 필요했습니다. 그들은 이것을 인공지능이라고 불렀습니다.", "1956년 여름, 그들은 다트머스 대학에 모입니다.", "여름 한 번이면 큰 진전이 있으리라 기대했지요. 시간은 조금 더 걸렸습니다."]),
 ("rules", ["단서 하나. 규칙이냐, 보기냐.", "기계를 똑똑하게 만드는 뻔한 방법은, 규칙을 적어 주는 것입니다.", "이러면 이렇게 하라. 계산에는 아주 잘 통합니다.", "그럼, 고양이의 규칙을 적어 볼까요.", "다리가 넷? 탁자도 그렇습니다. 뾰족한 귀? 접힌 고양이도 있지요. 털? 없는 고양이도 있습니다.", "우리는 규칙으로 고양이를 배우지 않았습니다. 보고, 배웠습니다.", "기계도 그럴 수 있다면 어떨까요?"]),
 ("samuel", ["아이비엠의 아서 새뮤얼은, 보드게임으로 시험해 봅니다.", "그의 체커 프로그램은 지나온 판의 모양과, 그것이 승리로 갔는지 패배로 갔는지를 기억했습니다.", "둘수록, 점점 나아졌습니다.", "1959년, 그는 이 연구를 발표합니다. 그때 쓴 말이 남았습니다. 머신 러닝, 기계 학습."]),
 ("neuron", ["단서 둘. 뉴런.", "코넬의 심리학자 프랭크 로젠블랫은, 뇌에서 답을 찾습니다.", "뇌세포는 여러 세포에서 신호를 모읍니다. 충분히 쌓이면, 신호를 쏩니다.", "그는 이 생각을, 가장 단순하게 옮겼습니다.", "입력마다, 얼마나 중요한지를 나타내는 숫자를 곱합니다.", "모두 더해서, 선을 넘으면 예. 넘지 못하면 아니요.", "그 숫자가 가중치입니다. 그는 이 기계를 퍼셉트론이라 불렀습니다."]),
 ("weights", ["단서 셋. 가중치.", "바닷가에 갈지 정한다고 해 봅시다. 햇볕은 크게 좋은 점, 바람은 나쁜 점입니다.", "햇볕의 가중치를 올리면, 더 자주 가게 됩니다.", "바람의 가중치를 올리면, 집에 있게 됩니다.", "입력은 그대로인데, 가중치가 바뀌면 결정이 바뀝니다.", "그러니 배운다는 것은, 알맞은 가중치를 찾는 일입니다."]),
 ("learn", ["단서 넷. 실수에서 배우기.", "가중치를 아무렇게나 정하고 시작합니다. 첫 답은 엉망입니다.", "카드를 보여 줍니다. 맞으면, 그대로 둡니다.", "틀리면, 모든 가중치를 정답 쪽으로 조금씩 옮깁니다.", "그리고 다음 카드, 또 다음 카드.", "아무도 규칙을 적지 않았습니다. 규칙은 가중치 속에 생겨납니다.", "워싱턴에서 카드 쉰 장 만에 일어난 일입니다."]),
 ("mark", ["로젠블랫은 이것을 진짜 기계로 만듭니다. 마크 원 퍼셉트론.", "눈은 빛 감지기 400개. 가로 스물, 세로 스물입니다.", "가중치는 손잡이였고, 전기 모터가 그것을 돌렸습니다.", "기계가 배울 때면, 손잡이가 움직이는 것이 보였습니다."]),
 ("hype", ["신문은 들끓었습니다.", "뉴욕 타임스는, 해군이 걷고 말하고 보고 쓰며, 자기 존재를 의식하는 기계를 기대한다고 썼습니다.", "왼쪽과 오른쪽을 가리는 프로그램 하나를 두고 말입니다.", "하지만 이 기계가 결코 배울 수 없는 것이 있었습니다. 너무나 쉬워 보이는 것이었지요."]),
 ("line", ["단서 다섯. 선.", "보기 하나하나를 점으로 찍어 봅시다. 예는 금색, 아니요는 파란색.", "퍼셉트론 하나가 할 수 있는 일은, 그 사이에 곧은 선 하나를 긋는 것뿐입니다.", "왼쪽 카드는 이쪽, 오른쪽 카드는 저쪽. 쉽습니다.", "이번엔 스위치 두 개. 꼭 하나만 켜졌을 때, 예라고 답해야 합니다.", "네 가지 경우입니다. 곧은 선 하나로, 두 색을 나눠 보세요.", "안 됩니다. 누구도 할 수 없습니다.", "아이도 아는 규칙을, 퍼셉트론 하나로는 배울 수 없습니다."]),
 ("winter", ["1969년, 마빈 민스키와 시모어 패퍼트는 그 한계를 수학으로 꼼꼼히 정리해 책으로 냅니다.", "층을 더 쌓으면 넘을 수 있었습니다. 하지만 그것을 가르칠 좋은 방법이 없었습니다.", "관심은 식고, 돈은 다른 곳으로 갔습니다.", "1973년, 영국 과학연구위원회에 낸 보고서는 이 분야가 기대를 채우지 못했다고 평가합니다.", "대서양 양쪽에서 연구비가 깎였습니다. 훗날 사람들은 이때를, 인공지능의 겨울이라 부릅니다."]),
 ("close", ["기록을 정리합니다.", "학습. 규칙을 적는 대신, 보기를 보여 준다.", "뉴런. 입력의 무게를 달아, 더하고, 정한다.", "실수. 틀릴 때마다 가중치가 조금씩 움직인다.", "선. 뉴런 하나는, 선 하나만 긋는다.", "오늘날의 큰 모델에는 가중치가 수십억 개 넘게 있습니다. 그리고 여전히, 틀리고 고쳐지면서 배웁니다.", "그 전에, 누군가는 여러 층을 가르쳐야 했습니다. 답이 틀렸다면, 그 많은 손잡이 중 어느 것의 탓일까요?", "겨울 한가운데서, 몇 사람이 그 질문을 붙들고 있었습니다.", "2부에서, 이어집니다."]),
]
SHOW = {"Mark One": "Mark I", "A.I. winter": "AI winter", "아이비엠": "IBM", "마크 원": "마크 I", "가로 스물, 세로 스물": "가로 20, 세로 20"}
SOURCES = [
 "https://news.cornell.edu/node/313946",
 "https://www.guinnessworldrecords.com/world-records/760225-first-artificial-neural-network",
 "https://www.cs.princeton.edu/courses/archive/fall23/cos109/turingpaper.pdf",
 "https://home.dartmouth.edu/about/artificial-intelligence-ai-coined-dartmouth",
 "https://www.ibm.com/history/early-games",
 "https://apps.dtic.mil/sti/tr/pdf/AD0236965.pdf",
 "https://en.wikipedia.org/wiki/Perceptrons_(book)",
 "https://en.wikipedia.org/wiki/Lighthill_report",
]
INFO = {
 "title": "The Machine That Learned: How AI Began | Artificial Intelligence, Part 1",
 "summary": "In July 1958, a computer in Washington learned to tell left from right, and nobody gave it the rule. From Turing's question to the perceptron and the first AI winter, this is how machines began to learn. Part 1 of a documentary series that explains AI from the very beginning.",
 "chapters": {"open": "Fifty cards", "today": "It isn't magic", "turing": "Can machines think?", "name": "Naming a field", "rules": "Clue 1. Rules or examples", "samuel": "The checkers player", "neuron": "Clue 2. The neuron", "weights": "Clue 3. Weights", "learn": "Clue 4. Learning from mistakes", "mark": "A machine with knobs", "hype": "The headlines", "line": "Clue 5. The line", "winter": "The winter", "close": "Reviewing the record"},
 "tags": ["artificial intelligence", "machine learning", "perceptron", "neural network", "history of AI", "AI explained", "documentary"],
 "sources": SOURCES,
}
INFO_KO = {
 "title": "배우는 기계, 인공지능의 시작 | AI 다큐 1부: 퍼셉트론과 가중치",
 "summary": "1958년 7월, 워싱턴의 한 컴퓨터가 왼쪽과 오른쪽을 스스로 배웠습니다. 튜링의 질문부터 퍼셉트론, 첫 번째 인공지능의 겨울까지. 기계가 배우기 시작한 이야기입니다. AI를 처음부터 배우는 다큐멘터리의 1부입니다.",
 "chapters": {"open": "카드 쉰 장", "today": "마법이 아니다", "turing": "기계는 생각할 수 있는가", "name": "이름을 얻다", "rules": "단서 1. 규칙이냐 보기냐", "samuel": "체커를 두는 프로그램", "neuron": "단서 2. 뉴런", "weights": "단서 3. 가중치", "learn": "단서 4. 실수에서 배우기", "mark": "손잡이가 달린 기계", "hype": "신문의 기대", "line": "단서 5. 선", "winter": "겨울", "close": "기록 정리"},
 "tags": ["인공지능", "AI", "머신러닝", "퍼셉트론", "신경망", "인공지능 역사", "다큐멘터리"],
 "sources": SOURCES,
}
