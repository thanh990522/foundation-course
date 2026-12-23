# -*- coding: utf-8 -*-
"""IELTS question types for Listening and Reading (teacher 23/12/2026: "cover hết các dạng của IELTS", L30 on).

A content file (L30+) can give question *blocks* instead of the fixed L14–L29 layout:
  LIS1['blocks']  Listening Part 1 · typed blocks, 10 questions in all
  LIS2['blocks']  Listening Part 2 · choice blocks, 7 questions in all
  R1_BLOCKS       Passage 1 · TFNG (6, includes syllabus R4) + one typed block (6, includes R2, R3)
  R2_BLOCKS       Passage 2 · choice blocks, 10 questions
  R3_BLOCKS       Passage 3 · choice blocks, 9 questions
Totals stay 46 typed boxes + 50 choice questions in a lesson (Listening 10 + 7, Reading 6 typed + 25 choice).

Typed blocks (one input per question, page class .question):
  notes    dict(type, title, example=(text, ans)?, sections=[(head, [(pre, post, ans)])])          note completion
  form     dict(type, title, example=(label, ans)?, rows=[(label, pre, post, ans)])                  form completion
  table    dict(type, title, head=[...], rows=[[cell, ...]]), gap cell = ('gap', pre, post, ans)     table completion
           (a cell can also be a list of gap tuples / texts; keep to 3 columns so that the table fits a phone)
  flow     dict(type, title, steps=[text | (pre, post, ans)])                                       flow-chart completion
  sentence dict(type, items=[(pre, post, ans, model?, code?)])                                      sentence completion
  short    dict(type, items=[(question, ans, model?, code?)])                                       short-answer questions
  summary  dict(type, title, text with {1} {2} …, answers=[ans, …])                                 summary completion (from the passage / audio)
  diagram  dict(type, title, fig=HTML with {1} {2} … labels, items=[(pre, post, ans)])             diagram label completion
Choice blocks (one .mcq per question; options are fixed letters):
  tfng / ynng dict(type, items=[(statement, answer, why?)])                                        identifying information / writer's views
  mcq      dict(type, items=[(question, [options], index, why?)])                                   multiple choice, one answer
  two      dict(type, q, opts=[5 options], ans=(i, j), why?)                                        multiple choice, choose TWO (= 2 questions)
  matchinfo dict(type, letters='ABCDE', items=[(text, letter)], any=False)                          matching information (paragraphs)
  headings dict(type, headings=[text, …], example=(letter, index)?, items=[(paragraph letter, index)]) matching headings (i, ii, …)
  features dict(type, title, list=[(letter, name)], items=[(statement, letter)], any=True)           matching features / Listening matching
  endings  dict(type, endings=[(letter, text)], items=[(stem, letter)])                              matching sentence endings
  wordsum  dict(type, title, words=[(letter, word)], text with {1} …, key=[letter, …])              summary completion with a word list
  map      dict(type, title, fig=HTML, letters='ABCDEFGH', items=[(place, letter)], what='map')     plan / map labelling (Listening; what='plan')
Options: typed blocks take limit='ONE WORD AND/OR A NUMBER' (rubric word limit; every accepted answer must fit it).
  features in Reading takes who='place', whos='places' (rubric wording); in Listening ask='What does the speaker say about …?'.
"""
import html

E = lambda s: html.escape(str(s), quote=True)
ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"]
LET = "ABCDEFGHIJ"
TYPED = {"notes", "form", "table", "flow", "sentence", "short", "summary", "diagram"}
NAME = {"notes": "Note completion", "form": "Form completion", "table": "Table completion", "flow": "Flow-chart completion",
        "sentence": "Sentence completion", "short": "Short-answer questions", "summary": "Summary completion", "diagram": "Diagram label completion",
        "tfng": "True / False / Not Given", "ynng": "Yes / No / Not Given", "mcq": "Multiple choice", "two": "Multiple choice · choose TWO",
        "matchinfo": "Matching information", "headings": "Matching headings", "features": "Matching features", "endings": "Matching sentence endings",
        "wordsum": "Summary completion (word list)", "map": "Plan / map labelling"}
