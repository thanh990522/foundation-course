# -*- coding: utf-8 -*-
"""Writing Task 1 charts (IELTS Academic style, basic level) as plain HTML + a tiny hover script.

A chart spec lives in W1['chart'] of a content file (or in task1_L01_L17.py):
  bar   : dict(kind='bar', title, unit, what, cats=[...], series=[(name, [values])], max, step)
          horizontal bars; 1 series = one colour, 2 series = blue / orange with a legend.
  line  : dict(kind='line', title, unit, what, cats=[x labels], series=[(name, [values])], max, step)
  table : dict(kind='table', title, unit, cols=[header...], rows=[[label, value, ...], ...])
Every chart is practice data from a class survey (teacher's choice 21/12/2026): NOTE says so under the chart.
Colours: validated categorical slots 1–2 (#257de0, #f47230) on the white card; orange is below 3:1, so every bar
carries its value and every chart has a table view (📋 Bảng số liệu).
"""
import html

E = lambda s: html.escape(str(s), quote=True)
NOTE = "Practice data · Số liệu khảo sát mẫu để luyện viết, không phải thống kê thật."
TASK_EN = "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
TASK_VN = "Tóm tắt thông tin bằng cách chọn và nêu các đặc điểm chính, so sánh khi cần."

# appended to the head CSS line that holds .kw (all lessons + the L14 shell the builder copies)
CSS = (".ch{position:relative;max-width:700px;margin:0 0 16px;padding:14px 16px 10px;background:#fff;border:1px solid var(--line);border-radius:10px;font-family:var(--sans);color:var(--ink)}"
       ".ch-t{font-size:15px;font-weight:700;line-height:1.35;margin:0 0 10px}.ch-u{display:block;font-size:12.5px;font-weight:400;color:var(--ink-soft)}"
       ".ch-leg{display:flex;flex-wrap:wrap;gap:4px 16px;margin:-4px 0 8px;font-size:13px;color:var(--ink)}.ch-leg span{display:inline-flex;align-items:center;gap:6px}"
       ".ch-leg i{display:inline-block;width:12px;height:12px;border-radius:3px}.ch-leg i.ln{width:16px;height:2px;border-radius:1px}"
       ".ch .s1{background:#257de0}.ch .s2{background:#f47230}"
       ".ch-row{display:grid;grid-template-columns:clamp(86px,32%,170px) minmax(0,1fr)}"
       ".ch-lab{display:flex;align-items:center;justify-content:flex-end;text-align:right;padding:4px 10px 4px 0;font-size:13.5px;line-height:1.25}"
       ".ch-plot{position:relative;padding:6px 40px 6px 0}"
       ".ch-plot::before{content:'';position:absolute;top:0;bottom:0;left:0;right:40px;border-left:1px solid #c2c2c2;border-right:1px solid #e7e7e7;"
       "background:linear-gradient(90deg,#e7e7e7 1px,transparent 1px) 0 0/calc(100% / var(--n)) 100%}"
       ".ch-lane{position:relative;height:16px}.ch-lane+.ch-lane{margin-top:2px}.ch-two .ch-lane{height:13px}"
       ".ch-bar{position:absolute;left:0;top:0;bottom:0;width:var(--w);border-radius:0 4px 4px 0}"
       ".ch-bar::after{content:'';position:absolute;top:-3px;bottom:-3px;left:0;right:-8px;min-width:24px}"
       ".ch-v{position:absolute;left:calc(var(--w) + 6px);top:50%;transform:translateY(-50%);font-size:12.5px;font-weight:700;line-height:1;"
       "font-variant-numeric:tabular-nums;color:var(--ink);pointer-events:none}"
       ".ch-ax .ch-plot{height:22px;padding:0 40px 0 0}.ch-ax .ch-plot::before{display:none}"
       ".ch-ax .ch-plot span{position:absolute;top:4px;left:calc((100% - 40px) * var(--x));transform:translateX(-50%);font-size:12px;color:var(--ink-soft);font-variant-numeric:tabular-nums}"
       ".ch-ln{display:grid;grid-template-columns:34px minmax(0,1fr);grid-template-rows:220px auto}"
       ".ch-ya{position:relative}.ch-ya span{position:absolute;right:8px;bottom:calc(100% * var(--y));transform:translateY(50%);font-size:12px;color:var(--ink-soft);font-variant-numeric:tabular-nums}"
       ".ch-lp{position:relative;margin-right:30px;border-left:1px solid #c2c2c2;border-bottom:1px solid #c2c2c2;"
       "background:linear-gradient(0deg,#e7e7e7 1px,transparent 1px) 0 100%/100% calc(100% / var(--n))}"
       ".ch-lp svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}"
       ".ch-lp polyline{fill:none;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}.ch-lp .l1{stroke:#257de0}.ch-lp .l2{stroke:#f47230}"
       ".ch-pt{position:absolute;width:10px;height:10px;border-radius:50%;box-shadow:0 0 0 2px #fff;transform:translate(-50%,50%)}"
       ".ch-pt::after{content:'';position:absolute;left:-7px;top:-7px;width:24px;height:24px;border-radius:50%}"
       ".ch-end{position:absolute;transform:translate(9px,50%);font-size:12.5px;font-weight:700;color:var(--ink);pointer-events:none;font-variant-numeric:tabular-nums}"
       ".ch-xa{position:relative;grid-column:2;margin-right:30px;display:flex;padding-top:5px}.ch-xa span{flex:1 1 0;min-width:0;text-align:center;font-size:12px;line-height:1.25;color:var(--ink-soft);padding:0 2px}"
       ".ch [data-cv]{cursor:default}.ch [data-cv]:hover,.ch [data-cv]:focus-visible{filter:brightness(1.15)}"
       ".ch [data-cv]:focus-visible{outline:2px solid var(--ink);outline-offset:2px}"
       ".ch-tip{position:absolute;z-index:6;pointer-events:none;background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:0 4px 14px rgba(0,0,0,.12);"
       "padding:5px 9px;font-size:12.5px;line-height:1.3;color:var(--ink-soft);white-space:nowrap}.ch-tip b{color:var(--ink);font-size:14px;margin-right:5px}"
       ".ch-tip[hidden]{display:none}"
       ".tvn{display:block;margin-top:6px;font-size:13.5px;color:var(--ink-soft)}.ch-note{margin:8px 0 0;font-size:12px;color:var(--ink-soft)}"
       ".ch-data{margin-top:6px;font-size:13px}.ch-data summary{cursor:pointer;color:var(--ink-soft);font-weight:600}"
       ".ch-data table,.ch-tbl{border-collapse:collapse;margin-top:6px;font-size:13.5px}"
       ".ch-data th,.ch-data td,.ch-tbl th,.ch-tbl td{padding:4px 12px;border-bottom:1px solid var(--line-soft);text-align:left}"
       ".ch-data td.n,.ch-tbl td.n,.ch-tbl th.n{text-align:right;font-variant-numeric:tabular-nums}"
       ".ch-tbl{min-width:100%;font-size:14px}.ch-tbl thead th{background:var(--line-soft);font-weight:700;border-bottom:1px solid #c2c2c2}.ch-tbl tbody th{font-weight:600}"
       "@media(max-width:600px){.ch{padding:12px 12px 8px}.ch-tbl{font-size:13px}.ch-tbl th,.ch-tbl td{padding:4px 7px}.ch-tbl tbody th{white-space:nowrap}}")

