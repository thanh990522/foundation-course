# -*- coding: utf-8 -*-
"""Writing theory tabs (teacher 22/12/2026): "Task 1 · theory" before the chart task and "Task 2 · theory" before the essay,
in every lesson, so students can look back at the vocabulary and structures they need for the two tasks.

The shared part (steps, layout, chart language, essay language, common mistakes, checklist) is built here and adapts to
the chart kind (bar / line / table, one or two groups) and to the Task 2 question type.
The lesson part comes from a dict TH: content_NN.py (L29 on) or theory_data.py (L01–L28):
  t1_words=[(en, vi)], t1_gram=[(structure, use, example)], t1_err=(wrong, right, why),
  t2_words=[(en, vi)], t2_gram=[(structure, use, example)], t2_err=(wrong, right, why)
Examples are parallel sentences about other people / things, not sentences of the model answer.

L18+ : build_lesson.py calls theory1_html / theory2_html.  L01–L17 : patch_theory.py writes them into the HTML."""
import re

# appended to the page head (same line as the chart CSS); one line, starts with .thw{ and ends with the .thq rule
CSS = (".thw{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:6px 10px;margin:8px 0 6px}"
       ".thw div{font-family:var(--sans);font-size:14.5px;line-height:1.35;border:1px solid var(--line);border-radius:8px;padding:6px 10px;background:#fff}"
       ".thw b{display:block;color:var(--ink)}.thw span{color:var(--ink-soft);font-size:13.5px}"
       ".thc{list-style:none;margin:6px 0 0;padding:0;font-family:var(--sans);font-size:14.5px}.thc li{padding:3px 0 3px 26px;position:relative}"
       ".thc li::before{content:'';position:absolute;left:2px;top:8px;width:12px;height:12px;border:2px solid var(--main);border-radius:3px}"
       "@media(max-width:600px){.thw{grid-template-columns:repeat(2,minmax(0,1fr))}.tht thead{display:none}.tht,.tht tbody,.tht tr,.tht td{display:block;width:100%}"
       ".tht tr{border-bottom:1px solid var(--line)}.tht td{border:0!important;padding:2px 10px!important}.tht td:first-child{padding-top:9px!important;font-weight:600}"
       ".tht td:last-child{padding-bottom:9px!important}.tht td:nth-child(2):not(.good){font-family:var(--sans);font-size:13.5px;color:var(--ink-soft)}}"
       ".thq{margin:6px 0 0;padding:8px 12px;border-left:4px solid var(--main);background:var(--main-soft);border-radius:6px;font-size:15.5px}")
OLD_CSS = re.compile(r"\.thw\{display:grid.*?\.thq\{[^}]*\}")

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}


def words_for(n):
    n = int(n)
    if n < 20: return _ONES[n]
    if n < 100: return _TENS[n // 10] + ("" if n % 10 == 0 else "-" + _ONES[n % 10])
    if n < 1000: return _ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " and " + words_for(n % 100))
    return str(n)


def _table(head, rows, cls=None):
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    cls = cls or [""] * len(head)
    tr = "".join("<tr>" + "".join(f'<td class="{c}">{x}</td>' if c else f"<td>{x}</td>" for x, c in zip(r, cls)) + "</tr>" for r in rows)
    return f'<div class="table-scroll"><table class="gt tht"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def _gsec(h4, body, hint=""):
    return f'<div class="gsec"><h4>{h4}</h4>{body}' + (f'<p class="hint">{hint}</p>' if hint else "") + "</div>"


def _words(ws):
    return '<div class="thw">' + "".join(f"<div><b>{en}</b><span>{vi}</span></div>" for en, vi in ws) + "</div>"


def _checklist(items):
    return '<ul class="thc">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def _card(sid, sub_title, strand, h3, goal, secs, on):
    return (f'<div class="sub{" on" if on else ""}" id="s-{sid}"><p class="strand">Writing</p><h3 class="subhead-title">{sub_title}</h3>'
            f'<article class="card"><p class="strand">{strand}</p><h3>{h3}</h3><div class="ibox"><span class="ihead">MỤC TIÊU</span>{goal}</div>'
            + "".join(secs) + "</article></div>")


def _lesson_rows(rows):
    return [[f"★ <b>{a}</b>", b, c] for a, b, c in rows]


def _err(e):
    return [e[0], e[1], e[2] if len(e) > 2 else "Lỗi ngữ pháp của bài này."]


def _t1_steps(ch=None):
    k = ch["kind"] if ch else "bar"
    if k == "process":
        return _checklist(["<b>Bước 1 · Đọc đề và sơ đồ:</b> sơ đồ nói về quy trình gì, bắt đầu và kết thúc ở đâu, có mấy bước.",
                           "<b>Bước 2 · Tìm điểm chính:</b> tổng số bước, bước đầu tiên và bước cuối cùng → đoạn Overview.",
                           "<b>Bước 3 · Chia các bước làm 2 phần</b> (nửa đầu / nửa sau) → Details 1 và Details 2.",
                           "<b>Bước 4 · Viết 4 đoạn</b> bằng câu bị động và từ nối thứ tự (First, Next, Then, After that, Finally)."])
    if k == "map":
        return _checklist(["<b>Bước 1 · Đọc đề và hai bản đồ:</b> nơi nào, năm nào, hướng Bắc ở đâu.",
                           "<b>Bước 2 · Tìm thay đổi lớn nhất:</b> cái gì mới, cái gì mất đi, cái gì giữ nguyên → đoạn Overview.",
                           "<b>Bước 3 · Chia bản đồ làm 2 phần</b> (phía bắc / phía nam, hoặc nhà cửa / cây xanh) → Details 1 và Details 2.",
                           "<b>Bước 4 · Viết 4 đoạn:</b> there was / there is now, was replaced by, next to, opposite … rồi soát lại vị trí."])
    return _checklist(["<b>Bước 1 · Đọc đề và biểu đồ:</b> tiêu đề, đơn vị (Number of …), có mấy mục, mấy nhóm màu, mốc thời gian.",
                       "<b>Bước 2 · Tìm điểm chính:</b> mục lớn nhất, nhỏ nhất, hoặc xu hướng tăng / giảm → đoạn Overview.",
                       "<b>Bước 3 · Chia số liệu làm 2 phần</b> (lớn / nhỏ, nhóm 1 / nhóm 2, trước / sau) → Details 1 và Details 2.",
                       "<b>Bước 4 · Viết 4 đoạn</b> theo bố cục bên dưới, rồi soát lại số liệu và số từ."])


def _t1_check(mn, mx, ch=None):
    k = ch["kind"] if ch else "bar"
    if k in ("process", "map"):
        return _checklist(["Có đủ 4 đoạn: Introduction · Overview · Details 1 · Details 2.",
                           "Câu giới thiệu dùng từ của mình, không chép nguyên tiêu đề.",
                           "Đoạn Overall nêu " + ("tổng số bước, bước đầu và bước cuối." if k == "process" else "thay đổi lớn nhất của khu vực."),
                           ("Nhắc đủ các bước theo đúng thứ tự, dùng câu bị động." if k == "process" else "Mỗi thay đổi có vị trí rõ ràng (next to, opposite, in the north …)."),
                           "Không có ý kiến cá nhân, không có lý do ngoài sơ đồ / bản đồ.",
                           f"Bài dài {mn}–{mx} từ."])
    return _checklist(["Có đủ 4 đoạn: Introduction · Overview · Details 1 · Details 2.",
                       "Câu giới thiệu dùng từ của mình, không chép nguyên tiêu đề.",
                       "Đoạn Overall nêu điểm chính và không có số.",
                       "Mọi con số đều đúng với biểu đồ; số đầu câu viết bằng chữ.",
                       "Không có ý kiến cá nhân, không có lý do ngoài biểu đồ.",
                       f"Bài dài {mn}–{mx} từ."])


