# -*- coding: utf-8 -*-
"""Lesson 23 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 23.
Listening: VOA LLE Lesson 24 + Lesson 28 transcripts (voa/23_p1.txt, 23_p2.txt). Passage 3 kept from the draft (Smithsonian's National Zoo)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 23
LESSON = dict(
    num="23", file="Lesson23_Last_Weekend.html",
    title="Last Weekend", h1="Last weekend", h1sub="We missed the bus but found a new bookshop.",
    src="Lesson 23 · A1 → A2 · V39, V43, V47 · G11, G24", icons="🚌📚📸🛍️🌳🖼️",
    nav_vocab="📸", prev="22", vocab_tag="Weekend activities · past time · 20 words + extras",
    vocab_title="Last weekend · 20 lesson words + extras",
    grammar_tag="Past simple (+) · regular -ed · irregular V2",
    g1_label="Past simple", g1_title="1 · Past simple: visited · went · bought · took",
    sp1_label="Part 1 · last weekend", sp1_h3="Part 1 · What did you do last weekend?", main="#206885",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "you → were", "my grandfather = he → was", "our guests → were", "ngày cụ thể → on", "năm → in",
    "bride = cô dâu", "invitation = thiệp mời", "honeymoon = tuần trăng mật", "childhood = thời thơ ấu", "photo album = album ảnh"])

VOCAB = [
    ("1 · Going out · đi chơi", [
        ("go out", "/ˌɡəʊ ˈaʊt/", "ra ngoài chơi", "leave your home to do something for fun", "We went out for dinner on Saturday.", "🚪"),
        ("go for a walk", "/ˌɡəʊ fər ə ˈwɔːk/", "đi dạo", "walk somewhere for pleasure", "We went for a walk by the river.", "🚶"),
        ("go shopping", "/ˌɡəʊ ˈʃɒpɪŋ/", "đi mua sắm", "go to shops to buy things", "My sister went shopping with her friends.", "🛍️"),
        ("explore", "/ɪkˈsplɔː/", "khám phá", "travel around a place to learn about it", "We explored a street with small bookshops.", "🧭"),
        ("relax", "/rɪˈlæks/", "thư giãn", "rest and feel calm", "On Sunday I relaxed at home.", "😌"),
        ("enjoy yourself", "/ɪnˌdʒɔɪ jəˈself/", "tận hưởng, vui vẻ", "have a good time", "We enjoyed ourselves at the festival.", "🥳"),
    ]),
    ("2 · The bus · xe buýt", [
        ("take the bus", "/ˌteɪk ðə ˈbʌs/", "đi xe buýt", "travel somewhere by bus", "We took the bus to the park.", "🚌"),
        ("catch a bus", "/ˌkætʃ ə ˈbʌs/", "bắt (kịp) xe buýt", "get on a bus before it leaves", "We caught a bus at nine.", "🏃"),
        ("miss a bus", "/ˌmɪs ə ˈbʌs/", "lỡ xe buýt", "arrive too late to get on a bus", "We left home late and missed the bus.", "😩"),
    ]),
    ("3 · Things we did · những việc đã làm", [
        ("visit", "/ˈvɪzɪt/", "đến thăm, tham quan", "go to see a person or a place", "We visited a free art exhibition.", "🏛️"),
        ("buy", "/baɪ/", "mua", "get something by paying money for it", "My cousin bought a second-hand novel.", "💳"),
        ("meet", "/miːt/", "gặp", "come together with someone", "I met my friends outside the bookshop.", "🤝"),
        ("stay", "/steɪ/", "ở lại", "continue to be in a place", "We stayed longer than expected.", "⏳"),
        ("invite", "/ɪnˈvaɪt/", "mời", "ask someone to come to an event or to do something with you", "I invited my cousin to spend Saturday with me.", "✉️"),
        ("take a photo", "/ˌteɪk ə ˈfəʊtəʊ/", "chụp ảnh", "use a camera or phone to make a picture", "I took a photo of the old library.", "📸"),
        ("take an exam", "/ˌteɪk ən ɪɡˈzæm/", "làm bài thi", "do a test at school or for a licence", "Anna took her driving exam twice.", "📝"),
    ]),
    ("4 · Money & events · tiền, sự kiện", [
        ("spend money", "/ˌspend ˈmʌni/", "tiêu tiền", "use money to buy things", "We did not spend much money.", "💸"),
        ("festival", "/ˈfestɪvl/", "lễ hội", "a big public event with music, food or shows", "Anna found a big festival near her office.", "🎪"),
        ("exhibition", "/ˌeksɪˈbɪʃn/", "triển lãm", "a public show of paintings, photos or other objects", "The art exhibition was free.", "🖼️"),
    ]),
    ("5 · Past time · thời gian quá khứ", [
        ("yesterday", "/ˈjestədeɪ/", "hôm qua", "the day before today", "Yesterday was an amazing day.", "📅"),
        ("last weekend", "/ˌlɑːst ˌwiːkˈend/", "cuối tuần trước", "the Saturday and Sunday before this week", "Last weekend, I invited my cousin.", "🗓️"),
        ("ago", "/əˈɡəʊ/", "cách đây", "before now (two days ago, a week ago)", "We visited the museum three days ago.", "⏪"),
        ("in the end", "/ɪn ði ˈend/", "cuối cùng", "finally, after other things happened", "In the end, we visited both places.", "🏁"),
    ]),
]

MATCH = {
    "left": ["yesterday", "last weekend", "in the end", "spend money", "catch a bus", "miss a bus", "explore", "relax", "invite", "enjoy yourself"],
    "right": [
        ("a", "travel around a place to learn about it"),
        ("b", "the day before today"),
        ("c", "use money to buy things"),
        ("d", "have a good time"),
        ("e", "arrive too late to get on a bus"),
        ("f", "finally, after other things happened"),
        ("g", "rest and feel calm"),
        ("h", "the Saturday and Sunday before this week"),
        ("i", "ask someone to come to an event or to do something with you"),
        ("j", "get on a bus before it leaves"),
    ],
    "key": {"1": "b", "2": "h", "3": "f", "4": "c", "5": "j", "6": "e", "7": "a", "8": "g", "9": "i", "10": "d"},
}

SPELL = [
    ("hôm qua", "yesterday", "L23-V1"), ("cuối tuần trước", "last weekend", "L23-V2"), ("cuối cùng", "in the end", "L23-V3"),
    ("tiêu tiền", "spend money", "L23-V4"), ("bắt xe buýt", "catch a bus", "L23-V5"),
    ("khám phá", "explore", ""), ("thư giãn", "relax", ""), ("mời", "invite", ""), ("lễ hội", "festival", ""), ("triển lãm", "exhibition", ""),
]

BANK = {
    "words": ["go out", "go for a walk", "go shopping", "take the bus", "take a photo", "take an exam", "visit", "buy", "meet", "stay"],
    "items": [
        ("I'm tired tonight. I don't want to ", ". Let's watch a film at home.", "go out"),
        ("The weather is lovely. Let's ", " in the park.", "go for a walk"),
        ("I need new shoes, so I want to ", " on Saturday.", "go shopping"),
        ("It's too far to walk. We can ", " to the market.", "take the bus"),
        ("Stand next to the tree. I want to ", " of you.", "take a photo"),
        ("I'm studying hard because I have to ", " on Monday.", "take an exam"),
        ("Next summer, I want to ", " my grandparents in Hue.", "visit"),
        ("I don't have any money, so I can't ", " this book.", "buy"),
        ("Let's ", " outside the cinema at seven.", "meet"),
        ("It's raining. Let's ", " at home today.", "stay"),
    ],
}

GRAMMAR = [
    ("Quá khứ đơn (khẳng định)", ["Dùng khi", "Cấu trúc", "Ví dụ"], [
        ["việc đã xảy ra và kết thúc trong quá khứ", "S + <b>V2</b> (giống nhau cho mọi chủ ngữ)", "I [[visited]] my aunt. · She [[visited]] her aunt. · They [[visited]] their aunt."],
        ["kể một chuỗi việc", "V2, V2 and V2", "We [[caught]] a bus, [[explored]] the town and [[had]] lunch in the park."],
        ["mốc thời gian", "yesterday · last weekend · two days ago · in 2020", "[[Yesterday]] I stayed at home. · We met three days [[ago]]."],
    ], "Không thêm <b>-s</b> cho he/she/it ở quá khứ: <i>She bought</i> (không <i>She boughts</i>)."),
    ("Động từ có quy tắc: thêm -ed", ["Quy tắc", "Ví dụ", ""], [
        ["hầu hết: + <b>ed</b>", "visit → [[visited]] · miss → [[missed]] · return → [[returned]]", ""],
        ["tận cùng là e: + <b>d</b>", "invite → [[invited]] · dance → [[danced]] · arrive → [[arrived]]", ""],
        ["phụ âm + y → <b>ied</b>", "try → [[tried]] · study → [[studied]]", "nhưng: stay → [[stayed]], enjoy → [[enjoyed]]"],
        ["1 nguyên âm + 1 phụ âm: gấp đôi", "plan → [[planned]] · stop → [[stopped]]", ""],
    ], "Phát âm -ed: /t/ <i>missed, walked</i> · /d/ <i>stayed, returned</i> · /ɪd/ <i>visited, invited</i>."),
    ("Động từ bất quy tắc (học thuộc)", ["V1 → V2", "V1 → V2", "V1 → V2"], [
        ["go → [[went]]", "buy → [[bought]]", "meet → [[met]]"],
        ["take → [[took]]", "eat → [[ate]]", "see → [[saw]]"],
        ["have → [[had]]", "catch → [[caught]]", "spend → [[spent]]"],
        ["find → [[found]]", "sit → [[sat]]", "leave → [[left]]"],
    ], "Trong cụm từ, chỉ đổi động từ chính: <i>take a photo → took a photo</i>, <i>go shopping → went shopping</i>."),
    ("Kể theo thứ tự", ["Từ nối", "Nghĩa", "Ví dụ"], [
        ["First, …", "đầu tiên", "[[First]], we caught a bus into town."],
        ["Then, … / After that, …", "sau đó", "[[Then]] we explored the old streets."],
        ["Later, …", "lát sau, về sau", "[[Later]], we visited an exhibition."],
        ["In the end, …", "cuối cùng", "[[In the end]], we stayed until six."],
    ], "Dùng 4 mốc này để kể chuyện hoặc viết nhật ký 70 từ."),
]
ERRORS = [
    ("I buyed a book yesterday.", "I bought a book yesterday."),
    ("We goed shopping last Saturday.", "We went shopping last Saturday."),
    ("Mai taked a photo of the lake.", "Mai took a photo of the lake."),
    ("They visit their aunt two days ago.", "They visited their aunt two days ago."),
    ("I go to the zoo yesterday.", "I went to the zoo yesterday."),
    ("We stayed at home two days before.", "We stayed at home two days ago."),
]

GP1 = gp1(N, ["go → went", "invite → invited", "buy → bought", "take → took", "meet → met", "plan → planned (gấp đôi n)", "miss → missed", "try → tried"])

GP1B = [
    ("I ", " my cousin. (invite)", "invited", "invited", "L23-G1"),
    ("We ", " the first bus. (miss)", "missed", "missed", "L23-G2"),
    ("She ", " a novel. (buy)", "bought", "bought", "L23-G3"),
    ("We ", " sandwiches in the park. (eat)", "ate", "ate", "L23-G4"),
    ("I ", " some photographs. (take)", "took", "took", "L23-G5"),
    ("They ", " home in the evening. (return)", "returned", "returned", "L23-G6"),
    ("Last summer we ", " in a small hotel by the sea. (stay)", "stayed", "stayed", ""),
    ("I ", " my best friend at the café. (meet)", "met", "met", ""),
]

GP2 = [
    ("we / catch / the early bus / yesterday → <b>(+)</b>", "We caught the early bus yesterday.", "We caught the early bus yesterday|Yesterday we caught the early bus"),
    ("she / spend / a lot of money / last weekend → <b>(+)</b>", "She spent a lot of money last weekend.", "She spent a lot of money last weekend|Last weekend she spent a lot of money"),
    ("they / explore / the old town / two days ago → <b>(+)</b>", "They explored the old town two days ago.", "They explored the old town two days ago"),
    ("I / take / some photos / of the lake → <b>(+)</b>", "I took some photos of the lake.", "I took some photos of the lake"),
    ("First / we / go shopping. Then / we / have lunch. → <b>(+)</b>", "First, we went shopping. Then, we had lunch.", "First, we went shopping. Then, we had lunch|First, we went shopping. Then we had lunch|First we went shopping. Then, we had lunch"),
    ("my cousin / invite / me / to her party / last Sunday → <b>(+)</b>", "My cousin invited me to her party last Sunday.", "My cousin invited me to her party last Sunday|Last Sunday my cousin invited me to her party"),
]

GP3 = [
    ("I buyed a book yesterday.", "I bought a book yesterday.", "I bought a book yesterday", "buy → bought"),
    ("We goed shopping last Saturday.", "We went shopping last Saturday.", "We went shopping last Saturday", "go → went"),
    ("Mai taked a photo of the lake.", "Mai took a photo of the lake.", "Mai took a photo of the lake", "take → took"),
    ("They visit their aunt two days ago.", "They visited their aunt two days ago.", "They visited their aunt two days ago", "two days ago → quá khứ: visited"),
    ("I go to the zoo yesterday.", "I went to the zoo yesterday.", "I went to the zoo yesterday", "yesterday → went"),
    ("We stayed at home two days before.", "We stayed at home two days ago.", "We stayed at home two days ago", "cách đây → ago"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA23", title="Yesterday was amazing!", src="../audio/L23_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 24: Yesterday Was Amazing!",
    form_title="ANNA’S LETTER ABOUT YESTERDAY", example=("Anna is writing to:", "Penelope"),
    sections=[
        ("The start of the day", [
            ("Anna is writing a ", " to her friend.", "letter"),
            ("Yesterday started like a usual ", " day.", "work"),
            ("Anna wanted a ", ", so she walked and walked.", "break"),
        ]),
        ("The festival", [
            ("It was the Smithsonian Folklife ", ".", "Festival"),
            ("Every year the festival shows different ", ".", "cultures"),
            ("This year one of the cultures was the ", " culture.", "Basque"),
        ]),
        ("What Anna saw and did", [
            ("Anna danced a traditional Basque ", ".", "dance"),
            ("People played a game with their hands and a small ", ".", "ball"),
            ("People were making a traditional Basque ", ".", "ship"),
            ("Anna asks her friend to come and ", " Washington, D.C. soon.", "visit"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["I am writing her a letter", "usual work day", "I wanted a break", "Smithsonian Folklife Festival", "shows different cultures",
                                "the Basque culture", "a traditional Basque dance", "a small ball", "a traditional Basque ship", "come visit Washington"], stop="Quiz")

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB23", title="I passed it!", src="../audio/L23_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 28: I Passed It!",
    qs=[
        ("What does Anna show at the start?", ["her driver’s license", "a bus ticket", "her exam timetable"], 0),
        ("Why did Anna rent a car today?", ["to move to a new apartment", "to see more of the city", "to visit her family’s farm"], 1),
        ("Why was the test difficult for Anna?", ["She was nervous in the city traffic.", "She could not see the road signs.", "The car was very old."], 0),
        ("When did Anna pass the test?", ["the first time", "the second time", "the third time"], 1),
        ("What does Anna do when she is nervous?", ["She sings a song.", "She talks to herself.", "She calls her family."], 1),
        ("Why were the other drivers honking, according to John?", ["The road was closed.", "Anna was driving too slowly.", "They knew Anna from work."], 1),
        ("How do Anna and Marsha get to the White House in the end?", ["by taxi", "by car", "on foot"], 2),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["my driver’s license", "You can see more of the city this way", "nervous driving in Washington, D.C. traffic",
                                "I did pass the second time", "When I’m nervous, I talk to myself", "You were driving too slow", "I guess we walk from here"], stop="Quiz")

# ---------------- reading ----------------
P1_TITLE = "A Saturday in town"
P1 = [
    p1_syllabus(N),
    "On the bus home, my cousin read the first chapter of her novel, and I looked at my photographs. One of them showed the old library from the outside, with its windows full of evening light. When we got home, my mother asked us what we did all day. We told her the whole story, from the missed bus to the art exhibition. She laughed and said, 'Next time, leave home earlier!'",
]
P1_TFNG = [
    ("The writer invited a cousin to spend Saturday together.", "TRUE"),
    ("They caught the early bus into town.", "FALSE"),
    ("They bought lunch at an expensive restaurant.", "FALSE", "L23-R4 · they brought lunch from home."),
    ("The art exhibition was free.", "TRUE"),
    ("The cousin’s novel was about a library.", "NOT GIVEN"),
    ("The writer’s mother works in a bookshop.", "NOT GIVEN"),
]
P1_SC = [
    ("They waited ", " for the next bus.", "fifteen minutes|15 minutes", "fifteen minutes", "L23-R2"),
    ("The writer’s cousin bought a second-hand ", ".", "novel", "novel"),
    ("The writer found a ", " for school.", "notebook", "notebook"),
    ("At midday, they ate their ", " in the park.", "sandwiches", "sandwiches"),
    ("They stayed longer than expected because the exhibition was ", ".", "interesting", "interesting", "L23-R3"),
    ("One photo showed the old ", " from the outside.", "library", "library"),
]

P2_TITLE = "The picture that won second prize"
P2 = [
    ("A", "On Friday, our teacher announced a weekend photo competition for our class. The title was 'A Place We Share'. My friend Dan wanted to go to the biggest park in town because it has a lake and a lot of trees. I wanted to take a photo of the small square outside my block of flats. In the end, we decided to visit both places."),
    ("B", "At nine on Saturday, we took the bus to the park. Dan photographed some children who were flying a kite, but a strong wind blew dust into my eyes. I sat on a bench for a few minutes and waited. An old man sat down beside me and asked about our cameras. He told us that he played chess in my square every afternoon."),
    ("C", "We bought some noodles from a street stall and ate them by the lake. Then we walked to the square. The old man was there with a group of neighbours around a small table. I asked if I could take a photo of their hands above the chessboard, and they agreed."),
    ("D", "I waited for the right moment. Just then, a little girl reached between the players and moved a piece, and everyone laughed. I took only one picture. When I looked at it on the screen, I saw four big hands, one small hand and a lot of smiles."),
    ("E", "On Monday, Dan won first prize for his kite photo, and my picture came second. That evening, I printed a copy and took it to the old man. He was very pleased. He put it on a noticeboard above the table where the neighbours keep their chess pieces. It is still there today."),
]
P2_MATCH = [
    ("a meal outdoors", "C"),
    ("the moment when the writer took the photo", "D"),
    ("the title of the competition", "A"),
    ("a problem caused by the weather", "B"),
    ("where the photo is now", "E"),
]
P2_WORDS = [("A", "noticeboard"), ("B", "lake"), ("C", "bus"), ("D", "chess"), ("E", "camera"), ("F", "kite"), ("G", "bench"), ("H", "noodles")]
P2_SUMMARY_TITLE = "A day with two cameras"
P2_SUMMARY = ("On Saturday, the two friends took the {18} to the park. Dan took a photo of some children flying a {19}. The writer sat on a {20} and met an old man. "
              "Later, in the square, the writer photographed some neighbours playing {21}. The photo won second prize, and now it is on a {22}.")
P2_SUMMARY_KEY = {18: "C", 19: "F", 20: "G", 21: "D", 22: "A"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "free."),
    ("B", "an entry pass, even a baby."),
    ("C", "a map and information about animal demonstrations."),
    ("D", "a photo and a drawing."),
    ("E", "the time under each one."),
    ("F", "twenty dollars each."),
    ("G", "a guide to the zoo’s restaurants."),
]
P3_STEMS = [
    ("Entry to the Smithsonian’s National Zoo was", "A"),
    ("The zoo asks every guest to have", "B"),
    ("The visitor guide includes", "C"),
    ("At each stop, the two friends planned to make", "D"),
    ("They put three images on a page and wrote", "E"),
]
P3_MCQ = [
    ("Where is the main walking entrance to the zoo?", ["on Connecticut Avenue", "next to the White House", "near the train station", "behind the art museum"], 0),
    ("What did Jay’s favourite photo show?", ["a bird flying", "an empty branch", "a baby animal", "his friend drawing"], 1),
    ("Why did the writer wait a few minutes before taking a picture?", ["The camera was not ready.", "to catch an animal doing something interesting", "It was raining.", "The zoo was closing."], 1),
    ("What did the friend decide to do when she heard the zoo was free?", ["buy tickets online", "visit with her family", "ask for a new map", "send the writer a drawing"], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · A busy Saturday at the swimming pool (80–100 words)', h='Task 1 · How many people were in the pool?',
    task=task_text('The line graph below shows how many people were in the city swimming pool at different times last Saturday. Students in Class 8A counted them.'),
    chart=dict(kind='line', title='Number of people in the city swimming pool last Saturday', unit='Number of people (counted by Class 8A)', what='people',
               cat_head='Time', cats=['8 a.m.', '10 a.m.', '12 p.m.', '2 p.m.', '4 p.m.', '6 p.m.'],
               series=[('People', [20, 50, 30, 20, 60, 40])], max=70, step=10),
    outline=[
        ('Introduction', 'One sentence: what does the line graph show? Use the past simple (<b>were</b>).', 'What does the graph show? When?',
         ['The line graph shows how many people were in …', 'at different times last Saturday']),
        ('Overview', 'Start with <b>Overall, …</b> Say when the pool was busy and when it was quiet. No numbers here.', 'What is the main point?',
         ['Overall, the pool was busy in …', 'but quiet in the middle of the day']),
        ('Details 1<br>Morning', 'Give the numbers from 8 a.m. to 2 p.m. Use <b>went up to / went down to</b>.', 'Did the number go up or down?',
         ['At 8 a.m., there were 20 people', 'The number went up to …', 'Then it went down to …']),
        ('Details 2<br>Afternoon', 'Give the numbers for 4 p.m. and 6 p.m. Say the busiest time.', 'When was the busiest time?',
         ['After that, the number rose quickly.', 'this was the busiest time of the day', 'the number fell to …']),
    ],
    model=[
        'The line graph shows how many people were in the city swimming pool at different times last Saturday.',
        'Overall, the pool was busy in the morning and the late afternoon, but quiet in the middle of the day.',
        'At 8 a.m., there were 20 people. The number went up to 50 at 10 a.m. Then it went down to 30 at noon and to 20 at 2 p.m.',
        'After that, the number rose quickly. At 4 p.m., there were 60 people, and this was the busiest time of the day. At 6 p.m., the number fell to 40.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Do you need money to enjoy a weekend? (150–180 words)', h='Task 2 · A great weekend on a small budget?',
    task='Some people think that you need to spend a lot of money to enjoy a weekend.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do I need a lot of money for a good weekend?',
         ['Some people think that …', 'I disagree, because …', 'the people and the activity']),
        ('Body 1', 'Reason 1 + an example from last weekend (<b>past simple</b>).', 'What cheap or free things did I do?',
         ['Firstly, …', 'free or cheap things to do', 'Last Saturday, we …', 'a free exhibition']),
        ('Body 2', 'Reason 2 + an example.', 'Which simple activities do I remember?',
         ['Secondly, …', 'the most memorable', 'It costs almost nothing, but …']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'When is an expensive plan worth it?',
         ['Of course, …', 'worth the money', 'However, …', 'saved money']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What is the best mix?',
         ['In conclusion, …', 'without spending much money', 'save for a special event']),
    ],
    model=[
        'Some people think that you need to spend a lot of money to enjoy a weekend. I disagree, because a good weekend depends more on the people and the activity than on the price.',
        'Firstly, there are many free or cheap things to do. Last Saturday my cousin and I took a bus into town, brought lunch from home and visited a free exhibition. We talked about it all the way home.',
        'Secondly, simple activities with friends and family are often the most memorable. For example, my family sometimes cooks together and plays cards on Sunday evening. It costs almost nothing, but we laugh a lot.',
        'Of course, some expensive plans are worth the money. Last month I bought a ticket to see my favourite singer, and it was special. However, I could only afford it because I saved money on other weekends.',
        'In conclusion, I believe people can enjoy a weekend without spending much money, and they can save for a special event only sometimes.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('What did you do last Saturday morning?', '· sáng thứ Bảy tuần trước bạn làm gì', 'Last Saturday morning, I … . Then I …',
     ['Last Saturday morning,', 'I got up late', 'and went for a walk.', 'Then I'], 'Last Saturday morning, I got up late and went for a walk in the park. Then I had breakfast with my family.'),
    ('Who did you spend time with last weekend?', '· cuối tuần trước bạn đi với ai', 'I spent time with … . We …',
     ['I spent time', 'with my cousins.', 'We went shopping', 'and had lunch together.'], 'I spent time with my cousins. We went shopping and had lunch together at a small noodle shop near the market. It was really fun.'),
    ('How did you get there?', '· bạn đến đó bằng gì', 'We took … / We walked … . It took …',
     ['We took the bus.', 'It took', 'about twenty minutes.', 'We almost missed it!'], 'We took the bus. It took about twenty minutes, and we almost missed it because I was late. I ran all the way to the bus stop!'),
    ('Did you buy anything?', '· bạn có mua gì không', 'Yes, I bought … . / No, I didn’t spend any money.',
     ['Yes, I bought', 'a second-hand book', 'and a notebook.', "I didn't spend much."], "Yes, I bought a second-hand book and a notebook. I didn't spend much money, because the book only cost thirty thousand dong."),
    ('What was the best part of the day?', '· phần vui nhất trong ngày', 'The best part was … because …',
     ['The best part was', 'the lunch', 'because we talked', 'and laughed a lot.'], 'The best part was the lunch because we talked and laughed a lot. My cousin told us a very funny story about his new school.'),
]
CUE = dict(
    h='Part 2 · Describe a day out that you enjoyed',
    card='Describe a day out that you enjoyed.',
    points=['where you went and who you went with', 'what you did in the morning', 'what happened after lunch'],
    explain='and explain how the day ended and how you felt.',
    lines=[
        ('Where and who', '· đi đâu, với ai', 'I’d like to talk about a day out with … . We went to …',
         ["I'd like to talk about", 'a day out', 'with my friend Lan.', 'We went to the old town.'], "I'd like to talk about a day out with my friend Lan last month. We went to the old town to take photos for a project."),
        ('The morning', '· buổi sáng', 'In the morning, we … . First, … Then, …',
         ['In the morning,', 'we caught the bus at eight.', 'First, we explored', 'the market.'], 'In the morning, we caught the bus at eight. First, we explored the market, and then we visited a small museum.'),
        ('After lunch', '· sau bữa trưa', 'After lunch, … . Suddenly, …',
         ['After lunch,', 'it started to rain,', 'so we went into', 'a bookshop.'], 'After lunch, it started to rain, so we went into a bookshop and stayed there for an hour.'),
        ('The end', '· kết thúc, cảm nhận', 'In the end, we … . I felt …',
         ['In the end,', 'we got home at six.', 'I felt tired', 'but very happy.'], 'In the end, we got home at six. I felt tired but very happy.'),
    ],
    model='I’d like to talk about a day out with my best friend, Lan, last month. The night before, we planned to visit the old town and take some photos for our English project. In the morning, we caught the bus at eight o’clock. First, we explored the market and bought some fruit. Then we visited a small history museum. It was free, and it wasn’t crowded. We had lunch at a noodle stall by the river. After lunch, the sky became dark and it started to rain, so we ran into a bookshop. We stayed there for an hour, and I found a great English story book. When the rain stopped, we walked along the river and took a lot of photos. In the end, we caught the last bus and got home at about six. I felt tired, but very happy, because we spent very little money and enjoyed ourselves all day.',
)
SP3 = [
    ('Why do some people plan every hour of their weekend?', '· vì sao có người lên kế hoạch từng giờ', 'I think they do it because … . For example, …',
     ['I think they do it', 'because they are busy', 'during the week', "and don't want to waste time."], "I think they do it because they are busy during the week and don't want to waste their free time. For example, my aunt plans every hour on Saturday. However, I think it is good to leave some free time to relax."),
    ('What can friends do together on a small budget?', '· bạn bè làm gì khi có ít tiền', 'They can … . They can also …',
     ['They can go', 'for a walk', 'or visit a free museum.', 'They can also'], 'They can go for a walk or visit a free museum. They can also cook together at home instead of eating out. For example, my friends and I often have a picnic in the park, and everyone brings one dish.'),
    ('When can a change of plan make a day better?', '· khi nào thay đổi kế hoạch lại tốt hơn', 'Sometimes, when … , we … . For example, last …',
     ['Sometimes,', 'when we miss a bus,', 'we find', 'something new.'], 'Sometimes, when we miss a bus, we find something new. For example, last month I missed my bus and discovered a lovely café near the bus stop. Now it is my favourite place, so a change of plan can be a nice surprise.'),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("Last Saturday, we <B> with friends in the evening. We had dinner and watched a film in town.", ["went out", "stayed", "missed a bus", "took an exam"], "go out = ra ngoài chơi (went out)"),
    ("After lunch, we <B> by the lake. The weather was lovely.", ["went for a walk", "took an exam", "missed a bus", "spent money"], "go for a walk = đi dạo (went for a walk)"),
    ("Mum and I <B> at the market on Sunday. We bought fruit and some new shoes.", ["went shopping", "went for a walk", "took an exam", "relaxed"], "go shopping = đi mua sắm (went shopping)"),
    ("It was too far to walk, so we <B> to the museum. It was number 09.", ["took the bus", "took a photo", "took an exam", "went out"], "take the bus = đi xe buýt (took the bus)"),
    ("The view from the mountain was beautiful, so I <B> with my phone.", ["took a photo", "took the bus", "took an exam", "missed a bus"], "take a photo = chụp ảnh (took a photo)"),
    ("I <B> in maths on Friday morning, and I got 9 out of 10!", ["took an exam", "took a photo", "took the bus", "went out"], "take an exam = đi thi (took an exam)"),
    ("Last summer we <B> our grandparents in Hue and stayed for a week.", ["visited", "bought", "met", "explored"], "visit = thăm (visited)"),
    ("I <B> a new T-shirt at the market. It was only 80,000 dong.", ["bought", "visited", "met", "stayed"], "buy = mua (bought)"),
    ("I <B> my best friend at the café at three, and we talked for two hours.", ["met", "bought", "stayed", "visited"], "meet = gặp (met)"),
    ("It rained all day on Sunday, so we <B> at home and played board games.", ["stayed", "met", "bought", "explored"], "stay = ở lại (stayed)"),
    ("Today is Tuesday, so <B> was Monday.", ["yesterday", "last weekend", "in the end", "ago"], None, "V1"),
    ("<B>, we went camping by the river. We left on Saturday morning and came back on Sunday evening.", ["Last weekend", "Yesterday", "In the end", "Tomorrow"], None, "V2"),
    ("We wanted to see a film, but the tickets were sold out. <B>, we went bowling instead.", ["In the end", "Yesterday", "Last weekend", "Ago"], None, "V3"),
    ("I <B> at the festival: I bought food, drinks and a T-shirt. Now my wallet is empty!", ["spent a lot of money", "missed a bus", "caught a bus", "explored"], "spend money = tiêu tiền (spent)", "V4"),
    ("We ran to the bus stop and <B> just in time. The doors closed behind us.", ["caught the bus", "missed the bus", "spent money", "took a photo"], "catch a bus = bắt kịp xe buýt (caught)", "V5"),
    ("I got up late and <B>, so I had to wait thirty minutes for the next one.", ["missed the bus", "caught the bus", "went shopping", "stayed"], "miss a bus = lỡ xe buýt (missed)"),
    ("On our first day in Hoi An, we <B> the old town. We walked down every small street.", ["explored", "relaxed", "invited", "stayed"], "explore = khám phá (explored)"),
    ("After a busy week, I <B> on Sunday. I read a book and listened to music on the sofa.", ["relaxed", "explored", "invited", "missed"], "relax = thư giãn (relaxed)"),
    ("It was my birthday, so I <B> five friends to my house for dinner.", ["invited", "relaxed", "explored", "missed"], "invite = mời (invited)"),
    ("The party was great. Everyone danced and laughed. We really <B>!", ["enjoyed ourselves", "spent money", "missed the bus", "took an exam"], "enjoy yourself = vui vẻ (enjoyed ourselves)"),
]

TEST_G = [
    ("Last Saturday, I <B> my cousin to the cinema.", ["invited", "invite", "invites", "inviting"], "quá khứ đơn: invite → invited", "G1"),
    ("We <B> the first bus, so we waited for the next one.", ["missed", "miss", "misses", "missing"], "quá khứ đơn: miss → missed", "G2"),
    ("Yesterday she <B> a novel at the bookshop.", ["bought", "buyed", "buys", "buy"], "buy → bought (bất quy tắc)", "G3"),
    ("At lunchtime, we <B> sandwiches in the park.", ["ate", "eated", "eat", "eats"], "eat → ate (bất quy tắc)", "G4"),
    ("I <B> some photographs of the old bridge last weekend.", ["took", "taked", "take", "takes"], "take → took (bất quy tắc)", "G5"),
    ("They <B> home in the evening, tired but happy.", ["returned", "return", "returns", "returnned"], "return → returned", "G6"),
    ("We <B> to Ha Long Bay last summer.", ["went", "goed", "go", "goes"], "go → went"),
    ("I <B> my old teacher at the market yesterday.", ["met", "meeted", "meet", "meets"], "meet → met"),
    ("My family <B> at a small hotel by the sea last July.", ["stayed", "staied", "stay", "stays"], "stay → stayed (nguyên âm + y → + ed)"),
    ("We <B> a lot of money at the night market.", ["spent", "spended", "spend", "spends"], "spend → spent"),
    ("She <B> the bus to the city centre two days ago.", ["caught", "catched", "catch", "catches"], "catch → caught"),
    ("The film <B> at eight and finished at ten.", ["started", "start", "starts", "startted"], "start → started"),
    ("I <B> my homework, then I went to bed.", ["finished", "finish", "finishes", "finishd"], "finish → finished"),
    ("We <B> in the end, but it was a difficult match.", ["won", "winned", "win", "wins"], "win → won"),
    ("My brother <B> me a postcard from Sa Pa.", ["sent", "sended", "send", "sends"], "send → sent"),
    ("It <B> cold last weekend, so we stayed inside.", ["was", "were", "is", "did"], "it → was"),
    ("We <B> the museum and saw some old boats.", ["visited", "visitted", "visit", "visits"], "visit → visited"),
    ("I <B> an email to my friend last night.", ["wrote", "writed", "write", "writes"], "write → wrote"),
    ("They <B> to a lot of music at the festival.", ["listened", "listen", "listens", "listenned"], "listen → listened"),
    ("We <B> in the lake because the water was warm.", ["swam", "swimmed", "swim", "swims"], "swim → swam"),
]
