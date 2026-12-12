"""Builds every page of the Project Moon Archive.

Run from the project root:  python tools/build_site.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from layout import layout, write_page  # noqa: E402
import page_home  # noqa: E402
import page_characters  # noqa: E402
import page_sections  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, "pages")

PAGES_SPEC = [
    # path, title, description, active key, body, rail, layout class, band
    (
        os.path.join(ROOT, "index.html"),
        "Project Moon Archive — Lobotomy Corporation, Library of Ruina &amp; Limbus Company",
        "An unofficial encyclopedia of Project Moon's City: characters, mechanics, lore, abnormalities and factions from Lobotomy Corporation, Library of Ruina and Limbus Company.",
        "home", page_home.body, page_home.rail, "wiki-layout", page_home.band,
    ),
    (
        os.path.join(PAGES, "characters.html"),
        "Characters · Project Moon Archive",
        "Index of characters from Lobotomy Corporation, Library of Ruina and Limbus Company: the thirteen Sinners, the ten Sephirah and the Library's Patron Librarians.",
        "characters", page_characters.characters_body, None, "wiki-layout--wide",
    ),
    (
        os.path.join(PAGES, "character.html"),
        "Character article · Project Moon Archive",
        "Character article template for the Project Moon Archive, covering biography, appearance, personality, abilities, affiliations and story involvement.",
        "characters", page_characters.character_body, page_characters.character_rail, "wiki-layout",
    ),
    (
        os.path.join(PAGES, "mechanics.html"),
        "Game mechanics · Project Moon Archive",
        "How the systems work across Project Moon's games: Enkephalin and PE-Boxes, work types, risk levels, Ordeals, Library of Ruina receptions, Limbus Company clashes and E.G.O.",
        "mechanics", page_characters.mechanics_body, None, "wiki-layout--wide",
    ),
    (
        os.path.join(PAGES, "lore.html"),
        "Story &amp; lore · Project Moon Archive",
        "The City, its Districts, the Wings, the Seed of Light and the Distortion phenomenon — the shared setting of Lobotomy Corporation, Library of Ruina and Limbus Company.",
        "lore", page_sections.lore_body, None, "wiki-layout--wide",
    ),
    (
        os.path.join(PAGES, "abnormalities.html"),
        "Abnormalities &amp; enemies · Project Moon Archive",
        "How Abnormalities are classified and contained, documented examples with verified codes and risk levels, and the Ordeals that cannot be contained.",
        "abnormalities", page_sections.abnormalities_body, None, "wiki-layout--wide",
    ),
    (
        os.path.join(PAGES, "organizations.html"),
        "Organizations &amp; factions · Project Moon Archive",
        "The Head, the Wings, Fixers and grades, the numbered Associations, the Five Fingers and Limbus Company — the power structure of the City.",
        "organizations", page_sections.organizations_body, None, "wiki-layout--wide",
    ),
    (
        os.path.join(PAGES, "games.html"),
        "Games overview · Project Moon Archive",
        "Release dates, platforms and genres for Lobotomy Corporation, Library of Ruina and Limbus Company, plus the web novels and comics between them.",
        "games", page_sections.games_body, None, "wiki-layout--wide",
    ),
    (
        os.path.join(PAGES, "search.html"),
        "Search · Project Moon Archive",
        "Search every article in the Project Moon Archive by title, character name, category or keyword.",
        None, page_sections.search_body, None, "wiki-layout--full",
    ),
]


def main():
    os.makedirs(PAGES, exist_ok=True)
    for spec in PAGES_SPEC:
        path, title, desc, active, body, rail, layout_class = spec[:7]
        band = spec[7] if len(spec) > 7 else None
        base = "" if os.path.dirname(path) == ROOT else "../"
        html = layout(
            title=title,
            description=desc,
            active=active,
            body=body() if callable(body) else body,
            rail=rail() if callable(rail) else rail,
            layout_class=layout_class,
            band=band() if callable(band) else (band or ""),
        )
        write_page(path, html, base)
    print("\nDone: %d pages." % len(PAGES_SPEC))


if __name__ == "__main__":
    main()
