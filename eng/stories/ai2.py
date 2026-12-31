"""AI 다큐멘터리 2부: 누구의 탓인가. 근거는 docs/eng-ai2.md"""
ID, SUBJECT, NO = "ai2", "Artificial Intelligence", 2
DOC = True
TITLE = "Who Is to Blame?"
SCENES = [
 ("open", ["The 1980s. Buffalo, New York. Envelopes pour through the post office, many with a zip code scrawled by hand.", "Look at this digit. Is it a four, or a nine?", "You decide in an instant. Now try to write down the rule.", "A four can be open or closed. A seven can wear a bar. A two can have a loop.", "No two people write quite the same way.", "In 1989, a machine learned to read them anyway.", "And the trick that taught it begins with a question about blame."]),
 ("title", ["Artificial Intelligence, Part Two. Who Is to Blame?"]),
 ("recap", ["In Part One, a machine learned by being wrong. It was a single artificial neuron, with weights it could adjust.", "But one neuron can only draw one straight line.", "So it could never learn this rule. Say yes when exactly one switch is on.", "The way out was to stack neurons in layers.", "Researchers knew that. What they didn't have was a good way to train them."]),
 ("layer", ["Clue number one. The hidden layer.", "Put one extra neuron in the middle. It fires only when both switches are on.", "Now the last neuron hears three voices. Each switch votes yes. The one in the middle votes no, twice as loud.", "One switch on? The answer is yes. Both on? The middle neuron shouts them down, and the answer is no.", "The impossible rule, solved by a single neuron in between.", "It's called hidden because it's neither the question nor the answer. And that's exactly what makes it hard to teach."]),
 ("blame", ["Clue number two. Sharing the blame.", "Picture a restaurant. A bowl of soup comes back. Too salty.", "The chef seasoned it. The cook made the stock. Someone bought the salt. Who should change, and by how much?", "So you trace it backward. From the table, to the chef, to the stock, to the salt.", "Whoever had more influence on the mistake takes more of the blame.", "A network can do the same. Take the error at the end, and pass it back, layer by layer, through the same connections.", "Every weight gets its share. The method is called backpropagation."]),
 ("down", ["Clue number three. Downhill.", "Imagine you're on a mountain in thick fog. You want to reach the valley, but you can't see it.", "You can feel the slope under your feet. So you take a small step down. Then another.", "For a network, height is the error. The lower you go, the fewer mistakes you make.", "Backpropagation tells you which way is down, for every weight at once.", "Step, check, and step again, thousands of times. That's training."]),
 ("who", ["So who came up with it? There's no single answer.", "In 1970, a Finnish student named Seppo Linnainmaa described the core calculation in his master's thesis. It wasn't about neural networks at all.", "In 1974, Paul Werbos took up the idea in his doctoral thesis at Harvard, and later applied it to neural networks.", "But this was the middle of the winter, and it didn't catch on.", "In San Diego, the psychologist David Rumelhart worked it out again.", "He was joined by Geoffrey Hinton, who had stuck with neural networks even after his own adviser gave up on them."]),
 ("nature", ["October 1986. The journal Nature publishes a paper just four pages long.", "Its authors are Rumelhart, Hinton, and Ronald Williams.", "They showed something remarkable. Nobody told the hidden neurons what to look for.", "During training, those neurons came to represent important features of the problem, on their own.", "The machine wasn't only finding answers. It was finding out what matters."]),
 ("talk", ["Around the same time, Terrence Sejnowski and Charles Rosenberg gave a network some English text, and trained it to read aloud.", "It had 309 units, and 18,629 weights.", "At first, it babbled.", "Then, little by little, the sounds came closer to speech.", "Nobody had typed in the rules of English pronunciation. If you've ever tried to learn them, you know how much that says."]),
 ("zip", ["Then came a harder test. Handwriting.", "At Bell Labs in Holmdel, New Jersey, Yann LeCun's team worked with 9,298 digits, taken from real mail that had passed through Buffalo.", "To a computer, a digit is only a grid of numbers. Sixteen by sixteen. Dark here, light there.", "Slide the same seven a little to one side, and the numbers all move. To a plain network, it looks like a new picture.", "They needed a network that could see."]),
 ("window", ["Clue number four. The small window.", "The hint came from biology. In 1959, David Hubel and Torsten Wiesel described cells in a cat's brain that respond to edges, each in its own small patch of the view.", "In 1980, in Japan, Kunihiko Fukushima published a layered network inspired by that work.", "LeCun's team trained a network of that kind with backpropagation.", "Take a small window, and slide it across the whole picture, looking for one thing. Say, a slanted edge.", "The same few weights are used everywhere. So an edge is an edge, wherever it sits.", "This is called a convolutional network."]),
 ("steps", ["Clue number five. From simple to complex.", "The first layer finds small edges. The next one combines them into corners and curves.", "The last layers put the pieces together, and vote. Ten outputs, one for each digit.", "Nobody designed those windows by hand. The network learned them, from errors passed backward.", "And because the weights are shared, nearly 65,000 connections needed fewer than 10,000 weights."]),
 ("bank", ["The network could set aside digits it wasn't sure about, roughly nine in a hundred. Of the rest, it got only one in a hundred wrong.", "By 1996, banks in the United States were using this technology to read checks.", "Two years later, its makers reported that it was reading millions of checks a month.", "Somebody's rent. Somebody's birthday money. Read by a machine that had learned from its mistakes."]),
 ("winter", ["It should have been the start of everything. It wasn't.", "Networks with many layers were slow to train. And on the long way back, the blame often faded to almost nothing before it reached the first layers.", "In 1991, a student in Germany, Sepp Hochreiter, spelled out why.", "Meanwhile, simpler methods trained faster, and often worked better.", "Through the 1990s and into the 2000s, much of the field moved on.", "A few people stayed. They thought the idea was right, and that something was still missing."]),
 ("close", ["Let's review the record.", "Hidden layers. Neurons in between can solve what one neuron can't.", "Backpropagation. Pass the error back, and share the blame.", "Downhill. Many small steps toward fewer mistakes.", "Convolution. One small window, used everywhere.", "The networks behind today's A.I. are still trained this way. Pass the error back. Adjust. Repeat.", "So what was missing? Faster machines. And far more examples to learn from.", "In 2012, both arrived at once, in a contest about pictures.", "The story continues, in Part Three."]),
]
KO = [
 ("open", ["1980년대, 뉴욕주 버펄로. 우체국에 편지 봉투가 쏟아집니다. 손으로 휘갈겨 쓴 우편번호도 많습니다.", "이 숫자를 보세요. 4일까요, 9일까요?", "우리는 바로 압니다. 그럼 그 규칙을 적어 볼까요.", "4는 위가 열리기도, 닫히기도 합니다. 7에는 줄이 붙고, 2에는 고리가 생깁니다.", "똑같이 쓰는 사람은 없습니다.", "1989년, 한 기계가 그 글씨를 읽는 법을 배웠습니다.", "그 비결은, 누구의 탓이냐는 질문에서 시작됩니다."]),
 ("title", ["인공지능, 2부. 누구의 탓인가."]),
 ("recap", ["1부에서 기계는, 틀리면서 배웠습니다. 가중치를 고칠 수 있는, 인공 뉴런 하나였지요.", "하지만 뉴런 하나는, 곧은 선 하나만 긋습니다.", "그래서 이 규칙은 배울 수 없었습니다. 스위치가 꼭 하나만 켜졌을 때, 예.", "빠져나갈 길은, 뉴런을 여러 층으로 쌓는 것이었습니다.", "연구자들도 알고 있었습니다. 없었던 것은, 그것을 가르칠 좋은 방법입니다."]),
 ("layer", ["단서 하나. 숨은 층.", "가운데에 뉴런을 하나 더 둡니다. 스위치가 둘 다 켜졌을 때만 켜집니다.", "이제 마지막 뉴런은 세 목소리를 듣습니다. 두 스위치는 찬성. 가운데 뉴런은 반대, 그것도 두 배로 크게.", "하나만 켜지면, 답은 예. 둘 다 켜지면, 가운데 뉴런이 눌러 버려서, 답은 아니요.", "불가능했던 규칙이, 사이에 놓인 뉴런 하나로 풀립니다.", "질문도 답도 아니어서, 숨은 층이라 부릅니다. 가르치기 어려운 까닭도 바로 그것입니다."]),
 ("blame", ["단서 둘. 탓을 나누기.", "식당을 떠올려 봅시다. 수프가 되돌아왔습니다. 너무 짭니다.", "간은 주방장이 맞췄고, 육수는 요리사가 냈고, 소금은 누군가 사 왔습니다. 누가, 얼마나 고쳐야 할까요?", "거꾸로 따라가 봅니다. 식탁에서 주방장으로, 육수로, 소금으로.", "실수에 영향을 많이 준 쪽이, 탓도 많이 가져갑니다.", "신경망도 똑같이 할 수 있습니다. 끝에서 나온 오차를, 같은 연결을 따라 한 층씩 뒤로 보냅니다.", "모든 가중치가 제 몫을 받습니다. 이 방법이, 역전파입니다."]),
 ("down", ["단서 셋. 내리막.", "짙은 안개 속, 산 위에 서 있다고 해 봅시다. 골짜기로 가고 싶지만, 보이지 않습니다.", "발밑의 기울기는 느껴집니다. 그래서 아래로 작게 한 걸음. 또 한 걸음.", "신경망에서 높이는 오차입니다. 낮아질수록, 덜 틀립니다.", "역전파는 어느 쪽이 아래인지를, 모든 가중치에 한꺼번에 알려 줍니다.", "한 걸음, 확인, 다시 한 걸음. 수천 번. 이것이 학습입니다."]),
 ("who", ["누가 생각해 냈을까요? 답은 하나가 아닙니다.", "1970년, 핀란드의 학생 세포 린나인마가 석사 논문에서 핵심 계산을 설명합니다. 신경망 이야기는 아니었습니다.", "1974년, 폴 워보스가 하버드 박사 논문에서 이 생각을 다루고, 뒤에 신경망에 적용합니다.", "하지만 겨울 한가운데였고, 널리 퍼지지 못했습니다.", "샌디에이고에서, 심리학자 데이비드 러멜하트가 이 방법을 다시 찾아냅니다.", "제프리 힌턴이 함께합니다. 지도 교수가 신경망을 포기한 뒤에도, 놓지 않은 사람입니다."]),
 ("nature", ["1986년 10월. 학술지 네이처에, 네 쪽짜리 논문이 실립니다.", "저자는 러멜하트, 힌턴, 그리고 로널드 윌리엄스.", "놀라운 것을 보여 줍니다. 숨은 뉴런에게 무엇을 보라고, 아무도 말하지 않았습니다.", "그런데 학습하는 동안, 스스로 문제의 중요한 특징을 나타내게 된 겁니다.", "기계는 답만 찾은 것이 아닙니다. 무엇이 중요한지를 찾아냈습니다."]),
 ("talk", ["비슷한 때, 테런스 세즈노스키와 찰스 로젠버그는, 신경망에게 영어 글을 소리 내어 읽도록 가르칩니다.", "유닛 309개, 가중치는 18,629개.", "처음에는, 옹알이를 했습니다.", "그러다 조금씩, 말소리에 가까워졌습니다.", "영어 발음 규칙을 넣어 준 사람은 없습니다. 영어 발음을 배워 봤다면, 얼마나 대단한지 아실 겁니다."]),
 ("zip", ["그리고 더 어려운 시험이 옵니다. 손글씨.", "뉴저지 홈델의 벨 연구소. 얀 르쿤의 연구팀은 버펄로를 거쳐 간 진짜 우편물에서 나온 숫자, 9,298개를 다룹니다.", "컴퓨터에게 숫자 그림은, 수의 격자일 뿐입니다. 가로 열여섯, 세로 열여섯. 여기는 진하고, 저기는 옅고.", "같은 7을 옆으로 조금만 밀어도, 수가 모두 자리를 옮깁니다. 평범한 신경망에게는, 새 그림처럼 보입니다.", "볼 줄 아는 신경망이 필요했습니다."]),
 ("window", ["단서 넷. 작은 창.", "실마리는 생물학에 있었습니다. 1959년, 데이비드 허블과 토르스텐 비셀은, 고양이 뇌에서 시야의 좁은 자리에 놓인 가장자리에 반응하는 세포를 보고합니다.", "1980년, 일본의 후쿠시마 구니히코는 여기서 영감을 얻은, 여러 층의 신경망을 발표합니다.", "르쿤의 연구팀은 그런 신경망을, 역전파로 가르칩니다.", "작은 창 하나를, 그림 전체에 밀고 다니며 한 가지만 찾습니다. 이를테면, 비스듬한 가장자리.", "어디서나 똑같은 가중치 몇 개를 씁니다. 그래서 어디에 있든, 가장자리는 가장자리입니다.", "이것이, 합성곱 신경망입니다."]),
 ("steps", ["단서 다섯. 단순한 것에서 복잡한 것으로.", "첫 층은 작은 가장자리를 찾고, 다음 층은 그것을 모아 모서리와 곡선을 만듭니다.", "마지막 층들은 조각을 맞춰, 투표합니다. 출력은 열 개. 숫자마다 하나씩.", "그 창을 사람이 설계하지 않았습니다. 거꾸로 전해진 오차로, 신경망이 스스로 배웠습니다.", "가중치를 함께 쓰니, 연결은 6만 5천 개에 가까워도, 가중치는 만 개가 안 됩니다."]),
 ("bank", ["신경망은 자신 없는 숫자를 따로 빼놓을 수 있었습니다. 백 개에 아홉 개쯤. 나머지에서 틀린 것은, 백 개에 하나뿐.", "1996년 무렵, 미국의 은행들은 이 기술로 수표를 읽습니다.", "2년 뒤, 만든 사람들은 한 달에 수백만 장을 읽는다고 밝힙니다.", "누군가의 집세, 누군가의 생일 용돈. 실수에서 배운 기계가, 그것을 읽었습니다."]),
 ("winter", ["모든 것의 시작이어야 했습니다. 그렇지 않았습니다.", "층이 많은 신경망은 학습이 느렸습니다. 게다가 되돌아가는 먼 길에서, 탓은 앞쪽 층에 닿기도 전에 거의 사라지곤 했습니다.", "1991년, 독일의 학생 제프 호흐라이터가 그 까닭을 밝힙니다.", "그사이 더 단순한 방법들은 빨리 배웠고, 더 나을 때도 많았습니다.", "1990년대를 지나 2000년대까지, 많은 연구자가 떠나갔습니다.", "몇 사람은 남았습니다. 생각은 옳고, 무언가 빠져 있을 뿐이라고 믿었습니다."]),
 ("close", ["기록을 정리합니다.", "숨은 층. 하나로 안 되는 일을, 사이의 뉴런이 푼다.", "역전파. 오차를 뒤로 보내, 탓을 나눈다.", "내리막. 작은 걸음으로, 덜 틀리는 쪽으로.", "합성곱. 작은 창 하나를, 어디서나 쓴다.", "오늘날 인공지능의 신경망도, 여전히 이렇게 배웁니다. 오차를 보내고, 고치고, 되풀이합니다.", "그럼 무엇이 빠져 있었을까요? 더 빠른 기계, 그리고 훨씬 더 많은 보기입니다.", "2012년, 그 둘이 한꺼번에 도착합니다. 그림을 알아맞히는 대회에서.", "3부에서, 이어집니다."]),
]
SHOW = {"today's A.I.": "today's AI", "가로 열여섯, 세로 열여섯": "가로 16, 세로 16"}
SOURCES = [
 "https://www.doi.org/10.1038/323533A0",
 "https://apps.dtic.mil/sti/pdfs/ADA164453.pdf",
 "https://en.wikipedia.org/wiki/Seppo_Linnainmaa",
 "https://en.wikipedia.org/wiki/Paul_Werbos",
 "https://arxiv.org/pdf/1404.7828",
 "https://groups.inf.ed.ac.uk/aics_history/AICSCSHistory_Interview005_GeoffreyHinton_publish.pdf",
 "https://content.wolfram.com/sites/13/2018/02/01-1-10.pdf",
 "https://papers.nips.cc/paper/1989/hash/53c3bce66e43be4f209556518c2fcb54-Abstract.html",
 "https://www.guinnessworldrecords.com/world-records/760232-first-neural-network-to-identify-handwritten-characters",
 "https://ethw.org/Milestones:Convolutional_Neural_Networks%2C_1989",
 "https://www.doi.org/10.1007/BF00344251",
 "https://gwern.net/doc/ai/nn/cnn/1998-lecun.pdf",
]
INFO = {
 "title": "Who Is to Blame? How Neural Networks Learn | Artificial Intelligence, Part 2",
 "summary": "If a network of thousands of weights gives the wrong answer, which one is to blame? From a forgotten thesis to the 1986 paper that revived neural networks, and a machine that learned to read handwriting: this is backpropagation, explained from the very beginning. Part 2 of a documentary series on AI.",
 "chapters": {"open": "Four or nine?", "recap": "The unsolved problem", "layer": "Clue 1. The hidden layer", "blame": "Clue 2. Sharing the blame", "down": "Clue 3. Downhill", "who": "Who invented it?", "nature": "Four pages in Nature", "talk": "The network that babbled", "zip": "Reading handwriting", "window": "Clue 4. The small window", "steps": "Clue 5. From simple to complex", "bank": "Millions of checks", "winter": "The second winter", "close": "Reviewing the record"},
 "tags": ["backpropagation", "neural network", "artificial intelligence", "convolutional neural network", "gradient descent", "history of AI", "documentary"],
 "sources": SOURCES,
}
INFO_KO = {
 "title": "누구의 탓인가, 신경망이 배우는 법 | AI 다큐 2부: 역전파와 손글씨",
 "summary": "수많은 가중치 중 어느 것 때문에 틀렸을까요? 잊힌 논문에서 1986년의 네 쪽짜리 논문, 그리고 손글씨를 읽은 기계까지. 역전파를 처음부터 쉽게 설명합니다. AI를 처음부터 배우는 다큐멘터리의 2부입니다.",
 "chapters": {"open": "4일까, 9일까", "recap": "풀지 못한 문제", "layer": "단서 1. 숨은 층", "blame": "단서 2. 탓을 나누기", "down": "단서 3. 내리막", "who": "누가 만들었나", "nature": "네이처의 네 쪽", "talk": "옹알이하는 신경망", "zip": "손글씨 읽기", "window": "단서 4. 작은 창", "steps": "단서 5. 단순한 것에서 복잡한 것으로", "bank": "수표 수백만 장", "winter": "두 번째 겨울", "close": "기록 정리"},
 "tags": ["역전파", "신경망", "인공지능", "합성곱 신경망", "경사 하강법", "인공지능 역사", "다큐멘터리"],
 "sources": SOURCES,
}
