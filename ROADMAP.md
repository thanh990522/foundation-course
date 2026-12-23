# FOUNDATION · Lộ trình cập nhật các bài tiếp theo (L15–L42)

**Trạng thái 23/12/2026: đã soạn đủ 42/42 bài.** L16–L42 là bản nháp đóng với học sinh; thầy mở từng bài trong `admin.html`.

Nguồn: *Syllabus 42 buổi và Handout Lesson 1 chi tiết 1.xlsx* (bản upload mới nhất 29/10/2026). Dữ liệu đầy đủ (20 từ + nghĩa, bài đọc gốc, 20 bài tập/lesson) nằm trong `plan/syllabus_42.json`.

## Khung chuẩn mỗi lesson (format mới nhất, như L14–L28)

> Số lượng chính xác từng phần, quy trình build và các lỗi cần tránh: xem **`CLAUDE.md`** (bắt buộc đọc trước khi soạn bài). Công cụ build/kiểm tra: `tools/lesson_builder/`.

| Phần | Nội dung |
|---|---|
| Start | Warm-up 10 câu trắc nghiệm ôn lesson trước |
| Vocabulary | Flashcard nhóm theo nghĩa (giữ đủ 20 từ syllabus) · P1 Matching · P2 Spell it · P3 Word bank |
| Grammar | Bảng lý thuyết + “Lỗi hay gặp” · luyện tập · sửa lỗi sai |
| Listening | Audio VOA thật (lưu trong `audio/`, phát trực tiếp) · Part 1 notes completion · Part 2 MCQ (L30+: luân phiên các dạng IELTS, xem bảng dưới) · script tô đáp án |
| Reading | 3 passage tăng dần độ khó, mỗi passage 2 dạng câu IELTS; Passage 3 có dữ kiện thật, đã kiểm chứng nguồn |
| Writing | 4 tab con: Task 1 · theory → Task 1 · chart (L30+: chart / diagram / map) → Task 2 · theory → Task 2 · opinion (L30+: tên tab theo dạng đề) (lý thuyết: từ vựng + cấu trúc đủ để làm bài) · Chỉ bảng outline (mỗi dòng có 🔑 Keywords) · Task 1 mô tả biểu đồ kiểu IELTS Academic mức cơ bản (cột / đường / bảng, số liệu khảo sát mẫu) · Task 2 opinion theo đề IELTS · đồng hồ, đếm chữ, ô feedback, bài mẫu đúng format IELTS |
| Speaking | Part 1 · Part 2 (cue card “Describe …”) · Part 3 — không role-play, không dùng tranh / bảng vẽ |
| Test | 40 câu trắc nghiệm A–D: 20 từ vựng + 20 ngữ pháp, điền chỗ trống có ngữ cảnh (đổi 23/12/2026, áp dụng cho cả 42 bài, xem CLAUDE.md mục 2d) |

Độ dài từng khối (theo dải reading của syllabus: 119–131 → 150–159 → 182–193 từ):

| Khối | Reading P3 | Writing Task 1 | Writing Task 2 |
|---|---|---|---|
| L15–L28 | 380–420 từ | 80–100 từ | 150–180 từ |
| L29–L42 | 420–480 từ | 100–120 từ | 180–220 từ |

> Độ dài cho L29–L42: thầy đã duyệt ngày 22/12/2026 (áp dụng từ Lesson 29).

## Phủ các dạng đề IELTS (L30–L42)

Thầy yêu cầu ngày 23/12/2026: các bài còn lại phải phủ hết các dạng đề IELTS. Tổng mỗi bài vẫn là **46 ô gõ + 50 câu chọn**, chỉ thay dạng câu hỏi (khối `blocks` trong `content_NN.py`, renderer ở `tools/lesson_builder/qtypes.py`):

- Listening Part 1 = 10 ô gõ (1–2 dạng điền), Part 2 = 7 câu chọn (1–3 dạng chọn).
- Reading P1 = 6 TFNG (có R4) + 6 ô gõ (một dạng điền, có R2/R3). P2 + P3 = 19 câu chọn.
- Dạng Listening Part 2 có thể đổi theo audio tìm được (ví dụ map/plan chỉ làm khi audio tả vị trí rõ ràng).

