# -*- coding: utf-8 -*-
"""Lesson 26 content (L14-L17 template). Syllabus: plan/syllabus_42.json lesson 26.
Listening: VOA LLE Lesson 11 + Lesson 13 transcripts (voa/26_p1.txt, 26_p2.txt). Passage 3 kept from the draft (English Heritage, Iron Bridge)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text  # Writing Task 1 prompt (IELTS Academic, basic level)

N = 26
LESSON = dict(
    num="26", file="Lesson26_Then_and_Now.html",
    title="Then and Now", h1="Then and now", h1sub="We used to walk to school through the fields.",
    src="Lesson 26 · A1 → A2 · V30, V33 · G25, G70, G71", icons="🌾🏡🌉⛴️🎆🏙️",
    nav_vocab="🌾", prev="25", vocab_tag="Village life · change · 20 words + extras",
    vocab_title="Then and now · 20 lesson words + extras",
    grammar_tag="used to · Did … use to? · didn’t use to · the / Ø (no article)",
    g1_label="used to · articles", g1_title="1 · used to + V · didn’t use to · Did … use to?",
    sp1_label="Part 1 · then and now", sp1_h3="Part 1 · Interview: your area then and now", main="#447444",
    footnote="Listening audio: VOA Learning English (public domain).",
)

WARMUP = warmup(N, [
    "I → was + V-ing", "were + V-ing", "fall → fell", "the children → were", "hành động xen vào → QK đơn",
    "witness = nhân chứng", "ambulance = xe cứu thương", "slip = trượt chân", "thief = kẻ trộm", "immediately = ngay lập tức"])

VOCAB = [
    ("1 · The countryside · nông thôn", [
        ("village", "/ˈvɪlɪdʒ/", "ngôi làng", "a small group of houses in the countryside", "My uncle used to live in a village.", "🏘️"),
        ("farm", "/fɑːm/", "nông trại", "land and buildings where people grow food or keep animals", "My grandparents used to work on a farm.", "🚜"),
        ("field", "/fiːld/", "cánh đồng", "an area of open land where crops grow or animals eat grass", "We used to walk to school through the fields.", "🌾"),
        ("hill", "/hɪl/", "ngọn đồi", "an area of high land, lower than a mountain", "There was a small temple on the hill.", "⛰️"),
        ("countryside", "/ˈkʌntrisaɪd/", "vùng nông thôn", "land outside towns and cities, with farms and fields", "I love the fresh air in the countryside.", "🌳"),
        ("harvest", "/ˈhɑːvɪst/", "vụ thu hoạch", "the time when farmers collect the crops", "After the harvest, families shared food.", "🧺"),
    ]),
    ("2 · Celebrations · lễ hội", [
        ("festival", "/ˈfestɪvl/", "lễ hội", "a special time when people celebrate with music, food and games", "During the village festival, people played music.", "🎪"),
        ("fireworks", "/ˈfaɪəwɜːks/", "pháo hoa", "things that make bright colours and loud noises in the sky", "We watched the fireworks by the river.", "🎆"),
        ("roast beef", "/ˌrəʊst ˈbiːf/", "thịt bò nướng", "beef cooked in an oven", "In England, many families used to eat roast beef on Sundays.", "🥩"),
        ("Christmas", "/ˈkrɪsməs/", "lễ Giáng sinh", "a holiday on 25 December", "We used to visit our cousins at Christmas.", "🎄"),
        ("custom", "/ˈkʌstəm/", "phong tục", "something people in a place usually do, often for a long time", "Giving lucky money at Tet is an old custom.", "🧧"),
        ("traditional", "/trəˈdɪʃənl/", "truyền thống", "done in the same way for a long time", "People cooked traditional dishes for the festival.", "🏮"),
    ]),
    ("3 · Describing places · miêu tả nơi chốn", [
        ("modern", "/ˈmɒdn/", "hiện đại", "new and using new ideas or designs", "Now he lives in a modern flat in the city.", "🏙️"),
        ("peaceful", "/ˈpiːsfl/", "yên bình", "quiet and calm", "The village used to be very peaceful.", "🕊️"),
        ("crowded", "/ˈkraʊdɪd/", "đông đúc", "full of people", "The streets in the city are crowded.", "👥"),
        ("square", "/skweə/", "quảng trường", "an open area in the middle of a town or village", "People played music in the square.", "⛲"),
    ]),
    ("4 · People and change · con người và thay đổi", [
        ("neighbour", "/ˈneɪbə/", "hàng xóm", "a person who lives near you", "He used to walk to school with his neighbours.", "🏠"),
        ("village life", "/ˌvɪlɪdʒ ˈlaɪf/", "cuộc sống làng quê", "the way people live in a village", "He still misses village life.", "🐓"),
        ("move house", "/ˌmuːv ˈhaʊs/", "chuyển nhà", "leave your home and go to live in a different one", "We moved house when I was ten.", "📦"),
        ("keep in touch", "/ˌkiːp ɪn ˈtʌtʃ/", "giữ liên lạc", "continue to talk or write to someone", "He keeps in touch with his old friends.", "📱"),
    ]),
    ("5 · Crossing the river · qua sông", [
        ("river", "/ˈrɪvə/", "con sông", "a long line of water that flows to the sea", "My grandmother lived across the river from her school.", "🏞️"),
        ("ferry", "/ˈferi/", "phà, đò", "a boat that carries people across a river or the sea", "A small ferry carried people to the other side.", "⛴️"),
        ("bridge", "/brɪdʒ/", "cây cầu", "a structure that goes over a river or a road", "A bridge opened ten years ago.", "🌉"),
    ]),
]

MATCH = {
    "left": ["traditional", "modern", "peaceful", "crowded", "neighbour", "custom", "harvest", "village life", "move house", "keep in touch"],
    "right": [
        ("a", "the time when farmers collect the crops"),
        ("b", "full of people"),
        ("c", "continue to talk or write to someone"),
        ("d", "done in the same way for a long time"),
        ("e", "something people in a place usually do, often for a long time"),
        ("f", "quiet and calm"),
        ("g", "leave your home and go to live in a different one"),
        ("h", "new and using new ideas or designs"),
        ("i", "the way people live in a village"),
        ("j", "a person who lives near you"),
    ],
    "key": {"1": "d", "2": "h", "3": "f", "4": "b", "5": "j", "6": "e", "7": "a", "8": "i", "9": "g", "10": "c"},
}

SPELL = [
    ("truyền thống", "traditional", "L26-V1"), ("hiện đại", "modern", "L26-V2"), ("yên bình", "peaceful", "L26-V3"),
    ("đông đúc", "crowded", "L26-V4"), ("hàng xóm", "neighbour", "L26-V5"),
    ("cánh đồng", "field", ""), ("lễ hội", "festival", ""), ("pháo hoa", "fireworks", ""), ("chuyển nhà", "move house", ""), ("cây cầu", "bridge", ""),
]

BANK = {
    "words": ["village", "farm", "field", "river", "hill", "countryside", "festival", "fireworks", "roast beef", "Christmas"],
    "items": [
        ("There were only about fifty houses in my grandfather's ", ".", "village"),
        ("They keep cows and chickens on their ", ".", "farm"),
        ("The rice in the ", " behind our house is green now.", "field"),
        ("We used to swim in the ", " in summer.", "river"),
        ("We climbed the ", " to see the whole village.", "hill"),
        ("Many city people spend their weekends in the ", ".", "countryside"),
        ("Every autumn, the village has a ", " with music and games.", "festival"),
        ("At midnight on New Year's Eve, we watched the ", " in the sky.", "fireworks"),
        ("My English friend's family eats ", " with potatoes on Sundays.", "roast beef"),
        ("On 25 December, many people celebrate ", ".", "Christmas"),
    ],
}

GRAMMAR = [
    ("used to: thói quen / trạng thái trong quá khứ", ["Dạng", "Cấu trúc", "Ví dụ"], [
        ["Khẳng định", "S + <b>used to</b> + V nguyên mẫu", "He [[used to live]] in a village. · We [[used to walk]] to school."],
        ["Phủ định", "S + <b>didn’t use to</b> + V nguyên mẫu", "She [[didn’t use to]] drive. · There [[didn’t use to]] be a bridge."],
        ["Câu hỏi", "<b>Did</b> + S + <b>use to</b> + V?", "[[Did]] you [[use to]] walk to school? — Yes, I [[did]]."],
    ], "<b>used to</b> = ngày xưa thường / từng (bây giờ không còn nữa). Khi đã có <b>did / didn’t</b> → viết <b>use to</b> (không có -d)."),
    ("used to · quá khứ đơn · hiện tại đơn", ["Thì", "Dùng khi", "Ví dụ"], [
        ["used to", "thói quen lặp lại, kéo dài trong quá khứ", "My uncle [[used to help]] at the festival every year."],
        ["Quá khứ đơn", "việc xảy ra một lần, có thời gian cụ thể", "A bridge [[opened]] ten years ago."],
        ["Hiện tại đơn", "thói quen bây giờ", "Now he [[goes]] to work by bus."],
    ], "Một lần, có mốc thời gian → không dùng used to: <i>We moved house in 2019</i> (không <i>used to move</i>)."),
    ("Mạo từ: the hay Ø (không mạo từ)", ["Trường hợp", "Quy tắc", "Ví dụ"], [
        ["Nói chung", "danh từ số nhiều / không đếm được → <b>Ø</b>", "He likes [[music]]. · [[Farms]] need water."],
        ["Cụm cố định", "go to <b>work / school / bed</b> · go <b>home</b> · by <b>bus / train</b>", "Now he goes to [[work]] by [[bus]]. · He goes [[home]] at six."],
        ["Cụ thể", "người nghe biết đang nói về cái nào → <b>the</b>", "[[The]] fields behind our house are green. · We live in [[the]] countryside."],
    ], "Không nói <i>go to home</i>, <i>go to the work</i>, <i>by the bus</i>."),
]
ERRORS = [
    ("We used to lived on a farm.", "We used to live on a farm."),
    ("Did you used to walk to school?", "Did you use to walk to school?"),
    ("She didn’t used to drive.", "She didn’t use to drive."),
    ("My grandparents use to live here, but they moved away.", "My grandparents used to live here, but they moved away."),
    ("He goes to home by the bus.", "He goes home by bus."),
    ("I like the music. (nói chung)", "I like music."),
]

GP1 = gp1(N, ["khẳng định → used to", "Did … use to (không -d)", "didn’t use to", "used to + V nguyên mẫu",
              "nói chung, số nhiều → Ø", "cụ thể → the", "nói chung, không đếm được → Ø", "used to + be"])

GP1B = [
    ("He used ", " live in a village.", "to", "to", "L26-G1"),
    ("He used to ", " to school. (walk)", "walk", "walk", "L26-G2"),
    ("Now he goes ", " every morning. (to work / to the work)", "to work", "to work", "L26-G3"),
    ("He goes ", " by bus. (home / to home)", "home", "home", "L26-G4"),
    ("He likes ", ". (music / the music — nói chung)", "music", "music", "L26-G5"),
    ("Did he ", " to help at festivals? (use / used)", "use", "use", "L26-G6"),
    ("We ", " to have a car, but now we have one. (not / use)", "didn't use|did not use", "didn't use", ""),
    ("Now my uncle goes to work by ", ". (bus / the bus)", "bus", "bus", ""),
]

GP2 = [
    ("my uncle / used to / live / in a village", "My uncle used to live in a village.", "My uncle used to live in a village"),
    ("now / he / go / to work / by bus", "Now he goes to work by bus.", "Now he goes to work by bus"),
    ("you / use to / walk / to school? → <b>(?)</b>", "Did you use to walk to school?", "Did you use to walk to school"),
    ("there / not / use to / be / a bridge → <b>(−)</b>", "There didn't use to be a bridge.", "There didn't use to be a bridge|There did not use to be a bridge"),
    ("we / used to / swim / in the river / every summer", "We used to swim in the river every summer.", "We used to swim in the river every summer"),
    ("she / like / music (nói chung)", "She likes music.", "She likes music"),
]

GP3 = [
    ("We used to lived on a farm.", "We used to live on a farm.", "We used to live on a farm", "used to + V nguyên mẫu"),
    ("Did you used to walk to school?", "Did you use to walk to school?", "Did you use to walk to school", "Did … use to"),
    ("She didn’t used to drive.", "She didn’t use to drive.", "She didn't use to drive|She did not use to drive", "didn’t use to"),
    ("My grandparents use to live here, but they moved away.", "My grandparents used to live here, but they moved away.", "My grandparents used to live here, but they moved away", "khẳng định → used to"),
    ("He goes to home by the bus.", "He goes home by bus.", "He goes home by bus", "go home · by bus (không to, không the)"),
    ("I like the music. (nói chung)", "I like music.", "I like music", "nói chung → Ø"),
]

# ---------------- listening ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA26", title="This is my neighborhood", src="../audio/L26_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English, Lesson 11: This Is My Neighborhood",
    form_title="ANNA’S ERRANDS IN HER NEW NEIGHBOURHOOD", example=("Anna says Washington, D.C. is a city for:", "walking"),
    sections=[
        ("The library", [
            ("Anna needs to return ", " books.", "three|3"),
            ("The library is on this street on the ", ".", "corner"),
        ]),
        ("The letters", [
            ("The letters are for Anna’s family and ", " back home.", "friends"),
            ("Anna has ", " letters.", "four|4"),
            ("The post office is ", " from here.", "far"),
            ("There is a mailbox across from the ", ".", "store"),
        ]),
        ("Money and stamps", [
            ("Anna needs to buy ", ".", "stamps"),
            ("There is a ", " behind Anna, so she can get cash.", "bank"),
            ("Anna says Marsha knows their ", " so well.", "neighborhood|neighbourhood"),
            ("At the end, they both want ", ".", "ice cream|ice-cream"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["three books", "on the corner", "family and friends", "four letters", "far from here", "across from the store",
                                "buy stamps", "a bank behind you", "our neighborhood so well", "Ice cream!!"], drop=("*salon",))

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB26", title="Happy birthday, William Shakespeare!", src="../audio/L26_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English, Lesson 13: Happy Birthday, William Shakespeare!",
    qs=[
        ("When does the story happen?", ["on a Friday evening", "on a Sunday afternoon", "on a Saturday morning"], 1),
        ("How does Anna feel at the beginning?", ["angry", "worried", "bored"], 2),
        ("What makes Anna go and look?", ["She hears music.", "She gets a phone call.", "She sees fireworks."], 0),
        ("Whose birthday is it?", ["a teacher’s", "a writer’s", "a neighbour’s"], 1),
        ("What kind of band does Anna listen to?", ["a drum band", "a rock band", "a jazz band"], 0),
        ("What does Anna say she never watches?", ["cooking shows", "fashion shows", "puppet shows"], 2),
        ("How does Anna feel at the end?", ["She is not bored any more.", "She wants to go home.", "She is still looking for something to do."], 0),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["Sunday afternoon", "I feel bored", "I hear music", "the writer William Shakespeare", "drum band",
                                "I never watch puppet shows", "I am not bored"])

# ---------------- reading ----------------
P1_TITLE = "The village my uncle remembers"
P1 = [
    p1_syllabus(N),
    "Last summer, I went back to the village with him. We walked along the old path to his school, but the fields were smaller and there were new houses beside the road. An old neighbour invited us in for tea. She and my uncle laughed about the festivals they used to enjoy. Before we left, she gave him a bag of rice from her harvest.",
]
P1_TFNG = [
    ("When he was young, the uncle used to walk to school.", "TRUE"),
    ("There used to be many large shops in the village.", "FALSE"),
    ("The village has not changed at all.", "FALSE", "L26-R4 · There is a new road and a larger school."),
    ("The uncle’s flat in the city is very expensive.", "NOT GIVEN"),
    ("The uncle knows every neighbour in the city.", "FALSE"),
    ("The old neighbour still works on a farm.", "NOT GIVEN"),
]
P1_SC = [
    ("As a child, the uncle walked to school with his ", ".", "neighbours|neighbors", "neighbours", "L26-R2"),
    ("After the harvest, families exchanged ", ".", "food", "food"),
    ("During the festival, the uncle used to help prepare the ", ".", "tables", "tables"),
    ("Now he goes to work by ", ".", "bus", "bus"),
    ("He still misses the quiet ", " beside the fields.", "evenings", "evenings", "L26-R3"),
    ("Before they left, the old neighbour gave the uncle a bag of ", ".", "rice", "rice"),
]

P2_TITLE = "The ferry bell"
P2 = [
    ("A", "My grandmother used to live across the river from her school. There was no bridge then, so a small ferry carried people to the other side. When the boat arrived, the driver rang a bell. On clear mornings, Grandma could hear it from her kitchen. She picked up her school bag and ran down the path to the river with her neighbours."),
    ("B", "The ferry was also a place to exchange news. Farmers talked about the weather and the harvest. On Fridays, one passenger used to bring a basket of flowers to the market, and she often gave Grandma a flower for her teacher. In the rainy season, the crossing sometimes took longer. Grandma remembers waiting under a big tree with other pupils until the driver called them."),
    ("C", "A bridge opened ten years ago. Today I cycle across it to the same school, and the trip takes six minutes. I can leave home at almost the same time every day, even when it rains. I don't hear a bell in the morning. My alarm clock wakes me up, and I usually eat breakfast at home before I leave."),
    ("D", "The little ferry doesn't run any more, but the village didn't forget it. The old driver gave his bell to the village, and now it hangs outside the village hall. Children ring it when they walk past, and visitors often take photos of it."),
    ("E", "Last month the school invited Grandma to speak at our festival. She brought a recording of the bell. Some people in the audience laughed when they heard it. They remembered running down the same path, often with breakfast still in their hands. After her talk, three old classmates came and asked for her phone number."),
]
P2_MATCH = [
    ("a sound that made people laugh", "E"),
    ("how long the journey to school takes now", "C"),
    ("what happens to the bell today", "D"),
    ("a gift for a teacher", "B"),
    ("how Grandma knew it was time to go", "A"),
]
P2_WORDS = [("A", "bridge"), ("B", "tree"), ("C", "bell"), ("D", "flowers"), ("E", "kitchen"), ("F", "harvest"), ("G", "bus"), ("H", "hall")]
P2_SUMMARY_TITLE = "From ferry to bridge"
P2_SUMMARY = ("Grandma used to hear the ferry {18} from her {19}. On Fridays, a woman used to bring {20} to the market. "
              "Now there is a {21}, and the trip takes six minutes. The old bell hangs outside the village {22}.")
P2_SUMMARY_KEY = {18: "C", 19: "E", 20: "D", 21: "A", 22: "H"}

P3_TITLE, P3_SRC, P3 = p3(N)
P3_ENDINGS = [
    ("A", "the year the builders completed the bridge."),
    ("B", "made the iron parts and built the bridge."),
    ("C", "the day the bridge officially opened to traffic."),
    ("D", "painted the valley or described it in writing."),
    ("E", "the bridge closed to vehicles."),
    ("F", "the bridge fell into the River Severn."),
    ("G", "designed the first stone bridge in England."),
]
P3_STEMS = [
    ("1779 was", "A"),
    ("Abraham Darby III", "B"),
    ("1 January 1781 was", "C"),
    ("Some of the first visitors", "D"),
    ("In 1934,", "E"),
]
P3_MCQ = [
    ("Why are the two pupils confused at the beginning?", ["They have two different bridges.", "Both dates appear in the same history.", "Their teacher gave them the wrong date.", "The bridge has no name."], 1),
    ("What was special about the bridge when it was built?", ["It was the longest bridge in the world.", "Using iron was a new way to cross a river.", "It was free for everyone.", "It was built in one week."], 1),
    ("What can an old painting help us understand?", ["how much the bridge cost", "how the valley used to look", "who drove across the bridge", "why the bridge closed"], 1),
    ("What is the main idea of the passage?", [
        "The Iron Bridge was very expensive.",
        "Different dates can tell different parts of a story, such as when a bridge was finished and when people started using it.",
        "Artists are more important than builders.",
        "Old bridges should all close to traffic."], 1),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Travelling to school: then and now (80–100 words)', h='Task 1 · How did grandparents use to travel?',
    task=task_text('The bar chart below shows how 30 students’ grandparents used to travel to school, and how the 30 students travel to school today.'),
    chart=dict(kind='bar', title='How 30 grandparents used to travel to school, and how their grandchildren travel today', unit='Number of people',
               what='people', cat_head='Transport', cats=['On foot', 'By bike', 'By bus', 'By motorbike'],
               series=[('Grandparents (in the past)', [17, 11, 2, 0]), ('Students (today)', [4, 9, 5, 12])], max=18, step=3),
    outline=[
        ('Introduction', 'One sentence: what does the chart compare? Use <b>used to</b> for the past.', 'What does the chart compare? Which two groups?',
         ['The bar chart compares how … used to travel to school', 'with how their grandchildren travel today']),
        ('Overview', 'Start with <b>Overall, …</b> Say the main way of travelling then and now. No numbers here.', 'What is the main change?',
         ['Overall, most grandparents used to walk or cycle', 'but today the motorbike is the most common way']),
        ('Details 1<br>In the past', 'Give the numbers for the grandparents. Use <b>used to</b>.', 'How did they use to travel?',
         ['In the past, seventeen grandparents used to walk to school', 'eleven used to cycle', 'none of them used to go by motorbike']),
        ('Details 2<br>Today', 'Give the numbers for the students today. Use the present simple.', 'How do students travel now?',
         ['Today, twelve students go to school by motorbike', 'nine students cycle', 'Only four students walk']),
    ],
    model=[
        'The bar chart compares how 30 grandparents used to travel to school with how their grandchildren travel to school today.',
        'Overall, most grandparents used to walk or cycle, but today the motorbike is the most common way for students.',
        'In the past, seventeen grandparents used to walk to school, and eleven used to cycle. Only two used to take the bus, and none of them used to go by motorbike.',
        'Today, twelve students go to school by motorbike, and nine students cycle. Only four students walk, and five students take the bus.',
    ], secs=900, mn=80, mx=100,
)
W2 = dict(
    sub='Task 2 · Keep old buildings and traditions? (150–180 words)', h='Task 2 · Old and new in a changing town',
    task='Some people think that when a town changes, it should keep some old buildings and traditions.<br><b>Do you agree or disagree?</b><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 150–180 words.</i>',
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then give your opinion clearly (agree / disagree / partly agree).', 'Do I agree or disagree?',
         ['Some people think that …', 'I agree, because …', 'modern homes and the past']),
        ('Body 1', 'Reason 1 + an example (<b>used to</b>).', 'What can an old building teach young people?',
         ['Firstly, …', 'understand their town’s history', 'My grandmother used to …', 'When we visit it, …']),
        ('Body 2', 'Reason 2 + an example.', 'How do traditions help a community?',
         ['Secondly, …', 'bring a community together', 'For example, at the … Festival, …']),
        ('Other view', 'Accept one point from the other side. Then explain why your opinion is still stronger.', 'Why do towns need new buildings?',
         ['Of course, …', 'need new buildings', 'However, …', 'a new job for an old building']),
        ('Conclusion', 'Repeat your opinion in different words and give a final recommendation.', 'What should towns do?',
         ['In conclusion, …', 'grow, but also keep …', 'matter most to local people']),
    ],
    model=[
        'Some people think that when a town changes, it should keep some old buildings and traditions. I agree, because people need both modern homes and a way to remember the past.',
        'Firstly, old buildings help young people understand their town’s history. My grandmother used to sell fruit near the village hall. When we visit it, she shows me where the market stood and tells me stories about the people who worked there.',
        'Secondly, traditions bring a community together. For example, at the Mid-Autumn Festival, children in my area still carry lanterns along the old streets, and older people teach them traditional songs.',
        'Of course, towns also need new buildings. Our old school was too small, so the town built a new one with a library. However, the old school is now used for music lessons, so it still has a job.',
        'In conclusion, I believe towns should grow, but they should also keep the places and customs that matter most to local people.',
    ], secs=1500, mn=150, mx=180,
)

# ---------------- speaking ----------------
SP1 = [
    ('What was your street like five years ago?', '· con phố của bạn 5 năm trước thế nào', 'Five years ago, my street used to be …',
     ['Five years ago,', 'my street used to be', 'quiet and peaceful.', "Now it's crowded."], "Five years ago, my street used to be quiet and peaceful. Now it's crowded, and there are many shops, cafés and a big supermarket."),
    ('Did you use to walk to school?', '· bạn từng đi bộ đến trường không', 'Yes, I did. / No, I didn’t. I used to …',
     ["No, I didn't.", 'My father used to', 'take me to school', 'on his motorbike.'], "No, I didn't. My father used to take me to school on his motorbike. Now I go by bus with my friends, and it's more fun."),
    ('Where did children use to play?', '· trẻ con ngày xưa thường chơi ở đâu', 'Children used to play in … . Now they …',
     ['Children used to play', 'in the field', 'near my house.', 'Now they play'], 'Children used to play in the field near my house. Now they play in the park or at home, because there is a new building on the field.'),
    ('What is different about transport now?', '· giao thông bây giờ khác gì', 'People used to … , but now they …',
     ['People used to', 'ride bicycles,', 'but now most people', 'go by motorbike.'], 'People used to ride bicycles, but now most people go by motorbike, and there is a new bus line. The roads are much busier than before.'),
    ('Which local custom do you like?', '· bạn thích phong tục địa phương nào', 'I like … . We usually …',
     ['I like', 'the Mid-Autumn Festival.', 'Children carry lanterns', 'in the street.'], 'I like the Mid-Autumn Festival. Children carry lanterns in the street and eat mooncakes with their families. My grandmother always makes the mooncakes herself.'),
]
CUE = dict(
    h='Part 2 · Describe a place that has changed',
    card='Describe a place you know that has changed a lot.',
    points=['where the place is and what it used to be like', 'what people used to do there', 'what has changed'],
    explain='and explain which change you like and what you miss.',
    lines=[
        ('Then', '· ngày xưa trông thế nào', 'I’d like to talk about … . It used to …',
         ["I'd like to talk about", "my grandparents' village.", 'It used to be', 'very quiet.'], "I'd like to talk about my grandparents' village. It used to be very quiet, with fields all around it."),
        ('People then', '· ngày xưa mọi người làm gì', 'People used to … . Children used to …',
         ['People used to', 'work on farms,', 'and children used to', 'swim in the river.'], 'People used to work on farms, and children used to swim in the river after school.'),
        ('Changes', '· điều gì đã thay đổi', 'Now there is / are … . People …',
         ['Now there is', 'a new road', 'and a bigger school.', 'Many young people'], 'Now there is a new road and a bigger school. Many young people work in the city.'),
        ('Welcome / miss', '· thích gì, nhớ gì', 'I welcome … because … . But I miss …',
         ['I welcome the new road', 'because the trip is shorter.', 'But I miss', 'the quiet evenings.'], 'I welcome the new road because the trip is shorter. But I miss the quiet evenings by the river.'),
    ],
    model='I’d like to talk about my grandparents’ village in Nam Dinh. When I was small, it used to be very quiet and peaceful, with green rice fields all around it. There used to be only one small shop, and the roads were narrow. Most people used to work on farms, and after the harvest neighbours used to share food. In summer, my cousins and I used to swim in the river and fly kites in the fields. Now the village is quite different. There is a new road, a bigger school and a modern health centre. Many young people work in factories or in the city, and some families have moved house. I welcome the new road because the journey from Hanoi is much shorter now, and my grandparents can see a doctor easily. However, I really miss the quiet evenings by the river, when everybody knew everybody. I still keep in touch with my old friends there, and we always meet at the village festival.',
)
SP3 = [
    ('Why do people move from villages to cities?', '· vì sao người ta chuyển từ làng lên thành phố', 'I think people move because … . For example, …',
     ['I think people move', 'because there are', 'more jobs', 'in the city.'], 'I think people move because there are more jobs and better schools in the city. For example, my cousin moved to Hanoi to study. However, life in the city is expensive and noisy, so some people go back to their village later.'),
    ('How can a community keep a tradition alive?', '· cộng đồng giữ gìn truyền thống thế nào', 'A community can … . For example, …',
     ['A community can', 'teach children', 'traditional songs', 'at the festival.'], "A community can teach children traditional songs and games at the festival, so the young people learn them too. For example, in my grandparents' village, older people teach children how to make lanterns every year. Schools can also help by celebrating local festivals."),
    ('What could a town do with an old building that nobody uses now?', '· thị trấn làm gì với tòa nhà cũ không ai dùng', 'The town could … . Then …',
     ['The town could', 'turn it into', 'a library', 'or a museum.'], 'The town could turn it into a library or a small museum. Then people can still enjoy the building and learn about the past. For example, in my city, an old post office is now a café and a bookshop, and it is very popular with young people.'),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("My grandparents live in a small <B> with only fifty houses and one shop.", ["village", "festival", "field", "ferry"]),
    ("My uncle has a <B> with ten cows and a lot of chickens.", ["farm", "hill", "festival", "square"]),
    ("In summer, the rice <B> are green, and in autumn they are yellow.", ["fields", "hills", "festivals", "squares"], "field = cánh đồng (fields)"),
    ("We used to swim in the <B> near our village. The water was cool and clean.", ["river", "hill", "field", "farm"]),
    ("We walked up the <B> behind the village and looked down at the houses.", ["hill", "river", "field", "square"]),
    ("I love the <B>: the air is fresh, and there are fields and trees everywhere.", ["countryside", "festival", "fireworks", "Christmas"]),
    ("Every autumn, our village has a <B> with music, dancing and food.", ["festival", "harvest", "custom", "field"]),
    ("At midnight on New Year's Eve, there are beautiful <B> over the lake.", ["fireworks", "festivals", "fields", "hills"]),
    ("For Christmas dinner, my English friend's family always eats <B> with potatoes.", ["roast beef", "fireworks", "harvest", "festival"]),
    ("On 25th December, many people celebrate <B> with a tree and presents.", ["Christmas", "harvest", "village life", "countryside"]),
    ("Ao dai is the <B> dress of Vietnam. Women often wear it at Tet.", ["traditional", "modern", "crowded", "peaceful"], None, "V1"),
    ("Our new school is very <B>: it has smart boards, computers and air conditioning.", ["modern", "traditional", "peaceful", "guilty"], None, "V2"),
    ("The village is very <B> at night. You can only hear the birds and the wind.", ["peaceful", "crowded", "modern", "noisy"], None, "V3"),
    ("The market is very <B> at Tet. There are thousands of people, and you can't move!", ["crowded", "peaceful", "traditional", "empty"], None, "V4"),
    ("Our <B> next door is very kind. She often gives us vegetables from her garden.", ["neighbour", "custom", "harvest", "square"], None, "V5"),
    ("Giving lucky money to children at Tet is an old Vietnamese <B>.", ["custom", "harvest", "neighbour", "ferry"]),
    ("In October, everyone in the village helps with the rice <B>.", ["harvest", "custom", "festival", "neighbour"]),
    ("<B> used to be slow and quiet: people knew everyone, and nobody was in a hurry.", ["Village life", "Fireworks", "Harvest", "Christmas"]),
    ("We are going to <B> next month. Our new flat is near my mum's office.", ["move house", "keep in touch", "harvest", "cross"]),
    ("My best friend moved to Canada, but we <B>. We chat online every week.", ["keep in touch", "move house", "harvest", "fall down"]),
]

TEST_G = [
    ("When he was young, he used <B> live in a village.", ["to", "for", "at", "of"], "used to + V1", "G1"),
    ("He used to <B> to school every day. Now he takes the bus.", ["walk", "walked", "walking", "walks"], "used to + V1", "G2"),
    ("Now he goes to <B> by bus.", ["work", "the work", "a work", "works"], "go to work (không có mạo từ)", "G3"),
    ("After work, he goes <B> by bus.", ["home", "to home", "at home", "the home"], "go home (không có to)", "G4"),
    ("He likes <B> music, especially jazz.", ["(no article)", "the", "a", "an"], "nói chung chung: likes music (không dùng mạo từ)", "G5"),
    ("Did he <B> to help at festivals?", ["use", "used", "using", "uses"], "câu hỏi: Did + S + use to + V1?", "G6"),
    ("There <B> to be a cinema here, but now it's a supermarket.", ["used", "use", "was use", "uses"], "There used to be …"),
    ("I <B> like vegetables when I was a child, but now I love them.", ["didn't use to", "didn't used to", "not used to", "wasn't used to"], "phủ định: didn't use to + V1"),
    ("My grandparents used to <B> rice on their farm.", ["grow", "grew", "growing", "grows"], "used to + V1"),
    ("Did you use to <B> in the river? — Yes, every summer.", ["swim", "swam", "swimming", "swims"], "Did you use to + V1?"),
    ("My father used to <B> a bike. Now he has a car.", ["ride", "rode", "riding", "rides"], "used to + V1"),
    ("There used to be a lot of <B> here, but people cut most of them down.", ["trees", "tree", "the tree", "a tree"], "danh từ đếm được số nhiều, chung chung"),
    ("<B> are good for children, so our city needs more of them.", ["Parks", "The parks", "A park", "Park"], "danh từ số nhiều chung chung: không dùng the"),
    ("My grandfather used to <B> on a farm, but now he is retired.", ["work", "worked", "working", "works"], "used to + V1"),
    ("My grandmother goes to <B> every Sunday to pray.", ["church", "the church", "a church", "churches"], "go to church (đi lễ, không có mạo từ)"),
    ("Children used to go to <B> on foot.", ["school", "the school", "a school", "schools"], "go to school (không có mạo từ)"),
    ("People in my village used to <B> early, at about 5 a.m.", ["get up", "got up", "getting up", "gets up"], "used to + V1"),
    ("We didn't use to <B> a TV. We listened to the radio.", ["have", "had", "having", "has"], "didn't use to + V1"),
    ("<B> is important for everyone. We all need it.", ["Education", "The education", "An education of", "Educations"], "danh từ không đếm được, chung chung: không dùng the"),
    ("Where did you use to <B>? — In a small village near Hue.", ["live", "lived", "living", "lives"], "Where did you use to + V1?"),
]
