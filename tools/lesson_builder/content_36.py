# -*- coding: utf-8 -*-
"""Lesson 36 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 36.
Listening: VOA Ask a Teacher "Speaking Fluently" (voa/36_p1.txt, full story) and VOA Let's Learn English Level 2 Lesson 19 "Movie Night"
(voa/36_p2.txt, full episode).
Passage 3: Wikipedia, "Louis Braille" (facts checked against the article, 23/12/2026).
IELTS types in this lesson: Listening notes + sentence completion · matching (who?) + multiple choice;
Reading TFNG + diagram labelling · matching headings + sentence endings · matching features (people) + multiple choice;
Writing Task 1 line graph (two lines) · Task 2 do the advantages outweigh the disadvantages?"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 36
LESSON = dict(
    num="36", file="Lesson36_She_Speaks_Clearly.html",
    title="She Speaks Clearly", h1="She speaks clearly.", h1sub="She listens carefully, practises regularly and is good at asking questions.",
    src="Lesson 36 · A1 → A2 · V54, V57, V59 · G85, G92, G104, G105, G106", icons="🎤🎧🐢⚡🎯💬",
    nav_vocab="🎤", prev="35", vocab_tag="Skills · how you do things · getting better · 20 words + extras",
    vocab_title="Skills and learning · 20 lesson words + extras",
    grammar_tag="adverbs · word order · good at / listen to / interested in",
    g1_label="quiet or quietly?", g1_title="1 · trạng từ · trật tự câu · cụm giới từ",
    sp1_label="Part 1 · skills and learning", sp1_h3="Part 1 · Interview: your skills and how you learn", main="#5f4bb6",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 35 ----------------
WARMUP = [
    ("The train is <B> than the bus.", ["faster", "fastest", "more fast"], "faster", "So sánh hơn tính từ ngắn: fast → faster + than."),
    ("This is the <B> room in the hotel. It has space for six people.", ["larger", "largest", "most large"], "largest", "So sánh nhất: the + largest."),
    ("A taxi is <B> expensive than the bus.", ["most", "as", "more"], "more", "Tính từ dài: more + adj + than."),
    ("Today is hotter <B> yesterday.", ["than", "as", "that"], "than", "So sánh hơn đi với than."),
    ("The bus is not as fast <B> the train.", ["than", "as", "like"], "as", "not as + adj + as."),
    ("My new phone is <B> than my old one.", ["gooder", "best", "better"], "better", "good → better."),
    ("It was the <B> meal of the trip. Nobody ate it.", ["worst", "worse", "baddest"], "worst", "bad → the worst."),
    ("The room is very <B>. There is space for four beds.", ["noisy", "spacious", "reliable"], "spacious", "spacious = rộng rãi."),
    ("The hotel is <B>. The station is only two minutes away.", ["convenient", "awful", "noisy"], "convenient", "convenient = tiện lợi."),
    ("One <B> of the flat is that there is no lift.", ["advantage", "quality", "disadvantage"], "disadvantage", "disadvantage = nhược điểm."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · How do you speak? · nói thế nào", [
        ("slowly", "/ˈsləʊli/", "chậm rãi", "not fast", "Please speak slowly. I’m a beginner.", "🐢"),
        ("quickly", "/ˈkwɪkli/", "nhanh", "fast; in a short time", "She ate her lunch quickly and ran to class.", "⚡"),
        ("loudly", "/ˈlaʊdli/", "to, lớn tiếng", "with a lot of sound", "They were laughing loudly in the kitchen.", "📣"),
        ("quietly", "/ˈkwaɪətli/", "khẽ, nhỏ nhẹ", "with very little sound", "He closed the door quietly.", "🤫"),
        ("clearly", "/ˈklɪəli/", "rõ ràng", "in a way that is easy to hear, see or understand", "Our teacher explains everything clearly.", "🔔"),
        ("fluently", "/ˈfluːəntli/", "trôi chảy", "easily and well, without many stops", "My aunt speaks French fluently.", "🗣️"),
    ]),
    ("2 · How do you do it? · làm thế nào", [
        ("carefully", "/ˈkeəfəli/", "cẩn thận", "with a lot of attention, so that nothing goes wrong", "Read the question carefully.", "🔍"),
        ("accurately", "/ˈækjərətli/", "chính xác", "exactly right, without mistakes", "She can draw maps very accurately.", "🎯"),
        ("patiently", "/ˈpeɪʃntli/", "kiên nhẫn", "calmly, when something takes a long time", "The nurse listened patiently to the old man.", "⏳"),
        ("politely", "/pəˈlaɪtli/", "lịch sự", "in a kind way that shows respect", "He asked politely for some water.", "🙏"),
        ("confidently", "/ˈkɒnfɪdəntli/", "tự tin", "in a way that shows that you are sure about yourself", "She answered all the questions confidently.", "🦁"),
        ("effectively", "/ɪˈfektɪvli/", "hiệu quả", "in a way that gives good results", "Short lessons can work very effectively.", "✅"),
    ]),
    ("3 · Skills · kỹ năng", [
        ("good at", "/ˈɡʊd ət/", "giỏi (việc gì)", "able to do something well", "My sister is good at cooking.", "🏅"),
        ("listen to", "/ˈlɪsn tə/", "lắng nghe", "give attention to a sound or a person", "I listen to music on the bus.", "🎧"),
        ("swimmer", "/ˈswɪmə/", "người bơi", "a person in the water who moves with arms and legs", "Lan is a strong swimmer.", "🏊"),
        ("practise", "/ˈpræktɪs/", "luyện tập", "do something many times to do it better", "I practise the piano every evening.", "🔁"),
    ]),
    ("4 · Does it help? · có ích không", [
        ("useful", "/ˈjuːsfl/", "hữu ích", "that helps you to do something", "This app is useful for new words.", "🧰"),
        ("useless", "/ˈjuːsləs/", "vô dụng", "that does not help at all", "This old map is useless now.", "🗑️"),
        ("mistake", "/mɪˈsteɪk/", "lỗi sai", "something that you do or say that is not right", "I made two mistakes in the test.", "❌"),
    ]),
    ("5 · Getting better · tiến bộ", [
        ("improvement", "/ɪmˈpruːvmənt/", "sự cải thiện", "a change that makes something better", "There is a big improvement in your writing.", "📈"),
        ("strength", "/streŋθ/", "điểm mạnh", "something that you do well", "His greatest strength is his patience.", "💪"),
        ("weakness", "/ˈwiːknəs/", "điểm yếu", "something that you do not do well", "Spelling is my main weakness.", "🩹"),
        ("feedback", "/ˈfiːdbæk/", "phản hồi, nhận xét", "comments that help you to do better next time", "The teacher gave me useful feedback.", "💬"),
    ]),
]

MATCH = {
    "left": ["accurately", "patiently", "politely", "confidently", "fluently", "effectively", "improvement", "strength", "weakness", "feedback"],
    "right": [
        ("a", "in a way that gives good results"),
        ("b", "something that you do not do well"),
        ("c", "in a kind way that shows respect"),
        ("d", "a change that makes something better"),
        ("e", "exactly right, without mistakes"),
        ("f", "comments that help you to do better next time"),
        ("g", "easily and well, without many stops"),
        ("h", "something that you do well"),
        ("i", "calmly, when something takes a long time"),
        ("j", "in a way that shows that you are sure about yourself"),
    ],
    "key": {"1": "e", "2": "i", "3": "c", "4": "j", "5": "g", "6": "a", "7": "d", "8": "h", "9": "b", "10": "f"},
}

SPELL = [
    ("chính xác (trạng từ)", "accurately", "L36-V1"), ("kiên nhẫn (trạng từ)", "patiently", "L36-V2"), ("lịch sự (trạng từ)", "politely", "L36-V3"),
    ("tự tin (trạng từ)", "confidently", "L36-V4"), ("trôi chảy (trạng từ)", "fluently", "L36-V5"),
    ("sự cải thiện", "improvement", ""), ("điểm mạnh", "strength", ""), ("điểm yếu", "weakness", ""), ("phản hồi, nhận xét", "feedback", ""), ("hiệu quả (trạng từ)", "effectively", ""),
]

BANK = {
    "words": ["slowly", "quickly", "carefully", "loudly", "quietly", "swimmer", "useful", "useless", "good at", "listen to"],
    "items": [
        ("Snails are not fast. They move very ", ".", "slowly"),
        ("The shop closes in five minutes. Let’s go in ", "!", "quickly"),
        ("These eggs break easily, so carry them ", ".", "carefully"),
        ("My grandfather can’t hear well, so we have to speak ", ".", "loudly"),
        ("Everyone was asleep, so I walked upstairs very ", ".", "quietly"),
        ("Hoa goes to the pool every day. She is a strong ", ".", "swimmer"),
        ("A dictionary is very ", " when you learn a language.", "useful"),
        ("This pen is ", "! It doesn’t write.", "useless"),
        ("Ask Long about your computer. He is ", " fixing things.", "good at"),
        ("I always ", " the news on the radio in the morning.", "listen to"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("Tính từ hay trạng từ? · adjective or adverb", ["Dùng khi nào", "Cách làm", "Ví dụ"], [
        ["Mô tả người, vật (trước danh từ, sau <b>be</b>)", "tính từ", "She is a [[quiet]] girl. · Her story is [[clear]]."],
        ["Mô tả hành động (<b>làm thế nào?</b>)", "tính từ + <b>-ly</b>", "She speaks [[quietly]]. · He listens [[patiently]]."],
        ["Đặc biệt", "good → <b>well</b> · fast → <b>fast</b> · hard → <b>hard</b>", "She sings [[well]]. · He works [[hard]]."],
    ], "Chính tả: easy → eas<b>ily</b>, happy → happ<b>ily</b>, careful → careful<b>ly</b>. Sau <b>look, feel, sound, smell</b> dùng tính từ: You look <b>tired</b>."),
    ("Trật tự câu · word order", ["Quy tắc", "Vị trí", "Ví dụ"], [
        ["Không chen trạng từ giữa động từ và tân ngữ", "S + V + <b>O</b> + trạng từ", "She speaks [[English fluently]]."],
        ["Thế nào → ở đâu → khi nào", "how + where + when", "We worked [[quietly in the library yesterday]]."],
        ["always, often, never …", "trước động từ thường, sau <b>be</b>", "He [[always listens]] to me. · She [[is never]] late."],
    ], "Sai: She speaks <s>fluently English</s>. Đúng: She speaks English fluently."),
    ("Cụm giới từ · prepositions", ["Mẫu", "Cụm hay gặp", "Ví dụ"], [
        ["Tính từ + giới từ", "good / bad <b>at</b> · interested <b>in</b> · afraid <b>of</b>", "She is good [[at]] maths. · I’m interested [[in]] music."],
        ["Động từ + giới từ", "listen <b>to</b> · look <b>at</b> · wait <b>for</b>", "Listen [[to]] the recording. · Wait [[for]] me!"],
        ["Sau giới từ", "động từ + <b>-ing</b>", "He is good at [[organising]] ideas. · Thank you for [[helping]] me."],
    ], "Học cả cụm, không dịch từng chữ: <b>good at</b> (không phải good in), <b>listen to</b> music (không phải listen music)."),
]
ERRORS = [
    ("She speaks very quiet.", "She speaks very quietly."),
    ("He speaks fluently English.", "He speaks English fluently."),
    ("Her story is clearly.", "Her story is clear."),
    ("My brother sings very good.", "My brother sings very well."),
    ("I listen music every day.", "I listen to music every day."),
    ("She is good at organise ideas.", "She is good at organising ideas."),
]

GP1 = [
    ("She opened the door <B>.", ["quiet", "quietly", "quieter"], "quietly", "Mô tả hành động (open) → trạng từ quietly."),
    ("Nam is a <B> driver. I feel safe with him.", ["careful", "carefully", "care"], "careful", "Trước danh từ (driver) → tính từ careful."),
    ("My brother swims very <B>.", ["good", "goodly", "well"], "well", "Trạng từ của good là well."),
    ("He speaks <B>.", ["English fluently", "fluently English", "English fluent"], "English fluently", "V + tân ngữ + trạng từ."),
    ("Are you interested <B> sport?", ["at", "in", "on"], "in", "interested in."),
    ("I’m not very good at <B>.", ["cook", "to cook", "cooking"], "cooking", "Sau giới từ dùng V-ing."),
    ("You look <B>. What happened?", ["sad", "sadly", "sadness"], "sad", "Sau look dùng tính từ."),
    ("Don’t talk so <B>! People are looking at us.", ["loud voice", "loudly", "loudness"], "loudly", "Mô tả hành động (talk) → loudly."),
]

GP1B = [
    ("He listens ", ". (patient / patiently)", "patiently", "patiently", "L36-G1"),
    ("She speaks very ", ". (quiet / quietly)", "quietly", "quietly", "L36-G2"),
    ("She is good ", " organising ideas.", "at", "at", "L36-G3"),
    ("Listen ", " the recording.", "to", "to", "L36-G4"),
    ("Her story is ", ". (clear / clearly)", "clear", "clear", "L36-G5"),
    ("She is interested in ", " English. (learn)", "learning", "learning", "L36-G6"),
    ("My sister plays the piano very ", ". (good)", "well", "well", ""),
    ("The road is wet, so please drive ", ". (careful)", "carefully", "carefully", ""),
]

GP2 = [
    ("Lan is a careful driver. → <b>Lan drives …</b>", "Lan drives carefully.", "Lan drives carefully"),
    ("Nam is a good singer. → <b>Nam sings …</b>", "Nam sings well.", "Nam sings well"),
    ("English / she / fluently / speaks → <b>đúng trật tự</b>", "She speaks English fluently.", "She speaks English fluently"),
    ("yesterday / quietly / in the library / we worked → <b>how + where + when</b>", "We worked quietly in the library yesterday.",
     "We worked quietly in the library yesterday|Yesterday we worked quietly in the library"),
    ("My brother swims very well. → <b>My brother is good …</b>", "My brother is good at swimming.", "My brother is good at swimming|My brother is very good at swimming"),
    ("I like learning languages. → <b>I am interested …</b>", "I am interested in learning languages.", "I am interested in learning languages|I'm interested in learning languages"),
]

GP3 = [
    ("Please speak more slow.", "Please speak more slowly.", "Please speak more slowly", "speak + trạng từ → slowly"),
    ("He plays very well the guitar.", "He plays the guitar very well.", "He plays the guitar very well", "V + tân ngữ + trạng từ"),
    ("The test was easily.", "The test was easy.", "The test was easy", "Sau be dùng tính từ"),
    ("I’m not good in maths.", "I’m not good at maths.", "I'm not good at maths|I am not good at maths", "good at"),
    ("She drives too fastly.", "She drives too fast.", "She drives too fast", "fast: tính từ và trạng từ giống nhau"),
    ("Thank you for help me.", "Thank you for helping me.", "Thank you for helping me", "Sau for dùng V-ing"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA36", title="How can I speak English fluently?", src="../audio/L36_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Ask a Teacher: Speaking Fluently",
    blocks=[
        dict(type="notes", title="SPEAKING ENGLISH FLUENTLY", example=("Question from:", "Aaron Ali, Sudan"), sections=[
            ("The student", [
                ("He started to learn English in ", ".", "2010"),
            ]),
            ("What is fluency?", [
                ("It means that you can speak without ", " too much.", "stopping"),
            ]),
            ("Possible problems", [
                ("You worry about ", " mistakes.", "grammar"),
                ("Your ", " slows you down.", "pronunciation"),
                ("You need more ", ".", "confidence"),
            ]),
        ]),
        dict(type="sentence", items=[
            ("Firstly, learners need to know a lot of words and ", ".", "expressions"),
            ("Secondly, they need a lot of ", " in different situations.", "practice|speaking practice|practice speaking", "practice"),
            ("Some websites can help you to find a language ", ".", "partner|partners", "partner"),
            ("", " about a topic can help you to organise your ideas.", "writing", "Writing"),
            ("It helps to tell the same ", " many times.", "story"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["since 2010", "speak without stopping too much", "making grammar mistakes", "pronunciation problems slow you down",
                                "you might need more confidence", "to know a lot of words and expressions", "a lot of practice speaking", "find a language partner",
                                "Writing can help you organize your ideas", "Tell a story many times"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB36", title="A noisy night at the movies", src="../audio/L36_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English Level 2 · Lesson 19: Movie Night",
    blocks=[
        dict(type="mcq", items=[
            ("Why does Anna call the movie theater?", ["to buy tickets", "to ask for directions", "to ask about the film"], 1),
            ("How does Pete feel about movies?", ["He likes to talk about them.", "He thinks they are boring.", "He takes them very seriously."], 2),
        ]),
        dict(type="features", title="List of people", ask="Who does each of the following things?", any=False, list=[
            ("A", "Anna"), ("B", "a person in the audience"), ("C", "Pete"), ("D", "Professor Bot"), ("E", "the security guard")], items=[
            ("explains how to ask questions politely", "D"),
            ("says that popcorn smells good", "A"),
            ("thinks that the previews are important", "C"),
            ("asks somebody to leave the theater", "E")]),
        dict(type="mcq", items=[
            ("What surprises Professor Bot at the end?", ["Pete talked more than Anna.", "Anna went home early.", "The film was very short."], 0),
        ]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["can you tell me how to get to your movie theater?", "I take movies very seriously", "indirect questions are more polite",
                                "I love the smell of popcorn", "the previews are part of the movie experience", "Would you mind coming with me?", "Pete did all of the talking"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "One Small Step at a Time"
P1 = [
    p1_syllabus(N),
    "At the end of this second meeting, the group leader quickly draws a picture of a good speaker on the board. “Keep your back straight and your feet flat on the floor,” he explains. “Relax your shoulders, put one hand on your stomach and breathe slowly before you begin.” Mai copies the picture carefully into her notebook. Next to it, she writes her topic and her weakness in small letters.",
]
# diagram: a drawn speaker with notes; {1}–{6} become the question numbers
_FIG = ('<svg viewBox="0 0 380 292" role="img" aria-label="Picture of a woman who is standing and speaking. Speech bubble: My topic for one minute, a familiar (gap). Note: My weakness, I speak too (gap) at the end of a sentence. '
        'Labels: (gap) relaxed, at the top of her arms; back (gap); one hand on your (gap), in the middle of her body; feet flat on the (gap), at the bottom." '
        'style="width:100%;max-width:600px;display:block;font-family:var(--sans);background:#fbfaf7;border:1px solid #d9d4ca;border-radius:8px">'
        '<path d="M8 274H372" stroke="#8f8a80" stroke-width="2.5"/>'
        '<path d="M124 46Q122 34 134 30Q152 20 168 32Q180 40 177 66L180 96H168L126 96H120Z" fill="#4a3728"/>'
        '<rect x="142" y="88" width="16" height="20" fill="#eebf9b"/>'
        '<path d="M124 112Q150 100 176 112L170 188H130Z" fill="#7d6cc9"/>'
        '<path d="M130 186H170L176 226H124Z" fill="#3b4a6b"/>'
        '<rect x="133" y="224" width="13" height="42" fill="#eebf9b"/><rect x="154" y="224" width="13" height="42" fill="#eebf9b"/>'
        '<ellipse cx="137" cy="268" rx="13" ry="5.5" fill="#5b4a3f"/><ellipse cx="163" cy="268" rx="13" ry="5.5" fill="#5b4a3f"/>'
        '<path d="M127 118L114 156L117 190" stroke="#6a58bb" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="117" cy="197" r="6.5" fill="#eebf9b"/>'
        '<path d="M173 118L188 148L162 160" stroke="#6a58bb" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="154" cy="162" r="6.5" fill="#eebf9b"/>'
        '<circle cx="150" cy="66" r="24" fill="#f3cdad"/><path d="M126 62Q128 40 150 41Q172 40 174 62Q160 50 150 52Q138 50 126 62Z" fill="#4a3728"/>'
        '<circle cx="142" cy="66" r="2.2" fill="#222"/><circle cx="159" cy="66" r="2.2" fill="#222"/><path d="M142 76Q151 85 160 76Z" fill="#b0392c"/>'
        '<g stroke="#6b6357" stroke-width="1.2" fill="none"><path d="M88 98L126 114"/><path d="M80 160L146 144"/><path d="M224 176L161 164"/><path d="M224 246L178 266"/></g>'
        '<g fill="#6b6357"><circle cx="126" cy="114" r="2.6"/><circle cx="146" cy="144" r="2.6"/><circle cx="161" cy="164" r="2.6"/><circle cx="178" cy="266" r="2.6"/></g>'
        '<path d="M200 10H366Q374 10 374 18V48Q374 56 366 56H214L178 76L198 52Q192 50 192 44V18Q192 10 200 10Z" fill="#fff" stroke="#6b6357" stroke-width="1.3"/>'
        '<rect x="206" y="74" width="168" height="66" rx="3" fill="#fff6cf" stroke="#d9c26a" stroke-width="1.2"/>'
        '<g font-size="13" fill="#222"><text x="202" y="29">My topic for one minute:</text><text x="202" y="47">a familiar {1} _________</text>'
        '<text x="214" y="92" font-weight="700">My weakness:</text><text x="214" y="110">I speak too {2} ________</text><text x="214" y="128">at the end of a sentence.</text>'
        '<text x="8" y="88">{3} ________</text><text x="8" y="104">relaxed</text><text x="8" y="158">back</text><text x="8" y="174">{4} ________</text>'
        '<text x="228" y="174">one hand on your</text><text x="228" y="191">{5} ________</text><text x="228" y="240">feet flat on the</text><text x="228" y="257">{6} ________</text></g></svg>')
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("At the first meeting, Mai speaks loudly and confidently.", "FALSE", "At the first meeting, she speaks very quietly …"),
        ("The group leader says that communication is important.", "TRUE", "… accuracy is useful, but communication also matters."),
        ("The group can understand Mai’s story.", "TRUE", "… yet everyone understands her story."),
        ("Mai sends her recording to the group leader.", "NOT GIVEN", "Bài chỉ nói Mai luyện tập với một đoạn ghi âm ngắn."),
        ("Mai expects to speak fluently immediately.", "FALSE", "L36-R4 · She does not expect to speak fluently immediately."),
        ("The second meeting is longer than the first one.", "NOT GIVEN", "Bài không nói hai buổi họp dài bao lâu."),
    ]),
    dict(type="diagram", title="The picture in Mai’s notebook", fig=_FIG, items=[
        ("My topic for one minute: a familiar ", "", "photograph"),
        ("I speak too ", " at the end of a sentence.", "quickly"),
        ("", " relaxed", "shoulders"),
        ("back ", "", "straight"),
        ("one hand on your ", "", "stomach"),
        ("feet flat on the ", "", "floor"),
    ]),
]

P2_TITLE = "It’s Never Too Late"
P2 = [
    ("A", "For most of his life, Mr Tam was afraid of water. When he was six, he fell into a river, and a neighbour quickly pulled him out. After that, he never went near the sea. He worked happily as a tailor for forty years. On family holidays, he simply sat on the beach and looked after everyone’s shoes."),
    ("B", "Then, last summer, his granddaughter Vy suddenly ran into the waves. She was only four, and Mr Tam couldn’t follow her. Luckily, a lifeguard brought her back safely, but Mr Tam slept badly that night. “I was completely useless,” he thought. The next morning, he walked to the city pool and asked politely about lessons."),
    ("C", "His teacher was Duc, a student of twenty. Duc was not the fastest swimmer in the city, but he was good at explaining things. He spoke slowly, listened to his students carefully and never shouted. In the first week, Mr Tam didn’t swim at all. He just put his face in the water and breathed out slowly, again and again."),
    ("D", "The improvement was not quick. Some days Mr Tam swam well, and some days he swam terribly. Once, he angrily threw his swimming cap into the bin. But Duc gave him honest feedback after every lesson, and he always started with a strength. “Your legs are very strong,” he said. “Now move your arms more gently.”"),
    ("E", "After three months, Mr Tam swam across the pool without stopping. This summer, the family went back to the same beach. Vy ran into the sea again, and this time her grandfather went in with her. Everyone on the beach heard her voice clearly: “Look! That’s my grandpa! He’s the best swimmer in the world!”"),
]
R2_BLOCKS = [
    dict(type="headings", headings=["A new job at the swimming pool", "An old fear of water", "The right person to learn from", "A bad day that changed his mind",
                                    "Why children learn quickly", "Good days and bad days", "The price of swimming lessons", "Back to the sea"],
         items=[("A", 1), ("B", 3), ("C", 2), ("D", 5), ("E", 7)]),
    dict(type="endings", endings=[("A", "went into the sea with Vy."), ("B", "swam faster than his teacher."), ("C", "practised breathing in the water."), ("D", "an accident in a river."),
                                  ("E", "he couldn’t help his granddaughter."), ("F", "talked about something good first."), ("G", "a lifeguard on the beach.")],
         items=[("Mr Tam was afraid of water because of", "D"), ("Last summer, Mr Tam felt terrible because", "E"), ("In his first week at the pool, Mr Tam only", "C"),
                ("When Duc gave feedback, he always", "F"), ("This summer, Mr Tam", "A")]),
]

# Passage 3: real facts from Wikipedia, "Louis Braille" (en.wikipedia.org, read 23/12/2026).
P3_TITLE = "Six Small Dots"
P3_SRC = "Passage 3 · adapted from Wikipedia · Louis Braille"
P3 = [
    ("A", "Louis Braille was born in 1809 in Coupvray, a small town near Paris. His father, Simon-René, made leather things for horses, and little Louis loved playing in the workshop. One day, when he was three, he was trying to make a hole in a piece of leather. The sharp tool slipped and went into his eye. A doctor treated him, but the eye became badly infected. By the age of five, Louis was completely blind in both eyes."),
    ("B", "His parents wanted him to live as normally as possible. His father made him walking sticks, and Louis learned to find his way around the town. In 1819, when he was ten, he went to the Royal Institute for Blind Youth in Paris. It was one of the first schools of its kind in the world. Its founder, Valentin Haüy, printed books with raised letters. The students could read them with their fingers, but only very slowly, and the books were heavy and expensive. To help Louis with his writing, his father made an alphabet from pieces of thick leather. With it, the boy could slowly write letters to his family."),
    ("C", "In 1821, Louis learned about a very different idea. A man called Charles Barbier wrote to the school about his code of raised dots. Each sign had up to twelve dots, and people could read them with their fingers. Louis was interested in using this idea, but he wanted a simpler system. He worked on it patiently, and he cut the number of dots from twelve to six. Now a finger could read a letter with a single touch. In 1829, when he was only twenty, he published his first book about the system. He was also a good musician and played the organ in churches all over France, so he added signs for music, too."),
    ("D", "Louis became a teacher at the school, but not everybody accepted his dots easily. The principal, Alexandre-René Pignier, supported him and allowed teachers to use the system. However, in 1840, a younger teacher, Pierre-Armand Dufau, pushed Pignier out of his job. Dufau was strongly against teaching braille, and the system only came back to the school in 1844. Louis was often ill, and he died in 1852, two days after his forty-third birthday."),
    ("E", "Two years later, the school finally chose braille, because its blind students asked for it so strongly. At first, the system spread slowly outside France. But in 1873, at a large meeting of teachers from all over Europe, Dr Thomas Armitage spoke for it, and after that more and more countries started to use it. Today, people all over the world read and write with six small dots, and there is braille for computers, too. Louis never saw this success. His story shows us clearly that a good idea does not always win immediately. Sometimes it needs a few patient people."),
]
R3_BLOCKS = [
    dict(type="features", title="List of people", who="person", whos="people", any=False, list=[
        ("A", "Thomas Armitage"), ("B", "Charles Barbier"), ("C", "Simon-René Braille"), ("D", "Pierre-Armand Dufau"), ("E", "Valentin Haüy"), ("F", "Alexandre-René Pignier")], items=[
        ("made an alphabet from leather", "C"),
        ("lost his job at the school", "F"),
        ("printed books with raised letters", "E"),
        ("spoke for the system at an international meeting", "A"),
        ("was against teaching the new system", "D"),
    ]),
    dict(type="mcq", items=[
        ("What happened to Louis when he was three?", ["He had an accident with a tool.", "He got lost in the town.", "He fell from a horse."], 0),
        ("What was one problem with the school’s first books?", ["There were too many dots.", "They were only about music.", "The students read them very slowly."], 2),
        ("How was Louis’s system different from Barbier’s code?", ["It used raised letters.", "It had only six dots.", "It needed a special machine."], 1),
        ("When did the school finally choose braille?", ["when Louis became a teacher", "in the year of his first book", "after Louis’s death"], 2),
    ]),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Speaking practice (100–120 words)', h='Task 1 · How long did the students speak English?',
    task=task_text('The line graph below shows how many minutes a day two groups of students spoke English during a six-week course.', words="100–120"),
    chart=dict(kind='line', title='Minutes of spoken English a day during a six-week course', unit='Average number of minutes a day', what='minutes',
               cats=['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5', 'Week 6'],
               series=[('With a partner', [5, 10, 15, 20, 25, 30]), ('Without a partner', [5, 5, 10, 10, 5, 5])], max=30, step=5),
    outline=[
        ('Introduction', 'One sentence: what does the line graph show? Say <b>who</b> and <b>when</b>.', 'What does the graph measure? Which two groups?',
         ['The line graph shows how many minutes a day', 'two groups of students', 'during a six-week course']),
        ('Overview', 'Start with <b>Overall, …</b> Use <b>improved quickly</b> and <b>changed very little</b>. No numbers here.', 'Which line goes up all the time? Which line changes very little?',
         ['Overall, …', 'the students with a partner', 'spoke more and more', 'while … changed very little']),
        ('Details 1<br>With a partner', 'Follow the first line from week 1 to week 6. Use <b>rose + adverb</b>.', 'What was the figure in week 1? In week 6?',
         ['In week 1, both groups spoke for …', 'rose steadily', 'by five minutes every week', 'and reached 30 minutes']),
        ('Details 2<br>Without a partner', 'Start with <b>In contrast, …</b> Use <b>rose slightly / stayed the same / fell back</b>.', 'When did the figure stay the same? When did it fall?',
         ['In contrast, …', 'rose slightly to 10 minutes', 'stayed the same in week 4', 'fell back to']),
    ],
    model=[
        'The line graph shows how many minutes a day two groups of students spoke English during a six-week course.',
        'Overall, the students with a partner spoke more and more, while the figure for the students without a partner changed very little.',
        'In week 1, both groups spoke for only five minutes a day. After that, the figure for the students with a partner rose steadily by five minutes every week and reached 30 minutes in week 6.',
        'In contrast, the students without a partner made little progress. Their figure rose slightly to 10 minutes in week 3 and stayed the same in week 4. Then it fell back to five minutes in week 5 and did not change again.',
    ], secs=1200, mn=100, mx=120, extra=[1, 2, 3, 4, 5, 6],
)
W2 = dict(
    sub='Task 2 · Learning with an app (180–220 words)', h='Task 2 · Language apps or language classes?',
    task=('Many people now learn a foreign language with an app on their phone instead of going to a class.<br>'
          '<b>Do the advantages of this outweigh the disadvantages?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then say which side is stronger. Use the word <b>outweigh</b>.', 'Are there more good points or more bad points?',
         ['Today, many people learn … with …', 'This has some disadvantages, but …', 'the advantages outweigh them']),
        ('Advantages', 'Give two advantages + examples. Use adverbs: quietly, patiently, regularly.', 'How do apps help learners?',
         ['There are two main advantages', 'Firstly, … cheap and convenient', 'Secondly, … at the right speed', 'For example, …']),
        ('Disadvantages', 'Give one or two disadvantages. Then say why they are not so serious (<b>However, …</b>).', 'What can’t an app do? How can learners solve this?',
         ['On the other hand, …', 'can’t explain a mistake clearly', 'can’t give personal feedback', 'However, this problem is easy to solve']),
        ('Conclusion', 'Repeat your opinion. Use <b>outweigh</b> again. No new ideas.', 'What is my final answer?',
         ['In conclusion, …', 'can’t replace a good teacher completely', 'the advantages … outweigh the disadvantages']),
    ],
    model=[
        'Today, many people learn a language with an app on their phone instead of going to a class. This has some disadvantages, but I think that the advantages outweigh them.',
        'There are two main advantages. Firstly, apps are cheap and convenient. People can practise quietly on the bus or at home, and they don’t have to travel to a school. My mother, for example, learns ten Korean words every evening after dinner. Secondly, everyone can learn at the right speed. Some students learn quickly, and others need more time. An app waits patiently and repeats a word many times.',
        'On the other hand, there are some disadvantages. An app can’t always explain a mistake clearly, and it can’t give personal feedback. Learners might also feel nervous when they meet a real person. My cousin used an app for a year. He could read English well, but he spoke very slowly and quietly. However, this problem is easy to solve. Learners can join a conversation group once a week and practise there.',
        'In conclusion, an app can’t replace a good teacher completely, but it helps people to practise regularly and cheaply. For this reason, I believe that the advantages of learning with an app outweigh the disadvantages.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("minutes a day", "số phút mỗi ngày"), ("during a six-week course", "trong khóa học sáu tuần"), ("with / without a partner", "có / không có bạn luyện"), ("rose steadily", "tăng đều đặn"),
              ("rose slightly", "tăng nhẹ"), ("fell back to", "giảm trở lại mức"), ("stayed the same", "giữ nguyên"), ("changed very little", "thay đổi rất ít"),
              ("make progress", "tiến bộ"), ("more and more", "ngày càng nhiều")],
    t1_gram=[("S + rose / fell + <b>adverb</b>", "Nói tăng, giảm thế nào", "The number of members rose slowly in spring."),
             ("adverbs: <b>slightly · steadily · quickly</b>", "nhẹ · đều · nhanh", "The price of petrol fell quickly in June."),
             ("S + rose / fell + <b>by</b> + số", "Nói mức thay đổi", "The figure fell by ten every month.")],
    t1_err=("The number rose slow in May.", "The number rose slowly in May.", "Động từ rose đi với trạng từ slowly."),
    t2_words=[("outweigh the disadvantages", "vượt trội hơn nhược điểm"), ("cheap and convenient", "rẻ và tiện lợi"), ("learn at the right speed", "học đúng tốc độ của mình"),
              ("practise regularly", "luyện tập đều đặn"), ("repeat a word many times", "lặp lại từ nhiều lần"), ("personal feedback", "nhận xét riêng cho từng người"),
              ("feel nervous", "thấy lo lắng"), ("a conversation group", "nhóm luyện nói"), ("replace a good teacher", "thay thế giáo viên giỏi"), ("easy to solve", "dễ giải quyết")],
    t2_gram=[("S + V + O + <b>adverb</b>", "Nói rõ cách làm", "A good coach explains every exercise clearly."),
             ("be <b>good at / interested in</b> + V-ing", "Nói về khả năng, sở thích", "Young children are good at copying new sounds."),
             ("S + <b>often / always / never</b> + V", "Nói mức độ thường xuyên", "Busy parents often forget to rest.")],
    t2_err=("Children learn quickly new words.", "Children learn new words quickly.", "Trạng từ đứng sau tân ngữ (new words)."),
)

# ---------------- speaking ----------------
SP1 = [
    ('What are you good at?', '· bạn giỏi việc gì', 'I’m good at … . I can … quickly / well.',
     ['I’m good at drawing.', 'I can draw faces', 'quickly', 'and quite accurately.'], "I’m good at drawing. I can draw faces quickly and quite accurately, so my friends often ask me to make birthday cards for them."),
    ('Do you usually speak quickly or slowly?', '· bạn thường nói nhanh hay chậm', 'I usually speak … , especially when … . In English, …',
     ['I usually speak quickly,', 'especially when', 'I’m excited.', 'In English, I speak slowly.'], "I usually speak quickly, especially when I’m excited. In English, I speak more slowly, because I want people to understand me clearly."),
    ('How do you practise your English?', '· bạn luyện tiếng Anh thế nào', 'I listen to … every … , and I … at the weekend.',
     ['I listen to', 'a short recording', 'every evening', 'and repeat it quietly.'], "I listen to a short recording every evening and repeat it quietly. At the weekend, I practise speaking with my cousin for thirty minutes."),
    ('Do you do your homework carefully?', '· bạn có làm bài tập cẩn thận không', 'Yes, I usually … , because … . / Not always, because …',
     ['Yes, I usually', 'read the questions', 'very carefully,', 'because I hate small mistakes.'], "Yes, I usually read the questions very carefully, because I hate small mistakes. But when I’m tired, I sometimes write too quickly and forget something."),
    ('What is one thing that you do badly?', '· việc gì bạn làm chưa tốt', 'I … very badly! When I … , …',
     ['I sing very badly!', 'When I sing', 'in the shower,', 'my brother closes the door.'], "I sing very badly! When I sing in the shower, my brother quickly closes the door. But I’m interested in music, and I listen to it every day."),
]
CUE = dict(
    h='Part 2 · Describe a skill that you can teach to other people',
    card='Describe a skill that you can teach to other people.',
    points=['what the skill is', 'how you learned it', 'what steps people need to follow'],
    explain='and explain why this skill is useful.',
    lines=[
        ('What it is', '· kỹ năng gì', 'I’d like to talk about … . I’m good at …',
         ['I’d like to talk about', 'making spring rolls.', 'I’m good at cooking,', 'and my cousins love them.'], 'I’d like to talk about making spring rolls, because I’m quite good at cooking them.'),
        ('How you learned it', '· bạn học thế nào', '… taught me when I was … . He / She … patiently.',
         ['My grandmother taught me', 'when I was ten.', 'She showed me every step', 'slowly and patiently.'], 'My grandmother taught me when I was ten. She showed me every step slowly and patiently.'),
        ('The steps', '· các bước', 'First, … carefully. Then … . Finally, …',
         ['First, cut the vegetables.', 'Then mix everything carefully.', 'After that, roll the paper.', 'Finally, fry them gently.'], 'First, cut the vegetables into small pieces. Then mix everything carefully, roll the paper and fry the rolls gently.'),
        ('Why it is useful', '· vì sao hữu ích', 'It is useful because … , and …',
         ['It is useful', 'because cooking at home', 'is cheaper than eating out,', 'and good food brings people together.'], 'It is useful because cooking at home is cheaper than eating out, and good food brings people together.'),
    ],
    model='I’d like to talk about a skill that I can teach to other people: making spring rolls. My grandmother taught me when I was ten. She showed me every step slowly, and she waited patiently when I made mistakes. My first spring rolls were terrible! Now I can make them quickly, and my cousins often ask me for a lesson. There are five steps. First, cut the vegetables and the meat into very small pieces. Second, mix them carefully with an egg and some pepper. Third, put a little of the mixture on the rice paper. Next, roll the paper gently, because it breaks easily. Finally, fry the rolls slowly in hot oil. This skill is useful for two reasons. Cooking at home is much cheaper than eating out, and good food brings people together. When my family has a party, everybody works in the kitchen, and we talk and laugh loudly. I’m not good at many things, but I’m really proud of my spring rolls.',
)
SP3 = [
    ('Is it better to learn a skill from a teacher or by yourself?', '· học kỹ năng từ giáo viên hay tự học tốt hơn', 'I think it is better to … , because … . For example, …',
     ['I think it is better', 'to start with a teacher,', 'because a teacher', 'can see your mistakes quickly.'], "I think it is better to start with a teacher, because a teacher can see your mistakes quickly and explain them clearly. For example, my brother learned to swim from videos, and he moved his legs the wrong way for months. After that, you can practise by yourself and improve at your own speed."),
    ('Why do some people stop learning a new skill so quickly?', '· vì sao nhiều người bỏ học kỹ năng mới sớm', 'I think many people want to … . They … , but …',
     ['I think many people', 'want to see results', 'immediately,', 'but skills grow slowly.'], "I think many people want to see results immediately. They work hard for two weeks, but they improve slowly, so they feel bad and stop. Other people are just too busy. In my opinion, a small goal can help. For example, ten minutes of guitar every day is better than three hours on Sunday."),
    ('How can feedback help people to improve?', '· phản hồi giúp người ta tiến bộ thế nào', 'Good feedback shows you … . For example, … . However, …',
     ['Good feedback', 'shows you your strengths', 'and your weaknesses,', 'so you know the next step.'], "Good feedback shows you what you do well and what you do badly. For example, my English teacher always starts with a strength, and then she politely talks about one weakness. That way, I listen to her carefully. However, rude feedback can hurt people, so we should always choose our words with care."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("Could you speak more <B>, please? I’m a beginner, and I can’t follow you.", ["slowly", "quickly", "angrily", "quietly"]),
    ("The bus leaves in two minutes, so we have to walk <B>!", ["quickly", "slowly", "quietly", "patiently"]),
    ("These glasses break easily, so please carry them <B>.", ["carefully", "loudly", "fluently", "angrily"]),
    ("The music was playing so <B> that we couldn’t hear each other.", ["loudly", "quietly", "slowly", "politely"]),
    ("The baby has just fallen asleep, so please close the door <B>.", ["quietly", "loudly", "fluently", "angrily"]),
    ("My cousin is a very good <B>. She goes to the pool every morning and has won three races.", ["swimmer", "driver", "singer", "teacher"]),
    ("This app is really <B>. It tells me when my bus is coming, so I never wait in the rain.", ["useful", "useless", "awful", "dangerous"]),
    ("This umbrella is <B>! It’s broken, and I’m completely wet.", ["useless", "useful", "reliable", "affordable"]),
    ("Ask Nam about your computer. He’s very <B> fixing things.", ["good at", "bad at", "afraid of", "tired of"]),
    ("When I cook, I always <B> music on my headphones.", ["listen to", "look at", "wait for", "talk to"]),
    ("You have to measure this medicine <B>. The baby needs five millilitres, not six!", ["accurately", "loudly", "politely", "fluently"], None, "V1"),
    ("The bus was an hour late, but the children waited <B>. Nobody cried or complained.", ["patiently", "angrily", "loudly", "fluently"], None, "V2"),
    ("“Excuse me, could you help me, please?” the boy asked <B>.", ["politely", "rudely", "angrily", "accurately"], None, "V3"),
    ("She wasn’t nervous at all. She stood up, smiled and spoke <B> in front of two hundred people.", ["confidently", "nervously", "sleepily", "angrily"], None, "V4"),
    ("My aunt lived in Japan for ten years, so she speaks Japanese <B>.", ["fluently", "badly", "heavily", "uselessly"], None, "V5"),
    ("I used to study all night and forget everything. Now I study more <B>: thirty minutes a day, with a clear plan.", ["effectively", "lazily", "noisily", "nervously"]),
    ("In May, Hoa got five out of ten in the test. In June, she got nine. That’s a big <B>!", ["improvement", "mistake", "weakness", "disadvantage"]),
    ("Nobody in the team runs faster than Long. Speed is his greatest <B>.", ["strength", "weakness", "mistake", "problem"]),
    ("I’m good at reading and writing, but speaking is my <B>. I always forget the words.", ["weakness", "strength", "advantage", "improvement"]),
    ("After my talk, the teacher gave me some <B>: “Great ideas! Next time, look at the class more.”", ["feedback", "homework", "permission", "medicine"]),
]
TEST_G = [
    ("My grandmother always listens <B>. She never stops me when I’m telling a story.", ["patiently", "patient", "patience", "more patient"], "mô tả hành động listens → trạng từ patiently", "G1"),
    ("She speaks so <B> that nobody can hear her.", ["quietly", "quiet", "quieter", "quietest"], "mô tả hành động speaks → quietly", "G2"),
    ("Lan is good <B> organising parties. Everyone loves them.", ["at", "in", "for", "on"], "good at + V-ing", "G3"),
    ("Listen <B> the recording and write down the missing words.", ["to", "at", "on", "with"], "listen to", "G4"),
    ("Everyone understood your story, because it was very <B>.", ["clear", "clearly", "clearest", "more clearly"], "sau be dùng tính từ: clear", "G5"),
    ("My grandfather is interested in <B> English. His first class is next week.", ["learning", "learn", "to learn", "learns"], "sau giới từ in dùng V-ing", "G6"),
    ("My father lived in London for years, so he speaks <B>.", ["English very well", "very well English", "English very good", "very good English well"], "V + tân ngữ + trạng từ (very well)"),
    ("Be careful! You’re driving too <B>.", ["fast", "fastly", "faster", "fastest"], "trạng từ của fast là fast"),
    ("Our team played really <B> yesterday. We won five–nil!", ["well", "good", "goodly", "nice"], "trạng từ của good là well"),
    ("My brother <B> late for work. He gets up at five o’clock every day.", ["is never", "never be", "not is", "never does"], "trạng từ tần suất đứng sau be"),
    ("I <B> my homework before I give it to the teacher.", ["always check", "check always", "am always check", "always checks"], "always đứng trước động từ thường"),
    ("Mmm! This soup smells <B>. Can I try some?", ["good", "well", "goodly", "nicely"], "sau smell dùng tính từ: good"),
    ("She’s very tired, because she worked <B> all week.", ["hard", "hardly", "hardest", "more hard"], "trạng từ của hard là hard (hardly = hầu như không)"),
    ("I’m waiting <B> my brother. His train arrives in ten minutes.", ["for", "to", "at", "on"], "wait for"),
    ("Are you afraid <B> spiders? — Yes! I run away when I see one.", ["of", "from", "at", "with"], "afraid of"),
    ("Thank you for <B> me with the housework.", ["helping", "help", "to help", "helped"], "sau giới từ for dùng V-ing"),
    ("The children opened their presents <B>. They were smiling and laughing.", ["happily", "happy", "happyly", "happiness"], "happy → happily (y → i)"),
    ("Look <B> this photo of my dog! Isn’t he funny?", ["at", "to", "in", "on"], "look at"),
    ("It was an <B> exercise. I finished it in two minutes.", ["easy", "easily", "easiness", "more easily"], "trước danh từ dùng tính từ: easy"),
    ("We <B>.", ["had lunch quickly in the canteen", "had quickly lunch in the canteen", "quickly in the canteen had lunch", "in the canteen had quickly lunch"], "S + V + O + how + where"),
]
