# -*- coding: utf-8 -*-
"""Lesson 24 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 24.
Listening: VOA LLE Lesson 22 + Lesson 45 transcripts (voa/24_p1.txt, 24_p2.txt). Passage 3 kept from the draft (UNESCO, Hoi An)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 24
LESSON = dict(
    num="24", file="Lesson24_A_Holiday_to_Remember.html",
    title="A Holiday to Remember", h1="A holiday to remember", h1sub="Who planned the trip? What did you see?",
    src="Lesson 24 · A1 → A2 · V18, V32 · G12, G44", icons="🧳✈️🏖️🏛️🎁🗺️",
    nav_vocab="🧳", prev="23", vocab_tag="Holidays · travel · 20 words + extras",
    vocab_title="A holiday to remember · 20 lesson words + extras",
    grammar_tag="did / didn’t · Did you …? · Who booked …? / Who did you meet?",
    g1_label="did / didn’t · Who", g1_title="1 · Past simple: didn’t · Did you …? · Who + V2?",
    sp1_label="Part 1 · your last trip", sp1_h3="Part 1 · Interview: your last trip", main="#876136",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "go → went", "meet → met", "take → took", "explore → explored", "invite → invited", "left too late → missed the bus",
    "buy → bought", "spend → spent", "yesterday = hôm qua", "in the end = cuối cùng"])

VOCAB = [
    ("1 · Documents & money · giấy tờ, tiền", [
        ("passport", "/ˈpɑːspɔːt/", "hộ chiếu", "an official document you need to travel to another country", "Don’t forget your passport!", "🛂"),
        ("visa", "/ˈviːzə/", "thị thực", "an official mark or paper that lets you enter a country", "Did you need a visa for the trip?", "📄"),
        ("currency", "/ˈkʌrənsi/", "tiền tệ", "the kind of money a country uses", "We changed some money into the local currency.", "💱"),
        ("travel insurance", "/ˈtrævl ɪnˌʃʊərəns/", "bảo hiểm du lịch", "an agreement that pays you if something goes wrong on a trip", "We bought travel insurance before the holiday.", "🛡️"),
        ("boarding pass", "/ˈbɔːdɪŋ pɑːs/", "thẻ lên máy bay", "a card you show to get on a plane", "Show your boarding pass at the gate.", "🎫"),
    ]),
    ("2 · Airport & station · sân bay, nhà ga", [
        ("airport", "/ˈeəpɔːt/", "sân bay", "a place where planes take off and land", "We got to the airport two hours early.", "✈️"),
        ("departure", "/dɪˈpɑːtʃə/", "sự khởi hành", "the act of leaving a place", "Check the departure time on your ticket.", "🛫"),
        ("arrival", "/əˈraɪvl/", "sự đến nơi", "the act of reaching a place", "Our arrival in Da Nang was at noon.", "🛬"),
        ("delay", "/dɪˈleɪ/", "sự chậm trễ", "a time when something happens later than planned", "Our train had a delay, so we arrived after lunch.", "⏱️"),
        ("suitcase", "/ˈsuːtkeɪs/", "va li", "a large bag with a handle for carrying clothes on a trip", "My suitcase was too heavy.", "🧳"),
    ]),
    ("3 · Planning · lên kế hoạch", [
        ("holiday", "/ˈhɒlədeɪ/", "kỳ nghỉ", "a time when you do not work or study and often travel", "During our last holiday, we went to the sea.", "🌴"),
        ("journey", "/ˈdʒɜːni/", "hành trình", "the act of travelling from one place to another", "The journey took six hours.", "🛤️"),
        ("itinerary", "/aɪˈtɪnərəri/", "lịch trình", "a plan of where you will go and when on a trip", "We wrote a short itinerary before leaving.", "🗒️"),
        ("accommodation", "/əˌkɒməˈdeɪʃn/", "chỗ ở", "a place to stay, for example a hotel or a guest house", "We chose simple accommodation near the beach.", "🏨"),
        ("pack", "/pæk/", "xếp đồ (vào va li)", "put things into a bag or suitcase for a trip", "I packed my bags the night before.", "🎒"),
        ("road trip", "/ˈrəʊd trɪp/", "chuyến đi đường dài bằng ô tô", "a long journey by car to visit many places", "Anna and Marsha went on a road trip.", "🚗"),
    ]),
    ("4 · Places · địa điểm", [
        ("beach", "/biːtʃ/", "bãi biển", "an area of sand or small stones next to the sea", "We walked along the beach every evening.", "🏖️"),
        ("museum", "/mjuˈziːəm/", "bảo tàng", "a building where you can look at old or interesting things", "We visited a small history museum.", "🏛️"),
    ]),
    ("5 · Things to do · hoạt động", [
        ("sightseeing", "/ˈsaɪtsiːɪŋ/", "tham quan", "visiting interesting places as a tourist", "The next day, we went sightseeing.", "📷"),
        ("guided tour", "/ˌɡaɪdɪd ˈtʊə/", "chuyến tham quan có hướng dẫn", "a visit to a place with a person who explains things", "We did not join the guided tour.", "🚩"),
        ("guide", "/ɡaɪd/", "hướng dẫn viên", "a person who shows visitors a place and explains its history", "Our guide told us about the old harbour.", "🧑‍🏫"),
        ("local food", "/ˌləʊkl ˈfuːd/", "đồ ăn địa phương", "food that people in a place usually cook and eat", "We tried some local food in the old town.", "🍜"),
        ("souvenir", "/ˌsuːvəˈnɪə/", "quà lưu niệm", "a small thing you buy to remember a place", "I bought a lantern as a souvenir.", "🎁"),
    ]),
]

MATCH = {
    "left": ["accommodation", "itinerary", "sightseeing", "local food", "guided tour", "travel insurance", "boarding pass", "departure", "arrival", "delay"],
    "right": [
        ("a", "a card you show to get on a plane"),
        ("b", "a place to stay, for example a hotel or a guest house"),
        ("c", "the act of reaching a place"),
        ("d", "visiting interesting places as a tourist"),
        ("e", "a time when something happens later than planned"),
        ("f", "a plan of where you will go and when on a trip"),
        ("g", "food that people in a place usually cook and eat"),
        ("h", "the act of leaving a place"),
        ("i", "a visit to a place with a person who explains things"),
        ("j", "an agreement that pays you if something goes wrong on a trip"),
    ],
    "key": {"1": "b", "2": "f", "3": "d", "4": "g", "5": "i", "6": "j", "7": "a", "8": "h", "9": "c", "10": "e"},
}

SPELL = [
    ("chỗ ở", "accommodation", "L24-V1"), ("lịch trình", "itinerary", "L24-V2"), ("tham quan", "sightseeing", "L24-V3"),
    ("đồ ăn địa phương", "local food", "L24-V4"), ("chuyến tham quan có hướng dẫn", "guided tour", "L24-V5"),
    ("hộ chiếu", "passport", ""), ("va li", "suitcase", ""), ("quà lưu niệm", "souvenir", ""), ("bảo tàng", "museum", ""), ("sự chậm trễ", "delay", ""),
]

BANK = {
    "words": ["holiday", "passport", "visa", "currency", "suitcase", "journey", "airport", "beach", "museum", "souvenir"],
    "items": [
        ("We are going on ", " to Phu Quoc next week.", "holiday"),
        ("You can't travel to another country without a ", ".", "passport"),
        ("Some countries ask visitors to get a ", " before they arrive.", "visa"),
        ("The euro is the ", " in France and Spain.", "currency"),
        ("My ", " is full. I can't close it!", "suitcase"),
        ("The ", " from Hanoi to Sa Pa took about six hours by bus.", "journey"),
        ("Our flight leaves at seven, so we need to be at the ", " by five.", "airport"),
        ("The water was warm, so we swam at the ", " every morning.", "beach"),
        ("On the rainy day, we visited a history ", ".", "museum"),
        ("I bought a small lantern as a ", " of Hoi An.", "souvenir"),
    ],
}

GRAMMAR = [
    ("Quá khứ đơn: phủ định", ["Loại động từ", "Cấu trúc", "Ví dụ"], [
        ["Động từ thường", "S + <b>didn’t / did not</b> + V nguyên mẫu", "We [[didn’t join]] the tour. · They [[did not go]] swimming."],
        ["Động từ be", "S + <b>wasn’t / weren’t</b>", "The hotel [[wasn’t]] expensive. · The beaches [[weren’t]] crowded."],
    ], "Sau <b>didn’t</b> luôn dùng động từ nguyên mẫu: <i>We didn’t <b>go</b></i> (không <i>didn’t went</i>)."),
    ("Câu hỏi: Did …? · Wh- + did …?", ["Loại câu", "Cấu trúc", "Ví dụ"], [
        ["Yes / No", "<b>Did</b> + S + V nguyên mẫu?", "[[Did]] you enjoy the trip? · [[Did]] she buy a souvenir?"],
        ["Trả lời ngắn", "Yes, S + did. · No, S + didn’t.", "Yes, I [[did]]. · No, they [[didn’t]]."],
        ["Wh-", "Wh- + <b>did</b> + S + V nguyên mẫu?", "Where [[did]] you stay? · What time [[did]] the train arrive?"],
    ], "Với be, không dùng did: <i>Was the hotel nice?</i> · <i>Where were you?</i>"),
    ("Who hỏi chủ ngữ · Who hỏi tân ngữ", ["Hỏi về", "Cấu trúc", "Ví dụ"], [
        ["người <b>làm</b> việc đó (chủ ngữ)", "<b>Who + V2</b> …? (không có did)", "[[Who booked]] the hotel? — Dad did. · [[Who chose]] the restaurant? — My sister did."],
        ["người <b>nhận</b> hành động (tân ngữ)", "<b>Who + did + S + V</b>?", "[[Who did you meet]] at the airport? — I met my uncle."],
    ], "Hỏi “Ai đã …?” → <b>Who + V2</b>. Không nói <i>Who did chose …?</i>"),
]
ERRORS = [
    ("Did you visited the museum?", "Did you visit the museum?"),
    ("We didn’t went sightseeing.", "We didn’t go sightseeing."),
    ("Who did chose the restaurant?", "Who chose the restaurant?"),
    ("Where did they stayed?", "Where did they stay?"),
    ("Where you stayed?", "Where did you stay?"),
    ("I didn’t saw the museum.", "I didn’t see the museum."),
]

GP1 = gp1(N, ["Did + V nguyên mẫu", "didn’t + V nguyên mẫu", "Who hỏi chủ ngữ → Who + V2", "Where + did + S + V",
              "Who did you + V nguyên mẫu", "didn’t + V", "Did …? → Yes, she did.", "Who hỏi chủ ngữ → showed"])

GP1B = [
    ("Where ", " you stay?", "did", "did", "L24-G1"),
    ("We did not ", " the tour. (join)", "join", "join", "L24-G2"),
    ("Who ", " the restaurant? (choose, past)", "chose", "chose", "L24-G3"),
    ("", " you enjoy the trip?", "Did", "Did", "L24-G4"),
    ("What time did the train ", "? (arrive)", "arrive", "arrive", "L24-G5"),
    ("They ", " not go swimming.", "did", "did", "L24-G6"),
    ("Who ", " the tickets? — My mother did. (buy, past)", "bought", "bought", ""),
    ("A: Did you buy a souvenir? B: No, I ", ".", "didn't|did not", "didn't", ""),
]

GP2 = [
    ("where / you / stay / last summer → <b>(?)</b>", "Where did you stay last summer?", "Where did you stay last summer"),
    ("we / not / join / the guided tour → <b>(−)</b>", "We didn't join the guided tour.", "We didn't join the guided tour|We did not join the guided tour"),
    ("who / book / the hotel → <b>(? hỏi chủ ngữ)</b>", "Who booked the hotel?", "Who booked the hotel"),
    ("you / try / the local food → <b>(?)</b>", "Did you try the local food?", "Did you try the local food"),
    ("who / you / meet / at the airport → <b>(? hỏi tân ngữ)</b>", "Who did you meet at the airport?", "Who did you meet at the airport"),
    ("A: Did your sister buy a souvenir? → Answer <b>Yes</b> (short answer).", "Yes, she did.", "Yes, she did"),
]

GP3 = [
    ("Did you visited the museum?", "Did you visit the museum?", "Did you visit the museum", "Did + V nguyên mẫu"),
    ("We didn’t went sightseeing.", "We didn’t go sightseeing.", "We didn't go sightseeing|We did not go sightseeing", "didn’t + V nguyên mẫu"),
    ("Who did chose the restaurant?", "Who chose the restaurant?", "Who chose the restaurant", "hỏi chủ ngữ → Who + V2"),
    ("Where did they stayed?", "Where did they stay?", "Where did they stay", "did + V nguyên mẫu"),
    ("Where you stayed?", "Where did you stay?", "Where did you stay", "thiếu did"),
    ("I didn’t saw the museum.", "I didn’t see the museum.", "I didn't see the museum|I did not see the museum", "didn’t + V nguyên mẫu"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA24", title="Planning a show about summer vacation", src="../audio/L24_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 22: Next Summer …",
    form_title="A CHILDREN’S SHOW ABOUT SUMMER VACATION", example=("Number of seasons in Washington, D.C.:", "four"),
    sections=[
        ("Anna’s plan", [
            ("Anna’s favourite season is ", ".", "summer"),
            ("Today Anna is planning the show with ", ".", "Amelia"),
            ("This summer, Anna is too ", " to go on vacation.", "busy"),
        ]),
        ("The show", [
            ("First, they will introduce the ", ".", "subject"),
            ("Then they can show pictures and ", ".", "video|videos"),
            ("They can interview ", " and have guests.", "children|kids"),
        ]),
        ("Popular summer vacations", [
            ("Camping: you cook, sleep and play ", ".", "outdoors|outside"),
            ("When she goes camping, Amelia likes hiking and ", ".", "fishing"),
            ("At an amusement park, Amelia loves cotton ", ".", "candy"),
            ("One of the most popular vacations is going to the ", ".", "beach"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["My favorite season is summer", "I’m planning the show with Amelia", "This summer I am too busy", "introduce the subject",
                                "show pictures and video", "interview children", "cook, sleep and play outdoors", "hiking and fishing",
                                "I love cotton candy", "going to the beach"], stop="Quiz")

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB24", title="This land is your land", src="../audio/L24_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 45: This Land is Your Land",
    qs=[
        ("Why can Anna and Marsha go on a road trip together?", ["Their families booked a tour.", "They are on vacation at the same time.", "They both lost their jobs."], 1),
        ("Which place does Marsha want to see?", ["Mount Rushmore", "Chicago", "a famous museum"], 0),
        ("What is Marsha worried about?", ["They might get lost.", "They might run out of money.", "They might get bored."], 2),
        ("What does Anna suggest they can do in the car?", ["play word games", "read the news", "sleep"], 0),
        ("When will they eat lunch?", ["in half an hour", "in about two hours", "after five hours"], 1),
        ("Which state did they want to go to when they entered North Dakota?", ["California", "New York", "South Dakota"], 2),
        ("What does Anna say at the end of the trip?", ["They forgot the camera.", "They saw everything on page 1 of the list.", "They need a new car."], 1),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["on vacation at the same time", "I want to see Mount Rushmore", "we might get bored", "We can play word games",
                                "in about 2 hours", "We want to go to South Dakota", "everything on page 1 of the list"], stop="This Land is Your Land was written")

# ---------------- reading ----------------
P1_TITLE = "Three days by the sea"
P1 = [
    p1_syllabus(N),
    "A week later, we printed our best photographs and made a small album. My mother wrote a short sentence under each one. Under the photo of the harbour, she wrote, 'We didn't swim, but we didn't mind!' My father wants to go back next summer and stay longer. This time, he says, he will check the weather forecast before we book the accommodation.",
]
P1_TFNG = [
    ("The family stayed by the sea for a week.", "FALSE"),
    ("The family wrote an itinerary before they left.", "TRUE"),
    ("They went swimming on their final morning.", "FALSE", "L24-R4 · it rained, so they visited an indoor market."),
    ("The guide spoke English and French.", "NOT GIVEN"),
    ("They took photographs at the old harbour.", "TRUE"),
    ("The indoor market was expensive.", "NOT GIVEN"),
]
P1_SC = [
    ("The family arrived after lunch because the train had a ", ".", "delay", "delay", "L24-R2"),
    ("On the first afternoon, they walked around the old streets and tried some ", ".", "local food", "local food"),
    ("The writer’s ", " chose a small restaurant.", "sister", "sister", "L24-R3"),
    ("On the second day, they went sightseeing with a ", ".", "guide", "guide"),
    ("Because of the rain, they visited an indoor ", ".", "market", "market"),
    ("Under each photo in the album, the mother wrote a short ", ".", "sentence", "sentence"),
]

P2_TITLE = "The map on the back of a ticket"
P2 = [
    ("A", "Our train reached the coast at ten o'clock on Tuesday morning. It was the first day of our summer holiday. At the station, my brother picked up his suitcase and asked, 'Who has the map?' Nobody answered. I saved a map on my phone the night before, but now the battery was empty. My brother's paper copy was on our kitchen table at home."),
    ("B", "We went to the information desk. The woman there asked for the name of our guest house. Then she turned over an old train ticket and drew a small map on the back. First, we had to walk towards the river. Then we had to turn right at a red bridge and look for a café with a yellow door. The guest house was above it."),
    ("C", "We found the café in ten minutes. The owner, Mrs Hoa, carried our bags upstairs and asked about our journey. When she saw the little map, she smiled. 'My sister works at the station,' she said. 'She often draws the same yellow door for visitors.'"),
    ("D", "That afternoon we hired two bikes and rode along the coast. We did not use the phone again until dinner, and we did not need it. Mrs Hoa told us about a small beach where local families go, and we swam there until the sun went down."),
    ("E", "On our last evening, I took a photo of the ticket, and my brother asked Mrs Hoa for a postcard. We wrote a thank-you note on it for her sister and left it at the station on our way home. The paper map is now at the front of my holiday album."),
]
P2_MATCH = [
    ("a message for someone who helped", "E"),
    ("advice from a local person", "D"),
    ("the reason the phone map was not useful", "A"),
    ("instructions for finding a building", "B"),
    ("how two women are related", "C"),
]
P2_WORDS = [("A", "café"), ("B", "bikes"), ("C", "battery"), ("D", "postcard"), ("E", "bridge"), ("F", "suitcase"), ("G", "ticket"), ("H", "beach")]
P2_SUMMARY_TITLE = "A hand-drawn map"
P2_SUMMARY = ("When they arrived, the writer could not use the map on the phone because the {18} was empty. A woman drew a map on the back of a {19}. "
              "They had to turn right at a red {20} and find a {21} with a yellow door. In the afternoon, they hired two {22} and rode along the coast.")
P2_SUMMARY_KEY = {18: "C", 19: "G", 20: "E", 21: "A", 22: "B"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "on the north bank of the Thu Bon River."),
    ("B", "a busy trading port."),
    ("C", "the plan of the streets."),
    ("D", "Chinese and Japanese influence."),
    ("E", "the small details they had noticed."),
    ("F", "the biggest market in Asia."),
    ("G", "built in the twentieth century."),
]
P3_STEMS = [
    ("Hoi An Ancient Town stands", "A"),
    ("From the fifteenth to the nineteenth century, Hoi An was", "B"),
    ("UNESCO explains that the story of the town is told by the buildings and", "C"),
    ("The old town shows signs of local traditions as well as", "D"),
    ("After the walk, the students wanted to go back with a guide and ask about", "E"),
]
P3_MCQ = [
    ("What was the students’ task?", ["to buy three souvenirs", "to bring back three pictures that could tell a visitor about the town", "to interview three shop owners", "to draw a map of the river"], 1),
    ("What did the group draw for their first picture?", ["one beautiful building", "the river and the direction of the sea", "a row of shops", "their guide"], 1),
    ("Why did the teacher suggest taking a few steps back?", ["to see a row of buildings and the way the street ran", "to stay out of the rain", "to let other visitors pass", "to take a photo of the group"], 0),
    ("What is the main idea of the passage?", [
        "Hoi An has only one interesting building.",
        "Looking at the river, the streets and small details helped the students understand Hoi An’s history.",
        "Students should never visit Hoi An without a guide.",
        "Hoi An was never a trading town."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Summer holiday places (80–100 words)', h='Task 1 · Where did they go last summer?',
    task=task_text('The bar chart below shows where the 30 students in Class 8A went on holiday last summer.'),
    chart=dict(kind='bar', title='Where the 30 students in Class 8A went on holiday last summer', unit='Number of students', what='students',
               cat_head='Holiday', cats=['The beach', 'Their grandparents’ village', 'The mountains', 'Another country', 'Did not go away'],
               series=[('Students', [11, 8, 5, 2, 4])], max=12, step=2),
    outline=[
        ('Introduction', 'One or two sentences: what does the chart show? Use the past simple.', 'What does the chart show? When?',
         ['The bar chart shows where … went on holiday …', 'It also shows how many students did not go away.']),
        ('Overview', 'Start with <b>Overall, …</b> Say the most and the least popular place. No numbers here.', 'What is the main point?',
         ['Overall, the beach was the most popular place', '… was the least popular']),
        ('Details 1<br>Popular places', 'Give the numbers for the top three places. Use <b>went / visited</b>.', 'Where did most students go?',
         ['Eleven students went to the beach', 'eight students visited …', 'Together, that was nineteen students.']),
        ('Details 2<br>Other answers', 'Give the other numbers. Use <b>did not</b>.', 'Who did not go away?',
         ['Only two students travelled to another country.', 'Four students did not go away at all', 'they stayed at home']),
    ],
    model=[
        'The bar chart shows where the 30 students in Class 8A went on holiday last summer. It also shows how many students did not go away.',
        'Overall, the beach was the most popular place, and another country was the least popular.',
        'Eleven students went to the beach, and eight students visited their grandparents’ village. Together, that was nineteen students. Five students went to the mountains.',
        'Only two students travelled to another country. Four students did not go away at all, and they stayed at home during the holiday.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Plan every day or leave time free? (150–180 words)', h='Task 2 · How much should we plan a holiday?',
    task='Some people prefer to plan every day of a holiday in advance, while others like to leave some time free.<br><b>What is your opinion?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly.', 'Do I plan everything or leave time free?',
         ['Some people prefer …, while others …', 'In my opinion, …', 'a few plans and plenty of free time']),
        ('Body 1', 'Why some plans are necessary + an example from a trip.', 'What did we book before our last trip?',
         ['On the one hand, …', 'some plans are necessary', 'we booked … in advance', 'only a few visitors could …']),
        ('Body 2', 'Why free time is good + an example.', 'What did we find because we had free time?',
         ['On the other hand, …', 'more interesting', 'We had no other plans, so …']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'What is good about planning everything?',
         ['Of course, …', 'do not waste time', 'However, …', 'when the weather is bad']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What would I plan, and what would I leave open?',
         ['In conclusion, …', 'the journey, the hotel and one or two activities', 'keep the rest open']),
    ],
    model=[
        'Some people prefer to plan every day of a holiday in advance, while others like to leave some time free. In my opinion, the best holiday has a few plans and plenty of free time.',
        'On the one hand, some plans are necessary. On our last family holiday, we booked train tickets and a small hotel near the beach. Our train arrived late, but we knew where to go. We also booked a morning tour, because only a few visitors could join it.',
        'On the other hand, free time makes a trip more interesting. After the tour, our guide told us about an indoor market. We had no other plans that afternoon, so we went there and tried a local dish.',
        'Of course, people who plan everything do not waste time. However, they cannot change their plans easily when the weather is bad.',
        'In conclusion, I would book the journey, the hotel and one or two special activities, and keep the rest of the holiday open.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('Where did you go on your last trip?', '· chuyến đi gần nhất bạn đi đâu', 'I went to … with … . We stayed for …',
     ['I went to Da Lat', 'with my family.', 'We stayed', 'for three days.'], 'I went to Da Lat with my family. We stayed for three days in a small guest house near the lake, and the weather was cool.'),
    ('Who chose the place?', '· ai chọn nơi đến', 'My … chose it because …',
     ['My mother', 'chose it', 'because she loves', 'cool weather.'], 'My mother chose it because she loves cool weather and flowers. She went there when she was young, so she wanted to show us the city.'),
    ('How did you travel?', '· bạn đi bằng gì', 'We went by … . The journey took …',
     ['We went by bus.', 'The journey took', 'about seven hours,', "but it didn't feel long."], "We went by bus. The journey took about seven hours, but it didn't feel long because I slept a lot."),
    ('What local food did you try?', '· bạn đã thử món địa phương nào', 'I tried … . It was …',
     ['I tried', 'grilled rice paper.', 'It was crispy', 'and delicious.'], 'I tried grilled rice paper at the night market. It was crispy and delicious, and it only cost twenty thousand dong. I also tried hot soy milk.'),
    ('Was there anything you wanted to do but didn’t?', '· có điều gì bạn muốn làm nhưng chưa làm', 'Yes. I wanted to … , but we didn’t … because …',
     ['Yes. I wanted to', 'visit a waterfall,', "but we didn't go", 'because it rained.'], "Yes. I wanted to visit a waterfall, but we didn't go because it rained all afternoon. We visited a flower garden instead."),
]
CUE = dict(
    h='Part 2 · Describe a holiday when your plans changed',
    card='Describe a holiday when your plans changed.',
    points=['where you went and who went with you', 'what you wanted to do', 'what changed and who helped you'],
    explain='and explain what you did instead and how you felt.',
    lines=[
        ('Where and who', '· đi đâu, với ai', 'I’d like to talk about a trip to … with …',
         ["I'd like to talk about", 'a trip to Quy Nhon', 'with my parents', 'last summer.'], "I'd like to talk about a trip to Quy Nhon with my parents last summer."),
        ('The plan', '· kế hoạch ban đầu', 'We planned to … on the first day.',
         ['We planned to', 'join a boat tour', 'on the first day', 'and swim at the beach.'], 'We planned to join a boat tour on the first day and swim at the beach.'),
        ('The change', '· điều thay đổi, ai giúp', 'But … , so we didn’t … . … helped us.',
         ['But there was a storm,', "so we didn't", 'go on the boat.', 'The hotel owner helped us.'], "But there was a storm, so we didn't go on the boat. The hotel owner helped us find something else to do."),
        ('Instead', '· thay vào đó, cảm nhận', 'Instead, we … . I felt …',
         ['Instead, we visited', 'a fishing village', 'and tried local food.', 'I felt surprised'], 'Instead, we visited a fishing village and tried local food. I felt surprised because it was the best day of the trip.'),
    ],
    model='I’d like to talk about a trip to Quy Nhon with my parents last summer. We stayed in a small hotel near the beach for four days. Before we left, my father wrote an itinerary. On the first day, we planned to join a boat tour to an island and swim there. But on the morning of the tour, there was a big storm, so the boat didn’t leave. I was really disappointed. Then the hotel owner helped us. She told us about a fishing village about twenty minutes away and called a taxi for us. Instead of the boat tour, we visited the village, watched the fishermen bring in their boats and tried some fresh local food. One woman even showed me how to make a fish sauce dip. I felt surprised, because in the end that rainy day was the best part of the whole holiday. Now I know that a change of plan isn’t always a bad thing.',
)
SP3 = [
    ('Why do people enjoy guided tours?', '· vì sao người ta thích tour có hướng dẫn', 'I think people enjoy them because … . For example, …',
     ['I think people enjoy them', 'because the guide', 'explains the history', 'of a place.'], "I think people enjoy them because the guide explains the history of a place. For example, in Hue a guide can tell you stories about the old kings. Also, tourists don't need to plan anything or worry about getting lost."),
    ('Who should choose the activities on a family holiday?', '· ai nên chọn hoạt động trong kỳ nghỉ gia đình', 'In my opinion, … should choose, because …',
     ['In my opinion,', 'everyone should choose', 'one activity,', 'because then'], 'In my opinion, everyone should choose one activity, because then everybody does something they like. For example, on our last trip, my father chose a boat tour, my sister chose the beach and I chose a museum. Nobody felt bored.'),
    ('How can a rainy day become a good part of a trip?', '· ngày mưa có thể trở thành phần vui của chuyến đi thế nào', 'On a rainy day, you can … . For example, last …',
     ['On a rainy day,', 'you can visit', 'a museum or a market', 'and meet local people.'], 'On a rainy day, you can visit a museum or an indoor market and meet local people. For example, last year I learnt to cook a local dish on a rainy afternoon. It became the best memory of the whole trip.'),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("We had a lovely <B> in Nha Trang last summer. We stayed there for a week and swam every day.", ["holiday", "suitcase", "visa", "currency"]),
    ("You can't travel to another country without a <B>. Show it at the airport.", ["passport", "souvenir", "suitcase", "beach"]),
    ("Before our trip to Australia, we went to the embassy because we needed a <B> to enter the country.", ["visa", "souvenir", "suitcase", "museum"]),
    ("The yen is the <B> of Japan. We changed our dong into yen at the bank.", ["currency", "visa", "journey", "souvenir"]),
    ("I packed my clothes in a big blue <B> and checked it in at the airport.", ["suitcase", "passport", "currency", "visa"]),
    ("The <B> from Hanoi to Ho Chi Minh City by train took more than thirty hours.", ["journey", "currency", "souvenir", "visa"]),
    ("We took a taxi to the <B> and caught a flight to Bangkok.", ["airport", "museum", "beach", "visa"]),
    ("We lay on the sand at the <B> all afternoon and swam in the sea.", ["beach", "museum", "airport", "journey"]),
    ("We visited the History <B> and saw very old coins and pots.", ["Museum", "Beach", "Airport", "Visa"], "museum = bảo tàng"),
    ("I bought a small model of the Golden Bridge as a <B> for my mum.", ["souvenir", "passport", "currency", "visa"]),
    ("Our <B> in Hoi An was a small family hotel near the river. It cost 500,000 dong a night.", ["accommodation", "itinerary", "sightseeing", "departure"], None, "V1"),
    ("Here is our <B> for the trip: Day 1 Hanoi, Day 2 Ha Long Bay, Day 3 Ninh Binh.", ["itinerary", "accommodation", "arrival", "delay"], None, "V2"),
    ("We spent the whole day <B>: we saw the Old Quarter, the Temple of Literature and the lake.", ["sightseeing", "itinerary", "delay", "travel insurance"], None, "V3"),
    ("Don't eat at fast-food places when you travel. Try the <B>: in Hue, have bun bo Hue!", ["local food", "guided tour", "souvenir", "boarding pass"], None, "V4"),
    ("We didn't know much about the palace, so we joined a <B>. Our guide explained everything.", ["guided tour", "local food", "boarding pass", "departure"], None, "V5"),
    ("Buy <B> before you go. If you get ill abroad, it pays for the hospital.", ["travel insurance", "boarding pass", "itinerary", "accommodation"]),
    ("Please show your <B> at the gate. It has your seat number on it.", ["boarding pass", "travel insurance", "itinerary", "currency"]),
    ("The <B> board shows that our flight leaves at 10:40 from Gate 5.", ["departure", "arrival", "delay", "accommodation"]),
    ("Our <B> time in Da Nang was 3 p.m., so my uncle met us at the airport at three.", ["arrival", "departure", "delay", "itinerary"]),
    ("There was a two-hour <B> because of the storm, so we waited at the airport until midnight.", ["delay", "arrival", "souvenir", "accommodation"]),
]

TEST_G = [
    ("Where <B> you stay in Hue? — In a small hotel near the river.", ["did", "do", "were", "was"], "quá khứ: Where + did + you + V1", "G1"),
    ("We did not <B> the tour because it was too expensive.", ["join", "joined", "joins", "joining"], "did not + V1", "G2"),
    ("Who <B> the restaurant? — My dad did. He loves seafood.", ["chose", "did choose", "choosed", "choose"], "câu hỏi chủ ngữ Who: Who + V2 (không dùng did)", "G3"),
    ("<B> you enjoy the trip? — Yes, it was great!", ["Did", "Were", "Do", "Was"], "Did + you + V1?", "G4"),
    ("What time did the train <B>? — At 6 a.m.", ["arrive", "arrived", "arrives", "arriving"], "did + V1", "G5"),
    ("They <B> not go swimming because the sea was rough.", ["did", "were", "do", "was"], "did not + V1", "G6"),
    ("Did you buy any souvenirs? — No, I <B>.", ["didn't", "wasn't", "don't", "haven't"], "Did you …? → No, I didn't."),
    ("Did your parents like the hotel? — Yes, they <B>.", ["did", "were", "liked", "do"], "Did they …? → Yes, they did."),
    ("We <B> the museum because it was closed on Monday.", ["didn't visit", "didn't visited", "not visited", "wasn't visit"], "didn't + V1"),
    ("Who <B> you to the airport? — My uncle did.", ["took", "did take", "taked", "take"], "câu hỏi chủ ngữ: Who + V2"),
    ("Who <B> you at the airport? — My uncle met me.", ["met", "did meet", "meet", "meeted"], "câu hỏi chủ ngữ: Who + V2"),
    ("Who did you <B> at the airport? — I met my uncle.", ["meet", "met", "meets", "meeting"], "câu hỏi tân ngữ: Who + did + you + V1"),
    ("How <B> you get to the island? — By boat.", ["did", "were", "was", "do"], "How + did + you + V1"),
    ("<B> did you go last summer? — To Sa Pa.", ["Where", "Who", "What", "How"], "Where = ở đâu / đi đâu"),
    ("How long <B> you stay there? — Five days.", ["did", "were", "was", "do"], "How long + did + you + V1"),
    ("My sister <B> her passport, so she couldn't fly.", ["forgot", "forget", "forgetted", "did forget"], "forget → forgot"),
    ("We <B> a lot of photos on the beach.", ["took", "taked", "take", "did take"], "take → took"),
    ("<B> the weather good in Da Lat? — No, it was rainy.", ["Was", "Did", "Were", "Is"], "the weather + be → Was …?"),
    ("I <B> sleep well on the plane. It was too noisy.", ["didn't", "wasn't", "don't", "not"], "didn't + V1"),
    ("What <B> you eat in Hoi An? — Cao lau. It was delicious.", ["did", "were", "was", "do"], "What + did + you + V1"),
]
