# -*- coding: utf-8 -*-
"""Lesson 28 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 28.
Listening: VOA LLE Lesson 41 + Lesson 52 transcripts (voa/28_p1.txt, 28_p2.txt). Passage 3 kept from the draft (NASA, Webb mirror deployment)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 28
LESSON = dict(
    num="28", file="Lesson28_Progress_and_Change.html",
    title="Progress and Change", h1="Progress and change", h1sub="We’ve just finished the poster. What’s left?",
    src="Lesson 28 · A1 → A2 · V36, V45 · G16, G94, G55", icons="📋✅🖨️🗂️⏰🔧",
    nav_vocab="📋", prev="27", vocab_tag="Projects · progress · get + adjective · 20 words + extras",
    vocab_title="Progress and change · 20 lesson words + extras",
    grammar_tag="just · already · yet · still · get + adjective · get home",
    g1_label="just · already · yet", g1_title="1 · Present perfect with just · already · yet · still",
    sp1_label="Part 1 · your progress", sp1_h3="Part 1 · Interview: what have you done?", main="#296a72",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "you → Have", "never + V3 (meet → met)", "last week → QK đơn", "Hoa = she → Has", "Have …? → No, they haven’t.",
    "audience = khán giả", "subtitles = phụ đề", "documentary = phim tài liệu", "scene = cảnh phim", "recommend = giới thiệu"])

VOCAB = [
    ("1 · get + … · thay đổi trạng thái", [
        ("get tired", "/ˌɡet ˈtaɪəd/", "trở nên mệt", "start to feel that you need to rest", "I get tired after a long day at school.", "😴"),
        ("get better", "/ˌɡet ˈbetə/", "tốt lên, khá hơn", "become better", "My English is getting better every week.", "📈"),
        ("get worse", "/ˌɡet ˈwɜːs/", "tệ đi", "become worse", "The weather is getting worse. Let’s go inside.", "📉"),
        ("get home", "/ˌɡet ˈhəʊm/", "về đến nhà", "arrive at your home", "What time did you get home last night?", "🏠"),
        ("get ready", "/ˌɡet ˈredi/", "chuẩn bị sẵn sàng", "prepare for something", "We are getting ready for the exhibition.", "🎒"),
        ("get organised", "/ˌɡet ˈɔːɡənaɪzd/", "sắp xếp công việc ngăn nắp", "put your plans and things in order", "Our class is getting organised for the school fair.", "🗂️"),
    ]),
    ("2 · Planning a project · lên kế hoạch dự án", [
        ("task", "/tɑːsk/", "nhiệm vụ", "a piece of work that you must do", "My task is to print the labels.", "📌"),
        ("deadline", "/ˈdedlaɪn/", "hạn chót", "the time when a piece of work must be finished", "The deadline is Friday afternoon.", "⏰"),
        ("checklist", "/ˈtʃeklɪst/", "danh sách kiểm tra", "a list of things to do that you tick when they are done", "We have a checklist on the wall.", "📋"),
        ("update", "/ˈʌpdeɪt/", "bản cập nhật; cập nhật", "new information about how something is going", "Each group writes an update at the end of the day.", "🔄"),
        ("organise", "/ˈɔːɡənaɪz/", "tổ chức", "plan and arrange an event", "Our class is organising a small exhibition.", "🗓️"),
    ]),
    ("3 · Progress · tiến độ", [
        ("finish", "/ˈfɪnɪʃ/", "làm xong", "come to the end of doing something", "We have just finished the main poster.", "🏁"),
        ("complete", "/kəmˈpliːt/", "hoàn thành; đã xong", "finish all of something; (adj.) with nothing missing", "A green card means the work is complete.", "✅"),
        ("in progress", "/ɪn ˈprəʊɡres/", "đang thực hiện", "started but not finished yet", "Some tasks are still in progress.", "⏳"),
        ("poster", "/ˈpəʊstə/", "áp phích", "a large printed picture or notice on a wall", "We put the poster on the display board.", "🖼️"),
        ("label", "/ˈleɪbl/", "nhãn", "a small piece of paper with information on it", "Each photo needs a short label.", "🏷️"),
    ]),
    ("4 · Problems · vấn đề", [
        ("problem", "/ˈprɒbləm/", "vấn đề", "something that is difficult and needs an answer", "There is a problem with the lights.", "⚠️"),
        ("solve a problem", "/ˌsɒlv ə ˈprɒbləm/", "giải quyết vấn đề", "find an answer to a difficulty", "Today we have solved a problem with the lighting.", "💡"),
        ("broken", "/ˈbrəʊkən/", "bị hỏng, bị gãy", "damaged, so it does not work", "Two tables have broken legs.", "🪑"),
        ("repair", "/rɪˈpeə/", "sửa chữa", "make something that is broken work again", "Has anyone repaired the printer yet?", "🔧"),
    ]),
    ("5 · Supplies and mess · đồ dùng và bừa bộn", [
        ("untidy", "/ʌnˈtaɪdi/", "bừa bộn", "not neat; with things in the wrong places", "The classroom is still untidy.", "🧦"),
        ("run out of", "/ˌrʌn ˈaʊt əv/", "cạn hết, dùng hết", "use all of something, so there is none left", "They have run out of paper.", "📄"),
        ("printer", "/ˈprɪntə/", "máy in", "a machine that puts words and pictures from a computer onto paper", "The printer is broken again.", "🖨️"),
    ]),
]

MATCH = {
    "left": ["complete", "in progress", "task", "deadline", "update", "checklist", "organise", "solve a problem", "run out of", "get organised"],
    "right": [
        ("a", "a piece of work that you must do"),
        ("b", "use all of something, so there is none left"),
        ("c", "started but not finished yet"),
        ("d", "plan and arrange an event"),
        ("e", "finish all of something"),
        ("f", "new information about how something is going"),
        ("g", "put your plans and things in order"),
        ("h", "the time when a piece of work must be finished"),
        ("i", "find an answer to a difficulty"),
        ("j", "a list of things to do that you tick when they are done"),
    ],
    "key": {"1": "e", "2": "c", "3": "a", "4": "h", "5": "f", "6": "j", "7": "d", "8": "i", "9": "b", "10": "g"},
}

SPELL = [
    ("hoàn thành", "complete", "L28-V1"), ("đang thực hiện", "in progress", "L28-V2"), ("nhiệm vụ", "task", "L28-V3"),
    ("hạn chót", "deadline", "L28-V4"), ("cập nhật", "update", "L28-V5"),
    ("danh sách kiểm tra", "checklist", ""), ("bừa bộn", "untidy", ""), ("bị hỏng", "broken", ""), ("áp phích", "poster", ""), ("máy in", "printer", ""),
]

BANK = {
    "words": ["get tired", "get better", "get worse", "get home", "get ready", "finish", "repair", "broken", "untidy", "problem"],
    "items": [
        ("I always ", " after football practice, so I go to bed early.", "get tired"),
        ("Don't worry. Your cough will ", " soon.", "get better"),
        ("Take an umbrella. The weather is going to ", " this afternoon.", "get worse"),
        ("I usually ", " at about six, and then I have dinner.", "get home"),
        ("Hurry up and ", ". The bus leaves in ten minutes!", "get ready"),
        ("We need to ", " the poster before Friday.", "finish"),
        ("My dad can ", " the chair. He has the right tools.", "repair"),
        ("I can't print the photos because the printer is ", ".", "broken"),
        ("Your room is very ", ". Please put your clothes away.", "untidy"),
        ("There's a ", " with the lights. They won't turn on.", "problem"),
    ],
}

GRAMMAR = [
    ("just · already · yet · still (với hiện tại hoàn thành)", ["Từ", "Vị trí · nghĩa", "Ví dụ"], [
        ["just", "have / has + <b>just</b> + V3 · vừa mới", "Lan [[has just printed]] the photos."],
        ["already", "have / has + <b>already</b> + V3 · đã … rồi (thường sớm hơn dự kiến)", "We [[have already finished]] the poster."],
        ["yet", "cuối câu <b>phủ định</b> và <b>câu hỏi</b> · chưa / … chưa?", "We haven’t put them up [[yet]]. · Have you finished [[yet]]?"],
        ["still", "<b>still</b> + haven’t / hasn’t · vẫn chưa<br>be + <b>still</b> + V-ing / in progress · vẫn đang", "We [[still haven’t]] finished. · They are [[still]] collecting information."],
    ], "<b>already</b> → câu khẳng định · <b>yet</b> → câu phủ định / câu hỏi, đứng <b>cuối câu</b>."),
    ("Câu hỏi và trả lời về tiến độ", ["Chức năng", "Mẫu câu", "Ví dụ"], [
        ["Hỏi", "Have / Has + S + V3 + <b>yet</b>?", "[[Have]] you [[printed]] the labels [[yet]]?"],
        ["Đã xong", "Yes, I have. I’ve <b>just / already</b> …", "Yes, I [[have]]. I’ve [[just]] finished them."],
        ["Chưa xong", "No, not yet. · No, I haven’t … yet.", "No, I [[haven’t]] done it [[yet]]. It’s [[still]] in progress."],
    ], "Trả lời ngắn gọn: <i>Not yet.</i> = Chưa."),
    ("get + tính từ · get home", ["Cấu trúc", "Nghĩa", "Ví dụ"], [
        ["get + tính từ", "trở nên … (thay đổi trạng thái)", "I [[get tired]] after school. · It’s [[getting better]]."],
        ["get home", "về đến nhà (không có <b>to</b>)", "I [[get home]] at five. (không <i>get to home</i>)"],
        ["get ready / get organised", "chuẩn bị · sắp xếp ngăn nắp", "We’re [[getting ready]] for the fair."],
    ], "<b>get to</b> + nơi chốn: <i>get to school, get to work</i> · nhưng <b>get home</b>."),
]
ERRORS = [
    ("Have you finish the poster yet?", "Have you finished the poster yet?"),
    ("She has just print the invitations.", "She has just printed the invitations."),
    ("We still hasn’t put up the photos.", "We still haven’t put up the photos."),
    ("I get to home at five every day.", "I get home at five every day."),
    ("We have finished already the poster.", "We have already finished the poster."),
    ("I have yet finished my task.", "I haven’t finished my task yet."),
]

GP1 = gp1(N, ["vừa mới (một giây trước) → just", "sớm hơn dự kiến → already", "câu hỏi trung tính → yet (cuối câu)", "still + haven’t",
              "be + still", "has just + V3", "get home (không to)", "tidier → getting better"])

GP1B = [
    ("We have ", " finished the poster. (already / yet)", "already", "already", "L28-G1"),
    ("Lan has ", " printed the photos. (just / yet)", "just", "just", "L28-G2"),
    ("We have not put them up ", ".", "yet", "yet", "L28-G3"),
    ("They are ", " collecting information. (still / yet)", "still", "still", "L28-G4"),
    ("We have ", " a problem. (solve)", "solved", "solved", "L28-G5"),
    ("Have you finished ", "? (yet / already, câu hỏi trung tính)", "yet", "yet", "L28-G6"),
    ("I usually get ", " at six after class.", "home", "home", ""),
    ("We have ", " out of paper. (run)", "run", "run", ""),
]

GP2 = [
    ("we / already / finish / the poster", "We have already finished the poster.", "We have already finished the poster|We've already finished the poster"),
    ("Lan / just / print / the photos", "Lan has just printed the photos.", "Lan has just printed the photos|Lan's just printed the photos"),
    ("you / finish / the task / yet? → <b>(?)</b>", "Have you finished the task yet?", "Have you finished the task yet"),
    ("I / not / finish / that task / yet → <b>(−)</b>", "I haven't finished that task yet.", "I haven't finished that task yet|I have not finished that task yet"),
    ("we / still / not / put up / the photos → <b>(−)</b>", "We still haven't put up the photos.", "We still haven't put up the photos|We still have not put up the photos|We still haven't put the photos up"),
    ("I / get / home / at five / every day", "I get home at five every day.", "I get home at five every day"),
]

GP3 = [
    ("Have you finish the poster yet?", "Have you finished the poster yet?", "Have you finished the poster yet", "have + V3"),
    ("She has just print the invitations.", "She has just printed the invitations.", "She has just printed the invitations|She's just printed the invitations", "has just + V3"),
    ("We still hasn’t put up the photos.", "We still haven’t put up the photos.", "We still haven't put up the photos|We still have not put up the photos", "we → haven’t"),
    ("I get to home at five every day.", "I get home at five every day.", "I get home at five every day", "get home (không to)"),
    ("We have finished already the poster.", "We have already finished the poster.", "We have already finished the poster|We've already finished the poster", "have + already + V3"),
    ("I have yet finished my task.", "I haven’t finished my task yet.", "I haven't finished my task yet|I have not finished my task yet", "yet → câu phủ định, cuối câu"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA28", title="Teamwork works best with a team", src="../audio/L28_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 41: Teamwork Works Best With a Team",
    form_title="ANNA’S WORK REVIEW", example=("How Anna goes to work today:", "walking"),
    sections=[
        ("The meeting", [
            ("Today Anna’s ", " will tell her what she thinks of her work.", "boss"),
            ("At the start of a new year, they have a work ", ".", "review"),
            ("Ms Weaver shows Anna a ", " about the show’s audience.", "chart"),
            ("Anna says the chart is ", ".", "upside down|upside-down"),
        ]),
        ("The numbers", [
            ("The show’s ", " is big.", "audience"),
            ("But Ms Weaver says it is not big ", ".", "enough"),
            ("She wants the numbers to go ", ".", "up"),
        ]),
        ("The plan", [
            ("Ms Weaver has some idea ", ".", "posters"),
            ("Her favourite one says, “", " works best with a team.”", "teamwork|team work"),
            ("In the new show, the team teaches children about ", ".", "cats"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["my boss", "work review", "this chart", "upside down", "Your audience is big", "not big enough",
                                "numbers go up", "idea posters", "TEAMWORK works best", "a very popular pet"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB28", title="Taking chances", src="../audio/L28_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 52: Taking Chances",
    qs=[
        ("Which city does Anna now call home?", ["Boston", "Hollywood", "Washington, D.C."], 2),
        ("Which change does Anna talk about at the beginning?", ["She has left her job.", "She has made many good friends.", "She has bought a farm."], 1),
        ("How does Kelly know Anna?", ["Anna acted in Kelly’s play.", "Anna was Kelly’s neighbour.", "Kelly was Anna’s teacher."], 0),
        ("What is Anna’s big news?", ["She has opened a cinema.", "She will act in three movies.", "She will write a new play."], 1),
        ("What kind of movie is the second one?", ["a documentary", "an action movie", "a romantic comedy"], 2),
        ("What will Anna do after she makes the movies?", ["move to Hollywood", "come back to Washington, D.C.", "go on a world tour"], 1),
        ("What does Anna say about taking chances?", ["Sometimes she succeeded and sometimes she failed.", "Everything worked the first time.", "She will stop trying new things."], 0),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["Washington, D.C. is my home", "made many good friends", "she acted in my play", "three movies",
                                "romantic comedy", "then come back", "Sometimes I failed"])

# ---------------- reading ----------------
P1_TITLE = "Getting ready for the exhibition"
P1 = [
    p1_syllabus(N),
    "It is now Friday morning. We have put the photos on the board, and Nam has just written the last labels. The other group has finally finished its history timeline. Our teacher has already invited the parents, and the first visitors arrive at two o'clock. We haven't cleaned the windows yet, but we still have time before lunch. I think we are finally ready.",
]
P1_TFNG = [
    ("Each group writes an update at the end of the day.", "TRUE"),
    ("The writer’s group has not started the main poster.", "FALSE"),
    ("The photographs are already on the display board.", "FALSE", "L28-R4 · we have not put them on the display board yet."),
    ("The teacher bought the paper at a shop near the school.", "NOT GIVEN"),
    ("The class has solved a problem with the lighting.", "TRUE"),
    ("Every parent has replied to the invitation.", "NOT GIVEN"),
]
P1_SC = [
    ("Lan has just printed the ", ".", "photographs|photos", "photographs", "L28-R2"),
    ("Another group is still collecting information about the school’s ", ".", "history", "history"),
    ("That group has run out of ", ".", "paper", "paper"),
    ("The deadline is Friday ", ".", "afternoon", "afternoon", "L28-R3"),
    ("The class has also cleaned the display ", ".", "area", "area"),
    ("On Friday morning, Nam has just written the last ", ".", "labels", "labels"),
]

P2_TITLE = "Three colours for the school fair"
P2 = [
    ("A", "On Monday, our class had a long list of jobs for the school fair. At the end of the day, five people said they were working on signs. Nobody had checked the tables, and nobody had called the parents who were bringing food. We had a list, but it was difficult to see who was doing each job."),
    ("B", "On Tuesday, we made a board with three columns. A yellow card means that a task is waiting for someone. A blue card means that a student has started it. A green card means the work is complete. Every card has a name and a time on the back. Before moving a card to the green column, a second student checks the work."),
    ("C", "It is now Wednesday afternoon. The welcome signs are ready, and Minh has just counted the tables. Two tables have broken legs, so the card for tables is still blue. Lan has asked another class for two more. She hasn't received a reply yet, but she will ask their teacher tomorrow."),
    ("D", "Not everything has gone well. Yesterday two students moved a card to green before anyone checked it, and the price list had three mistakes. Now we always ask a second person first. We have also run out of yellow cards, so we have started using paper from the printer."),
    ("E", "Our deadline is Thursday at four. Before we leave today, we will read the yellow cards together. Then each person will choose one job for tomorrow morning. We can now see which jobs need attention without asking everyone for a long report. Our teacher has already asked us to make a board like this for the next school trip."),
]
P2_MATCH = [
    ("a job that is waiting for an answer from another class", "C"),
    ("the meaning of each colour", "B"),
    ("a mistake that changed the rules", "D"),
    ("the problem before the board", "A"),
    ("the plan for the end of the day", "E"),
]
P2_WORDS = [("A", "blue"), ("B", "green"), ("C", "tables"), ("D", "signs"), ("E", "mistakes"), ("F", "photos"), ("G", "yellow"), ("H", "posters")]
P2_SUMMARY_TITLE = "A board with three columns"
P2_SUMMARY = ("A {18} card shows a task that is waiting. When a student starts a task, the card becomes {19}. When the work is complete, it goes to the {20} column. "
              "Minh has just counted the {21}, but two of them are broken. Once, the price list had three {22} because nobody checked it.")
P2_SUMMARY_KEY = {18: "G", 19: "A", 20: "B", 21: "C", 22: "E"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "about twenty-one feet across when fully open."),
    ("B", "so the telescope would fit inside the rocket."),
    ("C", "the team opened the first wing."),
    ("D", "eighteen smaller sections."),
    ("E", "which part of the job the team has already completed."),
    ("F", "the first pictures arrived the next morning."),
    ("G", "the rocket was too small to leave the ground."),
]
P3_STEMS = [
    ("The mirror was", "A"),
    ("Before launch, the team folded the wings", "B"),
    ("On January 7, 2022,", "C"),
    ("The main mirror has", "D"),
    ("A good update should first explain", "E"),
]
P3_MCQ = [
    ("What was the team’s problem?", ["The mirror was too heavy to make.", "The mirror was too big to fit inside the top of a rocket.", "Nobody knew how to build a rocket.", "The mirror was broken."], 1),
    ("What happened on January 8?", ["The telescope was launched.", "The second wing opened.", "The first science pictures arrived.", "The team folded the wings."], 1),
    ("Why does the passage talk about eighteen students holding small mirrors?", ["to explain why the sections must work together", "to describe a school science club", "to show how cheap mirrors are", "to explain how the rocket flew"], 0),
    ("What is the main idea of the passage?", [
        "The Webb telescope did not work.",
        "A team can celebrate one finished stage while other work is still in progress.",
        "Mirrors are difficult to clean.",
        "School clubs should build telescopes."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Finishing an online course (80–100 words)', h='Task 1 · Who has finished the course?',
    task=task_text('The line graph below shows how many students in Class A and Class B have finished an online English course at the end of each week. There are 30 students in each class.'),
    chart=dict(kind='line', title='Students who have finished an online English course: Class A and Class B', unit='Number of students (30 in each class), at the end of each week',
               what='students', cat_head='Week', cats=['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5', 'Week 6'],
               series=[('Class A', [5, 10, 20, 25, 30, 30]), ('Class B', [0, 5, 5, 10, 15, 20])], max=30, step=5),
    outline=[
        ('Introduction', 'One sentence: what does the line graph show? Use the present perfect (<b>have finished</b>).', 'What does the graph show? Which two classes?',
         ['The line graph shows how many students in … have finished …', 'week by week']),
        ('Overview', 'Start with <b>Overall, …</b> Say the main trend and the main difference. No numbers here.', 'What is the main point?',
         ['Overall, the numbers in both classes have gone up', 'but only Class A has already finished …']),
        ('Details 1<br>Class A', 'Give the numbers for Class A. Use <b>already</b>.', 'When did Class A finish?',
         ['In Class A, the number went up quickly from … to …', 'so all 30 students have already finished']),
        ('Details 2<br>Class B', 'Give the numbers for Class B. Use <b>still</b> and <b>yet</b>.', 'How many students have not finished yet?',
         ['In Class B, nobody finished in Week 1', 'the number stayed at five …', '… still have not finished / have not finished yet']),
    ],
    model=[
        'The line graph shows how many students in Class A and Class B have finished an online English course, week by week.',
        'Overall, the numbers in both classes have gone up, but only Class A has already finished the course.',
        'In Class A, the number went up quickly from five in Week 1 to 30 in Week 5, so all 30 students have already finished.',
        'In Class B, nobody finished in Week 1, and the number stayed at five in Weeks 2 and 3. Now, 20 students have finished, but ten students still have not finished the course.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · A shared checklist for group work? (150–180 words)', h='Task 2 · Checklists for group projects',
    task='Some people think that students should use a shared checklist when they work on a group project.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do I agree or disagree?',
         ['Some people think that …', 'I completely agree, because …', 'work well together']),
        ('Body 1', 'Reason 1 + an example from a group project.', 'What went wrong before we had a checklist?',
         ['Firstly, …', 'shows who is doing each job', 'a name and a deadline beside each task']),
        ('Body 2', 'Reason 2 + an example (<b>already / just / still</b>).', 'How can we see our progress?',
         ['Secondly, …', 'I have just …', 'I have already marked …', 'still in progress']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'What can a checklist not show?',
         ['Of course, …', 'cannot explain every problem', 'ran out of …', 'However, a short conversation …']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What is the best way to use it?',
         ['In conclusion, …', 'very useful', 'talk to each other about problems']),
    ],
    model=[
        'Some people think that students should use a shared checklist when they work on a group project. I completely agree, because a checklist helps a group work well together.',
        'Firstly, a checklist shows who is doing each job. Last week, three people in my group started work on the same poster because we did not have a plan. Now we have a list with a name and a deadline beside each task, so this has not happened again.',
        'Secondly, students can see their progress clearly. I have just printed the photographs, so I have already marked that job as complete. My friends can see that the labels are still in progress.',
        'Of course, a checklist cannot explain every problem. Yesterday our group ran out of paper, and the list did not show this. However, a short conversation at the end of each day can solve this.',
        'In conclusion, I believe a shared checklist is very useful, especially when students also talk to each other about problems.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('What have you just finished today?', '· hôm nay bạn vừa làm xong việc gì', 'I’ve just finished …',
     ["I've just finished", 'my maths homework.', 'It took me', 'about an hour.'], "I've just finished my maths homework. It took me about an hour, because the last exercise was very difficult for me."),
    ('Have you made a checklist this week?', '· tuần này bạn đã lập danh sách việc cần làm chưa', 'Yes, I have. / No, not yet. …',
     ['Yes, I have.', 'I made one', 'on Monday', 'for my exams.'], "Yes, I have. I made one on Monday for my exams, and I've already ticked three things. I still have two things to do."),
    ('Which job have you already done for tomorrow?', '· việc nào cho ngày mai bạn đã làm rồi', 'I’ve already …',
     ["I've already", 'packed my school bag', 'and printed', 'my project.'], "I've already packed my school bag and printed my project. I've also put my uniform on the chair, so I'm ready for tomorrow."),
    ('What haven’t you finished yet?', '· việc gì bạn chưa làm xong', 'I haven’t … yet. I’m still …',
     ["I haven't finished", 'my English essay yet.', "I'm still", 'writing the conclusion.'], "I haven't finished my English essay yet. I'm still writing the conclusion, and I need to check the spelling before Friday."),
    ('How do you get organised when you are busy?', '· khi bận bạn sắp xếp công việc thế nào', 'When I’m busy, I …',
     ["When I'm busy,", 'I write a checklist', 'and do', 'the hardest task first.'], "When I'm busy, I write a checklist and do the hardest task first. Then I don't get so tired, and I feel good when I tick each task."),
]
CUE = dict(
    h='Part 2 · Describe a project you are working on',
    card='Describe a project that you are working on at the moment.',
    points=['what the project is and when the deadline is', 'what you have already done', 'what you haven’t done yet'],
    explain='and explain how you feel about the project.',
    lines=[
        ('What the project is and the deadline', '· dự án gì, hạn chót', 'Our project is … . The deadline is …',
         ['Our project is', 'a poster about recycling.', 'The deadline is', 'next Monday.'], 'Our project is a poster about recycling for the school hall. The deadline is next Monday.'),
        ('Already done', '· đã làm xong', 'We have already … , and … has just …',
         ['We have already', 'collected the information,', 'and Minh has just', 'drawn the pictures.'], 'We have already collected the information, and Minh has just drawn the pictures.'),
        ('What you haven’t done yet', '· chưa làm xong việc gì', 'We still haven’t … because …',
         ["We still haven't", 'written the labels', 'because the printer', 'is broken.'], "We still haven't written the labels because the printer is broken."),
        ('How you feel', '· cảm thấy thế nào', 'I feel … , but … will …',
         ['I feel', 'a little worried,', 'but Lan will', 'print the labels on Saturday.'], 'I feel a little worried, but Lan will print the labels at home on Saturday, so I think we will finish on time.'),
    ],
    model='I’d like to talk about a group project that I am working on at the moment. We are making a poster about recycling for the school hall, and the deadline is next Monday morning. So far, we have already collected all the information from the internet and from our science book. Minh has just finished the drawings, and they look great. I have already written the title and the short introduction. However, some tasks are still in progress. We still haven’t written the labels for the pictures, because the school printer is broken and nobody has repaired it yet. We have also run out of coloured paper. To solve the problem, Lan will print the labels at home on Saturday, and I will buy some paper on my way home tomorrow. On Sunday afternoon we will meet at my house, stick everything on the poster and check it together. I feel a little worried, but I think we will finish on time.',
)
SP3 = [
    ('Why do projects sometimes finish late?', '· vì sao dự án đôi khi trễ hạn', 'Projects finish late when … . For example, …',
     ['Projects finish late', 'when people', "don't plan", 'their time well.'], "Projects finish late when people don't plan their time well. For example, a group may start a few days before the deadline. Sometimes one person is ill or the printer breaks, so it is a good idea to finish a few days early."),
    ('How can a team divide work fairly?', '· chia việc công bằng thế nào', 'A team can … , so everyone …',
     ['A team can', 'make a list of tasks', 'and give each person', 'one or two jobs.'], 'A team can make a list of tasks and give each person one or two jobs, so everyone does a similar amount of work. It is also fair to think about what each person is good at. For example, a good artist can do the drawings.'),
    ('What should a useful progress update tell the listener?', '· một bản cập nhật tiến độ hữu ích nên nói gì', 'It should say what … , what … and …',
     ['It should say', 'what is finished,', 'what is still in progress', 'and what the next step is.'], "It should say what is finished, what is still in progress and what the next step is. It should also say who needs help. For example, ‘We have finished the poster, but we haven't printed the labels yet, so Lan will print them tonight.’"),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("I always <B> after a long day at school. I go to bed at nine.", ["get tired", "get better", "get worse", "get organised"], "get tired = mệt"),
    ("You had a bad cold, but you're taking your medicine. You'll <B> soon.", ["get better", "get worse", "get tired", "get home"]),
    ("The traffic always <B> at 5 p.m. Thousands of people are going home.", ["gets worse", "gets better", "gets ready", "gets home"], "get worse = tệ hơn (gets worse)"),
    ("What time do you usually <B> after school? — At about half past five.", ["get home", "get ready", "get better", "get worse"]),
    ("Hurry up and <B>! The taxi is coming in five minutes.", ["get ready", "get home", "get worse", "get tired"]),
    ("I've written half of my report, and I have to <B> the other half by Friday.", ["finish", "repair", "break", "solve"]),
    ("The printer doesn't work. Can you <B> it?", ["repair", "complete", "organise", "label"]),
    ("Don't use that chair. It's <B>: one of the legs has come off.", ["broken", "untidy", "in progress", "complete"]),
    ("Your desk is very <B>. There are papers, cups and pens everywhere.", ["untidy", "broken", "complete", "in progress"]),
    ("There's a <B> with my computer: it won't turn on.", ["problem", "deadline", "checklist", "task"]),
    ("Please <B> the form and give it back to the secretary.", ["complete", "repair", "break", "run out of"], None, "V1"),
    ("The poster isn't finished yet. It's still <B>.", ["in progress", "complete", "broken", "untidy"], None, "V2"),
    ("My first <B> today is to send the emails. Then I'll print the photos.", ["task", "deadline", "checklist", "label"], None, "V3"),
    ("The <B> for the project is Friday at 5 p.m. Don't be late!", ["deadline", "task", "update", "checklist"], None, "V4"),
    ("Can you give me an <B> on the project? How much have you done?", ["update", "deadline", "task", "label"], None, "V5"),
    ("I made a <B> for the trip: passport ✓, tickets ✓, charger ✗.", ["checklist", "deadline", "update", "problem"]),
    ("Our class is going to <B> a party for the end of the year. Lan is buying the food.", ["organise", "repair", "break", "run out of"]),
    ("We worked together and <B>: now the printer works again.", ["solved the problem", "ran out of", "got worse", "got tired"], "solve a problem = giải quyết vấn đề (solved)"),
    ("We have <B> paper, so we can't print the posters. Can you buy some?", ["run out of", "solved", "organised", "completed"], "run out of = hết (have run out of)"),
    ("I have so many tasks this week. I need to <B>: make a list and do one thing at a time.", ["get organised", "get worse", "get tired", "get home"]),
]

TEST_G = [
    ("We have <B> finished the poster. Look, it's on the wall!", ["already", "yet", "still", "ever"], "already = đã … rồi (câu khẳng định)", "G1"),
    ("Lan has <B> printed the photos. They're still warm!", ["just", "yet", "still", "ever"], "just = vừa mới", "G2"),
    ("We have not put them up <B>.", ["yet", "already", "just", "still"], "câu phủ định → yet (cuối câu)", "G3"),
    ("They are <B> collecting information. They haven't finished.", ["still", "yet", "already", "ever"], "still = vẫn đang", "G4"),
    ("Good news! We have <B> the problem.", ["solved", "solve", "solving", "solves"], "have + V3: solved", "G5"),
    ("Have you finished <B>?", ["yet", "already", "still", "just"], "câu hỏi trung tính → yet (cuối câu)", "G6"),
    ("I've <B> sent you the file. Check your email now.", ["just", "yet", "still", "ever"], "just = vừa mới"),
    ("Has the printer been repaired <B>? — No, not yet.", ["yet", "already", "still", "just"], "câu hỏi → yet"),
    ("It's ten o'clock, and Minh <B> hasn't finished his homework.", ["still", "yet", "already", "just"], "still + phủ định: vẫn chưa"),
    ("Don't buy milk. I've <B> bought some.", ["already", "yet", "still", "ever"], "already = đã … rồi"),
    ("The shop <B> hasn't opened. We'll wait.", ["still", "yet", "already", "just"], "still hasn't = vẫn chưa"),
    ("I haven't <B> my homework yet.", ["done", "did", "do", "doing"], "haven't + V3: done"),
    ("She has already <B> the tickets.", ["bought", "buyed", "buy", "buying"], "buy → bought (V3)"),
    ("We've <B> got home. Let's have dinner.", ["just", "yet", "still", "ever"], "just = vừa mới"),
    ("The weather is <B> worse. Take a coat.", ["getting", "get", "got", "gets"], "is + getting (đang trở nên)"),
    ("I usually get <B> at 6 p.m. after work.", ["home", "to home", "at home", "the home"], "get home (không có to)"),
    ("Are you ready? — Not yet. I'm <B> getting dressed.", ["still", "yet", "already", "just"], "still + V-ing: vẫn đang"),
    ("Have they <B> left? The office is empty.", ["already", "yet", "still", "ever"], "câu hỏi ngạc nhiên (đã sớm vậy) → already"),
    ("My grandfather is <B> better after his operation.", ["getting", "get", "gets", "got"], "is + getting better"),
    ("<B> you got ready yet? The taxi is here.", ["Have", "Has", "Did", "Are"], "Have + you + V3 + yet?"),
]
