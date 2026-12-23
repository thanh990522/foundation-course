# -*- coding: utf-8 -*-
"""Lesson 30 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 30.
Listening: VOA Learning English "Lincoln's Cottage: a Country House for the President" (voa/30_p1.txt, full episode) and
"Philadelphia: a City Famous for its History" (voa/30_p2.txt, full episode). Passage 3: Wikipedia, "Imperial City of Huế" and
"Complex of Huế Monuments" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening form completion + sentence completion · multiple choice + matching;
Reading TFNG + short-answer questions · matching headings + summary with a word list · matching features + choose TWO;
Writing Task 1 two pie charts · Task 2 two-part question."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 30
LESSON = dict(
    num="30", file="Lesson30_Have_You_Been_There_Before.html",
    title="Have You Been There Before?", h1="Have you been there before?", h1sub="I’ve visited Hue twice. My first visit was three years ago.",
    src="Lesson 30 · A1 → A2 · V39, V42, V43 · G20, G23", icons="🧳🚆📸📔⭐🏯",
    nav_vocab="🧳", prev="29", vocab_tag="Coming and going · trips · how many times · 20 words + extras",
    vocab_title="Trips and experiences · 20 lesson words + extras",
    grammar_tag="Present perfect or past simple · be / have / do",
    g1_label="have + V3 or V2?", g1_title="1 · Present perfect or past simple? · be / have / do",
    sp1_label="Part 1 · travel", sp1_h3="Part 1 · Interview: have you ever …?", main="#3a5f8f",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 29 ----------------
WARMUP = [
    ("I have lived in Hanoi <B> 2019.", ["for", "ago", "since"], "since", "2019 là mốc thời gian → since."),
    ("She has studied English <B> eight months.", ["since", "for", "from"], "for", "eight months là khoảng thời gian → for."),
    ("I enrolled in the course two months <B>.", ["ago", "since", "for"], "ago", "Quá khứ đơn (enrolled) + khoảng thời gian + ago."),
    ("How long <B> you worked here?", ["did", "are", "have"], "have", "How long + have + S + V3?"),
    ("The library is open <B> 8 a.m. to 9 p.m.", ["from", "since", "until"], "from", "from … to … = từ … đến …"),
    ("Please wait here <B> the teacher comes back.", ["since", "until", "for"], "until", "until = cho đến khi."),
    ("I <B> classes twice a week.", ["attend", "enrol", "graduate"], "attend", "attend classes = đi học (đều đặn)."),
    ("You need a <B> to teach in a school.", ["colleague", "beginner", "qualification"], "qualification", "qualification = bằng cấp, chứng chỉ."),
    ("She only works four hours a day. She has a <B> job.", ["full-time", "part-time", "intermediate"], "part-time", "part-time = bán thời gian."),
    ("My <B> helps me when the computer stops working.", ["colleague", "progress", "skill"], "colleague", "colleague = đồng nghiệp."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Coming and going · đi và về", [
        ("come from", "/kʌm frɒm/", "đến từ", "be born in a place or live there", "Our guide comes from a small village near Hue.", "🌏"),
        ("come back", "/kʌm ˈbæk/", "quay lại, trở về", "return to a place", "We came back from Da Lat on Sunday evening.", "🔙"),
        ("come in", "/kʌm ˈɪn/", "đi vào, mời vào", "enter a room or a building", "The door is open. Please come in and sit down.", "🚪"),
        ("go away", "/ɡəʊ əˈweɪ/", "đi xa, đi nghỉ", "leave your home for a holiday or a trip", "We usually go away for a week in the summer.", "🧳"),
        ("go home", "/ɡəʊ ˈhəʊm/", "về nhà", "return to the place where you live", "It was late, so we decided to go home.", "🏠"),
    ]),
    ("2 · On a journey · trên chuyến đi", [
        ("take a train", "/teɪk ə treɪn/", "đi tàu hoả", "travel somewhere by train", "We took a train from Hanoi to Hue.", "🚆"),
        ("arrive", "/əˈraɪv/", "đến nơi", "reach the place where you are going", "The train arrived in Hue at six in the morning.", "🛬"),
        ("leave", "/liːv/", "rời đi, khởi hành", "go away from a place", "Our bus leaves at eight thirty.", "🛫"),
        ("return", "/rɪˈtɜːn/", "trở lại", "go or come back to a place", "She returned to her home town after ten years.", "🔁"),
        ("return journey", "/rɪˈtɜːn ˌdʒɜːni/", "chuyến về, chuyến quay lại", "the trip back to where you started, or a trip to a place again", "The return journey was quicker because there was no traffic.", "🔄"),
    ]),
    ("3 · A trip to remember · chuyến đi đáng nhớ", [
        ("first visit", "/ˌfɜːst ˈvɪzɪt/", "lần thăm đầu tiên", "the first time you go to a place", "On my first visit to Hanoi, I got lost twice.", "🥇"),
        ("take a photo", "/teɪk ə ˈfəʊtəʊ/", "chụp ảnh", "make a picture with a camera or a phone", "Can you take a photo of us in front of the gate?", "📸"),
        ("travel diary", "/ˈtrævl ˌdaɪəri/", "nhật ký du lịch", "a book where you write about your trips", "I write a few lines in my travel diary every evening.", "📔"),
        ("highlight", "/ˈhaɪlaɪt/", "điểm nổi bật, phần hay nhất", "the best or most exciting part of something", "The highlight of the trip was a boat ride on the river.", "⭐"),
        ("discover", "/dɪˈskʌvə/", "khám phá, phát hiện", "find something for the first time", "We discovered a small café behind the market.", "🔍"),
        ("souvenir", "/ˌsuːvəˈnɪə/", "quà lưu niệm", "a thing you buy to remember a place", "I bought a conical hat as a souvenir.", "🎁"),
    ]),
    ("4 · How many times? · bao nhiêu lần", [
        ("once", "/wʌns/", "một lần", "one time", "I have been to Da Nang once.", "1️⃣"),
        ("twice", "/twaɪs/", "hai lần", "two times", "She has visited Hue twice.", "2️⃣"),
        ("several times", "/ˈsevrəl taɪmz/", "vài lần", "more than two times, but not many times", "We have taken that train several times.", "🔢"),
    ]),
    ("5 · Present perfect words · từ đi với hiện tại hoàn thành", [
        ("ever", "/ˈevə/", "đã từng (trong câu hỏi)", "at any time in your life", "Have you ever travelled by night train?", "❓"),
        ("never", "/ˈnevə/", "chưa bao giờ", "not at any time", "I have never seen snow.", "🚫"),
        ("recently", "/ˈriːsntli/", "gần đây", "not long ago", "I have recently started a travel diary.", "🕒"),
        ("so far", "/səʊ ˈfɑː/", "cho đến nay", "until now", "So far, we have visited three museums.", "📍"),
    ]),
]

MATCH = {
    "left": ["recently", "so far", "once", "twice", "several times", "first visit", "return journey", "travel diary", "highlight", "discover"],
    "right": [
        ("a", "find something for the first time"),
        ("b", "two times"),
        ("c", "the best or most exciting part of something"),
        ("d", "not long ago"),
        ("e", "the first time you go to a place"),
        ("f", "one time"),
        ("g", "a book where you write about your trips"),
        ("h", "until now"),
        ("i", "more than two times, but not many times"),
        ("j", "the trip back to where you started, or a trip to a place again"),
    ],
    "key": {"1": "d", "2": "h", "3": "f", "4": "b", "5": "i", "6": "e", "7": "j", "8": "g", "9": "c", "10": "a"},
}

SPELL = [
    ("gần đây", "recently", "L30-V1"), ("cho đến nay", "so far", "L30-V2"), ("một lần", "once", "L30-V3"),
    ("hai lần", "twice", "L30-V4"), ("vài lần", "several times", "L30-V5"),
    ("đến nơi", "arrive", ""), ("trở lại", "return", ""), ("quà lưu niệm", "souvenir", ""), ("khám phá", "discover", ""), ("điểm nổi bật", "highlight", ""),
]

BANK = {
    "words": ["come from", "come back", "come in", "go away", "go home", "take a photo", "take a train", "arrive", "leave", "return"],
    "items": [
        ("Where do you ", "? — I'm from Hue.", "come from"),
        ("Mum, what time will you ", " from work today?", "come back"),
        ("Hello! The door is open. Please ", ".", "come in"),
        ("We want to ", " for a few days and stay by the sea.", "go away"),
        ("It's very late. Let's ", " now.", "go home"),
        ("Stand next to the gate and smile. I'll ", " of you.", "take a photo"),
        ("It is cheaper to ", " than to fly to Hue.", "take a train"),
        ("What time does the bus ", " in Da Nang?", "arrive"),
        ("Hurry up! The train will ", " in five minutes.", "leave"),
        ("I hope to ", " to this beautiful city one day.", "return"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("Hiện tại hoàn thành hay quá khứ đơn?", ["Thì", "Dùng khi · từ đi kèm", "Ví dụ"], [
        ["<b>have / has + V3</b> (hiện tại hoàn thành)", "trải nghiệm, không nói thời gian · ever, never, once, twice, several times, so far, recently", "I [[have visited]] Hue [[twice]]."],
        ["<b>V2 / V-ed</b> (quá khứ đơn)", "thời gian đã qua, cụ thể · ago, yesterday, last year, in 2022, when …", "My first visit [[was]] three years [[ago]]."],
        ["Hỏi trải nghiệm → hỏi chi tiết", "Have you ever …? → When / Where / Who … did you …?", "[[Have]] you ever [[been]] to Hue? — Yes. [[When did]] you go? — Last year."],
    ], "Nói <b>đã từng</b> (không cần thời gian) → have + V3. Nói <b>khi nào</b> (thời gian đã qua) → V2."),
    ("Câu hỏi, phủ định và trả lời ngắn", ["Mẫu", "Nghĩa · trả lời", "Ví dụ"], [
        ["Have / Has + S + (ever) + V3?", "Yes, I have. / No, I haven't.", "[[Has]] she ever [[taken]] a night train? — No, she [[hasn't]]."],
        ["S + have / has + <b>not / never</b> + V3", "phủ định của hiện tại hoàn thành", "I [[have not]] seen every attraction. · I [[have never]] been to Hue."],
        ["Did + S + V1? · S + did not + V1", "câu hỏi / phủ định của quá khứ đơn", "[[Did]] you [[go]] there last year? — No, I [[didn't]]."],
    ], "Sau <b>did</b> dùng V1 (go, see, take), không dùng V2. <b>been to</b> = đã đến và đã về; <b>gone to</b> = đã đi và chưa về."),
    ("Trợ động từ be / have / do", ["Trợ động từ", "Dùng với", "Ví dụ"], [
        ["<b>do / does / did</b>", "hiện tại đơn và quá khứ đơn (câu hỏi, phủ định)", "[[Do]] you travel often? · I [[didn't]] take any photos."],
        ["<b>have / has</b>", "hiện tại hoàn thành", "[[Have]] you [[returned]] from your trip?"],
        ["<b>am / is / are · was / were</b>", "câu với be và thì tiếp diễn", "We [[were]] tired. · They [[are]] leaving now."],
    ], "Trả lời ngắn bằng chính trợ động từ: <i>Did you …? — Yes, I did.</i> · <i>Have you …? — Yes, I have.</i> · <i>Were you …? — Yes, I was.</i>"),
]
ERRORS = [
    ("I have visited Hue last year.", "I visited Hue last year."),
    ("Did you ever been to Hue?", "Have you ever been to Hue?"),
    ("When have you arrived?", "When did you arrive?"),
    ("She has took many photos.", "She has taken many photos."),
    ("Did you went there last summer?", "Did you go there last summer?"),
    ("I visited Hue twice so far.", "I have visited Hue twice so far."),
]

GP1 = [
    ("I <B> Hue twice.", ["have visited", "visited", "visit"], "have visited", "Trải nghiệm, không nói thời gian (twice) → hiện tại hoàn thành."),
    ("We <B> a night train three years ago.", ["have taken", "took", "take"], "took", "three years ago → quá khứ đơn."),
    ("<B> you ever been to Da Nang?", ["Did", "Do", "Have"], "Have", "ever + been → Have you ever been …?"),
    ("When <B> you come back from Hue?", ["did", "have", "are"], "did", "When hỏi thời gian đã qua → did + V1."),
    ("So far, I <B> ten pages in my travel diary.", ["wrote", "have written", "write"], "have written", "so far = cho đến nay → have + V3."),
    ("She <B> home late last night.", ["has gone", "goes", "went"], "went", "last night → quá khứ đơn."),
    ("Have you taken any photos? — Yes, I <B>.", ["did", "am", "have"], "have", "Câu hỏi Have …? → trả lời Yes, I have."),
    ("<B> you tired after the journey yesterday?", ["Did", "Were", "Have"], "Were", "tired là tính từ → dùng be (were) ở quá khứ."),
]

GP1B = [
    ("I have ", " Hue twice. (visit)", "visited", "visited", "L30-G1"),
    ("We ", " a train three years ago. (take)", "took", "took", "L30-G2"),
    ("I ", " not seen every attraction.", "have", "have", "L30-G3"),
    ("", " you go there last year?", "Did", "Did", "L30-G4"),
    ("When did you ", " home? (return)", "return", "return", "L30-G5"),
    ("She has ", " many photographs. (take)", "taken", "taken", "L30-G6"),
    ("Have you ever ", " to Da Nang? (be)", "been", "been", ""),
    ("I ", " my grandparents last weekend. (visit)", "visited", "visited", ""),
]

GP2 = [
    ("I / visit / Hue / twice → <b>present perfect</b>", "I have visited Hue twice.", "I have visited Hue twice|I've visited Hue twice|I have been to Hue twice|I've been to Hue twice"),
    ("we / take / a train / three years ago → <b>past simple</b>", "We took a train three years ago.", "We took a train three years ago|We took the train three years ago|We took a train 3 years ago|We took the train 3 years ago"),
    ("you / ever / be / to Hue? → <b>question</b>", "Have you ever been to Hue?", "Have you ever been to Hue"),
    ("When / you / come back / from Hue? → <b>past simple</b>", "When did you come back from Hue?", "When did you come back from Hue"),
    ("she / never / take / a night train → <b>present perfect</b>", "She has never taken a night train.", "She has never taken a night train|She's never taken a night train"),
    ("they / arrive / early in the morning / yesterday → <b>past simple</b>", "They arrived early in the morning yesterday.",
     "They arrived early in the morning yesterday|Yesterday they arrived early in the morning|Yesterday, they arrived early in the morning|They arrived early yesterday morning"),
]

GP3 = [
    ("I have visited Hue last year.", "I visited Hue last year.", "I visited Hue last year|I went to Hue last year", "last year (mốc đã qua) → quá khứ đơn"),
    ("Did you ever been to Hue?", "Have you ever been to Hue?", "Have you ever been to Hue", "been là V3 → Have you ever been …?"),
    ("When have you arrived?", "When did you arrive?", "When did you arrive", "When hỏi thời gian cụ thể → quá khứ đơn"),
    ("She has took many photos.", "She has taken many photos.", "She has taken many photos|She's taken many photos", "has + V3 (taken), không dùng V2 (took)"),
    ("Did you went there last summer?", "Did you go there last summer?", "Did you go there last summer", "Sau did dùng V1 (go)"),
    ("I visited Hue twice so far.", "I have visited Hue twice so far.", "I have visited Hue twice so far|I've visited Hue twice so far|So far I have visited Hue twice|So far, I have visited Hue twice|So far, I've visited Hue twice", "so far → hiện tại hoàn thành"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA30", title="A summer house for a president", src="../audio/L30_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Lincoln's Cottage: a Country House for the President",
    blocks=[
        dict(type="form", title="PRESIDENT LINCOLN’S COTTAGE · VISITOR NOTES", example=("City", "Washington, D.C."), rows=[
            ("Distance from the White House", "about ", " kilometres", "five|5"),
            ("Time Lincoln spent there", "about ", " of his time as president", "one-fourth|1/4|one fourth"),
            ("Why he went there", "to escape the summer ", "", "heat"),
            ("How he travelled", "on ", ", with no guards", "horseback"),
            ("Journey time", "about ", " minutes", "thirty|30"),
        ]),
        dict(type="sentence", limit="ONE WORD AND/OR A NUMBER", items=[
            ("The house was on high ground, so the wind kept it ", ".", "cooler"),
            ("At the house, Lincoln spent a lot of his time ", ".", "writing"),
            ("During the war, soldiers stayed there to ", " the president.", "protect"),
            ("In 1864, a bullet went through Lincoln’s ", ".", "hat"),
            ("The cottage opened to the public in ", ".", "2008"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["About five kilometers", "one-fourth of his time", "escape the worst of the heat", "on horseback", "about thirty minutes",
                                "the wind kept it cooler", "much of his time there writing", "to protect President Lincoln", "Soldiers found the hat",
                                "opened to the public in 2008"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB30", title="A city famous for its history", src="../audio/L30_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Philadelphia: a City Famous for its History",
    blocks=[
        dict(type="mcq", items=[
            ("What does the name Philadelphia mean, according to William Penn?", ["city of freedom", "city of brotherly love", "city on the river"], 1),
            ("When was Philadelphia the capital of the United States?", ["from 1680 to 1685", "from 1785 to 1790", "from 1861 to 1865"], 1),
        ]),
        dict(type="features", title="What the speaker says", ask="What does the speaker say about each place?", any=False, list=[
            ("A", "It opened on the 4th of July."), ("B", "It has more than ninety paintings and sculptures."),
            ("C", "Colonial leaders declared independence there."), ("D", "It is one of the largest public markets in the country."),
            ("E", "William Penn designed it."), ("F", "It is closed to visitors in winter.")], items=[
            ("Independence Hall", "C"), ("the National Liberty Museum", "B"), ("the National Constitution Center", "A"), ("Reading Terminal Market", "D")]),
        dict(type="mcq", items=[
            ("What is a Philly cheesesteak?", ["a sandwich of thin meat and cheese on a long roll", "a cheese soup served with bread", "a large steak served with onions and rice"], 0),
        ]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["city of brotherly love", "from 1785 to 1790", "That was where colonial leaders declared independence",
                                "more than ninety paintings and sculptures", "opened its doors in Philadelphia on July 4, 2003", "largest public markets",
                                "thin pieces of meat covered with cheese"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "Two Visits to Hue"
P1 = [
    p1_syllabus(N),
    "On my first visit, I took about twenty photos, but this time I took more than a hundred. I have also written ten pages in my travel diary since I came back. My friend has already planned our next trip: we will take the train again in the spring and stay for a whole week.",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The writer’s first trip to Hue was with family members.", "TRUE"),
        ("On the first trip, the writer arrived in Hue late at night.", "FALSE"),
        ("The writer and the friend planned more activities on the second trip.", "FALSE"),
        ("The owner of the café was born in Hue.", "NOT GIVEN"),
        ("The writer has visited every famous attraction in Hue.", "FALSE", "L30-R4 · So far, I have not seen every famous attraction."),
        ("The writer took more photos on the second trip than on the first.", "TRUE"),
    ]),
    dict(type="short", limit="NO MORE THAN THREE WORDS AND/OR A NUMBER", items=[
        ("When was the writer’s first visit to Hue?", "three years ago|3 years ago", "three years ago", "L30-R2"),
        ("How did the writer’s family travel to Hue on the first trip?", "by night train|a night train|night train|by train|train", "by night train"),
        ("What did the writer and the friend discover on the recent trip?", "a quiet café|a quiet cafe|quiet café|quiet cafe|a café|a cafe|café|cafe", "a quiet café"),
        ("What was the highlight of the recent trip?", "a bicycle ride|bicycle ride|a bike ride|bike ride", "a bicycle ride", "L30-R3"),
        ("How many pages has the writer written in the travel diary since the trip?", "ten|10|ten pages|10 pages", "ten pages"),
        ("In which season will the writer and the friend take the train again?", "spring|the spring|in the spring|in spring", "spring"),
    ]),
]

P2_TITLE = "A Diary of Journeys"
P2 = [
    ("A", "Minh Chau is twenty-six, and she has kept a travel diary since she was twelve. It all started with a gift. Before her first long trip, a train journey to Da Lat with her family, her grandmother gave her a small notebook with a green cover. “Write one page every day,” her grandmother said. Chau has filled fourteen notebooks since then."),
    ("B", "Each page follows the same plan. At the top, Chau writes the date and the name of the place. Then she sticks in something small, such as a train ticket or a leaf. Finally, she chooses the highlight of the day and describes it in three or four sentences. She rarely writes about hotels or food, because she thinks they are not very interesting."),
    ("C", "Some of her favourite pages describe return journeys. Chau has visited Da Lat four times, and each visit has been different. On her first visit, she noticed only the flowers. When she went back last year, she discovered small coffee farms outside the city and talked to the farmers about their work."),
    ("D", "Not every trip has gone well. Three years ago, she left her diary on a train when she got off in a hurry. She was very upset, because it held two months of memories. Luckily, a station worker found it, and it came back to her by post a week later."),
    ("E", "Chau now gives advice to friends who want to start their own diaries. “Don’t try to write everything,” she says. “Choose one moment and write it well. And don’t wait until you go home, because you will forget the details.” Recently, she has started to add small drawings to her pages, too."),
]
R2_BLOCKS = [
    dict(type="headings", headings=["Lost and found", "A habit that began with a present", "Why hotels matter most", "Going back to the same place",
                                    "The best season for train travel", "The same plan for every page", "A family business in Da Lat", "Tips for new diary writers"],
         items=[("A", 1), ("B", 5), ("C", 3), ("D", 0), ("E", 7)]),
    dict(type="wordsum", title="Chau’s travel diaries", words=[("A", "drawings"), ("B", "farmers"), ("C", "flowers"), ("D", "fourteen"), ("E", "hotels"),
                                                              ("F", "post"), ("G", "ticket"), ("H", "twelve")],
         text=("Chau started her travel diary when she was {1} years old, and she has filled {2} notebooks so far. On each page, she sticks a small object, "
               "for example a train {3}. On her first visit to Da Lat, she only noticed the {4}, but last year she talked to {5} outside the city."),
         key=["H", "D", "G", "C", "B"]),
]

# Passage 3: real facts from Wikipedia, "Imperial City of Huế" and "Complex of Huế Monuments" (en.wikipedia.org, read 23/12/2026).
# The articles cite UNESCO, Vietnamese sources and books; whc.unesco.org is not reachable from the build machine.
P3_TITLE = "A Capital by the Perfume River"
P3_SRC = "Passage 3 · adapted from Wikipedia · Imperial City of Huế; Complex of Huế Monuments"
P3 = [
    ("A", "For almost a century and a half, Hue was the capital of Vietnam. In 1802, Emperor Gia Long, the first emperor of the Nguyen dynasty, chose the city as the capital of the newly unified country, and it kept this role until 1945. Gia Long ordered the building of a huge palace complex based on the Forbidden City in Beijing, and thousands of workers built its walls and moat. However, there was one important difference: the Forbidden City in Beijing faces south, but the complex in Hue faces the Perfume River to the southeast."),
    ("B", "The complex has three walls, one inside another. The outer wall belongs to the Citadel. It is nearly ten kilometres long, and a moat runs around it, with water that comes from the Perfume River. At first, the walls were made of earth; bricks were used later. Inside the Citadel is the Imperial City, which has a wall about 2.5 kilometres long. This was the centre of government and of important ceremonies. At the heart of the complex is the Purple Forbidden City, the private home of the emperor and his family."),
    ("C", "The last emperor, Bao Dai, gave up the throne at the Imperial City on 30 August 1945. After that, the palaces were empty, and they suffered from insects, rain and strong storms. War caused even more damage. In 1947, a battle of six weeks destroyed many important buildings, and there was more heavy fighting in 1968. Of about 160 buildings, only ten major sites remained after the fighting."),
    ("D", "In 1993, the Complex of Hue Monuments became the first place in Vietnam on the UNESCO World Heritage List. The complex is not only the old city. It also includes the tombs of several emperors, such as Gia Long, Minh Mang, Tu Duc and Khai Dinh, together with temples and pagodas outside the walls. Since then, workers have repaired many of the buildings that remain, and they are still restoring others today."),
    ("E", "One of the most important buildings is the Thai Hoa Palace, the main hall for royal ceremonies. Its name means “great peace and harmony”. The palace finished a three-year restoration in 2024, and it became the first UNESCO cultural heritage site in Vietnam to receive a green building certificate. Another building, the Phu Van Pavilion near the Perfume River, may be familiar even to people who have never been to Hue: it was built in 1819 as a place to show the emperor’s orders and the results of important exams, and it has appeared on the back of the 50,000-dong note since 2003."),
]
R3_BLOCKS = [
    dict(type="features", title="List of places", who="place", whos="places", any=True, list=[
        ("A", "the Citadel"), ("B", "the Imperial City"), ("C", "the Purple Forbidden City"), ("D", "the Thai Hoa Palace"), ("E", "the Phu Van Pavilion")], items=[
        ("Its walls were made of earth before bricks were used.", "A"),
        ("A moat with water from the river runs around it.", "A"),
        ("It was the private home of the emperor’s family.", "C"),
        ("It was the centre of government and important ceremonies.", "B"),
        ("It finished a three-year restoration in 2024.", "D"),
    ]),
    dict(type="two", q="Which TWO statements about the Complex of Hue Monuments are true?", opts=[
        "It was the first place in Vietnam on the UNESCO World Heritage List.", "It became a World Heritage Site in 1945.",
        "It includes the tombs of several emperors.", "It was designed only by French architects.", "All of its 160 buildings are still standing."], ans=(0, 2)),
    dict(type="two", q="Which TWO causes of damage to the old palaces does the writer mention?", opts=[
        "a fire in 1993", "a battle in 1947", "a large earthquake", "insects, rain and strong storms", "the building of a new road"], ans=(1, 3)),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Train journeys (100–120 words)', h='Task 1 · How many times have students travelled by train?',
    task=task_text('The pie charts below show how many times students in Grade 10 and Grade 12 at one school have travelled by train.', words="100–120"),
    chart=dict(kind='pie', title='How many times students have travelled by train: Grade 10 and Grade 12', unit='Percentage of students in each grade (%)',
               what='students', cats=['Never', 'Once', 'Twice', 'Several times'], cat_head='Train journeys',
               pies=[('Grade 10', [45, 30, 15, 10]), ('Grade 12', [20, 35, 25, 20])]),
    outline=[
        ('Introduction', 'One sentence: what do the pie charts show? Use <b>how many times</b> + the present perfect (<b>have travelled</b>).', 'What do the charts show? Which two groups?',
         ['The pie charts show how many times …', 'have travelled by train', 'students in Grade 10 and Grade 12']),
        ('Overview', 'Start with <b>Overall, …</b> Compare the two grades. No numbers here.', 'Which grade has more experience of train travel?',
         ['Overall, many younger students have never …', 'but most older students …', 'at least once']),
        ('Details 1<br>Grade 10', 'Give the percentages for Grade 10, from the largest part to the smallest. Use <b>never / once / twice / several times</b>.', 'What is the largest part in Grade 10?',
         ['In Grade 10, forty-five percent … have never taken a train', 'thirty percent … once', 'Only … twice', 'just … several times']),
        ('Details 2<br>Grade 12', 'Give the percentages for Grade 12. Start with <b>In contrast, …</b>', 'What is the largest part in Grade 12?',
         ['In contrast, only twenty percent …', 'which is the largest part', 'twenty-five percent twice', 'The other twenty percent …']),
    ],
    model=[
        'The pie charts show how many times students in Grade 10 and Grade 12 at one school have travelled by train.',
        'Overall, many younger students have never taken a train, but most older students have travelled by train at least once.',
        'In Grade 10, forty-five percent of the students have never taken a train, and thirty percent have taken a train once. Only fifteen percent have done it twice, and just ten percent several times.',
        'In contrast, only twenty percent of Grade 12 students have never travelled by train. Thirty-five percent have taken a train once, which is the largest part, and twenty-five percent twice. The other twenty percent have travelled by train several times.',
    ], secs=1200, mn=100, mx=120,
)
W2 = dict(
    sub='Task 2 · Old places or new places? (180–220 words)', h='Task 2 · Going back to the same place',
    task=('Many people like to return to a place that they have already visited, instead of going somewhere new.<br>'
          '<b>Why do people go back to the same place? Is it better to visit new places?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then answer both questions in one short sentence.', 'What are my two short answers?',
         ['Many people choose to return to …', 'In my view, people go back because …', 'but visiting new places is …']),
        ('Question 1<br>Why go back?', 'Answer question 1: two reasons + an example. Use the <b>present perfect</b> for experiences.', 'Why do people like familiar places?',
         ['There are several reasons why …', 'The main reason is that …', 'have visited Nha Trang five times', 'a return journey … happy memories']),
        ('Question 2<br>New places?', 'Answer question 2: your opinion + a reason + an example with the <b>past simple</b>.', 'What can we learn from a new place?',
         ['However, in my opinion, …', 'Last summer, I went to … for the first time', 'I discovered …', 'I have never learnt so much …']),
        ('Conclusion', 'Repeat your two answers in different words. No new ideas.', 'What is my final answer?',
         ['In conclusion, …', 'familiar places are easy and comfortable', 'discovering somewhere new …']),
    ],
    model=[
        'Many people choose to return to a place that they have already visited instead of going somewhere new. In my view, people go back because familiar places feel safe and relaxing, but visiting new places is usually more valuable.',
        'There are several reasons why people go back to the same place. The main reason is that they already know what to expect. For example, my parents have visited Nha Trang five times. They know a good hotel near the beach and a cheap seafood restaurant, so they never waste time on planning. Also, a return journey can bring back happy memories of earlier trips.',
        'However, in my opinion, it is better to visit new places, because everything is different and we learn more. Last summer, I went to Ha Giang for the first time, and I discovered mountain villages, new food and a different way of life. I have never learnt so much on one trip. Of course, a new place needs more planning, but the experience is worth it.',
        'In conclusion, people return to familiar places because they are easy and comfortable. Nevertheless, I believe that discovering somewhere new is the better choice for most travellers.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("how many times", "bao nhiêu lần"), ("travel by train / take a train", "đi tàu hoả"), ("never", "chưa bao giờ"), ("once", "một lần"),
              ("twice", "hai lần"), ("several times", "vài lần"), ("at least once", "ít nhất một lần"), ("Grade 10 / Grade 12 students", "học sinh lớp 10 / lớp 12"),
              ("younger / older students", "học sinh nhỏ tuổi hơn / lớn tuổi hơn")],
    t1_gram=[("The pie charts show how many times + S + have / has + V3", "Câu giới thiệu với how many times", "The pie charts show how many times workers have flown abroad."),
             ("số + percent of + N + <b>have never</b> + V3", "Phần chưa từng làm", "Thirty percent of the nurses have never visited the capital."),
             ("số + percent + have + V3 + <b>once / twice / several times</b>", "Phần đã làm một / hai / vài lần", "Twenty-five percent have been to the museum twice.")],
    t1_err=("Forty percent of the workers have flown abroad last year.", "Forty percent of the workers flew abroad last year.", "last year (mốc đã qua) → quá khứ đơn, không dùng have + V3."),
    t2_words=[("return to / go back to", "quay lại"), ("a familiar place", "nơi quen thuộc"), ("somewhere new", "một nơi mới"), ("know what to expect", "biết trước sẽ thế nào"),
              ("waste time on planning", "mất thời gian lên kế hoạch"), ("bring back memories", "gợi lại kỷ niệm"), ("discover", "khám phá"),
              ("a different way of life", "một lối sống khác"), ("worth it", "đáng giá"), ("travellers", "người đi du lịch")],
    t2_gram=[("S + have / has + V3 + once / twice / … times", "Kể trải nghiệm (không nói thời gian)", "My uncle has climbed Mount Fansipan twice."),
             ("Last … / … ago / In + năm, S + V2", "Kể một chuyến đi cụ thể (thời gian đã qua)", "Two years ago, my cousin went to Phu Quoc for the first time."),
             ("S + have / has + <b>never</b> + V3", "Chưa từng làm", "My grandmother has never travelled by plane.")],
    t2_err=("I have gone to Ha Giang last summer.", "I went to Ha Giang last summer.", "last summer → quá khứ đơn (went), không dùng have + V3."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Have you ever travelled by train?', '· bạn đã từng đi tàu hoả chưa', 'Yes, I have. I … / No, I have never …',
     ['Yes, I have.', 'I took a train', 'from Hanoi to Hue', 'two years ago.'], "Yes, I have. I took a night train from Hanoi to Hue with my family two years ago. It was slow, but I really enjoyed the view in the morning."),
    ('Where did you go on your last holiday?', '· kỳ nghỉ gần nhất bạn đã đi đâu', 'Last … , I went to … . I …',
     ['Last summer,', 'I went to Quy Nhon', 'with my cousins', 'and swam every day.'], "Last summer, I went to Quy Nhon with my cousins. We stayed there for four days, swam every morning and ate a lot of fresh seafood."),
    ('How often do you take photos when you travel?', '· bạn có hay chụp ảnh khi đi du lịch không', 'I take photos … , because …',
     ['I take photos', 'all the time,', 'because I want', 'to remember every place.'], "I take photos all the time, because I want to remember every place I visit. So far, I have taken more than two thousand photos on my phone."),
    ('Have you visited any interesting places recently?', '· gần đây bạn có đến nơi nào thú vị không', 'Yes, I have recently visited … . I went there …',
     ['Yes, I have.', 'I have recently visited', 'a new museum', 'in my city.'], "Yes, I have. I have recently visited a new science museum in my city. I went there with my class last month, and the highlight was a show about space."),
    ('Do you prefer to go away or stay at home during the holidays?', '· bạn thích đi xa hay ở nhà vào kỳ nghỉ', 'I prefer to … , because …',
     ['I prefer to go away,', 'because I like', 'discovering new places,', 'but …'], "I prefer to go away, because I like discovering new places and trying new food. But after a long trip, I am always happy to go home and sleep in my own bed."),
]
CUE = dict(
    h='Part 2 · Describe a place you have visited more than once',
    card='Describe a place that you have visited more than once.',
    points=['where the place is', 'when you first went there and how many times you have been there', 'what you did there'],
    explain='and explain why you like going back there.',
    lines=[
        ('Where the place is', '· nơi đó ở đâu', 'The place I want to talk about is … . It is …',
         ['The place I want to talk about', 'is Da Lat,', 'a city in the mountains', 'of the Central Highlands.'], 'The place I want to talk about is Da Lat, a city in the mountains of the Central Highlands.'),
        ('First visit and how many times', '· lần đầu đến khi nào, đã đến mấy lần', 'My first visit was … ago. I have been there …',
         ['My first visit was', 'five years ago,', "and I've been there", 'three times since then.'], "My first visit was five years ago with my parents, and I've been there three times since then."),
        ('What you did there', '· bạn đã làm gì ở đó', 'On my first visit, I … . Last time, I …',
         ['On my first visit,', 'we visited the flower gardens.', 'Last time,', 'I cycled around the lake.'], 'On my first visit, we visited the flower gardens. Last time, I cycled around the lake with my friends.'),
        ('Why you go back', '· vì sao bạn thích quay lại', 'I like going back because …',
         ['I like going back', 'because the weather is cool', 'and every visit', 'is a little different.'], 'I like going back because the weather is cool and every visit is a little different.'),
    ],
    model='I’d like to talk about Da Lat, a city in the mountains of the Central Highlands. My first visit was five years ago, when I travelled there with my parents by bus, and I have been there three times since then. On my first visit, we did the usual things for tourists. We visited the famous flower gardens, took a lot of photos and bought strawberries at the night market. Last year, I returned with two friends, and the trip was quite different. We rented bicycles, cycled around the lake and discovered a quiet café where the owner told us about life in the city. That was definitely the highlight. I like going back to Da Lat for two reasons. Firstly, the weather is always cool, so it is a nice escape from the heat at home. Secondly, every visit is a little different, and I always find something new.',
)
SP3 = [
    ('Why do some people like to visit the same place many times?', '· vì sao một số người thích đến cùng một nơi nhiều lần', 'I think they … because … . For example, …',
     ['I think they feel', 'comfortable there,', 'because they know', 'what to expect.'], "I think they feel comfortable there, because they already know what to expect. They do not need to plan much or worry about getting lost. For example, my grandparents have spent every summer in the same seaside town for twenty years, and they have many friends there now."),
    ('Is it useful to keep a travel diary or take photos on a trip? Why?', '· viết nhật ký du lịch hay chụp ảnh có ích không', 'Yes, I think it is useful, because … . However, …',
     ['Yes, I think', 'it is useful,', 'because we forget', 'details quickly.'], "Yes, I think it is useful, because we forget the details of a trip very quickly. A diary or a few photos can bring back happy memories many years later. However, some people take so many photos that they forget to enjoy the moment, so it is important to find a balance."),
    ('How has travel in your country changed in recent years?', '· du lịch ở nước bạn đã thay đổi thế nào trong những năm gần đây', 'In recent years, travel has … . For example, …',
     ['In recent years,', 'travel has become', 'much easier', 'and cheaper.'], "In recent years, travel has become much easier for most people. There are more cheap flights, better roads and many new hotels. For example, my parents have flown from Hanoi to Ho Chi Minh City several times recently, but when they were young, they always took the train because flying was too expensive."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("Knock, knock! — The door is open. Please <B> and sit down.", ["come in", "go away", "come from", "go home"]),
    ("My grandparents <B> a small village near Hue, but now they live in Hanoi.", ["come from", "come in", "go away", "take a train"]),
    ("Dad is in Da Nang for work this week. He will <B> on Friday evening.", ["come back", "come in", "come from", "take a photo"]),
    ("Every summer, our family likes to <B> for a few days and stay by the sea.", ["go away", "go home", "come in", "arrive"]),
    ("It was nearly midnight, so the guests said goodbye and decided to <B>.", ["go home", "come in", "come from", "discover"]),
    ("Stand in front of the old gate and smile. I want to <B> of you.", ["take a photo", "take a train", "return", "leave"]),
    ("Flying is expensive, so we usually <B> from Hanoi to Hue. The journey takes about thirteen hours.", ["take a train", "take a photo", "go away", "come back"]),
    ("Our plane was late, so we didn't <B> in Hue until eleven o'clock at night.", ["arrive", "leave", "discover", "come from"]),
    ("Hurry up! The bus will <B> the station in five minutes, and we don't have our tickets yet.", ["leave", "arrive", "return", "come in"]),
    ("She moved to Ho Chi Minh City ten years ago, but she hopes to <B> to her home town one day.", ["return", "leave", "discover", "arrive"]),
    ("My cousin has <B> started a travel diary. She bought the notebook just two days ago.", ["recently", "twice", "so far", "once"], None, "V1"),
    ("We arrived in Hue on Monday. <B>, we have visited three museums and a pagoda, and we still have two more days.", ["So far", "Twice", "Once", "Several times"], None, "V2"),
    ("I have been to Da Lat only <B>: just one short trip in 2019, so I don't remember it very well.", ["once", "twice", "several times", "so far"], None, "V3"),
    ("Lan went to Phu Quoc in 2020 and again in 2023. She has been there <B>.", ["twice", "once", "recently", "so far"], None, "V4"),
    ("My uncle loves Hoi An. He has visited it <B>: at least five times.", ["several times", "once", "twice", "recently"], None, "V5"),
    ("This is my <B> to Hanoi, so everything is new and exciting for me.", ["first visit", "return journey", "highlight", "travel diary"]),
    ("The trip to Sa Pa was great, but the <B> was terrible: our bus back home broke down twice.", ["return journey", "first visit", "travel diary", "highlight"]),
    ("Every evening, Chau writes a page about the places she saw that day in her <B>.", ["travel diary", "return journey", "highlight", "first visit"]),
    ("We did a lot of things in Hoi An, but the <B> of the trip was a boat ride on the river at night.", ["highlight", "travel diary", "return journey", "first visit"]),
    ("I love walking around a new city, because I always <B> something interesting, like a small café or a hidden garden.", ["discover", "come back", "go home", "take a train"]),
]
TEST_G = [
    ("I have <B> Hue twice, and I want to go again next year.", ["visited", "visit", "visiting", "visits"], "have + V3 (visited)", "G1"),
    ("We <B> a night train to Hue three years ago.", ["took", "have taken", "take", "taken"], "three years ago → quá khứ đơn (took)", "G2"),
    ("So far, I <B> not seen every famous attraction in the city.", ["have", "did", "am", "was"], "have + not + V3 (seen)", "G3"),
    ("<B> you go to Da Nang last year? — Yes, we went there in July.", ["Did", "Have", "Were", "Do"], "last year → Did + S + V1?", "G4"),
    ("When did you <B> home from your trip? — Last Sunday.", ["return", "returned", "returning", "have returned"], "sau did dùng V1", "G5"),
    ("She loves her new camera. She has <B> more than two hundred photographs this week.", ["taken", "took", "take", "taking"], "has + V3 (taken)", "G6"),
    ("<B> you ever been to Phu Quoc? — No, never. I'd love to go.", ["Have", "Did", "Are", "Were"], "ever + been → Have you ever been …?"),
    ("My parents <B> to Japan in 2019. They loved the food there.", ["went", "have gone", "go", "have been"], "in 2019 (mốc đã qua) → quá khứ đơn"),
    ("I <B> my grandparents last weekend. We had lunch together.", ["visited", "have visited", "visit", "am visiting"], "last weekend → quá khứ đơn"),
    ("Have you finished your travel diary? — Yes, I <B>. I finished it last night.", ["have", "did", "am", "do"], "Have …? → Yes, I have."),
    ("Did you take any photos in the museum? — No, I <B>. Photos weren't allowed.", ["didn't", "haven't", "wasn't", "don't"], "Did …? → No, I didn't."),
    ("I have <B> been on a plane. I always travel by bus or train.", ["never", "ever", "yet", "ago"], "have + never + V3 = chưa bao giờ"),
    ("How many times <B> you been to Hanoi? — Three times.", ["have", "did", "are", "do"], "How many times + have + S + V3?"),
    ("When <B> you arrive in Hue yesterday? — At six in the morning.", ["did", "have", "were", "do"], "When + yesterday → did + V1"),
    ("<B> you tired after the long journey yesterday? — Yes, very.", ["Were", "Did", "Have", "Are"], "tired là tính từ → be; yesterday → were"),
    ("My brother isn't here. He <B> to Da Lat for a holiday, and he'll be back next week.", ["has gone", "has been", "have gone", "have been"], "gone to = đã đi và chưa về; been to = đã đi và đã về"),
    ("This is a great holiday! So far we <B> three museums and a pagoda.", ["have visited", "visited", "visit", "are visiting"], "so far → hiện tại hoàn thành"),
    ("Have you ever eaten bun bo Hue? — Yes, I have. — Where <B> it? — In a small restaurant near the river.", ["did you eat", "have you eaten", "do you eat", "are you eating"], "hỏi chi tiết một lần cụ thể (Where / When) → quá khứ đơn"),
    ("Where <B> you yesterday afternoon? — I was at the station.", ["were", "did", "have", "are"], "be ở quá khứ: Where were you …?"),
    ("She <B> at home when I called her, so I left a message.", ["wasn't", "didn't", "hasn't", "isn't"], "be quá khứ phủ định: wasn't + nơi chốn"),
]