# event delegation, so one copy serves every chart on the page; labels go in with textContent
JS = ("<script>(function(){if(window.__chTip)return;window.__chTip=1;"
      "function m(e){return e.target&&e.target.closest?e.target.closest('.ch [data-cv]'):null}"
      "function show(k){var f=k.closest('.ch'),t=f.querySelector('.ch-tip');if(!t)return;t.textContent='';"
      "var b=document.createElement('b');b.textContent=k.getAttribute('data-cv');var s=document.createElement('span');s.textContent=k.getAttribute('data-ct');"
      "t.appendChild(b);t.appendChild(s);t.hidden=false;var F=f.getBoundingClientRect(),r=k.getBoundingClientRect();"
      "var x=(k.classList.contains('ch-bar')?r.right:r.left+r.width/2)-F.left,w=t.offsetWidth;"
      "t.style.left=Math.max(4,Math.min(F.width-w-4,x-w/2))+'px';t.style.top=Math.max(2,r.top-F.top-t.offsetHeight-6)+'px'}"
      "function hide(k){var t=k.closest('.ch').querySelector('.ch-tip');if(t)t.hidden=true}"
      "document.addEventListener('pointerover',function(e){var k=m(e);if(k)show(k)});"
      "document.addEventListener('pointerout',function(e){var k=m(e);if(k&&!k.contains(e.relatedTarget))hide(k)});"
      "document.addEventListener('focusin',function(e){var k=m(e);if(k)show(k)});"
      "document.addEventListener('focusout',function(e){var k=m(e);if(k)hide(k)});})();</script>")


