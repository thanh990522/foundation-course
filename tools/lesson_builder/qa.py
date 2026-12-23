# -*- coding: utf-8 -*-
"""Content check for a block lesson (L30 on): python3 qa.py N   (run.sh calls it)
 - the 20 syllabus words are in the cards, in Matching / Word bank and in Part A of the unit test; V1–V5 and G1–G6 carry their code;
 - every typed answer fits the word limit of its rubric and really is in the transcript / the passage;
 - prints how the correct letters are spread (they should not all be A or always the same pair)."""
import sys, re, collections, importlib.util, pathlib
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE))
import qtypes as QT, unit_test as UT
from common import syl

N = int(sys.argv[1]); sp = importlib.util.spec_from_file_location("c", HERE / f"content_{N}.py"); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
bad = []; S = syl(N)
n = lambda s: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9' /%.,:-]", "", s.lower().replace("’", "'"))).strip()
core = [n(w) for w in S["vocab_core"]]; ext = [n(e["word"]) for e in S["vocab_extension"]]; vn = {e["vn"]: n(e["word"]) for e in S["vocab_extension"]}
cards = {n(w[0]) for g in C.VOCAB for w in g[1]}
if set(core + ext) - cards: bad.append(f"words not in the cards: {sorted(set(core + ext) - cards)}")
if sorted(map(n, C.MATCH["left"])) != sorted(ext): bad.append(f"Matching ≠ 10 extension words: {sorted(set(ext) ^ set(map(n, C.MATCH['left'])))}")
if sorted(map(n, C.BANK["words"])) != sorted(core): bad.append(f"Word bank ≠ 10 core words: {sorted(set(core) ^ set(map(n, C.BANK['words'])))}")
want = {f"V{i + 1}": ext[i] for i in range(5)}
sp_ = {c.split("-")[-1]: n(w) for _, w, c in C.SPELL if c}
if sp_ != want: bad.append(f"Spell it V1–V5 {sp_} ≠ {want}")
ta = [n(t[1][0]) for t in C.TEST_V]; tv = {t[3]: n(t[1][0]) for t in C.TEST_V if len(t) > 3 and t[3]}
stem = lambda w: re.sub(r"\b(someone|something|a|an|the|to)\b", "", w).split()[0][:4] if w else w
miss = [w for w in core + ext if not any(w == a or w in a or a in w or (stem(w) == stem(a) and stem(w)) for a in ta)]
if miss: bad.append(f"Part A misses {miss}")
for k, w in want.items():
    if k not in tv: bad.append(f"Part A has no {k}")
    elif stem(tv[k]) != stem(w): print(f"  look: Part A {k} = {tv[k]!r}, syllabus {w!r}")
g1 = {c.split("-")[-1] for *_, c in C.GP1B if c}; tg = {t[3] for t in C.TEST_G if len(t) > 3 and t[3]}
for k in ("G1", "G2", "G3", "G4", "G5", "G6"):
    if k not in g1: bad.append(f"GP1B has no {k}")
    if k not in tg: bad.append(f"Part B has no {k}")

NUM = dict(zip("zero one two three four five six seven eight nine ten eleven twelve".split(), map(str, range(13)))); NUM.update({"fifteen": "15", "twenty": "20", "thirty": "30", "forty": "40", "fifty": "50"})
digits = lambda s: " ".join(NUM.get(w, w) for w in re.sub(r"[-]", " ", s).split())
def limit(b, ctx):
    m = re.search(r'class="lim">(.*?)</b>', QT.instruction(b, ctx, 1, 2)); t = m.group(1); k = {"ONE": 1, "TWO": 2, "THREE": 3}
    w = next((k[x] for x in t.split() if x in k), 3); return w, "NUMBER" in t
def words(a): return len(re.sub(r"[-]", "", a).split())
_nw = "|".join(sorted(NUM, key=len, reverse=True)) + "|thirteen|fourteen|sixteen|seventeen|eighteen|nineteen|sixty|seventy|eighty|ninety|hundred|thousand|million"
NUMW = rf"(?:{_nw})(?:[ -](?:and |{_nw})?(?:{_nw})?)*"
def check(b, ctx, text):
    w, num = limit(b, ctx); T = digits(n(text))
    for a in QT.answers(b):
        for x in a.split("|"):
            if num and re.fullmatch(NUMW, x.lower()): continue  # "two hundred and fifty" = one number
            toks = x.split(); nn = sum(bool(re.fullmatch(r"[\d.,:/%-]+", t)) or t.lower() in NUM for t in toks)
            if words(x) - (min(nn, 1) if num and words(x) > w else 0) > w: bad.append(f"{ctx} {b['type']}: {x!r} is over the limit ({w} word(s){' + number' if num else ''})")
        if not any(digits(n(x)) in T for x in a.split("|")): bad.append(f"{ctx} {b['type']}: no accepted form of {a!r} is in the text")
if C.LIS1.get("blocks"):
    tx = " ".join(re.sub(r"\[\[|\]\]", "", t) for _, t in C.LIS1_SCRIPT)
    for b in C.LIS1["blocks"]: check(b, "listening", tx)
    for b in C.R1_BLOCKS:
        if QT.typed(b): check(b, "reading", " ".join(C.P1))
    out = []
    for nm, bs in (("L2", C.LIS2["blocks"]), ("R1", C.R1_BLOCKS), ("R2", C.R2_BLOCKS), ("R3", C.R3_BLOCKS)):
        for b in bs:
            t = b["type"]
            if QT.typed(b): continue
            if t == "mcq": a = "".join(QT.LET[i[2]] for i in b["items"])
            elif t == "two": a = "".join(QT.LET[i] for i in b["ans"])
            elif t in ("tfng", "ynng"): a = " ".join({"NOT GIVEN": "NG"}.get(i[1], i[1][0]) for i in b["items"])
            elif t == "headings": a = " ".join(QT.ROMAN[i[1]] for i in b["items"])
            elif t == "wordsum": a = "".join(b["key"])
            else: a = "".join(i[1] for i in b["items"])
            out.append(f"{nm} {t} {a}")
    print("Keys ·", " · ".join(out))
pos = lambda L: dict(sorted(collections.Counter(QT.LET[o.index(a)] for _, o, a, *_ in L).items()))
print("Start", pos(C.WARMUP), "· gp1", pos(C.GP1))
al = [re.sub(r"\W+", " ", x.replace("<B>", "_")).strip().lower() for x in [g[0] for g in C.GP1] + [t[0] for t in C.TEST_G] + [w[0] for w in C.WARMUP]]
dup = [x for x, k in collections.Counter(al).items() if k > 1]
if dup: bad.append(f"same sentence twice: {dup}")
pg = next(iter((HERE.parents[1] / "lessons").glob(f"Lesson{N}_*.html")), None)  # text escaped twice shows "&amp;" on the page
if pg: bad += [f"escaped twice: {x!r}" for x in re.findall(r".{0,25}&amp;(?:amp|lt|gt|nbsp|quot|#\d+);.{0,10}", pg.read_text(encoding="utf-8"))[:3]]
print("QA check:", "OK" if not bad else "FIX " + " | ".join(bad))
