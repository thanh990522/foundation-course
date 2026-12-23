# -*- coding: utf-8 -*-
"""Lesson 19 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 19.
Listening: VOA LLE Lesson 27 + Lesson 43 transcripts (voa/19_p1.txt, 19_p2.txt). Passage 3 kept from the draft (Smithsonian)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 19
LESSON = dict(
    num="19", file="Lesson19_Phones_and_Online_Life.html",
    title="Phones & Online Life", h1="Phones & online life", h1sub="Which file do I need to upload?",
    src="Lesson 19 · A1 → A2 · V16, V17 · G43, G46, G42", icons="📱💻📧🔋📶🔔",
    nav_vocab="📱", prev="18", vocab_tag="Phones · online · 20 words + extras",
    vocab_title="Phones & online life · 20 lesson words + extras",
    grammar_tag="what / which / how · questions &amp; negatives review",
    g1_label="Questions &amp; negatives", g1_title="1 · what / which / how · do / does / be · don’t / doesn’t",
    sp1_label="Part 1 · phone habits", sp1_h3="Part 1 · Interview: your phone habits", main="#5b3fa0",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "go + to: đi đến đích", "at: tại một điểm (bus stop)", "across: sang bên kia cầu", "along: đi dọc theo con đường",
    "through: đi xuyên qua đường hầm", "it → does it take?", "It + takes", "return ticket = vé khứ hồi",
    "get off = xuống xe", "fare = giá vé"])

VOCAB = [
    ("1 · Devices · thiết bị", [
        ("computer", "/kəmˈpjuːtə/", "máy tính", "a machine for working with digital information", "I use a computer in class.", "💻"),
        ("screen", "/skriːn/", "màn hình", "the surface that shows pictures and words", "My phone screen is very bright.", "🖥️"),
        ("keyboard", "/ˈkiːbɔːd/", "bàn phím", "the set of keys you type with", "Use the keyboard to enter your name.", "⌨️"),
        ("charger", "/ˈtʃɑːdʒə/", "bộ sạc", "a device used to put power into a battery", "Can I borrow your charger?", "🔌"),
        ("battery", "/ˈbætəri/", "pin", "the part of a device that holds electrical power", "My phone battery is nearly empty.", "🔋"),
    ]),
    ("2 · Calls & messages · cuộc gọi, tin nhắn", [
        ("phone number", "/ˈfəʊn ˌnʌmbə/", "số điện thoại", "the number you use to call someone", "What is your phone number?", "📞"),
        ("call", "/kɔːl/", "gọi điện", "use a phone to speak to someone", "I call my grandmother every Sunday.", "☎️"),
        ("text", "/tekst/", "tin nhắn văn bản; nhắn tin", "a written message sent by phone", "Send me a text when you arrive.", "💬"),
        ("voicemail", "/ˈvɔɪsmeɪl/", "thư thoại", "a spoken message that you leave when someone does not answer", "I left a voicemail for my teacher.", "📳"),
        ("message", "/ˈmesɪdʒ/", "lời nhắn, tin nhắn", "information sent from one person to another", "I got a message about the lesson.", "✉️"),
        ("notification", "/ˌnəʊtɪfɪˈkeɪʃn/", "thông báo", "an alert about a new event or message", "I got a notification from the app.", "🔔"),
    ]),
    ("3 · Email & files · thư điện tử, tệp", [
        ("email", "/ˈiːmeɪl/", "thư điện tử", "a message sent over the internet", "I sent an email with my homework.", "📧"),
        ("address", "/əˈdres/", "địa chỉ", "the details that say where someone can be reached", "What is the school’s email address?", "📮"),
        ("attachment", "/əˈtætʃmənt/", "tệp đính kèm", "a file sent with an email or a message", "The photo is an attachment.", "📎"),
        ("download", "/ˌdaʊnˈləʊd/", "tải xuống", "copy a file from the internet to your device", "Download the notes before class.", "📥"),
        ("upload", "/ˌʌpˈləʊd/", "tải lên", "send a file from your device to a website or an online service", "Upload your photo to the class page.", "📤"),
    ]),
    ("4 · Accounts · tài khoản", [
        ("username", "/ˈjuːzəneɪm/", "tên người dùng", "the name you enter to use an account", "Type your username at the top.", "👤"),
        ("password", "/ˈpɑːswɜːd/", "mật khẩu", "secret letters or numbers used to open an account", "Keep your password private.", "🔑"),
        ("contact", "/ˈkɒntækt/", "người liên hệ", "a person whose details you keep so you can reach them", "I added my new classmate as a contact.", "📇"),
        ("app", "/æp/", "ứng dụng", "a program for a phone or computer", "This app helps me learn English.", "📱"),
    ]),
    ("5 · Online · trực tuyến", [
        ("Wi-Fi", "/ˈwaɪfaɪ/", "mạng không dây", "a wireless way to connect to the internet", "The library has free Wi-Fi.", "📶"),
        ("online", "/ˌɒnˈlaɪn/", "trực tuyến", "connected to or using the internet", "I do my English homework online.", "🌐"),
        ("turn off", "/ˌtɜːn ˈɒf/", "tắt", "stop a machine or a feature from working", "I turn off notifications when I study.", "📴"),
    ]),
]

MATCH = {
    "left": ["password", "username", "contact", "attachment", "download", "upload", "Wi-Fi", "charger", "battery", "notification"],
    "right": [
        ("a", "a wireless way to connect to the internet"),
        ("b", "a file sent with an email or a message"),
        ("c", "secret letters or numbers used to open an account"),
        ("d", "an alert about a new event or message"),
        ("e", "send a file from your device to a website or an online service"),
        ("f", "the part of a device that holds electrical power"),
        ("g", "the name you enter to use an account"),
        ("h", "copy a file from the internet to your device"),
        ("i", "a device used to put power into a battery"),
        ("j", "a person whose details you keep so you can reach them"),
    ],
    "key": {"1": "c", "2": "g", "3": "j", "4": "b", "5": "h", "6": "e", "7": "a", "8": "i", "9": "f", "10": "d"},
}

SPELL = [
    ("mật khẩu", "password", "L19-V1"), ("tên người dùng", "username", "L19-V2"), ("người liên hệ", "contact", "L19-V3"),
    ("tệp đính kèm", "attachment", "L19-V4"), ("tải xuống", "download", "L19-V5"),
    ("tải lên", "upload", ""), ("bộ sạc", "charger", ""), ("pin", "battery", ""), ("bàn phím", "keyboard", ""), ("màn hình", "screen", ""),
]

BANK = {
    "words": ["password", "charger", "attachment", "download", "upload", "Wi-Fi", "battery", "notification", "voicemail", "contact"],
    "items": [
        ("Never tell anyone your ", ". Keep it private.", "password"),
        ("My phone is almost dead. Can I borrow your ", "?", "charger"),
        ("I can't open the ", ". Can you send the file again?", "attachment"),
        ("Please ", " the class notes from the website before the lesson.", "download"),
        ("You need to ", " your homework to the class page by Friday.", "upload"),
        ("The café has free ", ", so I can go online there.", "Wi-Fi"),
        ("My phone ", " runs out quickly when I watch videos.", "battery"),
        ("I got a ", " from my learning app: 'Time for your daily lesson!'", "notification"),
        ("My teacher didn't answer, so I left a ", ".", "voicemail"),
        ("I saved my new classmate's number as a ", " on my phone.", "contact"),
    ],
}

GRAMMAR = [
    ("Từ để hỏi: what · which · how · how often · where · who · why", ["Từ hỏi", "Hỏi về", "Ví dụ"], [
        ["<b>What</b>", "thông tin mở (cái gì)", "[[What]] is your username? · [[What]] app is that?"],
        ["<b>Which</b>", "lựa chọn trong một nhóm đã biết", "[[Which]] app do you use? · [[Which]] file is correct, A or B?"],
        ["<b>How</b>", "cách thức (bằng cách nào)", "[[How]] do you upload a photo? — Click the blue button."],
        ["<b>How often</b>", "mức độ thường xuyên", "[[How often]] do you check email? — Twice a day."],
        ["<b>Where · Who · Why</b>", "nơi chốn · người · lý do", "[[Where]] is your charger? · [[Who]] is calling? · [[Why]] does she turn off notifications?"],
    ], "<b>What</b> = nhiều khả năng, không giới hạn · <b>Which</b> = chọn trong vài thứ đã biết. Hỏi số điện thoại: <i>What is your phone number?</i> (không dùng Which)."),
    ("Câu hỏi: do / does hay am / is / are?", ["Loại câu", "Cấu trúc", "Ví dụ"], [
        ["Động từ thường", "(Wh-) + <b>do / does</b> + S + V nguyên mẫu?", "How often [[do]] you check email? · Why [[does]] she turn off notifications?"],
        ["Động từ be", "(Wh-) + <b>am / is / are</b> + S …?", "[[Is]] your phone battery low? · Where [[is]] your charger?"],
        ["Trả lời ngắn", "Yes, S + do / does / is. · No, S + don’t / doesn’t / isn’t.", "Does he use this app? — Yes, he [[does]]. · Is it full? — No, it [[isn’t]]."],
    ], "Sau <b>does</b> luôn dùng động từ nguyên mẫu: <i>Does she <b>use</b> …?</i> (không <i>uses</i>)."),
    ("Câu phủ định", ["Chủ ngữ", "Cấu trúc", "Ví dụ"], [
        ["I · you · we · they", "<b>don’t / do not</b> + V", "I [[do not]] share my password. · We [[don’t]] text in class."],
        ["he · she · it", "<b>doesn’t / does not</b> + V", "He [[doesn’t]] read his voicemail. · My phone [[doesn’t]] connect here."],
        ["với be", "<b>am not · isn’t · aren’t</b>", "The battery [[isn’t]] full. · The files [[aren’t]] ready."],
    ], "Không dùng <b>don’t</b> với be: <i>The battery isn’t full</i> (không <i>doesn’t full</i>)."),
]
ERRORS = [
    ("What she downloads after class?", "What does she download after class?"),
    ("Does he uses this keyboard?", "Does he use this keyboard?"),
    ("She don’t read her voicemail at work.", "She doesn’t read her voicemail at work."),
    ("How you send an attachment?", "How do you send an attachment?"),
    ("Which is your phone number?", "What is your phone number?"),
    ("Do your battery low?", "Is your battery low?"),
]

GP1 = gp1(N, ["chọn một trong hai ứng dụng → Which", "hỏi cách thức → How", "hỏi thông tin mở → What",
              "he → does", "Does + V nguyên mẫu", "my phone = it → doesn’t + V", "be: Is the computer on?", "we → don’t + V"])

GP1B = [
    ("", " app do you use? (Which / Where)", "Which", "Which", "L19-G1"),
    ("How often ", " you check email?", "do", "do", "L19-G2"),
    ("", " is your charger? (Where / Who)", "Where", "Where", "L19-G3"),
    ("Why ", " she turn off notifications?", "does", "does", "L19-G4"),
    ("I ", " not share my password.", "do", "do", "L19-G5"),
    ("", " your phone battery low? (Is / Do)", "Is", "Is", "L19-G6"),
    ("My brother ", " use voicemail. He only sends texts. (−)", "doesn't|does not|doesn’t", "doesn't", ""),
    ("", " do you upload a photo? — Click the blue button.", "How", "How", ""),
]

GP2 = [
    ("which / app / you / use / every day → <b>(?)</b>", "Which app do you use every day?", "Which app do you use every day"),
    ("how often / she / check / her email → <b>(?)</b>", "How often does she check her email?", "How often does she check her email"),
    ("my phone / not / connect / to the Wi-Fi → <b>(−)</b>", "My phone doesn't connect to the Wi-Fi.", "My phone doesn't connect to the Wi-Fi|My phone does not connect to the Wi-Fi|My phone doesn't connect to the WiFi"),
    ("the battery / full → <b>(?)</b>", "Is the battery full?", "Is the battery full"),
    ("what / your username → <b>(?)</b>", "What is your username?", "What is your username|What's your username"),
    ("we / not / share / our passwords → <b>(−)</b>", "We don't share our passwords.", "We don't share our passwords|We do not share our passwords"),
]

GP3 = [
    ("What she downloads after class?", "What does she download after class?", "What does she download after class", "Wh- + does + S + V nguyên mẫu"),
    ("Does he uses this keyboard?", "Does he use this keyboard?", "Does he use this keyboard", "Does + V nguyên mẫu"),
    ("She don’t read her voicemail at work.", "She doesn’t read her voicemail at work.", "She doesn't read her voicemail at work|She does not read her voicemail at work|She doesn’t read her voicemail at work", "she → doesn’t"),
    ("How you send an attachment?", "How do you send an attachment?", "How do you send an attachment", "thiếu do"),
    ("Which is your phone number?", "What is your phone number?", "What is your phone number|What's your phone number", "thông tin mở → What"),
    ("Do your battery low?", "Is your battery low?", "Is your battery low", "low là tính từ → dùng be"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA19", title="Anna can’t come in to work", src="../audio/L19_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 27: I Can’t Come In",
    form_title="ANNA IS SICK · TWO PHONE CALLS", example=("Anna’s city:", "Washington, D.C."),
    sections=[
        ("Call 1 · to her boss", [
            ("Anna calls Ms. ", ", her boss.", "Weaver"),
            ("Anna says she can’t come to ", " today.", "work"),
            ("Yesterday morning, Anna ", " for hours.", "painted"),
            ("In the afternoon, she cut ", ".", "wood"),
            ("Last week, Caty had the ", ".", "flu"),
            ("Caty says Anna should call her ", ".", "doctor"),
        ]),
        ("Call 2 · to Dr. Bennett", [
            ("Anna has a sore ", ".", "throat"),
            ("She also has a ", ".", "cough"),
            ("The first time, the thermometer was in her hot cup of ", ".", "coffee"),
            ("The second time, the thermometer says ", " degrees.", "100.5"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["Ms. Weaver", "come to work today", "I painted for hours", "I cut wood", "I had the flu", "You should call your doctor",
                                "I have a sore throat", "I have a cough", "in my hot cup of coffee", "100.5 degrees"], stop="Quiz")

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB19", title="Time for Plan B", src="../audio/L19_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 43: Time for Plan B",
    qs=[
        ("What is Anna teaching tonight?", ["a piano class", "a ukulele class", "an English class"], 1),
        ("How is Anna planning to get to her class?", ["by Metro", "by bicycle", "by taxi"], 0),
        ("What does Anna lose?", ["her phone", "her keys", "her wallet"], 2),
        ("Why can’t Marsha help?", ["She is at a restaurant.", "She has to give a big presentation.", "She is already on a flight."], 1),
        ("Where is Jonathan when Anna calls?", ["at the airport", "at Anna’s apartment", "at a coffee shop"], 0),
        ("Who is Jonathan with?", ["his teacher", "his mother", "his cousin"], 1),
        ("What is Ashley doing when Anna calls?", ["babysitting", "shopping", "teaching a class"], 0),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["teaching my ukulele class", "ride the Metro", "I lost my wallet", "give a big presentation in one hour",
                                "at the airport", "with my mother", "babysitting"])

# ---------------- reading ----------------
P1_TITLE = "How I use my phone"
P1 = [
    p1_syllabus(N),
    "Last month, I tested my habits for one week. I wrote down how often I checked my phone and which apps I opened. The results surprised me. I checked my messages more than forty times a day, but I really needed my phone for only about half of those times.",
    "Now I leave my phone in another room when I do my homework. I check it after I finish, and I answer my friends then. Nobody is angry with me because I reply an hour later. My marks are better, and I feel calmer.",
]
P1_TFNG = [
    ("The writer’s learning app sends a vocabulary activity every morning.", "TRUE"),
    ("The writer often forgets the charger.", "FALSE"),
    ("The writer keeps important contacts only on the phone.", "FALSE", "L19-R4 · the writer also keeps them in a notebook."),
    ("The writer’s parents check the children’s messages every evening.", "NOT GIVEN"),
    ("During the test week, the writer checked messages more than forty times a day.", "TRUE"),
    ("The writer’s friends use the same learning app.", "NOT GIVEN"),
]
P1_SC = [
    ("The writer usually finishes the vocabulary activity before ", ".", "school", "school", "L19-R2"),
    ("At home, the writer downloads class notes using the ", ".", "Wi-Fi|WiFi|wifi|our Wi-Fi", "Wi-Fi"),
    ("Before sending homework, the writer checks that the correct ", " is included.", "attachment", "attachment"),
    ("They turn off unnecessary notifications because they ", " their work.", "interrupt", "interrupt", "L19-R3"),
    ("The parents tell the children to keep their ", " private.", "passwords", "passwords"),
    ("Now the writer leaves the phone in another ", " during homework.", "room", "room"),
]

P2_TITLE = "One message, two problems"
P2 = [
    ("A", "Nhi, Leo and Ben are working on a class project about recycling in their city. It is due on Friday morning. Each student has a different job: Nhi writes the text, Leo finds the pictures, and Ben checks the facts. On Wednesday at four o'clock, Nhi sends an email to the two boys. The subject line says 'Friday Project'. She attaches their notes and asks the boys to add a picture to the first page."),
    ("B", "After dinner, Leo replies: 'Which file do you mean? The attachment doesn't open.' Nhi checks the email on her computer, and she sees the problem at once. She didn't attach the file itself. She sent a link to a private folder, and only she has the password for it."),
    ("C", "Nhi downloads the notes from the folder and saves them as a PDF. Then she sends a new email with the correct attachment. This time Leo can open it. He uploads a photo of the recycling centre near his house and sends Nhi a text: 'How does it look?'"),
    ("D", "Ben still doesn't reply, but there is a simple reason. On his way home, his phone battery ran out, and his charger is at his cousin's house. At eight o'clock, he finally reads the email on the family computer, which his mother lets him use for half an hour. He says sorry and adds a short paragraph to the project."),
    ("E", "By nine o'clock, all three students can see the same file. They agree on two new rules for group work. First, they will write useful details in the subject line, for example 'Project – notes – please add a photo'. Second, if a class email is urgent, they will send a short text too."),
]
P2_MATCH = [
    ("what the project is about", "A"),
    ("the reason one student could not answer quickly", "D"),
    ("a question about a file", "B"),
    ("two rules for the future", "E"),
    ("a photo of a place near a student’s home", "C"),
]
P2_WORDS = [("A", "text"), ("B", "voicemail"), ("C", "link"), ("D", "charger"), ("E", "keyboard"), ("F", "PDF"), ("G", "subject line"), ("H", "password")]
P2_SUMMARY_TITLE = "Sharing the project file"
P2_SUMMARY = ("Nhi wanted to share the project notes, but by mistake she sent a {18} to a private folder. She then saved the notes as a {19} and sent them again. "
              "Ben could not reply quickly because his {20} was at his cousin's house. In future, the students will write clear details in the {21}, "
              "and they will send a {22} when an email is urgent.")
P2_SUMMARY_KEY = {18: "C", 19: "F", 20: "D", 21: "G", 22: "A"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "a person’s voice from a different place."),
    ("B", "in 1876."),
    ("C", "like a tiny computer."),
    ("D", "when the other person is in class."),
    ("E", "the need to communicate."),
    ("F", "a photo of Thomas Watson."),
    ("G", "only for voice calls."),
]
P3_STEMS = [
    ("Alexander Graham Bell received a telephone patent", "B"),
    ("With Bell’s new device, a person could hear", "A"),
    ("Today a smartphone can work", "C"),
    ("A text can be more useful than a call", "D"),
    ("The objects have changed, but the collection shows that people still have", "E"),
]
P3_MCQ = [
    ("Who heard Bell’s words through the telephone on March 10?", ["a Smithsonian guide", "Thomas Watson", "a friend in another city", "a newspaper reporter"], 1),
    ("According to paragraph D, when is a call most helpful?", ["when someone needs an answer now", "when you need to save an address", "when the other person is in class", "when you want to send a document"], 0),
    ("In paragraph E, why is a text better for a meeting tomorrow?", ["It is cheaper than a call.", "It gives your friend something to check later.", "It is faster than a call.", "Your friend cannot answer calls."], 1),
    ("What is the main idea of the passage?", [
        "Old phones were better than smartphones.",
        "Phones have changed a lot, but people still use them to reach each other.",
        "A text is always better than a call.",
        "Bell invented the smartphone."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Phone time on school days and at the weekend (80–100 words)', h='Task 1 · How long do they use their phones?',
    task=task_text('The bar chart below shows how many hours a day 30 students use their phones on school days and at the weekend.'),
    chart=dict(kind='bar', title='How many hours a day 30 students use their phones', unit='Number of students', what='students',
               cat_head='Phone time a day', cats=['Less than 1 hour', '1–2 hours', '2–3 hours', 'More than 3 hours'],
               series=[('On school days', [8, 12, 7, 3]), ('At the weekend', [2, 7, 11, 10])], max=12, step=2),
    outline=[
        ('Introduction', 'One sentence: what does the chart show? Use your own words, do not copy the title.', 'What does the chart show? Which two times?',
         ['The bar chart shows how long … use their phones', 'on school days and at the weekend']),
        ('Overview', 'Start with <b>Overall, …</b> Say the most common phone time for each part of the week.', 'What is the main point?',
         ['Overall, phone time is usually … on school days', 'but … at the weekend']),
        ('Details 1<br>School days', 'Give the numbers for school days.', 'How many students use their phones for 1–2 hours?',
         ['On school days, twelve students use their phones for …', 'eight use them for less than one hour', 'Only three students …']),
        ('Details 2<br>Weekend', 'Give the numbers for the weekend.', 'What changes at the weekend?',
         ['At the weekend, eleven students …', 'ten use them for over three hours', 'Only two students …']),
    ],
    model=[
        'The bar chart shows the daily phone time of 30 students on school days and at the weekend.',
        'Overall, phone time is usually one to two hours on school days, but two to three hours at the weekend.',
        'On school days, twelve students use their phones for one to two hours, and eight use them for less than one hour. Only three use them for over three hours.',
        'At the weekend, eleven students use their phones for two to three hours, and ten use them for over three hours. Only two use them for less than an hour.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Notifications off while studying? (150–180 words)', h='Task 2 · Should students turn off notifications?',
    task='Some people think that students should turn off phone notifications while they are studying.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do I agree? Always, or with exceptions?',
         ['Some people think that …', 'I agree with this idea, but …', 'a few exceptions']),
        ('Body 1', 'Reason 1 + an example from your own study time.', 'What happens when a message arrives while I read?',
         ['Firstly, …', 'stop students from focusing', 'keep my attention on …', 'I often forget …']),
        ('Body 2', 'Reason 2 + an example and its result.', 'What happens after I check one message?',
         ['Secondly, …', 'one message leads to another app', 'For example, …', 'As a result, …']),
        ('Other view', 'Accept one point from the other side (exceptions). Then explain why your opinion is still stronger.', 'Parents? Group projects? Urgent messages?',
         ['Of course, …', 'keep a few alerts on', 'a message from a parent / a group project', 'However, …']),
        ('Conclusion', 'Repeat your opinion in different words and give a simple rule.', 'What rule can students follow?',
         ['In conclusion, …', 'turn off most notifications', 'check messages during short breaks']),
    ],
    model=[
        'Some people think that students should turn off phone notifications while they are studying. I agree with this idea, but I think there are a few exceptions.',
        'Firstly, notifications stop students from focusing. When I read a difficult text, I need to keep my attention on the whole paragraph. If I look at a new message halfway through, I often forget what I have read.',
        'Secondly, one message often leads to another app. For example, I check a message from a friend, and then I open a video app without thinking. As a result, a task that takes thirty minutes can take an hour.',
        'Of course, some students need to keep a few alerts on. They may be waiting for a message from a parent or working on a group project. However, they can turn on alerts only for these people.',
        'In conclusion, I believe students should turn off most notifications while they study and check their messages during short breaks.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('What do you use your phone for?', '· bạn dùng điện thoại để làm gì', 'I use my phone to … . I also …',
     ['I use my phone', 'to call my family', 'and to study English.', 'I also'], 'I use my phone to call my family and to study English. I also read the news on it every morning.'),
    ('Which app do you open most often?', '· ứng dụng nào bạn mở nhiều nhất', 'I open … most often because …',
     ['I open', 'my learning app', 'most often', 'because'], 'I open my learning app most often because it sends me a short lesson every day. It only takes ten minutes, so I never miss a lesson.'),
    ('How do you share class notes with your classmates?', '· chia sẻ ghi chép với bạn cùng lớp thế nào', 'We usually … . Sometimes we …',
     ['We usually', 'upload them', 'to a class folder.', 'Sometimes we'], 'We usually upload them to a class folder. Sometimes we send photos of our notes in the group chat, especially before a test.'),
    ('Do you leave voicemail messages?', '· có để lại thư thoại không', 'No, I don’t. / Yes, sometimes. I prefer … because …',
     ["No, I don't.", 'I prefer', 'sending a text', "because it's quicker."], "No, I don't. I prefer sending a text because it's quicker, and people can read it later. Also, I don't like listening to long voicemails."),
    ('When do you turn off notifications?', '· khi nào bạn tắt thông báo', 'I turn them off when … . I don’t …',
     ['I turn them off', 'when I study', 'and when I sleep.', "I don't want"], "I turn them off when I study and when I sleep. I don't want my phone to interrupt me, so I only check my messages in my breaks."),
]
CUE = dict(
    h='Part 2 · Describe an app that is useful to you',
    card='Describe an app that is useful to you.',
    points=['what the app does', 'how you use it', 'when you last needed it'],
    explain='and explain why you would or would not recommend it to a friend.',
    lines=[
        ('What it does', '· ứng dụng làm gì', 'I’d like to talk about … . It helps me …',
         ["I'd like to talk about", 'a dictionary app.', 'It helps me', 'find new words quickly.'], "I'd like to talk about a dictionary app. It helps me find new words quickly."),
        ('How you use it', '· bạn dùng thế nào', 'I usually … . I also …',
         ['I usually type', 'a word', 'and listen to', 'the pronunciation.'], 'I usually type a word and listen to the pronunciation. I also save new words in a list.'),
        ('Last time', '· lần gần nhất cần đến', 'Last week I needed it when …',
         ['Last week', 'I needed it', 'when I was reading', 'an English story.'], "Last week I needed it when I was reading an English story and didn't know the word 'attachment'."),
        ('Recommend?', '· có giới thiệu cho bạn bè không', 'I would recommend it because … . However, …',
         ['I would recommend it', "because it's free", 'and easy to use.', 'However,'], "I would recommend it because it's free and easy to use. However, it doesn't work without Wi-Fi."),
    ],
    model='I’d like to talk about a dictionary app that I use almost every day. It helps me find the meaning of new English words quickly, and it also shows example sentences. I usually type a word, read the Vietnamese meaning and then listen to the pronunciation. When a word is important, I save it in a list, and the app sends me a notification the next day so I can review it. Last week I really needed it. I was reading an English email from my teacher, and I didn’t know the word ‘attachment’. In ten seconds, the app gave me the answer. I would recommend this app to my friends because it’s free and very easy to use. However, it doesn’t work without Wi-Fi, so I always download the word lists before I travel. For me, it is the most useful app on my phone.',
)
SP3 = [
    ('When is a phone call more useful than a text?', '· khi nào gọi điện tốt hơn nhắn tin', 'I think a call is better when … . For example, …',
     ['I think a call is better', 'when you need', 'an answer quickly.', 'For example,'], 'I think a call is better when you need an answer quickly. For example, if you are lost, you can call your friend and ask for directions. A call is also better for bad news, because people can hear your voice and feel that you care.'),
    ('How can students share files clearly?', '· học sinh chia sẻ tệp rõ ràng bằng cách nào', 'They should … . They also shouldn’t …',
     ['They should', 'give the file', 'a clear name', 'and check the attachment.'], "They should give the file a clear name and check the attachment before they send it. They also shouldn't send big files without a message. For example, a short message like ‘Here is the final poster for Friday’ helps everyone understand the file."),
    ('Which phone habits can improve study time?', '· thói quen nào giúp học tốt hơn', 'In my opinion, students should … . This helps them …',
     ['In my opinion,', 'students should', 'turn off notifications', 'and put the phone away.'], 'In my opinion, students should turn off notifications and put the phone in another room. This helps them focus on one task. They can also use a timer: they study for thirty minutes and then check their phone for five minutes.'),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("I sent you an <B> this morning. Did you check your inbox?", ["email", "app", "keyboard", "screen"]),
    ("What's your email <B>? — It's lan.nguyen@school.edu.vn.", ["address", "password", "battery", "screen"]),
    ("I do my homework on the <B> in my bedroom. It has a big screen.", ["computer", "charger", "keyboard", "battery"]),
    ("The <B> of my phone is broken. I can't read my messages.", ["screen", "keyboard", "charger", "address"]),
    ("Some keys on my <B> don't work. I can't type the letter A!", ["keyboard", "screen", "battery", "app"]),
    ("I use a free <B> on my phone to learn new English words every day.", ["app", "keyboard", "screen", "address"]),
    ("I'm in a meeting, so I can't talk now. I'll <B> you later.", ["text", "download", "upload", "charge"]),
    ("Nobody answered my call, so I left a <B>: \"Hi, it's Minh. Please call me back.\"", ["voicemail", "keyboard", "username", "battery"]),
    ("Can I have your <B>? I want to call you about the project.", ["phone number", "password", "keyboard", "screen"]),
    ("Did you get my <B>? I sent it on Zalo an hour ago.", ["message", "keyboard", "charger", "screen"]),
    ("Don't tell anyone your <B>. Someone can open your bank account with it.", ["password", "username", "contact", "notification"], None, "V1"),
    ("Your <B> is \"lan_2010\". Type it on the login page with your password.", ["username", "password", "attachment", "contact"], None, "V2"),
    ("I saved my grandmother's number in my phone as a <B>, so I can find it quickly.", ["contact", "password", "attachment", "upload"], None, "V3"),
    ("I sent you an email with an <B>: a photo of our class. Please open it.", ["attachment", "address", "username", "password"], None, "V4"),
    ("This film is very big. It takes thirty minutes to <B> it to my phone.", ["download", "upload", "text", "contact"], None, "V5"),
    ("I want to <B> my holiday photos to Facebook so my friends can see them.", ["upload", "download", "turn off", "contact"]),
    ("This café has free <B>. The password is on the wall.", ["Wi-Fi", "battery", "charger", "keyboard"]),
    ("My phone is dying. Can I borrow your <B>? There's a socket next to the table.", ["charger", "keyboard", "screen", "voicemail"]),
    ("My phone <B> is very low: only 5%. I need to charge it.", ["battery", "screen", "keyboard", "username"]),
    ("I got a <B> from my bank app: \"You have received 500,000 dong.\"", ["notification", "attachment", "keyboard", "battery"]),
]

TEST_G = [
    ("<B> app do you use for messages, Zalo or Messenger?", ["Which", "Where", "Who", "How"], "Which = cái nào (chọn trong số có sẵn)", "G1"),
    ("How often <B> you check your email? — Twice a day.", ["do", "does", "are", "is"], "How often + do + you + V1", "G2"),
    ("<B> is your charger? — It's in my bag.", ["Where", "Who", "What", "When"], "Where = ở đâu", "G3"),
    ("Why <B> she turn off notifications? — Because they disturb her.", ["does", "do", "is", "has"], "Why + does + she + V1", "G4"),
    ("I do <B> share my password with anyone.", ["not", "no", "don't", "never"], "do not + V1", "G5"),
    ("<B> your phone battery low? — Yes, it's only 10%.", ["Is", "Do", "Does", "Are"], "battery low là tính từ → Is …?", "G6"),
    ("<B> do you use your computer for? — For homework and films.", ["What", "Which", "Who", "Where"], "What … for? = để làm gì"),
    ("<B> do you call your grandparents? — Every Sunday.", ["How often", "How much", "Which", "Who"], "How often = bao lâu một lần"),
    ("<B> is your new phone? — It's 5 million dong.", ["How much", "How many", "How often", "Which"], "hỏi giá: How much"),
    ("<B> is calling you? — It's my mum.", ["Who", "Where", "Which", "How"], "Who = ai"),
    ("My grandmother <B> use a computer. She prefers the phone.", ["doesn't", "don't", "isn't", "not"], "she + doesn't + V1"),
    ("We <B> have Wi-Fi at home at the moment. It's broken.", ["don't", "doesn't", "aren't", "not"], "we + don't + V1"),
    ("<B> you got a charger? — Yes, here you are.", ["Have", "Do", "Are", "Has"], "Have you got …?"),
    ("The Wi-Fi <B> working. Can you check it?", ["isn't", "doesn't", "don't", "aren't"], "be + not + V-ing (isn't working)"),
    ("<B> your brother have a laptop? — No, he doesn't.", ["Does", "Do", "Is", "Has"], "Does + he + V1? → No, he doesn't."),
    ("<B> it easy to download the app? — Yes, very easy.", ["Is", "Does", "Do", "Are"], "Is it + tính từ …?"),
    ("<B> does the phone shop open? — At nine o'clock.", ["When", "Which", "Who", "Where"], "When = khi nào"),
    ("<B> do you spell your username? — L-A-N-2-0-1-0.", ["How", "What", "Which", "Who"], "How do you spell …?"),
    ("I can't call you. My phone <B> any battery left.", ["doesn't have", "don't have", "isn't have", "not have"], "my phone (it) + doesn't have"),
    ("<B> you online now? — Yes, I'm on Zalo.", ["Are", "Do", "Is", "Does"], "be + online → Are you …?"),
]
