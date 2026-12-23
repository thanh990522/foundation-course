# -*- coding: utf-8 -*-
"""Lesson 20 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 20.
Listening: VOA LLE Lesson 35 + Lesson 36 transcripts (voa/20_p1.txt, 20_p2.txt). Passage 3 kept from the draft (ENERGY STAR)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 20
LESSON = dict(
    num="20", file="Lesson20_Household_Chores_and_Everyday_Verbs.html",
    title="Household Chores & Everyday Verbs", h1="Household chores", h1sub="Make the bed, then put your clothes away.",
    src="Lesson 20 · A1 → A2 · V38, V40, V41, V46 · G56, G57, G107, G108", icons="🧹🍽️🛏️🧺🗑️☕",
    nav_vocab="🧹", prev="19", vocab_tag="Chores · everyday verbs · 20 words + extras",
    vocab_title="Household chores & everyday verbs · 20 lesson words + extras",
    grammar_tag="do / make / have · phrasal verbs + object",
    g1_label="do / make / have", g1_title="1 · do / make / have · phrasal verbs: Turn it off!",
    sp1_label="Part 1 · jobs at home", sp1_h3="Part 1 · Jobs at home", main="#4f7a5a",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "chọn 1 trong 2 → Which", "hỏi cách thức → How", "she → does", "Does + V nguyên mẫu", "my brother = he → doesn’t",
    "full là tính từ → Is", "attachment = tệp đính kèm", "download = tải xuống", "charger = bộ sạc", "notification = thông báo"])

VOCAB = [
    ("1 · do · make · have", [
        ("do the washing", "/ˌduː ðə ˈwɒʃɪŋ/", "giặt giũ", "wash clothes and other things made of cloth", "I do the washing on Sundays.", "🧺"),
        ("do homework", "/ˌduː ˈhəʊmwɜːk/", "làm bài tập về nhà", "complete schoolwork at home", "I do my homework after dinner.", "📚"),
        ("do the shopping", "/ˌduː ðə ˈʃɒpɪŋ/", "đi chợ, mua sắm đồ dùng", "buy food and other things you need for the home", "Marsha is cooking, and Anna is doing the shopping.", "🛒"),
        ("make a mistake", "/ˌmeɪk ə mɪˈsteɪk/", "mắc lỗi", "do something wrong without wanting to", "It is normal to make a mistake.", "❌"),
        ("make coffee", "/ˌmeɪk ˈkɒfi/", "pha cà phê", "prepare coffee to drink", "Dad makes coffee before breakfast.", "☕"),
        ("have a shower", "/ˌhæv ə ˈʃaʊə/", "tắm vòi sen", "wash your body under running water", "I have a shower in the morning.", "🚿"),
        ("have a rest", "/ˌhæv ə ˈrest/", "nghỉ ngơi", "stop working for a short time", "Sit down and have a rest.", "🛋️"),
    ]),
    ("2 · Phrasal verbs · cụm động từ", [
        ("get up", "/ˌɡet ˈʌp/", "thức dậy, ra khỏi giường", "leave your bed after sleeping", "We get up at seven.", "⏰"),
        ("put on", "/ˌpʊt ˈɒn/", "mặc vào", "place a piece of clothing on your body", "Put on your jacket before you leave.", "🧥"),
        ("turn off", "/ˌtɜːn ˈɒf/", "tắt", "stop a machine, light or other device", "Turn off the television, please.", "📴"),
        ("switch on", "/ˌswɪtʃ ˈɒn/", "bật", "start a light or an electrical device", "Switch on the light when you go in.", "💡"),
        ("pick up", "/ˌpɪk ˈʌp/", "nhặt lên", "lift something from the floor or a table", "Pick up the books from the floor.", "🤏"),
    ]),
    ("3 · In the kitchen · trong bếp", [
        ("wash the dishes", "/ˌwɒʃ ðə ˈdɪʃɪz/", "rửa bát", "clean plates, cups and bowls after a meal", "I wash the dishes while my brother dries them.", "🍽️"),
        ("set the table", "/ˌset ðə ˈteɪbl/", "dọn bàn ăn (bày bát đĩa)", "put plates, forks and glasses on a table for a meal", "We set the table for four people.", "🍴"),
        ("clear the table", "/ˌklɪə ðə ˈteɪbl/", "dọn bàn sau bữa ăn", "take the plates and food off a table after a meal", "After dinner, my sister clears the table.", "🧽"),
        ("take out the rubbish", "/ˌteɪk aʊt ðə ˈrʌbɪʃ/", "đổ rác", "carry the waste outside for collection", "Who takes out the rubbish on Mondays?", "🗑️"),
    ]),
    ("4 · Cleaning · dọn dẹp", [
        ("chore", "/tʃɔː/", "việc nhà", "a job that you do regularly at home", "Washing the dishes is my least favourite chore.", "📋"),
        ("sweep the floor", "/ˌswiːp ðə ˈflɔː/", "quét sàn", "remove dirt from the floor with a broom", "Please sweep the floor before you mop it.", "🧹"),
        ("mop the floor", "/ˌmɒp ðə ˈflɔː/", "lau sàn", "clean the floor with a wet mop", "I mop the floor after lunch.", "🪣"),
    ]),
    ("5 · Tidying · sắp xếp gọn gàng", [
        ("tidy up", "/ˌtaɪdi ˈʌp/", "dọn cho gọn", "make a place neat by putting things where they belong", "We tidy up the living room together.", "🧸"),
        ("make the bed", "/ˌmeɪk ðə ˈbed/", "dọn giường", "arrange the sheets and covers on a bed", "I make the bed as soon as I get up.", "🛏️"),
        ("hang up clothes", "/ˌhæŋ ʌp ˈkləʊðz/", "treo quần áo", "put clothes on a hook, line or hanger", "I hang up clothes to dry.", "👔"),
        ("put away", "/ˌpʊt əˈweɪ/", "cất đi", "put something back in its usual place", "Put away the clean plates.", "📦"),
    ]),
]

MATCH = {
    "left": ["sweep the floor", "mop the floor", "wash the dishes", "take out the rubbish", "make the bed", "set the table", "hang up clothes", "put away", "switch on", "pick up"],
    "right": [
        ("a", "put plates, forks and glasses on a table for a meal"),
        ("b", "lift something from the floor or a table"),
        ("c", "remove dirt from the floor with a broom"),
        ("d", "put something back in its usual place"),
        ("e", "carry the waste outside for collection"),
        ("f", "clean the floor with a wet mop"),
        ("g", "start a light or an electrical device"),
        ("h", "clean plates, cups and bowls after a meal"),
        ("i", "put clothes on a hook, line or hanger"),
        ("j", "arrange the sheets and covers on a bed"),
    ],
    "key": {"1": "c", "2": "f", "3": "h", "4": "e", "5": "j", "6": "a", "7": "i", "8": "d", "9": "g", "10": "b"},
}

SPELL = [
    ("quét sàn", "sweep the floor", "L20-V1"), ("lau sàn", "mop the floor", "L20-V2"), ("rửa bát", "wash the dishes", "L20-V3"),
    ("đổ rác", "take out the rubbish", "L20-V4"), ("dọn giường", "make the bed", "L20-V5"),
    ("dọn bàn ăn", "set the table", ""), ("cất đi", "put away", ""), ("bật", "switch on", ""), ("việc nhà", "chore", ""), ("dọn cho gọn", "tidy up", ""),
]

BANK = {
    "words": ["do the washing", "make coffee", "have a shower", "get up", "put on", "turn off", "tidy up", "set the table", "hang up clothes", "pick up"],
    "items": [
        ("Our washing machine is new, so it's easy to ", ".", "do the washing"),
        ("Mum always wants to ", " before she reads the news.", "make coffee"),
        ("After football, I'm hot and dirty, so I ", ".", "have a shower"),
        ("On school days, I ", " at six o'clock.", "get up"),
        ("It's raining. ", " your raincoat before you go out.", "put on"),
        ("Please ", " the lights when you leave the room.", "turn off"),
        ("Your room is a mess! Please ", " before dinner.", "tidy up"),
        ("Dinner is ready. Can you ", "? We need four plates.", "set the table"),
        ("After the washing machine stops, I ", " in the sun to dry.", "hang up clothes"),
        ("There are toys everywhere. Please ", " the toys and put them in the box.", "pick up"),
    ],
}

GRAMMAR = [
    ("do · make · have", ["Động từ", "Thường đi với", "Ví dụ"], [
        ["<b>do</b>", "công việc, nhiệm vụ, việc nhà", "[[do]] the washing · [[do]] homework · [[do]] the shopping · [[do]] the dishes"],
        ["<b>make</b>", "tạo ra thứ gì đó; một số cụm cố định", "[[make]] coffee · [[make]] dinner · [[make]] the bed · [[make]] a mistake"],
        ["<b>have</b>", "hoạt động, ăn uống, nghỉ ngơi", "[[have]] a shower · [[have]] a rest · [[have]] breakfast · [[have]] a break"],
    ], "Học theo <b>cụm</b>: <i>make the bed</i> (dọn giường) nhưng <i>do the washing</i> (giặt giũ). Không nói <i>make homework</i>, <i>do a shower</i>."),
    ("Cụm động từ + danh từ", ["Vị trí", "Cấu trúc", "Ví dụ"], [
        ["Danh từ sau tiểu từ", "V + tiểu từ + <b>danh từ</b>", "Put away [[your toys]]. · Turn off [[the TV]]. · Pick up [[the books]]."],
        ["Danh từ giữa", "V + <b>danh từ</b> + tiểu từ", "Put [[your toys]] away. · Turn [[the TV]] off. · Pick [[the books]] up."],
        ["Không có tân ngữ", "get up · tidy up (có thể đứng một mình)", "I [[get up]] at six. · Let’s [[tidy up]]!"],
    ], "Với danh từ, hai cách đều đúng: <i>Take out the rubbish</i> = <i>Take the rubbish out</i>."),
    ("Cụm động từ + đại từ (it / them)", ["Đại từ", "Cấu trúc", "Ví dụ"], [
        ["<b>it</b> (một vật)", "V + <b>it</b> + tiểu từ", "The TV is on. Turn [[it]] off. · Your coat is here. Put [[it]] on."],
        ["<b>them</b> (nhiều vật)", "V + <b>them</b> + tiểu từ", "The plates are dry. Put [[them]] away. · Pick [[them]] up."],
        ["Sai", "<s>V + tiểu từ + it / them</s>", "<s>Turn off it.</s> · <s>Put away them.</s>"],
    ], "Đại từ <b>it / them</b> luôn đứng <b>giữa</b> động từ và tiểu từ."),
    ("Câu hướng dẫn (mệnh lệnh)", ["Mục đích", "Cấu trúc", "Ví dụ"], [
        ["Bảo ai làm gì", "V nguyên mẫu (+ please)", "[[Sweep]] the floor, please. · [[Put]] the plates away."],
        ["Bảo ai đừng làm", "Don’t + V", "[[Don’t forget]] to take out the rubbish."],
        ["Thứ tự các bước", "First, … Then, … After that, … Finally, …", "[[First]], sweep the floor. [[Then]], mop it. [[Finally]], put the mop away."],
    ], "Dùng các từ <b>First, Then, After that, Finally</b> để viết 6–8 câu hướng dẫn rõ ràng."),
]
ERRORS = [
    ("I make my homework every day.", "I do my homework every day."),
    ("I do a shower after football.", "I have a shower after football."),
    ("The radio is too loud. Turn off it.", "The radio is too loud. Turn it off."),
    ("Put away them after you wash the dishes.", "Put them away after you wash the dishes."),
    ("Please do the bed.", "Please make the bed."),
    ("Can you make the shopping?", "Can you do the shopping?"),
]

GP1 = gp1(N, ["do the washing (việc nhà)", "make the bed", "have a rest", "make a mistake", "do homework",
              "đại từ it đứng giữa: turn it off", "plates = them → Put them away", "keys = them → Pick them up"])

GP1B = [
    ("I ", " my bed every morning. (do / make)", "make", "make", "L20-G1"),
    ("We ", " the washing. (do / make)", "do", "do", "L20-G2"),
    ("Dad ", " coffee. (does / makes)", "makes", "makes", "L20-G3"),
    ("Turn ", " off. (it / its)", "it", "it", "L20-G4"),
    ("Put the toys ", ". (away / at)", "away", "away", "L20-G5"),
    ("We ", " a rest after lunch. (have / make)", "have", "have", "L20-G6"),
    ("Your coat is on the floor. Pick ", " up. (it / them)", "it", "it", ""),
    ("The lights are still on. Please turn ", " off. (it / them)", "them", "them", ""),
]

GP2 = [
    ("I / do / the washing / on Sundays → <b>(+)</b>", "I do the washing on Sundays.", "I do the washing on Sundays"),
    ("the TV (= it) / turn off → <b>(mệnh lệnh, dùng it)</b>", "Turn it off.", "Turn it off|Please turn it off|Turn it off please"),
    ("your toys (= them) / put away → <b>(mệnh lệnh, dùng them)</b>", "Put them away.", "Put them away|Please put them away|Put them away please"),
    ("my brother / not / make / his bed → <b>(−)</b>", "My brother doesn't make his bed.", "My brother doesn't make his bed|My brother does not make his bed"),
    ("we / have / a rest / after lunch → <b>(+)</b>", "We have a rest after lunch.", "We have a rest after lunch"),
    ("who / take out / the rubbish / on Mondays → <b>(?)</b>", "Who takes out the rubbish on Mondays?", "Who takes out the rubbish on Mondays|Who takes the rubbish out on Mondays"),
]

GP3 = [
    ("I make my homework every day.", "I do my homework every day.", "I do my homework every day", "do homework"),
    ("I do a shower after football.", "I have a shower after football.", "I have a shower after football", "have a shower"),
    ("The radio is too loud. Turn off it.", "The radio is too loud. Turn it off.", "The radio is too loud. Turn it off|Turn it off", "it đứng giữa: turn it off"),
    ("Put away them after you wash the dishes.", "Put them away after you wash the dishes.", "Put them away after you wash the dishes", "them đứng giữa: put them away"),
    ("Please do the bed.", "Please make the bed.", "Please make the bed|Make the bed please|Make the bed", "make the bed"),
    ("Can you make the shopping?", "Can you do the shopping?", "Can you do the shopping", "do the shopping"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA20", title="Let’s make dinner!", src="../audio/L20_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 35: Let’s Make Dinner!",
    form_title="DINNER FOR FRIENDS · SHOPPING", example=("Who is cooking:", "Marsha"),
    sections=[
        ("The plan", [
            ("Anna is doing the ", ".", "shopping"),
            ("Marsha says, “Do not spend too much ", " shopping.”", "time"),
            ("Anna says she did not spend too much ", ".", "money"),
        ]),
        ("What Anna bought", [
            ("a bunch of ", "", "bananas"),
            ("a box of pancake ", "", "mix"),
            ("a bag of ", "", "coffee"),
            ("two ", " of bread", "loaves"),
        ]),
        ("The problem", [
            ("Anna took the shopping list for ", ".", "breakfast"),
            ("The shopping list for dinner is on the ", ".", "floor"),
            ("The guests arrive in ", " minutes.", "30|thirty"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["I am doing the shopping", "do not spend too much time shopping", "I did not spend too much money", "a bunch of bananas",
                                "a box of pancake mix", "a bag of coffee", "two loaves of bread", "the shopping list for breakfast", "on the floor",
                                "They arrive in 30 minutes"], stop="The story continues")

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB20", title="I can fix this!", src="../audio/L20_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 36: I Can Fix This!",
    qs=[
        ("What does Anna ask Marsha to hand her first?", ["bread", "bananas", "flour"], 2),
        ("Where did Anna put the flour?", ["in the refrigerator", "on the counter", "under the sink"], 0),
        ("What is in the cabinet under the sink?", ["coffee", "plates", "eggs"], 2),
        ("Which room does Anna ask Marsha to clean?", ["the bathroom", "the living room", "the bedroom"], 1),
        ("Who makes the dinner?", ["Anna", "Marsha", "one of the guests"], 0),
        ("What does Anna make?", ["rice and soup", "peanut-butter-banana pancakes", "a chicken salad"], 1),
        ("Who answers the door when the guests arrive?", ["Marsha", "Anna", "nobody"], 0),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["please hand me the flour", "I put the flour inside the refrigerator", "The eggs are inside the cabinet under the sink",
                                "You clean the living room", "I will make dinner", "peanut-butter-banana pancakes", "I’ll answer the door"])

# ---------------- reading ----------------
P1_TITLE = "Sharing jobs at home"
P1 = [
    p1_syllabus(N),
    "Last month, we made a small change. Every Sunday evening, we move our names on the list, so each person gets a different job the next week. At first, my brother was not happy because it was his turn to wash the dishes every night. Then he saw that the next week he only had to set the table. Now nobody complains, and Dad says the house has never been so clean.",
]
P1_TFNG = [
    ("The writer makes the bed before breakfast.", "TRUE"),
    ("Dad sets the table while the writer’s brother makes coffee.", "FALSE"),
    ("One person does all the cleaning.", "FALSE", "L20-R4 · Nobody has to do everything alone."),
    ("The family has a dishwasher.", "NOT GIVEN"),
    ("The writer’s brother sometimes forgets to switch off the television.", "TRUE"),
    ("After the cleaning, the family usually goes to a restaurant.", "NOT GIVEN"),
]
P1_SC = [
    ("The list of jobs is on the ", ".", "fridge|the fridge", "fridge", "L20-R2"),
    ("After Mum sweeps the floor, the writer ", " it.", "mops", "mops", "L20-R3"),
    ("The brother picks up the toys in the ", ".", "living room", "living room"),
    ("Dad takes out the rubbish and hangs up the ", ".", "clean clothes|clothes", "clean clothes"),
    ("The family usually finishes the cleaning before ", ".", "lunch", "lunch"),
    ("Every Sunday evening, the family moves their ", " on the list.", "names", "names"),
]

P2_TITLE = "A chore chart for three flatmates"
P2 = [
    ("A", "Mia, Ali and Jo are university students, and they share a small flat near the city centre. Mia studies medicine, Ali studies music, and Jo studies business, so they are all very busy. When they moved in last September, they did not make a plan. They did the household jobs whenever they remembered them, and that was not very often."),
    ("B", "Soon there were problems. One week, nobody took out the rubbish for four days, and the kitchen smelled terrible. The next week, Mia washed the dishes every night because she hated the dirty plates in the sink. She felt unhappy about doing the same job alone, and she told the others."),
    ("C", "So the flatmates made a chore chart with three columns: 'floors', 'dishes' and 'rubbish'. They drew it by hand on a big piece of paper. Every Sunday, they move their names one column to the right. This week, Mia sweeps and mops the floor, Ali washes the dishes, and Jo takes out the rubbish. Each person still makes their own bed and puts their own clothes away."),
    ("D", "The chart is not a strict rule. If someone is busy or away, they ask a flatmate to swap a job. Yesterday, Jo had a late class, so Mia offered to take out the rubbish. In return, Jo will mop the floor on Friday. 'It's fair, and it's easy to change,' says Ali."),
    ("E", "The flatmates keep the chart on the wall next to the fridge, so everyone sees it at breakfast. They also have a short meeting every Sunday evening. They have a cup of tea, talk about the next week and fix small problems before a job is forgotten. 'We argue much less now,' says Jo. 'And the flat looks great.'"),
]
P2_MATCH = [
    ("an offer to help a busy flatmate", "D"),
    ("where the chart is kept", "E"),
    ("jobs that each person does for themselves", "C"),
    ("a bad smell in the flat", "B"),
    ("when the students started living together", "A"),
]
P2_WORDS = [("A", "swap"), ("B", "bed"), ("C", "Sunday"), ("D", "fridge"), ("E", "dishes"), ("F", "Friday"), ("G", "rubbish"), ("H", "clean")]
P2_SUMMARY_TITLE = "The chore chart"
P2_SUMMARY = ("At first, the flatmates had no plan, and one week nobody took out the {18}. Now they use a chart, and every {19} they move their names. "
              "If someone is busy, they can {20} a job with a flatmate. Jo will mop the floor on {21} because Mia helped with the rubbish. "
              "The chart is on the wall next to the {22}.")
P2_SUMMARY_KEY = {18: "G", 19: "C", 20: "A", 21: "F", 22: "D"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "scrape pieces of food off the plates."),
    ("B", "a full load."),
    ("C", "the instructions for the machine you use."),
    ("D", "sets the table."),
    ("E", "remember what to do."),
    ("F", "wash every plate by hand first."),
    ("G", "buy a new dishwasher every year."),
]
P3_STEMS = [
    ("Before plates go into the dishwasher, you should", "A"),
    ("Whenever possible, run the machine when it has", "B"),
    ("It is also helpful to look at", "C"),
    ("In the family routine, one person", "D"),
    ("A short list near the sink can help new flatmates", "E"),
]
P3_MCQ = [
    ("Who publishes advice on choosing and using dishwashers?", ["ENERGY STAR", "a large family", "a group of flatmates", "a kitchen shop"], 0),
    ("According to paragraph B, if dishes are going straight into the machine, you generally do not need to", ["scrape them", "rinse them under the tap first", "clear the table", "use a bin"], 1),
    ("According to paragraph C, how can one cycle wash dishes from several meals?", ["by using very hot water", "by adding dishes during the day until the racks are full", "by washing the cups by hand", "by starting the machine after breakfast"], 1),
    ("What is the main idea of the passage?", [
        "A dishwasher is always better than a sink.",
        "A clear routine helps people do the dish job well and use water and energy sensibly.",
        "Families should not share kitchen jobs.",
        "Rinsing plates is the most important step."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Housework that students do (80–100 words)', h='Task 1 · Which chores do they do?',
    task=task_text('The bar chart below shows the household chores that 30 students do at home. The students could choose more than one answer.'),
    chart=dict(kind='bar', title='Household chores that 30 students do at home', unit='Number of students (one student can choose more than one chore)',
               what='students', cat_head='Chore', cats=['Make the bed', 'Wash the dishes', 'Take out the rubbish', 'Sweep the floor', 'Do the washing'],
               series=[('Students', [22, 18, 15, 9, 6])], max=25, step=5),
    outline=[
        ('Introduction', 'One or two sentences: what does the chart show? Say that students could choose more than one answer.', 'What does the chart show? Who answered?',
         ['The bar chart shows which household chores …', 'The students could choose more than one answer.']),
        ('Overview', 'Start with <b>Overall, …</b> Say the most common and the least common chore. No numbers here.', 'What is the main point?',
         ['Overall, making the bed is the most common chore', '… is the least common']),
        ('Details 1<br>Common chores', 'Give the numbers for the top three chores. Use <b>make / do / wash</b> correctly.', 'How many students make their bed?',
         ['Twenty-two of the 30 students make their bed', 'eighteen students wash the dishes', 'Half of the class takes out the rubbish.']),
        ('Details 2<br>Less common chores', 'Give the other numbers and finish with one comment.', 'Which chores do only a few students do?',
         ['Only nine students sweep the floor', 'just six students do the washing', 'so … is not a common chore']),
    ],
    model=[
        'The bar chart shows which household chores 30 students do at home. The students could choose more than one answer.',
        'Overall, making the bed is the most common chore, and doing the washing is the least common.',
        'Twenty-two of the 30 students make their bed, and eighteen students wash the dishes. Half of the class takes out the rubbish.',
        'Only nine students sweep the floor, and just six students do the washing for their families. So, the washing is not a common chore for these students.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Should everyone share the chores? (150–180 words)', h='Task 2 · Sharing the housework',
    task='Some people think that everyone in a household should share the chores.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Should everyone help? Do they need to do the same jobs?',
         ['Some people think that …', 'I completely agree, although …', 'the same jobs']),
        ('Body 1', 'Reason 1 + an example from your family.', 'Who does what in my home? What is the result?',
         ['Firstly, …', 'saves time', 'sets the table / washes the dishes', 'As a result, …']),
        ('Body 2', 'Reason 2 + an example.', 'What do children learn when they help?',
         ['Secondly, …', 'useful skills', 'make their beds / do the washing', 'look after themselves']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'Exams? Young children? A chart on the fridge?',
         ['Of course, …', 'less time than others', 'fewer jobs that week', 'However, a chart on the fridge …']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What is the best plan?',
         ['In conclusion, …', 'do part of the housework', 'time to rest']),
    ],
    model=[
        'Some people think that everyone in a household should share the chores. I completely agree, although people do not always need to do the same jobs.',
        'Firstly, sharing the work saves time. In my family, one person sets the table and another person washes the dishes. If my brother sweeps the floor, I can mop it afterwards. As a result, we finish much earlier than when one person does every job.',
        'Secondly, doing chores teaches children useful skills. When young people make their beds, do the washing or put their things away, they learn how to look after themselves. These skills are important when they live alone in the future.',
        'Of course, some people have less time than others. For example, a student with an exam may need fewer jobs that week. However, a simple chart on the fridge can help families share the work fairly.',
        'In conclusion, I believe everyone should do part of the housework, so that everyone also has time to rest.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('What do you do before breakfast?', '· bạn làm gì trước bữa sáng', 'First, I … . Then I …',
     ['First, I get up', 'and make my bed.', 'Then I have a shower', 'and put on'], 'First, I get up and make my bed. Then I have a shower and put on my school uniform. After that, I have breakfast with my family.'),
    ('Which household job is easy for you?', '· việc nhà nào dễ với bạn', '… is easy for me because …',
     ['Setting the table', 'is easy for me', 'because it only takes', 'two minutes.'], 'Setting the table is easy for me because it only takes two minutes. I just put the bowls and chopsticks on the table.'),
    ('Who usually does the washing in your home?', '· ai thường giặt giũ ở nhà bạn', 'My … usually does the washing. I help by …',
     ['My mother', 'usually does the washing.', 'I help by', 'hanging up the clothes.'], 'My mother usually does the washing. I help by hanging up the clothes to dry on the balcony, and later I fold them and put them away.'),
    ('How often do you tidy up your room?', '· bao lâu bạn dọn phòng một lần', 'I tidy it up … . I always / never …',
     ['I tidy it up', 'every weekend.', 'I always put', 'my books away.'], 'I tidy it up every weekend. I always put my books away and pick up my clothes from the floor.'),
    ('Which chore would you like to share with someone?', '· bạn muốn chia sẻ việc nhà nào', 'I’d like to share … because …',
     ["I'd like to share", 'washing the dishes', 'because it takes', 'a long time.'], "I'd like to share washing the dishes because it takes a long time. One person can wash, and another can dry."),
]
CUE = dict(
    h='Part 2 · Describe how you share a household job',
    card='Describe a household job that you share with someone.',
    points=['which job it is', 'who does it with you', 'what steps you follow'],
    explain='and explain how you feel about sharing this job.',
    lines=[
        ('Which job', '· việc gì', 'I’d like to talk about … . We do it …',
         ["I'd like to talk about", 'cleaning the house.', 'We do it', 'every Saturday morning.'], "I'd like to talk about cleaning the house. We do it every Saturday morning."),
        ('Who', '· làm cùng ai', 'I do it with … . My … usually …',
         ['I do it with', 'my mum and my brother.', 'My mum usually', 'sweeps the floor.'], 'I do it with my mum and my brother. My mum usually sweeps the floor.'),
        ('Steps', '· các bước', 'First, … . Then, … . Finally, …',
         ['First, we tidy up.', 'Then, Mum sweeps', 'and I mop the floor.', 'Finally,'], 'First, we tidy up. Then, Mum sweeps and I mop the floor. Finally, my brother takes out the rubbish.'),
        ('Feelings', '· cảm nhận', 'I feel … because …',
         ['I feel happy', 'because we finish', 'quickly', 'and then have a rest.'], 'I feel happy because we finish quickly and then have a rest together.'),
    ],
    model='I’d like to talk about cleaning the house, which is a job I share with my mum and my younger brother every Saturday morning. We start at about eight o’clock, after breakfast. First, we all tidy up. My brother picks up his toys and puts them away, and I hang up the clothes that are on the chairs. Then my mum sweeps the floor, and I mop it afterwards. While the floor is drying, my brother takes out the rubbish and I wash the dishes from breakfast. Finally, Mum makes coffee for herself and juice for us. The whole job takes about an hour and a half. I really like sharing this job because it is much quicker when three people work together. It is also more fun, because we talk and listen to music. When we finish, we have a rest and the house looks great.',
)
SP3 = [
    ('What makes a chore chart fair?', '· thế nào là bảng chia việc công bằng', 'I think a fair chart … . For example, …',
     ['I think a fair chart', 'gives everyone', 'different jobs', 'every week.'], 'I think a fair chart gives everyone different jobs every week. For example, nobody should wash the dishes every night. The chart should also think about time, so a person with a lot of homework can do a short job that week.'),
    ('Which jobs can young children help with?', '· trẻ nhỏ có thể giúp việc gì', 'Young children can … . But they shouldn’t …',
     ['Young children can', 'put their toys away', 'and set the table.', "But they shouldn't"], "Young children can put their toys away and set the table. But they shouldn't use hot water or sharp knives. For example, my little sister is five, and she helps me water the plants and fold small towels. She is very proud when she finishes."),
    ('How can flatmates deal with a job that nobody likes?', '· bạn cùng phòng xử lý việc không ai thích thế nào', 'In my opinion, they should … . This way …',
     ['In my opinion,', 'they should', 'take turns', 'every week.'], 'In my opinion, they should take turns every week. This way, nobody has to do the worst job all the time. For example, cleaning the bathroom is not popular, so one flatmate can do it this week and another can do it next week.'),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("Mum puts our dirty clothes in the machine every Saturday. She <B> at the weekend.", ["does the washing", "makes a mistake", "has a rest", "tidies up"], "do the washing = giặt giũ"),
    ("After dinner, I go to my room and <B>. I have maths and English exercises tonight.", ["do homework", "do the washing", "make coffee", "have a shower"]),
    ("I wrote \"I goed\" in my test. That's wrong; I <B>. It should be \"I went\".", ["made a mistake", "made coffee", "did homework", "had a rest"], "make a mistake = mắc lỗi (made)"),
    ("Dad, can you <B> for me? No sugar, just a little milk.", ["make coffee", "make a mistake", "do the washing", "tidy up"]),
    ("I'm hot and dirty after football. I'm going to <B> before dinner.", ["have a shower", "have a rest", "make coffee", "do the washing"]),
    ("You look tired after cleaning the house. Sit down and <B> for half an hour.", ["have a rest", "have a shower", "get up", "put on"]),
    ("My alarm rings at six, but I usually <B> at a quarter past six.", ["get up", "put on", "turn off", "pick up"]),
    ("It's cold outside. <B> your coat before you go out.", ["Put on", "Turn off", "Get up", "Pick up"]),
    ("Please <B> the lights when you leave the room. It saves electricity.", ["turn off", "put on", "get up", "make the bed"]),
    ("Your room is very messy. Please <B> before your friends come.", ["tidy up", "get up", "have a rest", "make coffee"]),
    ("There's sand everywhere. Can you <B> with this brush, please?", ["sweep the floor", "mop the floor", "make the bed", "set the table"], None, "V1"),
    ("The kitchen floor is sticky. Please <B> with warm water.", ["mop the floor", "sweep the floor", "take out the rubbish", "put away"], None, "V2"),
    ("After dinner, I always <B> in the sink, and my brother dries them.", ["wash the dishes", "sweep the floor", "make the bed", "hang up clothes"], None, "V3"),
    ("The bin in the kitchen is full. Can you <B>? The truck comes tonight.", ["take out the rubbish", "set the table", "make the bed", "pick up"], None, "V4"),
    ("When I get up, I <B>: I put the pillow and the blanket in the right place.", ["make the bed", "set the table", "mop the floor", "switch on"], None, "V5"),
    ("Dinner is nearly ready. Please <B>: put out the bowls, chopsticks and spoons.", ["set the table", "make the bed", "sweep the floor", "take out the rubbish"]),
    ("Don't leave your shirts on the chair. <B> in the wardrobe.", ["Hang up your clothes", "Set the table", "Mop the floor", "Switch on"], "hang up clothes = treo quần áo"),
    ("Finish playing, then <B> your toys in the box.", ["put away", "switch on", "get up", "turn off"]),
    ("It's dark in here. Can you <B> the light, please?", ["switch on", "put away", "pick up", "get up"]),
    ("You dropped your pen. It's under my chair. Can you <B>, please?", ["pick it up", "put it on", "turn it off", "get it up"], "pick up = nhặt lên"),
]

TEST_G = [
    ("I <B> my bed every morning.", ["make", "do", "have", "take"], "make the bed", "G1"),
    ("We <B> the washing on Saturday.", ["do", "make", "have", "take"], "do the washing", "G2"),
    ("Dad <B> coffee for everyone after breakfast.", ["makes", "does", "has", "takes"], "make coffee (he + makes)", "G3"),
    ("The TV is too loud. Please turn <B> off.", ["it", "its", "it's", "them"], "tân ngữ đại từ đứng giữa: turn it off", "G4"),
    ("Put the toys <B>. They're all over the floor.", ["away", "at", "off", "in"], "put away = cất đi", "G5"),
    ("We <B> a rest after lunch.", ["have", "make", "do", "take off"], "have a rest", "G6"),
    ("Can you <B> the shopping today? We need rice and eggs.", ["do", "make", "have", "go"], "do the shopping"),
    ("Don't worry. Everyone <B> mistakes when they learn a language.", ["makes", "does", "has", "takes"], "make mistakes"),
    ("Please <B> your homework before you watch TV.", ["do", "make", "have", "take"], "do homework"),
    ("I <B> a shower every evening.", ["have", "make", "do", "get"], "have a shower"),
    ("Your coat is on the floor. Please hang <B> up.", ["it", "its", "them", "it's"], "hang it up (đại từ ở giữa)"),
    ("These shoes are dirty. Take <B> off before you come in.", ["them", "it", "their", "they"], "shoes (số nhiều) → take them off"),
    ("The radio is on, but nobody is listening. Turn <B>.", ["it off", "off it", "its off", "off its"], "turn + it + off (không nói turn off it)"),
    ("Mum is busy. She <B> dinner at the moment.", ["is making", "makes", "does", "is doing"], "make dinner; at the moment → is making"),
    ("Who usually <B> the dishes in your family? — My dad.", ["washes", "wash", "makes", "do"], "who (số ít) + washes"),
    ("Guests are coming tonight. Can you help me <B> the beds in the spare room?", ["make", "do", "have", "take"], "make the bed"),
    ("Let's <B> a break. We've cleaned for two hours.", ["have", "make", "do", "get"], "have a break"),
    ("There's paper on the floor. Can you pick <B> up?", ["it", "its", "them", "they"], "paper (không đếm được) → it"),
    ("These are your books. Put <B> away, please.", ["them", "it", "their", "they"], "books → put them away"),
    ("My sister <B> the shopping every Sunday morning.", ["does", "makes", "has", "goes"], "do the shopping (she + does)"),
]