| Bài | Listening P1 (gõ) | Listening P2 (chọn) | Reading P1 (TFNG + gõ) | Reading P2 | Reading P3 | Task 1 | Task 2 |
|---|---|---|---|---|---|---|---|
| L30 ✅ | form 5 + sentence 5 | MCQ 3 + matching 4 | short answer | matching headings 5 + summary (word list) 5 | matching features 5 + choose TWO ×2 | 2 biểu đồ tròn | two-part question |
| L31 ✅ | table 5 + short answer 5 | map / plan 4 + MCQ 3 | note completion | matching information 5 + sentence endings 5 | YNNG 5 + MCQ 4 | bảng | advantages / disadvantages |
| L32 ✅ | notes 10 | choose TWO ×1 + MCQ 5 | table completion | matching headings + summary (word list) | matching features 5 + MCQ 4 | biểu đồ đường (dự báo) | positive / negative development |
| L33 ✅ | form 5 + flow-chart 5 | matching 5 + MCQ 2 | flow-chart completion | sentence endings + matching information | YNNG 5 + choose TWO ×2 | kết hợp (cột + bảng) | problem / solution |
| L34 ✅ | sentence 5 + summary 5 | MCQ 3 + choose TWO ×2 | sentence completion | matching headings + matching features | MCQ 4 + summary (word list) 5 | biểu đồ cột | opinion (agree / disagree) |
| L35 ✅ | table 5 + short answer 5 | map / plan 4 + MCQ 3 | summary (từ bài đọc) | matching information + summary (word list) | YNNG 5 + choose TWO ×2 | bảng (so sánh) | discussion (both views) |
| L36 ✅ | notes 5 + sentence 5 | matching 4 + MCQ 3 | diagram labelling | matching headings + sentence endings | matching features 5 + MCQ 4 | biểu đồ đường | advantages outweigh disadvantages? |
| L37 ✅ | form 5 + table 5 | MCQ 3 + choose TWO ×2 | short answer | matching information + matching features | YNNG 5 + MCQ 4 | biểu đồ tròn (khảo sát) | discussion |
| L38 ✅ | flow-chart 5 + short answer 5 | matching 4 + MCQ 3 | note completion | matching headings + summary (word list) | sentence endings 5 + choose TWO ×2 | biểu đồ cột | two-part question |
| L39 ✅ | summary 5 + sentence 5 | map / plan 4 + MCQ 3 | table completion | matching information + sentence endings | YNNG 5 + MCQ 4 | 2 biểu đồ tròn (hai năm) | problem / solution |
| L40 ✅ | notes 5 + flow-chart 5 | choose TWO ×2 + matching 3 | flow-chart completion (bị động) | matching headings + matching features | summary (word list) 5 + choose TWO ×2 | quy trình (process) | positive / negative development |
| L41 ✅ | form 5 + short answer 5 | MCQ 3 + matching 4 | sentence completion | matching information + summary (word list) | YNNG 5 + MCQ 4 | kết hợp (tròn + bảng) | opinion |
| L42 ✅ | table 5 + notes 5 | map / plan 4 + MCQ 3 | diagram labelling | matching headings + sentence endings | matching features 5 + choose TWO ×2 | bản đồ (map) | advantages / disadvantages |

**Đã phủ hết** (đếm lại từ content file 23/12/2026, không bài nào lệch bảng trên); mỗi dạng xuất hiện ít nhất 1 lần (đa số từ 2 lần): Listening 11 dạng (form, notes, table, flow-chart, summary, sentence, short answer, MCQ, choose TWO, matching, map/plan) · Reading 16 dạng (TFNG, YNNG, matching information, matching headings, matching features, sentence endings, sentence completion, summary từ bài đọc, summary word list, note/table/flow-chart completion, diagram labelling, short answer, MCQ, choose TWO) · Task 1 7 loại (cột, đường, tròn, bảng, kết hợp, quy trình, bản đồ) · Task 2 7 dạng (opinion, discussion, advantages/disadvantages, outweigh, problem/solution, positive/negative, two-part).

## Quy trình build mỗi bài

1. Lấy đúng 20 từ, V/G units, ngữ pháp, chủ đề đọc từ `plan/syllabus_42.json`.
2. Chọn audio VOA Learning English khớp chủ đề/ngữ pháp → tải mp3 vào `audio/LNN_p1.mp3`, `LNN_p2.mp3`; kiểm tra HTTP 200 + nghe/transcribe để viết câu hỏi đúng.
3. Nghiên cứu dữ kiện cho Reading Passage 3 (ghi nguồn ở dòng phụ đề).
4. Viết `tools/lesson_builder/content_NN.py`, build bằng `tools/lesson_builder/run.sh NN`, chạy test tự động (đáp án, test 40/40, đếm chữ, mobile, lỗi JS), rồi thêm bài vào `assets/course.js` và chạy `tools/bump_asset_version.py` (lệnh này dựng lại thẻ ở trang chủ).

## Kế hoạch chi tiết từng lesson

### Lesson 15 · Việc đang diễn ra

- **V units:** 4,47 · **G units:** 3,4
- **Ngữ pháp:** Hiện tại tiếp diễn và câu hỏi
- **20 từ:** wear, sit, stand, read, cook, wash clothes, clean, talk, watch TV, listen · carry (mang), hold (cầm), wait (chờ), smile (mỉm cười), laugh (cười), run (chạy), draw (vẽ), write (viết), prepare (chuẩn bị), at the moment (ngay lúc này)
- **Đọc (syllabus):** Sáng chủ nhật — 154 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 60 từ mô tả hoạt động → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Hỏi đáp theo tranh → chuyển thành câu hỏi Speaking Part 1–3 (không dùng tranh)
- **Warm-up:** ôn Lesson 14
- **Trạng thái:** ✅ đã build (09/12/2026) · `lessons/Lesson15_Whats_Happening_Now.html` · Listening: VOA LLE Lesson 7 + Lesson 47 · Reading P3: ISS (Wikipedia, kiểm tra 09/12/2026)

### Lesson 16 · Thói quen và hôm nay

- **V units:** 28,52 · **G units:** 8,38
- **Ngữ pháp:** Hiện tại đơn so với tiếp diễn; it
- **20 từ:** sunny, rainy, cloudy, windy, snow, storm, cold, hot, today, usually · temperature (nhiệt độ), forecast (dự báo), wet (ướt), dry (khô), warm (ấm), cool (mát), foggy (có sương mù), umbrella (ô), raincoat (áo mưa), season (mùa)
- **Đọc (syllabus):** Ngày mưa khác thường — 152 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 60–70 từ đối chiếu → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** So sánh 2 tình huống → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 15
- **Trạng thái:** ✅ đã build (10/12/2026) · `lessons/Lesson16_Usually_vs_Today.html` · **bài nháp: đóng với học sinh, chỉ admin xem được** (mở trong trang admin) · Listening: VOA LLE Lesson 9 + LLE Level 2 Lesson 11 · Reading P3: Hanoi, Ho Chi Minh City climate (Wikipedia, kiểm tra 10/12/2026)