T2_STEPS = {
    "discuss": ["<b>Bước 1 · Gạch chân</b> hai quan điểm trong đề.", "<b>Bước 2 · Tìm 1–2 lý do cho mỗi quan điểm</b>, kèm ví dụ thật.",
                "<b>Bước 3 · Chọn ý kiến của bạn</b> (một bên, hoặc cả hai trong trường hợp nào).", "<b>Bước 4 · Viết theo bố cục</b>: mỗi quan điểm một đoạn, ý kiến của bạn một đoạn."],
    "advdis": ["<b>Bước 1 · Gạch chân</b> việc / xu hướng mà đề hỏi.", "<b>Bước 2 · Tìm 2 ưu điểm</b>, mỗi ý một ví dụ.",
               "<b>Bước 3 · Tìm 1–2 nhược điểm</b>, mỗi ý một ví dụ.", "<b>Bước 4 · Viết theo bố cục</b>, kết luận tóm tắt hai mặt (và bên nào nặng hơn nếu đề hỏi)."],
    "problem": ["<b>Bước 1 · Gạch chân</b> vấn đề và hai câu hỏi (nguyên nhân / giải pháp).", "<b>Bước 2 · Tìm 2 nguyên nhân</b> (hoặc 2 vấn đề), mỗi ý một ví dụ.",
                "<b>Bước 3 · Tìm 2 giải pháp</b>: ai nên làm gì (should), kết quả là gì.", "<b>Bước 4 · Viết theo bố cục</b>; giải pháp phải khớp với nguyên nhân."],
    "posneg": ["<b>Bước 1 · Gạch chân</b> sự thay đổi mà đề nói đến.", "<b>Bước 2 · Chọn: tích cực hay tiêu cực</b> (có thể nói chủ yếu tích cực).",
               "<b>Bước 3 · Tìm 2 lý do có ví dụ</b> cho bên bạn chọn.", "<b>Bước 4 · Nghĩ 1 ý của bên kia</b> (Of course … However …) rồi viết theo bố cục."],
    "twopart": ["<b>Bước 1 · Gạch chân hai câu hỏi</b> và đánh số 1, 2.", "<b>Bước 2 · Trả lời ngắn từng câu</b> (một câu cho mỗi câu hỏi) → mở bài.",
                "<b>Bước 3 · Tìm lý do và ví dụ</b> cho mỗi câu trả lời.", "<b>Bước 4 · Viết theo bố cục</b>: câu hỏi 1 một đoạn, câu hỏi 2 một đoạn."]}
T2_STEPS["outweigh"] = T2_STEPS["advdis"]


def _t2_steps(kind=None):
    if kind in T2_STEPS: return _checklist(T2_STEPS[kind])
    return _checklist(["<b>Bước 1 · Gạch chân</b> chủ đề và câu hỏi của đề.",
                       "<b>Bước 2 · Chọn ý kiến</b> (agree / disagree / partly agree, hoặc chọn một bên).",
                       "<b>Bước 3 · Tìm 2 lý do</b>, mỗi lý do có một ví dụ thật từ cuộc sống của bạn.",
                       "<b>Bước 4 · Nghĩ 1 ý kiến ngược lại</b> và câu trả lời cho nó, rồi viết theo bố cục."])


T2_CHECK = {
    "discuss": ["Mở bài nhắc lại cả hai quan điểm và nêu ý kiến của bạn.", "Mỗi quan điểm một đoạn: On the one hand … / On the other hand …",
                "Có đoạn nói rõ ý kiến của bạn (In my opinion, …) và lý do."],
    "advdis": ["Mở bài giới thiệu chủ đề và nói sẽ bàn hai mặt.", "Một đoạn ưu điểm (One advantage … Another advantage …), có ví dụ.",
               "Một đoạn nhược điểm (However, … disadvantage …), có ví dụ."],
    "problem": ["Mở bài giới thiệu vấn đề.", "Một đoạn nguyên nhân / vấn đề (Firstly … Secondly …), có ví dụ.",
                "Một đoạn giải pháp (… should … , so …), khớp với nguyên nhân."],
    "posneg": ["Mở bài nói rõ: tích cực hay tiêu cực.", "Mỗi đoạn thân bài có lý do và ví dụ.", "Có mặt còn lại với Of course … However …"],
    "twopart": ["Mở bài trả lời ngắn cả hai câu hỏi.", "Câu hỏi 1 có một đoạn riêng, có lý do và ví dụ.", "Câu hỏi 2 có một đoạn riêng, có lý do và ví dụ."]}
T2_CHECK["outweigh"] = T2_CHECK["advdis"]


def _t2_check(mn, mx, kind=None):
    if kind in T2_CHECK:
        return _checklist(T2_CHECK[kind] + ["Kết bài là đoạn riêng, bắt đầu bằng In conclusion, …",
                                            "Dùng từ vựng và cấu trúc của bài; soát động từ số ít / số nhiều.", f"Bài dài {mn}–{mx} từ."])
    return _checklist(["Mở bài có ý kiến rõ ràng (agree / disagree / partly agree, hoặc chọn một bên).",
                       "Mỗi đoạn thân bài có một lý do và một ví dụ.",
                       "Có ý kiến ngược lại với Of course … However …",
                       "Kết bài là đoạn riêng, bắt đầu bằng In conclusion, …",
                       "Dùng từ vựng và cấu trúc của bài; soát động từ số ít / số nhiều.",
                       f"Bài dài {mn}–{mx} từ."])


# ---------------- Task 1 ----------------
KIND_VN = {"bar": "biểu đồ cột (bar chart)", "line": "biểu đồ đường (line graph)", "table": "bảng số liệu (table)",
           "pie": "biểu đồ tròn (pie chart)", "process": "sơ đồ quy trình (process diagram)", "map": "hai bản đồ (maps)",
           "mixed": "biểu đồ kết hợp (một biểu đồ và một bảng)"}
NOUN = {"bar": "The bar chart", "line": "The line graph", "table": "The table", "pie": "The pie chart", "process": "The diagram", "map": "The map"}


def _noun(ch):
    k = ch["kind"]
    if k == "pie" and len(ch["pies"]) > 1: return "The pie charts"
    if k == "map" and len(ch["maps"]) > 1: return "The maps"
    if k == "mixed": return " and the ".join(NOUN[p["kind"]] for p in ch["parts"]).replace("and the The", "and the")
    return NOUN[k]


def _verb(ch):
    return "show" if ch["kind"] == "mixed" or (ch["kind"] == "pie" and len(ch["pies"]) > 1) or (ch["kind"] == "map" and len(ch["maps"]) > 1) else "shows"


def _groups(ch):
    if ch["kind"] == "pie": return len(ch["pies"])
    if ch["kind"] in ("process",): return 1
    if ch["kind"] == "map": return len(ch["maps"])
    if ch["kind"] == "mixed": return 2
    if ch["kind"] == "table":
        return len([c for c in ch["cols"][1:] if c.lower() != "total"])
    return len(ch["series"])


def _t1_layout(ch):
    k, two = ch["kind"], _groups(ch) > 1
    if k in ("pie", "process", "map", "mixed"):
        return _t1_layout2(ch)
    noun = NOUN[k]
    intro = f"{noun} shows + cụm danh từ. · {noun} shows how many / what / where …"
    if k == "line" and ch.get("tense") == "future":  # a forecast (L32): will go up / will fall / will stay at
        over = "Overall, … will go up, but … will go down." if two else "Overall, … will go up / will go down during the week."
        d1, f1 = ("Đường thứ nhất: điểm đầu, các thay đổi, điểm cuối." if two else "Giai đoạn đầu: số liệu theo thời gian."), "On … , the figure will be … . Then it will go up to … and stay at … ."
        d2, f2 = ("Đường thứ hai + chỗ khác với đường thứ nhất." if two else "Giai đoạn sau + điểm cao nhất / thấp nhất."), "In contrast, … will start at … . It will fall to … on … ."
    elif k == "line" and two:
        over = "Overall, both lines went up / went down, but … ."
        d1, f1 = "Đường thứ nhất: điểm đầu, các thay đổi, điểm cuối.", "In … , the number went up from … in … to … in … ."
        d2, f2 = "Đường thứ hai: điểm đầu, các thay đổi, điểm cuối.", "In … , the number stayed at … , and then it went up to … ."
    elif k == "line":
        over = "Overall, the number went up / went down … , and … was the busiest / quietest time."
        d1, f1 = "Giai đoạn đầu: số liệu theo thời gian.", "At … , there were … . The number went up to … at … ."
        d2, f2 = "Giai đoạn sau + điểm cao nhất / thấp nhất.", "After that, the number went down to … . … was the busiest time."
    elif two:
        over = "Overall, … is the most popular for … , but … is the most popular for … ."
        d1, f1 = "Số liệu của nhóm thứ nhất (màu xanh / cột thứ nhất).", "On … / For … , twelve … , and seven … ."
        d2, f2 = "Số liệu của nhóm thứ hai và điểm khác nhóm thứ nhất.", "In contrast, on … / for … , … . Only … ."
    else:
        over = "Overall, … is the most popular / common, and … is the least popular / common."
        d1, f1 = "Các mục lớn nhất, ghi số chính xác.", "Twelve … , and nine … . Together, that is … ."
        d2, f2 = "Các mục nhỏ hơn + một nhận xét (cộng lại, bằng nhau, chỉ …).", "Only … , and just … ."
    rows = [["<b>Introduction</b>", "1 câu: biểu đồ cho biết gì, về ai. Dùng từ của mình, <b>không chép nguyên tiêu đề</b>.", intro],
            ["<b>Overview</b>", "1–2 câu bắt đầu bằng <b>Overall,</b>: đặc điểm nổi bật nhất. <b>Không ghi số</b>.", over],
            ["<b>Details 1</b>", d1, f1], ["<b>Details 2</b>", d2, f2]]
    return _table(["Đoạn", "Viết gì", "Khung câu"], rows)


def _timed(ch):
    """Two pies for two years (captions with a year) or a mixed chart with a line part: compare with went up / went down."""
    import re
    if ch["kind"] == "pie": return len(ch["pies"]) > 1 and all(re.search(r"\b(1[89]|20)\d\d\b", c) for c, _ in ch["pies"])
    if ch["kind"] == "mixed": return any(p["kind"] == "line" for p in ch["parts"])
    return False


