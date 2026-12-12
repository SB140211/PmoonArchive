"""Bodies for lore.html, abnormalities.html, organizations.html, games.html and search.html."""


# --------------------------------------------------------------------------- #
# lore.html
# --------------------------------------------------------------------------- #

def lore_body():
    return """      <nav class="breadcrumb" aria-label="Breadcrumb"><ol>
        <li><a href="../index.html">Home</a></li>
        <li><span aria-current="page">Story &amp; lore</span></li>
      </ol></nav>

      <header class="page-head">
        <p class="eyebrow">Reference</p>
        <h1 class="page-title">Story &amp; lore</h1>
        <p class="page-desc">The City, the Wings, the Light and the Distortion: the setting that <em>Lobotomy Corporation</em>, <em>Library of Ruina</em> and <em>Limbus Company</em> all share. This page describes the world as the games establish it, and marks where a detail is a late-game reveal.</p>
      </header>

      <nav class="toc" aria-labelledby="toc-heading" data-toc>
        <div class="toc__head">
          <h2 id="toc-heading">Contents</h2>
          <button type="button" class="toc__toggle" aria-expanded="true" aria-controls="toc-list">Hide</button>
        </div>
        <ol class="toc__list" id="toc-list"></ol>
      </nav>

      <div class="prose">

        <h2 id="setting">The setting in brief</h2>
        <p>Every Project Moon game takes place in the same place: <strong>the City</strong>, a dystopian metropolis of twenty-six <strong>Districts</strong>. Each District is split into a <strong>Nest</strong> &mdash; the urban area supported by the corporations &mdash; and the <strong>Backstreets</strong>, which the corporations do not police. Each District is governed by a <strong>Wing</strong>, a megacorporation named after a letter of the alphabet and powered by a unique technology called a <strong>Singularity</strong>.</p>
        <p>Above the Wings sits <strong>the Head</strong>, which enforces the City&rsquo;s taboos. Below and between them work the <strong>Fixers</strong>, licensed mercenaries graded from 9 to 1, and the <strong>Syndicates</strong> that run the Backstreets.<sup><a href="#ref-1">[1]</a></sup></p>
        <div class="callout callout--note">
          <strong class="callout__title">A note on canonicity</strong>
          <p>All three games are set in this world, but they are set at different times and follow different casts. This page flags which game establishes each fact so that, for example, a detail from <em>Limbus Company</em> is not read back into <em>Lobotomy Corporation</em> as if it had always been true.</p>
        </div>

        <h2 id="city">The City</h2>
        <p>The City is divided into twenty-six Districts, each with its own technology level, culture and local customs. <em>Limbus Company</em>&rsquo;s official site makes the point that customs vary wildly between Nests &mdash; what is courtesy in one Nest can be a grave insult in the next &mdash; and advises reading up on local taboos before travelling.<sup><a href="#ref-2">[2]</a></sup></p>
        <h3>Nests and Backstreets</h3>
        <p>A Nest is the part of a District the resident Wing maintains. The Backstreets are everything outside that protection: poorer, unregulated, and largely controlled by Syndicates. The distinction matters in every game, but it is sharpest in <em>Library of Ruina</em> and <em>Limbus Company</em>, where characters move constantly between the two.</p>
        <h3>Singularities</h3>
        <p>Each Wing holds a Singularity &mdash; a technology that bends the ordinary laws of physics, patented by the Head and defended fiercely. Lobotomy Corporation&rsquo;s Singularity is <strong>Cogito</strong>, the substance that lets the company extract and materialise ideas from the human mind.<sup><a href="#ref-3">[3]</a></sup></p>

        <h2 id="seed">The Seed of Light</h2>
        <p>The <strong>Seed of Light</strong> was Carmen&rsquo;s project: an attempt to give the people of the City the light of their own potential and so break the cycle of suffering the City runs on. The project is the reason Lobotomy Corporation exists in the form the first game depicts.<sup><a href="#ref-4">[4]</a></sup></p>
        <h3>White Nights and Dark Days</h3>
        <p>At the end of <em>Lobotomy Corporation</em>&rsquo;s true ending, the Seed of Light is released. The period that follows is called the <strong>White Nights and Dark Days</strong>. Angela takes the remainder of the light for herself, and the City is left with an incomplete seed &mdash; people must now reach their own potential individually, or fail to.<sup><a href="#ref-5">[5]</a></sup></p>
        <div class="callout callout--spoiler">
          <strong class="callout__title">Spoiler notice</strong>
          <p>The White Nights and Dark Days are the hinge between the first and second games. If you intend to play <em>Lobotomy Corporation</em> unspoiled, stop reading this page here.</p>
        </div>

        <h2 id="distortion">The Distortion phenomenon</h2>
        <p>After the Seed of Light spreads, people under intense emotional pressure begin to hear the voice of a woman. Those who listen and obey it transform into monstrous entities called <strong>Distortions</strong>. Those who refuse it may instead manifest <strong>E.G.O</strong> &mdash; equipment and abilities drawn from their own mind.<sup><a href="#ref-6">[6]</a></sup></p>
        <p>The phenomenon is graded as an <strong>Urban Nightmare</strong>-class threat in the City&rsquo;s own classification, which is why so many organisations begin investigating it. <em>The Distortion Detective</em>, a web novel set during <em>Library of Ruina</em>, follows one such investigation; <em>Limbus Company</em> is built around the aftermath.<sup><a href="#ref-7">[7]</a></sup></p>
        <h3>How it differs from an Abnormality</h3>
        <p>Distortions resemble Abnormalities but are not the same thing. An Abnormality arises from humanity&rsquo;s collective unconscious and, in Lobotomy Corporation&rsquo;s case, was largely manufactured through experimentation. A Distortion is an individual human, transformed by their own emotions. The distinction is stated explicitly by the ProjectMoon Wiki and is consistent with how both games treat the two categories.<sup><a href="#ref-6">[6]</a></sup></p>

        <h2 id="boughs">Golden Boughs</h2>
        <p><strong>Golden Boughs</strong> are small, branch-shaped objects that glow gold. They are the main objective of <em>Limbus Company</em>&rsquo;s LCB department. Vergilius describes them as a potent energy source holding the essence of many technological marvels, and they are found in the underground remnants of old Lobotomy Corporation branches scattered across the City.<sup><a href="#ref-8">[8]</a></sup></p>
        <h3>Resonance</h3>
        <p>When the bus comes close to a Bough, it resonates with a specific Sinner and displays that Sinner&rsquo;s memories to everyone nearby. This is the game&rsquo;s narrative device for its Cantos: each Bough is tied to the Sinner whose past it unlocks.<sup><a href="#ref-8">[8]</a></sup></p>

        <h2 id="chronology">Chronology</h2>
        <p>The order below is release order, which is also the order the games expect you to experience them in. It is not the in-universe chronological order of every scene &mdash; <em>Leviathan</em> and <em>The Distortion Detective</em> deliberately overlap the games.</p>
        <ol class="timeline">
          <li>
            <span class="timeline__when">2018</span>
            <span class="timeline__what">Lobotomy Corporation</span>
            <p class="timeline__desc">The first game. Facility X-394, the Sephirot, the Seed of Light. Its true ending is the starting point for everything else.</p>
          </li>
          <li>
            <span class="timeline__when">2020&ndash;2021</span>
            <span class="timeline__what">WonderLab (comic)</span>
            <p class="timeline__desc">Set in Lobotomy Corporation branch O-5681 during the first game. Note that the comic was withdrawn at its author&rsquo;s request in 2023 and is no longer considered canon by the community wiki.<sup><a href="#ref-9">[9]</a></sup></p>
          </li>
          <li>
            <span class="timeline__when">2020&ndash;2021</span>
            <span class="timeline__what">The Distortion Detective (web novel)</span>
            <p class="timeline__desc">Set in District 14 after Lobotomy Corporation and during Library of Ruina. Follows Detective Moses and her assistant Ezra. The novel was cancelled in favour of a planned game adaptation.<sup><a href="#ref-7">[7]</a></sup></p>
          </li>
          <li>
            <span class="timeline__when">2021</span>
            <span class="timeline__what">Library of Ruina</span>
            <p class="timeline__desc">The direct sequel. Angela&rsquo;s Library, the receptions, and the City&rsquo;s discovery of the Distortion phenomenon.</p>
          </li>
          <li>
            <span class="timeline__when">2022</span>
            <span class="timeline__what">Leviathan (web novel / manhwa)</span>
            <p class="timeline__desc">An interquel between Library of Ruina&rsquo;s true ending and Limbus Company&rsquo;s opening. Introduces Vergilius and Charon.<sup><a href="#ref-10">[10]</a></sup></p>
          </li>
          <li>
            <span class="timeline__when">2023&ndash;</span>
            <span class="timeline__what">Limbus Company</span>
            <p class="timeline__desc">The third game, delivered in Cantos with Intervallos between them. Ongoing, so its story is not yet complete.</p>
          </li>
        </ol>

        <h2 id="themes">Themes and framing</h2>
        <p>Project Moon&rsquo;s writing returns to a small set of questions across all three games: whether a person can be reduced to their function, whether suffering can be redeemed, and whether a collective can hold together under pressure. The games state these through structure as much as dialogue &mdash; <em>Lobotomy Corporation</em> makes you manage people as resources, <em>Library of Ruina</em> makes you read them as books, and <em>Limbus Company</em> makes you command a crew that resents being commanded.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-4">[4]</a></sup></p>
        <div class="callout callout--verify">
          <strong class="callout__title">Interpretation, not canon</strong>
          <p>The paragraph above is an editorial reading of the three games&rsquo; design, not a statement the games make about themselves. It is included because readers arrive with this question constantly, and it is labelled so it is not confused with canon.</p>
        </div>

        <div class="references" id="references">
          <h2>Sources and references</h2>
          <p class="ref-intro">Lore pages are the easiest place to accidentally publish fan theory as fact. Everything below is either stated by an official source, summarised by a peer-reviewed-style encyclopedia entry, or explicitly attributed to a community wiki.</p>
          <ol class="ref-list">
            <li><a href="https://en.wikipedia.org/wiki/Limbus_Company" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Limbus Company</a> (the City, Districts, Wings, Singularities, Fixers, the Head) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://limbuscompany.global/" target="_blank" rel="noopener noreferrer">Limbus Company &mdash; official website</a> (the City and its 26 Districts) <span class="ref-kind">&mdash; Official (primary)</span></li>
            <li><a href="https://en.wikipedia.org/wiki/Lobotomy_Corporation" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Lobotomy Corporation</a> (Cogito, Enkephalin, Wings of the World) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Carmen" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Carmen</a> (the Seed of Light project) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/White_Days_and_Dark_Nights" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; White Days and Dark Nights</a> <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/E.G.O" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; E.G.O</a> (E.G.O vs Distortion, Urban Nightmare grading) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/Distortion_Detective" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; Distortion Detective</a> <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://limbuscompany.fandom.com/wiki/Golden_Bough" target="_blank" rel="noopener noreferrer">Limbus Company Wiki &mdash; Golden Bough</a> <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/WonderLab" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; WonderLab</a> (status of the comic) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://en.wikipedia.org/wiki/Library_of_Ruina" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Library of Ruina</a> (<em>Leviathan</em> as an interquel) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
          </ol>
        </div>

        <section class="related" aria-labelledby="related-heading">
          <h2 id="related-heading" data-no-toc>Related articles</h2>
          <div class="related__grid">
            <a class="related-card" href="organizations.html#head"><span class="related-card__mark" aria-hidden="true">H</span><span class="related-card__body"><span class="related-card__title">The Head</span><span class="related-card__cat">Organization</span></span></a>
            <a class="related-card" href="mechanics.html#ego"><span class="related-card__mark" aria-hidden="true">E</span><span class="related-card__body"><span class="related-card__title">E.G.O</span><span class="related-card__cat">Mechanic</span></span></a>
            <a class="related-card" href="character.html?id=carmen"><span class="related-card__mark" aria-hidden="true">C</span><span class="related-card__body"><span class="related-card__title">Carmen</span><span class="related-card__cat">Character</span></span></a>
            <a class="related-card" href="abnormalities.html"><span class="related-card__mark" aria-hidden="true">A</span><span class="related-card__body"><span class="related-card__title">Abnormalities</span><span class="related-card__cat">Bestiary</span></span></a>
          </div>
        </section>

        <nav class="page-nav" aria-label="Article navigation">
          <a href="mechanics.html"><span>Previous</span><b>Game mechanics</b></a>
          <a class="is-next" href="abnormalities.html"><span>Next</span><b>Abnormalities &amp; enemies</b></a>
        </nav>
      </div>
"""


