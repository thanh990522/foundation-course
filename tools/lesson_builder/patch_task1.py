# -*- coding: utf-8 -*-
"""Write the chart Writing Task 1 (data: task1_L01_L17.py) into Lesson01–Lesson17 and the Review page, and put the
chart CSS (chart.CSS) in each page head. L18+ get the same HTML from build_lesson.py.
usage: python3 tools/lesson_builder/patch_task1.py [1 2 … 17 review test]   (default: all)
"test" = Writing Task 1 of lessons/Writing_Speaking_Test_L01-L14.html (task + chart only, no model on the page)."""
import re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import chart as CH
from task1_L01_L17 import W1, REVIEW, TEST

REPO = HERE.parents[1]
OLD_CSS = re.compile(r"\.ch\{position:relative.*?\.ch-tbl tbody th\{font-weight:600\}(@media\(max-width:600px\)\{\.ch\{padding.*?white-space:nowrap\}\})?")  # one line only (no re.S)


def add_css(s, anchor):
    s = OLD_CSS.sub("", s)
    i = s.index(anchor); j = s.index("\n", i)
    return s[:j] + CH.CSS + s[j:]


def lesson(n):
    f = next((REPO / "lessons").glob(f"Lesson{n:02d}_*.html"))
    s = f.read_text(encoding="utf-8")
    a = re.search(r'<div class="sub( on)?" id="s-writing1">', s).start(); b = s.index('<div class="sub" id="s-writing2"', a)
    assert 'id="w1"' in s[a:b], f"L{n}: no w1 box"
    on = 'id="s-w1theory"' not in s  # with the theory tabs (patch_theory.py) Task 1 · theory is the open sub-tab
    b2 = s.index('<div class="sub" id="s-w2theory"', a) if 'id="s-w2theory"' in s[a:b] else b
    s = s[:a] + CH.writing_html("writing1", W1[n], "w1", "Task 1 · chart", on) + s[b2:]
    s = re.sub(r'(<section class="panel" id="p-writing"><div class="wrap"><div class="unit-head"><h2>Writing</h2><span class="tag">)[^<]*(</span>)',
               lambda m: m.group(1) + CH.PANEL_TAG + m.group(2), s, count=1)
    s = re.sub(r'(data-sub="writing1"><span class="dot">\d</span>)Task 1 · [a-z]+', r"\1Task 1 · chart", s, count=1)
    s = add_css(s, ".kw{display:flex")
    f.write_text(s, encoding="utf-8")
    print(f.name, "ok")


def review():
    f = REPO / "lessons/Review_L01-L14.html"
    s = f.read_text(encoding="utf-8")
    starts = [m.start() for m in re.finditer(r'<article class="card"><p class="strand">Writing Task 1 · (?!theory)', s)]
    assert len(starts) == 3, starts
    for key, a in reversed(list(zip("ABC", starts))):
        b = s.index("</article>", a) + len("</article>")
        W = REVIEW[key]; ch = W["chart"]; wid = f"w{key}1"
        rows = "".join(f"<tr><td><b>{p}</b></td><td>{t}</td></tr>" for p, t in W["outline"])
        model = "".join(f"<p>{p}</p>" for p in W["model"])
        new = (f'<article class="card"><p class="strand">Writing Task 1 · {CH.KIND[ch["kind"]]} · about 15 minutes</p><h3>{W["h"]}</h3>'
               f'<div class="ibox"><span class="ihead">TASK</span>{W["task"]}</div>{CH.chart_html(ch, "ch-" + wid)}{CH.JS}'
               '<h3 class="sec">1 · Suggested outline</h3><div class="table-scroll"><table class="gt otab"><thead><tr><th>Phần</th><th>Nội dung gợi ý</th></tr></thead>'
               f'<tbody>{rows}</tbody></table></div><h3 class="sec">2 · Write</h3><span class="timer" data-secs="900">⏱ <span>writing</span><output>15:00</output>'
               '<button type="button" data-start>▶ Start</button><button type="button" data-stop>Reset</button></span>'
               f'<textarea class="essay" id="{wid}" data-min="{W["mn"]}" data-max="{W["mx"]}" placeholder="Write your report here."></textarea>'
               f'<div class="actions"><output>0 words</output><button class="download" type="button" data-target="{wid}">Download .txt</button></div>'
               f'<h3 class="sec">3 · Feedback</h3><textarea class="notes" id="{wid}-fb" placeholder="Feedback: one strong sentence ✔ · one to improve ✎ · one new word ➕"></textarea>'
               f'<details class="model"><summary>📄 Bài mẫu · Model answer (mở sau khi viết xong)</summary><div class="answer">{model}</div></details></article>')
        assert f'id="{wid}"' in s[a:b], key
        s = s[:a] + new + s[b:]
    s = s.replace("3 topics · Task 1 letter (80–100 words) + Task 2 opinion (150–180 words) for each topic",
                  "3 topics · Task 1 chart (80–100 words) + Task 2 opinion (150–180 words) for each topic")
    s = add_css(s, "details.model .answer p{margin:0 0 8px}")
    f.write_text(s, encoding="utf-8")
    print(f.name, "ok")


def test():
    f = REPO / "lessons/Writing_Speaking_Test_L01-L14.html"
    s = f.read_text(encoding="utf-8")
    a = s.index('<div class="task"><span class="lbl">TASK 1</span>'); b = s.index('<div class="write" data-write="w1', a)
    new = (f'<div class="task"><span class="lbl">TASK 1</span>\n<p>{TEST["intro"]}</p>\n<p>{CH.TASK_EN}</p>\n'
           f'{CH.chart_html(TEST["chart"], "ch-test1")}{CH.JS}\n<p class="limit">Write {TEST["mn"]}–{TEST["mx"]} words.</p>\n</div>\n')
    s = s[:a] + new + s[b:]
    s = re.sub(r'<span class="meta">[A-Za-z]+ · about 15 minutes · 80–100 words</span>', '<span class="meta">Chart · about 15 minutes · 80–100 words</span>', s, count=1)
    # new storage slot, so an old letter draft does not appear in the chart task
    s = s.replace('<div class="write" data-write="w1" ', '<div class="write" data-write="w1chart" ')
    s = s.replace('id === "w1" ?', 'id.slice(0, 2) === "w1" ?')
    s = s.replace('<textarea aria-label="Your letter to Tom" placeholder="Dear Tom,"></textarea>', '<textarea aria-label="Your chart report" placeholder="Write your report here."></textarea>')
    if "--ink-soft:" not in s:  # chart.CSS uses the lesson ink / line tokens
        s = s.replace(":root{--ink:#1e2a3a;--soft:#56627a;", ":root{--ink:#1e2a3a;--soft:#56627a;--ink-soft:#56627a;--line-soft:#eceff5;", 1)
    s = add_css(s, "footer{max-width:1180px;")
    f.write_text(s, encoding="utf-8")
    print(f.name, "ok")


if __name__ == "__main__":
    args = sys.argv[1:] or [str(n) for n in range(1, 18)] + ["review", "test"]
    for x in args:
        review() if x == "review" else test() if x == "test" else lesson(int(x))
