"""Rebuild the lesson cards of index.html from assets/course.js (one source for title, grammar, link, colour, icon).

A lesson with an href gets a real card: the page script (assets/home.js) then opens or locks it from the saved state.
A lesson without an href stays "Đang chuẩn bị". Also updates the counters (written lessons in all, per stage, progress bar).

    python3 tools/update_home.py        # bump_asset_version.py runs it too, so the home page cannot fall behind course.js
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
E = A = lambda s: html.escape(str(s), quote=True)


def lessons():
    s = (ROOT / "assets/course.js").read_text(encoding="utf-8")
    return json.loads(re.search(r"export const LESSONS = (\[.*?\n\]);", s, re.S)[1])


def card(x, old=""):
    i, vi, gram, en = x["id"], x["vi"], x["gram"], x.get("en") or ""
    search = A(f"{i} {vi.lower()} {gram.lower()} {en.lower()}")
    m = re.search(r'data-s="([^"]*)"', old)
    if m and x.get("href") and m[1].startswith(search): search = m[1]  # keep extra search words that were added by hand (L16, L17)
    if not x.get("href"):
        return (f'<div class="card soon" data-id="{i}" data-s="{search}" data-st="soon"><div class="card-top"><span class="num">Lesson {i}</span><span class="badge">Đang chuẩn bị</span></div>'
                f'<h3>{E(vi)}</h3><p class="gram"><span>Ngữ pháp</span>{E(gram)}</p></div>')
    href = A(x["href"])
    if x.get("draft"):
        head = (f'<a class="card ready locked" style="--c:{x["color"]}" data-id="{i}" data-href="{href}" data-go="Vào học" aria-disabled="true" data-s="{search}" data-st="locked">')
        go = "🔒 Chưa mở"
    else:
        head = f'<a class="card ready" href="{href}" style="--c:{x["color"]}" data-id="{i}" data-s="{search}" data-st="open">'
        go = "Vào học"
    return (head + f'<div class="card-top"><span class="num">Lesson {i}</span><span class="ico" aria-hidden="true">{x["icon"]}</span></div><h3>{E(vi)}</h3><p class="en">{E(en)}</p>'
            f'<p class="gram"><span>Ngữ pháp</span>{E(gram)}</p><span class="go"><span class="go-t">{go}</span> <b aria-hidden="true">→</b></span></a>')


def old_card(s, i):
    """(start, end) of the card of lesson i in index.html."""
    m = re.search(rf'<(a|div) class="card (?:ready|soon)[^"]*"[^>]*data-id="{i}"', s)
    if not m: raise SystemExit(f"index.html has no card for lesson {i}")
    nxt = re.search(r'<(?:a|div) class="card |</div></section>', s[m.end():])
    return m.start(), m.end() + nxt.start()


def main():
    p = ROOT / "index.html"; s0 = s = p.read_text(encoding="utf-8"); L = lessons(); changed = []
    for x in L:
        a, b = old_card(s, x["id"]); new = card(x, s[a:b])
        if s[a:b] != new: changed.append(x["id"]); s = s[:a] + new + s[b:]
    done = [x for x in L if x.get("href")]; n = len(done)
    s = re.sub(r'(<p class="big">)\d+(<small> / 42)', rf"\g<1>{n}\2", s)
    s = re.sub(r"(\.track span\{display:block;height:100%;width:)[\d.]+%", rf"\g<1>{round(100 * n / len(L), 1):g}%", s)
    for k, (lo, hi) in enumerate(((1, 14), (15, 28), (29, 42)), 1):
        c = sum(lo <= int(x["id"]) <= hi for x in done); t = hi - lo + 1
        s = re.sub(rf"<b>\d+/{t}</b>Chặng {k}<", f"<b>{c}/{t}</b>Chặng {k}<", s)
        s = re.sub(rf'(<h2>Buổi {lo:02d}–{hi:02d}</h2></div><p class="stage-count"><b>)\d+(</b>/{t} bài đã soạn)', rf"\g<1>{c}\2", s)
    if s != s0: p.write_text(s, encoding="utf-8")
    print(f"home page: {n} / {len(L)} lessons have a card" + (f"; cards changed: {' '.join(changed)}" if changed else "; no card changed"))


if __name__ == "__main__":
    main()
