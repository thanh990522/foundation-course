# -*- coding: utf-8 -*-
"""Lesson part of the Writing theory tabs for L01–L28 (see theory.py). From L29 on, put TH = dict(...) in content_NN.py.
t1_* = Task 1 (the lesson's chart), t2_* = Task 2 (the lesson's essay). Grammar rows follow the lesson's syllabus grammar
(plan/syllabus_42.json). Examples are about other people / things, not sentences of the model answers."""


def T(t1_words, t1_gram, t1_err, t2_words, t2_gram, t2_err):
    return dict(t1_words=t1_words, t1_gram=t1_gram, t1_err=t1_err, t2_words=t2_words, t2_gram=t2_gram, t2_err=t2_err)


TH = {}

TH[1] = T(  # am / is / are
    [("hometown", "quê, nơi sinh ra"), ("be from + nơi", "đến từ …"), ("city", "thành phố"), ("class", "lớp học"),
     ("the biggest group", "nhóm đông nhất"), ("the smallest group", "nhóm ít nhất"), ("per cent", "phần trăm"), ("these two cities", "hai thành phố này")],
    [("… are from + nơi · … is from + nơi", "am / is / are: nói quê của ai", "Eight teachers are from Hue. · One teacher is from Can Tho."),
     ("… are not (aren’t) from …", "Phủ định của be", "Most teachers aren’t from big cities."),
     ("The biggest / smallest group is from …", "Câu tổng quan với is", "The biggest group is from Hue.")],
    ("Twelve students is from Hanoi.", "Twelve students are from Hanoi.", "Chủ ngữ số nhiều đi với are."),
    [("friends from other countries", "bạn bè nước ngoài"), ("practise English", "luyện tiếng Anh"), ("chat online", "trò chuyện trực tuyến"),
     ("confident", "tự tin"), ("culture", "văn hoá"), ("food and festivals", "món ăn và lễ hội"), ("habit", "thói quen"),
     ("far away", "ở xa"), ("stay in touch", "giữ liên lạc"), ("the internet", "mạng internet")],
    [("It is good / useful for + người + to V", "Nêu lợi ích (giống đề bài)", "It is good for students to learn about other countries."),
     ("S + am / is / are + tính từ", "Mô tả người, vật", "My friend is friendly, and his family is very kind.")],
    ("My friend he is from Japan.", "My friend is from Japan.", "Không lặp lại chủ ngữ bằng đại từ."))

TH[2] = T(  # possessive adjectives, 's
    [("family member", "thành viên gia đình"), ("favourite", "yêu thích nhất"), ("mother / father", "mẹ / bố"), ("grandmother", "bà"),
     ("sister / brother", "chị em gái / anh em trai"), ("answer", "câu trả lời"), ("the most popular answer", "câu trả lời phổ biến nhất"), ("almost half", "gần một nửa")],
    [("số + students’ + N", "Sở hữu cách số nhiều: dấu ’ sau chữ s", "Five students’ favourite person is their aunt."),
     ("one student’s + N", "Sở hữu cách số ít: ’s", "One student’s favourite person is his uncle."),
     ("their / his / her + N", "Tính từ sở hữu", "Six students love their grandfather most.")],
    ("Eleven student’s favourite member is they mother.", "Eleven students’ favourite member is their mother.", "students’ (số nhiều) và their (tính từ sở hữu)."),
    [("grandparents", "ông bà"), ("look after", "chăm sóc"), ("work all day", "làm việc cả ngày"), ("help with homework", "giúp làm bài tập"),
     ("tell stories", "kể chuyện"), ("family traditions", "truyền thống gia đình"), ("lonely", "cô đơn"), ("noisy", "ồn ào"),
     ("benefit", "lợi ích"), ("closer and stronger", "gắn bó và bền chặt hơn")],
    [("my / our / their + N", "Nói về gia đình mình", "My grandmother cooks our dinner every day."),
     ("N’s + N · N số nhiều + ’ + N", "Sở hữu cách", "My father’s parents live with us. · My grandparents’ house is big.")],
    ("The house of my grandparents is big.", "My grandparents’ house is big.", "Dùng sở hữu cách ’s / ’ với người."))

TH[3] = T(  # have / has got, adjective order
    [("hair", "tóc"), ("short / long", "ngắn / dài"), ("straight / curly", "thẳng / xoăn"), ("kind of", "loại, kiểu"),
     ("common", "phổ biến"), ("altogether", "tính tổng cộng"), ("very popular", "rất được ưa chuộng"), ("in this class", "trong lớp này")],
    [("… have got / has got + N", "Mô tả ngoại hình (have got)", "Ten teachers have got short hair. · One teacher has got curly hair."),
     ("độ dài + kiểu + hair", "Thứ tự tính từ: short straight hair", "Seven boys have got short straight hair."),
     ("… haven’t got / hasn’t got + N", "Phủ định", "Most boys haven’t got long hair.")],
    ("Nine students has got straight long hair.", "Nine students have got long straight hair.", "students → have got; độ dài đứng trước kiểu tóc."),
    [("appearance", "ngoại hình"), ("notice", "để ý thấy"), ("face, hair and clothes", "khuôn mặt, tóc và quần áo"), ("clean and tidy", "sạch sẽ, gọn gàng"),
     ("job interview", "phỏng vấn xin việc"), ("character", "tính cách"), ("rude / unkind", "thô lỗ / không tử tế"), ("friendly / helpful", "thân thiện / hay giúp đỡ"),
     ("good-looking", "ưa nhìn"), ("judge", "đánh giá (người khác)"), ("take time to know people", "dành thời gian để hiểu người khác")],
    [("S + has got / have got + tính từ + N", "Mô tả người", "My friend has got a kind face and a warm smile."),
     ("It is true that … However, …", "Thừa nhận rồi phản bác (bố cục của bài này)", "It is true that clothes are important. However, character is more important.")],
    ("She has got hair long.", "She has got long hair.", "Tính từ đứng trước danh từ."))

TH[4] = T(  # a/an, singular/plural, this/that/these/those
    [("school bag", "cặp sách"), ("colour", "màu"), ("black / blue / pink", "đen / xanh dương / hồng"), ("red / orange", "đỏ / cam"),
     ("bag – bags", "cái cặp – những cái cặp"), ("in total", "tổng cộng"), ("not a popular colour", "không phải màu phổ biến"), ("the least popular", "ít phổ biến nhất")],
    [("… have got a / an + N", "a + phụ âm · an + nguyên âm", "Six students have got a red pencil case. · Two have got an orange one."),
     ("N + s (số nhiều)", "Nhiều vật thêm -s", "Black bags are the most popular. · There are twelve black bags.")],
    ("Two students have got a orange bag.", "Two students have got an orange bag.", "an trước âm nguyên âm (orange)."),
    [("school uniform", "đồng phục"), ("own clothes", "quần áo riêng"), ("equal", "bình đẳng"), ("expensive", "đắt"), ("fashion", "thời trang"),
     ("poor families", "gia đình nghèo"), ("save time and money", "tiết kiệm thời gian và tiền"), ("personality", "cá tính"),
     ("advantage / disadvantage", "ưu điểm / nhược điểm"), ("comfortable", "thoải mái")],
    [("a / an + N số ít · N số nhiều + s", "Nói về đồ vật", "A uniform is cheap. Students need two shirts and a jacket."),
     ("this / that + N số ít · these / those + N số nhiều", "Chỉ vật", "These clothes are expensive, but this uniform is cheap.")],
    ("Students wear a uniforms.", "Students wear uniforms.", "Không dùng a với danh từ số nhiều."))

