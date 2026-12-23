# -*- coding: utf-8 -*-
"""Lesson 33 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 33.
Listening: VOA Let's Learn English Level 1 Lesson 51 "A Good Habit" (voa/33_p1.txt, full episode) and VOA "Five Tips to Get Better
Sleep" (voa/33_p2.txt, full story). Passage 3: Wikipedia, "Ignaz Semmelweis" (facts checked against the article, 23/12/2026).
IELTS types in this lesson: Listening form + flow-chart completion · matching + multiple choice;
Reading TFNG + flow-chart completion · sentence endings + matching information · Yes/No/Not Given + choose TWO;
Writing Task 1 bar chart and table · Task 2 causes and solutions."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 33
LESSON = dict(
    num="33", file="Lesson33_You_Should_Get_Some_Rest.html",
    title="You Should Get Some Rest", h1="You should get some rest", h1sub="I’m too tired to study. — You don’t get enough sleep.",
    src="Lesson 33 · A1 → A2 · V6, V7 · G33, G90, G91", icons="🤕🌡️🥗😴💪🩺",
    nav_vocab="🩺", prev="32", vocab_tag="Health · body · healthy habits · 20 words + extras",
    vocab_title="Health and advice · 20 lesson words + extras",
    grammar_tag="should · too · enough",
    g1_label="should, too or enough?", g1_title="1 · should · too · enough",
    sp1_label="Part 1 · health", sp1_h3="Part 1 · Interview: sleep, food and health", main="#3b7a57",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 32 ----------------
WARMUP = [
    ("Take an umbrella. It <B> rain, but I’m not sure.", ["might", "does", "is"], "might", "Không chắc → might + V1."),
    ("I promise I <B> be late again.", ["don’t", "won’t", "am not"], "won’t", "Lời hứa: I won’t + V1."),
    ("That bag is heavy. I <B> it for you.", ["carry", "carried", "’ll carry"], "’ll carry", "Đề nghị giúp ngay lúc nói → I’ll + V1."),
    ("She will <B> the forecast again on Friday.", ["check", "checks", "checking"], "check", "will + V1 (check)."),
    ("<B> we will go to the park, or we will stay at home.", ["Definitely", "Perhaps", "Never"], "Perhaps", "Chưa quyết định → Perhaps."),
    ("The sky is clear, so it <B> rain today.", ["won’t probably", "not will probably", "probably won’t"], "probably won’t", "probably đứng trước won’t."),
    ("After five days of rain, there was a <B> in our village.", ["flood", "drought", "strike"], "flood", "flood = lũ lụt."),
    ("There is a storm <B> on the radio, so please stay indoors.", ["promise", "warning", "offer"], "warning", "warning = cảnh báo."),
    ("It’s hot in here. <B> I open the window?", ["Do", "Am", "Shall"], "Shall", "Đề nghị giúp: Shall I + V1?"),
    ("The road is closed, so we might <B> our trip.", ["cancel", "to cancel", "cancels"], "cancel", "might + V1; cancel = hủy."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Health problems · vấn đề sức khỏe", [
        ("headache", "/ˈhedeɪk/", "đau đầu", "a pain in your head", "I have a headache, so please turn off the music.", "🤕"),
        ("stomachache", "/ˈstʌməkeɪk/", "đau bụng", "a pain in your stomach", "He ate too much cake, and now he has a stomachache.", "🤢"),
        ("toothache", "/ˈtuːθeɪk/", "đau răng", "a pain in a tooth", "She has a toothache, so she is going to the dentist.", "🦷"),
        ("cold", "/kəʊld/", "cảm lạnh", "a common illness; your nose runs and you sneeze", "I have a cold, so I’m staying at home today.", "🤧"),
        ("cough", "/kɒf/", "ho, cơn ho", "when air comes out of your throat with a loud noise", "He has a bad cough, and he can’t sing tonight.", "😷"),
        ("pain", "/peɪn/", "cơn đau", "the feeling when a part of your body hurts", "I have a pain in my left knee.", "⚡"),
    ]),
    ("2 · At the doctor’s · khi đi khám", [
        ("symptom", "/ˈsɪmptəm/", "triệu chứng", "a change in your body that shows that you are ill", "A cough is a common symptom of a cold.", "🔍"),
        ("temperature", "/ˈtemprətʃə/", "nhiệt độ", "how hot or cold your body or a place is", "The nurse took my temperature. It was 38 degrees.", "🌡️"),
        ("appointment", "/əˈpɔɪntmənt/", "cuộc hẹn", "a time that you agree with a doctor or another person", "I have an appointment with the doctor at three.", "📅"),
        ("medicine", "/ˈmedsn/", "thuốc", "something that you take when you are ill", "Take this medicine after dinner.", "💊"),
        ("recover", "/rɪˈkʌvə/", "hồi phục", "get well again after an illness", "She needs a week to recover.", "💪"),
    ]),
    ("3 · How do you feel? · cảm thấy thế nào", [
        ("tired", "/ˈtaɪəd/", "mệt", "you want to rest or sleep", "I’m tired because I worked all night.", "😫"),
        ("ill", "/ɪl/", "ốm", "not well; sick", "Mai is ill today, so she isn’t at school.", "🤒"),
        ("stress", "/stres/", "căng thẳng", "the worried feeling when you have too much to do", "Exams give many students a lot of stress.", "😰"),
    ]),
    ("4 · Healthy habits · thói quen lành mạnh", [
        ("healthy diet", "/ˌhelθi ˈdaɪət/", "chế độ ăn lành mạnh", "food every day that is good for your body", "Fruit and vegetables are part of a healthy diet.", "🥗"),
        ("regular exercise", "/ˌreɡjələr ˈeksəsaɪz/", "tập luyện đều đặn", "activity for your body two, three or more times every week", "My father gets regular exercise. He swims every Tuesday and Friday.", "🏊"),
        ("exercise", "/ˈeksəsaɪz/", "tập thể dục", "activity that makes your body strong", "Walking is good exercise.", "🏃"),
        ("get enough sleep", "/ˌɡet ɪˌnʌf ˈsliːp/", "ngủ đủ", "sleep for as many hours as your body needs", "Children should get enough sleep.", "😴"),
        ("rest", "/rest/", "nghỉ ngơi", "a time when you stop working and relax", "You look tired. Have a rest!", "🛋️"),
        ("balanced", "/ˈbælənst/", "cân bằng", "with the right amount of different things", "A balanced day has time for work, rest and fun.", "⚖️"),
    ]),
    ("5 · Care and advice · chăm sóc và lời khuyên", [
        ("take care of", "/ˌteɪk ˈkeər əv/", "chăm sóc", "do things to keep someone healthy or safe", "She takes care of her grandmother.", "🧡"),
        ("advice", "/ədˈvaɪs/", "lời khuyên", "what someone tells you when they think you should do something", "My doctor gave me some good advice.", "💡"),
        ("concentrate", "/ˈkɒnsntreɪt/", "tập trung", "think only about the thing that you are doing", "I can’t concentrate when the TV is on.", "🎯"),
    ]),
]

MATCH = {
    "left": ["symptom", "temperature", "appointment", "healthy diet", "regular exercise", "get enough sleep", "balanced", "recover", "stress", "take care of"],
    "right": [
        ("a", "get well again after an illness"),
        ("b", "food every day that is good for your body"),
        ("c", "a time that you agree with a doctor or another person"),
        ("d", "do things to keep someone healthy or safe"),
        ("e", "how hot or cold your body or a place is"),
        ("f", "sleep for as many hours as your body needs"),
        ("g", "the worried feeling when you have too much to do"),
        ("h", "a change in your body that shows that you are ill"),
        ("i", "with the right amount of different things"),
        ("j", "activity for your body two, three or more times every week"),
    ],
    "key": {"1": "h", "2": "e", "3": "c", "4": "b", "5": "j", "6": "f", "7": "i", "8": "a", "9": "g", "10": "d"},
}

SPELL = [
    ("triệu chứng", "symptom", "L33-V1"), ("nhiệt độ", "temperature", "L33-V2"), ("cuộc hẹn", "appointment", "L33-V3"),
    ("chế độ ăn lành mạnh", "healthy diet", "L33-V4"), ("tập luyện đều đặn", "regular exercise", "L33-V5"),
    ("căng thẳng (danh từ)", "stress", ""), ("hồi phục", "recover", ""), ("cân bằng", "balanced", ""), ("đau đầu", "headache", ""), ("ho, cơn ho", "cough", ""),
]

BANK = {
    "words": ["headache", "stomachache", "toothache", "cold", "cough", "pain", "exercise", "rest", "tired", "ill"],
    "items": [
        ("Please turn off that loud music. I have a ", ", and I need a quiet room.", "headache"),
        ("He ate some old fish at the market, and now he has a ", ".", "stomachache"),
        ("I’m going to the dentist because I have a ", ".", "toothache"),
        ("Take a tissue. You have a ", ", and your nose is running.", "cold"),
        ("She can’t sing tonight. She has a bad ", " and a sore throat.", "cough"),
        ("Where is the ", "? — It’s here, in the middle of my back.", "pain"),
        ("Swimming is good ", " for people of all ages.", "exercise"),
        ("You’ve worked for five hours. Sit down and have a ", ".", "rest"),
        ("I was up all night with the baby, so I’m very ", " this morning.", "tired"),
        ("My uncle is seriously ", ", and he is in hospital.", "ill"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("should / shouldn’t + V1 · lời khuyên", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["S + <b>should</b> + V1", "nên …", "You [[should take]] a break."],
        ["S + <b>should not</b> (shouldn’t) + V1", "không nên …", "You [[should not skip]] meals. · He [[shouldn’t work]] so late."],
        ["<b>Should</b> + S + V1?", "Yes, you should. / No, you shouldn’t.", "[[Should]] I [[see]] a doctor? — Yes, you [[should]]."],
    ], "<b>should</b> giống nhau với mọi chủ ngữ: He should <b>rest</b> (không thêm -s, không có to). Hay dùng: <b>I think you should</b> …"),
    ("too · quá mức cần thiết", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>too</b> + tính từ (+ <b>to</b> + V1)", "quá … (nên không thể …)", "He is [[too tired to work]] well."],
        ["<b>too</b> + tính từ + <b>for</b> + người", "quá … đối với ai", "This soup is [[too hot for me]]."],
        ["<b>too much</b> + N không đếm được · <b>too many</b> + N số nhiều", "quá nhiều …", "[[too much]] salt · [[too many]] sweets"],
    ], "<b>very</b> tired = rất mệt (vẫn làm được). <b>too</b> tired to work = quá mệt, không làm được."),
    ("enough · đủ", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>enough</b> + danh từ", "đủ …", "She doesn’t get [[enough sleep]]."],
        ["tính từ + <b>enough</b>", "đủ …", "Is he [[well enough]]? · The room isn’t [[big enough]]."],
        ["… enough <b>to</b> + V1 · … enough <b>for</b> + người / vật", "đủ … để làm gì / cho ai", "He is well [[enough to return]] to school. · There is enough food [[for everyone]]."],
    ], "Vị trí: <b>enough</b> đứng <b>trước</b> danh từ (enough water) nhưng đứng <b>sau</b> tính từ (warm enough)."),
]
ERRORS = [
    ("You should to rest.", "You should rest."),
    ("He shoulds see a doctor.", "He should see a doctor."),
    ("She isn’t enough well to work.", "She isn’t well enough to work."),
    ("I don’t get sleep enough.", "I don’t get enough sleep."),
    ("This soup is too hot for eat.", "This soup is too hot to eat."),
    ("He eats too much sweets.", "He eats too many sweets."),
]

GP1 = [
    ("You look ill. You <B> see a doctor.", ["should", "are", "have"], "should", "Lời khuyên: should + V1."),
    ("The coffee is <B> hot to drink. Wait a minute.", ["enough", "many", "too"], "too", "too + tính từ + to V1: quá nóng, không uống được."),
    ("Are you warm <B>? — No, can you close the window?", ["too", "enough", "much"], "enough", "tính từ + enough (warm enough)."),
    ("You shouldn’t <B> your phone in bed.", ["use", "to use", "using"], "use", "shouldn’t + V1 (use)."),
    ("There is too <B> noise here. I can’t concentrate.", ["many", "enough", "much"], "much", "noise không đếm được → too much."),
    ("We don’t have <B> chairs for everyone.", ["too", "enough", "much"], "enough", "enough + danh từ (enough chairs)."),
    ("She is too young <B> a car.", ["to drive", "drive", "for drive"], "to drive", "too + tính từ + to V1."),
    ("<B> I call the doctor? — Yes, I think you should.", ["Am", "Have", "Should"], "Should", "Hỏi xin lời khuyên: Should I + V1?"),
]

GP1B = [
    ("You ", " take a break. (should / are)", "should", "should", "L33-G1"),
    ("He is ", " tired to work well. (too / enough)", "too", "too", "L33-G2"),
    ("He does not get ", " sleep. (enough / too)", "enough", "enough", "L33-G3"),
    ("You should not ", " meals. (skip)", "skip", "skip", "L33-G4"),
    ("Is he well ", " to return? (enough / too)", "enough", "enough", "L33-G5"),
    ("She should ", " for help. (ask)", "ask", "ask", "L33-G6"),
    ("There are too ", " people in this room. (much / many)", "many", "many", ""),
    ("This jacket is too small ", " me. (to / for)", "for", "for", ""),
]

GP2 = [
    ("you / rest / at home → <b>should</b>", "You should rest at home.", "You should rest at home"),
    ("he / not / drink / coffee at night → <b>should</b>", "He should not drink coffee at night.", "He should not drink coffee at night|He shouldn't drink coffee at night"),
    ("I’m very tired. I can’t study. → <b>too … to</b>", "I am too tired to study.", "I am too tired to study|I'm too tired to study"),
    ("Lan is only ten. She can’t drive. → <b>old enough</b>", "Lan is not old enough to drive.",
     "Lan is not old enough to drive|Lan isn't old enough to drive|She is not old enough to drive|She isn't old enough to drive|She's not old enough to drive"),
    ("I don’t have much time. I can’t cook. → <b>enough time</b>", "I do not have enough time to cook.", "I do not have enough time to cook|I don't have enough time to cook"),
    ("I / see / a doctor? → <b>should · question</b>", "Should I see a doctor?", "Should I see a doctor"),
]

GP3 = [
    ("You should to drink some water.", "You should drink some water.", "You should drink some water", "should + V1, không có to"),
    ("She don’t should work today.", "She shouldn’t work today.", "She shouldn't work today|She should not work today", "Phủ định: shouldn’t + V1"),
    ("This medicine isn’t enough strong.", "This medicine isn’t strong enough.", "This medicine isn't strong enough|This medicine is not strong enough", "enough đứng sau tính từ"),
    ("I’m too tired for cook tonight.", "I’m too tired to cook tonight.", "I'm too tired to cook tonight|I am too tired to cook tonight", "too + tính từ + to V1"),
    ("There are too much people in the waiting room.", "There are too many people in the waiting room.", "There are too many people in the waiting room", "people đếm được → too many"),
    ("We don’t have water enough for the trip.", "We don’t have enough water for the trip.", "We don't have enough water for the trip|We do not have enough water for the trip", "enough đứng trước danh từ"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA33", title="Anna and the marathon", src="../audio/L33_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English · Lesson 51: A Good Habit",
    blocks=[
        dict(type="form", title="RUNNER INFORMATION", example=("Name:", "Anna"), rows=[
            ("Reason for running", "a marathon is a good fitness ", "", "goal"),
            ("Drink from Ashley", "a bottle of ", "", "water"),
            ("Ashley’s first marathon", "this ", "", "weekend"),
            ("Anna’s training", "started ", "", "today"),
            ("Training time so far", "an hour and ", " minutes", "seven|7"),
        ]),
        dict(type="flow", title="WHAT HAPPENS NEXT?", steps=[
            ("Ashley gives Anna some advice: training a little every day is a good ", ".", "habit"),
            ("Anna doesn’t remember the name of the race, but the website said that everyone gets a ", ".", "medal"),
            ("Anna goes to the race. A woman tells her that it is only for ", ".", "children"),
            ("Anna thinks that this is perfect, because she might ", "!", "win"),
            ("The woman asks for help, because they want to raise ", ".", "money"),
            "Anna is happy to help at the race.",
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["a good fitness goal", "Do you want some water?", "this weekend, I will run", "I started today", "an hour and seven minutes",
                                "a good habit to get into", "everyone gets a medal", "this race is for children", "I just might win!", "raise money for sick children"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB33", title="How to get a good night’s sleep", src="../audio/L33_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Five Tips to Get Better Sleep (2024)",
    blocks=[
        dict(type="features", title="What the speaker says", ask="What does the speaker say about each of the following things?", any=False, list=[
            ("A", "Your body needs many hours to clear it."), ("B", "It can help you relax before bed."), ("C", "It is only a problem for old people."),
            ("D", "It gives your body a big job at the wrong time."), ("E", "It changes the clock inside your body."), ("F", "It helps at first, but then you sleep badly."),
            ("G", "It is too expensive for most people.")], items=[
            ("a book", "B"), ("a large meal", "D"), ("alcohol", "F"), ("caffeine", "A"), ("light from phones", "E")]),
        dict(type="mcq", items=[
            ("What does Dr Augelli say about using phones in the evening?", ["Phones should have a sleep app.", "Parents should take the phones away.", "People need to learn to put their phones away."], 2),
            ("When should people see a doctor about their sleep?", ["after more than one month of bad nights", "after one week of bad nights", "after the first bad night"], 0),
        ]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["try to relax with a book", "like giving your body a really large job to do", "it can also hurt your sleep cycle",
                                "up to 10 hours to clear caffeine", "interfere with the circadian rhythm", "you have to learn to put that stuff away",
                                "after more than one month of trying"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "Tom’s New Routine"
P1 = [
    p1_syllabus(N),
    "Two weeks later, Tom feels well again. He goes to bed at half past ten, so he is not too tired to get up early. Every morning, he eats an egg and some bread, and he takes a large bottle of water to school. He also plays badminton with Mai twice a week. He still has his part-time job, but he only works on Saturdays. “Other students should hear your story,” says Mai.",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("Tom already gets enough sleep.", "FALSE", "L33-R4 · Tom realises that he does not get enough sleep."),
        ("Tom has a job as well as his schoolwork.", "TRUE", "Tom has been busy with schoolwork and a part-time job."),
        ("Mai gives Tom some medicine for his headache.", "NOT GIVEN", "Bài chỉ nói Mai khuyên nghỉ và nói chuyện với người lớn, không nhắc đến thuốc."),
        ("Mai thinks that Tom should speak to an adult if he still feels unwell.", "TRUE", "… talk to a trusted adult if he continues to feel unwell."),
        ("In Mai’s opinion, looking after yourself is a waste of time.", "FALSE", "… looking after himself is not a waste of time."),
        ("Mai plays badminton for a school team.", "NOT GIVEN", "Bài chỉ nói hai bạn chơi cầu lông hai lần một tuần."),
    ]),
    dict(type="flow", limit="ONE WORD ONLY", title="HOW TOM CHANGES HIS LIFE", steps=[
        ("Tom has too much to do. He often skips ", " and drinks very little water.", "breakfast"),
        ("One afternoon, he has a ", " and tells his friend Mai.", "headache"),
        ("Mai does not try to ", " the problem. She says that he should take a break.", "diagnose"),
        ("The two friends look at Tom’s weekly ", " together.", "routine"),
        ("Tom plans regular ", " and stops doing homework late at night.", "meals"),
        ("After two weeks, he feels well. He sleeps early and plays ", " with Mai.", "badminton"),
    ]),
]

P2_TITLE = "The Four-Week Challenge"
P2 = [
    ("A", "Last March, the nurse at a high school in Can Tho noticed something strange. Every afternoon, ten or more students came to her room with a headache or a stomachache, but almost none of them were really ill. So Ms Hanh asked them three simple questions. When did you go to bed? What did you have for breakfast? How much water have you had today?"),
    ("B", "The answers surprised her. Most students slept for only five or six hours, and half of them had no breakfast. “They were too busy to take care of themselves,” she says, “and they didn’t think that sleep was important enough.” She told the head teacher, and together they planned a four-week challenge for the whole school."),
    ("C", "The rules were easy. Every week had one new habit: drink enough water, eat breakfast, go to bed before eleven, and exercise for twenty minutes. Every class had a chart on the wall, and students coloured a box when they kept the habit. There were no prizes, because Ms Hanh wanted everyone to do it for their own health."),
    ("D", "The third week was very difficult. Many students said that they had too much homework to go to bed early. The teachers listened, and now every class has one evening a week without homework. Nam, a student in Class 11B, started to leave his phone in the kitchen at night. “At first I was bored,” he says, “but soon I was sleeping well.”"),
    ("E", "By the end of the month, only two or three students a day were visiting the nurse’s room. Ms Hanh is careful about this result. “I’m not a scientist,” she says. “March is also the season for colds, and in April the weather was warm.” But the school is going to repeat the challenge every year, and she thinks that other schools should try it too."),
]
R2_BLOCKS = [
    dict(type="endings", endings=[("A", "after he put his phone in another room."), ("B", "were not really ill."), ("C", "because he stopped playing football."),
                                  ("D", "to show who was keeping the new habits."), ("E", "were angry with their teachers."),
                                  ("F", "were too busy to look after themselves."), ("G", "that the challenge was the only reason for the change.")],
         items=[("Most of the students who visited the nurse in March", "B"), ("Ms Hanh believed that many students", "F"), ("There was a chart in every classroom", "D"),
                ("Nam slept well", "A"), ("Ms Hanh does not say", "G")]),
    dict(type="matchinfo", items=[
        ("the reason why nobody received a prize", "C"),
        ("a plan for the future of the challenge", "E"),
        ("the questions that the nurse asked", "A"),
        ("a change in the homework timetable", "D"),
        ("how many hours the students slept", "B"),
    ]),
]

# Passage 3: real facts from Wikipedia, "Ignaz Semmelweis" (en.wikipedia.org, read 23/12/2026); opinions = the writer's.
P3_TITLE = "The Doctor Who Said “Wash Your Hands”"
P3_SRC = "Passage 3 · adapted from Wikipedia · Ignaz Semmelweis"
P3 = [
    ("A", "“You should wash your hands before you eat.” Every child hears this sentence many times, and nobody thinks that it is strange. But less than two hundred years ago, clean hands were a new rule, even in a large hospital. The story of Ignaz Semmelweis, the Hungarian doctor who made this rule, is a sad one, but I think that everyone should know it."),
    ("B", "In 1846, Semmelweis started work at a big hospital in Vienna. It had two clinics for mothers and their new babies. In the first clinic, where doctors and medical students worked, about ten in every hundred mothers died of a fever. In the second clinic, where midwives (women who help mothers) worked, the number was less than four. Mothers knew this, and many of them asked to go to the second clinic. Semmelweis wanted to find the reason. The second clinic was always very crowded, so a lack of space was not the problem. The weather was the same in both places, too."),
    ("C", "The answer came in 1847, after the death of a friend, who was also a doctor. A student’s knife cut him by accident while he was examining a dead body, and he became ill in the same way as the mothers. Semmelweis thought about this carefully. The doctors and students examined dead bodies and then went to the mothers in the first clinic. The midwives did not do this work. So he decided that something on the doctors’ hands was carrying the illness. In May, he made a new rule: everyone should wash their hands with a strong solution of chlorine before they touched a patient. In April, eighteen in every hundred mothers died. In June, the number was only two."),
    ("D", "Did the other doctors thank him? Most of them did not. Some were offended, because they thought that a gentleman’s hands were always clean. Also, Semmelweis could not explain why his rule worked, because nobody knew enough about germs at that time. In my opinion, he made a mistake too. He waited for more than ten years before he wrote about his work himself, and that was much too long. A good idea is not enough; you should also explain it clearly."),
    ("E", "Semmelweis died in 1865, before most of the world accepted his idea. Later, the French scientist Louis Pasteur showed that germs can cause illness, and doctors finally understood. Today, there is a university in Budapest with Semmelweis’s name, and the house where he was born is now a museum. It is easy to laugh at the doctors who did not listen to him, but we should be careful. People today also say no to new ideas too quickly."),
]
R3_BLOCKS = [
    dict(type="ynng", items=[
        ("Everybody should learn about the life of Semmelweis.", "YES", "I think that everyone should know it."),
        ("Semmelweis waited too long before he wrote about his work.", "YES", "He waited for more than ten years … and that was much too long."),
        ("When an idea is good, it is not necessary to explain it.", "NO", "A good idea is not enough; you should also explain it clearly."),
        ("The museum in Semmelweis’s house is too small.", "NOT GIVEN", "Tác giả chỉ nói ngôi nhà nay là bảo tàng, không nhận xét về kích thước."),
        ("People today are always ready to accept new ideas.", "NO", "People today also say no to new ideas too quickly."),
    ]),
    dict(type="two", q="Which TWO facts about the clinics helped Semmelweis to find the answer?", opts=[
        "The first clinic was very cold in winter.", "The midwives in the second clinic did not examine dead bodies.", "The second clinic was almost empty.",
        "Mothers in both clinics ate the same food.", "The first clinic was full of doctors and students who also examined dead bodies."], ans=(1, 4)),
    dict(type="two", q="Which TWO reasons does the writer give for the reaction of the other doctors?", opts=[
        "Some of them felt offended by the rule.", "Chlorine was too expensive for the hospital.", "They were too busy to wash their hands.",
        "Semmelweis could not say why the rule worked.", "The rule did not change the number of deaths."], ans=(0, 3)),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Sleep and tired students (100–120 words)', h='Task 1 · How long do students sleep, and how do they feel?',
    task=task_text('The bar chart below shows how long 60 students sleep on a school night. The table shows how many of them feel tired in class.', words="100–120"),
    chart=dict(kind='mixed', title='Sleep and tired students at one school', unit='Survey of 60 students', parts=[
        dict(kind='bar', title='Hours of sleep on a school night', unit='Number of students', what='students',
             cats=['Less than 6 hours', '6–7 hours', '8 hours', 'More than 8 hours'], series=[('Students', [12, 24, 18, 6])], max=30, step=5, cat_head='Hours of sleep'),
        dict(kind='table', title='Students who feel tired in class', unit='Number of students', cols=['Hours of sleep', 'Feel tired', 'Do not feel tired'],
             rows=[['Less than 6 hours', 10, 2], ['6–7 hours', 12, 12], ['8 hours', 3, 15], ['More than 8 hours', 1, 5]]),
    ]),
    outline=[
        ('Introduction', 'One sentence: what does the bar chart show, and what does the table show?', 'What are the two parts about? Who are the people?',
         ['The bar chart shows how long …', 'and the table shows how many of them …', 'on a school night']),
        ('Overview', 'Start with <b>Overall, …</b> Say the main point of the chart and the main point of the table. No numbers here.', 'Do most students get enough sleep? Who feels tired?',
         ['Overall, …', 'do not get eight hours of sleep', 'the students with short nights', 'often feel tired']),
        ('Details 1<br>Bar chart', 'Give the largest group first. Add two groups together.', 'What is the largest group? How many students sleep for less than eight hours?',
         ['which is the largest group', 'Another twelve …', 'Together, that is more than half …', 'Eighteen students …']),
        ('Details 2<br>Table', 'Start with <b>According to the table, …</b> Compare short nights and long nights.', 'How many students in each group feel tired?',
         ['According to the table, …', 'ten of the twelve students', 'In the next group, exactly half …', 'In contrast, only …']),
    ],
    model=[
        'The bar chart shows how long 60 students sleep on a school night, and the table shows how many of them feel tired in class.',
        'Overall, most of the students do not get eight hours of sleep, and the students with short nights often feel tired.',
        'Twenty-four students sleep for six or seven hours, which is the largest group. Another twelve sleep for less than six hours. Together, that is more than half of the group. Eighteen students sleep for eight hours.',
        'According to the table, ten of the twelve students with very short nights feel tired in class. In the next group, exactly half have this problem. In contrast, only three students who sleep for eight hours feel tired.',
    ], secs=1200, mn=100, mx=120, extra=[7, 8],
)
W2 = dict(
    sub='Task 2 · Tired students (180–220 words)', h='Task 2 · Why are students so tired, and what can help?',
    task=('Many students today do not get enough sleep, and they feel tired at school.<br>'
          '<b>What are the causes of this problem? What can be done to solve it?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Write the problem in your own words. Say that it has some causes and some solutions.', 'What is the problem? Is there a solution?',
         ['Many students today go to bed late', 'This problem has two main causes', 'but there are also some simple solutions']),
        ('Causes', 'Give two causes + examples. Use <b>too much / too many / too late / enough</b>.', 'Why do students go to bed late?',
         ['There are two main causes', 'Firstly, … too much homework', 'Secondly, phones are a big problem', 'too late', 'For example, …']),
        ('Solutions', 'Say what students, parents and schools <b>should / shouldn’t</b> do. Give an example.', 'Who can help? What should they do?',
         ['There are several solutions', 'Students should …', 'Parents can also help', 'Schools should not give too much …', 'For example, …']),
        ('Conclusion', 'Say the causes and the solutions again in one or two sentences. No new ideas.', 'What is my final answer?',
         ['In conclusion, …', 'because they have too much work', 'work together', 'get enough sleep']),
    ],
    model=[
        'Many students today go to bed late and feel tired in class. This problem has two main causes, but there are also some simple solutions.',
        'There are two main causes. Firstly, many students have too much homework. After a long day at school, they often go to extra classes, so they start their homework too late. Secondly, phones are a big problem. For example, my brother often plans to watch one short video in bed, but an hour later he is still looking at the screen. After that, he is not tired enough to fall asleep.',
        'There are several solutions to this problem. Students should make a plan for the week and finish their work before nine o’clock. They should also leave their phones in another room at night. Parents can help too, because children often copy them. For example, the whole family can turn off the television and read for twenty minutes before bed. Finally, schools should not give too much homework, and teachers should explain why sleep is important.',
        'In conclusion, students are tired because they have too much work and spend too much time on their phones. Students, parents and schools should work together, so that every young person gets enough sleep and feels well enough to learn.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("sleep for eight hours", "ngủ tám tiếng"), ("on a school night", "vào đêm trước ngày đi học"), ("get enough sleep", "ngủ đủ"), ("feel tired in class", "thấy mệt trong lớp"),
              ("a short night", "một đêm ngủ ít"), ("ten of the twelve students", "10 trong số 12 học sinh"), ("exactly half", "đúng một nửa"), ("the next group", "nhóm tiếp theo"),
              ("less than / more than", "ít hơn / nhiều hơn"), ("have this problem", "gặp vấn đề này")],
    t1_gram=[("số + <b>of the</b> + số + N", "Một phần của một nhóm", "Eight of the ten nurses walk to work."),
             ("N + <b>who</b> + V …", "Nói rõ nhóm người (cụm cố định)", "Only two people who eat breakfast feel hungry at ten."),
             ("S + (do not) get <b>enough</b> + N", "Nói đủ / không đủ", "Most workers do not get enough exercise.")],
    t1_err=("Most workers do not get exercise enough.", "Most workers do not get enough exercise.", "enough đứng trước danh từ."),
    t2_words=[("a cause of the problem", "nguyên nhân của vấn đề"), ("a simple solution", "giải pháp đơn giản"), ("too much homework", "quá nhiều bài tập"), ("extra classes", "lớp học thêm"),
              ("fall asleep", "ngủ thiếp đi"), ("look at a screen", "nhìn màn hình"), ("make a plan for the week", "lập kế hoạch cho cả tuần"), ("turn off the television", "tắt ti vi"),
              ("work together", "cùng phối hợp"), ("feel well enough to learn", "đủ khỏe để học")],
    t2_gram=[("S + <b>should / should not</b> + V1", "Đưa ra giải pháp", "Companies should give their workers a long lunch break."),
             ("S + have / spend <b>too much / too many</b> + N", "Nêu nguyên nhân", "Office workers spend too much time at their desks."),
             ("be + adj + <b>enough to</b> + V1 · <b>too</b> + adj + <b>to</b> + V1", "Nói kết quả", "Many workers are too tired to cook in the evening.")],
    t2_err=("Companies should to help their workers.", "Companies should help their workers.", "should + V1, không có to."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Do you usually get enough sleep?', '· bạn có thường ngủ đủ không', 'Yes, I do. I … / Not always, because …',
     ['Not always,', 'because I do my homework', 'too late', 'on school nights.'], "Not always, because I do my homework too late on school nights. I usually sleep for about six hours, so I am often tired on Friday."),
    ('What do you do to stay healthy?', '· bạn làm gì để khỏe mạnh', 'To stay healthy, I … . I also …',
     ['To stay healthy,', 'I ride my bike', 'and eat', 'a lot of vegetables.'], "To stay healthy, I ride my bike to school and eat a lot of vegetables. I also play badminton with my sister on Saturday mornings."),
    ('What do you do when you have a cold?', '· khi bị cảm bạn làm gì', 'When I have a cold, I … because …',
     ['When I have a cold,', 'I drink warm water', 'and go to bed', 'early.'], "When I have a cold, I drink warm water with lemon and go to bed early. My mother always makes chicken soup for me, and that really helps."),
    ('Do you think that you have a healthy diet?', '· bạn có nghĩ mình ăn uống lành mạnh không', 'I think my diet is … . I eat enough … , but too many …',
     ['I think', 'my diet is quite good,', 'but I eat', 'too many sweets.'], "I think my diet is quite good, because I eat fresh food at home every day. However, I eat too many sweets, so I should stop buying them after school."),
    ('What makes you feel stressed?', '· điều gì làm bạn căng thẳng', '… makes me feel stressed, because … . When that happens, I …',
     ['Exams make me', 'feel stressed,', 'because I worry', 'about my marks.'], "Exams make me feel stressed, because I worry about my marks. When that happens, I listen to music or go for a walk, and then I can concentrate again."),
]
CUE = dict(
    h='Part 2 · Describe a healthy habit that you have',
    card='Describe a healthy habit that you have.',
    points=['what the habit is', 'when and why you started it', 'how often you do it'],
    explain='and explain why other people should try this habit.',
    lines=[
        ('What the habit is', '· thói quen gì', 'The healthy habit that I want to talk about is … . I …',
         ['The healthy habit', 'that I want to talk about', 'is walking', 'after dinner.'], 'The healthy habit that I want to talk about is walking after dinner. I walk around the lake near my house.'),
        ('When and why', '· bắt đầu khi nào, vì sao', 'I started this habit … ago, because …',
         ['I started this habit', 'a year ago,', 'because I was sitting', 'too much.'], 'I started this habit a year ago, because I was sitting too much and I had a pain in my back.'),
        ('How often', '· bao lâu một lần', 'I usually … about … times a week. It takes …',
         ['I usually walk', 'five times a week.', 'It takes', 'about thirty minutes.'], 'I usually walk five times a week. It takes about thirty minutes, and my mother often comes with me.'),
        ('Why people should try it', '· vì sao người khác nên thử', 'I think other people should try it, because …',
         ['I think other people', 'should try it,', 'because it is free', 'and easy enough for everyone.'], 'I think other people should try it, because it is free and easy enough for everyone.'),
    ],
    model='I’d like to talk about a healthy habit that I have, and that is walking after dinner. I walk around the lake near my house for about thirty minutes, usually five times a week. I started this habit a year ago. At that time, I was studying for my exams, and I was sitting at my desk too much. I often had a pain in my back, and I was too tired to concentrate. My mother said, “You should come for a walk with me,” so I went. At first, it was boring, but after two weeks I felt great, and I slept well at night. Now we talk about our day while we are walking, so it is also good for our family. I think other people should try this habit, because it is free, and you do not need any special clothes. It is easy enough for children and for grandparents. You should not look at your phone, though. Just look at the trees and breathe!',
)
SP3 = [
    ('Why don’t many young people get enough sleep?', '· vì sao nhiều bạn trẻ ngủ không đủ', 'I think there are two reasons. Firstly, … . Secondly, …',
     ['I think there are', 'two reasons.', 'Firstly, they have', 'too much homework.'], "I think there are two reasons. Firstly, they have too much homework and too many extra classes in the evening. Secondly, they use their phones in bed. For example, my cousin often plays games until one in the morning, so he is too tired to listen to his teachers the next day."),
    ('Should schools teach students how to stay healthy?', '· trường học có nên dạy cách sống khỏe không', 'Yes, I think schools should … , because … . For example, …',
     ['Yes, I think', 'schools should do this,', 'because some parents', 'are too busy.'], "Yes, I think schools should do this, because some parents are too busy to talk about health. For example, students can learn to cook simple meals or make a plan for a balanced week. Of course, one lesson is not enough. Schools should also have healthy food in the canteen."),
    ('Is it expensive to have a healthy life?', '· sống khỏe có tốn kém không', 'I don’t think it is … . … is free. However, …',
     ['I don’t think', 'it is expensive.', 'Walking and sleeping', 'are free.'], "I don’t think it is expensive. Walking, sleeping and drinking water are free or very cheap, and they are the first things that you should do. However, some people live in cities without enough parks, and fresh fruit is not always cheap. So the government should help with these things."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("I looked at a computer screen for ten hours, and now I have a <B>. The light hurts my eyes.", ["headache", "stomachache", "toothache", "cough"]),
    ("He ate four plates of noodles at the party, and now he has a <B>.", ["stomachache", "cough", "toothache", "cold"]),
    ("I’m going to the dentist at four, because I have a terrible <B>.", ["toothache", "stomachache", "cough", "cold"]),
    ("It isn’t serious. It’s only a <B>. My nose is running, and I’m sneezing.", ["cold", "toothache", "stomachache", "pain"]),
    ("He left the library, because he had a loud <B> and everyone could hear it.", ["cough", "pain", "temperature", "toothache"]),
    ("I fell off my bike yesterday, and now I have a <B> in my left knee.", ["pain", "cough", "cold", "temperature"]),
    ("You sit at a desk all day, and you never walk anywhere. You should get some <B>.", ["exercise", "stress", "pain", "medicine"]),
    ("You’ve carried boxes for three hours without a break. Sit down and have a <B>.", ["rest", "pain", "cough", "symptom"]),
    ("I went to bed at three this morning, so I’m very <B> now. I can’t keep my eyes open.", ["tired", "balanced", "healthy", "hungry"]),
    ("Mai isn’t at school today. She’s <B>, and the doctor is with her now.", ["ill", "balanced", "healthy", "late"]),
    ("Do you have any other <B>? — Yes, doctor. I have a cough, and my throat hurts.", ["symptoms", "appointments", "diets", "exercises"], "symptom = triệu chứng (số nhiều: symptoms)", "V1"),
    ("The baby feels very hot. Let’s take her <B>. — Oh no, it’s 39 degrees!", ["temperature", "appointment", "stress", "exercise"], None, "V2"),
    ("Hello, I’d like to make an <B> with Dr Hoa for Monday morning, please.", ["appointment", "exercise", "illness", "advice"], None, "V3"),
    ("She eats a lot of fish, fruit and vegetables, and very little sugar. She has a <B>.", ["healthy diet", "high temperature", "bad cold", "terrible toothache"], None, "V4"),
    ("He swims on Mondays and plays badminton on Thursdays and Saturdays. He gets <B>.", ["regular exercise", "enough medicine", "a healthy diet", "a high temperature"], None, "V5"),
    ("You’re always tired, because you go to bed at two in the morning. You should <B>.", ["get enough sleep", "skip breakfast", "drink more coffee", "get a headache"]),
    ("Don’t study all day! Your week should be <B>: some work, some rest and some fun.", ["balanced", "ill", "tired", "serious"]),
    ("She was in hospital last week. She’s at home now, but she needs a month to <B>.", ["recover", "cough", "skip", "hurt"]),
    ("He has three exams this week and a part-time job, and he can’t relax. He’s under a lot of <B>.", ["stress", "exercise", "rest", "sleep"]),
    ("My grandmother is ill, so I’m staying at her house to <B> her.", ["take care of", "recover from", "look like", "get on"]),
]
TEST_G = [
    ("You look very tired. You <B> take a break.", ["should", "are", "have", "did"], "lời khuyên → should + V1", "G1"),
    ("He worked all night, so he is <B> tired to drive home. He’s taking a taxi.", ["too", "enough", "very", "much"], "too + tính từ + to V1: quá mệt, không lái xe được", "G2"),
    ("He goes to bed at one and gets up at six. He doesn’t get <B> sleep.", ["enough", "too", "many", "very"], "enough + danh từ (sleep)", "G3"),
    ("You should not <B> meals. Your body needs food.", ["skip", "to skip", "skips", "skipping"], "should not + V1 (skip)", "G4"),
    ("Is he well <B> to return to school? — Yes, the doctor says he’s fine.", ["enough", "too", "much", "many"], "tính từ + enough + to V1", "G5"),
    ("She can’t do all this work alone. She should <B> for help.", ["ask", "asks", "to ask", "asking"], "should + V1 (ask)", "G6"),
    ("<B> I take this medicine before dinner? — No, take it after dinner.", ["Should", "Have", "Am", "Was"], "hỏi xin lời khuyên: Should I + V1?"),
    ("You <B> drink coffee at ten in the evening. You won’t sleep well.", ["shouldn’t", "should", "don’t should", "shouldn’t to"], "không nên → shouldn’t + V1"),
    ("The soup is <B> hot to eat. Wait five minutes.", ["too", "enough", "much", "many"], "too + tính từ + to V1"),
    ("This coat isn’t warm <B> for the winter in Sa Pa. I’m going to buy a thick one.", ["enough", "too", "very", "much"], "tính từ + enough (warm enough)"),
    ("There are too <B> people in the waiting room. I can’t find a chair.", ["many", "much", "enough", "very"], "people đếm được → too many"),
    ("You’ve put too <B> salt in the soup. I can’t eat it!", ["much", "many", "enough", "very"], "salt không đếm được → too much"),
    ("My sister is only fifteen. She isn’t <B> to drive a car.", ["old enough", "enough old", "old too", "so old"], "tính từ + enough + to V1 (old enough to drive)"),
    ("The ticket is 500,000 dong, and I only have 200,000. I don’t have <B>.", ["enough money", "too money", "enough moneys", "too many money"], "enough + danh từ (money không có số nhiều)"),
    ("This box is too heavy <B>. Can you help me?", ["for me to carry", "for me carry", "to me carry", "for I to carry"], "too + tính từ + for + người + to V1"),
    ("I have a cough, doctor. What <B> I do? — Drink warm water and rest.", ["should", "am", "have", "was"], "hỏi xin lời khuyên: What should I do?"),
    ("I’m sorry, I’m too tired <B> out tonight. Let’s go tomorrow.", ["to go", "go", "going", "for go"], "too + tính từ + to V1 (to go)"),
    ("He was ill last week. He isn’t strong enough <B> football today.", ["to play", "play", "playing", "for play"], "tính từ + enough + to V1 (to play)"),
    ("Your son has a high temperature. He <B> to school today.", ["shouldn’t go", "should goes", "shouldn’t goes", "should to go"], "shouldn’t + V1 (go)"),
    ("Is this room big enough <B> thirty students? — Yes, there are thirty-five chairs.", ["for", "to", "too", "at"], "enough + for + người"),
]