def _n(v):
    return f"{v:g}"


def _data_table(c):
    cats, ser = c["cats"], c["series"]
    head = "".join(f'<th scope="col" class="n">{E(n)}</th>' for n, _ in ser) if len(ser) > 1 else f'<th scope="col" class="n">{E(c["what"].capitalize())}</th>'
    rows = "".join(f'<tr><th scope="row">{E(cat)}</th>' + "".join(f'<td class="n">{_n(v[i])}</td>' for _, v in ser) + "</tr>" for i, cat in enumerate(cats))
    return (f'<details class="ch-data"><summary>📋 Bảng số liệu · table view</summary><table><thead><tr><th scope="col">{E(c.get("cat_head", ""))}</th>'
            f"{head}</tr></thead><tbody>{rows}</tbody></table></details>")


def _legend(c, line=False):
    if len(c["series"]) < 2:
        return ""
    return '<div class="ch-leg">' + "".join(f'<span><i class="s{k + 1}{" ln" if line else ""}"></i>{E(n)}</span>' for k, (n, _) in enumerate(c["series"])) + "</div>"


def _bar(c):
    mx, step, ser, two = c["max"], c["step"], c["series"], len(c["series"]) > 1
    n = round(mx / step)
    rows = []
    for i, cat in enumerate(c["cats"]):
        lanes = ""
        for k, (name, vals) in enumerate(ser):
            v = vals[i]; w = f"{v / mx * 100:.3f}".rstrip("0").rstrip(".") + "%"
            t = f'{c["what"]} · {cat}' + (f" · {name}" if two else "")
            lab = f"{cat}{', ' + name if two else ''}: {_n(v)} {c['what']}"
            lanes += (f'<div class="ch-lane" style="--w:{w}"><span class="ch-bar s{k + 1}" tabindex="0" role="img" aria-label="{E(lab)}" '
                      f'data-cv="{_n(v)}" data-ct="{E(t)}"></span><b class="ch-v" aria-hidden="true">{_n(v)}</b></div>')
        rows.append(f'<div class="ch-row"><span class="ch-lab">{E(cat)}</span><div class="ch-plot">{lanes}</div></div>')
    ticks = "".join(f'<span style="--x:{j / n:.4f}">{_n(j * step)}</span>' for j in range(n + 1))
    return (_legend(c) + f'<div class="ch-hb{" ch-two" if two else ""}" style="--n:{n}">' + "".join(rows)
            + f'<div class="ch-row ch-ax" aria-hidden="true"><span></span><div class="ch-plot">{ticks}</div></div></div>')


