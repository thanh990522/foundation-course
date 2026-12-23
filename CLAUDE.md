# CLAUDE.md · Quy tắc bắt buộc khi làm việc với repo FOUNDATION A1→A2

Đây là "bộ nhớ" của dự án: quy tắc, template chuẩn và các lỗi đã gặp.
Phải đọc và làm theo file này mỗi lần soạn, sửa hoặc cập nhật bài.
Thầy yêu cầu (20/12/2026): "lần sau làm thì phải ghi nhớ". Mọi bài mới phải đúng template dưới đây ngay từ đầu, không để thầy phải nhắc lại.

## 1. Quy tắc chung

- **Trả lời thầy bằng tiếng Việt**, chi tiết, phân tích kỹ yêu cầu.
- **Dữ liệu thật, không bịa:**
  - Listening viết từ transcript VOA thật.
  - Reading Passage 3 dùng dữ kiện thật, có ghi nguồn.
  - Chưa kiểm chứng được điều gì thì nói rõ là chưa kiểm chứng.
- **Push lên web:**
  - Commit và push thẳng lên `main` (GitHub Pages build từ `main`).
  - Rồi kiểm tra build bằng lệnh sau, phải ra `conclusion: success` đúng commit vừa push:
    `gh api "repos/thanh990522/foundation-course/actions/runs?per_page=1" --jq '.workflow_runs[0] | {status, conclusion, head_sha}'`
- **Giữ nguyên `README.md`** (một dòng).
- **Tên bài không có chữ "IELTS".**
- **Bài mới build xong luôn là bản nháp đóng với học sinh:**
  - Đặt `"draft": true` trong mục của bài ở `assets/course.js` (gồm id, vi, en, gram, href, color, icon).
  - Thầy mở bài trong `admin.html`. Firebase lưu trạng thái ở Firestore `settings/lessons` = `{open: {id: bool}}`; xem `ADMIN_SETUP.md`.
  - Không tự mở bài và không bỏ `draft` nếu thầy chưa yêu cầu.
- **Đổi JS/CSS dùng chung hoặc `assets/course.js` xong** phải chạy `python3 tools/bump_asset_version.py` để trình duyệt tải bản mới. Lệnh này cũng dựng lại thẻ bài và số đếm ở trang chủ từ `course.js` (`tools/update_home.py`), nên **không sửa tay thẻ bài trong `index.html`**.
- **Trạng thái (23/12/2026): đã soạn đủ 42 bài.** L16–L42 có `draft`, thầy mở từng bài trong `admin.html`.
- **Quản lý homework:** chưa làm, chờ thầy yêu cầu.

## 2. Template chuẩn mỗi lesson (khung L14, áp dụng cho L14–L28 và mọi bài sau)

- **Khung trang:**
  - Toàn bộ CSS/JS và thanh tab lấy từ `lessons/Lesson14_Feelings_and_Responses.html`.
  - Builder copy phần đầu (dòng 1–477) rồi sinh phần thân.
  - Mỗi bài chỉ đổi màu `main`; các màu khác tự sinh.
- **8 tab:** Start · Vocabulary · Grammar · Listening · Reading · Writing · Speaking · Test.

