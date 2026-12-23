# -*- coding: utf-8 -*-
"""Lesson 27 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 27.
Listening: VOA LLE Lesson 48 + Lesson 40 transcripts (voa/27_p1.txt, 27_p2.txt). Passage 3 kept from the draft (Library of Congress, National Film Registry)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 27
LESSON = dict(
    num="27", file="Lesson27_Have_You_Ever_Tried_It.html",
    title="Have You Ever Tried It?", h1="Have you ever tried it?", h1sub="Have you ever made a film with friends?",
    src="Lesson 27 · A1 → A2 · V18, V24 · G15, G17", icons="🎬🎭🍿🎥🌍🏛️",
    nav_vocab="🎬", prev="26", vocab_tag="Films · experiences · 20 words + extras",
    vocab_title="Have you ever tried it? · 20 lesson words + extras",
    grammar_tag="Present perfect · have / has + V3 · ever / never · vs past simple",
    g1_label="Present perfect", g1_title="1 · Present perfect: I have seen · Have you ever …? · never",
    sp1_label="Part 1 · Have you ever …?", sp1_h3="Part 1 · Survey: Have you ever …?", main="#745298",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "khẳng định → used to", "Did … use to", "didn’t use to + V nguyên mẫu", "nói chung → Ø", "cụ thể → the",
    "neighbour = hàng xóm", "crowded = đông đúc", "harvest = vụ thu hoạch", "keep in touch = giữ liên lạc", "custom = phong tục"])

VOCAB = [
    ("1 · Kinds of films · thể loại phim", [
        ("cinema", "/ˈsɪnəmə/", "rạp chiếu phim", "a building where people watch films on a big screen", "We went to the cinema after school.", "🍿"),
        ("comedy", "/ˈkɒmədi/", "phim hài", "a film or play that makes people laugh", "We watched a comedy last night.", "😂"),
        ("cartoon", "/kɑːˈtuːn/", "phim hoạt hình", "a film made with drawings, not real people", "My little brother loves cartoons.", "🐭"),
        ("western", "/ˈwestən/", "phim cao bồi miền Tây", "a film about cowboys in the west of the U.S. long ago", "I have never seen a western.", "🤠"),
        ("documentary", "/ˌdɒkjuˈmentri/", "phim tài liệu", "a film about real people, places or events", "I have watched a documentary in English.", "🎞️"),
        ("subtitles", "/ˈsʌbtaɪtlz/", "phụ đề", "words at the bottom of the screen that show what people say", "I watched it without subtitles.", "💬"),
    ]),
    ("2 · People · con người", [
        ("film star", "/ˈfɪlm stɑː/", "ngôi sao điện ảnh", "a famous actor in films", "Have you ever met a film star?", "⭐"),
        ("director", "/dəˈrektə/", "đạo diễn", "the person who tells the actors what to do in a film or play", "The director asked Anna to speak more loudly.", "🎬"),
        ("actor", "/ˈæktə/", "diễn viên", "a person who plays a part in a film or play", "Anna wants to be an actor on the stage.", "🎭"),
        ("audience", "/ˈɔːdiəns/", "khán giả", "the people who watch a film, play or show", "The audience laughed and clapped.", "👏"),
        ("character", "/ˈkærəktə/", "nhân vật", "a person in a story, film or play", "My favourite character is the old teacher.", "🧙"),
    ]),
    ("3 · On stage · trên sân khấu", [
        ("scene", "/siːn/", "cảnh (phim, kịch)", "one part of a film or play that happens in one place", "Let’s try the last scene.", "🎥"),
        ("play", "/pleɪ/", "vở kịch", "a story that actors perform on a stage", "Hoa has acted in a school play.", "🎟️"),
        ("costume", "/ˈkɒstjuːm/", "trang phục biểu diễn", "special clothes that an actor wears", "The costume is in the back. Go and try it on.", "👗"),
    ]),
    ("4 · Travel experiences · trải nghiệm du lịch", [
        ("travel abroad", "/ˌtrævl əˈbrɔːd/", "đi nước ngoài", "go to another country", "Have you ever travelled abroad?", "🌍"),
        ("visit a museum", "/ˌvɪzɪt ə mjuˈziːəm/", "tham quan bảo tàng", "go to a museum to see the things in it", "Nam has visited several museums.", "🏛️"),
        ("holiday", "/ˈhɒlədeɪ/", "kỳ nghỉ", "a time when you do not work or study", "Where did you go on holiday last year?", "🏖️"),
        ("trip", "/trɪp/", "chuyến đi", "a short journey to a place and back", "Our class went on a trip to a film museum.", "🚌"),
    ]),
    ("5 · Experiences · trải nghiệm", [
        ("experience", "/ɪkˈspɪəriəns/", "trải nghiệm", "something that happens to you or something you do", "Acting on stage was a memorable experience.", "✨"),
        ("achievement", "/əˈtʃiːvmənt/", "thành tựu", "something good that you do after working hard", "Finishing our first film was a big achievement.", "🏆"),
        ("adventure", "/ədˈventʃə/", "cuộc phiêu lưu", "an exciting and unusual experience", "A first attempt can be an important adventure.", "🧭"),
        ("memorable", "/ˈmemərəbl/", "đáng nhớ", "special or good, so you remember it for a long time", "The last scene was really memorable.", "💖"),
        ("recommend", "/ˌrekəˈmend/", "giới thiệu, gợi ý", "tell someone that something is good and they should try it", "Can you recommend a good comedy?", "👍"),
    ]),
]

MATCH = {
    "left": ["experience", "achievement", "adventure", "audience", "scene", "character", "subtitles", "documentary", "recommend", "memorable"],
    "right": [
        ("a", "a film about real people, places or events"),
        ("b", "the people who watch a film, play or show"),
        ("c", "special or good, so you remember it for a long time"),
        ("d", "something that happens to you or something you do"),
        ("e", "a person in a story, film or play"),
        ("f", "an exciting and unusual experience"),
        ("g", "tell someone that something is good and they should try it"),
        ("h", "one part of a film or play that happens in one place"),
        ("i", "something good that you do after working hard"),
        ("j", "words at the bottom of the screen that show what people say"),
    ],
    "key": {"1": "d", "2": "i", "3": "f", "4": "b", "5": "h", "6": "e", "7": "j", "8": "a", "9": "g", "10": "c"},
}

SPELL = [
    ("trải nghiệm", "experience", "L27-V1"), ("thành tựu", "achievement", "L27-V2"), ("cuộc phiêu lưu", "adventure", "L27-V3"),
    ("khán giả", "audience", "L27-V4"), ("cảnh phim", "scene", "L27-V5"),
    ("đạo diễn", "director", ""), ("phim hài", "comedy", ""), ("phụ đề", "subtitles", ""), ("nhân vật", "character", ""), ("diễn viên", "actor", ""),
]

BANK = {
    "words": ["cinema", "film star", "director", "comedy", "cartoon", "western", "travel abroad", "visit a museum", "holiday", "trip"],
    "items": [
        ("The new film is on at the ", " near my house.", "cinema"),
        ("Everybody wanted a photo with the ", " at the festival.", "film star"),
        ("The ", " told the actors to speak more loudly.", "director"),
        ("That ", " was so funny. We laughed all the way through.", "comedy"),
        ("My little sister watches a ", " with talking animals every morning.", "cartoon"),
        ("In the ", ", two cowboys rode across the desert.", "western"),
        ("I have never been to another country, but I want to ", " one day.", "travel abroad"),
        ("If you like history, you should ", " when you go to Hue.", "visit a museum"),
        ("We have a two-week summer ", " in July.", "holiday"),
        ("Our class went on a day ", " to a film studio.", "trip"),
    ],
}

GRAMMAR = [
    ("Hiện tại hoàn thành: have / has + V3", ["Dạng", "Cấu trúc", "Ví dụ"], [
        ["Khẳng định", "I / you / we / they + <b>have</b> + V3<br>he / she / it + <b>has</b> + V3", "I [[have watched]] a documentary. · Hoa [[has acted]] in a play."],
        ["Phủ định", "S + <b>haven’t / hasn’t</b> + V3 · S + have / has + <b>never</b> + V3", "I [[have never met]] a director. · He [[hasn’t seen]] it."],
        ["Câu hỏi", "<b>Have / Has</b> + S + (<b>ever</b>) + V3?", "[[Have]] you [[ever]] [[made]] a film? — Yes, I [[have]]. / No, I [[haven’t]]."],
    ], "Dùng hiện tại hoàn thành cho <b>trải nghiệm</b> tính đến bây giờ, <b>không nói thời điểm</b>. V3 = quá khứ phân từ: see → seen, make → made, meet → met, be → been."),
    ("ever / never", ["Từ", "Vị trí", "Ví dụ"], [
        ["ever (đã từng … chưa?)", "trong câu hỏi, giữa S và V3", "Has she [[ever]] travelled alone?"],
        ["never (chưa bao giờ)", "giữa have / has và V3 — đã mang nghĩa phủ định", "I have [[never]] seen a western. (không <i>haven’t never</i>)"],
        ["been (đã từng đến)", "have / has + <b>been to</b> + nơi chốn", "Have you ever [[been to]] a film festival?"],
    ], "<b>never</b> đã là phủ định → không dùng thêm <i>not</i>."),
    ("Hiện tại hoàn thành hay quá khứ đơn?", ["Thì", "Dùng khi", "Ví dụ"], [
        ["Hiện tại hoàn thành", "trải nghiệm, <b>không</b> nói khi nào", "I [[have seen]] that comedy."],
        ["Quá khứ đơn", "có thời gian cụ thể (yesterday, last week, in 2023 …) hoặc hỏi When …?", "I [[saw]] it [[last Friday]]. · When [[did]] you see it?"],
        ["Hội thoại thường gặp", "hỏi bằng HTHT → kể chi tiết bằng QKĐ", "Have you ever won a prize? — Yes. I [[won]] one last year."],
    ], "Không dùng hiện tại hoàn thành với <i>yesterday, last …, ago</i>: <i>We watched it yesterday</i> (không <i>have watched … yesterday</i>)."),
]
ERRORS = [
    ("Has you ever acted in a play?", "Have you ever acted in a play?"),
    ("I have never saw a western.", "I have never seen a western."),
    ("Hoa have visited two museums.", "Hoa has visited two museums."),
    ("We have watched that film yesterday.", "We watched that film yesterday."),
    ("I haven’t never met a director.", "I have never met a director."),
    ("Have you ever went abroad?", "Have you ever been abroad?"),
]

GP1 = gp1(N, ["Have you ever + V3 (meet → met)", "Hoa = she → has", "never + V3 (see → seen)", "they → Have",
              "Has …? → No, he hasn’t.", "last Friday → QK đơn", "has + V3 (make → made)", "When …? → did"])

GP1B = [
    ("I ", " watched a documentary.", "have", "have", "L27-G1"),
    ("Hoa ", " acted in a play.", "has", "has", "L27-G2"),
    ("Have you ever ", " a director? (meet)", "met", "met", "L27-G3"),
    ("I have never ", " a film. (make)", "made", "made", "L27-G4"),
    ("They have ", " several museums. (visit)", "visited", "visited", "L27-G5"),
    ("", " she ever travelled alone?", "Has", "Has", "L27-G6"),
    ("A: Have you ever been abroad? B: No, I ", ".", "haven't|have not", "haven't", ""),
    ("I ", " that film last night. (see)", "saw", "saw", ""),
]

GP2 = [
    ("you / ever / meet / a film star? → <b>(?)</b>", "Have you ever met a film star?", "Have you ever met a film star"),
    ("I / never / see / a western", "I have never seen a western.", "I have never seen a western|I've never seen a western"),
    ("Hoa / act / in a school play", "Hoa has acted in a school play.", "Hoa has acted in a school play"),
    ("she / ever / travel / alone? → <b>(?)</b>", "Has she ever travelled alone?", "Has she ever travelled alone|Has she ever traveled alone"),
    ("we / watch / that comedy / last Friday", "We watched that comedy last Friday.", "We watched that comedy last Friday"),
    ("A: Has Nam visited the film museum? → Answer <b>No</b> (short answer).", "No, he hasn't.", "No, he hasn't|No, he has not"),
]

GP3 = [
    ("Has you ever acted in a play?", "Have you ever acted in a play?", "Have you ever acted in a play", "you → Have"),
    ("I have never saw a western.", "I have never seen a western.", "I have never seen a western|I've never seen a western", "have + V3 (seen)"),
    ("Hoa have visited two museums.", "Hoa has visited two museums.", "Hoa has visited two museums", "she → has"),
    ("We have watched that film yesterday.", "We watched that film yesterday.", "We watched that film yesterday", "yesterday → QK đơn"),
    ("I haven’t never met a director.", "I have never met a director.", "I have never met a director|I've never met a director", "never đã là phủ định"),
    ("Have you ever went abroad?", "Have you ever been abroad?", "Have you ever been abroad", "have + V3 (been)"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA27", title="Have you ever …?", src="../audio/L27_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 48: Have You Ever …?",
    form_title="A TOURIST’S MUSEUM LIST", example=("The tourist’s name:", "Jean"),
    sections=[
        ("Jean", [
            ("Jean has just flown in from ", ".", "Boston"),
            ("She wants to see an interesting ", ".", "museum"),
            ("She wants to see an ", " museum.", "unusual"),
        ]),
        ("Anna’s ideas", [
            ("Anna likes the garden with ", ".", "sculptures"),
            ("Jean writes each idea on her ", ".", "list"),
            ("The Museum of the American Indian is very ", ".", "peaceful"),
            ("Jean has always loved ", ", so she will visit the Botanic Gardens.", "plants"),
        ]),
        ("A surprise", [
            ("Anna has lived in D.C. for over a ", ".", "year"),
            ("Anna has never been to a ", ".", "zoo"),
            ("Anna grew up on a ", ".", "farm"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["flown in from Boston", "an interesting museum", "an unusual museum", "sculptures in a garden", "on my list",
                                "very peaceful", "always loved plants", "over a year", "haven’t been to the zoo", "grew up on a farm"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB27", title="The woods are alive", src="../audio/L27_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 40: The Woods Are Alive",
    qs=[
        ("What is Anna’s New Year resolution?", ["to become a music teacher", "to be an actor on the stage", "to write a film review"], 1),
        ("Where is Anna’s character in the first scene?", ["lost in the woods", "at a train station", "inside a cinema"], 0),
        ("What is wrong when Anna says her first line?", ["She speaks too fast.", "She speaks too softly.", "She speaks too angrily."], 1),
        ("How should Anna move in the scene on page 25?", ["slowly and quietly", "quickly and loudly", "slowly and noisily"], 0),
        ("What is the problem with Anna’s line in the last scene the first time?", ["She says it in another language.", "She says it too late.", "She says the director’s line."], 1),
        ("What does the director ask Anna to try on?", ["a pair of glasses", "a hat", "a costume"], 2),
        ("Which part does Anna get?", ["a tree", "a visitor", "a gardener"], 0),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["I want to be an actor on the stage", "lost in the woods", "speaking too softly", "moving slowly and quietly",
                                "really late", "The costume is in the back", "I'm a tree."])

# ---------------- reading ----------------
P1_TITLE = "Our English club’s first film"
P1 = [
    p1_syllabus(N),
    "Two weeks later, we have finished our film. It is only six minutes long, and in one scene you can hear a dog barking outside. We showed it to our parents last Saturday, and they laughed at the funny parts. Hoa says she has never felt so proud. Next term, we want to add English subtitles and show it to the whole school.",
]
P1_TFNG = [
    ("Each member writes three things they have done.", "TRUE"),
    ("The writer has met a film director.", "FALSE"),
    ("Every member has already made a complete film.", "FALSE", "L27-R4 · None of us has made a complete film."),
    ("Nam travelled to the museums with his family.", "NOT GIVEN"),
    ("The club recorded the scenes with a phone.", "TRUE"),
    ("The club’s film won a prize.", "NOT GIVEN"),
]
P1_SC = [
    ("The writer has watched a documentary in English without ", ".", "subtitles", "subtitles"),
    ("Hoa has acted in a school ", ".", "play", "play", "L27-R2"),
    ("Nam has travelled alone by ", ".", "train", "train"),
    ("The club decides to try a small ", " together.", "project|film project", "project", "L27-R3"),
    ("Their teacher recommends a simple idea about ", ".", "friendship", "friendship"),
    ("The finished film is only six ", " long.", "minutes", "minutes"),
]

P2_TITLE = "A film night without a screen"
P2 = [
    ("A", "Our library has shown films on Friday evenings for two years. Last week, the screen broke just before an audience of twenty people arrived. We had already put the chairs in rows and made the popcorn. The librarian suggested cancelling the evening, but our drama club had another idea: a story with sounds but no pictures."),
    ("B", "We divided a short story into three scenes. In the first, a visitor arrived in a village on a rainy evening. Two students tapped their fingers on a table to make the sound of rain. In the second scene, the visitor met an old friend at the station. I shook a box of coins to make a noise like a train."),
    ("C", "In the final scene, the friends came home and found a letter under the door. Our club leader, Minh, read the letter aloud in a quiet voice. Then we stopped. We didn't say what was in the letter, and some people in the audience groaned. One little boy shouted, 'What happened next?'"),
    ("D", "We asked the audience to close their eyes during the story. Afterwards, everyone drew the room where the friends found the letter. Some people drew a bright kitchen. Others drew a dark hall with an old clock. Nobody had mentioned the colour of the walls or the size of the room."),
    ("E", "I have watched dozens of films, but I have never seen so many different pictures of the same scene. The librarian has put the drawings on the wall near the door. A new screen has arrived, but several people have asked us for another story night. Next month, we plan to record another story and send it to a school in another town."),
]
P2_MATCH = [
    ("a problem with equipment", "A"),
    ("a scene without an ending", "C"),
    ("how the club made the sound of a train", "B"),
    ("where the audience's pictures are now", "E"),
    ("pictures that were all different", "D"),
]
P2_WORDS = [("A", "coins"), ("B", "rain"), ("C", "letter"), ("D", "screen"), ("E", "drawings"), ("F", "costume"), ("G", "kitchen"), ("H", "tickets")]
P2_SUMMARY_TITLE = "Sounds instead of pictures"
P2_SUMMARY = ("When the {18} broke, the drama club told a story with sounds. Students tapped on a table to make the sound of {19}, and the writer shook a box of {20}. "
              "At the end, the friends found a {21} under the door. Now the audience's {22} are on the library wall.")
P2_SUMMARY_KEY = {18: "D", 19: "B", 20: "A", 21: "C", 22: "E"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "invites people to suggest films for the National Film Registry."),
    ("B", "a special list."),
    ("C", "at least ten years old."),
    ("D", "receive first consideration."),
    ("E", "the last day of the old market."),
    ("F", "must have a famous star."),
    ("G", "chosen by schools in every town."),
]
P3_STEMS = [
    ("In the United States, the Library of Congress", "A"),
    ("A registry is", "B"),
    ("To be eligible, a film must be", "C"),
    ("American films", "D"),
    ("The documentary shows", "E"),
]
P3_MCQ = [
    ("What is a nomination, according to the passage?", ["the final choice of a film", "sending in the name of a film you think should be on the list", "a ticket for a film", "a review in a newspaper"], 1),
    ("Why is the drama club’s two-year-old film not eligible?", ["It is not popular.", "It is too new.", "It has no director.", "It is too long."], 1),
    ("Why can a film of an ordinary street be valuable?", ["It has a famous star.", "It shows how a place and people’s jobs used to be.", "It is always funny.", "It is very expensive."], 1),
    ("What is the main idea of the passage?", [
        "Only famous films should be kept.",
        "Choosing a film to keep means thinking about what a future audience can learn or feel from it.",
        "Comedies are better than documentaries.",
        "Students cannot make films."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Experiences in Class 10A (80–100 words)', h='Task 1 · What have they done?',
    task=task_text('The bar chart below shows how many of the 30 students in Class 10A have done five different things.'),
    chart=dict(kind='bar', title='Things the 30 students in Class 10A have done', unit='Number of students (one student can choose more than one answer)',
               what='students', cat_head='Experience', cats=['Visited a museum', 'Been on a plane', 'Travelled abroad', 'Seen snow', 'Ridden a horse'],
               series=[('Students', [22, 15, 8, 5, 3])], max=25, step=5),
    outline=[
        ('Introduction', 'One sentence: what does the chart show? Use the present perfect (<b>have done</b>).', 'What does the chart show? Who answered?',
         ['The bar chart shows how many of … have done …', 'in their lives']),
        ('Overview', 'Start with <b>Overall, …</b> Say the most and the least common experience. No numbers here.', 'What is the main point?',
         ['Overall, visiting a museum is the most common experience', '… is the least common']),
        ('Details 1<br>Common experiences', 'Give the numbers for the top three. Use <b>have + V3</b> and <b>never</b>.', 'How many students have visited a museum?',
         ['Twenty-two students have visited a museum', 'only eight students have never …', 'Half of the class has been on a plane.']),
        ('Details 2<br>Rare experiences', 'Give the other numbers. Use <b>ever</b> and <b>never</b>.', 'Which experiences are rare?',
         ['Only five students have seen snow', 'just three students have ever ridden a horse', '… have never ridden one']),
    ],
    model=[
        'The bar chart shows how many of the 30 students in Class 10A have done five different things in their lives.',
        'Overall, visiting a museum is the most common experience, and riding a horse is the least common.',
        'Twenty-two students have visited a museum, so only eight students have never been to one. Half of the class has been on a plane, and eight students have travelled abroad.',
        'Only five students have seen snow, and just three students have ever ridden a horse. This means that twenty-seven students have never ridden one.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Do English subtitles help? (150–180 words)', h='Task 2 · Films with English subtitles',
    task='Some people think that watching films with English subtitles helps people learn English.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do subtitles help me?',
         ['Some people think that …', 'I agree, as long as …', 'in a smart way']),
        ('Body 1', 'Reason 1 + an example from a film you have watched.', 'When did subtitles help me understand?',
         ['Firstly, …', 'connect sounds with words', 'Last month our club watched …', 'When we watched it again, …']),
        ('Body 2', 'Reason 2 + an example (<b>present perfect</b>).', 'What have I learnt from films?',
         ['Secondly, …', 'pick up new expressions', 'I have learnt …', 'I write them in my notebook']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'What is the problem with reading every line?',
         ['Of course, …', 'forget to listen', 'However, …', 'turn them off and listen again']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'How should learners use subtitles?',
         ['In conclusion, …', 'a useful tool', 'for a clear purpose']),
    ],
    model=[
        'Some people think that watching films with English subtitles helps people learn English. I agree, as long as learners use subtitles in a smart way.',
        'Firstly, subtitles help learners connect sounds with words. Last month our club watched a short comedy. In one scene, two characters were talking very quickly at a station. When we watched it again with subtitles, I could read the time and hear how the actor said it.',
        'Secondly, subtitles help learners pick up new expressions. I have learnt many useful phrases from films, such as ‘No way!’ and ‘I’m on my way.’ I write them in my notebook and use them with my friends.',
        'Of course, if learners read every line, they may forget to listen. However, they can watch a scene once with subtitles and then turn them off and listen again.',
        'In conclusion, I believe subtitles are a useful tool for learning English if people use them for a clear purpose.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('Have you ever acted in a play?', '· bạn đã từng diễn kịch chưa', 'Yes, I have. I … / No, I haven’t. But I …',
     ['Yes, I have.', 'I acted in a play', 'at primary school.', 'I was a tree!'], "Yes, I have. I acted in a play at primary school. I was a tree, so I didn't say anything!"),
    ('Have you ever seen a film in another language?', '· bạn đã xem phim tiếng nước ngoài chưa', 'Yes, I have. I watched … with …',
     ['Yes, I have.', 'I watched', 'a Korean film', 'with Vietnamese subtitles.'], 'Yes, I have. Last month I watched a Korean film with Vietnamese subtitles. It was a love story, and I really enjoyed it.'),
    ('Have you ever visited a film museum?', '· bạn đã từng đến bảo tàng điện ảnh chưa', 'No, I haven’t, but I’d like to …',
     ["No, I haven't,", "but I'd like to", 'visit one', 'when I travel abroad.'], "No, I haven't, but I'd like to visit one when I travel abroad. I have heard that there is a great one in Paris."),
    ('Have you ever recommended a documentary?', '· bạn đã từng giới thiệu phim tài liệu cho ai chưa', 'Yes, I have. I recommended … to …',
     ['Yes, I have.', 'I recommended', 'a documentary about the ocean', 'to my cousin.'], 'Yes, I have. I recommended a documentary about the ocean to my cousin, and she loved it. She has watched it twice now.'),
    ('Have you ever watched the same comedy twice?', '· bạn đã từng xem một bộ phim hài hai lần chưa', 'Yes, I have. I’ve seen … three times!',
     ['Yes, I have.', "I've seen", 'my favourite comedy', 'three times!'], "Yes, I have. I've seen my favourite comedy three times, and I still laugh at the same scenes. My whole family loves it too."),
]
CUE = dict(
    h='Part 2 · Describe an activity you would like to try',
    card='Describe an activity that you have never done but would like to try.',
    points=['what the activity is', 'how you know about it', 'what you would need to do it'],
    explain='and explain why you would like to try it.',
    lines=[
        ('What the activity is', '· hoạt động gì', 'I’d like to talk about … . I have never … , but I’d love to try it.',
         ["I'd like to talk about", 'making a short film.', 'I have never made one,', "but I'd love to try it."], "I'd like to talk about making a short film. I have never made one, but I'd love to try it."),
        ('How you know about it', '· biết đến qua đâu', 'I have seen … . My … has …',
         ['I have seen', 'a lot of short films online,', 'and my cousin', 'has made two.'], 'I have seen a lot of short films online, and my cousin has already made two for his school.'),
        ('What you would need', '· cần những gì', 'I would need … and …',
         ['I would need', 'a phone, a simple story', 'and two or three friends', 'to act in it.'], 'I would need a phone, a simple story and two or three friends to act in it.'),
        ('Why you want to try it', '· vì sao muốn thử', 'I’d like to try it because …',
         ["I'd like to try it", 'because it looks fun,', 'and I could practise', 'my English.'], "I'd like to try it because it looks fun and creative, and I could practise my English at the same time."),
    ],
    model="I'd like to talk about making a short film, because it is something I have never done, but I'd really love to try it. I have always enjoyed films, and I have seen a lot of short films online. My cousin has already made two short films for his school, and one of them won a prize. He has shown me how he made them, so now I know it isn't too difficult. To make a film, I would need a phone, a simple story and two or three friends to act in it. I have acted in school plays before, so I could help my friends with their acting. I'd like to make a short comedy about two visitors who get lost in our town. I'd like to try it because it looks fun and creative, and if we add English subtitles, I could practise my English at the same time.",
)
SP3 = [
    ('Why can the same film appeal to different age groups?', '· vì sao một bộ phim hấp dẫn nhiều lứa tuổi', 'I think it’s because … . For example, …',
     ["I think it's because", 'a good film', 'has something', 'for everyone.'], "I think it's because a good film has something for everyone. For example, children enjoy the funny characters, but adults understand the deeper story. Many animated films are a good example, because whole families watch them together at the cinema."),
    ('What can a first attempt at making a film teach students?', '· lần đầu làm phim dạy học sinh điều gì', 'It can teach them … . They can also learn …',
     ['It can teach them', 'to work together', 'and to plan', 'each scene.'], 'It can teach them to work together and to plan each scene. They can also learn that mistakes are part of learning. For example, our first film had bad sound, but next time we used a small microphone and it was much better.'),
    ('How do people decide whether to follow a film recommendation?', '· người ta quyết định có nghe theo lời gợi ý phim không thế nào', 'Most people … . If a friend …',
     ['Most people', 'trust their friends', 'more than', 'advertisements.'], 'Most people trust their friends more than advertisements. If a friend likes the same kind of films, they will probably follow the recommendation. Many people also read online reviews or watch the trailer before they decide to buy a ticket.'),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("Let's go to the <B> tonight. There's a new film on the big screen at eight.", ["cinema", "director", "western", "trip"]),
    ("Many young people dream of being a famous <B> and acting in big Hollywood films.", ["film star", "audience", "subtitles", "cinema"]),
    ("The <B> of a film tells the actors what to do and chooses how each scene looks.", ["director", "audience", "character", "cartoon"]),
    ("This <B> is so funny! Everyone in the cinema is laughing.", ["comedy", "documentary", "western", "scene"]),
    ("My little brother watches a <B> about a talking cat every morning.", ["cartoon", "western", "documentary", "director"]),
    ("My grandfather loves old <B>: films about cowboys, horses and gunfights in the American West.", ["westerns", "cartoons", "comedies", "documentaries"], "western = phim cao bồi miền Tây (westerns)"),
    ("I have never <B>, but I'd love to go to Japan one day.", ["travelled abroad", "visited a museum", "recommended", "made a trip"], "travel abroad = đi nước ngoài (travelled abroad)"),
    ("On our school trip, we <B> and saw very old drums and pots.", ["visited a museum", "travelled abroad", "recommended", "had an adventure"], "visit a museum = thăm bảo tàng"),
    ("We had a wonderful summer <B> in Phu Quoc. We stayed for ten days.", ["holiday", "director", "audience", "scene"]),
    ("Our class went on a day <B> to Ha Long Bay last month.", ["trip", "cinema", "western", "scene"]),
    ("Working in a hotel in Da Nang was a great <B>. I learned a lot about tourism.", ["experience", "audience", "subtitles", "scene"], None, "V1"),
    ("Winning first prize in the English contest was her biggest <B>.", ["achievement", "audience", "subtitles", "character"], None, "V2"),
    ("Climbing Fansipan was a real <B>: we walked for two days in the cold and the clouds.", ["adventure", "audience", "subtitles", "director"], None, "V3"),
    ("The <B> clapped for five minutes at the end of the play.", ["audience", "character", "scene", "director"], None, "V4"),
    ("The best <B> in the film is the one with the boat in the storm.", ["scene", "audience", "achievement", "subtitles"], None, "V5"),
    ("Harry Potter is my favourite <B> in the books.", ["character", "audience", "subtitles", "director"]),
    ("I watched a Korean film with English <B> at the bottom of the screen.", ["subtitles", "characters", "audiences", "scenes"]),
    ("We watched a <B> about elephants in Africa. It was real, not a story.", ["documentary", "comedy", "cartoon", "western"]),
    ("I really <B> this restaurant. The food is great and cheap. You should try it!", ["recommend", "direct", "achieve", "subtitle"]),
    ("My first trip abroad was very <B>. I still remember every day of it.", ["memorable", "guilty", "crowded", "untidy"]),
]

TEST_G = [
    ("I <B> watched a documentary about the sea. It was amazing.", ["have", "has", "am", "did"], "I + have + V3 (present perfect)", "G1"),
    ("Hoa <B> acted in a play. She was the main character.", ["has", "have", "is", "did"], "she + has + V3", "G2"),
    ("Have you ever <B> a director?", ["met", "meet", "meeted", "meeting"], "have + V3: meet → met", "G3"),
    ("I have never <B> a film, but I'd like to try.", ["made", "make", "maked", "making"], "have + V3: make → made", "G4"),
    ("They have <B> several museums in Hanoi.", ["visited", "visit", "visiting", "visits"], "have + V3: visited", "G5"),
    ("<B> she ever travelled alone?", ["Has", "Have", "Did", "Is"], "Has + she + ever + V3?", "G6"),
    ("Have you ever <B> to Da Lat? — Yes, twice.", ["been", "go", "went", "be"], "have been to = đã từng đến"),
    ("I have never <B> horror films. I'm too scared.", ["seen", "saw", "see", "seeing"], "see → seen"),
    ("Have you ever eaten durian? — No, I <B>.", ["haven't", "didn't", "hasn't", "don't"], "Have you …? → No, I haven't."),
    ("Has your brother ever ridden a horse? — Yes, he <B>.", ["has", "have", "did", "is"], "Has he …? → Yes, he has."),
    ("My parents <B> been to Europe.", ["have never", "has never", "never have", "are never"], "they + have never + V3"),
    ("She has <B> this book three times. She loves it.", ["read", "readed", "reads", "reading"], "read → read (V3)"),
    ("<B> you ever won a prize?", ["Have", "Has", "Did", "Are"], "Have + you + ever + V3?"),
    ("He's <B> a famous singer. He met her at a concert in Hanoi.", ["met", "meet", "meeting", "meets"], "He's (has) + V3"),
    ("I've never <B> sushi. What does it taste like?", ["tried", "try", "tryed", "trying"], "try → tried"),
    ("We have <B> that film. Let's watch a different one.", ["already seen", "already saw", "already see", "seen already"], "have already + V3"),
    ("How many times <B> you been to the cinema this month?", ["have", "has", "did", "are"], "How many times have you + V3?"),
    ("This is the best film I have ever <B>.", ["seen", "saw", "see", "seeing"], "the best … I have ever + V3"),
    ("Lan <B> never flown in a plane.", ["has", "have", "is", "did"], "Lan (she) + has never + V3"),
    ("Have you ever <B> a song in front of an audience?", ["sung", "sang", "sing", "singed"], "sing → sung (V3)"),
]