# --------------------------------------------------------------------------- #
# abnormalities.html
# --------------------------------------------------------------------------- #

def abnormalities_body():
    entries = [
        ("scorched-girl", "Scorched Girl", "F-01-02", "TETH", "official/abn-scorched-art.jpg",
         "A small, charred figure with a matchstick for a body, associated with fire and with the fear of being consumed. It is one of the earliest Abnormalities a player meets, and it reappears in <em>Library of Ruina</em> as a Floor of History Abnormality.",
         "Breaches when its Qliphoth counter reaches zero; deals Red damage."),
        ("mountain", "Mountain of Smiling Bodies", "T-01-75", "ALEPH", "official/abn-mountain.png",
         "A shifting mound of corpses that grows as it absorbs bodies. Its ALEPH grading places it among the most dangerous containment units in the facility, and its Black damage makes it a threat to both HP and SP.",
         "Breaches; grows stronger as it consumes."),
        ("little-red", "Little Red Riding Hooded Mercenary", "F-01-57", "WAW", "official/abn-little-red.png",
         "A fairy-tale Abnormality: a mercenary in a red hood, hunting the wolf. Its work results change depending on how the player treats it, and it is one of the clearer examples of the F (fairytale) classification.",
         "Breaches; deals Red damage."),
        ("queen", "The Queen of Hatred", "O-01-04", "WAW", "official/abn-queen.png",
         "A magical-girl Abnormality who announces herself in the name of love and justice. Her mood swings decide whether she fights for the facility or against it, making her one of the more mechanically distinctive WAW units.",
         "Breaches; deals Black damage; has a snake-like second form."),
        ("snow-white", "Snow White's Apple", "F-04-42", "WAW", "official/abn-snow-white.png",
         "An apple-tree Abnormality drawn from the Snow White fairy tale, with Black damage and a small Qliphoth counter. In <em>Library of Ruina</em> it becomes the Floor of History&rsquo;s realisation encounter.",
         "Breaches; facility-wide effect."),
        ("blue-star", "Blue Star", "O-03-93", "ALEPH", "official/abn-blue-star.png",
         "An amalgamation of grey legs protruding from a glowing blue heart, classified O (original) &mdash; it does not derive from a story or a trauma. Its 33 emotional boxes and White damage make it a long, punishing suppression.",
         "Breaches; deals White damage; affects the whole facility."),
    ]

    cards = "\n".join(
        f"""<article class="media-card media-card--sprite reveal" id="{aid}">
            <span class="media-card__stage"><img src="../assets/images/{img}" alt="Official artwork of {name}" loading="lazy" decoding="async"></span>
            <div class="media-card__body">
              <h3>{name}</h3>
              <p>{desc}</p>
              <div class="media-card__foot">
                <span class="chip chip--burgundy">{code}</span>
                <span class="chip chip--gold">{risk}</span>
              </div>
              <p style="font-size:0.75rem;color:#6d6862;margin:0.6rem 0 0">{note}</p>
            </div>
          </article>"""
        for aid, name, code, risk, img, desc, note in entries
    )

    return f"""      <nav class="breadcrumb" aria-label="Breadcrumb"><ol>
        <li><a href="../index.html">Home</a></li>
        <li><span aria-current="page">Abnormalities &amp; enemies</span></li>
      </ol></nav>

      <header class="page-head">
        <p class="eyebrow">Bestiary</p>
        <h1 class="page-title">Abnormalities &amp; enemies</h1>
        <p class="page-desc">Entities manifested from the human mind, contained and harvested by Lobotomy Corporation and fought again in both sequels. This page covers how they are classified, a set of documented examples, and the Ordeals that cannot be contained at all.</p>
      </header>

      <nav class="toc" aria-labelledby="toc-heading" data-toc>
        <div class="toc__head">
          <h2 id="toc-heading">Contents</h2>
          <button type="button" class="toc__toggle" aria-expanded="true" aria-controls="toc-list">Hide</button>
        </div>
        <ol class="toc__list" id="toc-list"></ol>
      </nav>

      <div class="prose">

        <h2 id="overview">What an Abnormality is</h2>
        <p>Abnormalities are entities representing concepts born from the human mind: fears, complexes, desires, and stories. The games treat them as a different form of humanity rather than as animals or machines, and because they are fantasies made real they do not obey ordinary physical law.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>Lobotomy Corporation uses them for study, for power generation and for harvesting E.G.O equipment. The company does not negotiate with them; it contains them in numbered units and sends Agents to work on them.</p>
        <div class="callout callout--note">
          <strong class="callout__title">Immortal by construction</strong>
          <p>Because every Abnormality is a manifested idea, it returns from any wound. Suppression in Lobotomy Corporation does not destroy an Abnormality &mdash; it returns it to its containment unit.</p>
        </div>

        <h2 id="classification">Classification</h2>
        <p>Each Abnormality carries a code in the form <strong>Letter&ndash;NN&ndash;NN</strong>. The first letter denotes where the idea came from; the following number denotes the shape or form category; the last is a unique identifier.</p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Source letters in the classification code</caption>
            <thead><tr><th scope="col">Letter</th><th scope="col">Source</th><th scope="col">Meaning</th></tr></thead>
            <tbody>
              <tr><td>F</td><td>Fairytale</td><td>Fairy tales, folklore, forgotten stories and urban legends.</td></tr>
              <tr><td>T</td><td>Trauma</td><td>Traumatic experiences, phobias, or intense emotions.</td></tr>
              <tr><td>O</td><td>Original</td><td>Originates from beyond the City or reality, or has no clear cause; also the catch-all category.</td></tr>
              <tr><td>D</td><td>Donation</td><td>Abnormalities created by Tumblbug backers of the original Kickstarter. Optional; not required for completion.</td></tr>
              <tr><td>M</td><td>Unknown</td><td>Appears in <em>Limbus Company</em>, not in <em>Lobotomy Corporation</em>. The letter is unexplained, though the community notes the examples are mythological.</td></tr>
            </tbody>
          </table>
        </div>
        <p>The F, T and O designations are documented in the <em>Lobotomy Corporation ArtBook</em>; M appears only in <em>Limbus Company</em> and has no official explanation. The second number is not officially explained either &mdash; the readings of it in circulation are community analysis, and this page does not present them as canon.<sup><a href="#ref-1">[1]</a></sup></p>

        <h2 id="risk">Risk levels</h2>
        <p>Every Abnormality is graded from <strong>ZAYIN</strong> (safest) through <strong>TETH</strong>, <strong>HE</strong> and <strong>WAW</strong> to <strong>ALEPH</strong> (most dangerous). The same scale grades E.G.O equipment, so a risk level tells you both how hard an entity is to manage and how strong its gear is. The full table is on the <a href="mechanics.html#risk">mechanics page</a>.</p>

        <h2 id="entries">Documented Abnormalities</h2>
        <p>The six below are documented with verified codes and risk levels. Illustrations are official in-game art, downloaded from the community wiki mirrors credited below.</p>
        <div class="card-grid" style="margin-top:1.3rem">
          {cards}
        </div>

        <h2 id="ordeal-classes">Ordeals</h2>
        <p>Ordeals are not Abnormalities. They cannot be contained, they spawn anywhere in the facility, and they are graded by <em>time</em> rather than by risk level.</p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>The four Ordeal times</caption>
            <thead><tr><th scope="col">Time</th><th scope="col">When</th><th scope="col">Character</th></tr></thead>
            <tbody>
              <tr><td>Dawn</td><td>Earliest in the day</td><td>The first and weakest wave; introduces the mechanic.</td></tr>
              <tr><td>Noon</td><td>Mid-day</td><td>Stronger waves that demand prepared suppression teams.</td></tr>
              <tr><td>Dusk</td><td>Late</td><td>Heavy waves; frequently the run-ending event.</td></tr>
              <tr><td>Midnight</td><td>Latest</td><td>The strongest, reserved for long days.</td></tr>
            </tbody>
          </table>
        </div>
        <p>Within each time there are colour variants &mdash; Amber, Crimson, Green, Indigo and Violet are the ones the community wiki illustrates. Ordeals do not attack their own colour but will attack other Ordeals, Abnormalities and employees alike.<sup><a href="#ref-2">[2]</a></sup></p>

        <h2 id="distortions">Distortions as enemies</h2>
        <p>From <em>Library of Ruina</em> onwards, a second category of hostile entity exists alongside Abnormalities: <strong>Distortions</strong>. These are former humans who gave in to their emotions after the Seed of Light spread. They are graded by the City as an Urban Nightmare-class threat and appear as bosses throughout <em>Limbus Company</em>&rsquo;s Cantos.<sup><a href="#ref-3">[3]</a></sup></p>
        <p>The distinction matters for reading the bestiary: an Abnormality is a manifestation of a collective idea, while a Distortion is a specific person&rsquo;s collapse. The <a href="lore.html#distortion">lore page</a> covers the phenomenon itself.</p>

        <div class="references" id="references">
          <h2>Sources and references</h2>
          <p class="ref-intro">Codes, risk levels and damage types are transcribed from the Lobotomy Corporation Wiki&rsquo;s per-Abnormality articles, which record the in-game values. Where the underlying meaning is not officially explained, the text says so.</p>
          <ol class="ref-list">
            <li><a href="https://lobotomycorp.fandom.com/wiki/Abnormalities" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Abnormalities</a> (definition, classification code letters) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Ordeals" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Ordeals</a> <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/E.G.O" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; E.G.O</a> (Distortions and their threat grading) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Scorched_Girl" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Scorched Girl</a> (F-01-02, TETH) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Mountain_of_Smiling_Bodies" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Mountain of Smiling Bodies</a> (T-01-75, ALEPH) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Little_Red_Riding_Hooded_Mercenary" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Little Red Riding Hooded Mercenary</a> (F-01-57, WAW) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/The_Queen_of_Hatred" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; The Queen of Hatred</a> (O-01-04, WAW) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Snow_White%27s_Apple" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Snow White&rsquo;s Apple</a> (F-04-42, WAW) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Blue_Star" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Blue Star</a> (O-03-93, ALEPH) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://en.wikipedia.org/wiki/Lobotomy_Corporation" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Lobotomy Corporation</a> (Abnormalities and the risk scale) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
          </ol>
        </div>

        <section class="related" aria-labelledby="related-heading">
          <h2 id="related-heading" data-no-toc>Related articles</h2>
          <div class="related__grid">
            <a class="related-card" href="mechanics.html#risk"><span class="related-card__mark" aria-hidden="true">R</span><span class="related-card__body"><span class="related-card__title">Risk levels</span><span class="related-card__cat">Mechanic</span></span></a>
            <a class="related-card" href="mechanics.html#ego"><span class="related-card__mark" aria-hidden="true">E</span><span class="related-card__body"><span class="related-card__title">E.G.O</span><span class="related-card__cat">Mechanic</span></span></a>
            <a class="related-card" href="lore.html#distortion"><span class="related-card__mark" aria-hidden="true">L</span><span class="related-card__body"><span class="related-card__title">The Distortion phenomenon</span><span class="related-card__cat">Lore</span></span></a>
            <a class="related-card" href="mechanics.html#ordeals"><span class="related-card__mark" aria-hidden="true">O</span><span class="related-card__body"><span class="related-card__title">Ordeals</span><span class="related-card__cat">Mechanic</span></span></a>
          </div>
        </section>

        <nav class="page-nav" aria-label="Article navigation">
          <a href="lore.html"><span>Previous</span><b>Story &amp; lore</b></a>
          <a class="is-next" href="organizations.html"><span>Next</span><b>Organizations</b></a>
        </nav>
      </div>
"""