def _t1_layout2(ch):
    k, two, noun, v = ch["kind"], _groups(ch) > 1, _noun(ch), _verb(ch)
    if k == "pie":
        timed = _timed(ch)
        intro = f"{noun} {v} the percentage of … who … (in … and …)." if two else f"{noun} {v} the percentage of … who … / what … (people) wanted to …"
        over = ("Overall, … was the most popular / the largest part" + (" in both years, but …" if timed else " for … , but for … it was … .")) if two \
            else "Overall, … was the most popular / the largest part, and … was the smallest."
        d1, f1 = ("Biểu đồ thứ nhất: các phần lớn nhất → nhỏ nhất, ghi %." if two else "Các phần lớn nhất, ghi %."), ("In … , … percent of … . … accounted for … percent." if two else "… percent of the … chose … . … accounted for … percent.")
        if not two:
            d2, f2 = "Các phần nhỏ hơn + nhận xét (cộng lại, bằng nhau).", "Only … percent … , and just … percent …"
        elif timed:
            d2, f2 = "Biểu đồ thứ hai: phần nào tăng / giảm so với năm trước.", "By … , this figure went up / went down to … percent. In contrast, …"
        else:
            d2, f2 = "Biểu đồ thứ hai: so với biểu đồ thứ nhất, phần nào lớn hơn / nhỏ hơn.", "In contrast, only … percent of … . … percent … , which is the largest part."
    elif k == "process":
        intro = "The diagram shows how … is made / produced / done."
        over = "Overall, there are … stages, from … to … ."
        half = (len(ch["steps"]) + 1) // 2
        d1, f1 = f"Nửa đầu của quy trình (bước 1 → bước {half}): câu bị động + từ nối thứ tự.", "First, … is / are … . Next, … . Then, …"
        d2, f2 = f"Nửa sau (bước {half + 1} → bước {len(ch['steps'])}).", "After that, … is / are … . Finally, … ."
    elif k == "map":
        now = _map_now(ch)
        intro = f"{noun} {v} how … has changed since … ." if now else f"{noun} {v} how … changed between … and … ."
        over = f"Overall, the area {'is now' if now else 'became'} more … : … was replaced by … , and … was added."
        d1, f1 = "Một phần của bản đồ (ví dụ phía bắc / nhà cửa): trước → sau.", "In … , there was a … next to the … . Now, there is a … ."
        d2, f2 = "Phần còn lại (ví dụ phía nam / cây xanh) + cái không thay đổi.", "The … was replaced by a … . The … is still … ."
    else:
        intro = f"{noun} {v} … , and the … shows … ."
        over = "Overall, … (điểm chính của biểu đồ) , and … (điểm chính của bảng)."
        d1, f1 = "Số liệu của biểu đồ thứ nhất.", "According to the … , … . Only … ."
        d2, f2 = "Số liệu của bảng / biểu đồ thứ hai.", "The table shows that … . In contrast, … ."
    rows = [["<b>Introduction</b>", "1 câu: " + ("sơ đồ cho biết quy trình gì." if k == "process" else "bản đồ cho biết nơi nào, năm nào." if k == "map" else "biểu đồ cho biết gì, về ai.")
             + " Dùng từ của mình, <b>không chép nguyên tiêu đề</b>.", intro],
            ["<b>Overview</b>", "1–2 câu bắt đầu bằng <b>Overall, …</b> Nêu đặc điểm nổi bật nhất." + (" <b>Không ghi số</b>." if k not in ("process",) else " Có thể nêu tổng số bước."), over],
            ["<b>Details 1</b>", d1, f1], ["<b>Details 2</b>", d2, f2]]
    return _table(["Đoạn", "Viết gì", "Khung câu"], rows)


def _t1_words2(ch):
    k, two = ch["kind"], _groups(ch) > 1
    if k == "process":
        return [("diagram", "sơ đồ"), ("process", "quy trình"), ("stage / step", "giai đoạn / bước"), ("first / next / then", "đầu tiên / tiếp theo / sau đó"),
                ("after that / finally", "sau đó / cuối cùng"), ("begin with / end with", "bắt đầu bằng / kết thúc bằng"), ("is made / is produced", "được làm / được sản xuất"),
                ("is sent to", "được gửi tới"), ("is checked", "được kiểm tra"), ("in total", "tổng cộng"), ("overall", "nhìn chung")]
    if k == "map":
        return [("map", "bản đồ"), ("change", "thay đổi"), ("there was / there is now", "đã có / bây giờ có"), ("was replaced by", "được thay bằng"),
                ("was built / was added", "được xây / được thêm"), ("was removed", "bị dỡ bỏ"), ("still", "vẫn"), ("next to / opposite", "bên cạnh / đối diện"),
                ("in the north / south / east / west", "ở phía bắc / nam / đông / tây"), ("between … and …", "giữa … và …"), ("overall", "nhìn chung")]
    part = {"bar": ("bar chart", "biểu đồ cột"), "pie": ("pie chart", "biểu đồ tròn"), "line": ("line graph", "biểu đồ đường"), "table": ("table", "bảng")}
    w = [part["pie"]] if k == "pie" else [tuple(" / ".join(part[q["kind"]][i] for q in ch["parts"]) for i in (0, 1))]
    w += [("show", "cho thấy, thể hiện"), ("percent / percentage", "phần trăm / tỉ lệ phần trăm"), ("proportion", "tỉ lệ"), ("account for", "chiếm"),
          ("the largest / the smallest", "lớn nhất / nhỏ nhất"), ("the most … / the least …", "… nhất / ít … nhất"), ("half / a quarter", "một nửa / một phần tư"),
          ("more than / less than", "hơn / ít hơn"), ("overall", "nhìn chung"), ("only / just", "chỉ")]
    if two: w += [("in contrast", "ngược lại"), ("went up / went down", "tăng / giảm") if _timed(ch) else ("compared with", "so với"), ("both", "cả hai")]
    if k == "mixed": w += [("according to", "theo (biểu đồ / bảng)"), ("figure", "con số")]
    return w


def _map_now(ch):
    """The second map shows today (caption without a year): "has changed since 2005", not "changed between 2005 and 2025"."""
    return ch["kind"] == "map" and len(ch["maps"]) > 1 and not re.search(r"\d", ch["maps"][-1][0])


def _t1_gram2(ch):
    k, two, noun, v = ch["kind"], _groups(ch) > 1, _noun(ch), _verb(ch)
    if k == "process":
        return [["<b>The diagram shows how</b> + N + <b>is made / produced</b>", "Câu giới thiệu", "The diagram shows how bread is made."],
                ["<b>Overall, there are</b> + số + <b>stages</b>, from … to …", "Câu tổng quan", "Overall, there are six stages, from growing the wheat to selling the bread."],
                ["<b>First,</b> N + <b>is / are</b> + V3", "Bước đầu (bị động)", "First, the wheat is cut."],
                ["<b>Next / Then / After that,</b> …", "Các bước giữa", "Then, the flour is mixed with water."],
                ["N + is / are + V3 + <b>by</b> + người làm", "Nói ai làm (khi cần)", "The bread is checked by a baker."],
                ["<b>Finally,</b> N + is / are + V3", "Bước cuối", "Finally, the bread is sold in shops."]]
    if k == "map":
        now = _map_now(ch)
        return [[f"<b>{noun} {v}</b> how + N + " + ("<b>has changed since</b> + năm" if now else "changed between … and …"), "Câu giới thiệu",
                 "The maps show how a village " + ("has changed since 2000." if now else "changed between 2000 and 2020.")],
                ["<b>Overall,</b> the area " + ("is now" if now else "became") + " more … / … was replaced by …", "Câu tổng quan",
                 "Overall, the village " + ("is now" if now else "became") + " more modern, and many trees were removed."],
                ["In + năm, <b>there was</b> a … + vị trí", "Mô tả bản đồ cũ", "In 2000, there was a farm next to the river."],
                ["<b>Now, there is</b> a … + vị trí", "Mô tả bản đồ mới", "Now, there is a school opposite the bank."],
                ["The … <b>was replaced by</b> a …", "Thay đổi", "The farm was replaced by a supermarket."],
                ["The … <b>is still</b> + vị trí", "Không thay đổi", "The bridge is still in the centre."]]
    rows = [[f"<b>{noun} {v}</b> the percentage of + N + who …" if k == "pie" else f"<b>{noun} {v}</b> …", "Câu giới thiệu",
             f"The pie chart{'s show' if len(ch['pies']) > 1 else ' shows'} the percentage of workers who travel by bus." if k == "pie" else f"{noun} {v} how students travel to school."],
            ["<b>Overall,</b> … was the most popular / the largest part …", "Câu tổng quan (không có số)", "Overall, walking was the most popular way to travel."],
            ["số + <b>percent of</b> + N + V", "Báo cáo phần trăm", "Forty percent of the workers travel by bus."],
            ["N + <b>accounted for</b> + số + percent", "Chiếm bao nhiêu phần trăm", "Cars accounted for twenty-five percent."],
            ["<b>half / a quarter</b> of the …", "50 % = half · 25 % = a quarter", "Half of the workers walk."]]
    if two and _timed(ch):
        rows.append(["This figure <b>went up / went down</b> to … percent", "So sánh hai năm", "By 2020, this figure went up to sixty percent."])
    elif two:
        rows.append(["<b>In contrast,</b> only + số + percent of + N + …", "So sánh hai nhóm", "In contrast, only ten percent of the teachers cycle to work."])
    if k == "mixed":
        rows.append(["<b>According to the table,</b> …", "Chuyển sang bảng", "According to the table, most students live near the school."])
    return rows


