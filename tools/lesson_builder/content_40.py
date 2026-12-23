# -*- coding: utf-8 -*-
"""Lesson 40 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 40.
Listening: VOA Learning English "In Cyprus, Former Pilot Makes Halloumi Cheese the Old Ways" (voa/40_p1.txt, 0–69.4 s and 152.7–308.0 s, 27 February 2024) and
"Newseum to Close after Years of Difficulties" (voa/40_p2.txt, 0–174.3 s, 206.1–255.4 s and the last line, 27 December 2019).
Passage 3: Wikipedia, "Johann Carolus", "Acta Diurna", "History of newspaper publishing", "Post- och Inrikes Tidningar" (facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening note + flow-chart completion · choose TWO ×2 + matching;
Reading TFNG + flow-chart completion · matching headings + matching features · summary with a word list + choose TWO ×2;
Writing Task 1 process diagram (passive) · Task 2 positive or negative development."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text, VN_DIAGRAM

N = 40
LESSON = dict(
    num="40", file="Lesson40_How_Is_the_News_Made.html",
    title="How Is the News Made?", h1="How is the news made?", h1sub="Every article is checked before it is published.",
    src="Lesson 40 · A1 → A2 · V16, V35 · G21, G22, G37", icons="📰📺🎤🖨️🌐📡",
    nav_vocab="📰", prev="39", vocab_tag="News · media · facts · 20 words + extras",
    vocab_title="Media, news and how things are made · 20 lesson words + extras",
    grammar_tag="is made · are checked · was included · were interviewed",
    g1_label="is, are, was, were + V3", g1_title="1 · Passive: present and past simple",
    sp1_label="Part 1 · news and media", sp1_h3="Part 1 · Interview: news, TV and websites", main="#37474f",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 39 ----------------
WARMUP = [
    ("If it <B> tomorrow, we’ll play football inside.", ["rains", "will rain", "rained"], "rains", "Sau if dùng hiện tại đơn, không dùng will."),
    ("We want to save the lake <B> many birds live there.", ["so", "because", "but"], "because", "Lý do → because."),
    ("When the rain <B>, we’ll walk the dog.", ["will stop", "stopped", "stops"], "stops", "Sau when (tương lai) dùng hiện tại đơn."),
    ("The shop was closed, <B> we went to the market.", ["so", "because", "when"], "so", "Kết quả → so."),
    ("If I <B> you, I’d buy the cheaper bag.", ["am", "were", "will be"], "were", "Khuyên người khác: If I were you, I would …"),
    ("If you run on the ice, you <B>.", ["fell", "falling", "will fall"], "will fall", "If + hiện tại đơn, will + V."),
    ("If we had a bigger garden, we <B> a dog.", ["would get", "will get", "got"], "would get", "Điều tưởng tượng: If + quá khứ đơn, would + V."),
    ("Don’t throw away that jar. We can <B> it for sugar.", ["reduce", "reuse", "protect"], "reuse", "reuse = dùng lại."),
    ("This old tree is the <B> of hundreds of insects and birds.", ["pollution", "volunteer", "habitat"], "habitat", "habitat = môi trường sống."),
    ("Twenty <B> cleaned the beach for free last Sunday.", ["volunteers", "gloves", "farms"], "volunteers", "volunteer = tình nguyện viên."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · What we read and watch · phương tiện", [
        ("newspaper", "/ˈnjuːzˌpeɪpə/", "báo giấy", "large sheets of paper with news, new every day or every week", "My grandfather reads the newspaper with his morning coffee.", "📰"),
        ("magazine", "/ˌmæɡəˈziːn/", "tạp chí", "a thin book with photos and stories that comes out every week or every month", "She bought a fashion magazine at the station.", "📖"),
        ("TV channel", "/ˌtiː ˈviː ˌtʃænl/", "kênh truyền hình", "a television station with its own programmes", "Which TV channel is the football match on?", "📺"),
        ("programme", "/ˈprəʊɡræm/", "chương trình", "something that you watch on TV or listen to on the radio", "My favourite programme starts at eight.", "🎬"),
        ("website", "/ˈwebsaɪt/", "trang web", "a group of pages on the internet", "The timetable is on the school website.", "🌐"),
        ("social media", "/ˌsəʊʃl ˈmiːdiə/", "mạng xã hội", "websites and apps where people share news, photos and messages", "Many people follow the news on social media.", "📱"),
    ]),
    ("2 · What is in it · nội dung", [
        ("news", "/njuːz/", "tin tức", "new information about things that have just happened", "The news is on at seven every evening.", "🗞️"),
        ("article", "/ˈɑːtɪkl/", "bài báo", "a piece of writing in a newspaper, in a magazine or on a website", "I read an interesting article about elephants.", "📄"),
        ("report", "/rɪˈpɔːt/", "bài tường thuật; bản tin", "a description of an event for readers or listeners", "He wrote a report about the fire.", "📝"),
        ("headline", "/ˈhedlaɪn/", "tiêu đề báo", "the title of a newspaper story, in big letters", "The headline was “Snow in May!”", "🔠"),
        ("advertisement", "/ədˈvɜːtɪsmənt/", "quảng cáo", "a picture, a text or a short film that tries to sell something", "I saw an advertisement for a new phone.", "📢"),
        ("interview", "/ˈɪntəvjuː/", "phỏng vấn", "a meeting where someone asks a person questions for a report", "The interview with the singer was very funny.", "🎤"),
    ]),
    ("3 · People · con người", [
        ("journalist", "/ˈdʒɜːnəlɪst/", "nhà báo", "a person who writes or speaks about the news as a job", "The journalist asked the head teacher five questions.", "🧑‍💻"),
        ("editor", "/ˈedɪtə/", "biên tập viên", "a person who checks and chooses the articles before other people read them", "The editor changed two words in my article.", "🖊️"),
        ("audience", "/ˈɔːdiəns/", "độc giả hoặc khán giả", "the people who watch, listen to or read something", "This programme has a young audience.", "👥"),
    ]),
    ("4 · True or not? · đúng hay sai", [
        ("fact", "/fækt/", "sự thật", "something that is true", "It’s a fact that elephants can swim.", "✅"),
        ("opinion", "/əˈpɪnjən/", "ý kiến", "what a person thinks about something", "In my opinion, the film was too long.", "💭"),
        ("source", "/sɔːs/", "nguồn", "the person, book or website that gives you information", "Always check the source of a story.", "🔎"),
        ("reliable", "/rɪˈlaɪəbl/", "đáng tin cậy", "that you can trust", "Is this website reliable?", "🤝"),
    ]),
    ("5 · From idea to reader · quy trình", [
        ("process", "/ˈprəʊses/", "quy trình", "a number of steps that you do in order to make something", "Making cheese is a long process.", "🔄"),
        ("print", "/prɪnt/", "in", "put words or pictures on paper with a machine", "Can you print this page for me?", "🖨️"),
        ("publish", "/ˈpʌblɪʃ/", "xuất bản; đăng", "make a book, an article or a magazine, so people can read it", "They publish a new magazine every month.", "📚"),
        ("broadcast", "/ˈbrɔːdkɑːst/", "phát sóng", "send out a programme on TV, on the radio or online", "The match is broadcast in forty countries.", "📡"),
    ]),
]

MATCH = {
    "left": ["headline", "editor", "interview", "source", "fact", "opinion", "broadcast", "advertisement", "website", "audience"],
    "right": [
        ("a", "what a person thinks about something"),
        ("b", "a picture, a text or a short film that tries to sell something"),
        ("c", "the title of a newspaper story, in big letters"),
        ("d", "a group of pages on the internet"),
        ("e", "the person, book or website that gives you information"),
        ("f", "the people who watch, listen to or read something"),
        ("g", "a person who checks and chooses the articles before other people read them"),
        ("h", "something that is true"),
        ("i", "send out a programme on TV, on the radio or online"),
        ("j", "a meeting where someone asks a person questions for a report"),
    ],
    "key": {"1": "c", "2": "g", "3": "j", "4": "e", "5": "h", "6": "a", "7": "i", "8": "b", "9": "d", "10": "f"},
}

SPELL = [
    ("tiêu đề báo", "headline", "L40-V1"), ("biên tập viên", "editor", "L40-V2"), ("phỏng vấn", "interview", "L40-V3"),
    ("nguồn", "source", "L40-V4"), ("sự thật", "fact", "L40-V5"),
    ("ý kiến", "opinion", ""), ("quảng cáo", "advertisement", ""), ("nhà báo", "journalist", ""), ("xuất bản; đăng", "publish", ""), ("đáng tin cậy", "reliable", ""),
]

BANK = {
    "words": ["newspaper", "magazine", "TV channel", "programme", "news", "article", "journalist", "print", "publish", "report"],
    "items": [
        ("My father buys a ", " every morning and reads it on the train.", "newspaper"),
        ("This is a monthly ", " for teenagers. It has sixty pages and a lot of photos.", "magazine"),
        ("This ", " shows only sport, all day and all night.", "TV channel"),
        ("My favourite ", " is on at eight. It’s about two funny detectives.", "programme"),
        ("Have you heard the ", "? Our school has won the competition!", "news"),
        ("I’m reading an ", " about healthy food on this website.", "article"),
        ("The ", " interviewed three players after the match.", "journalist"),
        ("Can I ", " these two pages? — Sorry, there’s no paper in the machine.", "print"),
        ("They will ", " her new book in five countries next year.", "publish"),
        ("The police officer wrote a ", " about the accident.", "report"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("Bị động hiện tại đơn: am / is / are + V3", ["Mẫu", "Dùng khi", "Ví dụ"], [
        ["<b>is</b> + V3", "chủ ngữ số ít (và news, work …)", "The magazine [[is produced]] by students."],
        ["<b>are</b> + V3", "chủ ngữ số nhiều", "The articles [[are checked]] every week."],
        ["<b>Is / Are</b> … V3? · <b>isn’t / aren’t</b> V3", "câu hỏi, phủ định", "[[Is]] it [[printed]] here? — No, it [[isn’t printed]] here."],
    ], "Dùng bị động khi việc làm quan trọng hơn người làm. Muốn nói ai làm: <b>by</b> + người (by students)."),
    ("Bị động quá khứ đơn: was / were + V3", ["Mẫu", "Dùng khi", "Ví dụ"], [
        ["<b>was</b> + V3", "số ít, việc đã xong", "A report about the garden [[was included]] last month."],
        ["<b>were</b> + V3", "số nhiều", "Several students [[were interviewed]]."],
        ["<b>Was / Were</b> … V3?", "câu hỏi", "When [[was]] this photo [[taken]]? — In 2010."],
    ], "V3 hay gặp: write → <b>written</b> · take → <b>taken</b> · make → <b>made</b> · send → <b>sent</b> · sell → <b>sold</b> · speak → <b>spoken</b> · build → <b>built</b> · choose → <b>chosen</b>."),
    ("Mở rộng: đang được … · đã được …", ["Mẫu", "Nghĩa", "Ví dụ"], [
        ["<b>is / are being</b> + V3", "đang được làm lúc này", "The next issue [[is being prepared]]."],
        ["<b>has / have been</b> + V3", "đã được làm xong (không nói lúc nào)", "The interviews [[have been completed]]."],
        ["chủ động ↔ bị động", "tân ngữ trở thành chủ ngữ", "An editor [[checks]] the articles. ↔ The articles [[are checked]] by an editor."],
    ], "Nhìn từ chỉ thời gian: every week → is / are · last month → was / were · at the moment → is / are being · already, yet → has / have been."),
]
ERRORS = [
    ("The magazine is produce by students.", "The magazine is produced by students."),
    ("English speaks in this shop.", "English is spoken in this shop."),
    ("The articles was checked yesterday.", "The articles were checked yesterday."),
    ("This book was wrote by a journalist.", "This book was written by a journalist."),
    ("The photo was taken from my sister.", "The photo was taken by my sister."),
    ("Did the letter sent last week?", "Was the letter sent last week?"),
]

GP1 = [
    ("This programme <B> by millions of people every evening.", ["watches", "is watched", "is watching"], "is watched", "Chương trình được xem → is + V3."),
    ("These cars <B> in Japan and sold all over the world.", ["are made", "made", "are making"], "are made", "These cars (số nhiều), được làm ra → are made."),
    ("My bike <B> last night, so I walked to school.", ["stole", "is stolen", "was stolen"], "was stolen", "last night → was + V3."),
    ("The photos were taken <B> a student.", ["by", "from", "of"], "by", "Nói ai làm: by + người."),
    ("<B> English spoken in this hotel?", ["Does", "Is", "Do"], "Is", "Câu hỏi bị động: Is + chủ ngữ + V3?"),
    ("The invitations <B> two days ago.", ["sent", "are sent", "were sent"], "were sent", "two days ago, số nhiều → were + V3."),
    ("The news <B> every hour on this channel.", ["is broadcast", "are broadcast", "were broadcast"], "is broadcast", "news là danh từ không đếm được → is."),
    ("The new library is being <B> at the moment.", ["building", "built", "build"], "built", "is being + V3 = đang được xây."),
]

GP1B = [
    ("The magazine ", " produced by students every month. (be)", "is", "is", "L40-G1"),
    ("Articles are ", " by an editor. (check)", "checked", "checked", "L40-G2"),
    ("A report ", " included last month. (be)", "was", "was", "L40-G3"),
    ("Several students were ", ". (interview)", "interviewed", "interviewed", "L40-G4"),
    ("The next issue is being ", ". (prepare)", "prepared", "prepared", "L40-G5"),
    ("The interviews have been ", ". (complete)", "completed", "completed", "L40-G6"),
    ("This story was ", " by a girl of twelve. (write)", "written", "written", ""),
    ("Our photos were ", " in the park. (take)", "taken", "taken", ""),
]

GP2 = [
    ("Students write the reports. → <b>The reports …</b>", "The reports are written by students.", "The reports are written by students"),
    ("An editor checks every article. → <b>Every article …</b>", "Every article is checked by an editor.", "Every article is checked by an editor"),
    ("They printed the magazine yesterday. → <b>The magazine …</b>", "The magazine was printed yesterday.", "The magazine was printed yesterday|The magazine was printed by them yesterday|The magazine was printed yesterday by them"),
    ("Somebody stole my bag last night. → <b>My bag …</b>", "My bag was stolen last night.", "My bag was stolen last night|My bag was stolen by somebody last night|My bag was stolen last night by somebody"),
    ("Where do they make these phones? → <b>Where are …</b>", "Where are these phones made?", "Where are these phones made"),
    ("They don’t sell newspapers here. → <b>Newspapers …</b>", "Newspapers aren’t sold here.", "Newspapers aren’t sold here|Newspapers are not sold here"),
]

GP3 = [
    ("The news are broadcast at seven.", "The news is broadcast at seven.", "The news is broadcast at seven", "news không đếm được → is"),
    ("These shoes made in Italy.", "These shoes are made in Italy.", "These shoes are made in Italy|These shoes were made in Italy", "bị động phải có be: are / were made"),
    ("Our school was build in 1990.", "Our school was built in 1990.", "Our school was built in 1990", "build → built (V3)"),
    ("Is breakfast include in the price?", "Is breakfast included in the price?", "Is breakfast included in the price", "is + V3: included"),
    ("The winner was choose by the audience.", "The winner was chosen by the audience.", "The winner was chosen by the audience", "choose → chosen (V3)"),
    ("When did this photo taken?", "When was this photo taken?", "When was this photo taken", "câu hỏi bị động: was + chủ ngữ + V3"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA40", title="A pilot who makes cheese", src="../audio/L40_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · In Cyprus, Former Pilot Makes Halloumi Cheese the Old Ways (2024, excerpts)",
    blocks=[
        dict(type="notes", title="PANTELIS PANTELI AND HIS CHEESE", sections=[
            ("A winter night in Nicosia", [("A lot of people were waiting for him in a public ", " area.", "parking")]),
            ("His first career", [("He was a ", " until 2013. Then the company started closing down.", "pilot")]),
            ("Halloumi cheese", [("It can be eaten raw or cooked, for example over a ", ".", "fire"),
                                  ("After medicines, it is the ", " largest export of the island.", "second|2nd")]),
            ("His first cheese", [("It was made in a small pot in the family’s ", ".", "garage")]),
        ]),
        dict(type="flow", title="HOW HIS CHEESE IS MADE", steps=[
            "Ewe’s milk (milk from a female sheep) is cooked with rennet.",
            ("The liquid milk becomes ", ".", "solid"),
            ("The cheese rests. Then it is ", " and heated again.", "cut"),
            ("Some ", " is added.", "salt"),
            ("The cheese is put in brine (salty water) for a few ", ".", "hours"),
            ("Customers are told about the place of sale in ", " online.", "videos"),
            "All the cheese is usually sold very quickly.",
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["public parking area", "a career as a pilot", "over a fire", "second largest export", "in our garage",
                                "to a solid form", "cut and reheated", "adds salt", "for a few hours", "He makes videos"])

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB40", title="Goodbye to a news museum", src="../audio/L40_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · Newseum to Close after Years of Difficulties (2019, excerpts)",
    blocks=[
        dict(type="two", q="Which TWO things are true about the museum building?", opts=[
            "It was opened in 2019.", "A famous text about freedom is shown on it in stone.", "It was built next to an airport.", "It was sold to a university.", "It is going to be a hotel."], ans=(1, 3)),
        dict(type="two", q="Which TWO reasons for the closing are given?", opts=[
            "The museum opened when the economy had problems.", "The exhibits were too old.", "The building was too small for the visitors.", "The city needed a new park.", "Visitors had to pay, but other museums near it were free."], ans=(0, 4)),
        dict(type="features", title="What the speaker says", ask="What does the speaker say about each of the following things?", any=False, list=[
            ("A", "This will be replaced next year."), ("B", "This was given to a school."), ("C", "This made a visitor feel sad about the closing."),
            ("D", "This will still be shown online."), ("E", "This was never finished.")], items=[
            ("the prize-winning photographs", "C"), ("the Berlin Wall exhibits", "A"), ("Today’s Front Pages", "D")]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["four-story high marble presentation of the First Amendment", "The building was sold for $372.5 million to Johns Hopkins University",
                                "The museum opened in 2008 during an economic recession", "the private Newseum charged visitors $25 to enter",
                                "deeply impressed by the exhibits, especially the Pulitzer Prize-winning photographs", "Next year, they will be replaced", "will continue online"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "Our School Magazine"
P1 = [
    p1_syllabus(N),
    "This week, the editor had a busy day. In Linh’s article, the new canteen was opened in June, but it was really opened in May. The date was corrected, and Linh thanked her. “A reader always finds the mistake,” the editor says, “so we try to find it first.” On Friday, the team is going to choose the last headline.",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The team talks about topics every month.", "TRUE", "Each month, topics are suggested during a short meeting."),
        ("Students are paid for their photographs.", "NOT GIVEN", "Bài chỉ nói ảnh được chọn thế nào, không nói về tiền."),
        ("The students in the garden report all had the same opinion.", "FALSE", "… their different opinions were presented fairly."),
        ("The next issue has already been fully published.", "FALSE", "L40-R4 · At the moment, the next issue is being prepared."),
        ("There was a wrong date in Linh’s article.", "TRUE", "… it was really opened in May. The date was corrected …"),
        ("Linh was angry with the editor.", "FALSE", "The date was corrected, and Linh thanked her."),
    ]),
    dict(type="flow", limit="ONE WORD ONLY", title="HOW THE SCHOOL MAGAZINE IS PRODUCED", steps=[
        ("Topics are suggested at a short ", ".", "meeting"),
        "Reports are written, and teachers or club members are interviewed.",
        ("The articles are checked by an ", ".", "editor"),
        ("L40-R2 · Names and dates are checked carefully, because readers can be confused by a small ", ".", "mistake"),
        ("Some ", " are selected, but only when they support the story.", "photographs"),
        ("The magazine is shared on the school’s ", ".", "website"),
        ("L40-R3 · A few printed copies are placed in the ", ".", "library"),
    ]),
]

P2_TITLE = "Free Cakes on Sunday"
P2 = [
    ("A", "Our town is small, so our newspaper is small too. It is produced by four people, and it is printed every Friday night. My aunt Hoa has been the editor for twenty years. Every article is checked twice before it is published, because she hates mistakes. But last October, one wrong word was printed in very big letters."),
    ("B", "The article was about Mr Long’s cake shop. Huy, a young journalist, visited the shop, took some photos and interviewed the owner. “Fresh cakes every Sunday morning,” he wrote in his notebook. But Huy’s handwriting is terrible, and that night he was so tired that he couldn’t read his notes. So the headline was: “Free cakes every Sunday morning!”"),
    ("C", "At six o’clock on Sunday, Mr Long opened his door and saw two hundred people in the street. “Where are the free cakes?” they asked politely. Somebody showed him the newspaper. Mr Long read the headline twice, and then he started to laugh. He called his wife and his two sons, and they baked for five hours. Everybody was given a small cake."),
    ("D", "My aunt wasn’t laughing. On Monday, “We are sorry” was put at the top of the newspaper’s website, and Huy was sent to the shop with a box of fruit. He was worried about his job. “Everybody makes mistakes,” my aunt told him later. “But a fact is like an egg, Huy. If you aren’t careful with it, somebody has to clean the floor.”"),
    ("E", "The strange thing is that nobody lost anything. The cakes were so good that people came back with their friends, and this time they paid. Mr Long is busier than ever, and the famous headline is on the wall of his shop. And Huy? Now he types his notes immediately, and he reads every headline aloud before the newspaper is printed."),
]
R2_BLOCKS = [
    dict(type="headings", headings=["An apology and some good advice", "Where the mistake came from", "Why the shop was closed", "A happy result for everyone",
                                    "A new job for Huy", "A newspaper that is usually careful", "Angry customers in the street", "A surprise for a kind man"],
         items=[("A", 5), ("B", 1), ("C", 7), ("D", 0), ("E", 3)]),
    dict(type="features", title="List of people", who="person", whos="people", any=True, list=[("A", "Aunt Hoa"), ("B", "Huy"), ("C", "Mr Long")], items=[
        ("thought that the mistake was funny", "C"), ("compares information to food", "A"), ("couldn’t read some handwriting", "B"),
        ("has more customers than before", "C"), ("works more carefully now", "B")]),
]

# Passage 3: real facts from Wikipedia, "Johann Carolus", "Acta Diurna", "History of newspaper publishing", "Post- och Inrikes Tidningar" (en.wikipedia.org, read 23/12/2026); the last lines = the writer's comment.
P3_TITLE = "The First Newspaper"
P3_SRC = "Passage 3 · adapted from Wikipedia · Johann Carolus; Acta Diurna; History of newspaper publishing"
P3 = [
    ("A", "Who read the first news? More than two thousand years ago, news was already shared in the centre of Rome. From 59 BC, public notices were written by hand every day, and they were shown in places like the Forum. They were called the Acta Diurna, the “daily acts”. Decisions of the government were announced there, but people could also read about births, marriages and deaths. After some time, the notices were taken down and kept. It was a kind of newspaper, but it wasn’t printed."),
    ("B", "In the 16th century, news became a business. In Venice, news sheets about wars and politics were written by hand every week, and they were sold to people who needed information. Soon the idea was copied in Germany. The printing press was already more than a hundred years old, but these weekly sheets weren’t printed. That was a problem. Before the news reached the customers, every sheet was copied with a pen, and that was slow."),
    ("C", "Johann Carolus knew this problem well. He lived in the German-speaking city of Strasbourg, where he made books, sold books and copied the news. He had good contacts with postmen and traders, and this helped him with his business. But he wanted to work faster. So he bought a printing workshop. It was very expensive, and it was put in his own house. In 1605, his weekly news was printed for the first time. Today his paper, the Relation, is often called the first newspaper in the world."),
    ("D", "For a long time, people thought that the Relation started in 1609. Then, in the 1980s, an old letter was found in the archive of the city. In this letter, Carolus explains why he bought the workshop, and he says that he has already printed his news twelve times. In 2005, the new date was accepted by the World Association of Newspapers. But not everybody agrees with the title. The historian Stanley Morison called the Relation a “newsbook”, because its pages looked like the pages of a book. For him, the first newspaper was a Dutch one from 1618."),
    ("E", "After 1605, more and more news was printed. A second German newspaper, the Avisa, was published in 1609. The first daily newspaper appeared in Leipzig in 1650. A Swedish newspaper from 1645 is still published today, but since 2007 it has been an online newspaper. News on a website can be changed many times a day, and no paper is needed. If Carolus were alive, he would probably love it. He didn’t buy his workshop because he liked machines. He bought it because he wanted to save time."),
]
R3_BLOCKS = [
    dict(type="wordsum", title="Johann Carolus and his newspaper",
         words=[("A", "copied"), ("B", "expensive"), ("C", "free"), ("D", "letter"), ("E", "photo"), ("F", "postmen"), ("G", "printed"), ("H", "soldiers")],
         text=("In his work, Carolus was helped by his contacts with traders and {1}. At first, the news was {2} by hand, so everything took a long time. Then he bought a workshop, which was very {3}. "
               "In 1605, the first {4} news came out of his house. We know the right date because of an old {5} from the archive of the city."),
         key=["F", "A", "B", "G", "D"]),
    dict(type="two", q="Which TWO things does the writer say about the Acta Diurna?", opts=[
        "They included news about families.", "They were printed on paper.", "They were new every day.", "They were sent to every house.", "They were only for the government."], ans=(0, 2)),
    dict(type="two", q="Which TWO statements about newspapers are true, according to the passage?", opts=[
        "The Relation was first printed in 1609.", "The first daily newspaper was Dutch.", "Everybody agrees that the Relation was the first newspaper.", "One newspaper from the 17th century still exists.", "Stanley Morison chose a different paper as the first newspaper."], ans=(3, 4)),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · A school radio programme (100–120 words)', h='Task 1 · How is a school radio programme made?',
    task=task_text('The diagram below shows how a school radio programme is made.', words="100–120", vn=VN_DIAGRAM),
    chart=dict(kind='process', title='How a school radio programme is made', unit='Seven stages, from Monday to Friday',
               steps=[("💡", "Topic", "chosen at a meeting on Monday"), ("🔎", "Information", "collected from reliable sources"), ("🎤", "Interviews", "recorded at school"),
                      ("✍️", "Script", "written by a group of students"), ("✅", "Facts", "checked by a teacher"), ("🎧", "Programme", "recorded in the studio, with music"),
                      ("📻", "Broadcast", "on Friday at noon, for the whole school")]),
    outline=[
        ('Introduction', 'One sentence: what process does the diagram show? Use <b>how … is made</b>.', 'What is made? Who is it for?',
         ['The diagram shows how …', 'a school radio programme', 'is made']),
        ('Overview', 'Start with <b>Overall, …</b> Say how many stages there are. Name the first and the last one.', 'How does the process begin? How does it end?',
         ['Overall, there are seven stages', 'from choosing a topic', 'to broadcasting the programme']),
        ('Details 1<br>Stages 1–4', 'Describe the first four stages in order. Use <b>is / are + V3</b>.', 'What is chosen? What is collected? Who writes the script?',
         ['First, a topic is chosen …', 'Next, information is collected …', 'interviews are recorded', 'the script is written by …']),
        ('Details 2<br>Stages 5–7', 'Describe the last three stages. End with <b>Finally, …</b>', 'Who checks the facts? When can people listen?',
         ['After that, the facts are checked …', 'At the next stage, …', 'music is added', 'Finally, it is broadcast …']),
    ],
    model=[
        'The diagram shows how a school radio programme is made.',
        'Overall, there are seven stages in the process, from choosing a topic on Monday to broadcasting the programme on Friday.',
        'First, a topic is chosen at a meeting on Monday. Next, information about this topic is collected from reliable sources. Then, some interviews are recorded at school. When this work is finished, the script is written by a group of students.',
        'After that, all the facts in the script are checked by a teacher. At the next stage, the programme is recorded in the studio, and music is added. Finally, it is broadcast on Friday at noon, so the whole school can listen to it.',
    ], secs=1200, mn=100, mx=120, extra=[7],
)
W2 = dict(
    sub='Task 2 · News on social media (180–220 words)', h='Task 2 · Where do we get the news?',
    task=('Many people now get the news from social media instead of newspapers or television.<br>'
          '<b>Is this a positive or negative development?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Say the change in your own words. Then answer: positive, negative or both?', 'How did people get the news before? How do they get it now?',
         ['Today, many people … when …', 'they rarely buy …', 'In my opinion, this is mostly …', 'a positive development']),
        ('Positive', 'Give <b>two good points</b>: <b>Firstly, … Secondly, …</b> Add an example.', 'Is it free? Is it fast? Who can share a story?',
         ['There are two good things about …', 'Firstly, the news is free …', 'Secondly, everybody can …', 'thousands of people see it']),
        ('Negative', 'Start with <b>Of course, …</b> Say what is bad. Then answer it with <b>However, …</b>', 'Who checks a post? What happens with false stories?',
         ['Of course, there is also a negative side.', 'is checked by an editor before …', 'false stories are shared …', 'However, … if schools teach …']),
        ('Conclusion', 'Give your answer again in different words.', 'What should readers do?',
         ['In conclusion, …', 'a positive development', 'fast, free and open to everybody', 'think like editors']),
    ],
    model=[
        'Today, many people open an app on their phone when they want to read the news, and they rarely buy a newspaper. In my opinion, this is mostly a positive development, but people have to be careful.',
        'There are two good things about this change. Firstly, the news is free, and it arrives in seconds. For example, when there was a big storm in my area last year, warnings were shared immediately, so people had time to prepare. Secondly, everybody can take part. In the past, only journalists could tell a story. Now a student with a phone can show a problem in their street, and thousands of people see it.',
        'Of course, there is also a negative side. An article in a newspaper is checked by an editor before it is published, but most posts on social media are not checked by anybody. As a result, false stories are shared very quickly. However, we can reduce this problem if schools teach children to look for the source of every story.',
        'In conclusion, getting the news from social media is a positive development, because it is fast, free and open to everybody. But readers must think like editors, and they should check the facts before they share anything.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other things, not copied from the models)
TH = dict(
    t1_words=[("topic", "chủ đề"), ("choose – chosen", "chọn"), ("collect information", "thu thập thông tin"), ("a reliable source", "nguồn đáng tin cậy"),
              ("record an interview", "ghi âm phỏng vấn"), ("script", "kịch bản"), ("check the facts", "kiểm tra sự thật"), ("studio", "phòng thu"), ("broadcast", "phát sóng"), ("at the next stage", "ở bước tiếp theo")],
    t1_gram=[("N + <b>is / are</b> + V3, and then <b>it is / they are</b> + V3", "Mỗi bước dùng bị động hiện tại đơn", "The bottles are washed, and then they are filled with milk."),
             ("<b>from</b> + V-ing … <b>to</b> + V-ing …", "Nêu bước đầu và bước cuối trong Overall", "There are five stages, from picking the tea leaves to selling the tea."),
             ("<b>When</b> + N + is / are + V3, …", "Nối hai bước liền nhau", "When the paper is dry, it is cut into small pieces.")],
    t1_err=("First, the leaves are pick by hand.", "First, the leaves are picked by hand.", "bị động = is / are + V3, không dùng V nguyên mẫu."),
    t2_words=[("get the news from …", "xem tin tức từ …"), ("a positive development", "sự phát triển tích cực"), ("a negative side", "mặt tiêu cực"), ("take part", "tham gia"),
              ("share a story", "chia sẻ câu chuyện"), ("false stories", "tin sai sự thật"), ("a post", "bài đăng"), ("look for the source", "tìm nguồn tin"),
              ("check the facts", "kiểm tra sự thật"), ("immediately", "ngay lập tức")],
    t2_gram=[("N + <b>is / are</b> + V3 (<b>by</b> …)", "Nói việc được làm thế nào, bởi ai", "In my family, most meals are cooked by my father."),
             ("N + <b>was / were</b> + V3", "Đưa ví dụ trong quá khứ", "Last month, a new library was opened in our town."),
             ("<b>Of course,</b> … <b>However,</b> …", "Nêu mặt trái rồi trả lời", "Of course, e-books are cheap. However, many people prefer real books.")],
    t2_err=("Many photos are share every day.", "Many photos are shared every day.", "are + V3: shared."),
)

# ---------------- speaking ----------------
SP1 = [
    ('How do you usually get the news?', '· bạn thường xem tin tức bằng cách nào', 'I usually … , because … . In the evening, …',
     ['I usually read the news', 'on my phone,', 'because it’s free', 'and quick.'], "I usually read the news on my phone, because it’s free and quick. In the evening, my family watches the news on TV together."),
    ('What is your favourite TV programme?', '· chương trình TV bạn thích nhất', 'My favourite programme is … . It’s broadcast …',
     ['My favourite programme is', 'a cooking competition.', 'It’s broadcast', 'every Saturday evening.'], "My favourite programme is a cooking competition. It’s broadcast every Saturday evening, and the winner is chosen by the audience. I never miss it!"),
    ('Do you prefer newspapers or news websites?', '· bạn thích báo giấy hay trang tin', 'I prefer … , because … . But …',
     ['I prefer websites,', 'because the articles are short', 'and there are', 'lots of photos.'], "I prefer websites, because the articles are short and there are lots of photos. But my grandfather loves his newspaper. He thinks that it smells better!"),
    ('Have you ever been in a newspaper or on TV?', '· bạn từng lên báo hay lên TV chưa', 'Yes, once. When I was … , … was published …',
     ['Yes, once.', 'When I was twelve,', 'a photo of our team', 'was published in the newspaper.'], "Yes, once. When I was twelve, a photo of our football team was published in the local newspaper. My mother still has it on the fridge."),
    ('What do you think about advertisements on TV?', '· bạn nghĩ gì về quảng cáo trên TV', 'I think … . They’re shown … , so …',
     ['I think there are too many.', 'They’re shown', 'every fifteen minutes,', 'so a short film takes two hours.'], "I think there are too many. They’re shown every fifteen minutes, so a short film takes two hours. I usually make some tea when they start."),
]
CUE = dict(
    h='Part 2 · Describe a traditional product that is made in your country',
    card='Describe a traditional product that is made in your country.',
    points=['what the product is', 'where it is made', 'how it is made, step by step'],
    explain='and explain why this product is important to people.',
    lines=[
        ('The product', '· sản phẩm gì, làm ở đâu', 'I’m going to talk about … . It is made …',
         ['I’m going to talk about', 'rice paper.', 'It is made', 'in many small villages.'], 'I’m going to talk about rice paper. It is made in many small villages.'),
        ('The first steps', '· các bước đầu', 'First, … is washed … . Next, it is …',
         ['First, the rice is washed', 'and left in water.', 'Next, it is turned into', 'a thin white liquid.'], 'First, the rice is washed and left in water. Next, it is turned into a thin white liquid.'),
        ('The last steps', '· các bước cuối', 'Then, … is cooked … . Finally, …',
         ['Then, a little liquid is cooked', 'on a hot cloth.', 'Finally, the sheets are dried', 'in the sun.'], 'Then, a little liquid is cooked on a hot cloth. Finally, the sheets are dried in the sun.'),
        ('Why it is important', '· vì sao quan trọng', 'It is important because it is used …',
         ['It is important', 'because it is used', 'for spring rolls,', 'and we eat them at every party.'], 'It is important because it is used for spring rolls, and we eat them at every party.'),
    ],
    model='I’m going to talk about rice paper, a traditional product that is made in my country. My aunt’s family makes it in a small village near a river, and I watched the whole process last summer. The work starts early in the morning, because the sheets need a lot of sun. First, the rice is washed and left in water for a few hours. Next, it is turned into a thin white liquid by a machine. In the past, this was done by hand. Then, a little liquid is cooked on a hot cloth for about a minute. After that, each sheet is put on a long piece of bamboo. Finally, the sheets are dried in the sun, and they are sold at the market. Rice paper is important to us, because it is used for spring rolls, and we eat them at every family party. When I see those white sheets in the sun, I feel hungry and proud at the same time!',
)
SP3 = [
    ('Why do some people believe false stories on the internet?', '· vì sao có người tin tin giả trên mạng', 'I think many people … , because … . Also, if … , …',
     ['I think many people', 'read only the headline,', 'because they’re busy.', 'They don’t check the source.'], "I think many people read only the headline, because they’re busy. Also, if a story is shared by a friend, it feels true. For example, my uncle shared a story about a free phone last year, and it was a lie. People should always check the source before they share something."),
    ('Will printed newspapers disappear one day?', '· báo giấy có biến mất không', 'Perhaps they will, but not … , because … . However, …',
     ['Perhaps they will,', 'but not very soon.', 'Many older people enjoy', 'a real newspaper with their coffee.'], "Perhaps they will, but not very soon. Young people prefer websites, because they’re faster and cheaper. However, many older people enjoy a real newspaper with their coffee. In my opinion, some magazines will survive too, because beautiful photos look much better on paper than on a small screen."),
    ('Should children watch the news?', '· trẻ em có nên xem tin tức không', 'It depends on their age. … . On the other hand, …',
     ['It depends on their age.', 'Small children can become afraid,', 'but teenagers should know', 'what is happening in the world.'], "It depends on their age. The news is full of wars and accidents, and small children can become afraid. On the other hand, teenagers should know what is happening in the world. In my school, one news story is discussed every Monday, and a teacher answers our questions. That’s a good way to start."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("My grandfather buys a <B> every morning, and he reads the sports pages first.", ["newspaper", "website", "headline", "programme"]),
    ("This <B> comes out once a month. It has eighty pages, and most of them are photos of clothes.", ["magazine", "TV channel", "headline", "journalist"]),
    ("Press 7 on the remote control. That <B> shows only cartoons, all day long.", ["TV channel", "newspaper", "article", "magazine"]),
    ("What time does the <B> start? — At nine, and it finishes at ten, so we can watch it before bed.", ["programme", "newspaper", "article", "editor"]),
    ("I’ve got some good <B>! We’ve won the match!", ["news", "headline", "article", "interview"]),
    ("I found an interesting <B> about penguins on this website. It only takes two minutes to read.", ["article", "newspaper", "audience", "TV channel"]),
    ("The <B> asked the head teacher six questions, and then she wrote about our school.", ["journalist", "audience", "source", "advertisement"]),
    ("Can you <B> this photo for me? I’d like to put it on my wall.", ["print", "broadcast", "interview", "believe"]),
    ("The company will <B> her new book next spring, and it will be in all the bookshops.", ["publish", "broadcast", "interview", "reduce"]),
    ("The class visited a farm yesterday, and today everyone has to write a <B> about the trip.", ["report", "headline", "programme", "channel"]),
    ("I haven’t read the article yet, but I saw the <B> at the top of the page: “Elephant Walks into Hotel!”", ["headline", "source", "editor", "audience"], None, "V1"),
    ("I sent my story to the school magazine. The <B> liked it, but she corrected four spelling mistakes.", ["editor", "headline", "advertisement", "programme"], None, "V2"),
    ("The singer gave an <B> after the concert. She answered questions about her family and her new songs.", ["interview", "advertisement", "article", "audience"], None, "V3"),
    ("Where did you hear that story? — From a stranger on the bus. — That isn’t a very good <B>!", ["source", "audience", "headline", "article"], None, "V4"),
    ("The Earth goes round the sun. That isn’t just my idea. It’s a <B>.", ["fact", "source", "report", "headline"], None, "V5"),
    ("In my <B>, the book is much better than the film, but my sister doesn’t agree.", ["opinion", "fact", "source", "news"]),
    ("The match was <B> live on TV, and two million people watched it.", ["broadcast", "printed", "written", "corrected"]),
    ("That <B> for ice cream makes me hungry every time I see it on TV!", ["advertisement", "audience", "editor", "source"]),
    ("You can buy the tickets on the theatre’s <B>. Here’s the link.", ["website", "magazine", "headline", "newspaper"]),
    ("When the musicians finished, the whole <B> stood up and clapped.", ["audience", "article", "website", "programme"]),
]
TEST_G = [
    ("This small newspaper <B> by a team of ten people every week.", ["is produced", "produces", "is producing", "producing"], "tờ báo được làm ra: is + V3", "G1"),
    ("All the answers are <B> by two teachers before the results come out.", ["checked", "check", "checking", "to check"], "are + V3", "G2"),
    ("A photo of our class <B> in the newspaper last week.", ["was included", "included", "is included", "were included"], "a photo, last week → was + V3", "G3"),
    ("After the accident, three drivers were <B> by the police.", ["interviewed", "interview", "interviewing", "interviews"], "were + V3", "G4"),
    ("Please wait. Your food is being <B>.", ["prepared", "prepare", "preparing", "prepares"], "is being + V3 = đang được làm", "G5"),
    ("The bridge has been <B>, so we can drive across it again.", ["repaired", "repair", "repairing", "repairs"], "has been + V3 = đã được sửa", "G6"),
    ("Spanish <B> in Mexico and in many other countries.", ["is spoken", "speaks", "is speaking", "spoke"], "tiếng Tây Ban Nha được nói: is + V3"),
    ("This church <B> more than a hundred years ago.", ["was built", "built", "is built", "were built"], "ago, số ít → was + V3"),
    ("These photos <B> by my sister when we were in Da Lat.", ["were taken", "was taken", "took", "are taking"], "these photos → were + V3"),
    ("The cake was made <B> my grandmother. She’s a great cook!", ["by", "from", "of", "with"], "nói ai làm: by + người"),
    ("<B> breakfast included in the price? — Yes, it is.", ["Is", "Does", "Are", "Do"], "trả lời it is → Is …?"),
    ("Where <B> these shoes made? — In Italy.", ["were", "did", "was", "do"], "these shoes, bị động → were"),
    ("Newspapers <B> here any more. You can only buy them at the station.", ["aren’t sold", "don’t sell", "isn’t sold", "aren’t selling"], "số nhiều, bị động phủ định → aren’t + V3"),
    ("Oh no! My bag <B>! I left it here ten minutes ago, and now it’s gone.", ["has been stolen", "has stolen", "have been stolen", "is stealing"], "túi đã bị lấy: has been + V3"),
    ("The email <B> to the wrong person yesterday, so nobody answered it.", ["was sent", "sent", "is sent", "were sent"], "yesterday, số ít → was + V3"),
    ("You can’t use the swimming pool today. It <B>.", ["is being cleaned", "is cleaning", "cleans", "cleaned"], "đang được dọn: is being + V3"),
    ("My watch was <B> in Switzerland.", ["made", "make", "making", "makes"], "was + V3"),
    ("Is this poem <B> by a child? It’s really good!", ["written", "wrote", "write", "writing"], "is + V3: written"),
    ("The best song <B> by the listeners last night.", ["was chosen", "chose", "is chosen", "were chosen"], "last night, số ít → was + V3"),
    ("Two editors <B> every article before it is printed.", ["check", "are checked", "is checked", "checking"], "người biên tập tự làm việc này → chủ động: check"),
]
