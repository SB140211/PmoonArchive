"""Homepage body + right rail for the Project Moon Archive."""

GAMES = [
    {
        "id": "lobotomy",
        "file": "lobotomy-corporation", "img": "official/steam-lobotomy-capsule.jpg",
        "title": "Lobotomy Corporation",
        "year": "2018",
        "genre": "Management simulation &middot; Horror roguelike",
        "blurb": "Run Facility X-394 for Lobotomy Corporation: contain Abnormalities, harvest Enkephalin, and keep your Agents alive through the daily quota and the Ordeals that interrupt it.",
        "meta": "Windows &middot; 9 Apr 2018",
        "tag": "Where it begins",
    },
    {
        "id": "ruina",
        "file": "library-of-ruina", "img": "official/steam-ruina-capsule.jpg",
        "title": "Library of Ruina",
        "year": "2021",
        "genre": "Deck-building RPG &middot; Visual novel",
        "blurb": "Angela's Library opens its doors. Build decks from Key and Combat pages, win receptions against the City's Fixers, and read the books your guests become.",
        "meta": "Windows, Xbox One &middot; 10 Aug 2021",
        "tag": "The direct sequel",
    },
    {
        "id": "limbus",
        "file": "limbus-company", "img": "official/steam-limbus-capsule.jpg",
        "title": "Limbus Company",
        "year": "2023",
        "genre": "Gacha RPG &middot; Turn-based",
        "blurb": "Thirteen Sinners, one bus, and a hunt for Golden Boughs across twenty-six Districts. Dante manages a crew that would rather not be managed.",
        "meta": "Windows, iOS, Android &middot; 26 Feb 2023",
        "tag": "The current chapter",
    },
]

CATEGORIES = [
    ("Pages that catalog the Sinners, the Sephirah and the Patron Librarians.", "characters", "Characters", "C", "pages/characters.html"),
    ("Systems explained with tables: work types, risk levels, clashes, E.G.O.", "mechanics", "Game mechanics", "M", "pages/mechanics.html"),
    ("The City, the Wings, the Light, and the order the stories happen in.", "lore", "Story &amp; lore", "L", "pages/lore.html"),
    ("How Abnormalities are coded, contained, and fought &mdash; plus Ordeals.", "abnormalities", "Abnormalities", "A", "pages/abnormalities.html"),
    ("The Head, the Wings, Fixers, Associations and the Five Fingers.", "organizations", "Organizations", "O", "pages/organizations.html"),
    ("Release order, platforms and how the three games connect.", "games", "Games overview", "G", "pages/games.html"),
]

POPULAR = [
    ("Dante", "Sinner #10 &middot; Limbus Company", "pages/character.html?id=dante", "Character"),
    ("Library of Ruina", "2021 &middot; Receptions and deck-building", "pages/games.html#ruina", "Game"),
    ("E.G.O", "Extermination of Geometrical Organ", "pages/mechanics.html#ego", "Mechanic"),
    ("Fixers", "Grade 9 to Grade 1, and the Colors above them", "pages/organizations.html#fixers", "Faction"),
    ("The City", "Twenty-six Districts, Nests and Backstreets", "pages/lore.html#city", "Lore"),
    ("Angela", "Director of the Library", "pages/character.html?id=angela", "Character"),
]

UPDATED = [
    ("Abnormality classification", "Abnormalities &middot; code letters F, T, O and M explained", "pages/abnormalities.html#classification", "4 Dec 2026"),
    ("Clashes &amp; coins", "Mechanics &middot; how a Limbus Company clash resolves", "pages/mechanics.html#clashes", "3 Dec 2026"),
    ("The Golden Boughs", "Lore &middot; what the LCB is actually collecting", "pages/lore.html#boughs", "2 Dec 2026"),
    ("Associations", "Organizations &middot; the twelve numbered Fixer bodies", "pages/organizations.html#associations", "29 Nov 2026"),
    ("Roland", "Characters &middot; the Black Silence and the Floor of General Works", "pages/character.html?id=roland", "27 Nov 2026"),
    ("Ordeals", "Mechanics &middot; dawn, noon, dusk and midnight waves", "pages/mechanics.html#ordeals", "24 Nov 2026"),
]