| Tab | Bắt buộc |
|---|---|
| Start | 10 câu trắc nghiệm ôn **bài trước**, mỗi câu có giải thích (why) |
| Vocabulary | **23 thẻ từ** trong **5 nhóm** theo nghĩa, mỗi thẻ một icon **khác nhau**; gồm đủ 10 từ core + 10 từ extension của syllabus và 3 từ thêm. Mỗi thẻ có IPA, nghĩa Việt, định nghĩa tiếng Anh dễ, câu ví dụ. **P1 Matching 10** (10 từ extension) · **P2 Spell it 10** (V1–V5 + 5 từ khác) · **P3 Word bank 10** (10 từ core) |
| Grammar | 3 bảng lý thuyết (đáp án tô bằng `[[...]]`) + "Lỗi hay gặp" 6 dòng · luyện tập gp1 **8 MCQ** · gp1b **8 câu gõ** (có G1–G6 của syllabus) · gp2 **6 câu viết lại** · gp3 **6 câu sửa lỗi** |
| Listening | **Audio VOA thật**, lưu ở `audio/LNN_p1.mp3`, `audio/LNN_p2.mp3` (24 kHz mono 40 kbps: `ffmpeg -ar 24000 -ac 1 -b:a 40k`). **Part 1: 1 ví dụ + 10 chỗ trống** (3 nhóm) · **Part 2: 7 câu A/B/C** · mỗi part có transcript, tô `<mark>` đúng chỗ có đáp án |
| Reading | **P1** = bài đọc syllabus + đoạn viết tiếp, **215–270 từ**: 6 TFNG (R4 nằm trong đây) + 6 điền câu (R2, R3). **P2** = **274–309 từ**, đoạn A–E: 5 câu nối đoạn + tóm tắt 5 chỗ trống với word list A–H. **P3** = **380–420 từ**, dữ kiện thật có nguồn: 5 câu nối vế A–G + 4 MCQ |
| Writing | **4 tab con: Task 1 · theory → Task 1 · chart → Task 2 · theory → Task 2 · opinion** (tab lý thuyết mở đầu tiên, mục 2c) · Chỉ bảng outline (không role-play), **mỗi dòng có 🔑 Keywords** ở cột What to write · **Task 1 = mô tả biểu đồ kiểu IELTS Academic, mức cơ bản, 80–100 từ** (cột / đường / bảng, số liệu khảo sát mẫu; outline 4 dòng) · **Task 2 opinion 150–180 từ** (outline 5 dòng) · đồng hồ, đếm chữ, ô feedback, bài mẫu đúng độ dài và đúng format IELTS (mục 2b) |
| Speaking | **Part 1: 5 câu** · **Part 2: cue card "Describe …"** (3 gạch đầu dòng + "and explain …"), 4 dòng gợi ý và bài mẫu khoảng 140–170 từ · **Part 3: 3 câu**. Mỗi câu có 4 cụm `.wl` và câu mẫu. **Không dùng tranh, bảng vẽ, trò đoán, khảo sát** (mục 2b) |
| Test | **40 câu trắc nghiệm A–D** (thầy đổi 23/12/2026, mục 2d): **Part A · 20 câu từ vựng** (đủ 20 từ syllabus, có V1–V5) + **Part B · 20 câu ngữ pháp** (G1–G6 + 14 câu cùng ngữ pháp của bài). Mọi câu là **điền chỗ trống trong ngữ cảnh rõ ràng**, không hỏi định nghĩa, không dịch (T1/T2 bỏ) |

- **Tổng mỗi bài:** **46 ô gõ + 50 câu trắc nghiệm**. Script kiểm tra phải ra đúng 46/46 và 50/50.
- **Độ dài cho L29–L42** (thầy đã duyệt 22/12/2026, bảng trong `ROADMAP.md`): P3 420–480 từ, Task 1 (biểu đồ) 100–120 từ, Task 2 180–220 từ. `run.sh` tự kiểm tra Task 1/Task 2 theo mức này từ L29.
- **Từ L30: phủ hết các dạng đề IELTS** (thầy yêu cầu 23/12/2026). Bảng phân bổ dạng đề cho từng bài L30–L42 nằm trong `ROADMAP.md` (mục "Phủ các dạng đề IELTS"); làm theo bảng, chỉ đổi khi audio không hợp và ghi lại lý do.
  - Listening và Reading khai báo bằng **khối dạng đề** (`blocks`), renderer ở `tools/lesson_builder/qtypes.py` (đầu file liệt kê tham số từng dạng): `LIS1 = dict(..., blocks=[...])`, `LIS2 = dict(..., blocks=[...])`, `R1_BLOCKS`, `R2_BLOCKS`, `R3_BLOCKS` (thay cho `P1_TFNG, P1_SC, P2_MATCH, P2_WORDS, P2_SUMMARY*, P3_ENDINGS, P3_STEMS, P3_MCQ`). Mẫu: `content_30.py`.
  - Dạng gõ: `form`, `notes`, `table`, `flow`, `sentence`, `short`, `summary` (từ bài đọc), `diagram`. Dạng chọn: `mcq`, `two` (choose TWO, tính 2 câu, chọn thứ tự nào cũng đúng), `features` (matching), `matchinfo`, `headings`, `endings`, `wordsum` (summary có word list), `tfng`, `ynng`, `map`.
  - **Tổng không đổi: 46 ô gõ + 50 câu chọn.** Listening Part 1 = 10 ô gõ, Part 2 = 7 câu chọn. Reading P1 = 6 TFNG (có R4) + 6 ô gõ (một dạng điền, có R2/R3); P2 + P3 = 19 câu chọn. `run.sh` kiểm tra các số này và in dòng `Question types · …`.
  - **Đã phủ hết ở L42** (đếm từ content file 23/12/2026): Listening 11 dạng, Reading 16 dạng, Task 1 7 loại, Task 2 7 dạng.
  - Chi tiết khai báo hay nhầm:
    - `wordsum`: `key=[...]` là **danh sách** chữ cái theo thứ tự chỗ trống.
    - `table`: một ô chứa được nhiều chỗ trống (danh sách); tối đa **3 cột** để vừa điện thoại.
    - `short`: câu mẫu phải là một trong các đáp án được chấp nhận.
    - `map` / `diagram`: `fig` là SVG viết trong content file. Trong `fig` của `diagram`, `{1}`, `{2}`… tự đổi thành số câu hỏi (viết `{n}`, không thêm ngoặc). `what='plan'` khi là sơ đồ nhà / tòa nhà.
    - Mẫu hình: sơ đồ nhà `content_31.py`, bản đồ theo địa lý thật `content_35.py` và `content_39.py`, lộ trình tham quan `content_42.py` (`_TOUR`), nhãn sơ đồ `content_36.py` và `content_42.py` (`_AREA`). Vẽ xong phải chụp màn hình desktop và mobile, xem chữ có chồng nhau hoặc sát mép không.
  - **Rải đều đáp án:** không để cả nhóm trùng một chữ hay hai câu chọn hai đáp án có cùng một cặp; `run.sh` in dòng `Keys · …` để soát.
  - Lời dẫn (rubric) theo đúng câu chữ IELTS, tự sinh theo dạng. Giới hạn từ mặc định có thể đổi bằng `limit="ONE WORD AND/OR A NUMBER"`; mọi đáp án được chấp nhận phải nằm trong giới hạn đó (không nhận "tall hat" khi đề ghi ONE WORD).

