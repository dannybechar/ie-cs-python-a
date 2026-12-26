"""Build one self-contained HTML slide deck beside every lesson page.

    pip install -r requirements.txt
    python -I build_decks.py            # rebuilds units/*/lessons/L*.html from the matching L*.md
    python -I build_decks.py --check    # exit 1 if any .html is missing or out of date

The Markdown lesson page (the student-facing Hebrew lab brief) is the source of truth; the HTML is generated.
Rules (docs/standards/README.md): one inline file, no external resources, light/dark, phone layout,
one slide per printed page, student-safe (sections headed Solution / Answer / Key / Teacher are dropped),
board-style card deck with animated transitions and a reveal-on-keypress answer panel per slide, sourced
*only* from an optional, teacher-only sibling answers file (never printed, never built from the lesson
page itself) -- see "load_board_answers" below.
"""
import html
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[2]
TEACHER_HEADING = re.compile(r"(?i)\b(solutions?|answers?|answer key|key|teacher)\b|פתרון|תשובה|תשובות|מפתח|למורה|הערת מורה")

CSS = """
:root{color-scheme:light;--bg:#f9fafb;--card:#fff;--fg:#111827;--muted:#6b7280;--line:#e5e7eb;--accent:#2563eb;--accent-soft:#eff6ff;
--code:#f3f4f6;--note:#eff6ff;--tip:#ecfdf5;--warn:#fffbeb;--ans-bg:#ecfdf5;--ans-fg:#047857;--ans-line:#a7f3d0}
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{background:var(--bg);color:var(--fg);font:18px/1.6 "Segoe UI","Heebo",Arial,sans-serif}
.deck{display:flex;flex-direction:column;height:100%}
main{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:16px}
.stage{position:relative;width:100%;max-width:980px;height:100%;max-height:820px}
.slide{position:absolute;inset:0;background:var(--card);border:1px solid var(--line);border-radius:14px;
box-shadow:0 1px 3px rgba(17,24,39,.08);overflow:auto;padding:22px 30px;opacity:0;pointer-events:none;
transition:opacity .25s ease,transform .25s ease;transform:translateY(6px)}
.slide.on{opacity:1;pointer-events:auto;transform:translateY(0)}
h1{font-size:2em;margin:.2em 0}
h2{font-size:1.4em;margin:0 0 .6em;padding-bottom:.3em;color:var(--fg);border-bottom:3px solid var(--accent)}
table{border-collapse:collapse;width:100%;margin:.6em 0}th,td{border:1px solid var(--line);padding:6px 10px;text-align:start;unicode-bidi:plaintext}
th{background:var(--code)}
pre{direction:ltr;text-align:left;background:var(--code);border:1px solid var(--line);border-radius:8px;padding:10px 14px;overflow:auto;font-size:.92em}
code{display:inline-block;direction:ltr;unicode-bidi:isolate;background:var(--code);border-radius:4px;padding:0 4px;font-family:Consolas,"Courier New",monospace}
pre code{background:none;padding:0}
.alert{border-inline-start:5px solid var(--accent);background:var(--note);border-radius:8px;padding:6px 14px;margin:.8em 0}
.alert.tip{background:var(--tip)}.alert.warning,.alert.caution{background:var(--warn)}
.alert .t{font-weight:700;display:block;color:var(--muted);font-size:.8em;letter-spacing:.04em}
.quiz-row{display:flex;gap:20px;align-items:flex-start}
.quiz-row>.qcol{flex:1;min-width:0}
.reveal-btn{display:block;margin:.9em 0 .3em;font:inherit;font-size:.85em;font-weight:700;padding:7px 18px;
border-radius:8px;border:1px solid var(--accent);background:var(--card);color:var(--accent);cursor:pointer}
.reveal-btn:hover{background:var(--accent-soft)}
.ans{display:none;border:1px solid var(--ans-line);background:var(--ans-bg);border-radius:10px;padding:10px 16px;margin:.4em 0}
.ans.shown{display:block}
.ans .tag{display:inline-block;font-size:.72em;font-weight:800;color:var(--ans-fg);background:var(--card);
border:1px solid var(--ans-line);border-radius:999px;padding:1px 10px;margin-bottom:.4em}
.ans p:first-of-type{margin-top:0}
.ans pre,.ans table{background:var(--card)}
nav{flex:0 0 auto;display:flex;align-items:center;justify-content:center;gap:14px;padding:9px 16px;
border-top:1px solid var(--line);background:var(--card)}
button{font:inherit}
nav button{padding:8px 20px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--fg);cursor:pointer}
nav button:hover{border-color:var(--accent);color:var(--accent)}
#pos{min-width:5.5em;text-align:center;color:var(--muted);direction:ltr;unicode-bidi:isolate;font-weight:600}
#hint{font-size:.78em;color:var(--muted)}
@media (max-width:600px){body{font-size:16px}.slide{padding:14px}main{padding:8px}.quiz-row{flex-direction:column}}
@media print{html,body{height:auto}body{background:#fff;color:#000;font-size:14pt}nav{display:none}.deck,main,.stage{display:block;padding:0;max-height:none}
.slide{position:static;display:block!important;opacity:1!important;transform:none!important;max-width:none;border:0;border-radius:0;
padding:0;overflow:visible;page-break-after:always;break-after:page}
.slide:last-child{page-break-after:auto}.alert,pre,th,code{background:#fff!important;border:1px solid #999}
.quiz-row{display:block!important}.ans-col{display:none!important}}
"""