# Vietnamese name of each type, for the coverage table in ROADMAP.md and the report
NAME_VI = {"notes": "điền ghi chú", "form": "điền phiếu", "table": "điền bảng", "flow": "điền sơ đồ quy trình", "sentence": "hoàn thành câu",
           "short": "trả lời ngắn", "summary": "điền tóm tắt", "diagram": "điền nhãn sơ đồ", "tfng": "True/False/Not Given",
           "ynng": "Yes/No/Not Given", "mcq": "trắc nghiệm 1 đáp án", "two": "trắc nghiệm chọn 2", "matchinfo": "nối thông tin với đoạn",
           "headings": "nối tiêu đề đoạn", "features": "nối đặc điểm", "endings": "nối vế câu", "wordsum": "tóm tắt chọn từ", "map": "điền nhãn bản đồ"}

TFNG_BOX = ('Do the following statements agree with the information in the passage? Choose<br><b class="lim">TRUE</b> if the statement agrees with the '
            'information<br><b class="lim">FALSE</b> if the statement contradicts the information<br><b class="lim">NOT GIVEN</b> if there is no information on this')
YNNG_BOX = ('Do the following statements agree with the views of the writer? Choose<br><b class="lim">YES</b> if the statement agrees with the views of the '
            'writer<br><b class="lim">NO</b> if the statement contradicts the views of the writer<br><b class="lim">NOT GIVEN</b> if it is impossible to say '
            'what the writer thinks about this')


def _gap_cells(b):
    """Every gap tuple of a table block, in reading order (a cell = text, one gap tuple or a list of them)."""
    return [g for row in b["rows"] for c in row for g in (c if isinstance(c, list) else [c]) if isinstance(g, tuple) and g[0] == "gap"]


def count(b):
    t = b["type"]
    if t == "notes": return sum(len(s[1]) for s in b["sections"])
    if t == "form": return len(b["rows"])
    if t == "table": return len(_gap_cells(b))
    if t == "flow": return sum(1 for s in b["steps"] if isinstance(s, tuple))
    if t in ("summary",): return len(b["answers"])
    if t == "wordsum": return len(b["key"])
    if t == "two": return 2
    return len(b["items"])


def typed(b):
    return b["type"] in TYPED


def _lim(b, ctx, default):
    w = b.get("limit", default)
    return f'<b class="lim">{w}</b>'