## 2b. Chuẩn IELTS cho bài mẫu Writing & Speaking (thầy yêu cầu 21/12/2026, áp dụng cho mọi bài)

- **Outline Writing:** mỗi dòng là tuple 4 phần `(Part, What to write, Ask yourself, [keywords])`. Keywords gồm cụm IELTS (The bar chart shows …, Overall, …, Firstly, …, Of course, … However, …, In conclusion, …) và từ/ngữ pháp của bài. Builder tự hiện thành chip "🔑 Keywords"; CSS `.kw` nằm sẵn trong phần đầu L14 mà builder copy.
- **Task 1 = mô tả biểu đồ kiểu IELTS Academic, mức cơ bản** (thầy đổi từ thư GT sang biểu đồ ngày 21/12/2026, áp dụng L01–L28, Review và mọi bài sau):
  - **Số liệu là khảo sát mẫu** (lớp học, trường, gia đình…), tự đặt cho hợp chủ đề bài, **không phải thống kê thật**; dưới biểu đồ luôn có dòng `Practice data · Số liệu khảo sát mẫu …` (chart.py tự thêm). Không đưa số liệu "thật" khi chưa có nguồn.
  - Khai báo trong `W1['chart']` (xem đầu `tools/lesson_builder/chart.py`): `kind='bar'` (cột ngang, 1–2 nhóm, ≤ 6 mục), `'line'` (1–2 đường, 4–6 mốc) hoặc `'table'`. **Từ L30 thêm** `'pie'` (1–2 biểu đồ tròn, mỗi biểu đồ ≤ 5 phần, cộng đúng 100), `'process'` (quy trình, `steps=[(icon, nhãn, chi tiết)]`, dùng bị động từ L40), `'map'` (hai bản đồ trước/sau, `maps=[(caption, cells)]`) và `'mixed'` (`parts=[spec, spec]`, ví dụ cột + bảng). Loại biểu đồ theo bảng phân bổ trong `ROADMAP.md`. Mục không có thứ tự thì xếp từ lớn đến nhỏ ("Nothing / Did not …" để cuối); mục có thứ tự (giờ, tháng, tuần) giữ thứ tự. Biểu đồ đường: chọn giá trị nằm đúng vạch lưới (`step`).
  - Màu cố định đã kiểm tra bằng validator của skill dataviz: xanh `#257de0` (nhóm 1), cam `#f47230` (nhóm 2). Cam dưới 3:1 nên cột nào cũng có số ở đầu cột và biểu đồ nào cũng có "📋 Bảng số liệu". Không thêm màu khác, không hai trục.
  - **Mẫu từng loại biểu đồ (từ L30):** hai biểu đồ tròn `content_39.py` · một biểu đồ tròn `content_37.py` · cột + bảng `content_33.py` · tròn + bảng `content_41.py` · đường dự báo `content_32.py` (`tense='future'`, tab lý thuyết đổi sang will go up / will fall) · quy trình `content_40.py` · hai bản đồ `content_42.py` (bản đồ sau ghi "Today" thì dùng "has changed since …", ghi năm thì dùng "changed between … and …"). Trong bảng, cột số tự canh phải, cột chữ tự canh trái.
  - Biểu đồ tròn (từ L30, vì IELTS có dạng này): dùng đúng 5 màu theo thứ tự `#257de0, #f47230, #00b894, #f2a600, #ee7fac` (đã chạy validator: không FAIL, có WARN tương phản nên bắt buộc có nhãn % trên mọi phần + chú thích + "📋 Bảng số liệu"; chart.py tự làm). Không quá 5 phần; phần nhỏ dưới 9 % thì nhãn nằm ngoài.
  - Đề: `task_text('The bar chart / line graph / table below shows …')` → tự thêm câu IELTS "**Summarise the information by selecting and reporting the main features, and make comparisons where relevant.**" + "Write 80–100 words." + dòng gợi ý tiếng Việt.
  - Outline **4 dòng**: `Introduction` / `Overview` / `Details 1` / `Details 2` (có thể thêm `<br>nhãn`, ví dụ `Details 1<br>Weekdays`).
  - Bài mẫu **đúng 4 đoạn**: câu giới thiệu diễn đạt lại đề (The bar chart shows …) / đoạn tổng quan bắt đầu "**Overall, …**" (không số) / chi tiết 1 / chi tiết 2. Không có kết luận, không lời chào, không giải thích ngoài số liệu.
  - **Mọi con số trong bài mẫu phải khớp biểu đồ** (hoặc là tổng/hiệu/"half" suy ra được, ghi vào `W1['extra']`). `run.sh` in dòng `W1 numbers not in the chart …` để soát tay.
  - Ngữ pháp theo bài: bài đầu dùng be / there is / have got; hiện tại tiếp diễn từ L15; quá khứ từ L22–L23 (biểu đồ đường "went up / went down" từ L23); used to L26; hiện tại hoàn thành L27–L28. "the most popular / the least popular", "more than half" dùng như cụm cố định; so sánh hơn chính thức ở L35.
  - L01–L17 không có content file: dữ liệu nằm ở `task1_L01_L17.py`, ghi vào HTML bằng `python3 tools/lesson_builder/patch_task1.py` (cả 3 đề Task 1 của trang Review và Task 1 của trang `Writing_Speaking_Test_L01-L14.html`; trang Test chỉ hiện đề + biểu đồ, bài mẫu `TEST['model']` để thầy chấm, không hiện cho học sinh). Sửa số liệu thì sửa file này rồi chạy lại lệnh.
