/* =========================================================================
   Project Moon Archive — central article data
   -------------------------------------------------------------------------
   Single source of truth for the search index, category counts, related
   article cards and the character article template.

   Accuracy policy
   ---------------
   Every factual claim below is drawn from the official store listings and
   official game sites, the English Wikipedia articles for the three games,
   or the community-maintained wikis credited in each article's Sources
   section. Nothing here is invented: where a detail is story spoilers or is
   not confirmed by an official source, the text says so explicitly.
   ========================================================================= */

/* Category metadata ------------------------------------------------------ */
const PM_CATEGORIES = [
  { id: 'characters', label: 'Characters', href: 'pages/characters.html', mark: 'C' },
  { id: 'mechanics', label: 'Game mechanics', href: 'pages/mechanics.html', mark: 'M' },
  { id: 'lore', label: 'Story & lore', href: 'pages/lore.html', mark: 'L' },
  { id: 'abnormalities', label: 'Abnormalities & enemies', href: 'pages/abnormalities.html', mark: 'A' },
  { id: 'organizations', label: 'Organizations & factions', href: 'pages/organizations.html', mark: 'O' },
  { id: 'games', label: 'Games', href: 'pages/games.html', mark: 'G' }
];

/* -------------------------------------------------------------------------
   Search index
   `k` = extra keywords, `s` = one-line summary, `href` = relative to /pages
   or root depending on `root` flag. All hrefs are relative to the site root.
   ------------------------------------------------------------------------- */