# --------------------------------------------------------------------------- #
# organizations.html
# --------------------------------------------------------------------------- #

def organizations_body():
    return """      <nav class="breadcrumb" aria-label="Breadcrumb"><ol>
        <li><a href="../index.html">Home</a></li>
        <li><span aria-current="page">Organizations &amp; factions</span></li>
      </ol></nav>

      <header class="page-head">
        <p class="eyebrow">Reference</p>
        <h1 class="page-title">Organizations &amp; factions</h1>
        <p class="page-desc">The City is run by corporations, policed by a body nobody can name, and staffed by mercenaries who take the jobs nobody else will. This page maps the power structure that all three games share.</p>
      </header>

      <nav class="toc" aria-labelledby="toc-heading" data-toc>
        <div class="toc__head">
          <h2 id="toc-heading">Contents</h2>
          <button type="button" class="toc__toggle" aria-expanded="true" aria-controls="toc-list">Hide</button>
        </div>
        <ol class="toc__list" id="toc-list"></ol>
      </nav>

      <div class="prose">

        <h2 id="structure">How power is arranged</h2>
        <p>Three layers matter. At the top is <strong>the Head</strong>, which governs the City and enforces its taboos. Below it are the <strong>Wings</strong>, the twenty-six corporations that each run a Nest. Below them &mdash; and overlapping the Backstreets &mdash; are the <strong>Fixers</strong> and their <strong>Associations</strong>, and the criminal <strong>Syndicates</strong>, of which the <strong>Five Fingers</strong> are the largest.<sup><a href="#ref-1">[1]</a></sup></p>
        <div class="callout callout--note">
          <strong class="callout__title">A hierarchy, not a government</strong>
          <p>The Head is not an administration in the ordinary sense. It is described as reclusive, and its law enforcement is handled by named agents rather than by institutions the reader ever sees.</p>
        </div>

        <h2 id="head">The Head</h2>
        <p>The <strong>Head</strong> is the governing body of the City, resident in the Nest of <strong>District 1</strong>, and it directly controls <strong>A Corp</strong>. Its membership is unknown; the community wiki notes that anyone who tries to investigate the Head&rsquo;s identity tends to disappear.<sup><a href="#ref-2">[2]</a></sup></p>
        <h3>The three enforcers</h3>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>The Head&rsquo;s instruments</caption>
            <thead><tr><th scope="col">Body</th><th scope="col">Role</th></tr></thead>
            <tbody>
              <tr><td>Arbiters</td><td>Agents who use Singularities, powerful enough to lay waste to a Wing.</td></tr>
              <tr><td>The Claw</td><td>Executioners sent to silence opposition.</td></tr>
              <tr><td>The Eye</td><td>Beholders; the Head&rsquo;s surveillance apparatus.</td></tr>
            </tbody>
          </table>
        </div>
        <h3>Taboos</h3>
        <p>The Head&rsquo;s laws are absolute and short. The three the community wiki records are: no sentient AI; restrictions on guns; and any clone must either be killed or moved out of the area.<sup><a href="#ref-2">[2]</a></sup> The first of these is why Angela&rsquo;s existence is a legal problem in <em>Library of Ruina</em>.</p>

        <h2 id="wings">The Wings</h2>
        <p>There are twenty-six <strong>Wings</strong>, one per District, each holding a <strong>Singularity</strong> &mdash; a technology that bends the laws of physics. The Head patents each Singularity and the Wings defend their patents fiercely. A Wing governs the Nest of its District and generally leaves the Backstreets alone, though it will punish rule-breakers anywhere in the District.<sup><a href="#ref-3">[3]</a></sup></p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Wings named in the games</caption>
            <thead><tr><th scope="col">Wing</th><th scope="col">Known for</th><th scope="col">Game</th></tr></thead>
            <tbody>
              <tr><td>L Corp</td><td>Lobotomy Corporation. Cogito, Enkephalin, Abnormality containment.</td><td><em>Lobotomy Corporation</em></td></tr>
              <tr><td>A Corp</td><td>Controlled directly by the Head; District 1.</td><td>All three</td></tr>
              <tr><td>N Corp</td><td>District 14; employs Taboo Hunters to enforce its local taboos.</td><td><em>Limbus Company</em></td></tr>
            </tbody>
          </table>
        </div>
        <p>After Lobotomy Corporation falls, no official Wing governs the Nest of District 12 &mdash; the Library occupies the site of the former L Corp headquarters. The resulting power vacuum is the subject of a great deal of <em>Library of Ruina</em> and <em>Limbus Company</em> plotting.<sup><a href="#ref-3">[3]</a></sup></p>

        <h2 id="fixers">Fixers</h2>
        <p><strong>Fixers</strong> are licensed mercenaries. Their work ranges from combat, assassination and Ruins expeditions to contract negotiation and intelligence gathering. Becoming licensed is as simple as passing a physical test administered by the Hana Association; surviving afterwards is the hard part.<sup><a href="#ref-4">[4]</a></sup></p>
        <h3>Grades</h3>
        <p>Each Fixer holds a grade from <strong>9</strong> (lowest) to <strong>1</strong> (highest). Fixers who perform feats beyond Grade 1, or who become famous enough, are promoted to <strong>Color Fixer</strong> and granted a title built from a colour and a concept. Known Color titles in the games include:</p>
        <ul>
          <li><strong>The Red Gaze</strong> &mdash; Vergilius (<em>Limbus Company</em>)</li>
          <li><strong>The Black Silence</strong> &mdash; Roland (<em>Library of Ruina</em>)</li>
          <li><strong>The Red Mist</strong> &mdash; Kali, later Gebura (<em>Lobotomy Corporation</em> / <em>Library of Ruina</em>)</li>
          <li><strong>The Purple Tear</strong> &mdash; Iori (<em>Library of Ruina</em>)</li>
          <li><strong>The Blue Reverberation</strong> &mdash; Argalia (<em>Library of Ruina</em>)</li>
        </ul>
        <h3>Offices</h3>
        <p>Fixers organise into <strong>Offices</strong>, which function as both business and home base. Offices are periodically raided by Syndicates, and the death rate is high enough that Fixers tend not to form close attachments to colleagues.<sup><a href="#ref-4">[4]</a></sup></p>

        <h2 id="associations">Associations</h2>
        <p><strong>Associations</strong> are the large professional bodies that coordinate Fixer work: security, combat, assassination, intelligence, patenting and trade. Each is named after the word for a number in a different language, and the numbers run from 1 to 12.<sup><a href="#ref-5">[5]</a></sup></p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>The numbered Associations</caption>
            <thead><tr><th scope="col">#</th><th scope="col">Name</th><th scope="col">Language</th><th scope="col">Speciality</th></tr></thead>
            <tbody>
              <tr><td>1</td><td>Hana</td><td>Korean</td><td>Leads the Associations; grades Fixers, Offices and City hazards.</td></tr>
              <tr><td>2</td><td>Zwei</td><td>German</td><td>Public safety and defence; acts as a police force.</td></tr>
              <tr><td>3</td><td>Tres</td><td>Spanish</td><td>Manages Workshops and reviews Workshop weaponry.</td></tr>
              <tr><td>4</td><td>Shi</td><td>Japanese / Chinese</td><td>Assassination and stealth.</td></tr>
              <tr><td>5</td><td>Cinq</td><td>French</td><td>Dueling.</td></tr>
              <tr><td>6</td><td>Liu</td><td>Chinese</td><td>Direct combat and warfare.</td></tr>
              <tr><td>7</td><td>Seven</td><td>English</td><td>Information collection.</td></tr>
              <tr><td>8</td><td>Eight</td><td>English</td><td>Not yet detailed in the sources consulted.</td></tr>
              <tr><td>9</td><td>Devyat&rsquo;</td><td>Russian</td><td>Transportation and delivery.</td></tr>
              <tr><td>10</td><td>Dieci</td><td>Italian</td><td>Knowledge gathering and charity.</td></tr>
              <tr><td>11</td><td>&Ouml;ufi</td><td>Swiss German</td><td>Oversees trades and deals.</td></tr>
            </tbody>
          </table>
        </div>
        <p style="font-size:0.82rem;color:#6d6862">The twelve-number pattern is the Associations&rsquo; defining quirk; the community wiki notes that &ldquo;hana&rdquo; is Korean for one and &ldquo;zwei&rdquo; German for two. This page reproduces only the entries whose specialities are documented, and marks the one it cannot verify.</p>

        <h2 id="fingers">The Five Fingers</h2>
        <p>Ranked as <strong>Stars of the City</strong>, the <strong>Five Fingers</strong> are the largest and most powerful Syndicates in the Backstreets, with influence comparable to a Wing&rsquo;s. Each finger is named for a digit.<sup><a href="#ref-6">[6]</a></sup></p>
        <ul>
          <li><strong>The Thumb</strong></li>
          <li><strong>The Index</strong></li>
          <li><strong>The Middle</strong></li>
          <li><strong>The Ring</strong></li>
          <li><strong>The Pinky</strong></li>
        </ul>
        <p>Each has its own culture, creed and territory, and members who break a Finger&rsquo;s rules face severe punishment. The Fingers are rivals with one another as often as they cooperate, and their combined weight is such that even the Head&rsquo;s agents cannot easily impose on them.<sup><a href="#ref-6">[6]</a></sup></p>

        <h2 id="limbus">Limbus Company</h2>
        <p><strong>Limbus Company</strong> is the organisation at the centre of the third game. It capitalised on Lobotomy Corporation&rsquo;s fall and operates a bus department &mdash; the <strong>LCB</strong> &mdash; staffed by thirteen Sinners under Dante&rsquo;s management, with Vergilius as guide and Charon as driver.<sup><a href="#ref-7">[7]</a></sup></p>
        <h3>Departments</h3>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Known Limbus Company departments</caption>
            <thead><tr><th scope="col">Department</th><th scope="col">Function</th></tr></thead>
            <tbody>
              <tr><td>LCB</td><td>The bus department. Dante, the Sinners, Vergilius and Charon.</td></tr>
              <tr><td>LCA</td><td>&ldquo;Special operations unit&rdquo;, per Faust. Operatives wear monocular headgear.</td></tr>
              <tr><td>LCD</td><td>Referenced in-game; not documented in the sources consulted for this page.</td></tr>
            </tbody>
          </table>
        </div>
        <p>The company&rsquo;s stated objectives are to recover E.G.O equipment from the fallen Wing, gather Enkephalin, contain Abnormalities and obtain the Golden Boughs. The community wiki records a claim from an in-game character that the Bough operations are a side task, and that the company&rsquo;s real ambition is to position itself as the corporate counterpart to a proposed thirteenth Association &mdash; a claim attributed to that character rather than stated by the game itself.<sup><a href="#ref-7">[7]</a></sup></p>
        <div class="callout callout--verify">
          <strong class="callout__title">Attribution note</strong>
          <p>Because Limbus Company&rsquo;s true goals are explicitly described in-game as unclear and divided between departments, this page reports what characters say rather than asserting what the company wants.</p>
        </div>

        <div class="references" id="references">
          <h2>Sources and references</h2>
          <p class="ref-intro">Faction pages are dense with proper nouns, so each table below is traceable to the community article that transcribes it. The Head&rsquo;s laws and the Association list are reproduced from those articles rather than inferred.</p>
          <ol class="ref-list">
            <li><a href="https://en.wikipedia.org/wiki/Limbus_Company" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Limbus Company</a> (the Head, Wings, Fixers, grades, Associations) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/The_Head" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; The Head</a> (A Corp, Arbiters, the Claw, the Eye, taboos) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/Wings" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; Wings</a> <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/Fixers" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; Fixers</a> (work, licensing, Offices) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/Associations" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; Associations</a> (numbered list and specialities) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/Five_Fingers" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; Five Fingers</a> <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://limbuscompany.fandom.com/wiki/Limbus_Company" target="_blank" rel="noopener noreferrer">Limbus Company Wiki &mdash; Limbus Company</a> (departments, objectives) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
          </ol>
        </div>

        <section class="related" aria-labelledby="related-heading">
          <h2 id="related-heading" data-no-toc>Related articles</h2>
          <div class="related__grid">
            <a class="related-card" href="lore.html#city"><span class="related-card__mark" aria-hidden="true">C</span><span class="related-card__body"><span class="related-card__title">The City</span><span class="related-card__cat">Lore</span></span></a>
            <a class="related-card" href="character.html?id=vergilius"><span class="related-card__mark" aria-hidden="true">V</span><span class="related-card__body"><span class="related-card__title">Vergilius</span><span class="related-card__cat">Character</span></span></a>
            <a class="related-card" href="character.html?id=roland"><span class="related-card__mark" aria-hidden="true">R</span><span class="related-card__body"><span class="related-card__title">Roland</span><span class="related-card__cat">Character</span></span></a>
            <a class="related-card" href="lore.html#boughs"><span class="related-card__mark" aria-hidden="true">G</span><span class="related-card__body"><span class="related-card__title">Golden Boughs</span><span class="related-card__cat">Lore</span></span></a>
          </div>
        </section>

        <nav class="page-nav" aria-label="Article navigation">
          <a href="abnormalities.html"><span>Previous</span><b>Abnormalities</b></a>
          <a class="is-next" href="games.html"><span>Next</span><b>Games overview</b></a>
        </nav>
      </div>
"""