TH[5] = T(  # there is / are, prepositions of place
    [("bedroom", "phòng ngủ"), ("furniture", "đồ nội thất"), ("wardrobe", "tủ quần áo"), ("lamp", "đèn"), ("bookshelf", "giá sách"),
     ("mirror", "gương"), ("carpet", "thảm"), ("most bedrooms", "hầu hết các phòng ngủ"), ("a small number of", "một số ít")],
    [("There is a / an + N + in …", "Một vật (số ít)", "There is a desk in 18 bedrooms."),
     ("There are + N số nhiều + in …", "Nhiều vật", "There are posters in nine bedrooms."),
     ("in + số + of the + số + N", "x trong tổng số y", "There is a TV in 6 of the 30 bedrooms.")],
    ("There are a desk in 18 bedrooms.", "There is a desk in 18 bedrooms.", "There is + a + danh từ số ít."),
    [("countryside", "nông thôn"), ("flat", "căn hộ"), ("space", "không gian"), ("garden", "vườn"), ("clean air", "không khí trong lành"),
     ("quiet", "yên tĩnh"), ("convenient", "tiện lợi"), ("schools, hospitals, shops", "trường học, bệnh viện, cửa hàng"), ("find jobs", "tìm việc"),
     ("practical", "thiết thực"), ("depend on", "tuỳ thuộc vào")],
    [("There is / There are + N + near / next to / in …", "Nói nơi đó có gì", "There is a big market near my flat, and there are two schools next to it."),
     ("There isn’t a … / There aren’t any …", "Nói nơi đó không có gì", "There aren’t any hospitals in my grandparents’ village.")],
    ("In the city have many jobs.", "There are many jobs in the city.", "Dùng there are, không dùng have."))

TH[6] = T(  # present simple +/-, s/es
    [("parent – parents", "bố hoặc mẹ – bố mẹ"), ("workplace", "nơi làm việc"), ("office", "văn phòng"), ("factory", "nhà máy"),
     ("shop / market", "cửa hàng / chợ"), ("hospital", "bệnh viện"), ("farm", "nông trại"), ("work in / on", "làm việc ở")],
    [("số + parents + work + in / on + nơi", "Hiện tại đơn, chủ ngữ số nhiều", "Seven parents work in a bank. · Two work on a boat."),
     ("one parent + works …", "Chủ ngữ số ít: thêm -s", "One parent works in a restaurant."),
     ("… do not (don’t) work …", "Phủ định", "Most parents do not work at home.")],
    ("Twelve parents works in an office.", "Twelve parents work in an office.", "Chủ ngữ số nhiều: động từ không thêm -s."),
    [("salary", "lương"), ("high / low", "cao / thấp"), ("pay for", "chi trả cho"), ("a home, food and education", "nhà ở, thức ăn và giáo dục"),
     ("enjoy your work", "yêu thích công việc"), ("colleague", "đồng nghiệp"), ("a friendly workplace", "nơi làm việc thân thiện"),
     ("stressful", "căng thẳng"), ("live comfortably", "sống thoải mái"), ("eight hours a day", "tám tiếng mỗi ngày")],
    [("He / She + V-s / V-es", "Hiện tại đơn ngôi thứ ba", "My uncle works in a bank, and he earns a good salary."),
     ("He / She doesn’t + V", "Phủ định ngôi thứ ba", "He doesn’t enjoy his job, so he feels tired.")],
    ("My mother don’t like her job.", "My mother doesn’t like her job.", "He / she / it đi với doesn’t."))

TH[7] = T(  # present simple questions, frequency, at/on/in
    [("get up", "thức dậy"), ("on weekdays", "vào ngày thường"), ("at the weekend", "vào cuối tuần"), ("before / after", "trước / sau"),
     ("between … and …", "trong khoảng … đến …"), ("half past six", "sáu giờ rưỡi"), ("early / late", "sớm / muộn"), ("usually", "thường")],
    [("số + students + get up + at / before / after + giờ", "Giờ đi với at, before, after", "Eight teachers get up at six o’clock."),
     ("between six and half past six", "Khoảng giờ 6:00–6:30", "Ten students get up between seven and half past seven."),
     ("On weekdays, … · At the weekend, …", "Giới từ thời gian on / at", "On weekdays, most teachers get up early.")],
    ("In the weekend, half of the students gets up late.", "At the weekend, half of the students get up late.", "at the weekend; students → get up."),
    [("get up early", "dậy sớm"), ("good habit", "thói quen tốt"), ("arrive on time", "đến đúng giờ"), ("a regular routine", "nếp sinh hoạt đều đặn"),
     ("enough sleep", "ngủ đủ giấc"), ("go to bed late", "đi ngủ muộn"), ("an extra hour in bed", "ngủ thêm một tiếng"), ("tired", "mệt"),
     ("healthy", "khoẻ mạnh"), ("the most important thing", "điều quan trọng nhất")],
    [("always / usually / often / sometimes / never + V", "Trạng từ tần suất đứng trước động từ thường", "I usually get up at six, but I sometimes sleep late on Sunday."),
     ("at + giờ · on + ngày · in the morning", "Giới từ thời gian", "I get up at 6 a.m. on Monday and go to bed at 10 in the evening.")],
    ("I get up always at six.", "I always get up at six.", "Trạng từ tần suất đứng trước động từ thường."))

TH[8] = T(  # countable / uncountable, some / any
    [("breakfast", "bữa sáng"), ("bread", "bánh mì"), ("rice", "cơm"), ("noodles", "mì, phở"), ("cereal and milk", "ngũ cốc và sữa"),
     ("nothing", "không ăn gì"), ("school days", "ngày đi học"), ("have … for breakfast", "ăn … vào bữa sáng")],
    [("have some + N không đếm được", "some với bread, rice, milk", "Seven teachers have some rice for breakfast."),
     ("do not have any + N", "any trong câu phủ định", "Three teachers do not have any breakfast."),
     ("N đếm được + s", "noodles, eggs ở số nhiều", "Five teachers have two eggs.")],
    ("Nine students have some breads.", "Nine students have some bread.", "bread không đếm được, không thêm -s."),
    [("market", "chợ"), ("supermarket", "siêu thị"), ("fresh / fresher food", "đồ ăn tươi / tươi hơn"), ("farmer", "nông dân"),
     ("cheap / cheaper", "rẻ / rẻ hơn"), ("convenient", "tiện lợi"), ("open until late", "mở cửa đến khuya"), ("everything in one place", "mọi thứ ở một chỗ"),
     ("a clear price", "giá rõ ràng"), ("busy people", "người bận rộn")],
    [("some + N (khẳng định) · any + N (phủ định, câu hỏi)", "some / any", "The market has some fresh fish, but it doesn’t have any frozen food."),
     ("N không đếm được + is", "Danh từ không đếm được đi với is", "The food is fresh, and the fruit is cheap.")],
    ("The market sells fresh fishes and meats.", "The market sells fresh fish and meat.", "fish, meat (nói chung) không thêm -s."))

