"""Bodies for characters.html, character.html and mechanics.html."""


# --------------------------------------------------------------------------- #
# characters.html
# --------------------------------------------------------------------------- #

def characters_body():
    return """      <nav class="breadcrumb" aria-label="Breadcrumb"><ol>
        <li><a href="../index.html">Home</a></li>
        <li><span aria-current="page">Characters</span></li>
      </ol></nav>

      <header class="page-head">
        <p class="eyebrow">Category</p>
        <h1 class="page-title">Characters</h1>
        <p class="page-desc">Everyone catalogued here is documented in at least one of the three games. The index is grouped by game because the casts barely overlap &mdash; <em>Library of Ruina</em>&rsquo;s Patron Librarians are <em>Lobotomy Corporation</em>&rsquo;s Sephirah, and <em>Limbus Company</em> brings in its own thirteen Sinners.</p>
      </header>

      <div class="callout callout--note">
        <strong class="callout__title">Reading the index</strong>
        <p>Filter by game, or jump by initial. Entries marked <span class="chip chip--gold" style="vertical-align:middle">Limbus Company</span> belong to the most recent game; characters appearing in more than one title are filed under the game they debut in and noted in their article.</p>
      </div>

      <div class="filter-bar" role="group" aria-label="Filter characters by game">
        <span class="filter-bar__label">Game</span>
        <button class="filter-btn" type="button" data-game="all" aria-pressed="true">All titles</button>
        <button class="filter-btn" type="button" data-game="lobotomy-corporation" aria-pressed="false">Lobotomy Corporation</button>
        <button class="filter-btn" type="button" data-game="library-of-ruina" aria-pressed="false">Library of Ruina</button>
        <button class="filter-btn" type="button" data-game="limbus-company" aria-pressed="false">Limbus Company</button>
        <span class="filter-count" id="index-count">8 entries</span>
      </div>

      <div class="alpha-bar" id="alpha-bar" role="group" aria-label="Jump to initial"></div>

      <div class="index-grid" id="character-grid"></div>
      <div class="filter-empty" id="index-empty" hidden>No characters match these filters.</div>

      <section class="section" id="sinners">
        <div class="section__head">
          <div class="section__titles">
            <p class="eyebrow eyebrow--muted">Limbus Company</p>
            <h2 class="section__title">The Sinners</h2>
            <p class="section__note">Thirteen contracts, one bus. Each Sinner is built on a literary reference and gets a dedicated Canto that explores their past.</p>
          </div>
        </div>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>The thirteen Sinners of Limbus Company</caption>
            <thead>
              <tr><th scope="col">#</th><th scope="col">Sinner</th><th scope="col">Literary reference</th><th scope="col">Article</th></tr>
            </thead>
            <tbody>
              <tr><td>1</td><td>Yi Sang</td><td>Yi Sang (Kim Hae-gyeong), <em>The Wings</em></td><td><a href="character.html?id=yi-sang">Yi Sang</a></td></tr>
              <tr><td>2</td><td>Faust</td><td>Goethe, <em>Faust</em></td><td><a href="character.html?id=faust">Faust</a></td></tr>
              <tr><td>3</td><td>Don Quixote</td><td>Cervantes, <em>Don Quixote</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>4</td><td>Ry&#333;sh&#363;</td><td>Akutagawa, <em>Hell Screen</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>5</td><td>Meursault</td><td>Camus, <em>The Stranger</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>6</td><td>Hong Lu</td><td>Cao Xueqin, <em>Dream of the Red Chamber</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>7</td><td>Heathcliff</td><td>Bront&euml;, <em>Wuthering Heights</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>8</td><td>Ishmael</td><td>Melville, <em>Moby-Dick</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>9</td><td>Rodion</td><td>Dostoevsky, <em>Crime and Punishment</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>10</td><td>Dante</td><td>Dante Alighieri, <em>The Divine Comedy</em></td><td><a href="character.html?id=dante">Dante</a></td></tr>
              <tr><td>11</td><td>Sinclair</td><td>Hesse, <em>Demian</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>12</td><td>Outis</td><td>Homer, <em>Odyssey</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
              <tr><td>13</td><td>Gregor</td><td>Kafka, <em>The Metamorphosis</em></td><td><span class="chip chip--muted">No article yet</span></td></tr>
            </tbody>
          </table>
        </div>
        <p style="font-size:0.82rem;color:#6d6862;max-width:74ch">Sinner numbering and the literary references follow the table published in the English Wikipedia article on <em>Limbus Company</em>, which cites the game itself. Articles are written for the Sinners currently documented in this archive.</p>
      </section>

      <section class="section" id="sephirot">
        <div class="section__head">
          <div class="section__titles">
            <p class="eyebrow eyebrow--muted">Lobotomy Corporation</p>
            <h2 class="section__title">The Sephirah</h2>
            <p class="section__note">Ten department heads, named after the Sephirot of the Kabbalistic Tree of Life &mdash; arranged, deliberately, as an inverted tree.</p>
          </div>
        </div>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Departments of Facility X-394</caption>
            <thead><tr><th scope="col">Sephirah</th><th scope="col">Department</th><th scope="col">Layer</th></tr></thead>
            <tbody>
              <tr><td>Malkuth</td><td>Control Team</td><td>Asiyah (upper)</td></tr>
              <tr><td>Yesod</td><td>Information Team</td><td>Asiyah (upper)</td></tr>
              <tr><td>Hod</td><td>Training Team</td><td>Asiyah (upper)</td></tr>
              <tr><td>Netzach</td><td>Safety Team</td><td>Asiyah (upper)</td></tr>
              <tr><td>Tiphereth</td><td>Central Command Team</td><td>Briah (middle)</td></tr>
              <tr><td>Gebura</td><td>Disciplinary Team</td><td>Briah (middle)</td></tr>
              <tr><td>Chesed</td><td>Welfare Team</td><td>Briah (middle)</td></tr>
              <tr><td>Binah</td><td>Extraction Team</td><td>Atziluth (bottom)</td></tr>
              <tr><td>Hokma</td><td>Record Team</td><td>Atziluth (bottom)</td></tr>
              <tr><td>Kether</td><td>Architecture Team</td><td>Atziluth (bottom)</td></tr>
            </tbody>
          </table>
        </div>
        <p style="font-size:0.82rem;color:#6d6862;max-width:74ch">Department assignments follow the Lobotomy Corporation Wiki&rsquo;s <em>Departments</em> and <em>Sephirah</em> articles. Angela oversees all of them but is not one of the ten.</p>
      </section>

      <section class="section" id="patrons">
        <div class="section__head">
          <div class="section__titles">
            <p class="eyebrow eyebrow--muted">Library of Ruina</p>
            <h2 class="section__title">Patron Librarians</h2>
            <p class="section__note">One per floor. All but Roland were Sephirah of Lobotomy Corporation before the Library existed.</p>
          </div>
        </div>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Floors of the Library</caption>
            <thead><tr><th scope="col">Patron</th><th scope="col">Floor</th><th scope="col">Subject</th></tr></thead>
            <tbody>
              <tr><td>Roland</td><td>General Works (Keter)</td><td>General works</td></tr>
              <tr><td>Malkuth</td><td>History</td><td>History and documented events</td></tr>
              <tr><td>Yesod</td><td>Technological Sciences</td><td>Technology and science</td></tr>
              <tr><td>Hod</td><td>Literature</td><td>Literature</td></tr>
              <tr><td>Netzach</td><td>Art</td><td>Art</td></tr>
              <tr><td>Tiphereth</td><td>Natural Sciences</td><td>Natural sciences</td></tr>
              <tr><td>Gebura</td><td>Language</td><td>Language</td></tr>
              <tr><td>Chesed</td><td>Social Sciences</td><td>Social sciences</td></tr>
              <tr><td>Binah</td><td>Philosophy</td><td>Philosophy</td></tr>
              <tr><td>Hokma</td><td>Religion</td><td>Religion</td></tr>
            </tbody>
          </table>
        </div>
        <p style="font-size:0.82rem;color:#6d6862;max-width:74ch">Floor subjects correspond to categories of the Korean Decimal Classification, as noted by the Library of Ruina Wiki&rsquo;s <em>Floors</em> and <em>Patron Librarians</em> articles and by the English Wikipedia plot summary.</p>
      </section>

      <div class="callout callout--verify">
        <strong class="callout__title">Coverage</strong>
        <p>This archive currently carries full articles for <a href="character.html?id=dante">Dante</a>, <a href="character.html?id=vergilius">Vergilius</a>, <a href="character.html?id=yi-sang">Yi Sang</a>, <a href="character.html?id=faust">Faust</a>, <a href="character.html?id=angela">Angela</a>, <a href="character.html?id=roland">Roland</a>, <a href="character.html?id=carmen">Carmen</a> and <a href="character.html?id=gebura">Gebura</a>. The remaining Sinners and Sephirah are listed above with verified reference data only, rather than filled out with unverified prose.</p>
      </div>
"""


