# -*- coding: utf-8 -*-
"""Lesson 18 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 18.
Listening questions come only from the official VOA transcripts (voa/18_p1.txt, 18_p2.txt).
Passage 3 text is kept from the draft (Transport for London)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 18
LESSON = dict(
    num="18", file="Lesson18_Getting_Around_and_Giving_Directions.html",
    title="Getting Around & Giving Directions", h1="Getting around!", h1sub="How long does it take to get there?",
    src="Lesson 18 · A1 → A2 · V32, V49 · G47, G101, G103", icons="🚆🚌🗺️🎫🚉🚶",
    nav_vocab="🚌", prev="17", vocab_tag="Transport · directions · 20 words + extras",
    vocab_title="Transport & directions · 20 lesson words + extras",
    grammar_tag="to / in / at · across / along / through · How long does it take?",
    g1_label="Movement &amp; time", g1_title="1 · to / in / at · across / along / through · How long does it take?",
    sp1_label="Part 1 · getting around", sp1_h3="Part 1 · Getting around", main="#2f6690",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "lần đầu nhắc đến, trước âm phụ âm → a", "entrance bắt đầu bằng âm nguyên âm → an", "nhắc lại lần hai → the",
    "opposite = ở hai bên đường đối diện nhau", "between … and … = ở giữa hai nơi", "on the corner of … Street",
    "in front of = phía trước", "pharmacy = hiệu thuốc", "post office = bưu điện", "entrance = lối vào"])

VOCAB = [
    ("1 · Transport · phương tiện", [
        ("train", "/treɪn/", "tàu hỏa", "a vehicle that travels on rails", "The train leaves at nine.", "🚆"),
        ("bus", "/bʌs/", "xe buýt", "a road vehicle that carries many passengers", "Take the number six bus to the park.", "🚌"),
        ("taxi", "/ˈtæksi/", "xe taxi", "a car with a driver that you pay to take you somewhere", "A taxi is faster than a bus.", "🚕"),
        ("plane", "/pleɪn/", "máy bay", "a vehicle that flies", "I can see a plane above the city.", "✈️"),
        ("flight", "/flaɪt/", "chuyến bay", "a journey by air", "Our flight takes two hours.", "🛫"),
    ]),
    ("2 · Moving · di chuyển", [
        ("walk", "/wɔːk/", "đi bộ", "move on foot", "We walk to school every morning.", "🚶"),
        ("drive", "/draɪv/", "lái xe", "control a car or another road vehicle", "Can you drive me to the station?", "🚗"),
        ("fly", "/flaɪ/", "đi bằng máy bay, bay", "travel by air", "We fly to Da Nang on Friday.", "🛩️"),
        ("cross", "/krɒs/", "băng qua", "go from one side to the other", "Cross the bridge and turn right.", "🌉"),
    ]),
    ("3 · At the station · ở nhà ga", [
        ("station", "/ˈsteɪʃn/", "nhà ga", "a place where trains stop for passengers", "Meet me outside the station.", "🚉"),
        ("platform", "/ˈplætfɔːm/", "sân ga", "the place beside the tracks where you wait for a train", "The train leaves from platform three.", "🛤️"),
        ("ticket", "/ˈtɪkɪt/", "vé", "a piece of paper or a code you need for a trip or an event", "I bought a ticket online.", "🎫"),
        ("single ticket", "/ˌsɪŋɡl ˈtɪkɪt/", "vé một chiều", "a ticket for a journey in one direction", "I only need a single ticket today.", "1️⃣"),
        ("return ticket", "/rɪˌtɜːn ˈtɪkɪt/", "vé khứ hồi", "a ticket for the trip there and back", "A return ticket covers both journeys.", "🔁"),
        ("fare", "/feə/", "giá vé", "the money you pay for a journey", "The bus fare is two dollars.", "💵"),
        ("change trains", "/ˌtʃeɪndʒ ˈtreɪnz/", "đổi tàu", "leave one train and get on another", "Change trains at City Station.", "🔄"),
    ]),
    ("4 · On the way · trên đường đi", [
        ("get on", "/ˌɡet ˈɒn/", "lên (xe, tàu)", "go into a bus, train or plane", "Get on the number six bus.", "🚏"),
        ("get off", "/ˌɡet ˈɒf/", "xuống (xe, tàu)", "leave a bus, train or plane", "Get off at the next stop.", "🛑"),
        ("journey", "/ˈdʒɜːni/", "chuyến đi, hành trình", "the act of travelling from one place to another", "The journey takes about forty minutes.", "🧳"),
    ]),
    ("5 · Directions · chỉ đường", [
        ("map", "/mæp/", "bản đồ", "a drawing that shows where places and roads are", "Check the map before you leave.", "🗺️"),
        ("turn left", "/ˌtɜːn ˈleft/", "rẽ trái", "change direction towards your left side", "Turn left at the bakery.", "⬅️"),
        ("turn right", "/ˌtɜːn ˈraɪt/", "rẽ phải", "change direction towards your right side", "Exit the Metro and turn right.", "➡️"),
        ("go straight", "/ˌɡəʊ ˈstreɪt/", "đi thẳng", "continue in the same direction without turning", "Go straight along River Street.", "⬆️"),
    ]),
]

MATCH = {
    "left": ["platform", "station", "single ticket", "return ticket", "fare", "change trains", "get off", "journey", "cross", "go straight"],
    "right": [
        ("a", "the money you pay for a journey"),
        ("b", "go from one side to the other"),
        ("c", "the place beside the tracks where you wait for a train"),
        ("d", "a ticket for the trip there and back"),
        ("e", "continue in the same direction without turning"),
        ("f", "leave a bus, train or plane"),
        ("g", "a place where trains stop for passengers"),
        ("h", "the act of travelling from one place to another"),
        ("i", "a ticket for a journey in one direction"),
        ("j", "leave one train and get on another"),
    ],
    "key": {"1": "c", "2": "g", "3": "i", "4": "d", "5": "a", "6": "j", "7": "f", "8": "h", "9": "b", "10": "e"},
}

SPELL = [
    ("sân ga", "platform", "L18-V1"), ("nhà ga", "station", "L18-V2"), ("vé một chiều", "single ticket", "L18-V3"),
    ("vé khứ hồi", "return ticket", "L18-V4"), ("giá vé", "fare", "L18-V5"),
    ("chuyến bay", "flight", ""), ("bản đồ", "map", ""), ("băng qua", "cross", ""), ("hành trình", "journey", ""), ("lái xe", "drive", ""),
]

BANK = {
    "words": ["platform", "fare", "return ticket", "get on", "get off", "change trains", "journey", "map", "cross", "taxi"],
    "items": [
        ("The train to Hue leaves from ", " two. Please wait next to the tracks.", "platform"),
        ("The bus ", " is two dollars, so please prepare some money.", "fare"),
        ("I want to go there and come back the same day, so I need a ", ".", "return ticket"),
        ("Please ", " the bus at the front door and show your ticket.", "get on"),
        ("You should ", " the bus at the stop after the bridge.", "get off"),
        ("There is no direct train, so we have to ", " at Central Station.", "change trains"),
        ("The ", " from my house to the airport takes about an hour.", "journey"),
        ("I don't know this city, so I'm looking at a ", " on my phone.", "map"),
        ("Be careful when you ", " the road. Look left and right.", "cross"),
        ("It's late and there are no buses, so let's take a ", ".", "taxi"),
    ],
}

GRAMMAR = [
    ("to · in · at (đi đâu, ở đâu)", ["Giới từ", "Dùng khi", "Ví dụ"], [
        ["<b>to</b>", "hướng tới đích đến (sau <i>go, walk, drive, fly, get</i>)", "Go [[to]] the station. · Walk [[to]] the park. · We fly [[to]] Da Nang."],
        ["<b>in</b>", "ở bên trong một khu vực, thành phố, căn phòng", "We are [[in]] the city centre. · She is waiting [[in]] the waiting room."],
        ["<b>at</b>", "tại một điểm: điểm hẹn, bến xe, chỗ rẽ", "Wait [[at]] the bus stop. · Turn left [[at]] the bakery. · Get off [[at]] Hill Square."],
    ], "Mẹo: đang <b>đi đến</b> → <b>to</b>; đã <b>ở đó</b> → <b>at</b> (một điểm) hoặc <b>in</b> (bên trong). Không dùng <b>to</b> với <i>home</i>: <i>go home</i>, <i>get home</i>."),
    ("across · along · through (đi qua)", ["Giới từ", "Nghĩa", "Ví dụ"], [
        ["<b>across</b>", "từ bên này sang bên kia (cầu, đường, quảng trường)", "Walk [[across]] the bridge. · Walk [[across]] the square."],
        ["<b>along</b>", "đi dọc theo chiều dài (con đường, bờ sông)", "Go straight [[along]] River Street. · Walk [[along]] the river."],
        ["<b>through</b>", "đi vào bên trong rồi ra phía bên kia (công viên, đường hầm)", "Walk [[through]] the park. · Drive [[through]] the tunnel."],
    ], "<b>cross</b> = <b>go across</b>: <i>cross the bridge</i> = <i>walk across the bridge</i>. Không nói <i>cross across the bridge</i>."),
    ("Phương tiện: take · get on / get off · by", ["Cấu trúc", "Dùng khi", "Ví dụ"], [
        ["<b>take</b> + phương tiện", "đi bằng phương tiện nào", "[[Take]] bus number six. · [[Take]] the train to Park Station."],
        ["<b>get on / get off</b>", "lên / xuống xe buýt, tàu, máy bay", "[[Get on]] bus 12 at Oak Road. · [[Get off]] opposite the park."],
        ["<b>by</b> + phương tiện", "nói chung về cách đi (không có <i>a / the</i>)", "go [[by]] bus · [[by]] train · [[by]] taxi · nhưng: [[on foot]]"],
    ], "Với ô tô, taxi dùng <b>get in / get out of</b>: <i>get in the taxi</i>, <i>get out of the car</i>."),
    ("How long does it take?", ["Mẫu", "Cấu trúc", "Ví dụ"], [
        ["Hỏi", "How long <b>does it take</b> (+ to V)?", "How long [[does it take]] to walk there?"],
        ["Trả lời", "It <b>takes</b> + thời gian (+ to V).", "[[It takes]] twenty-five minutes. · [[It takes]] ten minutes by bus."],
        ["Nói về một người", "It takes + <b>người</b> + thời gian + to V.", "It [[takes me]] twenty minutes to get to school."],
        ["Phủ định", "It <b>doesn't take</b> long.", "It [[doesn't take]] long by train."],
    ], "Chủ ngữ là <b>it</b> → hỏi dùng <b>does</b>, khẳng định dùng <b>takes</b> (thêm -s)."),
]
ERRORS = [
    ("Go at the railway station.", "Go to the railway station."),
    ("Walk in the bridge to reach the other side.", "Walk across the bridge to reach the other side."),
    ("How long do it take to get there?", "How long does it take to get there?"),
    ("It take twenty minutes to walk to school.", "It takes twenty minutes to walk to school."),
    ("Get out the bus at the park.", "Get off the bus at the park."),
    ("I go to school by the bus.", "I go to school by bus."),
]

GP1 = gp1(N, ["go + to: hướng tới đích đến", "at: một điểm hẹn (bus stop)", "in: bên trong phòng chờ",
              "along: đi dọc theo con sông", "through: đi vào trong đường hầm rồi ra phía bên kia",
              "across: từ bên này sang bên kia đường", "it → does it take?", "It + takes (thêm -s)"])

GP1B = [
    ("How long does it ", "?", "take", "take", "L18-G1"),
    ("We go ", " the station.", "to", "to", "L18-G2"),
    ("Walk ", " the bridge.", "across", "across", "L18-G3"),
    ("Go straight ", " River Street.", "along", "along", "L18-G4"),
    ("Get ", " the bus at the park.", "off", "off", "L18-G5"),
    ("It ", " twenty-five minutes. (take)", "takes", "takes", "L18-G6"),
    ("Walk ", " the park and you will see the lake.", "through", "through", ""),
    ("Meet me ", " the main entrance at nine.", "at", "at", ""),
]

GP2 = [
    ("how long / it / take / walk to the station → <b>(?)</b>", "How long does it take to walk to the station?", "How long does it take to walk to the station"),
    ("it / take / twenty minutes / by bus → <b>(+)</b>", "It takes twenty minutes by bus.", "It takes twenty minutes by bus|It takes 20 minutes by bus"),
    ("walk / across / the square / and / turn left / the bookshop → <b>(chỉ đường)</b>", "Walk across the square and turn left at the bookshop.", "Walk across the square and turn left at the bookshop"),
    ("get on / bus 12 / Oak Road → <b>(chỉ đường)</b>", "Get on bus 12 at Oak Road.", "Get on bus 12 at Oak Road|Get on the bus 12 at Oak Road"),
    ("it / not / take / long / by train → <b>(−)</b>", "It doesn't take long by train.", "It doesn't take long by train|It does not take long by train"),
    ("how long / it / take / you / get to school → <b>(?)</b>", "How long does it take you to get to school?", "How long does it take you to get to school"),
]

GP3 = [
    ("Go at the railway station.", "Go to the railway station.", "Go to the railway station", "đi đến đích → to"),
    ("Walk in the bridge to reach the other side.", "Walk across the bridge to reach the other side.", "Walk across the bridge to reach the other side", "sang bên kia cầu → across"),
    ("How long do it take to get there?", "How long does it take to get there?", "How long does it take to get there", "it → does"),
    ("It take twenty minutes to walk to school.", "It takes twenty minutes to walk to school.", "It takes twenty minutes to walk to school|It takes 20 minutes to walk to school", "It → takes"),
    ("Get out the bus at the park.", "Get off the bus at the park.", "Get off the bus at the park", "xuống xe buýt → get off"),
    ("I go to school by the bus.", "I go to school by bus.", "I go to school by bus", "by + phương tiện, không có the"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA18", title="Come over to my place", src="../audio/L18_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 10: Come Over to My Place",
    form_title="DIRECTIONS TO ANNA’S APARTMENT", example=("Friend who is visiting:", "Ashley"),
    sections=[
        ("Where is it?", [
            ("Anna is showing Ashley her new ", ".", "apartment"),
            ("The apartment is near the Columbia Heights ", ".", "Metro"),
        ]),
        ("Directions", [
            ("Exit the Metro and turn ", ".", "right"),
            ("At the bus ", ", turn left.", "station"),
            ("Then walk straight ", ".", "ahead"),
        ]),
        ("Landmarks", [
            ("The apartment is near a ", " shop.", "coffee"),
            ("Ashley says there are ", " coffee shops.", "three|3"),
            ("The apartment is across from a big ", " store.", "department"),
            ("Ashley says, “Ah, I ", " it!”", "see"),
        ]),
        ("At the end", [
            ("Anna says, “I love having my ", " over.”", "friends"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["new apartment", "Columbia Heights Metro", "Exit the Metro and turn right", "at the bus station turn left",
                                "walk straight ahead", "near a coffee shop", "There are three coffee shops", "across from a big department store",
                                "Ah, I see it", "I love having my friends over"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB18", title="Take me out to the ball game", src="../audio/L18_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 31: Take Me Out to the Ball Game",
    qs=[
        ("Where is Anna going?", ["Nationals Park", "a sports shop", "Union Station"], 0),
        ("What does Jonathan tell Anna?", ["A taxi is faster than a bus.", "A bus is cheaper than a taxi.", "The Metro is closed today."], 0),
        ("What time does the game start?", ["6 o’clock", "7 o’clock", "8 o’clock"], 1),
        ("Why does Ashley say a bicycle can be faster?", ["Anna has a new bicycle.", "There is a lot of traffic.", "The park is very near."], 1),
        ("What does Ashley say Anna ought to take?", ["a taxi", "the bus", "the Metro"], 2),
        ("What happens at the ticket window?", ["The tickets are sold out.", "The window is closed.", "Anna’s ticket is for another day."], 0),
        ("What advice does the fan give Anna?", ["Come back tomorrow.", "Buy your ticket online next time.", "Take a taxi home."], 1),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["going to Nationals Park", "A taxi is faster than a bus", "7 o’clock", "there is a lot of traffic",
                                "You ought to take the Metro", "The tickets are sold out", "you should buy your ticket online"])

# ---------------- reading ----------------
P1_TITLE = "Travel instructions for a cousin"
P1 = [
    p1_syllabus(N),
    "My cousin replies the same evening. She thanks me and asks a few questions. 'How long does it take to get from the bus stop to your house?' she writes. I tell her that it takes about five minutes on foot. She also wants to know which platform her train leaves from. I do not know, so I tell her to check the screens at her station.",
    "On Saturday morning, she sends me a photo from the train. She is sitting by the window with my map in her hand. Forty minutes later, I walk to the bakery to meet her. She is already standing outside it and smiling. 'Your instructions were perfect,' she says.",
]
P1_TFNG = [
    ("The cousin is visiting the town for the first time.", "TRUE"),
    ("The cousin has to change trains on the way.", "FALSE", "L18-R2 · she does not need to change trains."),
    ("The bus stop outside Green Station has a roof.", "NOT GIVEN"),
    ("Walking from the station takes forty minutes.", "FALSE", "L18-R4 · it takes about twenty-five minutes."),
    ("The bus journey takes ten minutes.", "NOT GIVEN"),
    ("The cousin sends a photo from the train.", "TRUE"),
]
P1_SC = [
    ("The cousin needs a ", " from her city to Green Station.", "return ticket", "return ticket"),
    ("At Green Station, she should follow the signs to the main ", ".", "entrance", "entrance"),
    ("She should get off bus number six opposite the ", ".", "park|the park", "park"),
    ("She should turn left at the ", ".", "bakery", "bakery", "L18-R3"),
    ("The writer's house is the ", " house on the right.", "second", "second"),
    ("From the bus stop to the house, it takes about ", " on foot.", "five minutes|5 minutes", "five minutes"),
]

P2_TITLE = "Two ways to get to the sports centre"
P2 = [
    ("A", "On Saturday, Linh and Max are meeting their basketball team at the Riverside Sports Centre at nine o'clock. They live in different parts of the city, so they are planning their journeys on Friday evening. Linh's mother gives them some advice: 'Plan your journey the night before, and you will not be late.'"),
    ("B", "Linh lives near a direct bus route. She can get on bus 12 at Oak Road and get off at Hill Square. The bus journey takes about twenty minutes. From Hill Square, she will walk across the square and turn left at the bookshop. The sports centre is on the right, opposite a small café. The walk takes five minutes, and the single fare is one dollar fifty."),
    ("C", "Max lives next to West Station. He plans to take the train to Park Station. The train takes only ten minutes, and he does not need to change trains. From Park Station, he will walk through the park and along the lake. This walk takes fifteen minutes. He is buying a return ticket because he wants to go home the same way after the match."),
    ("D", "Max's older sister usually drives him to the sports centre, but she is working this Saturday. Max does not mind. 'It takes longer by car on Saturday mornings,' he says. 'There is always traffic on the main road near the market.' He also enjoys the walk through the park because he can see people running and cycling there."),
    ("E", "Linh and Max agree to meet beside the main entrance at a quarter to nine. If one of them is late, he or she will send a message. Linh prints a map of both routes and puts it in her bag. 'Now we know how long it takes,' she says. 'We have no excuse!'"),
]
P2_MATCH = [
    ("the price of a one-way bus journey", "B"),
    ("a reason why travelling by car is slower", "D"),
    ("advice from a parent", "A"),
    ("a plan for what to do if someone is late", "E"),
    ("a ticket for the journey there and back", "C"),
]
P2_WORDS = [("A", "map"), ("B", "café"), ("C", "working"), ("D", "bookshop"), ("E", "market"), ("F", "entrance"), ("G", "park"), ("H", "studying")]
P2_SUMMARY_TITLE = "Planning the journeys"
P2_SUMMARY = ("Linh will take bus 12 and get off at Hill Square. Then she will walk across the square and turn left at the {18}. "
              "Max will take the train to Park Station and walk through the {19}. His sister cannot drive him because she is {20} on Saturday. "
              "The two friends will meet beside the main {21}, and Linh will bring a {22} of both routes.")
P2_SUMMARY_KEY = {18: "D", 19: "G", 20: "C", 21: "F", 22: "A"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "the Tube."),
    ("B", "where you can move from one line to another."),
    ("C", "how the street outside a station looks."),
    ("D", "step-free access is available."),
    ("E", "the walk from the last station."),
    ("F", "the price of each journey."),
    ("G", "which museum is the most popular."),
]
P3_STEMS = [
    ("The London Underground is commonly called", "A"),
    ("If there is no direct route, look for a station", "B"),
    ("The main Tube map cannot tell you", "C"),
    ("The step-free guide helps passengers see where", "D"),
    ("When you count the total journey time, you should include", "E"),
]
P3_MCQ = [
    ("Who publishes the Tube map?", ["a museum", "Transport for London", "the passenger's friend", "a taxi company"], 1),
    ("According to paragraph B, what should you do before you leave?", ["buy a single ticket", "write down the station where you change lines", "call your friend", "find a lift"], 1),
    ("Who may find the step-free guide useful?", ["someone travelling with heavy luggage", "someone who drives to work", "a museum guide", "a bus driver"], 0),
    ("What is the main idea of the passage?", [
        "The Tube map is all you need for any journey.",
        "Good journey planning uses the Tube map, a street map and enough time.",
        "Step-free routes are always the fastest routes.",
        "Museums in London are difficult to find."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · How long is the journey to school? (80–100 words)', h='Task 1 · How long does it take?',
    task=task_text('The bar chart below shows how long it takes 30 students to get to school in the morning.'),
    chart=dict(kind='bar', title='How long it takes 30 students to get to school in the morning', unit='Number of students', what='students',
               cat_head='Journey time', cats=['Less than 10 minutes', '10–20 minutes', '20–30 minutes', 'More than 30 minutes'],
               series=[('Students', [7, 13, 8, 2])], max=14, step=2),
    outline=[
        ('Introduction', 'One sentence: what does the chart show? Use your own words, do not copy the title.', 'What does the chart show? Who answered?',
         ['The bar chart shows how long it takes … to …']),
        ('Overview', 'Start with <b>Overall, …</b> Say the most common journey time. No numbers here.', 'What is the main point?',
         ['Overall, the journey takes less than half an hour for most students', 'the most common time is …']),
        ('Details 1<br>Short journeys', 'Give the numbers for the two shortest journey times. Use <b>It takes …</b>.', 'How many students need 10–20 minutes?',
         ['For thirteen students, it takes between … and … minutes', 'it takes seven students less than …']),
        ('Details 2<br>Long journeys', 'Give the numbers for the longer journeys.', 'Who travels for a long time?',
         ['The journey takes between … and … minutes for …', 'Only two students travel for more than …']),
    ],
    model=[
        'The bar chart shows how long it takes 30 students to get to school in the morning.',
        'Overall, the journey takes less than half an hour for most students, and the most common time is between 10 and 20 minutes.',
        'For thirteen students, it takes between 10 and 20 minutes to get to school, and it takes seven students less than 10 minutes.',
        'The journey takes between 20 and 30 minutes for eight students. Only two students travel for more than 30 minutes every morning.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Walking or the bus for short journeys? (150–180 words)', h='Task 2 · Is walking better than taking the bus?',
    task='Some people think that walking is better than taking the bus for short journeys in a town.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do I agree, disagree or partly agree?',
         ['Some people think that …', 'I mostly agree, because …', 'quicker, cheaper and healthier']),
        ('Body 1', 'Reason 1 + an example from your own journeys.', 'Where do I walk? How long does it take?',
         ['Firstly, …', 'free and good for our health', 'It takes … on foot', 'walk along … / cross the road']),
        ('Body 2', 'Reason 2 + an example and its result.', 'Why can a bus be slow for a short journey?',
         ['Secondly, …', 'walk to the bus stop and wait', 'As a result, …']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'What about rain, heavy bags or older people?',
         ['Of course, …', 'the bus is a better choice when …', 'heavy rain / heavy bags', 'However, …']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What should people think about before they choose?',
         ['In conclusion, …', 'the distance, the weather and the route', 'People should …']),
    ],
    model=[
        'Some people think that walking is better than taking the bus for short journeys in a town. I mostly agree, because walking is often quicker, cheaper and healthier.',
        'Firstly, walking is free and good for our health. For example, my library is only ten minutes from my house on foot. I walk along a quiet street and cross the road at the traffic lights, so I get some exercise every day.',
        'Secondly, for a short journey, the bus can take longer. People have to walk to the bus stop, wait and then walk again from the stop. As a result, a five-minute bus ride can take twenty minutes.',
        'Of course, the bus is a better choice on some days, for example when it rains heavily or when people have heavy bags. However, these situations do not happen every day.',
        'In conclusion, I believe walking is the best choice for most short journeys. People should think about the distance, the weather and the route before they decide.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('How do you usually get to school or work?', '· thường đi học / đi làm bằng gì', 'I usually go … by … . / I usually walk …',
     ['I usually go', 'to school', 'by bus,', 'but on Fridays'], 'I usually go to school by bus, but on Fridays my dad drives me because he finishes work early. It is much faster by car.'),
    ('How long does your journey take?', '· hành trình mất bao lâu', 'It takes (me) about … to …',
     ['It takes me', 'about twenty minutes', 'to get to school', 'by bus.'], 'It takes me about twenty minutes to get to school by bus. When there is a lot of traffic, it takes thirty.'),
    ('Where is the closest bus stop to your home?', '· trạm xe buýt gần nhà nhất', 'The closest bus stop is … . It takes … to walk there.',
     ['The closest bus stop', 'is opposite', 'the market.', 'It takes five minutes'], 'The closest bus stop is opposite the market at the end of my street. It takes about five minutes to walk there.'),
    ('Do you use a map on your phone when you travel?', '· có dùng bản đồ trên điện thoại không', 'Yes, I do. / Not really. I use it when …',
     ['Yes, I do.', 'I use a map', 'when I go', 'to a new place'], 'Yes, I do. I use a map on my phone when I go to a new place, because I often get lost.'),
    ('Do you prefer travelling by bus or by motorbike?', '· thích đi xe buýt hay xe máy', 'I prefer … because …',
     ['I prefer', 'travelling by bus', 'because I can', 'read on the way.'], 'I prefer travelling by bus because I can read or listen to music on the way. It is also cheaper than a taxi.'),
]
CUE = dict(
    h='Part 2 · Describe a journey you often make',
    card='Describe a journey you often make in your town or city.',
    points=['where the journey starts and ends', 'how you travel (by bus, by train, on foot …)', 'where you turn, cross or get off'],
    explain='and explain how long it takes and why you like or don’t like it.',
    lines=[
        ('Start and end', '· bắt đầu, kết thúc', 'I’d like to talk about my journey from … to …',
         ["I'd like to talk about", 'my journey', 'from my house', 'to my English class.'], "I'd like to talk about my journey from my house to my English class."),
        ('Transport', '· phương tiện', 'I usually take … from …',
         ['I usually take', 'bus number 32', 'from the stop', 'opposite the market.'], 'I usually take bus number 32 from the stop opposite the market.'),
        ('Turns and stops', '· rẽ, băng qua, xuống xe', 'I get off at … . Then I walk along … and turn …',
         ['I get off', 'at the hospital.', 'Then I walk along', 'Tran Phu Street'], 'I get off at the hospital. Then I walk along Tran Phu Street, cross the road at the traffic lights and turn left at the bookshop.'),
        ('Time and feeling', '· mất bao lâu, cảm nhận', 'It takes about … . I like / don’t like it because …',
         ['It takes', 'about thirty minutes.', 'I like it', 'because I can relax.'], 'It takes about thirty minutes. I like it because I can look out of the window and relax.'),
    ],
    model='I’d like to talk about my journey from my house to my English class, which I make three times a week. First, I walk to the bus stop opposite the market. It only takes five minutes. Then I take bus number 32. The fare is cheap, and I usually find a seat by the window. After about twenty minutes, I get off at the hospital. From there, I walk along Tran Phu Street, cross the road at the traffic lights and turn left at the bookshop. My English centre is the tall building on the right. The whole journey takes about thirty minutes. I like it because I can look out of the window, listen to music and relax before class. The only problem is the traffic in the rainy season, when the bus is sometimes very slow and I arrive a few minutes late.',
)
SP3 = [
    ('What makes directions easy to follow?', '· chỉ đường thế nào thì dễ hiểu', 'I think good directions … . For example, …',
     ['I think', 'good directions', 'are short', 'and use landmarks.'], 'I think good directions are short and use landmarks, like a bakery or a bridge. For example, ‘Turn left at the bakery’ is easier than ‘Turn left after three hundred metres’. A simple map on the phone can also help.'),
    ('Why might two people choose different routes to the same place?', '· vì sao hai người chọn đường khác nhau', 'Because … . For example, one person … , but another …',
     ['Because people', 'have different needs.', 'For example,', 'one person wants'], 'Because people have different needs. For example, one person wants the fastest route, but another person wants a cheap or quiet route, like a walk through the park. Older people may also choose a route with fewer stairs.'),
    ('What can cities do to make public transport easier to use?', '· thành phố nên làm gì để giao thông công cộng dễ dùng hơn', 'In my opinion, cities should … . This would …',
     ['In my opinion,', 'cities should', 'put clear maps', 'at every bus stop.'], 'In my opinion, cities should put clear maps at every bus stop and make tickets easy to buy. This would help visitors and older people. Cities could also add more buses at busy times, so people do not have to wait for a long time.'),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("The <B> to Hai Phong leaves from Platform 2 at 9 a.m. It takes about two hours on the railway.", ["train", "plane", "taxi", "map"]),
    ("The number 08 <B> stops outside our school, and I take it every morning.", ["bus", "plane", "flight", "platform"]),
    ("We are going to Da Nang by <B>. We'll be at the airport at seven, and we'll land an hour later.", ["plane", "bus", "train", "ticket"]),
    ("Our <B> to Ho Chi Minh City is VN 213. It leaves at 10:15, so we must be at the airport by 8:15.", ["flight", "platform", "fare", "station"]),
    ("You can't get on the train without a <B>. Buy one at the machine.", ["ticket", "map", "platform", "fare"]),
    ("I don't know this city. Let me look at the <B> on my phone to find the museum.", ["map", "ticket", "fare", "platform"]),
    ("The station is only five minutes from here. Let's <B> there. We don't need a taxi.", ["walk", "fly", "drive", "cross"]),
    ("My mum doesn't like the bus. She <B> to work in her small red car.", ["drives", "walks", "flies", "crosses"], "drive = lái xe (drives)"),
    ("Hanoi to Paris is very far. We can't take a train, so we have to <B>.", ["fly", "drive", "walk", "cross"]),
    ("Look left and right before you <B> the road.", ["cross", "fly", "drive", "change"]),
    ("Please stand behind the yellow line on the <B>. The train is coming.", ["platform", "station", "fare", "map"], None, "V1"),
    ("Let's meet at the railway <B>, near the ticket office.", ["station", "platform", "fare", "flight"], None, "V2"),
    ("I'm only going to Ninh Binh. I'm not coming back today, so a <B> is fine.", ["single ticket", "return ticket", "fare", "platform"], None, "V3"),
    ("I'm going to Hue on Friday and coming back on Sunday. I'd like a <B>, please.", ["return ticket", "single ticket", "map", "platform"], None, "V4"),
    ("The bus <B> is 7,000 dong for each journey. Please have the money ready.", ["fare", "flight", "platform", "map"], None, "V5"),
    ("There's no direct train to Lao Cai from here. You need to <B> at Hanoi.", ["change trains", "get off", "go straight", "turn left"]),
    ("Wait until the doors open, then <B> the bus and show your ticket to the driver.", ["get on", "get off", "turn left", "go straight"]),
    ("This is our stop. Let's <B> the bus here, then walk to the museum.", ["get off", "get on", "change trains", "fly"]),
    ("The museum isn't on this street. <B> at the traffic lights, then it's on your left after 100 metres.", ["Turn left", "Go straight", "Get on", "Cross"]),
    ("Don't turn left or right. <B> on for 200 metres, and the bank is in front of you.", ["Go straight", "Turn left", "Get off", "Change trains"]),
]

TEST_G = [
    ("How long does it <B> to get to the airport by taxi?", ["take", "takes", "took", "taking"], "How long does it take …? (sau does dùng V1)", "G1"),
    ("We go <B> the station every morning.", ["to", "at", "in", "on"], "go + to + nơi đến", "G2"),
    ("Walk <B> the bridge to the other side of the river.", ["across", "under", "at", "into"], "across = băng qua (từ bên này sang bên kia)", "G3"),
    ("Go straight <B> River Street for 300 metres.", ["along", "at", "across", "to"], "along = đi dọc theo", "G4"),
    ("Get <B> the bus at the park. The zoo is next to it.", ["off", "from", "out", "down"], "get off the bus = xuống xe buýt", "G5"),
    ("By bus, it <B> twenty-five minutes to get to school.", ["takes", "take", "is taking", "taking"], "It takes + thời gian (it + V-s)", "G6"),
    ("How long <B> it take to walk to the station? — About ten minutes.", ["does", "do", "is", "has"], "How long does it take …?"),
    ("It <B> me forty minutes to get to work every day.", ["takes", "take", "is", "has"], "It takes + người + thời gian"),
    ("Excuse me, how do I get <B> the museum? — Go straight and turn left.", ["to", "at", "in", "on"], "get to + nơi đến = đi đến"),
    ("Our bus arrives <B> the airport at 8 a.m.", ["at", "in", "to", "on"], "arrive at + một địa điểm cụ thể (airport, station)"),
    ("The train goes <B> a long tunnel under the mountain.", ["through", "across", "along", "over"], "through = xuyên qua (bên trong)"),
    ("Get <B> the train at Platform 3. It leaves in five minutes.", ["on", "off", "in", "at"], "get on the train = lên tàu"),
    ("<B> does it take from your house to the airport by taxi? — About thirty minutes.", ["How long", "How far", "How much", "How often"], "hỏi mất bao lâu: How long does it take …?"),
    ("How <B> do you go to school? — By bike.", ["do", "does", "long", "far"], "How do you go …? (cách đi)"),
    ("How <B> is it from your house to the station? — About two kilometres.", ["far", "long", "much", "many"], "How far = bao xa (khoảng cách)"),
    ("My dad goes to work <B> bus.", ["by", "on", "in", "with"], "by bus / by train / by car"),
    ("I usually go to school <B> foot. It's very close.", ["on", "by", "with", "in"], "on foot = đi bộ"),
    ("The bank is <B> the corner of Hang Bai Street.", ["on", "in", "to", "across"], "on the corner"),
    ("Turn right <B> the post office, and the bakery is on your left.", ["at", "in", "to", "on"], "turn right at + địa điểm"),
    ("Which bus goes <B> the city centre? — The number 9.", ["to", "at", "in", "on"], "go + to + nơi đến"),
]