### Lesson 17 · Thành phố và địa điểm

- **V units:** 29,53 · **G units:** 68,69,99,100
- **Ngữ pháp:** Giới từ nơi chốn; a/an/the
- **20 từ:** bank, post office, railway station, town hall, supermarket, library, middle, front, corner, centre · pharmacy (hiệu thuốc), bakery (tiệm bánh), cinema (rạp chiếu phim), police station (đồn cảnh sát), bus stop (trạm xe buýt), traffic lights (đèn giao thông), square (quảng trường), neighbourhood (khu phố), nearby (ở gần), entrance (lối vào)
- **Đọc (syllabus):** Khu phố của tôi — 152 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 60–70 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Hỏi vị trí 4 nơi → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 16
- **Trạng thái:** ✅ đã build (11/12/2026) · `lessons/Lesson17_Around_Town.html` · **bài nháp: đóng với học sinh, chỉ admin xem được** (mở trong trang admin) · Listening: VOA LLE Lesson 6 + Lesson 30 · Reading P3: Ben Thanh Market, HCMC City Hall, Notre-Dame Cathedral, Saigon Central Post Office (Wikipedia, kiểm tra 11/12/2026)

### Lesson 18 · Đi lại và chỉ đường

- **V units:** 32,49 · **G units:** 47,101,103
- **Ngữ pháp:** to/in/at; across/along/through; How long does it take?
- **20 từ:** train, bus, plane, flight, ticket, map, walk, drive, fly, cross · platform (sân ga), station (nhà ga), single ticket (vé một chiều), return ticket (vé khứ hồi), fare (giá vé), change trains (đổi tàu), get on (lên xe), get off (xuống xe), turn left (rẽ trái), go straight (đi thẳng)
- **Đọc (syllabus):** Đường đến trường — 153 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 60–70 từ chỉ đường → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Chỉ đường và hỏi thời gian → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 17
- **Trạng thái:** ✅ đã build (14/12/2026) · `lessons/Lesson18_Getting_Around_and_Giving_Directions.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 10 + Lesson 31 · Reading P3: Transport for London · Tube maps and step-free guide · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 19 · Điện thoại và trực tuyến

- **V units:** 16,17 · **G units:** 43,46,42
- **Ngữ pháp:** what/which/how; ôn câu hỏi và phủ định
- **20 từ:** address, email, computer, screen, keyboard, app, text, voicemail, phone number, message · password (mật khẩu), username (tên người dùng), contact (người liên hệ), attachment (tệp đính kèm), download (tải xuống), upload (tải lên), Wi-Fi (mạng không dây), charger (bộ sạc), battery (pin), notification (thông báo)
- **Đọc (syllabus):** Cách dùng điện thoại — 153 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 60–70 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Phỏng vấn 5 thói quen → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 18
- **Trạng thái:** ✅ đã build (14/12/2026) · `lessons/Lesson19_Phones_and_Online_Life.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 27 + Lesson 43 · Reading P3: Smithsonian Institution · Telephones Through Time · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 20 · Việc nhà và động từ thường gặp

- **V units:** 38,40,41,46 · **G units:** 56,57,107,108
- **Ngữ pháp:** do/make/have; tân ngữ cụm động từ
- **20 từ:** do the washing, do homework, make a mistake, make coffee, have a shower, have a rest, get up, put on, turn off, tidy up · sweep the floor (quét sàn), mop the floor (lau sàn), wash the dishes (rửa bát), take out the rubbish (đổ rác), make the bed (dọn giường), set the table (dọn bàn ăn), hang up clothes (treo quần áo), put away (cất đi), switch on (bật), pick up (nhặt lên)
- **Đọc (syllabus):** Công việc buổi sáng — 153 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 6–8 câu hướng dẫn → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Chia việc nhà → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 19
- **Trạng thái:** ✅ đã build (14/12/2026) · `lessons/Lesson20_Household_Chores_and_Everyday_Verbs.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 35 + Lesson 36 · Reading P3: ENERGY STAR · Dishwashers · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 21 · Khách sạn và yêu cầu lịch sự

- **V units:** 21,44 · **G units:** 45,48,95
- **Ngữ pháp:** Do you know where…?; give/bring hai tân ngữ
- **20 từ:** single room, double room, reception, key, luggage, lift, reservation, bring, take, towel · check in (nhận phòng), check out (trả phòng), guest (khách lưu trú), balcony (ban công), air conditioning (điều hòa), room service (dịch vụ phòng), receptionist (lễ tân), passport (hộ chiếu), included (đã bao gồm), extra charge (phụ phí)
- **Đọc (syllabus):** Nhận phòng khách sạn — 150 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 60–70 từ hỏi phòng → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Đóng vai nhận phòng → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 20
- **Trạng thái:** ✅ đã build (14/12/2026) · `lessons/Lesson21_Hotels_and_Polite_Requests.html` · **bài nháp: đóng với học sinh** · Listening: VOA Everyday Grammar “Reservations and Rentals” + VOA “You Can Learn English for a Hotel Job” (cắt đoạn role-play lễ tân 286–485 s) · Reading P3: U.S. National Park Service · Yellowstone lodging · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 22 · Kỷ niệm và sự kiện cuộc đời

- **V units:** 2,51 · **G units:** 10
- **Ngữ pháp:** was/were; was born
- **20 từ:** birthday, be born, single, married, wedding, bride, groom, honeymoon, die, funeral · childhood (thời thơ ấu), memory (kỷ niệm), ceremony (buổi lễ), celebration (lễ kỷ niệm), anniversary (ngày kỷ niệm), guest (khách mời), invitation (thiệp mời), couple (cặp đôi), grow up (lớn lên), photo album (album ảnh)
- **Đọc (syllabus):** Kỷ niệm của ông bà — 151 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 60–70 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Hỏi về nơi sinh và kỷ niệm → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 21
- **Trạng thái:** ✅ đã build (14/12/2026) · `lessons/Lesson22_Memories_and_Life_Events.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 29 + Lesson 38 · Reading P3: U.S. National Park Service · Ellis Island Oral Histories · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 23 · Cuối tuần đã qua