def instruction(b, ctx, a, z):
    """IELTS-style rubric for questions a–z (ctx = 'listening' or 'reading')."""
    t, R = b["type"], ctx == "reading"
    one_num = "ONE WORD AND/OR A NUMBER"
    pick = (lambda w: f"Choose {_lim(b, ctx, w)} from the passage for each answer.") if R else (lambda w: f"Write {_lim(b, ctx, w)} for each answer.")
    if t == "notes": return f"Complete the notes below. {pick('ONE WORD ONLY' if R else one_num)}"
    if t == "form": return f"Complete the form below. {pick(one_num)}"
    if t == "table": return f"Complete the table below. {pick('ONE WORD ONLY' if R else one_num)}"
    if t == "flow": return f"Complete the flow-chart below. {pick('ONE WORD ONLY' if R else one_num)}"
    if t == "sentence": return f"Complete the sentences below. {pick('NO MORE THAN TWO WORDS')}"
    if t == "short": return f"Answer the questions below. {pick('NO MORE THAN THREE WORDS' if R else 'NO MORE THAN THREE WORDS AND/OR A NUMBER')}"
    if t == "summary": return f"Complete the summary below. {pick('ONE WORD ONLY')}"
    if t == "diagram": return f"Label the diagram below. {pick('ONE WORD ONLY')}"
    if t == "tfng": return TFNG_BOX
    if t == "ynng": return YNNG_BOX
    if t == "mcq":
        n = len(b["items"][0][1])
        return "Choose the correct letter, " + ('<b class="lim">A, B or C</b>.' if n == 3 else '<b class="lim">A, B, C or D</b>.')
    if t == "two": return f'Choose <b class="lim">TWO</b> letters, <b class="lim">A–{LET[len(b["opts"]) - 1]}</b>.'
    if t == "matchinfo":
        L = b.get("letters", "ABCDE")
        return (f'The passage has {len(L)} paragraphs, <b class="lim">{L[0]}–{L[-1]}</b>. Which paragraph contains the following information?'
                + ('<br><i>NB</i> You may use any letter more than once.' if b.get("any") else ""))
    if t == "headings":
        L = b.get("letters", "ABCDE")
        return (f'The passage has {len(L)} paragraphs, <b class="lim">{L[0]}–{L[-1]}</b>. Choose the correct heading for each paragraph from the list of '
                f'headings below. There are more headings than paragraphs.')
    if t == "features":
        last = b["list"][-1][0]
        who = b.get("who", "person")
        if R:
            return (f'Look at the following statements (Questions {a}–{z}) and the list of {b.get("whos", who + "s")} below. Match each statement with the correct '
                    f'{who}, <b class="lim">A–{last}</b>.' + ('<br><i>NB</i> You may use any letter more than once.' if b.get("any", True) else ""))
        return (f'{b.get("ask", "What does the speaker say about each of the following?")} Choose the correct letter, <b class="lim">A–{last}</b>, '
                f'for each question.' + ('<br><i>NB</i> You may use any letter more than once.' if b.get("any") else ""))
    if t == "endings":
        return f'Complete each sentence with the correct ending, <b class="lim">A–{b["endings"][-1][0]}</b>, below. There are more endings than you need.'
    if t == "wordsum": return f'Complete the summary using the list of words, <b class="lim">A–{b["words"][-1][0]}</b>, below.'
    if t == "map": return f'Label the {b.get("what", "map")} below. Choose the correct letter, <b class="lim">{b["letters"][0]}–{b["letters"][-1]}</b>, for each place.'
    raise ValueError(t)


def _letters(items, w=34, cols=False):
    st = "list-style:none;margin:6px 0 0;padding:0;font-family:var(--sans);font-size:14.5px" + (";columns:2" if cols else "")
    return f'<ul class="hlist" style="{st}">' + "".join(
        f'<li><b style="display:inline-block;min-width:{w}px;color:var(--wood)">{l}</b>{E(t)}</li>' for l, t in items) + "</ul>"


def _gaps(text, start, fmt):
    for k in range(40, 0, -1):
        text = text.replace("{%d}" % k, fmt(start + k - 1))
    return text


