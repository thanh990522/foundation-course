# -*- coding: utf-8 -*-
"""Lesson 22 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 22.
Listening: VOA LLE Lesson 29 (now a local file, audio/L22_p1.mp3) + Lesson 38 (voa/22_p1.txt, 22_p2.txt).
Passage 3 kept from the draft (U.S. National Park Service, Ellis Island)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 22
LESSON = dict(
    num="22", file="Lesson22_Memories_and_Life_Events.html",
    title="Memories & Life Events", h1="Memories & life events", h1sub="Where were you born?",
    src="Lesson 22 · A1 → A2 · V2, V51 · G10", icons="👶🎂💒💍📔🕰️",
    nav_vocab="💒", prev="21", vocab_tag="Life events · memories · 20 words + extras",
    vocab_title="Memories & life events · 20 lesson words + extras",
    grammar_tag="was / were · was born · There was / There were",
    g1_label="was / were", g1_title="1 · was / were · was born · There was / were",
    sp1_label="Part 1 · the past", sp1_h3="Part 1 · Where were you born?", main="#87633b",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "Do you know where + S + V: the lift is", "câu Yes/No → if", "Could you + V nguyên mẫu", "give + vật + to + người",
    "câu gián tiếp: we can park", "check out = trả phòng", "double room = phòng đôi", "luggage = hành lý",
    "included = đã bao gồm", "lift = thang máy"])

VOCAB = [
    ("1 · Life events · sự kiện cuộc đời", [
        ("be born", "/bi ˈbɔːn/", "được sinh ra", "begin life as a baby", "I was born in Long An.", "👶"),
        ("birthday", "/ˈbɜːθdeɪ/", "sinh nhật", "the day each year when you remember the date you were born", "My birthday is in March.", "🎂"),
        ("childhood", "/ˈtʃaɪldhʊd/", "thời thơ ấu", "the time of your life when you are a child", "My grandmother’s childhood home was near a river.", "🧒"),
        ("grow up", "/ˌɡrəʊ ˈʌp/", "lớn lên", "become an adult; spend your childhood somewhere", "My dad grew up in a village.", "🌱"),
        ("hometown", "/ˈhəʊmtaʊn/", "quê nhà", "the town or city where you were born or grew up", "My best friend from my hometown is coming to visit.", "🏡"),
        ("die", "/daɪ/", "qua đời, chết", "stop living", "Abraham Lincoln died in 1865.", "🥀"),
        ("funeral", "/ˈfjuːnərəl/", "đám tang", "a ceremony for a person who has died", "The whole village came to the funeral.", "🕊️"),
    ]),
    ("2 · Love & marriage · tình yêu, hôn nhân", [
        ("single", "/ˈsɪŋɡl/", "độc thân", "not married", "In that photo, my uncle was still single.", "👤"),
        ("married", "/ˈmærid/", "đã kết hôn", "having a husband or wife", "My grandparents were married for fifty years.", "💑"),
        ("get married", "/ˌɡet ˈmærid/", "kết hôn", "become husband and wife", "They got married in 1970.", "💍"),
        ("couple", "/ˈkʌpl/", "cặp đôi", "two people who are married or in love", "The couple smiled for the camera.", "👫"),
        ("honeymoon", "/ˈhʌnimuːn/", "tuần trăng mật", "a holiday that a couple takes after their wedding", "They went by train on their honeymoon.", "🌴"),
        ("anniversary", "/ˌænɪˈvɜːsəri/", "ngày kỷ niệm", "the same date as an important event in an earlier year", "Today is their wedding anniversary.", "🥂"),
    ]),
    ("3 · The wedding · đám cưới", [
        ("wedding", "/ˈwedɪŋ/", "đám cưới", "the event where two people get married", "Their wedding was in September.", "💒"),
        ("bride", "/braɪd/", "cô dâu", "a woman on her wedding day", "The bride wore a white áo dài.", "👰"),
        ("groom", "/ɡruːm/", "chú rể", "a man on his wedding day", "The groom was very nervous.", "🤵"),
        ("ceremony", "/ˈserəməni/", "buổi lễ", "a formal event for a special occasion", "The ceremony was short and simple.", "🎎"),
    ]),
    ("4 · Parties · tiệc, khách mời", [
        ("celebration", "/ˌselɪˈbreɪʃn/", "lễ kỷ niệm, buổi liên hoan", "a special event for a happy occasion", "We had a small celebration at home.", "🎉"),
        ("guest", "/ɡest/", "khách mời", "a person who is invited to an event", "There were fifty guests at the wedding.", "🧑‍🤝‍🧑"),
        ("invitation", "/ˌɪnvɪˈteɪʃn/", "thiệp mời, lời mời", "a card or message that asks someone to come to an event", "She still has the invitation from the wedding.", "💌"),
    ]),
    ("5 · Memories · kỷ niệm", [
        ("memory", "/ˈmeməri/", "kỷ niệm, ký ức", "something you remember from the past", "I have a happy memory of that day.", "💭"),
        ("remember", "/rɪˈmembə/", "nhớ", "have a picture or idea of the past in your mind", "I remember my first day at school.", "🧠"),
        ("photo album", "/ˈfəʊtəʊ ˌælbəm/", "album ảnh", "a book where you keep photos", "We looked at the family photo album.", "📔"),
    ]),
]

MATCH = {
    "left": ["childhood", "memory", "ceremony", "celebration", "anniversary", "guest", "invitation", "couple", "grow up", "photo album"],
    "right": [
        ("a", "a card or message that asks someone to come to an event"),
        ("b", "the time of your life when you are a child"),
        ("c", "a book where you keep photos"),
        ("d", "a formal event for a special occasion"),
        ("e", "two people who are married or in love"),
        ("f", "something you remember from the past"),
        ("g", "become an adult; spend your childhood somewhere"),
        ("h", "a special event for a happy occasion"),
        ("i", "a person who is invited to an event"),
        ("j", "the same date as an important event in an earlier year"),
    ],
    "key": {"1": "b", "2": "f", "3": "d", "4": "h", "5": "j", "6": "i", "7": "a", "8": "e", "9": "g", "10": "c"},
}

SPELL = [
    ("thời thơ ấu", "childhood", "L22-V1"), ("kỷ niệm", "memory", "L22-V2"), ("buổi lễ", "ceremony", "L22-V3"),
    ("lễ kỷ niệm", "celebration", "L22-V4"), ("ngày kỷ niệm", "anniversary", "L22-V5"),
    ("đám cưới", "wedding", ""), ("tuần trăng mật", "honeymoon", ""), ("thiệp mời", "invitation", ""), ("đã kết hôn", "married", ""), ("quê nhà", "hometown", ""),
]

BANK = {
    "words": ["birthday", "born", "single", "married", "wedding", "bride", "groom", "honeymoon", "funeral", "photo album"],
    "items": [
        ("My grandfather is eighty today. We're having a big ", " party.", "birthday"),
        ("I was ", " in a small village near Hue.", "born"),
        ("My aunt isn't married. She is ", ".", "single"),
        ("My parents got ", " in 1998.", "married"),
        ("There were more than a hundred guests at the ", ".", "wedding"),
        ("The ", " looked beautiful in her red áo dài.", "bride"),
        ("The ", " was so nervous that he forgot his speech.", "groom"),
        ("After the wedding, the couple went to Phu Quoc for their ", ".", "honeymoon"),
        ("Many people came to the ", " to say goodbye to him.", "funeral"),
        ("Grandma keeps all her old photos in a big ", ".", "photo album"),
    ],
}

GRAMMAR = [
    ("was / were (quá khứ của be)", ["Chủ ngữ", "Khẳng định · Phủ định", "Ví dụ"], [
        ["I · he · she · it · danh từ số ít", "<b>was</b> · <b>wasn’t</b> (was not)", "I [[was]] shy. · The ceremony [[wasn’t]] long."],
        ["you · we · they · danh từ số nhiều", "<b>were</b> · <b>weren’t</b> (were not)", "My grandparents [[were]] young. · The guests [[weren’t]] late."],
    ], "Danh từ số nhiều (<i>my parents, the invitations</i>) → <b>were</b>."),
    ("Câu hỏi với was / were", ["Loại câu", "Cấu trúc", "Ví dụ"], [
        ["Yes / No", "<b>Was / Were</b> + S …?", "[[Was]] her school near the river? · [[Were]] your cousins there?"],
        ["Trả lời ngắn", "Yes, S + was / were. · No, S + wasn’t / weren’t.", "Yes, it [[was]]. · No, they [[weren’t]]."],
        ["Wh-", "Wh- + <b>was / were</b> + S?", "Where [[was]] the ceremony? · Who [[were]] the guests?"],
    ], "Không dùng <b>did</b> với be: <i>Were you happy?</i> (không <i>Did you happy?</i>)."),
    ("be born (được sinh ra)", ["Mẫu", "Cấu trúc", "Ví dụ"], [
        ["Khẳng định", "S + <b>was / were born</b> + in / on …", "She [[was born]] in 1962. · They [[were born]] in Hue."],
        ["Câu hỏi", "Where / When + <b>was / were</b> + S + born?", "Where [[were]] you born? · When [[was]] your grandmother born?"],
        ["in · on", "<b>in</b> + nơi chốn / tháng / năm · <b>on</b> + ngày cụ thể", "born [[in]] Hue · [[in]] August · [[in]] 1962 · [[on]] 7 May"],
    ], "Luôn có <b>was / were</b>: <i>I was born in 2008</i> (không nói <i>I born</i> hay <i>I am born</i>)."),
    ("There was / There were", ["Danh từ", "Cấu trúc", "Ví dụ"], [
        ["Số ít / không đếm được", "There <b>was</b> + N", "There [[was]] a big cake. · There [[was]] a lot of food."],
        ["Số nhiều", "There <b>were</b> + N", "There [[were]] many guests. · There [[weren’t]] any photos."],
        ["Câu hỏi", "<b>Was / Were</b> there …?", "[[Were]] there many people at the party?"],
    ], "Dùng <b>There was / were</b> để kể có gì, có ai trong một sự kiện quá khứ."),
]
ERRORS = [
    ("My parents was at the wedding.", "My parents were at the wedding."),
    ("Where did you born?", "Where were you born?"),
    ("She were born in 1962.", "She was born in 1962."),
    ("Was your sisters at the party?", "Were your sisters at the party?"),
    ("I born in 2008.", "I was born in 2008."),
    ("There was many guests.", "There were many guests."),
]

GP1 = gp1(N, ["my grandmother = she → was born", "they → were born", "the ceremony = it → was", "your grandparents → Were …?",
              "you → were", "ngày cụ thể → on", "the guests → weren’t", "tháng → in"])

GP1B = [
    ("She ", " born in 1962.", "was", "was", "L22-G1"),
    ("Their guests ", " at the ceremony.", "were", "were", "L22-G2"),
    ("", " her school near the river?", "Was", "Was", "L22-G3"),
    ("The invitations ", " not expensive.", "were", "were", "L22-G4"),
    ("Where ", " your grandparents born?", "were", "were", "L22-G5"),
    ("I ", " not at the wedding.", "was", "was", "L22-G6"),
    ("There ", " many guests at the wedding.", "were", "were", ""),
    ("My grandfather was born ", " 3 May 1960.", "on", "on", ""),
]

GP2 = [
    ("where / you / born → <b>(?)</b>", "Where were you born?", "Where were you born"),
    ("my grandmother / born / in 1962 → <b>(+)</b>", "My grandmother was born in 1962.", "My grandmother was born in 1962"),
    ("the ceremony / not / long → <b>(−)</b>", "The ceremony wasn't long.", "The ceremony wasn't long|The ceremony was not long"),
    ("your parents / at the wedding → <b>(?)</b>", "Were your parents at the wedding?", "Were your parents at the wedding"),
    ("there / many guests / at the celebration → <b>(+)</b>", "There were many guests at the celebration.", "There were many guests at the celebration"),
    ("A: Was the bride nervous? → Answer <b>No</b> (short answer).", "No, she wasn't.", "No, she wasn't|No, she was not"),
]

GP3 = [
    ("My parents was at the wedding.", "My parents were at the wedding.", "My parents were at the wedding", "my parents → were"),
    ("Where did you born?", "Where were you born?", "Where were you born", "be born → were you born"),
    ("She were born in 1962.", "She was born in 1962.", "She was born in 1962", "she → was"),
    ("Was your sisters at the party?", "Were your sisters at the party?", "Were your sisters at the party", "your sisters → Were"),
    ("I born in 2008.", "I was born in 2008.", "I was born in 2008", "thiếu was"),
    ("There was many guests.", "There were many guests.", "There were many guests", "many guests → There were"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA22", title="A long time ago", src="../audio/L22_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 29: A Long Time Ago",
    form_title="CHILDHOOD DREAMS", example=("City:", "Washington, D.C."),
    sections=[
        ("At work", [
            ("Anna and Marsha are working ", ".", "outdoors|outside"),
            ("Anna says today was a busy day at ", ".", "work"),
            ("A ", " has a photo of Abraham Lincoln on it.", "bus"),
        ]),
        ("Ford’s Theatre", [
            ("The photo is an ", " for a new show.", "advertisement"),
            ("Ford’s Theatre is a working theater and a ", ".", "museum"),
        ]),
        ("Anna as a child", [
            ("Anna was a tall, ", " child.", "serious"),
            ("She loved to read books about U.S. ", ".", "presidents"),
            ("She wanted to be ", " of the United States.", "President"),
        ]),
        ("Marsha as a child", [
            ("Marsha wanted to be an ", ".", "astronaut"),
            ("She studied the stars and ", ".", "planets"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["Working outdoors is nice", "Today was a busy day at work", "That bus has a photo", "advertisement for Ford’s Theatre",
                                "a working theater and a museum", "I was a tall, serious child", "books about U.S. presidents",
                                "President of the United States", "an astronaut", "stars and planets"], stop="Quiz")

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB22", title="She’s my best friend!", src="../audio/L22_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 38: She’s My Best Friend!",
    qs=[
        ("Penelope is Anna’s best friend from her", ["hometown.", "university.", "first job."], 0),
        ("How does Penelope travel to Washington, D.C.?", ["by plane", "by train", "by bus"], 1),
        ("What does Anna want to drink while they talk?", ["coffee", "juice", "tea"], 2),
        ("Who is Anna’s roommate?", ["Marsha", "Ashley", "Pete"], 0),
        ("What does Anna make at work?", ["a children’s show", "a news programme", "a cooking show"], 0),
        ("Where did Anna and Penelope play when they were little?", ["in a park near their school", "in an old treehouse behind Penelope’s family’s house", "at the railway station"], 1),
        ("What is Penelope’s job?", ["She is a teacher.", "She is a turkey farmer.", "She is a TV presenter."], 1),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["My best friend from my hometown", "Her train arrives in 10 minutes", "a hot cup of tea",
                                "Marsha is the nicest person I know in this city", "children’s show", "old treehouse behind my family’s house",
                                "turkey farmer"])

# ---------------- reading ----------------
P1_TITLE = "Grandmother’s photo album"
P1 = [
    p1_syllabus(N),
    "While we were looking at the photos, my grandmother told us more about her childhood. Her parents were farmers, and her house was always full of cousins. 'We were poor, but we were happy,' she said. My favourite photo was from her first day at school. She was only six, and her bag was bigger than she was! After lunch, my sister wrote names and dates on the back of each photograph, so we can remember these stories in the future.",
]
P1_TFNG = [
    ("The grandmother was born in a big city.", "FALSE"),
    ("The grandmother’s school was far from her childhood home.", "FALSE", "L22-R4 · her school was only five minutes away."),
    ("The grandfather’s wedding suit was too large for him.", "TRUE"),
    ("The wedding ceremony was in a church.", "NOT GIVEN"),
    ("The grandmother’s parents were farmers.", "TRUE"),
    ("The grandmother’s brother was a teacher.", "NOT GIVEN"),
]
P1_SC = [
    ("The grandmother was born in ", ".", "1962", "1962", "L22-R2"),
    ("Her childhood home was beside a ", ".", "river", "river"),
    ("The couple’s honeymoon was only ", " long.", "three days|3 days", "three days", "L22-R3"),
    ("The grandmother still has one of the wedding ", ".", "invitations", "invitations"),
    ("The family is planning a ", " with the whole family.", "lunch", "lunch"),
    ("On her first day at school, the grandmother was only ", ".", "six|6", "six"),
]

P2_TITLE = "The invitation inside the album"
P2 = [
    ("A", "Minh's father will be fifty next month, and Minh wants to give him a special present: a small exhibition of old family photos. There is one problem. Minh does not know the stories behind most of the pictures, so he asks his aunt Lan for help. Lan is his father's younger sister. Minh is seventeen, and he loves photography."),
    ("B", "On Saturday afternoon, they open an old album together. On the first page, there is a photo of two children beside a bicycle. 'That boy is your father,' Lan says. 'He was twelve, and I was nine. We were outside our first home in Hue. Your grandfather was born in that house too.'"),
    ("C", "Inside the album, they also find a folded invitation. It was for Minh's grandparents' wedding in September 1970. Lan explains that the ceremony was on a very rainy day. A kind neighbour lent the couple two large umbrellas, and all the guests walked from the house to the village hall together, laughing and singing."),
    ("D", "Minh records his aunt's stories on his phone. He also calls his grandmother and asks her two questions about the wedding. Then he writes short labels for each photo, with names, places and dates. He puts the invitation in a frame behind glass because the paper is old and thin. The whole project takes him three weekends."),
    ("E", "At the birthday party, Minh puts the photos on a long table. The guests walk around, look at the pictures and tell more stories. His father stands in front of the bicycle photo for a long time. 'I remember that day,' he says quietly. 'The bicycle was new, and I was so proud.' Everyone agrees that it is the best present of the evening."),
]
P2_MATCH = [
    ("the date of a family event", "C"),
    ("a reason for protecting a piece of paper", "D"),
    ("how Minh and Lan are related", "A"),
    ("the father’s feelings about an old photo", "E"),
    ("the ages of two children in a photo", "B"),
]
P2_WORDS = [("A", "labels"), ("B", "frame"), ("C", "bicycle"), ("D", "umbrellas"), ("E", "phone"), ("F", "invitation"), ("G", "album"), ("H", "cake")]
P2_SUMMARY_TITLE = "Minh’s present"
P2_SUMMARY = ("Minh and his aunt looked through an old {18}. In one photo, two children were standing beside a {19}. They also found an {20} for a wedding. "
              "On the rainy wedding day, a neighbour lent the couple two {21}. Minh wrote {22} with names, places and dates for each photo.")
P2_SUMMARY_KEY = {18: "G", 19: "C", 20: "F", 21: "D", 22: "A"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "a record of someone talking about events they remember."),
    ("B", "in 1973."),
    ("C", "put the event in order."),
    ("D", "a different point of view."),
    ("E", "asking for permission before recording."),
    ("F", "the names of all the ships."),
    ("G", "only by historians."),
]
P3_STEMS = [
    ("An oral history is", "A"),
    ("The park’s oral history project began interviewing immigrants", "B"),
    ("A date on a form can help a reader", "C"),
    ("Two people who came to the same place may tell the story from", "D"),
    ("A grandparent can choose which memories to share if you begin by", "E"),
]
P3_MCQ = [
    ("Where is Ellis Island?", ["in New York Harbor", "in Washington, D.C.", "near the Pacific Ocean", "in the middle of a desert"], 0),
    ("According to the National Park Service, how many Ellis Island immigrants has the project interviewed?", ["about 170", "more than 1,700", "exactly 1,973", "more than 17,000"], 1),
    ("According to paragraph D, what can a historian compare a spoken account with?", ["a song", "a photograph or an official document", "a film", "a map of a ship"], 1),
    ("What is the main idea of the passage?", [
        "Photos are always better than spoken memories.",
        "Spoken memories can add details and points of view that photos cannot show.",
        "Ellis Island is closed to visitors.",
        "Only immigrants can record oral histories."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · When were they born? (80–100 words)', h='Task 1 · Months of birth in Class 9C',
    task=task_text('The bar chart below shows the months when the 30 students in Class 9C were born.'),
    chart=dict(kind='bar', title='When the 30 students in Class 9C were born', unit='Number of students, by months of birth', what='students',
               cat_head='Months of birth', cats=['January–March', 'April–June', 'July–September', 'October–December'],
               series=[('Students', [9, 7, 10, 4])], max=12, step=2),
    outline=[
        ('Introduction', 'One or two sentences: what does the chart show? Say how the months are grouped.', 'What does the chart show? Who are the people?',
         ['The bar chart shows when … were born', 'The months are in four groups of three.']),
        ('Overview', 'Start with <b>Overall, …</b> Say which part of the year is big and which is small. No numbers here.', 'What is the main point?',
         ['Overall, most of the students were born in …', 'only a few were born …']),
        ('Details 1<br>Big groups', 'Give the numbers for the two biggest groups. Use <b>were born between … and …</b>.', 'Which months have the most birthdays?',
         ['Ten students were born between July and September', 'nine students were born between …']),
        ('Details 2<br>Small groups', 'Give the numbers for the other two groups.', 'Which group is the smallest?',
         ['Seven students were born between …', 'Only four students were born …', 'so this is the smallest group']),
    ],
    model=[
        'The bar chart shows when the 30 students in Class 9C were born. The months are in four groups of three.',
        'Overall, most of the students were born in the first nine months of the year, and only a few were born at the end of the year.',
        'Ten students were born between July and September, and nine students were born between January and March.',
        'Seven students were born between April and June. Only four students were born between October and December, so this is the smallest group.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Should young people keep family stories? (150–180 words)', h='Task 2 · Keeping family stories',
    task='Some people think that it is important for young people to keep their family’s stories.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do I agree or disagree?',
         ['Some people think that …', 'I strongly agree with this idea', 'for two reasons']),
        ('Body 1', 'Reason 1 + an example from your family.', 'What can a story tell us that a photo can’t?',
         ['Firstly, …', 'understand the past', 'A photo can show …, but …', 'For example, …']),
        ('Body 2', 'Reason 2 + an example.', 'How do stories bring people together?',
         ['Secondly, …', 'older and younger people', 'her childhood', 'look at old photos together']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'Are young people too busy?',
         ['Of course, …', 'busy with school', 'However, …', 'a short recording / names and dates']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'Is it worth the time?',
         ['In conclusion, …', 'worth the time', 'memories that might be forgotten']),
    ],
    model=[
        'Some people think that it is important for young people to keep their family’s stories. I strongly agree with this idea for two reasons.',
        'Firstly, family stories help us understand the past. A photo can show who was at a wedding, but only someone who was there can tell us what happened. For example, my aunt told me that the guests at my grandparents’ wedding walked to the village hall in the rain.',
        'Secondly, sharing stories brings older and younger people together. When I ask my grandmother about her childhood, she is happy to talk, and I learn a lot about her life. We often look at old photos together on Sunday afternoons.',
        'Of course, young people are busy with school and may not have much time. However, keeping stories does not take long. We can make a short recording or write names and dates next to the photos in an album.',
        'In conclusion, I believe keeping family stories is worth the time, because it saves memories that might be forgotten.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('Where were you born?', '· bạn sinh ra ở đâu', 'I was born in … . I grew up in …',
     ['I was born', 'in Can Tho,', 'but I grew up', 'in Ho Chi Minh City.'], 'I was born in Can Tho, but I grew up in Ho Chi Minh City because my parents moved there for work.'),
    ('What was your childhood home like?', '· ngôi nhà thời thơ ấu thế nào', 'It was … . There was / There were …',
     ['It was small', 'but very bright.', 'There was a garden', 'with a mango tree.'], 'It was small but very bright. There was a garden with a mango tree, and there were always chickens in the yard.'),
    ('Who was in your favourite family photo?', '· ai có trong tấm ảnh gia đình bạn thích', 'My grandparents / My cousins were in it. It was taken …',
     ['My grandparents', 'and my cousins', 'were in it.', 'It was taken'], 'My grandparents and my cousins were in it. It was taken at Tet when I was about seven, and we were all wearing new clothes.'),
    ('When was your last family celebration?', '· lần cuối gia đình bạn tổ chức tiệc', 'It was … . It was for …',
     ['It was', 'last month.', 'It was for', "my parents' anniversary."], "It was last month. It was for my parents' wedding anniversary, and all my aunts and uncles were there. We had a big dinner at home."),
    ('Do you keep printed photos or only photos on your phone?', '· giữ ảnh in hay chỉ ảnh trong điện thoại', 'I mostly … . But my … keeps …',
     ['I mostly keep', 'photos on my phone.', 'But my mum keeps', 'a photo album.'], 'I mostly keep photos on my phone. But my mum keeps a big photo album with pictures from her childhood.'),
]
CUE = dict(
    h='Part 2 · Describe a family memory that you know well',
    card='Describe a family memory that you know well.',
    points=['when and where it happened', 'who was there', 'what made it memorable'],
    explain='and explain why you want to remember it.',
    lines=[
        ('When and where', '· khi nào, ở đâu', 'I’d like to talk about … . It was in … at …',
         ["I'd like to talk about", "my uncle's wedding.", 'It was in 2019', "in my grandparents' village."], "I'd like to talk about my uncle's wedding. It was in 2019 in my grandparents' village."),
        ('Who was there', '· những ai có mặt', 'There were … guests. My … were there too.',
         ['There were', 'about two hundred guests.', 'All my cousins', 'were there too.'], 'There were about two hundred guests. All my cousins were there too.'),
        ('Why memorable', '· điều gì đáng nhớ', 'It was memorable because …',
         ['It was memorable', 'because it rained', 'all morning,', 'but everyone was happy.'], 'It was memorable because it rained all morning, but everyone was happy and laughing.'),
        ('Why remember', '· vì sao muốn nhớ', 'I want to remember it because …',
         ['I want to remember it', 'because it was', 'the last time', 'my whole family was together.'], 'I want to remember it because it was the last time my whole family was together in one place.'),
    ],
    model='I’d like to talk about my uncle’s wedding, which was in 2019 in my grandparents’ village near Hue. I was thirteen years old at the time. There were about two hundred guests, and all my cousins were there, so the house was very noisy and full of laughter. The bride was a teacher from a nearby town, and she looked beautiful in a red áo dài. The groom, my uncle, was so nervous that he forgot some words in his speech. What made the day memorable was the weather. It rained all morning, and the ceremony was almost in the water! But nobody was angry. Everyone was singing and helping each other. I want to remember that day because it was the last time my whole family was together in one place. My grandfather died two years later, and there are many photos of him smiling at the wedding.',
)
SP3 = [
    ('Why do people keep photographs?', '· vì sao người ta giữ ảnh', 'I think people keep photos because … . For example, …',
     ['I think people keep photos', 'because they want', 'to remember', 'special moments.'], 'I think people keep photos because they want to remember special moments. For example, wedding photos help a couple remember their happiest day. Photos also show children what their parents and grandparents looked like when they were young.'),
    ('How can a spoken story help us understand an old photo?', '· câu chuyện kể giúp hiểu bức ảnh cũ thế nào', 'A story can tell us … . A photo can’t show …',
     ['A story can tell us', 'what people felt.', "A photo can't show", 'the rain or the jokes.'], "A story can tell us what people felt and what happened before and after the photo. A photo can't show the rain, the noise or the jokes. For example, my grandmother's stories make our old wedding photo feel alive."),
    ('Which family memories would you like to pass on to your children?', '· bạn muốn truyền lại kỷ niệm nào cho con cháu', 'I’d like to pass on … because …',
     ["I'd like to pass on", 'stories about', "my grandparents' childhood", 'because life was very different.'], "I'd like to pass on stories about my grandparents' childhood because life was very different then, and I don't want those stories to disappear. For example, my grandfather walked five kilometres to school every day. I think my children will find that amazing."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("Today is my <B>. I'm sixteen, and my friends are having a party for me.", ["birthday", "funeral", "honeymoon", "wedding"]),
    ("My grandfather <B> in 1950. His seventieth birthday was in 2020.", ["was born", "died", "got married", "grew up"], "be born = được sinh ra (was born)"),
    ("My uncle isn't married. He's still <B>, and he lives alone.", ["single", "married", "born", "groom"]),
    ("My parents are <B>. They have two children.", ["married", "single", "born", "dead"]),
    ("My cousin's <B> was last Saturday. The bride's white dress was beautiful.", ["wedding", "funeral", "birthday", "honeymoon"]),
    ("The <B> was beautiful in her long white dress, and everyone smiled at her.", ["bride", "groom", "guest", "couple"]),
    ("The <B> was very nervous before the wedding, but he was very handsome in his new suit.", ["groom", "bride", "guest", "couple"]),
    ("After the wedding, the couple were in Phu Quoc for a week. It was their <B>.", ["honeymoon", "funeral", "birthday", "childhood"]),
    ("My great-grandmother <B> in 2015, when she was ninety-five years old.", ["died", "was born", "grew up", "got married"], "die = qua đời (died)"),
    ("There were a lot of people at my great-grandmother's <B>. Everyone was very sad.", ["funeral", "wedding", "honeymoon", "birthday"]),
    ("My <B> in the countryside was very happy. When I was a small child, I was always outside with my cousins.", ["childhood", "memory", "ceremony", "anniversary"], None, "V1"),
    ("I have a lovely <B> of my first day at school: my mum was with me at the gate.", ["memory", "ceremony", "invitation", "honeymoon"], None, "V2"),
    ("The wedding <B> was at ten in the morning, and the party was in the evening.", ["ceremony", "childhood", "memory", "invitation"], None, "V3"),
    ("There was a big <B> in our village when the new school was ready. There was music, food and dancing.", ["celebration", "funeral", "memory", "childhood"], None, "V4"),
    ("Today is my parents' twentieth wedding <B>. Their wedding was on this day in 2006.", ["anniversary", "birthday", "ceremony", "celebration"], None, "V5"),
    ("There were two hundred <B> at the wedding, so the restaurant was very busy.", ["guests", "brides", "couples", "memories"], "guest = khách mời (guests)"),
    ("This <B> to their wedding says: \"Saturday 12 May, 6 p.m., Rose Restaurant.\"", ["invitation", "anniversary", "memory", "ceremony"]),
    ("Lan and Minh are a lovely <B>. They were classmates at university, and now they are married.", ["couple", "guest", "bride", "groom"]),
    ("I was born in Hanoi, but I <B> in Da Nang: I was there from age two to eighteen.", ["grew up", "was born", "died", "got married"], "grow up = lớn lên (grew up)"),
    ("Grandma keeps all our old family pictures in a big <B>.", ["photo album", "invitation", "ceremony", "honeymoon"]),
]

TEST_G = [
    ("She <B> born in 1962.", ["was", "were", "is", "did"], "was born (she → was)", "G1"),
    ("Their guests <B> at the ceremony.", ["were", "was", "is", "did"], "guests (số nhiều) → were", "G2"),
    ("<B> her school near the river? — Yes, it was.", ["Was", "Were", "Did", "Does"], "her school (số ít) → Was …?", "G3"),
    ("The invitations <B> not expensive.", ["were", "was", "did", "are be"], "invitations (số nhiều) → were not", "G4"),
    ("Where <B> your grandparents born?", ["were", "was", "did", "are"], "grandparents (số nhiều) → were born", "G5"),
    ("I <B> not at the wedding. I was ill.", ["was", "were", "did", "am"], "I → was not", "G6"),
    ("When <B> you born? — In 2010.", ["were", "was", "did", "are"], "you → were born"),
    ("I <B> born in Hai Phong.", ["was", "were", "am", "did"], "I → was born"),
    ("My parents <B> very young at their wedding.", ["were", "was", "are", "did"], "my parents → were"),
    ("<B> the wedding nice? — Yes, it was wonderful.", ["Was", "Were", "Did", "Is"], "the wedding → Was …?"),
    ("Were you at the party last night? — No, I <B>.", ["wasn't", "weren't", "didn't", "not"], "Were you …? → No, I wasn't."),
    ("Was your grandmother a teacher? — Yes, she <B>.", ["was", "were", "did", "is"], "Was she …? → Yes, she was."),
    ("There <B> a lot of food at the celebration.", ["was", "were", "is", "did"], "food (không đếm được) → there was"),
    ("There <B> about a hundred guests at the wedding.", ["were", "was", "are", "did"], "guests (số nhiều) → there were"),
    ("My grandfather was born <B> 1948.", ["in", "on", "at", "since"], "in + năm"),
    ("I was born <B> 5th March.", ["on", "in", "at", "from"], "on + ngày tháng"),
    ("The weather <B> terrible on their wedding day. It rained all day.", ["was", "were", "did", "is"], "the weather → was"),
    ("Where <B> you yesterday afternoon? — At my aunt's house.", ["were", "was", "did", "are"], "you → were (yesterday)"),
    ("My brother and I <B> born in the same hospital.", ["were", "was", "are", "did"], "my brother and I = we → were"),
    ("Why <B> she sad at the party? — Because her boyfriend wasn't there.", ["was", "were", "did", "is"], "she → was"),
]
