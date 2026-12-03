"""Main layout: top navigation, five pages, Glacier colors.

Design reference: styles-and-themes/website-style-slate-indigo-top-nav.md
Stylesheet: assets/styles.css   Script: assets/site.js
"""
import json
import pathlib

from .common import (
    attr, cite_plot, cite_source, cite_table, doi_url, esc, inline, pause_index_figure, profile, result_figure, versioned,
)

HERE = pathlib.Path(__file__).resolve().parent
FONT_MONO = "JetBrains Mono, ui-monospace, monospace"

NAV = [
    ("index.html", "Home", "home"),
    ("projects.html", "Projects", "projects"),
    ("publications.html", "Publications", "publications"),
    ("experience.html", "Experience", "experience"),
    ("about.html", "About", "about"),
    ("index.html#contact", "Contact", None),
]

ARROW = '<span class="arrow" aria-hidden="true">&rarr;</span>'

def _icon(paths):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{paths}</svg>')


SKILL_ICONS = {
    "signal": _icon('<path d="M3 12h4l3-8 4 16 3-8h4"/>'),
    "chart": _icon('<path d="M2 20h20M5 20V11M11 20V4M17 20v-7"/>'),
    "code": _icon('<path d="m8 6-6 6 6 6M16 6l6 6-6 6"/>'),
    "server": _icon('<rect x="3" y="4" width="18" height="6" rx="1.5"/><rect x="3" y="14" width="18" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01"/>'),
    "people": _icon('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.2a6.5 6.5 0 0 1 3.5 5.8"/>'),
    "flask": _icon('<path d="M9 3h6M10 3v6l-5.5 9.5A1.5 1.5 0 0 0 5.8 21h12.4a1.5 1.5 0 0 0 1.3-2.5L14 9V3M7.5 15h9"/>'),
}



def resolver(page):
    """Map @refs from the content file to URLs in this layout."""
    targets = {
        "home": "index.html",
        "projects": "projects.html",
        "publications": "publications.html",
        "experience": "experience.html",
        "about": "about.html",
        "contact": "index.html#contact",
    }

    def resolve(ref):
        if ref.startswith("project:"):
            pid = ref.split(":", 1)[1]
            return f"#{pid}" if page == "projects" else f"projects.html#{pid}"
        return targets.get(ref)

    return resolve


# --------------------------------------------------------------------------
# Page shell
# --------------------------------------------------------------------------

def head(title, description):
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{attr(description)}">
  <meta name="author" content="Nima Goodarzi">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{attr(title)}">
  <meta property="og:description" content="{attr(description)}">
  <meta name="theme-color" content="#F3F6F9" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0A1119" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <script>
    /* Set theme before first paint: saved choice, else OS preference */
    (function () {{
      var d = document.documentElement, t = null;
      d.classList.remove("no-js"); d.classList.add("js");
      try {{ t = localStorage.getItem("theme"); }} catch (e) {{}}
      if (t !== "light" && t !== "dark") t = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
      d.setAttribute("data-theme", t);
    }})();
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap">
  <link rel="stylesheet" href="{versioned('assets/styles.css')}">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
"""


TOGGLE = """<button class="theme-toggle" type="button" aria-label="Toggle dark mode">
        <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
        <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
      </button>"""


def header(data, page):
    site = data["site"]
    rows = []
    for href, label, key in NAV:
        current = ' aria-current="page"' if key == page else ""
        rows.append(f'          <li><a href="{href}"{current}>{label}</a></li>')
    items = "\n".join(rows)
    return f"""  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">{esc(site['initials'])}</span>{esc(site['name'])}</a>
      <nav class="nav" aria-label="Main">
        <ul>
{items}
        </ul>
      </nav>
      {TOGGLE}
    </div>
  </header>
"""


def footer(data):
    site = data["site"]
    items = "\n".join(f'          <li><a href="{href}">{label}</a></li>' for href, label, _ in NAV)
    return f"""  <footer class="site-footer">
    <div class="container footer-inner">
      <p style="margin:0">&copy; {site['copyright_year']} {esc(site['name'])} &middot; {esc(site['location'])}</p>
      <nav aria-label="Footer">
        <ul class="footer-nav">
{items}
        </ul>
      </nav>
    </div>
  </footer>
  <script src="{versioned('assets/site.js')}" defer></script>