TH[9] = T(  # much / many / a lot of, a little / a few
    [("amount", "lượng"), ("buy – buys", "mua"), ("kilo", "ki-lô-gam"), ("litre", "lít"), ("gram", "gam"), ("vegetables", "rau"),
     ("meat", "thịt"), ("eggs", "trứng"), ("sugar", "đường"), ("a week", "mỗi tuần"), ("average", "trung bình")],
    [("số + kilos / litres / grams + of + N", "Đọc lượng có đơn vị", "Each family buys three litres of oil a week."),
     ("a lot of · not much + N không đếm được · not many + N đếm được", "Nhiều / không nhiều", "They buy a lot of fruit, but not many apples."),
     ("only a little + N không đếm được · only a few + N đếm được", "Chỉ một ít", "They buy only a little salt and only a few lemons.")],
    ("They don’t buy many sugar.", "They don’t buy much sugar.", "sugar không đếm được → much."),
    [("cook at home", "nấu ăn ở nhà"), ("eat out", "ăn ngoài"), ("healthy / healthier", "lành mạnh / lành mạnh hơn"), ("fresh ingredients", "nguyên liệu tươi"),
     ("less oil, salt and sugar", "ít dầu, muối và đường hơn"), ("cheap / cheaper", "rẻ / rẻ hơn"), ("spend time with each other", "dành thời gian cho nhau"),
     ("restaurant", "nhà hàng"), ("special occasion", "dịp đặc biệt"), ("most of the time", "phần lớn thời gian")],
    [("much / many / a lot of + N", "Nói về lượng", "Restaurant food often has a lot of oil and too much salt."),
     ("a little + N không đếm được · a few + N đếm được", "Một ít", "At home, we use a little oil and a few vegetables from our garden.")],
    ("Restaurant food has many salt.", "Restaurant food has a lot of salt.", "salt không đếm được: much / a lot of."))

TH[10] = T(  # would like, object pronouns
    [("end-of-year dinner", "bữa tiệc cuối năm"), ("restaurant", "nhà hàng"), ("choice", "lựa chọn"), ("pizza", "pizza"), ("fried chicken", "gà rán"),
     ("sandwiches", "bánh mì kẹp"), ("noodle soup", "phở, bún nước"), ("salad", "rau trộn"), ("more than half", "hơn một nửa")],
    [("số + students + would like + N", "Mong muốn (would like)", "Seven students would like sushi."),
     ("Only … of them would like …", "Đại từ tân ngữ them sau of", "Only three of them would like soup.")],
    ("Ten students would like to pizza.", "Ten students would like pizza.", "would like + danh từ, hoặc would like to + động từ."),
    [("tip / leave a tip", "tiền boa / để lại tiền boa"), ("waiter / waitress", "bồi bàn nam / nữ"), ("say thank you", "cảm ơn"), ("salary", "lương"),
     ("income", "thu nhập"), ("friendly and fast service", "phục vụ thân thiện và nhanh"), ("slow service", "phục vụ chậm"), ("rude", "thô lỗ"),
     ("pay extra", "trả thêm"), ("a choice / a rule", "một lựa chọn / một quy định"), ("fair", "công bằng")],
    [("would like + N / to V", "Nói mong muốn lịch sự", "Most customers would like friendly service."),
     ("V + me / him / her / us / them", "Đại từ tân ngữ sau động từ", "The waiter helps us, so we thank him.")],
    ("Customers give they a tip.", "Customers give them a tip.", "Sau động từ dùng đại từ tân ngữ them."))

TH[11] = T(  # mine / yours, one / ones
    [("buy online", "mua trực tuyến"), ("shopping centre", "trung tâm mua sắm"), ("market", "chợ"), ("small shops", "cửa hàng nhỏ"),
     ("clothes", "quần áo"), ("books", "sách"), ("way to buy", "cách mua"), ("different", "khác")],
    [("buy + N + online / in / at + nơi", "Mua ở đâu", "Seven students buy shoes online."),
     ("… buy them in / at …", "Dùng them để không lặp lại danh từ", "Nine students buy their shoes online, and five buy them at the market."),
     ("… are different.", "Chuyển sang nhóm thứ hai", "Shoes are different. Most students buy them in shops.")],
    ("Thirteen students buy clothes online, and nine buy clothes in a shopping centre.", "Thirteen students buy clothes online, and nine buy them in a shopping centre.",
     "Dùng them để không lặp lại danh từ."),
    [("shop online", "mua sắm trực tuyến"), ("save time", "tiết kiệm thời gian"), ("delivery", "giao hàng"), ("compare prices", "so sánh giá"),
     ("read reviews", "đọc đánh giá"), ("at a discount", "được giảm giá"), ("see and touch the product", "xem và chạm vào sản phẩm"),
     ("try on clothes", "thử quần áo"), ("the size and fit", "cỡ và độ vừa"), ("shop assistant", "nhân viên bán hàng")],
    [("one / ones", "Thay cho danh từ đã nói", "I like the blue shirt, but my sister prefers the red one."),
     ("mine / yours / hers / ours", "Đại từ sở hữu", "My phone is old, but hers is new.")],
    ("I want a red one shirt.", "I want a red shirt. / I want a red one.", "one thay cho danh từ, không đi cùng danh từ."))

TH[12] = T(  # can / cannot + V
    [("ride a bike", "đi xe đạp"), ("swim", "bơi"), ("cook a meal", "nấu một bữa ăn"), ("play chess", "chơi cờ vua"),
     ("play a musical instrument", "chơi nhạc cụ"), ("most students", "hầu hết học sinh"), ("a small number", "một số ít"), ("this means that …", "điều này có nghĩa là …")],
    [("số + students + can + V", "Khả năng: can + động từ nguyên mẫu", "Fifteen students can dance."),
     ("… cannot (can’t) + V", "Không có khả năng", "So, fifteen students cannot dance."),
     ("how many students can + V", "Câu giới thiệu", "The bar chart shows how many students can speak two languages.")],
    ("Eighteen students can to swim.", "Eighteen students can swim.", "Sau can là động từ nguyên mẫu, không có to."),
    [("homework", "bài tập về nhà"), ("remember what they learn", "nhớ điều đã học"), ("practise new skills", "luyện kỹ năng mới"),
     ("work alone", "tự làm một mình"), ("manage their time", "quản lý thời gian"), ("hand in assignments on time", "nộp bài đúng hạn"),
     ("too much homework", "quá nhiều bài tập"), ("free time", "thời gian rảnh"), ("short, useful tasks", "bài tập ngắn, hữu ích")],
    [("can / cannot + V", "Nói khả năng, lợi ích", "With homework, students can practise new words at home."),
     ("need to / want to + V", "Động từ + to + V", "Students need to rest after school.")],
    ("Students can learning at home.", "Students can learn at home.", "can + động từ nguyên mẫu."))

