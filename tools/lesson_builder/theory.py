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


def _t1_steps():
    return _checklist(["<b>Bước 1 · Đọc đề và biểu đồ:</b> tiêu đề, đơn vị (Number of …), có mấy mục, mấy nhóm màu, mốc thời gian.",
                       "<b>Bước 2 · Tìm điểm chính:</b> mục lớn nhất, nhỏ nhất, hoặc xu hướng tăng / giảm → đoạn Overview.",
                       "<b>Bước 3 · Chia số liệu làm 2 phần</b> (lớn / nhỏ, nhóm 1 / nhóm 2, trước / sau) → Details 1 và Details 2.",
                       "<b>Bước 4 · Viết 4 đoạn</b> theo bố cục bên dưới, rồi soát lại số liệu và số từ."])


def _t1_check(mn, mx):
    return _checklist(["Có đủ 4 đoạn: Introduction · Overview · Details 1 · Details 2.",
                       "Câu giới thiệu dùng từ của mình, không chép nguyên tiêu đề.",
                       "Đoạn Overall nêu điểm chính và không có số.",
                       "Mọi con số đều đúng với biểu đồ; số đầu câu viết bằng chữ.",
                       "Không có ý kiến cá nhân, không có lý do ngoài biểu đồ.",
                       f"Bài dài {mn}–{mx} từ."])


def _t2_steps():
    return _checklist(["<b>Bước 1 · Gạch chân</b> chủ đề và câu hỏi của đề.",
                       "<b>Bước 2 · Chọn ý kiến</b> (agree / disagree / partly agree, hoặc chọn một bên).",
                       "<b>Bước 3 · Tìm 2 lý do</b>, mỗi lý do có một ví dụ thật từ cuộc sống của bạn.",
                       "<b>Bước 4 · Nghĩ 1 ý kiến ngược lại</b> và câu trả lời cho nó, rồi viết theo bố cục."])


def _t2_check(mn, mx):
    return _checklist(["Mở bài có ý kiến rõ ràng (agree / disagree / partly agree, hoặc chọn một bên).",
                       "Mỗi đoạn thân bài có một lý do và một ví dụ.",
                       "Có ý kiến ngược lại với Of course … However …",
                       "Kết bài là đoạn riêng, bắt đầu bằng In conclusion, …",
                       "Dùng từ vựng và cấu trúc của bài; soát động từ số ít / số nhiều.",
                       f"Bài dài {mn}–{mx} từ."])


# ---------------- Task 1 ----------------
KIND_VN = {"bar": "biểu đồ cột (bar chart)", "line": "biểu đồ đường (line graph)", "table": "bảng số liệu (table)"}
NOUN = {"bar": "The bar chart", "line": "The line graph", "table": "The table"}


def _groups(ch):
    if ch["kind"] == "table":
        return len([c for c in ch["cols"][1:] if c.lower() != "total"])
    return len(ch["series"])


def _t1_layout(ch):
    k, two, noun = ch["kind"], _groups(ch) > 1, NOUN[ch["kind"]]
    intro = f"{noun} shows + cụm danh từ. · {noun} shows how many / what / where …"
    if k == "line" and two:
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


def _t1_chart_words(ch):
    k, two = ch["kind"], _groups(ch) > 1
    w = {"bar": [("bar chart", "biểu đồ cột")], "line": [("line graph", "biểu đồ đường")], "table": [("table", "bảng số liệu")]}[k]
    w += [("show", "cho thấy, thể hiện"), ("the number of + N số nhiều", "số lượng …"), ("survey", "cuộc khảo sát"), ("overall", "nhìn chung"),
          ("popular / common", "phổ biến"), ("the most … / the least …", "… nhất / ít … nhất"), ("only / just", "chỉ"),
          ("together", "cộng lại"), ("half (of)", "một nửa"), ("almost / more than", "gần / hơn")]
    if k == "line":
        w += [("go up – went up", "tăng"), ("go down – went down", "giảm"), ("rise – rose / fall – fell", "tăng / giảm"),
              ("stay at – stayed at", "giữ nguyên ở mức"), ("from … to …", "từ … đến …"), ("the busiest time / the highest point", "lúc đông nhất / điểm cao nhất")]
    if two:
        w += [("group", "nhóm"), ("in contrast", "ngược lại"), ("both", "cả hai")]
    if k != "line":
        w += [("the same number of", "cùng số lượng")]
    return w


def _t1_gram(ch):
    k, two, noun = ch["kind"], _groups(ch) > 1, NOUN[ch["kind"]]
    rows = [[f"<b>{noun} shows</b> + N / how many + N + V", "Câu giới thiệu", f"{noun} shows the favourite fruits of 20 students."]]
    if k == "line":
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
    if ch["kind"] == "table":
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


