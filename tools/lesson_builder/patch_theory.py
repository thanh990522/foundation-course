# -*- coding: utf-8 -*-
"""Write the Writing theory sub-tabs (theory.py, data: theory_data.py) into Lesson01–Lesson17:
Task 1 · theory → Task 1 · chart → Task 2 · theory → Task 2 · opinion, with Task 1 · theory open first.
Task 1 data come from task1_L01_L17.py, Task 2 data (task, outline, words, time) are read from the page itself.
L18+ get the same HTML from build_lesson.py. Safe to run again (old theory tabs and CSS are replaced).
usage: python3 tools/lesson_builder/patch_theory.py [1 2 … 17 review]   (default: all)
"review" = Review_L01-L14.html: Task 1 · theory and Task 2 · theory before the topics A / B / C (data: REVIEW_TH).
Also run it on 14 before rebuilding L18+: build_lesson.py copies the head (with the theory CSS) from Lesson14."""
import re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import theory as TY
from theory_data import TH, REVIEW_TH
from task1_L01_L17 import W1, REVIEW

REPO = HERE.parents[1]
OLD_SUB = re.compile(r'<div class="sub( on)?" id="s-w[12]theory">.*?</article></div>', re.S)


def page_w2(s):
    """Task 2 data as the page shows them."""
    a = s.index('<div class="sub" id="s-writing2">'); b = s.index("</section>", a); seg = s[a:b]
    task = re.search(r'<div class="ibox"><span class="ihead">TASK</span>(.*?)</div>', seg, re.S).group(1)
    tb = seg[seg.index("<tbody>"):seg.index("</tbody>")]
    parts = [(p,) for p in re.findall(r"<tr><td><b>(.*?)</b>", tb)]
    mn, mx = map(int, re.search(r"Write (\d+)–(\d+) words", task).groups())
    secs = int(re.search(r'<span class="timer" data-secs="(\d+)"', seg).group(1))
    return dict(task=task, outline=parts, mn=mn, mx=mx, secs=secs)


def lesson(n):
    f = next((REPO / "lessons").glob(f"Lesson{n:02d}_*.html"))
    s = f.read_text(encoding="utf-8")
    TY.check(TH.get(n), n)
    s = OLD_SUB.sub("", s)
    s = re.sub(r'<div class="subtabs" role="tablist" data-group="writing">.*?</div>', TY.subtabs_html(), s, count=1)
    s = s.replace('<div class="sub on" id="s-writing1">', '<div class="sub" id="s-writing1">', 1)
    w2 = page_w2(s)
    s = s.replace('<div class="sub" id="s-writing1">', TY.theory1_html(W1[n], TH[n], on=True) + '<div class="sub" id="s-writing1">', 1)
    s = s.replace('<div class="sub" id="s-writing2">', TY.theory2_html(w2, TH[n]) + '<div class="sub" id="s-writing2">', 1)
    s = TY.OLD_CSS.sub("", s)
    i = s.index(".kw{display:flex"); j = s.index("\n", i)
    s = s[:j] + TY.CSS + s[j:]
    f.write_text(s, encoding="utf-8")
    print(f.name, "ok", f"(Task 2: {len(w2['outline'])} parts, {w2['mn']}–{w2['mx']} words)")


def review():
    f = REPO / "lessons/Review_L01-L14.html"
    s = f.read_text(encoding="utf-8")
    s = OLD_SUB.sub("", s)
    a = s.index('<section class="panel" id="p-writing">'); b = s.index("</section>", a)
    seg = s[a:b]
    seg = re.sub(r'<div class="subtabs" role="tablist">.*?</div>', TY.review_subtabs_html(), seg, count=1)
    seg = seg.replace('<div class="sub on" id="s-wr1">', '<div class="sub" id="s-wr1">', 1)
    w2 = []
    for key, sid in zip("ABC", ("wr1", "wr2", "wr3")):
        x = seg.index(f'id="s-{sid}"'); y = seg.find('<div class="sub', x + 5); y = len(seg) if y < 0 else y
        card = seg[seg.index('<p class="strand">Writing Task 2', x, y):y]
        task = re.search(r'<span class="ihead">TASK</span>(.*?)</div>', card, re.S).group(1)
        mn, mx = map(int, re.search(r"Write (\d+)–(\d+) words", task).groups())
        w2.append((key, dict(task=task, mn=mn, mx=mx, secs=int(re.search(r'data-secs="(\d+)"', card).group(1)))))
    th = TY.review_theory1([(k, REVIEW[k]) for k in "ABC"], REVIEW_TH) + TY.review_theory2(w2, REVIEW_TH)
    seg = seg.replace('<div class="sub" id="s-wr1">', th + '<div class="sub" id="s-wr1">', 1)
    seg = re.sub(r'(<span class="tag">)(?:Task 1 &amp; Task 2 theory \+ )?(3 topics · )', r"\1Task 1 &amp; Task 2 theory + \2", seg, count=1)
    s = s[:a] + seg + s[b:]
    s = TY.OLD_CSS.sub("", s); s = TY.OLD_REVIEW_CSS.sub("", s)
    i = s.index("details.model .answer p{margin:0 0 8px}"); j = s.index("\n", i)
    s = s[:j] + TY.REVIEW_CSS + TY.CSS + s[j:]
    f.write_text(s, encoding="utf-8")
    print(f.name, "ok", [(k, w["mn"], w["mx"], w["secs"]) for k, w in w2])


if __name__ == "__main__":
    for x in sys.argv[1:] or [str(n) for n in range(1, 18)] + ["review"]:
        review() if x == "review" else lesson(int(x))
