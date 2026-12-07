"""Build the Air India page and its single Work tile.

The page holds one full case study (FEATURED) and links to a short page for
each other project. It shares the site's header, themes and footer (taken from
athangudi.html). Sections not yet written show as clearly marked
placeholders, so they are easy to spot and replace.

Run:  python3 tools/make_projects.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PROJECTS = [
    {
        "slug": "reconciliation",
        "tile_title": "Reconciliation Tool",
        "tile_desc": "An in-house tool for reconciling consumer transactions.",
        "tile": "sampangi",
        "title": "Financial Reconciliation Tool",
        "tag": "Air India · 0→1",
        "summary": "An in-house reconciliation tool, built to replace an off-the-shelf one, with an experience tailored to consumer transactions.",
        "before": "Reconciliation ran on an off-the-shelf tool that was not built around the way consumer transactions needed to be checked and matched.",
        "after": "I designed an in-house tool from 0 to 1, replacing the existing one with an improved user experience tailored to consumer transactions.",
    },
    {
        "slug": "ground-allocation",
        "tile_title": "Ground Staff Allocation",
        "tile_desc": "Live staff allocation that responds to flight changes.",
        "tile": "kolam",
        "title": "Flight Ops & Ground Staff Allocation",
        "tag": "Air India · 0→1",
        "summary": "A platform for dynamically allocating flight operations and ground staff as flights and availability change.",
        "before": "Allocation was a fully offline process, which made it hard to re-allocate staff dynamically when incoming flights changed or staff availability shifted.",
        "after": "I designed a 0-to-1 platform that brings allocation online, so it can respond to flight changes and staff availability as they happen.",
    },
    {
        "slug": "cabin-observations",
        "tile_title": "Cabin Observations",
        "tile_desc": "Adding cabin observations through vector search.",
        "tile": "nakshatra",
        "title": "Cabin Execution App: Observations",
        "tag": "Air India · Feature",
        "summary": "Letting cabin crew add observations through vector search, instead of choosing categories one by one.",
        "before": "Cabin executives had to add observation categories manually, one by one.",
        "after": "I designed a feature that lets them add observations through a vector search, finding the right categories from what they describe.",
    },
    {
        "slug": "fraud-early-warning",
        "tile_title": "Fraud Early Warning",
        "tile_desc": "Spotting fraudulent agents and transactions in real time.",
        "tile": "maanga",
        "title": "Fraud Early-Warning System",
        "tag": "Air India · 0→1",
        "summary": "A first-in-industry early-warning system that identifies fraudulent agents and transactions in real time.",
        "before": "[Placeholder: how fraudulent agents and transactions were identified before, and what that made difficult.]",
        "after": "I designed, from 0 to 1, a first-in-industry early-warning system for identifying fraudulent agents and transactions in real time.",
    },
]

FEATURED = "ground-allocation"     # which project gets the full case study

PH = '<span class="ph" title="Placeholder: replace this">{}</span>'


def ph_block(text):
    return f'<div class="ph-block" role="note"><span class="ph-block__tag">Placeholder</span>{text}</div>'


def grid(current):
    """2 x 2 grid of every Air India project; the current one is marked."""
    cards = []
    for p in PROJECTS:
        href = "air-india.html" if p["slug"] == FEATURED else f"air-india-{p['slug']}.html"
        tag = "Case study" if p["slug"] == FEATURED else p["tag"]
        cur = ' aria-current="page"' if p["slug"] == current else ""
        cards.append(f'''        <li><a class="pcard" href="{href}"{cur}>
          <span class="pcard__tile" aria-hidden="true"><img class="art-dark" src="assets/tiles/{p["tile"]}.svg" alt="" width="400" height="400"><img class="art-light" src="assets/tiles/light/{p["tile"]}.svg" alt="" width="400" height="400"></span>
          <span class="pcard__tag">{tag}</span>
          <span class="pcard__title">{p["title"]}</span>
          <span class="pcard__go">{"You are here" if cur else "Open"}<svg aria-hidden="true"><use href="#arrow"/></svg></span>
        </a></li>''')
    return f'''    <nav class="more" aria-labelledby="more">
      <h2 id="more">Projects at Air India</h2>
      <ul class="pgrid" role="list">
{chr(10).join(cards)}
      </ul>
    </nav>
'''


def gist_page(p, top, bottom):
    others = [q for q in PROJECTS if q["slug"] not in (FEATURED, p["slug"])]
    before = PH.format(p["before"]) if p["before"].startswith("[") else p["before"]
    rest = "\n".join(f'''        <li><a href="air-india-{q["slug"]}.html"><span class="more__tag">{q["tag"]}</span><span class="more__title">{q["title"]}</span><svg aria-hidden="true"><use href="#arrow"/></svg></a></li>''' for q in others)
    f = next(q for q in PROJECTS if q["slug"] == FEATURED)
    body = f'''<main class="article case" id="article">
    <a class="back-link" href="air-india.html"><svg aria-hidden="true"><use href="#arrow"/></svg>Projects with Air India Ltd.</a>

    <header class="case__head">
      <p class="article__kicker">{p["tag"]}</p>
      <h1>{p["title"]}</h1>
      <p class="case__summary">{p["summary"]}</p>
    </header>

    <section class="case__section">
      <h2>Before</h2>
      <p>{before}</p>
    </section>
    <section class="case__section">
      <h2>What I did</h2>
      <p>{p["after"]}</p>
      {ph_block("Optional: one or two images, and a line on the outcome.")}
    </section>

{grid(p["slug"])}  </main>'''
    top = re.sub(r"<title>.*?</title>", f"<title>{p['title']} — Harini</title>", top)
    top = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{p["summary"]}">', top)
    return top + body + bottom


# Other Work projects: each gets a tile and its own placeholder case-study page.
CASES = [
    {
        "slug": "helio-know",
        "tile": "nakshatra",
        "logo": ("nasa-jpl", "NASA Jet Propulsion Laboratory (JPL) logo"),
        "title": "Helio-Know",
        "subtitle": "Semantic science discovery tool",
        "tile_desc": "A semantic discovery tool for heliophysics researchers, with NASA JPL.",
        "tag": "NSF-supported · Ongoing",
        "summary": "A semantic science discovery tool that helps heliophysics researchers work at the frontier of science discovery.",
        "meta": [("Role", "UIX / information design"), ("Team", "Gracia and me"), ("Collaborator", "Ryan, JPL, NASA"), ("Supported by", "National Science Foundation (NSF), USA")],
        "did": "As a team of UIX and information designers, Gracia and I are working together to bring this tool to life, in collaboration with Ryan from JPL, NASA, to empower heliophysics researchers at the frontier of science discovery. The project is supported by the National Science Foundation (NSF), USA.",
    },
    {
        "slug": "ikshana",
        "tile": "thamarai",
        "logo": ("dm-iisc", "Department of Design and Manufacturing (DM), Indian Institute of Science (IISc) logo"),
        "title": "Ikshana",
        "subtitle": "Smart garment for women’s health",
        "tile_desc": "Digital experience for at-home pelvic floor re-education with EMG biofeedback.",
        "tag": "With the Indian Institute of Science",
        "summary": "Digital experience design for a smart garment that supports at-home pelvic floor re-education using EMG biofeedback.",
        "meta": [("Role", None), ("Team", None), ("Collaborator", "Indian Institute of Science"), ("Timeline", None)],
        "did": "I designed the digital experience for at-home pelvic floor re-education using EMG biofeedback, working with the Indian Institute of Science.",
    },
]


def case_tile(c):
    t = c["tile"]
    return f'''          <li class="tile" style="--art: url(assets/tiles/{t}.svg); --art-light: url(assets/tiles/light/{t}.svg)">
            <div class="tile__inner">
              <div class="tile__face tile__front"><img class="art-dark" src="assets/tiles/{t}.svg" alt="" width="400" height="400"><img class="art-light" src="assets/tiles/light/{t}.svg" alt="" width="400" height="400"></div>
              <div class="tile__face tile__back">
                <h3 class="tile__title">{c["title"]}</h3>
                <p class="tile__desc">{c["tile_desc"]}</p>
                <a class="tile__link" href="project-{c["slug"]}.html"><span class="sr-only">View project: {c["title"]}</span><svg aria-hidden="true"><use href="#arrow"/></svg></a>
              </div>
            </div>
          </li>
'''

# ---------------------------------------------------------------- layout --
# Case-study layout: breadcrumb and a sticky section list on the left; a wide
# hero, a large serif title and a row of project details; then sections, each
# with a small label, a headline statement, a grey lede and supporting blocks.

def ph(text):
    return PH.format(text)


def cols(items, n=3):
    cells = "".join(f'<div><h3 class="cs-mini">{t}</h3><p>{d}</p></div>' for t, d in items)
    return f'<div class="cs-cols cs-cols--{n}">{cells}</div>'


def panel(tag, hint):
    return (f'<figure class="cs-panel"><figcaption class="cs-tag">{tag}</figcaption>'
            f'<div class="cs-panel__ph">{ph(hint)}</div></figure>')


def pair(a, b):
    return (f'<div class="cs-pair"><figure class="cs-panel cs-panel--tall"><div class="cs-panel__ph">{ph(a)}</div></figure>'
            f'<figure class="cs-panel cs-panel--tall"><div class="cs-panel__ph">{ph(b)}</div></figure></div>')


def side(rows):
    out = ""
    for img, title, text in rows:
        out += (f'<div class="cs-side"><figure class="cs-panel cs-panel--tall"><div class="cs-panel__ph">{ph(img)}</div></figure>'
                f'<div class="cs-side__text"><h3 class="cs-mini">{title}</h3><p>{text}</p></div></div>')
    return out


def quote(text):
    return f'<blockquote class="cs-quote"><p>{text}</p></blockquote>'


def section(sid, label, headline, lede, body=""):
    return f'''      <section class="cs-sec" id="{sid}" aria-labelledby="{sid}-h">
        <p class="cs-label">{label}</p>
        <h2 id="{sid}-h">{headline}</h2>
        <p class="cs-lede">{lede}</p>
        {body}
      </section>
'''


def default_sections(problem, solution, overview_q):
    P = ph
    return [
        ("overview", "Overview", overview_q, P("One or two sentences: the team, the goal and the timeframe."),
         cols([(P("Focus 1"), P("What this part of the work involved.")), (P("Focus 2"), P("What this part of the work involved.")), (P("Focus 3"), P("What this part of the work involved."))])
         + f'<h3>{P("Problem: a one-line statement of the problem.")}</h3><p class="cs-body">{problem}</p>'
         + panel("THE BEFORE STATE", "A diagram of how things worked before")),
        ("solution", "Solution", P("Introducing the product, in one line"), solution,
         pair("Key screen", "Key screen")),
        ("flows", "Core Flows", P("The main things people can now do"), P("A short line framing the flows below."),
         side([("Flow screen", P("Flow 1"), P("What it lets people do.")), ("Flow screen", P("Flow 2"), P("What it lets people do."))])),
        ("research", "Research", P("What we learned about the people and the system"), P("How you researched: interviews, shadowing, data, field visits."),
         panel("RESEARCH", "Photos, notes or a synthesis board")),
        ("decisions", "Design Decisions", P("The most important decision, as a statement"), P("Why you made it, and what you traded off."),
         panel("SYSTEMS MAP", "A map of the system or the information architecture")
         + quote(P("A one-line trade-off or principle you held to."))),
        ("outcome", "Outcome", P("What changed"), P("Results, adoption or feedback you can share."),
         cols([(P("Metric"), P("What it measures")), (P("Metric"), P("What it measures")), (P("Metric"), P("What it measures"))])),
        ("reflection", "Reflection", "What I learned", "",
         cols([(P("A lesson."), P("What you would carry into the next project.")), (P("A lesson."), P("What you would do differently."))], n=2)),
    ]


def cs_page(top, bottom, *, title_tag, desc, crumbs, hero, kicker, title, meta, sections, tail):
    toc = "".join(f'<li><a href="#{sid}">{label}</a></li>' for sid, label, *_ in sections)
    crumb = " <span aria-hidden=\"true\">/</span> ".join(
        f'<a href="{h}">{t}</a>' if h else f'<span aria-current="page">{t}</span>' for t, h in crumbs)
    metas = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in meta)
    secs = "".join(section(*x) for x in sections)
    body = f'''<main class="cs" id="article">
    <nav class="cs-crumb" aria-label="Breadcrumb"><svg aria-hidden="true"><use href="#arrow"/></svg>{crumb}</nav>
    <nav class="cs-toc" aria-label="On this page"><ol>{toc}</ol></nav>
    <div class="cs-main">
      {hero}
      <header class="cs-head">
        <p class="cs-kicker">{kicker}</p>
        <h1>{title}</h1>
        <dl class="cs-meta">{metas}</dl>
      </header>
{secs}{tail}
    </div>
  </main>'''
    top = re.sub(r"<title>.*?</title>", f"<title>{title_tag} — Harini</title>", top)
    top = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', top)
    return top + body + bottom


def gradient_hero(title, logo=None):
    lg = (f'<img class="cs-hero__logo" src="assets/logos/{logo[0]}.webp" alt="{logo[1]}" height="160">' if logo else "")
    return f'<figure class="cs-hero cs-hero--gradient"><span class="cs-hero__title">{title}</span>{lg}</figure>'


def page(top, bottom):
    f = next(p for p in PROJECTS if p["slug"] == FEATURED)
    problem = ph(f["before"]) if f["before"].startswith("[") else f["before"]
    hero = ('<figure class="cs-hero"><img src="assets/air-india.webp" width="800" height="450" '
            'alt="Air India brand artwork: the Air India wordmark on a deep red and aubergine background with a gold window frame."></figure>')
    return cs_page(top, bottom,
        title_tag="Projects with Air India Ltd.", desc="Product design work at Air India Ltd.: a case study and other projects.",
        crumbs=[("Work", "index.html#work"), ("Air India", None)],
        hero=hero, kicker="Air India Ltd. · Case study", title=f["title"],
        meta=[("Role", ph("To add")), ("Timeline", ph("To add")), ("Scope", "Product design · 0→1")],
        sections=default_sections(problem, f["after"], ph("The question this project set out to answer")),
        tail=grid(FEATURED).replace('<nav class="more"', '<nav class="more cs-more" id="featured-more"'))


def case_page(c, top, bottom):
    order = [("air-india.html", "Projects with Air India Ltd.")] + [(f"project-{x['slug']}.html", x["title"]) for x in CASES]
    i = [h for h, _ in order].index(f"project-{c['slug']}.html")
    nxt = order[(i + 1) % len(order)]
    meta = [(k, v if v else ph("To add")) for k, v in c["meta"]]
    tail = f'''      <nav class="case__next" aria-label="Next project">
        <span>Next project</span>
        <a href="{nxt[0]}">{nxt[1]}<svg aria-hidden="true"><use href="#arrow"/></svg></a>
      </nav>'''
    return cs_page(top, bottom,
        title_tag=f"{c['title']}: {c['subtitle']}", desc=c["summary"],
        crumbs=[("Work", "index.html#work"), (c["title"], None)],
        hero=gradient_hero(c["title"], (c["logo"][0], c["logo"][1].replace(" logo", ""))),
        kicker=c["tag"], title=c["subtitle"][0].upper() + c["subtitle"][1:],
        meta=meta,
        sections=default_sections(ph("Who this is for, and what was hard for them before."), c["did"], ph("The question this project set out to answer")),
        tail=tail)



TILE = '''          <li class="tile" style="--art: url(assets/tiles/sampangi.svg); --art-light: url(assets/tiles/light/sampangi.svg)">
            <div class="tile__inner">
              <div class="tile__face tile__front"><img class="art-dark" src="assets/tiles/sampangi.svg" alt="" width="400" height="400"><img class="art-light" src="assets/tiles/light/sampangi.svg" alt="" width="400" height="400"></div>
              <div class="tile__face tile__back">
                <h3 class="tile__title">Projects with Air India Ltd.</h3>
                <p class="tile__desc">Airline operations, finance and fraud: one case study, three in brief.</p>
                <a class="tile__link" href="air-india.html"><span class="sr-only">View: Projects with Air India Ltd.</span><svg aria-hidden="true"><use href="#arrow"/></svg></a>
              </div>
            </div>
          </li>
'''


if __name__ == "__main__":
    shell = (ROOT / "athangudi.html").read_text()
    top = shell[: shell.index('<main class="article"')]
    bottom = shell[shell.index("</main>") + len("</main>"):]
    (ROOT / "air-india.html").write_text(page(top, bottom))
    print("wrote air-india.html")
    for p in PROJECTS:
        if p["slug"] != FEATURED:
            (ROOT / f"air-india-{p['slug']}.html").write_text(gist_page(p, top, bottom))
            print("wrote", f"air-india-{p['slug']}.html")

    idx = (ROOT / "index.html").read_text()
    start = idx.index('<ul class="tiles tiles--work" role="list">\n') + len('<ul class="tiles tiles--work" role="list">\n')
    end = idx.index("        </ul>", start)
    idx = idx[:start] + TILE + "".join(case_tile(c) for c in CASES) + idx[end:]
    (ROOT / "index.html").write_text(idx)
    for c in CASES:
        (ROOT / f"project-{c['slug']}.html").write_text(case_page(c, top, bottom))
        print("wrote", f"project-{c['slug']}.html")
    print("Work tiles: Air India +", ", ".join(c["title"] for c in CASES))