# --------------------------------------------------------------------------- #
# character.html (shell; populated from js/articles.js)
# --------------------------------------------------------------------------- #

def character_body():
    return """      <nav class="breadcrumb" aria-label="Breadcrumb"><ol>
        <li><a href="../index.html">Home</a></li>
        <li><a href="characters.html">Characters</a></li>
        <li><span id="crumb-name" aria-current="page">Article</span></li>
      </ol></nav>

      <div id="character-article"></div>

      <div id="character-missing" hidden>
        <header class="page-head">
          <p class="eyebrow">Not in the archive</p>
          <h1 class="page-title">That character has no article yet</h1>
          <p class="page-desc">The article identifier in the URL does not match an entry in this archive. Nothing is broken &mdash; the link simply points at a page that has not been written.</p>
        </header>
        <div class="callout callout--verify">
          <strong class="callout__title">Available articles</strong>
          <ul id="character-suggestions" style="margin:0.4rem 0 0"></ul>
        </div>
        <p><a class="btn btn--ghost btn--sm" href="characters.html">Back to the character index</a></p>
      </div>
"""


def character_rail():
    return """          <div id="rail-mount"></div>

          <div class="rail-card">
            <h2 class="rail-card__title">Appears in</h2>
            <ul class="rail-list" id="rail-games"></ul>
          </div>

          <div class="rail-card">
            <h2 class="rail-card__title">Related articles</h2>
            <ul class="rail-list" id="rail-related"></ul>
          </div>

          <div class="rail-card">
            <h2 class="rail-card__title">Page status</h2>
            <ul class="rail-list">
              <li><a href="characters.html">All characters</a></li>
              <li><a href="search.html">Search the archive</a></li>
            </ul>
            <p style="font-size:0.75rem;color:#6d6862;margin:0.7rem 0 0">Last updated <span id="rail-updated">&mdash;</span></p>
          </div>"""


