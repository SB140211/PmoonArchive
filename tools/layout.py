"""Shared layout partials for the Project Moon Archive.

Pages are generated so that the header, sidebar and footer exist in exactly one
place. The output is plain static HTML — no runtime templating is needed.

`@@` in a string is replaced with the relative path prefix for the page's depth
(`` for the site root, ``../`` inside /pages).
"""

# --------------------------------------------------------------------------- #
# Navigation model
# --------------------------------------------------------------------------- #

PRIMARY_NAV = [
    ("home", "Home", "@@index.html"),
    ("characters", "Characters", "@@pages/characters.html"),
    ("mechanics", "Mechanics", "@@pages/mechanics.html"),
    ("lore", "Lore", "@@pages/lore.html"),
    ("abnormalities", "Abnormalities", "@@pages/abnormalities.html"),
    ("organizations", "Organizations", "@@pages/organizations.html"),
    ("games", "Games", "@@pages/games.html"),
]

# Groups of (label, href, section-id-or-None, page-filename)
SIDEBAR_GROUPS = [
    {
        "label": "Explore",
        "items": [
            ("Home", "@@index.html", "home"),
            ("Games overview", "@@pages/games.html", "games"),
            ("Search the archive", "@@pages/search.html", None),
        ],
        "open": True,
    },
    {
        "label": "Characters",
        "items": [
            ("Character index", "@@pages/characters.html", "characters"),
            ("The Sinners", "@@pages/characters.html#sinners", "characters"),
            ("The Sephirah", "@@pages/characters.html#sephirot", "characters"),
            ("Patron Librarians", "@@pages/characters.html#patrons", "characters"),
        ],
        "open": True,
    },
    {
        "label": "Game mechanics",
        "items": [
            ("Mechanics overview", "@@pages/mechanics.html", "mechanics"),
            ("Enkephalin &amp; PE-Boxes", "@@pages/mechanics.html#enkephalin", "mechanics"),
            ("Work types", "@@pages/mechanics.html#work", "mechanics"),
            ("Risk levels", "@@pages/mechanics.html#risk", "mechanics"),
            ("Ordeals", "@@pages/mechanics.html#ordeals", "mechanics"),
            ("Receptions &amp; combat pages", "@@pages/mechanics.html#receptions", "mechanics"),
            ("Clashes &amp; coins", "@@pages/mechanics.html#clashes", "mechanics"),
            ("E.G.O", "@@pages/mechanics.html#ego", "mechanics"),
            ("Identities &amp; extraction", "@@pages/mechanics.html#identities", "mechanics"),
        ],
        "open": False,
    },
    {
        "label": "Story &amp; lore",
        "items": [
            ("Lore overview", "@@pages/lore.html", "lore"),
            ("The City", "@@pages/lore.html#city", "lore"),
            ("The Seed of Light", "@@pages/lore.html#seed", "lore"),
            ("The Distortion phenomenon", "@@pages/lore.html#distortion", "lore"),
            ("Golden Boughs", "@@pages/lore.html#boughs", "lore"),
            ("Chronology", "@@pages/lore.html#chronology", "lore"),
        ],
        "open": False,
    },
    {
        "label": "Abnormalities &amp; enemies",
        "items": [
            ("Bestiary overview", "@@pages/abnormalities.html", "abnormalities"),
            ("Classification", "@@pages/abnormalities.html#classification", "abnormalities"),
            ("Notable Abnormalities", "@@pages/abnormalities.html#entries", "abnormalities"),
            ("Ordeal classes", "@@pages/abnormalities.html#ordeal-classes", "abnormalities"),
            ("Distortions", "@@pages/abnormalities.html#distortions", "abnormalities"),
        ],
        "open": False,
    },
    {
        "label": "Organizations &amp; factions",
        "items": [
            ("Factions overview", "@@pages/organizations.html", "organizations"),
            ("The Head", "@@pages/organizations.html#head", "organizations"),
            ("The Wings", "@@pages/organizations.html#wings", "organizations"),
            ("Fixers", "@@pages/organizations.html#fixers", "organizations"),
            ("Associations", "@@pages/organizations.html#associations", "organizations"),
            ("The Five Fingers", "@@pages/organizations.html#fingers", "organizations"),
            ("Limbus Company", "@@pages/organizations.html#limbus", "organizations"),
        ],
        "open": False,
    },
]