def _t1_chart_words(ch):
    k, two = ch["kind"], _groups(ch) > 1
    if k in ("pie", "process", "map", "mixed"): return _t1_words2(ch)
    w = {"bar": [("bar chart", "biểu đồ cột")], "line": [("line graph", "biểu đồ đường")], "table": [("table", "bảng số liệu")]}[k]
    w += [("show", "cho thấy, thể hiện"), ("the number of + N số nhiều", "số lượng …"), ("survey", "cuộc khảo sát"), ("overall", "nhìn chung"),
          ("popular / common", "phổ biến"), ("the most … / the least …", "… nhất / ít … nhất"), ("only / just", "chỉ"),
          ("together", "cộng lại"), ("half (of)", "một nửa"), ("almost / more than", "gần / hơn")]
    if k == "line" and ch.get("tense") == "future":
        w += [("will go up / will rise", "sẽ tăng"), ("will go down / will fall", "sẽ giảm"), ("will reach", "sẽ đạt"), ("will stay at", "sẽ giữ ở mức"),
              ("from … to …", "từ … đến …"), ("the highest / the lowest point", "điểm cao nhất / thấp nhất")]
    elif k == "line":
        w += [("go up – went up", "tăng"), ("go down – went down", "giảm"), ("rise – rose / fall – fell", "tăng / giảm"),
              ("stay at – stayed at", "giữ nguyên ở mức"), ("from … to …", "từ … đến …"), ("the busiest time / the highest point", "lúc đông nhất / điểm cao nhất")]
    if two:
        w += [("group", "nhóm"), ("in contrast", "ngược lại"), ("both", "cả hai")]
    if k != "line":
        w += [("the same number of", "cùng số lượng")]
    return w


def _t1_gram(ch):
    k, two = ch["kind"], _groups(ch) > 1
    if k in ("pie", "process", "map", "mixed"): return _t1_gram2(ch)
    noun = NOUN[k]
    rows = [[f"<b>{noun} shows</b> + N / how many + N + V", "Câu giới thiệu", f"{noun} shows the favourite fruits of 20 students."]]
    if k == "line" and ch.get("tense") == "future":
        rows = [[f"<b>{noun} shows</b> + N + for next week / month", "Câu giới thiệu", f"{noun} shows the weather forecast for Hanoi for next week."],
                ["<b>Overall,</b> … <b>will go up / will go down</b>", "Câu tổng quan: xu hướng chung, không có số", "Overall, the temperature will go up during the week."],
                ["On + ngày, … <b>will be</b> + số", "Số liệu ở một mốc thời gian", "On Monday, the temperature will be 18 degrees."],
                ["It <b>will go up to / will fall to</b> + số", "Mô tả thay đổi", "It will go up to 25 degrees on Friday."],
                ["It will go up <b>from</b> … <b>to</b> …", "Thay đổi giữa hai mốc", "It will go up from 18 to 25 degrees in five days."],
                ["It <b>will stay at</b> + số", "Không thay đổi", "It will stay at 25 degrees at the weekend."]]
    elif k == "line":
        rows += [["<b>Overall,</b> the number went up / went down …", "Câu tổng quan: xu hướng chung, không có số",
                  "Overall, the number of visitors went up in the morning and went down in the evening."],
                 ["At / In + thời gian, <b>there were</b> + số + N", "Số liệu ở một mốc thời gian", "At 9 a.m., there were 15 visitors."],
                 ["The number <b>went up to / went down to</b> + số + at / in …", "Mô tả thay đổi", "The number went up to 40 at 11 a.m."],
                 ["The number went up <b>from</b> … <b>to</b> …", "Thay đổi giữa hai mốc", "The number went up from 10 in June to 35 in August."],
                 ["The number <b>stayed at</b> + số", "Không thay đổi", "The number stayed at 25 for two hours."]]
    else:
        rows += [["<b>Overall,</b> … the most … , and … the least …", "Câu tổng quan (không có số)",
                  "Overall, mangoes are the most popular fruit, and apples are the least popular."],
                 ["Số bằng chữ + N + V", "Số đứng đầu câu luôn viết bằng chữ", "Nine students like mangoes."],
                 ["… , <b>and</b> … / … , <b>but</b> …", "Nối hai số liệu trong một câu", "Nine students like mangoes, but only two like apples."],
                 ["<b>Only / just</b> + số", "Nhấn mạnh số nhỏ", "Only two students like apples."],
                 ["<b>Together,</b> that is + số", "Cộng hai số liệu", "Together, that is fourteen students."],
                 ["<b>half / almost half / more than half</b> of the …", "Phân số (10 trên 20 = half)", "Half of the students like mangoes."]]
    if two:
        rows.append(["On … / For … , … . <b>In contrast,</b> …", "So sánh hai nhóm", "For boys, football is the most popular. In contrast, for girls, it is badminton."])
    return rows


def _numbers(W1, more=()):
    ch = W1["chart"]
    vals = set(more)
    if ch["kind"] in ("pie", "process", "map", "mixed"):
        for q in (ch["parts"] if ch["kind"] == "mixed" else [ch]):
            if q["kind"] == "pie": vals |= {int(v) for _, sr in q["pies"] for v in sr if float(v).is_integer()}
            elif q["kind"] == "table": vals |= {int(m.group(0)) for r in q["rows"] for x in r[1:] for m in [re.match(r"\d+", str(x))] if m}
            elif q["kind"] in ("bar", "line"): vals |= {int(v) for _, sr in q["series"] for v in sr if float(v).is_integer()}
            elif q["kind"] == "process": vals.add(len(q["steps"]))
            elif q["kind"] == "map": vals |= {int(x) for cap, _ in q["maps"] for x in re.findall(r"\d+", cap)}
    elif ch["kind"] == "table":
        vals |= {int(m.group(0)) for r in ch["rows"] for x in r[1:] for m in [re.match(r"\d+", str(x))] if m}
    else:
        vals |= {int(v) for _, s in ch["series"] for v in s if float(v).is_integer()}
    vals |= {int(x) for x in re.findall(r"(?<![\d:.–])\d+(?![\d:.–])", ch.get("title", ""))}
    vals |= {int(x) for x in W1.get("extra", []) if float(x).is_integer()}
    return '<div class="kw"><span class="kw-h">🔢 Số → chữ</span>' + "".join(f"<span>{v} = {words_for(v)}</span>" for v in sorted(vals)) + "</div>"


T1_ERR = [("12 students like mangoes.", "Twelve students like mangoes.", "Số đứng đầu câu viết bằng chữ."),
          ("Favourite fruits of 20 students.", "The bar chart shows the favourite fruits of 20 students.", "Câu giới thiệu phải là câu đầy đủ, không chép tiêu đề."),
          ("Overall, nine students like mangoes.", "Overall, mangoes are the most popular fruit.", "Đoạn Overall không ghi số."),
          ("Students like mangoes because they are sweet.", "Nine students like mangoes.", "Chỉ viết điều có trong biểu đồ, không giải thích lý do."),
          ("I think mangoes are the best fruit.", "Mangoes are the most popular fruit in the chart.", "Task 1 không nêu ý kiến cá nhân."),
          ("Nine student like mangoes.", "Nine students like mangoes.", "Sau số từ 2 trở lên, danh từ ở số nhiều.")]


