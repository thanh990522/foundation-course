# -*- coding: utf-8 -*-
"""Lesson 41 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 41.
Listening: VOA Learning English "Let's Learn English Level 2", Lesson 2 "The Interview" (voa/41_p1.txt, full episode) and
Lesson 3 "He Said - She Said" (voa/41_p2.txt, full episode).
Passage 3: Wikipedia, "Samuel Morse", "Alfred Vail", "Morse code", "Baltimore–Washington telegraph line", "Telegraphy" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening form completion + short answers · multiple choice + matching (people);
Reading TFNG + sentence completion · matching information + summary with a word list · Yes/No/Not Given + multiple choice;
Writing Task 1 pie chart and table · Task 2 opinion."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 41
LESSON = dict(
    num="41", file="Lesson41_What_Did_She_Say.html",
    title="What Did She Say?", h1="What did she say?", h1sub="She told us to come early to arrange the chairs.",
    src="Lesson 41 · A1 → A2 · V48, V42, V44 · G49, G52, G53", icons="💬📢✉️⏰🙏📋",
    nav_vocab="💬", prev="40", vocab_tag="Messages · instructions · requests · 20 words + extras",
    vocab_title="Passing on messages and instructions · 20 lesson words + extras",
    grammar_tag="She said that … · She told me to … · We come early to …",
    g1_label="said, told or to?", g1_title="1 · say / tell · ask someone to · to + V",
    sp1_label="Part 1 · talking and messages", sp1_h3="Part 1 · Interview: talking, messages and requests", main="#a03a78",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 40 ----------------
WARMUP = [
    ("This magazine <B> by a team of students.", ["produces", "is produced", "is producing"], "is produced", "Bị động hiện tại đơn: is + V3."),
    ("These photos <B> last weekend in Hue.", ["are taken", "took", "were taken"], "were taken", "last weekend, số nhiều → were + V3."),
    ("The song was written <B> my cousin.", ["by", "from", "to"], "by", "Nói ai làm: by + người."),
    ("<B> these cakes made in this shop?", ["Do", "Are", "Is"], "Are", "Câu hỏi bị động, số nhiều → Are … V3?"),
    ("The news <B> on this channel every hour.", ["is shown", "are shown", "shows"], "is shown", "news không đếm được → is + V3."),
    ("Your room is being <B>. Please wait ten minutes.", ["cleaning", "clean", "cleaned"], "cleaned", "is being + V3 = đang được làm."),
    ("The <B> checked my article and corrected two mistakes.", ["audience", "editor", "headline"], "editor", "editor = biên tập viên."),
    ("Is that story true? What’s your <B>?", ["source", "advertisement", "channel"], "source", "source = nguồn tin."),
    ("I read the <B> in big letters, but I didn’t read the article.", ["interview", "website", "headline"], "headline", "headline = tiêu đề báo."),
    ("The Sun is a star. That’s a <B>.", ["fact", "programme", "report"], "fact", "fact = sự thật."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Speaking verbs · các động từ “nói”", [
        ("say", "/seɪ/", "nói (điều gì)", "use words: “…”", "“Good morning,” she said.", "🗣️"),
        ("tell", "/tel/", "bảo; kể cho (ai)", "give someone information with words", "She told me about her trip.", "👂"),
        ("ask", "/ɑːsk/", "hỏi; nhờ", "say a question, or say that you want help", "I asked him to close the door.", "❓"),
        ("speak", "/spiːk/", "nói (ngôn ngữ, với ai)", "use your voice, or use a language", "Can I speak to Mr Nam, please?", "🎙️"),
        ("talk", "/tɔːk/", "nói chuyện", "have a conversation with someone", "We talked for two hours.", "💬"),
    ]),
    ("2 · Giving information · báo tin", [
        ("message", "/ˈmesɪdʒ/", "tin nhắn; lời nhắn", "a short piece of information that you send or leave for someone", "I left a message on her phone.", "✉️"),
        ("announcement", "/əˈnaʊnsmənt/", "thông báo", "important information for a lot of people", "We heard an announcement about the late train.", "📢"),
        ("inform", "/ɪnˈfɔːm/", "thông báo cho", "tell someone some facts in a formal way", "Please inform us if you can’t come.", "📌"),
        ("explain", "/ɪkˈspleɪn/", "giải thích", "make something easy to understand", "The teacher explained the rules again.", "💡"),
        ("repeat", "/rɪˈpiːt/", "nhắc lại", "say or do something again", "Could you repeat the address, please?", "🔁"),
        ("clarify", "/ˈklærəfaɪ/", "làm rõ", "give more details, because something isn’t clear", "I asked her to clarify the time.", "🔍"),
    ]),
    ("3 · Orders and requests · dặn dò và yêu cầu", [
        ("instruction", "/ɪnˈstrʌkʃn/", "chỉ dẫn", "words that tell you what to do or how to do it", "Read the instructions before you start.", "📋"),
        ("request", "/rɪˈkwest/", "yêu cầu", "a polite question when you want something", "The hotel said yes to our request for a quiet room.", "🙏"),
        ("permission", "/pəˈmɪʃn/", "sự cho phép", "a “yes” from someone, so you can do something", "You need permission to leave early.", "✅"),
        ("remind", "/rɪˈmaɪnd/", "nhắc nhở", "help someone to remember something", "Remind me to call my mum.", "⏰"),
    ]),
    ("4 · Meetings and plans · cuộc gặp và kế hoạch", [
        ("invite", "/ɪnˈvaɪt/", "mời", "ask someone to come to a party, a meeting or your home", "They invited us to dinner.", "💌"),
        ("arrange", "/əˈreɪndʒ/", "sắp xếp", "plan something, or put things in order", "We arranged the chairs in a circle.", "🪑"),
        ("bring", "/brɪŋ/", "mang đến", "come to a place with something", "Please bring a notebook to the meeting.", "🎒"),
        ("come back", "/ˌkʌm ˈbæk/", "quay lại", "return to a place", "She’s out. Can you come back later?", "🔙"),
        ("guest", "/ɡest/", "khách", "a person who you invite to your home or to an event", "Our guest is a famous writer.", "🧑‍💼"),
    ]),
    ("5 · Being polite · lịch sự", [
        ("apologise", "/əˈpɒlədʒaɪz/", "xin lỗi", "say that you are sorry", "He apologised to his teacher.", "😔"),
        ("reply", "/rɪˈplaɪ/", "trả lời", "answer a message or a question", "She replied to my email in ten minutes.", "↩️"),
        ("polite", "/pəˈlaɪt/", "lịch sự", "nice and respectful to other people", "It’s polite to say “please”.", "🙂"),
    ]),
]

MATCH = {
    "left": ["announcement", "remind", "explain", "request", "permission", "apologise", "arrange", "inform", "repeat", "clarify"],
    "right": [
        ("a", "say that you are sorry"),
        ("b", "a polite question when you want something"),
        ("c", "say or do something again"),
        ("d", "important information for a lot of people"),
        ("e", "give more details, because something isn’t clear"),
        ("f", "make something easy to understand"),
        ("g", "a “yes” from someone, so you can do something"),
        ("h", "plan something, or put things in order"),
        ("i", "help someone to remember something"),
        ("j", "tell someone some facts in a formal way"),
    ],
    "key": {"1": "d", "2": "i", "3": "f", "4": "b", "5": "g", "6": "a", "7": "h", "8": "j", "9": "c", "10": "e"},
}

SPELL = [
    ("thông báo (danh từ)", "announcement", "L41-V1"), ("nhắc nhở", "remind", "L41-V2"), ("giải thích", "explain", "L41-V3"),
    ("yêu cầu (danh từ)", "request", "L41-V4"), ("sự cho phép", "permission", "L41-V5"),
    ("xin lỗi", "apologise|apologize", ""), ("sắp xếp", "arrange", ""), ("nhắc lại", "repeat", ""), ("tin nhắn; lời nhắn", "message", ""), ("chỉ dẫn", "instruction", ""),
]

BANK = {
    "words": ["say", "tell", "ask", "speak", "talk", "message", "instruction", "invite", "bring", "come back"],
    "items": [
        ("How do you ", " “hello” in French?", "say"),
        ("Can you ", " me the time, please?", "tell"),
        ("If you don’t understand, ", " the teacher for help.", "ask"),
        ("My cousin can ", " four languages.", "speak"),
        ("Don’t ", " with your mouth full!", "talk"),
        ("She isn’t here at the moment. Can I take a ", "?", "message"),
        ("The first ", " on the box is: “Wash your hands.”", "instruction"),
        ("We’d like to ", " all our neighbours to the party.", "invite"),
        ("There’s no café here, so please ", " your own lunch.", "bring"),
        ("The shop is closed now, but you can ", " tomorrow morning.", "come back"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("say và tell: kể lại lời nói", ["Mẫu", "Lưu ý", "Ví dụ"], [
        ["<b>say</b> (that) + câu", "không có người nghe ngay sau say", "Lan [[says that]] she is available."],
        ["<b>tell</b> + người + (that) + câu", "luôn có người nghe", "I [[tell the teacher that]] Minh cannot come."],
        ["<b>said / told</b> … + quá khứ", "kể lại điều đã nói", "She [[said that she was]] tired."],
    ], "say something <b>to</b> someone · tell someone <b>about</b> something. Không nói: <s>She said me</s> → She <b>told</b> me."),
    ("tell / ask + người + to + V: dặn và nhờ", ["Mẫu", "Dùng khi", "Ví dụ"], [
        ["<b>tell</b> + người + <b>to</b> + V", "dặn, ra lệnh", "She [[told me to ask]] everyone."],
        ["<b>ask</b> + người + <b>to</b> + V", "nhờ lịch sự", "She [[asked us to bring]] notebooks."],
        ["… + người + <b>not to</b> + V", "dặn đừng làm", "They [[told us not to be]] late."],
    ], "Sau động từ dùng tân ngữ: me, him, her, us, them. Cũng dùng với <b>want</b>, <b>remind</b>, <b>invite</b>: I want you <b>to come</b>."),
    ("to + V: để làm gì", ["Mẫu", "Dùng khi", "Ví dụ"], [
        ["câu + <b>to</b> + V", "nói mục đích", "We arrive early [[to arrange]] the chairs."],
        ["câu + <b>so</b> + S + <b>can</b> + V", "để ai đó có thể …", "Bring notebooks [[so we can record]] ideas."],
        ["<b>Why</b> …? — <b>To</b> + V", "câu trả lời ngắn", "Why did you call? — [[To ask]] for help."],
    ], "Không dùng <b>for</b> trước động từ: <s>for arrange</s>, <s>for to arrange</s> → <b>to arrange</b>."),
]
ERRORS = [
    ("She said me that she was tired.", "She told me that she was tired."),
    ("He told that he was busy.", "He said that he was busy."),
    ("I asked him close the door.", "I asked him to close the door."),
    ("The teacher told we to be quiet.", "The teacher told us to be quiet."),
    ("I went to the shop for buy some milk.", "I went to the shop to buy some milk."),
    ("My coach told me don’t be late.", "My coach told me not to be late."),
]

GP1 = [
    ("Nam <B> that he was hungry.", ["told", "said", "asked"], "said", "Không có người nghe ngay sau → said."),
    ("My mother <B> me to wash the dishes.", ["said", "talked", "told"], "told", "told + me + to V."),
    ("I went to the station <B> my aunt.", ["to meet", "for meet", "meeting"], "to meet", "Mục đích: to + V."),
    ("She asked <B> to wait outside.", ["we", "us", "our"], "us", "Sau ask dùng tân ngữ: us."),
    ("The doctor told him <B> too much coffee.", ["don’t drink", "not drink", "not to drink"], "not to drink", "Dặn đừng làm: not to + V."),
    ("Did you <B> goodbye to your grandmother?", ["say", "tell", "speak"], "say", "say goodbye to someone."),
    ("Can you tell me <B> your new school?", ["for", "about", "to"], "about", "tell someone about something."),
    ("Why did you turn on the light? — <B> my book.", ["To read", "For read", "Read"], "To read", "Trả lời Why? bằng To + V."),
]

GP1B = [
    ("She told me ", " ask everyone.", "to", "to", "L41-G1"),
    ("She asked ", " to bring notebooks. (we / us)", "us", "us", "L41-G2"),
    ("Lan ", " that she was available. (said / told)", "said", "said", "L41-G3"),
    ("I ", " the teacher about Minh. (said / told)", "told", "told", "L41-G4"),
    ("We arrive early ", " arrange the chairs.", "to|in order to|so as to", "to", "L41-G5"),
    ("Please remind him ", " come on time.", "to", "to", "L41-G6"),
    ("They told us ", " to touch the paintings. (no / not)", "not", "not", ""),
    ("My aunt ", " us to stay for dinner. (invite)", "invited|invites", "invited", ""),
]

GP2 = [
    ("“I’m tired,” she said. → <b>She said that …</b>", "She said that she was tired.", "She said that she was tired|She said she was tired|She said that she is tired"),
    ("“Close the window, please,” he said to me. → <b>He asked me …</b>", "He asked me to close the window.", "He asked me to close the window"),
    ("“Don’t run,” the teacher said to us. → <b>The teacher told us …</b>", "The teacher told us not to run.", "The teacher told us not to run"),
    ("I went to the market because I wanted to buy some fish. → <b>I went to the market to …</b>", "I went to the market to buy some fish.", "I went to the market to buy some fish"),
    ("Lan said to me that the shop was closed. → <b>Lan told …</b>", "Lan told me that the shop was closed.", "Lan told me that the shop was closed|Lan told me the shop was closed"),
    ("Can you help me? I’d like that. → <b>I want you …</b>", "I want you to help me.", "I want you to help me"),
]

GP3 = [
    ("My father said me to be careful.", "My father told me to be careful.", "My father told me to be careful", "tell + người + to V"),
    ("I phoned the hotel for book a room.", "I phoned the hotel to book a room.", "I phoned the hotel to book a room", "mục đích: to + V"),
    ("She asked me that I open the door.", "She asked me to open the door.", "She asked me to open the door", "ask + người + to V"),
    ("He told he was from Canada.", "He said he was from Canada.", "He said he was from Canada|He said that he was from Canada|He told me he was from Canada|He told me that he was from Canada|He told us he was from Canada|He told us that he was from Canada", "told phải có người nghe; không có thì dùng said"),
    ("Please remind to me to call Lan.", "Please remind me to call Lan.", "Please remind me to call Lan", "remind + người, không có to ở giữa"),
    ("I want that you come with me.", "I want you to come with me.", "I want you to come with me", "want + người + to V"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA41", title="The interview", src="../audio/L41_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English Level 2, Lesson 2: The Interview",
    blocks=[
        dict(type="form", title="THE STUDIO · NEW JOB FOR ANNA AND A PARTNER", example=("Boss", "Ms. Weaver"), rows=[
            ("What Anna is good at", "asking ", "", "questions"),
            ("Anna’s new job", "hosting and ", "", "reporting"),
            ("Her partner", "must be very ", " from Anna", "different"),
            ("Kind of programme", "a ", " show", "talk"),
            ("Time of Pete’s interview", "tomorrow at ", " a.m.", "10|ten"),
        ]),
        dict(type="short", items=[
            ("How does Ms. Weaver want Pete to be in the interview?", "honest|completely honest", "honest"),
            ("What do people sometimes do too much, in Pete’s opinion?", "talk|they talk|people talk", "talk"),
            ("What did Pete write last year?", "a book|book|one book", "a book"),
            ("How long did Pete stay in the cabin?", "two months|2 months|for two months|for 2 months", "two months"),
            ("Which word did Ms. Weaver use to describe Pete?", "grumpy", "grumpy"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["you're good at asking questions", "go back to hosting and reporting", "very \"different\" from you", "to host a talk show", "tomorrow morning at 10 am",
                                "completely honest", "people talk too much", "wrote a book", "the best two months of my life", "she said I was grumpy"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB41", title="He said, she said", src="../audio/L41_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English Level 2, Lesson 3: He Said – She Said",
    blocks=[
        dict(type="mcq", items=[
            ("How late are Anna and Pete for their meeting?", ["eight minutes", "fifteen minutes", "forty-three minutes"], 2),
            ("Why did Anna and Pete want to meet at eight o’clock?", ["to travel to work together", "to have breakfast together", "to buy food for the birds"], 0),
            ("What did Anna do when they were late?", ["She took a taxi.", "She left a message.", "She sent Pete a photo."], 1),
        ]),
        dict(type="features", ask="Who does each of the following things?", title="People", list=[("A", "Anna"), ("B", "Pete"), ("C", "Kelly")], any=True, items=[
            ("didn’t get a message", "C"), ("always walks to work", "B"), ("gave names to some birds", "A"), ("has an idea for the name of the show", "C")]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["exactly 43 minutes late", "to come to work together", "I left you a message", "I didn’t get that message", "I always walk to work",
                                "She had named them after characters from books", "we will call the show"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "Ten Minutes Early"
P1 = [
    p1_syllabus(N),
    "On the day of the talk, everyone arrives on time. Lan asks two boys to carry the last table, and I ask a classmate to open the windows. The guest tells us that we are a very polite class. At the end, Minh asks the best question of all. “Who told you to prepare it?” I ask him. “Nobody,” he says. “I just wanted to learn something.”",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The writer has to give the teacher’s instructions to the class.", "TRUE", "I am responsible for passing the instructions to the rest of the class."),
        ("Lan cannot come early.", "FALSE", "Lan says that she is available …"),
        ("The writer checks some information before writing to the class.", "TRUE", "Before sending a message to the class, I check the room number and the starting time."),
        ("Every student must prepare a question.", "FALSE", "L41-R4 · … questions are welcome but not compulsory."),
        ("The guest speaks for more than an hour.", "NOT GIVEN", "Bài không nói buổi nói chuyện dài bao lâu."),
        ("The guest has a good opinion of the class.", "TRUE", "The guest tells us that we are a very polite class."),
    ]),
    dict(type="sentence", items=[
        ("The students should arrive ten minutes early to arrange the ", ".", "chairs", "chairs", "L41-R2"),
        ("The teacher wants them to bring notebooks to record useful ", ".", "ideas"),
        ("Minh cannot come early, because he has a family ", ".", "appointment", "appointment", "L41-R3"),
        ("Before sending the message, the writer checks the ", " and the starting time.", "room number"),
        ("The message also reminds the class to be ", " to the guest.", "polite"),
        ("When the talk ends, the best question comes from ", ".", "Minh"),
    ]),
]

P2_TITLE = "Sixteen Eggs for Room Six"
P2 = [
    ("A", "My mother has a small hotel near the beach. A cook, a gardener and a cleaner work there, and my brother Duy is at the front desk. They talk to each other all day, and that is the problem. “In this hotel,” my mother says, “a message never stays the same for more than five minutes.” Last summer, I finally understood her."),
    ("B", "It started with a simple request. Mr Baker, the guest in Room 6, had to catch an early bus. He asked Duy to wake him at six and to bring him a hot drink. He also told him not to make any noise, because the people in Room 7 had a baby."),
    ("C", "Duy wanted to watch a football match, so he told the gardener to inform the cleaner. The gardener doesn’t hear very well. He told the cleaner that Room 6 wanted six eggs and a hot drink. The cleaner was in a hurry, so she left a note for the cook: “Room 6. Sixteen eggs, very hot. Make some noise!”"),
    ("D", "At six o’clock, the cook knocked on the door of Room 6. She had sixteen eggs on a plate, and she was hitting a pan with a spoon. The baby cried, and the whole floor woke up. My mother ran upstairs to apologise. But Mr Baker laughed so much that he had to sit down. Then he invited everybody to share the eggs."),
    ("E", "Mr Baker missed his bus, but he said that it was the best breakfast of his life. Now there is a blue notebook at the front desk. When a guest asks for something, Duy writes down the exact words, and he repeats them to clarify the details. This summer, Mr Baker came back. My mother asked him to write in the notebook first. “Room 6,” he wrote. “No eggs, please.”"),
]
R2_BLOCKS = [
    dict(type="matchinfo", items=[
        ("a written message with the wrong information", "C"),
        ("the people who work at the hotel", "A"),
        ("a new way to take messages", "E"),
        ("a guest who wasn’t angry", "D"),
        ("the reason why a guest had to get up early", "B"),
    ]),
    dict(type="wordsum", title="How the message changed",
         words=[("A", "bus"), ("B", "cook"), ("C", "drink"), ("D", "gardener"), ("E", "hear"), ("F", "notebook"), ("G", "phone"), ("H", "request")],
         text=("Mr Baker wanted to get up at six, have a hot {1} and keep the hotel quiet. Duy passed this {2} to a man who didn’t {3} very well. "
               "After that, the message was different every time, and in the end the {4} made sixteen eggs and a lot of noise. Now Duy writes every message in a {5}."),
         key=["C", "H", "E", "B", "F"]),
]

# Passage 3: real facts from Wikipedia, "Samuel Morse", "Alfred Vail", "Morse code", "Baltimore–Washington telegraph line", "Telegraphy" (en.wikipedia.org, read 23/12/2026); opinions = the writer's.
P3_TITLE = "Dots and Dashes"
P3_SRC = "Passage 3 · adapted from Wikipedia · Samuel Morse; Alfred Vail; Morse code; Telegraphy"
P3 = [
    ("A", "Samuel Morse was an American painter, not a scientist. In 1832, he was travelling home from Europe by ship. On board, he met a man called Charles Jackson, who knew a lot about electricity. Jackson showed him some experiments, and they changed Morse’s life. He stopped working on his latest painting, because he had a new idea. He wanted to use one wire to send messages over long distances."),
    ("B", "It was a wonderful idea, but Morse couldn’t do it alone. At first, his signal could only travel a few hundred metres. Leonard Gale, a chemistry teacher, helped him to send it through sixteen kilometres of wire. Then Alfred Vail, a young man with clever hands and some money, built a better machine. In January 1838, they showed it to the public in a factory building in New Jersey. The message travelled through three kilometres of wire: “A patient waiter is no loser.”"),
    ("C", "The code was as important as the wire. Vail wanted to make it fast, so he had to find the most common letters in English. He went to a local newspaper and counted the metal letters in its boxes. Then he gave the shortest codes to the letters that people use most. E, for example, is only one dot. What a clever idea! It is a pity that everybody says “Morse code” and nobody says “Vail code”."),
    ("D", "Now they needed money. Morse went to Washington to ask the government for help, but he had to wait until 1843. Then he got 30,000 dollars to build a line from Washington to Baltimore. First, the workers put the wire under the ground. When this didn’t work, they used about 700 wooden poles. The machine could only send thirty letters a minute, but it worked. On 24 May 1844, Morse sent the first official message to Vail in Baltimore. A young woman, Annie Ellsworth, had chosen the words from the Bible: “What hath God wrought”."),
    ("E", "By 1850, there were about 19,000 kilometres of telegraph wire in the United States, and ordinary people were sending telegrams, too. They went to a telegraph office and paid for every word, so they learned to say a lot with very few words. In 1929, about 200 million telegrams were sent. Then the telephone and, later, email took their place. In 1997, the French Navy stopped using Morse code. Its last message was: “Calling all. This is our last call before our eternal silence.” I don’t know a more beautiful goodbye. People think that short messages are a modern idea, but they are wrong. Our grandparents were already experts."),
]
R3_BLOCKS = [
    dict(type="ynng", items=[
        ("Morse needed help from other people.", "YES", "It was a wonderful idea, but Morse couldn’t do it alone."),
        ("It is right that only Morse’s name is in the name of the code.", "NO", "It is a pity that everybody says “Morse code” and nobody says “Vail code”."),
        ("Annie Ellsworth chose the best words for the first message.", "NOT GIVEN", "Tác giả chỉ nói cô ấy chọn câu này, không nhận xét hay hay dở."),
        ("The last message of the French Navy was beautiful.", "YES", "I don’t know a more beautiful goodbye."),
        ("Short messages are a modern invention.", "NO", "People think that short messages are a modern idea, but they are wrong."),
    ]),
    dict(type="mcq", items=[
        ("Where did Morse get his idea?", ["in a newspaper", "on a ship", "at a factory"], 1),
        ("Why did Vail go to a local newspaper?", ["to find the most common letters", "to sell a story about the machine", "to borrow some money"], 0),
        ("What did the workers do when the first plan didn’t work?", ["They asked the government for more money.", "They built the line in another city.", "They put the wire on poles."], 2),
        ("Why did people write short telegrams?", ["because the machines were slow", "because they had to pay for each word", "because the messages were secret"], 1),
    ]),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Messages from a school to parents (100–120 words)', h='Task 1 · How does the school contact parents?',
    task=task_text('The pie chart below shows how one school sent messages to parents last year. The table shows the main reason for each kind of message and the usual answer time.', words="100–120"),
    chart=dict(kind='mixed', title='Messages from one school to parents', unit='Last year', parts=[
        dict(kind='pie', title='How the school sent its messages', unit='Percentage of all messages (%)', what='messages',
             cats=['App', 'Email', 'Phone call', 'Letter'], cat_head='Kind of message', pies=[('Messages last year', [45, 25, 20, 10])]),
        dict(kind='table', title='Reasons and answer times', unit='Main reason and usual answer time', cols=['Message', 'Main reason', 'Answer time'],
             rows=[['App', 'to remind parents about dates', '10 minutes'], ['Email', 'to give news', '1 day'],
                   ['Phone call', 'to explain a problem', 'immediately'], ['Letter', 'to ask for permission', '3 days']]),
    ]),
    outline=[
        ('Introduction', 'One sentence: what does the pie chart show, and what does the table show?', 'Who sent the messages? Who got them?',
         ['The pie chart shows how …', 'contacted parents last year', 'and the table shows the reasons …']),
        ('Overview', 'Start with <b>Overall, …</b> Say the main point of the chart and the main point of the table. No numbers here.', 'Which way was the most popular? Which was the slowest?',
         ['Overall, …', 'the most popular way to contact …', 'while letters were …', 'the least common and the slowest']),
        ('Details 1<br>Pie chart', 'Give the percentages from the largest part to the smallest.', 'Which part is a quarter? Which part is the smallest?',
         ['According to the pie chart, …', 'A quarter of the messages …', 'accounted for twenty percent', 'Only ten percent were …']),
        ('Details 2<br>Table', 'Say why the school used each way (<b>to</b> + verb) and how long the answer took.', 'Why did teachers phone parents? How long did a letter take?',
         ['used the app to remind parents …', 'to explain a problem', 'In contrast, parents took …', 'to answer an email']),
    ],
    model=[
        'The pie chart shows how one school contacted parents last year, and the table shows the reasons and the answer times.',
        'Overall, the app was the most popular way to contact parents, while letters were the least common and the slowest.',
        'According to the pie chart, forty-five percent of the messages came from the app. A quarter of the messages were emails, and phone calls accounted for twenty percent. Only ten percent were letters.',
        'Teachers used the app to remind parents about dates, and the answers came in ten minutes. They phoned parents to explain a problem, so they got an answer immediately. In contrast, parents took one day to answer an email and three days to return a letter.',
    ], secs=1200, mn=100, mx=120, extra=[],
)
W2 = dict(
    sub='Task 2 · Face to face or by message? (180–220 words)', h='Task 2 · How should we give important news?',
    task=('Important news should always be given face to face, not by phone or text message.<br>'
          '<b>Do you agree or disagree?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Say the idea in your own words. Then give your opinion and one short reason.', 'Do you agree? Why?',
         ['Some people think that …', 'a text message is not good enough', 'I agree with this idea, because …']),
        ('Body 1<br>First reason', 'Start with <b>Firstly, …</b> Give an example of a message that people didn’t understand.', 'What can you do better when you see the other person?',
         ['Firstly, people often misunderstand …', 'you can see their face', 'to explain it again', 'nobody asked her to clarify …']),
        ('Body 2<br>Second reason', 'Start with <b>Secondly, …</b> Write about respect. Add a personal example.', 'How do you like people to apologise to you?',
         ['Secondly, … shows respect', 'to say sorry', 'she told me that …', 'would not have the same effect']),
        ('Other view', 'Write what other people say, and then answer it: <b>Of course, … However, …</b>', 'What if someone lives far away?',
         ['Of course, …', 'in an emergency', 'However, … is still better than …', 'hear the other person’s voice']),
        ('Conclusion', 'Give your opinion again in different words.', 'What is the most important point?',
         ['In conclusion, I believe that …', 'if this is possible', 'It takes more time, but …']),
    ],
    model=[
        'Some people think that we should always give important news face to face, and that a call or a text message is not good enough. I agree with this idea, because people understand each other better when they are in the same room.',
        'Firstly, people often misunderstand short messages. When you speak to someone, you can see their face, and you have a chance to explain everything again. For example, our teacher once sent us a text to change the time of a meeting. Half of the class came at the wrong time, because nobody asked her to clarify the message.',
        'Secondly, talking in person shows respect. Last year, I forgot my best friend’s birthday. I went to her house to say sorry, and she told me that she was happy to see me. A text would not have the same effect.',
        'Of course, some people live far away, and in an emergency there is no time to travel. However, a phone call is still better than a text in this situation, because you can hear the other person’s voice and answer their questions.',
        'In conclusion, I believe that we should give important news face to face if this is possible. It takes more time, but it prevents mistakes and shows that we care.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("contact someone", "liên lạc với ai"), ("send a message", "gửi tin nhắn"), ("remind someone about …", "nhắc ai về …"), ("explain a problem", "giải thích vấn đề"),
              ("ask for permission", "xin phép"), ("answer time", "thời gian trả lời"), ("a quarter", "một phần tư"), ("immediately", "ngay lập tức"), ("the least common", "ít phổ biến nhất"), ("the slowest", "chậm nhất")],
    t1_gram=[("S + <b>used</b> + N + <b>to</b> + V", "Nêu mục đích", "The library used posters to tell readers about new books."),
             ("S + <b>took</b> + thời gian + <b>to</b> + V", "Mất bao lâu để làm gì", "Most workers took an hour to finish the form."),
             ("The table <b>tells us that</b> + câu", "Kể lại thông tin (tell + người)", "The table tells us that most visitors came by train.")],
    t1_err=("The shop used emails for sell its shoes.", "The shop used emails to sell its shoes.", "mục đích: to + V, không dùng for + V."),
    t2_words=[("face to face / in person", "gặp trực tiếp"), ("important news", "tin quan trọng"), ("misunderstand a message", "hiểu sai tin nhắn"), ("clarify the message", "làm rõ lời nhắn"),
              ("show respect", "thể hiện sự tôn trọng"), ("say sorry / apologise", "xin lỗi"), ("live far away", "sống ở xa"), ("in an emergency", "trong trường hợp khẩn cấp"),
              ("prevent mistakes", "tránh sai sót"), ("care about people", "quan tâm đến mọi người")],
    t2_gram=[("<b>ask / tell</b> + người + <b>(not) to</b> + V", "Kể ai dặn, nhờ ai làm gì", "My coach told us to arrive early."),
             ("S + <b>said that</b> … / <b>told me that</b> …", "Dẫn lời trong ví dụ", "My uncle said that his first job was hard."),
             ("câu + <b>to</b> + V", "Nêu mục đích", "Many people use video calls to see their families.")],
    t2_err=("My mother said me to call her.", "My mother told me to call her.", "tell + người + to V; sau say không có người nghe ngay."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Do you prefer to talk to people or to send messages?', '· thích nói chuyện hay nhắn tin', 'I prefer to … , because … . But I send messages to …',
     ['I prefer to talk,', 'because I can hear', 'how people feel.', 'But I send messages to remind my friends.'], "I prefer to talk, because I can hear how people feel. But I often send messages to remind my friends about homework or to invite them somewhere."),
    ('Who do you talk to when you have a problem?', '· có chuyện bạn nói với ai', 'I usually talk to … . She always … , and then she tells me to …',
     ['I usually talk', 'to my older sister.', 'She listens first,', 'and then she tells me to relax.'], "I usually talk to my older sister. She always listens first, and then she tells me to sleep before I decide anything. It works!"),
    ('What do your parents often ask you to do at home?', '· ở nhà bố mẹ hay nhờ bạn làm gì', 'They ask me to … . My mother also tells me not to …',
     ['They ask me', 'to cook the rice.', 'My mother also tells me', 'not to use my phone at dinner.'], "They ask me to cook the rice and to help my little brother with his maths. My mother also tells me not to use my phone at dinner."),
    ('What do you do to practise your English?', '· bạn làm gì để luyện tiếng Anh', 'I … to learn new words, and I … to …',
     ['I listen to podcasts', 'to learn new words,', 'and I record my voice', 'to check my pronunciation.'], "I listen to podcasts to learn new words, and I record my voice to check my pronunciation. Our teacher tells us to speak for ten minutes every day."),
    ('Are you good at remembering instructions?', '· bạn có nhớ lời dặn giỏi không', 'Not really! If someone asks me to … , I … . So now I …',
     ['Not really!', 'If my father asks me', 'to buy three things,', 'I come back with two.'], "Not really! If my father asks me to buy three things, I come back with two. So now I write everything on my hand."),
]
CUE = dict(
    h='Part 2 · Describe a time when you had to give instructions to other people',
    card='Describe a time when you had to give instructions to other people.',
    points=['who asked you to do it', 'what you had to say', 'what happened'],
    explain='and explain how you felt about it.',
    lines=[
        ('Who asked you', '· ai nhờ bạn', 'Last year, … asked me to …',
         ['Last year,', 'our teacher asked me', 'to help her', 'with a visit to a farm.'], 'Last year, our teacher asked me to help her with a visit to a farm.'),
        ('What you had to say', '· bạn phải nói gì', 'She told me to tell everyone to …',
         ['She told me to tell everyone', 'to come at seven,', 'to wear old shoes', 'and to bring some water.'], 'She told me to tell everyone to come at seven, to wear old shoes and to bring some water.'),
        ('What happened', '· chuyện gì xảy ra', 'One boy said that … , so I …',
         ['One boy said', 'that he couldn’t come,', 'so I phoned his mother', 'to explain the plan.'], 'One boy said that he couldn’t come, so I phoned his mother to explain the plan.'),
        ('How you felt', '· cảm giác của bạn', 'At the end, I felt … , because …',
         ['At the end,', 'I felt proud,', 'because everyone', 'was there on time.'], 'At the end, I felt proud, because everyone was there on time.'),
    ],
    model='I’m going to talk about a time when I had to give instructions to my whole class. Last year, our biology teacher asked me to help her with a visit to a farm. She told me to tell everyone three things: to come to school at seven, to wear old shoes and to bring some water. It sounds easy, but it wasn’t. I wrote a message to the class, and then I read it aloud to check it. One boy said that he couldn’t come, because his mother was worried. So I phoned her to explain the plan, and in the end she gave him permission. A girl asked me to repeat everything twice! On the day of the visit, all the students were there on time, and only one person was wearing white shoes. That was me! I felt a little silly, but I was also proud, because the teacher told me that I was a good organiser.',
)
SP3 = [
    ('Why do people sometimes misunderstand messages?', '· vì sao người ta hay hiểu sai tin nhắn', 'I think the main reason is that … . For example, …',
     ['I think the main reason', 'is that messages are very short.', 'You can’t hear the voice,', 'so a joke can look rude.'], "I think the main reason is that messages are very short. When you read a text, you can’t hear the voice, so a joke can look rude. For example, I once told my cousin that her hair was “interesting”, and she didn’t speak to me for a week!"),
    ('Is it important to apologise when you make a mistake?', '· mắc lỗi có cần xin lỗi không', 'Yes, I believe it is. When you say sorry, … . However, …',
     ['Yes, I believe it is.', 'When you say sorry,', 'other people feel better,', 'and they forget the problem faster.'], "Yes, I believe it is. When you say sorry, other people feel better, and they forget the problem faster. For instance, a shop assistant gave me the wrong shoes last month, but he apologised at once, so I wasn’t angry. However, you should also try to repair the mistake."),
    ('Should teachers always tell students what to do?', '· thầy cô có nên luôn bảo học sinh phải làm gì', 'It depends on … . Young children need … . Teenagers, on the other hand, …',
     ['It depends on their age.', 'Young children need clear instructions', 'to feel safe.', 'Teenagers can make their own plans.'], "It depends on their age. Young children need clear instructions to feel safe. Teenagers, on the other hand, learn more when a teacher asks them to make their own plan. In my class, we choose our own projects, and our teacher only tells us to finish them on time."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("How do you <B> “thank you” in Japanese?", ["say", "tell", "talk", "ask"]),
    ("Could you <B> me your name again, please?", ["tell", "say", "speak", "talk"]),
    ("If you don’t know the way, <B> that police officer for help.", ["ask", "say", "speak", "explain"]),
    ("My grandmother can <B> three languages: Vietnamese, French and English.", ["speak", "say", "tell", "talk"]),
    ("We sat in the café and <B> about our holidays for two hours.", ["talked", "said", "told", "invited"], "talk about something = nói chuyện về …; said / told không dùng như vậy"),
    ("Mr Tan isn’t in the office at the moment. Would you like to leave a <B>?", ["message", "guest", "permission", "source"]),
    ("Read each <B> carefully before you build the table. Step 1 is the most important one.", ["instruction", "announcement", "permission", "guest"]),
    ("We’re having a barbecue on Saturday. Let’s <B> our new neighbours!", ["invite", "repeat", "arrange", "explain"]),
    ("There’s no food at the beach, so <B> some sandwiches with you.", ["bring", "tell", "invite", "come back"]),
    ("The doctor is busy now. Can you <B> at four o’clock?", ["come back", "bring", "remind", "tell"]),
    ("We were waiting at the gate when we heard an <B>: “The flight to Da Nang is two hours late.”", ["announcement", "instruction", "opinion", "interview"], None, "V1"),
    ("I always forget my mother’s birthday. Please <B> me next week!", ["remind", "apologise", "repeat", "invite"], None, "V2"),
    ("I don’t understand this exercise. Can you <B> it to me?", ["explain", "arrange", "invite", "apologise"], None, "V3"),
    ("We sent the hotel a <B> for a quiet room, and they gave us one on the top floor.", ["request", "permission", "guest", "headline"], None, "V4"),
    ("You can’t leave school early without your parents’ <B>.", ["permission", "announcement", "address", "guests"], None, "V5"),
    ("I broke my neighbour’s window, so I went to her house to <B>.", ["apologise", "invite", "repeat", "inform"]),
    ("The teacher asked us to <B> the chairs in a circle.", ["arrange", "clarify", "invite", "remind"]),
    ("Please <B> the office if you change your address.", ["inform", "explain", "say", "apologise"]),
    ("Sorry, it’s very noisy here. Could you <B> that number, please?", ["repeat", "remind", "arrange", "apologise"]),
    ("Your message isn’t clear. Could you <B> the time and the place?", ["clarify", "apologise", "invite", "remind"]),
]
TEST_G = [
    ("My father told me <B> the door when I leave the house.", ["to lock", "lock", "locking", "locked"], "tell + người + to V", "G1"),
    ("The police officer asked <B> to wait behind the line.", ["them", "they", "their", "theirs"], "sau ask dùng tân ngữ: them", "G2"),
    ("Lan <B> that the test was easy, but I didn’t agree.", ["said", "told", "asked", "spoke"], "không có người nghe ngay sau → said (that)", "G3"),
    ("Nam <B> his boss about the problem with the lift.", ["told", "said", "spoke", "explained"], "tell + người + about …", "G4"),
    ("She went to the bank <B> some money.", ["to get", "for get", "getting", "get"], "mục đích: to + V", "G5"),
    ("Remind Minh <B> his passport. He always forgets it!", ["to bring", "bring", "brings", "bringing"], "remind + người + to V", "G6"),
    ("The librarian told us <B> in the reading room.", ["not to talk", "not talk", "don’t talk", "no talk"], "dặn đừng làm: not to + V"),
    ("What did the doctor <B>? — That I should drink more water.", ["say", "tell", "ask", "talk"], "không có người nghe → say"),
    ("I want you <B> the truth. Did you break the window?", ["to tell", "tell", "telling", "told"], "want + người + to V"),
    ("Ben sat down at the table and said that he <B> hungry.", ["was", "were", "be", "been"], "kể lại trong quá khứ: said that he was …"),
    ("Why did you buy that big box? — <B> my books in.", ["To put", "For put", "Put", "To putting"], "trả lời Why? bằng To + V"),
    ("She <B> goodbye to everybody and left the party.", ["said", "told", "asked", "talked"], "say goodbye to someone"),
    ("My aunt invited <B> to stay for the weekend.", ["us", "we", "our", "ours"], "sau invite dùng tân ngữ: us"),
    ("Grandpa often <B> us funny stories about his school days.", ["tells", "says", "speaks", "talks"], "tell someone a story"),
    ("I’m learning Italian <B> to my wife’s parents.", ["to speak", "for speak", "speaking", "speak"], "mục đích: to + V"),
    ("The receptionist said that our room <B> ready, so we waited.", ["wasn’t", "weren’t", "not", "don’t"], "our room, kể lại trong quá khứ → wasn’t"),
    ("He asked me <B> his suitcase, because it was very heavy.", ["to carry", "carry", "carrying", "for carry"], "ask + người + to V"),
    ("Please speak slowly, <B> everyone can understand you.", ["so", "to", "for", "but"], "để ai đó có thể … → so + S + can"),
    ("The guide told the tourists <B> the monkeys, because it’s dangerous.", ["not to feed", "to feed not", "don’t feed", "not feeding"], "dặn đừng làm: not to + V"),
    ("I’ve got something to <B> you. I’m getting married!", ["tell", "say", "talk", "speak"], "tell + người (you)"),
]