FEATURED = [
    ("10", "Dante", "Manager, LCB", "dante", "official/sprites/dante.png"),
    ("01", "Yi Sang", "Sinner #1", "yi-sang", "official/sprites/yi-sang.png"),
    ("02", "Faust", "Sinner #2", "faust", "official/sprites/faust.png"),
    ("R", "Roland", "The Black Silence", "roland", "official/sprites/roland.png"),
    ("AI", "Angela", "Director, the Library", "angela", "official/sprites/angela.png"),
]

STATS = [
    ("3", "Games indexed"),
    ("26", "Districts of the City"),
    ("13", "Sinners on the bus"),
    ("10", "Sephirot of Facility X-394"),
]


def band():
    """The hero sits in its own full-width band above the three-column grid."""
    stats = "\n".join(
        f'<div class="hero__stat"><b>{value}</b><span>{label}</span></div>'
        for value, label in STATS
    )
    return f"""      <section class="hero" aria-labelledby="hero-title">
        <div class="hero__inner">
          <div class="hero__copy">
            <p class="eyebrow">An unofficial encyclopedia of the City</p>
            <h1 class="hero__title" id="hero-title">Every District,<br> every Sinner,<br> <em>every book.</em></h1>
            <p class="hero__lead">A reference archive for Project Moon&rsquo;s three games &mdash; <em>Lobotomy Corporation</em>, <em>Library of Ruina</em> and <em>Limbus Company</em>. Characters, mechanics, factions and lore, each article sourced and each unverified claim marked as such.</p>
            <div class="hero__actions">
              <a class="btn" href="pages/characters.html">
                Browse characters
                <svg class="btn__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
              </a>
              <a class="btn btn--ghost" href="pages/games.html">Start with the games</a>
            </div>
          </div>
          <div class="hero__side">
            <figure class="hero__art">
              <img src="assets/images/official/steam-limbus-hero.jpg" alt="Key art from Limbus Company" width="1400" height="450" loading="eager" decoding="async">
              <figcaption>Limbus Company &middot; official key art</figcaption>
            </figure>
            <div class="hero__stats" aria-label="Archive at a glance">
              {stats}
            </div>
          </div>
        </div>
      </section>"""