FOOTER_COLUMNS = [
    ("The series", [
        ("Lobotomy Corporation", "@@pages/games.html#lobotomy"),
        ("Library of Ruina", "@@pages/games.html#ruina"),
        ("Limbus Company", "@@pages/games.html#limbus"),
        ("Spin-offs &amp; web fiction", "@@pages/games.html#spin-offs"),
    ]),
    ("Reference", [
        ("Character index", "@@pages/characters.html"),
        ("Game mechanics", "@@pages/mechanics.html"),
        ("Abnormalities", "@@pages/abnormalities.html"),
        ("Organizations", "@@pages/organizations.html"),
    ]),
    ("About this wiki", [
        ("Story &amp; lore", "@@pages/lore.html"),
        ("Chronology", "@@pages/lore.html#chronology"),
        ("Search all articles", "@@pages/search.html"),
    ]),
]

SEARCH_ICON = """<svg class="search__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4.4-4.4"/></svg>"""


# --------------------------------------------------------------------------- #
# Header
# --------------------------------------------------------------------------- #

def header(active):
    links = []
    for key, label, href in PRIMARY_NAV:
        current = ' aria-current="page"' if key == active else ""
        links.append(f'<li><a href="{href}"{current}>{label}</a></li>')
    links = "\n            ".join(links)

    return f"""<a class="skip-link" href="#main-content">Skip to content</a>
  <header class="site-header">
    <div class="utility-bar">
      <div class="shell utility-bar__inner">
        <p><span class="dot" aria-hidden="true"></span> A community encyclopedia for Project Moon&rsquo;s City</p>
        <div class="utility-bar__links">
          <a href="@@pages/lore.html#chronology">Reading order</a>
          <a href="@@pages/search.html">Search</a>
          <a href="@@pages/games.html">3 games indexed</a>
        </div>
      </div>
    </div>

    <div class="header-main">
      <div class="shell header-main__inner">
        <a class="brand" href="@@index.html" aria-label="Project Moon Archive — home">
          <img class="brand__sigil" src="@@assets/icons/logo.svg" alt="" width="64" height="64" decoding="async">
          <span class="brand__text">
            <span class="brand__name">Project Moon <em>Archive</em></span>
            <span class="brand__tag">The City &middot; Encyclopedia</span>
          </span>
        </a>

        <nav class="primary-nav" id="primary-nav" aria-label="Primary">
          <ul>
            {links}
          </ul>
        </nav>

        <div class="header-tools">
          <form class="search" role="search" data-search-href="@@pages/search.html" data-characters-href="@@pages/characters.html" onsubmit="return false;">
            <label class="sr-only" for="global-search">Search the archive</label>
            <div class="search__field">
              {SEARCH_ICON}
              <input id="global-search" type="search" name="q" placeholder="Search the City&hellip;"
                     autocomplete="off" spellcheck="false"
                     aria-autocomplete="list" aria-expanded="false" aria-controls="search-panel">
              <kbd class="search__kbd" aria-hidden="true">/</kbd>
            </div>
            <div class="search__panel" id="search-panel" role="listbox" aria-label="Search results"></div>
          </form>

          <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Toggle navigation">
            <span></span>
          </button>
        </div>
      </div>
    </div>
  </header>"""


# --------------------------------------------------------------------------- #
# Sidebar
# --------------------------------------------------------------------------- #

def sidebar(active):
    out = []
    for group in SIDEBAR_GROUPS:
        items = []
        for label, href, owning_page in group["items"]:
            is_active = " is-active" if owning_page and owning_page == active and href.count("#") == 0 else ""
            items.append(f'<li><a class="side-link{is_active}" href="{href}">{label}</a></li>')
        items = "\n              ".join(items)
        panel_id = "side-" + group["label"].replace(" ", "-").replace("&amp;", "and").replace("&", "and").lower()
        expanded = "true" if group["open"] else "false"
        hidden = "" if group["open"] else " hidden"
        out.append(f"""<div class="side-group">
          <button class="side-group__label" type="button" aria-expanded="{expanded}" aria-controls="{panel_id}">
            {group["label"]}
            <span class="side-group__chevron" aria-hidden="true"></span>
          </button>
          <div class="side-group__panel" id="{panel_id}"{hidden}>
            <div>
              <ul>
              {items}
              </ul>
            </div>
          </div>
        </div>""")
    groups = "\n        ".join(out)

    return f"""<aside class="sidebar" aria-label="Site navigation">
      <div class="sidebar__head">
        <h2 class="sidebar__title">Archive index</h2>
        <button class="sidebar__collapse" type="button" aria-expanded="true"
                aria-controls="sidebar-body" title="Hide the navigation sidebar">
          <span class="sidebar__collapse-label">Hide</span>
          <svg class="sidebar__collapse-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"
               stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M15 6l-6 6 6 6"/>
          </svg>
        </button>
        <button class="sidebar__toggle" type="button" aria-expanded="false" aria-controls="sidebar-body">
          Browse <span class="chev" aria-hidden="true"></span>
        </button>
      </div>
      <div class="sidebar__body" id="sidebar-body">
        {groups}
        <div class="sidebar__card">
          <h3>Accuracy notice</h3>
          <p>Factual claims on this wiki cite the official game listings, the games themselves, or a labelled community wiki. Unverified details are marked or omitted.</p>
          <a class="link-arrow" href="@@pages/search.html">Search the archive &rarr;</a>
        </div>
      </div>
    </aside>

    <button class="sidebar-reveal" type="button" aria-controls="sidebar-body"
            title="Show the navigation sidebar" hidden>
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
           stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M9 6l6 6-6 6"/>
      </svg>
      <span class="sidebar-reveal__label">Index</span>
    </button>"""