</body>
</html>
"""


def page(data, key, body):
    meta = data["meta"][key]
    return head(meta["title"], meta["description"]) + header(data, key) + \
        '  <main id="main">\n' + body.rstrip() + "\n  </main>\n" + footer(data)


# --------------------------------------------------------------------------
# Reusable pieces
# --------------------------------------------------------------------------

def tags(items, cls="tags"):
    return f'<ul class="{cls}">' + "".join(f'<li class="tag">{esc(t)}</li>' for t in items) + "</ul>"


def pub_entry(pub, kind):
    pill = '<span class="pub-type research">Research article</span>' if kind == "research" \
        else '<span class="pub-type">Review</span>'
    cited = f' <span class="cited">Cited by {pub["cited_by"]}</span>' if pub.get("cited_by") else ""
    plain_line = f'\n                <p class="pub-plain">{inline(pub["plain"])}</p>' if pub.get("plain") else ""
    return f"""            <li class="pub">
              <p class="pub-year">{pub['year']}</p>
              <div>
                {pill}
                <p class="pub-title">{inline(pub['title'])}</p>
                <p class="pub-authors">{inline(pub['authors'])}</p>
                <p class="pub-venue">{inline(pub['venue'])}{cited}</p>{plain_line}
                <a class="pub-doi" href="{doi_url(pub['doi'])}">doi.org/{esc(pub['doi'])}</a>
              </div>
            </li>"""


def edu_cards(data, with_coursework):
    out = []
    for item in data["education"]["items"]:
        detail = ""
        if item.get("detail"):
            text = inline(item["detail"])
            if with_coursework and item.get("coursework"):
                text += "<br>\n            " + inline(item["coursework"])
            detail = f'\n            <p class="detail">{text}</p>'
        out.append(f"""          <article class="card edu">
            <div>
              <h3>{esc(item['degree'])}</h3>
              <p class="where">{esc(item['school'])}</p>
            </div>
            <p class="when">{esc(item['when'])}</p>{detail}
          </article>""")
    return "\n".join(out)


def honors(data):
    return "\n".join(
        f'        <p class="honor"><strong>{esc(h["title"])}</strong> &middot; {esc(h["org"])} &middot; {esc(h["when"])}</p>'
        for h in data["education"]["honors"]
    )


def timeline_item(item, res, home):
    org = esc(item["org"])
    if not home and item.get("place"):
        org += " &middot; " + esc(item["place"])
    note = f'\n              <p class="note">{inline(item["note"], res)}</p>' if (item.get("note") and not home) else ""
    bullets = item["bullets"]
    if home and item.get("home_bullets"):
        bullets = bullets[: item["home_bullets"]]
    lis = "\n".join(
        "                <li>" + inline(b["short" if home else "full"] if isinstance(b, dict) else b, res) + "</li>"
        for b in bullets
    )
    return f"""          <li class="tl-item">
            <p class="tl-when">{esc(item['when'])}</p>
            <div class="tl-body">
              <h3>{esc(item['title'])}</h3>
              <p class="org">{org}</p>{note}
              <ul>
{lis}
              </ul>
            </div>
          </li>"""


def featured_section(data, res):
    """The published study, shown in full at the top of the projects page."""
    feat = data["featured"]
    blocks = "\n".join(
        f"            <h3>{esc(b['heading'])}</h3>\n" + "\n".join(f"            <p>{inline(p, res)}</p>" for p in b["paragraphs"])
        for b in feat["blocks"]
    )
    feat_links = "\n".join(
        f'              <a href="{attr(l["url"])}">{inline(l["label"])} <span class="arrow" aria-hidden="true">&rarr;</span></a>' for l in feat["links"]
    )
    return f"""    <section class="section" style="padding-top:0; border-top:0" id="{attr(feat['project_id'])}" aria-labelledby="feat-title">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">{esc(feat['label'])}</p>
            <h2 id="feat-title">{esc(feat['heading'])}</h2>
          </div>
          <span class="status status-published"><span>{inline(feat['status'])}</span></span>
        </div>

        <div class="feature">
          <div class="feature-text">
{blocks}
            <p class="role">{inline(feat['role'])}</p>
            <div class="links">
{feat_links}
            </div>
          </div>

          <div class="feature-figs">
          <figure class="feature-fig card">
            {pause_index_figure(feat, FONT_MONO)}
            <figcaption>{inline(feat['figure_caption'])}</figcaption>
          </figure>
          {result_figure(feat).replace('class="result-fig"', 'class="result-fig feature-fig card"')}
          </div>
        </div>
      </div>
    </section>"""


def project_card(data, item, res, compact):
    """compact=True is the short home-page card; False is the full card."""
    index = [p["id"] for p in data["projects"]["items"]].index(item["id"]) + 1
    status = ""
    if item.get("status"):
        cls = "status status-published" if item.get("published") else "status"
        status = f'<span class="{cls}">{inline(item["status"])}</span>'
    title = item.get("title_short", item["title"]) if compact else item["title"]
    tag_list = item.get("tags_short", item["tags"]) if compact else item["tags"]
    classes = "card project-card" + (" featured" if item.get("featured") and not compact else "")
    ident = "" if compact else f' id="{attr(item["id"])}"'
    parts = [
        f'          <article class="{classes}"{ident}>',
        f'            <div class="card-top"><span class="idx">{index:02d}</span>{status}</div>',
        f"            <h3>{esc(title)}</h3>",
        f'            <p class="summary">{inline(item["summary"], res)}</p>',
    ]
    if not compact and item.get("built"):
        parts.append(f'            <p class="built-label">{esc(item["built_label"])}</p>')
        parts.append('            <ul class="built">')
        parts += [f"              <li>{inline(b, res)}</li>" for b in item["built"]]
        parts.append("            </ul>")
    links = list(item.get("links", [])) if not compact else []
    if not compact and item.get("repo"):
        links.append({"label": "Repository", "url": item["repo"]})
    if links:
        parts.append('            <div class="links">')
        parts += [f'              <a href="{attr(l["url"])}">{inline(l["label"])} <span class="arrow" aria-hidden="true">&rarr;</span></a>' for l in links]
        parts.append("            </div>")
    parts.append("            " + tags(tag_list))
    parts.append("          </article>")
    return "\n".join(parts)


def contact_box(heading, text, buttons, eyebrow=None, meta=None):
    eyebrow_html = f'\n          <p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    meta_html = f"\n{meta}" if meta else ""
    return f"""    <section class="contact{' reveal' if eyebrow else ''}"{' id="contact"' if eyebrow else ''} aria-labelledby="contact-title">
      <div class="container">
        <div class="contact-box">{eyebrow_html}
          <h2 id="contact-title">{esc(heading)}</h2>
          <p>{inline(text)}</p>
          <div class="hero-actions">
{buttons}
          </div>{meta_html}
        </div>
      </div>
    </section>"""


# --------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------

def hero_tracks():
    paths = json.loads((HERE / "tracks.json").read_text())
    labels = ["RNA-seq", "CUT&amp;RUN", "CUT&amp;Tag", "MeRIP-seq"]
    rows = "\n".join(
        f'          <div class="track-row"><span class="track-label">{label}</span>'
        f'<svg class="track-svg" viewBox="0 0 1000 44" preserveAspectRatio="none"><path d="{d}"/></svg></div>'
        for label, d in zip(labels, paths)
    )
    return f"""        <div class="tracks" aria-hidden="true">
          <div class="tracks-top"><span>multi-omic signal tracks &middot; illustrative</span><span class="ruler">5&prime; &mdash;&mdash;&mdash;&mdash; 3&prime;</span></div>
{rows}
          <div class="track-row"><span class="track-label">gene</span>
            <svg class="gene-svg" viewBox="0 0 1000 22" preserveAspectRatio="none">
              <line x1="100" y1="11" x2="900" y2="11" stroke="currentColor" stroke-width="1.5" vector-effect="non-scaling-stroke"/>
              <g fill="none" stroke="currentColor" stroke-width="1.2" vector-effect="non-scaling-stroke">
                <path d="M180 7 l5 4 l-5 4M330 7 l5 4 l-5 4M500 7 l5 4 l-5 4M700 7 l5 4 l-5 4"/>
              </g>
              <g fill="currentColor">
                <rect x="100" y="6" width="45" height="10" rx="1"/>
                <rect x="235" y="3" width="40" height="16" rx="1"/>
                <rect x="400" y="3" width="55" height="16" rx="1"/>
                <rect x="545" y="3" width="35" height="16" rx="1"/>
                <rect x="770" y="3" width="80" height="16" rx="1"/>
                <rect x="850" y="6" width="50" height="10" rx="1"/>
              </g>
            </svg>
          </div>
        </div>"""


def home(data):
    res = resolver("home")
    site, hero = data["site"], data["hero"]
    about, wid = data["about"], data["what_i_do"]
    proj, skills, exp = data["projects"], data["skills"], data["experience"]
    pubs, edu, contact = data["publications"], data["education"], data["contact"]
    # section numbers in the eyebrows, in the order the sections appear on the page
    order = ["about", "wid", "skills", "contact"]
    num = {key: f"{i:02d}" for i, key in enumerate(order, 1)}

    cv_button = ""
    if site.get("cv"):
        cv_button = f'\n          <a class="btn btn-ghost" href="{attr(site["cv"])}" download>Download CV</a>'
    links_row = "\n".join(
        f'          <li><a href="{attr(p["url"])}">{esc(p["label"])}</a></li>' for p in data["profiles"]
    )

    hero_html = f"""    <section class="hero" aria-labelledby="hero-title">
      <div class="container">
        <img class="avatar" src="{attr(site['headshot'])}" alt="{attr(site['headshot_alt'])}" width="128" height="128">
        <p class="badge"><span class="pulse" aria-hidden="true"></span>{esc(hero['status'])}</p>
        <h1 id="hero-title">{esc(site['name'])}</h1>
        <p class="headline">{inline(hero['headline'])}</p>
        <p class="sub">{inline(hero['sub'])}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="projects.html">View projects {ARROW}</a>{cv_button}
          <a class="btn btn-ghost" href="#contact">Contact</a>
        </div>
        <ul class="links-row">
{links_row}
        </ul>

