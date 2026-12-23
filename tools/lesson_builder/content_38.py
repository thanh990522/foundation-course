# -*- coding: utf-8 -*-
"""Lesson 38 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 38.
Listening: VOA Let's Learn English Level 2 Lesson 16 "Find Your Joy!" (voa/38_p1.txt, full episode) and
VOA Let's Learn English Level 2 Lesson 17 "Flour Baby, Part 1" (voa/38_p2.txt, full episode).
Passage 3: Wikipedia, "Lost and found", "Unclaimed Baggage" and "Koban" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening flow-chart + short answers · multiple choice + matching;
Reading TFNG + note completion · matching headings + summary with a word list · sentence endings + choose TWO;
Writing Task 1 bar chart (two groups) · Task 2 two-part question."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 38
LESSON = dict(
    num="38", file="Lesson38_Has_Anybody_Seen_My_Wallet.html",
    title="Has Anybody Seen My Wallet?", h1="Has anybody seen my wallet?", h1sub="I’ve looked everywhere, and I can’t find it anywhere.",
    src="Lesson 38 · A1 → A2 · V19, V20, V36 · G62, G76, G77, G78", icons="👛🔑📱🧾🔎🎒",
    nav_vocab="👛", prev="37", vocab_tag="Lost things · owners · doing it yourself · 20 words + extras",
    vocab_title="Lost property and looking after yourself · 20 lesson words + extras",
    grammar_tag="somebody · anything · nowhere · myself · by yourself",
    g1_label="some- or any-?", g1_title="1 · somebody, anything, nowhere · myself, yourself",
    sp1_label="Part 1 · your things", sp1_h3="Part 1 · Interview: your things and doing things by yourself", main="#6b4e3d",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 37 ----------------
WARMUP = [
    ("<B> student in this class has a locker.", ["Every", "All", "Most"], "Every", "every + danh từ số ít (student has)."),
    ("<B> of my friends like music, but two of them hate it.", ["Every", "Most", "Neither"], "Most", "Hầu hết → most of my friends."),
    ("Both my parents <B> doctors.", ["is", "was", "are"], "are", "both + động từ số nhiều."),
    ("I’ve read both books, but neither book <B> interesting.", ["is", "are", "be"], "is", "neither + danh từ số ít + is."),
    ("You can have either tea <B> coffee.", ["and", "nor", "or"], "or", "either … or …"),
    ("Can you <B> me your pen for a minute?", ["borrow", "lend", "take"], "lend", "cho mượn → lend me …"),
    ("Twenty of the thirty students said yes. That’s the <B>.", ["minority", "audience", "majority"], "majority", "majority = đa số."),
    ("We only had one bike, so we had to take <B>.", ["turns", "votes", "teams"], "turns", "take turns = thay phiên."),
    ("I don’t <B> with you. I think the film was great.", ["decide", "agree", "prefer"], "agree", "agree with someone = đồng ý với ai."),
    ("Neither Nam <B> Long came to the party.", ["nor", "and", "but"], "nor", "neither … nor …"),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Things we often lose · đồ hay mất", [
        ("bag", "/bæɡ/", "túi, cặp", "a thing that you carry your books, clothes or food in", "I left my bag on the bus.", "👜"),
        ("wallet", "/ˈwɒlɪt/", "ví", "a small flat case for money and cards", "There are two bank cards in my wallet.", "👛"),
        ("key", "/kiː/", "chìa khóa", "a small metal thing that opens a door", "Which key opens this door?", "🔑"),
        ("phone", "/fəʊn/", "điện thoại", "a machine that you use to call and text people", "My phone is ringing.", "📱"),
        ("receipt", "/rɪˈsiːt/", "biên lai, hóa đơn", "a piece of paper from a shop that shows what you paid", "Keep the receipt in a safe place.", "🧾"),
        ("pocket", "/ˈpɒkɪt/", "túi (quần, áo)", "the part of your clothes where you put small things", "I found a coin in my pocket.", "👖"),
    ]),
    ("2 · Lost and found · mất và tìm lại", [
        ("lost", "/lɒst/", "bị mất; bị lạc", "in a place that nobody knows; or not knowing where you are", "We’re lost. Where is the station?", "😟"),
        ("missing", "/ˈmɪsɪŋ/", "bị thiếu, mất tích", "not in its usual place", "One of my gloves is missing.", "❓"),
        ("search for", "/ˈsɜːtʃ fɔː/", "tìm kiếm", "look carefully for something", "We searched for the ring all day.", "🔦"),
        ("find", "/faɪnd/", "tìm thấy", "see or get something after you look for it", "I can’t find my glasses.", "🔎"),
        ("hand in", "/ˌhænd ˈɪn/", "nộp lại, giao nộp", "give something to a person in an office", "Somebody handed in a black umbrella.", "🤲"),
    ]),
    ("3 · At the lost property desk · ở quầy đồ thất lạc", [
        ("lost property", "/ˌlɒst ˈprɒpəti/", "đồ thất lạc", "things that people leave in public places by mistake", "The lost property office is next to the lift.", "📦"),
        ("description", "/dɪˈskrɪpʃn/", "mô tả", "words that say what someone or something looks like", "She gave a good description of her bag.", "📝"),
        ("identify", "/aɪˈdentɪfaɪ/", "nhận dạng", "look at someone or something and say who or what it is", "Can you identify your suitcase?", "🔬"),
        ("claim", "/kleɪm/", "nhận lại", "say that something is yours and ask to have it back", "Nobody has claimed this jacket.", "🙋"),
        ("return", "/rɪˈtɜːn/", "trả lại; quay lại", "give something back", "Please return the book by Friday.", "🔁"),
    ]),
    ("4 · People and their things · người và đồ đạc", [
        ("owner", "/ˈəʊnə/", "chủ sở hữu", "the person who has something because it is his or hers", "The owner of the dog lives next door.", "👤"),
        ("stranger", "/ˈstreɪndʒə/", "người lạ", "a person that you do not know", "A stranger helped me with my suitcase.", "🚶"),
        ("belongings", "/bɪˈlɒŋɪŋz/", "đồ đạc cá nhân", "the things that you own and carry with you", "Take all your belongings with you.", "🎒"),
        ("valuable", "/ˈvæljuəbl/", "có giá trị", "worth a lot of money, or very important to you", "This old watch is very valuable.", "💎"),
    ]),
    ("5 · Taking care · chăm sóc và tự làm", [
        ("help", "/help/", "giúp đỡ", "do something useful for another person", "Can you help me with this box?", "🤝"),
        ("look after", "/ˌlʊk ˈɑːftə/", "trông nom", "take care of a person or a thing", "Who looks after your cat when you travel?", "🐈"),
        ("by yourself", "/baɪ jɔːˈself/", "một mình", "alone, with no help from anyone", "Did you make this cake by yourself?", "🧍"),
    ]),
]

MATCH = {
    "left": ["lost property", "belongings", "description", "identify", "claim", "owner", "valuable", "search for", "look after", "by yourself"],
    "right": [
        ("a", "take care of a person or a thing"),
        ("b", "words that say what someone or something looks like"),
        ("c", "alone, with no help from anyone"),
        ("d", "things that people leave in public places by mistake"),
        ("e", "say that something is yours and ask to have it back"),
        ("f", "worth a lot of money, or very important to you"),
        ("g", "the things that you own and carry with you"),
        ("h", "look carefully for something"),
        ("i", "the person who has something because it is his or hers"),
        ("j", "look at someone or something and say who or what it is"),
    ],
    "key": {"1": "d", "2": "g", "3": "b", "4": "j", "5": "e", "6": "i", "7": "f", "8": "h", "9": "a", "10": "c"},
}

SPELL = [
    ("đồ thất lạc (2 từ)", "lost property", "L38-V1"), ("đồ đạc cá nhân", "belongings", "L38-V2"), ("mô tả (danh từ)", "description", "L38-V3"),
    ("nhận dạng", "identify", "L38-V4"), ("nhận lại", "claim", "L38-V5"),
    ("chủ sở hữu", "owner", ""), ("có giá trị", "valuable", ""), ("biên lai, hóa đơn", "receipt", ""), ("trông nom (2 từ)", "look after", ""), ("người lạ", "stranger", ""),
]

BANK = {
    "words": ["bag", "wallet", "key", "phone", "receipt", "pocket", "lost", "find", "return", "help"],
    "items": [
        ("My school ", " is very heavy today. There are six books in it.", "bag"),
        ("I can’t open the door, because I’ve left my ", " in the office.", "key"),
        ("Please keep the ", ". The shop asks for it when you bring something back.", "receipt"),
        ("He put the coin in the ", " of his jeans.", "pocket"),
        ("Your ", " is ringing. Aren’t you going to answer it?", "phone"),
        ("Dad’s new ", " has a place for coins and four bank cards.", "wallet"),
        ("I think we’re ", ". We’ve walked past this church three times!", "lost"),
        ("I’ve looked everywhere, but I can’t ", " my glasses.", "find"),
        ("Don’t forget to ", " these books to the library by Friday.", "return"),
        ("This table is too heavy for me. Can you ", " me, please?", "help"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("Đại từ bất định: người · vật · nơi chốn", ["Nói về", "Đại từ", "Ví dụ"], [
        ["<b>người</b>: -body / -one", "somebody · anybody · nobody · everybody", "[[Somebody]] has handed in a wallet."],
        ["<b>vật</b>: -thing", "something · anything · nothing · everything", "There is [[nothing]] in my pockets."],
        ["<b>nơi chốn</b>: -where", "somewhere · anywhere · nowhere · everywhere", "I have looked [[everywhere]]."],
    ], "Tất cả đi với động từ số ít: Everybody <b>is</b> here. · Nobody <b>knows</b>."),
    ("some- · any- · no-", ["Dùng khi", "Mẫu", "Ví dụ"], [
        ["câu khẳng định", "<b>some-</b>", "I left [[something]] on the bus."],
        ["câu phủ định và câu hỏi", "not … <b>any-</b> · Is there <b>any-</b> …?", "I can’t find my key [[anywhere]]."],
        ["nghĩa phủ định, động từ khẳng định", "<b>no-</b>", "There is [[nobody]] at the desk."],
    ], "<b>no</b> + danh từ: There is <b>no cash</b> inside. · <b>none</b> đứng một mình: How much cash is there? – <b>None</b>."),
    ("Đại từ phản thân: myself, yourself …", ["Chủ ngữ", "Phản thân", "Ví dụ"], [
        ["I · you · he · she · it", "myself · yourself · himself · herself · itself", "I checked the bag [[myself]]."],
        ["we · you · they", "ourselves · yourselves · themselves", "The children cooked dinner [[themselves]]."],
        ["<b>by</b> + phản thân", "một mình, không ai giúp", "Can you go [[by yourself]]?"],
    ], "enjoy <b>yourself</b> = vui vẻ · help <b>yourself</b> = cứ tự nhiên · hurt / cut <b>yourself</b> = tự làm mình đau."),
]
ERRORS = [
    ("I didn’t see nobody.", "I didn’t see anybody."),
    ("Everybody are at home.", "Everybody is at home."),
    ("There is none cash in it.", "There is no cash in it."),
    ("He made it hisself.", "He made it himself."),
    ("She lives by her own.", "She lives by herself."),
    ("They enjoyed theirselves.", "They enjoyed themselves."),
]

GP1 = [
    ("Is there <B> in the office? I can hear a voice.", ["anybody", "nothing", "anywhere"], "anybody", "Câu hỏi về người → anybody."),
    ("I’ve looked <B>, but I can’t find my phone.", ["nowhere", "somebody", "everywhere"], "everywhere", "Tìm khắp nơi → everywhere."),
    ("Everyone in my family <B> a key to the house.", ["have", "has", "are having"], "has", "everyone + động từ số ít."),
    ("She cut <B> with a knife in the kitchen.", ["herself", "himself", "itself"], "herself", "she → herself."),
    ("There isn’t <B> in the fridge. Let’s go shopping.", ["nothing", "something", "anything"], "anything", "Câu phủ định (isn’t) → anything."),
    ("The boys painted the room <B>. Nobody helped them.", ["himself", "themselves", "ourselves"], "themselves", "the boys (they) → themselves."),
    ("How much milk is there? — <B>. We have to buy some.", ["No", "None", "Nobody"], "None", "Đứng một mình, không có danh từ → None."),
    ("<B> told me about the party, so I didn’t go.", ["Nobody", "Anybody", "Somewhere"], "Nobody", "Không ai nói → Nobody."),
]

GP1B = [
    ("There is ", " in my pockets. (nothing / nobody)", "nothing", "nothing", "L38-G1"),
    ("I checked the bag ", ". (I → ?)", "myself", "myself", "L38-G2"),
    ("", " has handed in a wallet. (Somebody / Somewhere)", "somebody", "Somebody", "L38-G3"),
    ("There is ", " cash inside. (no / none)", "no", "no", "L38-G4"),
    ("The wallet is ", " to be found. (nowhere / nobody)", "nowhere", "nowhere", "L38-G5"),
    ("Can you go by ", "? (you / yourself)", "yourself", "yourself", "L38-G6"),
    ("We enjoyed ", " at the party. (us / ourselves)", "ourselves", "ourselves", ""),
    ("I don’t know ", " in this town. (anybody / nobody)", "anybody", "anybody", ""),
]

GP2 = [
    ("There isn’t anything in the box. → <b>There is …</b>", "There is nothing in the box.", "There is nothing in the box|There’s nothing in the box"),
    ("All the people in my class have a phone. → <b>Everybody …</b>", "Everybody in my class has a phone.", "Everybody in my class has a phone"),
    ("I went nowhere on Sunday. → <b>I didn’t …</b>", "I didn’t go anywhere on Sunday.", "I didn’t go anywhere on Sunday|I did not go anywhere on Sunday"),
    ("My grandmother lives alone. → <b>My grandmother lives by …</b>", "My grandmother lives by herself.", "My grandmother lives by herself"),
    ("The children made this cake. Nobody helped them. → <b>The children made this cake …</b>", "The children made this cake themselves.",
     "The children made this cake themselves|The children made this cake by themselves"),
    ("There wasn’t anybody at the desk. → <b>There was …</b>", "There was nobody at the desk.", "There was nobody at the desk|There was no one at the desk"),
]

GP3 = [
    ("Nobody don’t know the answer.", "Nobody knows the answer.", "Nobody knows the answer", "nobody đã có nghĩa phủ định"),
    ("Someone have taken my bag.", "Someone has taken my bag.", "Someone has taken my bag", "someone + động từ số ít"),
    ("I can’t find my keys nowhere.", "I can’t find my keys anywhere.", "I can’t find my keys anywhere|I cannot find my keys anywhere|I can find my keys nowhere", "câu phủ định → anywhere"),
    ("We painted the house ourself.", "We painted the house ourselves.", "We painted the house ourselves", "we → ourselves"),
    ("My brother goes to school by him.", "My brother goes to school by himself.", "My brother goes to school by himself", "by + đại từ phản thân"),
    ("There are none messages on my phone.", "There are no messages on my phone.", "There are no messages on my phone", "no + danh từ"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA38", title="A key and a wrong office", src="../audio/L38_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English Level 2 · Lesson 16: Find Your Joy!",
    blocks=[
        dict(type="flow", title="ANNA LOOKS FOR HER KEY", steps=[
            ("Anna and Kaveh are going out for ", ".", "lunch"),
            ("Anna notices that her key is missing. She had it this ", ".", "morning"),
            ("Kaveh tells her about the Lost & Found office. In the past, it was across from the ", ".", "cafeteria"),
            ("Now it is next to the elevators in the ", ".", "basement"),
            ("Anna walks into the wrong office. Serenity talks about a different key: the key to ", ".", "happiness"),
        ]),
        dict(type="short", items=[
            ("What did Serenity make a lot of in her old job?", "money", "money"),
            ("What does Anna think that she has to fill out?", "a form|form|forms", "a form"),
            ("What did Anna do all the time with her family when she was little?", "sing|she sang|sang|singing|used to sing", "sing"),
            ("What does Anna’s key open?", "her apartment|apartment|an apartment|the apartment|her apartment door|apartment door", "her apartment"),
            ("In which room does Anna think she left the key?", "the ladies’ room|ladies’ room|the ladies room|ladies room|ladies|the ladies|the ladies’", "the ladies’ room"),
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["Let’s go to lunch!", "I just had it this morning", "it used to be across from the cafeteria", "it’s down in the basement next to the elevators",
                                "the key that will give you happiness", "I made a lot of money", "Do I have to fill out a form", "I used to sing all the time with my family",
                                "the key to my apartment", "I left it in the ladies’ room"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB38", title="Six days with a flour baby", src="../audio/L38_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English Level 2 · Lesson 17: Flour Baby, Part 1",
    blocks=[
        dict(type="mcq", items=[
            ("What is the new show about?", ["children in hospital", "mothers and fathers who raise a child alone", "people who cook for big families"], 1),
            ("Why is Ms. Weaver going to give Anna and Pete “babies”?", ["They have asked her for a baby.", "Real parents will not talk to them.", "They need to learn themselves what parents do."], 2),
        ]),
        dict(type="features", ask="Who does each of the following things?", title="People", list=[("A", "Anna"), ("B", "Pete"), ("C", "Ms. Weaver")], any=True, items=[
            ("notices that the “babies” are only bags of flour", "B"),
            ("says that the babies must never be alone", "C"),
            ("thinks that the plan is terrible", "B"),
            ("wants to start the work immediately", "A"),
        ]),
        dict(type="mcq", items=[
            ("What does Anna want at the end of the episode?", ["an extra day of vacation", "help from Pete", "a different job"], 0),
        ]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["a show on single parents!", "you need to experience parenthood yourselves", "Those are bags of flour", "Do not leave your babies alone",
                                "This is a terrible idea", "I’m starting right now!", "I really need that vacation day!"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "The Wallet with a Small Mark"
P1 = [
    p1_syllabus(N),
    "The next day, I write a short note for the stranger and leave it at the desk. I also put a card with my phone number inside the wallet. My sister laughs. “Next time, buy a yellow one,” she says. “Nobody loses a yellow wallet!”",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The writer looked for the wallet in a car.", "TRUE", "I check my bag myself and look under the car seats."),
        ("The wallet contains a lot of cash.", "FALSE", "L38-R4 · There is no cash inside, but it contains a student card and a library card."),
        ("The staff member has to know who the owner is before she returns the wallet.", "TRUE", "… they need to identify the owner before returning it."),
        ("Something is missing from the wallet when the writer gets it back.", "FALSE", "The wallet is mine, and everything is still there."),
        ("The person who found the wallet works at the shopping centre.", "NOT GIVEN", "Bài chỉ nói đó là một người lạ (I do not know their name)."),
        ("The writer’s sister gives some advice about the next wallet.", "TRUE", "Next time, buy a yellow one … Nobody loses a yellow wallet!"),
    ]),
    dict(type="notes", title="THE LOST WALLET", sections=[
        ("At the lost property desk", [("The staff ask for a ", " of the wallet.", "description")]),
        ("What it looks like · L38-R2", [("colour: ", "", "brown"), ("a small ", " on one corner", "mark")]),
        ("What is inside · L38-R3", [("a ", " card", "student"), ("a card for the ", "", "library")]),
        ("The next day", [("The writer leaves a short ", " for the stranger.", "note")]),
    ]),
]

P2_TITLE = "The Box Behind the Office Door"
P2 = [
    ("A", "Behind the office door of our language school, there was a big box for lost property. Everything that students forgot went into it: umbrellas, keys, gloves and even one shoe. By December, nobody could close the box. “I’m going to throw everything away,” said Ms Thu, the secretary. “I can’t look after all this by myself!”"),
    ("B", "Duy, a quiet boy of fifteen, was standing at the desk. “Give me two weeks,” he said. “I’ll find the owners.” That evening, he took everything out of the box and counted sixty-four things. Then he made a list. The job took him three hours, because nobody had written a name on anything."),
    ("C", "Duy didn’t show the things to anyone. He only put a notice on the wall: “Have you lost something? Come and describe it.” It was a clever idea. One boy claimed an expensive phone, but he couldn’t say anything about its colour or its case. A girl gave a perfect description of it. She got her phone back, and the boy went home with nothing."),
    ("D", "At the bottom of the box, Duy found an old watch. It didn’t work, and no student knew anything about it. There were two letters on the back: T and H. Duy asked everybody in the building, and at last he asked Mr Tam, the cleaner. The old man sat down. “It was my father’s,” he said. “I searched for it everywhere. It isn’t expensive, but nothing is more valuable to me.”"),
    ("E", "Today, there are only four things in the box. Duy opens it every Friday, and things that nobody claims after three months go to charity. The students have changed, too. They write their names on their belongings themselves, and they check their desks before they leave. “I did nothing special,” Duy says. “I just asked everybody.”"),
]
R2_BLOCKS = [
    dict(type="headings", headings=["A visit to the police station", "Not expensive, but very important", "A box with no more space", "A present for the secretary",
                                    "How to find the real owner", "New habits at the school", "Why students lose their phones", "One student offers to help"],
         items=[("A", 2), ("B", 7), ("C", 4), ("D", 1), ("E", 5)]),
    dict(type="wordsum", title="Duy and the lost things", words=[("A", "colour"), ("B", "description"), ("C", "father"), ("D", "list"), ("E", "names"), ("F", "receipt"), ("G", "teacher"), ("H", "watch")],
         text=("Duy found sixty-four things in the box and wrote a {1} of them. He didn’t show the things to the students. First, they had to give a good {2}, "
               "and one boy didn’t know the {3} of the phone that he wanted. An old {4} belonged to the cleaner of the school. "
               "Now students write their {5} on their belongings, so the box is almost empty."),
         key=["D", "B", "A", "H", "E"]),
]

# Passage 3: real facts from Wikipedia, "Lost and found", "Unclaimed Baggage", "Koban" (en.wikipedia.org, read 23/12/2026); opinions = the writer's.
P3_TITLE = "Where Do Lost Things Go?"
P3_SRC = "Passage 3 · adapted from Wikipedia · Lost and found; Unclaimed Baggage; Kōban"
P3 = [
    ("A", "Everybody loses something from time to time: an umbrella on a bus, a phone in a taxi or a bag at an airport. Most of us search for it for a few days, and then we forget about it. But our belongings do not disappear. Somebody finds them, and for some of them, a long journey begins."),
    ("B", "The idea of looking after lost things is very old. In Japan, the rules about lost property go back to the year 718. In Europe, the first modern office opened in Paris in 1805. Napoleon wanted one central place for everything that people found in the streets of the city. But for many years, there was no organised search for the owners. That changed in 1893, when the head of the police, Louis Lépine, asked his workers to look for them."),
    ("C", "Today, these offices are very busy. In London, the lost property service for the Tube, buses and taxis gets more than 130,000 things a year. About 24,000 of them are bags, and 10,000 are mobile phones. Others are much harder to explain. Somebody has left behind a wedding dress, and somebody else has lost a kitchen sink! Tokyo is even busier, with over four million things a year. In Japan, you can hand in a lost wallet at a koban, a small police station in the neighbourhood. When the police can identify the owner, they contact that person."),
    ("D", "But what happens when nobody claims a bag? In the United States, it may go to a very unusual shop. In 1970, Doyle Owens, a salesman from the small city of Scottsboro, Alabama, heard about a bus company with too much lost luggage. He borrowed a truck, drove to Washington and bought the bags. Eight years later, he made his first agreement with an airline. Now more than a million people visit the shop, Unclaimed Baggage, every year. About 7,000 things arrive each day, and most of them cost 20 to 80 percent less than in other shops."),
    ("E", "Not everything is for sale. More than half of the luggage is not suitable for the shop, so the company gives it away or throws it away. A few strange things, such as a puppet from a famous film, are in the shop’s own museum. Workers have also opened bags with old armour and two live snakes! Sometimes there is even a happy ending: once, they found the owner of a religious object, a gift from the owner’s parents, and returned it. Of course, the best plan is to lose nothing. Before your next trip, write your name and phone number on your bag yourself. Then a stranger can help you."),
]
R3_BLOCKS = [
    dict(type="endings", endings=[("A", "asked his workers to look for the owners."), ("B", "closed after only eight years."), ("C", "bought his first bags from a bus company."), ("D", "contact the owners when they can identify them."),
                                  ("E", "collected things from the streets of the city."), ("F", "gets thousands of bags and phones every year."), ("G", "sells lost things to other countries.")],
         items=[("The first modern office in Paris", "E"), ("In 1893, Louis Lépine", "A"), ("The lost property service in London", "F"), ("The police in Japan", "D"), ("Doyle Owens", "C")]),
    dict(type="two", q="Which TWO facts about the shop Unclaimed Baggage does the writer give in Paragraph D?", opts=[
        "Its first bags came from an airline.", "It is in the centre of Washington.", "More than a million people go there every year.", "It only opens once a week.", "Most things there are cheaper than in other shops."], ans=(2, 4)),
    dict(type="two", q="Which TWO things does the writer say in Paragraph E?", opts=[
        "More than half of the luggage cannot be sold.", "The museum shows live animals.", "Workers have returned something to its owner.", "Travellers should buy a stronger suitcase.", "The company makes films about lost things."], ans=(0, 2)),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Lost and claimed (100–120 words)', h='Task 1 · What do people lose, and what do they claim?',
    task=task_text('The bar chart below shows the number of lost things that people handed in at a shopping centre last year, and the number that the owners claimed.', words="100–120"),
    chart=dict(kind='bar', title='Lost property at a shopping centre last year', unit='Number of things', what='things',
               cats=['Umbrellas', 'Keys', 'Phones', 'Wallets', 'Bags'], cat_head='Lost thing',
               series=[('Handed in', [60, 45, 40, 30, 20]), ('Claimed by the owner', [15, 25, 38, 27, 12])], max=60, step=10),
    outline=[
        ('Introduction', 'One sentence: what does the bar chart show? Name <b>both</b> groups of numbers.', 'What did people hand in? Who claimed the things?',
         ['The bar chart shows how many …', 'people handed in', 'at a shopping centre last year', 'the owners claimed']),
        ('Overview', 'Start with <b>Overall, …</b> Which thing was the most common? Which things went back to their owners? No numbers here.', 'Which two bars are very different? Which two bars are almost the same?',
         ['Overall, umbrellas were the most common …', 'only a few owners came back', 'In contrast, almost everybody …', 'claimed a lost phone or wallet']),
        ('Details 1<br>Umbrellas and keys', 'Give the figures for the two most common things. Use <b>nobody</b> for the things that stayed at the desk.', 'How many umbrellas went back? How many keys stayed there?',
         ['People handed in sixty umbrellas', 'the owners claimed only …', 'The desk also received …', 'nobody claimed the other twenty']),
        ('Details 2<br>Phones, wallets and bags', 'Say that valuable things were <b>different</b>. Finish with the lowest figure.', 'How many phones and wallets did the owners claim? What about bags?',
         ['Valuable things were different', 'thirty-eight of the forty phones', 'twenty-seven of the thirty wallets', 'the lowest figure']),
    ],
    model=[
        'The bar chart shows how many lost things people handed in at a shopping centre last year, and how many of them the owners claimed.',
        'Overall, umbrellas were the most common lost thing, but only a few owners came back for them. In contrast, almost everybody claimed a lost phone or wallet.',
        'People handed in sixty umbrellas, but the owners claimed only fifteen of them. The desk also received forty-five keys. Twenty-five went back to their owners, and nobody claimed the other twenty.',
        'Valuable things were different. The owners claimed thirty-eight of the forty phones and twenty-seven of the thirty wallets. Finally, people handed in just twenty bags, which was the lowest figure, and the owners claimed twelve of them.',
    ], secs=1200, mn=100, mx=120, extra=[],
)
W2 = dict(
    sub='Task 2 · Teenagers and housework (180–220 words)', h='Task 2 · Doing things by yourself',
    task=('Many teenagers cannot cook a meal, wash their clothes or look after their belongings by themselves.<br>'
          '<b>Why does this happen? What should every teenager learn to do before leaving home?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Say the topic in your own words. Then answer <b>both</b> questions in a few words.', 'Why can’t they do these things? What should they learn?',
         ['Some teenagers cannot …', 'by themselves', 'In my view, this happens because …', 'everyone should learn …']),
        ('Question 1<br>Why does this happen?', 'Give <b>two reasons</b> and an example from a real family.', 'What do their parents do? What do their parents think is important?',
         ['There are two main reasons for this', 'Firstly, … Secondly, …', 'do all the housework themselves', 'For example, my aunt …']),
        ('Question 2<br>What should they learn?', 'Name <b>two or three skills</b>. Say why each one is useful + an example.', 'Which skills does everybody need?',
         ['everybody should learn to …', 'cook a few simple dishes', 'look after their own belongings', 'plan everything by herself']),
        ('Conclusion', 'Answer both questions again in different words. No new ideas.', 'What are my two answers?',
         ['In conclusion, …', 'because adults do too much for them', 'simple skills like cooking', 'feel more confident']),
    ],
    model=[
        'Some teenagers cannot do simple jobs at home by themselves. In my view, this happens because their parents do everything for them, and everyone should learn a few basic skills before they leave home.',
        'There are two main reasons for this problem. Firstly, many parents think that nothing is more important than school. They want their children to study all day, so they do all the housework themselves. Secondly, a job is often quicker when an adult does it. For example, my aunt packs my cousin’s bag every morning, because he always forgets something. As a result, he never learns to do it himself.',
        'What should teenagers learn? Nobody can live without food, so everybody should learn to cook a few simple dishes. They should also look after their own belongings and their own money. My sister, for example, started to buy her own clothes when she was fifteen. At first, she made some mistakes, but now she plans everything by herself, and nobody has to remind her.',
        'In conclusion, many teenagers cannot look after themselves because adults do too much for them. They should learn simple skills like cooking and managing money, because these skills will help them to feel more confident in the future.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("lost property", "đồ thất lạc"), ("hand something in", "nộp lại đồ nhặt được"), ("claim", "nhận lại"), ("the owner of", "chủ của"), ("come back for", "quay lại để lấy"),
              ("the most common lost thing", "món đồ hay bị mất nhất"), ("go back to their owners", "về lại với chủ"), ("valuable things", "đồ có giá trị"), ("the other twenty", "hai mươi cái còn lại"), ("the lowest figure", "con số thấp nhất")],
    t1_gram=[("<b>Nobody / Almost everybody</b> + V số ít", "Khi con số là 0 hoặc gần hết", "Nobody chose the red car, and almost everybody liked the blue one."),
             ("số + <b>of the</b> + số + N", "Một phần của tổng số", "Eighteen of the twenty visitors came by train."),
             ("<b>how many</b> + N + S + V", "Câu giới thiệu của biểu đồ số lượng", "The chart shows how many books the students borrowed.")],
    t1_err=("Nobody didn’t claim the keys.", "Nobody claimed the keys.", "nobody đã có nghĩa phủ định, không thêm didn’t."),
    t2_words=[("do the housework", "làm việc nhà"), ("by themselves", "tự mình (họ)"), ("basic skills", "kỹ năng cơ bản"), ("look after their belongings", "giữ gìn đồ đạc"),
              ("depend on their parents", "phụ thuộc vào cha mẹ"), ("make mistakes", "mắc lỗi"), ("remind someone", "nhắc ai"), ("manage money", "quản lý tiền"),
              ("leave home", "ra ở riêng"), ("feel confident", "thấy tự tin")],
    t2_gram=[("<b>Everybody / Nobody</b> + V số ít", "Nói chung về mọi người", "Nobody is born with these skills."),
             ("<b>V + myself / himself / themselves</b>", "Tự làm, không nhờ ai", "Young workers often repair their bikes themselves."),
             ("<b>by</b> + phản thân", "Một mình", "My neighbour travels to work by himself.")],
    t2_err=("They can do everything by theirselves.", "They can do everything by themselves.", "they → themselves (không có theirselves)."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Do you often lose things?', '· bạn có hay làm mất đồ không', 'Yes, I do. I often lose … , because I never …',
     ['Yes, I do.', 'I often lose my keys,', 'because I never put them', 'in the same place.'], "Yes, I do. I often lose my keys, because I never put them in the same place. Last week, I found them in the fridge!"),
    ('What do you always carry in your bag?', '· trong túi bạn luôn có gì', 'I always carry … . There’s nothing … , but …',
     ['I always carry', 'my phone, my wallet', 'and a small umbrella.', 'There’s nothing expensive in it.'], "I always carry my phone, my wallet and a small umbrella. There’s nothing expensive in my bag, but I need everything in it."),
    ('Do you like doing things by yourself?', '· bạn có thích tự làm một mình không', 'It depends. I like … by myself, but …',
     ['It depends.', 'I like studying by myself,', 'because it’s quiet,', 'but I hate eating alone.'], "It depends. I like studying by myself, because nobody talks to me. But I hate eating alone, so I usually have lunch with somebody from my class."),
    ('Have you ever found something in the street?', '· bạn đã từng nhặt được đồ ngoài đường chưa', 'Yes, I have. Last year, I found … , and I …',
     ['Yes, I have.', 'Last year, I found a wallet', 'near a bus stop,', 'and I took it to a school.'], "Yes, I have. Last year, I found a wallet near a bus stop. There was nothing inside except a student card, so I took it to the school."),
    ('Where do you keep your most important things?', '· bạn cất đồ quan trọng nhất ở đâu', 'I keep them in … . Nobody … , so …',
     ['I keep them', 'in a small box', 'under my bed.', 'Nobody knows about it.'], "I keep them in a small box under my bed. Nobody in my family knows about it, so please don’t tell anybody!"),
]
CUE = dict(
    h='Part 2 · Describe a time when you lost something',
    card='Describe a time when you lost something.',
    points=['what you lost', 'where and when you lost it', 'what you did to find it'],
    explain='and explain how you felt in the end.',
    lines=[
        ('What I lost', '· mất cái gì', 'I’m going to talk about the day when I lost …',
         ['I’m going to talk about', 'the day when I lost', 'my phone.', 'It was almost new.'], 'I’m going to talk about the day when I lost my phone. It was almost new.'),
        ('Where and when', '· ở đâu, khi nào', 'It happened … , when I was …',
         ['It happened last summer,', 'when I was', 'on a trip to Vung Tau', 'with my friends.'], 'It happened last summer, when I was on a trip to Vung Tau with my friends.'),
        ('What I did', '· đã làm gì để tìm', 'I looked … . Then I …',
         ['I looked everywhere:', 'in my bag, in my pockets', 'and under the table.', 'Then I called my own number.'], 'I looked everywhere: in my bag, in my pockets and under the table. Then I called my own number.'),
        ('How I felt', '· cảm thấy thế nào', 'In the end, I felt … , because …',
         ['In the end,', 'I felt lucky and thankful,', 'because a stranger', 'took the time to help me.'], 'In the end, I felt lucky and thankful, because a stranger took the time to help me.'),
    ],
    model='I’m going to talk about the day when I lost my phone. It happened last summer, when I was on a trip to Vung Tau with my friends. We had lunch at a small restaurant near the beach, and then we walked back to our hotel. When I wanted to take a photo, I noticed that my phone was missing. I looked everywhere: in my bag, in my pockets and even in my shoes, but there was nothing. At first, I was angry with myself, because I am usually careful with my belongings. Then my friend lent me his phone, and I called my own number. Somebody answered! It was the owner of the restaurant. She said that a customer had found the phone under our table. I ran back, and she asked me for a description of it before she returned it to me. In the end, I felt lucky and thankful, because two strangers took the time to help me.',
)
SP3 = [
    ('Why do some people keep the things that they find?', '· vì sao có người giữ đồ nhặt được', 'I think some people … because … . Others … . For example, …',
     ['I think some people', 'don’t know', 'where they can', 'return the thing.'], "I think there are two kinds of people. Some want the money, and they tell themselves that nobody will know. Others are honest, but they don’t know where to return the thing. For example, there is no lost property desk in many shopping centres. In my view, more places should have one."),
    ('At what age should children look after their own belongings?', '· trẻ nên tự giữ đồ từ mấy tuổi', 'In my opinion, children can start when … . They should … themselves.',
     ['In my opinion,', 'children can start', 'when they are six or seven.', 'They can pack their bags themselves.'], "In my opinion, children can start when they are six or seven. At that age, they can pack their school bags themselves, but parents should check everything. Of course, they will lose something sometimes. However, that is a good way to learn, because nobody remembers a lesson better than a child with one glove."),
    ('How can technology help people to find lost things?', '· công nghệ giúp tìm đồ thất lạc thế nào', 'Today, people can … . For example, … . However, …',
     ['Today, people can', 'see their lost phone', 'on a map.', 'It saves a lot of time.'], "Today, people can see their lost phone on a map, and they can also make it ring. That saves a lot of time. In my town, people also use social media: somebody posts a photo of a lost bag, and everybody shares it. However, we shouldn’t depend on technology for everything. It is still important to be careful."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("My school <B> is really heavy today, because I’ve got six books in it.", ["bag", "receipt", "pocket", "key"]),
    ("I paid for the coffee with a card, because there was no cash in my <B>.", ["wallet", "receipt", "owner", "key"]),
    ("I can’t get into my flat! I’ve left my <B> at work.", ["key", "receipt", "belongings", "description"]),
    ("Sorry, I couldn’t call you. I left my <B> at home.", ["phone", "wallet", "receipt", "pocket"]),
    ("I’d like to return this shirt. — Of course. Can I see your <B>, please? You paid here yesterday, right?", ["receipt", "pocket", "stranger", "wallet"]),
    ("It was cold, so he walked with his hands in his <B>.", ["pockets", "receipts", "wallets", "keys"], "pocket = túi quần, túi áo"),
    ("Excuse me, we’re <B>. Could you show us the way to the station?", ["lost", "valuable", "found", "missing"]),
    ("I’ve looked in every room, but I can’t <B> my glasses.", ["find", "help", "claim", "return"]),
    ("You have to <B> the library books before 5 June.", ["return", "find", "help", "identify"]),
    ("These boxes are very heavy. Could you <B> me, please?", ["help", "find", "claim", "return"]),
    ("I left my umbrella on the train, so I went to the <B> office at the station.", ["lost property", "description", "receipt", "stranger"], None, "V1"),
    ("Please take all your <B> with you when you leave the train.", ["belongings", "descriptions", "strangers", "owners"], None, "V2"),
    ("The police asked me for a <B> of the man: his height, his hair and his clothes.", ["description", "receipt", "pocket", "belongings"], None, "V3"),
    ("All the suitcases were black, so I couldn’t <B> mine. They looked the same!", ["identify", "help", "look after", "lend"], None, "V4"),
    ("Is this your jacket? You can <B> it at the desk, but you have to show your student card.", ["claim", "lose", "forget", "help"], None, "V5"),
    ("There’s no name or phone number on this dog, so we can’t find its <B>.", ["owner", "stranger", "receipt", "description"]),
    ("Don’t leave your camera on the table. It’s very <B>! You paid 900 dollars for it.", ["valuable", "lost", "missing", "cheap"]),
    ("Hundreds of people are helping the police to <B> the missing boy.", ["search for", "look after", "hand in", "claim"]),
    ("Who’s going to <B> your cat when you’re on holiday? — My sister. She loves animals.", ["look after", "search for", "hand in", "look for"]),
    ("You don’t have to do this work <B>. Your friends can help you.", ["by yourself", "together", "with them", "on foot"], "by yourself = một mình, không ai giúp"),
]
TEST_G = [
    ("I’ve looked in the box, but there’s <B> in it. It’s empty!", ["nothing", "nobody", "anything", "nowhere"], "hộp trống → nothing (is + nothing)", "G1"),
    ("Nobody helped me with my homework. I did it <B>.", ["myself", "me", "yourself", "itself"], "I → myself", "G2"),
    ("<B> has left a black coat in the classroom. Whose is it?", ["Somebody", "Somewhere", "Nobody", "Anything"], "một người nào đó → somebody", "G3"),
    ("There’s <B> milk in the fridge, so I can’t make a cake.", ["no", "none", "not", "nothing"], "no + danh từ", "G4"),
    ("We wanted to sit down, but all the chairs were taken. There was <B> to sit.", ["nowhere", "nobody", "somewhere", "anything"], "không có chỗ nào → nowhere", "G5"),
    ("My son is only four, but he can put on his shoes by <B>.", ["himself", "him", "his", "itself"], "by + đại từ phản thân", "G6"),
    ("Everybody <B> ready. Let’s start the lesson.", ["is", "are", "am", "be"], "everybody + động từ số ít"),
    ("Did you meet <B> interesting at the party? — Yes, a famous writer!", ["anybody", "anywhere", "nobody", "anything"], "câu hỏi về người → anybody"),
    ("I didn’t eat <B> this morning, so I’m really hungry now.", ["anything", "nothing", "something", "anybody"], "câu phủ định (didn’t) → anything"),
    ("We didn’t need a teacher. We learned to cook <B>.", ["ourselves", "us", "ourself", "themselves"], "we → ourselves"),
    ("I’m bored. Let’s go <B> this evening: the cinema, or a café.", ["somewhere", "nowhere", "somebody", "something"], "một nơi nào đó → somewhere"),
    ("How many eggs have we got? — <B>. I used them all for the cake.", ["None", "No", "Nobody", "Not"], "đứng một mình, trả lời How many → None"),
    ("Be careful with that knife! Don’t cut <B>.", ["yourself", "you", "itself", "himself"], "chủ ngữ là you (câu mệnh lệnh) → yourself"),
    ("<B> knows the answer, not even the teacher.", ["Nobody", "Anybody", "Everybody", "Nothing"], "không ai, kể cả thầy cô → nobody"),
    ("My grandparents enjoyed <B> at the wedding. They danced all night!", ["themselves", "them", "theirselves", "ourselves"], "they → themselves"),
    ("I’ve looked for my passport <B>: in every room, in the car and at work.", ["everywhere", "nowhere", "everybody", "anything"], "khắp mọi nơi → everywhere"),
    ("There isn’t <B> at the front desk. Please wait a moment.", ["anyone", "no one", "someone", "nobody"], "câu phủ định (isn’t) → anyone"),
    ("Someone <B> knocking at the door. Can you open it?", ["is", "are", "have", "were"], "someone + động từ số ít (is knocking)"),
    ("Hello, everyone! There’s food on the table. Please help <B>.", ["yourselves", "yourself", "you", "ourselves"], "nói với nhiều người (everyone) → yourselves"),
    ("She has travelled around the world by <B>. She likes going alone.", ["herself", "her", "she", "himself"], "she → by herself"),
]
