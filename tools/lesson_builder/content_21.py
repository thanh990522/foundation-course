# -*- coding: utf-8 -*-
"""Lesson 21 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 21.
Listening (replaces the draft's synthetic audio with real VOA audio):
  Part 1 = VOA Everyday Grammar "Reservations and Rentals" (full episode, 6:20);
  Part 2 = VOA "You Can Learn English for a Hotel Job" — front-desk role-play only (286.2 s–484.9 s of the episode).
Transcripts: voa/21_p1.txt, 21_p2.txt (from the VOA pages). Passage 3 kept from the draft (U.S. National Park Service)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 21
LESSON = dict(
    num="21", file="Lesson21_Hotels_and_Polite_Requests.html",
    title="Hotels & Polite Requests", h1="At the hotel", h1sub="Could you bring us two towels, please?",
    src="Lesson 21 · A1 → A2 · V21, V44 · G45, G48, G95", icons="🏨🛎️🔑🧳🛏️🗺️",
    nav_vocab="🏨", prev="20", vocab_tag="Hotels · requests · 20 words + extras",
    vocab_title="Hotels & polite requests · 20 lesson words + extras",
    grammar_tag="Do you know where …? · What is … like? · give / bring + two objects",
    g1_label="Polite questions", g1_title="1 · Do you know where …? · What is … like? · bring us two towels",
    sp1_label="Part 1 · hotels", sp1_h3="Part 1 · Staying in a hotel", main="#8c5a2b",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "do the washing", "make coffee", "have a rest", "do homework", "lights = them → turn them off",
    "book = it → pick it up", "make the bed", "take out the rubbish", "set the table", "put away = cất đi"])

VOCAB = [
    ("1 · Booking · đặt phòng", [
        ("reservation", "/ˌrezəˈveɪʃn/", "sự đặt chỗ, đặt phòng", "an arrangement to have a room, table or seat for you later", "I’d like to make a reservation for two nights.", "📝"),
        ("single room", "/ˌsɪŋɡl ˈruːm/", "phòng đơn", "a hotel room for one person", "I need a single room for one night.", "🛏️"),
        ("double room", "/ˌdʌbl ˈruːm/", "phòng đôi (một giường lớn)", "a hotel room with one big bed for two people", "We have booked a double room with a balcony.", "🛌"),
        ("per night", "/pə ˈnaɪt/", "mỗi đêm", "for each night you stay", "The campsite costs $42 per night.", "🌙"),
        ("included", "/ɪnˈkluːdɪd/", "đã bao gồm", "already part of an offer or price", "Breakfast is included in the price.", "✅"),
        ("extra charge", "/ˌekstrə ˈtʃɑːdʒ/", "phụ phí", "money you pay in addition to the main price", "Late check-out has an extra charge.", "💲"),
    ]),
    ("2 · At reception · ở quầy lễ tân", [
        ("reception", "/rɪˈsepʃn/", "quầy lễ tân", "the desk where guests arrive and ask for help in a hotel", "You can leave your bags at reception.", "🛎️"),
        ("receptionist", "/rɪˈsepʃənɪst/", "lễ tân", "the person who helps guests at the reception desk", "The receptionist gave me a key.", "💁"),
        ("guest", "/ɡest/", "khách (lưu trú)", "a person who is staying in a hotel", "The hotel has a gym for guests.", "🙋"),
        ("passport", "/ˈpɑːspɔːt/", "hộ chiếu", "an official document you use when you travel to another country", "Please show your passport at check-in.", "🛂"),
        ("key", "/kiː/", "chìa khóa, thẻ phòng", "a small object or card that opens a door", "Tap your key at the lift.", "🔑"),
        ("check in", "/ˌtʃek ˈɪn/", "nhận phòng", "arrive at a hotel and get your room", "You can check in after two o’clock.", "📥"),
        ("check out", "/ˌtʃek ˈaʊt/", "trả phòng", "pay and leave a hotel at the end of your stay", "Guests must check out before eleven.", "📤"),
    ]),
    ("3 · In the room · trong phòng", [
        ("towel", "/ˈtaʊəl/", "khăn tắm", "a piece of cloth you use to dry your body", "Could you bring us two towels, please?", "🛁"),
        ("balcony", "/ˈbælkəni/", "ban công", "a small area outside an upstairs room where you can stand or sit", "Our room has a balcony with a view of the sea.", "🌅"),
        ("air conditioning", "/ˈeə kənˌdɪʃənɪŋ/", "điều hòa", "a system that makes the air in a room cool", "The air conditioning isn’t working.", "❄️"),
        ("view", "/vjuː/", "tầm nhìn, quang cảnh", "what you can see from a place, for example from a window", "I’d like a room with a nice view.", "🏞️"),
    ]),
    ("4 · Hotel services · dịch vụ khách sạn", [
        ("room service", "/ˈruːm ˌsɜːvɪs/", "dịch vụ phòng", "a hotel service that brings food or drink to your room", "We ordered tea from room service.", "🍽️"),
        ("wake-up call", "/ˈweɪk ʌp ˌkɔːl/", "cuộc gọi báo thức", "a phone call from the hotel to wake you at a time you choose", "I would like a wake-up call at 7 a.m.", "⏰"),
        ("lift", "/lɪft/", "thang máy", "a machine that carries people up and down in a building (US: elevator)", "The lift is on the left, past reception.", "🛗"),
    ]),
    ("5 · Bags & giving · hành lý, đưa đồ", [
        ("luggage", "/ˈlʌɡɪdʒ/", "hành lý", "the bags and suitcases you take on a trip", "Can I leave my luggage here?", "🧳"),
        ("bring", "/brɪŋ/", "mang đến", "carry something to the place where the speaker is", "Please bring us two towels.", "🫴"),
        ("take", "/teɪk/", "mang đi", "carry something from here to another place", "Can you take my bags to the room?", "🤲"),
    ]),
]

MATCH = {
    "left": ["check in", "check out", "guest", "balcony", "air conditioning", "room service", "receptionist", "passport", "included", "extra charge"],
    "right": [
        ("a", "money you pay in addition to the main price"),
        ("b", "arrive at a hotel and get your room"),
        ("c", "a person who is staying in a hotel"),
        ("d", "a hotel service that brings food or drink to your room"),
        ("e", "already part of an offer or price"),
        ("f", "pay and leave a hotel at the end of your stay"),
        ("g", "a system that makes the air in a room cool"),
        ("h", "an official document you use when you travel to another country"),
        ("i", "a small area outside an upstairs room where you can stand or sit"),
        ("j", "the person who helps guests at the reception desk"),
    ],
    "key": {"1": "b", "2": "f", "3": "c", "4": "i", "5": "g", "6": "d", "7": "j", "8": "h", "9": "e", "10": "a"},
}

SPELL = [
    ("nhận phòng", "check in", "L21-V1"), ("trả phòng", "check out", "L21-V2"), ("khách lưu trú", "guest", "L21-V3"),
    ("ban công", "balcony", "L21-V4"), ("điều hòa", "air conditioning", "L21-V5"),
    ("sự đặt phòng", "reservation", ""), ("hành lý", "luggage", ""), ("khăn tắm", "towel", ""), ("lễ tân", "receptionist", ""), ("hộ chiếu", "passport", ""),
]

BANK = {
    "words": ["single room", "double room", "reception", "key", "luggage", "lift", "reservation", "towel", "room service", "wake-up call"],
    "items": [
        ("I'm travelling alone, so I only need a ", ".", "single room"),
        ("My husband and I would like a ", " for three nights.", "double room"),
        ("If you have a problem, please call ", " from the phone in your room.", "reception"),
        ("I can't open my door. I think my ", " doesn't work.", "key"),
        ("Our room isn't ready yet. Can we leave our ", " here?", "luggage"),
        ("Our room is on the eighth floor, so we take the ", ".", "lift"),
        ("I'd like to make a ", " for next Friday, please.", "reservation"),
        ("I've just had a shower, but there's no ", " in the bathroom!", "towel"),
        ("We were too tired to go out, so we ordered dinner from ", ".", "room service"),
        ("I have an early flight. Could I have a ", " at 5 a.m., please?", "wake-up call"),
    ],
}

GRAMMAR = [
    ("Câu hỏi gián tiếp: Do you know where …?", ["Câu hỏi trực tiếp", "Câu hỏi lịch sự (gián tiếp)", "Ghi chú"], [
        ["Where <b>is</b> the lift?", "Do you know where the lift [[is]]?", "be đứng <b>sau</b> chủ ngữ"],
        ["When <b>does</b> breakfast <b>start</b>?", "Do you know when breakfast [[starts]]?", "bỏ <i>does</i>, động từ chia theo chủ ngữ"],
        ["Where <b>can</b> we park?", "Do you know where we [[can park]]?", "can đứng sau chủ ngữ"],
        ["<b>Is</b> breakfast included?", "Do you know [[if]] breakfast is included?", "câu Yes/No → dùng <b>if</b>"],
    ], "Sau <b>Do you know + từ để hỏi</b>: chủ ngữ + động từ (không đảo). Không nói <i>Do you know where is the lift?</i>"),
    ("What is … like? (hỏi mô tả)", ["Mẫu", "Ví dụ", "Trả lời"], [
        ["What <b>is</b> + danh từ số ít + like?", "What [[is]] the pool like?", "It’s small but clean."],
        ["What <b>are</b> + danh từ số nhiều + like?", "What [[are]] the rooms like?", "They’re big and quiet."],
    ], "<b>like</b> ở đây nghĩa là “như thế nào”, không phải “thích”. Trả lời bằng tính từ: <i>It’s small.</i> (không nói <i>It’s like small</i>)."),
    ("give / bring + hai tân ngữ", ["Cấu trúc", "Ví dụ", "Ghi chú"], [
        ["V + <b>người</b> + vật", "Please bring [[us]] two towels. · Give [[me]] the key.", "người nhận đứng ngay sau động từ"],
        ["V + vật + <b>to</b> + người", "Please bring two towels [[to us]]. · Give the key [[to me]].", "dùng <b>to</b> trước người nhận"],
        ["Đại từ tân ngữ", "me · you · him · her · it · [[us]] · them", "không dùng <i>we, I, they</i> sau động từ"],
    ], "<b>bring</b> = mang <b>đến</b> chỗ người nói · <b>take</b> = mang <b>đi</b> chỗ khác: <i>Please bring it to my room.</i> · <i>Can you take my bags to the car?</i>"),
    ("Yêu cầu lịch sự", ["Mục đích", "Cấu trúc", "Ví dụ"], [
        ["Nhờ ai làm gì", "Could you + V …, please?", "[[Could you bring]] me a towel, please?"],
        ["Xin phép", "Can I + V …?", "[[Can I leave]] my luggage here?"],
        ["Nói điều mình muốn", "I’d like + danh từ / to V", "[[I’d like]] a room with a view. · [[I’d like to]] make a reservation."],
    ], "Sau <b>Could you / Can I</b> dùng động từ nguyên mẫu, không có <i>to</i>: <i>Could you bring …</i>"),
]
ERRORS = [
    ("Do you know where is the lift?", "Do you know where the lift is?"),
    ("Do you know what time does breakfast start?", "Do you know what time breakfast starts?"),
    ("Could you to bring me a towel, please?", "Could you bring me a towel, please?"),
    ("The receptionist gave a key me.", "The receptionist gave me a key."),
    ("Please bring we two towels.", "Please bring us two towels."),
    ("How is the pool like?", "What is the pool like?"),
]

GP1 = gp1(N, ["Do you know where + S + V: the lift is", "câu Yes/No → if", "Could you + V nguyên mẫu", "bring + vật + to + người",
              "Do you know where + S + can + V", "đại từ tân ngữ: me", "breakfast/the pool = it → opens", "Could you + V nguyên mẫu"])

GP1B = [
    ("Do you know where the car park ", "?", "is", "is", "L21-G1"),
    ("What ", " the pool like?", "is", "is", "L21-G2"),
    ("Please bring ", " two towels. (we / us)", "us", "us", "L21-G3"),
    ("Give the key ", " me.", "to", "to", "L21-G4"),
    ("Do you know when breakfast ", "? (start)", "starts", "starts", "L21-G5"),
    ("Please ", " these towels to our room. (bring / go)", "bring", "bring", "L21-G6"),
    ("Could you give ", " a map, please? (I / me)", "me", "me", ""),
    ("I'd ", " a room with a balcony, please.", "like", "like", ""),
]

GP2 = [
    ("Where is the lift? → <b>Do you know …?</b>", "Do you know where the lift is?", "Do you know where the lift is"),
    ("What time does breakfast start? → <b>Do you know …?</b>", "Do you know what time breakfast starts?", "Do you know what time breakfast starts"),
    ("bring / us / two towels → <b>Could you …, please?</b>", "Could you bring us two towels, please?", "Could you bring us two towels, please|Could you bring us two towels please|Could you bring us two towels|Could you please bring us two towels|Could you bring two towels to us, please|Could you bring two towels to us please|Could you bring two towels to us"),
    ("Is the Wi-Fi free? → <b>Do you know if …?</b>", "Do you know if the Wi-Fi is free?", "Do you know if the Wi-Fi is free|Do you know if the WiFi is free|Do you know whether the Wi-Fi is free"),
    ("what / the rooms / like → <b>(?)</b>", "What are the rooms like?", "What are the rooms like"),
    ("the receptionist / give / me / the key → <b>(quá khứ)</b>", "The receptionist gave me the key.", "The receptionist gave me the key|The receptionist gave the key to me"),
]

GP3 = [
    ("Do you know where is the lift?", "Do you know where the lift is?", "Do you know where the lift is", "câu gián tiếp: S + V"),
    ("Do you know what time does breakfast start?", "Do you know what time breakfast starts?", "Do you know what time breakfast starts", "bỏ does, thêm -s"),
    ("Could you to bring me a towel, please?", "Could you bring me a towel, please?", "Could you bring me a towel, please|Could you bring me a towel please|Could you bring me a towel", "Could you + V (không to)"),
    ("The receptionist gave a key me.", "The receptionist gave me a key.", "The receptionist gave me a key|The receptionist gave a key to me", "give + người + vật"),
    ("Please bring we two towels.", "Please bring us two towels.", "Please bring us two towels|Please bring two towels to us", "đại từ tân ngữ: us"),
    ("How is the pool like?", "What is the pool like?", "What is the pool like|What's the pool like", "What … like?"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA21", title="Reservations and rentals", src="../audio/L21_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Everyday Grammar: Reservations and Rentals",
    form_title="FAMILY TRIP TO BIG BEAR LAKE", example=("Place:", "Big Bear Lake, California"),
    sections=[
        ("1 · Where to stay", [
            ("The writer’s family loves ", ".", "camping"),
            ("Tent space for ", " people", "five|5"),
            ("Cost: $", " a night", "42"),
            ("After paying, she will get an email ", ".", "confirmation"),
        ]),
        ("2 · Bikes", [
            ("She wants to ", " five mountain bikes.", "rent"),
            ("Pedal bikes: $", " a day", "48"),
            ("Electric bikes ($120 a day) come only in the ", " size.", "adult"),
        ]),
        ("3 · On the lake", [
            ("The family’s idea of a good time: a quiet day ", " on the lake", "fishing"),
            ("Boat for the whole day: $", "", "200"),
            ("Remember to bring sunscreen and sun ", ".", "hats"),
        ]),
    ],
    instr='Complete the notes below. Write <b class="lim">ONE WORD AND/OR A NUMBER</b> for each answer.',
)
LIS1_SCRIPT = script(N, "p1", ["My family loves camping", "I want a tent space for five people", "$42 a night", "confirmation",
                                "I’d like to rent five mountain bikes", "Pedal is $48 a day", "We only have electric in the adult size",
                                "A quiet day fishing on the lake", "$200 for the boat", "sun hats"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB21", title="At the front desk", src="../audio/L21_p2.mp3", voa_mp3="", page=_pg2,
    label="VOA Learning English · You Can Learn English for a Hotel Job (front-desk role-play, from 4:46 in the full episode)",
    qs=[
        ("How long does Alice want to stay?", ["from today until Thursday", "for one night only", "from Thursday until Sunday"], 0),
        ("What kind of room is Alice hoping for?", ["a king suite", "a room with a nice view", "a room near the elevator"], 1),
        ("What is the rate for tonight?", ["$219 before tax", "$290 with tax", "$129 before tax"], 0),
        ("When is the pool open?", ["24 hours a day", "from 10 a.m. until 10 p.m.", "every day except Sunday"], 1),
        ("What does Mona ask Alice for?", ["her ID and her credit card", "her passport and phone number", "the name of her company"], 0),
        ("How do guests use the elevator?", ["They tap their key and then press their floor.", "They ask the concierge to take them.", "They show their room number to staff."], 0),
        ("What time does Alice want a wake-up call?", ["6 a.m.", "7 a.m.", "11 a.m."], 1),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["today until Thursday", "a room with a nice view", "$219 before tax", "from 10 a.m. until 10 p.m.",
                                "your ID and your credit card", "tap your key first and after that press your floor", "wake-up call tomorrow at 7 a.m."])

# ---------------- reading ----------------
P1_TITLE = "Checking in at a hotel"
P1 = [
    p1_syllabus(N),
    "The next morning, we get up early and have breakfast in the hotel café. My mother asks the receptionist, 'Do you know when the museum opens?' She tells us that it opens at nine and gives us a free map of the town. We check out at half past ten and leave our luggage at reception, so we can walk around the old town without carrying heavy bags. In the afternoon, we come back, pick up our bags and take a taxi to the station.",
]
P1_TFNG = [
    ("The family has booked a single room.", "FALSE"),
    ("The hotel car park is behind the building.", "TRUE"),
    ("The swimming pool is open until eight.", "TRUE"),
    ("Guests must check out before eight.", "FALSE", "L21-R4 · guests must check out before eleven."),
    ("The hotel café serves vegetarian food.", "NOT GIVEN"),
    ("Children can visit the museum for free.", "NOT GIVEN"),
]
P1_SC = [
    ("The room price includes ", ".", "breakfast", "breakfast", "L21-R2"),
    ("In the room, the ", " is not working.", "air conditioning", "air conditioning", "L21-R3"),
    ("A member of staff brings two extra ", ".", "towels", "towels"),
    ("Room service has an ", ".", "extra charge", "extra charge"),
    ("The museum opens at ", ".", "nine|9|nine o'clock|9 o'clock|9 a.m.", "nine"),
    ("After checking out, the family leaves their ", " at reception.", "luggage|bags", "luggage"),
]

P2_TITLE = "An early arrival at Harbour Hotel"
P2 = [
    ("A", "It is a sunny day in May, and Sara Lee arrives at Harbour Hotel at twelve o'clock. She has a reservation for one night, but the receptionist explains politely that check-in starts at two, and her room is not ready yet. Sara has a free afternoon, and she wants to visit the art gallery near the harbour."),
    ("B", "'Do you know if I can leave my luggage here?' Sara asks. 'Of course,' says the receptionist. She puts Sara's suitcase in a small room behind the desk and gives her a receipt. She also gives Sara a map and shows her the bus stop. 'Bus number 4 goes to the gallery. It takes about ten minutes,' she says."),
    ("C", "Sara returns at half past four and picks up her bag. Her double room is on the second floor, and it has a small balcony with a view of the boats in the harbour. The receptionist gives her a key card and tells her that breakfast is served from seven until ten. It is included in the price."),
    ("D", "In the room, Sara finds only one towel, but a friend is staying with her that evening. She calls reception. 'Could you bring us another towel, please?' she asks. Ten minutes later, a member of staff brings two towels and a bottle of water. Sara thanks him for his help."),
    ("E", "Before going out for dinner, Sara asks one more question at reception: 'Do you know what time I need to check out tomorrow?' The answer is eleven o'clock. Late check-out is possible, but there is an extra charge of fifteen dollars. Sara decides to pack her bag before breakfast, so she can leave on time. She also asks for a wake-up call at seven."),
]
P2_MATCH = [
    ("a description of the view from the room", "C"),
    ("information about paying more to leave late", "E"),
    ("the time when guests can get their rooms", "A"),
    ("directions to a place in the town", "B"),
    ("something a member of staff brought to the room", "D"),
]
P2_WORDS = [("A", "balcony"), ("B", "seven"), ("C", "gallery"), ("D", "towel"), ("E", "passport"), ("F", "eleven"), ("G", "receipt"), ("H", "lift")]
P2_SUMMARY_TITLE = "Sara’s stay"
P2_SUMMARY = ("Sara arrived early, so she visited the {18} while she waited for her room. The receptionist kept her suitcase and gave her a {19}. "
              "Sara's room has a {20} with a view of the boats. She asked for another {21} because a friend was staying with her. "
              "The next day, she must check out at {22} o'clock.")
P2_SUMMARY_KEY = {18: "C", 19: "G", 20: "A", 21: "D", 22: "F"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "a National Historic Landmark."),
    ("B", "hot water and steam into the air."),
    ("C", "the description of the specific room."),
    ("D", "which places are open on their actual dates."),
    ("E", "a short list of priorities."),
    ("F", "a private swimming pool."),
    ("G", "is open all year."),
]
P3_STEMS = [
    ("A geyser sends", "B"),
    ("The National Park Service identifies Old Faithful Inn as", "A"),
    ("Before making a reservation, it is a good idea to read", "C"),
    ("A guest planning a winter trip needs to check", "D"),
    ("Before they book, two friends with different wishes can make", "E"),
]
P3_MCQ = [
    ("Where is the Old Faithful area?", ["in the Upper Geyser Basin", "next to a big city", "outside the park", "by the sea"], 0),
    ("What is true about rooms in the older part of Old Faithful Inn?", ["They all have a private bathroom.", "Some have a private bathroom and some do not.", "None of them has a bathroom.", "They are only open in winter."], 1),
    ("How can guests make a reservation?", ["only in person", "online or by phone", "only by letter", "only through a travel agent"], 1),
    ("What is the main idea of the passage?", [
        "Yellowstone has only one hotel.",
        "Visitors should think about location, room details and dates before they book.",
        "Geysers are too dangerous for visitors.",
        "Winter is the best time to visit Yellowstone."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · What hotel guests want (80–100 words)', h='Task 1 · What is most important in a hotel?',
    task=task_text('The table below shows what 40 hotel guests think is the most important thing in a hotel: 20 business travellers and 20 families.'),
    chart=dict(kind='table', title='The most important thing in a hotel: answers of 40 guests', unit='Number of guests',
               cols=['Most important thing', 'Business travellers', 'Families', 'Total'],
               rows=[['Free Wi-Fi', 10, 3, 13], ['Breakfast included', 3, 7, 10], ['A swimming pool', 0, 6, 6], ['A quiet room', 5, 1, 6], ['A balcony', 2, 3, 5]]),
    outline=[
        ('Introduction', 'One sentence: what does the table show? Who answered?', 'What does the table show? Which two groups?',
         ['The table shows the answers of 40 hotel guests', 'to one question: …']),
        ('Overview', 'Start with <b>Overall, …</b> Say the top answer for each group. No numbers here.', 'What is the main point?',
         ['Overall, free Wi-Fi is the most important thing for …', 'but families think … is …']),
        ('Details 1<br>Business travellers', 'Give the numbers for business travellers.', 'What do business travellers want?',
         ['Ten business travellers choose free Wi-Fi', 'five want a quiet room', 'none of them choose …']),
        ('Details 2<br>Families', 'Give the numbers for families and show the difference.', 'What do families want?',
         ['For families, seven guests choose …', 'Only three families want …', 'just one family wants …']),
    ],
    model=[
        'The table shows the answers of 40 hotel guests to one question: what is the most important thing in a hotel?',
        'Overall, free Wi-Fi is the most important thing for business travellers, but families think that breakfast is the most important.',
        'Ten business travellers choose free Wi-Fi, and five want a quiet room. Only three want breakfast included, and none of them choose a swimming pool.',
        'For families, seven guests choose breakfast included, and six choose a swimming pool. Only three families want free Wi-Fi, and just one family wants a quiet room.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Location or facilities? (150–180 words)', h='Task 2 · What matters most when you choose a hotel?',
    task='Some people think that location is more important than room facilities when they choose a hotel for a short trip.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Location or facilities – which is more important for me?',
         ['Some people think that …', 'I agree with this view', 'for two main reasons']),
        ('Body 1', 'Reason 1 + an example from a trip.', 'Where do I spend most of my time on a short trip?',
         ['Firstly, …', 'spend most of their time outside', 'close to a station / the main sights', 'For example, …']),
        ('Body 2', 'Reason 2 + an example.', 'How does a good location help me rest?',
         ['Secondly, …', 'go back to their room', 'go out again in the evening']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'Who needs special facilities?',
         ['Of course, …', 'a big room / a lift', 'young children / heavy luggage', 'However, …']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What should travellers do first?',
         ['In conclusion, …', 'choose a good location first', 'the facilities they really need']),
    ],
    model=[
        'Some people think that location is more important than room facilities when they choose a hotel for a short trip. I agree with this view for two main reasons.',
        'Firstly, on a short trip, guests spend most of their time outside. A hotel close to a station or the main sights means less time on buses and taxis. For example, last year my family stayed near the old town in Hoi An, so we walked everywhere.',
        'Secondly, a good location makes it easy to rest during the day. Guests can go back to their room after lunch and then go out again in the evening.',
        'Of course, some facilities are still important. A family with young children may need a big room, and a guest with heavy luggage may need a lift. However, most travellers can check these things after they choose the area.',
        'In conclusion, I believe people should choose a good location first and then check the facilities they really need.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('What do you look for in a hotel?', '· bạn tìm gì ở một khách sạn', 'I look for a hotel that is … . It should also have …',
     ['I look for a hotel', 'that is clean', 'and near the centre.', 'It should also have'], 'I look for a hotel that is clean and near the centre. It should also have free Wi-Fi, because I need to check maps and send messages.'),
    ('Do you prefer a single or a double room on a trip?', '· thích phòng đơn hay phòng đôi', 'I prefer a … room because …',
     ['I prefer', 'a double room', 'because I usually travel', 'with my sister.'], "I prefer a double room because I usually travel with my sister. It's also cheaper than two single rooms, and we like talking before we sleep."),
    ('What do you usually ask at reception?', '· bạn thường hỏi gì ở quầy lễ tân', 'I usually ask about … . For example, ‘Do you know …?’',
     ['I usually ask', 'about breakfast.', 'For example,', "'Do you know when breakfast starts?'"], 'I usually ask about breakfast and the Wi-Fi. For example, I say, ‘Do you know when breakfast starts?’ or ‘Could you tell me the Wi-Fi password?’'),
    ('What do you do if something in your room doesn’t work?', '· làm gì khi đồ trong phòng bị hỏng', 'I call reception and say, ‘Could you …, please?’',
     ['I call reception', 'and ask politely:', "'Could you send someone", "to fix it, please?'"], "I call reception and ask politely: ‘The air conditioning isn't working. Could you send someone to fix it, please?’ Usually they send someone quickly."),
    ('Would you pay extra for breakfast at a hotel?', '· có trả thêm tiền cho bữa sáng không', 'Yes, I would. / No, I wouldn’t, because …',
     ["No, I wouldn't,", 'because there are', 'cheap cafés', 'near most hotels.'], "No, I wouldn't, because there are usually cheap cafés near most hotels. But if breakfast is included, I always eat there."),
]
CUE = dict(
    h='Part 2 · Describe a hotel or another place you stayed at',
    card='Describe a hotel or another place you stayed at.',
    points=['where it was and when you stayed there', 'what the room was like', 'what you asked the staff for'],
    explain='and explain whether you would stay there again and why.',
    lines=[
        ('Where and when', '· ở đâu, khi nào', 'I’d like to describe … in … . I stayed there …',
         ["I'd like to describe", 'a small hotel in Hoi An.', 'I stayed there', 'last summer with my family.'], "I'd like to describe a small hotel in Hoi An. I stayed there last summer with my family."),
        ('The room', '· căn phòng', 'The room was … . It had …',
         ['The room was', 'clean and bright.', 'It had a balcony', 'with a view of the river.'], 'The room was clean and bright. It had a balcony with a view of the river.'),
        ('A request', '· yêu cầu với nhân viên', 'I asked the receptionist, ‘Could you …?’',
         ['I asked the receptionist,', "'Could you give us", 'a map of the town,', "please?'"], "I asked the receptionist, 'Could you give us a map of the town, please?'"),
        ('Again?', '· có ở lại lần nữa không', 'I would / wouldn’t stay there again because …',
         ['I would stay there again', 'because the staff', 'were very friendly', 'and helpful.'], 'I would stay there again because the staff were very friendly and helpful.'),
    ],
    model='I’d like to describe a small family hotel in Hoi An, where I stayed with my parents last summer for three nights. The hotel was in a quiet street, but it only took five minutes to walk to the old town. Our room was on the second floor. It was clean and bright, and it had a small balcony with a view of the river. Breakfast was included in the price, and we ate fresh fruit and banh mi every morning. On the first day, I asked the receptionist, ‘Could you give us a map of the town, please?’ She gave us a map and showed us the best places to eat. On the last day, our bus left in the evening, so we asked if we could leave our luggage at reception. There was no extra charge. I would definitely stay there again because the location was perfect and the staff were very friendly and helpful.',
)
SP3 = [
    ('What information should hotels give before guests book?', '· khách sạn nên cung cấp thông tin gì trước khi đặt', 'I think hotels should tell guests … . For example, …',
     ['I think hotels should', 'tell guests', 'the real price', 'and what is included.'], 'I think hotels should tell guests the real price and what is included. For example, they should say if there is an extra charge for breakfast or parking. Clear photos of the rooms are also important, so guests know what they are paying for.'),
    ('When are room facilities more important than location?', '· khi nào tiện nghi quan trọng hơn vị trí', 'Facilities are more important when … . For instance, …',
     ['Facilities are more important', 'when you stay', 'for a long time', 'or travel with children.'], 'Facilities are more important when you stay for a long time or travel with children. For instance, a family may need a big room and a kitchen. On a business trip, a quiet room and a desk can also be more important than the location.'),
    ('How can staff help a guest who arrives early?', '· nhân viên giúp khách đến sớm thế nào', 'They can … . They could also …',
     ['They can keep', "the guest's luggage", 'at reception.', 'They could also'], "They can keep the guest's luggage at reception. They could also give the guest a map and suggest a café or a museum nearby. If a room is ready early, staff can let the guest check in, which makes a very good first impression."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("I'm travelling alone, so I only need a <B>.", ["single room", "double room", "balcony", "lift"]),
    ("My wife and I would like a <B> with one big bed, please.", ["double room", "single room", "towel", "key"]),
    ("When you arrive at the hotel, go to <B> first. They will give you your room key.", ["reception", "luggage", "balcony", "room service"]),
    ("Here is your <B>. Your room is 305 on the third floor.", ["key", "towel", "lift", "passport"]),
    ("We have a lot of <B>: three big suitcases and two bags.", ["luggage", "reception", "lift", "balcony"]),
    ("Our room is on the twelfth floor, so we always take the <B>.", ["lift", "key", "towel", "balcony"]),
    ("I have a <B> for two nights under the name Tran Minh. Here is the booking email.", ["reservation", "luggage", "towel", "lift"]),
    ("We're sitting by the window. Could you <B> us some more coffee, please?", ["bring", "take", "check out", "include"]),
    ("Our room is on the fifth floor. Let's <B> the lift, not the stairs.", ["take", "bring", "check in", "include"], "take the lift = đi thang máy"),
    ("I want to go swimming, but there's no <B> in the bathroom. Can I have one?", ["towel", "key", "lift", "balcony"]),
    ("You can <B> from 2 p.m. Your room will be ready then.", ["check in", "check out", "take", "bring"], None, "V1"),
    ("Please <B> before 12 noon on your last day and leave your key at reception.", ["check out", "check in", "bring", "include"], None, "V2"),
    ("Breakfast is free for every hotel <B>. Just show your room key.", ["guest", "receptionist", "passport", "balcony"], None, "V3"),
    ("Our room has a small <B>. We can sit outside and look at the sea.", ["balcony", "lift", "reception", "luggage"], None, "V4"),
    ("It's 37 degrees outside, but the room is cool because the <B> is on.", ["air conditioning", "room service", "balcony", "reception"], None, "V5"),
    ("I'm too tired to go to the restaurant. Let's call <B> and eat in our room.", ["room service", "air conditioning", "balcony", "check-out"]),
    ("The <B> at the front desk is very friendly. She speaks three languages.", ["receptionist", "guest", "passport", "balcony"]),
    ("Foreign visitors must show their <B> when they check in.", ["passport", "towel", "balcony", "lift"]),
    ("The room costs 900,000 dong a night, and breakfast is <B>. You don't pay extra for it.", ["included", "extra", "booked", "free of"], "included = đã bao gồm"),
    ("You can use the gym for free, but there is an <B> of 100,000 dong for the spa.", ["extra charge", "included", "reservation", "air conditioning"]),
]

TEST_G = [
    ("Do you know where the car park <B>?", ["is", "are", "does", "be"], "câu hỏi gián tiếp: Do you know where + S + is? (không đảo)", "G1"),
    ("What <B> the pool like? — It's big and very clean.", ["is", "does", "are", "do"], "What is … like? = … như thế nào?", "G2"),
    ("Please bring <B> two towels.", ["us", "we", "our", "ours"], "bring + người (us) + vật", "G3"),
    ("Give the key <B> me, please.", ["to", "for", "at", "with"], "give + vật + to + người", "G4"),
    ("Do you know when breakfast <B>?", ["starts", "does start", "start", "is start"], "câu hỏi gián tiếp: when + S + V-s (không dùng does)", "G5"),
    ("Please <B> these towels to our room.", ["bring", "go", "come", "give"], "bring + vật + to + nơi chốn", "G6"),
    ("Excuse me, do you know where <B>?", ["the lift is", "is the lift", "the lift", "is lift"], "câu hỏi gián tiếp: where + S + is"),
    ("Can you tell me what time <B>?", ["the restaurant opens", "does the restaurant open", "opens the restaurant", "the restaurant open"], "câu hỏi gián tiếp: what time + S + V-s"),
    ("Could you give <B> our passports back, please?", ["us", "we", "our", "ours"], "give + us + vật"),
    ("Could you bring <B> a cup of tea, please? I'm in Room 305.", ["me", "I", "my", "mine"], "bring + me + vật"),
    ("Can you send the bill <B> my email address?", ["to", "for", "at", "with"], "send + vật + to + người / nơi"),
    ("I'd like <B> a double room for two nights.", ["to book", "book", "booking", "books"], "would like + to V"),
    ("<B> I have a wake-up call at 6 a.m., please?", ["Could", "Do", "Am", "Would like"], "yêu cầu lịch sự: Could I have …?"),
    ("Could you <B> me a taxi to the airport, please?", ["call", "calling", "to call", "calls"], "Could you + V1"),
    ("What <B> the rooms like? — They're small but comfortable.", ["are", "is", "do", "does"], "the rooms (số nhiều) → What are … like?"),
    ("Do you know if the hotel <B> a swimming pool?", ["has", "have", "does have", "is"], "câu hỏi gián tiếp: if + S + has"),
    ("Can you show <B> the way to our room, please?", ["us", "we", "our", "ours"], "show + us + vật"),
    ("Could you tell me <B> the nearest bank is?", ["where", "what", "who", "which"], "câu hỏi gián tiếp: tell me where + S + is"),
    ("Is breakfast included <B> the price?", ["in", "on", "at", "for"], "included in the price"),
    ("I'd like a room <B> a sea view, please.", ["with", "of", "for", "in"], "a room with a view"),
]