T1_ERR_KIND = {
    "process": [("The diagram shows how to make bread.", "The diagram shows how bread is made.", "Câu giới thiệu quy trình dùng bị động: how … is made."),
                ("First, they cut the wheat.", "First, the wheat is cut.", "Quy trình thường viết bằng câu bị động (is / are + V3)."),
                ("Then the flour mixed with water.", "Then, the flour is mixed with water.", "Bị động cần is / are trước V3."),
                ("Overall, the bread is very good.", "Overall, there are six stages, from … to … .", "Overview nêu số bước, bước đầu và bước cuối, không nhận xét."),
                ("Finally, the bread are sold.", "Finally, the bread is sold.", "bread không đếm được → is."),
                ("I think this process is too long.", "Overall, there are six stages.", "Task 1 không nêu ý kiến cá nhân.")],
    "map": [("In 2000 there is a farm.", "In 2000, there was a farm.", "Bản đồ cũ → quá khứ (there was / there were)."),
            ("Now there was a school.", "Now, there is a school.", "Bản đồ hiện tại → hiện tại (there is / there are)."),
            ("The farm replaced by a supermarket.", "The farm was replaced by a supermarket.", "Bị động cần was / were trước V3."),
            ("There is a park in the next to the river.", "There is a park next to the river.", "next to không có in the."),
            ("The new school is very beautiful.", "A new school was built next to the bank.", "Chỉ mô tả vị trí và thay đổi, không nhận xét."),
            ("Overall, there was a farm next to the river.", "Overall, the village became more modern.", "Overview nêu thay đổi lớn nhất, không đi vào chi tiết.")],
    "pie": [("40 percent of students walk.", "Forty percent of the students walk.", "Số đứng đầu câu viết bằng chữ."),
            ("The pie chart shows students travel.", "The pie chart shows how students travel to school.", "Câu giới thiệu phải là câu đầy đủ, đúng ngữ pháp."),
            ("Overall, forty percent of students walk.", "Overall, walking is the most popular way to travel.", "Đoạn Overall không ghi số."),
            ("Cars account 20 percent.", "Cars account for twenty percent.", "account for (có for)."),
            ("Fifty percent of students is walking.", "Fifty percent of the students walk.", "percent of + danh từ số nhiều → động từ số nhiều."),
            ("I think walking is the best way.", "Walking is the most popular way in the chart.", "Task 1 không nêu ý kiến cá nhân.")],
}


def theory1_html(W1, TH, on=True):
    ch = W1["chart"]; mn, mx = W1["mn"], W1["mx"]
    k = ch["kind"]; what = {"process": "sơ đồ", "map": "bản đồ"}.get(k, "biểu đồ"); tab = {"process": "diagram", "map": "map"}.get(k, "chart")
    goal = (f"Task 1 (kiểu IELTS Academic) là một <b>báo cáo ngắn</b> về {KIND_VN[k]}: giới thiệu {what}, nêu <b>đặc điểm chính</b> (Overall) "
            + ("và <b>mô tả các bước theo đúng thứ tự</b>" if k == "process" else "và <b>mô tả các thay đổi</b>" if k == "map" else "và <b>báo cáo, so sánh số liệu</b>")
            + f". Chỉ viết những gì có trong {what}: <b>không nêu ý kiến, không giải thích lý do</b>. "
            f"Viết <b>{mn}–{mx} từ</b> trong khoảng {W1['secs'] // 60} phút. Học kỹ trang này rồi mới sang tab <b>Task 1 · {tab}</b>.")
    steps = _t1_steps(ch)
    base = T1_ERR_KIND.get("pie" if k == "mixed" else k, T1_ERR)
    errs = [list(e) for e in base] + ([_err(TH["t1_err"])] if TH.get("t1_err") else [])
    secs = [
        _gsec("1 · Bốn bước làm bài", steps),
        _gsec("2 · Bố cục 4 đoạn", _t1_layout(ch), "Không viết kết luận, không viết lời chào. Overview là đoạn quan trọng nhất của Task 1."),
        _gsec(f"3 · Từ vựng về {what}", _words(_t1_chart_words(ch))),
        _gsec("4 · Từ vựng cho đề bài này", _words(TH["t1_words"])),
        _gsec("5 · Cấu trúc cần dùng", _table(["Cấu trúc", "Dùng khi", "Ví dụ"], _t1_gram(ch) + _lesson_rows(TH["t1_gram"])),
              "Dòng có ★ là ngữ pháp của bài này, dùng ngay được cho đề Task 1. Ví dụ trong bảng nói về " + ("quy trình khác, không phải sơ đồ của đề." if k == "process" else "nơi khác, không phải bản đồ của đề." if k == "map" else "người khác, không phải số liệu của đề.")),
        _gsec(f"6 · Số trong {what} này", _numbers(W1), "Số đứng đầu câu viết bằng chữ: <i>Twelve students …</i> Ở giữa câu có thể viết số: <i>… in 26 bedrooms</i>, <i>at 10 a.m.</i>"),
        _gsec("7 · Lỗi hay gặp", _table(["Tránh", "Nên dùng", "Vì sao"], errs, ["bad", "good", ""])),
        _gsec("8 · Kiểm tra trước khi nộp", _t1_check(mn, mx, ch))]
    if k in ("process", "map"):
        secs[5] = _gsec(f"6 · Từ nối và vị trí" if k == "map" else "6 · Từ nối thứ tự",
                        '<div class="kw"><span class="kw-h">🔗</span>' + "".join(f"<span>{w}</span>" for w in (
                            ["First,", "Next,", "Then,", "After that,", "Finally,", "At the next stage,", "In total,"] if k == "process" else
                            ["in the north / south", "in the east / west", "next to", "opposite", "between … and …", "in the centre", "near"])) + "</div>",
                        "Mỗi bước một câu, nối bằng các từ trên." if k == "process" else "Mỗi thay đổi một câu, luôn nói rõ vị trí.")
    return _card("w1theory", f"Task 1 · Lý thuyết: mô tả {what}", "Writing Task 1 · theory · xem lại bất cứ lúc nào",
                 "Task 1 theory · How to describe a " + ("process diagram" if k == "process" else "map" if k == "map" else "chart"), goal, secs, on)


# ---------------- Task 2 ----------------
def qkind(task):
    """Task 2 question type: opinion · prefer · views · discuss · advdis · outweigh · problem · posneg · twopart."""
    t = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", task))
    q = re.sub(r"Give reasons for your answer.*", "", t)
    if "Discuss both" in q: return "discuss"
    if "outweigh" in q: return "outweigh"
    if "advantages and disadvantages" in q: return "advdis"
    if "positive or negative development" in q: return "posneg"
    if re.search(r"What (can|could|should) be done|solutions?\b|What are the causes|What problems", q): return "problem"
    if "Do you agree or disagree" in q: return "opinion"
    if "Which do you prefer" in q: return "prefer"
    if q.count("?") >= 2: return "twopart"
    return "views"


ESSAY = {"opinion": "opinion essay", "prefer": "opinion essay", "views": "opinion essay", "discuss": "discussion essay",
         "advdis": "advantages and disadvantages essay", "outweigh": "advantages and disadvantages essay", "problem": "problem and solution essay",
         "posneg": "positive or negative development essay", "twopart": "two-part question essay"}
TAB2 = {"discuss": "discussion", "advdis": "advantages", "outweigh": "advantages", "problem": "problem &amp; solution", "posneg": "positive or negative",
        "twopart": "two questions"}
ESSAY_VN = {"opinion": "bài luận nêu quan điểm", "prefer": "bài luận nêu quan điểm", "views": "bài luận nêu quan điểm",
            "discuss": "bài luận thảo luận hai quan điểm", "advdis": "bài luận ưu điểm và nhược điểm", "outweigh": "bài luận ưu điểm và nhược điểm",
            "problem": "bài luận vấn đề và giải pháp", "posneg": "bài luận tích cực hay tiêu cực", "twopart": "bài luận trả lời hai câu hỏi"}


def tab2_name(W2):
    return TAB2.get(qkind(W2["task"]), "opinion")


def _qtype(task):
    t = re.sub("<[^>]+>", " ", task)
    k = qkind(task)
    if k == "discuss":
        return ("Discuss both these views and give your own opinion.", "Đề nêu <b>hai quan điểm</b> và yêu cầu <b>bàn về cả hai</b>, rồi nêu ý kiến của bạn. "
                "Mỗi quan điểm một đoạn (lý do + ví dụ), sau đó một đoạn nói rõ bạn ủng hộ bên nào và vì sao.")
    if k == "outweigh":
        return ("Do the advantages outweigh the disadvantages?", "Đề hỏi <b>ưu điểm có nhiều hơn / quan trọng hơn nhược điểm không</b>. "
                "Nêu ưu điểm, nêu nhược điểm, rồi kết luận rõ: ưu điểm hay nhược điểm nặng hơn.")
    if k == "advdis":
        return ("What are the advantages and disadvantages?", "Đề hỏi <b>ưu điểm và nhược điểm</b> của một việc. Viết một đoạn ưu điểm, một đoạn nhược điểm, "
                "mỗi ý có giải thích hoặc ví dụ; kết luận tóm tắt hai mặt.")
    if k == "problem":
        return ("Causes / problems and solutions", "Đề hỏi <b>nguyên nhân (hoặc vấn đề)</b> và <b>giải pháp</b>. Một đoạn nêu hai nguyên nhân / vấn đề, "
                "một đoạn nêu hai giải pháp: ai nên làm gì và kết quả ra sao.")
    if k == "posneg":
        return ("Is this a positive or negative development?", "Đề hỏi sự thay đổi này <b>tích cực hay tiêu cực</b>. Chọn rõ một bên ở mở bài, "
                "đưa lý do và ví dụ, nhắc mặt còn lại (Of course … However …) rồi kết luận.")
    if k == "twopart":
        return ("Two questions", "Đề có <b>hai câu hỏi</b>. Phải trả lời <b>cả hai</b>: mỗi câu hỏi một đoạn thân bài, có lý do và ví dụ. "
                "Mở bài trả lời ngắn cả hai câu.")
    if "Do you agree or disagree" in t:
        return ("Do you agree or disagree?", "Đề hỏi bạn <b>đồng ý hay không đồng ý</b> với một nhận định. Chọn <i>agree</i>, <i>disagree</i> hoặc "
                "<i>partly agree</i> ngay ở mở bài và giữ ý kiến đó đến hết bài.")
    if "Which do you prefer" in t:
        return ("Which do you prefer?", "Đề nêu hai lựa chọn và hỏi bạn <b>thích bên nào hơn</b>. Chọn một bên ở mở bài, đưa hai lý do, "
                "rồi nhắc ưu điểm của bên kia (Of course … However …).")
    return ("What is your opinion?", "Đề nêu <b>hai quan điểm</b>. Nhắc lại cả hai ở mở bài, rồi nói rõ bạn ủng hộ bên nào (hoặc đồng ý một phần) và vì sao.")


