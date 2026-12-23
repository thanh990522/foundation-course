# -*- coding: utf-8 -*-
"""Lesson 35 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 35.
Listening: VOA Let's Learn English Level 2 Lesson 5 "Greatest Vacation of All Time" (voa/35_p1.txt, full episode) and VOA "Where Are the
World's Best Beaches?" (voa/35_p2.txt, 34.0-375.6 s: the first five beaches). The map is drawn from Natural Earth 1:10m coastlines (public domain).
Passage 3: Wikipedia, "Nishiyama Onsen Keiunkan" and "Capsule hotel" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening table completion + short answers · map labelling + multiple choice;
Reading TFNG + summary completion · matching information + summary with a word list · Yes/No/Not Given + choose TWO;
Writing Task 1 table (comparison) · Task 2 discuss both views."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 35
LESSON = dict(
    num="35", file="Lesson35_Which_Hotel_Is_Better.html",
    title="Which Hotel Is Better?", h1="Which hotel is better?", h1sub="The Sea Hotel is more expensive, but it has the best location.",
    src="Lesson 35 · A1 → A2 · V5, V19, V56 · G86, G87, G88, G89", icons="🏨💎👛🛋️📍⚖️",
    nav_vocab="🏨", prev="34", vocab_tag="Comparing · hotels · opinions · 20 words + extras",
    vocab_title="Comparing and choosing · 20 lesson words + extras",
    grammar_tag="comparatives · superlatives · (not) as … as",
    g1_label="better or the best?", g1_title="1 · so sánh hơn · so sánh nhất · as … as",
    sp1_label="Part 1 · places and choices", sp1_h3="Part 1 · Interview: hotels, places and choices", main="#85630a",
    footnote="Listening audio: VOA Learning English (public domain). Map: Natural Earth (public domain).",
)

# ---------------- start: review of Lesson 34 ----------------
WARMUP = [
    ("It’s a rule: you <B> wear a helmet here.", ["must", "are", "have"], "must", "Bắt buộc: must + V1."),
    ("She <B> to wear a uniform at work.", ["have", "must", "has"], "has", "She → has to + V1."),
    ("The sign says NO PHOTOS, so you <B> take pictures.", ["don’t have to", "mustn’t", "needn’t"], "mustn’t", "Bị cấm → mustn’t."),
    ("Lunch is free. You <B> bring any food.", ["don’t have to", "mustn’t", "must"], "don’t have to", "Không cần thiết → don’t have to."),
    ("<B> we have to sign this form?", ["Must", "Are", "Do"], "Do", "Do + S + have to + V1?"),
    ("Yesterday, I <B> to work late.", ["must", "had", "have"], "had", "Quá khứ của must / have to → had to."),
    ("Maths is <B>. Every student has to study it.", ["compulsory", "optional", "untidy"], "compulsory", "compulsory = bắt buộc."),
    ("Smoking is <B> on this plane.", ["allowed", "optional", "prohibited"], "prohibited", "prohibited = bị cấm."),
    ("You can’t leave early without <B> from your teacher.", ["uniform", "permission", "jewellery"], "permission", "permission = sự cho phép."),
    ("Don’t touch that snake! It’s <B>.", ["dangerous", "tidy", "safe"], "dangerous", "dangerous = nguy hiểm."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Price · giá cả", [
        ("cheap", "/tʃiːp/", "rẻ", "it does not cost much", "Street food is cheap and good.", "💵"),
        ("expensive", "/ɪkˈspensɪv/", "đắt", "it costs a lot of money", "This hotel is too expensive for us.", "💎"),
        ("affordable", "/əˈfɔːdəbl/", "giá phải chăng", "not too expensive, so you can pay for it", "We found an affordable room for students.", "👛"),
        ("value for money", "/ˌvæljuː fə ˈmʌni/", "đáng tiền", "good things for the price that you pay", "Breakfast is free, so the hotel is good value for money.", "🏷️"),
    ]),
    ("2 · Good or bad? · tốt hay tệ", [
        ("good", "/ɡʊd/", "tốt", "of high quality; nice", "The food is good here.", "👍"),
        ("bad", "/bæd/", "tệ, xấu", "not good", "We had bad weather on our trip.", "👎"),
        ("lovely", "/ˈlʌvli/", "đáng yêu, dễ chịu", "very nice and pleasant", "What a lovely garden!", "🥰"),
        ("awful", "/ˈɔːfl/", "kinh khủng", "very bad", "The soup was awful, so nobody ate it.", "😖"),
        ("beautiful", "/ˈbjuːtɪfl/", "đẹp", "very nice to look at", "The beach is beautiful in the morning.", "🌺"),
        ("quality", "/ˈkwɒləti/", "chất lượng", "how good or bad something is", "The quality of these shoes is very good.", "⭐"),
    ]),
    ("3 · What is the room like? · phòng thế nào", [
        ("comfortable", "/ˈkʌmftəbl/", "thoải mái", "nice to sit on, sleep in or wear", "The bed was so comfortable!", "🛋️"),
        ("spacious", "/ˈspeɪʃəs/", "rộng rãi", "with a lot of space", "The room is spacious enough for a family.", "📐"),
        ("noisy", "/ˈnɔɪzi/", "ồn ào", "with a lot of loud sounds", "Our room was noisy because of the traffic.", "📢"),
        ("quiet", "/ˈkwaɪət/", "yên tĩnh", "with very little noise", "I need a quiet place to study.", "🤫"),
        ("convenient", "/kənˈviːniənt/", "tiện lợi", "easy to use or near the places that you need", "The hotel is convenient for the station.", "🚶"),
    ]),
    ("4 · Hotels · khách sạn", [
        ("location", "/ləʊˈkeɪʃn/", "vị trí", "the place where something is", "The hotel has a great location near the beach.", "📍"),
        ("service", "/ˈsɜːvɪs/", "dịch vụ", "the help that you get in a hotel, shop or restaurant", "The service was quick and friendly.", "🛎️"),
        ("reliable", "/rɪˈlaɪəbl/", "đáng tin cậy", "you can trust it or him; it always works well", "The bus is reliable. It is never late.", "🤝"),
        ("attraction", "/əˈtrækʃn/", "điểm tham quan", "an interesting place that tourists visit", "The old bridge is a popular attraction.", "🎡"),
    ]),
    ("5 · Making a choice · lựa chọn", [
        ("option", "/ˈɒpʃn/", "lựa chọn", "one of the things that you can choose", "We have two options: the bus or the train.", "🔀"),
        ("compare", "/kəmˈpeə/", "so sánh", "look at two or more things to see how they are different", "I always compare prices before I buy something.", "⚖️"),
        ("advantage", "/ədˈvɑːntɪdʒ/", "ưu điểm", "a good point about something", "One advantage of the train is that it is fast.", "➕"),
        ("disadvantage", "/ˌdɪsədˈvɑːntɪdʒ/", "nhược điểm", "a bad point about something", "The main disadvantage of the flat is the noise.", "➖"),
    ]),
]

MATCH = {
    "left": ["affordable", "convenient", "spacious", "reliable", "value for money", "quality", "option", "advantage", "disadvantage", "compare"],
    "right": [
        ("a", "with a lot of space"),
        ("b", "a bad point about something"),
        ("c", "how good or bad something is"),
        ("d", "not too expensive, so you can pay for it"),
        ("e", "look at two or more things to see how they are different"),
        ("f", "easy to use or near the places that you need"),
        ("g", "one of the things that you can choose"),
        ("h", "you can trust it or him; it always works well"),
        ("i", "a good point about something"),
        ("j", "good things for the price that you pay"),
    ],
    "key": {"1": "d", "2": "f", "3": "a", "4": "h", "5": "j", "6": "c", "7": "g", "8": "i", "9": "b", "10": "e"},
}

SPELL = [
    ("giá phải chăng", "affordable", "L35-V1"), ("tiện lợi", "convenient", "L35-V2"), ("rộng rãi", "spacious", "L35-V3"),
    ("đáng tin cậy", "reliable", "L35-V4"), ("đáng tiền (3 từ)", "value for money", "L35-V5"),
    ("so sánh (động từ)", "compare", ""), ("chất lượng", "quality", ""), ("nhược điểm", "disadvantage", ""), ("thoải mái", "comfortable", ""), ("đắt", "expensive", ""),
]

BANK = {
    "words": ["cheap", "expensive", "good", "bad", "lovely", "awful", "comfortable", "noisy", "quiet", "beautiful"],
    "items": [
        ("Only 20,000 dong for lunch? That’s really ", "!", "cheap"),
        ("A room costs nine million dong a night. It’s too ", " for me.", "expensive"),
        ("Fruit and vegetables are ", " for your health.", "good"),
        ("Too much sugar is ", " for your teeth.", "bad"),
        ("Thank you for the flowers. What a ", " present!", "lovely"),
        ("The fish smelled ", ", so we left the restaurant.", "awful"),
        ("My old shoes are soft and ", ", so I wear them for long walks.", "comfortable"),
        ("I can’t sleep in this hotel. The street is too ", ".", "noisy"),
        ("Please be ", ". The baby is sleeping.", "quiet"),
        ("Ha Long Bay is one of the most ", " places in Vietnam.", "beautiful"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("So sánh hơn · comparative + than", ["Loại tính từ", "Cách làm", "Ví dụ"], [
        ["Ngắn (cheap, large, noisy)", "thêm <b>-er</b> + than", "This room is [[larger than]] that one. · My room is [[noisier than]] yours."],
        ["Dài (expensive, comfortable)", "<b>more</b> + tính từ + than", "The Sea Hotel is [[more expensive than]] the Green Hotel."],
        ["Bất quy tắc", "good → <b>better</b> · bad → <b>worse</b> · far → <b>further</b>", "The food here is [[better than]] at our last hotel."],
    ], "Chính tả: big → bi<b>gg</b>er, hot → ho<b>tt</b>er · noisy → nois<b>ier</b> · large → large<b>r</b>. Không dùng <b>more</b> cùng <b>-er</b>."),
    ("So sánh nhất · the + superlative", ["Loại tính từ", "Cách làm", "Ví dụ"], [
        ["Ngắn", "<b>the</b> + tính từ + <b>-est</b>", "The Park Hotel is [[the quietest]] of the three."],
        ["Dài", "<b>the most</b> + tính từ", "It is [[the most comfortable]] room in the hotel."],
        ["Bất quy tắc", "good → <b>the best</b> · bad → <b>the worst</b> · far → <b>the furthest</b>", "This is [[the best]] option for us."],
    ], "Hai thứ → so sánh hơn (better than). Từ ba thứ trở lên → so sánh nhất (the best <b>of the three</b>, the best <b>in the city</b>)."),
    ("(not) as … as · much + so sánh hơn", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>as</b> + tính từ + <b>as</b>", "bằng nhau", "Lan is [[as tall as]] her mother."],
        ["<b>not as</b> + tính từ + <b>as</b>", "không … bằng", "The Sea Hotel is [[not as cheap as]] the Green Hotel."],
        ["<b>much / a bit</b> + so sánh hơn", "hơn nhiều / hơn một chút", "The bus is [[much cheaper]] than a taxi."],
    ], "The Sea Hotel is <b>not as cheap as</b> the Green Hotel = The Green Hotel is <b>cheaper than</b> the Sea Hotel."),
]
ERRORS = [
    ("This hotel is more cheap than that one.", "This hotel is cheaper than that one."),
    ("The Sea Hotel is expensiver than the Park Hotel.", "The Sea Hotel is more expensive than the Park Hotel."),
    ("This film is more better than the last one.", "This film is better than the last one."),
    ("She is the most young in the class.", "She is the youngest in the class."),
    ("It is not as cheap than the Green Hotel.", "It is not as cheap as the Green Hotel."),
    ("My room is noisyer than yours.", "My room is noisier than yours."),
]

GP1 = [
    ("A taxi is <B> than the bus.", ["expensiver", "most expensive", "more expensive"], "more expensive", "Tính từ dài: more + adj + than."),
    ("This is the <B> room in the hotel. It only costs ten dollars.", ["cheapest", "cheaper", "most cheap"], "cheapest", "So sánh nhất tính từ ngắn: the + adj-est."),
    ("My bag is <B> than yours.", ["heavyer", "heavier", "heaviest"], "heavier", "heavy → heavier (y → ier)."),
    ("The service here is <B> than at our last hotel.", ["better", "gooder", "more good"], "better", "good → better (bất quy tắc)."),
    ("The train is not as cheap <B> the bus.", ["than", "like", "as"], "as", "not as + adj + as."),
    ("It was the <B> meal of our holiday. Nobody ate it!", ["baddest", "worst", "worse"], "worst", "bad → the worst."),
    ("A plane is <B> faster than a train.", ["much", "very", "more"], "much", "much + so sánh hơn (much faster)."),
    ("Nam is <B> his brother. They are both 1.75 metres.", ["taller than", "as tall as", "the tallest"], "as tall as", "Bằng nhau: as + adj + as."),
]

GP1B = [
    ("The Sea Hotel is ", " expensive than the Green Hotel. (more / most)", "more", "more", "L35-G1"),
    ("The Park Hotel is the ", ". (quiet)", "quietest", "quietest", "L35-G2"),
    ("This room is ", " than that one. (large)", "larger", "larger", "L35-G3"),
    ("It is not as cheap ", " the Green Hotel.", "as", "as", "L35-G4"),
    ("This is the ", " option for us. (good)", "best", "best", "L35-G5"),
    ("The location is more convenient ", " the other one.", "than", "than", "L35-G6"),
    ("Today is the ", " day of the year. (hot)", "hottest", "hottest", ""),
    ("The weather today is ", " than yesterday. (bad)", "worse", "worse", ""),
]

GP2 = [
    ("the train / fast / the bus → <b>comparative</b>", "The train is faster than the bus.", "The train is faster than the bus"),
    ("this hotel / expensive / that one → <b>comparative</b>", "This hotel is more expensive than that one.", "This hotel is more expensive than that one"),
    ("this / good / option for us → <b>superlative</b>", "This is the best option for us.", "This is the best option for us"),
    ("The Green Hotel is cheaper than the Sea Hotel. → <b>The Sea Hotel is not as …</b>", "The Sea Hotel is not as cheap as the Green Hotel.",
     "The Sea Hotel is not as cheap as the Green Hotel|The Sea Hotel isn't as cheap as the Green Hotel"),
    ("Room 5 is bigger than Room 3. → <b>Room 3 is …</b>", "Room 3 is smaller than Room 5.", "Room 3 is smaller than Room 5"),
    ("Nobody in the class is taller than Nam. → <b>Nam is the …</b>", "Nam is the tallest in the class.",
     "Nam is the tallest in the class|Nam is the tallest person in the class|Nam is the tallest student in the class"),
]

GP3 = [
    ("Your flat is more small than mine.", "Your flat is smaller than mine.", "Your flat is smaller than mine", "small → smaller (không dùng more)"),
    ("This is the most cheap ticket.", "This is the cheapest ticket.", "This is the cheapest ticket", "cheap → the cheapest"),
    ("Her English is gooder than mine.", "Her English is better than mine.", "Her English is better than mine", "good → better"),
    ("Da Lat is not as hot than Nha Trang.", "Da Lat is not as hot as Nha Trang.", "Da Lat is not as hot as Nha Trang|Da Lat isn't as hot as Nha Trang", "not as + adj + as"),
    ("This bed is more comfortable that the old one.", "This bed is more comfortable than the old one.", "This bed is more comfortable than the old one", "So sánh hơn đi với than"),
    ("It was the baddest day of my life.", "It was the worst day of my life.", "It was the worst day of my life", "bad → the worst"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA35", title="The world’s best travel agency", src="../audio/L35_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English Level 2 · Lesson 5: Greatest Vacation of All Time",
    blocks=[
        dict(type="table", title="THREE DREAM TRIPS", head=["Trip", "What you do", "Notes"], rows=[
            ["Mountain Getaway", ("gap", "stay on top of a mountain for ", " days", "seven|7"), ("gap", "Anna is afraid of ", " places.", "high")],
            ["Deep Sea Adventure", ("gap", "be alone with the ", " of the sea", "animals"), "pricier than the first trip"],
            ["Safari Campout", [("gap", "see elephants, giraffes and ", "", "lions"), ("gap", "sleep out under the ", "", "stars")], "the priciest trip"],
        ]),
        dict(type="short", items=[
            ("What is the name of the new machine at the travel agency?", "Travel Max 2000|the Travel Max 2000|Travel Max|the Travel Max", "Travel Max 2000"),
            ("Anna likes travel that is cozy and exciting. What else should it be?", "romantic", "romantic"),
            ("What is Anna’s favourite way of travelling?", "by train|train|the train|a train", "by train"),
            ("Which animal is she ready to ride?", "a camel|camel|the camel|camels", "a camel"),
            ("What is the slowest way to travel, in Anna’s opinion?", "biking|by bike|bike|a bike|cycling|bike tours|bikes", "biking"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["on top of a mountain for seven days", "I’m afraid of high places", "the animals of the sea", "elephants, giraffes and lions",
                                "sleep out under the stars", "Meet the Travel Max 2000!", "cozy and romantic", "My favorite way of traveling is by train",
                                "I will ride a camel", "Biking is THE slowest"])

_pg2, _mp2, _ = voa(N, "p2")
# coastline: Natural Earth 1:10m land (public domain), simplified; the dots are the real positions of the beaches / distractor places
_MAP = ('<svg viewBox="0 0 380 299" role="img" aria-label="Map of the Caribbean with eight places. A: the coast of Mexico. B: the west coast of Florida, on the Gulf of Mexico. C: the east coast of Florida. D: '
        'north of Cuba. E: a small island south of Cuba. F: islands south-east of the Bahamas. G: an island south of Cuba, in the middle of the Caribbean Sea. H: an island near the coast of South America." sty'
        'le="width:100%;max-width:620px;display:block;font-family:var(--sans);background:#d9eaf6;border:1px solid #cfd8dc;border-radius:8px"><path d="M70.7 304.9L63.9 300.6L66.3 304.9L58.3 304.9L57.3 303.5L56 '
        '299.5L59.3 295.5L58.3 295.8L58.6 293.1L55 291.6L58.2 291.2L57.7 289.8L58.7 289.4L47.6 279.1L43.8 272.8L31.6 262.7L32.8 259.9L34.8 262.3L36.8 262.3L35.6 262.1L37 260.8L35.9 260.2L36.6 259.7L35 259.5L33'
        '.8 257L35.3 255.2L32.3 255.7L32.3 254.4L30.9 255.9L29.3 254.7L30 257L28.1 258.9L22.7 258.7L22.3 257.8L21.5 258.7L20.9 257.3L17.5 257.2L20.9 258.7L10.2 254.3L2.6 253.5L-6 248.5L-6 -6L117.2 -6L117.6 -5L'
        '115.5 -5.3L118.5 -4L116.9 -2L116 -3L116.4 -0.4L115.2 -1.4L116 -0.3L115.1 0.4L116 0.5L114.9 2.2L116.3 4.6L116.2 6.9L115.5 5.5L115.4 6.5L119.7 20.5L128.6 36.7L127.5 39.3L129.6 45.5L127.3 40.5L127.6 34.8'
        'L125.3 34.6L125.5 32.8L124.2 32.1L124.5 33.9L133.1 55.2L131.4 54.5L133.7 56L135.2 60.8L134 75.8L133.8 74L131.5 78.1L131.4 81.7L130.3 84.4L128.9 83.8L129.7 84.5L128 83.5L126.1 84.9L120.7 85.2L119.8 83.'
        '7L120.4 82.1L122.1 83.9L123.3 83.5L120.2 81.5L117.4 75.2L112.2 73.7L113.1 72.8L111.3 71.1L110.5 66L108.4 65.3L111.6 62.2L108 64.9L107.3 59.3L108.9 58.1L106.5 59.1L104.9 57.8L106.5 60.9L104.3 60.2L100.'
        '8 52.3L98.7 50.6L100.6 50.7L103.3 46.3L102.9 44.7L101.4 46.1L101.2 44.3L99.2 43L99.8 44L98.8 44.6L101 45.2L99.7 48L97.5 46L98.8 48.5L97.1 46L100 30.7L97.7 26.5L94.5 26.4L89.5 21.3L89.5 19.3L84.3 14.7L'
        '81.1 13L77.9 13.1L76.1 14.1L76.7 15L75.1 14.7L76.8 15.3L76.3 16.2L74.5 15.6L69.4 18.4L69.6 17.4L63.1 19.2L63 16.1L58.6 12.6L62.5 13.7L58.1 11.7L59.9 9.8L56.2 10.7L58.1 12.6L47.4 8.6L52.7 9L51.5 7.2L48'
        '.7 7.8L47.6 6.9L46.1 8.4L38.1 9.3L42.2 8.1L40.3 5.7L39.7 8L38.3 6L38.6 7.6L36.3 9.9L33.5 10.5L36 8.3L34.9 7.5L34.3 9.3L32.4 9.3L32.7 10.5L26.7 11.3L30.4 10.4L28.3 8.4L28.3 6L26.7 3.8L25.3 9.9L23 8.7L2'
        '0.8 9.8L19.1 8.8L17.1 9.4L14.6 8.1L15.3 8.8L10.3 9.9L9.2 9L7.6 11.8L5.5 12.3L-2.6 8.8L-5.5 11.3L-5.2 13.3L-2 14.2L4.5 12.1L3.8 14L2.2 14.6L4.6 16.3L6.9 13.4L8.6 13.8L7.4 14.9L8.6 15.2L7.7 15.5L8.9 17.'
        '5L7 16.9L5.4 18.4L7 19.8L4 18.7L5.1 19.9L3.3 19.8L6.5 22.2L6.3 23.3L10.9 23.9L13.4 26.5L12.4 26.5L13.3 26.9L11.6 29.2L10.2 27.5L8 30.1L9.8 26.7L8.4 27.7L7.4 25.4L2.5 24.4L3.5 23.6L2.5 22.1L-2.5 20.6L-'
        '2.9 21.5L-0.3 22.8L-0.2 24.7L-3.1 27.8L-3.5 25.2L-4.8 24.5L-5.4 25.5L-6 23.8L-6 148.7L-4.7 144.8L-1.1 142.6L19.2 137.2L25.4 136.1L37.2 138.7L38.9 136.9L35.1 137.3L39.2 136L43.1 138.8L43.2 142.1L44.2 1'
        '42.7L42.4 147.2L34.8 156.4L34.2 162.7L34.1 160.1L34.6 161.2L31.7 164.9L30.6 164.3L31.6 166.8L34.7 166.1L33.5 165.6L34.7 164.9L35.1 165.7L31.5 169.6L31.9 170.9L34.5 169.5L29.2 185.8L28 182.2L26.1 181.4'
        'L26.6 175.9L23.8 178.5L25.1 178.5L21.9 183.2L22.8 183.2L22.3 184.2L25.9 183.2L25.9 187.1L23.2 194.3L24.9 195.7L23.1 199.7L24.2 203.6L22.5 210L22.6 208.2L19.8 213.7L17.1 214.3L14.7 219.2L18.9 221.9L19.'
        '6 219.8L20.5 219.9L18.9 218.1L25.2 222.2L27.8 219.6L32.7 218.6L34.2 220.7L36 219.8L49.2 221L54.7 218.9L55.6 217.9L54.2 217.2L61.2 219.5L67.9 217.8L72.2 219.4L72.5 220.9L75.3 220.6L72.7 219.6L77.5 220.'
        '4L85 226.2L78.5 224.1L82.5 228.5L83.9 228.2L81.5 226L84.7 229.2L86.5 227.8L87.9 228L86.6 229.6L88.4 229L85.5 226.3L90.2 228.8L91.1 231.1L93.2 232.2L91 235L90.6 233.4L89.2 235L90.9 235.5L92.4 242.1L89.'
        '1 247.3L87.4 255.1L88.4 269.6L86.3 270L87.4 263.9L86.2 264.2L87 266.5L84.5 267.9L85.8 271.6L86.6 270.6L85.9 275.8L84.4 273.1L85.3 273.8L83.7 277.5L85.5 277.8L86.1 281.3L84.7 282.1L83.2 286.2L84.8 290.'
        '4L86.9 292.2L86.3 294.2L87.2 293.5L93.8 304.6L195.6 304.9L196.4 301.2L194 302.7L196.6 300L195.7 298.9L197 298L196.5 296.3L200.2 294.4L199.9 293.1L205.7 288.6L213.1 290.3L210.3 290.5L210.6 292.3L209 29'
        '2.1L209 293.3L209.5 292.6L210.2 293.7L210.2 292.4L211.8 293.8L215.1 285.2L226.8 285.9L234 280L240.7 277.3L242.4 274.1L242 272.3L244.7 272L244.1 272.8L245.1 273.2L246.2 272.5L244.8 271.5L248.5 270.3L24'
        '8.7 268.8L254.3 270.7L256.4 274.6L252.7 279.2L244.8 281.6L246.2 287L249.3 289.9L247.4 289.9L250 294.2L249.3 298.1L244 304.9L255 304.9L250.5 296.5L249.9 292.9L251.8 293.1L252.3 291.3L251 290.7L268.3 28'
        '5.1L269.3 283.4L271 283.6L269.2 281.9L274.7 283.4L273.9 280.1L268.3 281L267.6 276.5L268.6 274L271.2 272.8L273.7 275.4L276.5 283.4L281.3 282.4L286.9 283.6L293.1 287.2L294.8 291.2L293.5 291.3L295.3 291.'
        '8L294.1 292.3L294.7 295.1L296.8 297.6L300.4 298.1L322 295.2L325.1 296.3L324.1 297.4L326.8 300.6L338.2 304L342.3 303.4L343.1 301.4L346.5 301.1L347.7 300.3L346.6 299.8L350.3 297.7L357.6 297.5L352.4 296.'
        '1L349.7 297.2L349.2 294.9L354 295.5L355.4 294.3L358.9 295.6L364.2 294L382.1 293.9L380.5 295.2L376.8 295.4L375.4 297L371 296.4L366.3 298L368.3 296.9L368.7 298.8L366.5 298.8L366.4 300.7L367.4 300.5L367.'
        '2 298.8L369.4 298.8L371.5 302.7L368.8 304.1L366.2 303.2L367.3 304.5L367.5 303.5L369.1 304.7L369.3 303.7L371.3 303.6L371.8 301.3L374.1 304.9L378.9 304.9ZM293.7 179.1L292.4 183.4L290.4 183.2L289.6 185.6'
        'L288.3 185.6L286.1 182.6L281.8 182.1L273.1 181.8L269.1 185.2L264.9 185.7L263.7 185.6L262.5 182.3L258.8 184.8L256.9 184.1L257.1 186.5L252.2 194.3L250.7 192.2L248.6 192L248.6 188.7L243.3 185.2L232.3 186'
        '.6L221.9 184.8L218.8 188.2L214.6 184.3L211.1 183.6L211.4 179.8L213.5 178.9L220 180.8L222.8 180.2L221 180.7L221.9 181.3L234 182.4L235.8 180.6L239.5 180.9L239.8 178.7L233.3 173.3L234.7 172.4L233.4 170.7'
        'L234.8 167.6L230.7 165.3L225.1 164.9L225 162.2L228.5 160.5L233.7 160.4L239.1 162.3L239.8 163.7L241.3 162.7L246.7 164.6L246.5 163.7L248.1 164L247.4 162.7L248.9 161.1L255.5 162L257.8 160.5L263 163L265.6'
        ' 162.8L267.6 164.6L272.1 164.2L275 169.9L281.9 168.8L282.8 169.9L281.9 171.4L276.8 170.8L276.4 172.5L287.9 174.4ZM215 155.6L215.2 156.9L213.5 158.6L206.1 159L202.3 161.1L201.3 161.1L202.3 158.7L199.7 '
        '161.2L187.2 159.7L166.9 162.1L168.5 158.3L173.8 155.4L175.3 152.8L171.8 149.2L161 148.6L156.2 144.4L156.1 141.2L152.7 135.8L146.4 137.1L137.7 135.2L137.2 134.1L135.7 134.6L129.6 129.8L130.5 129.4L129.'
        '1 127.8L129.3 130L122 129.7L119.5 126.5L119.4 129.7L118.9 128.4L117.6 129.3L115 127.6L111.2 127.9L106.3 124.8L112.9 123.8L113.4 122.3L111.9 121.3L98.6 120.3L89.4 127.9L87.2 127L82.4 128.1L81 131.7L78.'
        '2 131.9L75.1 133.9L74.2 131.4L69.4 133.1L68.8 131.8L74.4 129.9L77.5 130.3L75.4 127.6L76.1 125.4L81.3 120.6L91.9 116L92.7 117.1L94.2 115.8L95.5 116.4L105.6 113.2L114.2 113.8L115 115.4L120.1 113L118.2 1'
        '14.2L120.1 115.6L127.6 113.8L128.2 116L129.9 116.8L135.1 116.7L136.9 118.3L138.5 117.5L137.6 118.7L140.4 119.6L145 124.8L152.3 124.9L152.9 126L153.2 124.9L162 129.3L164.4 132.5L165.5 131.1L164.9 131.9'
        'L166.2 133.4L170.2 133.8L171.5 135.8L168.1 132.2L168.9 131.6L174.6 135.4L174.3 137L171.5 136.2L173 136.9L172.9 138.2L175.2 136.3L179 139.3L178 140.6L179.1 139.4L180.9 139.9L180.1 140.9L182.6 140.9L181'
        '.7 141.8L182.7 142.4L183.8 141.8L182.9 141L184.7 140.9L189.5 144L194 143.3L195.7 144.9L193.5 146.7L196.1 147.7L193.1 147.5L193.7 149.5L195 148.3L196.1 149.7L203.6 149.4L207.2 150.7L211.8 155.4ZM289.5 '
        '186.1L290.8 187L289.3 186.9L287.9 185.8ZM204.9 105.8L206.3 105.7L206 106.6L204.4 106.5ZM371 299.3L370 298.9L369.5 297.5ZM4.6 125.2L3.3 122.7L5.1 123.4ZM288 274.2L287.8 275L285.7 274.1L282.8 271.4L282.'
        '7 270.1L283.5 270.3ZM271.5 267.3L273.1 269.1L272 268.9L270.6 267.7L270.6 266.6ZM232.7 158.3L235.8 159.5L232.8 159.1L231.3 158.7ZM246.9 133.6L246.3 132.7L248.9 133.1L249.1 134.3ZM239.7 133.4L239.8 132.'
        '6L242.3 133.1L241.1 134ZM228.8 125.3L228.9 123.9L232.8 125L233.7 126.4ZM336.2 290.8L335 291.7L334.1 290.7ZM295.7 272.4L295.4 275.3L294.7 274.1L293.1 271.4ZM371.2 199.2L368.7 198.3L368.9 197.1ZM345.3 1'
        '92.2L340.7 193.2L341.5 192ZM334.6 187L331.6 187.2L332.5 186.6ZM28.3 188.2L27 189.9L28.4 186.4ZM120.3 168.9L120.7 169.8L116.9 170.3L116.6 168.4L117.4 169.7ZM44.1 151L40.7 155.7L41.2 152.2ZM167.8 129.8L'
        '166.9 131.9L165 130.2L163.5 129.1ZM162.9 128.4L162.6 126L164.2 127.2L164.7 129.1ZM160.2 125.8L158.6 124.7L159.5 124.4L162.7 126.5ZM157.1 123.9L153.4 123.2L156.9 122.5L159.1 124.1ZM217.2 121L219.1 119.'
        '9L219.4 122.7L215.3 126.4L218.7 123.3ZM213.2 119.9L212.9 118.3L214.9 119.7L216.9 120.1L215.9 121ZM192.8 108.2L194.6 109.5L192.8 109.2L189.8 106.9L190.3 106.2ZM205.5 116.3L205.6 118L203.8 115L200.5 113'
        '.6L202.6 114.4L201.4 110.9L198.8 107L199.3 106.2L202.8 114ZM210.8 101.2L209.6 102.2L210.7 99.6ZM199.3 98.4L199.6 99.4L196.7 99.5L198 97.6L194.8 93.4L193.3 91.9L194.9 92ZM169.9 87.2L169 86.5L171 85.9L1'
        '72.7 86.4ZM131.3 83.4L129.6 85.3L130.7 82.9L132.3 82.1ZM126.5 35.1L127.4 35.3L126.9 40L125.7 36ZM230.7 138.5L229.7 137.7L230.6 137.1L231.9 137.8ZM244 132L245.5 131.3L246.2 132.8L245 131.4ZM378 206.8L3'
        '77.7 207.8L377 206.4ZM371.9 200.2L372.7 201.4L371.7 201.6ZM366.2 186.8L366 188.3L364.9 187.7ZM354.9 288.2L355.7 290.5L352 292.2L350.5 290.6L347.3 290.6L347.7 289.4L350.2 288.9L352.2 290.3L353.2 288.4Z'
        'M227.2 175.9L226.7 175L228 174.6L233.2 177.1L233 178.5ZM221.9 144.2L225.4 141.7L227.2 143.1L230 140.3L230.6 140.8L229 145.2L227.6 145.8L221.9 146.3ZM100.9 135.8L100.5 137.2L97.2 138.6L92.8 137.1L92.4 '
        '135.9L94.1 137.1L95.8 136.5L93.8 133.5L95.1 131.3L99 132.1ZM187.8 84.6L187.8 92.2L185.4 89.7L187.1 89.8L187.3 87.6L187.8 85.2L185.3 82.6L179.4 80.9L180.7 78.9L180.6 80ZM330.7 184.6L331.1 185.5L326.5 1'
        '89L309.5 189.2L310.1 185.7L308.5 183.4L310.7 181L327 182L330.9 183ZM186.4 188.4L187.4 189.8L185.1 190.6L181.8 190.5L178.5 188.7L177.2 191L174.5 190.3L174 192.9L170.8 190.6L166.5 190.7L163.1 187.4L161.'
        '8 185.7L157.8 184.7L159.7 182.1L165.3 181L177.9 182.7L179.4 184.6L185.2 186.3ZM169.3 102.5L168.8 105.3L165.9 105.2L168.6 103.8L166 104.1L167.4 103.2L165.6 103.6L164.1 99.6L167.3 97.2L166.3 101L168.2 9'
        '8.4L169.3 102L168.3 102.9ZM158.1 92L158.8 91.4L158.5 93.1L160.2 92.8L158.8 90.7L160.5 88.2L160 84.4L161 84.2L163.1 85L163.1 87L166.4 91.4L166.6 94.7L162.5 97.6L161 94.3L159.8 94.8L157 92.8ZM154.8 64.8'
        'L152.4 65.2L149.3 62.4L153.2 64.3L155.3 61.3L158.9 62.6L164 61.3L164.2 62.9ZM165.4 59.4L168.9 59.5L175.8 65L176.2 68L174.2 69L173.8 73.7L171.4 72L173.4 70.4L174.3 64.6L171.9 63.8L169.2 60Z" fill="#f1e'
        'bdb" stroke="#a79c84" stroke-width=".7" stroke-linejoin="round"/><g fill="#f1ebdb" stroke="#a79c84" stroke-width=".7"><ellipse cx="115.4" cy="136.1" rx="2.6" ry="1.2"/><ellipse cx="271.4" cy="268.1" r'
        'x="2.6" ry="1.4"/></g><text x="117" y="9" text-anchor="middle" font-size="9.5" font-weight="600" fill="#5b5244">FLORIDA (USA)</text><text x="46" y="81" text-anchor="middle" font-size="11" font-weight='
        '"500" fill="#3d6f94" font-style="italic">Gulf of Mexico</text><text x="155" y="140" text-anchor="middle" font-size="9.5" font-weight="600" fill="#5b5244">CUBA</text><text x="225" y="78" text-anchor="m'
        'iddle" font-size="10" font-weight="600" fill="#5b5244">THE BAHAMAS</text><text x="22" y="174" text-anchor="middle" font-size="9.5" font-weight="600" fill="#5b5244">MEXICO</text><text x="195" y="229" t'
        'ext-anchor="middle" font-size="11" font-weight="500" fill="#3d6f94" font-style="italic">Caribbean Sea</text><text x="277" y="26" text-anchor="middle" font-size="11" font-weight="500" fill="#3d6f94" fo'
        'nt-style="italic">Atlantic Ocean</text><text x="242" y="294" text-anchor="middle" font-size="9.5" font-weight="600" fill="#5b5244">SOUTH AMERICA</text><circle cx="44.1" cy="141.5" r="3" fill="#c0392b"'
        ' stroke="#fff" stroke-width=".8"/><rect x="24.1" y="130.5" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="33.1" y="144.5" text-anchor="middle" font-size="14" font-weight="700" fill='
        '"#222">A</text><circle cx="101.1" cy="54.1" r="3" fill="#c0392b" stroke="#fff" stroke-width=".8"/><rect x="78.1" y="49.1" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="87.1" y="63.'
        '1" text-anchor="middle" font-size="14" font-weight="700" fill="#222">B</text><circle cx="127.6" cy="37.7" r="3" fill="#c0392b" stroke="#fff" stroke-width=".8"/><rect x="132.6" y="26.7" width="18" heig'
        'ht="18" rx="4" fill="#fff" stroke="#222"/><text x="141.6" y="40.7" text-anchor="middle" font-size="14" font-weight="700" fill="#222">C</text><circle cx="157.4" cy="122.6" r="3" fill="#c0392b" stroke="'
        '#fff" stroke-width=".8"/><rect x="150.4" y="100.6" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="159.4" y="114.6" text-anchor="middle" font-size="14" font-weight="700" fill="#222">'
        'D</text><circle cx="115.4" cy="136.4" r="3" fill="#c0392b" stroke="#fff" stroke-width=".8"/><rect x="104.4" y="141.4" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="113.4" y="155.4"'
        ' text-anchor="middle" font-size="14" font-weight="700" fill="#222">E</text><circle cx="241.6" cy="133.5" r="3" fill="#c0392b" stroke="#fff" stroke-width=".8"/><rect x="247.6" y="124.5" width="18" heig'
        'ht="18" rx="4" fill="#fff" stroke="#222"/><text x="256.6" y="138.5" text-anchor="middle" font-size="14" font-weight="700" fill="#222">F</text><circle cx="164.2" cy="183.5" r="3" fill="#c0392b" stroke='
        '"#fff" stroke-width=".8"/><rect x="141.2" y="180.5" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="150.2" y="194.5" text-anchor="middle" font-size="14" font-weight="700" fill="#222"'
        '>G</text><circle cx="270.8" cy="267.4" r="3" fill="#c0392b" stroke="#fff" stroke-width=".8"/><rect x="247.8" y="258.4" width="18" height="18" rx="4" fill="#fff" stroke="#222"/><text x="256.8" y="272.4'
        '" text-anchor="middle" font-size="14" font-weight="700" fill="#222">H</text><g transform="translate(362,22)"><circle r="11" fill="#fff" stroke="#8f8a80"/><text y="4" text-anchor="middle" font-size="11'
        '" font-weight="700" fill="#222">N</text><path d="M0 -20L4 -12H-4Z" fill="#8f8a80"/></g></svg>')
LIS2 = dict(
    id="lB35", title="The best beaches in the world", src="../audio/L35_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Where Are the World’s Best Beaches? (2017, the first five beaches)",
    blocks=[
        dict(type="mcq", items=[
            ("What do we learn about the island where Baia do Sancho is?", ["It is very close to the coast.", "Only 420 visitors can be there at one time.", "Visitors can drive there from the city."], 1),
            ("How do visitors get down to Baia do Sancho?", ["by boat", "by lift", "by ladder"], 2),
        ]),
        dict(type="map", title="Beaches in and around the Caribbean Sea", fig=_MAP, letters="ABCDEFGH", items=[
            ("Grace Bay", "F"), ("Eagle Beach", "H"), ("Playa Paraiso", "E"), ("Siesta Key", "B")]),
        dict(type="mcq", items=[
            ("What do visitors like to look for at Siesta Key?", ["seashells", "sea turtles", "old boats"], 0),
        ]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["no more than 420 visitors", "climbing down a ladder", "a Caribbean island group south of the Bahamas", "we head south to the Dutch Caribbean island of Aruba",
                                "an island off of Cuba’s southern coast", "Siesta Key is on the Gulf of Mexico", "rare seashells"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "Three Hotels, One Choice"
P1 = [
    p1_syllabus(N),
    "On the first evening, Lan is happier than anyone else. The night market is only five minutes from the hotel, and they eat the freshest seafood in town. Minh asks for a room at the back, because it is quieter there. On the last day, Hoa counts the money again and smiles. “The Sea Hotel was not the cheapest,” she says, “but the whole trip was cheaper than I expected!”",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The cheapest hotel is closest to the beach.", "FALSE", "L35-R4 · The Green Hotel is the cheapest option, but … it is far from the beach."),
        ("Guests of the Sea Hotel do not pay extra for breakfast.", "TRUE", "… breakfast is included."),
        ("The Park Hotel is more expensive than the Sea Hotel.", "FALSE", "The Park Hotel costs less than the Sea Hotel."),
        ("Minh stayed at the Park Hotel last year.", "NOT GIVEN", "Bài chỉ nói Minh thích Park Hotel vì ngủ không ngon ở chỗ ồn."),
        ("The friends think about more than the price of the rooms.", "TRUE", "They compare the room prices, transport costs and services …"),
        ("The Sea Hotel has a swimming pool.", "NOT GIVEN", "Bài không nhắc đến hồ bơi."),
    ]),
    dict(type="summary", limit="ONE WORD ONLY", title="Choosing a hotel", text=(
        "Three friends compare three hotels. The Green Hotel is cheap, but its {1} are small. The quietest hotel is the {2} Hotel, but guests cannot use a {3} there. "
        "The friends also think about the cost of {4}. In the end, they choose the Sea Hotel, because its {5} is more convenient. "
        "After the trip, Hoa is happy, because the holiday was {6} than she expected."),
        answers=["rooms", "Park", "lift", "transport", "location", "cheaper"]),
]

P2_TITLE = "Three Days to Find a Room"
P2 = [
    ("A", "When Khang got a place at a university in Ho Chi Minh City, he was the happiest person in his village. But there was one problem. Rooms in the city are very expensive, and his parents are farmers. In August, he took the night bus to the city with one small bag. He had three days to find a room."),
    ("B", "The first room was the cheapest: only one million dong a month. It was next to a market, and it was smaller than his grandmother’s kitchen. The window was tiny, and the market started at three in the morning. “It was noisier than a football match,” Khang remembers. He thanked the owner and left."),
    ("C", "The second room was much better. It was bigger and brighter than the first one, with a balcony and a new bed. But it cost five million dong a month. That was more than half of his parents’ income, so he didn’t even ask them."),
    ("D", "On the last day, Khang sat down at a tea stall, tired and sad. The owner, Mrs Sau, asked him about his problem. She was seventy, and she lived alone. Her spare room was not as modern as the second one, but it was cleaner and quieter than the first. “You can have it for one and a half million,” she said, “but you have to help me with my phone.”"),
    ("E", "That was three years ago, and Khang still lives there. Every evening, he helps Mrs Sau to call her son in Canada, and she makes the best soup in the street. His friends live in more modern buildings, but he does not want to move. “I compared the prices, the sizes and the noise,” he says, “but I forgot the most important thing: the people.”"),
]
R2_BLOCKS = [
    dict(type="matchinfo", items=[
        ("a room that was too expensive for the family", "C"),
        ("something that Khang learned from his search", "E"),
        ("how Khang travelled to the city", "A"),
        ("a job that was part of the price", "D"),
        ("a place that was very loud at night", "B"),
    ]),
    dict(type="wordsum", title="Khang’s search", words=[("A", "balcony"), ("B", "days"), ("C", "expensive"), ("D", "garden"), ("E", "noisy"), ("F", "phone"), ("G", "quiet"), ("H", "weeks")],
         text=("Khang had only three {1} to find a room in the city. The first one was cheap, but it was small and {2}. The second one was bright and modern, but it was too {3}. "
               "Then he met an old woman at a tea stall. Her room was not very modern, but it was clean and {4}. Now he helps her with her {5}, and she cooks for him."),
         key=["B", "E", "C", "G", "F"]),
]

# Passage 3: real facts from Wikipedia, "Nishiyama Onsen Keiunkan" and "Capsule hotel" (en.wikipedia.org, read 23/12/2026); opinions = the writer's.
P3_TITLE = "The Oldest and the Smallest"
P3_SRC = "Passage 3 · adapted from Wikipedia · Nishiyama Onsen Keiunkan; Capsule hotel"
P3 = [
    ("A", "What makes a hotel great? For many people, the answer is easy: the biggest room, the softest bed and the best view. But two of the most interesting kinds of hotel in the world come from Japan, and they are very different from this idea. One is the oldest hotel on Earth. The other has some of the smallest rooms. In my view, travellers can learn something from both of them."),
    ("B", "The oldest hotel is Nishiyama Onsen Keiunkan. It stands at the foot of the mountains in Yamanashi, and it opened in the year 705, more than 1,300 years ago. At first, guests washed in simple pools of hot water in caves, and later there were baths in small wooden houses. People came for the natural hot water, and they still do. However, the building that you see today is not old. The hotel changed completely in 1997, and now it has thirty-seven rooms with private hot baths. Some people might think that this is a pity, but I disagree. An old hotel has to change, or one day it will only be a museum."),
    ("C", "For me, the most surprising thing about Keiunkan is not its age but its family. The same family ran the hotel for fifty-two generations. Then, in 2017, nobody in the family wanted to continue, so the manager, who was not a relative, became the new president. I think that this was a brave and sensible decision."),
    ("D", "The second kind of hotel is much younger. Yukio Nakano had a sauna in the city of Osaka. Some of his customers missed the last train home, and they slept on the floor. He wanted to offer them something more comfortable, so he asked the architect Kisho Kurokawa for help. In 1979, the first capsule hotel in the world opened. A capsule is as long and as wide as a single bed. It is high enough to sit up in, but not high enough to stand. The capsules are in two rows, one above the other, and guests climb a ladder to the higher ones. There is often a small television inside, but the showers and toilets are outside, for everyone."),
    ("E", "Is a capsule as comfortable as a normal hotel room? Of course not. I am taller than most people, and one week in a capsule is my idea of an awful holiday. But it is much cheaper than a normal room, and for one night it is good enough. That is why the idea is now popular in many other countries, from Poland to India. So which hotel is better? I think that this is the wrong question. Each of them does one thing very well, and that is more important than size or age."),
]
R3_BLOCKS = [
    dict(type="ynng", items=[
        ("Both kinds of hotel can teach travellers something.", "YES", "… travellers can learn something from both of them."),
        ("It is a pity that the building of the oldest hotel is not old.", "NO", "Some people might think that this is a pity, but I disagree."),
        ("The oldest hotel should have more than thirty-seven rooms.", "NOT GIVEN", "Tác giả chỉ nêu số phòng, không nói nên có thêm."),
        ("It was a good idea to choose a president from outside the family.", "YES", "I think that this was a brave and sensible decision."),
        ("A capsule is a good choice for a long stay.", "NO", "… one week in a capsule is my idea of an awful holiday."),
    ]),
    dict(type="two", q="Which TWO facts about the oldest hotel are true?", opts=[
        "It has more than a hundred rooms.", "One family ran it for fifty-two generations.", "Its building is more than 1,300 years old.",
        "It began with hot water in caves.", "It closed in 2017."], ans=(1, 3)),
    dict(type="two", q="Which TWO facts about capsule hotels are true?", opts=[
        "People who missed their train gave a man the idea.", "Guests can stand up inside a capsule.", "The first one opened in Poland.",
        "Every capsule has its own shower.", "Guests use a ladder to get to some capsules."], ans=(0, 4)),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Three hotels (100–120 words)', h='Task 1 · Which hotel is the best choice?',
    task=task_text('The table below compares three hotels in the same town.', words="100–120", vn=" Số liệu trong bảng là ví dụ mẫu để luyện viết."),
    chart=dict(kind='table', title='Three hotels in the same town', unit='Price, room size, distance to the centre and guest score',
               cols=['', 'River House', 'City Inn', 'Garden Lodge'],
               rows=[['Price of a room (dollars a night)', 25, 40, 60], ['Size of a room (square metres)', 16, 20, 34],
                     ['Distance to the centre (km)', 5, 1, 8], ['Guest score (out of 10)', 7, 8, 9]]),
    outline=[
        ('Introduction', 'One sentence: what does the table compare? Say the four things.', 'How many hotels are there? What do we learn about them?',
         ['The table compares three hotels', 'in terms of price, room size, …', 'distance to the centre', 'guest score']),
        ('Overview', 'Start with <b>Overall, …</b> Use superlatives: the cheapest, the largest, the closest. No numbers here.', 'What is the main advantage of each hotel?',
         ['Overall, …', 'is the cheapest hotel', 'has the largest rooms', 'is the closest to the centre']),
        ('Details 1<br>Price and size', 'Compare the prices, then the rooms. Use <b>cheaper than / much larger than</b>.', 'Which hotel is cheaper? Which rooms are larger?',
         ['A room at the River House costs …', 'which is cheaper than …', 'However, its rooms are only …', 'more than twice as large']),
        ('Details 2<br>Distance and score', 'Start with <b>In contrast, …</b> or <b>In terms of location, …</b> Then give the guest scores.', 'Which hotel is the furthest? Which has the best score?',
         ['In terms of location, …', 'one kilometre from the centre', 'the furthest', 'a score of nine out of ten']),
    ],
    model=[
        'The table compares three hotels in terms of price, room size, location and guest score.',
        'Overall, the River House is the cheapest hotel, and the City Inn is the closest to the centre. The Garden Lodge has the largest rooms and the best score.',
        'A room at the River House costs 25 dollars a night, which is much cheaper than the Garden Lodge (60 dollars). However, its rooms are only 16 square metres. Rooms at the Garden Lodge are more than twice as large.',
        'In terms of location, the City Inn is one kilometre from the centre, while the Garden Lodge is eight kilometres away. The Garden Lodge gets nine out of ten, but the River House only gets seven.',
    ], secs=1200, mn=100, mx=120, extra=[2, 3, 10],
)
W2 = dict(
    sub='Task 2 · Hotel or homestay? (180–220 words)', h='Task 2 · Hotels and local families',
    task=('Some travellers prefer to stay in a hotel. Others think that it is better to stay with a local family.<br>'
          '<b>Discuss both views and give your own opinion.</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Write both views in your own words. Then give your opinion.', 'What are the two options? Which one do I prefer?',
         ['When people travel, some of them … while others …', 'Both options have advantages', 'I think that a homestay is usually …']),
        ('View 1<br>Hotels', 'Start with <b>On the one hand, …</b> Give two advantages + an example. Use comparatives.', 'Why do some people like hotels?',
         ['On the one hand, …', 'more comfortable than', 'more convenient for', 'For example, …']),
        ('View 2<br>Local families', 'Start with <b>On the other hand, …</b> Give two advantages + your own example.', 'Why is a local family a good choice?',
         ['On the other hand, …', 'cheaper and more interesting', 'not as modern as', 'the best meal of …']),
        ('My view', 'Start with <b>In my opinion, …</b> Say which option is better and when.', 'Which option is better for most holidays? Why?',
         ['In my opinion, …', 'is better for most holidays', 'every family is different', 'more suitable for a short business trip']),
        ('Conclusion', 'Say your opinion again in different words. No new ideas.', 'What is my final answer?',
         ['In conclusion, …', 'better value for money', 'I believe that travellers should try …']),
    ],
    model=[
        'When people travel, some of them choose a hotel, while others prefer to stay with a local family. Both options have advantages, but I think that a homestay is usually the better choice.',
        'On the one hand, hotels are often more comfortable than family homes. Guests have a private bathroom, and somebody cleans the room every day. Hotels are also more convenient for business travellers. For example, my uncle often arrives in Hanoi at midnight, and there is always someone at the front desk.',
        'On the other hand, staying with a family is cheaper and more interesting. Visitors can eat home-made food and learn about local customs. Last summer, I stayed with a family in Mai Chau. The room was not as modern as a hotel room, but the dinner was the best meal of my holiday.',
        'In my opinion, a homestay is better for most holidays. Hotel rooms look the same in many cities, but every family is different. Of course, a hotel is more suitable for a short business trip, because people have less time.',
        'In conclusion, hotels are more comfortable, but homestays offer better value for money and a more personal experience. I believe that every traveller should try a homestay at least once.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("compare three hotels", "so sánh ba khách sạn"), ("in terms of price", "về mặt giá cả"), ("the cheapest / the largest", "rẻ nhất / lớn nhất"), ("the closest to / the furthest from", "gần nhất / xa nhất"),
              ("cost 25 dollars a night", "giá 25 đô một đêm"), ("square metres", "mét vuông"), ("twice as large", "rộng gấp đôi"), ("just one kilometre from", "chỉ cách một km"),
              ("a score of nine out of ten", "điểm 9 trên 10"), ("while / but", "trong khi / nhưng")],
    t1_gram=[("N + is <b>-er / more … than</b> + N", "So sánh hai thứ", "The blue car is faster than the red car."),
             ("N + is <b>the -est / the most …</b>", "Nêu cái nhất (Overview)", "The black car is the most expensive of the three."),
             ("N + is <b>not as … as</b> + N", "Không bằng", "The red car is not as large as the blue car.")],
    t1_err=("The black car is more expensive the red car.", "The black car is more expensive than the red car.", "So sánh hơn phải có than."),
    t2_words=[("stay with a local family", "ở cùng gia đình địa phương"), ("a homestay", "nhà dân cho khách ở"), ("a private bathroom", "phòng tắm riêng"), ("home-made food", "đồ ăn nhà làm"),
              ("learn about local customs", "tìm hiểu phong tục địa phương"), ("a business trip", "chuyến công tác"), ("better value for money", "đáng tiền hơn"),
              ("a personal experience", "trải nghiệm riêng"), ("more suitable for", "phù hợp hơn với"), ("at least once", "ít nhất một lần")],
    t2_gram=[("N + be + <b>-er / more … than</b> + N", "Nêu ưu điểm khi so sánh", "City schools are bigger than village schools."),
             ("N + be + <b>not as … as</b> + N", "Nhượng bộ", "Village schools are not as modern as city schools."),
             ("<b>the best / the most</b> + adj + N", "Nhấn mạnh trong ví dụ", "My first teacher was the kindest person in the school.")],
    t2_err=("City schools are more bigger than village schools.", "City schools are bigger than village schools.", "Không dùng more cùng với -er."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Do you prefer hotels or homestays?', '· bạn thích khách sạn hay nhà dân', 'I prefer … , because … is … than …',
     ['I prefer homestays,', 'because they are', 'friendlier and cheaper', 'than hotels.'], "I prefer homestays, because they are friendlier and cheaper than hotels. When I stay with a family, I can also try the best local food."),
    ('What is the most beautiful place in your area?', '· nơi đẹp nhất ở vùng bạn', 'The most beautiful place in my area is … , because …',
     ['The most beautiful place', 'in my area', 'is the lake', 'near the old temple.'], "The most beautiful place in my area is the lake near the old temple. It is quieter than the park, and there are pink flowers on the water in June."),
    ('Is your town noisier than it was in the past?', '· nơi bạn ở có ồn hơn trước không', 'Yes, it is … than before, because …',
     ['Yes, it is', 'much noisier than before,', 'because there are', 'more motorbikes.'], "Yes, it is much noisier than before, because there are more motorbikes and new shops. My street was very quiet when I was a child."),
    ('What do you compare when you buy a phone?', '· bạn so sánh gì khi mua điện thoại', 'I compare … . The most important thing is …',
     ['I compare the price', 'and the quality', 'of the camera.', 'The most important thing is the battery.'], "I compare the price and the quality of the camera. But the most important thing for me is the battery, because I am out all day."),
    ('Who is the funniest person in your family?', '· ai hài hước nhất nhà bạn', 'The funniest person in my family is … . He / She …',
     ['The funniest person', 'in my family', 'is my uncle.', 'He tells jokes all day.'], "The funniest person in my family is my uncle Hung. He is older than my father, but he tells jokes all day and makes everybody laugh at dinner."),
]
CUE = dict(
    h='Part 2 · Describe the best place that you have stayed in',
    card='Describe the best place that you have stayed in.',
    points=['where it was', 'who you were with', 'what it was like'],
    explain='and explain why it was better than other places.',
    lines=[
        ('Where it was', '· ở đâu', 'The best place that I have stayed in was … in …',
         ['The best place', 'that I have stayed in', 'was a small wooden house', 'in Mai Chau.'], 'The best place that I have stayed in was a small wooden house in Mai Chau, near the rice fields.'),
        ('Who you were with', '· đi cùng ai', 'I was there with … , and we stayed for …',
         ['I was there', 'with my parents', 'and my cousin,', 'and we stayed for two nights.'], 'I was there with my parents and my cousin, and we stayed for two nights.'),
        ('What it was like', '· nơi đó thế nào', 'It was not as … as … , but it was …',
         ['It was not', 'as modern as a hotel,', 'but it was clean,', 'quiet and beautiful.'], 'It was not as modern as a hotel, but it was clean, quiet and beautiful.'),
        ('Why it was better', '· vì sao tốt hơn', 'It was better than other places, because …',
         ['It was better', 'than other places,', 'because the family', 'was so friendly.'], 'It was better than other places, because the family was so friendly and cooked with us.'),
    ],
    model='I’d like to talk about the best place that I have ever stayed in. It was a small wooden house in Mai Chau, about four hours from Hanoi by car. I went there last summer with my parents and my cousin, and we stayed for two nights with a local family. The house was not as modern as a hotel. There was no lift, of course, and the bathroom was outside. But our room was spacious and clean, and from the window we could see the greenest rice fields in the valley. At night, it was the quietest place in the world. For me, it was better than any hotel for two reasons. Firstly, it was very good value for money, because dinner and breakfast were free. Secondly, the family was wonderful. The grandmother taught us a traditional dance, and we cooked fish in bamboo together. A hotel can be more comfortable, but it can’t give you memories like that. I really want to go back next year.',
)
SP3 = [
    ('Is it better to travel alone or with friends?', '· đi du lịch một mình hay với bạn thì tốt hơn', 'I think it is better to … , because … . However, …',
     ['I think it is better', 'to travel with friends,', 'because it is safer', 'and more fun.'], "I think it is better to travel with friends, because it is safer and more fun. For example, when I got lost in Hue, my friend found the way back. It is also cheaper, because you can share a room. However, travelling alone is easier in one way: you don’t have to agree about everything."),
    ('Why do some people spend a lot of money on hotels?', '· vì sao có người chi nhiều tiền cho khách sạn', 'I think some people … , because … . For them, …',
     ['I think some people', 'work very hard,', 'and they want', 'the most comfortable room.'], "I think some people work very hard all year, so they want the most comfortable room for their holiday. For them, good service is as important as the place that they visit. Other people stay in expensive hotels because they want to show beautiful photos to their friends. I don’t think that is a very good reason!"),
    ('Are expensive things always better than cheap things?', '· đồ đắt có luôn tốt hơn đồ rẻ không', 'Not always. Sometimes … , but … . For example, …',
     ['Not always.', 'Sometimes the quality', 'is better,', 'but you often pay for the name.'], "Not always. Sometimes the quality is better, but you often pay more for a famous name. For example, my cheapest bag is stronger than my sister’s expensive one. On the other hand, a very cheap helmet might be dangerous. So people should compare the quality first and the price second."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("These shoes are really <B>: only 50,000 dong! — Wow! I’ll take two pairs.", ["cheap", "expensive", "noisy", "awful"]),
    ("A room at that hotel costs nine million dong a night. It’s too <B> for us.", ["expensive", "cheap", "quiet", "affordable"]),
    ("The food here is very <B>. We’re going to come back tomorrow!", ["good", "bad", "awful", "expensive"]),
    ("The weather is really <B> today. It’s cold and wet, and we can’t go out.", ["bad", "good", "lovely", "convenient"]),
    ("Thank you! What a <B> present! These are my favourite flowers.", ["lovely", "awful", "noisy", "bad"]),
    ("The soup was <B>. It was cold, and it smelled like old fish.", ["awful", "lovely", "good", "beautiful"]),
    ("This sofa is so <B> that I fell asleep on it in two minutes.", ["comfortable", "noisy", "expensive", "awful"]),
    ("I couldn’t sleep, because my room was very <B>. There was a club next door.", ["noisy", "quiet", "comfortable", "spacious"]),
    ("Please be <B>. The baby is sleeping.", ["quiet", "noisy", "cheap", "spacious"]),
    ("I took fifty photos of the lake, because it was so <B> in the morning light.", ["beautiful", "awful", "noisy", "reliable"]),
    ("We’re students, and we can’t pay much. Is there an <B> room for about 200,000 dong?", ["affordable", "expensive", "awful", "unsafe"], None, "V1"),
    ("The hotel is in a very <B> place. The bus stop, the supermarket and the beach are all two minutes away.", ["convenient", "reliable", "spacious", "awful"], None, "V2"),
    ("The room is really <B>. There’s enough space for four beds, two sofas and a big table.", ["spacious", "quiet", "cheap", "noisy"], None, "V3"),
    ("Our old car is very <B>. It’s fifteen years old, but it has never broken down.", ["reliable", "noisy", "spacious", "expensive"], None, "V4"),
    ("Three nights, breakfast and a boat trip for only one million dong? That’s good <B>!", ["value for money", "disadvantage", "waste of money", "noise"], None, "V5"),
    ("These shoes were expensive, but the <B> is very good. I’ve worn them for six years.", ["quality", "price", "noise", "disadvantage"]),
    ("We can take the train, the bus or a taxi. The bus is the cheapest <B>.", ["option", "quality", "advantage", "service"]),
    ("One <B> of living in a big city is that there are more jobs.", ["advantage", "disadvantage", "quality", "price"]),
    ("The flat is lovely, but it has one big <B>: there’s no lift, and it’s on the tenth floor.", ["disadvantage", "advantage", "option", "service"]),
    ("Before I buy a phone, I always <B> the prices in three different shops.", ["compare", "recover", "obey", "borrow"]),
]
TEST_G = [
    ("A taxi is <B> expensive than the bus, but it’s faster.", ["more", "most", "as", "much"], "tính từ dài: more + adj + than", "G1"),
    ("There are three hotels near the lake. The Park Hotel is the <B>: you can’t hear any cars there.", ["quietest", "quieter", "quiet", "most quieter"], "ba thứ trở lên → the + adj-est", "G2"),
    ("This room is <B> than that one. It has space for two beds.", ["larger", "largest", "large", "more larger"], "so sánh hơn: large → larger + than", "G3"),
    ("This bag is not as cheap <B> the green one.", ["as", "than", "like", "that"], "not as + adj + as", "G4"),
    ("We’ve looked at five rooms, and this is the <B> option for us.", ["best", "better", "good", "most good"], "so sánh nhất của good → the best", "G5"),
    ("The new station is more convenient <B> the old one.", ["than", "as", "that", "from"], "so sánh hơn + than", "G6"),
    ("My brother is two metres tall! He’s the <B> person in our family.", ["tallest", "taller", "tall", "most tall"], "the + adj-est (in our family)"),
    ("Today is <B> than yesterday. Put on your coat!", ["colder", "coldest", "cold", "more cold"], "tính từ ngắn: cold → colder + than"),
    ("Your English is <B> than mine. You speak so well!", ["better", "best", "gooder", "more good"], "good → better (bất quy tắc)"),
    ("It was the <B> film of the year. Everyone left after ten minutes.", ["worst", "worse", "baddest", "most bad"], "bad → the worst (bất quy tắc)"),
    ("This exercise is <B> than the last one. I can’t do it!", ["more difficult", "most difficult", "difficulter", "as difficult"], "tính từ dài: more + adj + than"),
    ("It’s the <B> hotel in the city. A room costs twenty million dong!", ["most expensive", "more expensive", "expensivest", "as expensive"], "tính từ dài: the most + adj"),
    ("Lan is seventeen, and Mai is seventeen, too. Lan is <B> Mai.", ["as old as", "older than", "the oldest", "not as old as"], "bằng nhau: as + adj + as"),
    ("The bus takes an hour, and the train takes thirty minutes. The bus is <B> the train.", ["not as fast as", "as fast as", "faster than", "the fastest"], "xe buýt chậm hơn → not as fast as"),
    ("A plane ticket is two million dong, and a bus ticket is 300,000. The bus is <B> cheaper.", ["much", "very", "more", "most"], "much + so sánh hơn"),
    ("My new room is <B> than the old one. I can hear the street all night.", ["noisier", "noisyer", "more noisier", "noisiest"], "noisy → noisier (y → ier)"),
    ("My house is <B> from school than yours. I have to walk for an hour.", ["further", "furthest", "more far", "far"], "far → further (bất quy tắc)"),
    ("Which bag is <B>, the red one or the blue one? — The red one. It’s only 100,000 dong.", ["cheaper", "more cheap", "more cheaper", "as cheap"], "so sánh hai thứ → cheaper"),
    ("Nam is the <B> student in the class. He tells jokes all day.", ["funniest", "funnier", "funnyest", "more funny"], "funny → the funniest"),
    ("This is the <B> beach that I’ve ever seen! I’m taking photos of everything.", ["most beautiful", "more beautiful", "beautifullest", "beautiful"], "the most + tính từ dài + that I’ve ever seen"),
]