- **Task 2:** đề theo mẫu IELTS: một nhận định + "**Do you agree or disagree?**" (hoặc "What is your opinion?" khi nêu hai quan điểm) + câu "**Give reasons for your answer and include any relevant examples from your own knowledge or experience.**"
  - **Từ L30 luân phiên 7 dạng đề** (theo `ROADMAP.md`); builder tự nhận dạng đề từ câu hỏi (`theory.qkind`), tự đặt tên tab con (Task 2 · opinion / discussion / pros & cons / problems & solutions / positive or negative / two questions) và đổi tab lý thuyết theo dạng. Bố cục bài mẫu (outline có đúng số dòng bằng số đoạn, đoạn cuối luôn bắt đầu "In conclusion, …"):
    - opinion: như dưới đây (5 đoạn).
    - discussion ("Discuss both views and give your own opinion."): Introduction / View 1 ("On the one hand, …") / View 2 ("On the other hand, …") / My view ("In my opinion, …") / Conclusion.
    - advantages / disadvantages ("What are the advantages and disadvantages …?"): Introduction / Advantages / Disadvantages / Conclusion; dạng "Do the advantages outweigh the disadvantages?" phải có chữ "outweigh" trong mở bài và kết luận.
    - problem / solution ("What problems …? What can be done …?"): Introduction / Causes hoặc Problems / Solutions ("should …") / Conclusion.
    - positive / negative development ("Is this a positive or negative development?"): Introduction / Positive / Negative ("Of course, … However, …") / Conclusion.
    - two-part question (hai câu hỏi trực tiếp): Introduction (trả lời ngắn cả hai câu) / Question 1 / Question 2 / Conclusion.
  - Outline 5 dòng: Introduction / Body 1 / Body 2 / Other view / Conclusion (L01–L13 có 4 dòng, khi đó nhượng bộ nằm cuối Body 2).
  - Bài mẫu: mở bài (diễn đạt lại đề + quan điểm) / Firstly … / Secondly … / Of course … However … / đoạn riêng "**In conclusion, …**". Không gộp nhượng bộ với kết luận.