TH[13] = T(  # like / enjoy + V-ing, want to, go V-ing
    [("free-time activity", "hoạt động lúc rảnh"), ("playing football", "chơi bóng đá"), ("listening to music", "nghe nhạc"), ("going shopping", "đi mua sắm"),
     ("going cycling", "đi xe đạp (dạo)"), ("playing the guitar", "chơi đàn ghi-ta"), ("the same number of", "cùng số lượng"), ("best / most", "nhất")],
    [("like / enjoy / love + V-ing", "Sở thích: động từ thêm -ing", "Eight students enjoy playing badminton."),
     ("go + V-ing", "go shopping, go cycling, go swimming", "Five students like going swimming."),
     ("V-ing + is the most popular activity", "V-ing làm chủ ngữ", "Dancing is the most popular activity.")],
    ("Nine students enjoy play football.", "Nine students enjoy playing football.", "enjoy + V-ing."),
    [("team sports", "thể thao đồng đội"), ("hobby", "sở thích"), ("alone", "một mình"), ("teenager", "thiếu niên"), ("social skills", "kỹ năng xã hội"),
     ("listen, share and support", "lắng nghe, chia sẻ và hỗ trợ"), ("keep teenagers active", "giúp thiếu niên năng động"), ("valuable", "có giá trị"),
     ("relax", "thư giãn"), ("patient", "kiên nhẫn"), ("quiet people", "người trầm tính")],
    [("enjoy / like + V-ing · want to + V", "Sở thích và mong muốn", "My brother enjoys playing football, and he wants to join a team."),
     ("V-ing + động từ", "Hoạt động làm chủ ngữ", "Playing chess helps us become more patient.")],
    ("Teenagers enjoy to play team sports.", "Teenagers enjoy playing team sports.", "enjoy + V-ing."))

TH[14] = T(  # short answers, too / either, so / neither
    [("feel", "cảm thấy"), ("tired", "mệt"), ("bored", "chán"), ("happy", "vui"), ("excited", "háo hức"), ("Monday morning", "sáng thứ Hai"),
     ("Friday afternoon", "chiều thứ Sáu"), ("two times of the week", "hai thời điểm trong tuần"), ("not many", "không nhiều")],
    [("số + students + feel + tính từ", "Cảm xúc: feel + tính từ", "Eight students feel nervous."),
     ("… , and … feel … too", "Thêm ý giống nhau (khẳng định): too", "Six students feel sleepy, and four feel hungry too."),
     ("not … either", "Thêm ý giống nhau (phủ định): either", "Not many students feel angry, and not many feel sad either.")],
    ("Thirteen students feel tiring on Monday morning.", "Thirteen students feel tired on Monday morning.", "Cảm xúc của người dùng -ed: tired, bored."),
    [("keep your feelings to yourself", "giữ cảm xúc cho riêng mình"), ("talk about feelings", "nói ra cảm xúc"), ("feel less lonely", "bớt cô đơn"),
     ("small worries", "những lo lắng nhỏ"), ("big problems", "vấn đề lớn"), ("useful advice", "lời khuyên hữu ích"), ("upset about …", "buồn bực vì …"),
     ("private", "riêng tư"), ("calm", "bình tĩnh"), ("happier, calmer and stronger", "vui hơn, bình tĩnh hơn và mạnh mẽ hơn")],
    [("feel + tính từ -ed", "Nói cảm xúc", "I feel worried before exams."),
     ("… , and I do too. · So do I. · Neither do I.", "Đồng ý với người khác", "My friend talks to her mother, and I do too.")],
    ("I feel boring when I am alone.", "I feel bored when I am alone.", "Cảm xúc của người: bored, không phải boring."))

TH[15] = T(  # present continuous
    [("people", "người (số nhiều)"), ("walking", "đi bộ"), ("running", "chạy bộ"), ("doing exercise", "tập thể dục"), ("sitting and talking", "ngồi trò chuyện"),
     ("reading", "đọc sách"), ("count – counted", "đếm – đã đếm"), ("at this time", "vào lúc này"), ("some kind of exercise", "một kiểu vận động nào đó")],
    [("số + people + are + V-ing", "Hiện tại tiếp diễn: việc đang diễn ra", "Ten people are playing badminton."),
     ("one person + is + V-ing", "Chủ ngữ số ít", "One man is selling ice cream."),
     ("what + số + people + are doing", "Câu giới thiệu", "The bar chart shows what 50 people are doing in the library.")],
    ("Twenty-eight people is walk in the park.", "Twenty-eight people are walking in the park.", "people số nhiều → are + V-ing."),
    [("spend time together", "dành thời gian bên nhau"), ("busy with work, study and phones", "bận việc, học và điện thoại"), ("these days", "ngày nay"),
     ("work longer hours", "làm việc nhiều giờ hơn"), ("as a result", "vì vậy"), ("phones and TV", "điện thoại và TV"), ("at weekends", "vào cuối tuần"),
     ("during Tet", "trong dịp Tết"), ("modern life", "cuộc sống hiện đại"), ("family meal", "bữa cơm gia đình")],
    [("am / is / are + V-ing", "Thay đổi đang diễn ra hiện nay", "More parents are working at the weekend these days."),
     ("One person is …ing, another is …ing.", "Mô tả cảnh trong nhà", "My father is reading the news, and my sister is chatting online.")],
    ("Families are spend less time together.", "Families are spending less time together.", "be + V-ing."))

TH[16] = T(  # present simple vs continuous, it
    [("travel to school", "đi đến trường"), ("by bike / by motorbike", "bằng xe đạp / xe máy"), ("by bus / by car", "bằng xe buýt / ô tô"), ("on foot", "đi bộ"),
     ("cycle", "đạp xe"), ("a rainy day", "một ngày mưa"), ("usually", "thường ngày"), ("today", "hôm nay"), ("in contrast", "ngược lại")],
    [("Usually, … + V (hiện tại đơn)", "Thói quen thường ngày", "Usually, ten students go by bus."),
     ("Today, … + are + V-ing", "Việc đang xảy ra hôm nay", "Today, fifteen students are going by bus."),
     ("by + phương tiện · on foot", "Phương tiện", "Six students go by car, and three go on foot.")],
    ("Today it rains, so many students take the bus.", "Today it is raining, so many students are taking the bus.", "Việc đang xảy ra hôm nay → hiện tại tiếp diễn."),
    [("weather", "thời tiết"), ("have a big effect on", "ảnh hưởng lớn tới"), ("daily lives", "cuộc sống hằng ngày"), ("change our routines", "thay đổi nếp sinh hoạt"),
     ("the rainy season", "mùa mưa"), ("leave home earlier", "rời nhà sớm hơn"), ("storm", "bão"), ("extra food and water", "thêm đồ ăn và nước"),
     ("check the forecast", "xem dự báo thời tiết"), ("air conditioner", "máy điều hoà"), ("technology", "công nghệ")],
    [("usually + V (hiện tại đơn) · but this week + am / is / are + V-ing", "So sánh thói quen và việc đang xảy ra", "I usually cycle to school, but this week I am taking the bus."),
     ("It rains a lot · It is raining · It is hot", "Chủ ngữ it cho thời tiết", "In July it rains a lot, and today it is raining again.")],
    ("Is raining a lot in the rainy season.", "It rains a lot in the rainy season.", "Câu thời tiết cần chủ ngữ it."))