{hero_tracks()}
      </div>
    </section>"""

    about_html = f"""    <section class="section reveal" id="about" aria-labelledby="about-title">
      <div class="container two-col">
        <div>
          <p class="eyebrow">{num['about']} &middot; {esc(about['label'])}</p>
          <h2 id="about-title">{esc(about['heading'])}</h2>
        </div>
        <div class="prose">
""" + "\n".join(f"          <p>{inline(p, res)}</p>" for p in about.get("home_paragraphs", about["paragraphs"])) + """
          <p><a class="link-more" href="about.html">More about me <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
        </div>
      </div>
    </section>"""

    cards = "\n".join(
        f"""          <article class="card value-card">
            <p class="num">{i:02d}</p>
            <h3>{esc(c['title'])}</h3>
            <p>{inline(c['text'])}</p>
          </article>""" for i, c in enumerate(wid["cards"], 1)
    )
    wid_html = f"""    <section class="section reveal" id="what-i-do" aria-labelledby="wid-title">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">{num['wid']} &middot; {esc(wid['label'])}</p>
            <h2 id="wid-title">{esc(wid['heading'])}</h2>
          </div>
        </div>
        <div class="grid grid-4">
{cards}
        </div>
      </div>
    </section>"""

    skill_cards = []
    for g in skills["groups"]:
        if g.get("subgroups"):
            inner = "\n            ".join(
                f'<div class="skill-sub"><h4>{esc(sg["label"])}</h4>{tags(sg["tags"], "tags tags-lg")}</div>'
                for sg in g["subgroups"])
        elif g.get("tags"):
            inner = tags(g["tags"], "tags tags-lg")
        else:
            inner = f"<p>{inline(g['text'])}</p>"
        skill_cards.append(f"""          <article class="card skill-card">
            <div class="skill-head">
              <span class="skill-icon" aria-hidden="true">{SKILL_ICONS.get(g.get('icon'), '')}</span>
              <h3>{esc(g['label'])}</h3>
            </div>
            {inner}
          </article>""")
    skills_html = f"""    <section class="section reveal" id="skills" aria-labelledby="skills-title">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">{num['skills']} &middot; {esc(skills['label'])}</p>
            <h2 id="skills-title">{esc(skills['heading'])}</h2>
          </div>
        </div>
        <div class="skill-grid">