- **Speaking Part 1:** câu mẫu 2–3 câu, **từ 20 từ** (trả lời + lý do + chi tiết).
- **Speaking Part 2:** cue card dạng "**Describe …**" + "You should say:" + 3 gạch đầu dòng + "**and explain …**". Bài mẫu nói 1–2 phút, **140–170 từ** (L01–L13: tối thiểu 120 từ), có câu kết.
- **Speaking Part 3:** câu mẫu **38–65 từ**: quan điểm + lý do + ví dụ (+ ý ngược lại/kết quả).
- **Không có hoạt động tranh** trong Speaking: không hỏi đáp theo tranh, không bảng vẽ (canvas), không "đoán xem là ai/nghề gì", không khảo sát. Sản phẩm nói của syllabus kiểu "hỏi đáp theo tranh / kể theo tranh" phải chuyển thành câu hỏi Part 1–3 và cue card "Describe …". Builder đã bỏ hẳn biến `PICTURE`/`PIC_QA`.
- `run.sh` in dòng **`IELTS check: OK`**; nếu ra `FIX …` thì sửa nội dung rồi build lại.

## 2c. Tab lý thuyết Writing (thầy yêu cầu 22/12/2026, áp dụng L01–L28 và mọi bài sau)

- Mỗi bài có **"Task 1 · theory" đặt trước "Task 1 · chart"** và **"Task 2 · theory" đặt trước "Task 2 · opinion"**, để học sinh xem lại khi cần. Tab "Task 1 · theory" là tab mở sẵn khi vào Writing.
- Lý thuyết gồm **từ vựng và cấu trúc đủ để làm bài**:
  - **Task 1:** mục tiêu · 4 bước làm bài · bố cục 4 đoạn có khung câu (tự đổi theo biểu đồ cột / đường / bảng, 1 hay 2 nhóm) · từ vựng về biểu đồ · từ vựng của đề · bảng cấu trúc (dòng ★ là ngữ pháp của bài) · số → chữ của biểu đồ · lỗi hay gặp · checklist.
  - **Task 2:** đề và dạng đề (agree/disagree · What is your opinion? · Which do you prefer?; từ L30 thêm discussion · advantages/disadvantages · outweigh · problem/solution · positive/negative · two-part) · 4 bước · bố cục 4–5 đoạn theo outline (dòng Introduction/Conclusion đổi theo dạng đề) · từ vựng của đề · cấu trúc (dòng ★ là ngữ pháp của bài) · lỗi hay gặp · checklist.
- Phần chung nằm ở `tools/lesson_builder/theory.py`. Phần riêng mỗi bài là dict `TH` (t1_words, t1_gram, t1_err, t2_words, t2_gram, t2_err):
  - L01–L28: `tools/lesson_builder/theory_data.py`; **từ L29: viết `TH = dict(...)` trong `content_NN.py`** (builder dừng nếu thiếu).
  - Ngữ pháp ★ theo `grammar` của bài trong syllabus. Câu ví dụ nói về người/vật khác, **không chép câu của bài mẫu**.
- **Trang Review L01–L14:** 2 tab "Task 1 · theory", "Task 2 · theory" đặt trước 3 chủ đề A/B/C, mỗi tab gộp từ vựng và cấu trúc của cả 3 đề (dữ liệu `REVIEW_TH` trong `theory_data.py`, ghi bằng `patch_theory.py review`). Trang Writing & Speaking Test không có tab lý thuyết (là bài kiểm tra).
- L18+ do `build_lesson.py` sinh. L01–L17 ghi bằng `python3 tools/lesson_builder/patch_theory.py [số bài | review]` (Task 2 đọc từ chính trang). Sửa `theory.py` xong: chạy `patch_theory.py` (gồm L14, vì builder copy phần đầu trang L14 có CSS lý thuyết) rồi `run.sh 18 … 28`.
- Trên điện thoại (≤ 600px) bảng lý thuyết hiện thành từng khối dọc, từ vựng 2 cột. Sửa CSS xong phải chụp màn hình desktop và mobile.

## 2d. Unit test 40 câu (thầy yêu cầu 23/12/2026, áp dụng L01–L30 và mọi bài sau)

