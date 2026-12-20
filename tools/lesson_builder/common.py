# -*- coding: utf-8 -*-
"""Shared helpers for the lesson content modules (content_NN.py): the syllabus (plan/syllabus_42.json),
the VOA transcripts (voa/NN_p1.txt, voa/NN_p2.txt, fetched from learningenglish.voanews.com) and, for
L18-L28 only, the old drafts (drafts.json). New lessons (L29+) have no draft: write WARMUP, GP1, P3 and
the writing models directly in the content module instead of calling warmup()/gp1()/p3()/writing_models()."""
import json, re, pathlib
HERE = pathlib.Path(__file__).parent
REPO = HERE.parents[1]
DRAFTS = json.load(open(HERE / "drafts.json", encoding="utf-8"))
SYL = {s["lesson"]: s for s in json.load(open(REPO / "plan" / "syllabus_42.json", encoding="utf-8"))}

STOP = ("Listening Quiz", "Start the Quiz", "Start Quiz", "____", "Lesson ", "Words in This Story", "Now it's your turn",
        "Now it’s your turn", "Test Yourself", "Writing", "Learning Strategy", "Quiz -", "Grammar Focus", "New Words",
        "Speaking Practice", "Pronunciation Practice", "Use the Language", "Think about", "Comment")


def draft(n):
    if str(n) not in DRAFTS:
        raise KeyError(f"No draft for L{n}: write this part directly in content_{n}.py")
    return DRAFTS[str(n)]
def syl(n): return SYL[int(n)]


def voa(n, part):
    t = (HERE / "voa" / f"{n}_{part}.txt").read_text(encoding="utf-8").split("\n")
    page = t[0].strip(); mp3 = t[1].split()[0] if t[1].strip() else ""
    return page, mp3, [x for x in t[2:]]


def script(n, part, marks, start=None, stop=None, drop=()):
    """Return [(speaker, text)] from the VOA transcript; wrap each phrase in `marks` with [[ ]] (first match, in order)."""
    _, _, raw = voa(n, part)
    rows, on = [], start is None
    for x in raw:
        x = x.strip()
        if not x: continue
        if not on:
            if start in x: on = True
            else: continue
        if stop and stop in x: break
        if any(x.startswith(s) for s in STOP) and rows: break
        if any(dd in x for dd in drop): continue
        m = re.match(r"^([A-Z][A-Za-z.'’ ]{1,24}?)\s*:\s*(.+)$", x)
        rows.append((m.group(1).strip(), m.group(2).strip()) if m else ("", x))
    pos = 0
    for mk in marks:
        for i in range(pos, len(rows)):
            sp, tx = rows[i]
            if mk in tx and f"[[{mk}" not in tx:
                rows[i] = (sp, tx.replace(mk, f"[[{mk}]]", 1)); pos = i; break
        else:
            raise AssertionError(f"mark not found in L{n} {part}: {mk!r}")
    return rows


def warmup(n, whys):
    out = []
    for w, why in zip(draft(n)["warmup"], whys):
        out.append((w["stem"].replace("___", "<B>"), w["opts"], w["ans"], why))
    assert len(out) == 10
    return out


def gp1(n, whys):
    return [(g["stem"].replace("___", "<B>"), g["opts"], g["ans"], why) for g, why in zip(draft(n)["grammar_mcq"], whys)]


def p3(n):
    r = draft(n)["reading"][2]
    src = re.sub(r"<[^>]+>", "", r["source"]).replace("↗", "").strip()
    src = re.sub(r"^\d+ words · ", "", src).strip()
    return r["title"], f"Passage 3 · adapted from {src}", list(zip("ABCDE", r["paras"]))


def p1_syllabus(n):
    return syl(n)["reading_text"]


def writing_models(n):
    return [w["model"] for w in draft(n)["writing"]], [w["task"] for w in draft(n)["writing"]]


def lesson_meta(n):
    d = draft(n)
    return dict(title=d["title"], h1=d["h1"], h1sub=d["h1sub"], src=d["src"], main=d["main"], nav=d["nav"])