""" + "\n".join(skill_cards) + """
        </div>
      </div>
    </section>"""

    buttons = [f'            <a class="btn btn-primary" href="mailto:{attr(site["email"])}">{esc(site["email"])}</a>']
    buttons += [
        f'            <a class="btn btn-ghost" href="{attr(p["url"])}">{esc(p["label"])}</a>'
        for p in data["profiles"] if not p["url"].startswith("mailto:")
    ]
    pin = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/>'
           '<circle cx="12" cy="10" r="3"/></svg>')
    meta = f"""          <div class="contact-meta">
            <span>{pin}{esc(site['location'])}</span>
          </div>"""
    contact_html = contact_box(contact["heading"], contact["text"], "\n".join(buttons),
                               eyebrow=f"{num['contact']} &middot; {esc(contact['label'])}", meta=meta)

    body = "\n\n".join([hero_html, about_html, wid_html, skills_html,
                        contact_html])
    return page(data, "home", body)


# --------------------------------------------------------------------------
# Projects
# --------------------------------------------------------------------------

def projects(data):
    res = resolver("projects")
    proj, contact = data["projects"], data["contact"]
    feat_id = data["featured"]["project_id"]
    cards = "\n\n".join(project_card(data, item, res, compact=False) for item in proj["items"] if item["id"] != feat_id)
    more = "\n".join(f"          <li>{inline(m, res)}</li>" for m in proj.get("more", []))
    body = f"""    <section class="page-head">
      <div class="container">
        <p class="eyebrow">{esc(proj['label'])}</p>
        <h1>{esc(proj['heading'])}</h1>
        <p>{inline(proj['intro'], res)}</p>
      </div>
    </section>