- **V units:** 39,43,47 · **G units:** 11,24
- **Ngữ pháp:** Quá khứ đơn khẳng định; V2
- **20 từ:** go out, go for a walk, go shopping, take the bus, take a photo, take an exam, visit, buy, meet, stay · yesterday (hôm qua), last weekend (cuối tuần trước), in the end (cuối cùng), spend money (tiêu tiền), catch a bus (bắt xe buýt), miss a bus (lỡ xe buýt), explore (khám phá), relax (thư giãn), invite (mời), enjoy yourself (tận hưởng thời gian vui vẻ)
- **Đọc (syllabus):** Một ngày thứ bảy — 150 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** Nhật ký 70 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Kể theo 4 mốc → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 22
- **Trạng thái:** ✅ đã build (15/12/2026) · `lessons/Lesson23_Last_Weekend.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 24 + Lesson 28 · Reading P3: Smithsonian’s National Zoo · Visit the Zoo · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 24 · Kỳ nghỉ và quá khứ

- **V units:** 18,32 · **G units:** 12,44
- **Ngữ pháp:** did/did not; câu hỏi chủ ngữ Who
- **20 từ:** holiday, passport, visa, currency, suitcase, journey, airport, beach, museum, souvenir · accommodation (chỗ ở), itinerary (lịch trình), sightseeing (tham quan), local food (đồ ăn địa phương), guided tour (chuyến tham quan có hướng dẫn), travel insurance (bảo hiểm du lịch), boarding pass (thẻ lên máy bay), departure (khởi hành), arrival (đến nơi), delay (sự chậm trễ)
- **Đọc (syllabus):** Kỳ nghỉ trên đảo — 155 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** Email 70–80 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Phỏng vấn 5 câu → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 23
- **Trạng thái:** ✅ đã build (15/12/2026) · `lessons/Lesson24_A_Holiday_to_Remember.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 22 + Lesson 45 · Reading P3: UNESCO World Heritage Centre · Hoi An Ancient Town · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 25 · Sự cố và diễn biến

- **V units:** 34,36 · **G units:** 13,14,98
- **Ngữ pháp:** Quá khứ tiếp diễn/đơn; when/while
- **20 từ:** thief, steal, police, prison, guilty, break, repair, noise, accident, lose · witness (nhân chứng), report (báo cáo), emergency (tình huống khẩn cấp), injured (bị thương), ambulance (xe cứu thương), cross the road (băng qua đường), slip (trượt chân), fall down (ngã), happen (xảy ra), immediately (ngay lập tức)
- **Đọc (syllabus):** Sự cố trên đường — 151 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 70–80 từ kể chuyện → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Kể theo 4 tranh → chuyển thành cue card “Describe …” (không dùng tranh)
- **Warm-up:** ôn Lesson 24
- **Trạng thái:** ✅ đã build (15/12/2026) · `lessons/Lesson25_What_Was_Happening.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 42 + Lesson 25 · Reading P3: NOAA · Stellwagen Bank National Marine Sanctuary, Steamship Portland · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 26 · Ngày xưa và hiện nay

- **V units:** 30,33 · **G units:** 25,70,71
- **Ngữ pháp:** used to; không dùng the với danh từ khái quát
- **20 từ:** village, farm, field, river, hill, countryside, festival, fireworks, roast beef, Christmas · traditional (truyền thống), modern (hiện đại), peaceful (yên bình), crowded (đông đúc), neighbour (hàng xóm), custom (phong tục), harvest (vụ thu hoạch), village life (cuộc sống làng quê), move house (chuyển nhà), keep in touch (giữ liên lạc)
- **Đọc (syllabus):** Làng quê trước đây — 159 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 70–80 từ đối chiếu → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** So sánh trước và nay → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 25
- **Trạng thái:** ✅ đã build (15/12/2026) · `lessons/Lesson26_Then_and_Now.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 11 + Lesson 13 · Reading P3: English Heritage · History of Iron Bridge · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 27 · Trải nghiệm và giải trí