def _line(c):
    mx, step, cats, ser = c["max"], c["step"], c["cats"], c["series"]
    n = round(mx / step); cnt = len(cats)
    xs = [(i + 0.5) / cnt * 100 for i in range(cnt)]
    svg, pts, ends = "", "", ""
    for k, (name, vals) in enumerate(ser):
        svg += f'<polyline class="l{k + 1}" vector-effect="non-scaling-stroke" points="' + " ".join(f"{x:.2f},{100 - v / mx * 100:.2f}" for x, v in zip(xs, vals)) + '"/>'
        for x, v, cat in zip(xs, vals, cats):
            t = f'{c["what"]} · {cat}' + (f" · {name}" if len(ser) > 1 else "")
            lab = f"{cat}{', ' + name if len(ser) > 1 else ''}: {_n(v)} {c['what']}"
            pts += (f'<span class="ch-pt s{k + 1}" style="left:{x:.2f}%;bottom:{v / mx * 100:.2f}%" tabindex="0" role="img" aria-label="{E(lab)}" '
                    f'data-cv="{_n(v)}" data-ct="{E(t)}"></span>')
        ends += f'<b class="ch-end" style="left:{xs[-1]:.2f}%;bottom:{vals[-1] / mx * 100:.2f}%" aria-hidden="true">{_n(vals[-1])}</b>'
    ya = "".join(f'<span style="--y:{j / n:.4f}">{_n(j * step)}</span>' for j in range(n + 1))
    xa = "".join(f'<span>{E(cat)}</span>' for cat in cats)
    return (_legend(c, True) + f'<div class="ch-ln" style="--n:{n}"><div class="ch-ya" aria-hidden="true">{ya}</div><div class="ch-lp">'
            f'<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false">{svg}</svg>{pts}{ends}</div>'
            f'<div class="ch-xa" aria-hidden="true">{xa}</div></div>')


def _table(c):
    # columns of numbers are right-aligned, columns of words left-aligned (L41)
    cn = [' class="n"' if j > 0 and all(str(r[j])[:1].isdigit() for r in c["rows"]) else "" for j in range(len(c["cols"]))]
    head = "".join(f'<th scope="col"{cn[j]}>{E(h)}</th>' for j, h in enumerate(c["cols"]))
    body = "".join("<tr>" + "".join((f'<th scope="row">{E(x)}</th>' if j == 0 else f'<td{cn[j]}>{E(x)}</td>') for j, x in enumerate(r)) + "</tr>" for r in c["rows"])
    # 3+ value columns with long row names: let the names wrap on phones, or the last column is out of sight (L35)
    wrap = " ch-wrap" if len(c["cols"]) > 3 and max(len(str(r[0])) for r in c["rows"]) > 18 else ""
    return f'<div class="table-scroll"><table class="ch-tbl{wrap}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