{featured_section(data, res)}

    <section class="section" aria-labelledby="other-title">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">{esc(proj['other_label'])}</p>
            <h2 id="other-title">{esc(proj['other_heading'])}</h2>
          </div>
        </div>
        <div class="grid grid-2">

{cards}

        </div>
      </div>
    </section>

""" + (f"""    <section class="section" aria-labelledby="more-title">
      <div class="container two-col">
        <div>
          <p class="eyebrow">{esc(proj['more_label'])}</p>
          <h2 id="more-title">{esc(proj['more_heading'])}</h2>
        </div>
        <ul class="compact-list">
{more}
        </ul>
      </div>
    </section>

""" if more else "") + contact_box(contact["projects_heading"], contact["projects_text"],
                  f'            <a class="btn btn-primary" href="index.html#contact">Get in touch {ARROW}</a>')
    return page(data, "projects", body)


# --------------------------------------------------------------------------
# Publications
# --------------------------------------------------------------------------

def publications(data):
    pubs, cit = data["publications"], data["citations"]
    profile_links = []
    if profile(data, "Google Scholar"):
        profile_links.append(f'<a class="link-more" href="{attr(profile(data, "Google Scholar"))}">Google Scholar profile <span class="arrow" aria-hidden="true">&rarr;</span></a>')
    if profile(data, "ORCID"):
        profile_links.append(f'<a class="link-more" href="{attr(profile(data, "ORCID"))}">ORCID <span class="arrow" aria-hidden="true">&rarr;</span></a>')
    profile_line = ""
    if profile_links:
        profile_line = '\n        <p style="font-size:16px">' + " &nbsp;&middot;&nbsp; ".join(profile_links) + "</p>"

    research = "\n".join(pub_entry(p, "research") for p in pubs["research"])
    reviews = "\n".join(pub_entry(p, "review") for p in pubs["reviews"])
    data_tags = "\n".join(
        f'            <li class="tag"><a href="{attr(d["url"])}">{esc(d["label"])}</a></li>' for d in pubs["data"]
    )
    body = f"""    <section class="page-head">
      <div class="container">
        <p class="eyebrow">{esc(pubs['label'])}</p>
        <h1>{esc(pubs['page_title'])}</h1>
        <p>{inline(pubs['page_intro'])}</p>{profile_line}
      </div>
    </section>

    <section class="section" style="padding-top:0; border-top:0" aria-labelledby="cite-title">
      <div class="container">
        <div class="card cite-card">
          <div class="cite-stats">
            <p class="eyebrow">{esc(cit['label'])}</p>
            <p class="stat stat-hero"><span class="stat-value">{cit['total']}</span><span class="stat-label">Citations</span></p>
            <div class="stat-row">
              <p class="stat"><span class="stat-value">{cit['h_index']}</span><span class="stat-label">h-index</span></p>
              <p class="stat"><span class="stat-value">{cit['i10_index']}</span><span class="stat-label">i10-index</span></p>
            </div>
            <p class="cite-note">{inline(cit['note'])}</p>
          </div>
          <figure class="cite-chart">
            <h2 id="cite-title">{esc(cit['chart_title'])}</h2>
            {cite_plot(cit)}
            {cite_table(cit)}
            <figcaption>{cite_source(data)}</figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section class="section" aria-label="Publication list">
      <div class="container">

        <div class="pub-group">
          <h2>{esc(pubs['research_heading'])} <span class="count">{len(pubs['research'])}</span></h2>
          <ol class="pub-list">
{research}
          </ol>
        </div>

        <div class="pub-group">
          <h2>{esc(pubs['reviews_heading'])} <span class="count">{len(pubs['reviews'])}</span></h2>
          <ol class="pub-list">
{reviews}
          </ol>
        </div>

        <div class="pub-group">
          <h2>{esc(pubs['data_heading'])}</h2>
          <p class="data-note">{inline(pubs['data_note'])}</p>
          <ul class="tags tags-lg">
{data_tags}
          </ul>
        </div>

      </div>
    </section>"""
    return page(data, "publications", body)


# --------------------------------------------------------------------------
# Experience
# --------------------------------------------------------------------------

def experience(data):
    res = resolver("experience")
    exp, edu = data["experience"], data["education"]
    tl = "\n".join(timeline_item(i, res, home=False) for i in exp["items"])
    body = f"""    <section class="page-head">
      <div class="container">
        <p class="eyebrow">{esc(exp['label'])}</p>
        <h1>{esc(exp['page_title'])}</h1>
        <p>{inline(exp['page_intro'], res)}</p>
      </div>
    </section>

    <section class="section" style="padding-top:0; border-top:0" aria-label="Experience">
      <div class="container">
        <ol class="timeline">
{tl}
        </ol>
      </div>
    </section>

    <section class="section" id="education" aria-labelledby="edu-title">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="eyebrow">{esc(edu['label'])}</p>
            <h2 id="edu-title">{esc(edu['heading'])}</h2>
          </div>
        </div>
        <div class="edu-list">
{edu_cards(data, with_coursework=True)}
        </div>
        <h3 class="sub-h">{esc(edu['honors_heading'])}</h3>
{honors(data)}
      </div>
    </section>"""
    return page(data, "experience", body)


# --------------------------------------------------------------------------
# About
# --------------------------------------------------------------------------

def about(data):
    res = resolver("about")
    site, ab, contact = data["site"], data["about"], data["contact"]
    glance = "\n".join(f'            <li class="tag">{esc(t)}</li>' for t in ab["glance"])
    paragraphs = "\n".join(f"          <p>{inline(p, res)}</p>" for p in ab["paragraphs"])
    background = "\n".join(f"          <p>{inline(p, res)}</p>" for p in ab["background"])
    outside = ab["outside"] if isinstance(ab["outside"], list) else [ab["outside"]]
    outside_html = "\n".join(f"          <p>{inline(p, res)}</p>" for p in outside)
    buttons = f"""            <a class="btn btn-primary" href="projects.html">View projects {ARROW}</a>
            <a class="btn btn-ghost" href="index.html#contact">Contact</a>"""
    body = f"""    <section class="page-head">
      <div class="container">
        <p class="eyebrow">{esc(ab['label'])}</p>
        <h1>{esc(ab['page_title'])}</h1>
      </div>
    </section>

    <section class="section" style="padding-top:0; border-top:0" aria-label="About">
      <div class="container two-col">
        <div>
          <img class="avatar avatar-lg" src="{attr(site['headshot'])}" alt="{attr(site['headshot_alt'])}" width="128" height="128">
          <p class="eyebrow">At a glance</p>
          <ul class="tags tags-lg" style="margin-top:4px">
{glance}
          </ul>
        </div>
        <div class="prose">
{paragraphs}
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="path-title">
      <div class="container two-col">
        <div>
          <p class="eyebrow">{esc(ab['background_label'])}</p>
          <h2 id="path-title">{esc(ab['background_heading'])}</h2>
        </div>
        <div class="prose">
{background}
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="outside-title">
      <div class="container two-col">
        <div>
          <p class="eyebrow">{esc(ab['outside_label'])}</p>
          <h2 id="outside-title">{esc(ab['outside_heading'])}</h2>
        </div>
        <div class="prose">
{outside_html}
        </div>
      </div>
    </section>