- **V units:** 18,24 · **G units:** 15,17
- **Ngữ pháp:** Hiện tại hoàn thành; ever/never
- **20 từ:** cinema, film star, director, comedy, cartoon, western, travel abroad, visit a museum, holiday, trip · experience (trải nghiệm), achievement (thành tựu), adventure (cuộc phiêu lưu), audience (khán giả), scene (cảnh phim), character (nhân vật), subtitles (phụ đề), documentary (phim tài liệu), recommend (giới thiệu), memorable (đáng nhớ)
- **Đọc (syllabus):** Trải nghiệm du lịch và phim — 157 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 70–80 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Khảo sát Have you ever…? → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 26
- **Trạng thái:** ✅ đã build (15/12/2026) · `lessons/Lesson27_Have_You_Ever_Tried_It.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 48 + Lesson 40 · Reading P3: Library of Congress · How to Nominate Films · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 28 · Tiến độ và thay đổi

- **V units:** 36,45 · **G units:** 16,94,55
- **Ngữ pháp:** just/already/yet/still; get theo cụm
- **20 từ:** get tired, get better, get worse, get home, get ready, finish, repair, broken, untidy, problem · complete (hoàn thành), in progress (đang thực hiện), task (nhiệm vụ), deadline (hạn chót), update (cập nhật), checklist (danh sách kiểm tra), organise (tổ chức), solve a problem (giải quyết vấn đề), run out of (cạn hết), get organised (sắp xếp công việc ngăn nắp)
- **Đọc (syllabus):** Chuẩn bị tiệc — 157 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 70–80 từ cập nhật → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Hỏi tiến độ và chia việc → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 27
- **Trạng thái:** ✅ đã build (15/12/2026) · `lessons/Lesson28_Progress_and_Change.html` · **bài nháp: đóng với học sinh** · Listening: VOA LLE Lesson 41 + Lesson 52 · Reading P3: NASA · Webb Telescope Mirror Deployment · 🔁 dựng lại đúng template L14–L17 (20/12/2026): 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu

### Lesson 29 · Thời gian học và làm việc

- **V units:** 14,15,52 · **G units:** 18,19,97
- **Ngữ pháp:** How long; for/since/ago; from…to/until
- **20 từ:** course, lesson, study, learn, work, live, month, year, since, for · enrol (đăng ký học), attend (tham dự), qualification (bằng cấp), skill (kỹ năng), progress (tiến bộ), beginner (người mới bắt đầu), intermediate (trung cấp), full-time (toàn thời gian), part-time (bán thời gian), colleague (đồng nghiệp)
- **Đọc (syllabus):** Lịch sử học tiếng Anh — 185 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 80 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Hỏi thời gian đã học/làm → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 28
- **Trạng thái:** ✅ đã build (22/12/2026) · `lessons/Lesson29_How_Long_Have_You_Studied.html` · **bài nháp: đóng với học sinh** · Listening: VOA Everyday Grammar “Simple Past and Present Perfect” + VOA As It Is “A White House Groundskeeper for 50 Years” (cắt 0–242,7 s) · Reading P3: Wikipedia · Nola Ochs · khung L14: 23 thẻ từ/5 nhóm, 46 ô gõ + 50 câu trắc nghiệm, test 20 câu · độ dài L29+: P3 447 từ, Task 1 118 từ, Task 2 194 từ

### Lesson 30 · Trải nghiệm và lần cụ thể

- **V units:** 39,42,43 · **G units:** 20,23
- **Ngữ pháp:** Hiện tại hoàn thành so với quá khứ đơn; be/have/do
- **20 từ:** come from, come back, come in, go away, go home, take a photo, take a train, arrive, leave, return · recently (gần đây), so far (cho đến nay), once (một lần), twice (hai lần), several times (vài lần), first visit (lần thăm đầu), return journey (chuyến về), travel diary (nhật ký du lịch), highlight (điểm nổi bật), discover (khám phá)
- **Đọc (syllabus):** Hai lần đến Huế — 185 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 80–90 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Hỏi trải nghiệm rồi hỏi chi tiết → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 29
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson30_Have_You_Been_There_Before.html` · **bài nháp: đóng với học sinh** · Listening: VOA “Lincoln's Cottage: a Country House for the President” + VOA “Philadelphia: a City Famous for its History” (cả tập, không cắt) · Reading P3: Wikipedia · Imperial City of Huế; Complex of Huế Monuments · dạng IELTS: form + sentence completion, MCQ + matching (nghe) · TFNG + short answer, matching headings + summary word list, matching features + choose TWO (đọc) · Task 1 hai biểu đồ tròn · Task 2 two-part question · 46 ô gõ + 50 câu chọn, test 20 câu · P3 429 từ, Task 1 115 từ, Task 2 197 từ

### Lesson 31 · Kế hoạch và hẹn gặp

- **V units:** 18,21,51 · **G units:** 26,27
- **Ngữ pháp:** be going to; tiếp diễn cho sắp xếp
- **20 từ:** book a room, pack, suitcase, ticket, reservation, weekend, tomorrow, next month, stay, visit · arrangement (sự sắp xếp), appointment (cuộc hẹn), confirm (xác nhận), cancel (hủy), available (rảnh), meet up (gặp nhau), pick someone up (đón ai), set off (khởi hành), budget (ngân sách), plan ahead (lên kế hoạch trước)
- **Đọc (syllabus):** Chuyến đi cuối tuần — 185 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** Tin nhắn 80 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Thống nhất chuyến đi → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 30
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson31_What_Are_You_Doing_This_Weekend.html` · **bài nháp: đóng với học sinh** · Listening: VOA Let's Learn English Level 2 Lesson 23 “Rock Star” (cắt trước phần bài hát) + VOA “A Visit to George Washington’s Mount Vernon” (ghép mở đầu + phần tham quan nhà) · Reading P3: Wikipedia · Thomas Cook; Thomas Cook Group · dạng IELTS: short answer + table completion, MCQ + plan labelling (nghe) · TFNG + note completion, matching information + sentence endings, YNNG + MCQ (đọc) · Task 1 bảng · Task 2 advantages / disadvantages · 46 ô gõ + 50 câu chọn, test 40 câu · P3 429 từ, Task 1 115 từ, Task 2 211 từ

### Lesson 32 · Dự đoán và lời hứa

- **V units:** 28,37 · **G units:** 28,29,30
- **Ngữ pháp:** will; might
- **20 từ:** storm, flood, hurricane, drought, war, strike, rain, wind, help, safe · possibility (khả năng xảy ra), probably (có lẽ), perhaps (có lẽ), definitely (chắc chắn), promise (lời hứa), offer (đề nghị), prepare for (chuẩn bị cho), warning (cảnh báo), cancel a trip (hủy chuyến đi), stay indoors (ở trong nhà)
- **Đọc (syllabus):** Chuẩn bị khi thời tiết thay đổi — 185 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 80 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** 2 dự đoán và 2 lời hứa → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 31
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson32_Will_It_Rain_On_Saturday.html` · **bài nháp: đóng với học sinh** · Listening: VOA “Americans Preparing for Total Eclipse of the Sun” (cắt 0–245,6 s) + VOA Let's Learn English Lesson 34 “What Will I Do?” (cả tập) · Reading P3: Wikipedia · Robert FitzRoy; Royal Charter (ship); Shipping Forecast · dạng IELTS: note completion 10, MCQ + choose TWO (nghe) · TFNG + table completion, matching headings + summary word list, matching features + MCQ (đọc) · Task 1 biểu đồ đường (dự báo) · Task 2 positive / negative development · 46 ô gõ + 50 câu chọn, test 40 câu · P3 432 từ, Task 1 117 từ, Task 2 205 từ

