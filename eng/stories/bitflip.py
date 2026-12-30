"""공대 사건 파일 5호. 반도체공학: 누가 비트를 뒤집었나 (소프트 에러). 근거는 docs/eng-bitflip.md. 영어 기본, 한국어 더빙과 자막"""
ID, SUBJECT, NO = "bitflip", "Semiconductors", 5
TITLE = "Who Flipped the Bit?"
SCENES = [
 ("open", ["May 18th, 2003. Election night in Belgium.", "In Schaerbeek, a district of Brussels, one computer reports something impossible.", "A candidate has more personal votes than the candidate's whole party list.", "Officials read the voting cards again, and the total changes.", "The difference is exactly four thousand ninety-six votes.", "Nobody had cast them. So where did they come from?"]),
 ("title", ["Today's case. Who flipped the bit?"]),
 ("bit", ["Clue number one. The bit.", "Inside a computer, a number is a row of ones and zeros.", "Each place is worth twice the one before it. One, two, four, eight.", "Keep doubling, and the thirteenth place is worth four thousand ninety-six.", "So if that single zero turns into a one, the count jumps by exactly that much.", "Experts tested the computer and went through the software. They found nothing wrong.", "Their conclusion? One bit in memory had flipped by itself."]),
 ("cell", ["Clue number two. Electric charge.", "So where does a bit live? Usually in a memory chip called dee-ram.", "Each bit has its own tiny cell, which works like a bucket for electrons.", "A full bucket means one value. An empty bucket means the other.", "A modern chip holds billions of these buckets.", "If something fills one by accident, the data changes, but nothing is broken.", "Engineers call that a soft error."]),
 ("intel", ["Belgium wasn't the first place this happened.", "In the late 1970s, Intel had a mystery of its own.", "Its memory chips kept losing data at random. Test the same chip again, and it worked perfectly.", "Two researchers, Timothy May and Murray Woods, went looking for the cause.", "The chip itself was fine. The trouble came from the package around it."]),
 ("package", ["To protect a chip, you seal it in a package. These were ceramic.", "But the ceramic held tiny traces of uranium and thorium.", "The factory reportedly stood on the Green River in Colorado, downstream from an old uranium mine.", "Its water carried radioactive material right into the ceramic.", "The box built to protect the chip was shooting at it."]),
 ("ion", ["Clue number three. Ionization.", "Uranium and thorium give off alpha particles. Two protons and two neutrons, moving fast.", "A sheet of paper can stop one. But here, the source was right next to the chip.", "As it plows through silicon, it knocks electrons loose all along its path.", "A single particle can free more than a million of them.", "They pour into a nearby bucket. Empty becomes full, and the bit flips."]),
 ("fix", ["Once they knew the cause, the fix was clear.", "Chipmakers switched to purer materials, and added shielding layers over the chips.", "Errors dropped. Case closed?", "Not quite. There was a second suspect, and no package could keep it out."]),
 ("cosmic", ["Clue number four. Cosmic rays.", "Exploding stars, and other violent events in space, throw out particles at incredible speed.", "When one hits our atmosphere, it shatters atoms in the air and sets off a shower of new particles.", "Some of those are neutrons. They have no electric charge, so they slip through most walls.", "In 1979, James Ziegler and William Lanford predicted that this shower could flip bits here on the ground.", "At first, many people doubted it. So how do you prove it?"]),
 ("test", ["IBM took the same kind of chips to different heights, and counted the errors.", "Near sea level, in Vermont. Then Boulder, Colorado. Then Leadville, more than ten thousand feet up.", "The higher they went, the more errors they saw.", "Then they took the chips two hundred meters underground, into a salt mine in Kansas.", "They waited. And they kept waiting.", "Not one soft error.", "Under all that rock, the cosmic rays couldn't reach them."]),
 ("hit", ["A neutron doesn't knock electrons loose on its own. But once in a while, it slams into a silicon nucleus.", "The pieces tear through the chip, and they leave a trail of loose electrons.", "One bucket fills. One bit flips.", "In 2010, the space probe Voyager 2 started sending home scrambled science data.", "Engineers traced it to a single bit that had changed from zero to one.", "They reset it from Earth, almost fourteen billion kilometers away."]),
 ("ecc", ["Clue number five. Error correction.", "You can't stop every particle. So engineers taught memory to repair itself.", "Put four bits inside three circles. Then add a check bit to each one, so every circle has an even number of ones.", "Now flip any bit. The circles that turn odd point straight to it.", "Flip it back, and the data is saved.", "Richard Hamming came up with this at Bell Labs, tired of a computer that quit at every error.", "Today, dee-dee-are five memory chips carry eight check bits for every hundred twenty-eight bits of data."]),
 ("wild", ["To be fair, particles aren't the only thing that breaks memory.", "A study of Google's servers found that most memory errors came from faulty hardware.", "Every year, more than eight percent of the memory modules had at least one error.", "That's why servers and spacecraft don't trust their memory. They check it."]),
 ("solve", ["So, back to Schaerbeek.", "The experts could say which bit had flipped. They couldn't say what flipped it.", "A cosmic ray is the most famous suspect. But it left no fingerprints.", "What caught the error was simple. The number was impossible, and somebody checked."]),
 ("close", ["Let's review the case.", "The bit. One place can be worth thousands.", "Charge. Memory is a bucket of electrons.", "Ionization. One particle can free a million electrons.", "Cosmic rays. The higher you go, the more bits flip.", "Error correction. A few extra bits can find the mistake.", "No memory is perfect. The good ones check themselves.", "See you in the next case file."]),
]
KO = [
 ("open", ["2003년 5월 18일. 벨기에의 선거 날 밤.", "브뤼셀의 스하르베이크에서, 컴퓨터 한 대가 불가능한 결과를 내놓습니다.", "한 후보의 개인 득표가, 그 정당 명부의 표보다 많았던 겁니다.", "투표 카드를 다시 읽자, 숫자가 달라졌습니다.", "차이는, 정확히 사천구십육 표.", "아무도 찍지 않은 표. 대체 어디서 온 걸까요?"]),
 ("title", ["오늘의 사건. 누가 비트를 뒤집었나."]),
 ("bit", ["첫 번째 단서, 비트입니다.", "컴퓨터 속의 숫자는, 0과 1이 늘어선 줄입니다.", "자리마다 값이 두 배가 됩니다. 일, 이, 사, 팔.", "계속 두 배로 가면, 열세 번째 자리의 값은 사천구십육.", "그 자리의 0 하나가 1로 바뀌면, 꼭 그만큼 숫자가 뛰는 거죠.", "전문가들은 컴퓨터와 프로그램을 검사했지만, 이상을 찾지 못했습니다.", "결론은, 메모리 속 비트 하나가 저절로 뒤집혔다는 것."]),
 ("cell", ["두 번째 단서, 전하입니다.", "비트는 어디에 살까요? 대개 디램이라는 메모리 칩입니다.", "비트마다 작은 방이 있고, 이 방은 전자를 담는 양동이와 같습니다.", "가득 찬 것과 빈 것이, 서로 다른 값을 뜻하죠.", "요즘 칩에는, 이런 양동이가 수십억 개 들어 있습니다.", "어쩌다 하나가 채워지면, 고장 난 곳은 없는데 값만 바뀝니다.", "이것을, 소프트 에러라고 합니다."]),
 ("intel", ["이런 일은, 벨기에가 처음이 아니었습니다.", "1970년대 말, 인텔도 같은 수수께끼를 만났죠.", "메모리 칩이 아무 때나 값을 잃는데, 다시 시험하면 멀쩡했습니다.", "연구원 티머시 메이와 머리 우즈가, 원인을 찾아 나섭니다.", "칩은 멀쩡했습니다. 문제는, 칩을 감싼 포장에서 나왔습니다."]),
 ("package", ["칩은 보호하려고 포장에 넣습니다. 이것은 세라믹이었죠.", "그런데 이 세라믹에, 우라늄과 토륨이 아주 조금 섞여 있었습니다.", "공장은 콜로라도의 그린강 가, 오래된 우라늄 광산의 하류에 있었다고 전해집니다.", "강물을 타고, 방사성 물질이 세라믹에 들어간 겁니다.", "칩을 지키려던 상자가, 칩을 쏘고 있었습니다."]),
 ("ion", ["세 번째 단서, 이온화입니다.", "우라늄과 토륨은 알파 입자를 냅니다. 양성자 둘과 중성자 둘이, 빠르게 날아가죠.", "종이 한 장이면 막히지만, 여기서는 칩 바로 곁에 있었습니다.", "실리콘을 뚫고 가며, 길을 따라 전자를 떼어 냅니다.", "입자 하나가, 백만 개가 넘는 전자를 풀어놓을 수 있습니다.", "전자가 양동이로 쏟아져 빈 것이 가득 차면, 비트가 뒤집힙니다."]),
 ("fix", ["원인을 알자, 해결책도 분명해졌습니다.", "더 순수한 재료를 쓰고, 칩 위에 막는 층을 덮었습니다.", "오류가 줄었습니다. 사건 종결일까요?", "아직입니다. 어떤 포장으로도 못 막는, 두 번째 용의자가 있었죠."]),
 ("cosmic", ["네 번째 단서, 우주선입니다. 우주에서 오는 입자죠.", "별의 폭발 같은 격렬한 사건이, 입자를 엄청난 속도로 내뿜습니다.", "그 입자가 대기에 부딪히면, 공기 속 원자를 부수며 새 입자를 소나기처럼 쏟아 냅니다.", "그중 하나가 중성자입니다. 전하가 없어서, 웬만한 벽은 뚫고 지나가죠.", "1979년, 지글러와 랜퍼드는 이 소나기가 땅 위의 비트도 뒤집을 수 있다고 예측합니다.", "처음에는 의심이 많았습니다. 어떻게 증명할까요?"]),
 ("test", ["아이비엠은 같은 종류의 칩을 여러 높이에 두고, 오류를 셌습니다.", "바다 높이에 가까운 버몬트, 콜로라도의 볼더, 그리고 해발 3천 미터가 넘는 레드빌.", "높이 올라갈수록, 오류가 늘었습니다.", "이번에는, 캔자스의 소금 광산. 땅속 200미터로 내려갑니다.", "기다리고, 또 기다렸습니다.", "소프트 에러는, 하나도 없었습니다.", "두꺼운 바위 아래로는, 우주선이 닿지 못한 겁니다."]),
 ("hit", ["중성자는 혼자서는 전자를 떼어 내지 못합니다. 하지만 가끔, 실리콘 원자핵을 들이받죠.", "깨진 조각이 칩을 뚫고 가며, 풀려난 전자를 남깁니다.", "양동이 하나가 차고, 비트 하나가 뒤집힙니다.", "2010년에는, 우주 탐사선 보이저 2호가 뒤섞인 자료를 보내기 시작합니다.", "원인은, 0에서 1로 바뀐 비트 단 하나였습니다.", "지구에서 약 140억 킬로미터 떨어진 그 비트를, 신호를 보내 되돌렸죠."]),
 ("ecc", ["다섯 번째 단서, 오류 정정입니다.", "입자를 다 막을 수는 없으니, 메모리가 스스로 고치게 했습니다.", "비트 네 개를 세 원 안에 놓습니다. 원마다 검사 비트를 더해, 1의 개수를 짝수로 맞추죠.", "이제 하나를 뒤집으면, 홀수가 된 원들이 범인을 가리킵니다.", "그 비트를 되돌리면, 자료는 무사합니다.", "벨 연구소의 리처드 해밍이, 오류마다 멈추는 컴퓨터에 지쳐 떠올린 방법입니다.", "요즘 디디알 파이브 메모리 칩은, 128비트마다 검사 비트 여덟 개를 둡니다."]),
 ("wild", ["물론, 메모리 오류가 모두 입자 탓은 아닙니다.", "구글의 서버를 조사하니, 대부분은 부품의 결함 때문이었습니다.", "해마다 메모리 모듈의 8퍼센트 넘게, 오류를 한 번 이상 겪었죠.", "그래서 서버와 우주선은, 메모리를 믿지 않고 검사합니다."]),
 ("solve", ["다시, 스하르베이크로 돌아가 봅시다.", "전문가들은 어느 비트인지는 알아냈지만, 무엇이 뒤집었는지는 밝히지 못했습니다.", "가장 유명한 용의자는 우주선이지만, 지문은 남지 않았죠.", "오류를 잡아낸 건 단순했습니다. 말이 안 되는 숫자를, 누군가 확인한 겁니다."]),
 ("close", ["사건을 정리하죠.", "비트. 한 자리가, 수천의 값을 가진다.", "전하. 메모리는, 전자를 담는 양동이다.", "이온화. 입자 하나가, 전자 백만 개를 푼다.", "우주선. 높이 갈수록, 비트가 더 뒤집힌다.", "오류 정정. 검사 비트 몇 개가, 잘못을 찾아낸다.", "완벽한 메모리는 없습니다. 좋은 메모리는, 스스로 검사합니다.", "다음 사건 파일에서, 만나겠습니다."]),
]
SHOW = {"four thousand ninety-six": "4,096", "dee-ram": "DRAM", "dee-dee-are five": "DDR5", "hundred twenty-eight": "128", "사천구십육": "4,096", "일, 이, 사, 팔": "1, 2, 4, 8", "디램이라는": "디램(DRAM)이라는", "아이비엠은": "IBM은", "디디알 파이브": "DDR5"}
SOURCES = [
 "https://en.wikipedia.org/wiki/Electronic_voting_in_Belgium",
 "https://www.dekamer.be/FLWB/PDF/51/0001/51K0001002.pdf",
 "https://ieeexplore.ieee.org/document/1479948/",
 "https://eds.ieee.org/images/files/Education/terrestrial_radiation_induced_soft_errors_in_integrated_circuits.pdf",
 "https://www.osti.gov/biblio/248100",
 "https://www.jpl.nasa.gov/news/engineers-diagnosing-voyager-2-data-system-update",
 "https://history.computer.org/pioneers/hamming.html",
 "https://research.google/pubs/dram-errors-in-the-wild-a-large-scale-field-study/",
]
INFO = {
 "title": "4,096 Votes From Nowhere: How Cosmic Rays Can Flip a Bit | Soft Errors",
 "summary": "In 2003, a Belgian computer added 4,096 votes that nobody had cast. The trail leads from a tiny bucket of electrons to a radioactive chip package, a salt mine in Kansas and particles from space. Follow five clues to find out what a soft error is, and how memory repairs itself.",
 "chapters": {"open": "The impossible number", "bit": "Clue 1. The bit", "cell": "Clue 2. Electric charge", "intel": "Intel's mystery", "package": "The radioactive package", "ion": "Clue 3. Ionization", "fix": "A second suspect", "cosmic": "Clue 4. Cosmic rays", "test": "The salt mine test", "hit": "Voyager 2's flipped bit", "ecc": "Clue 5. Error correction", "wild": "Memory in the real world", "solve": "Back to Schaerbeek", "close": "Reviewing the case"},
 "tags": ["soft error", "bit flip", "cosmic rays", "DRAM", "semiconductors", "error correction", "Hamming code", "engineering"],
 "sources": SOURCES,
}
INFO_KO = {
 "title": "아무도 찍지 않은 4,096표 | 우주에서 온 입자가 비트를 뒤집는다? 소프트 에러",
 "summary": "2003년 벨기에의 컴퓨터가, 아무도 찍지 않은 4,096표를 더했습니다. 전자를 담는 양동이, 방사능이 섞인 칩 포장, 캔자스의 소금 광산, 우주에서 온 입자까지. 단서 다섯 개로 소프트 에러와 오류 정정을 추적합니다.",
 "chapters": {"open": "불가능한 숫자", "bit": "단서 1. 비트", "cell": "단서 2. 전하", "intel": "인텔의 수수께끼", "package": "방사능이 섞인 포장", "ion": "단서 3. 이온화", "fix": "두 번째 용의자", "cosmic": "단서 4. 우주선", "test": "소금 광산 실험", "hit": "보이저 2호의 비트", "ecc": "단서 5. 오류 정정", "wild": "현실의 메모리", "solve": "다시 스하르베이크로", "close": "사건 정리"},
 "tags": ["반도체공학", "소프트 에러", "비트 플립", "우주선", "디램", "오류 정정", "해밍 코드"],
 "sources": SOURCES,
}