def render(H, b, start, ctx):
    """HTML of the questions of block b, numbered from start (no card, no rubric)."""
    t = b["type"]; n = start; out = ""
    if t == "notes":
        out = f'<div class="form-sheet notes-form"><h4>{E(b["title"])}</h4>'
        if b.get("example"): out += f'<p class="ex"><i>Example:</i> {E(b["example"][0])} &nbsp;<b>{E(b["example"][1])}</b></p>'
        for head, items in b["sections"]:
            out += f"<h5>{E(head)}</h5>"
            for pre, post, a in items:
                out += H.inline_q(n, E(pre), E(post), a, a.split("|")[0]); n += 1
        return out + "</div>"
    if t == "form":
        out = f'<div class="form-sheet notes-form qform"><h4>{E(b["title"])}</h4>'
        if b.get("example"): out += f'<p class="ex"><i>Example:</i> <span class="fl">{E(b["example"][0].rstrip(": "))}:</span> <b>{E(b["example"][1])}</b></p>'
        for lab, pre, post, a in b["rows"]:
            out += H.inline_q(n, f'<span class="fl">{E(lab.rstrip(": "))}:</span> {E(pre)}', E(post), a, a.split("|")[0]); n += 1
        return out + "</div>"
    if t == "table":
        th = "".join(f'<th scope="col">{E(h)}</th>' for h in b["head"])
        body = ""
        for r in b["rows"]:
            body += "<tr>"
            for j, c in enumerate(r):
                cell = ""
                for g in (c if isinstance(c, list) else [c]):
                    if isinstance(g, tuple) and g[0] == "gap":
                        _, pre, post, a = g
                        cell += H.inline_q(n, E(pre), E(post), a, a.split("|")[0]); n += 1
                    else:
                        cell += f"<p>{E(g)}</p>" if isinstance(c, list) else E(g)
                body += (f'<th scope="row">{cell}</th>' if j == 0 else f"<td>{cell}</td>")
            body += "</tr>"
        cap = f'<h4>{E(b["title"])}</h4>' if b.get("title") else ""
        return f'<div class="qtable">{cap}<div class="table-scroll"><table class="tqt"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div></div>'
    if t == "flow":
        cap = f'<h4>{E(b["title"])}</h4>' if b.get("title") else ""
        steps = []
        for s in b["steps"]:
            if isinstance(s, tuple):
                pre, post, a = s
                steps.append(f'<div class="fstep">{H.inline_q(n, E(pre), E(post), a, a.split("|")[0])}</div>'); n += 1
            else:
                steps.append(f'<div class="fstep"><p>{E(s)}</p></div>')
        return f'<div class="qflow">{cap}' + '<div class="farr" aria-hidden="true">↓</div>'.join(steps) + "</div>"
    if t == "sentence":
        return '<div class="qgrid one">' + "".join(
            H.inline_q(start + i, E(it[0]), E(it[1]), it[2], it[3] if len(it) > 3 else it[2].split("|")[0], it[4] if len(it) > 4 else "")
            for i, it in enumerate(b["items"])) + "</div>"
    if t == "short":
        return '<div class="qgrid one qshort">' + "".join(
            H.inline_q(start + i, E(it[0]) + "<br>", "", it[1], it[2] if len(it) > 2 else it[1].split("|")[0], it[3] if len(it) > 3 else "")
            for i, it in enumerate(b["items"])) + "</div>"
    if t == "summary":
        txt = _gaps(E(b["text"]), start, lambda g: f"<b> ({g}) ______ </b>")
        qs = "".join(H.inline_q(start + i, f"Gap ({start + i})", "", a, a.split("|")[0]) for i, a in enumerate(b["answers"]))
        return (f'<p class="readingtext qsum"><b>{E(b["title"])}</b><br>{txt}</p><div class="qgrid">{qs}</div>')
    if t == "diagram":
        # an HTML tag inside <svg> would end the drawing, so SVG figures get plain "(n)" text
        fig = _gaps(b["fig"], start, (lambda g: f"({g})") if "<svg" in b["fig"] else (lambda g: f'<b class="dg-n">({g})</b>'))
        qs = "".join(H.inline_q(start + i, E(it[0]), E(it[1]), it[2], it[2].split("|")[0]) for i, it in enumerate(b["items"]))
        return f'<figure class="qdiag"><figcaption>{E(b["title"])}</figcaption>{fig}</figure><div class="qgrid">{qs}</div>'
    # ---- choice ----
    if t in ("tfng", "ynng"):
        opts = ["TRUE", "FALSE", "NOT GIVEN"] if t == "tfng" else ["YES", "NO", "NOT GIVEN"]
        return '<div class="mgrid one">' + "".join(H.mcq(start + i, E(it[0]), opts, it[1], it[2] if len(it) > 2 else "", True)
                                                   for i, it in enumerate(b["items"])) + "</div>"
    if t == "mcq":
        ms = []
        for i, it in enumerate(b["items"]):
            lab = [f"{LET[j]}  {o}" for j, o in enumerate(it[1])]
            ms.append(H.mcq(start + i, E(it[0]), lab, lab[it[2]], it[3] if len(it) > 3 else "", True))
        return '<div class="mgrid one">' + "".join(ms) + "</div>"
    if t == "two":
        L = list(LET[:len(b["opts"])]); a1, a2 = (LET[x] for x in b["ans"])
        pair = f'p{start}'
        head = (f'<div class="q2"><p class="q2-stem"><b>Questions {start}–{start + 1}.</b> {E(b["q"])}</p>' + _letters(list(zip(L, b["opts"]))))
        why = b.get("why", "")
        m1 = H.mcq(start, "First letter", L, a1, why, True).replace('<div class="mcq"', f'<div class="mcq" data-pair="{pair}" data-any="{a1}|{a2}"', 1)
        m2 = H.mcq(start + 1, "Second letter", L, a2, why, True).replace('<div class="mcq"', f'<div class="mcq" data-pair="{pair}" data-any="{a1}|{a2}"', 1)
        return head + f'<div class="mgrid">{m1}{m2}</div><p class="hint q2-hint">Hai đáp án có thể chọn theo thứ tự bất kỳ.</p></div>'
    if t == "matchinfo":
        L = list(b.get("letters", "ABCDE"))
        return '<div class="mgrid one">' + "".join(H.mcq(start + i, E(x), L, a, "", True) for i, (x, a) in enumerate(b["items"])) + "</div>"
    if t == "headings":
        R = ROMAN[:len(b["headings"])]
        lst = _letters(list(zip(R, b["headings"])), 40)
        ex = ""
        if b.get("example"):
            ex = f'<p class="ex qex"><i>Example:</i> Paragraph {b["example"][0]} &nbsp;<b>{R[b["example"][1]]}</b></p>'
        ms = "".join(H.mcq(start + i, f"Paragraph {p}", R, R[k], "", True) for i, (p, k) in enumerate(b["items"]))
        return f'<p class="qlist-h">List of Headings</p>{lst}{ex}<div class="mgrid one">{ms}</div>'
    if t == "features":
        L = [x for x, _ in b["list"]]
        lst = f'<p class="qlist-h">{E(b.get("title", "List of people"))}</p>' + _letters(b["list"])
        return lst + '<div class="mgrid one">' + "".join(H.mcq(start + i, E(x), L, a, "", True) for i, (x, a) in enumerate(b["items"])) + "</div>"
    if t == "endings":
        L = [x for x, _ in b["endings"]]
        return _letters(b["endings"]) + '<div class="mgrid one">' + "".join(H.mcq(start + i, E(s), L, a, "", True) for i, (s, a) in enumerate(b["items"])) + "</div>"
    if t == "wordsum":
        L = [x for x, _ in b["words"]]
        txt = _gaps(E(b["text"]), start, lambda g: f"<b> ({g}) ______ </b>")
        return (_letters(b["words"], 26, True) + f'<p class="readingtext qsum"><b>{E(b["title"])}</b><br>{txt}</p>'
                + '<div class="mgrid one">' + "".join(H.mcq(start + i, f"Gap ({start + i})", L, a, "", True) for i, a in enumerate(b["key"])) + "</div>")
    if t == "map":
        L = list(b["letters"])
        return (f'<figure class="qmap"><figcaption>{E(b["title"])}</figcaption>{b["fig"]}</figure>'
                + '<div class="mgrid">' + "".join(H.mcq(start + i, E(x), L, a, "", True) for i, (x, a) in enumerate(b["items"])) + "</div>")
    raise ValueError(t)