T2_ENDS = {  # Introduction / Conclusion rows that change with the essay type (L30+); opinion keeps the rows below
    "discuss": (("2 câu: diễn đạt lại hai quan điểm + ý kiến của bạn (ngắn).", "Some people believe that … , while others think that … . In my view, …"),
                ("Đoạn riêng: tóm tắt hai quan điểm + ý kiến của bạn. Không thêm ý mới.", "In conclusion, although … , I believe that …")),
    "advdis": (("2 câu: diễn đạt lại đề + nói bài sẽ nêu ưu điểm và nhược điểm.", "Nowadays, many people … . This essay will look at the advantages and disadvantages of …"),
               ("Đoạn riêng: nhắc lại ưu, nhược điểm và ý kiến của bạn.", "In conclusion, … has both advantages and disadvantages, but I believe that …")),
    "outweigh": (("2 câu: diễn đạt lại đề + trả lời: ưu điểm hay nhược điểm lớn hơn.", "Nowadays, … . In my opinion, the advantages of … outweigh the disadvantages."),
                 ("Đoạn riêng: nhắc lại câu trả lời (ưu điểm lớn hơn / nhược điểm lớn hơn).", "In conclusion, although … , I believe that the advantages outweigh the disadvantages.")),
    "problem": (("2 câu: diễn đạt lại vấn đề + nói bài sẽ nêu nguyên nhân / vấn đề và giải pháp.", "Nowadays, … is a common problem. This essay will explain why … and suggest some solutions."),
                ("Đoạn riêng: tóm tắt nguyên nhân / vấn đề và giải pháp chính.", "In conclusion, … . If … , this problem can become smaller.")),
    "posneg": (("2 câu: diễn đạt lại đề + trả lời: thay đổi này tích cực hay tiêu cực.", "In recent years, … . In my view, this is mainly a positive development."),
               ("Đoạn riêng: nhắc lại câu trả lời: tích cực hay tiêu cực hơn.", "In conclusion, although there are some negative effects, I believe that this is a positive development.")),
    "twopart": (("2 câu: diễn đạt lại đề + trả lời ngắn cả hai câu hỏi.", "Many people … . In my view, people … because … , but … ."),
                ("Đoạn riêng: nhắc lại hai câu trả lời bằng từ khác. Không thêm ý mới.", "In conclusion, people … because … . Nevertheless, I believe that …")),
}


def _t2_layout(parts, early, kind=None):
    info = {"Introduction": ("2 câu: diễn đạt lại đề + nêu ý kiến rõ ràng.", "Some people think that … . I agree / disagree / partly agree, because …"),
            "Body 1": ("Lý do 1 + giải thích + ví dụ của bạn.", "Firstly, … because … . For example, …"),
            "Body 2": ("Lý do 2 + giải thích + ví dụ." + (" Cuối đoạn: nhắc ý kiến ngược lại rồi trả lời." if early else ""),
                       "Secondly, … . For example, …" + (" Of course, … . However, …" if early else "")),
            "Other view": ("Nêu ý kiến ngược lại (công bằng), rồi trả lời nó.", "Of course, … . However, …"),
            "Conclusion": ("Đoạn riêng: nhắc lại ý kiến + tóm tắt hai lý do. Không thêm ý mới.", "In conclusion, I believe that … because …"),
            "View 1": ("Quan điểm thứ nhất + lý do + ví dụ.", "On the one hand, some people believe that … because … . For example, …"),
            "View 2": ("Quan điểm thứ hai + lý do + ví dụ.", "On the other hand, others think that … . For instance, …"),
            "My view": ("Ý kiến của bạn + lý do (ủng hộ bên nào, hoặc cả hai khi nào).", "In my opinion, … because …"),
            "Advantages": ("Hai ưu điểm, mỗi ý có giải thích hoặc ví dụ.", "One advantage of … is that … . Another advantage is that …"),
            "Disadvantages": ("Một–hai nhược điểm, có giải thích hoặc ví dụ.", "However, … also has disadvantages. The main problem is that …"),
            "Causes": ("Hai nguyên nhân, mỗi ý có ví dụ.", "There are two main causes of this problem. Firstly, … . Secondly, …"),
            "Problems": ("Hai vấn đề, mỗi ý có ví dụ.", "This causes two main problems. Firstly, … . Secondly, …"),
            "Solutions": ("Hai giải pháp: ai nên làm gì + kết quả.", "One solution is to … . Also, … should … , so …"),
            "Question 1": ("Trả lời câu hỏi thứ nhất: lý do + ví dụ.", "There are several reasons why … . The main reason is that …"),
            "Question 2": ("Trả lời câu hỏi thứ hai: lý do + ví dụ.", "In my opinion, … because … . For example, …"),
            "Positive": ("Mặt tích cực (bên bạn chọn) + lý do + ví dụ.", "Firstly, … is a positive change because … . For example, …"),
            "Negative": ("Mặt còn lại (công bằng), rồi trả lời nó.", "Of course, there are some negative effects. … However, …")}
    if kind in T2_ENDS: info["Introduction"], info["Conclusion"] = T2_ENDS[kind]
    rows = []
    for p in parts:
        key = next((k for k in info if p.startswith(k)), None)
        if key: rows.append([f"<b>{key}</b>", info[key][0], info[key][1]])
    return _table(["Đoạn", "Viết gì", "Khung câu"], rows)


T2_GRAM = [["<b>Some people think / believe that</b> + mệnh đề", "Mở bài: diễn đạt lại đề", "Some people think that homework is useful."],
           ["Some people … , <b>while others</b> …", "Đề có hai quan điểm", "Some people like big cities, while others prefer small towns."],
           ["<b>I agree / I disagree / I partly agree</b> (with this idea)", "Nêu ý kiến", "I partly agree with this idea."],
           ["<b>In my opinion,</b> … / <b>I believe that</b> …", "Nêu ý kiến", "In my opinion, students need some free time."],
           ["<b>Firstly,</b> … <b>Secondly,</b> …", "Mở đầu hai lý do", "Firstly, walking is free. Secondly, it is good for our health."],
           ["… <b>because</b> + mệnh đề · … , <b>so</b> + kết quả", "Giải thích lý do, kết quả", "I walk to school because it is close, so I save money."],
           ["<b>For example,</b> … · … <b>such as</b> …", "Đưa ví dụ", "For example, my brother reads every evening."],
           ["<b>Of course,</b> … <b>However,</b> …", "Ý kiến ngược lại + trả lời", "Of course, buses are fast. However, they are often full."],
           ["<b>On the one hand,</b> … <b>On the other hand,</b> …", "Hai mặt của vấn đề", "On the one hand, phones are useful. On the other hand, they waste time."],
           ["<b>In conclusion,</b> I believe that …", "Kết bài", "In conclusion, I believe that walking is the better choice."]]