### Lesson 33 · Sức khỏe và lời khuyên

- **V units:** 6,7 · **G units:** 33,90,91
- **Ngữ pháp:** should; too; enough
- **20 từ:** headache, stomachache, toothache, cold, cough, pain, exercise, rest, tired, ill · symptom (triệu chứng), temperature (nhiệt độ), appointment (cuộc hẹn), healthy diet (chế độ ăn lành mạnh), regular exercise (tập luyện đều đặn), get enough sleep (ngủ đủ), balanced (cân bằng), recover (hồi phục), stress (căng thẳng), take care of (chăm sóc)
- **Đọc (syllabus):** Người bạn mệt mỏi — 185 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** Email 80 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Hỏi thăm và góp ý → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 32
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson33_You_Should_Get_Some_Rest.html` · **bài nháp: đóng với học sinh** · Listening: VOA Let's Learn English Lesson 51 “A Good Habit” (cả tập) + VOA “Five Tips to Get Better Sleep” (cả bài, 2024) · Reading P3: Wikipedia · Ignaz Semmelweis · dạng IELTS: form + flow-chart completion, matching + MCQ (nghe) · TFNG + flow-chart completion, sentence endings + matching information, Yes/No/Not Given + choose TWO ×2 (đọc) · Task 1 biểu đồ kết hợp (cột + bảng) · Task 2 causes / solutions · 46 ô gõ + 50 câu chọn, test 40 câu · P3 448 từ, Task 1 120 từ, Task 2 211 từ

### Lesson 34 · Quy định và nghĩa vụ

- **V units:** 15,36,58 · **G units:** 32,34
- **Ngữ pháp:** must/must not; have to/don't have to; needn't nhận biết
- **20 từ:** rule, uniform, permission, safe, unsafe, possible, impossible, tidy, untidy, dangerous · compulsory (bắt buộc), optional (không bắt buộc), prohibited (bị cấm), allowed (được phép), protective clothing (quần áo bảo hộ), safety sign (biển an toàn), instruction (hướng dẫn), responsibility (trách nhiệm), obey (tuân theo), permission slip (phiếu cho phép)
- **Đọc (syllabus):** Tham quan nhà máy — 182 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** Thông báo 80–90 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Giải thích nội quy → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 33
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson34_You_Must_Wear_A_Helmet.html` · **bài nháp: đóng với học sinh** · Listening: VOA Let's Learn English Level 2 Lesson 29 “Where There's Smoke …” (cả tập) + VOA “US Educators Increasingly Urge Total Phone Bans in Schools” (cắt 3 đoạn, 202 s) · Reading P3: Wikipedia · Dagen H (Thụy Điển đổi bên lái xe, 1967) · dạng IELTS: sentence + summary completion, MCQ + choose TWO ×2 (nghe) · TFNG + sentence completion, matching headings + matching features, MCQ + summary word list (đọc) · Task 1 biểu đồ cột (2 nhóm) · Task 2 agree / disagree · 46 ô gõ + 50 câu chọn, test 40 câu · P3 444 từ, Task 1 115 từ, Task 2 219 từ

### Lesson 35 · So sánh người vật địa điểm