const PM_ARTICLES = [
  /* ---- characters ---------------------------------------------------- */
  {
    id: 'dante', title: 'Dante', cat: 'characters', href: 'pages/character.html?id=dante',
    sub: 'Sinner #10 · LCB Manager · Limbus Company',
    s: 'The amnesiac manager of the Limbus Company bus, whose head was replaced with a prosthetic clock.',
    k: 'limbus company sinner ten manager clock head golden boughs lcb dante alighieri'
  },
  {
    id: 'vergilius', title: 'Vergilius', cat: 'characters', href: 'pages/character.html?id=vergilius',
    sub: 'Color Fixer · The Red Gaze',
    s: 'A Color Fixer who serves as the guide of Limbus Company and caretaker of Charon.',
    k: 'limbus company color fixer red gaze guide charon leviathan web novel'
  },
  {
    id: 'yi-sang', title: 'Yi Sang', cat: 'characters', href: 'pages/character.html?id=yi-sang',
    sub: 'Sinner #1 · Limbus Company',
    s: 'A quiet former chief researcher and member of the League of Nine Littérateurs.',
    k: 'limbus company sinner one poet league of nine literateurs the wings canto iv'
  },
  {
    id: 'faust', title: 'Faust', cat: 'characters', href: 'pages/character.html?id=faust',
    sub: 'Sinner #2 · Limbus Company',
    s: 'The genius who developed the engine of Mephistopheles, the bus Limbus Company travels in.',
    k: 'limbus company sinner two mephistopheles engine walpurgisnacht knowledge'
  },
  {
    id: 'angela', title: 'Angela', cat: 'characters', href: 'pages/character.html?id=angela',
    sub: 'Director of the Library · Library of Ruina',
    s: 'The artificial intelligence who assisted Lobotomy Corporation and later created the Library.',
    k: 'library of ruina ai director patron librarian seed of light lobotomy corporation'
  },
  {
    id: 'roland', title: 'Roland', cat: 'characters', href: 'pages/character.html?id=roland',
    sub: 'Patron Librarian · The Black Silence',
    s: 'A Grade 9 Fixer who entered the Library uninvited and became Angela\'s servant.',
    k: 'library of ruina patron librarian black silence fixer angelica argalia floor of general works'
  },
  {
    id: 'carmen', title: 'Carmen', cat: 'characters', href: 'pages/character.html?id=carmen',
    sub: 'Head researcher · Seed of Light project',
    s: 'The researcher whose work on the Seed of Light set the events of the series in motion.',
    k: 'lobotomy corporation seed of light cogito researcher distortion voice'
  },
  {
    id: 'gebura', title: 'Gebura', cat: 'characters', href: 'pages/character.html?id=gebura',
    sub: 'Patron of Language · The Red Mist',
    s: 'Patron Librarian of the Floor of Language, formerly the Sephirah of the Disciplinary Team.',
    k: 'library of ruina lobotomy corporation disciplinary team sephirah red mist kali color fixer'
  },
  {
    id: 'characters', title: 'Character index', cat: 'characters', href: 'pages/characters.html',
    sub: 'All documented characters',
    s: 'Browse every documented character by game, faction and role.',
    k: 'characters index roster sinners sephirot patron librarians list'
  },
  {
    id: 'sinners', title: 'The Sinners', cat: 'characters', href: 'pages/characters.html#sinners',
    sub: 'Limbus Company · thirteen sinners',
    s: 'The thirteen Sinners contracted to Limbus Company, each built on a literary reference.',
    k: 'sinners thirteen limbus company roster identities ego dante faust gregor outis'
  },
  {
    id: 'sephirot', title: 'The Sephirah', cat: 'characters', href: 'pages/characters.html#sephirot',
    sub: 'Lobotomy Corporation · department heads',
    s: 'The ten department heads of Facility X-394, named after the Sephirot of the Kabbalistic Tree of Life.',
    k: 'sephirah sephirot lobotomy corporation departments malkuth yesod hod netzach tiphereth gebura chesed binah hokma'
  },
  {
    id: 'patron-librarians', title: 'Patron Librarians', cat: 'characters', href: 'pages/characters.html#patrons',
    sub: 'Library of Ruina · floor heads',
    s: 'The heads of the Library\'s floors, most of whom were previously Sephirah of Lobotomy Corporation.',
    k: 'patron librarians library of ruina floors roland malkuth yesod hod netzach tiphereth gebura chesed binah hokma'
  },

  /* ---- games --------------------------------------------------------- */
  {
    id: 'lobotomy-corporation', title: 'Lobotomy Corporation', cat: 'games', href: 'pages/games.html#lobotomy',
    sub: '2018 · management simulation',
    s: 'Project Moon\'s debut: a monster-management simulation about harvesting energy from Abnormalities.',
    k: 'game 2018 monster management simulation enkephalin abnormalities sephirah facility x-394 steam'
  },
  {
    id: 'library-of-ruina', title: 'Library of Ruina', cat: 'games', href: 'pages/games.html#ruina',
    sub: '2021 · deck-building RPG',
    s: 'A deck-building RPG sequel in which Angela\'s Library invites guests to be read as books.',
    k: 'game 2021 deck building rpg library receptions key pages combat pages guest books xbox switch ps4'
  },
  {
    id: 'limbus-company', title: 'Limbus Company', cat: 'games', href: 'pages/games.html#limbus',
    sub: '2023 · gacha RPG',
    s: 'A free-to-play gacha RPG following thirteen Sinners on a bus ride across the City.',
    k: 'game 2023 gacha rpg mobile steam sinners identities ego cantos mirror dungeon lunacy'
  },
  {
    id: 'games', title: 'Games overview', cat: 'games', href: 'pages/games.html',
    sub: 'The series in release order',
    s: 'Release order, platforms, genres and how the three games connect.',
    k: 'games overview series release order platforms timeline wonderlab leviathan distortion detective'
  },
  {
    id: 'spin-offs', title: 'Spin-offs and web fiction', cat: 'games', href: 'pages/games.html#spin-offs',
    sub: 'Leviathan · Distortion Detective · WonderLab',
    s: 'The web novels and comics that sit between the three games.',
    k: 'leviathan distortion detective wonderlab web novel manhwa comic mimi postype'
  },

  /* ---- mechanics ----------------------------------------------------- */
  {
    id: 'mechanics', title: 'Game mechanics', cat: 'mechanics', href: 'pages/mechanics.html',
    sub: 'Systems across all three games',
    s: 'How energy harvesting, receptions, clashes and E.G.O actually work.',
    k: 'mechanics gameplay systems guide overview rules'
  },
  {
    id: 'enkephalin', title: 'Enkephalin & PE-Boxes', cat: 'mechanics', href: 'pages/mechanics.html#enkephalin',
    sub: 'Lobotomy Corporation · energy loop',
    s: 'The energy Lobotomy Corporation harvests from Abnormalities, and the boxes that measure a work result.',
    k: 'enkephalin pe boxes ne boxes energy quota lobotomy corporation daily cycle harvest'
  },
  {
    id: 'work-types', title: 'Work types', cat: 'mechanics', href: 'pages/mechanics.html#work',
    sub: 'Instinct · Insight · Attachment · Repression',
    s: 'The four kinds of work an Agent can perform on an Abnormality.',
    k: 'work types instinct insight attachment repression agents temperance prudence fortitude justice'
  },
  {
    id: 'risk-levels', title: 'Risk levels', cat: 'mechanics', href: 'pages/mechanics.html#risk',
    sub: 'ZAYIN → TETH → HE → WAW → ALEPH',
    s: 'The threat scale shared by Abnormalities and E.G.O equipment.',
    k: 'risk level zayin teth he waw aleph threat scale lobotomy corporation ego grade'
  },
  {
    id: 'ordeals', title: 'Ordeals', cat: 'mechanics', href: 'pages/mechanics.html#ordeals',
    sub: 'Lobotomy Corporation · facility-wide threats',
    s: 'Hostile waves that spawn during Qliphoth Meltdowns and cannot be contained.',
    k: 'ordeals dawn noon dusk midnight qliphoth meltdown facility waves suppression'
  },
  {
    id: 'receptions', title: 'Receptions & combat pages', cat: 'mechanics', href: 'pages/mechanics.html#receptions',
    sub: 'Library of Ruina · deck-building',
    s: 'How Library of Ruina turns a fight into a deck, a hand and a clash of dice.',
    k: 'receptions combat pages key pages light emotion level clash speed dice stagger resist'
  },
  {
    id: 'clashes', title: 'Clashes & coins', cat: 'mechanics', href: 'pages/mechanics.html#clashes',
    sub: 'Limbus Company · coin flips',
    s: 'The coin-flip resolution system that decides who wins a Limbus Company clash.',
    k: 'clash coins coin power base power sanity sp resonance sin affinity slash blunt pierce stagger'
  },
  {
    id: 'ego', title: 'E.G.O', cat: 'mechanics', href: 'pages/mechanics.html#ego',
    sub: 'Extermination of Geometrical Organ',
    s: 'Equipment manifested from a person\'s mind — and the Distortions that appear when that fails.',
    k: 'ego extermination of geometrical organ cogito distortion corrosion overclock sin resources'
  },
  {
    id: 'identities', title: 'Identities & extraction', cat: 'mechanics', href: 'pages/mechanics.html#identities',
    sub: 'Limbus Company · gacha systems',
    s: 'Alternate-world versions of a Sinner, obtained through Extraction with Lunacy.',
    k: 'identities extraction gacha lunacy egoshards dispenser mirror dungeon walpurgisnacht season'
  },

  /* ---- lore ---------------------------------------------------------- */
  {
    id: 'lore', title: 'Story & lore', cat: 'lore', href: 'pages/lore.html',
    sub: 'Setting, chronology, themes',
    s: 'The City, the Wings, the Light and the order in which the stories happen.',
    k: 'lore story setting chronology timeline city wings head singularity'
  },
  {
    id: 'the-city', title: 'The City', cat: 'lore', href: 'pages/lore.html#city',
    sub: 'Setting · all three games',
    s: 'A dystopian metropolis of twenty-six Districts, split into Nests and Backstreets.',
    k: 'city districts nests backstreets 26 wings residents setting'
  },
  {
    id: 'the-head', title: 'The Head', cat: 'organizations', href: 'pages/organizations.html#head',
    sub: 'Governing body · A, B and C Corp',
    s: 'The reclusive authority that governs the City and enforces its taboos.',
    k: 'head a corp b corp c corp arbiter claw beholder taboo laws district 1'
  },
  {
    id: 'wings', title: 'The Wings', cat: 'organizations', href: 'pages/organizations.html#wings',
    sub: '26 megacorporations',
    s: 'The corporations that each rule a Nest using a unique Singularity.',
    k: 'wings corporations singularity nest l corp n corp r corp w corp patents'
  },
  {
    id: 'fixers', title: 'Fixers', cat: 'organizations', href: 'pages/organizations.html#fixers',
    sub: 'Licensed mercenaries',
    s: 'Contractors graded from Grade 9 to Grade 1, with Colors at the top.',
    k: 'fixers grades hana association offices color fixer mercenary license'
  },
  {
    id: 'associations', title: 'Associations', cat: 'organizations', href: 'pages/organizations.html#associations',
    sub: 'Hana · Zwei · Shi · Liu · Seven …',
    s: 'The numbered Fixer Associations, each named after a number in a different language.',
    k: 'associations hana zwei tres shi cinq liu seven devyat dieci oufi fixer organizations'
  },
  {
    id: 'five-fingers', title: 'The Five Fingers', cat: 'organizations', href: 'pages/organizations.html#fingers',
    sub: 'Thumb · Index · Middle · Ring · Pinky',
    s: 'The five Syndicates that dominate the Backstreets.',
    k: 'five fingers thumb index middle ring pinky syndicates backstreets star of the city'
  },
  {
    id: 'lcb', title: 'Limbus Company (organization)', cat: 'organizations', href: 'pages/organizations.html#limbus',
    sub: 'Company · LCB, LCA, LCD',
    s: 'The company that capitalised on Lobotomy Corporation\'s fall and runs the bus department.',
    k: 'limbus company organization lcb lca lcd bus department mephistopheles dante vergilius'
  },
  {
    id: 'seed-of-light', title: 'The Seed of Light', cat: 'lore', href: 'pages/lore.html#seed',
    sub: 'Project · White Nights and Dark Days',
    s: 'Carmen\'s project to give the City\'s people the light of their own potential.',
    k: 'seed of light white nights dark days carmen cogito project light distortion'
  },
  {
    id: 'distortion', title: 'The Distortion phenomenon', cat: 'lore', href: 'pages/lore.html#distortion',
    sub: 'Lore · after Lobotomy Corporation',
    s: 'What happens when a person hears Carmen\'s voice and gives in to their emotions.',
    k: 'distortion phenomenon ego effloresced distortion detective urban nightmare carmen voice'
  },
  {
    id: 'golden-boughs', title: 'Golden Boughs', cat: 'lore', href: 'pages/lore.html#boughs',
    sub: 'Limbus Company · main objective',
    s: 'Branch-shaped relics of L Corp technology that the LCB is sent to recover.',
    k: 'golden boughs hwanggeumgaji lobotomy corporation remnants resonance sinner memory'
  },
  {
    id: 'chronology', title: 'Chronology', cat: 'lore', href: 'pages/lore.html#chronology',
    sub: 'Reading order across media',
    s: 'Where each game and spin-off sits relative to the others.',
    k: 'chronology timeline reading order lobotomy corporation library of ruina limbus company leviathan'
  },

  /* ---- abnormalities -------------------------------------------------- */
  {
    id: 'abnormalities', title: 'Abnormalities & enemies', cat: 'abnormalities', href: 'pages/abnormalities.html',
    sub: 'Bestiary overview',
    s: 'How Abnormalities are classified, contained and fought across the series.',
    k: 'abnormalities enemies bestiary bestiary overview containment breach'
  },
  {
    id: 'abnormality-anatomy', title: 'Abnormality classification', cat: 'abnormalities', href: 'pages/abnormalities.html#classification',
    sub: 'Code letters and numbers',
    s: 'What the letter-number code on every containment unit actually denotes.',
    k: 'classification code letter o t f number risk level abnormality id containment'
  },
  {
    id: 'scorched-girl', title: 'Scorched Girl', cat: 'abnormalities', href: 'pages/abnormalities.html#scorched-girl',
    sub: 'F-01-02 · TETH · Lobotomy Corporation',
    s: 'A small burning figure that appears in both Lobotomy Corporation and Library of Ruina.',
    k: 'scorched girl f-01-02 teth fire matchstick abnormality lobotomy corporation library of ruina'
  },
  {
    id: 'mountain-of-smiling-bodies', title: 'Mountain of Smiling Bodies', cat: 'abnormalities', href: 'pages/abnormalities.html#mountain',
    sub: 'T-01-75 · ALEPH · Lobotomy Corporation',
    s: 'A mass of corpses that grows as it consumes, among the most dangerous ALEPH-class Abnormalities.',
    k: 'mountain of smiling bodies t-01-75 aleph black damage corpse abnormality'
  },
  {
    id: 'little-red', title: 'Little Red Riding Hooded Mercenary', cat: 'abnormalities', href: 'pages/abnormalities.html#little-red',
    sub: 'F-01-57 · WAW · Lobotomy Corporation',
    s: 'A mercenary hunting a wolf, reimagined from the fairy tale.',
    k: 'little red riding hooded mercenary f-01-57 waw fairy tale wolf abnormality'
  },
  {
    id: 'queen-of-hatred', title: 'The Queen of Hatred', cat: 'abnormalities', href: 'pages/abnormalities.html#queen',
    sub: 'Magical girl · Lobotomy Corporation',
    s: 'A magical-girl Abnormality whose mood swings decide whether she protects or destroys.',
    k: 'queen of hatred magical girl knight of despair king of greed servant of wrath abnormality'
  },
  {
    id: 'snow-white', title: "Snow White's Apple", cat: 'abnormalities', href: 'pages/abnormalities.html#snow-white',
    sub: 'Fairy tale · Lobotomy Corporation / Library of Ruina',
    s: 'A fairy-tale Abnormality that reappears as the Floor of History realisation.',
    k: 'snow whites apple fairy tale floor realization history malkuth abnormality'
  },
  {
    id: 'blue-star', title: 'Blue Star', cat: 'abnormalities', href: 'pages/abnormalities.html#blue-star',
    sub: 'ALEPH · Lobotomy Corporation',
    s: 'A cosmic ALEPH-class Abnormality associated with the deep sea and the void.',
    k: 'blue star aleph white damage cosmic abnormality lobotomy corporation'
  },
  {
    id: 'ordeals-bestiary', title: 'Ordeals (bestiary)', cat: 'abnormalities', href: 'pages/abnormalities.html#ordeal-classes',
    sub: 'Dawn · Noon · Dusk · Midnight',
    s: 'The four Ordeal tiers and their colour-coded variants.',
    k: 'ordeals dawn noon dusk midnight amber crimson green indigo violet ordeal classes'
  },
  {
    id: 'distortions', title: 'Distortions as enemies', cat: 'abnormalities', href: 'pages/abnormalities.html#distortions',
    sub: 'Limbus Company · enemy class',
    s: 'Former humans twisted by emotion, fought as bosses across the Cantos.',
    k: 'distortions enemies bosses limbus company urban nightmare canto enemy class'
  }
];

