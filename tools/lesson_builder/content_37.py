# -*- coding: utf-8 -*-
"""Lesson 37 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 37.
Listening: VOA Let's Learn English Lesson 46 "May I Borrow That?" (voa/37_p1.txt, full episode) and VOA Let's Learn English Level 2
Lesson 4 "Run Away With the Circus!" (voa/37_p2.txt, full episode).
Passage 3: Wikipedia, "The Literary Digest" and "George Gallup" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening form + table completion · multiple choice + choose TWO;
Reading TFNG + short answers · matching information + matching features · Yes/No/Not Given + multiple choice;
Writing Task 1 pie chart (survey) · Task 2 discuss both views."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 37
LESSON = dict(
    num="37", file="Lesson37_What_Do_Most_People_Want.html",
    title="What Do Most People Want?", h1="What do most people want?", h1sub="Both ideas are popular, but neither is perfect for everyone.",
    src="Lesson 37 · A1 → A2 · V23, V25, V60 · G79, G80, G81", icons="🗳️📋👥🔄👍💡",
    nav_vocab="🗳️", prev="36", vocab_tag="Teams · surveys · decisions · 20 words + extras",
    vocab_title="Working together and choosing · 20 lesson words + extras",
    grammar_tag="every · all · most · both · either · neither",
    g1_label="every or all?", g1_title="1 · every, all, most · both, either, neither",
    sp1_label="Part 1 · teams and choices", sp1_h3="Part 1 · Interview: teams, friends and choices", main="#00707a",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 36 ----------------
WARMUP = [
    ("Please speak more <B>. I can’t follow you.", ["slow", "slowly", "slowness"], "slowly", "Mô tả hành động speak → trạng từ slowly."),
    ("She is a very <B> driver.", ["careful", "carefully", "care"], "careful", "Trước danh từ driver → tính từ."),
    ("Nam plays football really <B>.", ["good", "goodly", "well"], "well", "Trạng từ của good là well."),
    ("I <B> my homework before dinner.", ["do always", "always do", "am always do"], "always do", "always đứng trước động từ thường."),
    ("Are you good <B> drawing?", ["at", "in", "for"], "at", "good at."),
    ("Listen <B> the teacher, please.", ["at", "for", "to"], "to", "listen to."),
    ("Her answer was very <B>.", ["clear", "clearly", "clearness"], "clear", "Sau be dùng tính từ."),
    ("I’m interested in <B> Japanese.", ["learn", "learning", "to learn"], "learning", "Sau giới từ dùng V-ing."),
    ("Speaking is my <B>. I always make mistakes.", ["strength", "improvement", "weakness"], "weakness", "weakness = điểm yếu."),
    ("The teacher gave me useful <B> on my essay.", ["feedback", "swimmer", "mistake"], "feedback", "feedback = nhận xét."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Teams and activities · đội và hoạt động", [
        ("team", "/tiːm/", "đội, nhóm", "a group of people who play or work together", "Our team won the match on Saturday.", "👥"),
        ("player", "/ˈpleɪə/", "người chơi, cầu thủ", "a person who plays a game or a sport", "Each player has a number on the shirt.", "🏃"),
        ("activity", "/ækˈtɪvəti/", "hoạt động", "something that you do for fun or to learn", "Swimming is a good activity for children.", "🎨"),
        ("equipment", "/ɪˈkwɪpmənt/", "thiết bị, dụng cụ", "the things that you need for a sport or a job", "The school has new sports equipment.", "🏐"),
        ("audience", "/ˈɔːdiəns/", "khán giả", "the people who watch a show or listen to a talk", "The audience laughed at every joke.", "👏"),
    ]),
    ("2 · Easy to mix up · dễ nhầm", [
        ("quiet", "/ˈkwaɪət/", "yên tĩnh", "with very little noise", "Please be quiet in the library.", "🤫"),
        ("quite", "/kwaɪt/", "khá, tương đối", "a little less than “very”", "The test was quite easy.", "🎚️"),
        ("lend", "/lend/", "cho mượn", "give something to a person for a short time", "Can you lend me your pen?", "📤"),
        ("borrow", "/ˈbɒrəʊ/", "mượn", "take something and give it back later", "Can I borrow your umbrella?", "📥"),
        ("cook", "/kʊk/", "đầu bếp, người nấu ăn; nấu ăn", "a person who makes food", "My uncle is a cook in a hotel.", "👩‍🍳"),
        ("cooker", "/ˈkʊkə/", "bếp (để nấu)", "a machine in the kitchen that makes food hot", "Turn off the cooker, please.", "🔥"),
    ]),
    ("3 · Asking people · hỏi ý kiến", [
        ("survey", "/ˈsɜːveɪ/", "khảo sát", "a list of questions for many people, to learn what they think", "We did a survey about free time.", "📋"),
        ("result", "/rɪˈzʌlt/", "kết quả", "the information that you get at the end of a test, game or survey", "The result of the survey was surprising.", "📊"),
        ("preference", "/ˈprefrəns/", "sở thích lựa chọn", "the thing that you like more than other things", "My preference is a window seat.", "💚"),
        ("suggestion", "/səˈdʒestʃən/", "gợi ý, đề xuất", "an idea that you give to other people", "Does anyone have a suggestion for lunch?", "💡"),
    ]),
    ("4 · Choosing together · cùng quyết định", [
        ("vote", "/vəʊt/", "bỏ phiếu", "show your choice in a group, for example with your hand or a card", "Let’s vote: who wants a picnic?", "🗳️"),
        ("decision", "/dɪˈsɪʒn/", "quyết định", "a choice that you make after you think about it", "It was a difficult decision.", "🧭"),
        ("agree", "/əˈɡriː/", "đồng ý", "have the same opinion as another person", "I agree with you. It’s a great idea.", "👍"),
        ("disagree", "/ˌdɪsəˈɡriː/", "không đồng ý", "have a different opinion from another person", "We often disagree about music.", "👎"),
    ]),
    ("5 · Working together · làm việc chung", [
        ("majority", "/məˈdʒɒrəti/", "đa số", "more than half of a group", "The majority of the class wanted a film.", "🌕"),
        ("minority", "/maɪˈnɒrəti/", "thiểu số", "the smaller part of a group", "Only a minority voted for the museum.", "🌘"),
        ("take turns", "/ˌteɪk ˈtɜːnz/", "thay phiên", "do something one after another", "The children take turns on the bike.", "🔄"),
        ("practise", "/ˈpræktɪs/", "luyện tập", "do something many times to do it better", "The band practises every Friday.", "🎸"),
    ]),
]

MATCH = {
    "left": ["survey", "result", "majority", "minority", "preference", "agree", "disagree", "vote", "take turns", "decision"],
    "right": [
        ("a", "do something one after another"),
        ("b", "more than half of a group"),
        ("c", "have a different opinion from another person"),
        ("d", "a list of questions for many people, to learn what they think"),
        ("e", "the thing that you like more than other things"),
        ("f", "a choice that you make after you think about it"),
        ("g", "have the same opinion as another person"),
        ("h", "the information that you get at the end of a test, game or survey"),
        ("i", "show your choice in a group, for example with your hand or a card"),
        ("j", "the smaller part of a group"),
    ],
    "key": {"1": "d", "2": "h", "3": "b", "4": "j", "5": "e", "6": "g", "7": "c", "8": "i", "9": "a", "10": "f"},
}

SPELL = [
    ("khảo sát", "survey", "L37-V1"), ("kết quả", "result", "L37-V2"), ("đa số", "majority", "L37-V3"),
    ("thiểu số", "minority", "L37-V4"), ("sở thích lựa chọn", "preference", "L37-V5"),
    ("quyết định (danh từ)", "decision", ""), ("bỏ phiếu", "vote", ""), ("không đồng ý", "disagree", ""), ("thay phiên (2 từ)", "take turns", ""), ("gợi ý, đề xuất", "suggestion", ""),
]

BANK = {
    "words": ["team", "player", "activity", "quiet", "quite", "lend", "borrow", "cook", "cooker", "practise"],
    "items": [
        ("There are eleven people in a football ", ".", "team"),
        ("Number 10 is the best ", " on the field. She has scored three goals.", "player"),
        ("Climbing is my favourite outdoor ", ".", "activity"),
        ("Shh! Please be ", ". The baby is asleep.", "quiet"),
        ("The film wasn’t perfect, but it was ", " good.", "quite"),
        ("I’ve lost my pen. Can you ", " me yours?", "lend"),
        ("Can I ", " your umbrella? I’ll give it back tomorrow.", "borrow"),
        ("My uncle is a ", " in a big hotel. He makes wonderful soup.", "cook"),
        ("Our new ", " is electric, so we don’t need gas.", "cooker"),
        ("The concert is next week, so we have to ", " every evening.", "practise"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("every · all · most · some", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>every</b> + N số ít + V số ít", "mỗi, mọi", "[[Every student takes]] a turn."],
        ["<b>all / most / some</b> + N số nhiều", "tất cả / hầu hết / một số", "[[Most students like]] music."],
        ["<b>all / most / some of</b> + the / my / them", "trong một nhóm cụ thể", "[[Most of the students]] in my class like music."],
    ], "everyone / everybody đi với động từ số ít: Everyone <b>likes</b> it. · every day = mỗi ngày, <b>all day</b> = cả ngày."),
    ("both · either · neither (chỉ dùng cho hai)", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>both</b> + N số nhiều", "cả hai (+ V số nhiều)", "[[Both games are]] popular."],
        ["<b>either</b> + N số ít", "một trong hai, cái nào cũng được", "You can choose [[either day]]."],
        ["<b>neither</b> + N số ít", "không cái nào trong hai (+ V số ít)", "[[Neither game is]] suitable for everyone."],
    ], "Với of: both <b>of them</b> · either <b>of them</b> · neither <b>of us</b>. Từ ba trở lên dùng all / none."),
    ("both … and · either … or · neither … nor", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>both</b> A <b>and</b> B", "cả A và B", "[[Both]] football [[and]] volleyball are popular."],
        ["<b>either</b> A <b>or</b> B", "hoặc A hoặc B", "We can play [[either]] inside [[or]] outside."],
        ["<b>neither</b> A <b>nor</b> B", "không A cũng không B", "[[Neither]] Lan [[nor]] Mai wants to sing."],
    ], "Dễ nhầm: <b>lend</b> me a pen (cho tôi mượn) · <b>borrow</b> a pen from you (mượn của bạn)."),
]
ERRORS = [
    ("Every students like music.", "Every student likes music."),
    ("Most of students are busy.", "Most students are busy."),
    ("Both game are fun.", "Both games are fun."),
    ("Neither games is easy.", "Neither game is easy."),
    ("Everyone are here.", "Everyone is here."),
    ("Can you borrow me a pen?", "Can you lend me a pen?"),
]

GP1 = [
    ("<B> student has a number.", ["All", "Every", "Most"], "Every", "Every + danh từ số ít (student has)."),
    ("<B> of my friends live near me. Only one lives far away.", ["Most", "Every", "Neither"], "Most", "Hầu hết → most of my friends."),
    ("I have two brothers. <B> of them are taller than me.", ["All", "Either", "Both"], "Both", "Hai người → both of them."),
    ("We have two tents, but <B> of them is big enough.", ["both", "neither", "either"], "neither", "Không cái nào trong hai → neither."),
    ("You can take <B> bus, the 7 or the 12. They both stop here.", ["either", "both", "all"], "either", "Cái nào trong hai cũng được → either + danh từ số ít."),
    ("Everybody <B> the new teacher.", ["like", "are liking", "likes"], "likes", "everybody + động từ số ít."),
    ("I want to visit both Hue <B> Hoi An.", ["or", "and", "nor"], "and", "both … and …"),
    ("Can I <B> your dictionary for five minutes?", ["borrow", "lend", "lending"], "borrow", "Mượn của người khác → borrow."),
]

GP1B = [
    ("", " football and volleyball are popular. (Both / Either)", "both", "Both", "L37-G1"),
    ("", " student takes a turn. (Every / All)", "every", "Every", "L37-G2"),
    ("You can organise ", " part. (either / both, one of two)", "either", "either", "L37-G3"),
    ("", " students like music. (Most / Every)", "most", "Most", "L37-G4"),
    ("Neither game ", " suitable for everyone.", "is", "is", "L37-G5"),
    ("Can you ", " us a speaker? (lend / borrow)", "lend", "lend", "L37-G6"),
    ("Neither Lan ", " Mai likes coffee.", "nor", "nor", ""),
    ("We can meet either on Friday ", " on Saturday.", "or", "or", ""),
]

GP2 = [
    ("Lan likes music. Mai likes music. → <b>Both Lan …</b>", "Both Lan and Mai like music.", "Both Lan and Mai like music"),
    ("This bag isn’t cheap. That bag isn’t cheap. → <b>Neither bag …</b>", "Neither bag is cheap.", "Neither bag is cheap"),
    ("All the students have a card. → <b>Every student …</b>", "Every student has a card.", "Every student has a card"),
    ("You can come on Monday, or you can come on Tuesday. → <b>You can come either …</b>", "You can come either on Monday or on Tuesday.",
     "You can come either on Monday or on Tuesday|You can come either on Monday or Tuesday|You can come either Monday or Tuesday"),
    ("Can I borrow your ruler? → <b>Can you lend …</b>", "Can you lend me your ruler?", "Can you lend me your ruler"),
    ("Nine of the ten players are here. → <b>Most of …</b>", "Most of the players are here.", "Most of the players are here|Most of the ten players are here"),
]

GP3 = [
    ("All student need a book.", "All students need a book.", "All students need a book", "all + danh từ số nhiều"),
    ("Both my sisters is teachers.", "Both my sisters are teachers.", "Both my sisters are teachers", "both + động từ số nhiều"),
    ("Everybody want to win.", "Everybody wants to win.", "Everybody wants to win", "everybody + động từ số ít"),
    ("Most the people here are kind.", "Most of the people here are kind.", "Most of the people here are kind|Most people here are kind", "most of + the + danh từ"),
    ("He borrowed me his bike.", "He lent me his bike.", "He lent me his bike", "cho mượn → lend (quá khứ: lent)"),
    ("You can have either tea and coffee.", "You can have either tea or coffee.", "You can have either tea or coffee", "either … or …"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA37", title="A birthday gift without money", src="../audio/L37_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English · Lesson 46: May I Borrow That?",
    blocks=[
        dict(type="form", title="PLANS FOR TONIGHT", example=("Event", "Marsha’s birthday"), rows=[
            ("Marsha needs", "a pen and ", "", "paper"),
            ("Place of the party", "a ", "", "restaurant"),
            ("Time", "tonight at ", " p.m.", "7|seven"),
            ("Anna’s problem", "no ", " until next week", "paycheck|paycheque"),
            ("Anna’s idea", "to make a ", "", "gift"),
        ]),
        dict(type="table", title="THE GIFT", head=["Who helps?", "What does Anna borrow?", "Notes"], rows=[
            ["Amelia", ("gap", "a favourite ", "", "stapler"), ("gap", "Anna must ", " it.", "return")],
            ["Jonathan", ("gap", "a pair of ", "", "scissors"), ("gap", "They are the ", " in the office.", "sharpest")],
            ["The result", ("gap", "an office supply ", "", "hat"), "The balloon helps friends to find Marsha."],
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["pen and paper I can borrow", "We are meeting at this restaurant tonight", "We are celebrating at 7pm tonight", "I don’t get my paycheck until next week",
                                "make her a gift", "may I borrow your stapler?", "please return it", "Can I borrow your scissors?", "the sharpest scissors in the office",
                                "your own office supply hat!"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB37", title="Is the circus an art?", src="../audio/L37_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Let’s Learn English Level 2 · Lesson 4: Run Away With the Circus!",
    blocks=[
        dict(type="mcq", items=[
            ("What is the subject of today’s show?", ["famous painters", "circus arts", "team sports"], 1),
            ("What does Pete think about circus performers at first?", ["They need better costumes.", "They are great artists.", "They are athletes with special skills."], 2),
        ]),
        dict(type="two", q="On which TWO points do Anna and Pete agree while they watch the young performers?", opts=[
            "The tickets are too expensive.", "The young people are amazing.", "Juggling is an easy skill.", "The performers are athletic.", "The tent is too small."], ans=(1, 3)),
        dict(type="two", q="Which TWO things do the performers Kate and Piper say?", opts=[
            "They perform to have fun, not to win.", "They want to work in a bigger circus.", "They learn to move in artistic ways.", "They practise for eight hours a day.", "They are afraid of falling."], ans=(0, 2)),
        dict(type="mcq", items=[
            ("What happens at the end of the show?", ["Pete says that Anna is right.", "Anna leaves the studio.", "Professor Bot disagrees with Anna."], 0),
        ]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["Today’s show is about Circus Arts!", "I think they’re athletes with interesting skills", "we can agree that these young people are amazing",
                                "Yes, I agree with you on that point", "This is simply performing and having fun", "in artistic ways", "You’re right, Anna"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "The Last Afternoon of Term"
P1 = [
    p1_syllabus(N),
    "On the last afternoon, both parts go well. The outdoor game lasts for thirty minutes, and neither team wins, because the result is three–three. Then everyone goes inside for the music quiz. Every group has to name ten songs, and most groups get at least seven. At four o’clock, the teacher brings in a chocolate cake. Nobody disagrees about that!",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The class can use every idea for the last afternoon.", "FALSE", "We cannot choose every suggestion …"),
        ("Some students would like to do something quiet inside.", "TRUE", "… some prefer a quiet activity indoors."),
        ("All students want to perform on stage.", "FALSE", "L37-R4 · … only a few want to perform in front of an audience."),
        ("Everyone has a chance to speak in the discussion.", "TRUE", "During the discussion, everyone takes turns speaking."),
        ("The survey makes the final decision for the class.", "FALSE", "The survey does not make the decision for us …"),
        ("The teacher takes part in the music quiz.", "NOT GIVEN", "Bài chỉ nói cô / thầy mang bánh vào lúc bốn giờ."),
    ]),
    dict(type="short", items=[
        ("Football and volleyball are not suitable for two of the students. What do these students have?", "injuries|an injury", "injuries", "", "L37-R2"),
        ("What do only a few students want to do in front of an audience?", "perform|to perform", "perform"),
        ("What final plan does the class choose?", "mixed activity afternoon|mixed activity", "mixed activity afternoon", "", "L37-R3"),
        ("What does the class borrow from another class?", "a speaker|speaker", "a speaker"),
        ("How long does the outdoor game last?", "thirty minutes|30 minutes|half an hour", "thirty minutes"),
        ("What does the teacher bring at four o’clock?", "a chocolate cake|chocolate cake|a cake|cake", "a chocolate cake"),
    ]),
]

P2_TITLE = "The Room on the Ground Floor"
P2 = [
    ("A", "There is a big room on the ground floor of our building. For years, it was full of old bikes and broken chairs, and nobody wanted to clean it. In March, Mr Phuc, the owner, finally took everything away. “You can use the room for anything you like,” he told us, “but you have to agree on one plan.” That was the difficult part!"),
    ("B", "Linh, a student on the fourth floor, had a good suggestion: a survey. She wrote five questions, and she and her little brother knocked on every door. Most people were friendly, and some even gave them cake. After a week, she had thirty-six answers. Neither of the two families on the top floor opened the door."),
    ("C", "The result surprised everyone. Only four people wanted a gym, and nobody wanted a café. The majority chose either a small library or a playroom for children. Mr Quang, a taxi driver, wanted the library, because he needed a quiet place to read. Mrs Hoa has three grandchildren, so she voted for the playroom."),
    ("D", "We all met in the car park on a Sunday evening. At first, everyone talked at the same time. Then Linh asked us to take turns, and both sides explained their ideas. Suddenly, Mr Quang smiled. “I drive my taxi at night, and I sleep in the afternoon,” he said. “The children can have the room after school, and I can read there in the morning.” Mrs Hoa agreed immediately."),
    ("E", "So the room is now both a playroom and a library. Every family gave something: a lamp, a box of toys or some books. At five o’clock, Mrs Hoa reads stories to the little ones, and in the morning the room is quiet. “We wanted a room,” Linh says, “but we got forty new friends as well.”"),
]
R2_BLOCKS = [
    dict(type="matchinfo", items=[
        ("the number of people who answered the questions", "B"),
        ("how two people found a plan for both sides", "D"),
        ("things that the families brought for the room", "E"),
        ("what was in the room before", "A"),
        ("ideas that were not popular", "C"),
    ]),
    dict(type="features", title="List of people", who="person", whos="people", any=True, list=[("A", "Linh"), ("B", "Mrs Hoa"), ("C", "Mr Phuc"), ("D", "Mr Quang")], items=[
        ("emptied the room", "C"),
        ("asked people to speak one after another", "A"),
        ("works at night", "D"),
        ("wrote the questions for the survey", "A"),
        ("reads to the children", "B"),
    ]),
]

# Passage 3: real facts from Wikipedia, "The Literary Digest" and "George Gallup" (en.wikipedia.org, read 23/12/2026); opinions = the writer's.
P3_TITLE = "Ten Million Questions"
P3_SRC = "Passage 3 · adapted from Wikipedia · The Literary Digest; George Gallup"
P3 = [
    ("A", "Can a survey of ten million people be wrong? In 1936, an American magazine learned the answer. The Literary Digest came out every week, and it was widely respected. Before each election for president, it asked a very large number of people one question: who are you going to vote for? It did this from 1916, and every time its answer was right. So in 1936, many people trusted the magazine again."),
    ("B", "That year, there were two main candidates: President Franklin Roosevelt and Alfred Landon, the governor of Kansas. The magazine sent questions to ten million people, and more than two million of them answered. The result looked clear. Landon was going to win easily, with about 57 percent of the votes. Then the real election came in November. Roosevelt won in every state except two."),
    ("C", "How could such a big survey be so wrong? The first problem was the list of names. The magazine asked its own readers, people with cars and people with telephones. In the 1930s, times were very hard, and people with enough money for a car, a telephone or a weekly magazine were much richer than the average American. So the survey asked too many rich people. The second problem was even bigger. Almost eight million people did not answer, and people with strong feelings against Roosevelt were more likely to write back. In my view, these missing answers are the most interesting part of the story. A survey can only hear the people who want to speak."),
    ("D", "At the same time, George Gallup did something very different. His company was only a year old, and he asked only about 50,000 people. But he chose them carefully, because he wanted a small group that looked like the whole country. His answer was Roosevelt, and he was right. After that, everyone knew his name. The Literary Digest was not so lucky: it closed in 1938."),
    ("E", "I do not think that the people at the magazine were lazy or stupid. They simply believed that more is always better. Many of us still make the same mistake today. We read that “most people” love a film or a restaurant, and we agree without thinking. In my opinion, a small survey of the right people is worth more than a big survey of the wrong ones. But even Gallup was not perfect. In 1948, he chose the wrong winner, because he stopped asking three weeks before the election. So my advice is simple. Listen to surveys, but always ask two questions first. Who did they ask? And who did not answer?"),
]
R3_BLOCKS = [
    dict(type="ynng", items=[
        ("The people who did not answer are the most interesting part of the story.", "YES", "In my view, these missing answers are the most interesting part of the story."),
        ("Gallup’s first company was too small.", "NOT GIVEN", "Tác giả chỉ nói công ty mới một năm tuổi, không nói công ty quá nhỏ."),
        ("The people at The Literary Digest failed because they were lazy.", "NO", "I do not think that the people at the magazine were lazy or stupid."),
        ("People today often believe surveys too easily.", "YES", "Many of us still make the same mistake today … we agree without thinking."),
        ("A bigger survey is always better than a smaller one.", "NO", "… a small survey of the right people is worth more than a big survey of the wrong ones."),
    ]),
    dict(type="mcq", items=[
        ("What do we learn about the magazine’s surveys before 1936?", ["They were only for car owners.", "Their results were always right.", "They came out every week."], 1),
        ("What happened in the election of 1936?", ["Landon won in most states.", "Both men won in the same number of states.", "Roosevelt won almost everywhere."], 2),
        ("Who did the magazine ask?", ["too many people with money", "only people without a telephone", "people from only two states"], 0),
        ("Why was Gallup’s answer wrong in 1948?", ["He asked too many people.", "He stopped asking too early.", "He only asked rich people."], 1),
    ]),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · A class survey (100–120 words)', h='Task 1 · What do the students want to do?',
    task=task_text('The pie chart below shows the results of a survey. One hundred students chose their favourite plan for the last afternoon of term.', words="100–120"),
    chart=dict(kind='pie', title='Favourite plans for the last afternoon of term (100 students)', unit='Percentage of students (%)', what='students',
               cats=['Sports games', 'A music show', 'A film', 'A picnic', 'No preference'], cat_head='Plan',
               pies=[('One hundred students', [35, 30, 15, 15, 5])]),
    outline=[
        ('Introduction', 'One sentence: what does the pie chart show? Say <b>how many</b> people answered.', 'What was the question? Who answered it?',
         ['The pie chart shows …', 'what 100 students wanted to do', 'on the last afternoon of term']),
        ('Overview', 'Start with <b>Overall, …</b> Use <b>both … and</b>. No numbers here.', 'Which two parts are the biggest? Which part is the smallest?',
         ['Overall, …', 'both sports and music were …', 'much more popular than the other plans', 'only a few …']),
        ('Details 1<br>The two biggest parts', 'Give the figures for the two most popular plans. Then add them together.', 'How many students chose each one? How many is that together?',
         ['the most popular choice', 'thirty-five percent of the students', 'almost as popular', 'Together, …']),
        ('Details 2<br>The smaller parts', 'Start with <b>In contrast, …</b> Use <b>neither … nor</b> for the film and the picnic.', 'Which two parts are the same size?',
         ['In contrast, neither a film nor a picnic was …', 'Each of them got only …', 'half of the figure for …', 'had no preference']),
    ],
    model=[
        'The pie chart shows what 100 students wanted to do on the last afternoon of term.',
        'Overall, both sports and music were much more popular than the other plans, and only a few students were happy with any plan.',
        'Sports games were the most popular choice, and thirty-five percent of the students voted for them. A music show was almost as popular, with thirty percent. Together, these two plans got the votes of sixty-five students, so they had a clear majority.',
        'In contrast, neither a film nor a picnic was a popular choice. Each of them got only fifteen percent, which is half of the figure for the music show. Finally, five students had no preference.',
    ], secs=1200, mn=100, mx=120, extra=[65, 100, 2],
)
W2 = dict(
    sub='Task 2 · Vote or follow a leader? (180–220 words)', h='Task 2 · How should a group make decisions?',
    task=('Some people think that a group should always vote before it makes a decision. Others believe that one leader should decide.<br>'
          '<b>Discuss both views and give your own opinion.</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Write both views in your own words. Then give your opinion.', 'What are the two ways to decide? Which one do I prefer?',
         ['Every group has to make decisions', 'Some people prefer to vote, while others …', 'In my view, … is usually the better way']),
        ('View 1<br>Voting', 'Start with <b>On the one hand, …</b> Give two reasons + an example. Use <b>every / nobody / most</b>.', 'Why is voting a good idea?',
         ['On the one hand, voting is fair', 'Every person has one vote', 'For example, …', 'everybody came to help']),
        ('View 2<br>One leader', 'Start with <b>On the other hand, …</b> Give two reasons + an example.', 'When is a leader useful?',
         ['On the other hand, …', 'decide much more quickly', 'In an emergency, …', 'more experience']),
        ('My view', 'Start with <b>In my opinion, …</b> Say when each way is better. Mention the <b>majority</b> and the <b>minority</b>.', 'Which way is better for most groups?',
         ['In my opinion, …', 'when they have enough time', 'the majority should listen to the minority', 'a plan that both sides can accept']),
        ('Conclusion', 'Say your opinion again in different words. No new ideas.', 'What is my final answer?',
         ['In conclusion, both ways have advantages', 'useful in an emergency', 'fairer for most decisions']),
    ],
    model=[
        'Every group has to make decisions, and there are two common ways to do this. Some people prefer to vote, while others want one leader to decide. In my view, voting is usually the better way.',
        'On the one hand, voting is fair. Every person has one vote, so nobody feels less important than the others. People also work harder when they choose a plan themselves. For example, most students in my class voted for a music evening last year, and everybody came to help.',
        'On the other hand, a leader can decide much more quickly. In an emergency, neither a long discussion nor a survey is useful. A leader may also have more experience. When a football team is losing, for example, the players do not vote. They listen to their coach.',
        'In my opinion, the best way depends on the situation, but most decisions in daily life are not urgent. For this reason, groups should vote when they have enough time. Of course, the majority should also listen to the minority and look for a plan that both sides can accept.',
        'In conclusion, both ways have advantages. A leader is useful in an emergency, but voting is fairer for most decisions at school, at work and at home.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("the results of a survey", "kết quả khảo sát"), ("the most popular choice", "lựa chọn được yêu thích nhất"), ("vote for", "bỏ phiếu cho"), ("almost as popular", "gần như được yêu thích bằng"),
              ("a clear majority", "đa số rõ ràng"), ("only a few students", "chỉ một vài học sinh"), ("each of them", "mỗi thứ trong số đó"), ("half of the figure for", "một nửa con số của"),
              ("have no preference", "không có lựa chọn riêng"), ("together, …", "cộng lại, …")],
    t1_gram=[("<b>Most / Some</b> + N số nhiều + V", "Nói về phần lớn, một phần", "Most visitors came by bus."),
             ("<b>Both</b> A <b>and</b> B + were", "Hai lựa chọn cùng cao", "Both tea and coffee were popular drinks."),
             ("<b>Neither</b> A <b>nor</b> B + was", "Hai lựa chọn cùng thấp", "Neither milk nor juice was a popular drink.")],
    t1_err=("Both football and tennis was popular.", "Both football and tennis were popular.", "both … and … đi với động từ số nhiều."),
    t2_words=[("make a decision", "đưa ra quyết định"), ("a fair way", "cách công bằng"), ("have one vote", "có một phiếu"), ("feel less important", "thấy mình kém quan trọng"),
              ("in an emergency", "trong trường hợp khẩn cấp"), ("have more experience", "có nhiều kinh nghiệm hơn"), ("depend on the situation", "tùy vào tình huống"), ("not urgent", "không gấp"),
              ("the majority and the minority", "đa số và thiểu số"), ("accept a plan", "chấp nhận một kế hoạch")],
    t2_gram=[("<b>Every</b> + N số ít + V số ít", "Nói chung cho mọi người", "Every worker has a different idea."),
             ("<b>Most</b> people + V", "Nói về phần lớn mọi người", "Most people like short meetings."),
             ("<b>Both</b> A <b>and</b> B + V số nhiều", "Hai bên cùng …", "Both parents and teachers want children to be happy.")],
    t2_err=("Every people have an opinion.", "Everyone has an opinion.", "every đi với danh từ số ít; mọi người = everyone + V số ít."),
)

# ---------------- speaking ----------------
SP1 = [
    ('Do you prefer working alone or in a team?', '· bạn thích làm một mình hay theo nhóm', 'I prefer … , because everyone / nobody …',
     ['I prefer working', 'in a team,', 'because everyone', 'has different ideas.'], "I prefer working in a team, because everyone has different ideas. Last month, my partner and I prepared a talk together, and both of us enjoyed it."),
    ('What do most people in your town do in the evening?', '· buổi tối đa số người ở chỗ bạn làm gì', 'Most people … . Some of them …',
     ['Most people', 'in my town', 'walk by the lake.', 'Some of them play badminton.'], "Most people in my town walk by the lake in the evening. Some of them also play badminton, and almost every child has a bike."),
    ('Do you and your best friend like the same things?', '· bạn và bạn thân có thích giống nhau không', 'Both of us … , but neither of us …',
     ['Both of us', 'love music,', 'but neither of us', 'can sing!'], "Not always. Both of us love music, but neither of us can sing! My friend likes football, and I prefer reading comics at home."),
    ('Do you often lend things to your friends?', '· bạn có hay cho bạn bè mượn đồ không', 'Yes, I often lend … , because …',
     ['Yes, I often', 'lend my books', 'to my friends,', 'because most of them give them back.'], "Yes, I often lend my books to my friends, because most of them give them back. But one friend borrowed my umbrella and lost it!"),
    ('How does your family choose what to eat?', '· gia đình bạn chọn món ăn thế nào', 'We take turns. Every evening, …',
     ['We take turns.', 'Every evening,', 'a different person', 'chooses the meal.'], "We take turns. Every evening, a different person chooses the meal. My brother always wants noodles, so all of us know his choice before he speaks!"),
]
CUE = dict(
    h='Part 2 · Describe a decision that you made with other people',
    card='Describe a decision that you made with other people.',
    points=['what the decision was about', 'who was in the group', 'what different ideas people had'],
    explain='and explain how everyone agreed in the end.',
    lines=[
        ('What it was about', '· quyết định về việc gì', 'We had to decide … . There were two …',
         ['We had to decide', 'where to go', 'for our summer trip.', 'There were two options.'], 'Last summer, we had to decide where to go for our family trip. There were two options.'),
        ('Who was there', '· có những ai', 'There were … of us: …',
         ['There were eight of us,', 'and all of us', 'are cousins', 'from the same family.'], 'There were eight of us, and all of us are cousins from the same family.'),
        ('Different ideas', '· các ý kiến khác nhau', 'Most of us wanted … , but … preferred …',
         ['Most of us', 'wanted to swim,', 'but two cousins', 'preferred the mountains.'], 'Most of us wanted to swim, but two cousins preferred the mountains.'),
        ('How we agreed', '· vì sao mọi người đồng ý', 'In the end, we … , so both groups …',
         ['In the end,', 'we chose a beach', 'near a small mountain,', 'so both groups were happy.'], 'In the end, we chose a beach near a small mountain, so both groups were happy.'),
    ],
    model='I’d like to talk about a decision that I made with my cousins last summer. Every year, all the cousins in my family go on a short trip together. There were eight of us, and we had to choose between two places: the beach and the mountains. Most of us wanted to swim, but two cousins preferred the mountains. At first, everybody talked at the same time, and nobody listened. Then my oldest cousin asked us to take turns. After that, we voted, and the result was six votes for the beach and two for the mountains. But we didn’t want to forget the minority. In the end, we chose a beach near a small mountain, so both groups were happy. We swam in the morning, and we climbed the mountain in the afternoon. I learned something useful from that decision. The majority can win a vote, but a good team finds a plan for everyone.',
)
SP3 = [
    ('Is it better to make decisions alone or with other people?', '· tự quyết định hay quyết định cùng người khác', 'It depends on … . For small things, … . For big things, …',
     ['It depends', 'on the decision.', 'Most people can choose', 'small things alone.'], "It depends on the decision. For small things, such as clothes, most people can decide alone. For big things, I think it is better to ask other people, because they often see a different side. For example, before I chose my course, I asked both my parents and my teacher, and all of them gave me useful advice."),
    ('Why do many companies use surveys?', '· vì sao nhiều công ty dùng khảo sát', 'They want to know … . For example, … . However, …',
     ['They want to know', 'what their customers', 'really think', 'about the service.'], "Companies use surveys because they want to know what their customers really think. For example, after I buy something online, I always get a few questions about the service. Most customers don’t answer, so the result is not always accurate. However, it is cheaper to ask people first than to make something that nobody wants."),
    ('Should a group always listen to the minority?', '· nhóm có nên luôn lắng nghe thiểu số không', 'Yes, I think so. The majority … , but the minority …',
     ['Yes, I think so.', 'The majority usually decides,', 'but the minority', 'often has a good reason.'], "Yes, I think so. The majority usually decides, but the minority often has a good reason. For example, two students in my class can’t eat meat, so we always choose a restaurant with food for everyone. Of course, neither side can have everything, but people feel happier when others listen to them."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("Our football <B> has eleven players and a new coach.", ["team", "audience", "survey", "decision"]),
    ("She’s the best basketball <B> in our school. She scored thirty points last night.", ["player", "cook", "swimmer", "audience"]),
    ("What’s your favourite outdoor <B>? — Climbing. I go every weekend.", ["activity", "cooker", "audience", "result"]),
    ("The library is very <B>, so it’s a good place to study.", ["quiet", "quite", "noisy", "quietly"]),
    ("The exam was <B> difficult, but it wasn’t too bad.", ["quite", "quiet", "quietly", "quieter"]),
    ("I’ve forgotten my pen. Could you <B> me one, please?", ["lend", "borrow", "vote", "practise"]),
    ("Can I <B> your bike this afternoon? I’ll bring it back before six.", ["borrow", "lend", "vote", "agree"]),
    ("The restaurant has a new <B>, and he makes fantastic soup.", ["cook", "cooker", "player", "team"]),
    ("Be careful! Don’t touch the <B>. It’s still very hot.", ["cooker", "cook", "survey", "result"]),
    ("Our concert is next week, so the band has to <B> every evening.", ["practise", "disagree", "lend", "borrow"]),
    ("We did a <B> at our school: 300 students answered five questions about their free time.", ["survey", "decision", "team", "minority"], None, "V1"),
    ("What was the <B> of the match? — Three–one. We lost again!", ["result", "preference", "survey", "activity"], None, "V2"),
    ("Twenty-five of the thirty students want a picnic, so the <B> want to go outside.", ["majority", "minority", "audience", "preference"], None, "V3"),
    ("Ninety people in the office drink coffee, and only three drink tea. Tea drinkers are a small <B>.", ["minority", "majority", "decision", "result"], None, "V4"),
    ("We can sit inside or outside. Do you have a <B>? — Yes, outside, please.", ["preference", "result", "survey", "majority"], None, "V5"),
    ("I think this hotel is too expensive. — I <B>! Let’s find a cheaper one.", ["agree", "disagree", "lend", "practise"]),
    ("My sister and I often <B> about music. She loves rock, and I hate it.", ["disagree", "agree", "practise", "borrow"]),
    ("Let’s <B>. Who wants pizza? Put up your hand! And who wants noodles?", ["vote", "borrow", "disagree", "lend"]),
    ("There’s only one computer, so the children have to <B>: ten minutes each.", ["take turns", "take photos", "take off", "take medicine"]),
    ("I have two job offers. It’s a difficult <B>, but I have to choose before Friday.", ["decision", "survey", "audience", "minority"]),
]
TEST_G = [
    ("<B> Nam and Long are in the basketball team. They practise together on Fridays.", ["Both", "Either", "Neither", "Every"], "both … and … + động từ số nhiều", "G1"),
    ("<B> student has to bring a photo tomorrow.", ["Every", "All", "Most", "Both"], "every + danh từ số ít (student has)", "G2"),
    ("We have two free rooms. You can use <B> one, because I don’t need them today.", ["either", "both", "neither", "all"], "cái nào trong hai cũng được → either + số ít", "G3"),
    ("<B> students like music, but a few of them prefer sport.", ["Most", "Every", "Neither", "Each"], "most + danh từ số nhiều", "G4"),
    ("I’ve tried on two jackets, but neither jacket <B> the right size.", ["is", "are", "be", "were"], "neither + danh từ số ít + is", "G5"),
    ("Could you <B> me your charger? My phone is dead.", ["lend", "borrow", "borrowed", "lending"], "cho mượn → lend me …", "G6"),
    ("Everybody <B> the answer. It’s so easy!", ["knows", "know", "are knowing", "knowing"], "everybody + động từ số ít"),
    ("I have two sisters, and <B> of them live in Da Nang.", ["both", "either", "every", "neither"], "hai người, động từ số nhiều (live) → both of them"),
    ("I asked two people, but <B> of them knew the way. So we’re still lost!", ["neither", "both", "either", "all"], "không ai trong hai người → neither of them"),
    ("You can pay with either cash <B> a card.", ["or", "and", "nor", "but"], "either … or …"),
    ("She speaks both French <B> Spanish.", ["and", "or", "nor", "but"], "both … and …"),
    ("<B> of the people at the party were my friends, but I didn’t know two or three of them.", ["Most", "Every", "Neither", "Both"], "most of the people = hầu hết"),
    ("Every room in this hotel <B> a sea view.", ["has", "have", "are having", "having"], "every + danh từ số ít + has"),
    ("<B> my friends came to my party. Nobody was missing!", ["All", "Every", "Neither", "Either"], "all my friends (không dùng every + my)"),
    ("May I <B> your umbrella? I’ll give it back tomorrow.", ["borrow", "lend", "borrowing", "lent"], "mượn → borrow; sau may dùng V1"),
    ("I’m so tired! I worked <B> day, from seven in the morning until eight at night.", ["all", "every", "most", "both"], "all day = cả ngày"),
    ("I brush my teeth <B> morning, and then I have breakfast.", ["every", "all", "most", "both"], "every morning = mỗi buổi sáng"),
    ("Neither the blue shirt <B> the green one is big enough for me.", ["nor", "and", "but", "so"], "neither … nor …"),
    ("Most <B> drink coffee in the morning, but I prefer tea.", ["people", "of people", "the people", "person"], "most + danh từ số nhiều, không có of / the"),
    ("Which bus goes to the station, the 6 or the 9? — <B>. They stop there at the same time.", ["Either", "Neither", "Every", "Most"], "xe nào trong hai cũng được → either"),
]