- **V units:** 5,19,56 · **G units:** 86,87,88,89
- **Ngữ pháp:** So sánh hơn/nhất; not as…as
- **20 từ:** cheap, expensive, good, bad, lovely, awful, comfortable, noisy, quiet, beautiful · affordable (giá phải chăng), convenient (tiện lợi), spacious (rộng rãi), reliable (đáng tin cậy), value for money (đáng tiền), quality (chất lượng), option (lựa chọn), advantage (ưu điểm), disadvantage (nhược điểm), compare (so sánh)
- **Đọc (syllabus):** Chọn khách sạn — 182 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 90 từ so sánh → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Chọn theo 3 tiêu chí → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 34
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson35_Which_Hotel_Is_Better.html` · **bài nháp: đóng với học sinh** · Listening: VOA Let's Learn English Level 2 Lesson 5 “Greatest Vacation of All Time” (cả tập) + VOA “Where Are the World's Best Beaches?” (cắt 34,0–375,6 s, 5 bãi biển đầu) · Reading P3: Wikipedia · Nishiyama Onsen Keiunkan (khách sạn lâu đời nhất) và Capsule hotel · dạng IELTS: table + short answer, map labelling (bản đồ Caribe) + MCQ (nghe) · TFNG + summary completion, matching information + summary word list, YES/NO/NOT GIVEN + choose TWO ×2 (đọc) · Task 1 bảng so sánh ba khách sạn · Task 2 discussion (both views) · 46 ô gõ + 50 câu chọn, test 40 câu · P3 457 từ, Task 1 120 từ, Task 2 207 từ

### Lesson 36 · Cách làm và kỹ năng

- **V units:** 54,57,59 · **G units:** 85,92,104,105,106
- **Ngữ pháp:** Trạng từ; trật tự câu; cụm giới từ
- **20 từ:** slowly, quickly, carefully, loudly, quietly, swimmer, useful, useless, good at, listen to · accurately (chính xác), patiently (kiên nhẫn), politely (lịch sự), confidently (tự tin), fluently (trôi chảy), effectively (hiệu quả), improvement (sự cải thiện), strength (điểm mạnh), weakness (điểm yếu), feedback (phản hồi)
- **Đọc (syllabus):** Cách rèn kỹ năng — 184 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 90 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Hướng dẫn 5 bước → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 35
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson36_She_Speaks_Clearly.html` · **bài nháp: đóng với học sinh** · Listening: VOA Ask a Teacher “Speaking Fluently” (cả bài) + VOA Let's Learn English Level 2 Lesson 19 “Movie Night” (cả tập) · Reading P3: Wikipedia · Louis Braille · dạng IELTS: notes + sentence completion, matching người + MCQ (nghe) · TFNG + diagram labelling, matching headings + sentence endings, matching features (người) + MCQ (đọc) · Task 1 biểu đồ đường (2 nhóm) · Task 2 advantages outweigh disadvantages · 46 ô gõ + 50 câu chọn, test 40 câu · P3 479 từ, Task 1 119 từ, Task 2 206 từ

### Lesson 37 · Hợp tác và lựa chọn

- **V units:** 23,25,60 · **G units:** 79,80,81
- **Ngữ pháp:** every/all/most; both/either/neither
- **20 từ:** team, player, activity, quiet, quite, lend, borrow, cook, cooker, practise · survey (khảo sát), result (kết quả), majority (đa số), minority (thiểu số), preference (sở thích lựa chọn), agree (đồng ý), disagree (không đồng ý), vote (bỏ phiếu), take turns (thay phiên), decision (quyết định)
- **Đọc (syllabus):** Khảo sát sở thích lớp — 185 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 90 từ tổng hợp khảo sát → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Thống nhất hoạt động → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 36
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson37_What_Do_Most_People_Want.html` · **bài nháp: đóng với học sinh** · Listening: VOA Let's Learn English Lesson 46 “May I Borrow That?” (cả tập) + VOA Let's Learn English Level 2 Lesson 4 “Run Away With the Circus!” (cả tập) · Reading P3: Wikipedia · The Literary Digest và George Gallup (cuộc khảo sát năm 1936) · dạng IELTS: form + table completion, MCQ + choose TWO ×2 (nghe) · TFNG + short answer, matching information + matching features, YES/NO/NOT GIVEN + MCQ (đọc) · Task 1 biểu đồ tròn (khảo sát 100 học sinh) · Task 2 discussion (both views) · 46 ô gõ + 50 câu chọn, test 40 câu · P3 432 từ, Task 1 116 từ, Task 2 210 từ

### Lesson 38 · Đồ thất lạc và tự lập

- **V units:** 19,20,36 · **G units:** 62,76,77,78
- **Ngữ pháp:** Đại từ bất định; phản thân
- **20 từ:** bag, wallet, key, phone, receipt, pocket, lost, find, return, help · lost property (đồ thất lạc), belongings (đồ đạc cá nhân), description (mô tả), identify (nhận dạng), claim (nhận lại), owner (chủ sở hữu), valuable (có giá trị), search for (tìm kiếm), look after (trông nom), by yourself (một mình)
- **Đọc (syllabus):** Tìm ví thất lạc — 183 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** Tin nhắn 90 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Báo mất đồ → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 37
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson38_Has_Anybody_Seen_My_Wallet.html` · **bài nháp: đóng với học sinh** · Listening: VOA Let's Learn English Level 2 Lesson 16 “Find Your Joy!” (cả tập) + VOA Let's Learn English Level 2 Lesson 17 “Flour Baby, Part 1” (cả tập) · Reading P3: Wikipedia · Lost and found, Unclaimed Baggage và Kōban (văn phòng đồ thất lạc Paris 1805, London, Tokyo) · dạng IELTS: flow-chart + short answer, matching + MCQ (nghe) · TFNG + note completion, matching headings + summary (word list), sentence endings + choose TWO ×2 (đọc) · Task 1 biểu đồ cột 2 nhóm · Task 2 two-part question · 46 ô gõ + 50 câu chọn, test 40 câu · P3 445 từ, Task 1 120 từ, Task 2 206 từ

### Lesson 39 · Kế hoạch có điều kiện