""" + contact_box(contact["about_heading"], contact["about_text"], buttons)
    return page(data, "about", body)


# --------------------------------------------------------------------------
# Palette. styles.css carries Glacier's tokens. MAIN_THEME names the palette
# from layouts/themes.json that the site is published in; its tokens are
# written to assets/main-theme-<key>.css and loaded after styles.css.
# VARIANTS lists palettes to also build as previews under <key>/.
# --------------------------------------------------------------------------

MAIN_THEME = None       # None for Glacier, or a palette name such as "moss"
VARIANTS = []           # e.g. ["ochre"] builds a preview at /ochre/


def _mix(a, b, share_of_b):
    """Blend two #RRGGBB colors; share_of_b is how much of b goes in (0 to 1)."""
    pa, pb = (int(a[i:i + 2], 16) for i in (1, 3, 5)), (int(b[i:i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{round(x + (y - x) * share_of_b):02X}" for x, y in zip(pa, pb))


def _rgb(color):
    return ", ".join(str(int(color[i:i + 2], 16)) for i in (1, 3, 5))


def _tokens(t, dark):
    """A palette's eight tokens plus the shades this layout derives from them (same mixes as styles.css)."""
    d = {k: t[k] for k in ("bg", "surface", "border", "text", "muted", "accent", "on-accent", "accent-2")}
    d["text-2"] = _mix(t["text"], t["muted"], .28)
    # the dark mixes are a little stronger, matching Glacier's dark tokens in styles.css
    d["surface-2"] = _mix(t["surface"], t["text"], .07) if dark else _mix(t["bg"], t["text"], .06)
    d["border-strong"] = _mix(t["border"], t["muted"], .28 if dark else .24)
    d["accent-strong"] = _mix(t["accent"], t["text"], .16)
    d["accent-soft"] = _mix(t["surface"], t["accent"], .14 if dark else .10)
    d["accent-2-soft"] = _mix(t["surface"], t["accent-2"], .09)
    if dark:
        d["shadow"] = "0 1px 2px rgba(0, 0, 0, .3), 0 12px 32px -16px rgba(0, 0, 0, .6)"
        d["header-bg"] = f"rgba({_rgb(t['bg'])}, .78)"
    else:
        d["shadow"] = f"0 1px 2px rgba({_rgb(t['text'])}, .04), 0 8px 24px -12px rgba({_rgb(t['text'])}, .14)"
        d["header-bg"] = f"rgba({_rgb(t['bg'])}, .82)"
    return " ".join(f"--{k}: {v};" for k, v in d.items())


def variant_css(theme, name):
    light, dark = _tokens(theme["light"], False), _tokens(theme["dark"], True)
    return (f"/* Generated by build.py from layouts/themes.json. Do not edit by hand.\n"
            f"   {name}: overrides the Glacier tokens in styles.css. */\n"
            f":root {{ {light} }}\n"
            f':root[data-theme="dark"] {{ {dark} color-scheme: dark; }}\n'
            f"@media (prefers-color-scheme: dark) {{\n  :root:not([data-theme]) {{ {dark} color-scheme: dark; }}\n}}\n")


def themed_page(html, key, theme, up=""):
    """Add a palette's stylesheet to a page; up="../" re-points it at the assets from a subfolder."""
    if up:
        html = html.replace('href="assets/', f'href="{up}assets/').replace('src="assets/', f'src="{up}assets/')
    marker = f'<link rel="stylesheet" href="{up}assets/styles.css'
    end = html.index(">", html.index(marker)) + 1
    html = html[:end] + f'\n  <link rel="stylesheet" href="{up}{versioned(f"assets/main-theme-{key}.css")}">' + html[end:]
    html = html.replace('content="#F3F6F9" media="(prefers-color-scheme: light)"',
                        f'content="{theme["light"]["bg"]}" media="(prefers-color-scheme: light)"')
    return html.replace('content="#0A1119" media="(prefers-color-scheme: dark)"',
                        f'content="{theme["dark"]["bg"]}" media="(prefers-color-scheme: dark)"')


NOINDEX = '<meta name="robots" content="noindex, nofollow">'


def hide_from_search(html):
    return html.replace("  <title>", f"  {NOINDEX}\n  <title>", 1)


def search_tags(data, name):
    """Tags that tell search engines which address a page lives at and, on the home page, who the site is about."""
    site = data["site"]
    base = site.get("url")
    if not base:
        return ""
    address = base if name == "index.html" else base + name
    out = [f'<link rel="canonical" href="{attr(address)}">',
           f'<meta property="og:url" content="{attr(address)}">',
           f'<meta property="og:site_name" content="{attr(site["name"])}">',
           f'<meta property="og:image" content="{attr(base + site["headshot"])}">']
    if name in ("index.html", "about.html"):
        import json
        person = {
            "@context": "https://schema.org",
            "@type": "Person",
            "name": site["name"],
            "url": base,
            "image": base + site["headshot"],
            "jobTitle": site["role"],
            "description": data["meta"]["home"]["description"],
            "affiliation": {"@type": "CollegeOrUniversity", "name": "Purdue University"},
            "sameAs": [p["url"] for p in data["profiles"] if p["url"].startswith("http")],
        }
        out.append('<script type="application/ld+json">' + json.dumps(person, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    return "".join(f"  {line}\n" for line in out)


def render(data):
    """Return {relative path: html} for every page of this layout."""
    import json
    import pathlib
    here = pathlib.Path(__file__).resolve().parent
    themes = json.loads((here / "themes.json").read_text(encoding="utf-8"))
    pages = {
        "index.html": home(data),
        "projects.html": projects(data),
        "publications.html": publications(data),
        "experience.html": experience(data),
        "about.html": about(data),
    }
    out = {}
    # the palette stylesheets are written first, so the pages can link them with a content hash
    for key in ([MAIN_THEME] if MAIN_THEME else []) + VARIANTS:
        css = variant_css(themes["themes"][key], themes["names"][key])
        (here.parent / "assets" / f"main-theme-{key}.css").write_text(css, encoding="utf-8")
        out[f"assets/main-theme-{key}.css"] = css
    noindex = data["site"].get("noindex")
    for name, html in pages.items():
        root = themed_page(html, MAIN_THEME, themes["themes"][MAIN_THEME]) if MAIN_THEME else html
        root = root.replace("  <title>", search_tags(data, name) + "  <title>", 1)
        out[name] = hide_from_search(root) if noindex else root
        for key in VARIANTS:
            out[f"{key}/{name}"] = hide_from_search(themed_page(html, key, themes["themes"][key], up="../"))
    return out
