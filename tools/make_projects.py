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
        href = "air-india.html#featured" if p["slug"] == FEATURED else f"air-india-{p['slug']}.html"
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


def page(top, bottom):
    f = next(p for p in PROJECTS if p["slug"] == FEATURED)
    others = [p for p in PROJECTS if p["slug"] != FEATURED]
    before = PH.format(f["before"]) if f["before"].startswith("[") else f["before"]
    meta = "".join(f'<div><dt>{k}</dt><dd>{PH.format("To add")}</dd></div>' for k in ["Role", "Team", "Timeline", "Platform"])
    links = "\n".join(f'''        <li><a href="air-india-{p["slug"]}.html"><span class="more__tag">{p["tag"]}</span><span class="more__title">{p["title"]}</span><svg aria-hidden="true"><use href="#arrow"/></svg></a></li>''' for p in others)
    section = lambda h, hint: f'''      <section class="case__section">
        <h3>{h}</h3>
        {ph_block(hint)}
      </section>
'''
    body = f'''<main class="article case" id="article">
    <a class="back-link" href="index.html#work"><svg aria-hidden="true"><use href="#arrow"/></svg>Back to the work</a>

    <header class="case__head">
      <p class="article__kicker">Work · Air India Ltd.</p>
      <h1>Projects with Air India Ltd.</h1>
      <figure class="brand-banner"><img src="assets/air-india.webp" width="800" height="450" alt="Air India brand artwork: the Air India wordmark on a deep red and aubergine background with a gold window frame."></figure>
      {ph_block("A two-line introduction: your role at Air India, the years, and the kind of problems you worked on.")}
    </header>

    <article class="case__study" aria-labelledby="featured">
      <p class="article__kicker">Case study</p>
      <h2 id="featured">{f["title"]}</h2>
      <p class="case__summary">{f["summary"]}</p>
      <dl class="case__meta">{meta}</dl>

      <figure class="case__hero">
        <img class="art-dark" src="assets/tiles/{f["tile"]}.svg" alt="" width="400" height="400">
        <img class="art-light" src="assets/tiles/light/{f["tile"]}.svg" alt="" width="400" height="400">
        <figcaption>{PH.format("Hero image: a key screen or the product in use")}</figcaption>
      </figure>

      <section class="case__section">
        <h3>The problem</h3>
        <p>{before}</p>
      </section>
      <section class="case__section">
        <h3>What I did</h3>
        <p>{f["after"]}</p>
        {ph_block("Your role and the key decisions you made, in two or three short paragraphs.")}
      </section>
{section("Process", "Research, mapping, design and testing: what you learned at each step. Add 2–4 images or diagrams with captions.")}{section("Outcome", "What changed after launch: measurable results where you can share them, or qualitative feedback from users.")}{section("Reflection", "What you would do differently, or what this project taught you.")}    </article>

{grid(FEATURED)}  </main>'''
    top = re.sub(r"<title>.*?</title>", "<title>Projects with Air India Ltd. — Harini</title>", top)
    top = re.sub(r'<meta name="description" content="[^"]*">',
                 '<meta name="description" content="Product design work at Air India Ltd.: one case study and brief notes on other projects.">', top)
    return top + body + bottom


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


def case_page(c, top, bottom):
    order = [("air-india.html", "Projects with Air India Ltd.")] + [(f"project-{x['slug']}.html", x["title"]) for x in CASES]
    i = [h for h, _ in order].index(f"project-{c['slug']}.html")
    nxt = order[(i + 1) % len(order)]
    meta = "".join(f'<div><dt>{k}</dt><dd>{v if v else PH.format("To add")}</dd></div>' for k, v in c["meta"])
    section = lambda h, hint: f'''    <section class="case__section">
      <h2>{h}</h2>
      {ph_block(hint)}
    </section>
'''
    body = f'''<main class="article case" id="article">
    <a class="back-link" href="index.html#work"><svg aria-hidden="true"><use href="#arrow"/></svg>Back to the work</a>

    <header class="case__head">
      <p class="article__kicker">{c["tag"]}</p>
      <h1>{c["title"]}</h1>
      <p class="case__subtitle">{c["subtitle"]}</p>
      <figure class="brand-banner brand-banner--logo"><img src="assets/logo-{c["logo"][0]}-banner.webp" width="1600" height="900" alt="{c["logo"][1]}"></figure>
      <p class="case__summary">{c["summary"]}</p>
      <dl class="case__meta">{meta}</dl>
    </header>

    <figure class="case__hero">
      <img class="art-dark" src="assets/tiles/{c["tile"]}.svg" alt="" width="400" height="400">
      <img class="art-light" src="assets/tiles/light/{c["tile"]}.svg" alt="" width="400" height="400">
      <figcaption>{PH.format("Hero image: a key screen or the product in use")}</figcaption>
    </figure>

{section("The problem", "Who this is for, what was hard for them before, and why it matters.")}    <section class="case__section">
      <h2>What I did</h2>
      <p>{c["did"]}</p>
      {ph_block("Your role and the key decisions you made, in two or three short paragraphs.")}
    </section>
{section("Process", "Research, mapping, design and testing: what you learned at each step. Add 2–4 images or diagrams with captions.")}{section("Outcome", "What changed, or where the project stands now: results, feedback or next steps.")}{section("Reflection", "What you would do differently, or what this project taught you.")}
    <nav class="case__next" aria-label="Next project">
      <span>Next project</span>
      <a href="{nxt[0]}">{nxt[1]}<svg aria-hidden="true"><use href="#arrow"/></svg></a>
    </nav>
  </main>'''
    top = re.sub(r"<title>.*?</title>", f"<title>{c['title']}: {c['subtitle']} — Harini</title>", top)
    top = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{c["summary"]}">', top)
    return top + body + bottom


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