# --------------------------------------------------------------------------- #
# games.html
# --------------------------------------------------------------------------- #

def games_body():
    return """      <nav class="breadcrumb" aria-label="Breadcrumb"><ol>
        <li><a href="../index.html">Home</a></li>
        <li><span aria-current="page">Games overview</span></li>
      </ol></nav>

      <header class="page-head">
        <p class="eyebrow">Reference</p>
        <h1 class="page-title">Games overview</h1>
        <p class="page-desc">Three games by Project Moon, one setting, three genres. This page gives release details for each, explains how they connect, and lists the web fiction that fills the gaps between them.</p>
      </header>

      <nav class="toc" aria-labelledby="toc-heading" data-toc>
        <div class="toc__head">
          <h2 id="toc-heading">Contents</h2>
          <button type="button" class="toc__toggle" aria-expanded="true" aria-controls="toc-list">Hide</button>
        </div>
        <ol class="toc__list" id="toc-list"></ol>
      </nav>

      <div class="prose prose--wide">

        <h2 id="at-a-glance">At a glance</h2>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>The three games</caption>
            <thead><tr><th scope="col">Game</th><th scope="col">Released</th><th scope="col">Genre</th><th scope="col">Platforms</th></tr></thead>
            <tbody>
              <tr><td>Lobotomy Corporation</td><td>9 April 2018</td><td>Management simulation, horror roguelike</td><td>Windows</td></tr>
              <tr><td>Library of Ruina</td><td>10 August 2021</td><td>Deck-building RPG, visual novel</td><td>Windows, Xbox One; PS4 and Switch via Arc System Works (25 April 2024)</td></tr>
              <tr><td>Limbus Company</td><td>26 February 2023</td><td>Gacha RPG, visual novel</td><td>Windows, iOS, Android</td></tr>
            </tbody>
          </table>
        </div>
        <p>Release dates and platforms are taken from the official Steam listings and the English Wikipedia articles for each game. <em>Library of Ruina</em> spent time in Steam Early Access from 15 May 2020 before its full release.</p>

        <h2 id="lobotomy">Lobotomy Corporation</h2>
        <div class="game-section" style="border-bottom:0;padding-top:0.6rem">
          <div class="game-section__media game-section__media--cover">
            <span class="game-section__index">2018</span>
            <img src="../assets/images/official/steam-lobotomy-capsule.jpg" alt="Key art for Lobotomy Corporation" width="1600" height="600" loading="lazy" decoding="async">
          </div>
          <div>
            <h3 style="margin-top:0;font-family:var(--font-display);font-size:1.3rem;color:var(--text-strong)">Monster Management Simulation</h3>
            <p class="game-section__sub">The one that started it</p>
            <p>Set in <strong>Facility X-394</strong>, the game casts you as the Manager of a Lobotomy Corporation branch. Your job is to meet a daily energy quota by sending Agents to work on contained <strong>Abnormalities</strong>, and to keep the facility intact when something breaches.</p>
            <p>The premise was inspired by the SCP Foundation, <em>Warehouse 13</em> and <em>The Cabin in the Woods</em>. Project Moon&rsquo;s CEO has said he wanted to play a game about the SCP Foundation containing monsters and could not find one, so he started building it.<sup><a href="#ref-1">[1]</a></sup></p>
            <p>The game is deliberately punishing and trial-and-error driven, with a day restart and a Memory Repository (a checkpoint every five days) as its safety nets. Its English translation was heavily criticised at launch and later fully retranslated.<sup><a href="#ref-2">[2]</a></sup></p>
            <ul class="spec-list">
              <li><span class="spec-k">Developer</span><span class="spec-v">Project Moon</span></li>
              <li><span class="spec-k">Release</span><span class="spec-v">9 April 2018 (Windows)</span></li>
              <li><span class="spec-k">Engine</span><span class="spec-v">Unity</span></li>
              <li><span class="spec-k">Sales</span><span class="spec-v">Over 1 million copies by January 2023, per Project Moon</span></li>
            </ul>
          </div>
        </div>

        <h2 id="ruina">Library of Ruina</h2>
        <div class="game-section" style="border-bottom:0;padding-top:0.6rem">
          <div class="game-section__media">
            <span class="game-section__index">2021</span>
            <img src="../assets/images/official/steam-ruina-hero.jpg" alt="Key art for Library of Ruina" width="1600" height="600" loading="lazy" decoding="async">
          </div>
          <div>
            <h3 style="margin-top:0;font-family:var(--font-display);font-size:1.3rem;color:var(--text-strong)">Receptions and decks</h3>
            <p class="game-section__sub">The direct sequel</p>
            <p>Angela has built <strong>the Library</strong> out of the light left by the Seed of Light, and she wants one perfect book. Guests accept her Invitations and fight her librarians in battles called <strong>receptions</strong>. Losers become books.</p>
            <p>Mechanically it is a deck-builder: <strong>Key Pages</strong> are armour, <strong>Combat Pages</strong> are your deck, and clashes are resolved by rolling dice. Each of the ten floors is run by a <strong>Patron Librarian</strong>, most of whom were Sephirah in the previous game. Clearing all floor realisations is required for the true ending.<sup><a href="#ref-3">[3]</a></sup></p>
            <ul class="spec-list">
              <li><span class="spec-k">Developer</span><span class="spec-v">Project Moon</span></li>
              <li><span class="spec-k">Release</span><span class="spec-v">10 August 2021 (Windows, Xbox One)</span></li>
              <li><span class="spec-k">Console ports</span><span class="spec-v">PS4 and Switch, published by Arc System Works, 25 April 2024</span></li>
              <li><span class="spec-k">Music</span><span class="spec-v">Studio EIM and Mili; Mili&rsquo;s mini album <em>To Kill A Living Book</em></span></li>
            </ul>
          </div>
        </div>

        <h2 id="limbus">Limbus Company</h2>
        <div class="game-section" style="border-bottom:0;padding-top:0.6rem">
          <div class="game-section__media">
            <span class="game-section__index">2023</span>
            <img src="../assets/images/official/steam-limbus-hero.jpg" alt="Key art for Limbus Company" width="1600" height="600" loading="lazy" decoding="async">
          </div>
          <div>
            <h3 style="margin-top:0;font-family:var(--font-display);font-size:1.3rem;color:var(--text-strong)">A bus to the bottom</h3>
            <p class="game-section__sub">The ongoing one</p>
            <p>You play <strong>Dante</strong>, an amnesiac manager with a clock for a head, ordered to lead thirteen <strong>Sinners</strong> across the City in search of <strong>Golden Boughs</strong>. It is free to play with a gacha system, and the story is delivered in chapters called <strong>Cantos</strong>, each focused on one Sinner, with <strong>Intervallos</strong> in between.</p>
            <p>Combat is turn-based and built on <strong>clashes</strong> decided by coin flips, with Sin Affinity resonance and E.G.O skills layered on top. All main-story dialogue is fully voiced in Korean.<sup><a href="#ref-4">[4]</a></sup></p>
            <ul class="spec-list">
              <li><span class="spec-k">Developer</span><span class="spec-v">Project Moon</span></li>
              <li><span class="spec-k">Release</span><span class="spec-v">26 February 2023 (Windows, iOS, Android)</span></li>
              <li><span class="spec-k">Model</span><span class="spec-v">Free to play with gacha (Extraction)</span></li>
              <li><span class="spec-k">Status</span><span class="spec-v">Ongoing; story updated in Cantos</span></li>
            </ul>
          </div>
        </div>

        <h2 id="connections">How the three connect</h2>
        <p>They share a world, not a save file. <em>Library of Ruina</em> is a direct sequel to <em>Lobotomy Corporation</em> and assumes its true ending. <em>Limbus Company</em> is set after both, and treats the Distortion phenomenon they introduced as an established fact of City life.</p>
        <p>That means a reader can technically start with any of them, but the intended order is release order: <em>Lobotomy Corporation</em>, then <em>Library of Ruina</em>, then <em>Limbus Company</em>. Starting with the third game means meeting concepts &mdash; E.G.O, Distortion, Golden Boughs &mdash; that the earlier games spent hours establishing.<sup><a href="#ref-5">[5]</a></sup></p>

        <h2 id="spin-offs">Spin-offs and web fiction</h2>
        <div class="card-grid" style="margin-top:1.2rem">
          <article class="media-card">
            <img src="../assets/images/official/steam-ruina-capsule.jpg" alt="Key art for Library of Ruina" width="800" height="450" loading="lazy" decoding="async">
            <div class="media-card__body">
              <h3>The Distortion Detective</h3>
              <p>A web novel written by Project Moon&rsquo;s director, set in District 14 after <em>Lobotomy Corporation</em> and during <em>Library of Ruina</em>. Follows Detective Moses and Ezra investigating Distortions. Serialised 2020&ndash;2021 and then cancelled in favour of a planned game adaptation.</p>
              <div class="media-card__foot"><span class="chip chip--muted">Web novel</span><span>42 chapters</span></div>
            </div>
          </article>
          <article class="media-card">
            <img src="../assets/images/official/key-limbus.jpg" alt="Key art for Limbus Company" width="800" height="450" loading="lazy" decoding="async">
            <div class="media-card__body">
              <h3>Leviathan</h3>
              <p>An interquel between <em>Library of Ruina</em>&rsquo;s true ending and the opening of <em>Limbus Company</em>. Originally a manhwa, later a web novel. It introduces Vergilius and Charon and shows their recruitment by Limbus Company&rsquo;s LCA department.</p>
              <div class="media-card__foot"><span class="chip chip--muted">Manhwa / web novel</span><span>Interquel</span></div>
            </div>
          </article>
          <article class="media-card">
            <img src="../assets/images/official/steam-lobotomy-capsule.jpg" alt="Key art for Lobotomy Corporation" width="800" height="450" loading="lazy" decoding="async">
            <div class="media-card__body">
              <h3>WonderLab</h3>
              <p>A comic by Mimi set in Lobotomy Corporation branch O-5681, following Catt, Taii and Rose. It ran from February 2020 to April 2021 across 55 episodes and introduced the concept of Aberrations. It was taken down at the author&rsquo;s request in 2023 and is no longer treated as canon.</p>
              <div class="media-card__foot"><span class="chip chip--muted">Comic</span><span>55 episodes</span></div>
            </div>
          </article>
        </div>

        <h2 id="music">Music</h2>
        <p>The soundtracks are a significant part of the series&rsquo; identity. South Korean studio <strong>Studio EIM</strong> handles most of the score, and Japanese band <strong>Mili</strong> contributes vocal themes &mdash; a partnership that began with <em>Library of Ruina</em>&rsquo;s album <em>To Kill A Living Book</em> and continued into <em>Limbus Company</em>, whose main theme is &ldquo;In Hell We Live, Lament&rdquo;.<sup><a href="#ref-6">[6]</a></sup></p>

        <div class="references" id="references">
          <h2>Sources and references</h2>
          <p class="ref-intro">Release data comes from the official store listings, which are primary sources. Genre descriptions and development history come from the Wikipedia articles and the press coverage they cite.</p>
          <ol class="ref-list">
            <li><a href="https://en.wikipedia.org/wiki/Lobotomy_Corporation" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Lobotomy Corporation</a> (development, SCP inspiration, reception, sales) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://store.steampowered.com/news/app/568220/view/2218529854321466121" target="_blank" rel="noopener noreferrer">Lobotomy Corporation &mdash; English re-translation patch notes (Steam)</a> <span class="ref-kind">&mdash; Official (primary)</span></li>
            <li><a href="https://en.wikipedia.org/wiki/Library_of_Ruina" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Library of Ruina</a> (gameplay, release, Early Access, console ports, music) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://store.steampowered.com/app/1973530/Limbus_Company/" target="_blank" rel="noopener noreferrer">Limbus Company &mdash; official Steam store page</a> (combat, Golden Boughs, twelve Sinners and Dante, Korean voice) <span class="ref-kind">&mdash; Official (primary)</span></li>
            <li><a href="https://en.wikipedia.org/wiki/Limbus_Company" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Limbus Company</a> (setting, Cantos, gacha, music) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://store.steampowered.com/api/appdetails?appids=1256670" target="_blank" rel="noopener noreferrer">Steam store API &mdash; Library Of Ruina release data</a> <span class="ref-kind">&mdash; Official (primary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/Distortion_Detective" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; Distortion Detective</a> (serialisation dates, cancellation) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/WonderLab" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; WonderLab</a> (branch, cast, run dates, takedown) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
          </ol>
        </div>

        <section class="related" aria-labelledby="related-heading">
          <h2 id="related-heading" data-no-toc>Related articles</h2>
          <div class="related__grid">
            <a class="related-card" href="mechanics.html"><span class="related-card__mark" aria-hidden="true">M</span><span class="related-card__body"><span class="related-card__title">Game mechanics</span><span class="related-card__cat">Reference</span></span></a>
            <a class="related-card" href="lore.html#chronology"><span class="related-card__mark" aria-hidden="true">L</span><span class="related-card__body"><span class="related-card__title">Chronology</span><span class="related-card__cat">Lore</span></span></a>
            <a class="related-card" href="characters.html"><span class="related-card__mark" aria-hidden="true">C</span><span class="related-card__body"><span class="related-card__title">Character index</span><span class="related-card__cat">Characters</span></span></a>
            <a class="related-card" href="organizations.html"><span class="related-card__mark" aria-hidden="true">O</span><span class="related-card__body"><span class="related-card__title">Organizations</span><span class="related-card__cat">Reference</span></span></a>
          </div>
        </section>

        <nav class="page-nav" aria-label="Article navigation">
          <a href="organizations.html"><span>Previous</span><b>Organizations</b></a>
          <a class="is-next" href="characters.html"><span>Next</span><b>Characters</b></a>
        </nav>
      </div>
"""