def theory1_html(W1, TH, on=True):
    ch = W1["chart"]; mn, mx = W1["mn"], W1["mx"]
    goal = (f"Task 1 (kiểu IELTS Academic) là một <b>báo cáo ngắn</b> về {KIND_VN[ch['kind']]}: giới thiệu biểu đồ, nêu <b>đặc điểm chính</b> (Overall) "
            f"và <b>báo cáo, so sánh số liệu</b>. Chỉ viết những gì có trong biểu đồ: <b>không nêu ý kiến, không giải thích lý do</b>. "
            f"Viết <b>{mn}–{mx} từ</b> trong khoảng {W1['secs'] // 60} phút. Học kỹ trang này rồi mới sang tab <b>Task 1 · chart</b>.")
    steps = _t1_steps()
    errs = [list(e) for e in T1_ERR] + ([_err(TH["t1_err"])] if TH.get("t1_err") else [])
    secs = [
        _gsec("1 · Bốn bước làm bài", steps),
        _gsec("2 · Bố cục 4 đoạn", _t1_layout(ch), "Không viết kết luận, không viết lời chào. Overview là đoạn quan trọng nhất của Task 1."),
        _gsec("3 · Từ vựng về biểu đồ", _words(_t1_chart_words(ch))),
        _gsec("4 · Từ vựng cho đề bài này", _words(TH["t1_words"])),
        _gsec("5 · Cấu trúc cần dùng", _table(["Cấu trúc", "Dùng khi", "Ví dụ"], _t1_gram(ch) + _lesson_rows(TH["t1_gram"])),
              "Dòng có ★ là ngữ pháp của bài này, dùng ngay được cho đề Task 1. Ví dụ trong bảng nói về người khác, không phải số liệu của đề."),
        _gsec("6 · Số trong biểu đồ này", _numbers(W1), "Số đứng đầu câu viết bằng chữ: <i>Twelve students …</i> Ở giữa câu có thể viết số: <i>… in 26 bedrooms</i>, <i>at 10 a.m.</i>"),
        _gsec("7 · Lỗi hay gặp", _table(["Tránh", "Nên dùng", "Vì sao"], errs, ["bad", "good", ""])),
        _gsec("8 · Kiểm tra trước khi nộp", _t1_check(mn, mx))]
    return _card("w1theory", "Task 1 · Lý thuyết: mô tả biểu đồ", "Writing Task 1 · theory · xem lại bất cứ lúc nào",
                 "Task 1 theory · How to describe a chart", goal, secs, on)


# ---------------- Task 2 ----------------
def _qtype(task):
    t = re.sub("<[^>]+>", " ", task)
    if "Do you agree or disagree" in t:
        return ("Do you agree or disagree?", "Đề hỏi bạn <b>đồng ý hay không đồng ý</b> với một nhận định. Chọn <i>agree</i>, <i>disagree</i> hoặc "
                "<i>partly agree</i> ngay ở mở bài và giữ ý kiến đó đến hết bài.")
    if "Which do you prefer" in t:
        return ("Which do you prefer?", "Đề nêu hai lựa chọn và hỏi bạn <b>thích bên nào hơn</b>. Chọn một bên ở mở bài, đưa hai lý do, "
                "rồi nhắc ưu điểm của bên kia (Of course … However …).")
    return ("What is your opinion?", "Đề nêu <b>hai quan điểm</b>. Nhắc lại cả hai ở mở bài, rồi nói rõ bạn ủng hộ bên nào (hoặc đồng ý một phần) và vì sao.")


def _t2_layout(parts, early):
    info = {"Introduction": ("2 câu: diễn đạt lại đề + nêu ý kiến rõ ràng.", "Some people think that … . I agree / disagree / partly agree, because …"),
            "Body 1": ("Lý do 1 + giải thích + ví dụ của bạn.", "Firstly, … because … . For example, …"),
            "Body 2": ("Lý do 2 + giải thích + ví dụ." + (" Cuối đoạn: nhắc ý kiến ngược lại rồi trả lời." if early else ""),
                       "Secondly, … . For example, …" + (" Of course, … . However, …" if early else "")),
            "Other view": ("Nêu ý kiến ngược lại (công bằng), rồi trả lời nó.", "Of course, … . However, …"),
            "Conclusion": ("Đoạn riêng: nhắc lại ý kiến + tóm tắt hai lý do. Không thêm ý mới.", "In conclusion, I believe that … because …")}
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

T2_ERR = [("I am agree with this idea.", "I agree with this idea.", "agree là động từ, không dùng am / is / are."),
          ("Because it is cheap.", "I like it because it is cheap.", "Mệnh đề because không đứng một mình thành câu."),
          ("In my opinion, I think that …", "In my opinion, … / I think that …", "Chỉ dùng một cụm nêu ý kiến."),
          ("People is very busy today.", "People are very busy today.", "people là số nhiều."),
          ("Everybody have a phone.", "Everybody has a phone.", "everybody / everyone đi với động từ số ít."),
          ("In conclusion, there are advantages and disadvantages.", "In conclusion, I believe that … because …", "Kết bài phải nhắc lại ý kiến của bạn.")]


def theory2_html(W2, TH, on=False):
    q, qvn = _qtype(W2["task"]); mn, mx = W2["mn"], W2["mx"]
    parts = [re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", r[0])).strip() for r in W2["outline"]]
    early = not any(p.startswith("Other view") for p in parts)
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


SUBTABS = [("w1theory", "Task 1 · theory"), ("writing1", "Task 1 · chart"), ("w2theory", "Task 2 · theory"), ("writing2", "Task 2 · opinion")]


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