- Tab Test = **20 câu trắc nghiệm từ vựng + 20 câu trắc nghiệm ngữ pháp**, mỗi câu 4 lựa chọn A–D. Học sinh làm hết rồi bấm Submit: hiện điểm /40, đáp án và lời giải thích từng câu.
- **Mọi câu là điền chỗ trống có ngữ cảnh rõ ràng** (câu hoặc hội thoại ngắn). Không hỏi định nghĩa ("A ___ is a person who …"), không dịch, không "Viết từ tiếng Anh …". `unit_test.check()` dừng build nếu câu có các chữ đó.
- **Ngữ cảnh phải loại được cả 3 phương án nhiễu.** Phương án nhiễu là từ cùng bài, cùng từ loại. Không để hai phương án cùng đúng ngữ pháp và nghĩa. Lỗi đã gặp khi soạn và đã sửa:
  - "When I arrived, the police talked / were talking": cả hai đều đúng, nên đổi phương án nhiễu thành dạng sai hẳn (are talking).
  - "Yesterday / Last weekend I went to the dentist": cả hai đều hợp.
  - "My grandfather ___ in 1950": died / got married cũng hợp, nên thêm "His seventieth birthday was in 2020".
  - bring / take khi không rõ người nói ở đâu.
- **Không dùng ngữ pháp bài sau:** chưa tới L23 thì không dùng quá khứ đơn, chưa tới L27 thì không dùng hiện tại hoàn thành, kể cả trong câu từ vựng.
- Không để lộ đáp án trong câu (vd. "go ___ at the shopping centre"). Không dùng tên thương hiệu cửa hàng thật hay người thật khi không cần.
- **Part A (từ vựng):** đủ 20 từ syllabus (10 core + 10 extension), được dùng dạng chia (went out, caught the bus). V1–V5 gắn đúng từ của syllabus.
- **Part B (ngữ pháp):** G1–G6 của syllabus chuyển thành trắc nghiệm, cộng 14 câu cùng ngữ pháp của bài.
- Mỗi câu khai báo `(câu có <B>, [đáp án đúng, nhiễu, nhiễu, nhiễu], why, mã)`:
  - **đáp án đúng viết đầu tiên**; renderer tự đảo vị trí sao cho A/B/C/D mỗi chữ 5 lần trong mỗi Part (cố định theo seed);
  - câu ngữ pháp bắt buộc có why; câu từ vựng bỏ trống why thì tự lấy nghĩa ở thẻ từ (không tìm thấy thẻ thì build dừng, phải viết why);
  - chỉ một `<B>` mỗi câu, đáp án không có `|`.
- Renderer chung: `tools/lesson_builder/unit_test.py`. CSS của tab Test nằm trong chính section, vì luật `.blank` của phần đầu L14 chỉ áp cho `.mstem`; từng bị lỗi chỗ trống không hiện gạch chân.
- Dữ liệu:
  - L18 trở đi: `TEST_V`, `TEST_G` trong `content_NN.py` (mẫu `content_30.py`).
  - L01–L17: `tools/lesson_builder/unit_tests_L01_L17.py`, ghi vào trang bằng `python3 tools/lesson_builder/patch_test.py [số bài …]`. Lệnh này chỉ thay `<section id="p-review">`; trang L14 bị patch không ảnh hưởng builder (builder chỉ chép phần đầu và phần đuôi trang L14).
- Trang Review / Progress Test / Writing & Speaking Test không có unit test này.

## 3. Quy trình build một bài (công cụ ở `tools/lesson_builder/`)

1. **Đọc dữ liệu syllabus** của bài trong `plan/syllabus_42.json`:
   - 20 từ (`vocab_core` + `vocab_extension`), ngữ pháp, chủ đề;
   - bài đọc gốc (`reading_text`) và 20 bài tập (V1–V5, G1–G6, R1–R5, T1–T2, W, S).
   - Với L18–L28 có thêm bản nháp cũ: `python3 tools/lesson_builder/show.py NN`.
2. **Chọn audio VOA Learning English** khớp chủ đề và ngữ pháp:
   - **Tra `plan/audio_links.json` để không dùng lại tập đã có ở bài khác.**
   - Tải mp3 vào `audio/`, kiểm tra HTTP 200 và thời lượng.
   - Lưu transcript vào `tools/lesson_builder/voa/NN_p1.txt`, `NN_p2.txt`: dòng 1 là URL trang, dòng 2 là URL mp3, sau đó là transcript. Có thể dùng `voa_fetch.py`.
   - Ghi nguồn vào `plan/audio_links.json` (episode, local, voa_mp3, voa_page, note nếu cắt đoạn).