T2_GRAM_KIND = {
    "discuss": [["Some people believe that … , <b>while others think that</b> …", "Mở bài: hai quan điểm", "Some people believe that cities are exciting, while others think that they are stressful."],
                ["<b>On the one hand,</b> … <b>On the other hand,</b> …", "Hai đoạn thân bài", "On the one hand, trains are fast. On the other hand, they are expensive."],
                ["<b>Those who</b> support this idea say that …", "Trình bày ý của một bên", "Those who support this idea say that uniforms save time."],
                ["<b>In my opinion,</b> … <b>because</b> …", "Ý kiến của bạn", "In my opinion, both are useful, but trains are better for long trips."]],
    "advdis": [["<b>One advantage of</b> + N / V-ing <b>is that</b> …", "Ưu điểm 1", "One advantage of living in a city is that there are many jobs."],
               ["<b>Another advantage is that</b> …", "Ưu điểm 2", "Another advantage is that public transport is easy to use."],
               ["<b>However,</b> … <b>also has some disadvantages.</b>", "Chuyển sang nhược điểm", "However, city life also has some disadvantages."],
               ["<b>The main disadvantage is that</b> …", "Nhược điểm", "The main disadvantage is that flats are expensive."],
               ["the advantages <b>outweigh</b> the disadvantages", "Bên nào nặng hơn", "In my view, the advantages outweigh the disadvantages."]],
    "problem": [["<b>One cause of this problem is</b> …", "Nguyên nhân 1", "One cause of this problem is the high price of food."],
                ["<b>This is because</b> + mệnh đề", "Giải thích nguyên nhân", "This is because many people work long hours."],
                ["<b>One solution is to</b> + V", "Giải pháp", "One solution is to build more bus lanes."],
                ["N + <b>should</b> + V", "Ai nên làm gì", "Schools should teach students how to cook."],
                ["… , <b>so</b> … / <b>As a result,</b> …", "Kết quả của giải pháp", "As a result, fewer people will drive to work."]],
    "posneg": [["<b>I believe this is a positive / negative development</b> because …", "Mở bài: chọn một bên", "I believe this is a positive development because it saves time."],
               ["<b>Firstly,</b> … <b>Secondly,</b> …", "Hai lý do", "Firstly, online shopping is fast. Secondly, it is often cheaper."],
               ["<b>Of course,</b> there are some negative effects. <b>However,</b> …", "Mặt còn lại", "Of course, some small shops close. However, new jobs appear online."]],
    "twopart": [["<b>There are several reasons why</b> + mệnh đề", "Trả lời câu hỏi Why …?", "There are several reasons why young people move to cities."],
                ["<b>The main reason is that</b> …", "Lý do chính", "The main reason is that there are more jobs."],
                ["<b>In my opinion,</b> this is … because …", "Trả lời câu hỏi thứ hai (ý kiến)", "In my opinion, this is a good change because people have more choices."]]}
T2_GRAM_KIND["outweigh"] = T2_GRAM_KIND["advdis"]
T2_GRAM_BASE = [0, 3, 5, 6, 9]  # rows of T2_GRAM kept for the other essay types

T2_ERR = [("I am agree with this idea.", "I agree with this idea.", "agree là động từ, không dùng am / is / are."),
          ("Because it is cheap.", "I like it because it is cheap.", "Mệnh đề because không đứng một mình thành câu."),
          ("In my opinion, I think that …", "In my opinion, … / I think that …", "Chỉ dùng một cụm nêu ý kiến."),
          ("People is very busy today.", "People are very busy today.", "people là số nhiều."),
          ("Everybody have a phone.", "Everybody has a phone.", "everybody / everyone đi với động từ số ít."),
          ("In conclusion, there are advantages and disadvantages.", "In conclusion, I believe that … because …", "Kết bài phải nhắc lại ý kiến của bạn.")]