def body():
    game_cards = "\n".join(
        f"""<a class="game-card reveal" href="pages/games.html#{g["id"]}">
            <span class="game-card__media">
              <span class="game-card__year">{g["year"]}</span>
              <img src="assets/images/{g["img"]}" alt="Cover art for {g["title"]}" width="616" height="353" loading="lazy" decoding="async">
            </span>
            <span class="game-card__body">
              <h3>{g["title"]}</h3>
              <span class="game-card__genre">{g["genre"]}</span>
              <p>{g["blurb"]}</p>
              <span class="game-card__foot"><span>{g["meta"]}</span><span class="arrow" aria-hidden="true">&rarr;</span></span>
            </span>
          </a>"""
        for g in GAMES
    )

    cat_cards = "\n".join(
        f"""<a class="cat-card reveal" href="{href}">
            <span class="cat-card__glyph" aria-hidden="true">{mark}</span>
            <h3>{title}</h3>
            <p>{desc}</p>
            <span class="cat-card__count">Browse &rarr;</span>
          </a>"""
        for desc, slug, title, mark, href in CATEGORIES
    )

    rank_items = "\n".join(
        f"""<li class="rank-item">
            <a class="rank-link" href="{href}">
              <span class="rank-body">
                <span class="rank-title">{title}</span>
                <span class="rank-meta">{meta}</span>
              </span>
              <span class="rank-tag chip chip--muted">{kind}</span>
            </a>
          </li>"""
        for title, meta, href, kind in POPULAR
    )

    upd_items = "\n".join(
        f"""<li class="upd-item">
            <a class="upd-link" href="{href}">
              <span class="upd-dot" aria-hidden="true"></span>
              <span class="upd-body">
                <span class="upd-title">{title}</span>
                <span class="upd-sub">{sub}</span>
              </span>
              <time class="upd-date">{date}</time>
            </a>
          </li>"""
        for title, sub, href, date in UPDATED
    )

    char_cards = "\n".join(
        f"""<a class="char-card reveal" href="pages/character.html?id={cid}">
            <span class="char-card__media">
              <span class="char-card__num">#{num}</span>
              <img src="assets/images/{img}" alt="Story sprite of {name}" loading="lazy" decoding="async">
            </span>
            <span class="char-card__body">
              <span class="char-card__name">{name}</span>
              <span class="char-card__role">{role}</span>
            </span>
          </a>"""
        for num, name, role, cid, img in FEATURED
    )

    return f"""      <section class="section" aria-labelledby="games-heading" style="margin-top:0">
        <div class="section__head">
          <div class="section__titles">
            <p class="eyebrow eyebrow--muted">Featured games</p>
            <h2 class="section__title" id="games-heading">Three games, one City</h2>
            <p class="section__note">All three are made by Project Moon and share a setting. They are not interchangeable: each one has its own genre, its own cast and its own place in the timeline.</p>
          </div>
          <a class="section__link" href="pages/games.html">All games</a>
        </div>
        <div class="game-grid">
          {game_cards}
        </div>
      </section>

      <section class="section" aria-labelledby="cats-heading">
        <div class="section__head">
          <div class="section__titles">
            <p class="eyebrow eyebrow--muted">Quick navigation</p>
            <h2 class="section__title" id="cats-heading">Browse by category</h2>
          </div>
          <a class="section__link" href="pages/search.html">Search everything</a>
        </div>
        <div class="cat-grid">
          {cat_cards}
        </div>
      </section>

      <section class="section" aria-labelledby="reading-heading">
        <div class="section__head">
          <div class="section__titles">
            <p class="eyebrow eyebrow--muted">Where to start</p>
            <h2 class="section__title" id="reading-heading">Reading the series in order</h2>
            <p class="section__note">The release order is also the recommended reading order for the games; the web fiction fills the gaps between them.</p>
          </div>
          <a class="section__link" href="pages/lore.html#chronology">Full chronology</a>
        </div>
        <ol class="timeline">
          <li>
            <span class="timeline__when">2018 &middot; first</span>
            <span class="timeline__what">Lobotomy Corporation</span>
            <p class="timeline__desc">Facility X-394, the Abnormalities, the Sephirot and the Seed of Light. Everything later assumes you have seen how this ends.</p>
          </li>
          <li>
            <span class="timeline__when">2020&ndash;2021 &middot; between</span>
            <span class="timeline__what">WonderLab and The Distortion Detective</span>
            <p class="timeline__desc">A comic set in a Lobotomy Corporation branch, and a web novel about investigating Distortions in District 14. Both sit inside or immediately after the first game&rsquo;s timeframe.</p>
          </li>
          <li>
            <span class="timeline__when">2021 &middot; second</span>
            <span class="timeline__what">Library of Ruina</span>
            <p class="timeline__desc">The direct sequel. Angela builds the Library out of the Seed of Light, and the City learns what a Distortion is.</p>
          </li>
          <li>
            <span class="timeline__when">2022 &middot; interquel</span>
            <span class="timeline__what">Leviathan</span>
            <p class="timeline__desc">The web novel that connects <em>Library of Ruina</em>&rsquo;s true ending to the beginning of <em>Limbus Company</em>, and introduces Vergilius and Charon.</p>
          </li>
          <li>
            <span class="timeline__when">2023&ndash; &middot; current</span>
            <span class="timeline__what">Limbus Company</span>
            <p class="timeline__desc">The third game, released in episodes called Cantos. It is still being updated, so its story is ongoing.</p>
          </li>
        </ol>
      </section>

      <section class="section" aria-labelledby="popular-heading">
        <div class="section__head">
          <div class="section__titles">
            <p class="eyebrow eyebrow--muted">Popular articles</p>
            <h2 class="section__title" id="popular-heading">Most consulted entries</h2>
          </div>
          <a class="section__link" href="pages/search.html">Browse index</a>
        </div>
        <div class="split">
          <div>
            <ol class="rank-list">
              {rank_items}
            </ol>
          </div>
          <div>
            <p class="eyebrow eyebrow--muted">Recently updated</p>
            <ul class="upd-list">
              {upd_items}
            </ul>
            <div class="callout callout--note" style="margin-top:1.1rem">
              <strong class="callout__title">Editorial policy</strong>
              <p>Articles are written from the games and the official store pages first. Community wikis are secondary sources and are always labelled as such in the Sources section.</p>
            </div>
          </div>
        </div>
      </section>

      <section class="section" aria-labelledby="chars-heading">
        <div class="section__head">
          <div class="section__titles">
            <p class="eyebrow eyebrow--muted">Featured characters</p>
            <h2 class="section__title" id="chars-heading">Faces of the City</h2>
          </div>
          <a class="section__link" href="pages/characters.html">All characters</a>
        </div>
        <div class="char-strip">
          {char_cards}
        </div>
      </section>

      <div class="quote-band reveal">
        <blockquote>
          &ldquo;Every Abnormality may not have a reason to exist, but they all have a will to persist.&rdquo;
        </blockquote>
        <cite>Flavour text attributed to the Singing Machine, <em>Lobotomy Corporation</em></cite>
      </div>
"""


