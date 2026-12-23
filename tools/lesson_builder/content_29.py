# -*- coding: utf-8 -*-
"""Lesson 29 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 29 (no draft: everything is written here).
Listening: VOA Everyday Grammar "Simple Past and Present Perfect" (voa/29_p1.txt) + VOA As It Is "A White House Groundskeeper
for 50 Years", first 242.7 s (voa/29_p2.txt). Passage 3: Wikipedia, "Nola Ochs" (facts checked against the article, 22/12/2026)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 29
LESSON = dict(
    num="29", file="Lesson29_How_Long_Have_You_Studied.html",
    title="How Long Have You Studied?", h1="How long have you studied?", h1sub="I’ve studied English for eight months, since last January.",
    src="Lesson 29 · A1 → A2 · V14, V15, V52 · G18, G19, G97", icons="🎓📚💼⏳📅🏫",
    nav_vocab="🎓", prev="28", vocab_tag="Study · work · time words · 20 words + extras",
    vocab_title="Study and work time · 20 lesson words + extras",
    grammar_tag="How long · for · since · ago · from … to · until",
    g1_label="for · since · ago", g1_title="1 · How long? for · since · ago · from … to · until",
    sp1_label="Part 1 · study and work", sp1_h3="Part 1 · Interview: how long have you …?", main="#7d6a1e",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 28 ----------------
WARMUP = [
    ("We have <B> finished the poster. It is on the wall now.", ["already", "yet", "still"], "already", "Câu khẳng định, đã xong rồi → already (giữa have và V3)."),
    ("Have you printed the labels <B>?", ["already", "yet", "just"], "yet", "Câu hỏi trung tính → yet, đứng cuối câu."),
    ("Lan has <B> left. You missed her by one minute.", ["yet", "just", "still"], "just", "Vừa mới (một phút trước) → has just + V3."),
    ("We <B> haven't found the missing photo.", ["still", "yet", "already"], "still", "Vẫn chưa → still + haven't."),
    ("I usually get <B> at six o'clock.", ["to home", "home", "at home"], "home", "get home: không có to."),
    ("I always get <B> after a long day at school.", ["tired", "tire", "tiring"], "tired", "get + tính từ (tired) = trở nên mệt."),
    ("The <B> is Friday, so we must finish by then.", ["checklist", "update", "deadline"], "deadline", "deadline = hạn chót."),
    ("We can't print the photos. We have <B> paper.", ["run out of", "got ready", "solved"], "run out of", "run out of = cạn hết, dùng hết."),
    ("The poster isn't finished. It's still <B>.", ["complete", "in progress", "broken"], "in progress", "in progress = đang thực hiện, chưa xong."),
    ("The printer is <B>. Can someone repair it?", ["untidy", "organised", "broken"], "broken", "broken = bị hỏng → cần repair (sửa)."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Studying · việc học", [
        ("study", "/ˈstʌdi/", "học, nghiên cứu", "spend time learning about a subject", "My brother studies maths at university.", "📖"),
        ("learn", "/lɜːn/", "học, học được", "get new knowledge or a new skill", "I want to learn how to write emails in English.", "🧠"),
        ("course", "/kɔːs/", "khoá học", "a set of lessons about one subject", "The cooking course lasts for ten weeks.", "📚"),
        ("lesson", "/ˈlesn/", "buổi học, bài học", "a time when a teacher teaches a person or a group", "Each lesson lasts ninety minutes.", "🏫"),
        ("enrol", "/ɪnˈrəʊl/", "đăng ký học", "put your name on the list for a course or school", "Mai enrolled in a photography course two weeks ago.", "🖊️"),
        ("attend", "/əˈtend/", "tham dự, đi học (đều)", "go to a class, meeting or event", "I attend classes twice a week.", "🙋"),
    ]),
    ("2 · Levels and results · trình độ và kết quả", [
        ("beginner", "/bɪˈɡɪnə/", "người mới bắt đầu", "a person who has just started to learn something", "This class is for complete beginners.", "🌱"),
        ("intermediate", "/ˌɪntəˈmiːdiət/", "trung cấp", "not a beginner, but not advanced yet", "After a year, Nam moved to the intermediate class.", "📶"),
        ("skill", "/skɪl/", "kỹ năng", "the ability to do something well because you have practised it", "Listening is an important skill at work.", "🛠️"),
        ("progress", "/ˈprəʊɡres/", "sự tiến bộ", "the way you get better at something over time", "Our teacher is happy with our progress.", "📈"),
        ("qualification", "/ˌkwɒlɪfɪˈkeɪʃn/", "bằng cấp, chứng chỉ", "an official paper that shows you have finished a course or passed an exam", "You need a qualification to teach in a school.", "📜"),
        ("graduate", "/ˈɡrædʒueɪt/", "tốt nghiệp", "finish your studies at a college or university", "My sister graduated from university in 2022.", "🎓"),
    ]),
    ("3 · Work · công việc", [
        ("work", "/wɜːk/", "làm việc; công việc", "do a job, usually to get money", "My father has worked in a bank for twenty years.", "💼"),
        ("colleague", "/ˈkɒliːɡ/", "đồng nghiệp", "a person you work with", "My colleague helps me when the computer stops working.", "🤝"),
        ("full-time", "/ˌfʊl ˈtaɪm/", "toàn thời gian", "for all the normal hours of a working week", "Anh has a full-time job in a hotel.", "🕘"),
        ("part-time", "/ˌpɑːt ˈtaɪm/", "bán thời gian", "for only some hours of the day or week", "Many students have part-time jobs at weekends.", "🌗"),
    ]),
    ("4 · Life and time · cuộc sống và thời gian", [
        ("live", "/lɪv/", "sống, ở", "have your home in a place", "We have lived in this flat since 2020.", "🏠"),
        ("month", "/mʌnθ/", "tháng", "one of the twelve parts of a year", "The new course started two months ago.", "🗓️"),
        ("year", "/jɪə/", "năm", "a period of twelve months", "I have known Lan for five years.", "📆"),
    ]),
    ("5 · Time words · từ chỉ thời gian", [
        ("since", "/sɪns/", "từ (một mốc thời gian)", "from a point in the past until now", "I have lived here since 2019.", "🚩"),
        ("for", "/fɔː/", "trong (một khoảng thời gian)", "used to say how long something lasts", "She has worked here for six months.", "⏳"),
        ("ago", "/əˈɡəʊ/", "cách đây", "before now (used with the past simple)", "I started this job three years ago.", "⏪"),
        ("until", "/ənˈtɪl/", "cho đến khi", "up to a time, and then stop", "The library is open until eight o'clock.", "🏁"),
    ]),
]

MATCH = {
    "left": ["enrol", "attend", "qualification", "skill", "progress", "beginner", "intermediate", "full-time", "part-time", "colleague"],
    "right": [
        ("a", "a person you work with"),
        ("b", "go to a class, meeting or event"),
        ("c", "for only some hours of the day or week"),
        ("d", "the ability to do something well because you have practised it"),
        ("e", "put your name on the list for a course or school"),
        ("f", "not a beginner, but not advanced yet"),
        ("g", "an official paper that shows you have finished a course or passed an exam"),
        ("h", "the way you get better at something over time"),
        ("i", "for all the normal hours of a working week"),
        ("j", "a person who has just started to learn something"),
    ],
    "key": {"1": "e", "2": "b", "3": "g", "4": "d", "5": "h", "6": "j", "7": "f", "8": "i", "9": "c", "10": "a"},
}

SPELL = [
    ("đăng ký học", "enrol", "L29-V1"), ("tham dự", "attend", "L29-V2"), ("bằng cấp", "qualification", "L29-V3"),
    ("kỹ năng", "skill", "L29-V4"), ("tiến bộ", "progress", "L29-V5"),
    ("người mới bắt đầu", "beginner", ""), ("đồng nghiệp", "colleague", ""), ("bán thời gian", "part-time", ""), ("tốt nghiệp", "graduate", ""), ("khoá học", "course", ""),
]

BANK = {
    "words": ["course", "lesson", "study", "learn", "work", "live", "month", "year", "since", "for"],
    "items": [
        ("The ", " lasts for ten weeks, and it costs 200 dollars.", "course"),
        ("We have an English ", " every Tuesday evening.", "lesson"),
        ("My sister wants to ", " medicine at university.", "study"),
        ("I want to ", " how to swim this summer.", "learn"),
        ("My mother doesn't ", " on Sundays. She stays at home.", "work"),
        ("I'd like to ", " near the sea one day.", "live"),
        ("February is the shortest ", " of the year.", "month"),
        ("There are 365 days in a ", ".", "year"),
        ("I have known Hoa ", " 2018.", "since"),
        ("She has worked at the hospital ", " six years.", "for"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("for · since · How long? (với hiện tại hoàn thành)", ["Mẫu", "Dùng khi · nghĩa", "Ví dụ"], [
        ["<b>for</b> + khoảng thời gian", "for three years, for eight months, for a long time · trong (bao lâu)", "I [[have worked]] here [[for]] three years."],
        ["<b>since</b> + mốc thời gian", "since 2020, since last summer, since January, since I was ten · từ (khi nào)", "She [[has studied]] here [[since]] last summer."],
        ["<b>How long</b> + have / has + S + V3?", "hỏi một việc kéo dài từ quá khứ đến bây giờ · bao lâu rồi", "[[How long have]] you [[worked]] here? — [[For]] three years."],
    ], "Việc bắt đầu trong quá khứ và <b>vẫn còn đến bây giờ</b> → have / has + V3 + <b>for</b> / <b>since</b>."),
    ("ago (với quá khứ đơn)", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["khoảng thời gian + <b>ago</b>", "cách đây … (việc đã xảy ra ở một thời điểm trong quá khứ)", "I [[enrolled]] eight months [[ago]]."],
        ["When did … ? — … ago.", "hỏi <b>khi nào</b> (quá khứ đơn)", "When [[did]] you [[start]]? — Two years [[ago]]."],
        ["for ≠ ago", "for → kéo dài đến nay (have + V3) · ago → mốc đã qua (V2)", "I [[have lived]] here for five years. · I [[moved]] here five years ago."],
    ], "<b>ago</b> đứng <b>sau</b> khoảng thời gian và đi với <b>quá khứ đơn</b>: <i>two days ago</i> (không <i>ago two days</i>)."),
    ("from … to · until (giờ học, giờ làm)", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>from</b> … <b>to</b> …", "từ … đến … (có lúc bắt đầu và lúc kết thúc)", "Our lessons are [[from]] six [[to]] seven thirty."],
        ["<b>until</b> + thời điểm", "cho đến (lúc kết thúc)", "We stay at the centre [[until]] seven thirty."],
        ["<b>from</b> … <b>until</b> …", "giống from … to …", "The shop is open [[from]] 8 a.m. [[until]] 9 p.m."],
    ], "<b>until</b> = đến lúc nào thì dừng · <b>since</b> = bắt đầu từ lúc nào (và vẫn còn đến bây giờ)."),
]
ERRORS = [
    ("I have studied English since eight months.", "I have studied English for eight months."),
    ("She has worked here for 2020.", "She has worked here since 2020."),
    ("I work here for three years.", "I have worked here for three years."),
    ("How long do you live here?", "How long have you lived here?"),
    ("I enrolled ago two months.", "I enrolled two months ago."),
    ("I have started the course two months ago.", "I started the course two months ago."),
]

GP1 = [
    ("Mai has lived in Hanoi <B> 2019.", ["since", "for", "ago"], "since", "2019 là mốc thời gian → since."),
    ("We have known each other <B> ten years.", ["since", "for", "from"], "for", "ten years là khoảng thời gian → for."),
    ("Nam started his new job three weeks <B>.", ["for", "since", "ago"], "ago", "started (quá khứ đơn) + khoảng thời gian + ago."),
    ("How long <B> she worked at the bank?", ["has", "have", "did"], "has", "she → has; How long + has + V3?"),
    ("I <B> here since January.", ["work", "have worked", "worked"], "have worked", "since + mốc → hiện tại hoàn thành (have worked)."),
    ("The library is open <B> 8 a.m. to 9 p.m.", ["since", "until", "from"], "from", "from … to … = từ … đến …"),
    ("Please wait here <B> the teacher comes back.", ["until", "since", "for"], "until", "until = cho đến khi."),
    ("When <B> you start the course? — Two months ago.", ["have", "did", "do"], "did", "ago → quá khứ đơn → When did …?"),
]

GP1B = [
    ("I have studied English ", " eight months.", "for", "for", "L29-G1"),
    ("She has attended classes ", " last summer.", "since", "since", "L29-G2"),
    ("I enrolled eight months ", ".", "ago", "ago", "L29-G3"),
    ("How long ", " you worked here?", "have", "have", "L29-G4"),
    ("Our lessons are ", " six to seven thirty.", "from", "from", "L29-G5"),
    ("We stay at the centre ", " seven thirty. (until / since)", "until", "until", "L29-G6"),
    ("My colleague has ", " here since 2021. (work)", "worked", "worked", ""),
    ("How long have you ", " in this city? (live)", "lived", "lived", ""),
]

GP2 = [
    ("I / work / here / three years → <b>for</b>", "I have worked here for three years.", "I have worked here for three years|I've worked here for three years"),
    ("she / study / here / last summer → <b>since</b>", "She has studied here since last summer.", "She has studied here since last summer|She's studied here since last summer"),
    ("you / live / in this town? → <b>How long</b>", "How long have you lived in this town?", "How long have you lived in this town"),
    ("I / enrol / in the course / two months → <b>ago</b>", "I enrolled in the course two months ago.", "I enrolled in the course two months ago|I enrolled on the course two months ago|I enrolled in the course 2 months ago"),
    ("the class / be / six / seven thirty → <b>from … to</b>", "The class is from six to seven thirty.",
     "The class is from six to seven thirty|The class is from 6 to 7.30|The class is from 6 to 7:30|The class is from six to half past seven|The class was from six to seven thirty"),
    ("we / stay / at the library / eight o'clock → <b>until</b>", "We stay at the library until eight o'clock.",
     "We stay at the library until eight o'clock|We stay at the library until eight|We stay at the library until 8 o'clock|We stay at the library until 8|We stayed at the library until eight o'clock|We stayed at the library until eight|We stay at the library until 8 p.m.|We stay at the library until 8 pm"),
]

GP3 = [
    ("I have studied English since eight months.", "I have studied English for eight months.", "I have studied English for eight months|I've studied English for eight months", "eight months = khoảng thời gian → for"),
    ("She has worked here for 2020.", "She has worked here since 2020.", "She has worked here since 2020|She's worked here since 2020", "2020 = mốc thời gian → since"),
    ("I work here for three years.", "I have worked here for three years.", "I have worked here for three years|I've worked here for three years", "vẫn còn làm đến nay → have + V3 + for"),
    ("How long do you live here?", "How long have you lived here?", "How long have you lived here", "How long + have + V3?"),
    ("I enrolled ago two months.", "I enrolled two months ago.", "I enrolled two months ago", "ago đứng sau khoảng thời gian"),
    ("I have started the course two months ago.", "I started the course two months ago.", "I started the course two months ago", "ago → quá khứ đơn (started)"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA29", title="Simple past or present perfect?", src="../audio/L29_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Everyday Grammar: Simple Past and Present Perfect",
    form_title="SIMPLE PAST OR PRESENT PERFECT? · NOTES", example=("The two tenses: the simple past and the present …", "perfect"),
    sections=[
        ("The simple past", [
            ("“I saw the movie” → you saw it at a ", " time in the past.", "specific"),
            ("“I have seen the movie” → you saw it at an ", " time in the past.", "unknown"),
            ("Example: “I went out with my friends last ", ".”", "night"),
        ]),
        ("The present perfect", [
            ("Form: “have” or “", "” + the past participle of the verb.", "has"),
            ("Example: “I have ", " from college.”", "graduated"),
            ("A repeated action: “I have seen the movie ", " times.”", "three|3"),
        ]),
        ("Clue words", [
            ("“For” and “since” tell us about the ", " of an activity.", "duration"),
            ("They answer the question “How ", "?”", "long"),
            ("With “never”: “I have ", " been to France.”", "never"),
            ("Tip: pay close attention to ", ". They give hints about the tense.", "adverbs"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["at a specific time", "at an unknown time", "with my friends last night", "using “have” or “has”",
                                "I have graduated from college", "three times", "the duration of an activity", "how long",
                                "I have never been to France", "pay close attention to adverbs"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB29", title="Fifty years at the White House", src="../audio/L29_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · As It Is: A White House Groundskeeper for 50 Years (first 4 minutes)",
    qs=[
        ("How long has Dale Haney worked at the White House?", ["for five years", "for fifteen years", "for fifty years"], 2),
        ("How many presidents has he worked alongside?", ["four", "ten", "twenty"], 1),
        ("What did President Biden and his wife do for Haney?", ["They gave him a new garden.", "They planted a tree in his name.", "They wrote a book about him."], 1),
        ("In 1972, when the White House called, Haney was …", ["working as a teacher at a school", "training to work in the gardens at a museum", "studying at a university in Pennsylvania"], 1),
        ("At first, how long did Haney plan to stay in the job?", ["two months", "two years", "ten years"], 1),
        ("What did Haney want to do after that?", ["go back to school and continue his studies", "start his own garden business", "work on a farm in Pennsylvania"], 0),
        ("What does Haney say about his fifty years at the White House?", ["The time has gone by very fast.", "Every day has been the same.", "He wants to stop working soon."], 0),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["for the last fifty years", "alongside ten presidents", "planting a tree in his name",
                                "training to work in the gardens at a museum", "planned to stay for just two years",
                                "wanted to go back to school", "the time has gone by so fast"])

# ---------------- reading ----------------
P1_TITLE = "Learning English after work"
P1 = [
    p1_syllabus(N),
    "Next month, I will move from the beginner class to the intermediate class. The new lessons are on Saturdays, from nine until eleven, so I will not be tired after work. Mai is in the intermediate class now, and she says the teacher is very patient. I have kept all my recordings since the first week, because they show my progress.",
]
P1_TFNG = [
    ("The writer started working at the company before starting English lessons.", "TRUE"),
    ("The writer goes to the evening course every day.", "FALSE"),
    ("The writer’s company pays for the evening course.", "NOT GIVEN"),
    ("The writer and Mai first met last week.", "FALSE", "L29-R4 · We have known each other since I started this job."),
    ("After listening to old and new recordings, the writer noticed an improvement in speaking.", "TRUE"),
    ("The Saturday lessons cost the same as the evening lessons.", "NOT GIVEN"),
]
P1_SC = [
    ("The writer has studied English for ", ".", "eight months|8 months|only eight months", "eight months", "L29-R2"),
    ("At first, the writer was a complete ", ".", "beginner", "beginner"),
    ("The evening lessons finish at ", ".", "seven thirty|7.30|7:30|half past seven", "seven thirty"),
    ("Mai helps the writer practise during their ", ".", "lunch break", "lunch break"),
    ("The writer’s immediate goal is to communicate with ", " at work.", "visitors", "visitors", "L29-R3"),
    ("From next month, the new lessons will be on ", ".", "Saturdays|Saturday", "Saturdays"),
]

P2_TITLE = "Working and studying at the same time"
P2 = [
    ("A", "Linh is twenty-two, and she has worked at a small café near her college since she was nineteen. At first, she worked there full-time for a year, because she wanted to save money for her studies. Two years ago, she enrolled in a hotel management course, and since then she has worked part-time."),
    ("B", "Her week is very busy. From Monday to Thursday, she attends lessons from eight until two. Then she has a quick lunch, takes the bus and works at the café from three to seven. On Saturdays, she works all day, but she never works on Sundays. That is her day for homework, sleep and her family."),
    ("C", "The job has helped her studies in a surprising way. Many of the customers are tourists, and Linh has used her English with them every day since her first week. Her listening skills have improved a lot, and she is not shy about speaking now. Last term, her English teacher noticed her progress and asked her to help two beginners in the class."),
    ("D", "Of course, it is not always easy. Last winter, Linh worked extra hours for a month, because a colleague was ill. She was very tired, and her marks went down for the first time. Since then, she has told her manager that she cannot work more than twenty hours a week during the term, and he has agreed."),
    ("E", "Linh will finish her course next June. She hopes to get a qualification in hotel management and find a full-time job in a big hotel. “The café has been like a second school for me,” she says. “I have learnt things there that no book can teach, and I have made good friends too.”"),
]
P2_MATCH = [
    ("a way that her job has helped her learning", "C"),
    ("her weekly timetable", "B"),
    ("a time when work caused a problem for her studies", "D"),
    ("how long she has worked at the café", "A"),
    ("her plans for the future", "E"),
]
P2_WORDS = [("A", "twenty-two"), ("B", "management"), ("C", "holidays"), ("D", "tourists"), ("E", "nineteen"), ("F", "qualification"), ("G", "lessons"), ("H", "beginners")]
P2_SUMMARY_TITLE = "Linh’s two lives"
P2_SUMMARY = ("Linh has worked at a café since she was {18}. Two years ago, she enrolled in a course in hotel {19}. "
              "From Monday to Thursday, she has {20} from eight until two and works at the café later. Because she speaks English with {21} every day, "
              "her listening has improved. After her course, she hopes to get a {22} and a full-time job in a big hotel.")
P2_SUMMARY_KEY = {18: "E", 19: "B", 20: "G", 21: "D", 22: "F"}

# Passage 3: real facts, Wikipedia "Nola Ochs" (en.wikipedia.org/wiki/Nola_Ochs, read 22/12/2026). The article cites Fort Hays
# State University news releases, Guinness World Records and news reports; those sites are not reachable from the build machine.
P3_TITLE = "Never Too Old to Graduate"
P3_SRC = "Passage 3 · adapted from Wikipedia · Nola Ochs"
P3 = [
    ("A", "Most people finish university when they are in their twenties. Nola Ochs, from the small town of Jetmore in Kansas, USA, finished her first university degree when she was 95 years old. On 14 May 2007, she received her diploma at Fort Hays State University, and Guinness World Records named her the oldest person in the world to become a college graduate."),
    ("B", "Her story started a very long time before that. Ochs was born in November 1911, and she took her first college class at the same university in 1930, when it had a different name. A few years later, she married Vernon Ochs. For many years, the couple lived and worked on their family farm and raised four sons. Later, the family grew to 13 grandchildren and 15 great-grandchildren. Nola and Vernon were married for 39 years, until Vernon died in 1972."),
    ("C", "After her husband's death, Ochs went back to her studies. She took college courses part-time at Dodge City Community College, and in the end she was only 30 credits away from a bachelor's degree. In 2006, she moved about 100 miles from the farm to a university apartment in the town of Hays, so that she could finish her degree at Fort Hays State. In a university news report that year, she said, “I don’t keep track of my age, but I can tell you I was born in November of 1911.” During her first year there, she told reporters about her dream: after she graduated, she wanted to be a storyteller on a cruise ship."),
    ("D", "In May 2007, Ochs graduated with a general studies degree with an emphasis in history. She was not the only member of her family at the ceremony: her granddaughter Alexandra, who was 21, graduated with her. The Governor of Kansas gave Ochs her diploma, and one week later she appeared on The Tonight Show, a famous American TV programme. That year, she was also named the Kansas Woman Leader of the Year. Her dream came true, too. A cruise company hired her as a guest speaker on a nine-day trip in the Caribbean, and she shared the trip with her granddaughter Alexandra."),
    ("E", "Ochs did not stop there. In August 2007, after she helped with the family's wheat harvest, she started a master's degree in liberal studies at the same university. She received it on 15 May 2010, when she was 98, and became the oldest person to receive a master's degree. Ochs died in December 2016, at the age of 105. Seventy-seven years passed from her first college class in 1930 to her first degree in 2007. Her story shows that it is never too late to learn."),
]
P3_ENDINGS = [
    ("A", "in 1930, when the university had a different name."),
    ("B", "for 39 years."),
    ("C", "at a community college."),
    ("D", "so that she could finish her degree."),
    ("E", "graduated at the same time as her grandmother."),
    ("F", "gave Ochs her diploma in 2010."),
    ("G", "until she was 105 years old."),
]
P3_STEMS = [
    ("Nola Ochs took her first college class", "A"),
    ("Nola and Vernon Ochs were married", "B"),
    ("After 1972, Ochs took courses part-time", "C"),
    ("In 2006, Ochs moved to a university apartment in Hays", "D"),
    ("Ochs’s granddaughter Alexandra", "E"),
]
P3_MCQ = [
    ("Why did Guinness World Records name Nola Ochs in 2007?", [
        "She was the oldest person to start university.",
        "She was the oldest person in the world to become a college graduate.",
        "She studied at more universities than anyone else.",
        "She taught at a university until she was 105."], 1),
    ("What did Ochs do after her husband died in 1972?", [
        "She moved to a big city.", "She sold the family farm.", "She took college courses part-time.", "She became a TV presenter."], 2),
    ("What happened one week after Ochs graduated?", [
        "She started a master's degree.", "She appeared on a TV programme.", "She moved to Hays.", "She went on a trip to the Caribbean."], 1),
    ("What is the main idea of the passage?", [
        "A woman continued to learn for most of her long life.",
        "A university in Kansas only accepts older students.",
        "Farm work is more important than university.",
        "It is easy to get a job on a cruise ship."], 0),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · How long have they studied English? (100–120 words)', h='Task 1 · Time spent learning English',
    task=task_text('The bar chart below shows how long 30 office workers and 30 university students have studied English.', words="100–120"),
    chart=dict(kind='bar', title='How long people have studied English: office workers and university students', unit='Number of people (30 in each group)',
               what='people', cats=['Less than 1 year', '1–2 years', '3–5 years', 'More than 5 years'],
               series=[('Office workers', [12, 9, 6, 3]), ('University students', [2, 5, 9, 14])], max=15, step=5),
    extra=[1, 2, 3, 5, 30],  # category limits (less than 1 year, 1–2 years, 3–5 years, more than 5 years) + 30 people in each group
    outline=[
        ('Introduction', 'One sentence: what does the bar chart show? Use <b>how long</b> + the present perfect (<b>have studied</b>).', 'What does the chart show? Which two groups?',
         ['The bar chart shows how long … have studied English', '30 office workers and 30 university students']),
        ('Overview', 'Start with <b>Overall, …</b> Compare the two groups. No numbers here.', 'What is the main difference between the groups?',
         ['Overall, many office workers have only studied English for a short time', 'but most university students have studied it for many years']),
        ('Details 1<br>Office workers', 'Give the numbers for office workers. Use <b>for</b> + a period of time.', 'Which is the biggest group of office workers?',
         ['Twelve office workers have studied English for less than a year', 'nine for one to two years', 'only six … just three …']),
        ('Details 2<br>University students', 'Give the numbers for university students. Start with <b>In contrast, …</b>', 'How many students have studied for more than five years?',
         ['In contrast, only two university students …', 'the biggest group, 14 students, …', 'for more than five years']),
    ],
    model=[
        'The bar chart shows how long 30 office workers and 30 university students have studied English.',
        'Overall, many office workers have only studied English for a short time, but most university students have studied it for many years.',
        'Twelve office workers have studied English for less than a year, and nine for one to two years. Only six have learnt it for three to five years, and just three for more than five years.',
        'In contrast, only two university students have studied English for less than a year, and five for one to two years. Nine have studied it for three to five years, and the biggest group, 14 students, has studied it for more than five years.',
    ], secs=1200, mn=100, mx=120,
)
W2 = dict(
    sub='Task 2 · Learning a new skill after work? (180–220 words)', h='Task 2 · Studying in the evening',
    task='Some people think that adults who work full-time are too busy and tired to learn a new skill in the evening.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do I agree or disagree?',
         ['Some people think that …', 'I disagree, because …', 'fit into a working life']),
        ('Body 1', 'Reason 1 + an example. Use <b>since</b>, <b>ago</b> and <b>from … to</b>.', 'Can a busy person find time for a course?',
         ['Firstly, …', 'has worked in a bank since 2015', 'two years ago, he enrolled in …', 'from seven to eight thirty']),
        ('Body 2', 'Reason 2 + an example. Use <b>for</b> + a period of time.', 'How can a new skill help at work?',
         ['Secondly, …', 'has studied English for ten months', 'without help from her colleagues', 'her progress']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'What is difficult about studying after work?',
         ['Of course, …', 'give up after a few weeks', 'However, …', 'a realistic timetable', 'until they finish']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What should working adults do?',
         ['In conclusion, …', 'as long as …', 'plan their time carefully']),
    ],
    model=[
        'Some people think that adults who work full-time are too busy and tired to learn a new skill in the evening. I disagree, because evening courses can fit into a working life and bring real benefits.',
        'Firstly, many evening courses are short and flexible. For example, my uncle has worked in a bank since 2015, and two years ago he enrolled in a computer course. His lessons are from seven to eight thirty, twice a week, so he still has time for his family.',
        'Secondly, people who work can use their new skills immediately. My cousin has studied English for ten months, and now she answers emails from foreign customers without help from her colleagues. Her manager has noticed her progress, and she feels confident at work.',
        'Of course, it is not easy to study after a long day, and some learners give up after a few weeks. However, if they choose a realistic timetable and a course that matches their job, they can continue until they finish.',
        'In conclusion, I believe that working adults can learn new skills in the evening, as long as they plan their time carefully and choose useful courses.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("how long", "bao lâu"), ("office workers", "nhân viên văn phòng"), ("university students", "sinh viên đại học"),
              ("less than a year", "dưới một năm"), ("one to two years", "từ một đến hai năm"), ("three to five years", "từ ba đến năm năm"),
              ("more than five years", "hơn năm năm"), ("a short time / many years", "thời gian ngắn / nhiều năm")],
    t1_gram=[("The bar chart shows how long + S + have / has + V3", "Câu giới thiệu với how long", "The bar chart shows how long 40 teachers have taught at their school."),
             ("số + N + have + V3 + <b>for</b> + khoảng thời gian", "Bao lâu (hiện tại hoàn thành + for)", "Eight nurses have worked at the hospital for more than ten years."),
             ("… have / has + V3 + <b>since</b> + mốc thời gian", "Từ mốc nào đến nay (since)", "Most of the drivers have worked for the company since 2020.")],
    t1_err=("Ten nurses have worked here since six years.", "Ten nurses have worked here for six years.", "six years là khoảng thời gian → for, không dùng since."),
    t2_words=[("work full-time", "làm việc toàn thời gian"), ("learn a new skill", "học một kỹ năng mới"), ("evening course", "khoá học buổi tối"),
              ("fit into a working life", "phù hợp với cuộc sống đi làm"), ("flexible", "linh hoạt"), ("enrol in", "đăng ký học"),
              ("use … immediately", "dùng … ngay"), ("customers", "khách hàng"), ("give up", "bỏ cuộc"),
              ("a realistic timetable", "thời gian biểu hợp lý"), ("plan their time", "sắp xếp thời gian")],
    t2_gram=[("S + have / has + V3 + for / since …", "Ví dụ về việc kéo dài đến bây giờ", "My neighbour has worked in a factory since 2018."),
             ("S + V2 + khoảng thời gian + <b>ago</b>", "Việc bắt đầu khi nào (quá khứ đơn)", "She joined a yoga class three months ago."),
             ("<b>from</b> … <b>to</b> … · <b>until</b> …", "Giờ học, giờ làm", "The classes are from six to eight, so he stays at the centre until eight.")],
    t2_err=("My aunt works at the post office since 2012.", "My aunt has worked at the post office since 2012.", "since + mốc thời gian → have / has + V3, không dùng hiện tại đơn."),
)

# ---------------- speaking ----------------
SP1 = [
    ('How long have you studied English?', '· bạn học tiếng Anh bao lâu rồi', 'I have studied English for … / since …',
     ["I've studied English", 'for about four years,', 'since I was', 'in Grade 6.'], "I've studied English for about four years, since I was in Grade 6. At first it was difficult, but now I can understand simple videos."),
    ('How long have you lived in your home town?', '· bạn sống ở quê / thành phố của mình bao lâu rồi', 'I have lived in … since … / for …',
     ["I've lived in", 'Da Nang', 'since I was born,', 'so for fifteen years.'], "I've lived in Da Nang since I was born, so for fifteen years. I know every street near my house, and I really love the beach."),
    ('When did you start at your school or in your job?', '· bạn bắt đầu học ở trường / làm công việc hiện tại khi nào', 'I started … ago / in …',
     ['I started', 'at my school', 'two years ago,', 'in September.'], "I started at my school two years ago, in September. I didn't know anyone on the first day, but now I have lots of friends there."),
    ('What time are your lessons on a normal day?', '· một ngày bình thường bạn học từ mấy giờ đến mấy giờ', 'My lessons are from … to … . I stay at school until …',
     ['My lessons are', 'from seven to eleven thirty,', 'and I stay at school', 'until five on Tuesdays.'], "My lessons are from seven to eleven thirty in the morning. On Tuesdays I also have a club, so I stay at school until five."),
    ('Would you like to have a part-time job? Why or why not?', '· bạn có muốn đi làm thêm không, vì sao', 'Yes, I would … / No, not now, because …',
     ['Yes, I would.', 'A part-time job', 'can teach me', 'useful skills.'], "Yes, I would. A part-time job can teach me useful skills, like talking to customers. But I would only work at weekends, because I need time to study."),
]
CUE = dict(
    h='Part 2 · Describe a course you have attended for a long time',
    card='Describe a course or class that you have attended for a long time.',
    points=['what the course is and where you attend it', 'how long you have attended it and when the lessons are', 'what progress you have made'],
    explain='and explain why you continue to attend it.',
    lines=[
        ('What the course is and where', '· khoá học gì, học ở đâu', 'I attend a … course at …',
         ['I attend', 'a swimming course', 'at the sports centre', 'near my home.'], 'I attend a swimming course at the sports centre near my home.'),
        ('How long and when', '· học bao lâu rồi, học lúc nào', 'I have attended it since … . The lessons are from … to …',
         ["I've attended it", 'since last March,', 'and the lessons are', 'from five to six.'], "I've attended it since last March, and the lessons are from five to six on Mondays and Thursdays."),
        ('Your progress', '· tiến bộ thế nào', 'When I started, I … . Now I can …',
         ['When I started,', 'I was a complete beginner.', 'Now I can swim', 'two hundred metres.'], 'When I started, I was a complete beginner. Now I can swim two hundred metres without stopping.'),
        ('Why you continue', '· vì sao vẫn tiếp tục học', 'I continue because …',
         ['I continue', 'because it keeps me healthy,', 'and one day I want', 'a lifeguard qualification.'], 'I continue because it keeps me healthy, and one day I want to get a lifeguard qualification.'),
    ],
    model='I’d like to talk about a swimming course that I have attended for a long time. I go to the sports centre near my home, and I have attended the course since last March. The lessons are from five to six on Monday and Thursday evenings, and our teacher has taught swimming for more than ten years. When I started, I was a complete beginner. I was afraid of the water, and I could not swim at all. However, I have made a lot of progress since then. Now I can swim two hundred metres without stopping, and last month I moved from the beginner group to the intermediate group. I continue to attend the course for two reasons. Firstly, it keeps me healthy, and I always sleep well after a lesson. Secondly, I would like to get a lifeguard qualification one day, so I need to practise a lot.',
)
SP3 = [
    ('Is it better to study full-time or part-time? Why?', '· học toàn thời gian hay bán thời gian thì tốt hơn', 'It depends on … . For example, …',
     ['It depends on', 'your situation.', 'Full-time study is good for', 'young people, but …'], "It depends on your situation. Full-time study is good for young people, because they can finish a course quickly. However, many adults have jobs and families, so part-time study is better for them. For example, my aunt has studied accounting part-time for two years while she works in a shop."),
    ('Why do many adults go back to school later in life?', '· vì sao nhiều người lớn quay lại trường học', 'Many adults go back to school because … . For example, …',
     ['Many adults', 'go back to school', 'to learn new skills', 'for their jobs.'], "Many adults go back to school to learn new skills for their jobs. Technology changes very quickly, so workers need to keep learning. Some people also study for fun after they stop working. For example, my grandfather has attended a painting class since he retired three years ago."),
    ('How important is a qualification when you look for a job?', '· bằng cấp quan trọng thế nào khi tìm việc', 'A qualification is … , but … . For example, …',
     ['A qualification', 'is important,', 'but skills and experience', 'matter too.'], "A qualification is important, because it shows that you have finished a course. However, skills and experience matter too. For example, a hotel may choose someone who has worked in a café for two years and can talk to customers easily. In my opinion, the best way is to have both."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("I'm taking an English <B> at a language centre. It lasts six months.", ["course", "skill", "colleague", "year"]),
    ("Our English <B> starts at six o'clock and finishes at half past seven.", ["lesson", "colleague", "qualification", "skill"]),
    ("I <B> for two hours every evening because I have exams next month.", ["study", "live", "work", "enrol"]),
    ("Children <B> new languages quickly when they are young.", ["learn", "attend", "enrol", "work"]),
    ("My mother <B> in a bank in the city centre.", ["works", "learns", "studies", "enrols"], "work = làm việc (works)"),
    ("My grandparents <B> in a small house near the sea.", ["live", "attend", "enrol", "study"]),
    ("There are thirty days in this <B>: it's June.", ["month", "year", "course", "lesson"]),
    ("There are twelve months in a <B>.", ["year", "month", "course", "lesson"]),
    ("I have lived in Hanoi <B> 2015.", ["since", "for", "ago", "until"]),
    ("She has worked here <B> three years.", ["for", "since", "ago", "until"]),
    ("I want to <B> on a cooking course. Where can I sign up?", ["enrol", "attend", "graduate", "progress"], None, "V1"),
    ("About twenty students <B> the class every Saturday.", ["attend", "enrol on", "graduate", "skill"], None, "V2"),
    ("You need a teaching <B> to work in this school, like a CELTA certificate.", ["qualification", "skill", "progress", "colleague"], None, "V3"),
    ("Speaking in front of people is an important <B> for your job.", ["skill", "qualification", "colleague", "course"], None, "V4"),
    ("Your English is much better now. You've made great <B> this year.", ["progress", "skill", "qualification", "beginner"], None, "V5"),
    ("I'm a <B> at the guitar. I only know three chords.", ["beginner", "intermediate", "colleague", "graduate"]),
    ("I'm not a beginner, and I'm not advanced. My level is <B>.", ["intermediate", "beginner", "full-time", "part-time"]),
    ("My dad has a <B> job: he works from 8 a.m. to 5 p.m., Monday to Friday.", ["full-time", "part-time", "beginner", "intermediate"]),
    ("I have a <B> job in a café: just three evenings a week.", ["part-time", "full-time", "intermediate", "beginner"]),
    ("Mai and I work in the same office. She's my <B>.", ["colleague", "beginner", "qualification", "course"]),
]

TEST_G = [
    ("I have studied English <B> eight months.", ["for", "since", "ago", "from"], "for + khoảng thời gian", "G1"),
    ("She has attended classes <B> last summer.", ["since", "for", "ago", "until"], "since + mốc thời gian", "G2"),
    ("I enrolled eight months <B>.", ["ago", "since", "for", "until"], "quá khứ đơn + khoảng thời gian + ago", "G3"),
    ("How long <B> you worked here? — For two years.", ["have", "has", "did", "are"], "How long + have + you + V3?", "G4"),
    ("Our lessons are <B> six to seven thirty.", ["from", "since", "for", "at"], "from … to …", "G5"),
    ("We stay at the centre <B> seven thirty.", ["until", "since", "for", "ago"], "until = cho đến khi", "G6"),
    ("He has lived in Da Nang <B> he was a child.", ["since", "for", "ago", "from"], "since + mệnh đề (mốc)"),
    ("I started this job two years <B>.", ["ago", "for", "since", "until"], "started (quá khứ) + two years ago"),
    ("How long <B> she been a teacher? — Since 2018.", ["has", "have", "did", "is"], "How long + has + she + been?"),
    ("They have known each other <B> ten years.", ["for", "since", "ago", "from"], "for + khoảng thời gian"),
    ("The library is open <B> 8 a.m. to 9 p.m.", ["from", "since", "for", "until"], "from … to …"),
    ("I have been a student here <B> January.", ["since", "for", "ago", "from"], "since + mốc (January)"),
    ("When <B> you enrol on the course? — In March.", ["did", "have", "has", "are"], "When + did + you + V1 (thời điểm quá khứ cụ thể)"),
    ("She <B> from university in 2020.", ["graduated", "has graduated", "graduates", "graduating"], "in 2020 (mốc quá khứ) → quá khứ đơn"),
    ("We waited <B> the teacher arrived.", ["until", "since", "for", "ago"], "until = cho đến khi"),
    ("I've worked part-time in this café <B> two months.", ["for", "since", "ago", "until"], "for + khoảng thời gian"),
    ("He has <B> English since he was six.", ["learned", "learn", "learning", "learns"], "has + V3"),
    ("How long ago <B> you start learning the piano? — Five years ago.", ["did", "have", "has", "do"], "How long ago + did + V1"),
    ("I haven't seen my old colleague <B> last year.", ["since", "for", "ago", "until"], "since + mốc (last year)"),
    ("The course runs from September <B> December.", ["to", "since", "for", "ago"], "from … to …"),
]