TH[17] = T(  # prepositions of place, a / an / the
    [("place", "địa điểm"), ("in town", "trong thị trấn, thành phố"), ("the park", "công viên"), ("the shopping centre", "trung tâm mua sắm"),
     ("the cinema", "rạp chiếu phim"), ("the library", "thư viện"), ("the swimming pool", "bể bơi"), ("go to", "đi tới"), ("two thirds", "hai phần ba")],
    [("like going to + the + nơi", "Nơi cụ thể trong thị trấn dùng the", "Seven students like going to the museum."),
     ("the most / least popular place", "Câu tổng quan", "The museum is the least popular place.")],
    ("Eleven students like going to park.", "Eleven students like going to the park.", "Nơi cụ thể dùng the."),
    [("city centre", "trung tâm thành phố"), ("neighbourhood", "khu dân cư"), ("everything you need", "mọi thứ bạn cần"), ("opposite", "đối diện"),
     ("on the corner", "ở góc phố"), ("in the square", "ở quảng trường"), ("on foot", "đi bộ"), ("calmer and healthier", "yên bình và tốt cho sức khoẻ hơn"),
     ("cheaper and bigger", "rẻ hơn và rộng hơn"), ("bus stop", "trạm xe buýt"), ("good transport", "giao thông thuận tiện")],
    [("There is a … opposite / next to / on the corner of …", "Giới từ nơi chốn", "There is a bakery opposite my house and a bank on the corner."),
     ("a + N (lần đầu nhắc) · the + N (đã nhắc)", "a / an / the", "There is a park near my home. The park is quiet at night.")],
    ("There is a bus stop in front my house.", "There is a bus stop in front of my house.", "in front of (phải có of)."))

TH[18] = T(  # to / in / at; across / along / through; How long does it take?
    [("journey", "hành trình"), ("get to school", "đến trường"), ("minutes", "phút"), ("less than", "ít hơn"), ("more than", "nhiều hơn"),
     ("between … and …", "từ … đến …"), ("half an hour", "nửa tiếng"), ("take (time)", "mất (thời gian)"), ("every morning", "mỗi sáng")],
    [("It takes + người + thời gian + to V", "Mất bao lâu", "It takes nine students 15 minutes to get to school."),
     ("For + số + students, it takes …", "Đưa nhóm người lên đầu câu", "For six students, it takes more than an hour."),
     ("The journey takes + thời gian", "Chủ ngữ the journey", "The journey takes less than five minutes for four students.")],
    ("It takes thirteen students 10–20 minutes go to school.", "It takes thirteen students 10–20 minutes to get to school.", "It takes + người + thời gian + to V."),
    [("short journeys", "quãng đường ngắn"), ("walk / take the bus", "đi bộ / đi xe buýt"), ("free", "miễn phí"), ("good for our health", "tốt cho sức khoẻ"),
     ("on foot", "đi bộ"), ("walk along …", "đi dọc theo …"), ("cross the road", "băng qua đường"), ("wait at the bus stop", "chờ ở trạm xe buýt"),
     ("heavy rain / heavy bags", "mưa to / túi nặng"), ("distance", "khoảng cách"), ("route", "tuyến đường")],
    [("It takes + thời gian + to V", "Thời gian đi lại", "It takes ten minutes to walk to the market."),
     ("walk along / across / through + nơi", "Giới từ chỉ chuyển động", "I walk along the river, across the bridge and through the park.")],
    ("It takes ten minutes for walk to school.", "It takes ten minutes to walk to school.", "It takes … to + V."))

TH[19] = T(  # what / which / how; questions and negatives
    [("use a phone", "dùng điện thoại"), ("hours a day", "giờ mỗi ngày"), ("daily phone time", "thời gian dùng điện thoại mỗi ngày"), ("on school days", "vào ngày đi học"),
     ("at the weekend", "vào cuối tuần"), ("less than one hour", "ít hơn một giờ"), ("one to two hours", "một đến hai giờ"), ("over three hours", "hơn ba giờ")],
    [("use + their phones + for + thời gian", "Thời lượng đi với for", "Nine students use their phones for two hours."),
     ("how many hours a day + S + V", "Câu giới thiệu với how many", "The bar chart shows how many hours a day 30 students watch TV."),
     ("… do not use … for more than …", "Phủ định hiện tại đơn", "Most students do not use their phones for more than three hours.")],
    ("Twelve students use their phones in one to two hours.", "Twelve students use their phones for one to two hours.", "Thời lượng dùng for."),
    [("notification", "thông báo"), ("turn off", "tắt"), ("focus", "tập trung"), ("keep my attention on …", "giữ sự chú ý vào …"), ("forget", "quên"),
     ("app", "ứng dụng"), ("lead to", "dẫn đến"), ("alert", "thông báo, cảnh báo"), ("group project", "dự án nhóm"), ("short break", "giờ nghỉ ngắn")],
    [("don’t / doesn’t + V", "Phủ định hiện tại đơn", "I don’t check my phone when I study."),
     ("stop + người + from + V-ing", "Ngăn ai làm gì", "Loud music stops me from sleeping.")],
    ("Notifications stop students focus.", "Notifications stop students from focusing.", "stop somebody from + V-ing."))

TH[20] = T(  # do / make / have, phrasal verb objects
    [("household chores", "việc nhà"), ("make the bed", "dọn giường"), ("wash the dishes", "rửa bát"), ("take out the rubbish", "đổ rác"),
     ("sweep the floor", "quét nhà"), ("do the washing", "giặt quần áo"), ("more than one answer", "nhiều hơn một câu trả lời"), ("common chore", "việc nhà phổ biến")],
    [("make the bed · do the washing · do the shopping", "Cụm cố định với make / do", "Twelve students do the shopping. · Ten students make breakfast."),
     ("take out / put away + N", "Cụm động từ", "Eight students put away their clothes."),
     ("Half of the class + V-s", "the class là số ít → động từ thêm -s", "Half of the class does the shopping.")],
    ("Twenty-two students do their bed.", "Twenty-two students make their bed.", "make the bed (không dùng do)."),
    [("share the chores", "chia sẻ việc nhà"), ("household", "hộ gia đình"), ("the same jobs", "cùng một việc"), ("save time", "tiết kiệm thời gian"),
     ("set the table", "dọn bàn ăn"), ("useful skills", "kỹ năng hữu ích"), ("look after themselves", "tự chăm sóc bản thân"),
     ("less time than others", "ít thời gian hơn người khác"), ("a chart on the fridge", "bảng phân công dán tủ lạnh"), ("time to rest", "thời gian nghỉ ngơi")],
    [("do / make + N", "Cụm cố định", "My brother makes breakfast, and I do the shopping."),
     ("V + it / them + tiểu từ", "Đại từ đứng giữa cụm động từ", "The bin is full, so I take it out.")],
    ("Children should make the housework.", "Children should do the housework.", "do the housework."))

