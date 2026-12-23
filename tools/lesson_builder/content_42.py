# -*- coding: utf-8 -*-
"""Lesson 42 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 42.
Listening: VOA Learning English "Mardi Gras: The Biggest Party in New Orleans" (voa/42_p1.txt, full) and
"Let's Learn English Level 2", Lesson 7 "Tip Your Tour Guide" (voa/42_p2.txt, 0–195.7 s; the preposition song at the end is cut).
Passage 3: Wikipedia, "Vietnam Museum of Ethnology", "Rade people", "Dong Son drum", "Water puppetry", "Temple of Literature, Hanoi" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening table + note completion · map labelling + multiple choice;
Reading TFNG + diagram labelling · matching headings + sentence endings · matching features (places) + choose TWO ×2;
Writing Task 1 two maps · Task 2 advantages and disadvantages."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text, VN_MAP

N = 42
LESSON = dict(
    num="42", file="Lesson42_Places_That_Tell_Stories.html",
    title="Places That Tell Stories", h1="Places that tell stories", h1sub="The guide who welcomed us was a retired teacher.",
    src="Lesson 42 · A1 → A2 · V24, V27, V33, V50 · G72, G113, G114", icons="🏛️🎭🎬🏮🧭🎉",
    nav_vocab="🏛️", prev="41", vocab_tag="Museums · traditions · people · 20 words + extras",
    vocab_title="People, places and traditions · 20 lesson words + extras",
    grammar_tag="the guide who … · the museum that … · the film we watched · the UK",
    g1_label="who, which, that", g1_title="1 · who / which / that · place names",
    sp1_label="Part 1 · museums and festivals", sp1_h3="Part 1 · Interview: museums, landmarks and festivals", main="#b3541e",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 41 ----------------
WARMUP = [
    ("She <B> me that the meeting was at ten.", ["told", "said", "spoke"], "told", "Có người nghe (me) ngay sau → told."),
    ("The teacher asked us <B> our phones.", ["turn off", "to turn off", "turning off"], "to turn off", "ask + người + to V."),
    ("He said <B> his train was late.", ["what", "to", "that"], "that", "said (that) + câu."),
    ("I went to the post office <B> a letter.", ["to send", "for send", "sending"], "to send", "Mục đích: to + V."),
    ("The nurse told my father <B> any salt.", ["don’t eat", "to not", "not to eat"], "not to eat", "Dặn đừng làm: not to + V."),
    ("Please <B> me to buy some milk. I always forget.", ["repeat", "remind", "invite"], "remind", "remind = nhắc nhở."),
    ("The pilot made an <B> about the weather in Hanoi.", ["instruction", "appointment", "announcement"], "announcement", "announcement = thông báo."),
    ("I broke her cup, so I <B>.", ["apologised", "arranged", "informed"], "apologised", "apologise = xin lỗi."),
    ("You need your parents’ <B> to go on this trip.", ["request", "permission", "message"], "permission", "permission = sự cho phép."),
    ("We <B> the chairs in a circle before the party.", ["arranged", "clarified", "replied"], "arranged", "arrange = sắp xếp."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · People · con người", [
        ("actor", "/ˈæktə/", "diễn viên", "a person who plays a part in a film or a play", "The actor forgot his words.", "🎭"),
        ("director", "/dəˈrektə/", "đạo diễn", "the person who tells the actors in a film what to do", "The director wanted to film in the rain.", "🎬"),
        ("guide", "/ɡaɪd/", "hướng dẫn viên", "a person who shows visitors around a place", "Our guide knew a story about every street.", "🧭"),
        ("resident", "/ˈrezɪdənt/", "cư dân", "a person who lives in a place", "The residents don’t want a new road here.", "🏘️"),
        ("visitor", "/ˈvɪzɪtə/", "khách tham quan", "a person who comes to see a place or another person", "The zoo has a thousand visitors a day.", "🧳"),
    ]),
    ("2 · Places · địa điểm", [
        ("country", "/ˈkʌntri/", "đất nước", "a place with its own people and government, like Vietnam or Japan", "Which country are you from?", "🌏"),
        ("museum", "/mjuˈziːəm/", "bảo tàng", "a building where you can see old or interesting things", "The museum is closed on Mondays.", "🏛️"),
        ("landmark", "/ˈlændmɑːk/", "địa danh nổi bật", "a building or place that is easy to recognise", "The tall tower is a landmark in our town.", "🗼"),
        ("destination", "/ˌdestɪˈneɪʃn/", "điểm đến", "the place that you are travelling to", "Phu Quoc is a popular destination.", "📍"),
        ("temple", "/ˈtempl/", "đền, miếu", "a building where people pray", "Take off your hat in the temple.", "🛕"),
    ]),
    ("3 · Traditions and culture · truyền thống và văn hóa", [
        ("festival", "/ˈfestɪvl/", "lễ hội", "special days when people celebrate something", "There’s a flower festival in Da Lat.", "🎉"),
        ("tradition", "/trəˈdɪʃn/", "truyền thống", "something that people have done for many years", "It’s a tradition to visit relatives at Tet.", "🏮"),
        ("culture", "/ˈkʌltʃə/", "văn hóa", "the ideas, art and way of life of a group of people", "I’d like to learn about Korean culture.", "🎎"),
        ("heritage", "/ˈherɪtɪdʒ/", "di sản", "buildings and traditions that come to us from the past", "These old songs are part of our heritage.", "🏺"),
        ("ancient", "/ˈeɪnʃənt/", "cổ xưa", "thousands of years old", "They found an ancient drum in a field.", "🗿"),
    ]),
    ("4 · Showing and protecting · trưng bày và gìn giữ", [
        ("exhibition", "/ˌeksɪˈbɪʃn/", "triển lãm", "a show of art or other interesting things", "We saw an exhibition of old maps.", "🖼️"),
        ("historic", "/hɪˈstɒrɪk/", "có giá trị lịch sử", "important in history", "This is a historic house.", "🏰"),
        ("preserve", "/prɪˈzɜːv/", "bảo tồn", "keep something safe for the future", "We must preserve our old forests.", "🛡️"),
        ("recommendation", "/ˌrekəmenˈdeɪʃn/", "lời giới thiệu", "an idea that someone gives you about what is good", "Thanks for the restaurant recommendation!", "👍"),
    ]),
    ("5 · Telling a story · kể một câu chuyện", [
        ("because", "/bɪˈkɒz/", "bởi vì", "for the reason that", "I’m late because I missed the bus.", "💡"),
        ("before", "/bɪˈfɔː/", "trước khi", "earlier than", "Call me before you leave.", "⏮️"),
        ("after", "/ˈɑːftə/", "sau khi", "later than", "We had ice cream after lunch.", "⏭️"),
        ("legend", "/ˈledʒənd/", "truyền thuyết", "a very old story that may not be true", "There’s a legend about a turtle in this lake.", "🐉"),
    ]),
]

MATCH = {
    "left": ["heritage", "exhibition", "landmark", "guide", "resident", "culture", "historic", "preserve", "recommendation", "destination"],
    "right": [
        ("a", "the place that you are travelling to"),
        ("b", "a person who lives in a place"),
        ("c", "keep something safe for the future"),
        ("d", "buildings and traditions that come to us from the past"),
        ("e", "a building or place that is easy to recognise"),
        ("f", "an idea that someone gives you about what is good"),
        ("g", "the ideas, art and way of life of a group of people"),
        ("h", "a show of art or other interesting things"),
        ("i", "important in history"),
        ("j", "a person who shows visitors around a place"),
    ],
    "key": {"1": "d", "2": "h", "3": "e", "4": "j", "5": "b", "6": "g", "7": "i", "8": "c", "9": "f", "10": "a"},
}

SPELL = [
    ("di sản", "heritage", "L42-V1"), ("triển lãm", "exhibition", "L42-V2"), ("địa danh nổi bật", "landmark", "L42-V3"),
    ("hướng dẫn viên", "guide", "L42-V4"), ("cư dân", "resident", "L42-V5"),
    ("văn hóa", "culture", ""), ("bảo tồn", "preserve", ""), ("điểm đến", "destination", ""), ("truyền thống", "tradition", ""), ("lễ hội", "festival", ""),
]

BANK = {
    "words": ["actor", "director", "country", "festival", "museum", "visitor", "tradition", "because", "before", "after"],
    "items": [
        ("The ", " who plays the king is only twenty years old.", "actor"),
        ("The ", " told everybody to repeat the last scene.", "director"),
        ("Italy is a ", " that looks like a boot on the map.", "country"),
        ("There’s music in every street during the summer ", ".", "festival"),
        ("The ", " has a room full of old bicycles, and it’s free on Sundays.", "museum"),
        ("Every ", " gets a free map at the entrance.", "visitor"),
        ("It’s a family ", " to make rice cakes together every Tet.", "tradition"),
        ("We stayed inside ", " it was raining.", "because"),
        ("Always look both ways ", " you cross the street.", "before"),
        ("We were tired ", " the long walk, so we sat down in a café.", "after"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("who / which / that: nói rõ người nào, vật nào", ["Mẫu", "Dùng cho", "Ví dụ"], [
        ["người + <b>who / that</b> + V", "người", "The guide [[who welcomed us]] was a teacher."],
        ["vật + <b>which / that</b> + V", "đồ vật, nơi chốn, con vật", "It’s a museum [[that tells the story]] of our town."],
        ["… + <b>who / which / that</b> + S + V", "S khác làm hành động", "These are tools [[that people used]] in the past."],
    ], "who / which / that thay cho he, she, it, they. Không viết cả hai: <s>the guide who she welcomed us</s>."),
    ("Bỏ who / which / that: nhận biết khi đọc và nghe", ["Câu đầy đủ", "Câu rút gọn", "Vì sao?"], [
        ["The film <b>that we watched</b> was short.", "The film [[we watched]] was short.", "ngay sau có S khác (we) → bỏ được"],
        ["The man <b>who I met</b> is a guide.", "The man [[I met]] is a guide.", "ngay sau có S khác (I) → bỏ được"],
        ["The guide <b>who welcomed us</b> was kind.", "không bỏ được", "ngay sau là động từ → phải giữ [[who]]"],
    ], "Không nhắc lại tân ngữ: <s>The film we watched it was short</s> → The film we watched was short."),
    ("Tên địa danh: có the hay không?", ["Không có the", "Có the", "Ví dụ"], [
        ["phần lớn tên nước, thành phố: Vietnam, Hue, France", "tên nước có Kingdom, States; tên số nhiều: the UK, the USA, the Philippines", "She lives in [[the UK]]."],
        ["hồ, một ngọn núi: Lake Geneva, Mount Fuji", "sông, biển, dãy núi: the Red River, the Pacific, the Alps", "The boat goes down [[the Red River]]."],
        ["đường phố, công viên: Oxford Street, Hyde Park", "phần lớn bảo tàng, nhà hát, khách sạn: the National Museum", "We visited [[the National Museum]]."],
    ], "Nói phương hướng cũng dùng the: in <b>the</b> north of Vietnam, in <b>the</b> centre of Hanoi."),
]
ERRORS = [
    ("The man which lives here is a guide.", "The man who lives here is a guide."),
    ("I met a woman who she speaks Thai.", "I met a woman who speaks Thai."),
    ("The film we watched it was short.", "The film we watched was short."),
    ("The girl lives next door is an actor.", "The girl who lives next door is an actor."),
    ("My sister works in UK.", "My sister works in the UK."),
    ("The book who I bought was cheap.", "The book that I bought was cheap."),
]

GP1 = [
    ("The boy <B> won the race is only eleven.", ["which", "who", "he"], "who", "người → who / that."),
    ("Is this the key <B> opens the back door?", ["that", "who", "it"], "that", "vật → that / which."),
    ("Where’s the bag <B> yesterday?", ["you bought it", "bought you", "you bought"], "you bought", "bỏ that, không nhắc lại it."),
    ("The shoes <B> Lan is wearing are mine.", ["who", "which", "they"], "which", "vật → which / that."),
    ("Next year, my uncle is moving to <B>.", ["the France", "a France", "France"], "France", "tên nước thường không có the."),
    ("The people <B> at the party were very friendly.", ["who met", "I met", "I met them"], "I met", "có S (I) ngay sau → bỏ được who; không thêm them."),
    ("We took a boat on <B>.", ["the Mekong River", "Mekong River", "a Mekong River"], "the Mekong River", "tên sông có the."),
    ("I don’t like films <B> have sad endings.", ["who", "they", "that"], "that", "vật → that / which."),
]

GP1B = [
    ("The guide ", " welcomed us was a teacher. (who / which)", "who|that", "who", "L42-G1"),
    ("The museum ", " we visited was interesting. (which / who)", "which|that", "which", "L42-G2"),
    ("These are tools ", " people used. (that / who)", "that|which", "that", "L42-G3"),
    ("The film we ", " was short. (watch, past)", "watched", "watched", "L42-G4"),
    ("She lives in ", " UK. (the / no article)", "the", "the", "L42-G5"),
    ("A person ", " knows the area can help us. (who / which)", "who|that", "who", "L42-G6"),
    ("The photos ", " took in Hue are beautiful. (she / which)", "she", "she", ""),
    ("I’d like a phone ", " takes good photos. (which / who)", "which|that", "which", ""),
]

GP2 = [
    ("I met a girl. She speaks five languages. → <b>I met a girl who …</b>", "I met a girl who speaks five languages.", "I met a girl who speaks five languages|I met a girl that speaks five languages"),
    ("She bought a coat. It was very expensive. → <b>The coat that …</b>", "The coat that she bought was very expensive.", "The coat that she bought was very expensive|The coat which she bought was very expensive|The coat she bought was very expensive"),
    ("This bus goes to the airport. → <b>This is the bus …</b>", "This is the bus that goes to the airport.", "This is the bus that goes to the airport|This is the bus which goes to the airport"),
    ("A man called you. He didn’t say his name. → <b>The man who …</b>", "The man who called you didn’t say his name.", "The man who called you didn’t say his name|The man who called you did not say his name|The man that called you didn’t say his name|The man that called you did not say his name"),
    ("We watched a film. It was about a famous singer. → <b>The film …</b>", "The film that we watched was about a famous singer.", "The film that we watched was about a famous singer|The film which we watched was about a famous singer|The film we watched was about a famous singer"),
    ("My cousin lives in the United Kingdom. (viết tắt) → <b>My cousin lives in …</b>", "My cousin lives in the UK.", "My cousin lives in the UK|My cousin lives in the U.K."),
]

GP3 = [
    ("The shop who sells these bags is closed.", "The shop that sells these bags is closed.", "The shop that sells these bags is closed|The shop which sells these bags is closed", "vật, nơi chốn → that / which"),
    ("The people which work here are friendly.", "The people who work here are friendly.", "The people who work here are friendly|The people that work here are friendly", "người → who / that"),
    ("I like the hat that you’re wearing it.", "I like the hat that you’re wearing.", "I like the hat that you’re wearing|I like the hat that you are wearing|I like the hat you’re wearing|I like the hat you are wearing|I like the hat which you’re wearing|I like the hat which you are wearing", "that đã thay cho it, không nhắc lại"),
    ("The boy sits next to me is from Hue.", "The boy who sits next to me is from Hue.", "The boy who sits next to me is from Hue|The boy that sits next to me is from Hue|The boy sitting next to me is from Hue", "cần who trước động từ sits"),
    ("Red River is in the north of Vietnam.", "The Red River is in the north of Vietnam.", "The Red River is in the north of Vietnam", "tên sông có the"),
    ("We want to visit the Japan next year.", "We want to visit Japan next year.", "We want to visit Japan next year", "tên nước thường không có the"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA42", title="The biggest party in New Orleans", src="../audio/L42_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Mardi Gras: The Biggest Party in New Orleans",
    blocks=[
        dict(type="table", title="MARDI GRAS: THE FACTS", head=["", "First fact", "Second fact"], rows=[
            ["The name", ("gap", "It comes from the ", " language.", "French"), ("gap", "It means “Fat ", "”.", "Tuesday")],
            ["The time", ("gap", "Activities start in ", ".", "January"), "They last for weeks."],
            ["The parades", ("gap", "Some floats (big parade vehicles) carry ", " people.", "250|two hundred fifty|two hundred and fifty"), ("gap", "Tall hats are made from bird ", ".", "feathers")],
        ]),
        dict(type="notes", title="TRADITIONS AND MUSIC", sections=[
            ("On the floats", [("People cover their faces with beautiful ", ".", "masks"), ("They throw cups and ", " to the crowds.", "necklaces")]),
            ("King Cake", [("There is a small plastic ", " inside one piece.", "baby"), ("The person who gets it must hold the next ", ".", "party")]),
            ("The city", [("New Orleans is the birthplace of ", ".", "jazz")]),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["comes from the French language", "Fat Tuesday", "activities start in January", "carry up to two hundred fifty people", "made from bird feathers",
                                "masks cover the faces", "throw cups and necklaces", "a small plastic baby", "hold the next party", "the birthplace of jazz"])

_pg2, _mp2, _ = voa(N, "p2")
_TOUR = (  # route sketch: the order and the sides (left / right) follow the audio; not to scale
    '<svg viewBox="0 0 400 296" role="img" aria-label="Sketch map of the tour. The tour starts and finishes at Union Station in the north-east. It goes west along a road. Near the river, A is on '
    'the right of the road and B is on the left. The tour crosses a bridge, goes into the river and sails south-east. E is on the right bank of the river, next to an airport, and D is on the left'
    ' bank. It leaves the water and goes along railroad tracks. F is at the beginning of the tracks and G is after the end of the tracks. Then the tour turns north. C is between G and Union Stati'
    'on." style="width:100%;max-width:640px;display:block;font-family:var(--sans);background:#f5f1e6;border:1px solid #cfc8b8;border-radius:8px"><path d="M50 0C54 44 58 84 80 122C100 156 118 186 '
    '128 214C140 244 146 268 148 296H262C256 268 244 242 224 216C200 184 160 156 140 112C126 78 118 38 116 0Z" fill="#bfdcef" stroke="#7fb0d0" stroke-width="1"/><path d="M352 66H30" stroke="#d8d0'
    'bd" stroke-width="13" stroke-linecap="round" fill="none"/><path d="M56 57.5H122M56 74.5H124" stroke="#6b6357" stroke-width="2"/><path d="M352 66V196" stroke="#d8d0bd" stroke-width="13" strok'
    'e-linecap="round" fill="none"/><path d="M100 258L318 206" stroke="#4a4540" stroke-width="7" stroke-dasharray="2 5"/><path d="M100 258L318 206" stroke="#4a4540" stroke-width="1.6"/><path d="M'
    '340 66H36Q28 66 28 74V104Q28 116 40 120L96 142C126 170 158 196 172 226C182 250 190 262 206 262C232 262 238 246 262 240L330 223Q352 217 352 196V84" fill="none" stroke="#b3541e" stroke-width="'
    '3.2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 5"/><path d="M6.5 0L-4.9 5.2V-5.2Z" transform="translate(262 66) rotate(180)" fill="#b3541e"/><path d="M6.5 0L-4.9 5.2'
    'V-5.2Z" transform="translate(28 96) rotate(90)" fill="#b3541e"/><path d="M6.5 0L-4.9 5.2V-5.2Z" transform="translate(131 174) rotate(46)" fill="#b3541e"/><path d="M6.5 0L-4.9 5.2V-5.2Z" tran'
    'sform="translate(300 230.5) rotate(-14)" fill="#b3541e"/><path d="M6.5 0L-4.9 5.2V-5.2Z" transform="translate(352 150) rotate(-90)" fill="#b3541e"/><circle cx="352" cy="66" r="8" fill="#b354'
    '1e" stroke="#fff" stroke-width="2"/><text x="396" y="25" text-anchor="end" font-size="12.6" font-weight="700" fill="#b3541e">START and FINISH</text><text x="396" y="43" text-anchor="end" fon'
    't-size="14" font-weight="700" fill="#2f2a24">Union Station</text><text x="87" y="48" text-anchor="middle" font-size="13" font-weight="600" fill="#2f2a24">bridge</text><text x="222" y="285" t'
    'ext-anchor="middle" font-size="14" font-weight="600" fill="#2b6b95" font-style="italic">river</text><text x="64" y="286" text-anchor="middle" font-size="13" font-weight="600" fill="#2f2a24">'
    'airport</text><path d="M54 262l22 -5 5 -9 4 0 -2 9 14 -3c4 -1 5 4 1 5l-14 3 6 8 -4 1 -9 -7 -13 3z" transform="translate(-14 6)" fill="#6b6357"/><text x="300" y="264" text-anchor="middle" fon'
    't-size="13" font-weight="600" fill="#2f2a24">railroad tracks</text><rect x="151" y="23" width="22" height="22" rx="4" fill="#fff" stroke="#222" stroke-width="1.3"/><text x="162" y="39" text-'
    'anchor="middle" font-size="14" font-weight="700" fill="#111">A</text><rect x="151" y="89" width="22" height="22" rx="4" fill="#fff" stroke="#222" stroke-width="1.3"/><text x="162" y="105" te'
    'xt-anchor="middle" font-size="14" font-weight="700" fill="#111">B</text><rect x="307" y="123" width="22" height="22" rx="4" fill="#fff" stroke="#222" stroke-width="1.3"/><text x="318" y="139'
    '" text-anchor="middle" font-size="14" font-weight="700" fill="#111">C</text><rect x="195" y="139" width="22" height="22" rx="4" fill="#fff" stroke="#222" stroke-width="1.3"/><text x="206" y='
    '"155" text-anchor="middle" font-size="14" font-weight="700" fill="#111">D</text><rect x="71" y="181" width="22" height="22" rx="4" fill="#fff" stroke="#222" stroke-width="1.3"/><text x="82" '
    'y="197" text-anchor="middle" font-size="14" font-weight="700" fill="#111">E</text><rect x="251" y="179" width="22" height="22" rx="4" fill="#fff" stroke="#222" stroke-width="1.3"/><text x="2'
    '62" y="195" text-anchor="middle" font-size="14" font-weight="700" fill="#111">F</text><rect x="371" y="205" width="22" height="22" rx="4" fill="#fff" stroke="#222" stroke-width="1.3"/><text '
    'x="382" y="221" text-anchor="middle" font-size="14" font-weight="700" fill="#111">G</text><g transform="translate(20,28)"><circle r="11" fill="#fff" stroke="#8f8a80"/><text y="4" text-anchor'
    '="middle" font-size="11" font-weight="700" fill="#222">N</text><path d="M0 -20L4 -12H-4Z" fill="#8f8a80"/></g></svg>')
LIS2 = dict(
    id="lB42", title="A tour of Washington, D.C.", src="../audio/L42_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English Level 2, Lesson 7: Tip Your Tour Guide",
    blocks=[
        dict(type="map", title="The tour of Washington, D.C. (sketch map)", fig=_TOUR, letters="ABCDEFG", items=[
            ("the Lincoln Memorial", "B"), ("the Pentagon", "E"), ("the U.S. Treasury", "G"), ("the U.S. Capitol", "C")]),
        dict(type="mcq", items=[
            ("Why did they build tunnels under the Capitol?", ["to keep secrets", "to stay out of bad weather", "to move money safely"], 1),
            ("What was in Union Station many years ago?", ["a money factory", "a school for guides", "a funeral home"], 2),
            ("What do Anna and Penelope learn about the boy at the end?", ["The captain doesn’t know him.", "He is the captain’s son.", "He works at the station."], 0),
        ]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["the Lincoln Memorial is coming up on your left", "we’re passing by the Pentagon on our right", "After we ride along these railroad tracks", "the U.S. Capitol is coming up",
                                "did not want to walk around outside in bad weather", "there was a funeral home", "I’ve never seen that boy in my life"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "A Museum with Two Lives"
P1 = [
    p1_syllabus(N),
    "To get there, I used the old map. I crossed a wooden bridge where two men were fishing, and I found the garden behind a cinema that closed in 1995. A resident who was watering her tomatoes told me about the cinema, because she sold tickets there for twenty years. Then she gave me a tomato that was bigger than my hand.",
]
_AREA = (  # the writer’s map; {1}–{6} become the question numbers
    '<svg viewBox="0 0 400 330" role="img" aria-label="Map of the area. North of the river: the museum, in the past a (gap 1); on the river, (gap 2) carried goods in the past; next to the river, '
    'the (gap 3), smaller today. A wooden (gap 4) goes over the river. South of the river: an old (gap 5), closed in 1995, and behind it the community (gap 6)." style="width:100%;max-width:640px;'
    'display:block;font-family:var(--sans);background:#f5f1e6;border:1px solid #cfc8b8;border-radius:8px"><path d="M0 142C60 134 110 150 170 144C240 136 320 126 400 134V190C320 182 240 192 170 20'
    '0C110 206 60 190 0 198Z" fill="#bfdcef" stroke="#7fb0d0" stroke-width="1"/><path d="M92 112V128M92 206V236Q92 250 106 252H150" fill="none" stroke="#b3541e" stroke-width="3" stroke-dasharray='
    '"7 5" stroke-linecap="round"/><path d="M196 268Q214 286 236 282" fill="none" stroke="#b3541e" stroke-width="3" stroke-dasharray="7 5" stroke-linecap="round"/><path d="M6.5 0L-4.9 5.2V-5.2Z" '
    'transform="translate(92 222) rotate(90)" fill="#b3541e"/><path d="M6.5 0L-4.9 5.2V-5.2Z" transform="translate(240 281) rotate(-12)" fill="#b3541e"/><path d="M52 62L92 40L132 62Z" fill="#e9df'
    'c8" stroke="#6b6357" stroke-width="1.5"/><rect x="56" y="62" width="72" height="44" fill="#f8f3e6" stroke="#6b6357" stroke-width="1.5"/><path d="M66 66V102M80 66V102M104 66V102M118 66V102" s'
    'troke="#6b6357" stroke-width="4"/><rect x="87" y="84" width="10" height="22" fill="#6b6357"/><path d="M50 108H134" stroke="#6b6357" stroke-width="4"/><text x="92" y="16" text-anchor="middle"'
    ' font-size="14" font-weight="700" fill="#2f2a24">Museum</text><text x="92" y="32" text-anchor="middle" font-size="13.5" font-weight="500" fill="#2f2a24">(in the past: a {1} ______)</text><pa'
    'th d="M262 62H338V72H262Z" fill="#6b6357"/><path d="M256 62L266 44H334L344 62Z" fill="#d9774a"/><path d="M279 44L275 62H291L293 44ZM307 44L309 62H325L321 44Z" fill="#fff" opacity=".85"/><pat'
    'h d="M266 72V108M334 72V108" stroke="#6b6357" stroke-width="3"/><rect x="262" y="88" width="76" height="18" fill="#efe6d2" stroke="#6b6357"/><circle cx="276" cy="86" r="5" fill="#c0392b"/><c'
    'ircle cx="288" cy="86" r="5" fill="#c0392b"/><circle cx="302" cy="86" r="5" fill="#f2a600"/><circle cx="314" cy="86" r="5" fill="#5f9c4f"/><circle cx="325" cy="86" r="5" fill="#5f9c4f"/><tex'
    't x="300" y="16" text-anchor="middle" font-size="14" font-weight="600" fill="#2f2a24">{3} ______</text><text x="300" y="32" text-anchor="middle" font-size="13.5" font-weight="500" fill="#2f2'
    'a24">(smaller today)</text><path d="M126 164H174L166 176H134Z" fill="#8a5a3b"/><path d="M150 164V146L168 160H150Z" fill="#fff" stroke="#6b6357" stroke-width="1"/><rect x="132" y="156" width='
    '"12" height="8" fill="#c9a46a"/><text x="290" y="157" text-anchor="middle" font-size="13" font-weight="600" fill="#2f2a24">In the past, {2} ______</text><text x="290" y="173" text-anchor="mi'
    'ddle" font-size="13" font-weight="500" fill="#2f2a24">carried goods along the river</text><rect x="80" y="130" width="24" height="76" fill="#c49a6c" stroke="#7a5536" stroke-width="1.5"/><pat'
    'h d="M80 142H104M80 154H104M80 166H104M80 178H104M80 190H104" stroke="#7a5536" stroke-width="1.2"/><text x="8" y="224" text-anchor="start" font-size="13.5" font-weight="500" fill="#2f2a24">w'
    'ooden</text><text x="8" y="240" text-anchor="start" font-size="13.5" font-weight="600" fill="#2f2a24">{4} _____</text><rect x="152" y="232" width="44" height="42" fill="#e4dbe8" stroke="#6b6'
    '357" stroke-width="1.5"/><rect x="146" y="224" width="56" height="12" rx="2" fill="#7d4f8a"/><rect x="167" y="254" width="14" height="20" fill="#6b6357"/><circle cx="162" cy="230" r="2" fill'
    '="#ffe08a"/><circle cx="174" cy="230" r="2" fill="#ffe08a"/><circle cx="186" cy="230" r="2" fill="#ffe08a"/><text x="172" y="292" text-anchor="middle" font-size="13.5" font-weight="600" fill'
    '="#2f2a24">old {5} ______</text><text x="172" y="308" text-anchor="middle" font-size="13.5" font-weight="500" fill="#2f2a24">(closed in 1995)</text><rect x="256" y="252" width="132" height="'
    '62" rx="5" fill="#d3e8c8" stroke="#6f9c5f" stroke-width="1.5"/><path d="M272 272V264" stroke="#5f8f57" stroke-width="1.6"/><circle cx="269" cy="265" r="3" fill="#6fae5c"/><circle cx="275" cy'
    '="265" r="3" fill="#6fae5c"/><circle cx="272" cy="268" r="2" fill="#c0392b"/><path d="M290 272V264" stroke="#5f8f57" stroke-width="1.6"/><circle cx="287" cy="265" r="3" fill="#6fae5c"/><circ'
    'le cx="293" cy="265" r="3" fill="#6fae5c"/><circle cx="290" cy="268" r="2" fill="#c0392b"/><path d="M308 272V264" stroke="#5f8f57" stroke-width="1.6"/><circle cx="305" cy="265" r="3" fill="#'
    '6fae5c"/><circle cx="311" cy="265" r="3" fill="#6fae5c"/><circle cx="308" cy="268" r="2" fill="#c0392b"/><path d="M326 272V264" stroke="#5f8f57" stroke-width="1.6"/><circle cx="323" cy="265"'
    ' r="3" fill="#6fae5c"/><circle cx="329" cy="265" r="3" fill="#6fae5c"/><circle cx="326" cy="268" r="2" fill="#c0392b"/><path d="M344 272V264" stroke="#5f8f57" stroke-width="1.6"/><circle cx='
    '"341" cy="265" r="3" fill="#6fae5c"/><circle cx="347" cy="265" r="3" fill="#6fae5c"/><circle cx="344" cy="268" r="2" fill="#c0392b"/><path d="M362 272V264" stroke="#5f8f57" stroke-width="1.6'
    '"/><circle cx="359" cy="265" r="3" fill="#6fae5c"/><circle cx="365" cy="265" r="3" fill="#6fae5c"/><circle cx="362" cy="268" r="2" fill="#c0392b"/><path d="M272 289V281" stroke="#5f8f57" str'
    'oke-width="1.6"/><circle cx="269" cy="282" r="3" fill="#6fae5c"/><circle cx="275" cy="282" r="3" fill="#6fae5c"/><circle cx="272" cy="285" r="2" fill="#c0392b"/><path d="M290 289V281" stroke'
    '="#5f8f57" stroke-width="1.6"/><circle cx="287" cy="282" r="3" fill="#6fae5c"/><circle cx="293" cy="282" r="3" fill="#6fae5c"/><circle cx="290" cy="285" r="2" fill="#c0392b"/><path d="M308 2'
    '89V281" stroke="#5f8f57" stroke-width="1.6"/><circle cx="305" cy="282" r="3" fill="#6fae5c"/><circle cx="311" cy="282" r="3" fill="#6fae5c"/><circle cx="308" cy="285" r="2" fill="#c0392b"/><'
    'path d="M326 289V281" stroke="#5f8f57" stroke-width="1.6"/><circle cx="323" cy="282" r="3" fill="#6fae5c"/><circle cx="329" cy="282" r="3" fill="#6fae5c"/><circle cx="326" cy="285" r="2" fil'
    'l="#c0392b"/><path d="M344 289V281" stroke="#5f8f57" stroke-width="1.6"/><circle cx="341" cy="282" r="3" fill="#6fae5c"/><circle cx="347" cy="282" r="3" fill="#6fae5c"/><circle cx="344" cy="'
    '285" r="2" fill="#c0392b"/><path d="M362 289V281" stroke="#5f8f57" stroke-width="1.6"/><circle cx="359" cy="282" r="3" fill="#6fae5c"/><circle cx="365" cy="282" r="3" fill="#6fae5c"/><circle'
    ' cx="362" cy="285" r="2" fill="#c0392b"/><path d="M272 306V298" stroke="#5f8f57" stroke-width="1.6"/><circle cx="269" cy="299" r="3" fill="#6fae5c"/><circle cx="275" cy="299" r="3" fill="#6f'
    'ae5c"/><circle cx="272" cy="302" r="2" fill="#c0392b"/><path d="M290 306V298" stroke="#5f8f57" stroke-width="1.6"/><circle cx="287" cy="299" r="3" fill="#6fae5c"/><circle cx="293" cy="299" r'
    '="3" fill="#6fae5c"/><circle cx="290" cy="302" r="2" fill="#c0392b"/><path d="M308 306V298" stroke="#5f8f57" stroke-width="1.6"/><circle cx="305" cy="299" r="3" fill="#6fae5c"/><circle cx="3'
    '11" cy="299" r="3" fill="#6fae5c"/><circle cx="308" cy="302" r="2" fill="#c0392b"/><path d="M326 306V298" stroke="#5f8f57" stroke-width="1.6"/><circle cx="323" cy="299" r="3" fill="#6fae5c"/'
    '><circle cx="329" cy="299" r="3" fill="#6fae5c"/><circle cx="326" cy="302" r="2" fill="#c0392b"/><path d="M344 306V298" stroke="#5f8f57" stroke-width="1.6"/><circle cx="341" cy="299" r="3" f'
    'ill="#6fae5c"/><circle cx="347" cy="299" r="3" fill="#6fae5c"/><circle cx="344" cy="302" r="2" fill="#c0392b"/><path d="M362 306V298" stroke="#5f8f57" stroke-width="1.6"/><circle cx="359" cy'
    '="299" r="3" fill="#6fae5c"/><circle cx="365" cy="299" r="3" fill="#6fae5c"/><circle cx="362" cy="302" r="2" fill="#c0392b"/><text x="318" y="226" text-anchor="middle" font-size="13.5" font-'
    'weight="600" fill="#2f2a24">community {6} _____</text><text x="318" y="242" text-anchor="middle" font-size="13.5" font-weight="500" fill="#2f2a24">(vegetables)</text><g transform="translate('
    '384,32)"><circle r="11" fill="#fff" stroke="#8f8a80"/><text y="4" text-anchor="middle" font-size="11" font-weight="700" fill="#222">N</text><path d="M0 -20L4 -12H-4Z" fill="#8f8a80"/></g></s'
    'vg>')
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The guide has lived in the area for a long time.", "TRUE", "The guide … was a retired teacher and a long-term resident of the neighbourhood."),
        ("The writer bought some old photographs in the museum.", "NOT GIVEN", "Bài chỉ nói hướng dẫn viên cho xem ảnh, không nói tác giả mua ảnh."),
        ("Visitors can see clothes that people wore at festivals.", "TRUE", "Another displayed clothes worn during important festivals."),
        ("The old market no longer exists.", "FALSE", "L42-R4 · Today, the market is smaller, but it is still an important landmark."),
        ("The writer thinks that only famous places are interesting.", "FALSE", "… a destination does not need to be famous to be interesting."),
        ("The woman in the garden once worked at the cinema.", "TRUE", "… she sold tickets there for twenty years."),
    ]),
    dict(type="diagram", title="The writer’s map of the area", fig=_AREA, items=[
        ("L42-R2 · The museum: in the past, a ", "", "school"),
        ("In the past, ", " carried goods along the river.", "boats"),
        ("the ", ": smaller today", "market"),
        ("a wooden ", "", "bridge"),
        ("an old ", " (closed in 1995)", "cinema"),
        ("L42-R3 · the community ", "", "garden"),
    ]),
]

P2_TITLE = "The Gate That Was Made of Paper"
P2 = [
    ("A", "My grandparents’ village is a quiet place between two mountains. It has a school, a noodle shop and a lot of rice fields, but for many years it had no museum, no festival and no landmark. The only visitors who stopped there were people who were lost. “A destination?” my grandfather used to say. “We’re not even on the map!”"),
    ("B", "One day, a film director got lost there. He was looking for a village for a film about a soldier who comes home. He loved the place, but he needed one more thing: an old stone gate. There wasn’t one, so his team made a gate in three days. They used wood, paper and grey paint, and it looked five hundred years old."),
    ("C", "The film also needed a lot of faces, so the residents became actors. The woman who sells noodles played the soldier’s mother, and she cried so well that the director cried, too. My grandfather was the man that you see for two seconds behind a buffalo. He still talks about those two seconds."),
    ("D", "The film was a success. Soon, tourists were arriving from all over the country, and they all wanted a photo of the “historic” gate. Nobody told them the truth. Then, one night, it rained heavily. In the morning, the famous gate was a pile of wet paper, and a bus with forty visitors was already on its way."),
    ("E", "The residents were sad, but they didn’t want to preserve a lie. They built a new gate, and this time every family brought stones from the river. The work took a year. Today, the gate is a real landmark, and there is a sign next to it. It says: “This gate is not old, but the people who built it are. Please ask them for a story.”"),
]
R2_BLOCKS = [
    dict(type="headings", headings=["Too many cameras in the village", "The night when everything changed", "Something that the village didn’t have", "A film that nobody liked",
                                    "New roles for ordinary people", "A place that nobody planned to visit", "Why the river is important", "A gate that was built to last"],
         items=[("A", 5), ("B", 2), ("C", 4), ("D", 1), ("E", 7)]),
    dict(type="endings", endings=[("A", "wanted to take a picture of the gate."), ("B", "wrote a book about the village."), ("C", "didn’t know the way."), ("D", "acted the part of a mother."),
                                  ("E", "was made of wood and paper."), ("F", "was sold to a museum."), ("G", "used stones from the river.")],
         items=[("The director came to the village because he", "C"), ("The gate that people saw in the film", "E"), ("The woman who has a noodle shop", "D"),
                ("The tourists who came after the film", "A"), ("The residents who built the second gate", "G")]),
]

# Passage 3: real facts from Wikipedia, "Vietnam Museum of Ethnology", "Rade people", "Dong Son drum", "Water puppetry", "Temple of Literature, Hanoi" (en.wikipedia.org, read 23/12/2026); opinions = the writer's.
P3_TITLE = "Three Places That Tell a Story"
P3_SRC = "Passage 3 · adapted from Wikipedia · Vietnam Museum of Ethnology; Rade people; Water puppetry; Temple of Literature, Hanoi"
P3 = [
    ("A", "Visitors who come to Hanoi usually start with the lakes and the old streets. They are beautiful, but if you want to understand the people who live in this country, I have three more recommendations: a museum, a theatre and a temple. Each of them tells a different story."),
    ("B", "The Vietnam Museum of Ethnology is about eight kilometres from the city centre. It opened in 1997, and it tells the story of the 54 ethnic groups that live in Vietnam. Ha Duc Linh, the architect who designed the main building, belongs to one of them, the Tay. His building has the shape of an ancient bronze drum. Inside, there are more than 15,000 objects and 42,000 photographs. Outside, you can see a house that comes from the Central Highlands. It belongs to the culture of the Ede people. In an Ede family, the women own the property, and the children take their mother’s family name."),
    ("C", "The second story is told in water. Water puppets come from the villages of the Red River Delta. About a thousand years ago, when the rice fields flooded, the villagers stood in the water and used wooden puppets to entertain their neighbours. Today, there is a theatre in Hanoi where the stage is a pool. The people who move the puppets stand behind a screen, so you can’t see them. They hold long rods under the water, and it is hard work, because some of the puppets weigh fifteen kilos. Musicians play drums and flutes, and they sometimes shout to warn a puppet that is in danger. The star of the show is Teu, a smiling boy who makes jokes. His name means “laugh” in ancient Vietnamese."),
    ("D", "The last place is almost a thousand years old. The Temple of Literature was built in 1070. A few years later, it became the home of Vietnam’s first national university, which stayed open for about seven hundred years. In one of its courtyards, there are 82 stone turtles. Each turtle carries a tall stone with the names of people who passed the royal exams. Visitors used to touch the turtles’ heads, but now there is a fence that protects them. Just before Tet, artists sit outside the temple and write good wishes that people can put on their walls. If you can’t travel to Hanoi, look at a 100,000-dong note. The temple is on the back."),
    ("E", "A drum, a boy who laughs and a turtle: which one is my favourite? The turtle. It has carried the same names for hundreds of years, and it has never forgotten one. But don’t listen to me. The best story in a city is always the one that you find yourself."),
]
R3_BLOCKS = [
    dict(type="features", title="List of places", who="place", whos="places", any=True, list=[
        ("A", "the Museum of Ethnology"), ("B", "the water puppet theatre"), ("C", "the Temple of Literature")], items=[
        ("You can see a picture of it on Vietnamese money.", "C"),
        ("Its main building looks like a musical instrument.", "A"),
        ("Its story began in fields that were full of water.", "B"),
        ("Visitors can’t touch the stone animals there any more.", "C"),
        ("Some of the people who work there are hidden.", "B"),
    ]),
    dict(type="two", q="Which TWO things does the writer say about the Museum of Ethnology?", opts=[
        "It is in the old centre of Hanoi.", "It shows a house from another part of the country.", "It only has objects that are made of bronze.",
        "It opened before the year 2000.", "It was designed by students."], ans=(1, 3)),
    dict(type="two", q="Which TWO things does the writer say about the puppet shows?", opts=[
        "The musicians sometimes shout at the puppets.", "All the puppets are small and light.", "The shows are only for children.",
        "The shows take place just before Tet.", "One of the puppets is a funny boy."], ans=(0, 4)),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · A small town, 2005 and today (100–120 words)', h='Task 1 · How has this area changed?',
    task=task_text('The maps below show the area around a school in a small town in 2005 and the same area today.', words="100–120", vn=VN_MAP),
    chart=dict(kind='map', title='The north of a small town', unit='2005 and today', cols=6, rows=5, maps=[
        ('2005', [(1, 1, 2, 2, 'School', 'bld'), (1, 3, 2, 2, 'Trees', 'grn'), (1, 5, 2, 2, 'Houses', 'bld'), (3, 1, 1, 6, 'Main Road', 'road'),
                  (4, 1, 1, 3, 'Rice field', 'grn'), (4, 4, 1, 3, 'Market', 'bld'), (5, 1, 1, 6, 'River', 'wat')]),
        ('Today', [(1, 1, 2, 2, 'Museum', 'bld'), (1, 3, 2, 2, 'Car park', 'car'), (1, 5, 2, 2, 'Houses', 'bld'), (3, 1, 1, 6, 'Main Road', 'road'),
                   (4, 1, 1, 3, 'Community garden', 'grn'), (4, 4, 1, 1, 'Café', 'bld'), (4, 5, 1, 2, 'Market', 'bld'),
                   (5, 1, 1, 2, 'River', 'wat'), (5, 3, 1, 1, 'Bridge', 'road'), (5, 4, 1, 3, 'River', 'wat')]),
    ]),
    outline=[
        ('Introduction', 'One sentence: what do the two maps show?', 'Which place? Which two times?',
         ['The maps show how …', 'the area around a school', 'has changed since 2005']),
        ('Overview', 'Start with <b>Overall, …</b> Say the biggest change. No details here.', 'Who uses the area now? What has disappeared?',
         ['Overall, …', 'a place for visitors', 'the school and … have disappeared']),
        ('Details 1<br>North of the road', 'Go from west to east. Say what was there, and what is there now.', 'What replaced the school? What replaced the trees? What is the same?',
         ['In 2005, there was a … that …', 'was replaced by a museum', 'a car park was built …', 'the houses … are still there']),
        ('Details 2<br>South of the road', 'Describe the garden, the market and the river.', 'Is the market bigger or smaller? How can people cross the river?',
         ['the rice field which was opposite …', 'is now a community garden', 'smaller, because …', 'People who want to cross the river …']),
    ],
    model=[
        'The maps show how the area around a school in a small town has changed since 2005.',
        'Overall, the area is now a place for visitors, and the school and the rice field have disappeared.',
        'In 2005, there was a school in the north-west, with some trees next to it. The school was replaced by a museum, and a car park was built where the trees stood. The houses in the north-east are still there.',
        'The rice field which was opposite the school is now a community garden. The market is still in the south-east, but it is smaller, because there is a café next to it. People who want to cross the river can now use a bridge.',
    ], secs=1200, mn=100, mx=120, extra=[],
)
W2 = dict(
    sub='Task 2 · Tourists in small towns (180–220 words)', h='Task 2 · Tourists in small historic towns',
    task=('More and more tourists are visiting small historic towns and villages.<br>'
          '<b>What are the advantages and disadvantages of this for the people who live there?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Say the topic in your own words. Then say that there are both advantages and disadvantages.', 'Who visits these towns? Who lives there?',
         ['Every year, more tourists …', 'instead of big cities', 'This has both advantages and disadvantages for …']),
        ('Advantages', 'Give two advantages. Add an example of a person who has a better life now.', 'What do visitors pay for? Who gets the money?',
         ['The main advantage is …', 'residents who had no work', 'For example, my aunt …', 'Another advantage is that …', 'a good reason to preserve …']),
        ('Disadvantages', 'Start with <b>However, …</b> Give two problems and explain them.', 'What happens to the streets and the prices?',
         ['However, there are also disadvantages.', 'crowded and noisy', 'prices go up', 'people who can’t pay …', 'In addition, traditions can change …']),
        ('Conclusion', 'Say both sides again in different words. Then say which side is stronger.', 'What can residents do?',
         ['In conclusion, tourism brings …', 'but it can also …', 'I believe that the advantages are stronger if …']),
    ],
    model=[
        'Every year, more tourists choose small historic towns instead of big cities. This has both advantages and disadvantages for the residents.',
        'The main advantage is work. Visitors need rooms, food and guides, so people who had no job can find one near their home. For example, my aunt lives in an old town that is famous for its lanterns. She used to travel two hours to a factory, but now she teaches tourists to make lanterns in her own kitchen. Another advantage is that people look after their heritage. When old houses bring visitors, the town has a good reason to preserve them.',
        'However, there are also disadvantages. Small streets quickly become crowded and noisy, and the prices of houses and food go up. Young families who can’t pay these prices have to leave. In addition, traditions can change if they are only for tourists. A festival which was once a family event can become a show with expensive tickets.',
        'In conclusion, tourism brings jobs and helps towns to look after their old buildings, but it can also make life harder for the people who live there. I believe that the advantages are stronger if the residents can decide how many visitors they want.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other places, not copied from the models)
TH = dict(
    t1_words=[("the area around …", "khu vực quanh …"), ("in the north-west / south-east", "ở phía tây bắc / đông nam"), ("rice field", "ruộng lúa"), ("car park", "bãi đỗ xe"),
              ("community garden", "vườn cộng đồng"), ("bridge", "cây cầu"), ("cross the river", "qua sông"), ("on the land where …", "trên mảnh đất nơi …"), ("disappear", "biến mất"), ("since 2005", "từ năm 2005")],
    t1_gram=[("The … <b>that / which was</b> + vị trí + is now …", "Nơi cũ → nơi mới", "The farm that was next to the station is now a hotel."),
             ("People <b>who want to</b> … can now use …", "Nêu ích lợi của cái mới", "People who want to swim can now use the new pool."),
             ("the … <b>where</b> the … was", "Chỉ rõ vị trí của cái cũ", "A bank was built in the place where the cinema was.")],
    t1_err=("The bank who was here is now a hotel.", "The bank that was here is now a hotel.", "vật, nơi chốn → that / which, không dùng who."),
    t2_words=[("historic town", "thị trấn cổ"), ("tourism", "ngành du lịch"), ("resident", "cư dân"), ("look after the heritage", "gìn giữ di sản"),
              ("preserve old buildings", "bảo tồn nhà cổ"), ("create jobs", "tạo việc làm"), ("crowded and noisy", "đông đúc và ồn ào"), ("prices go up", "giá cả tăng"),
              ("have to leave", "phải rời đi"), ("lose a tradition", "mất một truyền thống")],
    t2_gram=[("N (người) + <b>who</b> + V", "Nói rõ nhóm người nào", "Shopkeepers who speak English sell more."),
             ("N (vật) + <b>that / which</b> + V", "Nói rõ thứ nào", "A road that is closed to cars is safer."),
             ("N + S + V (bỏ <b>that</b>)", "Nhận biết khi đọc bài mẫu", "The money tourists spend stays in the town.")],
    t2_err=("Families which live there have to leave.", "Families who live there have to leave.", "người → who, không dùng which."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Do you enjoy visiting museums?', '· bạn có thích đi bảo tàng không', 'Yes, I do, especially museums that … . Last … , I visited one that …',
     ['Yes, I do,', 'especially museums', 'that let you touch things.', 'Last month, I visited one that had an old bus.'], "Yes, I do, especially museums that let you touch things. Last month, I visited one that had an old bus, and we could sit in the driver’s seat."),
    ('What is the most famous landmark in your town?', '· địa danh nổi tiếng nhất nơi bạn ở', 'It’s probably … , which is … . People who … always …',
     ['It’s probably the old church,', 'which is a hundred years old.', 'People who visit my town', 'always take a photo of it.'], "It’s probably the old church, which is more than a hundred years old. People who visit my town always take a photo of it."),
    ('Which festival do you like best?', '· bạn thích lễ hội nào nhất', 'I love … , because … . The … that … are …',
     ['I love the Mid-Autumn Festival,', 'because my whole street comes outside.', 'The lanterns that the children carry', 'are beautiful.'], "I love the Mid-Autumn Festival, because my whole street comes outside. The lanterns that the children carry are beautiful, and I always eat too many cakes."),
    ('Is there an actor that you like?', '· bạn thích diễn viên nào không', 'Yes, I like actors who can … . My favourite is … that …',
     ['Yes, I like actors', 'who can make me laugh and cry.', 'My favourite is a comedian', 'that my grandfather loved, too.'], "Yes, I like actors who can make me laugh and cry in the same film. My favourite is a comedian that my grandfather loved, too."),
    ('Do you know much about the history of your area?', '· bạn biết nhiều về lịch sử nơi bạn ở không', 'Not enough! I know that … used to … , because … told me.',
     ['Not enough!', 'I know that my street', 'used to be a canal,', 'because a neighbour who is ninety told me.'], "Not enough! I know that my street used to be a canal, because a neighbour who is ninety told me. I’d like to hear more of her stories."),
]
CUE = dict(
    h='Part 2 · Describe a person who knows a lot about your town',
    card='Describe a person who knows a lot about your town.',
    points=['who this person is', 'how you met this person', 'what this person has told you'],
    explain='and explain why you like listening to this person.',
    lines=[
        ('Who this person is', '· người này là ai', 'I’m going to talk about … , who … . He / She is a person who …',
         ['I’m going to talk about Mr Sau,', 'who cuts hair under a big tree.', 'He is seventy-eight,', 'and he knows everybody.'], 'I’m going to talk about Mr Sau, who cuts hair under a big tree near my house.'),
        ('How you met', '· gặp người này thế nào', 'I met him / her when I was … , because …',
         ['I met him', 'when I was six,', 'because my father took me there', 'for my first haircut.'], 'I met him when I was six, because my father took me there for my first haircut.'),
        ('What you have heard', '· người này kể gì', 'He / She told me that … used to be …',
         ['He told me', 'that the bank on the corner', 'used to be a cinema.', 'He also showed me an old photo.'], 'He told me that the bank which stands on the corner used to be a cinema.'),
        ('Why you like it', '· vì sao bạn thích nghe', 'I like listening to him / her, because the … that he / she describes …',
         ['I like listening to him,', 'because the town that he describes', 'isn’t in any book.', 'He remembers every name.'], 'I like listening to him, because the town that he describes isn’t in any book.'),
    ],
    model='I’m going to talk about Mr Sau, who cuts hair under a big tree near my house. He is seventy-eight, and he is a person who knows everybody. I met him when I was six, because my father took me there for my first haircut. I was afraid of the scissors, so Mr Sau told me a story, and I forgot to cry. Since then, he has told me hundreds of stories. For example, the bank which stands on the corner used to be a cinema, and the man who sold the tickets let children in for a mango. Mr Sau also showed me the bridge where my grandparents met. I like listening to him, because the town that he describes isn’t in any book. Now, when I walk down my street, I see two towns: the one that is there today, and the one that lives in his stories.',
)
SP3 = [
    ('Why is it important to preserve old buildings?', '· vì sao cần bảo tồn nhà cổ', 'I think old buildings are … . They show us how … . Of course, … , but …',
     ['I think old buildings', 'are like a book that everybody can read.', 'They show us how people lived.', 'Of course, repairs are expensive.'], "I think old buildings are like a book that everybody can read. They show us how people lived before us. For example, the market in my town has walls that are a hundred years old, and tourists love them. Of course, repairs are expensive, but you can’t build history again."),
    ('How can young people learn about traditions?', '· người trẻ học về truyền thống thế nào', 'The best way is to … . My … joined … . Schools could also …',
     ['The best way is to do something,', 'not just to read about it.', 'My cousin joined a group that makes lanterns.', 'Schools could invite older residents.'], "The best way is to do something, not just to read about it. My cousin joined a group that makes lanterns, and the woman who teaches them is eighty-two. Schools could also invite older residents to tell their stories. I’m sure that many students would enjoy that."),
    ('Should museums be free for everyone?', '· bảo tàng có nên miễn phí cho mọi người', 'In my opinion, … should be free for … , because … . However, …',
     ['In my opinion, museums should be free', 'for people who live in the area.', 'However, museums need money', 'to preserve their collections.'], "In my opinion, museums should be free for people who live in the area, because the things inside are part of their heritage. However, museums also need money to preserve their collections, so visitors who come from far away can pay a little. A free day every month is a good idea, too."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("The <B> who plays the doctor in this film was a real doctor before.", ["actor", "director", "visitor", "resident"]),
    ("The <B> told the actors to stand closer to the camera.", ["director", "visitor", "resident", "audience"]),
    ("Vietnam is a long, narrow <B> next to the sea.", ["country", "museum", "landmark", "festival"]),
    ("Thousands of people come to our town for the music <B> in July. It lasts three days.", ["festival", "museum", "tradition", "country"]),
    ("You can see the king’s bed and his clothes in the <B>. Tickets cost two dollars.", ["museum", "festival", "tradition", "destination"]),
    ("The castle is very popular. More than a thousand <B> buy tickets every day.", ["visitors", "actors", "directors", "museums"], "visitor = khách tham quan (số nhiều: visitors)"),
    ("We eat square rice cakes at Tet every year. It’s an old family <B>.", ["tradition", "landmark", "exhibition", "destination"]),
    ("I went to bed early <B> I was tired.", ["because", "but", "so", "or"]),
    ("Check your answers <B> you give the test to the teacher.", ["before", "after", "but", "so"]),
    ("In the calendar, June comes <B> May.", ["after", "before", "because", "between"]),
    ("This bridge is two hundred years old. It’s part of our town’s <B>.", ["heritage", "recommendation", "exhibition", "destination"], None, "V1"),
    ("There’s an <B> of children’s paintings at the library this month.", ["exhibition", "actor", "audience", "address"], None, "V2"),
    ("The tall white tower is a <B>. You can see it from every part of the city.", ["landmark", "festival", "tradition", "recommendation"], None, "V3"),
    ("Our <B> spoke good English and showed us all the rooms in the palace.", ["guide", "visitor", "actor", "audience"], None, "V4"),
    ("The <B> of this street want slower traffic, because their children play outside.", ["residents", "visitors", "destinations", "traditions"], "resident = cư dân (số nhiều: residents)", "V5"),
    ("She lived in Japan for a year to learn about its language and <B>.", ["culture", "visitor", "resident", "recommendation"]),
    ("Please don’t write on the walls of this <B> building. It’s three hundred years old.", ["historic", "modern", "available", "polite"]),
    ("The town spent a lot of money to <B> the old theatre, so people can still use it today.", ["preserve", "invite", "remind", "close"]),
    ("I didn’t know where to eat, so I asked the receptionist for a <B>.", ["recommendation", "destination", "tradition", "heritage"]),
    ("Da Nang is a popular holiday <B>. Many families go there in summer.", ["destination", "recommendation", "exhibition", "visitor"]),
]
TEST_G = [
    ("The nurse <B> helped my grandfather was very kind.", ["who", "which", "she", "what"], "người → who / that", "G1"),
    ("The hotel <B> we booked has a swimming pool.", ["which", "who", "it", "what"], "vật, nơi chốn → which / that", "G2"),
    ("Are these the photos <B> you took in Sapa?", ["that", "who", "they", "what"], "vật → that / which", "G3"),
    ("The cake we <B> at the party was delicious.", ["ate", "ate it", "eating", "eaten"], "The cake (that) we ate …: quá khứ đơn, không nhắc lại it", "G4"),
    ("My cousin studies in <B>.", ["the USA", "USA", "a USA", "the America"], "tên nước có States → the USA", "G5"),
    ("I need a friend <B> can keep a secret.", ["who", "which", "he", "she"], "người → who / that", "G6"),
    ("The girl <B> is the captain of our team.", ["who scored the goal", "scored the goal", "she scored the goal", "which scored the goal"], "người → who + V"),
    ("I’ve found the keys <B>.", ["you lost", "you lost them", "lost you", "who you lost"], "the keys (that) you lost: không nhắc lại them"),
    ("We crossed <B> by boat.", ["the Red River", "Red River", "a Red River", "Red the River"], "tên sông có the"),
    ("They spent a week in <B>.", ["Thailand", "the Thailand", "a Thailand", "Thailands"], "tên nước thường không có the"),
    ("The dress <B> Mai is wearing is new.", ["that", "who", "it", "she"], "vật → that / which"),
    ("Is there a shop near here <B> phone cards?", ["that sells", "who sells", "it sells", "sells"], "nơi chốn → that / which + V"),
    ("The people <B> in the flat upstairs are from Brazil.", ["who live", "which live", "live", "they live"], "người → who + V"),
    ("The teacher <B> yesterday has a great sense of humour.", ["I met", "I met him", "met I", "which I met"], "the teacher (who) I met: bỏ who được, không nhắc lại him"),
    ("My little brother loves stories <B> have happy endings.", ["which", "who", "they", "what"], "vật → which / that"),
    ("Our hotel in Switzerland was near <B>.", ["Lake Geneva", "the Lake Geneva", "a Lake Geneva", "Lakes Geneva"], "tên hồ không có the"),
    ("The dog <B> ate my sandwich belongs to Mr Hai.", ["that", "it", "he", "what"], "con vật → that / which"),
    ("Have you ever been to <B>?", ["the Philippines", "Philippines", "a Philippines", "the Philippine"], "tên nước số nhiều có the"),
    ("The song <B> at her wedding was beautiful.", ["she sang", "she sang it", "sang she", "who she sang"], "the song (that) she sang: không nhắc lại it"),
    ("Everybody <B> the museum gets a free map.", ["who visits", "which visits", "visits", "they visit"], "người → who + V"),
]