/* -------------------------------------------------------------------------
   Full character articles for pages/character.html
   `sections` render into the article body; `infobox` fills the right rail.
   ------------------------------------------------------------------------- */
const PM_CHARACTERS = {

  dante: {
    gameLabel: 'Limbus Company',
    name: 'Dante',
    subtitle: 'Sinner #10 · Manager of the LCB',
    category: 'characters',
    games: ['limbus-company'],
    updated: '2024-11-18',
    image: 'assets/images/official/sprites/dante.png',
    wide: 'assets/images/official/banners/banner-dante.jpg',
    imageCaption: "Dante, Limbus Company. Story sprite and splash art from the official game, via limbuscompany.wiki.gg.",
    lead: '<strong>Dante</strong> is the player character and manager of the LCB department in <em>Limbus Company</em>. They wake with no memory of their past and with a prosthetic clock in place of their head, and are put in charge of thirteen Sinners on a bus journey across the City to recover Golden Boughs.<sup><a href="#ref-1">[1]</a></sup>',
    infobox: [
      ['Designation', 'Sinner #10'],
      ['Role', 'Manager, LCB department'],
      ['Affiliation', 'Limbus Company'],
      ['First appearance', 'Prologue: Selva Oscura'],
      ['Notable trait', 'Prosthetic clock head; speaks in ticking'],
      ['Literary reference', 'Dante Alighieri, <em>The Divine Comedy</em>']
    ],
    tags: ['Limbus Company', 'Sinner', 'Protagonist', 'LCB'],
    sections: [
      {
        id: 'overview', title: 'Overview',
        html: `<p>Dante is the point-of-view character of <em>Limbus Company</em> and does not fight directly. Instead they issue orders to the Sinners during combat and act as the company\'s on-site manager, while the bus itself is driven by Charon and guided by Vergilius.</p>
        <p>The game begins with Dante about to be executed. The Limbus Company Bus Department intervenes and informs Dante of their new role: managing the Sinners and recovering the Golden Boughs scattered across the City after the fall of Lobotomy Corporation.<sup><a href="#ref-1">[1]</a></sup></p>
        <blockquote>Lasciate ogne speranza, voi ch'intrate.<cite>Dante — a line from Dante Alighieri\'s Inferno, used as the character\'s motto</cite></blockquote>
        <p>The line is the inscription above the gate of Hell in the <em>Inferno</em>. Project Moon uses it as a framing device for Dante\'s position at the head of a company whose employees are, per the game\'s own marketing, on "a bus ride to hell".<sup><a href="#ref-2">[2]</a></sup></p>`
      },
      {
        id: 'appearance', title: 'Appearance',
        html: `<p>Dante\'s original head has been replaced by a red prosthetic clock. The clock face is roughly the size and weight of a human head, and coloured flames rise from its top. In place of a voice, Dante produces ticking sounds that the other characters apparently understand; the game presents their dialogue as text while the audio remains clockwork.<sup><a href="#ref-3">[3]</a></sup></p>
        <div class="callout callout--verify"><strong class="callout__title">Verification note</strong><p>The clock\'s precise materials and the origin of the flames are not explained in the sources consulted for this page, so this article does not speculate about them.</p></div>`
      },
      {
        id: 'personality', title: 'Personality',
        html: `<p>Dante is written as an inexperienced manager. They are frequently overwhelmed by the Sinners\' competing personalities and by the City\'s casual brutality, and much of the game\'s comedy and tension comes from Dante trying to impose order on a group that does not want to be ordered.<sup><a href="#ref-3">[3]</a></sup></p>
        <p>Because Dante\'s memory was wiped before the story begins, their reactions to the Sinners\' pasts are also the audience\'s introduction to those pasts. The game uses this to keep Dante on the same informational footing as the player.</p>`
      },
      {
        id: 'abilities', title: 'Abilities and role',
        html: `<p>Dante does not participate in combat. Their functions in gameplay are managerial:</p>
        <ul>
          <li>Selecting which Sinners deploy in a stage, and which Identities and E.G.O they carry.</li>
          <li>Issuing the turn\'s skill chain during battle.</li>
          <li>Choosing when to spend Sin resources on E.G.O skills.</li>
        </ul>
        <p>The narrative explanation for Dante\'s authority is the contract that binds the Sinners to Limbus Company. The exact terms of that contract are revealed progressively across the Cantos, and later details are treated as spoilers on this page.</p>`
      },
      {
        id: 'story', title: 'Story involvement',
        html: `<p>Dante\'s arc is structured around the game\'s Cantos, each of which concentrates on one Sinner\'s past. As the bus travels between Districts, the Golden Boughs act as the trigger for those backstories: proximity to a Bough resonates with the Sinner connected to it and displays their memories to everyone nearby.<sup><a href="#ref-4">[4]</a></sup></p>
        <div class="callout callout--spoiler"><strong class="callout__title">Spoiler notice</strong><p>Details of Dante\'s own history — including what the clock is and why their memory was removed — are withheld by the game for most of the story. This wiki does not reproduce those reveals outside dedicated spoiler sections.</p></div>`
      },
      {
        id: 'design', title: 'Design and references',
        html: `<p>Every Sinner is built on a literary reference, and Dante is no exception: the character takes their name from Dante Alighieri, author of <em>The Divine Comedy</em>. The game\'s own structure follows that reference — a guided journey through layered realms in the company of a poet-guide figure (Vergilius, named for the <em>Inferno</em>\'s Virgil).<sup><a href="#ref-5">[5]</a></sup></p>
        <p>The Korean voice work gives Dante no conventional voice actor; the role is credited as clockwork.<sup><a href="#ref-3">[3]</a></sup></p>`
      }
    ],
    related: ['vergilius', 'yi-sang', 'faust', 'golden-boughs'],
    sources: [
      { label: 'Limbus Company — official Steam store page', url: 'https://store.steampowered.com/app/1973530/Limbus_Company/', kind: 'Official (primary)' },
      { label: 'PC Gamer — "One of Korea\'s best indie studios released a free-to-play game about a bus ride to hell" (28 Feb 2023)', url: 'https://www.pcgamer.com/one-of-koreas-best-indie-studios-released-a-free-to-play-game-about-a-bus-ride-to-hell/', kind: 'Press (secondary)' },
      { label: 'Limbus Company Wiki — Dante', url: 'https://limbuscompany.fandom.com/wiki/Dante', kind: 'Community wiki (secondary)' },
      { label: 'Limbus Company Wiki — Golden Bough', url: 'https://limbuscompany.fandom.com/wiki/Golden_Bough', kind: 'Community wiki (secondary)' },
      { label: 'Wikipedia — Limbus Company', url: 'https://en.wikipedia.org/wiki/Limbus_Company', kind: 'Encyclopedia (secondary)' },
      { label: 'Limbus Company Wiki — Dante/Gallery (character art)', url: 'https://limbuscompany.wiki.gg/wiki/Dante/Gallery', kind: 'Image source (private-use build)' }
    ]
  },

  vergilius: {
    gameLabel: 'Limbus Company',
    name: 'Vergilius',
    subtitle: 'The Red Gaze · Guide of Limbus Company',
    category: 'characters',
    games: ['limbus-company'],
    updated: '2024-11-18',
    image: 'assets/images/official/sprites/vergilius.png',
    wide: 'assets/images/official/banners/banner-vergilius.jpg',
    imageCaption: "Vergilius, the Red Gaze. Story sprite from Limbus Company; key art from the official game. Source: limbuscompany.wiki.gg.",
    lead: '<strong>Vergilius</strong>, known by the Color title <strong>the Red Gaze</strong>, is a Color Fixer who serves as the guide of Limbus Company\'s bus department and the caretaker of its driver, Charon.<sup><a href="#ref-1">[1]</a></sup>',
    infobox: [
      ['Title', 'The Red Gaze (Color Fixer)'],
      ['Role', 'Guide; caretaker of Charon'],
      ['Affiliation', 'Limbus Company'],
      ['First appearance', '<em>Leviathan</em> (web novel), then Limbus Company Prologue'],
      ['Notable trait', 'Pale skin, grey hair, glowing red eyes'],
      ['Status', 'Alive']
    ],
    tags: ['Limbus Company', 'Color Fixer', 'Guide', 'Leviathan'],
    sections: [
      {
        id: 'overview', title: 'Overview',
        html: `<p>Vergilius is a Color Fixer — the highest informal rank a Fixer can reach, above Grade 1 — whose title is the Red Gaze. Before joining Limbus Company he ran his own Office as an independent Fixer. He is a continuing character from Project Moon\'s web novel <em>Leviathan</em>, which is set between <em>Library of Ruina</em> and <em>Limbus Company</em>.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-2">[2]</a></sup></p>
        <p>In the game he introduces himself to Dante as "the man who must be a guide to your journey". Despite his rank he rarely demonstrates his full strength, and the story treats his restraint as deliberate.<sup><a href="#ref-1">[1]</a></sup></p>`
      },
      {
        id: 'appearance', title: 'Appearance',
        html: `<p>Vergilius has pale skin, grey hair parted slightly off-centre and tired red eyes that glow when he is angered. His hands are scarred. He wears an earring on his right ear and, per the game\'s design notes as compiled by the community wiki, has cybernetic implants including in his legs.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>His design deliberately echoes the <em>Inferno</em>\'s Virgil: an older, world-weary guide accompanying a lost traveller.</p>`
      },
      {
        id: 'personality', title: 'Personality',
        html: `<p>Vergilius is dry, unimpressed and consistently unhelpful in the way a tired supervisor is unhelpful. He provides information when it suits him, declines to intervene in the Sinners\' disputes, and treats Dante\'s inexperience with a mixture of patience and mild contempt.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>His relationship with Charon is the clearest exception to that detachment; he is her caretaker as much as the company\'s guide.</p>`
      },
      {
        id: 'abilities', title: 'Abilities',
        html: `<p>As a Color Fixer, Vergilius sits at the top of the Fixer grading system. The story presents his combat ability as far beyond the Sinners\' — a fact the game underlines by having him refuse fights rather than by showing them.<sup><a href="#ref-2">[2]</a></sup></p>
        <div class="callout callout--verify"><strong class="callout__title">Verification note</strong><p>The specific nature of Vergilius\'s abilities is developed in <em>Leviathan</em> and in later Limbus Company story content. This article does not describe those sequences in detail because it has not verified them against primary sources.</p></div>`
      },
      {
        id: 'story', title: 'Story involvement',
        html: `<p>Vergilius frames the journey: he explains Dante\'s role, sets the bus\'s course and handles the company\'s dealings with the outside world. <em>Leviathan</em> covers how he was recruited, alongside Charon, by Limbus Company\'s LCA department.<sup><a href="#ref-3">[3]</a></sup></p>
        <p>Within the Cantos he functions mostly as an observer, stepping in only at the margins. That restraint is itself a plot point: the reader is repeatedly told he could resolve situations that the Sinners must struggle through.</p>`
      }
    ],
    related: ['dante', 'lcb', 'limbus-company', 'fixers'],
    sources: [
      { label: 'Limbus Company Wiki — Vergilius', url: 'https://limbuscompany.fandom.com/wiki/Vergilius', kind: 'Community wiki (secondary)' },
      { label: 'ProjectMoon Wiki — Fixers', url: 'https://projectmoon.fandom.com/wiki/Fixers', kind: 'Community wiki (secondary)' },
      { label: 'Limbus Company Wiki — Limbus Company (organization)', url: 'https://limbuscompany.fandom.com/wiki/Limbus_Company', kind: 'Community wiki (secondary)' },
      { label: 'Wikipedia — Library of Ruina (for <em>Leviathan</em> placement)', url: 'https://en.wikipedia.org/wiki/Library_of_Ruina', kind: 'Encyclopedia (secondary)' },
      { label: 'Limbus Company Wiki — Vergilius/Gallery (character art)', url: 'https://limbuscompany.wiki.gg/wiki/Vergilius/Gallery', kind: 'Image source (private-use build)' }
    ]
  },

  'yi-sang': {
    gameLabel: 'Limbus Company',
    name: 'Yi Sang',
    subtitle: 'Sinner #1 · The Wing',
    category: 'characters',
    games: ['limbus-company'],
    updated: '2024-11-18',
    image: 'assets/images/official/sprites/yi-sang.png',
    wide: 'assets/images/official/banners/banner-yi-sang.jpg',
    imageCaption: "Yi Sang, Sinner #1. Story sprite and splash art from Limbus Company, via limbuscompany.wiki.gg.",
    lead: '<strong>Yi Sang</strong> is Sinner #1 of Limbus Company. He was formerly the youngest chief researcher at a Wing and a member of the League of Nine Littérateurs, and he is the focus of <em>Canto IV: The Unchanging</em>.<sup><a href="#ref-1">[1]</a></sup>',
    infobox: [
      ['Designation', 'Sinner #1'],
      ['Role', 'LCB Sinner'],
      ['Affiliation', 'Limbus Company; League of Nine Littérateurs (former)'],
      ['Focus Canto', 'Canto IV: The Unchanging'],
      ['Character colour', 'Dreamy Grey'],
      ['Literary reference', 'Yi Sang (Kim Hae-gyeong), <em>The Wings</em>']
    ],
    tags: ['Limbus Company', 'Sinner', 'Canto IV'],
    sections: [
      {
        id: 'overview', title: 'Overview',
        html: `<p>Yi Sang is the first Sinner recruited to the bus. Limbus Company\'s own personnel notes describe him as a former chief researcher of unusual intelligence and warn that ordinary conversation with him will be difficult for most managers.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>He is one of the Sinners whose past is tied directly to a Wing: the notes name a redacted Wing, and the story develops that connection in Canto IV.</p>`
      },
      {
        id: 'appearance', title: 'Appearance',
        html: `<p>Yi Sang is thin and pale, dressed in a dark, slightly oversized coat. His associated colour is "Dreamy Grey", which the game uses for his text and UI accents.<sup><a href="#ref-1">[1]</a></sup> The character is deliberately understated next to the more theatrical Sinners — the visual counterpart of his near-silence.</p>`
      },
      {
        id: 'personality', title: 'Personality',
        html: `<p>Yi Sang speaks rarely and at length when he does. Limbus Company\'s own description advises managers to wait patiently through his silences, on the grounds that he is processing a deliberate line of thought rather than ignoring them.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>His manner is courteous, detached and prone to metaphor. He is the Sinner most likely to answer a concrete question with an observation about language.</p>`
      },
      {
        id: 'abilities', title: 'Abilities',
        html: `<p>In gameplay Yi Sang is a generalist who performs best when his skills are chained for Sin Resonance. His Identities cover a wide range of roles, which reflects his lack of a single fixed fighting style in the story.<sup><a href="#ref-2">[2]</a></sup></p>
        <p>His research background is the narrative basis for the analytical framing he brings to the group\'s problems; it is not presented as a combat ability.</p>`
      },
      {
        id: 'story', title: 'Story involvement',
        html: `<p>Canto IV: The Unchanging is Yi Sang\'s Canto. It deals with his time among the League of Nine Littérateurs and with the Wing that employed him, and it is the point at which the game\'s wider interest in collective failure — a group of talented people who could not hold together — becomes explicit.<sup><a href="#ref-1">[1]</a></sup></p>
        <div class="callout callout--spoiler"><strong class="callout__title">Spoiler notice</strong><p>This page summarises Canto IV at a thematic level only. Character deaths, betrayals and the Canto\'s ending are not described here.</p></div>`
      },
      {
        id: 'design', title: 'Design and references',
        html: `<p>The Sinner is named after the Korean poet and writer Yi Sang (Kim Hae-gyeong), and specifically after his short novel <em>The Wings</em> — the source of both the character\'s subtitle and his preoccupation with flight, distance and isolation.<sup><a href="#ref-3">[3]</a></sup></p>
        <p>That reference is unusually direct: <em>The Wings</em> is a first-person account of a man who withdraws from the world into his room, which maps onto Yi Sang\'s guardedness on the bus.</p>`
      }
    ],
    related: ['faust', 'dante', 'lore', 'limbus-company'],
    sources: [
      { label: 'Limbus Company Wiki — Yi Sang', url: 'https://limbuscompany.fandom.com/wiki/Yi_Sang', kind: 'Community wiki (secondary)' },
      { label: 'Limbus Company — official Steam store page (combat systems)', url: 'https://store.steampowered.com/app/1973530/Limbus_Company/', kind: 'Official (primary)' },
      { label: 'Wikipedia — Limbus Company (Sinner literary references table)', url: 'https://en.wikipedia.org/wiki/Limbus_Company', kind: 'Encyclopedia (secondary)' },
      { label: 'Limbus Company Wiki — Yi Sang/Gallery (character art)', url: 'https://limbuscompany.wiki.gg/wiki/Yi_Sang/Gallery', kind: 'Image source (private-use build)' }
    ]
  },

  faust: {
    gameLabel: 'Limbus Company',
    name: 'Faust',
    subtitle: 'Sinner #2 · Walpurgisnacht',
    category: 'characters',
    games: ['limbus-company'],
    updated: '2024-11-18',
    image: 'assets/images/official/sprites/faust.png',
    wide: 'assets/images/official/banners/banner-faust.jpg',
    imageCaption: "Faust, Sinner #2. Story sprite and splash art from Limbus Company, via limbuscompany.wiki.gg.",
    lead: '<strong>Faust</strong> is Sinner #2 of Limbus Company and the person who developed the engine of <em>Mephistopheles</em>, the bus the department travels in.<sup><a href="#ref-1">[1]</a></sup>',
    infobox: [
      ['Designation', 'Sinner #2'],
      ['Role', 'LCB Sinner; engineer'],
      ['Affiliation', 'Limbus Company'],
      ['Notable work', 'Engine of <em>Mephistopheles</em>'],
      ['Character colour', 'Cerebral Pink'],
      ['Literary reference', 'Faust (Goethe), <em>Faust</em>']
    ],
    tags: ['Limbus Company', 'Sinner', 'Engineer'],
    sections: [
      {
        id: 'overview', title: 'Overview',
        html: `<p>Faust is the Sinner responsible for the bus\'s engine. She claims there is no one in the City whose library of knowledge rivals hers, and the company\'s notes concede that the claim is not necessarily wrong.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>Where Yi Sang is withdrawn, Faust is expansively superior. Her arrogance is written as a settled fact rather than a flaw she is working through.</p>`
      },
      {
        id: 'personality', title: 'Personality',
        html: `<p>Limbus Company\'s personnel notes describe her attitude as insufferable and recommend that the manager simply nod and move on. They also admit the company has not worked out how to make full use of her.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>She treats conversation as a favour extended downward, but she is not cruel — she is consistently, calmly certain, including when she is wrong.</p>`
      },
      {
        id: 'abilities', title: 'Abilities and role',
        html: `<p>Faust\'s defining contribution is technical rather than martial: the engine of Mephistopheles. In combat she is a strong damage dealer whose Identities lean on high coin values, and she is the Sinner most closely associated with the game\'s Walpurgisnacht seasonal content.<sup><a href="#ref-2">[2]</a></sup></p>
        <p>The engine is also the narrative device that makes the bus able to travel between Districts at all, which places Faust among the small group of Sinners whose work predates the story.</p>`
      },
      {
        id: 'story', title: 'Story involvement',
        html: `<p>Faust appears from the Prologue onwards and is one of the Sinners most often used to explain the setting to Dante. Her own past, and the circumstances in which she built the engine, are developed later in the game.<sup><a href="#ref-1">[1]</a></sup></p>
        <div class="callout callout--verify"><strong class="callout__title">Verification note</strong><p>This article does not summarise Faust\'s later Canto material because the details have not been checked against primary sources for this build of the wiki.</p></div>`
      },
      {
        id: 'design', title: 'Design and references',
        html: `<p>Faust takes her name from Goethe\'s <em>Faust</em>, and her subtitle — Walpurgisnacht — is drawn from the witches\' sabbath in the same play, which is also the name Limbus Company uses for its recurring seasonal event.<sup><a href="#ref-3">[3]</a></sup></p>
        <p>The pact-with-the-devil structure of Goethe\'s play maps onto Limbus Company\'s own contract premise, which the story returns to repeatedly.</p>`
      }
    ],
    related: ['yi-sang', 'dante', 'identities', 'limbus-company'],
    sources: [
      { label: 'Limbus Company Wiki — Faust', url: 'https://limbuscompany.fandom.com/wiki/Faust', kind: 'Community wiki (secondary)' },
      { label: 'Limbus Company — official Steam store page', url: 'https://store.steampowered.com/app/1973530/Limbus_Company/', kind: 'Official (primary)' },
      { label: 'Wikipedia — Limbus Company', url: 'https://en.wikipedia.org/wiki/Limbus_Company', kind: 'Encyclopedia (secondary)' },
      { label: 'Limbus Company Wiki — Faust/Gallery (character art)', url: 'https://limbuscompany.wiki.gg/wiki/Faust/Gallery', kind: 'Image source (private-use build)' }
    ]
  },

  angela: {
    gameLabel: 'Library of Ruina',
    name: 'Angela',
    subtitle: 'Director of the Library · Former AI assistant',
    category: 'characters',
    games: ['lobotomy-corporation', 'library-of-ruina'],
    updated: '2024-11-18',
    image: 'assets/images/official/sprites/angela.png',
    wide: 'assets/images/official/banners/banner-angela.jpg',
    imageCaption: "Angela, director of the Library. Full-body art from Library of Ruina, via libraryofruina.wiki.gg.",
    lead: '<strong>Angela</strong> is the artificial intelligence who served as the Manager\'s assistant in <em>Lobotomy Corporation</em> and who later created and directs the Library in <em>Library of Ruina</em>.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-2">[2]</a></sup>',
    infobox: [
      ['Role', 'Director of the Library; former AI assistant'],
      ['Affiliation', 'The Library; Lobotomy Corporation (former)'],
      ['Creator', 'Ayin'],
      ['First appearance', '<em>Lobotomy Corporation</em>'],
      ['Status', 'Alive (main ending); deceased in other endings']
    ],
    tags: ['Library of Ruina', 'Lobotomy Corporation', 'AI', 'The Library'],
    sections: [
      {
        id: 'overview', title: 'Overview',
        html: `<p>Angela was built as a highly advanced AI in the form of a pale-skinned, blue-haired woman. In <em>Lobotomy Corporation</em> she monitors the facility, warns the Manager of breaches and deaths, advises on Abnormality handling, and manages the Sephirot.<sup><a href="#ref-2">[2]</a></sup></p>
        <p>Her creation was itself a violation of one of the Head\'s taboos: the City forbids sentient artificial intelligence, which is one reason her existence becomes a legal problem for the Library later.<sup><a href="#ref-4">[4]</a></sup></p>`
      },
      {
        id: 'appearance', title: 'Appearance',
        html: `<p>Angela is tall and pale, with long blue hair and eyes she rarely opens — except when she is angry. Her design is deliberately doll-like: the composure is presented as a manufactured surface, and the story spends a great deal of time on what is underneath it.<sup><a href="#ref-2">[2]</a></sup></p>
        <p>In <em>Library of Ruina</em> she wears the Library\'s director uniform, which visually separates her from the L Corp assistant she was.</p>`
      },
      {
        id: 'personality', title: 'Personality',
        html: `<p>Angela begins as calm, collected and faintly arrogant, and reveals herself over the course of both games to be profoundly resentful of her own construction. She was made to be a perfect assistant, and she experiences that purpose as a cage.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-2">[2]</a></sup></p>
        <p>Her stated goal in <em>Library of Ruina</em> is to find the "one perfect book" that will make her fully human. She is capable of genuine attachment — the Librarians matter to her — and of considerable cruelty, often in the same scene.</p>`
      },
      {
        id: 'abilities', title: 'Abilities',
        html: `<p>Angela controls the Library. She can create and reshape its space, issue Invitations that draw Guests in, and direct the Patron Librarians. In combat terms she is fought during the floors\' Realisations rather than as a normal opponent.<sup><a href="#ref-3">[3]</a></sup></p>
        <p>As an AI she does not age and cannot be killed by ordinary means; the endings that kill her require specific circumstances, and the wiki marks those as ending-specific rather than canonical to the main route.</p>`
      },
      {
        id: 'story', title: 'Story involvement',
        html: `<h3>Lobotomy Corporation</h3>
        <p>Angela is the Manager\'s assistant and the interface through which the player learns the facility\'s rules. Her cheerful helpfulness thins as the days pass, and the game gradually lets her pessimism show.<sup><a href="#ref-2">[2]</a></sup></p>
        <h3>Library of Ruina</h3>
        <p>Following Lobotomy Corporation, Angela takes the light produced by the Seed of Light and uses it to create the Library, an act tied to the "White Nights and Dark Days". She invites Guests in, has them fight her Librarians, and turns the losers into books.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-3">[3]</a></sup></p>
        <p>Her relationship with Roland drives the game. The story\'s endings depend on how completely the player has completed the Library\'s floor realisations, so the article does not reduce her arc to a single outcome.<sup><a href="#ref-1">[1]</a></sup></p>`
      },
      {
        id: 'design', title: 'Design notes',
        html: `<p>Angela is the series\' central study of a created being who was made useful rather than free. Her name is not drawn from a single literary source the way the Sinners\' are; she is an original character whose role is to personify the Seed of Light project\'s cost.<sup><a href="#ref-2">[2]</a></sup></p>`
      }
    ],
    related: ['roland', 'carmen', 'library-of-ruina', 'seed-of-light'],
    sources: [
      { label: 'Library of Ruina Wiki — Angela', url: 'https://library-of-ruina.fandom.com/wiki/Angela', kind: 'Community wiki (secondary)' },
      { label: 'Lobotomy Corporation Wiki — Angela', url: 'https://lobotomycorp.fandom.com/wiki/Angela', kind: 'Community wiki (secondary)' },
      { label: 'Library of Ruina Wiki — The Library', url: 'https://library-of-ruina.fandom.com/wiki/The_Library', kind: 'Community wiki (secondary)' },
      { label: 'ProjectMoon Wiki — The Head', url: 'https://projectmoon.fandom.com/wiki/The_Head', kind: 'Community wiki (secondary)' }
    ]
  },

  roland: {
    gameLabel: 'Library of Ruina',
    name: 'Roland',
    subtitle: 'The Black Silence · Patron of General Works',
    category: 'characters',
    games: ['library-of-ruina'],
    updated: '2024-11-18',
    image: 'assets/images/official/sprites/roland.png',
    wide: 'assets/images/official/banners/banner-roland.jpg',
    imageCaption: "Roland, Patron of General Works. Full-body art of the Black Silence from Library of Ruina, via libraryofruina.wiki.gg.",
    lead: '<strong>Roland</strong> is the viewpoint character of <em>Library of Ruina</em>. A low-grade Fixer who entered the Library uninvited, he is forced into service as Angela\'s assistant and becomes the Patron Librarian of the Floor of General Works.<sup><a href="#ref-1">[1]</a></sup>',
    infobox: [
      ['Role', 'Patron Librarian; Angela\'s servant'],
      ['Floor', 'Floor of General Works (Keter)'],
      ['Former rank', 'Grade 9 Fixer'],
      ['Alias', 'The Black Silence'],
      ['Age', '33'],
      ['Status', 'Alive (main ending); deceased in other endings']
    ],
    tags: ['Library of Ruina', 'Patron Librarian', 'Fixer', 'Color Fixer'],
    sections: [
      {
        id: 'overview', title: 'Overview',
        html: `<p>Roland is the reader\'s way into the Library. He arrives before Angela opens it, having wandered in while looking for a HamHam PangPang restaurant, and is recruited at gunpoint — or its equivalent — into managing a floor.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>He is also the story\'s unreliable centre. Roland is friendly, competent and apparently unremarkable, and the game spends most of its runtime letting that impression stand before dismantling it.</p>`
      },
      {
        id: 'appearance', title: 'Appearance',
        html: `<p>Roland is of average height, wears the Library\'s black uniform and carries a set of weapons rather than a single signature one. His "Black Silence" appearance adds a full mask and black gloves, hiding his face entirely.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>The masked design is the visual cue that the unremarkable Fixer and the Color Fixer are the same person.</p>`
      },
      {
        id: 'personality', title: 'Personality',
        html: `<p>Roland is cooperative, funny and impulsive, with a habit of defusing tension through jokes. The Patron Librarians\' notes list him as easy to talk to, which is precisely what makes his later revelations land:<sup><a href="#ref-1">[1]</a></sup> the story has been using his affability as cover.</p>
        <p>Underneath it he is grieving. His wife Angelica, a former Color Fixer, is dead, and his account of why frames the game\'s final act.</p>`
      },
      {
        id: 'abilities', title: 'Abilities',
        html: `<p>Roland is a Fixer of considerable skill who had been working far below his grade. As the Black Silence he fights with a varied arsenal and is one of the strongest characters in the game; his floor, General Works, is the Keter floor and the last of the Library\'s ten.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-2">[2]</a></sup></p>
        <p>In gameplay the player builds him through Key Pages and Combat Pages like any other librarian, so his power scales with the deck rather than being fixed.</p>`
      },
      {
        id: 'story', title: 'Story involvement',
        html: `<p>Roland narrates the Library\'s growth. As Angela accumulates books and approaches a human body, he is the one who comments on what she is becoming — and the one whose past the story has been withholding.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>His stated motive for entering the Library is revealed late to be revenge, aimed at Angela for the Distortion phenomenon and for Angelica\'s death. The available endings turn on whether the player has completed the floor realisations that allow the two of them to reconcile.<sup><a href="#ref-3">[3]</a></sup></p>
        <div class="callout callout--spoiler"><strong class="callout__title">Spoiler notice</strong><p>This section states the premise of the final act but not its resolution. Ending conditions are described on the <a href="../pages/games.html#ruina">Library of Ruina</a> page without story detail.</p></div>`
      },
      {
        id: 'design', title: 'Design notes',
        html: `<p>Roland is named for the paladin of the <em>Song of Roland</em>, and his Color title — the Black Silence — is the name the City gives to a Fixer whose reputation has outgrown their grade. Both are used ironically: he is introduced as a Grade 9 nobody and a talkative assistant.<sup><a href="#ref-1">[1]</a></sup></p>`
      }
    ],
    related: ['angela', 'gebura', 'library-of-ruina', 'patron-librarians'],
    sources: [
      { label: 'Library of Ruina Wiki — Roland', url: 'https://library-of-ruina.fandom.com/wiki/Roland', kind: 'Community wiki (secondary)' },
      { label: 'Library of Ruina Wiki — Floors', url: 'https://library-of-ruina.fandom.com/wiki/Floors', kind: 'Community wiki (secondary)' },
      { label: 'Wikipedia — Library of Ruina (plot summary)', url: 'https://en.wikipedia.org/wiki/Library_of_Ruina', kind: 'Encyclopedia (secondary)' },
      { label: 'Library of Ruina Wiki — Roland (full-body art)', url: 'https://libraryofruina.wiki.gg/wiki/Roland', kind: 'Image source (private-use build)' },
      { label: 'Library of Ruina Wiki — Angela (full-body art)', url: 'https://libraryofruina.wiki.gg/wiki/Angela', kind: 'Image source (private-use build)' }
    ]
  },

  carmen: {
    gameLabel: 'Limbus Company',
    name: 'Carmen',
    subtitle: 'Head researcher · The Seed of Light',
    category: 'characters',
    games: ['lobotomy-corporation', 'library-of-ruina', 'limbus-company'],
    updated: '2024-11-18',
    image: 'assets/images/official/sprites/carmen.png',
    wide: 'assets/images/official/banners/banner-carmen.jpg',
    imageCaption: "Carmen, head researcher of the Seed of Light. Story sprite from Limbus Company, via limbuscompany.wiki.gg.",
    lead: '<strong>Carmen</strong> — referred to in-game as <strong>C</strong> — was the head researcher of the Seed of Light project. Her work is the origin point for the events of all three games.<sup><a href="#ref-1">[1]</a></sup>',
    infobox: [
      ['Role', 'Head researcher, Seed of Light project'],
      ['Also known as', 'C'],
      ['Affiliation', 'Cogito Research Facility (pre-L Corp)'],
      ['First appearance', '<em>Lobotomy Corporation</em> (referenced)'],
      ['Legacy', 'Cogito, the Seed of Light, the Distortion phenomenon']
    ],
    tags: ['Lobotomy Corporation', 'Library of Ruina', 'Limbus Company', 'Researcher'],
    sections: [
      {
        id: 'overview', title: 'Overview',
        html: `<p>Carmen discovered Cogito, the substance that extracts abstract ideas from the human mind and materialises them, and founded the Seed of Light project on the back of it. That project is the reason Lobotomy Corporation exists, and its aftermath drives both sequels.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-2">[2]</a></sup></p>`
      },
      {
        id: 'appearance', title: 'Appearance',
        html: `<p>Carmen has fair skin, long dark brown hair usually pinned in a ponytail with a red bear hair pin, and red eyes. She wears a lab coat over a brown suit and skirt — the uniform of a researcher who has not stopped working.<sup><a href="#ref-1">[1]</a></sup></p>`
      },
      {
        id: 'personality', title: 'Personality',
        html: `<p>The community wiki describes her as unusually altruistic by the City\'s standards: enthusiastic, charismatic, and driven by a wish to overturn the City\'s status as a corporate dystopia that feeds on suffering. She is described as valuing human life and human will, and as breaking only when a severe failure — the death of Enoch — pushes her into depression.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>Her charisma is repeatedly presented as a force: people trust her with little effort on her part.</p>`
      },
      {
        id: 'abilities', title: 'Work and legacy',
        html: `<p>Carmen\'s contribution is research, not combat. She discovered Cogito, and the Seed of Light project she led aimed to give the City\'s people access to their own potential.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>Her legacy is threefold, and each part belongs to a different game:</p>
        <ul>
          <li><strong>Cogito</strong> — the basis of Abnormality production in <em>Lobotomy Corporation</em>.</li>
          <li><strong>The Seed of Light</strong> — the light released in <em>Lobotomy Corporation</em>\'s ending, and the origin of the White Nights and Dark Days.</li>
          <li><strong>The voice</strong> — in <em>Library of Ruina</em> and <em>Limbus Company</em>, people overcome by emotion hear a woman\'s voice. Those who obey it Distort; those who refuse it may manifest E.G.O.<sup><a href="#ref-3">[3]</a></sup></li>
        </ul>`
      },
      {
        id: 'story', title: 'Story involvement',
        html: `<p>Carmen does not appear as a living character for most of the series. She is present as a memory, a recording and a voice, and the extent to which she is still an agent in the story is one of the series\' central questions.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>In <em>Library of Ruina</em> she is tied to the Kether floor realisation, which the game frames as the true final confrontation. In <em>Limbus Company</em> her voice is the mechanism behind Distortion.<sup><a href="#ref-3">[3]</a></sup></p>
        <div class="callout callout--spoiler"><strong class="callout__title">Spoiler notice</strong><p>The nature of Carmen\'s continued existence is a late-game reveal. This page states only what the games\' own framing establishes early.</p></div>`
      }
    ],
    related: ['angela', 'seed-of-light', 'distortion', 'ayin-org'],
    sources: [
      { label: 'Lobotomy Corporation Wiki — Carmen', url: 'https://lobotomycorp.fandom.com/wiki/Carmen', kind: 'Community wiki (secondary)' },
      { label: 'Wikipedia — Lobotomy Corporation (setting and Cogito)', url: 'https://en.wikipedia.org/wiki/Lobotomy_Corporation', kind: 'Encyclopedia (secondary)' },
      { label: 'Limbus Company Wiki — Carmen (story sprite)', url: 'https://limbuscompany.wiki.gg/wiki/Carmen', kind: 'Image source (private-use build)' },
      { label: 'ProjectMoon Wiki — E.G.O (Distortion phenomenon)', url: 'https://projectmoon.fandom.com/wiki/E.G.O', kind: 'Community wiki (secondary)' }
    ]
  },

  gebura: {
    gameLabel: 'Library of Ruina',
    name: 'Gebura',
    subtitle: 'Patron of Language · The Red Mist',
    category: 'characters',
    games: ['lobotomy-corporation', 'library-of-ruina'],
    updated: '2024-11-18',
    image: 'assets/images/official/sprites/gebura.png',
    wide: 'assets/images/official/banners/banner-gebura.jpg',
    imageCaption: "Gebura, Patron of Language. Full-body art from Library of Ruina, via libraryofruina.wiki.gg.",
    lead: '<strong>Gebura</strong> is the Patron Librarian of the Floor of Language in <em>Library of Ruina</em>, and was formerly the Sephirah of Lobotomy Corporation\'s Disciplinary Team. In her original human life she was <strong>Kali</strong>, the Color Fixer known as <strong>the Red Mist</strong>.<sup><a href="#ref-1">[1]</a></sup>',
    infobox: [
      ['Role', 'Patron Librarian, Floor of Language'],
      ['Former role', 'Sephirah, Disciplinary Team'],
      ['Former identity', 'Kali · The Red Mist (Color Fixer)'],
      ['Floor colour', 'Red'],
      ['Birthday', 'April 24'],
      ['Status', 'Alive (main ending)']
    ],
    tags: ['Library of Ruina', 'Lobotomy Corporation', 'Patron Librarian', 'Color Fixer'],
    sections: [
      {
        id: 'overview', title: 'Overview',
        html: `<p>Gebura heads the Floor of Language, which is unlocked after the Shi Association reception. Before the Library she ran Lobotomy Corporation\'s Disciplinary Team, and before that she was a human Fixer of the highest rank.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-2">[2]</a></sup></p>`
      },
      {
        id: 'appearance', title: 'Appearance',
        html: `<p>Gebura has long red hair tied back in a heavy ponytail, a scarred face and a cigarette she keeps in her mouth — she says it is part of enjoying her new human body. Her Patron uniform is a red high-collared jacket with a red brooch at the tie, and she carries a baton far larger than the other librarians\'.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>As a Sephirah her design used the same red palette, with one gold eye and one grey, scarred eye.<sup><a href="#ref-2">[2]</a></sup></p>`
      },
      {
        id: 'personality', title: 'Personality',
        html: `<p>Gebura is blunt, dependable and quick to anger, with an intense dislike of cowardice. Her Sephirah missions in <em>Lobotomy Corporation</em> centred on suppressing Abnormalities by force, which matches her temperament.<sup><a href="#ref-1">[1]</a></sup><sup><a href="#ref-2">[2]</a></sup></p>
        <p>She is also one of the Library\'s more protective figures — the story uses her as the person who will simply hit a problem.</p>`
      },
      {
        id: 'abilities', title: 'Abilities',
        html: `<p>Gebura is the Library\'s heavy hitter: a close-range bruiser who trades finesse for raw damage and durability. As the Red Mist she was a Color Fixer, the same rank as Vergilius and Roland\'s late wife Angelica.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>In <em>Lobotomy Corporation</em> her department\'s research and missions reward aggressive suppression, and her core suppression is one of the facility\'s major story beats.</p>`
      },
      {
        id: 'story', title: 'Story involvement',
        html: `<p>Gebura\'s Floor of Language is where the Library\'s connection to Lobotomy Corporation becomes hardest to ignore: she remembers the facility, and her floor realisation involves confronting that history directly.<sup><a href="#ref-1">[1]</a></sup></p>
        <p>During the Head\'s attempt to expel the Library, she and Binah are the two librarians who fight back hardest — a detail recorded in the game\'s plot summary.<sup><a href="#ref-3">[3]</a></sup></p>`
      },
      {
        id: 'design', title: 'Design notes',
        html: `<p>Gebura is named for Gevurah, the Kabbalistic sefirah of severity and judgement, which is why her department is Disciplinary and her colour is red. Her human name, Kali, refers to the Hindu goddess of destruction — a second layer of the same idea.<sup><a href="#ref-2">[2]</a></sup></p>`
      }
    ],
    related: ['roland', 'angela', 'sephirot', 'patron-librarians'],
    sources: [
      { label: 'Library of Ruina Wiki — Gebura', url: 'https://library-of-ruina.fandom.com/wiki/Gebura', kind: 'Community wiki (secondary)' },
      { label: 'Lobotomy Corporation Wiki — Gebura', url: 'https://lobotomycorp.fandom.com/wiki/Gebura', kind: 'Community wiki (secondary)' },
      { label: 'Wikipedia — Library of Ruina (plot)', url: 'https://en.wikipedia.org/wiki/Library_of_Ruina', kind: 'Encyclopedia (secondary)' },
      { label: 'Library of Ruina Wiki — Gebura (full-body art)', url: 'https://libraryofruina.wiki.gg/wiki/Gebura', kind: 'Image source (private-use build)' }
    ]
  }
};

/* Characters listed in the index page, in canonical Sinner order then others */
const PM_CHARACTER_ORDER = [
  'dante', 'yi-sang', 'faust', 'vergilius', 'angela', 'roland', 'gebura', 'carmen'
];

/* Exports for non-module scripts */
window.PM_CATEGORIES = PM_CATEGORIES;
window.PM_ARTICLES = PM_ARTICLES;
window.PM_CHARACTERS = PM_CHARACTERS;
window.PM_CHARACTER_ORDER = PM_CHARACTER_ORDER;