TH[21] = T(  # Do you know where …? ; give / bring + two objects
    [("hotel guest", "khách của khách sạn"), ("business traveller", "khách đi công tác"), ("family – families", "gia đình"), ("free Wi-Fi", "Wi-Fi miễn phí"),
     ("breakfast included", "có kèm bữa sáng"), ("swimming pool", "bể bơi"), ("quiet room", "phòng yên tĩnh"), ("balcony", "ban công"), ("none of them", "không ai trong số họ")],
    [("số + business travellers + choose / want + N", "Đọc số trong bảng theo cột", "Four business travellers want a gym."),
     ("For families, …", "Chuyển sang cột thứ hai", "For families, a big room is important."),
     ("None of them choose …", "Số 0", "None of the families choose a gym.")],
    ("Ten business traveller chooses free Wi-Fi.", "Ten business travellers choose free Wi-Fi.", "Số nhiều: travellers choose."),
    [("location", "vị trí"), ("room facilities", "tiện nghi trong phòng"), ("a short trip", "chuyến đi ngắn"), ("spend most of their time outside", "dành phần lớn thời gian ở ngoài"),
     ("close to a station", "gần nhà ga"), ("the main sights", "các điểm tham quan chính"), ("go back to their room", "về phòng"), ("lift", "thang máy"),
     ("heavy luggage", "hành lý nặng"), ("young children", "trẻ nhỏ")],
    [("give / bring + người + vật", "Động từ có hai tân ngữ", "The receptionist gave us a map of the city."),
     ("Do you know where + S + V?", "Câu hỏi gián tiếp", "Do you know where the station is?")],
    ("Do you know where is the station?", "Do you know where the station is?", "Câu hỏi gián tiếp: chủ ngữ đứng trước động từ."))

TH[22] = T(  # was / were, was born
    [("be born – was / were born", "được sinh ra"), ("month", "tháng"), ("January–March", "tháng 1 đến tháng 3"), ("July–September", "tháng 7 đến tháng 9"),
     ("in four groups of three", "chia thành bốn nhóm, mỗi nhóm ba tháng"), ("the first nine months", "chín tháng đầu"), ("the end of the year", "cuối năm"),
     ("the smallest group", "nhóm ít nhất")],
    [("số + students + were born + in / between …", "were born: số nhiều", "Six teachers were born in May."),
     ("only one student + was born …", "was born: số ít", "Only one teacher was born in December."),
     ("between … and …", "Khoảng thời gian", "Eight teachers were born between May and July.")],
    ("Ten students born between July and September.", "Ten students were born between July and September.", "were born (không bỏ were)."),
    [("family stories", "chuyện gia đình"), ("keep", "gìn giữ"), ("young people", "người trẻ"), ("understand the past", "hiểu quá khứ"),
     ("older and younger people", "người lớn tuổi và người trẻ"), ("childhood", "tuổi thơ"), ("look at old photos together", "cùng xem ảnh cũ"),
     ("busy with school", "bận học"), ("a short recording", "một bản ghi âm ngắn"), ("names and dates", "tên và ngày tháng"), ("worth the time", "đáng thời gian")],
    [("was / were + tính từ / nơi", "Quá khứ của be", "My grandfather was a teacher, and his house was near the river."),
     ("was born in / on + thời gian, nơi", "Năm sinh, nơi sinh", "My grandmother was born in 1955 in a small village.")],
    ("My grandmother is born in 1955.", "My grandmother was born in 1955.", "was born (quá khứ)."))

TH[23] = T(  # past simple affirmative, V2
    [("swimming pool", "bể bơi"), ("last Saturday", "thứ Bảy tuần trước"), ("busy / quiet", "đông / vắng"), ("the middle of the day", "giữa ngày"),
     ("noon", "giữa trưa"), ("late afternoon", "chiều muộn"), ("quickly", "nhanh"), ("the busiest time of the day", "lúc đông nhất trong ngày")],
    [("At + giờ, there were + số + people", "there were: quá khứ", "At 9 a.m., there were 15 people in the library."),
     ("went up · went down · rose · fell", "Động từ quá khứ bất quy tắc (V2)", "Then the number fell to 10 at noon."),
     ("… was the busiest / quietest time", "Thời điểm đông / vắng nhất", "Noon was the quietest time.")],
    ("Last Saturday, the number go up in the morning.", "Last Saturday, the number went up in the morning.", "Thời gian đã qua (last Saturday) → quá khứ đơn."),
    [("spend money", "tiêu tiền"), ("enjoy a weekend", "tận hưởng cuối tuần"), ("free or cheap things to do", "việc vui miễn phí hoặc rẻ"),
     ("a free exhibition", "triển lãm miễn phí"), ("memorable", "đáng nhớ"), ("cost almost nothing", "gần như không tốn tiền"), ("worth the money", "đáng tiền"),
     ("save money", "tiết kiệm tiền"), ("special event", "sự kiện đặc biệt"), ("the people and the activity", "con người và hoạt động")],
    [("Last … , S + V2", "Quá khứ đơn để kể ví dụ", "Last Sunday, my family went to the park and had a picnic."),
     ("V-ed (có quy tắc) · V2 (bất quy tắc)", "Động từ quá khứ", "We visited a free museum and saw some old photos.")],
    ("Last Saturday we go to a free exhibition.", "Last Saturday we went to a free exhibition.", "Có last Saturday → quá khứ đơn."))

TH[24] = T(  # did / did not, Who subject questions
    [("go on holiday", "đi nghỉ"), ("last summer", "hè năm ngoái"), ("the beach", "bãi biển"), ("grandparents’ village", "làng quê của ông bà"),
     ("the mountains", "vùng núi"), ("another country", "nước khác"), ("go away", "đi xa"), ("stay at home", "ở nhà")],
    [("số + students + went to / visited + nơi", "Quá khứ đơn", "Seven students went to the lake."),
     ("… did not + V", "Phủ định quá khứ", "Three students did not travel at all."),
     ("Together, that was + số", "Cộng số liệu (quá khứ)", "Together, that was ten students.")],
    ("Four students did not went away.", "Four students did not go away.", "did not + động từ nguyên mẫu."),
    [("plan in advance", "lên kế hoạch trước"), ("leave some time free", "để trống một ít thời gian"), ("necessary", "cần thiết"), ("book", "đặt trước"),
     ("visitor", "du khách"), ("waste time", "lãng phí thời gian"), ("bad weather", "thời tiết xấu"), ("the journey", "chuyến đi, hành trình"),
     ("activity", "hoạt động"), ("keep the rest open", "để phần còn lại linh hoạt")],
    [("S + didn’t + V", "Phủ định quá khứ", "We didn’t plan the last day, so we explored the old town."),
     ("Who + V2 …?", "Câu hỏi chủ ngữ với Who", "Who planned the trip? My father planned it.")],
    ("We didn’t booked a hotel.", "We didn’t book a hotel.", "didn’t + động từ nguyên mẫu."))

