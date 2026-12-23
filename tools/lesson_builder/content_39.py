# -*- coding: utf-8 -*-
"""Lesson 39 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 39.
Listening: VOA Learning English "In Taiwan, Turning Trash into Sunglasses" (voa/39_p1.txt, full report, 4 September 2024) and
"There's Something for Everyone at Olympic National Park" (voa/39_p2.txt, from "Olympic National Park has meadows and lakes" to the end, 22 December 2016).
Passage 3: Wikipedia, "River Thames", "Great Stink" and "Joseph Bazalgette" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening summary + sentence completion · multiple choice + map labelling;
Reading TFNG + table completion · matching information + sentence endings · Yes/No/Not Given + multiple choice;
Writing Task 1 two pie charts (two years) · Task 2 problem and solution."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 39
LESSON = dict(
    num="39", file="Lesson39_What_Will_Happen_If_We_All_Help.html",
    title="What Will Happen If We All Help?", h1="What will happen if we all help?", h1sub="If it stays dry, we’ll clean the river. If it rains, we’ll make posters.",
    src="Lesson 39 · A1 → A2 · V30, V31, V37 · G109, G110, G111, G112", icons="♻️🌲🐦🏞️🧹🌍",
    nav_vocab="♻️", prev="38", vocab_tag="Nature · waste · community · 20 words + extras",
    vocab_title="Nature and helping the environment · 20 lesson words + extras",
    grammar_tag="if it rains, we will … · when · because · so · if I had, I would …",
    g1_label="if, when or so?", g1_title="1 · if + present, will · when · because / so",
    sp1_label="Part 1 · nature and plans", sp1_h3="Part 1 · Interview: nature, weather and plans", main="#1b7340",
    footnote="Listening audio: VOA Learning English (public domain). Map: coastline from Natural Earth (public domain); the park area and the rivers are drawn approximately.",
)

# ---------------- start: review of Lesson 38 ----------------
WARMUP = [
    ("There’s <B> in my pocket. It’s empty.", ["nobody", "nothing", "anything"], "nothing", "Nói về vật, nghĩa phủ định → nothing."),
    ("I can’t find my glasses <B>.", ["nowhere", "somewhere", "anywhere"], "anywhere", "Câu phủ định (can’t) → anywhere."),
    ("Nobody <B> where she lives.", ["knows", "know", "don’t know"], "knows", "nobody + động từ số ít, không thêm don’t."),
    ("I cut <B> when I was cooking.", ["me", "itself", "myself"], "myself", "I → myself."),
    ("<B> phoned when you were out, but she didn’t leave her name.", ["Somebody", "Anything", "Nowhere"], "Somebody", "Một người nào đó → somebody."),
    ("How much sugar is there? — <B>. We used it all.", ["No", "None", "Nobody"], "None", "Đứng một mình, trả lời How much → None."),
    ("The children did their homework by <B>.", ["them", "theirselves", "themselves"], "themselves", "by themselves = tự mình (họ)."),
    ("The police need a <B> of the bag: its size and its colour.", ["description", "receipt", "stranger"], "description", "description = mô tả."),
    ("Who’s the <B> of this red bike? It’s in front of my door.", ["pocket", "owner", "claim"], "owner", "owner = chủ sở hữu."),
    ("Please <B> the book to the library before Friday.", ["return", "find", "lose"], "return", "return = trả lại."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Animals · động vật", [
        ("animal", "/ˈænɪml/", "động vật", "a living thing, for example a dog, a fish or a bird", "Which wild animals live in this forest?", "🐾"),
        ("bird", "/bɜːd/", "chim", "an animal with wings and feathers", "A small bird sings outside my window.", "🐦"),
        ("horse", "/hɔːs/", "ngựa", "a large animal that people can ride", "She rides her horse every weekend.", "🐎"),
        ("elephant", "/ˈelɪfənt/", "voi", "a very large grey animal with a long nose", "The elephant drank water from the lake.", "🐘"),
    ]),
    ("2 · Nature · thiên nhiên", [
        ("forest", "/ˈfɒrɪst/", "rừng", "a large area with many trees", "We walked through the forest for two hours.", "🌲"),
        ("river", "/ˈrɪvə/", "sông", "a long line of water that runs to the sea", "The river is too dirty for swimming.", "🏞️"),
        ("farm", "/fɑːm/", "nông trại", "a place where people grow food and keep animals", "My uncle has cows on his farm.", "🚜"),
        ("environment", "/ɪnˈvaɪrənmənt/", "môi trường", "the air, water, land, plants and animals around us", "Too much plastic is bad for the environment.", "🌍"),
        ("wildlife", "/ˈwaɪldlaɪf/", "động vật hoang dã", "animals and plants that live in nature, not with people", "There is a lot of wildlife in the national park.", "🦊"),
        ("habitat", "/ˈhæbɪtæt/", "môi trường sống", "the natural home of an animal or a plant", "This river is the habitat of many birds.", "🌿"),
    ]),
    ("3 · Problems · vấn đề", [
        ("pollution", "/pəˈluːʃn/", "ô nhiễm", "dirt in the air, in the water or on the land", "Air pollution is a big problem in the city.", "🏭"),
        ("waste", "/weɪst/", "rác thải", "things that people don’t want and throw away", "We produce too much waste every day.", "🗑️"),
        ("plastic", "/ˈplæstɪk/", "nhựa", "a light material for bottles, bags and toys", "Please don’t use plastic bags.", "🥤"),
    ]),
    ("4 · What we can do · việc có thể làm", [
        ("recycle", "/ˌriːˈsaɪkl/", "tái chế", "make something new from old paper, glass or plastic", "We recycle paper, glass and cans.", "♻️"),
        ("reduce", "/rɪˈdjuːs/", "giảm", "make something smaller, or use less of it", "We want to reduce our plastic waste.", "📉"),
        ("reuse", "/ˌriːˈjuːz/", "tái sử dụng", "use the same thing again", "I reuse this glass bottle every day.", "🔄"),
        ("protect", "/prəˈtekt/", "bảo vệ", "keep someone or something safe", "These rules protect the animals.", "🛡️"),
        ("clean", "/kliːn/", "sạch; làm sạch", "with no dirt; or to take the dirt away", "The water in this lake is very clean.", "✨"),
        ("clean up", "/ˌkliːn ˈʌp/", "dọn sạch", "take away all the rubbish from a place", "Let’s clean up the beach on Sunday.", "🧹"),
    ]),
    ("5 · Working together · cùng hành động", [
        ("volunteer", "/ˌvɒlənˈtɪə/", "tình nguyện viên", "a person who works without money to help others", "Fifty volunteers helped at the festival.", "🙋"),
        ("community", "/kəˈmjuːnəti/", "cộng đồng", "the people who live in one place", "Our community has a small garden.", "🏘️"),
        ("plant trees", "/ˌplɑːnt ˈtriːz/", "trồng cây", "put young trees into the ground", "We plant trees every spring.", "🌱"),
        ("gloves", "/ɡlʌvz/", "găng tay", "clothes for your hands", "Wear gloves when you pick up rubbish.", "🧤"),
    ]),
]

MATCH = {
    "left": ["recycle", "reduce", "reuse", "waste", "wildlife", "habitat", "volunteer", "community", "plant trees", "clean up"],
    "right": [
        ("a", "the natural home of an animal or a plant"),
        ("b", "use the same thing again"),
        ("c", "a person who works without money to help others"),
        ("d", "put young trees into the ground"),
        ("e", "make something new from old paper, glass or plastic"),
        ("f", "take away all the rubbish from a place"),
        ("g", "things that people don’t want and throw away"),
        ("h", "make something smaller, or use less of it"),
        ("i", "the people who live in one place"),
        ("j", "animals and plants that live in nature, not with people"),
    ],
    "key": {"1": "e", "2": "h", "3": "b", "4": "g", "5": "j", "6": "a", "7": "c", "8": "i", "9": "d", "10": "f"},
}

SPELL = [
    ("tái chế", "recycle", "L39-V1"), ("giảm", "reduce", "L39-V2"), ("tái sử dụng", "reuse", "L39-V3"),
    ("rác thải", "waste", "L39-V4"), ("động vật hoang dã", "wildlife", "L39-V5"),
    ("môi trường sống", "habitat", ""), ("tình nguyện viên", "volunteer", ""), ("cộng đồng", "community", ""), ("ô nhiễm", "pollution", ""), ("bảo vệ", "protect", ""),
]

BANK = {
    "words": ["forest", "river", "farm", "animal", "bird", "horse", "elephant", "protect", "clean", "pollution"],
    "items": [
        ("It’s easy to get lost in this ", ". There are trees everywhere.", "forest"),
        ("The ", " runs through the city and down to the sea.", "river"),
        ("My grandparents have cows and chickens on their ", ".", "farm"),
        ("What’s your favourite ", "? — I love dogs.", "animal"),
        ("A small brown ", " is singing at the top of the tree.", "bird"),
        ("She rode a white ", " along the beach.", "horse"),
        ("Look! The ", " is picking up a banana with its long nose.", "elephant"),
        ("Please wear a helmet to ", " your head.", "protect"),
        ("I washed the car this morning, so it’s very ", " now.", "clean"),
        ("There are too many cars in the city, so the air ", " is terrible.", "pollution"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("Điều kiện loại 1: điều có thể xảy ra", ["Mẫu", "Dùng khi", "Ví dụ"], [
        ["<b>If</b> + hiện tại đơn, <b>will</b> + V", "điều kiện đứng trước, có dấu phẩy", "[[If it rains]], we [[will stay]] at school."],
        ["<b>will</b> + V + <b>if</b> + hiện tại đơn", "điều kiện đứng sau, không có dấu phẩy", "We [[will stay]] at school [[if it rains]]."],
        ["<b>If … don’t / doesn’t</b>, … <b>won’t</b>", "phủ định", "[[If you don’t hurry]], you [[won’t catch]] the bus."],
    ], "Không dùng will ngay sau if: <s>If it will rain</s> → If it <b>rains</b>."),
    ("when · because · so", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>When</b> + hiện tại đơn, <b>will</b> + V", "khi (chắc chắn sẽ xảy ra)", "[[When we finish]], we will sort the rubbish."],
        ["kết quả + <b>because</b> + lý do", "bởi vì", "We want to help [[because]] animals need a safe habitat."],
        ["lý do, <b>so</b> + kết quả", "nên, vì vậy", "It is raining heavily, [[so]] we are staying at school."],
    ], "<b>if</b> = có thể xảy ra · <b>when</b> = chắc chắn xảy ra. Chỉ dùng một từ nối: because <b>hoặc</b> so."),
    ("Điều kiện loại 2 (mở rộng): điều tưởng tượng", ["Mẫu", "Dùng khi", "Ví dụ"], [
        ["<b>If</b> + quá khứ đơn, <b>would</b> + V", "không có thật ở hiện tại", "[[If I had]] more free time, I [[would help]] every weekend."],
        ["<b>If I were you</b>, I would + V", "khuyên người khác", "[[If I were you]], I would wear gloves."],
        ["loại 1 ↔ loại 2", "có thể xảy ra ↔ tưởng tượng", "If I [[have]] time, I [[will]] help. ↔ If I [[had]] time, I [[would]] help."],
    ], "Trong câu loại 2, quá khứ đơn <b>không</b> nói về quá khứ. Với be dùng <b>were</b> cho mọi ngôi: If she were here, …"),
]
ERRORS = [
    ("If it will rain, we will stay at home.", "If it rains, we will stay at home."),
    ("When I will arrive, I will call you.", "When I arrive, I will call you."),
    ("If she don’t hurry, she will be late.", "If she doesn’t hurry, she will be late."),
    ("Because it was late, so we went home.", "Because it was late, we went home."),
    ("If I would have time, I would help.", "If I had time, I would help."),
    ("If I am you, I would take a taxi.", "If I were you, I would take a taxi."),
]

GP1 = [
    ("If it <B> tomorrow, we’ll have a picnic.", ["won’t rain", "doesn’t rain", "didn’t rain"], "doesn’t rain", "Sau if dùng hiện tại đơn, không dùng will."),
    ("We <B> some trees when the rainy season starts.", ["will plant", "planted", "plants"], "will plant", "Việc tương lai: will + V … when + hiện tại đơn."),
    ("I’m really tired, <B> I’m going to bed.", ["because", "but", "so"], "so", "Kết quả của việc mệt → so."),
    ("When the film <B>, we’ll go for a pizza.", ["will finish", "finishes", "finished"], "finishes", "Sau when (tương lai) dùng hiện tại đơn."),
    ("If you don’t leave now, you <B> the bus.", ["missed", "missing", "will miss"], "will miss", "If + hiện tại đơn, will + V."),
    ("If I <B> rich, I would buy a big farm.", ["were", "am", "will be"], "were", "Điều tưởng tượng (would) → If I were …"),
    ("We stayed at home <B> it was raining heavily.", ["so", "because", "but"], "because", "Lý do → because."),
    ("What <B> you do if you miss the last train?", ["will", "did", "are"], "will", "Hỏi về tương lai: What will you do if …?"),
]

GP1B = [
    ("If it ", " dry, we will meet at eight. (be)", "is", "is", "L39-G1"),
    ("If it rains, we ", " stay inside. (will / would)", "will", "will", "L39-G2"),
    ("When we ", ", we will sort the rubbish. (finish)", "finish", "finish", "L39-G3"),
    ("We want to help ", " animals need a safe habitat. (because / but)", "because", "because", "L39-G4"),
    ("If I had more time, I ", " help weekly. (will / would)", "would", "would", "L39-G5"),
    ("If the weather is good, we will ", " trees. (plant)", "plant", "plant", "L39-G6"),
    ("If she ", " her phone, she will be very sad. (lose)", "loses", "loses", ""),
    ("It was very cold, ", " I put on my gloves. (so / because)", "so", "so", ""),
]

GP2 = [
    ("Maybe it will rain. Then we will stay inside. → <b>If it …</b>", "If it rains, we will stay inside.", "If it rains, we will stay inside|If it rains, we’ll stay inside"),
    ("We went home because it was late. → <b>It was late, so …</b>", "It was late, so we went home.", "It was late, so we went home"),
    ("We will finish the work. Then we will have lunch. → <b>When we …</b>", "When we finish the work, we will have lunch.", "When we finish the work, we will have lunch|When we finish the work, we’ll have lunch"),
    ("Hurry up, or you will miss the bus. → <b>If you don’t …</b>", "If you don’t hurry up, you will miss the bus.",
     "If you don’t hurry up, you will miss the bus|If you don’t hurry up, you’ll miss the bus|If you don’t hurry, you will miss the bus|If you don’t hurry, you’ll miss the bus"),
    ("I don’t have a car, so I don’t drive to work. → <b>If I had …</b>", "If I had a car, I would drive to work.", "If I had a car, I would drive to work|If I had a car, I’d drive to work"),
    ("My advice is: take a map. → <b>If I were you, …</b>", "If I were you, I would take a map.", "If I were you, I would take a map|If I were you, I’d take a map"),
]

GP3 = [
    ("I will call you when I will finish work.", "I will call you when I finish work.", "I will call you when I finish work|I’ll call you when I finish work", "sau when (tương lai) dùng hiện tại đơn"),
    ("If the weather will be nice, we will go to the beach.", "If the weather is nice, we will go to the beach.", "If the weather is nice, we will go to the beach|If the weather is nice, we’ll go to the beach", "sau if không dùng will"),
    ("We wore gloves so the waste was dirty.", "We wore gloves because the waste was dirty.", "We wore gloves because the waste was dirty|The waste was dirty, so we wore gloves", "lý do → because"),
    ("If she had more money, she buys a bigger house.", "If she had more money, she would buy a bigger house.", "If she had more money, she would buy a bigger house|If she had more money, she’d buy a bigger house", "If + quá khứ đơn, would + V"),
    ("What you will do if it rains?", "What will you do if it rains?", "What will you do if it rains", "câu hỏi: will + chủ ngữ + V"),
    ("If I were you, I will wear a coat.", "If I were you, I would wear a coat.", "If I were you, I would wear a coat|If I were you, I’d wear a coat", "If I were you, I would …"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA39", title="From trash to sunglasses", src="../audio/L39_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · In Taiwan, Turning Trash into Sunglasses (2024)",
    blocks=[
        dict(type="summary", limit="ONE WORD AND/OR A NUMBER", title="The Trash Kitchen", text=(
            "At a workshop in Taipei, people bring new life to bottle caps, food packaging, old {1} and other plastic waste. They learn about the {2} process with their own hands. "
            "First, they make the plastic soft. Then they shape it into a pair of {3}. The work takes no more than {4} hours. "
            "The company also makes other useful things from waste, such as tiles, {5} and hangers."),
            answers=["toys", "recycling", "sunglasses", "two|2", "bricks"]),
        dict(type="sentence", limit="ONE WORD AND/OR A NUMBER", items=[
            ("The company made its machine, the miniTrashpresso, in ", ".", "2017"),
            ("Kora Hsieh works for a ", " magazine.", "fashion"),
            ("Debbie Wu is a business owner, and she has two ", ".", "children"),
            ("She thinks that everyone should recycle and use less ", ".", "plastic"),
            ("In 2023, more than ", " million tons of the waste in Taiwan was recyclable.", "six|6"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["old toys", "experience in the recycling process", "a pair of sunglasses within two hours", "tiles, bricks, hangers", "it developed in 2017",
                                "fashion magazine", "I have two children", "recycle and use less plastic", "More than 6 million tons"])

_pg2, _mp2, _ = voa(N, "p2")
# sketch map: coastline from Natural Earth 1:10m; dots at the real places; park area and rivers approximate
_MAP = ('<svg viewBox="0 0 400 291" role="img" aria-label="Sketch map of Olympic National Park with seven places. A: on the north-west corner of the peninsula, outside the park. B and C: two places c'
        'lose together on the Pacific coast, B north of C. D: on the west side of the park, on a river that runs to the ocean. E: in the north of the park. F: in the south of the park. G: on the east'
        ' side of the park. The Elwha Valley, in the centre, and Mount Olympus have their names on the map." style="width:100%;max-width:640px;display:block;font-family:var(--sans);background:#d9eaf6'
        ';border:1px solid #cfd8dc;border-radius:8px"><path d="M153.9 297.5L149.4 263.7L148.7 250.6L142.7 226.2L137.3 211.7L136.7 201.3L135.3 196.7L130.6 194.3L129.3 191L125.3 186.3L123.9 177L113.2 1'
        '70.9L108.5 161L103.8 159.1L100.5 159.6L95.1 150.7L87.1 117.4L85.1 104.3L85.8 97.3L77.1 77.6L80.4 76.2L83.7 71.5L85.8 65.9L85.8 64L82.4 56.5L85.8 54.6L87.1 51.8L87.1 45.7L91.1 36.3L89.1 34.9L'
        '89.1 32.6L85.8 31.2L80.4 25.5L78.4 21.8L78.4 17.1L84.4 16.2L95.1 18.5L98.5 22.7L101.2 23.2L103.8 20.8L107.2 22.3L128.6 36.8L140 43.3L162.8 53.7L167.5 51.8L171.5 53.2L192.9 64.9L195.6 69.1L20'
        '4.3 75.7L214.4 77.1L219 79L237.8 79.9L239.8 81.3L247.8 80.4L253.2 82.3L269.9 79L280.7 82.7L282 85.5L291.4 87.4L297.4 82.7L300.8 84.6L302.8 87.4L306.1 87.9L311.5 87.9L318.8 85.5L324.9 86.5L31'
        '5.5 88.4L316.2 90.2L321.5 92.1L333.6 92.1L340.3 93L346.3 92.1L354.3 93L358.4 91.2L371.8 75.7L379.8 73.8L369.7 82.7L379.1 83.7L383.1 89.3L388.5 92.1L392.5 101.5L391.8 108.5L394.5 112.3L400.6 '
        '114.1L399.2 102.9L399.9 99.6L406 98.2L406 232.2L395.9 245.4L387.8 265.6L385.1 269.8L377.8 277.8L375.1 288.1L371.2 297.5L406 297.5L406 293.1L397.4 297.5L381.2 297.5L379.1 294.2L379.1 289.9L38'
        '8.5 275.9L395.9 257.6L406 242L406 297.5L406 -6L406 297.5ZM345.7 -6L347.6 0.2L346.3 7.2L343.6 10.1L333.6 13.8L318.8 1.6L315.5 4.4L310.8 16.2L304.8 19.4L303.4 26.5L296.7 34L297.4 38.2L293.4 40'
        '.1L289.4 38.7L289.4 34L286 34L278.7 37.7L276 36.8L272.6 32.6L268.6 31.2L263.2 27.4L254.5 24.1L243.8 24.6L234.4 23.2L189.6 4.4L168.1 -6Z" fill="#f1ebdb" stroke="#a79c84" stroke-width=".8"/><p'
        'ath d="M217.7 97.2C223.0 93.0 241.9 94.9 251.2 97.2C260.5 99.5 266.1 108.8 273.5 111.1C280.9 113.4 287.7 109.7 295.8 111.1C303.9 112.5 312.3 115.7 321.9 119.4C331.5 123.1 346.7 126.8 353.5 1'
        '33.3C360.3 139.8 361.6 148.6 362.8 158.3C364.0 168.0 362.1 179.6 360.9 191.6C359.6 203.6 358.1 218.8 355.3 230.4C352.5 242.0 349.8 255.4 344.2 261.0C338.6 266.6 328.7 265.7 321.9 263.8C315.1'
        ' 261.9 310.4 251.3 303.3 249.9C296.2 248.5 287.5 253.6 279.1 255.4C270.7 257.2 260.8 264.2 253.0 261.0C245.2 257.8 236.9 245.7 232.6 236.0C228.3 226.3 230.7 212.9 227.0 202.7C223.3 192.5 213'
        '.6 184.2 210.2 174.9C206.8 165.6 204.9 155.9 206.5 147.1C208.1 138.3 217.6 130.5 219.5 122.2C221.4 113.9 212.4 101.4 217.7 97.2Z" fill="#cfe5c6" stroke="#5f8f57" stroke-width="1.2" stroke-da'
        'sharray="4 3"/><path d="M88.4 52.8C87.6 57.4 83.4 70.8 83.7 80.5C84.0 90.2 88.5 102.1 90.2 111.1C91.9 120.1 92.6 128.9 94.0 134.7C95.4 140.5 97.8 144.0 98.6 145.8" fill="none" stroke="#a9d29'
        'b" stroke-width="7" stroke-linecap="round"/><path d="M104.2 156.9C107.8 160.8 120.6 174.9 125.6 180.5C130.6 186.1 132.6 188.6 134.0 190.2" fill="none" stroke="#a9d29b" stroke-width="7" strok'
        'e-linecap="round"/><path d="M140.5 201.3C141.7 206.2 146.1 222.1 147.9 230.4C149.8 238.7 151.0 247.8 151.6 251.3" fill="none" stroke="#a9d29b" stroke-width="7" stroke-linecap="round"/><path '
        'd="M269.8 179.1C268.6 176.6 266.3 167.1 262.3 163.8C258.3 160.6 251.5 159.6 245.6 159.6C239.7 159.6 233.8 161.2 227.0 163.8C220.2 166.4 213.1 172.6 204.7 174.9C196.3 177.2 185.1 176.8 176.7 '
        '177.7C168.3 178.6 161.5 177.8 154.4 180.5C147.3 183.2 137.4 191.6 134.0 193.8" fill="none" stroke="#4a90c2" stroke-width="1.8" stroke-linecap="round"/><path d="M305.1 183.2C306.4 182.8 311.7'
        ' 184.7 312.6 180.5C313.5 176.3 314.1 166.2 310.7 158.3C307.3 150.4 294.9 141.6 292.1 133.3C289.3 125.0 293.4 116.4 294.0 108.3C294.6 100.2 295.5 88.6 295.8 84.7" fill="none" stroke="#4a90c2"'
        ' stroke-width="1.8" stroke-linecap="round"/><path d="M267.8 174.1L273.8 184.1H261.8Z" fill="#6b6257"/><text x="261.8" y="195.1" text-anchor="middle" font-size="10" font-weight="600" fill="#2'
        'f3b2f">Mount Olympus</text><text x="271" y="151" text-anchor="middle" font-size="10" font-weight="700" fill="#1f5f8b">Elwha Valley</text><text x="50" y="226" text-anchor="middle" font-size="'
        '11.5" font-weight="600" fill="#3f6d8c" font-style="italic">Pacific</text><text x="50" y="240" text-anchor="middle" font-size="11.5" font-weight="600" fill="#3f6d8c" font-style="italic">Ocean'
        '</text><rect x="12" y="268" width="14" height="11" rx="2" fill="#cfe5c6" stroke="#5f8f57"/><text x="31" y="277.5" text-anchor="start" font-size="10" font-weight="600" fill="#2f3b2f">Olympic '
        'National Park</text><circle cx="85.6" cy="22.2" r="3" fill="#c0392b" stroke="#fff" stroke-width=".7"/><rect x="92.6" y="11.2" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x'
        '="101.6" y="25.2" text-anchor="middle" font-size="14" font-weight="700" fill="#222">A</text><path d="M92.7 141.6L67.7 125.6" stroke="#555" stroke-width=".9"/><circle cx="92.7" cy="141.6" r="'
        '2.4" fill="#c0392b" stroke="#fff" stroke-width=".7"/><rect x="49.7" y="116.6" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="58.7" y="130.6" text-anchor="middle" font-size'
        '="14" font-weight="700" fill="#222">B</text><path d="M95.3 146.9L70.3 164.9" stroke="#555" stroke-width=".9"/><circle cx="95.3" cy="146.9" r="2.4" fill="#c0392b" stroke="#fff" stroke-width="'
        '.7"/><rect x="52.3" y="155.9" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="61.3" y="169.9" text-anchor="middle" font-size="14" font-weight="700" fill="#222">C</text><cir'
        'cle cx="226" cy="163.5" r="3" fill="#c0392b" stroke="#fff" stroke-width=".7"/><rect x="217" y="139.5" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="226" y="153.5" text-an'
        'chor="middle" font-size="14" font-weight="700" fill="#222">D</text><circle cx="307.2" cy="133.5" r="3" fill="#c0392b" stroke="#fff" stroke-width=".7"/><rect x="313.2" y="116.5" width="18" he'
        'ight="18" rx="4" fill="#fff" stroke="#222"/><text x="322.2" y="130.5" text-anchor="middle" font-size="14" font-weight="700" fill="#222">E</text><circle cx="275.3" cy="244.3" r="3" fill="#c03'
        '92b" stroke="#fff" stroke-width=".7"/><rect x="266.3" y="221.3" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="275.3" y="235.3" text-anchor="middle" font-size="14" font-we'
        'ight="700" fill="#222">F</text><circle cx="346" cy="202.7" r="3" fill="#c0392b" stroke="#fff" stroke-width=".7"/><rect x="337" y="179.7" width="18" height="18" rx="4" fill="#fff" stroke="#22'
        '2"/><text x="346" y="193.7" text-anchor="middle" font-size="14" font-weight="700" fill="#222">G</text><g transform="translate(380,24)"><circle r="11" fill="#fff" stroke="#8f8a80"/><text y="4'
        '" text-anchor="middle" font-size="11" font-weight="700" fill="#222">N</text><path d="M0 -20L4 -12H-4Z" fill="#8f8a80"/></g></svg>')
LIS2 = dict(
    id="lB39", title="A river comes back: Olympic National Park", src="../audio/L39_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · There’s Something for Everyone at Olympic National Park (2016, second half)",
    blocks=[
        dict(type="mcq", items=[
            ("Why did people build two dams in the Elwha Valley in the 1920s?", ["to make lakes for tourists", "to get energy", "to stop the floods"], 1),
            ("What happened to the rivers after that?", ["There was less water, and there were fewer fish.", "The water became too warm for the bears.", "More salmon arrived from Alaska."], 0),
            ("What is the National Park Service doing now?", ["building a new dam", "selling fish to visitors", "helping the salmon to come back"], 2),
        ]),
        dict(type="map", title="Olympic National Park", fig=_MAP, letters="ABCDEFG", items=[
            ("Hoh River Valley", "D"), ("Hurricane Ridge", "E"), ("Rialto Beach", "C"), ("Hole-in-the-Wall", "B")]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["to provide energy for the local economy", "They decreased the water in the rivers, which caused the fish population in the area to decrease", "to increase the salmon population",
                                "on the west side of the park", "in the northern part of the park", "Rialto Beach is known for its tall seastacks", "North of Rialto Beach is Hole-in-the-Wall"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "A Clean-Up Beside the River"
P1 = [
    p1_syllabus(N),
    "On Saturday morning, the sky is grey, but it stays dry. Forty people come, and after three hours they have twenty-six full bags. “If we do this every month, the birds will stay,” says an old man from the village. The students look at the clean path and smile. Next time, they will bring their parents, too.",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("Some animals live in the area beside the river.", "TRUE", "Birds and small animals use this area as a habitat …"),
        ("The students will meet in the morning if the weather is dry.", "TRUE", "If the weather is dry on Saturday, they will meet at eight in the morning."),
        ("The students will work without adult support.", "FALSE", "L39-R4 · They will wear gloves and work with adult volunteers."),
        ("The student in the passage helps with a clean-up every weekend.", "FALSE", "If I had more free time, I would help every weekend. (điều tưởng tượng)"),
        ("The teacher has organised a clean-up before.", "NOT GIVEN", "Bài chỉ nói cô / thầy giải thích rằng việc nhỏ cũng có ích."),
        ("The old man thinks that regular clean-ups will be good for the birds.", "TRUE", "If we do this every month, the birds will stay …"),
    ]),
    dict(type="table", limit="ONE WORD ONLY", title="TWO PLANS FOR SATURDAY", head=["", "If it is dry", "If it rains heavily"], rows=[
        ["Where?", ("gap", "beside the ", "", "river"), ("gap", "at ", "", "school")],
        ["What? · L39-R2", ("gap", "wear ", " and collect rubbish", "gloves"), ("gap", "make ", " about waste", "posters")],
        ["After that · L39-R3", ("gap", "sort the rubbish for ", "", "recycling"), "–"],
        ["Message to other people", ("gap", "reuse ", " and take rubbish home", "bottles"), "the same message"],
    ]),
]

P2_TITLE = "The Pond Behind the Market"
P2 = [
    ("A", "When I was a child, the pond behind our market was full of life. We caught small fish there, and we listened to the frogs at night. Last year, I took my daughter to see it, and I was ashamed. The water was black, and there were plastic bags everywhere. “Where are the frogs, Dad?” she asked."),
    ("B", "My neighbour, Mrs Lan, is not a patient woman. “If nobody starts, nothing will change,” she said. She put a notice in the market: “If thirty people come on Sunday, we will clean up the pond. If not, we will all go home.” On Sunday morning, I counted forty-seven volunteers, and my daughter was one of them."),
    ("C", "The work was hard. We pulled out three bikes, an old television and more than two hundred bags of waste. A big tree was lying in the water, and nobody could move it. Then Mr Tuan, a farmer, arrived with his horse. The horse pulled the tree out in ten minutes, and all the children cheered."),
    ("D", "But the next week, there were cabbage leaves in the water again. A market trader, Mr Hung, was angry with us. “If I can’t throw them here, where will I put them?” It was a fair question, because there was only one bin in the whole market. Luckily, Mr Tuan had an answer. Now he takes the old vegetables home every evening, because his animals love them."),
    ("E", "The pond isn’t perfect, but it is alive. Two ducks arrived in October, and small fish are coming back. When the rainy season starts, we will plant trees along the path, so the birds will have a new habitat. My daughter goes there every evening with a notebook. “If I hear a frog,” she says, “I’ll call you immediately, Dad.” I’m waiting for that call."),
]
R2_BLOCKS = [
    dict(type="matchinfo", items=[
        ("a good way to use old vegetables", "D"),
        ("an animal that did a difficult job", "C"),
        ("a happy memory of the past", "A"),
        ("a plan for a different season", "E"),
        ("the number of people who came to help", "B"),
    ]),
    dict(type="endings", endings=[("A", "his animals eat them."), ("B", "enough people came."), ("C", "he sold them in the city."), ("D", "there weren’t enough bins."),
                                  ("E", "the water is warm."), ("F", "a horse helped them."), ("G", "she hears a frog.")],
         items=[("Mrs Lan only wanted to start the work if", "B"), ("The volunteers couldn’t move the tree before", "F"), ("Mr Hung threw leaves into the pond because", "D"),
                ("Mr Tuan takes the old vegetables because", "A"), ("The writer’s daughter will phone him when", "G")]),
]

# Passage 3: real facts from Wikipedia, "River Thames", "Great Stink", "Joseph Bazalgette" (en.wikipedia.org, read 23/12/2026); opinions = the writer's.
P3_TITLE = "The River That Came Back"
P3_SRC = "Passage 3 · adapted from Wikipedia · River Thames; Great Stink; Joseph Bazalgette"
P3 = [
    ("A", "In the summer of 1858, the politicians in London had a serious problem. They could not work, because the smell from the River Thames was so bad. Workers put chemicals on the curtains of Parliament, but it did not help. London was growing fast, from about one million to three million people, and their waste went straight into the river. In the heat of that summer, nobody could forget about it any more. People still call it the Great Stink."),
    ("B", "The dirty water was not a surprise. Three years earlier, the scientist Michael Faraday dropped pieces of white paper into the Thames to see how clean it was. He was so shocked by the result that he wrote a letter to a newspaper. But the city only acted after the Great Stink. I sometimes think that the smell of 1858 was the best thing that ever happened to London."),
    ("C", "An engineer called Joseph Bazalgette had a solution. His workers built more than 130 kilometres of big underground pipes, and these carried the dirty water away to the east of the city. The work started in 1859 and finished in 1875. It probably saved a lot of lives, because dirty water carries a dangerous disease, cholera. Londoners still use his pipes today."),
    ("D", "When a city grows, however, old answers are not enough. A hundred years later, the river was in trouble again. In the late 1950s, gas made the water bubble, and chemicals damaged the boats. Then, slowly, things changed. Many old factories closed, and the city learned to clean its waste water better. Fish and other animals returned, and there are even seahorses now. Today, hundreds of seals live near the mouth of the Thames, and people have even seen them at Richmond, in the west of London."),
    ("E", "So is this the end of the story? I don’t think so. When it rains heavily, dirty water still runs into the Thames. A new tunnel, 25 kilometres long, was ready in 2025, and it should stop most of this. It cost about five billion pounds, but a living river is worth every pound. However, no tunnel can stop plastic. One study found that a fifth of the larger pieces of plastic in the river came from food packets. That is not a problem for engineers. It is a problem for everybody with a sandwich and a bottle of water. If we all take our rubbish home, the seals will stay. If we don’t, the next Great Stink will be our own work."),
]
R3_BLOCKS = [
    dict(type="ynng", items=[
        ("In the end, the terrible smell of 1858 was good for London.", "YES", "I sometimes think that the smell of 1858 was the best thing that ever happened to London."),
        ("Bazalgette should be more famous today.", "NOT GIVEN", "Tác giả không nói ông nên nổi tiếng hơn hay không."),
        ("The new tunnel was a waste of money.", "NO", "It cost about five billion pounds, but a living river is worth every pound."),
        ("Engineers can solve the problem of plastic in the river.", "NO", "… no tunnel can stop plastic … That is not a problem for engineers."),
        ("Everybody has to help to protect the river.", "YES", "It is a problem for everybody … If we all take our rubbish home, the seals will stay."),
    ]),
    dict(type="mcq", items=[
        ("What did Michael Faraday do in 1855?", ["He tested the water with pieces of paper.", "He closed the factories beside the river.", "He built a pipe under the city."], 0),
        ("What did Bazalgette’s pipes do?", ["They brought clean water to Parliament.", "They stopped the floods in the city.", "They took dirty water to the east of London."], 2),
        ("What was the Thames like in the late 1950s?", ["It was cleaner than in 1875.", "There were gas and chemicals in the water.", "It was full of seals."], 1),
        ("What does the writer say about the new tunnel?", ["It cannot stop plastic.", "It is not ready yet.", "It is too short."], 0),
    ]),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · A school and its waste (100–120 words)', h='Task 1 · What did the school do with its waste?',
    task=task_text('The pie charts below show what a school did with its waste in 2016 and in 2026.', words="100–120"),
    chart=dict(kind='pie', title='What the school did with its waste', unit='Percentage of all waste (%)', what='waste',
               cats=['Threw it away', 'Recycled it', 'Gave it to farms', 'Reused it'], cat_head='What the school did',
               pies=[('2016', [70, 20, 5, 5]), ('2026', [30, 40, 20, 10])]),
    outline=[
        ('Introduction', 'One sentence: what do the two pie charts show? Name <b>both years</b>.', 'Whose waste is it? Which two years?',
         ['The pie charts show what …', 'a school did with its waste', 'in 2016 and in 2026']),
        ('Overview', 'Start with <b>Overall, …</b> Which part went down? What happened to the other parts? No percentages here.', 'What is the biggest change?',
         ['Overall, …', 'threw away much less waste', 'in the second year', 'the other figures went up']),
        ('Details 1<br>2016', 'Give the figures for the first year, from the largest part to the smallest. Use <b>so</b>.', 'Which part was the largest? Which two parts were the same?',
         ['In 2016, the school threw away …', 'so this was by far the largest part', 'It recycled only …', 'another five percent']),
        ('Details 2<br>2026', 'Start with <b>Ten years later, …</b> Say what went up or down.', 'What was the largest part now? How much did the figure for farms grow?',
         ['Ten years later, …', 'recycling went up to …', 'rose from five to twenty percent', 'twice as much as in 2016']),
    ],
    model=[
        'The pie charts show what a school did with its waste in 2016 and in 2026.',
        'Overall, the school threw away much less waste in the second year, while the other figures went up.',
        'In 2016, the school threw away seventy percent of its waste, so this was by far the largest part. It recycled only twenty percent. Just five percent went to farms, and the students reused another five percent.',
        'Ten years later, the picture was very different. The school threw away only thirty percent, while recycling went up to forty percent and became the largest part. The figure for farms rose from five to twenty percent. Finally, the students reused ten percent, twice as much as in 2016.',
    ], secs=1200, mn=100, mx=120, extra=[2016, 2026],
)
W2 = dict(
    sub='Task 2 · Dirty rivers and lakes (180–220 words)', h='Task 2 · Rivers and lakes in our cities',
    task=('In many cities, rivers and lakes are full of plastic and other waste.<br>'
          '<b>What problems does this cause? What can be done to solve them?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Say the problem in your own words. Then say that there are <b>solutions</b>.', 'What is in the water? Who has a problem?',
         ['Many rivers and lakes are full of …', 'This causes serious problems for …', 'both animals and people', 'some practical solutions']),
        ('Problems', 'Write about <b>two or three problems</b>: wildlife, health, local business. Add an example.', 'What will happen if children swim there?',
         ['The most obvious problem is …', 'the danger to wildlife', 'If children swim in …, they will …', 'so local cafés lose …']),
        ('Solutions', 'Write <b>two solutions</b> with <b>should</b>. Say what will happen <b>if</b> people do this.', 'What should the city do? What should schools do?',
         ['There are two main solutions', 'the city should put more bins …', 'If this happens, …', 'organise regular clean-ups']),
        ('Conclusion', 'Say the problem and the answer again in different words.', 'What will happen if we work together?',
         ['In conclusion, …', 'bad for wildlife and for our health', 'If … work together, …', 'clean again one day']),
    ],
    model=[
        'Many rivers and lakes in big cities are full of plastic bottles, bags and other waste. This causes serious problems for both animals and people, but there are some practical solutions.',
        'The most obvious problem is the danger to wildlife. Birds and fish often eat small pieces of plastic, and many of them die. Dirty water is also bad for people. If children swim in it, they will probably become ill. Finally, nobody wants to sit beside a river with a terrible smell, so local cafés lose their customers. For example, there were two restaurants beside the lake in my town, but both of them closed last year.',
        'There are two main solutions to these problems. Firstly, the city should put more bins near the water, and people should pay a fine when they drop rubbish. If this happens, most people will be more careful. Secondly, schools should organise regular clean-ups. When young people collect waste themselves, they understand the problem better, so they use less plastic at home. In my town, students clean up the lake every spring, and the birds are slowly coming back.',
        'In conclusion, dirty rivers and lakes are bad for wildlife, for our health and for local business. If cities and ordinary people work together, the water will be clean again one day.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("waste", "rác thải"), ("throw away", "vứt bỏ"), ("recycle", "tái chế"), ("reuse", "dùng lại"), ("go up to / rise to", "tăng lên tới"),
              ("go down to", "giảm xuống còn"), ("by far the largest part", "phần lớn nhất, hơn hẳn"), ("ten years later", "mười năm sau"), ("another five percent", "thêm năm phần trăm nữa"), ("twice as much as", "gấp đôi so với")],
    t1_gram=[("câu có số liệu, <b>so</b> + nhận xét", "Rút ra nhận xét từ con số", "The figure for walking was sixty percent, so it was the most popular choice."),
             ("<b>When</b> we compare …, we can see …", "So sánh hai biểu đồ", "When we compare the two charts, we can see a big change in the figure for buses."),
             ("<b>while</b> + S + V", "Hai xu hướng ngược nhau", "Coffee became more popular, while the figure for tea went down.")],
    t1_err=("If people recycle more, the figure will go up.", "The figure for recycling went up to forty percent.", "Task 1 chỉ báo cáo số liệu đã có, không dự đoán bằng If … will …"),
    t2_words=[("the danger to wildlife", "mối nguy cho động vật hoang dã"), ("become ill", "bị ốm"), ("lose customers", "mất khách"), ("a practical solution", "giải pháp thực tế"),
              ("put more bins", "đặt thêm thùng rác"), ("pay a fine", "nộp phạt"), ("drop rubbish", "vứt rác bừa bãi"), ("organise a clean-up", "tổ chức buổi dọn rác"),
              ("use less plastic", "dùng ít nhựa hơn"), ("work together", "cùng hành động")],
    t2_gram=[("<b>If</b> + hiện tại đơn, <b>will</b> + V", "Nêu hậu quả hoặc kết quả của giải pháp", "If drivers pay more for parking, they will use the bus."),
             ("<b>because</b> … / …, <b>so</b> …", "Nối nguyên nhân và kết quả", "The buses are slow, so many people drive to work."),
             ("<b>If</b> + quá khứ đơn, <b>would</b> + V", "Tưởng tượng (mở rộng)", "If every street had more trees, the air would be cleaner.")],
    t2_err=("If people will use less water, the lake will be full.", "If people use less water, the lake will be full.", "sau if dùng hiện tại đơn, không dùng will."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Do you recycle anything at home?', '· ở nhà bạn có tái chế gì không', 'Yes, we recycle … , because … . We also reuse …',
     ['Yes, we do.', 'We recycle paper', 'and plastic bottles.', 'We also reuse glass jars.'], "Yes, we do. We recycle paper and plastic bottles, because a woman in our street collects them every Friday. We also reuse glass jars for rice and sugar."),
    ('What animals can you see near your home?', '· gần nhà bạn có động vật gì', 'I can see … near my home, because …',
     ['I can see', 'a lot of small birds', 'near my home,', 'because there are big trees.'], "I can see a lot of small birds near my home, because there are three big trees in our street. If I wake up early, I can hear them."),
    ('What do you usually do if it rains at the weekend?', '· cuối tuần trời mưa bạn thường làm gì', 'If it rains, I usually … . But if …',
     ['If it rains,', 'I usually stay at home', 'and watch a film', 'with my brother.'], "If it rains, I usually stay at home and watch a film with my brother. But if the sun comes out, we always go for an ice cream."),
    ('What will you do if you have some free time tomorrow?', '· mai rảnh bạn sẽ làm gì', 'If I have some free time, I’ll … . When I arrive, …',
     ['If I have some free time,', 'I’ll visit my grandmother.', 'When I arrive,', 'she’ll make my favourite soup.'], "If I have some free time tomorrow, I’ll visit my grandmother. When I arrive, she’ll make my favourite soup, so I won’t eat lunch before that!"),
    ('Would you like to live on a farm?', '· bạn có muốn sống ở nông trại không', 'Yes, I think so. If I lived on a farm, I would …',
     ['Yes, I think so.', 'If I lived on a farm,', 'I would have two horses', 'and a big garden.'], "Yes, I think so. If I lived on a farm, I would have two horses and a big garden. But I would miss the cinema!"),
]
CUE = dict(
    h='Part 2 · Describe a community event that you would like to organise',
    card='Describe a community event that you would like to organise.',
    points=['what the event is', 'when and where it will be', 'who will help you'],
    explain='and explain why this event would be good for your community.',
    lines=[
        ('The event', '· sự kiện gì', 'I’d like to organise … , because …',
         ['I’d like to organise', 'a clean-up', 'at the lake', 'near my school.'], 'I’d like to organise a clean-up at the lake near my school.'),
        ('When and where', '· khi nào, ở đâu', 'It will be on … . If the weather is good, …',
         ['It will be', 'on a Sunday morning.', 'If the weather is good,', 'we will start at seven.'], 'It will be on a Sunday morning. If the weather is good, we will start at seven.'),
        ('Who will help', '· ai giúp', '… will help me, and … will …',
         ['My classmates', 'and their parents will help me,', 'and the school will lend us', 'gloves and bags.'], 'My classmates and their parents will help me, and the school will lend us gloves and bags.'),
        ('Why it would be good', '· vì sao có ích', 'This event would be good for … , because …',
         ['This event', 'would be good for our community,', 'because neighbours', 'would work together.'], 'This event would be good for our community, because neighbours would work together.'),
    ],
    model='I’m going to talk about a community event that I would like to organise. There is a small lake near my school, and it was beautiful when I was a child. Now there are plastic bags and bottles around it, and most of the birds have gone. So I’d like to organise a clean-up there. It will be on a Sunday morning in March, because most people are free on Sundays. If the weather is good, we will start at seven o’clock and finish at ten. If it rains, we will meet at school and make posters. My classmates and their parents will help me, and the school will lend us gloves and bags. When we finish, we will sort the waste for recycling. This event would be good for our community, because neighbours would meet and work together. And if the water is clean again, the birds will come back. I hope that I can do it this year.',
)
SP3 = [
    ('Why do some people drop rubbish in the street?', '· vì sao có người vứt rác ngoài đường', 'I think some people … , but there are other reasons too. For example, …',
     ['I think some people', 'are just lazy,', 'but in my town,', 'there are very few bins.'], "I think some people are just lazy, but there are other reasons too. In my town, for example, there are very few bins, so people can’t find one when they need it. If the city puts a bin on every corner, the streets will be much cleaner. Children also copy their parents, so adults should be careful."),
    ('Should schools teach children about the environment?', '· trường có nên dạy về môi trường không', 'Yes, definitely. If children learn … , they will … . However, …',
     ['Yes, definitely.', 'If children learn good habits', 'at school,', 'they will keep them for life.'], "Yes, definitely. If children learn good habits at school, they will keep them for life. For example, my little sister’s class grows vegetables, and now she never wastes food. However, lessons are not enough. Children will only believe their teachers if the school also reduces its own waste."),
    ('If you could change one thing in your town, what would it be?', '· nếu đổi được một điều ở thị trấn', 'If I could change one thing, I would … . At the moment, …',
     ['If I could change one thing,', 'I would build a park', 'beside the river.', 'Families would go there every evening.'], "If I could change one thing, I would build a park beside the river. At the moment, there is only a dirty path there, so nobody uses it. If there were trees and seats, families would go there every evening. It would be expensive, of course, but people would be healthier and happier."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("We walked through the <B> all morning, and we saw nothing but trees.", ["forest", "river", "farm", "community"]),
    ("There’s no bridge here, so we need a boat to cross the <B>.", ["river", "forest", "farm", "habitat"]),
    ("My uncle grows rice and keeps pigs on his <B>.", ["farm", "river", "forest", "waste"]),
    ("The giraffe is the tallest <B> in the world.", ["animal", "bird", "horse", "elephant"]),
    ("A little <B> made a nest in the tree outside my window.", ["bird", "horse", "elephant", "farm"]),
    ("Can you ride a <B>? — Yes, I learned on my uncle’s farm.", ["horse", "bird", "habitat", "forest"]),
    ("At the zoo, the <B> picked up my hat with its long nose!", ["elephant", "horse", "bird", "volunteer"]),
    ("Wear this hat. It will <B> your face from the sun.", ["protect", "clean", "recycle", "reduce"]),
    ("Don’t drink that water. It isn’t <B>.", ["clean", "dirty", "quiet", "missing"]),
    ("There’s a lot of air <B> in the city, because there are too many motorbikes.", ["pollution", "habitat", "wildlife", "plastic"]),
    ("Don’t put those bottles in the bin. We can <B> them, and a factory will make new glass.", ["recycle", "reduce", "protect", "plant"], None, "V1"),
    ("We want to <B> our electricity bill, so we turn off the lights when we go out.", ["reduce", "recycle", "plant", "clean up"], None, "V2"),
    ("Don’t throw that box away! I’ll <B> it for my old photos.", ["reuse", "reduce", "plant", "identify"], None, "V3"),
    ("The factory puts its <B> into the river, so the fish are dying.", ["waste", "habitat", "volunteers", "community"], None, "V4"),
    ("Don’t leave food outside your tent. The <B> in this park includes bears!", ["wildlife", "community", "waste", "pollution"], None, "V5"),
    ("If we cut down these trees, the monkeys will lose their <B>.", ["habitat", "waste", "pollution", "volunteer"]),
    ("She helps at the animal centre as a <B>. She doesn’t get any money for it.", ["volunteer", "customer", "community", "stranger"]),
    ("The whole <B> built this playground: every family in the area gave some time or some money.", ["community", "wildlife", "habitat", "audience"]),
    ("There’s no shade in the playground, so our class is going to <B> there next week.", ["plant trees", "clean up", "take turns", "look after"]),
    ("After the party, everyone stayed to help me <B> the kitchen.", ["clean up", "plant trees", "reuse", "recycle"]),
]
TEST_G = [
    ("If the weather <B> nice tomorrow, we’ll have lunch in the garden.", ["is", "will be", "was", "would be"], "sau if dùng hiện tại đơn", "G1"),
    ("If you don’t wear a coat, you <B> cold.", ["will be", "were", "been", "being"], "If + hiện tại đơn, will + V", "G2"),
    ("When I <B> home tonight, I’ll cook dinner.", ["get", "will get", "got", "would get"], "sau when (tương lai) dùng hiện tại đơn", "G3"),
    ("I opened the window <B> the room was too hot.", ["because", "so", "but", "or"], "lý do → because", "G4"),
    ("If I had a garden, I <B> vegetables. But I live in a small flat.", ["would grow", "will grow", "grow", "grew"], "tưởng tượng: If + quá khứ đơn, would + V", "G5"),
    ("If everyone helps, we’ll <B> the whole beach in one day.", ["clean", "cleaning", "cleaned", "to clean"], "will + V nguyên mẫu", "G6"),
    ("What will you do if the last bus <B>?", ["doesn’t come", "won’t come", "didn’t come", "not come"], "sau if dùng hiện tại đơn, phủ định doesn’t"),
    ("It started to rain, <B> we ran back to the car.", ["so", "because", "or", "if"], "kết quả → so"),
    ("If she <B> the exam, her parents will buy her a new bike.", ["passes", "will pass", "pass", "passing"], "she → passes"),
    ("If I see Nam at school tomorrow, I <B> him your message.", ["’ll give", "gave", "giving", "was giving"], "If + hiện tại đơn, will + V"),
    ("If I <B> you, I’d tell her the truth.", ["were", "am", "will be", "have been"], "khuyên: If I were you, I would …"),
    ("Please turn off the lights <B> you leave the room.", ["when", "so", "but", "or"], "khi → when"),
    ("We can’t swim here <B> the water is very dirty today.", ["because", "so", "but", "or"], "lý do → because"),
    ("You’ll miss your train if you <B>!", ["don’t hurry", "won’t hurry", "didn’t hurry", "not hurry"], "sau if dùng hiện tại đơn"),
    ("If they <B> more money, they would travel every year. But they’re still students.", ["had", "have", "will have", "would have"], "If + quá khứ đơn, would + V"),
    ("If it <B> heavily tonight, the river will be very high tomorrow.", ["rains", "will rain", "rain", "raining"], "it → rains, không dùng will sau if"),
    ("<B> the lesson finishes, we’ll go to the library.", ["When", "So", "But", "Why"], "khi tiết học kết thúc → when"),
    ("Where <B> if you get a week off next month?", ["will you go", "did you go", "you will go", "were you going"], "câu hỏi tương lai: will + S + V"),
    ("My sister hates the cold. If she <B> in Norway, she wouldn’t be happy.", ["lived", "lives", "will live", "live"], "tưởng tượng (wouldn’t) → quá khứ đơn"),
    ("I won’t go to the party if Linh <B>.", ["doesn’t go", "won’t go", "didn’t go", "don’t go"], "Linh (she) → doesn’t, không dùng will sau if"),
]