# ---------------- L30+: pie · process · map · mixed (teacher 23/12/2026: cover every IELTS Task 1 type) ----------------
# pie   : dict(kind='pie', title, unit, what, cats=[...], pies=[(caption, [percent per cat])])   1–2 pies, <= 5 parts, each pie = 100
#         colours = validated categorical slots 1–5 in fixed order (same part, same colour in both pies); slots 2–5 are below 3:1
#         on white, so every slice carries its percentage, the legend names every part and the chart has a table view.
# process: dict(kind='process', title, unit, steps=[(icon, label, detail)])                       5–8 stages, read left → right, then right → left
# map   : dict(kind='map', title, unit, cols, rows, maps=[(caption, [(row, col, rowspan, colspan, label, cls)])])  cls: bld grn wat road car emp
# mixed : dict(kind='mixed', title, unit, parts=[chart spec, chart spec])                           e.g. bar chart + table
PIE = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]
NOTE_DIAGRAM = "Practice diagram · Sơ đồ mẫu để luyện viết."
NOTE_MAP = "Practice maps · Bản đồ mẫu để luyện viết, không phải bản đồ thật."
CSS2 = ("<style id=\"chart2-css\">"
        ".ch-pies{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 26px;margin:2px 0 2px}"
        ".ch-pie{margin:0;text-align:center;width:min(100%,240px)}.ch-pie svg{display:block;width:100%;height:auto;overflow:visible}"
        ".ch-pie path{stroke:#fff;stroke-width:2px;stroke-linejoin:round}.ch-pie text{font-family:var(--sans);font-weight:700;fill:#191919;font-variant-numeric:tabular-nums}"
        ".ch-pie figcaption{font-size:13.5px;font-weight:700;margin-top:2px}"
        ".ch .p1{background:#257de0}.ch .p2{background:#f47230}.ch .p3{background:#00b894}.ch .p4{background:#f2a600}.ch .p5{background:#ee7fac}"
        ".ch-proc{list-style:none;margin:16px 0 6px;padding:0;display:grid;grid-template-columns:repeat(var(--c),minmax(0,1fr));gap:26px 34px}"
        ".ch-proc li{position:relative;border:1.5px solid #c2c2c2;border-radius:10px;padding:12px 8px 8px;background:#fff;text-align:center;font-size:13.5px;line-height:1.3}"
        ".ch-proc .ic{display:block;font-size:26px;line-height:1.2}.ch-proc b{display:block}.ch-proc small{display:block;color:var(--ink-soft);font-size:12.5px;margin-top:2px}"
        ".ch-proc .sn{position:absolute;top:-11px;left:-11px;width:22px;height:22px;border-radius:50%;background:var(--ink);color:#fff;font-size:12px;font-weight:700;"
        "display:flex;align-items:center;justify-content:center}"
        ".ch-proc li::after{position:absolute;font-size:19px;line-height:1;color:var(--ink-soft)}"
        ".ch-proc .a-r::after{content:'→';right:-27px;top:50%;transform:translateY(-50%)}.ch-proc .a-l::after{content:'←';left:-27px;top:50%;transform:translateY(-50%)}"
        ".ch-proc .a-d::after{content:'↓';left:50%;bottom:-24px;transform:translateX(-50%)}"
        ".ch-maps{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px 20px;margin:2px 0}"
        ".ch-map{margin:0}.ch-map figcaption{font-size:14px;font-weight:700;text-align:center;margin:0 0 5px}"
        ".ch-mapg{position:relative;display:grid;grid-template-columns:repeat(var(--c),minmax(0,1fr));grid-template-rows:repeat(var(--r),46px);gap:4px;"
        "padding:6px;border:1.5px solid #8f8a80;border-radius:6px;background:#fbfaf7}"
        ".ch-mapg span{display:flex;align-items:center;justify-content:center;text-align:center;font-size:12.5px;line-height:1.2;padding:2px 3px;border-radius:4px;"
        "border:1.5px solid transparent;color:var(--ink);overflow:hidden}"
        ".ch-mapg .bld{background:#efece4;border-color:#8f8a80}.ch-mapg .grn{background:#e1f0da;border-color:#7aa86b}.ch-mapg .wat{background:#dcecf7;border-color:#6f9cc0}"
        ".ch-mapg .road{background:#e6e6e6;font-style:italic;color:var(--ink-soft)}.ch-mapg .car{background:#f6f6f6;border:1.5px dashed #9a9a9a}"
        ".ch-mapg .emp{background:#fff;border:1.5px dashed #b9b9b9;color:var(--ink-soft)}.ch-mapg .let{font-size:16px;font-weight:700;background:#fff;border-color:var(--ink)}"
        ".ch-north{position:absolute;top:-2px;right:-2px;transform:translate(40%,-60%);background:#fff;border:1px solid #8f8a80;border-radius:50%;width:26px;height:26px;"
        "display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;line-height:1;z-index:1}"
        ".ch-mixed .ch-part+.ch-part{margin-top:14px;padding-top:12px;border-top:1px solid var(--line-soft)}.ch-part-t{font-size:14px;font-weight:700;margin:0 0 6px}"
        "@media(max-width:600px){.ch-proc{grid-template-columns:1fr;gap:24px}.ch-proc li{grid-row:auto!important;grid-column:auto!important}"
        ".ch-proc .a-r::after,.ch-proc .a-l::after,.ch-proc .a-d::after{content:'↓';left:50%;right:auto;top:auto;bottom:-23px;transform:translateX(-50%)}"
        ".ch-tbl.ch-wrap tbody th{white-space:normal;min-width:92px}"
        ".ch-proc li:last-child::after{content:none!important}.ch-mapg{grid-template-rows:repeat(var(--r),40px)}.ch-mapg span{font-size:11.5px}}"
        "</style>")