3. **Nghiên cứu dữ kiện thật cho P3** và ghi nguồn ở dòng phụ đề `Passage 3 · adapted from …`.
4. **Viết `tools/lesson_builder/content_NN.py`:**
   - Theo đúng cấu trúc các file `content_18.py` … `content_28.py`.
   - Các biến cần có: `LESSON, WARMUP, VOCAB, MATCH, SPELL, BANK, GRAMMAR, ERRORS, GP1, GP1B, GP2, GP3, LIS1, LIS1_SCRIPT, LIS2, LIS2_SCRIPT, P1_TITLE, P1, P1_TFNG, P1_SC, P2_TITLE, P2, P2_MATCH, P2_WORDS, P2_SUMMARY_TITLE, P2_SUMMARY, P2_SUMMARY_KEY, P3_TITLE, P3_SRC, P3, P3_ENDINGS, P3_STEMS, P3_MCQ, W1, W2, SP1, CUE, SP3, TEST_V, TEST_G` (đề Test 40 câu, mục 2d; biến `TEST` cũ đã bỏ).
   - **Từ L30** (khối dạng đề, mục 2): `LIS1`/`LIS2` có `blocks`; thay các biến câu hỏi Reading bằng `R1_BLOCKS, R2_BLOCKS, R3_BLOCKS`; vẫn giữ `P1_TITLE, P1, P2_TITLE, P2, P3_TITLE, P3_SRC, P3`. Mẫu: `content_30.py`.
   - Bài mới (từ L29) không có `drafts.json`, nên viết thẳng WARMUP, GP1, P3 trong file.
   - **Mẫu mới nhất, đầy đủ nhất:** `content_39.py` … `content_42.py`.
   - Chữ trong content file được renderer tự escape: viết `&`, không viết `&amp;`.
   - Từ có hai cách viết (Spell it): `"apologise|apologize"`, cách viết đầu là đáp án mẫu.
   - Câu GP3 (sửa lỗi) phải khác câu ở bảng "Lỗi hay gặp"; không lặp một câu ở Start, gp1 và Test.
   - Bài mẫu writing luôn viết thẳng trong `W1['model']`, `W2['model']` (danh sách đoạn; L18–L28 đã bỏ `writing_models()`).
   - `W1` phải có `chart=dict(...)` và `task=task_text('…')` (`from chart import task_text`, xem `content_28.py`).
   - Có `TH = dict(t1_words=…, t1_gram=…, t1_err=…, t2_words=…, t2_gram=…, t2_err=…)` cho tab lý thuyết (mục 2c, mẫu ở `theory_data.py`).
5. **Build và kiểm tra:** `tools/lesson_builder/run.sh NN`.
   - Lệnh này ghi `lessons/LessonNN_*.html`, in số chữ P1/P2/P3/W1/W2/cue, kiểm tra từ vựng không trùng.
   - Rồi chạy Playwright (`check.js`). Kết quả phải đủ cả các điều sau:
     - `typed 46, typedBad []`, `mcq 50, mcqBad []`;
     - `matchOk 10`, `bankOk 10`, `testItems 40`, `Score: 40 / 40` và dòng `Test check: OK`;
     - `vocabCards 23`, 23 icon khác nhau;
     - `dupIds []`, `mobile overflow []`, `non-CORS errors []`;
     - audio có thời lượng thật;
     - `IELTS check: OK` (chuẩn mục 2b) và dòng `W1 numbers not in the chart` chỉ còn số suy ra hợp lệ (tổng, hiệu, mốc của nhóm).
     - từ L30: `QA check: OK` (`qa.py`: đủ 20 từ và mã V1–V5, G1–G6; mọi đáp án gõ có trong transcript / bài đọc và nằm trong giới hạn từ; không câu nào lặp; không escape hai lần. Số viết bằng chữ như "two hundred and fifty" tính là một số).
   - Sửa code chung (`build_lesson.py`, `theory.py`, `chart.py`, `qtypes.py`, `unit_test.py`) thì build lại mọi bài L18–L42, 4 bài một lúc (khoảng 45 giây), rồi soát kết quả của cả 25 bài và xem `git diff` chỉ có thay đổi đã định:
     `seq 18 42 | xargs -P 4 -I{} sh -c "tools/lesson_builder/run.sh {} > /tmp/run_{}.txt 2>&1"`
   - Lỗi CORS khi mở bằng `file://` là bình thường.
   - Thiếu hoặc thừa chữ thì sửa nội dung rồi build lại.
6. **Cập nhật repo:**
   - Thêm hoặc sửa mục bài trong `assets/course.js` (`"draft": true`).
   - Cập nhật dòng "Trạng thái" của bài trong `ROADMAP.md`.
   - Chạy `bump_asset_version.py` (dòng đầu phải báo `home page: … lessons have a card`), commit, push `main`, kiểm tra Pages build.