# --------------------------------------------------------------------------- #
# search.html
# --------------------------------------------------------------------------- #

def search_body():
    return """      <nav class="breadcrumb" aria-label="Breadcrumb"><ol>
        <li><a href="../index.html">Home</a></li>
        <li><span aria-current="page">Search</span></li>
      </ol></nav>

      <div id="search-page">
        <header class="page-head">
          <p class="eyebrow">Search</p>
          <h1 class="page-title">Search the archive</h1>
          <p class="page-desc">Every article in this wiki is indexed by title, character name, category and keyword. Results are ranked: a title match always outranks a keyword match.</p>
        </header>

        <form class="search-page-form" id="search-page-form" role="search">
          <label class="sr-only" for="search-page-input">Search articles</label>
          <input id="search-page-input" type="search" name="q" placeholder="Dante, Fixer, E.G.O, Enkephalin&hellip;"
                 autocomplete="off" spellcheck="false" aria-describedby="search-summary">
          <button class="btn" type="submit">Search</button>
        </form>

        <p class="search-summary" id="search-summary" role="status" aria-live="polite"></p>
        <div id="search-results"></div>

        <section class="section">
          <div class="section__head">
            <div class="section__titles">
              <p class="eyebrow eyebrow--muted">Tips</p>
              <h2 class="section__title">Getting better results</h2>
            </div>
          </div>
          <div class="split">
            <div class="prose">
              <ul>
                <li><strong>Search by concept, not just name.</strong> &ldquo;coin flip&rdquo;, &ldquo;risk level&rdquo; and &ldquo;Backstreets&rdquo; all resolve to the relevant articles.</li>
                <li><strong>Diacritics are optional.</strong> &ldquo;Ryoshu&rdquo; will find &ldquo;Ry&#333;sh&#363;&rdquo;.</li>
                <li><strong>Multiple words narrow the search.</strong> Every word must appear somewhere in the article&rsquo;s index entry.</li>
                <li><strong>Keyboard shortcuts.</strong> Press <kbd>/</kbd> anywhere to focus the search box, or <kbd>Ctrl</kbd>+<kbd>K</kbd>.</li>
              </ul>
            </div>
            <div class="prose">
              <div class="callout callout--note">
                <strong class="callout__title">What is indexed</strong>
                <p>The search index is a single file &mdash; <code>js/articles.js</code> &mdash; so it can be extended by adding one object per article. Articles that exist only as tables on a listing page are still indexed by their section, so you can search for &ldquo;Associations&rdquo; or &ldquo;Ordeals&rdquo; and land on the right part of the right page.</p>
              </div>
            </div>
          </div>
        </section>

        <section class="section">
          <div class="section__head">
            <div class="section__titles">
              <p class="eyebrow eyebrow--muted">Browse instead</p>
              <h2 class="section__title">All categories</h2>
            </div>
          </div>
          <div class="cat-grid">
            <a class="cat-card" href="characters.html"><span class="cat-card__glyph" aria-hidden="true">C</span><h3>Characters</h3><p>Sinners, Sephirah and Patron Librarians.</p></a>
            <a class="cat-card" href="mechanics.html"><span class="cat-card__glyph" aria-hidden="true">M</span><h3>Game mechanics</h3><p>Work types, risk levels, clashes, E.G.O.</p></a>
            <a class="cat-card" href="lore.html"><span class="cat-card__glyph" aria-hidden="true">L</span><h3>Story &amp; lore</h3><p>The City, the Light, the chronology.</p></a>
            <a class="cat-card" href="abnormalities.html"><span class="cat-card__glyph" aria-hidden="true">A</span><h3>Abnormalities</h3><p>Bestiary, classification and Ordeals.</p></a>
            <a class="cat-card" href="organizations.html"><span class="cat-card__glyph" aria-hidden="true">O</span><h3>Organizations</h3><p>The Head, Wings, Fixers, Fingers.</p></a>
            <a class="cat-card" href="games.html"><span class="cat-card__glyph" aria-hidden="true">G</span><h3>Games</h3><p>Release order and how they connect.</p></a>
          </div>
        </section>
      </div>
"""