TH[25] = T(  # past continuous / simple, when / while
    [("at 8 p.m. last night", "lúc 8 giờ tối qua"), ("doing homework", "làm bài tập"), ("watching TV", "xem TV"), ("playing games", "chơi trò chơi"),
     ("chatting online", "trò chuyện trực tuyến"), ("having dinner", "ăn tối"), ("at that time", "vào lúc đó"), ("still", "vẫn còn"), ("using a screen", "dùng màn hình")],
    [("số + students + were + V-ing", "Quá khứ tiếp diễn: đang làm gì lúc đó", "Nine teachers were reading at 9 p.m."),
     ("one student + was + V-ing", "Chủ ngữ số ít → was", "One teacher was sleeping."),
     ("what + S + were doing at + giờ", "Câu giới thiệu", "The bar chart shows what 20 teachers were doing at 7 a.m.")],
    ("Eleven students were do homework.", "Eleven students were doing homework.", "were + V-ing."),
    [("school magazine", "tạp chí của trường"), ("event", "sự kiện"), ("publish a story", "đăng bài"), ("several people", "nhiều người"),
     ("notice different things", "để ý những điều khác nhau"), ("accurate", "chính xác"), ("account", "lời kể"), ("the full picture", "bức tranh toàn cảnh"),
     ("something unexpected", "điều bất ngờ"), ("check important details", "kiểm tra chi tiết quan trọng"), ("take longer", "mất nhiều thời gian hơn")],
    [("While I was + V-ing, …", "Hành động đang diễn ra (while)", "While I was waiting for the bus, I saw the accident."),
     ("S + was / were + V-ing when + S + V2", "Hành động xen vào (when)", "We were playing football when it started to rain.")],
    ("While I waited the bus, it was starting to rain.", "While I was waiting for the bus, it started to rain.", "Việc dài: was + V-ing; việc xen vào: quá khứ đơn."))

TH[26] = T(  # used to, no "the" with general nouns
    [("grandparents / grandchildren", "ông bà / các cháu"), ("in the past", "ngày xưa"), ("today", "ngày nay"), ("walk to school", "đi bộ đến trường"),
     ("cycle", "đạp xe"), ("take the bus", "đi xe buýt"), ("by motorbike", "bằng xe máy"), ("compare … with …", "so sánh … với …"), ("none of them", "không ai trong số họ")],
    [("số + grandparents + used to + V", "Thói quen trong quá khứ (nay không còn)", "Ten grandparents used to take a boat to school."),
     ("None of them used to + V", "Số 0", "None of them used to drive a car."),
     ("Today, … + V (hiện tại đơn)", "So sánh với hiện nay", "Today, six students go to school by car.")],
    ("Seventeen grandparents use to walk to school.", "Seventeen grandparents used to walk to school.", "used to (có -d) cho thói quen quá khứ."),
    [("old buildings", "công trình cũ"), ("traditions", "truyền thống"), ("modern homes", "nhà hiện đại"), ("history", "lịch sử"),
     ("bring a community together", "gắn kết cộng đồng"), ("festival", "lễ hội"), ("new buildings", "công trình mới"),
     ("a new job for an old building", "công năng mới cho toà nhà cũ"), ("local people", "người dân địa phương"), ("grow", "phát triển")],
    [("S + used to + V", "Quá khứ khác hiện tại", "My grandmother used to sell fruit at the old market."),
     ("Danh từ nói chung không dùng the", "Nói khái quát", "History is important. People need old buildings.")],
    ("The history is important for the young people.", "History is important for young people.", "Nói khái quát: không dùng the."))

TH[27] = T(  # present perfect, ever / never
    [("experience", "trải nghiệm"), ("visit a museum – visited", "thăm bảo tàng"), ("be on a plane – been", "đi máy bay"), ("travel abroad – travelled", "đi nước ngoài"),
     ("see snow – seen", "nhìn thấy tuyết"), ("ride a horse – ridden", "cưỡi ngựa"), ("in their lives", "trong đời"), ("never", "chưa bao giờ")],
    [("số + students + have + V3", "Hiện tại hoàn thành: trải nghiệm", "Twelve students have climbed a mountain."),
     ("… have never + V3", "Chưa bao giờ", "Eighteen students have never climbed a mountain."),
     ("Half of the class has + V3", "the class số ít → has", "Half of the class has eaten sushi.")],
    ("Five students have saw snow.", "Five students have seen snow.", "have + V3 (seen), không dùng V2 (saw)."),
    [("films with English subtitles", "phim có phụ đề tiếng Anh"), ("connect sounds with words", "nối âm thanh với chữ"), ("club", "câu lạc bộ"),
     ("pick up new expressions", "học được cách diễn đạt mới"), ("notebook", "sổ tay"), ("forget to listen", "quên nghe"),
     ("turn them off", "tắt chúng đi"), ("a useful tool", "công cụ hữu ích"), ("a clear purpose", "mục đích rõ ràng"), ("as long as", "miễn là"),
     ("in a smart way", "một cách thông minh")],
    [("I have + V3", "Kinh nghiệm của bản thân", "I have watched ten films with subtitles this year."),
     ("Have you ever + V3? · I have never + V3", "ever / never", "I have never watched a film without subtitles.")],
    ("I have learnt a lot of words last month.", "I learnt a lot of words last month.", "Có thời gian cụ thể (last month) → quá khứ đơn."))

TH[28] = T(  # just / already / yet / still, get
    [("finish a course", "hoàn thành khoá học"), ("online course", "khoá học trực tuyến"), ("week by week", "theo từng tuần"), ("Class A / Class B", "lớp A / lớp B"),
     ("all 30 students", "cả 30 học sinh"), ("nobody", "không ai"), ("stay at", "giữ nguyên ở mức"), ("quickly", "nhanh")],
    [("The number went up from … in … to … in …", "Thay đổi qua các tuần (quá khứ)", "The number went up from two in Week 1 to twelve in Week 4."),
     ("… have already + V3", "Đã xong rồi (already)", "All the students in Class C have already finished."),
     ("… still have not + V3 · … have not + V3 yet", "Vẫn chưa (still / yet)", "Eight students still have not finished.")],
    ("Ten students have not finished still.", "Ten students still have not finished.", "still đứng trước have not."),
    [("shared checklist", "danh sách việc chung"), ("group project", "dự án nhóm"), ("work well together", "làm việc cùng nhau tốt"),
     ("who is doing each job", "ai đang làm việc gì"), ("a name and a deadline", "tên người và hạn chót"), ("still in progress", "vẫn đang làm"),
     ("mark (as done)", "đánh dấu (đã xong)"), ("explain every problem", "giải thích mọi vấn đề"), ("run out of", "hết, cạn"), ("a short conversation", "một cuộc trao đổi ngắn")],
    [("I have just / already + V3", "Vừa / đã làm xong", "I have just finished my part, and Nam has already checked it."),
     ("… haven’t + V3 yet · still haven’t + V3", "Chưa / vẫn chưa", "We haven’t finished the poster yet.")],
    ("I have finished already my part.", "I have already finished my part.", "already đứng giữa have và V3."))