def theory2_html(W2, TH, on=False):
    q, qvn = _qtype(W2["task"]); mn, mx = W2["mn"], W2["mx"]; kind = qkind(W2["task"])
    parts = [re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", r[0])).strip() for r in W2["outline"]]
    early = not any(p.startswith("Other view") for p in parts)
    if kind in T2_GRAM_KIND:
        return _theory2_kind(W2, TH, on, kind, q, qvn, parts)
    goal = (f"Task 2 là <b>bài luận nêu quan điểm</b>: trả lời đúng câu hỏi của đề, nêu rõ ý kiến ở mở bài, đưa <b>hai lý do có ví dụ</b>, "
            f"nhắc một ý kiến ngược lại (Of course … However …) và kết luận. Viết <b>{mn}–{mx} từ</b> trong khoảng {W2['secs'] // 60} phút. "
            "Học kỹ trang này rồi mới sang tab <b>Task 2 · opinion</b>.")
    task_plain = re.sub(r"(<br>\s*)?<i>Write [^<]*</i>", "", W2["task"]).strip()
    secs = [
        _gsec("1 · Dạng đề của bài này", f'<div class="thq">{task_plain}</div>', f"<b>{q}</b> · {qvn}"),
        _gsec("2 · Bốn bước làm bài", _t2_steps()),
        _gsec(f"3 · Bố cục {len(parts)} đoạn", _t2_layout(parts, early), "Mỗi đoạn một ý chính. Kết luận là đoạn riêng, không gộp với ý kiến ngược lại."),
        _gsec("4 · Từ vựng cho đề bài này", _words(TH["t2_words"])),
        _gsec("5 · Cấu trúc cần dùng", _table(["Cấu trúc", "Dùng khi", "Ví dụ"], T2_GRAM + _lesson_rows(TH["t2_gram"])),
              "Dòng có ★ là ngữ pháp của bài này, dùng ngay được trong lý do và ví dụ."),
        _gsec("6 · Lỗi hay gặp", _table(["Tránh", "Nên dùng", "Vì sao"], [list(e) for e in T2_ERR] + ([_err(TH["t2_err"])] if TH.get("t2_err") else []),
                                        ["bad", "good", ""])),
        _gsec("7 · Kiểm tra trước khi nộp", _t2_check(mn, mx))]
    return _card("w2theory", "Task 2 · Lý thuyết: bài luận nêu quan điểm", "Writing Task 2 · theory · xem lại bất cứ lúc nào",
                 "Task 2 theory · How to write an opinion essay", goal, secs, on)


GOAL2 = {"discuss": "trình bày <b>cả hai quan điểm</b> (mỗi quan điểm một đoạn có lý do và ví dụ), rồi nêu rõ <b>ý kiến của bạn</b>",
         "advdis": "trình bày <b>ưu điểm</b> và <b>nhược điểm</b>, mỗi ý có giải thích hoặc ví dụ",
         "outweigh": "trình bày <b>ưu điểm</b> và <b>nhược điểm</b>, rồi nói rõ <b>bên nào nặng hơn</b>",
         "problem": "nêu <b>hai nguyên nhân (hoặc vấn đề)</b> và <b>hai giải pháp</b> khớp với chúng",
         "posneg": "nói rõ sự thay đổi là <b>tích cực hay tiêu cực</b>, đưa hai lý do có ví dụ và nhắc mặt còn lại",
         "twopart": "trả lời <b>cả hai câu hỏi</b> của đề, mỗi câu hỏi một đoạn có lý do và ví dụ"}


def _theory2_kind(W2, TH, on, kind, q, qvn, parts):
    mn, mx = W2["mn"], W2["mx"]
    goal = (f"Task 2 của bài này là <b>{ESSAY_VN[kind]}</b> ({ESSAY[kind]}): {GOAL2[kind]}, rồi kết luận bằng một đoạn riêng. "
            f"Viết <b>{mn}–{mx} từ</b> trong khoảng {W2['secs'] // 60} phút. Học kỹ trang này rồi mới sang tab <b>Task 2 · {TAB2[kind]}</b>.")
    task_plain = re.sub(r"(<br>\s*)?<i>Write [^<]*</i>", "", W2["task"]).strip()
    gram = [T2_GRAM[i] for i in T2_GRAM_BASE] + T2_GRAM_KIND[kind] + _lesson_rows(TH["t2_gram"])
    secs = [
        _gsec("1 · Dạng đề của bài này", f'<div class="thq">{task_plain}</div>', f"<b>{q}</b> · {qvn}"),
        _gsec("2 · Bốn bước làm bài", _t2_steps(kind)),
        _gsec(f"3 · Bố cục {len(parts)} đoạn", _t2_layout(parts, False, kind), "Mỗi đoạn một ý chính. Kết luận là đoạn riêng, không thêm ý mới."),
        _gsec("4 · Từ vựng cho đề bài này", _words(TH["t2_words"])),
        _gsec("5 · Cấu trúc cần dùng", _table(["Cấu trúc", "Dùng khi", "Ví dụ"], gram), "Dòng có ★ là ngữ pháp của bài này, dùng ngay được trong lý do và ví dụ."),
        _gsec("6 · Lỗi hay gặp", _table(["Tránh", "Nên dùng", "Vì sao"], [list(e) for e in T2_ERR] + ([_err(TH["t2_err"])] if TH.get("t2_err") else []),
                                        ["bad", "good", ""])),
        _gsec("7 · Kiểm tra trước khi nộp", _t2_check(mn, mx, kind))]
    return _card("w2theory", f"Task 2 · Lý thuyết: {ESSAY_VN[kind]}", "Writing Task 2 · theory · xem lại bất cứ lúc nào",
                 f"Task 2 theory · How to write a{'n' if ESSAY[kind][0] in 'aeiou' else ''} {ESSAY[kind]}", goal, secs, on)


SUBTABS = [("w1theory", "Task 1 · theory"), ("writing1", "Task 1 · chart"), ("w2theory", "Task 2 · theory"), ("writing2", "Task 2 · opinion")]


def subtabs_for(W1, W2):
    """Writing subtabs of a lesson: Task 1 · chart / diagram / map, Task 2 · opinion / discussion / … (L30 on)."""
    import chart as CH
    return [("w1theory", "Task 1 · theory"), ("writing1", f"Task 1 · {CH.tab_name(W1.get('chart'))}"), ("w2theory", "Task 2 · theory"),
            ("writing2", f"Task 2 · {tab2_name(W2)}")]


def subtabs_html():
    b = "".join(f'<button role="tab" aria-selected="{"true" if k == 0 else "false"}" data-sub="{sid}"><span class="dot">{k + 1}</span>{lab}</button>'
                for k, (sid, lab) in enumerate(SUBTABS))
    return f'<div class="subtabs" role="tablist" data-group="writing">{b}</div>'


def check(TH, n):
    """Every lesson needs the lesson part; the builder stops if a key is missing."""
    miss = [k for k in ("t1_words", "t1_gram", "t2_words", "t2_gram") if not TH or not TH.get(k)]
    assert not miss, f"L{n}: theory data missing {miss} (TH in content_{n}.py or theory_data.py)"



# ---------------- Review L01–L14 (one theory tab per task for the three topics A / B / C) ----------------
# lesson CSS the Review page does not have (same rules as the lesson head); marked so it can be replaced
REVIEW_CSS = ("/*th-review*/.gsec+.gsec{border-top:1px solid var(--line-soft);padding-top:18px;margin-top:18px}.gsec h4{margin:0 0 10px;font-size:18px}"
              ".gt td.bad{color:var(--red);text-decoration:line-through;text-decoration-color:rgba(179,53,45,.5)}.gt td.good{color:var(--green);font-weight:600}"
              ".kw{display:flex;flex-wrap:wrap;align-items:center;gap:4px 5px;margin-top:7px}"
              ".kw span{font-family:var(--sans);font-size:12.5px;line-height:1.35;background:var(--wood-soft);border:1px solid var(--wood-border);color:var(--ink);border-radius:6px;padding:1px 7px}"
              ".kw .kw-h{background:none;border:0;padding:0 2px 0 0;font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--wood)}"
              ".thw-h{font-family:var(--sans);font-size:13px;font-weight:700;color:var(--main-dark);margin:12px 0 0}/*/th-review*/")
OLD_REVIEW_CSS = re.compile(r"/\*th-review\*/.*?/\*/th-review\*/")
REVIEW_SUBTABS = [("w1theory", "1", "Task 1 · theory"), ("w2theory", "2", "Task 2 · theory"),
                  ("wr1", "A", "Clothes &amp; appearance"), ("wr2", "B", "Eating out"), ("wr3", "C", "School &amp; studying")]


def review_subtabs_html():
    b = "".join(f'<button role="tab" aria-selected="{"true" if k == 0 else "false"}" data-sub="{sid}"><span class="dot">{dot}</span>{lab}</button>'
                for k, (sid, dot, lab) in enumerate(REVIEW_SUBTABS))
    return f'<div class="subtabs" role="tablist">{b}</div>'


def _topic_words(topics, words):
    return "".join(f'<p class="thw-h">Topic {k} · {name}</p>{_words(words[k])}' for k, name in topics)


def review_theory1(items, TR):
    """items = [(key, W1)] for topics A, B, C (task1_L01_L17.REVIEW)."""
    topics = TR["topics"]; mn, mx = items[0][1]["mn"], items[0][1]["mx"]
    goal = (f"Ba đề Task 1 của bài ôn tập là ba dạng biểu đồ khác nhau: <b>biểu đồ cột 2 nhóm</b> (Topic A), <b>bảng 3 lớp</b> (Topic B) và "
            f"<b>biểu đồ cột 1 nhóm</b> (Topic C). Cả ba đều là <b>báo cáo ngắn</b>: giới thiệu, nêu đặc điểm chính (Overall), báo cáo và so sánh số liệu; "
            f"không nêu ý kiến, không giải thích lý do. Mỗi bài <b>{mn}–{mx} từ</b>, khoảng 15 phút.")
    plan = _table(["Đề", "Dạng biểu đồ", "Overview nói gì", "Details 1", "Details 2"], TR["t1_plan"])
    chart_words = _t1_chart_words(items[0][1]["chart"]) + TR["t1_chart_words"]
    gram = _t1_gram(items[0][1]["chart"]) + _lesson_rows(TR["t1_gram"])
    nums = set()
    for _, W in items[1:]:
        ch = W["chart"]
        if ch["kind"] == "table":
            nums |= {int(x) for r in ch["rows"] for x in r[1:] if str(x).isdigit()}
        else:
            nums |= {int(v) for _, sr in ch["series"] for v in sr}
        nums |= {int(x) for x in re.findall(r"(?<![\d:.–])\d+(?![\d:.–])", ch.get("title", "") + " " + re.sub("<[^>]+>", " ", W["task"]))}
        nums |= {int(x) for x in W.get("extra", [])}
    secs = [
        _gsec("1 · Bốn bước làm bài", _t1_steps()),
        _gsec("2 · Bố cục 4 đoạn", _t1_layout(dict(kind="bar", series=[("", [])])),
              "Không viết kết luận, không viết lời chào. Overview là đoạn quan trọng nhất của Task 1."),
        _gsec("3 · Cách chia đoạn cho từng đề", plan, "Đây là gợi ý cách sắp xếp, không phải bài mẫu. Số liệu cụ thể lấy từ biểu đồ của từng đề."),
        _gsec("4 · Từ vựng về biểu đồ", _words(chart_words)),
        _gsec("5 · Từ vựng cho ba đề", _topic_words(topics, TR["t1_words"])),
        _gsec("6 · Cấu trúc cần dùng", _table(["Cấu trúc", "Dùng khi", "Ví dụ"], gram),
              "Dòng có ★ là ngữ pháp đã học ở Lesson 01–14, dùng ngay được cho ba đề. Ví dụ trong bảng nói về người khác, không phải số liệu của đề."),
        _gsec("7 · Số trong ba biểu đồ", _numbers(items[0][1], nums), "Số đứng đầu câu viết bằng chữ: <i>Twelve students …</i>"),
        _gsec("8 · Lỗi hay gặp", _table(["Tránh", "Nên dùng", "Vì sao"], [list(e) for e in T1_ERR] + [_err(e) for e in TR["t1_err"]], ["bad", "good", ""])),
        _gsec("9 · Kiểm tra trước khi nộp", _t1_check(mn, mx))]
    return _card("w1theory", "Task 1 · Lý thuyết: mô tả biểu đồ (3 đề)", "Writing Task 1 · theory · Topic A · B · C",
                 "Task 1 theory · How to describe a chart", goal, secs, True)


def review_theory2(items, TR):
    """items = [(key, W2)] with W2 = dict(task, mn, mx, secs) read from the Review page."""
    topics = dict(TR["topics"]); mn, mx, secs2 = items[0][1]["mn"], items[0][1]["mx"], items[0][1]["secs"]
    rows = []
    for k, W in items:
        q, qvn = _qtype(W["task"])
        task = re.sub(r"Give reasons for your answer.*", "", re.sub("<[^>]+>", " ", W["task"]), flags=re.S).strip()
        rows.append([f"<b>{k}</b> · {topics[k]}", task, f"<b>{q}</b><br>{qvn}"])
    goal = (f"Ba đề Task 2 của bài ôn tập đều là <b>bài luận nêu quan điểm</b>: trả lời đúng câu hỏi của đề, nêu rõ ý kiến ở mở bài, "
            f"đưa <b>hai lý do có ví dụ</b>, nhắc một ý kiến ngược lại (Of course … However …) và kết luận. Mỗi bài <b>{mn}–{mx} từ</b>, "
            f"khoảng {secs2 // 60} phút.")
    secs = [
        _gsec("1 · Ba đề và dạng đề", _table(["Topic", "Đề", "Dạng đề"], rows)),
        _gsec("2 · Bốn bước làm bài", _t2_steps()),
        _gsec("3 · Bố cục 5 đoạn", _t2_layout(["Introduction", "Body 1", "Body 2", "Other view", "Conclusion"], False),
              "Outline của mỗi đề ghi bằng tiếng Việt: Mở bài · Thân bài 1 · Thân bài 2 · Ý kiến ngược lại · Kết bài. Kết luận là đoạn riêng."),
        _gsec("4 · Từ vựng cho ba đề", _topic_words(TR["topics"], TR["t2_words"])),
        _gsec("5 · Cấu trúc cần dùng", _table(["Cấu trúc", "Dùng khi", "Ví dụ"], T2_GRAM + _lesson_rows(TR["t2_gram"])),
              "Dòng có ★ là ngữ pháp đã học ở Lesson 01–14, dùng được trong lý do và ví dụ."),
        _gsec("6 · Lỗi hay gặp", _table(["Tránh", "Nên dùng", "Vì sao"], [list(e) for e in T2_ERR] + [_err(e) for e in TR["t2_err"]], ["bad", "good", ""])),
        _gsec("7 · Kiểm tra trước khi nộp", _t2_check(mn, mx))]
    return _card("w2theory", "Task 2 · Lý thuyết: bài luận nêu quan điểm (3 đề)", "Writing Task 2 · theory · Topic A · B · C",
                 "Task 2 theory · How to write an opinion essay", goal, secs, False)
