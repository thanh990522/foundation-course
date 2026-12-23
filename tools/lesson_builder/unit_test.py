# -*- coding: utf-8 -*-
"""Unit test of each lesson (Test tab). Teacher 23/12/2026: 20 vocabulary + 20 grammar multiple-choice questions,
each one a gap in a sentence or a short dialogue with clear context (no definition or translation questions).

Data, one list per part, 20 items each:
  TEST_V / TEST_G = [(sentence with <B>, [correct, wrong, wrong, wrong], why?, code?), ...]
  - Write the correct option FIRST. section() places it at A, B, C or D: each letter is the answer 5 times per part,
    in an order fixed by a seed (same page every build).
  - sentence: plain text; <B> marks the gap; <br> and <i>…</i> are allowed (short dialogues: "A: …<br>B: …").
  - why: short Vietnamese explanation shown after Submit. A vocabulary item may leave it out (None / "") and then gets
    "answer = nghĩa" from the lesson's vocabulary cards (VOCAB_GROUPS in the page).
  - code: syllabus code such as "V1" or "G3"; shown as "L30-V1 · …" in the explanation. Part A carries V1–V5, Part B G1–G6.
Where the data lives: L18+ TEST_V, TEST_G in content_NN.py (build_lesson.py); L01–L17 unit_tests_L01_L17.py,
written into the pages with `python3 tools/lesson_builder/patch_test.py [NN …]`.
"""
import html as _h, json, random, re

E = lambda s: _h.escape(str(s), quote=True)
BLANK = '<span class="blank">&nbsp;</span>'
LET = "ABCD"


def norm(s):
    return re.sub(r"\s+", " ", str(s).lower().replace("’", "'").strip())


def vocab_map(page):
    """word (lower case) -> Vietnamese meaning, from the VOCAB_GROUPS object of a lesson page."""
    a = page.find("const VOCAB_GROUPS=")
    if a < 0: return {}
    obj, _ = json.JSONDecoder().raw_decode(page[a + len("const VOCAB_GROUPS="):])
    out = {}
    for groups in obj.values():
        for g in groups:
            for w in g["words"]: out[norm(w["word"])] = w["vn"]
    return out


def _why_vocab(ans, vmap):
    k = norm(ans)
    for c in (k, k[:-1] if k.endswith("s") else None, k[:-2] if k.endswith("es") else None):
        if c and c in vmap: return f"{ans} = {vmap[c]}"
    return None


def check(N, TV, TG, vmap=None):
    """Stop the build on a malformed test."""
    assert len(TV) == 20 and len(TG) == 20, f"L{N}: test needs 20 + 20 items, got {len(TV)} + {len(TG)}"
    seen = set()
    for part, items in (("V", TV), ("G", TG)):
        for k, it in enumerate(items):
            s, opts = it[0], it[1]
            why = it[2] if len(it) > 2 else None
            tag = f"L{N} {part}{k + 1} {s[:40]!r}"
            assert s.count("<B>") == 1, tag + ": exactly one <B>"
            assert len(opts) == 4, tag + ": 4 options"
            assert len({norm(o) for o in opts}) == 4, tag + ": options must differ"
            assert not any("|" in o for o in opts), tag + ": no | in options"
            assert not re.search(r"Viết (từ|cụm)|Dịch sang|nghĩa là|means\b|definition", s), tag + ": gap-fill in context, not a definition/translation"
            assert norm(s) not in seen, tag + ": duplicate sentence"; seen.add(norm(s))
            if part == "G": assert why, tag + ": grammar items need a why"
            elif not why and vmap is not None: assert _why_vocab(opts[0], vmap), tag + f": no card for {opts[0]!r}, write a why"
    codes = [it[3] for it in TV + TG if len(it) > 3 and it[3]]
    assert len(codes) == len(set(codes)), f"L{N}: repeated syllabus codes {codes}"