def _pie(c):
    import math
    cats, pies = c["cats"], c["pies"]
    assert len(cats) <= 5, "pie: at most 5 parts"
    figs = []
    for cap, vals in pies:
        assert abs(sum(vals) - 100) < 0.01, ("pie must add up to 100", cap, vals)
        a0, paths, texts = -90.0, "", ""
        for k, (cat, v) in enumerate(zip(cats, vals)):
            if v <= 0: continue
            a1 = a0 + v * 3.6
            x0, y0 = math.cos(math.radians(a0)), math.sin(math.radians(a0))
            x1, y1 = math.cos(math.radians(a1)), math.sin(math.radians(a1))
            d = (f"M0,0 L{x0:.4f},{y0:.4f} A1,1 0 {1 if v > 50 else 0},1 {x1:.4f},{y1:.4f} Z") if v < 100 else "M0,-1 A1,1 0 1,1 0,1 A1,1 0 1,1 0,-1 Z"
            lab = f"{cap}, {cat}: {_n(v)}% of {c['what']}"
            paths += (f'<path d="{d}" fill="{PIE[k]}" vector-effect="non-scaling-stroke" tabindex="0" role="img" aria-label="{E(lab)}" '
                      f'data-cv="{_n(v)}%" data-ct="{E(cat)} · {E(cap)}"></path>')
            am = math.radians((a0 + a1) / 2); r = 0.64 if v >= 9 else 1.2
            texts += f'<text x="{r * math.cos(am):.3f}" y="{r * math.sin(am) + 0.06:.3f}" text-anchor="middle" font-size="0.17">{_n(v)}%</text>'
            a0 = a1
        figs.append(f'<figure class="ch-pie"><svg viewBox="-1.42 -1.32 2.84 2.64" aria-hidden="false" focusable="false">{paths}'
                    f'<g aria-hidden="true">{texts}</g></svg><figcaption>{E(cap)}</figcaption></figure>')
    leg = '<div class="ch-leg">' + "".join(f'<span><i class="p{k + 1}"></i>{E(cat)}</span>' for k, cat in enumerate(cats)) + "</div>"
    return leg + '<div class="ch-pies">' + "".join(figs) + "</div>"


def _pie_table(c):
    head = "".join(f'<th scope="col" class="n">{E(cap)}</th>' for cap, _ in c["pies"])
    rows = "".join(f'<tr><th scope="row">{E(cat)}</th>' + "".join(f'<td class="n">{_n(v[i])}%</td>' for _, v in c["pies"]) + "</tr>" for i, cat in enumerate(c["cats"]))
    return (f'<details class="ch-data"><summary>📋 Bảng số liệu · table view</summary><table><thead><tr><th scope="col">{E(c.get("cat_head", ""))}</th>'
            f"{head}</tr></thead><tbody>{rows}</tbody></table></details>")


def _process(c):
    st = c["steps"]; n = len(st); cols = 3 if n > 4 else n
    lis = []
    for i, (ic, lab, det) in enumerate(st):
        r, k = divmod(i, cols); col = k + 1 if r % 2 == 0 else cols - k
        last = i == n - 1
        arrow = "" if last else ("a-d" if k == cols - 1 else ("a-r" if r % 2 == 0 else "a-l"))
        lis.append(f'<li class="{arrow}" style="grid-row:{r + 1};grid-column:{col}"><span class="sn" aria-hidden="true">{i + 1}</span>'
                   f'<span class="ic" aria-hidden="true">{ic}</span><b>{E(lab)}</b>' + (f"<small>{E(det)}</small>" if det else "") + "</li>")
    return f'<ol class="ch-proc" style="--c:{cols}" aria-label="{n} stages">' + "".join(lis) + "</ol>"


def plan_html(cols, rows, cells, caption=None, north=True):
    """A simple plan / map as a CSS grid; cells = [(row, col, rowspan, colspan, label, cls)] (also used for Listening map labelling)."""
    sp = "".join(f'<span class="{cl}" style="grid-area:{r} / {c} / span {rs} / span {cs}">{E(lab)}</span>' for r, c, rs, cs, lab, cl in cells)
    g = f'<div class="ch-mapg" style="--c:{cols};--r:{rows}">' + (f'<b class="ch-north" aria-label="North">N↑</b>' if north else "") + sp + "</div>"
    return f'<figure class="ch-map">' + (f"<figcaption>{E(caption)}</figcaption>" if caption else "") + g + "</figure>"