# ---------------- Review L01–L14 (lessons/Review_L01-L14.html): three topics, one theory tab per task ----------------
REVIEW_TH = dict(
    topics=[("A", "Clothes &amp; appearance (L03–L04)"), ("B", "Eating out (L10)"), ("C", "School &amp; studying (L12)")],
    t1_plan=[
        ["<b>A</b> · Favourite colours for clothes", "Biểu đồ cột, 2 nhóm (boys / girls)", "Màu phổ biến nhất của nam và của nữ (không số)",
         "Nhóm nam: các màu từ nhiều đến ít", "Nhóm nữ: các màu từ nhiều đến ít + chỗ giống / khác nhóm nam"],
        ["<b>B</b> · Drinks at a café", "Bảng: 4 đồ uống (hàng) × 3 lớp (cột)", "Đồ uống phổ biến nhất ở cả ba lớp",
         "Đồ uống được chọn nhiều: đọc một hàng qua ba lớp", "Đồ uống được chọn ít + lớp nào khác các lớp còn lại"],
        ["<b>C</b> · Favourite school subjects", "Biểu đồ cột, 1 nhóm", "Môn phổ biến nhất và ít phổ biến nhất",
         "2–3 môn được chọn nhiều nhất (có thể cộng lại)", "Các môn còn lại"]],
    t1_chart_words=[("table", "bảng số liệu"), ("column / row", "cột / hàng"), ("in each class", "ở mỗi lớp"),
                    ("in all three classes", "ở cả ba lớp"), ("the second choice", "lựa chọn thứ hai")],
    t1_words=dict(
        A=[("favourite colour", "màu yêu thích"), ("clothes", "quần áo"), ("boys / girls", "các bạn nam / nữ"), ("black / blue / white", "đen / xanh dương / trắng"),
           ("pink / red", "hồng / đỏ"), ("like … best", "thích … nhất"), ("no boys / no girls", "không bạn nam / nữ nào"), ("two each", "mỗi màu hai bạn")],
        B=[("drink", "đồ uống"), ("café", "quán cà phê"), ("milk tea", "trà sữa"), ("fruit juice", "nước ép trái cây"), ("smoothie", "sinh tố"),
           ("water", "nước lọc"), ("would like to have", "muốn uống, muốn dùng"), ("30 students in each class", "mỗi lớp 30 học sinh")],
        C=[("school subject", "môn học"), ("English / Maths", "tiếng Anh / Toán"), ("PE", "thể dục"), ("Art / History", "Mỹ thuật / Lịch sử"),
           ("favourite subject", "môn yêu thích"), ("choose one subject", "chọn một môn"), ("more than half of the class", "hơn một nửa lớp")]),
    t1_gram=[
        ("số + boys / girls + like + N + best", "Hiện tại đơn (L06) với like: lựa chọn yêu thích", "Four girls like green best."),
        ("no + N số nhiều + V", "Số 0", "No girls choose brown."),
        ("số + students + would like + N", "Mong muốn (L10), đề B", "Eleven students in Class 9A would like hot chocolate."),
        ("số + in Class 6A, số + in Class 7A and số + in Class 8A", "Đọc một hàng của bảng ba lớp", "Five students in Class 9A, four in Class 9B and six in Class 9C would like tea."),
        ("Each student can choose one + N", "can + V (L12): nói cách khảo sát", "Each student can choose one sport.")],
    t1_err=[("Three girls likes pink.", "Three girls like pink.", "Chủ ngữ số nhiều: động từ không thêm -s."),
            ("Eleven students would like to hot chocolate.", "Eleven students would like hot chocolate.", "would like + danh từ, hoặc would like to + động từ.")],
    t2_words=dict(
        A=[("fashionable", "hợp thời trang"), ("expensive / cheap", "đắt / rẻ"), ("comfortable", "thoải mái"), ("comfort really matters", "sự thoải mái rất quan trọng"),
           ("trainers, jeans, a cotton T-shirt", "giày thể thao, quần bò, áo phông cotton"), ("fashion changes quickly", "thời trang thay đổi nhanh"),
           ("old-fashioned", "lỗi thời"), ("a waste of money", "lãng phí tiền"), ("a job interview / a wedding", "phỏng vấn xin việc / đám cưới"),
           ("smart and clean", "lịch sự và sạch sẽ"), ("tidy", "gọn gàng")],
        B=[("fast food restaurant", "nhà hàng đồ ăn nhanh"), ("salt, sugar and oil", "muối, đường và dầu mỡ"), ("vegetables", "rau"),
           ("burgers, fried chicken, sweet drinks", "bánh kẹp, gà rán, nước ngọt"), ("bad for their health", "có hại cho sức khoẻ"),
           ("cheap, quick and popular", "rẻ, nhanh và phổ biến"), ("rarely cook at home", "hiếm khi nấu ăn ở nhà"), ("healthy meals", "bữa ăn lành mạnh"),
           ("meet friends after school", "gặp bạn sau giờ học"), ("once or twice a month", "một, hai lần mỗi tháng"), ("choose healthier food", "chọn đồ ăn lành mạnh hơn")],
        C=[("study online at home", "học trực tuyến ở nhà"), ("ask the teacher questions", "hỏi giáo viên"), ("get help immediately", "được giúp ngay"),
           ("explain", "giải thích"), ("classmates", "bạn cùng lớp"), ("work in groups", "làm việc nhóm"), ("join clubs", "tham gia câu lạc bộ"),
           ("communicate", "giao tiếp"), ("feel lonely", "cảm thấy cô đơn"), ("revise", "ôn bài"), ("a useful tool", "công cụ hữu ích"), ("a real classroom", "lớp học thật")]),
    t2_gram=[
        ("a / an + tính từ + N · tính từ + N số nhiều", "Đề A: mô tả quần áo (L03–L04)", "I usually wear a comfortable cotton shirt and black trainers."),
        ("a lot of + N · not many + N đếm được", "Đề B: nói về lượng (L08–L09)", "Fast food has a lot of salt, but it does not have many vegetables."),
        ("can / cannot + V", "Đề C: khả năng ở trường và ở nhà (L12)", "At school, students can ask questions, but at home they cannot get help immediately."),
        ("like / enjoy + V-ing", "Nói sở thích trong ví dụ (L13)", "Many students enjoy working in groups.")],
    t2_err=[("Fast food have a lot of salt.", "Fast food has a lot of salt.", "fast food không đếm được → has."),
            ("Students can studying online.", "Students can study online.", "can + động từ nguyên mẫu.")])
