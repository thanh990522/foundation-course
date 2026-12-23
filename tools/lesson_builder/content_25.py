# -*- coding: utf-8 -*-
"""Lesson 25 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 25.
Listening: VOA LLE Lesson 42 + Lesson 25 transcripts (voa/25_p1.txt, 25_p2.txt). Passage 3 kept from the draft (NOAA, Steamship Portland)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 25
LESSON = dict(
    num="25", file="Lesson25_What_Was_Happening.html",
    title="What Was Happening?", h1="What was happening?", h1sub="I was waiting outside when I heard a crash.",
    src="Lesson 25 · A1 → A2 · V34, V36 · G13, G14, G98", icons="🚲🚑👮📢🌧️📰",
    nav_vocab="🚲", prev="24", vocab_tag="Accidents · incidents · 20 words + extras",
    vocab_title="What was happening? · 20 lesson words + extras",
    grammar_tag="Past continuous · was / were + V-ing · when / while",
    g1_label="Past continuous", g1_title="1 · Past continuous: I was waiting · they were crossing",
    sp1_label="Part 1 · yesterday", sp1_h3="Part 1 · Interview: what were you doing?", main="#9c4a42",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "Did + V nguyên mẫu", "didn’t + V nguyên mẫu", "Who hỏi chủ ngữ → Who + V2", "Where did + S + V nguyên mẫu", "Did …? → Yes, I did.",
    "itinerary = lịch trình", "boarding pass = thẻ lên máy bay", "delay = sự chậm trễ", "souvenir = quà lưu niệm", "accommodation = chỗ ở"])

VOCAB = [
    ("1 · Crime · tội phạm", [
        ("thief", "/θiːf/", "kẻ trộm", "a person who takes things that belong to other people", "The thief took a bicycle from outside the shop.", "🦹"),
        ("steal", "/stiːl/", "lấy trộm", "take something that belongs to someone else without asking", "Someone stole my bag on the bus.", "👜"),
        ("police", "/pəˈliːs/", "cảnh sát", "the people whose job is to keep people safe and stop crime", "The police came and took the robbers away.", "👮"),
        ("prison", "/ˈprɪzn/", "nhà tù", "a place where people must stay as a punishment for a crime", "The thief spent two years in prison.", "🔒"),
        ("guilty", "/ˈɡɪlti/", "có tội", "having done something wrong or against the law", "The court found the man guilty.", "⚖️"),
    ]),
    ("2 · Things go wrong · sự cố", [
        ("accident", "/ˈæksɪdənt/", "tai nạn", "something bad that happens by chance and hurts someone or breaks something", "I saw an accident near the corner.", "💥"),
        ("crash", "/kræʃ/", "tiếng đổ vỡ lớn; va chạm", "a sudden loud noise when something falls or hits something", "We heard a loud crash behind the curtain.", "🔊"),
        ("noise", "/nɔɪz/", "tiếng ồn", "a sound, often loud or unpleasant", "What was that strange noise?", "📢"),
        ("break", "/breɪk/", "làm vỡ, làm hỏng", "make something go into pieces or stop working", "I broke my glasses when I fell.", "🔨"),
        ("repair", "/rɪˈpeə/", "sửa chữa", "make something that is broken work again", "Can you repair my bike?", "🔧"),
        ("lose", "/luːz/", "làm mất", "not be able to find something you had", "I lost my keys on the way home.", "🔑"),
    ]),
    ("3 · Falling · té ngã", [
        ("slip", "/slɪp/", "trượt chân", "slide by accident on something wet or smooth", "His bicycle slipped on the wet road.", "🌧️"),
        ("fall down", "/ˌfɔːl ˈdaʊn/", "ngã", "suddenly go down onto the ground by accident", "She tripped and fell down.", "🤕"),
        ("injured", "/ˈɪndʒəd/", "bị thương", "hurt in an accident", "Luckily, nobody was injured.", "🩹"),
        ("cyclist", "/ˈsaɪklɪst/", "người đi xe đạp", "a person who is riding a bicycle", "A cyclist was riding slowly along the road.", "🚴"),
    ]),
    ("4 · Help · giúp đỡ", [
        ("emergency", "/ɪˈmɜːdʒənsi/", "tình huống khẩn cấp", "a serious situation when you need help at once", "In an emergency, stay calm and call for help.", "🚨"),
        ("ambulance", "/ˈæmbjələns/", "xe cứu thương", "a vehicle that takes sick or hurt people to hospital", "Someone called an ambulance.", "🚑"),
        ("immediately", "/ɪˈmiːdiətli/", "ngay lập tức", "at once, without waiting", "Several people immediately went to help.", "⚡"),
        ("shout", "/ʃaʊt/", "hét lên", "say something very loudly", "A woman was shouting, “Help! Help!”", "🗣️"),
    ]),
    ("5 · Telling what happened · kể lại sự việc", [
        ("witness", "/ˈwɪtnəs/", "nhân chứng", "a person who sees something happen", "The police spoke to a witness.", "👀"),
        ("report", "/rɪˈpɔːt/", "báo cáo, trình báo", "tell someone, for example the police, about something that happened", "We reported the accident to the police.", "📝"),
        ("happen", "/ˈhæpən/", "xảy ra", "take place, often by chance", "What happened outside the shop?", "❓"),
        ("cross the road", "/ˌkrɒs ðə ˈrəʊd/", "băng qua đường", "walk from one side of a road to the other", "A boy was crossing the road near the corner.", "🚸"),
    ]),
]

MATCH = {
    "left": ["witness", "report", "emergency", "injured", "ambulance", "cross the road", "slip", "fall down", "happen", "immediately"],
    "right": [
        ("a", "slide by accident on something wet or smooth"),
        ("b", "a vehicle that takes sick or hurt people to hospital"),
        ("c", "at once, without waiting"),
        ("d", "a person who sees something happen"),
        ("e", "walk from one side of a road to the other"),
        ("f", "a serious situation when you need help at once"),
        ("g", "take place, often by chance"),
        ("h", "hurt in an accident"),
        ("i", "suddenly go down onto the ground by accident"),
        ("j", "tell someone, for example the police, about something that happened"),
    ],
    "key": {"1": "d", "2": "j", "3": "f", "4": "h", "5": "b", "6": "e", "7": "a", "8": "i", "9": "g", "10": "c"},
}

SPELL = [
    ("nhân chứng", "witness", "L25-V1"), ("báo cáo, trình báo", "report", "L25-V2"), ("tình huống khẩn cấp", "emergency", "L25-V3"),
    ("bị thương", "injured", "L25-V4"), ("xe cứu thương", "ambulance", "L25-V5"),
    ("kẻ trộm", "thief", ""), ("tai nạn", "accident", ""), ("tiếng ồn", "noise", ""), ("sửa chữa", "repair", ""), ("cảnh sát", "police", ""),
]

BANK = {
    "words": ["thief", "steal", "police", "prison", "guilty", "break", "repair", "noise", "accident", "lose"],
    "items": [
        ("A ", " took my bicycle while I was buying a drink.", "thief"),
        ("Please hold your bag. People sometimes ", " phones on crowded buses.", "steal"),
        ("We called the ", " and told them about the robbers.", "police"),
        ("After the trial, the robber went to ", " for three years.", "prison"),
        ("The judge decided that the man was ", ". He really took the money.", "guilty"),
        ("Be careful with that glass. Don't ", " it!", "break"),
        ("My phone stopped working, so a shop near my house will ", " it.", "repair"),
        ("I couldn't sleep because of the ", " from the street.", "noise"),
        ("There was an ", " at the corner, but nobody was hurt.", "accident"),
        ("Put your keys in your bag. You often ", " them!", "lose"),
    ],
}

GRAMMAR = [
    ("Quá khứ tiếp diễn: was / were + V-ing", ["Dạng", "Cấu trúc", "Ví dụ"], [
        ["Khẳng định", "I / he / she / it + <b>was</b> + V-ing<br>you / we / they + <b>were</b> + V-ing", "I [[was waiting]] outside a shop. · They [[were crossing]] the road."],
        ["Phủ định", "S + <b>wasn’t / weren’t</b> + V-ing", "He [[wasn’t looking]] at the road. · We [[weren’t talking]]."],
        ["Câu hỏi", "<b>Was / Were</b> + S + V-ing?", "[[Were]] you watching? — Yes, I [[was]]. / No, I [[wasn’t]]."],
        ["Wh-", "Wh- + was / were + S + V-ing?", "What [[were]] you doing at five o’clock yesterday?"],
    ], "Dùng quá khứ tiếp diễn cho hành động <b>đang diễn ra</b> tại một thời điểm trong quá khứ: <i>At 4 p.m. yesterday, I was studying.</i>"),
    ("when / while: hành động đang diễn ra + hành động xen vào", ["Từ nối", "Cấu trúc", "Ví dụ"], [
        ["when", "QK tiếp diễn + <b>when</b> + QK đơn", "I was waiting [[when]] I [[heard]] a crash."],
        ["while", "<b>While</b> + QK tiếp diễn, QK đơn", "[[While]] I was running, I [[tripped]] and fell."],
        ["while (2 việc cùng lúc)", "<b>While</b> + QK tiếp diễn, QK tiếp diễn", "While she [[was talking]], another person [[was calling]] an ambulance."],
    ], "Hành động dài (bối cảnh) → <b>was/were + V-ing</b>. Hành động ngắn, xen vào → <b>quá khứ đơn</b>."),
    ("Kể chuyện: chuỗi hành động · suddenly", ["Chức năng", "Thì", "Ví dụ"], [
        ["Bối cảnh", "QK tiếp diễn", "It [[was raining]]. A cyclist [[was riding]] slowly."],
        ["Sự việc chính (lần lượt)", "QK đơn", "He [[slipped]], [[fell down]] and [[hurt]] his arm."],
        ["Bất ngờ", "<b>suddenly</b> + QK đơn", "[[Suddenly]], I [[heard]] a woman shouting."],
    ], "Các hành động xảy ra lần lượt → dùng <b>quá khứ đơn</b> cho tất cả: <i>He got up, said thank you and went home.</i>"),
]
ERRORS = [
    ("I were waiting outside the shop.", "I was waiting outside the shop."),
    ("The boys was crossing the road.", "The boys were crossing the road."),
    ("She was talk to the witness.", "She was talking to the witness."),
    ("While we were sitting there, the bus arrive.", "While we were sitting there, the bus arrived."),
    ("I was waiting while I saw the accident.", "I was waiting when I saw the accident."),
    ("He was fall down suddenly.", "He fell down suddenly."),
]

GP1 = gp1(N, ["I → was + V-ing", "the children → were", "while + was + V-ing", "hành động xen vào → QK đơn",
              "you → were", "phủ định: wasn’t + V-ing", "hành động xen vào → QK đơn", "he → was riding"])

GP1B = [
    ("I was ", " outside a shop. (wait)", "waiting", "waiting", "L25-G1"),
    ("A cyclist ", " riding along the road.", "was", "was", "L25-G2"),
    ("Several people ", " watching. (was / were)", "were", "were", "L25-G3"),
    ("While she ", " talking, someone called an ambulance.", "was", "was", "L25-G4"),
    ("He ", " down suddenly. (fall, past)", "fell", "fell", "L25-G5"),
    ("I was waiting ", " I saw the accident. (when / while)", "when", "when", "L25-G6"),
    ("What ", " you doing at eight o'clock last night?", "were", "were", ""),
    ("We ", " watching TV when the lights went out. (not / was / were)", "weren't|were not", "weren't", ""),
]

GP2 = [
    ("I / wait / outside / when / I / see / an accident", "I was waiting outside when I saw an accident.", "I was waiting outside when I saw an accident"),
    ("she / talk / to him", "She was talking to him.", "She was talking to him"),
    ("while / we / walk / home, / it / start / to rain", "While we were walking home, it started to rain.", "While we were walking home, it started to rain"),
    ("you / watch / the road? → <b>(?)</b>", "Were you watching the road?", "Were you watching the road"),
    ("the boy / not / cross / the road → <b>(−)</b>", "The boy wasn't crossing the road.", "The boy wasn't crossing the road|The boy was not crossing the road"),
    ("what / you / do / at five yesterday? → <b>(?)</b>", "What were you doing at five yesterday?", "What were you doing at five yesterday"),
]

GP3 = [
    ("I were waiting outside the shop.", "I was waiting outside the shop.", "I was waiting outside the shop", "I → was"),
    ("The boys was crossing the road.", "The boys were crossing the road.", "The boys were crossing the road", "số nhiều → were"),
    ("She was talk to the witness.", "She was talking to the witness.", "She was talking to the witness", "was + V-ing"),
    ("While we were sitting there, the bus arrive.", "While we were sitting there, the bus arrived.", "While we were sitting there, the bus arrived", "hành động xen vào → QK đơn"),
    ("I was waiting while I saw the accident.", "I was waiting when I saw the accident.", "I was waiting when I saw the accident", "hành động ngắn xen vào → when"),
    ("He was fall down suddenly.", "He fell down suddenly.", "He fell down suddenly", "suddenly + QK đơn"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA25", title="I was minding my own business", src="../audio/L25_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 42: I Was Minding My Own Business",
    form_title="NEWS REPORT: A CRIME IN WASHINGTON, D.C.", example=("The reporter’s first name:", "Guy"),
    sections=[
        ("The beginning", [
            ("Anna saw the crime during her ", " break.", "lunch"),
            ("The reporter asks what happened to her ", ".", "arm"),
            ("A woman was yelling, “", "! Help!”", "Help"),
        ]),
        ("The robbers", [
            ("", " robbers were grabbing the woman’s bag.", "two|2"),
            ("The woman was hitting them with her ", ".", "umbrella"),
            ("Later, Anna was resting on a ", ".", "bench"),
            ("The robbers got on a ", ".", "bus"),
        ]),
        ("The end", [
            ("They had to get off because they didn’t ", ".", "pay"),
            ("The ", " came and took the robbers away.", "police"),
            ("Anna hurt her arm when she was trying to get a bag of ", ".", "chips"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["lunch break", "your arm", "Help! Help!", "Two robbers", "her umbrella", "bench", "got on a bus",
                                "didn’t pay", "The police", "bag of chips"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB25", title="Watch out!", src="../audio/L25_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 25: Watch Out!",
    qs=[
        ("Why is Anna visiting the memorials?", ["to meet her boss", "to learn about U.S. presidents", "to buy a new phone"], 1),
        ("Why does Dan say sorry?", ["He did not see Anna.", "He forgot her name.", "He arrived late."], 0),
        ("Where are the things that Dan is looking for?", ["in a guidebook", "on a paper map", "in his phone"], 2),
        ("Why does Anna decide to play the game?", ["It gives her a free lunch.", "She can learn fun facts about presidents.", "It helps her catch a bus."], 1),
        ("Which symbol is Dan looking for now?", ["the bald eagle", "Uncle Sam", "the Statue of Liberty"], 0),
        ("How many points does Anna win for the American flag?", ["20", "40", "60"], 2),
        ("What did Thomas Jefferson write about 19,000 of in his lifetime?", ["songs", "letters", "books"], 1),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["I want to learn more about them", "I didn't see you", "They're in your phone", "a Fun Fact about a U.S. President",
                                "I am looking for the bald eagle", "I won 60 points", "19,000 letters"], stop="Quiz", drop=("*See",))

# ---------------- reading ----------------
P1_TITLE = "Outside the shop"
P1 = [
    p1_syllabus(N),
    "That evening, I wrote down what I saw in a notebook. While I was writing, I remembered a small detail: the cyclist was wearing a bright yellow jacket, so the boy saw him in time. The next morning, I reported the accident to the shop manager. She said she would ask the town to put a warning sign on the corner. I hope it will help other people stay safe.",
]
P1_TFNG = [
    ("The writer was inside the shop when the accident happened.", "FALSE"),
    ("The road was wet.", "TRUE"),
    ("The boy was badly injured.", "FALSE", "L25-R4 · The boy was not injured, but he looked frightened."),
    ("The boy’s parents arrived before the ambulance.", "NOT GIVEN"),
    ("The cyclist thanked the people who helped.", "TRUE"),
    ("The cyclist was riding to work.", "NOT GIVEN"),
]
P1_SC = [
    ("A cyclist was riding ", " along the road.", "slowly", "slowly"),
    ("The bicycle slipped because the road surface was ", ".", "wet", "wet", "L25-R2"),
    ("One woman was talking to the cyclist while another person called an ", ".", "ambulance", "ambulance"),
    ("A shop ", " brought two chairs outside.", "assistant", "assistant", "L25-R3"),
    ("The cyclist was wearing a bright yellow ", ".", "jacket", "jacket"),
    ("The next morning, the writer reported the accident to the shop ", ".", "manager", "manager"),
]

P2_TITLE = "The sound behind the curtain"
P2 = [
    ("A", "On Friday evening, our class was preparing for the school concert. Parents were arriving and finding their seats, and the hall was getting noisy. I was checking tickets at the door. Suddenly, a loud crash came from behind the stage curtain. I could hear people talking, but I couldn't see what was happening. A visitor asked me, 'Did someone fall?' I told her I didn't know."),
    ("B", "Two minutes later, our music teacher came out from behind the curtain. She explained that a box of metal cups had fallen from a low table. The cups were part of a music activity for the younger students. Nobody was injured. When she went behind the curtain, some cups were still rolling across the floor."),
    ("C", "After the concert, three students wrote short accounts for the school magazine. Son was standing beside the table, and he saw the box move while a student was pulling a cloth across it. Lily was sitting in the second row. She heard the crash and then saw a cup roll out under the curtain and stop beside her chair."),
    ("D", "My account was different because I was at the door the whole time. I didn't see the box or the cups. I wrote about the noise, the worried faces in the last rows and the question the visitor asked me. I also wrote that I was not sure what happened until the teacher came out."),
    ("E", "The editor used all three accounts. She put a small plan of the hall next to our stories and marked where each of us was standing or sitting. Suddenly, it was clear why we noticed different things. Now, when the magazine writes about an event, it always asks people where they were."),
]
P2_MATCH = [
    ("the reason for the noise", "B"),
    ("an account from someone who saw nothing", "D"),
    ("a drawing that explained the different stories", "E"),
    ("what the writer was doing when the noise happened", "A"),
    ("a student who saw the cause of the accident", "C"),
]
P2_WORDS = [("A", "curtain"), ("B", "cloth"), ("C", "chair"), ("D", "plan"), ("E", "tickets"), ("F", "ambulance"), ("G", "teacher"), ("H", "window")]
P2_SUMMARY_TITLE = "Three different accounts"
P2_SUMMARY = ("The writer was checking {18} at the door when there was a crash behind the {19}. Son saw a box move while a student was pulling a {20} across the table. "
              "Lily saw a cup stop beside her {21}. Later, the editor added a {22} of the hall to show where each student was.")
P2_SUMMARY_KEY = {18: "E", 19: "A", 20: "B", 21: "C", 22: "D"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "was developing when the Portland left Boston."),
    ("B", "was built by workers in Bath, Maine."),
    ("C", "did not show enough detail to prove the ship’s name."),
    ("D", "sits upright on the muddy bottom."),
    ("E", "can help students separate two different questions."),
    ("F", "was found on a beach near Boston."),
    ("G", "was carrying more than a thousand passengers."),
]
P3_STEMS = [
    ("A storm", "A"),
    ("In 1889, the Portland", "B"),
    ("In 1989, the pictures of the possible site", "C"),
    ("Today, the wreck", "D"),
    ("Putting dates and pictures together", "E"),
]
P3_MCQ = [
    ("Where was the Portland going when it left Boston?", ["to Bath", "to the city of Portland in Maine", "to Washington", "to New York"], 1),
    ("What is a gale, according to the passage?", ["a small boat", "a very strong wind", "a deep part of the sea", "a kind of camera"], 1),
    ("What did the team at Stellwagen Bank use to study the wreck?", ["divers with lights only", "underwater cameras", "old letters from passengers", "a map from 1898"], 1),
    ("What is the main idea of paragraph E?", [
        "Students should not study shipwrecks.",
        "Separating what happened that night from what people found later helps us understand the story.",
        "The Portland was a very large ship.",
        "Maps are more useful than photographs."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · What were they doing at 8 p.m.? (80–100 words)', h='Task 1 · At eight o’clock last night',
    task=task_text('The bar chart below shows what the 30 students in Class 9A were doing at 8 p.m. last night.'),
    chart=dict(kind='bar', title='What the 30 students in Class 9A were doing at 8 p.m. last night', unit='Number of students', what='students',
               cat_head='Activity', cats=['Doing homework', 'Watching TV', 'Playing games', 'Chatting online', 'Having dinner'],
               series=[('Students', [11, 8, 5, 4, 2])], max=12, step=2),
    outline=[
        ('Introduction', 'One sentence: what does the chart show? Use the past continuous (<b>were doing</b>).', 'What does the chart show? When?',
         ['The bar chart shows what … were doing at …']),
        ('Overview', 'Start with <b>Overall, …</b> Say the most and the least common activity. No numbers here.', 'What is the main point?',
         ['Overall, doing homework was the most common activity', '… was the least common']),
        ('Details 1<br>Top activities', 'Give the numbers for the top three activities. Use <b>was / were + V-ing</b>.', 'What were most students doing?',
         ['Eleven students were doing their homework', 'eight students were watching TV', 'Five students were playing games.']),
        ('Details 2<br>Other activities', 'Give the other numbers and finish with one comment.', 'What were the other students doing?',
         ['Four students were chatting online', 'only two students were still having dinner', 'most of the students were using a screen']),
    ],
    model=[
        'The bar chart shows what the 30 students in Class 9A were doing at eight o’clock last night.',
        'Overall, doing homework was the most common activity, and having dinner was the least common.',
        'Eleven students were doing their homework at that time, and eight students were watching TV. Five students were playing games.',
        'Four students were chatting online, and only two students were still having dinner at eight o’clock. So, most of the students were using a screen at that time.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Ask several people? (150–180 words)', h='Task 2 · One witness or several?',
    task='Some people think that a school magazine should ask several people about an event before it publishes a story.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do I agree or disagree?',
         ['Some people think that …', 'I completely agree', 'especially when something unexpected happens']),
        ('Body 1', 'Reason 1 + an example (<b>was / were + V-ing</b>).', 'What did different people notice?',
         ['Firstly, …', 'people notice different things', 'while I was waiting …', 'However, my friend was standing …']),
        ('Body 2', 'Reason 2 + its result.', 'Why is the story better with several accounts?',
         ['Secondly, …', 'more accurate', 'put different accounts together', 'the full picture']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'Does it take too long?',
         ['Of course, …', 'it takes longer', 'However, …', 'the same three questions']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What should the magazine always do?',
         ['In conclusion, …', 'check important details', 'with more than one person']),
    ],
    model=[
        'Some people think that a school magazine should ask several people about an event before it publishes a story. I completely agree, especially when something unexpected happens.',
        'Firstly, people notice different things. At our school concert, I heard a loud noise while I was waiting at the door, and I thought someone had fallen. However, my friend was standing behind the curtain, and she saw a box fall from a table.',
        'Secondly, several accounts make a story more accurate. When a writer puts different accounts together, readers get the full picture and do not believe something wrong.',
        'Of course, it takes longer to talk to several people. However, the writer can save time by asking each person the same three questions: Where were you? What were you doing? What did you see?',
        'In conclusion, I believe a school magazine should always check important details with more than one person before it publishes a story.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('Where were you at four o’clock yesterday?', '· 4 giờ chiều qua bạn ở đâu', 'At four o’clock yesterday, I was at …',
     ["At four o'clock yesterday,", 'I was at home.', 'I was in my room', 'with my sister.'], "At four o'clock yesterday, I was at home. I was in my room with my sister, because it was raining heavily outside."),
    ('What were you doing then?', '· lúc đó bạn đang làm gì', 'I was … -ing … while my … was …',
     ['I was doing', 'my homework', 'while my sister', 'was listening to music.'], 'I was doing my homework while my sister was listening to music. She was singing too, so it was hard for me to concentrate!'),
    ('What sounds could you hear?', '· bạn nghe thấy âm thanh gì', 'I could hear … . Some people were …',
     ['I could hear', 'motorbikes in the street,', 'and some children', 'were playing outside.'], 'I could hear motorbikes in the street, and some children were playing outside. A dog was also barking in the house next door.'),
    ('When did you last lose something?', '· lần gần nhất bạn làm mất đồ', 'I lost my … last … while I was …',
     ['I lost my keys', 'last month', 'while I was', 'walking home from school.'], "I lost my keys last month while I was walking home from school. I was talking on the phone, so I didn't notice."),
    ('Who helped you find it?', '· ai giúp bạn tìm lại', 'My … helped me. We found it …',
     ['My neighbour helped me.', 'She was watering', 'her plants', 'when she saw them.'], 'My neighbour helped me. She was watering her plants when she saw them on the ground, and she brought them to my house.'),
]
CUE = dict(
    h='Part 2 · Describe an unexpected event',
    card='Describe a time when something unexpected happened at a school event.',
    points=['what the event was and where you were', 'what you and other people were doing', 'what happened suddenly'],
    explain='and explain how it ended and how you felt.',
    lines=[
        ('The event and where you were', '· sự kiện gì, bạn ở đâu', 'I’d like to talk about … . I was …',
         ["I'd like to talk about", 'our school concert.', 'I was standing', 'at the door.'], "I'd like to talk about our school concert last Friday. It was about to start, and I was standing at the door and checking tickets."),
        ('What people were doing', '· mọi người đang làm gì', 'While … were …ing, I …',
         ['While two students', 'were moving a table,', 'I suddenly heard', 'a loud crash.'], 'While two students were moving a table behind the curtain, I suddenly heard a loud crash.'),
        ('What happened suddenly', '· chuyện bất ngờ', '… saw … . Some cups were …',
         ['My friend Lily saw', 'a cup roll out.', 'Some cups were', 'rolling across the floor.'], 'My friend Lily saw a cup roll out under the curtain. Some cups were still rolling across the floor.'),
        ('How it ended and how you felt', '· kết thúc, cảm xúc', 'In the end, … . I felt …',
         ['Our teacher came out', 'and said nobody was hurt.', 'In the end,', 'the concert started.'], 'Our teacher came out and said nobody was hurt. In the end, the concert started five minutes late, and I felt relieved.'),
    ],
    model='I’d like to talk about our school concert last Friday, when something unexpected happened. The concert was about to start. The hall was full, and parents were finding their seats. I was standing at the door and checking tickets. While two students were moving a table behind the stage curtain, I suddenly heard a loud crash. Everybody stopped talking. A woman near me asked, “Did someone fall?” but I didn’t know, because I couldn’t see anything. Then my friend Lily, who was sitting in the second row, saw a metal cup roll out under the curtain. Some other cups were still rolling across the floor. A minute later, our music teacher came out. She smiled and said a box of cups had fallen off the table and nobody was injured. While the students were collecting the cups, the audience was laughing and clapping. In the end, the concert started only five minutes late, and it was a great evening. I felt a little worried at first, but then I felt relieved.',
)
SP3 = [
    ('Why can two witnesses remember different details?', '· vì sao hai nhân chứng nhớ khác nhau', 'I think it’s because they were … . For example, …',
     ["I think it's because", 'they were standing', 'in different places', 'and doing different things.'], "I think it's because they were standing in different places and doing different things. For example, one person was looking at the road, but the other was looking at a phone. Also, people often remember the parts that surprised them most."),
    ('What should people do when they see an accident in the street?', '· nên làm gì khi thấy tai nạn trên đường', 'First, they should … . Then they can …',
     ['First, they should', 'check that', 'everyone is safe.', 'Then they can'], 'First, they should check that everyone is safe and call for help if someone is hurt. Then they can tell the police where they were and what they saw. For example, last year my uncle saw a small accident, and his account helped the police a lot.'),
    ('Why is it helpful to say which details you are unsure about?', '· vì sao nên nói rõ chi tiết mình không chắc', 'It’s helpful because … . If you …',
     ["It's helpful because", 'other people', "won't believe", 'something wrong.'], "It's helpful because other people won't believe something wrong. If you are not sure, the police or the editor can check with another witness. For example, you can say, ‘I think the car was red, but I'm not sure,’ and this is more honest."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("A <B> took my wallet from my bag on the crowded bus.", ["thief", "witness", "cyclist", "police"]),
    ("Somebody tried to <B> my bike, but the lock was too strong.", ["steal", "repair", "report", "slip"]),
    ("Call the <B>! A man is breaking into the shop.", ["police", "prison", "thief", "witness"]),
    ("The thief went to <B> for two years.", ["prison", "police", "emergency", "accident"]),
    ("The judge said the man was <B>: he really stole the money.", ["guilty", "injured", "peaceful", "immediately"]),
    ("Be careful with that glass! Don't drop it, or it will <B>.", ["break", "repair", "steal", "happen"]),
    ("My bike is broken. Can you <B> it for me?", ["repair", "break", "steal", "slip"]),
    ("I heard a loud <B> outside, like a car crash, so I looked out of the window.", ["noise", "prison", "witness", "report"]),
    ("There was an <B> on the motorway: two cars hit each other.", ["accident", "ambulance", "emergency", "witness"]),
    ("Don't <B> your keys again! That's the third time this month.", ["lose", "steal", "break", "repair"]),
    ("A <B> saw the whole accident and told the police what happened.", ["witness", "thief", "cyclist", "prison"], None, "V1"),
    ("I want to <B> a stolen phone. Where can I speak to a police officer?", ["report", "repair", "steal", "slip"], None, "V2"),
    ("In an <B>, call 115 for an ambulance.", ["emergency", "accident", "ambulance", "witness"], None, "V3"),
    ("Two people were <B> in the crash. One had a broken arm.", ["injured", "guilty", "crowded", "stolen"], None, "V4"),
    ("The man couldn't stand up after the crash, so we called an <B> and it took him to hospital.", ["ambulance", "emergency", "accident", "witness"], None, "V5"),
    ("Always look left and right before you <B>.", ["cross the road", "fall down", "slip", "happen"]),
    ("The floor was wet, and I <B> on it.", ["slipped", "stole", "repaired", "reported"], "slip = trượt chân (slipped)"),
    ("The old man <B> in the street, so I helped him get up.", ["fell down", "slipped on", "crossed", "happened"], "fall down = ngã (fell down)"),
    ("What <B>? Why is there a police car outside?", ["happened", "reported", "repaired", "injured"], "happen = xảy ra (happened)"),
    ("The ambulance came <B>, only three minutes after our call.", ["immediately", "guilty", "injured", "peaceful"]),
]

TEST_G = [
    ("I was <B> outside a shop when I saw the accident.", ["waiting", "wait", "waited", "waits"], "was + V-ing (quá khứ tiếp diễn)", "G1"),
    ("A cyclist <B> riding along the road.", ["was", "were", "did", "is"], "a cyclist (số ít) → was + V-ing", "G2"),
    ("Several people <B> watching.", ["were", "was", "did", "are"], "several people → were + V-ing", "G3"),
    ("While she <B> talking to the police, someone called an ambulance.", ["was", "were", "did", "is"], "while + quá khứ tiếp diễn (she was)", "G4"),
    ("He <B> down suddenly and hurt his knee.", ["fell", "falled", "fall", "was fall"], "fall → fell", "G5"),
    ("I was waiting for the bus <B> I saw the accident.", ["when", "while", "during", "for"], "hành động ngắn xen vào → when + quá khứ đơn", "G6"),
    ("I <B> TV when the lights suddenly went out.", ["was watching", "watch", "am watching", "were watching"], "hành động đang diễn ra → was + V-ing"),
    ("When the phone rang, I <B> a shower, so I didn't answer it.", ["was having", "have", "am having", "were having"], "đang làm (was having) thì việc khác xen vào"),
    ("<B> I was walking home, it started to rain.", ["While", "During", "For", "Since"], "while + quá khứ tiếp diễn"),
    ("What <B> you doing at 8 p.m. last night? — I was reading.", ["were", "was", "did", "are"], "you → were + V-ing"),
    ("While I was sleeping on the train, a thief <B> my bag and ran away.", ["stole", "was stealing", "steals", "stealed"], "hành động ngắn → quá khứ đơn (steal → stole)"),
    ("They <B> football when it started to snow.", ["were playing", "was playing", "play", "are playing"], "they → were + V-ing"),
    ("She broke her arm while she <B>.", ["was skiing", "is skiing", "skis", "were skiing"], "while + was + V-ing"),
    ("Were you driving when the accident happened? — No, I <B>.", ["wasn't", "weren't", "didn't", "not"], "Were you …? → No, I wasn't."),
    ("When I arrived, the police <B> to the witnesses.", ["were talking", "was talking", "are talking", "talk"], "police (số nhiều) → were + V-ing"),
    ("The man slipped <B> he was crossing the road.", ["while", "during", "for", "until"], "while + mệnh đề"),
    ("It <B> heavily when the bus crashed.", ["was raining", "is raining", "rains", "were raining"], "bối cảnh đang diễn ra → was raining"),
    ("<B> did the accident happen? — At about nine o'clock.", ["When", "While", "Who", "Which"], "When = khi nào"),
    ("I <B> my phone on the bus yesterday.", ["lost", "losed", "was lose", "lose"], "lose → lost"),
    ("What were you doing when the fire alarm <B>?", ["rang", "ring", "rings", "ringed"], "hành động ngắn xen vào → quá khứ đơn (ring → rang)"),
]