def _map(c):
    return '<div class="ch-maps">' + "".join(plan_html(c["cols"], c["rows"], cells, cap) for cap, cells in c["maps"]) + "</div>"


def _mixed(c):
    parts = []
    for k, p in enumerate(c["parts"]):
        body = {"bar": _bar, "line": _line, "table": _table, "pie": _pie}[p["kind"]](p)
        extra = "" if p["kind"] == "table" else (_pie_table(p) if p["kind"] == "pie" else _data_table(p))
        parts.append(f'<div class="ch-part"><p class="ch-part-t">{E(p["title"])}<span class="ch-u">{E(p["unit"])}</span></p>{body}{extra}</div>')
    return '<div class="ch-mixed">' + "".join(parts) + "</div>"


def chart_html(c, cid="ch1"):
    kind = c["kind"]
    body = {"bar": _bar, "line": _line, "table": _table, "pie": _pie, "process": _process, "map": _map, "mixed": _mixed}[kind](c)
    tip = '<div class="ch-tip" hidden></div>'
    extra = ("" if kind in ("table", "process", "map") else tip if kind == "mixed" else
             _pie_table(c) + tip if kind == "pie" else _data_table(c) + tip)
    note = c.get("note", {"process": NOTE_DIAGRAM, "map": NOTE_MAP}.get(kind, NOTE))
    return (f'<figure class="ch ch-is-{kind}" role="group" aria-labelledby="{cid}-t"><figcaption class="ch-t" id="{cid}-t">{E(c["title"])}'
            f'<span class="ch-u">{E(c["unit"])}</span></figcaption>{body}<p class="ch-note">{E(note)}</p>{extra}</figure>')


def chart_numbers(c):
    """Every number a model answer may quote: values, totals, axis steps (used by the IELTS check)."""
    import re
    if c["kind"] == "mixed":
        return set().union(*(chart_numbers(p) for p in c["parts"]))
    if c["kind"] == "pie":
        vals = {float(v) for _, s in c["pies"] for v in s}
        return vals | {float(a + b) for _, s in c["pies"] for i, a in enumerate(s) for b in s[i + 1:]} | {100.0}
    if c["kind"] == "process":
        return {float(len(c["steps"]))} | {float(x) for _, l, d in c["steps"] for x in re.findall(r"\d+", l + " " + (d or ""))}
    if c["kind"] == "map":
        return {float(x) for cap, cells in c["maps"] for x in re.findall(r"\d+", cap + " " + " ".join(str(z[4]) for z in cells))} | {float(len(c["maps"]))}
    if c["kind"] == "table":
        vals = []
        for r in c["rows"]:
            for x in r[1:]:
                try: vals.append(float(str(x).split()[0]))
                except ValueError: pass
        return set(vals)
    vals = [v for _, s in c["series"] for v in s]
    tot = [sum(s) for _, s in c["series"]]
    return set(vals) | set(tot)


def task_text(intro, words="80–100", vn=" Số liệu trong biểu đồ là khảo sát mẫu để luyện viết."):
    """IELTS Academic Task 1 prompt, basic level (vn: last Vietnamese sentence, e.g. for a diagram or a map)."""
    return (f'{intro} {TASK_EN}<br><i>Write {words} words.</i><span class="vn tvn">{TASK_VN}{vn}</span>')


VN_DIAGRAM = " Sơ đồ là ví dụ mẫu để luyện viết."
VN_MAP = " Hai bản đồ là ví dụ mẫu để luyện viết, không phải bản đồ thật."
KIND = {"bar": "bar chart", "line": "line graph", "table": "table", "pie": "pie chart", "process": "process diagram", "map": "map", "mixed": "bar chart and table"}


def kind_name(c):
    """English name of the Task 1 visual, e.g. 'pie charts', 'bar chart and table'."""
    k = c["kind"]
    if k == "pie": return "pie charts" if len(c["pies"]) > 1 else "pie chart"
    if k == "map": return "maps" if len(c["maps"]) > 1 else "map"
    if k == "mixed": return " and ".join(KIND[p["kind"]] for p in c["parts"])
    return KIND[k]