def answers(b):
    """Every accepted first answer of a typed block (for checks)."""
    t = b["type"]
    if t == "notes": return [a for _, it in b["sections"] for _, _, a in it]
    if t == "form": return [r[3] for r in b["rows"]]
    if t == "table": return [g[3] for g in _gap_cells(b)]
    if t == "flow": return [s[2] for s in b["steps"] if isinstance(s, tuple)]
    if t == "sentence": return [it[2] for it in b["items"]]
    if t == "short": return [it[1] for it in b["items"]]
    if t == "summary": return list(b["answers"])
    if t == "diagram": return [it[2] for it in b["items"]]
    return []


# page CSS for the blocks (put in <head> by build_lesson.py, only in pages that use blocks)
CSS = ("<style id=\"qtypes-css\">"
       ".qform .fl{display:inline-block;min-width:200px;font-weight:600;color:var(--ink)}"
       ".qtable h4,.qflow h4{font-family:var(--sans);text-align:center;letter-spacing:.04em;margin:4px 0 8px}"
       ".tqt{width:100%;border-collapse:collapse;font-family:var(--sans);font-size:15px;background:#fff}"
       ".tqt th,.tqt td{border:1px solid var(--line);padding:6px 9px;vertical-align:top;text-align:left;font-weight:400}"
       ".tqt td p{margin:0 0 4px}.tqt .question+.question{margin-top:8px}.tqt thead th{background:var(--line-soft);font-weight:700}.tqt tbody th{font-weight:600}"
       ".tqt .question,.qflow .question{padding:0;border:0}.tqt .question label,.qflow .question label{font-size:15px}"
       ".tqt .entry,.qflow .entry{margin-top:4px}.tqt .entry .check,.tqt .entry .reveal-answer{padding:3px 9px;font-size:12.5px}"
       ".tqt input.response.inline-response{min-width:92px;margin-left:0}"
       ".qflow{display:flex;flex-direction:column;align-items:center;margin:4px 0 6px}"
       ".qflow .fstep{width:min(100%,560px);border:1.5px solid var(--main-border);border-radius:10px;padding:8px 12px;background:#fff;font-family:var(--sans);font-size:15px}"
       ".qflow .fstep p{margin:0}.qflow .farr{font-size:20px;line-height:1.3;color:var(--main);font-family:var(--sans)}"
       ".qshort input.response.inline-response{min-width:240px;margin-left:0}"
       ".qsum{font-size:16px;margin:10px 0 0}"
       ".qlist-h{font-family:var(--sans);font-size:14px;font-weight:700;color:var(--main-dark);margin:10px 0 0}"
       ".qex{font-family:var(--sans);font-size:14.5px;color:var(--ink-soft);margin:8px 0 0}"
       ".q2{margin-top:4px}.q2+.q2{margin-top:14px;border-top:1px solid var(--line-soft);padding-top:12px}.q2-stem{margin:0;font-size:16px}"
       ".q2-hint{margin:2px 0 0}"
       ".ibox~.ibox{margin-top:22px}"
       ".qmap,.qdiag{margin:8px 0 10px;font-family:var(--sans)}.qmap figcaption,.qdiag figcaption{font-weight:700;margin:0 0 6px}"
       ".dg-n{color:var(--wood);font-family:var(--sans)}"
       "@media(max-width:600px){.qform .fl{min-width:0;display:inline}.qform .fl::after{content:'';display:block}.tqt{font-size:14px}.tqt th,.tqt td{padding:5px 6px}"
       ".tqt .entry .check,.tqt .entry .reveal-answer{padding:3px 6px;font-size:11.5px}.tqt input.response.inline-response{min-width:76px;max-width:100%}.qshort input.response.inline-response{min-width:min(100%,240px)}}"
       "</style>")

# Choose TWO: the two .mcq of a pair accept the two letters in either order. The listener runs in the capture phase, before the
# page's own button handler, and gives each question the letter it may still accept.
JS = ("<script>(function(){document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.mcq[data-any] .opts button');"
      "if(!b)return;var m=b.closest('.mcq');if(m.dataset.done)return;var any=m.dataset.any.split('|'),v=b.dataset.v;if(any.indexOf(v)<0)return;"
      "var s=[].slice.call(document.querySelectorAll('.mcq[data-pair=\"'+m.dataset.pair+'\"]')).filter(function(x){return x!==m})[0];"
      "if(s&&s.dataset.done&&s.dataset.ans===v)return;m.dataset.ans=v;if(s&&!s.dataset.done)s.dataset.ans=any.filter(function(x){return x!==v})[0];},true);})();</script>")