def rail():
    return """          <div class="rail-card">
            <h2 class="rail-card__title">Start here</h2>
            <ul class="rail-list">
              <li><a href="pages/games.html"><span class="rail-num">01</span> Games overview &amp; release order</a></li>
              <li><a href="pages/lore.html#city"><span class="rail-num">02</span> What the City actually is</a></li>
              <li><a href="pages/characters.html"><span class="rail-num">03</span> Character index</a></li>
              <li><a href="pages/mechanics.html#ego"><span class="rail-num">04</span> E.G.O explained</a></li>
            </ul>
          </div>

          <div class="rail-card">
            <h2 class="rail-card__title">Featured article</h2>
            <a class="related-card" href="pages/mechanics.html#clashes" style="margin-bottom:0.7rem">
              <span class="related-card__mark" aria-hidden="true">C</span>
              <span class="related-card__body">
                <span class="related-card__title">Clashes &amp; coins</span>
                <span class="related-card__cat">Mechanic</span>
              </span>
            </a>
            <p style="font-size:0.82rem;line-height:1.62;color:#9b968f;margin:0">Limbus Company resolves fights by flipping coins on both sides of a clash. Base power, coin power and sanity decide who keeps their coins.</p>
            <a class="link-arrow" href="pages/mechanics.html#clashes" style="display:inline-block;margin-top:0.6rem;font-size:0.78rem">Read the article &rarr;</a>
          </div>

          <div class="rail-card">
            <h2 class="rail-card__title">Note on sources</h2>
            <p style="font-size:0.81rem;line-height:1.62;color:#9b968f;margin:0 0 0.6rem">This is a private fan project. Game names and characters belong to Project Moon; artwork is downloaded from the credited community wiki mirrors.</p>
            <ul class="rail-list">
              <li><a href="pages/search.html">Search the archive</a></li>
              <li><a href="pages/lore.html#chronology">Chronology</a></li>
            </ul>
          </div>"""