JS = """
(function(){var s=[].slice.call(document.querySelectorAll('.slide')),i=0,pos=document.getElementById('pos');
function show(n){i=Math.max(0,Math.min(s.length-1,n));s.forEach(function(e,k){e.classList.toggle('on',k===i)});s[i].scrollTop=0;
pos.textContent=(i+1)+' / '+s.length;try{history.replaceState(null,'','#'+(i+1))}catch(e){}}
function advance(){show(i+1)}function back(){show(i-1)}
function toggleReveal(){var box=s[i].querySelector('.ans');if(!box)return;box.classList.toggle('shown')}
document.getElementById('prev').onclick=back;document.getElementById('next').onclick=advance;
document.addEventListener('click',function(e){if(e.target.classList.contains('reveal-btn'))toggleReveal()});
document.addEventListener('keydown',function(e){var k=e.key;
if(k==='ArrowLeft'||k==='PageDown'){e.preventDefault();advance()}
else if(k==='ArrowRight'||k==='PageUp'){e.preventDefault();back()}
else if(k===' '||k==='Enter'||k==='r'||k==='R'){e.preventDefault();toggleReveal()}});
var h=parseInt((location.hash||'').slice(1),10);show(h>0?h-1:0)})();
"""


def split_sections(text):
    """Split at '## ' headings, ignoring lines inside code fences. Returns (intro, [(heading, body)])."""
    intro, sections, cur, fence = [], [], None, False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            cur = [line[3:].strip(), []]
            sections.append(cur)
            continue
        (cur[1] if cur else intro).append(line)
    return "\n".join(intro), [(h, "\n".join(b)) for h, b in sections]


def alerts_to_html(md_text):
    """Turn each '> [!TYPE]' blockquote group into an explicit alert container (consecutive alerts stay separate)."""
    out, quote, fence = [], [], False

    def flush():
        if not quote:
            return
        groups, cur = [], None
        for ln in quote:
            body = ln[1:][1:] if ln[1:].startswith(" ") else ln[1:]
            m = re.match(r"\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", body, re.I)
            if m:
                cur = [m.group(1).upper(), []]
                groups.append(cur)
            elif cur is None:
                cur = ["", []]
                groups.append(cur)
                cur[1].append(body)
            else:
                cur[1].append(body)
        for kind, lines in groups:
            if kind:
                out.extend(['<div class="alert %s" markdown="1">' % kind.lower(), '<span class="t">%s</span>' % kind, ""] + lines + ["", "</div>", ""])
            else:
                out.extend(["> " + x for x in lines] + [""])
        quote.clear()

    for line in md_text.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and line.startswith(">"):
            quote.append(line)
            continue
        flush()
        out.append(line)
    flush()
    return "\n".join(out)