def _sent(s):
    t = E(s).replace("&lt;B&gt;", BLANK).replace("&lt;br&gt;", "<br>").replace("&lt;i&gt;", "<i>").replace("&lt;/i&gt;", "</i>")
    return t


def _items(N, items, part, start, vmap):
    pos = [0, 1, 2, 3] * 5
    random.Random(f"unit-test-{N}-{part}").shuffle(pos)
    out = []
    for k, it in enumerate(items):
        s, opts = it[0], it[1]
        why = (it[2] if len(it) > 2 else None) or (_why_vocab(opts[0], vmap) if part == "V" else None) or ""
        code = it[3] if len(it) > 3 and it[3] else ""
        if code: why = f"L{int(N):02d}-{code}" + (f" · {why}" if why else "")
        order = list(opts[1:]); order.insert(pos[k], opts[0])
        n = start + k
        o = "".join(f'<label><input type="radio" name="t{n - 1}" value="{E(x)}"/> {LET[j]}. {E(x)}</label>' for j, x in enumerate(order))
        out.append(f'<li class="ti" data-kind="mc" data-ans="{E(opts[0])}" data-why="{E(why)}"><span class="tn">{n}.</span><div>{_sent(s)}'
                   f'<div class="topts">{o}</div><div class="ta" aria-live="polite"></div></div></li>')
    return "".join(out)


# Own CSS of the Test panel: the shared .blank rule of the L14 head only covers .mstem, so the gaps of the test need their own (single quotes only, see CLAUDE.md §4).
CSS = ("<style>#p-review .ti .blank{display:inline-block;min-width:64px;border-bottom:2px solid var(--main);margin:0 3px;vertical-align:baseline}"
       "#p-review .tpart{font-family:var(--sans);font-size:15px;margin:18px 0 2px;color:var(--ink)}</style>")


def section(N, TV, TG, page_or_vmap):
    """The whole Test panel: <section class="panel" id="p-review"> … </section>."""
    vmap = page_or_vmap if isinstance(page_or_vmap, dict) else vocab_map(page_or_vmap)
    check(N, TV, TG, vmap)
    n = int(N)
    return (f'<section class="panel" id="p-review"><div class="wrap"><div class="unit-head"><h2>Review</h2><span class="tag">Lesson {n} test · 40 questions</span></div>'
            '<div class="subtabs" role="tablist" data-group="review"><button role="tab" aria-selected="true" data-sub="review1"><span class="dot">1</span>Test · 40 questions</button></div>'
            f'<div class="sub on" id="s-review1"><p class="strand">Review</p><h3 class="subhead-title">Lesson {n} test</h3>'
            '<article class="card"><p class="strand">Unit test · 40 multiple-choice questions · about 25 minutes</p><h3>Vocabulary &amp; grammar test</h3>'
            '<div class="ibox"><span class="ihead">INSTRUCTIONS</span>Answer all 40 questions. Read each sentence and choose the word or phrase that best '
            'completes it: <b>A, B, C or D</b>. Part A (questions 1–20) tests the lesson vocabulary; Part B (questions 21–40) tests the grammar. '
            'Click <b>Submit the test</b> at the end to see your score and the correct answers.</div>'
            f'{CSS}<div class="test"><h4 class="tpart">Part A · Vocabulary · Questions 1–20</h4><ol class="tl">{_items(n, TV, "V", 1, vmap)}</ol>'
            f'<h4 class="tpart">Part B · Grammar · Questions 21–40</h4><ol class="tl">{_items(n, TG, "G", 21, vmap)}</ol>'
            '<div class="row-tools" style="border:0;padding:0;margin-top:14px"><button class="btn" type="button" data-submit>✅ Submit the test</button>'
            '<button class="btn ghost" type="button" data-retry>↺ Try again</button></div><p class="score" aria-live="polite"></p></div></article></div></div></section>')


def replace_section(page, new):
    a = page.find('<section class="panel" id="p-review">')
    b = page.find("</section>", a)
    assert a > 0 and b > a, "Test panel not found"
    return page[:a] + new + page[b + len("</section>"):]
