# -*- coding: utf-8 -*-
"""Lesson 34 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 34.
Listening: VOA Let's Learn English Level 2 Lesson 29 "Where There's Smoke ..." (voa/34_p1.txt, full episode) and VOA "US Educators
Increasingly Urge Total Phone Bans in Schools" (voa/34_p2.txt, three parts of the report: teachers, students, parents).
Passage 3: Wikipedia, "Dagen H" (facts checked against the article, 23/12/2026).
IELTS types in this lesson: Listening sentence + summary completion · multiple choice + choose TWO;
Reading TFNG + sentence completion · matching headings + matching features · multiple choice + summary with a word list;
Writing Task 1 bar chart (two groups) · Task 2 agree or disagree."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 34
LESSON = dict(
    num="34", file="Lesson34_You_Must_Wear_A_Helmet.html",
    title="You Must Wear a Helmet", h1="You must wear a helmet", h1sub="You mustn’t touch the machines. You don’t have to bring lunch.",
    src="Lesson 34 · A1 → A2 · V15, V36, V58 · G32, G34", icons="🦺⛑️📜🚫✅⚠️",
    nav_vocab="🦺", prev="33", vocab_tag="Rules · safety · at work · 20 words + extras",
    vocab_title="Rules and safety · 20 lesson words + extras",
    grammar_tag="must / mustn’t · have to / don’t have to",
    g1_label="must, mustn’t or don’t have to?", g1_title="1 · must · have to · mustn’t · don’t have to",
    sp1_label="Part 1 · rules at home and at school", sp1_h3="Part 1 · Interview: rules, uniforms, housework", main="#9b2d5e",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 33 ----------------
WARMUP = [
    ("You look very tired. You <B> take a break.", ["are", "should", "have"], "should", "Lời khuyên: should + V1."),
    ("The soup is <B> hot to eat. Wait a minute.", ["enough", "much", "too"], "too", "too + tính từ + to V1."),
    ("She doesn’t get <B> sleep, so she can’t concentrate.", ["enough", "too", "many"], "enough", "enough + danh từ (enough sleep)."),
    ("Is he well <B> to go back to school?", ["too", "much", "enough"], "enough", "tính từ + enough (well enough)."),
    ("You shouldn’t <B> breakfast.", ["to skip", "skip", "skipping"], "skip", "shouldn’t + V1 (skip)."),
    ("There are too <B> people in this small room.", ["many", "much", "enough"], "many", "people đếm được → too many."),
    ("I have an <B> with the dentist at three o’clock.", ["exercise", "illness", "appointment"], "appointment", "appointment = cuộc hẹn."),
    ("A cough is a common <B> of a cold.", ["symptom", "medicine", "diet"], "symptom", "symptom = triệu chứng."),
    ("Fruit and vegetables are part of a healthy <B>.", ["stress", "diet", "pain"], "diet", "healthy diet = chế độ ăn lành mạnh."),
    ("My sister is a nurse. She takes <B> of sick children.", ["care", "rest", "advice"], "care", "take care of = chăm sóc."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Rules · quy định", [
        ("rule", "/ruːl/", "quy tắc, nội quy", "something that tells you what you must or must not do", "The first rule in the library is “Be quiet”.", "📜"),
        ("compulsory", "/kəmˈpʌlsəri/", "bắt buộc", "you must do it because it is a rule", "English is compulsory at our school.", "❗"),
        ("optional", "/ˈɒpʃənl/", "không bắt buộc", "you can choose to do it or not", "The art class is optional.", "🔘"),
        ("prohibited", "/prəˈhɪbɪtɪd/", "bị cấm", "you must not do it because of a rule or law", "Smoking is prohibited on the plane.", "🚫"),
        ("allowed", "/əˈlaʊd/", "được phép", "you can do it because the rules say yes", "Dogs are allowed in this park.", "✅"),
        ("obey", "/əˈbeɪ/", "tuân theo", "do what a rule or a person tells you to do", "Drivers have to obey traffic rules.", "👮"),
    ]),
    ("2 · Before a visit · trước chuyến tham quan", [
        ("permission", "/pəˈmɪʃn/", "sự cho phép", "when someone says that you can do something", "You need permission to leave the class.", "🙋"),
        ("permission slip", "/pəˈmɪʃn slɪp/", "phiếu cho phép", "a paper that your parents sign before a school trip", "My mother has to sign the permission slip.", "📝"),
        ("instruction", "/ɪnˈstrʌkʃn/", "hướng dẫn", "words that tell you how to do something", "Read the instructions before you use the machine.", "📋"),
        ("responsibility", "/rɪˌspɒnsəˈbɪləti/", "trách nhiệm", "something that is your job or duty", "Feeding the cat is my responsibility.", "🤝"),
    ]),
    ("3 · Safety · an toàn", [
        ("safe", "/seɪf/", "an toàn", "not in danger", "The bridge is strong and safe.", "🛡️"),
        ("unsafe", "/ʌnˈseɪf/", "không an toàn", "not safe", "The old lift is unsafe.", "🪜"),
        ("dangerous", "/ˈdeɪndʒərəs/", "nguy hiểm", "it can hurt you or kill you", "It is dangerous to swim here.", "☠️"),
        ("safety sign", "/ˈseɪfti saɪn/", "biển an toàn", "a picture or words that tell you about a danger", "There is a safety sign on the door.", "⚠️"),
        ("protective clothing", "/prəˌtektɪv ˈkləʊðɪŋ/", "quần áo bảo hộ", "special clothes that keep you safe at work", "The workers wear protective clothing.", "🦺"),
    ]),
    ("4 · At a factory · trong nhà máy", [
        ("uniform", "/ˈjuːnɪfɔːm/", "đồng phục", "the same clothes for everyone in a school or a job", "The nurses wear a blue uniform.", "👔"),
        ("helmet", "/ˈhelmɪt/", "mũ bảo hiểm", "a hard hat that protects your head", "You must wear a helmet on a motorbike.", "⛑️"),
        ("jewellery", "/ˈdʒuːəlri/", "trang sức", "rings, necklaces and other pretty things that you wear", "Please take off your jewellery.", "💍"),
        ("machine", "/məˈʃiːn/", "máy móc", "a thing with moving parts that does a job", "This machine makes a thousand biscuits an hour.", "⚙️"),
    ]),
    ("5 · Opposites · từ trái nghĩa", [
        ("possible", "/ˈpɒsəbl/", "có thể", "it can happen or you can do it", "Is it possible to pay by card?", "👍"),
        ("impossible", "/ɪmˈpɒsəbl/", "không thể", "it cannot happen or you cannot do it", "It is impossible to finish this today.", "🙅"),
        ("tidy", "/ˈtaɪdi/", "gọn gàng", "with everything in the right place", "Her desk is always tidy.", "🧹"),
        ("untidy", "/ʌnˈtaɪdi/", "bừa bộn", "not tidy", "His room is untidy. There are clothes everywhere.", "🗑️"),
    ]),
]

MATCH = {
    "left": ["compulsory", "optional", "prohibited", "allowed", "protective clothing", "safety sign", "instruction", "responsibility", "obey", "permission slip"],
    "right": [
        ("a", "words that tell you how to do something"),
        ("b", "you can choose to do it or not"),
        ("c", "do what a rule or a person tells you to do"),
        ("d", "special clothes that keep you safe at work"),
        ("e", "you must do it because it is a rule"),
        ("f", "a paper that your parents sign before a school trip"),
        ("g", "you must not do it because of a rule or law"),
        ("h", "something that is your job or duty"),
        ("i", "a picture or words that tell you about a danger"),
        ("j", "you can do it because the rules say yes"),
    ],
    "key": {"1": "e", "2": "b", "3": "g", "4": "j", "5": "d", "6": "i", "7": "a", "8": "h", "9": "c", "10": "f"},
}

SPELL = [
    ("bắt buộc (tính từ)", "compulsory", "L34-V1"), ("không bắt buộc, tự chọn", "optional", "L34-V2"), ("bị cấm", "prohibited", "L34-V3"),
    ("được phép", "allowed", "L34-V4"), ("quần áo bảo hộ", "protective clothing", "L34-V5"),
    ("trách nhiệm", "responsibility", ""), ("sự cho phép", "permission", ""), ("đồng phục", "uniform", ""), ("nguy hiểm", "dangerous", ""), ("tuân theo", "obey", ""),
]

BANK = {
    "words": ["rule", "uniform", "permission", "safe", "unsafe", "possible", "impossible", "tidy", "untidy", "dangerous"],
    "items": [
        ("We have a ", " in our family: no phones at the dinner table.", "rule"),
        ("All the police officers wear a green ", ".", "uniform"),
        ("You can’t take photos here without ", " from the museum.", "permission"),
        ("Don’t worry. The water is clean, and it is ", " to drink.", "safe"),
        ("Two steps are broken, so this old ladder is ", ".", "unsafe"),
        ("Is it ", " to change my ticket? — Yes, it is. It only takes a minute.", "possible"),
        ("I have tried ten times. It is ", " to open this box!", "impossible"),
        ("He puts everything back in the right place, so his desk is always ", ".", "tidy"),
        ("There are clothes and old cups all over the floor. The room is very ", ".", "untidy"),
        ("Don’t touch that snake! It is very ", ".", "dangerous"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("must / mustn’t + V1", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["S + <b>must</b> + V1", "phải … (nội quy, bắt buộc)", "We [[must wear]] closed shoes."],
        ["S + <b>must not</b> (mustn’t) + V1", "không được … (bị cấm)", "You [[must not touch]] the machines."],
        ["<b>Must</b> + S + V1?", "… có phải … không?", "[[Must]] I [[sign]] here? — Yes, please."],
    ], "<b>must</b> giống nhau với mọi chủ ngữ, không có <b>to</b>: She must <b>go</b>. Đọc mustn’t là /ˈmʌsnt/ (không đọc chữ t đầu)."),
    ("have to / has to + V1", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["S + <b>have to / has to</b> + V1", "phải …", "She [[has to follow]] the rules."],
        ["<b>Do / Does</b> + S + <b>have to</b> + V1?", "… có phải … không?", "[[Do]] we [[have to return]] a form? — Yes, we do."],
        ["Quá khứ: S + <b>had to</b> + V1 · <b>didn’t have to</b> + V1", "đã phải … / đã không cần …", "I [[had to work]] late yesterday. · We [[didn’t have to pay]]."],
    ], "<b>must</b> không có dạng quá khứ → dùng <b>had to</b>. Câu hỏi và phủ định của have to dùng <b>do / does / did</b>."),
    ("mustn’t khác don’t have to", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>mustn’t</b> + V1", "bị cấm (prohibited)", "You [[mustn’t bring]] a camera into this room."],
        ["<b>don’t / doesn’t have to</b> + V1", "không cần, tùy bạn (optional)", "You [[don’t have to bring]] lunch. The factory has sandwiches."],
        ["<b>needn’t</b> + V1", "= don’t have to (gặp trong bài đọc)", "You [[needn’t bring]] a notebook; it is optional."],
    ], "must = have to (gần giống nhau), nhưng <b>mustn’t ≠ don’t have to</b>. Đây là chỗ hay nhầm."),
]
ERRORS = [
    ("We must to wear closed shoes.", "We must wear closed shoes."),
    ("She have to follow the rules.", "She has to follow the rules."),
    ("You don’t must touch the machines.", "You mustn’t touch the machines."),
    ("Have we to return a form?", "Do we have to return a form?"),
    ("It is optional, so you mustn’t come.", "It is optional, so you don’t have to come."),
    ("Yesterday, I must work late.", "Yesterday, I had to work late."),
]

GP1 = [
    ("It’s a rule: everyone <B> wear a helmet here.", ["is", "must", "have"], "must", "Nội quy bắt buộc: must + V1."),
    ("The sign says NO SWIMMING, so you <B> swim here.", ["mustn’t", "don’t have to", "needn’t"], "mustn’t", "Bị cấm → mustn’t."),
    ("My brother <B> to start work at six.", ["have", "must", "has"], "has", "He → has to + V1."),
    ("Lunch is free. You <B> bring any food.", ["mustn’t", "must", "don’t have to"], "don’t have to", "Không cần thiết → don’t have to."),
    ("<B> you have to wear a uniform at school?", ["Do", "Are", "Must"], "Do", "Câu hỏi: Do + S + have to + V1?"),
    ("Last night, I <B> to help my mother.", ["must", "had", "have"], "had", "Quá khứ → had to."),
    ("You must <B> your name on the form.", ["to write", "writing", "write"], "write", "must + V1, không có to."),
    ("The class is optional. You <B> come if you’re busy.", ["needn’t", "mustn’t", "must"], "needn’t", "needn’t = don’t have to (không cần)."),
]

GP1B = [
    ("You ", " not touch the machines. (must / have)", "must", "must", "L34-G1"),
    ("We have ", " wear closed shoes.", "to", "to", "L34-G2"),
    ("You do not have ", " bring lunch.", "to", "to", "L34-G3"),
    ("", " we have to return a form? (Do / Must)", "Do", "Do", "L34-G4"),
    ("She ", " to follow the rules. (have / has)", "has", "has", "L34-G5"),
    ("You ", " bring a notebook; it is optional. (needn’t / mustn’t)", "needn't|need not", "needn’t", "L34-G6"),
    ("I was late yesterday, so I ", " to take a taxi. (have → past)", "had", "had", ""),
    ("He doesn’t ", " to wear a uniform. (has / have)", "have", "have", ""),
]

GP2 = [
    ("It is compulsory to wear a helmet. → <b>You must …</b>", "You must wear a helmet.", "You must wear a helmet"),
    ("It is not necessary to bring lunch. → <b>You don’t have to …</b>", "You don’t have to bring lunch.", "You don't have to bring lunch|You do not have to bring lunch"),
    ("It is prohibited to use phones in class. → <b>You mustn’t …</b>", "You mustn’t use phones in class.",
     "You mustn't use phones in class|You must not use phones in class|You mustn't use your phone in class|You must not use your phone in class"),
    ("she / sign / the form → <b>has to</b>", "She has to sign the form.", "She has to sign the form"),
    ("we / wear / a uniform? → <b>have to · question</b>", "Do we have to wear a uniform?", "Do we have to wear a uniform"),
    ("I must get up early. (yesterday) → <b>had to</b>", "I had to get up early yesterday.", "I had to get up early yesterday|Yesterday I had to get up early"),
]

GP3 = [
    ("You must to show your ticket.", "You must show your ticket.", "You must show your ticket", "must + V1, không có to"),
    ("My brother have to wear a uniform.", "My brother has to wear a uniform.", "My brother has to wear a uniform", "He → has to"),
    ("You don’t must smoke here.", "You mustn’t smoke here.", "You mustn't smoke here|You must not smoke here", "Phủ định của must là mustn’t"),
    ("Does she has to work today?", "Does she have to work today?", "Does she have to work today", "Sau Does dùng have"),
    ("It was free, so we hadn’t to pay.", "It was free, so we didn’t have to pay.", "It was free, so we didn't have to pay|It was free, so we did not have to pay", "Quá khứ phủ định: didn’t have to + V1"),
    ("He doesn’t has to come early.", "He doesn’t have to come early.", "He doesn't have to come early|He does not have to come early", "Sau doesn’t dùng have"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA34", title="The fire safety monitor", src="../audio/L34_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English Level 2 · Lesson 29: Where There’s Smoke …",
    blocks=[
        dict(type="sentence", limit="ONE WORD ONLY", items=[
            ("Anna is the new fire safety ", " at her office.", "monitor"),
            ("The firehouse is a firefighter’s second ", ".", "home"),
            ("You should install a fire alarm and test it ", ".", "monthly|month"),
            ("Make sure that the ", " of the alarm are fully charged.", "batteries"),
            ("In your home, office and school, you should know where the emergency ", " are.", "exits"),
        ]),
        dict(type="summary", limit="ONE WORD ONLY", title="In a fire emergency", text=(
            "Everybody should have an evacuation plan and practise getting out with fire {1}. In a fire, you must not use the elevator; you have to take the {2}. "
            "You should stay {3}, because smoke rises and the air is clear near the ground. Touch the {4} first, and do not open it when it is hot. "
            "When your clothes are on fire, you must not {5}. You must stop, drop and roll."),
            answers=["drills|drill", "stairs", "low", "door", "run"]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["named me fire safety monitor", "a firefighter’s second home", "Test it monthly", "make sure the batteries are fully charged",
                                "where your emergency exits are located", "getting out safely with fire drills", "Always use the stairs", "Stay low. Smoke rises.",
                                "If you touch a door and it’s hot, don’t open it.", "Do not run."])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB34", title="Phones at school", src="../audio/L34_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · US Educators Increasingly Urge Total Phone Bans in Schools (2024, three parts)",
    blocks=[
        dict(type="mcq", items=[
            ("What do most US schools already have?", ["a box for phones in every room", "rules about phones in class", "lessons about safe phone use"], 1),
        ]),
        dict(type="two", q="Which TWO things do students do on their phones in class?", opts=[
            "They call their parents.", "They play games.", "They take photos of the board.", "They go shopping.", "They look up new words."], ans=(1, 3)),
        dict(type="mcq", items=[
            ("What do students have to do in James Granger’s science class?", ["leave their phones in a special container", "switch off their phones", "use their phones for tests"], 0),
            ("What does Patrick Truman say about his students?", ["They buy new phones every year.", "They are happy with the ban.", "They still find ways to hide their phones."], 2),
        ]),
        dict(type="two", q="Which TWO opinions about the bans do we hear?", opts=[
            "Students say that phones help them to talk to family and friends.", "Teachers say that the bans are too expensive.",
            "Parents are worried about an emergency at school.", "Doctors say that phones are safe for children.", "Students want to study at home."], ans=(0, 2)),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["Most U.S. schools already have rules", "gaming, listening to music", "and shopping", "place their phones in a special container",
                                "find ways to hide their phones", "their main method of communication with family and friends", "if there is a school emergency"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "The Factory Visit"
P1 = [
    p1_syllabus(N),
    "At home, I show the instructions to my little brother, and he laughs at the picture of the protective clothing. The hat, the long white coat and the plastic shoe covers look very strange! But I know that they are there for a good reason. My teacher says that we don’t have to be nervous. We just have to listen, stay together and ask polite questions.",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The factory makes chocolate and sweets.", "NOT GIVEN", "Bài chỉ nói a food factory, không nói làm món gì."),
        ("Students can wear jewellery in the production area.", "FALSE", "Jewellery is not allowed in the production area."),
        ("The rules help to keep visitors and workers safe.", "TRUE", "These rules protect both visitors and workers."),
        ("Bringing a notebook is compulsory.", "FALSE", "L34-R4 · Bringing a notebook is optional."),
        ("The class learns to read safety signs before the visit.", "TRUE", "Before we go, we practise reading common safety signs."),
        ("The teacher worked in this factory many years ago.", "NOT GIVEN", "Bài không nói gì về công việc trước đây của giáo viên."),
    ]),
    dict(type="sentence", limit="ONE WORD ONLY", items=[
        ("Students must return the permission slip before ", ".", "Wednesday", "Wednesday", "L34-R2"),
        ("They have to wear closed ", " and protective clothing.", "shoes"),
        ("They must not enter a room without their ", ".", "guide"),
        ("They do not have to bring lunch, because the factory will give them water and ", ".", "sandwiches", "sandwiches", "L34-R3"),
        ("Students with special food ", " should tell the teacher before the visit.", "requirements"),
        ("The writer’s little ", " thinks that the special clothes look funny.", "brother"),
    ]),
]

P2_TITLE = "The Workshop Behind the Library"
P2 = [
    ("A", "Most libraries have the same famous rule: you must be quiet. But behind the library in our town, there is a noisy room with a red door. It is a free workshop where people can repair a chair or build a bookshelf. The librarian, Mr Khoi, opened it two years ago, because he wanted young and old people to learn together."),
    ("B", "Before you use the machines, you have to take a one-hour safety course. The teacher is Mr Loc, who was a carpenter for forty years. He explains every safety sign and the red emergency button. “A machine doesn’t know that it’s your first day,” he always says. Nobody is allowed to start without his name on their card."),
    ("C", "Mr Loc also wrote the list of rules on the wall. You must wear safety glasses and closed shoes. You must not wear a scarf or a necklace near a machine. You must never work alone. Children under twelve are allowed to visit, but they have to stay with an adult. And at the end, everybody has to sweep the floor."),
    ("D", "Some things are not on the list. Members do not have to pay, and they do not have to be good at making things. Thu, a nursing student, came because her desk was broken. “I thought that I had to bring my own tools,” she says, “but I didn’t need anything.” She repaired it in one afternoon."),
    ("E", "Has there ever been an accident? Only one. A man forgot his glasses, and some dust went into his eye. He was fine, but the next day Mr Loc put a mirror next to the door with the words: “Look at your face. Where are your glasses?” Now Mr Khoi would like to open the workshop on Sundays, too. But first, he has to find another teacher like Mr Loc."),
]
R2_BLOCKS = [
    dict(type="headings", headings=["The high price of new machines", "A lesson that is compulsory", "What you must and mustn’t do", "A competition for young builders",
                                    "A small accident and a clever idea", "An unusual room in a quiet place", "Why the library had to close", "Things that you don’t need"],
         items=[("A", 5), ("B", 1), ("C", 2), ("D", 7), ("E", 4)]),
    dict(type="features", title="List of people", who="person", whos="people", any=True, list=[("A", "Mr Khoi"), ("B", "Mr Loc"), ("C", "Thu")], items=[
        ("expected to bring some tools to the workshop", "C"),
        ("gives the lesson about safety", "B"),
        ("had the idea to open the workshop", "A"),
        ("wrote the rules for the workshop", "B"),
        ("is looking for one more teacher", "A"),
    ]),
]

# Passage 3: real facts from Wikipedia, "Dagen H" (en.wikipedia.org, read 23/12/2026).
P3_TITLE = "The Day Sweden Changed Sides"
P3_SRC = "Passage 3 · adapted from Wikipedia · Dagen H"
P3 = [
    ("A", "Imagine that one morning you have to drive on the other side of the road. You must stop, move across and start again, and so must everybody else in your country. This really happened in Sweden on Sunday, 3 September 1967. Swedish people call it Dagen H, or H-Day. The letter H comes from “högertrafik”, the Swedish word for traffic on the right."),
    ("B", "Before that day, people in Sweden drove on the left. This was a problem for two reasons. Firstly, drivers in Norway and Finland used the right side of the road, and about five million vehicles crossed the borders every year. Secondly, more than ninety percent of Swedish drivers had cars with the steering wheel on the left, like cars in countries with traffic on the right. When they wanted to pass a slow car on a narrow road, they could not see the road ahead well, and this caused many accidents. However, most people did not want a change. In 1955, eighty-three percent of them voted to stay on the left. But the number of cars was growing fast, and in 1963 the parliament decided that Sweden had to change."),
    ("C", "The country had four years to prepare. Everybody had to remember the date, so the H-Day symbol was on milk cartons and even on underwear. Drivers got special gloves and stickers, and there was a song competition on television. The winning song told people to keep to the right. At the same time, workers put up new traffic lights and covered them with black plastic. They painted new white lines on the roads and hid them under black tape. They also had to remove or change about 350,000 road signs."),
    ("D", "On the big day, most drivers had to stay off the roads from one o’clock in the morning. At ten minutes to five, all the vehicles that were still on the road had to stop. The drivers moved carefully to the right side, stopped again and waited. They were not allowed to go before five o’clock. In Stockholm, most drivers had to wait until three o’clock in the afternoon, because the workers there had so much to do."),
    ("E", "The result was surprising. There were only 157 small accidents in the whole country on that day, and people were hurt in just 32 of them. For some weeks, Swedish roads were very safe, because drivers were so careful. But this did not last. By 1969, the number of accidents was back at the old level. And not everything moved to the right. Trains did not have to change, and neither did the metro in Stockholm. They still travel on the left today."),
]
R3_BLOCKS = [
    dict(type="mcq", items=[
        ("Why was it dangerous for Swedish drivers to pass a slow car before 1967?", ["Their cars were too old.", "They could not see the road well.", "The traffic lights did not work."], 1),
        ("What did most Swedish people want in 1955?", ["to keep the old rule", "to build new roads", "to follow the example of Norway"], 0),
        ("What did drivers have to do just before five o’clock on H-Day?", ["turn off their lights", "go home and wait", "stop, move to the right and stop again"], 2),
        ("What does the writer say about trains in Sweden?", ["They are not allowed in Stockholm.", "They still use the left side.", "They changed sides in 1969."], 1),
    ]),
    dict(type="wordsum", title="Getting ready for H-Day", words=[("A", "accidents"), ("B", "afraid"), ("C", "buses"), ("D", "careful"), ("E", "gloves"), ("F", "lights"), ("G", "lines"), ("H", "songs")],
         text=("The Swedish government wanted everybody to know about the change. People saw the H-Day symbol on everyday things, and drivers even received special {1}. "
               "Workers covered the new traffic {2} with plastic and hid the new white {3} under tape. On the day of the change, there were only a few small {4}. "
               "For some weeks, drivers were very {5}, but two years later everything was the same as before."),
         key=["E", "F", "G", "A", "D"]),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Necessary school rules (100–120 words)', h='Task 1 · Which school rules are necessary?',
    task=task_text('The bar chart below shows which school rules 50 students and 50 parents think are necessary.', words="100–120"),
    chart=dict(kind='bar', title='Necessary school rules in the opinion of 50 students and 50 parents', unit='Number of people', what='people',
               cats=['Arrive on time', 'Tidy the classroom', 'Wear a uniform', 'Do not use phones in class', 'Do not eat in class'],
               series=[('Students', [42, 35, 28, 22, 18]), ('Parents', [45, 30, 40, 46, 25])], max=50, step=10, cat_head='School rule'),
    outline=[
        ('Introduction', 'One sentence: what does the bar chart show? Say <b>who</b> the two groups are.', 'What is the chart about? Which two groups?',
         ['The bar chart shows which school rules …', '50 students and 50 parents', 'think are necessary']),
        ('Overview', 'Start with <b>Overall, …</b> Say one thing that is the same and one thing that is different. No numbers here.', 'What do both groups think? Where are they different?',
         ['Overall, both groups think that …', 'students must arrive on time', 'but their opinions about phones are very different']),
        ('Details 1<br>Similar opinions', 'Describe the rules with similar numbers. Use <b>must / have to</b>.', 'Which rules have similar numbers for the two groups?',
         ['Forty-two students and forty-five parents …', 'must be on time', 'have to tidy the classroom']),
        ('Details 2<br>Different opinions', 'Start with <b>In contrast, …</b> Describe phones and uniforms, then the least popular rule.', 'Which rules have very different numbers?',
         ['In contrast, forty-six parents …', 'must not use phones', 'but only twenty-two students agree', 'the least popular rule']),
    ],
    model=[
        'The bar chart shows which school rules 50 students and 50 parents think are necessary.',
        'Overall, both groups think that students must arrive on time, but their opinions about phones are very different.',
        'Forty-two students and forty-five parents say that everybody must be on time. The two groups also agree about cleaning: thirty-five students and thirty parents think that students have to tidy the classroom.',
        'In contrast, forty-six parents believe that students must not use phones in class, but only twenty-two students agree. A uniform is necessary for forty parents and twenty-eight students. The rule about food is the least popular. Just eighteen students and twenty-five parents say that students must not eat in class.',
    ], secs=1200, mn=100, mx=120, extra=[2, 50],
)
W2 = dict(
    sub='Task 2 · Phones at school (180–220 words)', h='Task 2 · Must students leave their phones at home?',
    task=('Some people say that students must leave their mobile phones at home when they go to school.<br>'
          '<b>Do you agree or disagree?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion.', 'Do I agree or disagree with this rule?',
         ['Some people say that …', 'I disagree with this idea', 'schools need clear rules, but …', 'do not have to ban phones']),
        ('Body 1<br>Reason 1', 'Start with <b>Firstly, …</b> Give a reason + an example. Use <b>have to / had to</b>.', 'Why do students need their phones?',
         ['Firstly, …', 'need their phones to be safe', 'For example, …', 'did not have to worry']),
        ('Body 2<br>Reason 2', 'Start with <b>Secondly, …</b> Say how phones help in lessons and what the rule is.', 'How can a phone help in class? What must students do?',
         ['Secondly, …', 'a useful tool for learning', 'must ask the teacher first', 'take responsibility for …']),
        ('Other view', 'Say what other people think (<b>Of course, …</b>), then answer them (<b>However, …</b>).', 'What problem do phones cause? How can a rule solve it?',
         ['Of course, …', 'cannot concentrate', 'However, …', 'must stay in a box during the lesson']),
        ('Conclusion', 'Say your opinion again in different words. No new ideas.', 'What is my final answer?',
         ['In conclusion, …', 'I do not believe that …', 'should teach young people how to …']),
    ],
    model=[
        'Some people say that students must leave their mobile phones at home. I disagree with this idea. I think that schools need clear rules about phones, but they do not have to ban them completely.',
        'Firstly, students need their phones to be safe. Many young people travel a long way to school by bus or by bike. For example, when my bus broke down last month, I called my father, and he came to collect me. He did not have to worry about me.',
        'Secondly, a phone can be a useful tool for learning. In our English class, we sometimes record our voices or look up new words. We must ask the teacher first, and we have to put our phones away after the activity. In this way, we learn to take responsibility for our own behaviour.',
        'Of course, some students play games or send messages in class, and then they cannot concentrate. However, one simple rule can solve this problem: all phones must stay in a box during the lesson. Students can have them back at the end of the day.',
        'In conclusion, I do not believe that students must leave their phones at home. Phones can be useful and sometimes necessary, so schools should teach young people how to use them in a safe and polite way.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("a school rule", "nội quy trường học"), ("think … is necessary", "nghĩ … là cần thiết"), ("arrive on time", "đến đúng giờ"), ("tidy the classroom", "dọn lớp học"),
              ("wear a uniform", "mặc đồng phục"), ("agree about …", "đồng ý về …"), ("in the opinion of …", "theo ý kiến của …"), ("have a different opinion", "có ý kiến khác"),
              ("the least popular rule", "quy định ít được ủng hộ nhất"), ("necessary for parents", "cần thiết đối với phụ huynh")],
    t1_gram=[("số + N + <b>think / say / believe that</b> + mệnh đề", "Báo cáo ý kiến", "Thirty workers say that the lunch break is too short."),
             ("S + <b>must / must not</b> + V1", "Nói nội dung quy định", "Twenty drivers think that visitors must not park here."),
             ("S + <b>have to</b> + V1", "Nói việc bắt buộc", "Most nurses say that they have to work at night.")],
    t1_err=("Twenty drivers say that visitors must to pay.", "Twenty drivers say that visitors must pay.", "must + V1, không có to."),
    t2_words=[("ban phones", "cấm điện thoại"), ("a clear rule", "quy định rõ ràng"), ("a useful tool for learning", "công cụ học tập hữu ích"), ("look up new words", "tra từ mới"),
              ("ask the teacher first", "xin phép giáo viên trước"), ("take responsibility for", "chịu trách nhiệm về"), ("our own behaviour", "hành vi của chính mình"),
              ("send messages in class", "nhắn tin trong lớp"), ("solve a problem", "giải quyết vấn đề"), ("in a safe and polite way", "một cách an toàn và lịch sự")],
    t2_gram=[("S + <b>must / must not</b> + V1", "Nêu quy định", "Visitors must not feed the animals."),
             ("S + <b>do not have to</b> + V1", "Nói điều không bắt buộc", "Companies do not have to buy expensive computers."),
             ("S + <b>had to / did not have to</b> + V1", "Kể ví dụ trong quá khứ", "Last year, my uncle had to wear a tie every day.")],
    t2_err=("Workers mustn’t wear a tie. It is optional.", "Workers don’t have to wear a tie. It is optional.", "Không bắt buộc → don’t have to (mustn’t = bị cấm)."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Do you have to wear a uniform at school or at work?', '· bạn có phải mặc đồng phục không', 'Yes, I do. I have to … / No, I don’t. I can …',
     ['Yes, I have to wear', 'a white shirt', 'and blue trousers', 'from Monday to Friday.'], "Yes, I have to wear a white shirt and blue trousers from Monday to Friday. I like it, because I don’t have to choose my clothes every morning."),
    ('What rules do you have at home?', '· nhà bạn có quy định gì', 'We have … rules. We must … , and we mustn’t …',
     ['We have two rules.', 'We must take off', 'our shoes,', 'and we mustn’t use phones at dinner.'], "We have two important rules. We must take off our shoes at the door, and we mustn’t use our phones at the dinner table. My father made these rules."),
    ('Are you a tidy person?', '· bạn có phải người gọn gàng không', 'I think I am … . For example, …',
     ['I think I am', 'quite tidy.', 'For example, I make', 'my bed every morning.'], "I think I am quite tidy. For example, I make my bed every morning and put my books back on the shelf. My little brother’s side of the room is really untidy!"),
    ('Do you always obey traffic rules?', '· bạn có luôn tuân thủ luật giao thông không', 'Yes, I do, because … . I always …',
     ['Yes, I do,', 'because it is dangerous', 'to break them.', 'I always wear a helmet.'], "Yes, I do, because it is dangerous to break them. I always wear a helmet, and I stop at every red light, even early in the morning."),
    ('Did you have to do a lot of housework when you were a child?', '· hồi nhỏ bạn có phải làm nhiều việc nhà không', 'Yes, I had to … . / Not really. I only had to …',
     ['Not really.', 'I only had to', 'wash the dishes', 'and feed the cat.'], "Not really. I only had to wash the dishes after dinner and feed the cat. My older sister had to do the cooking when our parents were at work."),
]
CUE = dict(
    h='Part 2 · Describe an important rule',
    card='Describe a rule at your school or workplace that you think is important.',
    points=['what the rule is', 'who has to follow it', 'what happens when people break it'],
    explain='and explain why you think this rule is important.',
    lines=[
        ('What the rule is', '· quy định gì', 'The rule that I want to talk about is … : we must …',
         ['The rule', 'that I want to talk about', 'is about helmets:', 'we must wear one on our motorbikes.'], 'The rule that I want to talk about is about helmets. We must wear one when we come to school by motorbike.'),
        ('Who has to follow it', '· ai phải tuân theo', '… has to follow it. … don’t have to …',
         ['Everybody has to', 'follow this rule:', 'students, teachers', 'and parents.'], 'Everybody has to follow this rule: students, teachers and even parents who wait at the gate.'),
        ('When people break it', '· khi vi phạm thì sao', 'When someone breaks the rule, they have to … . Last month, …',
         ['When someone', 'breaks the rule,', 'they are not allowed', 'to park at school.'], 'When someone breaks the rule, they are not allowed to park at school, and the teacher calls their parents.'),
        ('Why it is important', '· vì sao quan trọng', 'I think this rule is important, because …',
         ['I think this rule', 'is important,', 'because a helmet', 'can save your life.'], 'I think this rule is important, because a helmet can save your life.'),
    ],
    model='I’d like to talk about a rule at my school that I think is really important. It is about helmets. We must wear a helmet when we come to school by motorbike or electric bike, and we have to fasten it, too. Everybody has to follow this rule: students, teachers and even the parents who wait at the gate. A guard stands there every morning and checks. When someone breaks the rule, they are not allowed to park at school that day, and their class teacher has to call their parents. Last month, my friend Duc forgot his helmet, so he had to leave his bike at a shop and walk the last part of the way. He was not happy! I think this rule is important, because our street is busy and there are many accidents there. A helmet is not expensive, but it can save your life. We don’t have to like every rule at school, but this one is really there to protect us.',
)
SP3 = [
    ('Why do children need rules?', '· vì sao trẻ em cần quy định', 'Children need rules because … . For example, …',
     ['Children need rules', 'because they don’t know', 'every danger.', 'For example, …'], "Children need rules because they don’t know every danger. For example, a small child must hold an adult’s hand near a busy road. Rules also help children to live with other people. However, parents should explain the reason for a rule, because children follow it well when they understand it."),
    ('Are there too many rules in schools today?', '· trường học ngày nay có quá nhiều nội quy không', 'I think … rules are necessary, but … . For example, students have to …',
     ['I think some rules', 'are necessary,', 'but others are not.', 'For example, …'], "I think some rules are necessary, but others are not. Rules about safety must be strong, because an accident in a science room can be very dangerous. On the other hand, some schools have rules about hair or the colour of shoes. In my opinion, students don’t have to look the same to study well."),
    ('What should a company do when a worker breaks a safety rule?', '· công ty nên làm gì khi nhân viên vi phạm an toàn', 'Firstly, the manager should … . After that, … . But some people …',
     ['Firstly,', 'the manager should talk', 'to the worker', 'and find the reason.'], "Firstly, the manager should talk to the worker and find the reason. Perhaps the instructions were not clear, or the protective clothing was too small. After that, the worker should take the safety course again. But some people break the same rule many times, and then they have to stop working with dangerous machines."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("We have a <B> in our family: no phones at the dinner table.", ["rule", "uniform", "helmet", "permission"]),
    ("All the nurses in this hospital wear the same blue <B>.", ["uniform", "permission", "rule", "machine"]),
    ("Students can’t leave school early without their parents’ <B>.", ["permission", "uniform", "machine", "helmet"]),
    ("Don’t worry. The bridge is new and strong, and it’s completely <B> for heavy lorries.", ["safe", "unsafe", "impossible", "untidy"]),
    ("Please don’t use that old lift. The doors don’t close, and it’s <B>.", ["unsafe", "safe", "tidy", "optional"]),
    ("Is it <B> to pay by card? — Yes, it is. The card machine is right here.", ["possible", "impossible", "untidy", "prohibited"]),
    ("It’s <B> to read 900 pages in one evening. Nobody can read that fast!", ["impossible", "possible", "tidy", "compulsory"]),
    ("Everything in her room is in the right place, and there is nothing on the floor. She’s very <B>.", ["tidy", "untidy", "dangerous", "impossible"]),
    ("There are clothes, books and old cups all over his floor. His room is really <B>.", ["untidy", "tidy", "optional", "compulsory"]),
    ("You mustn’t swim here! The water is very fast, and it’s <B>.", ["dangerous", "safe", "tidy", "optional"]),
    ("Maths is <B> at our school. Every student has to study it.", ["compulsory", "optional", "prohibited", "untidy"], None, "V1"),
    ("The art class is <B>. You can come, but you don’t have to.", ["optional", "compulsory", "prohibited", "dangerous"], None, "V2"),
    ("Smoking is <B> on this plane. Look at the red sign: a cigarette with a line through it.", ["prohibited", "allowed", "optional", "compulsory"], None, "V3"),
    ("Are dogs <B> in this park? — Yes, they are, but they have to stay next to you.", ["allowed", "prohibited", "untidy", "impossible"], None, "V4"),
    ("The workers have to wear <B>: a helmet, strong gloves and a long white coat.", ["protective clothing", "safety signs", "permission slips", "jewellery"], None, "V5"),
    ("Look at the <B> on that door! It says, “Danger! Do not enter.”", ["safety sign", "permission slip", "uniform", "helmet"]),
    ("I can’t use this new camera yet. First, I have to read the <B>.", ["instructions", "uniforms", "responsibilities", "helmets"], "instruction = hướng dẫn (số nhiều: instructions)"),
    ("Feeding the cat is my brother’s <B>. He has to do it every morning and evening.", ["responsibility", "permission", "instruction", "uniform"]),
    ("Soldiers always have to <B> their officers. They can’t say no.", ["obey", "touch", "allow", "tidy"]),
    ("My mother has to sign this <B>, because our class is going to a factory on Friday.", ["permission slip", "safety sign", "uniform", "helmet"]),
]
TEST_G = [
    ("It’s very dangerous here. You <B> not touch the machines.", ["must", "have", "are", "has"], "bị cấm → must not + V1", "G1"),
    ("We have <B> wear closed shoes in the factory. It’s a rule.", ["to", "must", "for", "at"], "have to + V1", "G2"),
    ("You do not have <B> bring lunch. The factory will give us sandwiches.", ["to", "must", "for", "of"], "do not have to + V1 = không cần", "G3"),
    ("<B> we have to return a form? — Yes, before Wednesday.", ["Do", "Must", "Are", "Does"], "Do + S + have to + V1?", "G4"),
    ("She <B> to follow the rules, because she works in the factory now.", ["has", "have", "must", "having"], "She → has to + V1", "G5"),
    ("You <B> bring a notebook. It’s optional.", ["needn’t", "mustn’t", "must", "have to"], "không bắt buộc (optional) → needn’t = don’t have to", "G6"),
    ("Be quiet! You <B> talk during the exam. It’s against the rules.", ["mustn’t", "don’t have to", "needn’t", "must"], "bị cấm (against the rules) → mustn’t"),
    ("Tomorrow is a holiday, so I <B> get up early. I can stay in bed until ten.", ["don’t have to", "mustn’t", "must", "have to"], "không cần thiết → don’t have to"),
    ("My father is a pilot. He <B> wear a uniform every day.", ["has to", "have to", "must to", "has"], "He → has to + V1"),
    ("<B> your parents have to work on Saturdays? — No, they don’t.", ["Do", "Are", "Must", "Does"], "Do + they + have to …?"),
    ("Does your sister <B> to wear a helmet at work? — Yes, she does.", ["have", "has", "must", "having"], "sau Does dùng have (to)"),
    ("The museum was free yesterday, so we <B> pay.", ["didn’t have to", "don’t have to", "mustn’t", "hadn’t to"], "quá khứ (yesterday) → didn’t have to"),
    ("There were no buses last night, so I <B> walk home.", ["had to", "must", "have to", "must to"], "quá khứ (last night) → had to"),
    ("The sign says NO PHOTOS. You <B> take pictures here.", ["mustn’t", "don’t have to", "must", "don’t must"], "bị cấm → mustn’t"),
    ("You must <B> your seat belt in a car. It’s the law.", ["wear", "to wear", "wearing", "wears"], "must + V1 (wear)"),
    ("Dad <B> have to cook tonight. We’re all going to a restaurant.", ["doesn’t", "don’t", "isn’t", "mustn’t"], "He → doesn’t have to"),
    ("What time <B> be at the airport? — At six. Our flight is at eight.", ["do we have to", "do we must", "we have to", "have we"], "từ để hỏi + do + S + have to + V1?"),
    ("This medicine is very strong. It’s dangerous for children, so they <B> take it.", ["mustn’t", "don’t have to", "must", "needn’t"], "nguy hiểm, bị cấm → mustn’t"),
    ("Your homework is perfect. You <B> do it again.", ["don’t have to", "mustn’t", "must", "have to"], "không cần làm lại → don’t have to"),
    ("When I was at school, we <B> wear a white shirt every Monday.", ["had to", "must", "have to", "has to"], "quá khứ (When I was …) → had to"),
]
