# -*- coding: utf-8 -*-
"""Lesson 31 content (L14 template + IELTS question-type blocks, qtypes.py). Syllabus: plan/syllabus_42.json lesson 31.
Listening: VOA Let's Learn English Level 2 Lesson 23 "Rock Star" (voa/31_p1.txt, the episode up to the song) and VOA "A Visit to George
Washington's Mount Vernon" (voa/31_p2.txt, introduction + tour of the house). Passage 3: Wikipedia, "Thomas Cook" and "Thomas Cook Group"
(facts checked against the articles, 23/12/2026).
IELTS types in this lesson: Listening short answers + table completion · multiple choice + plan labelling;
Reading TFNG + note completion · matching information + sentence endings · Yes / No / Not Given + multiple choice;
Writing Task 1 table · Task 2 advantages and disadvantages."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from chart import task_text

N = 31
LESSON = dict(
    num="31", file="Lesson31_What_Are_You_Doing_This_Weekend.html",
    title="What Are You Doing This Weekend?", h1="What are you doing this weekend?", h1sub="We’re going to visit the seaside. Minh is picking us up at seven.",
    src="Lesson 31 · A1 → A2 · V18, V21, V51 · G26, G27", icons="🗓️🧳🎫🚗🏖️✅",
    nav_vocab="🗓️", prev="30", vocab_tag="Plans · bookings · meeting people · 20 words + extras",
    vocab_title="Plans and appointments · 20 lesson words + extras",
    grammar_tag="be going to · present continuous for arrangements",
    g1_label="going to or V-ing?", g1_title="1 · be going to · hiện tại tiếp diễn cho lịch hẹn",
    sp1_label="Part 1 · plans", sp1_h3="Part 1 · Interview: your plans", main="#a8442a",
    footnote="Listening audio: VOA Learning English (public domain).",
)

# ---------------- start: review of Lesson 30 ----------------
WARMUP = [
    ("So far, we <B> three museums in this city.", ["visited", "have visited", "are visiting"], "have visited", "so far = cho đến nay → have + V3."),
    ("We <B> a night train to Hue three years ago.", ["took", "have taken", "take"], "took", "three years ago → quá khứ đơn."),
    ("<B> you ever been to Phu Quoc?", ["Did", "Are", "Have"], "Have", "ever + been → Have you ever been …?"),
    ("When <B> you come back from your trip?", ["have", "did", "were"], "did", "When hỏi thời gian đã qua → did + V1."),
    ("She has <B> a lot of photos of the old city.", ["took", "take", "taken"], "taken", "has + V3 (taken)."),
    ("I went to Da Lat in 2020 and in 2023, so I have been there <B>.", ["once", "twice", "several times"], "twice", "Hai lần → twice."),
    ("The <B> of our trip was a boat ride at night. Everyone loved it!", ["highlight", "souvenir", "return journey"], "highlight", "highlight = phần hay nhất."),
    ("Every evening, she writes about her trip in a travel <B>.", ["photo", "diary", "ticket"], "diary", "travel diary = nhật ký du lịch."),
    ("It was very late, so we decided to go <B>.", ["to home", "at home", "home"], "home", "go home: không có to / at."),
    ("<B> you tired after the long journey yesterday?", ["Did", "Were", "Have"], "Were", "tired là tính từ → dùng be (were) ở quá khứ."),
]

# ---------------- vocabulary: 23 cards, 5 groups ----------------
VOCAB = [
    ("1 · Making plans · lên kế hoạch", [
        ("plan ahead", "/ˌplæn əˈhed/", "lên kế hoạch trước", "decide what you are going to do before the time comes", "We always plan ahead for the Tet holiday.", "🗓️"),
        ("budget", "/ˈbʌdʒɪt/", "ngân sách", "the amount of money you have for something", "We have a small budget for this trip.", "💰"),
        ("arrangement", "/əˈreɪndʒmənt/", "sự sắp xếp", "a plan that you have agreed with other people", "All the arrangements for the party are ready.", "🤝"),
        ("backup plan", "/ˈbækʌp plæn/", "kế hoạch dự phòng", "another plan for when the first plan does not work", "We need a backup plan for bad weather.", "☔"),
        ("at the last minute", "/ət ðə ˌlɑːst ˈmɪnɪt/", "vào phút chót", "very late, just before something happens", "He changed his plans at the last minute.", "⏳"),
    ]),
    ("2 · Booking · đặt chỗ", [
        ("book a room", "/ˌbʊk ə ˈruːm/", "đặt phòng", "ask a hotel to keep a room for you", "I am going to book a room near the beach.", "🛏️"),
        ("ticket", "/ˈtɪkɪt/", "vé", "a paper or a code that lets you travel or go in", "Have you got the train tickets?", "🎫"),
        ("reservation", "/ˌrezəˈveɪʃn/", "sự đặt chỗ trước", "a table, a room or a seat that is kept for you", "We have a reservation for four people at seven o’clock.", "📞"),
        ("confirm", "/kənˈfɜːm/", "xác nhận", "say that a plan or a booking is certain", "The hotel has confirmed our room.", "✅"),
        ("cancel", "/ˈkænsl/", "hủy", "say that a plan is not going to happen", "They cancelled the match because of the rain.", "❌"),
    ]),
    ("3 · Meeting people · hẹn gặp", [
        ("appointment", "/əˈpɔɪntmənt/", "cuộc hẹn", "a time to see a doctor, a dentist or another busy person", "I have a dentist appointment at ten.", "📋"),
        ("available", "/əˈveɪləbl/", "rảnh", "free to meet or to do something", "Are you available on Friday evening?", "🟢"),
        ("meet up", "/ˌmiːt ˈʌp/", "gặp nhau", "come together with friends", "We are meeting up at the café at six.", "👥"),
        ("pick someone up", "/ˌpɪk sʌmwʌn ˈʌp/", "đón ai", "go to a place and take someone with you in a car", "Dad is picking me up after the concert.", "🚗"),
        ("look forward to", "/ˌlʊk ˈfɔːwəd tə/", "mong chờ", "feel happy about something that is going to happen", "I am looking forward to the weekend.", "🤩"),
    ]),
    ("4 · Going away · lên đường", [
        ("pack", "/pæk/", "đóng gói hành lý", "put your things in a bag before a trip", "I am going to pack tonight.", "🎒"),
        ("suitcase", "/ˈsuːtkeɪs/", "va li", "a large bag with a handle for your clothes", "This suitcase is very heavy.", "🧳"),
        ("set off", "/ˌset ˈɒf/", "khởi hành", "start a journey", "We are setting off at six in the morning.", "🛣️"),
        ("stay", "/steɪ/", "ở lại", "live in a place for a short time", "They are staying at a small hotel.", "🏨"),
        ("visit", "/ˈvɪzɪt/", "thăm", "go to see a person or a place", "We are going to visit the old market.", "🏛️"),
    ]),
    ("5 · When? · khi nào", [
        ("tomorrow", "/təˈmɒrəʊ/", "ngày mai", "the day after today", "I am seeing the doctor tomorrow.", "🌅"),
        ("weekend", "/ˌwiːkˈend/", "cuối tuần", "Saturday and Sunday", "What are you doing this weekend?", "🏖️"),
        ("next month", "/ˌnekst ˈmʌnθ/", "tháng sau", "the month after this one", "My cousin is getting married next month.", "📆"),
    ]),
]

MATCH = {
    "left": ["arrangement", "appointment", "confirm", "cancel", "available", "meet up", "pick someone up", "set off", "budget", "plan ahead"],
    "right": [
        ("a", "start a journey"),
        ("b", "free to meet or to do something"),
        ("c", "a time to see a doctor, a dentist or another busy person"),
        ("d", "the amount of money you have for something"),
        ("e", "say that a plan or a booking is certain"),
        ("f", "decide what you are going to do before the time comes"),
        ("g", "a plan that you have agreed with other people"),
        ("h", "come together with friends"),
        ("i", "say that a plan is not going to happen"),
        ("j", "go to a place and take someone with you in a car"),
    ],
    "key": {"1": "g", "2": "c", "3": "e", "4": "i", "5": "b", "6": "h", "7": "j", "8": "a", "9": "d", "10": "f"},
}

SPELL = [
    ("sự sắp xếp", "arrangement", "L31-V1"), ("cuộc hẹn", "appointment", "L31-V2"), ("xác nhận", "confirm", "L31-V3"),
    ("hủy", "cancel", "L31-V4"), ("rảnh", "available", "L31-V5"),
    ("ngân sách", "budget", ""), ("khởi hành", "set off", ""), ("va li", "suitcase", ""), ("sự đặt chỗ trước", "reservation", ""), ("ngày mai", "tomorrow", ""),
]

BANK = {
    "words": ["book a room", "pack", "suitcase", "ticket", "reservation", "weekend", "tomorrow", "next month", "stay", "visit"],
    "items": [
        ("The hotel is very busy in July, so let’s ", " there now.", "book a room"),
        ("We are leaving early in the morning, so I am going to ", " tonight.", "pack"),
        ("My ", " is full of clothes and books, and it is very heavy.", "suitcase"),
        ("Please show your ", " before you get on the train.", "ticket"),
        ("Good evening. We have a ", " for two people at eight o’clock.", "reservation"),
        ("She works from Monday to Friday and relaxes at the ", ".", "weekend"),
        ("Today is Thursday. The exam is on Friday, so it is ", ".", "tomorrow"),
        ("It is May now, and they are getting married ", ", in June.", "next month"),
        ("We are going to ", " at my aunt’s house for three nights.", "stay"),
        ("In Hanoi, we are going to ", " the Temple of Literature and two museums.", "visit"),
    ],
}

# ---------------- grammar ----------------
GRAMMAR = [
    ("be going to + V1 · dự định, kế hoạch", ["Mẫu", "Nghĩa · trả lời", "Ví dụ"], [
        ["S + <b>am / is / are going to</b> + V1", "định làm gì (đã quyết định trước khi nói)", "We [[are going to spend]] the weekend at the seaside."],
        ["S + am / is / are + <b>not</b> + going to + V1", "không định làm", "We [[are not going to rush]]."],
        ["<b>Am / Is / Are</b> + S + going to + V1?", "Yes, we are. / No, we aren’t.", "[[Are]] you [[going to visit]] the museum? — Yes, we [[are]]."],
    ], "Sau <b>going to</b> luôn dùng V1 (spend, visit, buy) và phải có <b>am / is / are</b> đứng trước."),
    ("Hiện tại tiếp diễn · lịch hẹn đã chốt", ["Mẫu", "Dùng khi", "Ví dụ"], [
        ["S + <b>am / is / are + V-ing</b> + thời gian tương lai", "đã hẹn với người khác, đã đặt vé hoặc đặt phòng", "I [[am meeting]] Lan [[on Friday evening]]."],
        ["S + am / is / are + <b>not</b> + V-ing", "không có lịch đó", "Nam [[isn’t coming]] with us [[tomorrow]]."],
        ["(What / When / Where) + <b>am / is / are</b> + S + V-ing?", "hỏi lịch của ai", "[[What are you doing]] this weekend?"],
    ], "Thời gian hay gặp: <b>tonight, tomorrow, on Friday, this weekend, next week / month</b>."),
    ("Chọn cách nào?", ["Tình huống", "Dùng", "Ví dụ"], [
        ["Ý định, chưa hẹn giờ với ai", "<b>be going to</b> + V1", "One day, I [[am going to learn]] to swim."],
        ["Lịch hẹn có giờ, có người, có vé", "<b>am / is / are + V-ing</b>", "We [[are flying]] to Hue at 9 a.m. on Sunday."],
        ["Đoán từ dấu hiệu đang thấy", "<b>be going to</b> + V1", "Look at those clouds! It [[is going to rain]]."],
    ], "Với lịch đã chốt, <b>be going to</b> cũng không sai, nhưng <b>V-ing</b> tự nhiên hơn. Không dùng V-ing để đoán thời tiết."),
]
ERRORS = [
    ("We going to buy lunch at the market.", "We are going to buy lunch at the market."),
    ("She is going to calls the hotel.", "She is going to call the hotel."),
    ("I meeting Lan on Friday.", "I am meeting Lan on Friday."),
    ("Do you going to pack tonight?", "Are you going to pack tonight?"),
    ("We aren’t go to rush.", "We aren’t going to rush."),
    ("What do you doing this weekend?", "What are you doing this weekend?"),
]

GP1 = [
    ("We <B> spend the weekend at the seaside.", ["are going to", "going to", "are going"], "are going to", "S + are going to + V1 (spend)."),
    ("I <B> Lan at the station tomorrow. We agreed on the time last night.", ["meeting", "am meeting", "met"], "am meeting", "Lịch hẹn đã chốt (tomorrow) → am + V-ing."),
    ("<B> you going to book a room?", ["Do", "Have", "Are"], "Are", "Câu hỏi với be going to: Are + S + going to …?"),
    ("She is going to <B> the hotel tomorrow.", ["call", "calls", "calling"], "call", "Sau going to dùng V1 (call)."),
    ("Look at the black sky! It <B> rain.", ["goes to", "is going to", "going to"], "is going to", "Có dấu hiệu trước mắt → is going to + V1."),
    ("What <B> this weekend? — I’m visiting my aunt.", ["do you do", "you are doing", "are you doing"], "are you doing", "Hỏi lịch: What + are + you + V-ing?"),
    ("Minh <B> not coming with us tomorrow. He is working.", ["is", "does", "has"], "is", "Phủ định: S + is + not + V-ing."),
    ("Are they going to stay for two nights? — Yes, they <B>.", ["do", "going", "are"], "are", "Are …? → trả lời Yes, they are."),
]

GP1B = [
    ("We are going ", " spend the weekend away.", "to", "to", "L31-G1"),
    ("I am ", " Lan on Friday. (meet)", "meeting", "meeting", "L31-G2"),
    ("Minh is ", " us up at seven. (pick)", "picking", "picking", "L31-G3"),
    ("She is going to ", " the hotel. (call)", "call", "call", "L31-G4"),
    ("", " you meeting them tomorrow?", "Are", "Are", "L31-G5"),
    ("We ", " not going to rush.", "are", "are", "L31-G6"),
    ("They are ", " off at six tomorrow morning. (set)", "setting", "setting", ""),
    ("I am not going to ", " a big suitcase. (take)", "take", "take", ""),
]

GP2 = [
    ("we / buy / lunch / at the market → <b>be going to</b>", "We are going to buy lunch at the market.",
     "We are going to buy lunch at the market|We're going to buy lunch at the market"),
    ("I / meet / Lan / on Friday evening → <b>present continuous</b>", "I am meeting Lan on Friday evening.",
     "I am meeting Lan on Friday evening|I'm meeting Lan on Friday evening|On Friday evening, I am meeting Lan|On Friday evening, I'm meeting Lan"),
    ("you / stay / at a hotel / next month? → <b>be going to · question</b>", "Are you going to stay at a hotel next month?", "Are you going to stay at a hotel next month"),
    ("she / not / take / a suitcase → <b>be going to</b>", "She is not going to take a suitcase.",
     "She is not going to take a suitcase|She isn't going to take a suitcase|She's not going to take a suitcase"),
    ("What time / Minh / pick / us / up? → <b>present continuous</b>", "What time is Minh picking us up?", "What time is Minh picking us up|What time is Minh picking up us"),
    ("they / set off / at six / tomorrow → <b>present continuous</b>", "They are setting off at six tomorrow.",
     "They are setting off at six tomorrow|They're setting off at six tomorrow|They are setting off tomorrow at six|They're setting off tomorrow at six|Tomorrow, they are setting off at six|Tomorrow, they're setting off at six"),
]

GP3 = [
    ("We going to visit a museum.", "We are going to visit a museum.", "We are going to visit a museum|We're going to visit a museum", "Thiếu are trước going to"),
    ("He is going to packs his suitcase tonight.", "He is going to pack his suitcase tonight.", "He is going to pack his suitcase tonight|He's going to pack his suitcase tonight", "Sau going to dùng V1 (pack)"),
    ("I seeing the doctor tomorrow.", "I am seeing the doctor tomorrow.", "I am seeing the doctor tomorrow|I'm seeing the doctor tomorrow", "Lịch hẹn: am + V-ing"),
    ("Do they going to cancel the trip?", "Are they going to cancel the trip?", "Are they going to cancel the trip", "Câu hỏi với be going to dùng Are, không dùng Do"),
    ("She isn’t go to stay at a hotel.", "She isn’t going to stay at a hotel.", "She isn't going to stay at a hotel|She is not going to stay at a hotel|She's not going to stay at a hotel", "be going to: isn’t going to + V1"),
    ("Where do you meeting Lan?", "Where are you meeting Lan?", "Where are you meeting Lan", "Hỏi lịch hẹn: are + S + V-ing"),
]

# ---------------- listening (blocks: qtypes.py) ----------------
_pg1, _mp1, _ = voa(N, "p1")
LIS1 = dict(
    id="lA31", title="Meeting a rock star", src="../audio/L31_p1.mp3", voa_mp3=_mp1, page=_pg1,
    label="VOA Learning English · Let’s Learn English Level 2 · Lesson 23: Rock Star",
    blocks=[
        dict(type="short", items=[
            ("When is Anna going to interview Emma G?", "tomorrow", "tomorrow"),
            ("Anna says that Emma G is an amazing singer. What else is she?", "a wonderful songwriter|wonderful songwriter|a songwriter|songwriter|a song writer|song writer", "a wonderful songwriter"),
            ("What does Anna listen to a lot?", "Emma G's music|Emma's music|Emma G’s music|her music|music", "Emma G’s music"),
            ("What has Anna made for Emma G?", "a video scrapbook|video scrapbook|a scrapbook|scrapbook", "a video scrapbook"),
            ("How long did Anna work on it?", "all weekend|the whole weekend|a whole weekend|the weekend|a weekend", "all weekend"),
        ]),
        dict(type="table", title="EMMA G’S SUMMER SCHEDULE", head=["When", "Emma G", "Anna"], rows=[
            [("gap", "early ", "", "June"), "performing at several venues in Austin, Texas", ("gap", "It is her ", " week, so she can meet Emma G there.", "vacation")],
            ["mid-July", ("gap", "", " at a music camp in Chicago", "teaching"),
             [("gap", "visiting her ", "", "sister"), ("gap", "can drive to Chicago in about ", " hours", "six|6")]],
        ]),
    ],
)
LIS1_SCRIPT = script(N, "p1", ["Tomorrow, you’ll be interviewing", "a wonderful songwriter", "I listen to your music a lot", "a video scrapbook", "all weekend",
                                "in early June", "my vacation week", "teaching at a music camp", "visiting my sister", "about six hours"])

# side view of the house for the plan-labelling task (simplified drawing, letters A–G; only what the speaker says decides the answers)
def _L(x, y, l): return (f'<rect x="{x-10}" y="{y-10}" width="20" height="20" rx="4" fill="#fff" stroke="#222"/>'
                         f'<text x="{x}" y="{y+5.5}" text-anchor="middle" font-size="15" font-weight="700" fill="#222">{l}</text>')
_HOUSE = ('<svg viewBox="0 0 380 268" role="img" aria-label="Side view of a big wooden house. A: a small building on the left of the house. B: the room on the left of the ground floor, '
          'with bookshelves. C: the floor above, at the top of the steps. D: a small structure with windows on the top of the roof. E: a chimney. F: the middle of the ground floor, with doors. '
          'G: a room under the ground. A hill goes down to the Potomac River on the right." style="width:100%;max-width:600px;display:block;font-family:var(--sans);background:#f7fbfd;border:1px solid #cfd8dc;border-radius:8px">'
          '<path d="M0 206H262C284 206 276 240 298 240V268H0Z" fill="#dcecd2"/><path d="M288 240H380V268H288Z" fill="#cfe4f5"/>'
          '<rect x="10" y="172" width="38" height="34" fill="#f3eee2" stroke="#8f8a80"/><path d="M5 172L29 154L53 172Z" fill="#b98d72"/>'
          '<rect x="80" y="60" width="13" height="30" fill="#b0563d"/><rect x="229" y="60" width="13" height="30" fill="#b0563d"/>'
          '<path d="M58 114L104 76H218L264 114Z" fill="#a4553c"/>'
          '<rect x="149" y="50" width="24" height="26" fill="#fff" stroke="#8f8a80"/><rect x="153" y="55" width="7" height="13" fill="#bfe0f2" stroke="#6f9cc0" stroke-width=".8"/><rect x="162" y="55" width="7" height="13" fill="#bfe0f2" stroke="#6f9cc0" stroke-width=".8"/>'
          '<path d="M144 50L161 34L178 50Z" fill="#a4553c"/>'
          '<rect x="66" y="114" width="190" height="92" fill="#fbf8f0" stroke="#8f8a80" stroke-width="1.5"/><path d="M66 160H256M124 160V206M198 160V206" stroke="#8f8a80" stroke-width="1.5" fill="none"/>'
          '<path d="M197 206V197H192V188H187V179H182V170H177V160" stroke="#8a6d3b" stroke-width="2" fill="none"/>'
          '<rect x="128" y="175" width="16" height="31" fill="#8a5a3c" stroke="#5e3b26"/><circle cx="140.5" cy="191" r="1.4" fill="#f3d58a"/>'
          '<g stroke="#8a6d3b" stroke-width="1.4" fill="none"><path d="M70 168H98V204H70ZM70 180H98M70 192H98"/><path d="M74 168V180M78 168V180M82 168V180M87 168V180M92 168V180M75 180V192M81 180V192M86 180V192M93 180V192M73 192V204M79 192V204M88 192V204M94 192V204"/></g>'
          '<g fill="#d9edf7" stroke="#6f9cc0"><rect x="78" y="126" width="16" height="22"/><rect x="106" y="126" width="16" height="22"/><rect x="198" y="126" width="16" height="22"/><rect x="226" y="126" width="16" height="22"/></g>'
          '<path d="M100 206V236H222V206" fill="#efe7da" stroke="#8f8a80" stroke-dasharray="4 3"/>'
          '<text x="227" y="180" text-anchor="middle" font-size="11.5" fill="#444">dining</text><text x="227" y="194" text-anchor="middle" font-size="11.5" fill="#444">room</text>'
          '<text x="288" y="198" text-anchor="middle" font-size="11.5" fill="#444">hillside</text><text x="374" y="258" text-anchor="end" font-size="11.5" fill="#245c86">Potomac River</text>'
          + _L(29, 190, "A") + _L(111, 184, "B") + _L(161, 137, "C") + _L(196, 56, "D") + _L(256, 74, "E") + _L(160, 180, "F") + _L(161, 222, "G") + '</svg>')

_pg2, _mp2, _ = voa(N, "p2")
LIS2 = dict(
    id="lB31", title="A visit to Mount Vernon", src="../audio/L31_p2.mp3", voa_mp3=_mp2, page=_pg2,
    label="VOA Learning English · This Is America: A Visit to George Washington’s Mount Vernon",
    blocks=[
        dict(type="mcq", items=[
            ("How far is Mount Vernon from Washington, DC?", ["14 kilometres", "24 kilometres", "40 kilometres"], 1),
            ("What does the speaker say about getting to Mount Vernon?", ["Visitors can only go there by car.", "There is a train from the city centre.", "It is possible to arrive by boat."], 2),
            ("What does the speaker say about the main house?", ["Washington planned a lot of its design.", "It has only one floor.", "It was a gift from other leaders."], 0),
        ]),
        dict(type="map", what="plan", title="The house at Mount Vernon · side view (simplified)", fig=_HOUSE, letters="ABCDEFG", items=[
            ("the Central Passage", "F"), ("George Washington’s office", "B"), ("the bedrooms", "C"), ("the cupola", "D")]),
    ],
)
LIS2_SCRIPT = script(N, "p2", ["24 kilometers south of Washington, DC", "even by boat", "Washington was responsible for much of its design",
                                "The Central Passage provides an entrance to the house", "office is on the ground level. It contains many of his books",
                                "up some steps. Mount Vernon has eight bedrooms", "a small structure with windows on all sides"])

# ---------------- reading (blocks) ----------------
P1_TITLE = "A Weekend at the Seaside"
P1 = [
    p1_syllabus(N),
    "We are only staying for one night, so nobody needs a big suitcase. I am going to pack a small bag with a towel, a hat and a book. On Sunday afternoon, we are taking the four o’clock train home, and Lan’s brother is meeting us at the station. I am really looking forward to this trip!",
]
R1_BLOCKS = [
    dict(type="tfng", items=[
        ("The friends are making their decisions at the last minute.", "FALSE", "They are planning ahead instead of making decisions at the last minute."),
        ("The price of the room includes breakfast.", "TRUE", "Breakfast is included."),
        ("The hotel is going to look after their luggage for free.", "NOT GIVEN", "Lan is only going to ask about luggage storage."),
        ("A person who wants to cancel should tell the group before Friday.", "TRUE", "If someone needs to cancel, they should tell the group before Friday."),
        ("They have planned activities for every minute of the trip.", "FALSE", "L31-R4 · We are leaving some free time in the afternoon."),
        ("The writer has been to this seaside town before.", "NOT GIVEN", "Bài không nói người viết đã từng đến đó hay chưa."),
    ]),
    dict(type="notes", limit="ONE WORD ONLY", title="WEEKEND AT THE SEASIDE", sections=[
        ("Before the trip", [
            ("The group has a small ", ", so they are planning ahead.", "budget"),
            ("Friday evening: collect the ", " at the station.", "tickets"),
        ]),
        ("Saturday", [
            ("Minh is picking the group up at ", " in the morning.", "seven|7"),
            ("Lunch: buy food at a local ", ".", "market"),
            ("Activity for Lan: a visit to a ", ".", "museum"),
        ]),
        ("Sunday", [
            ("Take the ", " o’clock train home.", "four|4"),
        ]),
    ]),
]

P2_TITLE = "The Friend Who Plans Everything"
P2 = [
    ("A", "Every group of friends has one person who plans everything. In our group, that person is Thu Ha. She is a nurse, and she often works at weekends, so she needs to know her free days early. On the first of every month, she sends us a message with one simple question: “Who is available, and when?”"),
    ("B", "When she has our answers, Ha chooses a date and a place. Then she makes a budget. She writes down the price of the tickets, the rooms and the food, and she adds ten percent for surprises. “People don’t get angry about a high price,” she says. “They get angry when the price changes.”"),
    ("C", "Not every trip has gone well. Last spring, Ha booked a boat tour for nine people, but a storm arrived the night before, and the company cancelled the tour. Nobody had another idea, so the group spent the whole day in a hotel room, playing cards. Since then, she has always prepared a backup plan for bad weather."),
    ("D", "Next month, the group is going to Ninh Binh. The arrangements are almost complete. Ha’s brother is picking everyone up at six in the morning, and they are staying with a local family for two nights. They are also going to rent bicycles. Only one thing is not ready: the family has not confirmed the number of beds yet."),
    ("E", "Planning takes a lot of time, and Ha does not always enjoy it. However, she believes that it is a way to look after her friends. “We are all busy now,” she says. “Without a plan, we never meet up.” Her friends understand this. In December, they are going to give her a surprise: a weekend at the beach, and this time they are making all the arrangements!"),
]
R2_BLOCKS = [
    dict(type="matchinfo", items=[
        ("how Ha works out the cost of a trip", "B"),
        ("a present that Ha does not know about", "E"),
        ("an example of a plan that went wrong", "C"),
        ("the reason why Ha has to know her free days early", "A"),
        ("one part of a plan that is still not certain", "D"),
    ]),
    dict(type="endings", endings=[
        ("A", "because there was no other plan."), ("B", "because it is a way to look after her friends."), ("C", "to find out when everyone is free."),
        ("D", "because she does not trust hotels."), ("E", "until a local family answers a question."), ("F", "so that unexpected costs are not a problem."),
        ("G", "to earn some extra money.")], items=[
        ("Ha sends a message at the start of each month", "C"),
        ("She adds ten percent to the budget", "F"),
        ("Nine people stayed in a hotel room all day", "A"),
        ("The arrangements for Ninh Binh are not complete", "E"),
        ("Ha continues to plan trips", "B"),
    ]),
]

# Passage 3: real facts from Wikipedia, "Thomas Cook" and "Thomas Cook Group" (en.wikipedia.org, read 23/12/2026); the opinions are the writer's (YNNG).
P3_TITLE = "The Man Who Planned Everyone’s Trip"
P3_SRC = "Passage 3 · adapted from Wikipedia · Thomas Cook; Thomas Cook Group"
P3 = [
    ("A", "Today, we can plan a holiday on a phone in ten minutes. Two hundred years ago, most ordinary people in Britain could not even imagine a trip like that. One man helped to change this. His name was Thomas Cook, and he was not a rich man. He was born into a poor family in the village of Melbourne, England, in 1808, and he left school at the age of ten to work as a gardener’s boy."),
    ("B", "Cook’s big idea came to him on foot. In June 1841, he was walking fifteen miles from his home to Leicester to attend a meeting against alcohol. On the way, he started to think about the new railways. Could a train take a large group of people to a meeting like this one? He did not wait long. On 5 July 1841, 485 people travelled with him from Leicester to Loughborough. Each passenger paid one shilling, and this money covered the cost of the train."),
    ("C", "Four years later, Cook organised his first trip for profit. He took a group to Liverpool and to Mount Snowdon in Wales. The next year, there were tours to Scotland, and in 1851, he arranged for 165,000 people to visit the Great Exhibition in London. In the same year, he started a monthly magazine for travellers. One customer wrote in it that everything was organised and that nobody needed to think about times, luggage or hotels. In my opinion, that is still the best reason to join a tour."),
    ("D", "In 1855, Cook planned his first trip abroad, a tour of Belgium, Germany and France. Ten years later, he had an office in London with a shop that sold guidebooks, bags and shoes. He also understood that small problems can spoil a journey. In 1868, his company introduced hotel coupons, and travellers could exchange them for rooms and meals. From 1874, another kind of paper, the “circular note”, helped tourists to get local money. These ideas look simple, but I believe that they were more important than the tours themselves."),
    ("E", "Cook worked with his son from 1872, but the two men had different ideas about the business. After several arguments, Cook stopped working in 1878. Not everyone liked his work: some writers said that his tourists were a bad influence. I do not agree with them, because he opened the world to ordinary people. The company that grew from his business closed in 2019, but its story is still useful today. Phones can sell us a ticket in seconds, but a good trip still needs a good plan."),
]
R3_BLOCKS = [
    dict(type="ynng", items=[
        ("Joining a tour is still a good idea because other people organise everything.", "YES", "Đoạn C: In my opinion, that is still the best reason to join a tour."),
        ("Cook’s magazine was the most interesting travel magazine of its time.", "NOT GIVEN", "Người viết chỉ nói Cook ra một tạp chí hằng tháng, không so sánh."),
        ("Cook’s tours were more important than his hotel coupons and circular notes.", "NO", "Đoạn D: they were more important than the tours themselves."),
        ("The writers who criticised Cook’s tourists were right.", "NO", "Đoạn E: I do not agree with them."),
        ("Planning is still necessary for a good trip today.", "YES", "Đoạn E: a good trip still needs a good plan."),
    ]),
    dict(type="mcq", items=[
        ("What was Cook doing when he had the idea for his first train trip?", ["working in a garden", "walking to a meeting", "travelling to Wales"], 1),
        ("What happened in 1845?", ["Cook took a group to Scotland.", "Cook started a magazine.", "Cook organised a trip to make money."], 2),
        ("What could travellers do with Cook’s hotel coupons?", ["get rooms and meals", "buy bags and shoes", "change their local money"], 0),
        ("Why did Cook stop working in 1878?", ["The company had no more money.", "He and his son did not agree.", "He wanted to travel around the world."], 1),
    ]),
]

# ---------------- writing ----------------
W1 = dict(
    sub='Task 1 · Weekend plans (100–120 words)', h='Task 1 · What are three classes going to do next weekend?',
    task=task_text('The table below shows what the students in three classes at one school are going to do next weekend.', words="100–120"),
    chart=dict(kind='table', title='Plans for next weekend in three classes', unit='Number of students (40 students in each class)',
               cols=['Plan', 'Class A', 'Class B', 'Class C'],
               rows=[['Meet up with friends', 16, 14, 8], ['Visit relatives', 10, 6, 8], ['Study for an exam', 4, 8, 20], ['Go on a day trip', 6, 10, 2], ['No plans yet', 4, 2, 2]]),
    outline=[
        ('Introduction', 'One sentence: what does the table show? Use <b>what … are going to do</b>.', 'What does the table show? Which three groups?',
         ['The table shows what …', 'the students in three classes', 'are going to do next weekend']),
        ('Overview', 'Start with <b>Overall, …</b> Say the main plan in each class. No numbers here.', 'Which plan is the most popular in A and B? And in C?',
         ['Overall, …', 'the most popular plan', 'in Classes A and B', 'but … is the main plan in Class C']),
        ('Details 1<br>Classes A and B', 'Describe Class A, then Class B. Use <b>be going to</b> with the two largest numbers.', 'What are the two largest numbers in each class?',
         ['In Class A, sixteen students are going to …', 'The figures for Class B are similar, but …', 'the second most popular plan']),
        ('Details 2<br>Class C', 'Start with <b>In contrast, …</b> Give the largest and the smallest number. End with <b>No plans yet</b>.', 'Why is Class C different?',
         ['In contrast, half of the students in Class C …', 'only two are going on a day trip', 'very few students have no plans yet']),
    ],
    model=[
        'The table shows what the students in three classes are going to do next weekend.',
        'Overall, meeting up with friends is the most popular plan in Classes A and B, but studying is the main plan in Class C.',
        'In Class A, sixteen students are going to meet up with friends, and ten are going to visit relatives. The figures for Class B are similar, but the second most popular plan there is a day trip, with ten students.',
        'In contrast, half of the students in Class C are going to study for an exam, and only two are going on a day trip. In all three classes, very few students have no plans yet.',
    ], secs=1200, mn=100, mx=120, extra=[3],
)
W2 = dict(
    sub='Task 2 · Planning a holiday (180–220 words)', h='Task 2 · Planning a holiday in detail',
    task=('Many people plan every part of a holiday before they leave home.<br>'
          '<b>What are the advantages and disadvantages of planning a holiday in detail?</b><br>'
          'Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><i>Write 180–220 words.</i>'),
    outline=[
        ('Introduction<br>2 sentences', 'Write the topic in your own words. Then say that there are advantages and disadvantages.', 'How can I say the topic with different words?',
         ['Many people decide every detail of …', 'This has clear advantages, but …', 'it also has some disadvantages']),
        ('Advantages', 'Give two advantages + one example. Use <b>be going to</b> or the <b>present continuous</b> for a future plan.', 'Why is it good to plan ahead?',
         ['The main advantage is that …', 'saves time and money', 'For example, my aunt is going to …', 'Another advantage is that …']),
        ('Disadvantages', 'Give two disadvantages + one example from the past.', 'What can go wrong with a detailed plan?',
         ['However, … also has disadvantages', 'Firstly, … difficult to change', 'cancel their rooms', 'Secondly, a full timetable …']),
        ('Conclusion', 'Repeat both sides in one sentence. Then give your opinion.', 'What is the best way to plan a holiday?',
         ['In conclusion, …', 'saves money, but …', 'In my opinion, the best idea is to …']),
    ],
    model=[
        'Many people decide every detail of a holiday before they leave home. This way of travelling has clear advantages, but it also has some disadvantages.',
        'The main advantage is that planning ahead saves time and money. Rooms and tickets are often cheap a few months before a trip. For example, my aunt is going to Da Nang next month. She booked her room and her train tickets in the spring, so she is paying only half of the usual price. Another advantage is that travellers feel calm, because they know where they are staying and what they are going to do.',
        'However, a detailed plan also has disadvantages. Firstly, it is difficult to change. When the weather is bad or someone is ill, travellers often lose money, because they cannot cancel their rooms. Secondly, a full timetable can make a holiday feel like work. Last summer, my family visited six places in one day. We were always looking at the time, and nobody really enjoyed the trip.',
        'In conclusion, planning a holiday in detail saves money and makes people feel safe, but it leaves little time for rest and surprises. In my opinion, the best idea is to book the tickets and the room early, and to leave some afternoons free.',
    ], secs=1800, mn=180, mx=220,
)

# Writing theory tabs (CLAUDE.md §2c): lesson words + ★ structures (examples about other people, not copied from the models)
TH = dict(
    t1_words=[("plans for next weekend", "kế hoạch cho cuối tuần tới"), ("meet up with friends", "gặp bạn bè"), ("visit relatives", "thăm họ hàng"),
              ("study for an exam", "ôn thi"), ("go on a day trip", "đi chơi trong ngày"), ("have no plans yet", "chưa có kế hoạch"),
              ("the main plan in …", "kế hoạch chính ở …"), ("the second most popular plan", "kế hoạch phổ biến thứ hai"), ("the figures for … are similar", "số liệu của … tương tự")],
    t1_gram=[("The table shows what + S + <b>am / is / are going to</b> do", "Câu giới thiệu về dự định", "The table shows what office workers are going to do at Tet."),
             ("số + N + <b>are going to</b> + V1", "Nêu số người có cùng dự định", "Twelve nurses are going to take a cooking class."),
             ("Only + số + <b>are + V-ing</b> …", "Nêu số nhỏ với lịch đã chốt", "Only three teachers are travelling abroad next month.")],
    t1_err=("Ten workers going to visit their relatives.", "Ten workers are going to visit their relatives.", "Phải có are trước going to."),
    t2_words=[("plan a holiday in detail", "lên kế hoạch kỳ nghỉ chi tiết"), ("plan ahead", "lên kế hoạch trước"), ("save time and money", "tiết kiệm thời gian và tiền"),
              ("the usual price", "giá bình thường"), ("feel calm", "thấy yên tâm"), ("a full timetable", "lịch kín"), ("lose money", "mất tiền"),
              ("cancel a room", "hủy phòng"), ("leave some free time", "để trống một ít thời gian"), ("rest and surprises", "nghỉ ngơi và những điều bất ngờ")],
    t2_gram=[("The main advantage is that + S + V", "Nêu lợi ích chính", "The main advantage is that children learn to share."),
             ("S + am / is / are + <b>going to</b> + V1", "Ví dụ về một dự định", "My uncle is going to open a small café."),
             ("S + am / is / are + <b>V-ing</b> + thời gian tương lai", "Ví dụ về một lịch đã chốt", "My neighbours are moving to a new flat next week.")],
    t2_err=("My neighbours going to move next week.", "My neighbours are going to move next week.", "be going to: phải có am / is / are."),
)

# ---------------- speaking ----------------
SP1 = [
    ('What are you doing this weekend?', '· cuối tuần này bạn có kế hoạch gì', 'This weekend, I am … . On Sunday, I am going to …',
     ['This weekend,', 'I am visiting', 'my grandparents', 'in the countryside.'], "This weekend, I am visiting my grandparents in the countryside. On Sunday morning, we are going to cook together, and then I am going to help in the garden."),
    ('Do you like planning ahead?', '· bạn có thích lên kế hoạch trước không', 'Yes, I do, because … . For example, …',
     ['Yes, I do,', 'because I feel calm', 'when everything', 'is ready.'], "Yes, I do, because I feel calm when everything is ready. For example, I always pack my school bag the night before and check my timetable."),
    ('How do you usually arrange to meet your friends?', '· bạn thường hẹn gặp bạn bè thế nào', 'I usually … . Then we …',
     ['I usually send', 'a group message', 'and ask', 'when they are available.'], "I usually send a group message and ask when my friends are available. Then we choose a café near our school and meet up on Saturday afternoon."),
    ('Are you going to travel anywhere next month?', '· tháng sau bạn có định đi đâu không', 'Yes, I am. I am going to … . We have …',
     ['Yes, I am.', 'I am going to Da Nang', 'with my family,', 'and we are staying for three nights.'], "Yes, I am. I am going to Da Nang with my family next month. We have booked a room near the beach, and we are staying for three nights."),
    ('How do you feel when a friend cancels a plan?', '· bạn thấy thế nào khi bạn mình hủy hẹn', 'I feel … , but … . I usually …',
     ['I feel a little sad,', 'but I understand', 'that people', 'get busy or ill.'], "I feel a little sad, but I understand that people get busy or ill. I usually ask them to choose another day, and then I watch a film at home."),
]
CUE = dict(
    h='Part 2 · Describe a trip you are going to take',
    card='Describe a trip that you are going to take soon.',
    points=['where you are going and who you are going with', 'what arrangements you have already made', 'what you are going to do there'],
    explain='and explain why you are looking forward to this trip.',
    lines=[
        ('Where and who with', '· đi đâu, đi với ai', 'I am going to talk about a trip to … . I am going with …',
         ['I’d like to talk about', 'a trip to Ninh Binh.', 'I am going there', 'with three friends.'], 'I’d like to talk about a trip to Ninh Binh. I am going there next month with three friends.'),
        ('Arrangements', '· đã sắp xếp những gì', 'We have already … . On Saturday, … is …',
         ['We have already booked', 'two rooms,', "and Nam's brother", 'is picking us up at six.'], "We have already booked two rooms, and on Saturday morning Nam's brother is picking us up at six."),
        ('Activities', '· sẽ làm gì ở đó', 'In … , we are going to … and …',
         ['In Ninh Binh,', 'we are going to take a boat', 'through the caves', 'and rent bicycles.'], 'In Ninh Binh, we are going to take a boat through the caves and rent bicycles.'),
        ('Why you are looking forward to it', '· vì sao bạn mong chờ', 'I am really looking forward to it because …',
         ['I am really looking forward', 'to this trip', 'because I need a rest', 'after a busy year.'], 'I am really looking forward to this trip because I need a rest after a busy year.'),
    ],
    model='I’d like to talk about a trip to Ninh Binh that I am going to take next month. I am going there with three friends from my English class, and we are staying for two nights. We have already made most of the arrangements. I have booked two rooms in a small guesthouse near the river, and my friend Nam has bought our train tickets. On Saturday morning, his brother is picking us up at six and taking us to the station, so I am going to pack my bag the night before. In Ninh Binh, we are going to take a boat through the caves, rent bicycles and visit an old temple. I am really looking forward to this trip for two reasons. Firstly, I have worked very hard this year, and I need a rest. Secondly, this is our first trip together, and I am sure that we are going to have a lot of fun.',
)
SP3 = [
    ('Is it better to plan a trip carefully or to decide things on the way?', '· nên lên kế hoạch kỹ hay vừa đi vừa quyết định', 'I think it is better to … , because … . However, …',
     ['I think it is better', 'to plan the important things,', 'like tickets and rooms,', 'before you leave.'], "I think it is better to plan the important things, like tickets and rooms, before you leave. This saves money and time, because hotels are often full at weekends. However, I also like to leave some free time, because the best moments of a trip are often surprises."),
    ('Why do some people cancel their plans at the last minute?', '· vì sao một số người hủy hẹn vào phút chót', 'I think there are two main reasons. Sometimes … . Other people …',
     ['I think there are', 'two main reasons.', 'Sometimes people are ill,', 'or they have extra work.'], "I think there are two main reasons. Sometimes people are ill, or they have extra work, so they cannot come. Other people say yes to every invitation and then feel tired on the day. For example, one of my friends often cancels on Friday evening, because she is exhausted after a long week."),
    ('How has technology changed the way people make arrangements?', '· công nghệ đã thay đổi cách hẹn nhau thế nào', 'Technology has … . In the past, … . Now, …',
     ['Technology has made it', 'very easy.', 'We send one message', 'to the whole group.'], "Technology has made it very easy. In the past, people called each other at home or met in person to agree on a time. Now, we send one message to a group, and everyone answers in a few minutes. On the other hand, it is also easy to cancel, so some people do not take arrangements seriously."),
]

# ---------------- unit test: 20 vocabulary + 20 grammar MCQ (unit_test.py; correct option first) ----------------
TEST_V = [
    ("Many tourists come here in July, so we’re going to <B> at the hotel a few weeks before the trip.", ["book a room", "set off", "pack", "plan ahead"]),
    ("We’re leaving at five in the morning, so I’m going to <B> my clothes and books tonight.", ["pack", "stay", "confirm", "cancel"]),
    ("This <B> is very heavy! How many clothes and shoes are you taking?", ["suitcase", "ticket", "appointment", "weekend"]),
    ("You can’t get on the train without a <B>. Buy one at the station or on your phone.", ["ticket", "suitcase", "budget", "weekend"]),
    ("Good evening. Do you have a <B>? — Yes, a table for four at seven o’clock.", ["reservation", "suitcase", "ticket", "budget"]),
    ("She works from Monday to Friday, so she usually visits her parents at the <B>.", ["weekend", "tomorrow", "appointment", "reservation"]),
    ("Today is Wednesday, and the meeting is on Thursday. So I’m seeing you <B>.", ["tomorrow", "next month", "yesterday", "last night"]),
    ("It’s December now. My sister is getting married <B>, in January.", ["next month", "tomorrow", "last month", "tonight"]),
    ("We’re going to <B> at my uncle’s house for three nights, so we don’t need a hotel.", ["stay", "visit", "pack", "confirm"]),
    ("On Sunday, we’re going to <B> the old market and a small museum.", ["visit", "stay", "pack", "set off"]),
    ("We’ve agreed on the time, the place and the food, so all the <B> for the party are ready.", ["arrangements", "appointments", "suitcases", "tickets"], "arrangement = sự sắp xếp", "V1"),
    ("I have a dentist <B> at ten tomorrow, because one of my teeth hurts.", ["appointment", "reservation", "budget", "ticket"], None, "V2"),
    ("Good news! The hotel has just called to <B> our room. Now we’re sure that we have a place to stay.", ["confirm", "cancel", "pack", "visit"], None, "V3"),
    ("There’s a big storm at the beach, so we’re going to <B> our trip. We’re staying at home this weekend.", ["cancel", "confirm", "pack", "book"], None, "V4"),
    ("Are you <B> on Friday afternoon? — No, sorry. I’m busy then, but I’m free on Saturday.", ["available", "busy", "late", "tired"], None, "V5"),
    ("Let’s <B> in front of the cinema at six and buy our tickets together.", ["meet up", "plan ahead", "pack", "confirm"]),
    ("You don’t need a taxi from the airport. My brother has a car, and he’s going to <B>.", ["pick you up", "pack you", "confirm you", "cancel you"], "pick someone up = đón ai"),
    ("It’s a long way to Da Lat, so we’re going to <B> at five in the morning and get there before lunch.", ["set off", "stay", "book a room", "plan ahead"]),
    ("We only have two million dong for the whole trip. With this small <B>, we’re going to stay in a cheap hotel.", ["budget", "suitcase", "ticket", "appointment"]),
    ("Trains are always full at Tet, so it’s a good idea to <B> and buy your tickets two months before the holiday.", ["plan ahead", "set off", "meet up", "stay"]),
]
TEST_G = [
    ("Our group is going <B> spend the weekend at the seaside.", ["to", "for", "at", "in"], "be going to + V1", "G1"),
    ("I <B> Lan at the station next Friday evening. We agreed on the time last night.", ["am meeting", "meeting", "met", "was meeting"], "lịch hẹn đã chốt → am + V-ing", "G2"),
    ("Minh is <B> us up at seven tomorrow morning.", ["picking", "pick", "picks", "picked"], "is + V-ing: lịch đã chốt (tomorrow morning)", "G3"),
    ("She is going to <B> the hotel and ask about breakfast.", ["call", "calls", "calling", "called"], "going to + V1 (call)", "G4"),
    ("<B> you meeting them tomorrow? — Yes, at nine o’clock.", ["Are", "Do", "Did", "Have"], "Are + S + V-ing? hỏi lịch hẹn", "G5"),
    ("We <B> not going to rush. We have the whole weekend.", ["are", "do", "have", "did"], "S + are + not + going to + V1", "G6"),
    ("Are you going to pack tonight? — Yes, I <B>.", ["am", "do", "are", "have"], "Are you …? → Yes, I am."),
    ("Is your brother coming with us on Sunday? — No, he <B>. He’s working all day.", ["isn’t", "doesn’t", "hasn’t", "aren’t"], "Is he …? → No, he isn’t."),
    ("What <B> you doing this weekend? — I’m visiting my grandparents.", ["are", "do", "have", "did"], "What are you doing …? hỏi lịch cuối tuần"),
    ("What time <B> off tomorrow? — At six, so let’s go to bed early.", ["are we setting", "do we setting", "we are setting", "are we set"], "câu hỏi: What time + are + S + V-ing?"),
    ("Look at those black clouds! It <B>.", ["is going to rain", "rained", "is going rain", "has rained"], "có dấu hiệu trước mắt → is going to + V1"),
    ("I <B> Japanese next year. I’ve already bought the books.", ["am going to study", "studied", "was studying", "going to study"], "dự định trong tương lai → am going to + V1"),
    ("We <B> to Hue next Sunday. Here are our plane tickets.", ["are flying", "flew", "were flying", "have flown"], "đã có vé (next Sunday) → are + V-ing"),
    ("They <B> going to book a table tonight. They’re eating at home.", ["aren’t", "don’t", "didn’t", "haven’t"], "phủ định của be going to: aren’t going to"),
    ("Are you <B> to invite your teacher to the party next week?", ["going", "go", "goes", "went"], "Are + S + going to + V1?"),
    ("Sorry, I can’t meet you tonight. I <B> dinner with my aunt at seven.", ["am having", "had", "have had", "was having"], "lịch hẹn tối nay → am + V-ing"),
    ("How long <B> to stay in Da Nang? — For three nights.", ["are they going", "do they going", "they are going", "did they going"], "How long + are + S + going to + V1?"),
    ("She isn’t going to <B> a big suitcase. She only needs a small bag.", ["take", "takes", "taking", "took"], "going to + V1 (take)"),
    ("Where <B> staying next week? — At a small hotel near the beach.", ["are you", "do you", "you are", "did you"], "Where + are + S + V-ing?"),
    ("My cousins have bought a new house. They <B> next month.", ["are moving", "moved", "is moving", "were moving"], "lịch đã chốt (next month), chủ ngữ số nhiều → are + V-ing"),
]
