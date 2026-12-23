# -*- coding: utf-8 -*-
"""Build a Foundation lesson page from the Lesson 14 shell (CSS + JS) and a content module.
usage: build_lesson.py CONTENT.py REPO"""
import html, json, re, sys, pathlib, importlib.util, colorsys
spec = importlib.util.spec_from_file_location("content", sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
REPO = pathlib.Path(sys.argv[2])
L = C.LESSON
N = L["num"]


def _rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def _hex(c): return "#" + "".join(f"{max(0, min(255, round(x * 255))):02x}" for x in c)
def _mix(a, b, w): return tuple(x * (1 - w) + y * w for x, y in zip(a, b))


def palette(main, accent=None):
    m = _rgb(main); W = (1, 1, 1)
    h, l, s = colorsys.rgb_to_hls(*m)
    ink = colorsys.hls_to_rgb(h, 0.15, min(s, 0.35)); inks = colorsys.hls_to_rgb(h, 0.38, min(s, 0.12))
    a = _rgb(accent) if accent else colorsys.hls_to_rgb((h + 0.45) % 1, 0.45, 0.7)
    return {"--ink": _hex(ink), "--ink-soft": _hex(inks), "--paper": _hex(_mix(m, W, 0.97)), "--line": _hex(_mix(m, W, 0.85)),
            "--line-soft": _hex(_mix(m, W, 0.92)), "--main": main, "--main-dark": _hex(_mix(m, (0, 0, 0), 0.22)),
            "--main-soft": _hex(_mix(m, W, 0.90)), "--main-border": _hex(_mix(m, W, 0.62)), "--wood": _hex(a),
            "--wood-soft": _hex(_mix(a, W, 0.90)), "--wood-border": _hex(_mix(a, W, 0.62)), "--lamp": "#e6b422", "--lamp-soft": "#fcf4d8"}, \
        f"linear-gradient(135deg,{_hex(ink)} 0%,{main} 60%,{_hex(a)} 100%)"


PAL, MAST = palette(L["main"], L.get("accent"))
src = (REPO / "lessons/Lesson14_Feelings_and_Responses.html").read_text(encoding="utf-8")
lines = src.split("\n")
assert lines[477].startswith('<section class="panel on" id="p-start">'), "body line moved"

E = lambda s: html.escape(s, quote=True)
qn = [0]; cn = [0]


def nq():
    qn[0] += 1; return f"q{qn[0]}"


def nc():
    cn[0] += 1; return f"c{cn[0]}"




def expand(ans):
    """add comma / no-comma variants (the page's norm() keeps commas)."""
    out = []
    for a in ans.split("|"):
        for v in (a, a.replace(", ", " "), a.replace(" please", ", please") if ", please" not in a else a):
            if v not in out: out.append(v)
    return "|".join(out)

BLANK = '<span class="blank">&nbsp;</span>'
ENTRY = ('<div class="entry"><button class="check" type="button">Check</button><button class="reveal-answer" type="button" '
         'aria-expanded="false">Show answer</button></div><span class="feedback" aria-live="polite"></span>')
ENTRY_TA = ('<div style="display:flex;gap:8px;margin-top:8px"><button class="check" type="button">Check</button><button class="reveal-answer" '
            'type="button" aria-expanded="false">Show answer</button></div></div><span class="feedback" aria-live="polite"></span>')


def inline_q(num, pre, post, answers, model, expl=""):
    i = nq()
    return (f'<div class="question"><label for="{i}"><b>{num}.</b> {pre}<input id="{i}" class="response inline-response" autocomplete="off" '
            f'aria-label="Answer {num}" data-answer="{E(expand(answers))}" data-model="{E(model)}" data-explanation="{E(expl)}"/>{post}</label>'
            f'{ENTRY}<div class="inline-explanation" hidden>{E(expl)}</div></div>')


def ta_q(num, label, answers, model, expl=""):
    i = nq()
    return (f'<div class="question"><label for="{i}"><b>{num}.</b> {label}</label><div class="entry" style="display:block">'
            f'<textarea id="{i}" class="response" rows="2" aria-label="Answer {num}" data-model="{E(model)}" data-answer="{E(expand(answers))}" '
            f'data-explanation="{E(expl)}"></textarea>{ENTRY_TA}<div class="inline-explanation" hidden>{E(expl)}</div></div>')


def mcq(num, stem, opts, ans, why="", fixed=False):
    i = nc()
    b = "".join(f'<button type="button" data-v="{E(o)}">{E(o)}</button>' for o in opts)
    return (f'<div class="mcq"{" data-fixed=\"1\"" if fixed else ""} id="{i}" data-ans="{E(ans)}"><div class="mstem"><b>{num}.</b> {stem}</div>'
            f'<div class="opts">{b}</div><span class="fb" aria-live="polite"></span><div class="why" hidden>{E(why)}</div></div>')


def stem_blank(s):
    return E(s).replace("&lt;B&gt;", BLANK)


def tools(eid, check=None, show=True):
    out = '<div class="row-tools">'
    if check == "all": out += f'<button class="btn ghost" data-checkall="{eid}">Check answers</button>'
    if check == "match": out += f'<button class="btn ghost" data-check="{eid}">Check answers</button>'
    if check == "bank": out += f'<button class="btn ghost" data-checkbank="{eid}">Check answers</button>'
    if show == "bank": out += f'<button class="btn plain" data-show="{eid}">Show all answers</button>'
    elif show: out += f'<button class="btn plain" data-showall="{eid}">Show all answers</button>'
    return out + f'<button class="btn plain" data-reset="{eid}">Start again</button></div>'


def subtabs(group, items):
    b = "".join(f'<button role="tab" aria-selected="{"true" if k == 0 else "false"}" data-sub="{sid}"><span class="dot">{k+1}</span>{lab}</button>'
                for k, (sid, lab) in enumerate(items))
    return f'<div class="subtabs" role="tablist" data-group="{group}">{b}</div>'


def panel(pid, h2, tag, on=False):
    return (f'<section class="panel{" on" if on else ""}" id="{pid}"><div class="wrap"><div class="unit-head"><h2>{h2}</h2>'
            f'<span class="tag">{tag}</span></div>')


def sub(sid, strand, title, on=False):
    return f'<div class="sub{" on" if on else ""}" id="s-{sid}"><p class="strand">{strand}</p><h3 class="subhead-title">{title}</h3>'


def card(cid, strand, h3, howto=None):
    s = f'<article class="card" id="{cid}"><p class="strand">{strand}</p><h3>{h3}</h3>'
    if howto: s += f'<div class="howto"><span class="en">📝 {howto}</span></div>'
    return s


def ibox(head, body):
    return f'<div class="ibox"><span class="ihead">{head}</span>{body}</div>'


def marks(t):
    return E(t).replace("[[", "<mark>").replace("]]", "</mark>")


def script(rows):
    ps = "".join(f'<p><b>{E(sp)}:</b> {marks(tx)}</p>' if sp else f'<p><i>{marks(tx)}</i></p>' for sp, tx in rows)
    return f'<details class="model transcript"><summary>📜 Audio script</summary>{ps}</details>'


def audio(d):
    alt = f'<source src="{d["voa_mp3"]}" type="audio/mpeg">' if d.get("voa_mp3") else ""
    lab = f'<a href="{d["page"]}" target="_blank" rel="noopener">{E(d["label"])}</a>' if d.get("page") else E(d["label"])
    return (f'<div class="aud"><audio controls preload="metadata"><source src="{d["src"]}" type="audio/mpeg">{alt}</audio>'
            f'<span class="aud-src">Audio: {lab}</span></div>')


LET = "ABCDEFGH"
out = []

# ================= START =================
out.append(panel("p-start", "Start", f"Warm-up · review of Lesson {L['prev']}", on=True))
out.append(subtabs("start", [("start1", "Warm-up review")]))
out.append(sub("start1", "Start", "Review · choose the answer", on=True))
out.append(card("start-review", "Warm-up · 10 items", f"Quick review of Lesson {L['prev']}", "Click the correct answer."))
out.append('<div class="mgrid">' + "".join(mcq(k + 1, stem_blank(s), o, a, w) for k, (s, o, a, w) in enumerate(C.WARMUP)) + "</div>")
out.append(tools("start-review") + "</article></div></div></section>")

# ================= VOCAB =================
out.append(panel("p-vocab", "Vocabulary", L["vocab_tag"]))
out.append(subtabs("vocab", [("vocab1", "Flashcards"), ("vocab2", "P1 · Matching"), ("vocab3", "P2 · Spell it"), ("vocab4", "P3 · Word bank")]))
out.append(sub("vocab1", "Vocabulary", L["vocab_title"], on=True))
out.append('<article class="card"><p>Click a card to see the Vietnamese meaning.</p><div data-vocab-host="main"></div></article></div>')
out.append(sub("vocab2", "Vocabulary", "Practice 1"))
out.append(card("vp1", "Practice 1 · matching", "Match the word with its meaning", "Click a word (1–10), then click its meaning (a–j)."))
out.append('<div class="match" data-match="vp1"></div>' + tools("vp1", "match", "bank") + "</article></div>")
out.append(sub("vocab3", "Vocabulary", "Practice 2"))
out.append(card("vp2", "Practice 2 · spell it", "Write the English word", "Use the first letters and the dashes to type the word."))
qs = []
for k, (vn, w, code) in enumerate(C.SPELL):
    dashes = " ".join([w[0]] + [("·" if ch == " " else "-" if ch == "-" else "_") for ch in w[1:]])
    qs.append(inline_q(k + 1, f'<span class="vnq">{E(vn)}</span> → <code>{dashes}</code> ', "", w, w, code))
out.append('<div class="qgrid">' + "".join(qs) + "</div>" + tools("vp2", "all") + "</article></div>")
out.append(sub("vocab4", "Vocabulary", "Practice 3"))
out.append(card("vp3", "Practice 3 · word bank", "Complete the sentences", "Click a word in the box, then click the gap. Each word is used once."))
out.append('<div class="bank" data-bank="vp3"></div><ol class="qs" data-ex="vp3"></ol>' + tools("vp3", "bank", "bank") + "</article></div></div></section>")

# ================= GRAMMAR =================
out.append(panel("p-grammar", "Grammar", L["grammar_tag"]))
out.append(subtabs("grammar", [("g1", L["g1_label"]), ("g2", "Make sentences"), ("g3", "Correct the mistake")]))
out.append(sub("g1", "Grammar", L["g1_title"], on=True))
def gsec(h4, head, rows, hint=""):
    th = "".join(f'<th scope="col">{x}</th>' for x in head)
    tr = "".join("<tr>" + "".join(f"<td>{c.replace('[[', '<mark>').replace(']]', '</mark>')}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div class="gsec"><h4>{h4}</h4><div class="table-scroll"><table class="gt"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
            + (f'<p class="hint">{hint}</p>' if hint else "") + "</div>")


errs = "".join(f'<tr><td class="bad">{E(a)}</td><td class="good">{E(b)}</td></tr>' for a, b in C.ERRORS)
out.append('<article class="gtheory">' + "".join(gsec(*g) for g in C.GRAMMAR)
           + f'<div class="gsec"><h4>Lỗi hay gặp</h4><div class="table-scroll"><table class="gt"><thead><tr><th scope="col">Tránh</th><th scope="col">Nên dùng</th></tr></thead><tbody>{errs}</tbody></table></div></div></article>')
out.append(card("gp1", "Practice 1 · choose", "Choose the correct form", "Click the correct answer."))
out.append('<div class="mgrid">' + "".join(mcq(k + 1, stem_blank(s), o, a, w) for k, (s, o, a, w) in enumerate(C.GP1)) + "</div>")
out.append(tools("gp1") + "</article>")
out.append(card("gp1b", "Practice 2 · complete", "Complete the sentences", "Type one word in each gap."))
out.append('<div class="qgrid">' + "".join(inline_q(k + 1, E(pre), E(post), a, m, code) for k, (pre, post, a, m, code) in enumerate(C.GP1B)) + "</div>")
out.append(tools("gp1b", "all") + "</article></div>")
out.append(sub("g2", "Grammar", "2 · Make sentences and questions"))
out.append(card("gp2", "Practice 3 · build", "Make sentences and questions", "Write the sentence. Click Check."))
out.append('<div class="qgrid one">' + "".join(ta_q(k + 1, lab, a, m) for k, (lab, m, a) in enumerate(C.GP2)) + "</div>")
out.append(tools("gp2", "all") + "</article></div>")
out.append(sub("g3", "Grammar", "3 · Correct the mistake"))
out.append(card("gp3", "Practice 4 · correct the mistake", "Each sentence has one mistake", "Write the correct sentence. Click Check."))
out.append('<div class="qgrid">' + "".join(ta_q(k + 1, E(w), a, m, ex) for k, (w, m, a, ex) in enumerate(C.GP3)) + "</div>")
out.append(tools("gp3", "all") + "</article></div></div></section>")

# ================= LISTENING =================
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import types, qtypes as QT  # IELTS question-type blocks (L30 on); L14–L29 content keeps the fixed layout below
H = types.SimpleNamespace(inline_q=inline_q, mcq=mcq)
USES_BLOCKS = bool(C.LIS1.get("blocks") or getattr(C, "R1_BLOCKS", None))


def block_set(blocks, start, ctx):
    """rubric + questions of each block, numbered from start; returns (html, number of questions)."""
    h, n = "", start
    for b in blocks:
        c = QT.count(b); z = n + c - 1
        h += ibox(f"QUESTIONS {n}–{z}" if c > 1 else f"QUESTION {n}", QT.instruction(b, ctx, n, z)) + QT.render(H, b, n, ctx)
        n += c
    return h, n - start


if C.LIS1.get("blocks"):
    n1 = sum(QT.count(b) for b in C.LIS1["blocks"]); n2 = sum(QT.count(b) for b in C.LIS2["blocks"])
    assert all(QT.typed(b) for b in C.LIS1["blocks"]) and not any(QT.typed(b) for b in C.LIS2["blocks"]), "Part 1 typed, Part 2 choice"
    out.append(panel("p-listening", "Listening", f"2 parts · {n1 + n2} questions · real audio"))
    out.append(subtabs("lis", [("lis1", f"Part 1 · Q1–{n1}"), ("lis2", f"Part 2 · Q{n1+1}–{n1+n2}")]))
    d = C.LIS1
    out.append(sub("lis1", "Listening", f"Part 1 · Questions 1–{n1}", on=True))
    out.append(f'<article class="card" id="{d["id"]}"><p class="strand">Part 1 · Questions 1–{n1}</p><h3>{E(d["title"])}</h3>' + audio(d))
    out.append(block_set(d["blocks"], 1, "listening")[0] + tools(d["id"], "all") + script(C.LIS1_SCRIPT) + "</article></div>")
    d = C.LIS2
    out.append(sub("lis2", "Listening", f"Part 2 · Questions {n1+1}–{n1+n2}"))
    out.append(f'<article class="card" id="{d["id"]}"><p class="strand">Part 2 · Questions {n1+1}–{n1+n2}</p><h3>{E(d["title"])}</h3>' + audio(d))
    out.append(block_set(d["blocks"], n1 + 1, "listening")[0] + tools(d["id"]) + script(C.LIS2_SCRIPT) + "</article></div></div></section>")
else:
    n1 = sum(len(s[1]) for s in C.LIS1["sections"]); n2 = len(C.LIS2["qs"])
    out.append(panel("p-listening", "Listening", f"2 parts · {n1 + n2} questions · real audio"))
    out.append(subtabs("lis", [("lis1", f"Part 1 · Q1–{n1}"), ("lis2", f"Part 2 · Q{n1+1}–{n1+n2}")]))
    d = C.LIS1
    out.append(sub("lis1", "Listening", f"Part 1 · Questions 1–{n1}", on=True))
    out.append(f'<article class="card" id="{d["id"]}"><p class="strand">Part 1 · Questions 1–{n1}</p><h3>{E(d["title"])}</h3>' + audio(d))
    out.append(ibox(f"QUESTIONS 1–{n1}", d.get("instr", 'Complete the notes below. Write <b class="lim">ONE WORD AND/OR A NUMBER</b> for each answer.')))
    f = f'<div class="form-sheet notes-form"><h4>{E(d["form_title"])}</h4>' + (f'<p class="ex"><i>Example:</i> {E(d["example"][0])} &nbsp;<b>{E(d["example"][1])}</b></p>' if d.get("example") else "")
    k = 0
    for head, items in d["sections"]:
        f += f"<h5>{E(head)}</h5>"
        for pre, post, a in items:
            k += 1; f += inline_q(k, E(pre), E(post), a, a.split("|")[0])
    out.append(f + "</div>" + tools(d["id"], "all") + script(C.LIS1_SCRIPT) + "</article></div>")
    d = C.LIS2
    out.append(sub("lis2", "Listening", f"Part 2 · Questions {n1+1}–{n1+n2}"))
    out.append(f'<article class="card" id="{d["id"]}"><p class="strand">Part 2 · Questions {n1+1}–{n1+n2}</p><h3>{E(d["title"])}</h3>' + audio(d))
    out.append(ibox(f"QUESTIONS {n1+1}–{n1+n2}", 'Choose the correct letter, <b class="lim">A, B or C</b>.'))
    ms = []
    for j, (q, opts, a) in enumerate(d["qs"]):
        lab = [f"{LET[i]}  {o}" for i, o in enumerate(opts)]
        ms.append(mcq(n1 + 1 + j, E(q), lab, lab[a], fixed=True))
    out.append('<div class="mgrid one">' + "".join(ms) + "</div>" + tools(d["id"]) + script(C.LIS2_SCRIPT) + "</article></div></div></section>")

# ================= READING =================
def passage(title, eyebrow, paras, lettered):
    plain = " ".join(p if not lettered else p[1] for p in paras)
    ps = "".join(f'<p class="readingtext">{E(p)}</p>' if not lettered else f'<p class="readingtext"><span class="pl">{p[0]}</span>{E(p[1])}</p>' for p in paras)
    return (f'<div class="rd"><article class="rd-pass"><button class="sound" type="button" data-say="{E(plain)}">▶ Listen</button>'
            f'<button class="btn ghost rd-min" type="button">▴ Make it smaller</button><h3>{E(title)}</h3><span class="eyebrow">{E(eyebrow)}</span>{ps}</article>')


def qt(labels, panes):
    tabs = "".join(f'<button type="button" aria-selected="{"true" if i == 0 else "false"}">{l}</button>' for i, l in enumerate(labels))
    return f'<div class="qt"><div class="qt-tabs" role="tablist">{tabs}</div>' + "".join(
        f'<div class="qt-pane{" on" if i == 0 else ""}">{p}</div>' for i, p in enumerate(panes)) + "</div></div>"


def letter_list(items, tag="ol", cols=False, w=34):
    st = "list-style:none;margin:6px 0 0;padding:0;font-family:var(--sans);font-size:14.5px" + (";columns:2" if cols else "")
    return f'<{tag} class="hlist" style="{st}">' + "".join(
        f'<li><b style="display:inline-block;min-width:{w}px;color:var(--wood)">{l}</b>{E(t)}</li>' for l, t in items) + f"</{tag}>"


TFNG_BOX = ('Do the following statements agree with the information in the passage? Choose<br><b class="lim">TRUE</b> if the statement agrees with the '
            'information<br><b class="lim">FALSE</b> if the statement contradicts the information<br><b class="lim">NOT GIVEN</b> if there is no information on this')
if getattr(C, "R1_BLOCKS", None):
    RB = [C.R1_BLOCKS, C.R2_BLOCKS, C.R3_BLOCKS]
    cnt = [sum(QT.count(b) for b in bs) for bs in RB]
    out.append(panel("p-reading", "Reading", f"3 passages · {sum(cnt)} questions"))
    out.append(subtabs("reading", [("reading1", "Passage 1"), ("reading2", "Passage 2"), ("reading3", "Passage 3")]))
    q0 = 1
    for p, (title, ey, paras, lettered) in enumerate([(C.P1_TITLE, "Passage 1", C.P1, False), (C.P2_TITLE, "Passage 2", C.P2, True), (C.P3_TITLE, C.P3_SRC, C.P3, True)]):
        out.append(sub(f"reading{p+1}", "Reading", f"Passage {p+1} · Questions {q0}–{q0 + cnt[p] - 1}", on=(p == 0)))
        out.append(passage(title, ey, paras, lettered))
        labs, panes, n = [], [], q0
        for k, b in enumerate(RB[p]):
            c = QT.count(b); z = n + c - 1; cid = f"r{p+1}{'abcd'[k]}q"
            labs.append(f"Questions {n}–{z}")
            panes.append(card(cid, f"Questions {n}–{z}", QT.NAME[b["type"]]) + ibox(f"QUESTIONS {n}–{z}", QT.instruction(b, "reading", n, z))
                         + QT.render(H, b, n, "reading") + tools(cid, "all" if QT.typed(b) else None) + "</article>")
            n += c
        out.append(qt(labs, panes) + ("</div>" if p < 2 else "</div></div></section>"))
        q0 += cnt[p]
else:
    out.append(panel("p-reading", "Reading", "3 passages · 31 questions"))
    out.append(subtabs("reading", [("reading1", "Passage 1"), ("reading2", "Passage 2"), ("reading3", "Passage 3")]))
    out.append(sub("reading1", "Reading", "Passage 1 · Questions 1–12", on=True))
    out.append(passage(C.P1_TITLE, "Passage 1", C.P1, False))
    pa = card("r1a15", "Questions 1–6", "True / False / Not Given") + ibox("QUESTIONS 1–6", TFNG_BOX) + '<div class="mgrid one">' + "".join(
        mcq(i + 1, E(t[0]), ["TRUE", "FALSE", "NOT GIVEN"], t[1], t[2] if len(t) > 2 else "", True) for i, t in enumerate(C.P1_TFNG)) + "</div>" + tools("r1a15") + "</article>"
    pb = card("r1b15", "Questions 7–12", "Sentence completion") + ibox("QUESTIONS 7–12", 'Complete the sentences below. Choose <b class="lim">NO MORE THAN TWO WORDS</b> from the passage for each answer.') + '<div class="qgrid one">' + "".join(
        inline_q(7 + i, E(t[0]), E(t[1]), t[2], t[3], t[4] if len(t) > 4 else "") for i, t in enumerate(C.P1_SC)) + "</div>" + tools("r1b15", "all") + "</article>"
    out.append(qt(["Questions 1–6", "Questions 7–12"], [pa, pb]) + "</div>")

    out.append(sub("reading2", "Reading", "Passage 2 · Questions 13–22"))
    out.append(passage(C.P2_TITLE, "Passage 2", C.P2, True))
    pa = card("r2a15", "Questions 13–17", "Matching information") + ibox("QUESTIONS 13–17", 'The passage has five paragraphs, <b class="lim">A–E</b>. Which paragraph contains the following information?') + '<div class="mgrid one">' + "".join(
        mcq(13 + i, E(t), list("ABCDE"), a, fixed=True) for i, (t, a) in enumerate(C.P2_MATCH)) + "</div>" + tools("r2a15") + "</article>"
    summ = E(C.P2_SUMMARY)
    for g in range(18, 23): summ = summ.replace("{%d}" % g, f"<b> ({g}) ______ </b>")
    pb = (card("r2b15", "Questions 18–22", "Summary completion") + ibox("QUESTIONS 18–22", 'Complete the summary using the list of words, <b class="lim">A–H</b>, below.')
          + letter_list(C.P2_WORDS, "ul", True, 26) + f'<p class="readingtext" style="font-size:16px;margin:10px 0 0"><b>{E(C.P2_SUMMARY_TITLE)}</b><br>{summ}</p>'
          + '<div class="mgrid one">' + "".join(mcq(g, f"Gap ({g})", list("ABCDEFGH"), C.P2_SUMMARY_KEY[g], fixed=True) for g in range(18, 23)) + "</div>" + tools("r2b15") + "</article>")
    out.append(qt(["Questions 13–17", "Questions 18–22"], [pa, pb]) + "</div>")

    out.append(sub("reading3", "Reading", "Passage 3 · Questions 23–31"))
    out.append(passage(C.P3_TITLE, C.P3_SRC, C.P3, True))
    pa = (card("r3a15", "Questions 23–27", "Matching sentence endings") + ibox("QUESTIONS 23–27", 'Complete each sentence with the correct ending, <b class="lim">A–G</b>, below. There are more endings than you need.')
          + letter_list(C.P3_ENDINGS) + '<div class="mgrid one">' + "".join(mcq(23 + i, E(s), list("ABCDEFG"), a, fixed=True) for i, (s, a) in enumerate(C.P3_STEMS)) + "</div>" + tools("r3a15") + "</article>")
    ms = []
    for i, (q, opts, a) in enumerate(C.P3_MCQ):
        lab = [f"{LET[j]}  {o}" for j, o in enumerate(opts)]
        ms.append(mcq(28 + i, E(q), lab, lab[a], fixed=True))
    pb = card("r3b15", "Questions 28–31", "Multiple choice") + ibox("QUESTIONS 28–31", 'Choose the correct letter, <b class="lim">A, B, C or D</b>.') + '<div class="mgrid one">' + "".join(ms) + "</div>" + tools("r3b15") + "</article>"
    out.append(qt(["Questions 23–27", "Questions 28–31"], [pa, pb]) + "</div></div></section>")


# ================= WRITING =================
# Task 1 = IELTS Academic style chart description (teacher 21/12/2026); the renderer and chart CSS/JS live in chart.py.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chart as CH
import theory as TY, theory_data
WT = TY.subtabs_for(C.W1, C.W2)  # Task 1 · chart / diagram / map · Task 2 · opinion / discussion / … (same labels as before for L14–L29)
if int(N) >= 29:
    out.append(panel("p-writing", "Writing", f"Task 1 {CH.tab_name(C.W1.get('chart'))} (100–120) · Task 2 {TY.tab2_name(C.W2)} (180–220)"))
else:
    out.append(panel("p-writing", "Writing", CH.PANEL_TAG))
THD = getattr(C, "TH", None) or theory_data.TH.get(int(N))  # Writing theory tabs: TH in content_NN.py (L29+) or theory_data.py
TY.check(THD, N)
out.append(subtabs("writing", WT))
out.append(TY.theory1_html(C.W1, THD, on=True))
out.append(CH.writing_html("writing1", C.W1, "w1", WT[1][1], False))
out.append(TY.theory2_html(C.W2, THD))
out.append(CH.writing_html("writing2", C.W2, "w2", WT[3][1], False) + "</div></section>")
NEW_CHART = (C.W1.get("chart") or {}).get("kind") in ("pie", "process", "map", "mixed")

# ================= SPEAKING =================
def wl(n, q, vn, frame, chips, sample):
    ch = "".join(f'<button type="button">{E(c)}</button>' for c in chips)
    return (f'<div class="wl"><div class="wl-h"><span class="wl-n">{n}</span><b>{E(q)}</b><span class="vn">{E(vn)}</span></div>'
            f'<div class="frame">{E(frame)}</div><div class="chips" aria-label="Word bank">{ch}</div>'
            f'<textarea aria-label="Notes {n}" placeholder="Notes (key words only) — then say your answer aloud."></textarea>'
            '<div class="wl-act"><button class="btn ghost show-line" type="button">💡 Show sample answer</button></div>'
            f'<div class="line-model" hidden><span class="tag">SAMPLE</span>{E(sample)} <button class="sound" type="button" data-say="{E(sample)}">▶ Listen</button></div></div>')


# Speaking has no picture / drawing activities (teacher 21/12/2026): Part 1 · Part 2 cue card · Part 3 only.
out.append(panel("p-speaking", "Speaking", "Part 1 · Part 2 · Part 3"))
out.append(subtabs("speaking", [("sp1", L["sp1_label"]), ("sp2", "Part 2 · cue card"), ("sp3", "Part 3 · discussion")]))
out.append(sub("sp1", "Speaking", "Part 1 · Questions about you", True))
out.append('<article class="card"><p class="strand">Speaking Part 1 · 4–5 minutes</p><h3>' + L['sp1_h3'] + '</h3>'
           + ibox("TASK", "Answer the questions about yourself. Give <b>2–3 sentences</b> for each answer.")
           + "".join(wl(i + 1, q, vn, fr, ch, s) for i, (q, vn, fr, ch, s) in enumerate(C.SP1)) + "</article></div>")
cu = C.CUE
pts = "".join(f"<li>{E(p)}</li>" for p in cu["points"])
out.append(sub("sp2", "Speaking", "Part 2 · Long turn") + f'<article class="card"><p class="strand">Speaking Part 2 · 3–4 minutes</p><h3>{E(cu["h"])}</h3>'
           + ibox("TASK", "You have <b>1 minute</b> to prepare. Then talk for <b>1–2 minutes</b>. Talk about all the points on the card.")
           + f'<div class="cue"><h4>{E(cu["card"])}</h4>You should say:<ul>{pts}</ul>{E(cu["explain"])}</div>'
           + "".join(wl(i + 1, q, vn, fr, ch, s) for i, (q, vn, fr, ch, s) in enumerate(cu["lines"]))
           + '<h3 class="sec">Talk now</h3><p><span class="timer" data-secs="60">⏱ <span>prepare</span><output>1:00</output><button type="button" data-start>▶ Start</button><button type="button" data-stop>Reset</button></span> '
           '<span class="timer" data-secs="120">⏱ <span>talk</span><output>2:00</output><button type="button" data-start>▶ Start</button><button type="button" data-stop>Reset</button></span></p>'
           '<div class="fbbox"><textarea class="notes" id="sp2-fb" aria-label="Feedback" placeholder="Feedback: one strong sentence ✔ · one to improve ✎ · one new word ➕"></textarea></div>'
           f'<details class="model"><summary>💬 Bài nói mẫu (khoảng 1–2 phút)</summary><div class="answer"><p>{E(cu["model"])}</p><button class="sound" type="button" data-say="{E(cu["model"])}">▶ Listen</button></div></details></article></div>')
out.append(sub("sp3", "Speaking", "Part 3 · Discussion") + '<article class="card"><p class="strand">Speaking Part 3 · 4–5 minutes</p><h3>Part 3 · Discussion</h3>'
           + ibox("TASK", "Answer the questions. Give your opinion, a reason and an example.")
           + "".join(wl(i + 1, q, vn, fr, ch, s) for i, (q, vn, fr, ch, s) in enumerate(C.SP3)) + "</article></div></div></section>")

# ================= TEST =================
out.append(panel("p-review", "Review", f"Lesson {N} test") + subtabs("review", [("review1", "Test · 20 questions")]))
out.append(sub("review1", "Review", f"Lesson {N} test", True) + '<article class="card"><p class="strand">Review test · 20 questions · about 15 minutes</p><h3>Vocabulary &amp; grammar test</h3>'
           + ibox("INSTRUCTIONS", "Answer all 20 questions. Choose A, B or C, or type the answer. Click <b>Submit the test</b> at the end to see your score and the correct answers.")
           + '<div class="test"><ol class="tl">')
for i, t in enumerate(C.TEST):
    kind, tk, prompt, ans, why, opts = t
    p = prompt.replace("<B>", BLANK) if "<b>" in prompt else stem_blank(prompt)
    li = f'<li class="ti" data-kind="{kind}" data-ans="{E(expand(ans) if kind == 'tx' else ans)}" data-why="{E(why)}"><span class="tn">{i+1}.</span><div><span class="tk">{tk}</span>{p}'
    if kind == "mc":
        assert ans in opts, (ans, opts)
        li += '<div class="topts">' + "".join(f'<label><input type="radio" name="t{i}" value="{E(o)}"/> {"ABC"[j]}. {E(o)}</label>' for j, o in enumerate(opts)) + "</div>"
    else:
        li += f'<div><input type="text" autocomplete="off" aria-label="Answer {i+1}"/></div>'
    out.append(li + '<div class="ta" aria-live="polite"></div></div></li>')
out.append('</ol><div class="row-tools" style="border:0;padding:0;margin-top:14px"><button class="btn" type="button" data-submit>✅ Submit the test</button>'
           '<button class="btn ghost" type="button" data-retry>↺ Try again</button></div><p class="score" aria-live="polite"></p></div></article></div></div></section>')
out.append(f'<div class="wrap"><p class="footnote">Thanh English &middot; Lesson {N} &middot; {E(L["title"])} &middot; {L["footnote"]}</p></div>')
body = "".join(out)

# ---------------- shell ----------------
head = lines[:477]
head = [x for x in head]
for i, x in enumerate(head):
    if x.startswith('<meta name="lesson-id"'): head[i] = f'<meta name="lesson-id" content="{L["num"]}">'
    if x.startswith("<title>"): head[i] = f'<title>{E(L["title"])} &middot; Lesson {N} | Thanh English</title>'
    m = re.match(r"(\s*)(--[a-z-]+):(#[0-9a-fA-F]{6});(.*)$", x)
    if m and m.group(2) in PAL: head[i] = f"{m.group(1)}{m.group(2)}:{PAL[m.group(2)]};{m.group(4)}"
    if x.startswith("header.mast{background:linear-gradient("):
        head[i] = re.sub(r"linear-gradient\([^)]*\)", MAST, x, count=1)
    if x.startswith('<h1>'): head[i] = f'<h1>{E(L["h1"])}<span>{E(L["h1sub"])}</span></h1>'
    if x.startswith('<p class="src">'): head[i] = f'<p class="src">{E(L["src"])}</p>'
    if x.startswith('<div class="icons"'): head[i] = f'<div class="icons" aria-hidden="true">{L["icons"]}</div>'
    if x.startswith('<nav class="tabs">'): head[i] = x.replace("😊 Vocabulary", L["nav_vocab"] + " Vocabulary")
tail = lines[478:]
vg = {"[data-vocab-host='main']": [{"title": t, "words": [dict(word=w, ipa=ip, vn=vn, **{"def": df}, example=ex, icon=ic) for w, ip, vn, df, ex, ic in ws]} for t, ws in C.VOCAB]}
mx = {"vp1": {"left": [{"id": str(i + 1), "t": w} for i, w in enumerate(C.MATCH["left"])], "right": [{"id": a, "t": b} for a, b in C.MATCH["right"]], "key": C.MATCH["key"]}}
bk = {"vp3": {"words": C.BANK["words"], "items": [{"pre": a, "post": b, "ans": c} for a, b, c in C.BANK["items"]]}}
j = lambda o: json.dumps(o, ensure_ascii=False)
for i, x in enumerate(tail):
    if x.startswith("<script>const VOCAB_GROUPS="): tail[i] = "<script>const VOCAB_GROUPS=" + j(vg) + ";"
    elif x.startswith("const MATCH_EX="): tail[i] = "const MATCH_EX=" + j(mx) + ";"
    elif x.startswith("const BANK_EX="): tail[i] = "const BANK_EX=" + j(bk) + ";"
    tail[i] = tail[i].replace("Lesson14_", f"Lesson{N}_")
if USES_BLOCKS or NEW_CHART:
    head.insert(next(i for i, x in enumerate(head) if x.startswith("</head>")), QT.CSS + CH.CSS2)
if USES_BLOCKS:
    body += QT.JS
doc = "\n".join(head + [body] + tail)
assert "Lesson14_" not in doc and "Lesson 14 test" not in doc and "Lesson 14 &middot;" not in doc
(REPO / "lessons" / L["file"]).write_text(doc, encoding="utf-8")
print("written", len(doc), "q", qn[0], "c", cn[0])