# --------------------------------------------------------------------------- #
# Footer
# --------------------------------------------------------------------------- #

def footer():
    cols = []
    for title, links in FOOTER_COLUMNS:
        items = "\n            ".join(f'<li><a href="{href}">{label}</a></li>' for label, href in links)
        cols.append(f"""<div class="footer-col">
          <h3>{title}</h3>
          <ul>
            {items}
          </ul>
        </div>""")
    cols = "\n        ".join(cols)

    return f"""<footer class="site-footer">
    <div class="shell">
      <div class="site-footer__top">
        <div class="footer-brand">
          <img src="@@assets/icons/logo.svg" alt="" width="64" height="64" loading="lazy" decoding="async">
          <div class="footer-brand__text">
            <span class="brand__name">Project Moon <em>Archive</em></span>
            <p>An unofficial, community-maintained encyclopedia covering <em>Lobotomy Corporation</em>, <em>Library of Ruina</em> and <em>Limbus Company</em>.</p>
          </div>
        </div>
        {cols}
      </div>
      <div class="site-footer__bottom">
        <p>&copy; <span data-year>2025</span> Project Moon Archive. An unofficial fan project. <em>Lobotomy Corporation</em>, <em>Library of Ruina</em>, <em>Limbus Company</em> and all related names are the property of Project Moon. Illustrations are official game art, downloaded from the community wiki mirrors credited on each article.</p>
        <div class="site-footer__meta">
          <a href="@@pages/lore.html#chronology">Chronology</a>
          <a href="@@pages/search.html">Search</a>
          <a href="#main-content">Top</a>
        </div>
      </div>
    </div>
  </footer>
  <button class="to-top" type="button" aria-label="Back to top">
    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>
  </button>"""


# --------------------------------------------------------------------------- #
# Page assembly
# --------------------------------------------------------------------------- #

def layout(*, title, description, active, body, rail=None, layout_class="wiki-layout",
           rail_class="wiki-rail", band=""):
    main_open = '<main class="wiki-main" id="main-content">'
    rail_html = ""
    if rail:
        rail_html = f'\n      <aside class="{rail_class}" aria-label="Article sidebar">\n        <div class="rail-stack">\n{rail}\n        </div>\n      </aside>'

    band_html = ""
    if band:
        band_html = f'\n  <div class="shell page-band">\n{band}\n  </div>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#0a0a0f">
  <link rel="icon" href="@@assets/icons/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="@@css/style.css">
  <link rel="stylesheet" href="@@css/responsive.css">
</head>
<body>
  {header(active)}
{band_html}
  <div class="shell {layout_class}">
    {sidebar(active)}

    {main_open}
{body}
    </main>
{rail_html}
  </div>

  {footer()}

  <script src="@@js/articles.js"></script>
  <script src="@@js/search.js"></script>
  <script src="@@js/main.js"></script>
</body>
</html>
"""


def write_page(path, html, base):
    html = html.replace("@@", base)
    html = number_reference_lists(html)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("wrote", os.path.relpath(path, os.path.dirname(os.path.dirname(path))))


import os
import re

REF_OL_RE = re.compile(r'(<ol class="ref-list">)(.*?)(</ol>)', re.S)
REF_LI_RE = re.compile(r'<li>')


def number_reference_lists(html):
    """Give every reference <li> an id so in-text #ref-N links resolve."""
    def repl(match):
        open_tag, inner, close_tag = match.group(1), match.group(2), match.group(3)
        counter = {"n": 0}

        def li_repl(_m):
            counter["n"] += 1
            return '<li id="ref-%d">' % counter["n"]

        return open_tag + REF_LI_RE.sub(li_repl, inner) + close_tag

    return REF_OL_RE.sub(repl, html)
