# -*- coding: utf-8 -*-
"""Lesson 32 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 32.
Listening: VOA "Americans Preparing for Total Eclipse of the Sun" (voa/32_p1.txt, first 245.6 s) and VOA Let's Learn English Level 1
Lesson 34 "What Will I Do?" (voa/32_p2.txt, full episode). Passage 3: Wikipedia, "Robert FitzRoy", "Royal Charter (ship)" and "Shipping
Forecast" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening note completion · multiple choice + choose TWO;
Reading TFNG + table completion · matching headings + summary with a word list · matching features + multiple choice;
Writing Task 1 line graph (a forecast) · Task 2 positive or negative development."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 32
LESSON = dict(
    num="32", file="Lesson32_Will_It_Rain_On_Saturday.html",
    title="Will It Rain on Saturday?", h1="Will it rain on Saturday?", h1sub="It might rain in the morning. Don’t worry, I’ll bring an umbrella.",
    src="Lesson 32 · A1 → A2 · V28, V37 · G28, G29, G30", icons="⛈️🌀🔮🤞⚠️🛟",
    nav_vocab="⛈️", prev="31", vocab_tag="Weather · how sure? · promises · 20 words + extras",
    vocab_title="Predictions and promises · 20 lesson words + extras",
    grammar_tag="will / won’t · might / might not",
    g1_label="will or might?", g1_title="1 · will · might · mức độ chắc chắn",
    sp1_label="Part 1 · weather and promises", sp1_h3="Part 1 · Interview: weather, promises, the future", main="#4a6fa5",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 31 ----------------
WARMUP = [
    ("We are going <B> visit the seaside this weekend.", ["for", "to", "at"], "to", "be going to + V1 (visit)."),
    ("I <B> Lan at the station at six this evening. We agreed yesterday.", ["am meeting", "met", "meeting"], "am meeting", "Lịch hẹn đã chốt → am + V-ing."),
    ("<B> you going to pack tonight?", ["Do", "Have", "Are"], "Are", "Are + S + going to + V1?"),
    ("She isn’t going to <B> a big suitcase.", ["takes", "taking", "take"], "take", "Sau going to dùng V1."),
    ("What <B> this weekend? — I’m visiting my uncle.", ["are you doing", "you are doing", "do you doing"], "are you doing", "What + are + you + V-ing?"),
    ("The hotel has called to <B> our room, so we are sure about it now.", ["cancel", "pack", "confirm"], "confirm", "confirm = xác nhận."),
    ("Are you <B> on Friday? — No, I’m busy.", ["available", "late", "ready"], "available", "available = rảnh."),
    ("We only have a small <B>, so we’re staying in a cheap room.", ["appointment", "budget", "ticket"], "budget", "budget = ngân sách."),
    ("My brother is going to <B> me up from the airport.", ["set", "meet", "pick"], "pick", "pick someone up = đón ai."),
    ("It’s a long journey, so we’re setting <B> at five in the morning.", ["off", "up", "on"], "off", "set off = khởi hành."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Bad weather · thời tiết xấu", [
        ("storm", "/stɔːm/", "cơn bão, giông", "very bad weather with strong wind and rain", "The storm broke two trees in our street.", "⛈️"),
        ("rain", "/reɪn/", "mưa", "water that falls from the clouds", "There was heavy rain all night.", "🌧️"),
        ("wind", "/wɪnd/", "gió", "air that moves quickly outside", "The wind is very strong near the river.", "🌬️"),
        ("flood", "/flʌd/", "lũ lụt", "a lot of water that covers a place that is usually dry", "After the flood, there was water in every house.", "🌊"),
        ("hurricane", "/ˈhʌrɪkən/", "bão lớn, cuồng phong", "a very strong and dangerous storm from the sea", "The hurricane will reach the coast tomorrow.", "🌀"),
        ("drought", "/draʊt/", "hạn hán", "a long time without rain", "The farmers lost their rice because of the drought.", "🏜️"),
    ]),
    ("2 · Other problems · vấn đề khác", [
        ("war", "/wɔː/", "chiến tranh", "fighting between countries or groups of people", "My great-grandfather was a soldier in the war.", "🎖️"),
        ("strike", "/straɪk/", "cuộc đình công", "a time when workers stop work because they want more money or shorter hours", "There are no buses today because of a strike.", "🪧"),
        ("warning", "/ˈwɔːnɪŋ/", "cảnh báo", "words that tell you about a possible danger", "There is a storm warning for the coast tonight.", "⚠️"),
    ]),
    ("3 · How sure? · chắc chắn đến đâu", [
        ("possibility", "/ˌpɒsəˈbɪləti/", "khả năng xảy ra", "something that might happen", "There is a possibility of rain this evening.", "🎲"),
        ("probably", "/ˈprɒbəbli/", "có lẽ (khá chắc)", "you are almost sure (about 80 %)", "It will probably be windy tomorrow.", "👍"),
        ("perhaps", "/pəˈhæps/", "có lẽ (không chắc)", "maybe; you are not sure (about 50 %)", "Perhaps we will go to the museum on Sunday.", "🤔"),
        ("definitely", "/ˈdefɪnətli/", "chắc chắn", "you are 100 % sure", "I will definitely come to your party.", "💯"),
        ("prediction", "/prɪˈdɪkʃn/", "dự đoán", "what you think will happen in the future", "Her prediction about the match was right.", "🔮"),
    ]),
    ("4 · Promises and help · lời hứa và giúp đỡ", [
        ("promise", "/ˈprɒmɪs/", "lời hứa, hứa", "say that you will definitely do something", "I promise that I will call you tonight.", "🤞"),
        ("offer", "/ˈɒfə/", "đề nghị (giúp)", "say that you are happy to do something for someone", "He offered to carry my bags.", "🤲"),
        ("help", "/help/", "giúp đỡ", "do something for someone who needs it", "Can you help me with these boxes?", "🧑‍🤝‍🧑"),
        ("flexible", "/ˈfleksəbl/", "linh hoạt", "ready to change your plans easily", "Be flexible! The weather might change.", "🤸"),
    ]),
    ("5 · Staying safe · giữ an toàn", [
        ("safe", "/seɪf/", "an toàn", "not in danger", "You will be safe inside the school.", "🛟"),
        ("forecast", "/ˈfɔːkɑːst/", "dự báo thời tiết", "information about the weather in the next few days", "I check the forecast every evening.", "📺"),
        ("prepare for", "/prɪˈpeə fɔː/", "chuẩn bị cho", "get ready for something that is going to happen", "We are buying food to prepare for the storm.", "🔦"),
        ("cancel a trip", "/ˌkænsl ə ˈtrɪp/", "hủy chuyến đi", "decide that you will not travel", "We might cancel the trip because of the rain.", "🚫"),
        ("stay indoors", "/ˌsteɪ ˌɪnˈdɔːz/", "ở trong nhà", "not go outside", "It is very cold, so the children will stay indoors.", "🏠"),
    ]),
]

MATCH = {
    "left": ["possibility", "probably", "perhaps", "definitely", "promise", "offer", "prepare for", "warning", "cancel a trip", "stay indoors"],
    "right": [
        ("a", "you are 100 % sure"),
        ("b", "say that you are happy to do something for someone"),
        ("c", "decide that you will not travel"),
        ("d", "you are almost sure (about 80 %)"),
        ("e", "words that tell you about a possible danger"),
        ("f", "something that might happen"),
        ("g", "not go outside"),
        ("h", "say that you will definitely do something"),
        ("i", "maybe; you are not sure (about 50 %)"),
        ("j", "get ready for something that is going to happen"),
    ],
    "key": {"1": "f", "2": "d", "3": "i", "4": "a", "5": "h", "6": "b", "7": "j", "8": "e", "9": "c", "10": "g"},
}

SPELL = [
    ("khả năng xảy ra", "possibility", "L32-V1"), ("có lẽ (khá chắc, khoảng 80 %, đứng sau will)", "probably", "L32-V2"),
    ("có lẽ (không chắc, hay đứng đầu câu)", "perhaps", "L32-V3"), ("chắc chắn", "definitely", "L32-V4"), ("lời hứa", "promise", "L32-V5"),
    ("cảnh báo", "warning", ""), ("dự báo thời tiết", "forecast", ""), ("lũ lụt", "flood", ""), ("hạn hán", "drought", ""), ("chuẩn bị cho", "prepare for", ""),
]

BANK = {
    "words": ["storm", "flood", "hurricane", "drought", "war", "strike", "rain", "wind", "help", "safe"],
    "items": [
        ("There was a big ", " last night, with thunder and lightning.", "storm"),
        ("The river is very high. There was a ", " last week, and water came into the houses.", "flood"),
        ("The ", " from the sea has winds of 200 kilometres an hour.", "hurricane"),
        ("It has not rained for six months, and the fields are dry. It is a terrible ", ".", "drought"),
        ("My grandfather was a soldier in the ", ".", "war"),
        ("There are no trains today because the drivers are on ", ".", "strike"),
        ("Take an umbrella! There will be heavy ", " this afternoon.", "rain"),
        ("The ", " has just blown my hat off.", "wind"),
        ("These boxes are heavy. Can you ", " me, please?", "help"),
        ("Stay inside the building, and you will be ", ".", "safe"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("will / won’t + V1", ["Mẫu", "Nghĩa · trả lời", "Ví dụ"], [
        ["S + <b>will</b> (’ll) + V1", "sẽ … (mọi chủ ngữ đều dùng will)", "She [[will check]] the forecast again on Friday."],
        ["S + <b>will not</b> (won’t) + V1", "sẽ không …", "They [[will not go]] outside. · I [[won’t be]] late."],
        ["<b>Will</b> + S + V1?", "Yes, I will. / No, I won’t.", "[[Will]] you [[help]] us tomorrow? — Yes, I [[will]]."],
    ], "Sau <b>will / won’t</b> luôn dùng V1, không thêm <b>to</b>, không thêm <b>-s</b>: She will <b>go</b>."),
    ("Khi nào dùng will?", ["Dùng để", "Từ hay đi kèm", "Ví dụ"], [
        ["<b>Dự đoán</b> tương lai", "I think …, probably, definitely", "I think it [[will be]] cold in Sa Pa."],
        ["<b>Hứa</b>", "I promise …, don’t worry", "Don’t worry, I [[won’t forget]] your book."],
        ["<b>Đề nghị giúp</b> · quyết định ngay lúc nói", "I’ll …, Shall I …?", "That bag is heavy. I[[’ll carry]] it for you. · [[Shall I]] open the window?"],
    ], "Kế hoạch đã có từ trước → <b>be going to</b> hoặc <b>am / is / are + V-ing</b> (Lesson 31). Quyết định ngay lúc nói → <b>will</b>."),
    ("might · chắc chắn đến đâu?", ["Mức độ", "Cách nói", "Ví dụ"], [
        ["100 %", "S + will <b>definitely</b> + V1 · S + <b>definitely</b> won’t + V1", "It [[will definitely rain]]. Look at the sky!"],
        ["khoảng 80 %", "S + will <b>probably</b> + V1 · S + <b>probably</b> won’t + V1", "The wind [[will probably be]] strong. · We [[probably won’t]] swim."],
        ["khoảng 50 %", "S + <b>might</b> (not) + V1 · <b>Perhaps</b> + S + will + V1", "We [[might cancel]] the trip. · [[Perhaps]] we [[will stay]] at home."],
    ], "<b>might</b> = có thể (không chắc). Sau might dùng V1: It might <b>rain</b>. Phủ định: might <b>not</b> + V1."),
]
ERRORS = [
    ("It will rains tomorrow.", "It will rain tomorrow."),
    ("She might to come later.", "She might come later."),
    ("They don’t will go outside.", "They won’t go outside."),
    ("Do you will help us?", "Will you help us?"),
    ("We won’t probably cancel the trip.", "We probably won’t cancel the trip."),
    ("Your bag is heavy. I carry it for you.", "Your bag is heavy. I’ll carry it for you."),
]

GP1 = [
    ("I think Vietnam <B> the match tonight.", ["will win", "wills win", "will wins"], "will win", "will + V1, không thêm -s."),
    ("We aren’t sure about Saturday. It <B> rain.", ["definitely will", "might", "is"], "might", "Không chắc (aren’t sure) → might."),
    ("<B> you lend me your umbrella this afternoon?", ["Are", "Have", "Will"], "Will", "Câu hỏi nhờ giúp: Will + S + V1?"),
    ("Don’t worry, Mum. I <B> be late.", ["don’t", "won’t", "am not"], "won’t", "Lời hứa: I won’t + V1."),
    ("They will not <B> outside if it is unsafe.", ["go", "to go", "going"], "go", "Sau will not dùng V1 (go)."),
    ("It’s hot in here. <B> I open the window?", ["Do", "Am", "Shall"], "Shall", "Đề nghị giúp: Shall I + V1?"),
    ("The sky is clear, so it <B> rain today.", ["won’t probably", "probably won’t", "probably not will"], "probably won’t", "probably đứng trước won’t."),
    ("She might <B> to the party, but she isn’t sure.", ["come", "to come", "comes"], "come", "might + V1 (come)."),
]

GP1B = [
    ("It ", " rain. We are not sure. (might / must)", "might", "might", "L32-G1"),
    ("I ", " write your ideas down. (will / am)", "will|'ll", "will", "L32-G2"),
    ("We might ", " the trip. (cancel)", "cancel", "cancel", "L32-G3"),
    ("She will ", " the forecast. (check)", "check", "check", "L32-G4"),
    ("They will not ", " outside if it is unsafe. (go)", "go", "go", "L32-G5"),
    ("", " you help us tomorrow? (Will / Are)", "Will", "Will", "L32-G6"),
    ("I promise I ", " forget your birthday. (will not)", "won't|will not", "won’t", ""),
    ("It’s cold. ", " I close the door? (Shall / Do)", "Shall", "Shall", ""),
]

GP2 = [
    ("It / rain / on Saturday → <b>might</b>", "It might rain on Saturday.", "It might rain on Saturday|On Saturday, it might rain"),
    ("I / help / arrange the classroom → <b>will</b>", "I will help arrange the classroom.",
     "I will help arrange the classroom|I'll help arrange the classroom|I will help to arrange the classroom|I'll help to arrange the classroom"),
    ("we / probably / stay indoors → <b>will</b>", "We will probably stay indoors.", "We will probably stay indoors|We'll probably stay indoors"),
    ("you / bring / an umbrella / tomorrow? → <b>will · question</b>", "Will you bring an umbrella tomorrow?", "Will you bring an umbrella tomorrow"),
    ("the bus / not / be / late → <b>will</b>", "The bus will not be late.", "The bus will not be late|The bus won't be late"),
    ("they / not / come / to the party → <b>might</b>", "They might not come to the party.", "They might not come to the party|They mightn't come to the party"),
]

GP3 = [
    ("He will phones you tonight.", "He will phone you tonight.", "He will phone you tonight|He'll phone you tonight", "will + V1 (phone)"),
    ("The storm might to arrive on Friday.", "The storm might arrive on Friday.", "The storm might arrive on Friday", "might + V1, không có to"),
    ("I don’t will forget your book.", "I won’t forget your book.", "I won't forget your book|I will not forget your book", "Phủ định của will là won’t"),
    ("Do you will come with us?", "Will you come with us?", "Will you come with us", "Câu hỏi: đưa Will lên đầu câu"),
    ("It won’t probably be cold.", "It probably won’t be cold.", "It probably won't be cold|It probably will not be cold|It will probably not be cold", "probably đứng trước won’t"),
    ("She might not goes out today.", "She might not go out today.", "She might not go out today|She mightn't go out today", "might not + V1 (go)"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA32", title="Preparing for a total eclipse of the sun", src="../audio/L32_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Americans Preparing for Total Eclipse of the Sun (2017)",
    blocks=[
        dict(type="notes", title="TOTAL ECLIPSE OF THE SUN", example=("Day of the eclipse:", "Monday 21 August"), sections=[
            ("The eclipse", [
                ("It will turn day into ", " for a few minutes.", "night"),
                ("The path will be about ", " kilometres wide.", "110"),
                ("It will reach across ", " states.", "14|fourteen"),
            ]),
            ("Special products", [
                ("A restaurant in Illinois is selling T-shirts, safety ", " and eclipse burgers.", "glasses"),
            ]),
            ("Plans of the scientists", [
                ("Students will launch ", " with cameras into the sky.", "balloons|balloon"),
                ("Telescopes will point at the sun and the moon’s ", ".", "shadow"),
                ("Researchers will watch how animals and ", " react to the darkness.", "plants"),
                ("It will be like nightfall, and the ", " will probably drop.", "temperatures|temperature"),
            ]),
            ("More information", [
                ("NASA will show a special programme on television and the ", ".", "internet"),
                ("The eclipse will last only ", " hours from coast to coast.", "1.5|1,5"),
            ]),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["turn day into night", "about 110 kilometers wide", "across 14 states", "safety glasses", "students will launch balloons",
                                "the moon’s shadow", "how animals and plants react", "temperatures expected to drop", "on television and the internet", "just 1.5 hours"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB32", title="A mind reader at Halloween", src="../audio/L32_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English · Lesson 34: What Will I Do?",
    blocks=[
        dict(type="mcq", items=[
            ("What is Anna’s problem before the party?", ["She does not have a costume.", "She does not like parties.", "She cannot find her friend."], 0),
            ("Why does Genie tell Anna to be careful?", ["The party might be late.", "Something might go wrong.", "People might not know her."], 1),
        ]),
        dict(type="two", q="Which TWO things do we learn about Rebecca?", opts=[
            "She works for a newspaper.", "She is a junior in college.", "She will graduate in two years.", "She is getting married soon.", "She studies journalism."], ans=(1, 4)),
        dict(type="mcq", items=[
            ("What will Kaveh do today?", ["go to a wedding", "buy a costume", "ask his girlfriend to marry him"], 2),
            ("Why is Kaveh worried about Anna’s first answer?", ["She says “might”, not “will”.", "She does not answer his question.", "She laughs at him."], 0),
            ("What will Anna be at the party in the end?", ["a genie", "a rock star", "a mind reader"], 1),
        ]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["I don’t have a costume", "Things might go wrong", "I'm a junior in college", "I study journalism", "I will ask my girlfriend to marry me",
                                "Might? MIGHT?", "I’m a rock star!"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "Two Plans for Saturday"
P1 = [
    p1_syllabus(N),
    "At home, I tell my parents about our two plans. My father looks at the sky and says that it will definitely be sunny. My mother laughs, because his predictions are often wrong! She will put a raincoat and some fruit in my bag, just in case. I am not worried. Perhaps we will walk by the river, or perhaps we will paint indoors.",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The class is certain that the outdoor trip will happen.", "FALSE", "L32-R4 · The weather forecast is uncertain … we might cancel the trip."),
        ("There will probably be a strong wind near the river.", "TRUE", "The wind will probably be strong near the river."),
        ("Some students are sad about the possible change of plan.", "TRUE", "Several students are disappointed."),
        ("A local farmer has agreed to talk to the class online.", "NOT GIVEN", "Đây mới là một ý kiến (we could invite …), bài không nói người nông dân đã đồng ý."),
        ("The teacher thinks that a warning is a good reason to be afraid.", "FALSE", "A warning is useful information, not a reason to panic."),
        ("The writer’s mother wants the school to cancel the trip.", "NOT GIVEN", "Mẹ chỉ chuẩn bị áo mưa và trái cây, bài không nói mẹ muốn hủy."),
    ]),
    dict(type="table", limit="ONE WORD ONLY", title="WHO WILL DO WHAT?", head=["Person", "Plan or promise"], rows=[
        ["The teacher", [("gap", "will check the ", " again", "forecast"), ("gap", "will do this on ", " afternoon", "Friday")]],
        ["The writer", ("gap", "offers to collect everyone’s ", " and write them on the board", "ideas")],
        ["Lan", ("gap", "promises to bring some ", " materials", "art")],
        ["Minh", ("gap", "will help arrange the ", "", "classroom")],
        ["The writer’s mother", ("gap", "will put fruit and a ", " in the writer’s bag", "raincoat")],
    ]),
]

P2_TITLE = "Reading the Sky"
P2 = [
    ("A", "Mr Bay is seventy-four years old, and he was a fisherman for fifty years. He lives in a small village by the sea, and every evening his neighbours come to his house with the same question: “What will the weather be like tomorrow?” Mr Bay never looks at a phone. He walks to the beach, looks at the sky and listens to the wind."),
    ("B", "He learned to do this from his father. “When dragonflies fly low, it will probably rain,” he says. “When ants carry their eggs to a higher place, there might be a flood.” Many people in Vietnam know these old sayings, but Mr Bay has more than thirty of them in a notebook. He also watches the moon and the clouds."),
    ("C", "Mr Bay is not always right. Three years ago, he promised a neighbour that it would be dry for her daughter’s wedding. On the morning of the party, it started to rain, and two hundred guests ate under umbrellas. “Since that day, I have never said ‘definitely’,” he laughs. “I say ‘probably’ or ‘perhaps’.”"),
    ("D", "His granddaughter Thao studies weather science in Hanoi. She thinks that the old signs are useful, but only for the next few hours. They cannot show a hurricane that is still a thousand kilometres away. For that, scientists need satellites and computers. “People need two or three days to prepare for a big storm,” she explains, “so an early warning is very important.”"),
    ("E", "Now the two of them work together. Every evening, Thao sends the official forecast to every family in the village, and her grandfather adds his own prediction in a voice message. Next year, they will put his best sayings in a small book for the village school. “Phones might stop working in a storm,” says Mr Bay, “but children will always have their eyes and ears.”"),
]
R2_BLOCKS = [
    dict(type="headings", headings=["The high price of weather satellites", "A prediction that was wrong", "Signs from nature", "Why fishermen are leaving the village",
                                    "Old and new ways side by side", "What the old signs cannot do", "A question for an old fisherman", "A storm that closed a school"],
         items=[("A", 6), ("B", 2), ("C", 1), ("D", 5), ("E", 4)]),
    dict(type="wordsum", title="Mr Bay and his granddaughter", words=[("A", "book"), ("B", "definitely"), ("C", "low"), ("D", "phones"), ("E", "probably"), ("F", "satellites"),
                                                                    ("G", "ships"), ("H", "wedding")],
         text=("Mr Bay learned to read the sky from his father. For example, he thinks that it will rain when dragonflies fly {1}. Once, he was wrong about the weather "
               "for a {2}, so now he uses words like “perhaps” and “{3}”. His granddaughter says that people need {4} to see storms that are far away. "
               "Next year, the two of them will make a small {5} for children."),
         key=["C", "H", "E", "F", "A"]),
]

# Passage 3: real facts from Wikipedia, "Robert FitzRoy", "Royal Charter (ship)", "Shipping Forecast" (en.wikipedia.org, read 23/12/2026).
P3_TITLE = "The Man Who Gave Us the Forecast"
P3_SRC = "Passage 3 · adapted from Wikipedia · Robert FitzRoy; Royal Charter (ship); Shipping Forecast"
P3 = [
    ("A", "Every day, millions of people look at a weather forecast. Will it rain? Do I need a coat? “Forecast” is a very common word today, but nobody used it for the weather before a British sea captain chose it more than 160 years ago. His name was Robert FitzRoy. People already knew his name, because he was the captain of HMS Beagle, the ship that took the young scientist Charles Darwin around the world."),
    ("B", "In 1854, FitzRoy became the head of a new government department with only three other workers. Its job was to collect information about the weather at sea, and it later grew into the Met Office, the national weather service of the United Kingdom. FitzRoy asked the captains of ships to send him information, and he lent them good instruments. He also wanted to help fishermen, so every port received a barometer, an instrument that shows changes in the weather. Crews could look at it before they went to sea."),
    ("C", "Then, in October 1859, a terrible storm reached the coast of Wales. A ship called the Royal Charter was coming home from Australia, and it was almost at the end of its journey. The wind drove it onto the rocks, and about 450 people died. FitzRoy believed that people could prepare for storms like this one. He used a new invention, the telegraph, to receive weather reports from fifteen stations on land every day. With this information, he made charts and began to predict the weather."),
    ("D", "Soon, large signs in the shape of cones went up at the main ports before strong winds. They told ships to stay where they were. In 1861, the newspaper The Times printed the first daily weather forecasts. Even Queen Victoria was interested. Before a journey by sea to the Isle of Wight, she sent messengers to FitzRoy’s home to ask about the weather. For many fishermen, he was a hero, because his warnings saved lives."),
    ("E", "However, not everyone was happy. The owners of the fishing boats did not like the warnings, because their boats could not leave the port. After FitzRoy’s death in 1865, the warnings stopped for some time, but the fishermen wanted them back, and in 1874 a simple form of the system returned. Today, forecasts use satellites and powerful computers, and they will probably be even better in the future. But the idea has not changed: an early warning can save lives. In 2002, the Met Office gave the name “FitzRoy” to an area of the sea, so British radio listeners still hear his name in the forecast for ships."),
]
R3_BLOCKS = [
    dict(type="features", title="List of people", who="person or group", whos="people", any=False, list=[
        ("A", "Charles Darwin"), ("B", "Queen Victoria"), ("C", "the captain of the Royal Charter"), ("D", "the fishermen"), ("E", "the owners of the fishing boats"), ("F", "Robert FitzRoy")], items=[
        ("chose the word “forecast” for the weather", "F"),
        ("travelled around the world on HMS Beagle as a young scientist", "A"),
        ("wanted to know about the weather before a journey by sea", "B"),
        ("were unhappy because their boats had to stay in port", "E"),
        ("wanted the warnings to come back after 1865", "D"),
    ]),
    dict(type="mcq", items=[
        ("What was the job of FitzRoy’s department in 1854?", ["to build ships for scientists", "to sell instruments to fishermen", "to collect information about the weather at sea"], 2),
        ("What happened to the Royal Charter?", ["It hit rocks near the end of its journey.", "It disappeared near Australia.", "It stayed in port because of a warning."], 0),
        ("How did FitzRoy get weather reports from stations on land?", ["in newspapers", "by telegraph", "from messengers"], 1),
        ("What did the cones at the ports mean?", ["The sea was calm.", "The fishing season was open.", "Strong winds were coming."], 2),
    ]),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · The chance of rain (100–120 words)', h='Task 1 · Will it rain in the two towns next week?',
    task=task_text('The line graph below shows the chance of rain in two towns from Monday to Saturday next week.', words="100–120"),
    chart=dict(kind='line', tense='future', title='The chance of rain next week in a mountain town and a seaside town', unit='Chance of rain (%)', what='percent',
               cats=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
               series=[('Mountain town', [20, 20, 40, 60, 80, 80]), ('Seaside town', [80, 60, 40, 20, 20, 20])], max=100, step=20),
    outline=[
        ('Introduction', 'One sentence: what does the line graph show? Say <b>where</b> and <b>when</b>.', 'What does the graph show? Which two towns? Which days?',
         ['The line graph shows the chance of rain', 'in a mountain town and a seaside town', 'next week']),
        ('Overview', 'Start with <b>Overall, …</b> Use <b>will go up</b> and <b>will go down</b>. No numbers here.', 'Which line goes up? Which line goes down?',
         ['Overall, …', 'the chance of rain will go up in …', 'but it will go down in …']),
        ('Details 1<br>Mountain town', 'Follow the first line from Monday to Saturday. Use <b>will be / will go up to / will stay at</b>.', 'What will the figure be on Monday? On Friday?',
         ['will be only twenty percent on Monday', 'Then it will go up every day', 'reach eighty percent on Friday']),
        ('Details 2<br>Seaside town', 'Start with <b>In contrast, …</b> Say when the two towns will have the same figure.', 'When will the two lines meet?',
         ['In contrast, … will start at eighty percent', 'It will fall to forty percent on Wednesday', 'when both towns will have the same figure']),
    ],
    model=[
        'The line graph shows the chance of rain in a mountain town and a seaside town next week.',
        'Overall, the chance of rain will go up in the mountain town, but it will go down in the seaside town.',
        'In the mountain town, the chance of rain will be only twenty percent on Monday and Tuesday. Then it will go up every day and reach eighty percent on Friday. It will stay at this level on Saturday.',
        'In contrast, the figure for the seaside town will start at eighty percent. It will fall to forty percent on Wednesday, when both towns will have the same chance of rain. Then it will be only twenty percent until Saturday.',
    ], secs=1200, mn=100, mx=120,
)
W2 = dict(
    sub='Task 2 · Robots in daily life (180–220 words)', h='Task 2 · Robots in shops, hotels and homes',
    task=('In the future, robots will do many jobs in shops, hotels and homes.<br>'
          '<b>Is this a positive or negative development?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then say if the change is mostly positive or negative.', 'Is this change good or bad, in my opinion?',
         ['In the future, robots will probably …', 'In my opinion, this is mostly a positive development', 'but it might also bring …']),
        ('Positive side', 'Give two reasons + examples. Use <b>will</b> for predictions.', 'How will robots help people?',
         ['There are two main reasons why …', 'Firstly, robots will do dangerous jobs', 'Secondly, people will have more free time', 'For example, …']),
        ('Negative side', 'Say one problem (<b>Of course, …</b>), then answer it (<b>However, …</b>). Use <b>might</b> when you are not sure.', 'Who might have problems? What can help them?',
         ['Of course, … a negative side', 'might lose their jobs', 'However, new jobs will also appear', 'prepare for this change']),
        ('Conclusion', 'Repeat your opinion in different words. No new ideas.', 'What is my final answer?',
         ['In conclusion, …', 'a positive development', 'will definitely make life …']),
    ],
    model=[
        'In the future, robots will probably do a lot of work in shops, hotels and homes. In my opinion, this is mostly a positive development, but it might also bring some problems.',
        'There are two main reasons why this change will be positive. Firstly, robots will do jobs that are boring or dangerous. For example, a robot can clean the outside windows of a tall hotel, so no worker will get hurt. Secondly, people will have more free time. A robot will wash the floor while the family is cooking together or playing outside. Old people who live alone will also feel safe, because a robot will help them every day.',
        'Of course, this change also has a negative side. Some shop assistants and cleaners might lose their jobs, and it will probably be difficult for them to find new ones. However, new jobs will also appear, because someone will need to design, build and repair the robots. Governments can prepare for this change and offer free training to workers.',
        'In conclusion, I believe that robots in shops, hotels and homes are a positive development. They will definitely make life easy and safe, but it is important to help the people who lose their jobs.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("the chance of rain", "khả năng có mưa"), ("a forecast for next week", "dự báo cho tuần tới"), ("a mountain town", "thị trấn miền núi"), ("a seaside town", "thị trấn ven biển"),
              ("go up every day", "tăng mỗi ngày"), ("reach eighty percent", "đạt 80 %"), ("stay at this level", "giữ ở mức này"), ("start at …", "bắt đầu ở mức …"),
              ("the same figure", "cùng một con số"), ("from Thursday to Saturday", "từ thứ Năm đến thứ Bảy")],
    t1_gram=[("S + <b>will</b> + go up / fall / reach + số", "Mô tả số liệu dự báo", "The price of rice will go up to 25,000 dong in May."),
             ("S + <b>will probably</b> + V1", "Xu hướng khá chắc", "The number of tourists will probably go up in summer."),
             ("S + <b>might</b> + V1", "Điều chưa chắc", "The temperature might fall at the weekend.")],
    t1_err=("The number of visitors will goes up in June.", "The number of visitors will go up in June.", "Sau will dùng V1 (go), không thêm -es."),
    t2_words=[("a positive development", "một sự phát triển tích cực"), ("a negative side", "mặt tiêu cực"), ("do dangerous jobs", "làm việc nguy hiểm"),
              ("have more free time", "có thêm thời gian rảnh"), ("lose their jobs", "mất việc"), ("new jobs will appear", "việc làm mới sẽ xuất hiện"),
              ("design, build and repair", "thiết kế, chế tạo và sửa chữa"), ("offer free training", "đào tạo miễn phí"), ("prepare for a change", "chuẩn bị cho sự thay đổi"), ("get hurt", "bị thương")],
    t2_gram=[("I think / believe (that) + S + <b>will</b> + V1", "Nêu dự đoán của mình", "I think that most students will read books on a screen."),
             ("S + <b>will definitely / probably</b> + V1", "Nói mức độ chắc chắn", "Electric cars will probably be cheap in ten years."),
             ("S + <b>might (not)</b> + V1", "Nói điều có thể xảy ra", "Some small bookshops might close.")],
    t2_err=("Some bookshops might to close.", "Some bookshops might close.", "might + V1, không có to."),
)

# ---------------- speaking ----------------
SP1 = [
    ('What will the weather be like this weekend?', '· cuối tuần này thời tiết sẽ thế nào', 'I think it will … . It might …',
     ['I think', 'it will be sunny', 'on Saturday,', 'but it might rain on Sunday.'], "I think it will be sunny on Saturday, but it might rain on Sunday. That is fine for me, because I will probably play football on Saturday morning."),
    ('Do you often check the weather forecast?', '· bạn có hay xem dự báo thời tiết không', 'Yes, I … , because … . / Not really, because …',
     ['Yes, I check it', 'on my phone', 'every morning', 'before I go to school.'], "Yes, I check it on my phone every morning before I go to school. If there is a possibility of rain, I take my raincoat with me."),
    ('What do you like doing when you stay indoors?', '· bạn thích làm gì khi ở trong nhà', 'When I stay indoors, I like … . For example, …',
     ['When I stay indoors,', 'I like cooking', 'or watching films', 'with my sister.'], "When I stay indoors, I like cooking or watching films with my sister. Last Sunday, there was a storm, so we made pancakes and played cards all afternoon."),
    ('Do you always keep your promises?', '· bạn có luôn giữ lời hứa không', 'I try to … . For example, …',
     ['I try to keep', 'my promises,', 'because my friends', 'trust me.'], "I try to keep my promises, because my friends trust me. For example, I promised to help my cousin with maths, so I call her every Tuesday evening."),
    ('What do you think you will do in five years?', '· bạn nghĩ 5 năm nữa bạn sẽ làm gì', 'In five years, I will probably … . I might also …',
     ['In five years,', 'I will probably work', 'in a hospital.', 'I might also study abroad.'], "In five years, I will probably work in a hospital, because I want to be a nurse. I might also study abroad for one year, but I am not sure yet."),
]
CUE = dict(
    h='Part 2 · Describe a change that will happen in your town',
    card='Describe a change that you think will happen in your town in the future.',
    points=['what will change', 'when and why it will happen', 'who it will help'],
    explain='and explain how you feel about this change.',
    lines=[
        ('What will change', '· điều gì sẽ thay đổi', 'I think that my town will … . At the moment, …',
         ['I think that', 'my town will have', 'a new electric bus line', 'in the future.'], 'I think that my town will have a new electric bus line. At the moment, almost everybody travels by motorbike.'),
        ('When and why', '· khi nào và vì sao', 'It will probably … in about … years, because …',
         ['It will probably open', 'in about five years,', 'because the streets', 'are noisy and dirty.'], 'It will probably open in about five years, because the streets are noisy and the air is dirty.'),
        ('Who it will help', '· sẽ giúp ai', 'It will definitely help … , because …',
         ['It will definitely help', 'students and old people,', 'because tickets', 'will be cheap.'], 'It will definitely help students and old people, because tickets will be cheap.'),
        ('How you feel', '· bạn cảm thấy thế nào', 'I feel … about this change, because … . However, … might …',
         ['I feel excited', 'about this change,', 'because the air', 'will be clean.'], 'I feel excited about this change, because the air will be clean and the streets will be quiet.'),
    ],
    model='I’d like to talk about a change that I think will happen in my town in the next few years. My town is quite small, and at the moment almost everybody travels by motorbike. The streets are noisy, and the air is not very clean. The local government is planning an electric bus line, and I think that it will open in about five years. The buses will run from the market to the hospital and the university. They will definitely help students and old people, because tickets will be cheap and people will not need a motorbike. There might also be new bicycle lanes next to the road. Of course, some shop owners will not be happy during the building work, but it will not last long. I feel very excited about this change, because my town will probably be a quiet and healthy place. When the first bus arrives, I promise that I will leave my motorbike at home!',
)
SP3 = [
    ('How will the weather in your country change in the future?', '· thời tiết ở nước bạn sẽ thay đổi thế nào', 'I think it will probably … . For example, … might …',
     ['I think the summers', 'will probably be hot,', 'and there might be', 'more big storms.'], "I think the summers will probably be very hot, and there might be more big storms and floods. This will be difficult for farmers, because they need the right amount of rain. For example, my uncle lost half of his rice in a drought two years ago, and he is worried about the future."),
    ('Why is it important to keep a promise?', '· vì sao giữ lời hứa là quan trọng', 'It is important because … . When people … , …',
     ['It is important', 'because people', 'will trust you', 'and work with you.'], "It is important because people will trust you when you do what you say. A friend who often breaks promises will probably lose friends. At work, it is the same: customers will go to another shop if the first one does not keep its promises. Of course, everyone makes mistakes sometimes, so a real apology can help."),
    ('Should people cancel their plans because of a bad forecast?', '· có nên hủy kế hoạch vì dự báo xấu không', 'I think it depends on … . If … , … . However, …',
     ['I think it depends', 'on the danger.', 'For a storm warning,', 'it is a good idea.'], "I think it depends on the danger. When there is a storm warning, it is definitely a good idea to cancel a trip and stay in a safe place. However, a little rain is not a big problem. People can take an umbrella or choose another activity, so it is important to be flexible."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("There was a big <B> last night, with thunder and lightning. Three trees fell down in our street.", ["storm", "drought", "strike", "war"]),
    ("After five days of heavy rain, there was a <B>. People used boats in the streets.", ["flood", "drought", "strike", "warning"]),
    ("The <B> is coming from the sea, with winds of 200 kilometres an hour. People on the coast are leaving their homes.", ["hurricane", "drought", "strike", "possibility"]),
    ("There has been no rain for six months. The rivers are dry, and the farmers have lost their rice because of this <B>.", ["drought", "flood", "storm", "hurricane"]),
    ("My great-grandfather was a soldier. He didn’t see his family for three years because of the <B>.", ["war", "strike", "drought", "rain"]),
    ("There are no buses today. The drivers are on <B>, because they want more money.", ["strike", "war", "wind", "warning"]),
    ("Don’t forget your umbrella. There will be heavy <B> this afternoon, and you’ll get wet.", ["rain", "drought", "strike", "possibility"]),
    ("The <B> is very strong today. It has just blown my hat into the river.", ["wind", "rain", "drought", "flood"]),
    ("These boxes are very heavy. Can you <B> me, please? — Of course. I’ll take two.", ["help", "promise", "offer", "prepare"]),
    ("Don’t swim in the river when the water is high. It isn’t <B>.", ["safe", "flexible", "possible", "ready"], "safe = an toàn"),
    ("There’s a <B> of rain this evening, but the forecast isn’t certain.", ["possibility", "strike", "drought", "help"], None, "V1"),
    ("I’m about 80 % sure about this: it will <B> rain this afternoon.", ["probably", "definitely", "never", "possibility"], None, "V2"),
    ("<B> we’ll go to the beach on Sunday, or we’ll go to the cinema. We haven’t decided yet.", ["Perhaps", "Definitely", "Never", "Possibility"], None, "V3"),
    ("I’ve checked three forecasts, and they all say 100 %. It will <B> be sunny tomorrow.", ["definitely", "perhaps", "never", "possibility"], None, "V4"),
    ("Don’t worry, Mum. I’ll be home before ten. That’s a <B>!", ["promise", "strike", "flood", "drought"], None, "V5"),
    ("I was carrying four heavy bags, and a kind man <B> to carry two of them for me.", ["offered", "cancelled", "prepared", "warned"], "offer = đề nghị (giúp)"),
    ("The hurricane will arrive on Friday, so people are buying food and water to <B> it.", ["prepare for", "cancel", "offer", "promise"]),
    ("There’s a flood <B> on the radio: “Please don’t go near the river tonight.”", ["warning", "promise", "strike", "offer"]),
    ("The road to the mountains is closed because of the storm, so we’re going to <B> and stay at home.", ["cancel the trip", "offer the trip", "help the trip", "prepare for the trip"], "cancel a trip = hủy chuyến đi"),
    ("It’s very cold and windy outside, so the children will <B> and watch a film.", ["stay indoors", "go outside", "cancel a film", "prepare for the beach"]),
]
TEST_G = [
    ("Take an umbrella. It <B> rain this afternoon, but we aren’t sure.", ["might", "will definitely", "is", "does"], "không chắc (aren’t sure) → might + V1", "G1"),
    ("Does nobody have a pen? Don’t worry, I <B> write your ideas on the board.", ["will", "am", "do", "have"], "đề nghị giúp / quyết định ngay → will + V1", "G2"),
    ("The forecast is bad, so we might <B> the trip.", ["cancel", "to cancel", "cancels", "cancelled"], "might + V1 (cancel)", "G3"),
    ("She will <B> the forecast again on Friday.", ["check", "checks", "checking", "to check"], "will + V1 (check)", "G4"),
    ("The river is very high, so they will not <B> near it.", ["go", "to go", "going", "goes"], "will not + V1 (go)", "G5"),
    ("<B> you help us tomorrow? — Yes, of course.", ["Will", "Are", "Have", "Did"], "nhờ giúp trong tương lai: Will you + V1?", "G6"),
    ("That bag looks heavy. — It is! — Give it to me. I <B> it for you.", ["’ll carry", "carried", "’m carry", "carry"], "đề nghị giúp ngay lúc nói → I’ll + V1"),
    ("The phone’s ringing! — Don’t get up. I <B> it.", ["’ll answer", "answered", "’m answer", "answers"], "quyết định ngay lúc nói → I’ll + V1"),
    ("I’m sorry, Mr Nam. I promise I <B> late again.", ["won’t be", "don’t be", "am not", "wasn’t"], "lời hứa → won’t + V1 (be)"),
    ("Do you think our team <B> the match tomorrow? — Yes, I do. They’re playing very well.", ["will win", "won", "has won", "winning"], "dự đoán (tomorrow) → will + V1"),
    ("I haven’t decided about Sunday. I <B> at home, or I might go to the cinema.", ["might stay", "might to stay", "stayed", "am stay"], "chưa quyết định → might + V1"),
    ("Lan has a bad cold. She <B> come to the party tonight. We’ll see.", ["might not", "not might", "doesn’t might", "might not to"], "phủ định: might not + V1"),
    ("Will it be cold in Sa Pa? — Yes, it <B>. Take a warm coat.", ["will", "is", "does", "has"], "Will …? → Yes, it will."),
    ("Will your parents be angry? — No, they <B>. They’re always kind.", ["won’t", "don’t", "aren’t", "didn’t"], "Will …? → No, they won’t."),
    ("The sky is clear and blue, so it probably <B> rain today.", ["won’t", "isn’t", "not will", "doesn’t will"], "probably đứng trước won’t"),
    ("What <B> the weather be like tomorrow?", ["will", "is", "does", "has"], "What will … be like? hỏi dự đoán"),
    ("We bought our tickets last week. We <B> to Da Nang at six tomorrow morning.", ["are flying", "might fly", "flew", "flying"], "lịch đã chốt, có vé → am / is / are + V-ing (Lesson 31)"),
    ("It’s very hot in here. <B> I open the window? — Yes, please.", ["Shall", "Am", "Have", "Did"], "đề nghị giúp: Shall I + V1?"),
    ("Take some warm clothes. It <B> cold in the mountains at night, but I’m not certain.", ["might be", "might is", "might to be", "might being"], "might + be"),
    ("I <B> come to your party. I’m 100 % sure! I’ve already bought your present.", ["will definitely", "might", "might not", "definitely won’t"], "100 % chắc → will definitely + V1"),
]