7. **Báo cáo thầy bằng tiếng Việt:**
   - đã làm gì, kết quả kiểm tra, nguồn (link VOA, nguồn P3);
   - điều gì chưa kiểm chứng; tập VOA nào bị trùng (nếu có).

## 4. Lỗi đã gặp, không được lặp lại

- **L18–L28 từng bị soạn lệch template** (thiếu nhóm từ, số câu khác, layout khác) và phải dựng lại toàn bộ ngày 20/12/2026. Bài mới phải dùng builder ở trên, không tự viết HTML theo kiểu khác.
- **Bài mẫu Writing/Speaking từng lệch format IELTS** (sửa toàn bộ L01–L28 và trang Review ngày 21/12/2026): thư viết liền một khối, "email/Hi …", kết luận Task 2 gộp với nhượng bộ, câu mẫu Part 1/Part 3 quá ngắn, cue card kiểu "đừng nói tên / đoán nghề / kể theo 4 tranh / khảo sát", Speaking có hỏi đáp theo tranh và bảng vẽ. Bài mới phải theo mục 2b ngay từ đầu.
- **Writing Task 1 đổi từ thư sang mô tả biểu đồ** (21/12/2026, L01–L28 + Review). Lỗi đã gặp khi làm: lớp `ch-bar` của khung trùng lớp của thanh cột (khung bị `position:absolute`, nay khung dùng `ch-is-bar`); trang bài đã dùng `data-v` cho nút trắc nghiệm nên biểu đồ dùng `data-cv`/`data-ct`; nhãn trục X biểu đồ đường từng chồng nhau trên điện thoại. Sửa `chart.py` xong phải chụp màn hình cả desktop và mobile.
- **Hàm `norm()` của trang giữ dấu phẩy.** Builder đã có `expand()` tự thêm biến thể có/không dấu phẩy. Vẫn cần liệt kê thêm các cách viết đúng bằng `|` (don't|do not, số "three|3").
- **Đáp án mẫu của câu gõ** là lựa chọn đầu tiên trước dấu `|`, nên phải đặt cách viết chuẩn lên đầu.
- **`script()` tìm các cụm cần tô (marks) theo thứ tự xuất hiện trong transcript.**
  - Thứ tự câu hỏi phải theo thứ tự trong audio, nếu sai builder báo `mark not found`.
  - Cụm đánh dấu phải khớp đúng ký tự của transcript (dấu nháy cong ’ hoặc thẳng ').
- **Câu hỏi listening phải đối chiếu lại với transcript.** Không viết theo trí nhớ, không dùng đáp án hai từ khi đề yêu cầu một từ.
- **Không dùng audio giọng tổng hợp khi có VOA thật** (L21 từng phải thay). Cần cắt đoạn thì ghi rõ giây bắt đầu và kết thúc trong `audio_links.json`.
- **Đã có các tập VOA bị dùng lại giữa các bài** (L18↔L05/L13, L19↔L03, L20↔L09, L22↔L02, L26↔Progress Test L01–L14). Bài mới phải tránh.
- **Trang chủ từng bị quên khi thêm bài** (L29–L42, sửa 23/12/2026): `course.js` đã có bài nhưng thẻ trong `index.html` vẫn là "Đang chuẩn bị" và không có link, nên dù thầy mở bài trong admin, học sinh vẫn không vào được từ trang chủ. Nay `bump_asset_version.py` tự dựng lại thẻ.
- **Màu chữ phụ (`--wood`) từng quá nhạt trên nền màu.** `palette()` nay tự làm đậm đến khi tương phản đạt 4.5:1; đổi màu `main` của bài thì xem lại ảnh chụp.
- **File transcript từng bị cắt sớm** (L41 Part 2): đối chiếu dòng cuối của `voa/NN_pK.txt` với trang VOA và với thời lượng audio.
- **CSS viết trong chuỗi Python** (`qtypes.CSS`, `chart.CSS2`): chuỗi dùng nháy kép nên `content:""` bị Python nuốt mất (hai chuỗi liền nhau), CSS vẫn chạy nhưng thiếu luật. Trong CSS dùng nháy đơn: `content:''`.
- **Đếm số trong bài mẫu Task 1** (`model_numbers`) đọc cả chữ "one" thành số 1: tránh "have taken one once", viết "have taken a train once"; "at one school" đã được bỏ qua.
- **Lệnh mạng:**
  - Wikipedia cần User-Agent mô tả rõ.
  - Nhiều trang nguồn (TfL, Smithsonian, NPS…) có thể bị chặn trong phiên cloud. Khi đó nói rõ với thầy là chưa kiểm chứng lại được.