# --------------------------------------------------------------------------- #
# mechanics.html
# --------------------------------------------------------------------------- #

def mechanics_body():
    return """      <nav class="breadcrumb" aria-label="Breadcrumb"><ol>
        <li><a href="../index.html">Home</a></li>
        <li><span aria-current="page">Game mechanics</span></li>
      </ol></nav>

      <header class="page-head">
        <p class="eyebrow">Reference</p>
        <h1 class="page-title">Game mechanics</h1>
        <p class="page-desc">The three games share a setting, not a rulebook. <em>Lobotomy Corporation</em> is a management simulation, <em>Library of Ruina</em> is a deck-builder, and <em>Limbus Company</em> is a turn-based gacha RPG. This page documents each system separately and states which game it belongs to.</p>
      </header>

      <nav class="toc" aria-labelledby="toc-heading" data-toc>
        <div class="toc__head">
          <h2 id="toc-heading">Contents</h2>
          <button type="button" class="toc__toggle" aria-expanded="true" aria-controls="toc-list">Hide</button>
        </div>
        <ol class="toc__list" id="toc-list"></ol>
      </nav>

      <div class="prose">

        <h2 id="overview">Overview</h2>
        <p>Project Moon changes genre between instalments, so there is almost no mechanical continuity to describe. What does carry over is vocabulary: <strong>Abnormalities</strong>, <strong>E.G.O</strong>, <strong>Enkephalin</strong> and the <strong>risk-level scale</strong> all appear in more than one game, sometimes with different rules attached.</p>
        <div class="callout callout--note">
          <strong class="callout__title">Scope of this page</strong>
          <p>Each section names its game in the heading. Statistics are given as the game states them; where a number varies by difficulty, patch or Abnormality, the page says so instead of presenting one value as universal.</p>
        </div>

        <h2 id="enkephalin">Enkephalin and PE-Boxes</h2>
        <p class="eyebrow eyebrow--muted" style="margin-bottom:0.5rem">Lobotomy Corporation</p>
        <p>Lobotomy Corporation harvests energy from Abnormalities. The energy is called <strong>Enkephalin</strong>, and each day the facility has a quota to meet. Sending an Agent to perform work on an Abnormality produces <strong>PE-Boxes</strong>; a successful work result adds boxes toward the daily quota.</p>
        <p>The same boxes double as a currency. They can be spent on E.G.O equipment for Agents, on unlocking observation details for an Abnormality, and on manager tips. A failed work result produces <strong>NE-Boxes</strong> instead, and the Agent takes damage of the Abnormality&rsquo;s damage type.</p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Damage types in Lobotomy Corporation</caption>
            <thead><tr><th scope="col">Type</th><th scope="col">Colour</th><th scope="col">Notes</th></tr></thead>
            <tbody>
              <tr><td>Physical</td><td>Red</td><td>HP damage; the most common type.</td></tr>
              <tr><td>Mental</td><td>White</td><td>SP damage; a panicking Agent acts erratically.</td></tr>
              <tr><td>Erosion</td><td>Black</td><td>Mixed HP and SP damage.</td></tr>
              <tr><td>Pale</td><td>Pale</td><td>Rare; the most dangerous type in the facility.</td></tr>
            </tbody>
          </table>
        </div>
        <p>Agent statistics map onto these systems: <strong>Fortitude</strong> governs HP, <strong>Prudence</strong> governs SP (sanity), <strong>Temperance</strong> governs work success rate and work speed, and <strong>Justice</strong> governs attack and movement speed.</p>

        <h2 id="work">Work types</h2>
        <p class="eyebrow eyebrow--muted" style="margin-bottom:0.5rem">Lobotomy Corporation</p>
        <p>There are four kinds of work an Agent can perform, and each Abnormality has favoured and disliked types. Choosing the right one is the core of the daily loop.</p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>The four work types</caption>
            <thead><tr><th scope="col">Work</th><th scope="col">What the Agent does</th><th scope="col">Governing stat</th></tr></thead>
            <tbody>
              <tr><td>Instinct</td><td>Attends to the Abnormality&rsquo;s physical needs</td><td>Temperance</td></tr>
              <tr><td>Insight</td><td>Studies and observes the Abnormality</td><td>Temperance</td></tr>
              <tr><td>Attachment</td><td>Interacts socially with the Abnormality</td><td>Temperance</td></tr>
              <tr><td>Repression</td><td>Suppresses and disciplines the Abnormality</td><td>Temperance</td></tr>
            </tbody>
          </table>
        </div>
        <p>Work results are graded in bands the community wiki calls bad, normal and good, keyed to how many boxes the Agent produced. The bands differ per Abnormality &mdash; a high-risk containment unit will demand more boxes for the same grade.</p>

        <h2 id="risk">Risk levels</h2>
        <p class="eyebrow eyebrow--muted" style="margin-bottom:0.5rem">Lobotomy Corporation &middot; Limbus Company</p>
        <p>Abnormalities and E.G.O equipment are both graded on the same five-step scale, from safest to most dangerous:</p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Risk levels</caption>
            <thead><tr><th scope="col">Level</th><th scope="col">Relative threat</th><th scope="col">Effect on E.G.O equipment</th></tr></thead>
            <tbody>
              <tr><td>ZAYIN</td><td>Safest</td><td>Low requirements; usable by nearly any Agent.</td></tr>
              <tr><td>TETH</td><td>Low</td><td>Modest stat requirements.</td></tr>
              <tr><td>HE</td><td>Moderate</td><td>Higher requirements; more abilities.</td></tr>
              <tr><td>WAW</td><td>High</td><td>Strong abilities, strict requirements.</td></tr>
              <tr><td>ALEPH</td><td>Highest</td><td>The strongest equipment, and the hardest to equip.</td></tr>
            </tbody>
          </table>
        </div>
        <p>Risk level also decides how much <strong>fear damage</strong> an Abnormality inflicts on an Agent who meets it, and how much of a <strong>LOB Point</strong> penalty a breach costs at the end of a day. The community wiki records the breach penalties as &minus;1 for TETH, &minus;3 for HE, &minus;5 for WAW, and all LOB Points for ALEPH. Those figures are from the Lobotomy Corporation Wiki and are not restated by the game&rsquo;s own interface.</p>

        <h2 id="ordeals">Ordeals</h2>
        <p class="eyebrow eyebrow--muted" style="margin-bottom:0.5rem">Lobotomy Corporation</p>
        <p>Ordeals are hostile waves that appear from <strong>Day 6</strong> onwards, once enough work has been performed in a day. They are not contained like Abnormalities: they spawn somewhere in the facility, move freely and attack employees as well as other Ordeals of a different colour.</p>
        <p>Each Ordeal has a <em>time</em> and a <em>colour</em>. The times escalate through the day &mdash; <strong>Dawn</strong>, <strong>Noon</strong>, <strong>Dusk</strong> and <strong>Midnight</strong> &mdash; and the colour determines the entity type. The Qliphoth Meltdown gauge warns which Ordeal is coming.</p>
        <div class="callout callout--note">
          <strong class="callout__title">A warning, not a puzzle</strong>
          <p>Ordeals make a peaceful day impossible by design. The wiki&rsquo;s summary of the mechanic is that they exist to force the player to train suppression teams rather than only preventing breaches.</p>
        </div>

        <h2 id="receptions">Receptions and combat pages</h2>
        <p class="eyebrow eyebrow--muted" style="margin-bottom:0.5rem">Library of Ruina</p>
        <p>Fights in <em>Library of Ruina</em> are called <strong>receptions</strong>, and they are deck battles. Before a reception the player assigns <strong>Key Pages</strong> (the game&rsquo;s armour: stats, resistances and passives) and <strong>Combat Pages</strong> (the deck: attacks and defences) to each librarian.</p>
        <p>Combat Pages carry dice. Offensive dice are red, defensive dice are blue, counter dice are yellow. Each turn is a <strong>Scene</strong>, and the number of Combat Pages a character can play equals their number of <strong>Speed dice</strong>. Speed rolls determine action order.</p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Core combat resources</caption>
            <thead><tr><th scope="col">Resource</th><th scope="col">Function</th></tr></thead>
            <tbody>
              <tr><td>HP</td><td>A character dies for the reception when it reaches zero.</td></tr>
              <tr><td>Stagger Resist (SR)</td><td>At zero, the character cannot act and takes fatal damage from all attacks until SR resets next turn.</td></tr>
              <tr><td>Light</td><td>Combat stamina. Pages cost Light; if you cannot pay, the librarian cannot act.</td></tr>
              <tr><td>Emotion level</td><td>Rises from clashes. Each level-up lets you pick an Abnormality page (green Awakening or red Breakdown).</td></tr>
            </tbody>
          </table>
        </div>
        <p>Abnormality battles are separate set-piece fights, each with its own gimmick. Clearing them raises a floor&rsquo;s realisation level and unlocks new Abnormality pages and librarians. Clearing every floor realisation &mdash; except Kether &mdash; is the requirement for the true ending.</p>

        <h2 id="clashes">Clashes and coins</h2>
        <p class="eyebrow eyebrow--muted" style="margin-bottom:0.5rem">Limbus Company</p>
        <p><em>Limbus Company</em> resolves fights with coins. When two units target each other, they <strong>clash</strong>. Each skill has a <strong>base power</strong>, a number of <strong>coins</strong>, and a <strong>coin power</strong>. Both sides flip; heads adds coin power to the final value, tails leaves it at base. The higher final power wins the exchange, and the loser loses a coin. This repeats until one side is out of coins, at which point the winner attacks with what remains.</p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Terms used in a clash</caption>
            <thead><tr><th scope="col">Term</th><th scope="col">Meaning</th></tr></thead>
            <tbody>
              <tr><td>Base power</td><td>The skill&rsquo;s starting value before any coin is flipped.</td></tr>
              <tr><td>Coin power</td><td>How much a coin adds on heads.</td></tr>
              <tr><td>Sin Affinity</td><td>Each skill has one; chaining matching colours produces <strong>Resonance</strong> and boosts damage.</td></tr>
              <tr><td>Sanity (SP)</td><td>Higher SP means better odds of flipping heads.</td></tr>
              <tr><td>Stagger</td><td>Below a health threshold the unit is staggered, takes far more damage and skips its next turn.</td></tr>
              <tr><td>Attack Weight</td><td>How many targets a skill can hit.</td></tr>
              <tr><td>Unbreakable coin</td><td>Does not break on a lost flip, so the unit can still attack after losing a clash.</td></tr>
            </tbody>
          </table>
        </div>
        <p>Damage types are <strong>Slash</strong>, <strong>Blunt</strong> and <strong>Pierce</strong>, and enemies are resistant, neutral or weak to each. Using an E.G.O skill instead of a normal skill costs SP and Sin resources; at low sanity there is a chance it becomes a <strong>corroded</strong> E.G.O skill, which is stronger but also hits allies and leaves the Sinner uncontrollable for a turn.</p>

        <h2 id="ego">E.G.O</h2>
        <p class="eyebrow eyebrow--muted" style="margin-bottom:0.5rem">All three games</p>
        <p><strong>E.G.O</strong> stands for <em>Extermination of Geometrical Organ</em>: personalised equipment manifested from an individual&rsquo;s mind. In <em>Lobotomy Corporation</em> it is extracted from Abnormalities using the Extraction Team&rsquo;s Singularity, Cogito, and issued to Agents as weapons and suits.</p>
        <p>After the events of <em>Lobotomy Corporation</em>, the Seed of Light spread through the City and some people gained the ability to manifest their own E.G.O. The failure state is a <strong>Distortion</strong>: a person who gives in to their emotions instead of mastering them becomes a monstrous entity. That split &mdash; E.G.O or Distortion &mdash; is the setting&rsquo;s central piece of metaphysics, and it is what <em>Library of Ruina</em> and <em>Limbus Company</em> are both about.</p>
        <ul>
          <li><strong>Lobotomy Corporation</strong> &mdash; E.G.O is manufactured gear, graded ZAYIN to ALEPH, worn by Agents.</li>
          <li><strong>Library of Ruina</strong> &mdash; E.G.O pages appear as floor rewards; individual characters also manifest their own.</li>
          <li><strong>Limbus Company</strong> &mdash; Sinners equip E.G.O skills at the same five grades; using one costs SP and Sin resources.</li>
        </ul>

        <h2 id="identities">Identities and extraction</h2>
        <p class="eyebrow eyebrow--muted" style="margin-bottom:0.5rem">Limbus Company</p>
        <p>An <strong>Identity</strong> is an alternate-world version of a Sinner, and it defines that Sinner&rsquo;s skills in battle. Identities and E.G.O are obtained through a gacha system called <strong>Extraction</strong>, paid for with <strong>Lunacy</strong> or Extraction Tickets.</p>
        <div class="table-wrap">
          <table class="wikitable">
            <caption>Ways to acquire Identities and E.G.O</caption>
            <thead><tr><th scope="col">Route</th><th scope="col">Currency or source</th></tr></thead>
            <tbody>
              <tr><td>Extraction</td><td>Lunacy, Extraction Tickets, Decaextraction Tickets</td></tr>
              <tr><td>Dispenser</td><td>Egoshards, earned from Extractions, Egoshard Crates, events and the battle pass</td></tr>
              <tr><td>Seasonal events</td><td>Some Identities and E.G.O are limited to Walpurgisnacht events</td></tr>
            </tbody>
          </table>
        </div>
        <p>Lunacy is earned by clearing stages and the weekly <strong>Mirror Dungeon</strong>, or bought with real money. Older seasonal Identities cannot be bought with Egoshards until the season rolls over.</p>

        <div class="references" id="references">
          <h2>Sources and references</h2>
          <p class="ref-intro">Mechanical detail on this page is drawn from the official store listing and from the community wikis that transcribe in-game values. Where a figure comes only from a community source, the paragraph says so.</p>
          <ol class="ref-list">
            <li><a href="https://en.wikipedia.org/wiki/Lobotomy_Corporation" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Lobotomy Corporation</a> (gameplay: Enkephalin, PE-Boxes, work types, risk levels, Ordeals, Qliphoth gauge) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Risk_Level" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Risk Level</a> (breach penalties, fear damage) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://lobotomycorp.fandom.com/wiki/Ordeals" target="_blank" rel="noopener noreferrer">Lobotomy Corporation Wiki &mdash; Ordeals</a> <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://en.wikipedia.org/wiki/Library_of_Ruina" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Library of Ruina</a> (receptions, Key and Combat pages, Light, Emotion level, Realisations) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://library-of-ruina.fandom.com/wiki/Floors" target="_blank" rel="noopener noreferrer">Library of Ruina Wiki &mdash; Floors</a> (realisation levels and E.G.O pages) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
            <li><a href="https://en.wikipedia.org/wiki/Limbus_Company" target="_blank" rel="noopener noreferrer">Wikipedia &mdash; Limbus Company</a> (clashes, coins, Sin Affinity, Stagger, Extraction) <span class="ref-kind">&mdash; Encyclopedia (secondary)</span></li>
            <li><a href="https://store.steampowered.com/app/1973530/Limbus_Company/" target="_blank" rel="noopener noreferrer">Limbus Company &mdash; official Steam store page</a> (clash and skill-chain description) <span class="ref-kind">&mdash; Official (primary)</span></li>
            <li><a href="https://projectmoon.fandom.com/wiki/E.G.O" target="_blank" rel="noopener noreferrer">ProjectMoon Wiki &mdash; E.G.O</a> (E.G.O origins, Distortion phenomenon) <span class="ref-kind">&mdash; Community wiki (secondary)</span></li>
          </ol>
        </div>

        <section class="related" aria-labelledby="related-heading">
          <h2 id="related-heading" data-no-toc>Related articles</h2>
          <div class="related__grid">
            <a class="related-card" href="abnormalities.html"><span class="related-card__mark" aria-hidden="true">A</span><span class="related-card__body"><span class="related-card__title">Abnormalities &amp; enemies</span><span class="related-card__cat">Bestiary</span></span></a>
            <a class="related-card" href="lore.html#distortion"><span class="related-card__mark" aria-hidden="true">L</span><span class="related-card__body"><span class="related-card__title">The Distortion phenomenon</span><span class="related-card__cat">Lore</span></span></a>
            <a class="related-card" href="games.html"><span class="related-card__mark" aria-hidden="true">G</span><span class="related-card__body"><span class="related-card__title">Games overview</span><span class="related-card__cat">Games</span></span></a>
            <a class="related-card" href="character.html?id=dante"><span class="related-card__mark" aria-hidden="true">D</span><span class="related-card__body"><span class="related-card__title">Dante</span><span class="related-card__cat">Character</span></span></a>
          </div>
        </section>

        <nav class="page-nav" aria-label="Article navigation">
          <a href="games.html"><span>Previous</span><b>Games overview</b></a>
          <a class="is-next" href="lore.html"><span>Next</span><b>Story &amp; lore</b></a>
        </nav>
      </div>
"""