def tab_name(c):
    """Writing subtab / panel label: chart, diagram or map."""
    return {"process": "diagram", "map": "map"}.get(c["kind"], "chart") if c else "chart"


def kw(words):
    """Keyword chips under "What to write" (IELTS phrases + lesson words)."""
    return ('<div class="kw"><span class="kw-h">🔑 Keywords</span>' + "".join(f"<span>{w}</span>" for w in words) + "</div>") if words else ""


def writing_html(sid, W, wid, kind, on):
    """One Writing sub-panel (Task 1 or Task 2). Task 1 shows W['chart'] under the task box."""
    rows = "".join(f"<tr><td><b>{r[0]}</b></td><td>{r[1]}{kw(r[3] if len(r) > 3 else [])}</td><td>{r[2]}</td></tr>" for r in W["outline"])
    mins = W["secs"] // 60
    model = "".join(f"<p>{p}</p>" for p in W["model"])
    ch = W.get("chart")
    strand = f"Task 1 · {kind_name(ch)}" if ch else kind
    fig = (chart_html(ch, f"ch-{wid}") + JS) if ch else ""
    return (f'<div class="sub{" on" if on else ""}" id="s-{sid}"><p class="strand">Writing</p><h3 class="subhead-title">{W["sub"]}</h3>'
            f'<article class="card"><p class="strand">Writing {strand} · about {mins} minutes</p><h3>{W["h"]}</h3>'
            f'<div class="ibox"><span class="ihead">TASK</span>{W["task"]}</div>' + fig
            + '<h3 class="sec">1 · Plan with the outline</h3><div class="table-scroll"><table class="gt"><thead><tr><th scope="col">Part</th>'
            '<th scope="col">What to write</th><th scope="col">Ask yourself</th></tr></thead><tbody>' + rows + "</tbody></table></div>"
            f'<textarea class="notes" id="{wid}-plan" aria-label="Plan" placeholder="Your plan: key ideas for each part (notes only)."></textarea>'
            f'<h3 class="sec">2 · Write your answer</h3><p><span class="timer" data-secs="{W["secs"]}">⏱ <span>writing</span><output>{mins}:00</output>'
            '<button type="button" data-start>▶ Start</button><button type="button" data-stop>Reset</button></span></p>'
            f'<textarea class="essay" id="{wid}" data-min="{W["mn"]}" data-max="{W["mx"]}" aria-label="Your writing" placeholder="Write your full answer here."></textarea>'
            f'<div class="actions"><output>0 words</output><button class="download" type="button" data-target="{wid}">Download .txt (text + feedback)</button></div>'
            f'<h3 class="sec">3 · Feedback</h3><div class="fbbox"><textarea class="notes" id="{wid}-fb" aria-label="Feedback" placeholder="Feedback: one strong sentence ✔ · one to improve ✎ · one new word ➕"></textarea></div>'
            f'<details class="model"><summary>📄 Bài mẫu hoàn chỉnh · Full model answer (mở sau khi viết xong)</summary><div class="answer">{model}</div></details></article></div>')


PANEL_TAG = "Task 1 chart (80–100) · Task 2 opinion (150–180)"
PANEL_TAG_29 = "Task 1 chart (100–120) · Task 2 opinion (180–220)"


_NW = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                                     "seventeen eighteen nineteen twenty".split())}
_NW.update({"thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90, "hundred": 100})


def model_numbers(text):
    """Numbers quoted in a model paragraph (digits and number words; class names, weeks and clock times skipped)."""
    import re
    t = re.sub(r"Class \w+|Grade \d+|\bat one \w+|Weeks? \d+( and \d+)?|\d+ ?(a\.m\.|p\.m\.)|half past \w+|\w+ o’clock|\b\w+ and half past", " ", text)
    out = []
    for w in re.findall(r"[A-Za-z]+(?:-[a-z]+)?|\d+(?:\.\d+)?", t):
        lw = w.lower()
        if w[0].isdigit(): out.append(float(w))
        elif lw in _NW: out.append(float(_NW[lw]))
        elif "-" in lw and all(x in _NW for x in lw.split("-")): out.append(float(sum(_NW[x] for x in lw.split("-"))))
    return out