def render(md_text):
    md_text = alerts_to_html(md_text)
    md_text = re.sub(r'<div dir="rtl">', '<div dir="rtl" markdown="1">', md_text)
    out = markdown.markdown(md_text, extensions=["tables", "fenced_code", "md_in_html", "sane_lists"])
    out = out.replace(' markdown="1"', "")
    return out


def load_board_answers(md_path):
    """Load the optional teacher-only reveal content for a lesson's board deck.

    Lives at units/<unit>/teacher/<stem>-board-answers.md, keyed by the exact '## ' heading text
    it answers. The file's own leading text (title, notes to the teacher) is documentation, not a
    reveal for the lesson's intro slide, so only its '## ' sections are used. Returns {} if absent --
    a lesson with no such file renders with no reveal panels, same as before this feature existed.
    """
    path = md_path.parents[1] / "teacher" / (md_path.stem + "-board-answers.md")
    if not path.exists():
        return {}
    _, sections = split_sections(path.read_text(encoding="utf-8"))
    return dict(sections)


def reveal_html(answer_md):
    return (
        '<div class="qcol ans-col"><button class="reveal-btn" type="button">הצג תשובה</button>'
        '<div class="ans"><span class="tag">תשובה</span>%s</div></div>' % render(answer_md)
    )


HEADING_RE = re.compile(r"(<h2[^>]*>.*?</h2>)\s*(.*)", re.S)


def build(md_path):
    text = md_path.read_text(encoding="utf-8")
    intro, sections = split_sections(text)
    m = re.search(r"^# (.+)$", intro, re.M)
    title = m.group(1).strip() if m else md_path.stem
    answers = load_board_answers(md_path)
    slides = [render(intro)]
    for heading, body in sections:
        if TEACHER_HEADING.search(heading):
            continue
        full = render("## %s\n\n%s" % (heading, body))
        if heading in answers:
            hm = HEADING_RE.match(full)
            h2_html, rest_html = hm.groups() if hm else ("", full)
            slide = h2_html + '<div class="quiz-row"><div class="qcol">%s</div>%s</div>' % (rest_html, reveal_html(answers[heading]))
        else:
            slide = full
        slides.append(slide)
    body = "\n".join('<section class="slide">\n%s\n</section>' % s for s in slides)
    return (
        '<!doctype html>\n<html lang="he" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="color-scheme" content="light only">\n'
        "<title>%s</title>\n<style>%s</style>\n</head>\n<body>\n<div class=\"deck\">\n<main><div class=\"stage\">\n%s\n</div></main>\n"
        '<nav><button id="prev" type="button">הקודם</button><span id="pos"></span>'
        '<span id="hint">רווח/Enter להצגת תשובה &middot; &#8592; &#8594; לדפדוף</span>'
        '<button id="next" type="button">הבא</button></nav>\n</div>\n<script>%s</script>\n</body>\n</html>\n'
        % (html.escape(title), CSS, body, JS)
    )


if __name__ == "__main__":
    check = "--check" in sys.argv
    bad = 0
    pages = sorted((ROOT / "units").glob("*/lessons/L*.md"))
    for md_path in pages:
        target = md_path.with_suffix(".html")
        new = build(md_path)
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != new:
                print("OUT OF DATE:", target.relative_to(ROOT).as_posix())
                bad += 1
        else:
            target.write_text(new, encoding="utf-8", newline="\n")
    print("%d lesson pages, %s" % (len(pages), "%d out of date" % bad if check else "decks written"))
    sys.exit(1 if bad else 0)