- **V units:** 30,31,37 · **G units:** 109,110,111,112
- **Ngữ pháp:** Điều kiện loại 1; when; because/so; loại 2 mở rộng
- **20 từ:** forest, river, farm, animal, bird, horse, elephant, protect, clean, pollution · recycle (tái chế), reduce (giảm), reuse (tái sử dụng), waste (rác thải), wildlife (động vật hoang dã), habitat (môi trường sống), volunteer (tình nguyện viên), community (cộng đồng), plant trees (trồng cây), clean up (dọn sạch)
- **Đọc (syllabus):** Dọn sạch dòng sông — 187 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 90–100 từ, 2 phương án → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Lập kế hoạch cộng đồng → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 38
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson39_What_Will_Happen_If_We_All_Help.html` · **bài nháp: đóng với học sinh** · Listening: VOA “In Taiwan, Turning Trash into Sunglasses” (2024, cả bản tin) + VOA “There's Something for Everyone at Olympic National Park” (2016, nửa sau) · Reading P3: Wikipedia · River Thames, Great Stink và Joseph Bazalgette (sông Thames ô nhiễm rồi hồi sinh) · dạng IELTS: summary + sentence completion, MCQ + map labelling (nghe) · TFNG + table completion, matching information + sentence endings, YES/NO/NOT GIVEN + MCQ (đọc) · Task 1 hai biểu đồ tròn (2016 và 2026) · Task 2 problem/solution · 46 ô gõ + 50 câu chọn, test 40 câu · P3 421 từ, Task 1 120 từ, Task 2 218 từ

### Lesson 40 · Truyền thông và quy trình

- **V units:** 16,35 · **G units:** 21,22,37
- **Ngữ pháp:** Bị động hiện tại/quá khứ đơn; G22 và G37 mở rộng
- **20 từ:** newspaper, magazine, TV channel, programme, news, article, journalist, print, publish, report · headline (tiêu đề báo), editor (biên tập viên), interview (phỏng vấn), source (nguồn), fact (sự thật), opinion (ý kiến), broadcast (phát sóng), advertisement (quảng cáo), website (trang web), audience (độc giả hoặc khán giả)
- **Đọc (syllabus):** Tạp chí trường — 186 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 90–100 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Giải thích 5 bước → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 39
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson40_How_Is_the_News_Made.html` · **bài nháp: đóng với học sinh** · Listening: VOA “In Cyprus, Former Pilot Makes Halloumi Cheese the Old Ways” (2024, trích) + VOA “Newseum to Close after Years of Difficulties” (2019, trích) · Reading P3: Wikipedia · Johann Carolus, Acta Diurna và History of newspaper publishing (tờ báo in đầu tiên) · dạng IELTS: note + flow-chart completion, choose TWO ×2 + matching (nghe) · TFNG + flow-chart completion, matching headings + matching features, summary có word list + choose TWO ×2 (đọc) · Task 1 sơ đồ quy trình (bị động) · Task 2 positive/negative development · 46 ô gõ + 50 câu chọn, test 40 câu · P3 437 từ, Task 1 115 từ, Task 2 208 từ

### Lesson 41 · Truyền đạt và mục đích

- **V units:** 48,42,44 · **G units:** 49,52,53
- **Ngữ pháp:** say/tell; ask/tell someone to V; to V mục đích
- **20 từ:** say, tell, ask, speak, talk, message, instruction, invite, bring, come back · announcement (thông báo), remind (nhắc nhở), explain (giải thích), request (yêu cầu), permission (sự cho phép), apologise (xin lỗi), arrange (sắp xếp), inform (thông báo cho), repeat (nhắc lại), clarify (làm rõ)
- **Đọc (syllabus):** Chuẩn bị cuộc họp — 191 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** Tin nhắn 90–100 từ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Truyền đạt chỉ dẫn → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 40
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson41_What_Did_She_Say.html` · **bài nháp: đóng với học sinh** · Listening: VOA Let's Learn English Level 2, Lesson 2 “The Interview” + Lesson 3 “He Said – She Said” (cả hai tập) · Reading P3: Wikipedia · Samuel Morse, Alfred Vail, Morse code và Telegraphy (mã Morse và điện báo) · dạng IELTS: form completion + short answer, MCQ + matching (nghe) · TFNG + sentence completion, matching information + summary có word list, YES/NO/NOT GIVEN + MCQ (đọc) · Task 1 biểu đồ tròn + bảng · Task 2 opinion · 46 ô gõ + 50 câu chọn, test 40 câu · P3 433 từ, Task 1 120 từ, Task 2 214 từ

### Lesson 42 · Người địa điểm và câu chuyện

- **V units:** 24,27,33,50 · **G units:** 72,113,114
- **Ngữ pháp:** who/which/that; tên địa danh; G114 nhận biết
- **20 từ:** actor, director, country, festival, museum, visitor, tradition, because, before, after · heritage (di sản), exhibition (triển lãm), landmark (địa danh nổi bật), guide (hướng dẫn viên), resident (cư dân), culture (văn hóa), historic (có giá trị lịch sử), preserve (bảo tồn), recommendation (lời giới thiệu), destination (điểm đến)
- **Đọc (syllabus):** Thăm bảo tàng văn hóa — 193 từ; xem Reading_42
- **Sản phẩm viết (syllabus):** 100 từ, 2 mệnh đề quan hệ → nâng thành Task 1 biểu đồ + Task 2 opinion
- **Sản phẩm nói (syllabus):** Trình bày 90 giây; 2 câu hỏi → lồng vào Speaking Part 1–3
- **Warm-up:** ôn Lesson 41
- **Trạng thái:** ✅ đã build (23/12/2026) · `lessons/Lesson42_Places_That_Tell_Stories.html` · **bài nháp: đóng với học sinh** · Listening: VOA “Mardi Gras: The Biggest Party in New Orleans” (cả bài) + Let's Learn English Level 2, Lesson 7 “Tip Your Tour Guide” (0–195,7 giây) · Reading P3: Wikipedia · Vietnam Museum of Ethnology, Rade people, Water puppetry và Temple of Literature, Hanoi (ba nơi kể chuyện ở Hà Nội) · dạng IELTS: table + note completion, map labelling + MCQ (nghe) · TFNG + diagram labelling, matching headings + sentence endings, matching features + choose TWO ×2 (đọc) · Task 1 hai bản đồ · Task 2 advantages/disadvantages · 46 ô gõ + 50 câu chọn, test 40 câu · P3 449 từ, Task 1 119 từ, Task 2 204 từ
