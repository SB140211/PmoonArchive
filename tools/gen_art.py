"""Generates the two brand SVGs (logo + favicon) still used by the wiki.

Character, game and Abnormality art now comes from tools/fetch_art.py; this file
only needs to run for the site sigil.

Every asset is original abstract geometry (no third-party art) so the site can be
shipped without external image requests. Run once, then the SVGs are static files.
"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "images")
ICONS = os.path.join(ROOT, "assets", "icons")

INK = "#0a0a0c"
INK2 = "#121216"
GOLD = "#c9a55c"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def defs(uid, accent):
    return f"""
  <defs>
    <linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{INK2}"/>
      <stop offset="0.55" stop-color="{INK}"/>
      <stop offset="1" stop-color="#000000"/>
    </linearGradient>
    <radialGradient id="glow{uid}" cx="0.5" cy="0.42" r="0.62">
      <stop offset="0" stop-color="{accent}" stop-opacity="0.34"/>
      <stop offset="0.55" stop-color="{accent}" stop-opacity="0.09"/>
      <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ac{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="1" stop-color="{GOLD}" stop-opacity="0.55"/>
    </linearGradient>
    <pattern id="noise{uid}" width="3" height="3" patternUnits="userSpaceOnUse">
      <rect width="3" height="3" fill="none"/>
      <circle cx="1" cy="1" r="0.5" fill="#ffffff" opacity="0.05"/>
    </pattern>
  </defs>"""


def ticks(accent, cx, cy, r0, r1, count=72, long_every=6, long_extra=7):
    parts = []
    for i in range(count):
        a = math.radians((360 / count) * i)
        is_long = i % long_every == 0
        inner = r1 if is_long else r1 - long_extra
        parts.append(
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-opacity="%s" stroke-width="%s"/>'
            % (
                cx + inner * math.cos(a), cy + inner * math.sin(a),
                cx + r0 * math.cos(a), cy + r0 * math.sin(a),
                accent, "0.5" if is_long else "0.2", "1.4" if is_long else "1",
            )
        )
    return "\n  ".join(parts)


def grain(uid, w, h):
    return f'<rect width="{w}" height="{h}" fill="url(#noise{uid})"/>'


def tile(name, accent, glyph, uid, w=1600, h=760):
    """Text-free artwork for grid cards (title lives in the HTML heading)."""
    cx, cy = 1180, 380
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(name)} artwork placeholder">{defs(uid, accent)}
  <rect width="{w}" height="{h}" fill="url(#bg{uid})"/>
  <rect width="{w}" height="{h}" fill="url(#glow{uid})"/>
  <g transform="translate({cx} {cy})">
    <g opacity="0.8">{ticks(accent, 0, 0, 200, 250, count=56)}</g>
    <circle r="176" fill="none" stroke="{accent}" stroke-opacity="0.34"/>
    <circle r="152" fill="none" stroke="{GOLD}" stroke-opacity="0.24" stroke-dasharray="2 12"/>
    <path d="M-116 96 L0 -122 L116 96 Z" fill="{accent}" fill-opacity="0.1"/>
    <text y="30" text-anchor="middle" font-family="Georgia, serif" font-size="132" fill="#efe9df" fill-opacity="0.9">{esc(glyph)}</text>
  </g>
  {grain(uid, w, h)}
</svg>
"""


def portrait(name, accent, monogram, subtitle, uid):
    w, h = 600, 800
    cx, cy = w / 2, 340
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(name)} portrait placeholder">{defs(uid, accent)}
  <rect width="{w}" height="{h}" fill="url(#bg{uid})"/>
  <rect width="{w}" height="{h}" fill="url(#glow{uid})"/>
  <g>
  {ticks(accent, cx, cy, 246, 284)}
  </g>
  <circle cx="{cx}" cy="{cy}" r="196" fill="none" stroke="{accent}" stroke-opacity="0.3" stroke-width="1"/>
  <circle cx="{cx}" cy="{cy}" r="176" fill="none" stroke="{GOLD}" stroke-opacity="0.2" stroke-width="1"/>
  <path d="M{cx - 150} {cy + 118} L{cx} {cy - 152} L{cx + 150} {cy + 118} Z" fill="{accent}" fill-opacity="0.08"/>
  <path d="M{cx - 150} {cy + 118} L{cx} {cy + 206} L{cx + 150} {cy + 118}" fill="none" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.5"/>
  <text x="{cx}" y="{cy + 58}" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="168" letter-spacing="4" fill="#efe9df" fill-opacity="0.92">{esc(monogram)}</text>
  <line x1="120" y1="588" x2="480" y2="588" stroke="url(#ac{uid})" stroke-width="1.5"/>
  <text x="{cx}" y="632" text-anchor="middle" font-family="Georgia, serif" font-size="26"
        letter-spacing="6" fill="#e8e4df">{esc(name.upper())}</text>
  <text x="{cx}" y="668" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="14"
        letter-spacing="3.2" fill="{accent}" fill-opacity="0.88">{esc(subtitle.upper())}</text>
  <text x="{cx}" y="748" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="11"
        letter-spacing="2.6" fill="#7d7770">PLACEHOLDER ARTWORK · PROJECT MOON ARCHIVE</text>
  {grain(uid, w, h)}
</svg>
"""


def banner(name, accent, glyph, subtitle, uid, w=1600, h=600):
    cx, cy = 1180, 300
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(name)} artwork placeholder">{defs(uid, accent)}
  <rect width="{w}" height="{h}" fill="url(#bg{uid})"/>
  <rect width="{w}" height="{h}" fill="url(#glow{uid})"/>
  <g transform="translate({cx} {cy})">
    <g opacity="0.8">{ticks(accent, 0, 0, 248, 298, count=60)}</g>
    <circle r="210" fill="none" stroke="{accent}" stroke-opacity="0.3"/>
    <circle r="188" fill="none" stroke="{GOLD}" stroke-opacity="0.22" stroke-dasharray="2 10"/>
    <text y="34" text-anchor="middle" font-family="Georgia, serif" font-size="148" fill="#efe9df" fill-opacity="0.9">{esc(glyph)}</text>
  </g>
  <line x1="96" y1="364" x2="520" y2="364" stroke="url(#ac{uid})" stroke-width="1.4"/>
  <text x="96" y="332" font-family="'Segoe UI', Arial, sans-serif" font-size="15" letter-spacing="5.5" fill="{accent}">{esc(subtitle.upper())}</text>
  <text x="96" y="432" font-family="Georgia, serif" font-size="58" letter-spacing="1" fill="#f0ebe3">{esc(name)}</text>
  <text x="96" y="472" font-family="'Segoe UI', Arial, sans-serif" font-size="13" letter-spacing="3.6" fill="#7d7770">PLACEHOLDER ARTWORK · LOCAL ASSET</text>
  {grain(uid, w, h)}
</svg>
"""


def card(name, accent, glyph, uid, w=800, h=450):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(name)} artwork placeholder">{defs(uid, accent)}
  <rect width="{w}" height="{h}" fill="url(#bg{uid})"/>
  <rect width="{w}" height="{h}" fill="url(#glow{uid})"/>
  <g transform="translate(566 148)" opacity="0.85">
    <circle r="118" fill="none" stroke="{accent}" stroke-opacity="0.3"/>
    <circle r="96" fill="none" stroke="{GOLD}" stroke-opacity="0.22" stroke-dasharray="1 9"/>
    <text y="28" text-anchor="middle" font-family="Georgia, serif" font-size="102" fill="#efe9df" fill-opacity="0.9">{esc(glyph)}</text>
  </g>
  <line x1="56" y1="122" x2="300" y2="122" stroke="url(#ac{uid})" stroke-width="1.4"/>
  <text x="56" y="100" font-family="'Segoe UI', Arial, sans-serif" font-size="12" letter-spacing="4.6" fill="{accent}">PROJECT MOON ARCHIVE</text>
  <text x="56" y="204" font-family="Georgia, serif" font-size="44" fill="#f0ebe3">{esc(name)}</text>
  <text x="56" y="254" font-family="'Segoe UI', Arial, sans-serif" font-size="12" letter-spacing="3.2" fill="#7d7770">PLACEHOLDER ARTWORK</text>
  {grain(uid, w, h)}
</svg>
"""


def square(name, accent, glyph, uid, w=600, h=600):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(name)} artwork placeholder">{defs(uid, accent)}
  <rect width="{w}" height="{h}" fill="url(#bg{uid})"/>
  <rect width="{w}" height="{h}" fill="url(#glow{uid})"/>
  <g transform="translate(300 270)">
    {ticks(accent, 0, 0, 188, 218, count=48)}
    <circle r="150" fill="none" stroke="{accent}" stroke-opacity="0.32"/>
    <path d="M-104 96 L0 -118 L104 96 Z" fill="{accent}" fill-opacity="0.08"/>
    <text y="26" text-anchor="middle" font-family="Georgia, serif" font-size="118" fill="#efe9df" fill-opacity="0.9">{esc(glyph)}</text>
  </g>
  <line x1="90" y1="466" x2="510" y2="466" stroke="url(#ac{uid})" stroke-width="1.4"/>
  <text x="300" y="508" text-anchor="middle" font-family="Georgia, serif" font-size="25" letter-spacing="3.4" fill="#e8e4df">{esc(name.upper())}</text>
  <text x="300" y="538" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="11" letter-spacing="2.6" fill="#7d7770">PLACEHOLDER · LOCAL ASSET</text>
  {grain(uid, w, h)}
</svg>
"""


PORTRAITS = [
    ("dante", "#b01c37", "D", "Sinner X · Manager"),
    ("vergilius", "#c0392b", "V", "The Red Gaze"),
    ("angela", "#8fb8d8", "A", "Director of the Library"),
    ("roland", "#43434f", "R", "The Black Silence"),
    ("carmen", "#a3243b", "C", "Seed of Light"),
    ("ayin", "#25252d", "A", "Founder, L Corp"),
    ("yi-sang", "#d4dfe8", "Y", "Sinner I · The Wing"),
    ("faust", "#ffbfb4", "F", "Sinner II · Walpurgisnacht"),
    ("malkuth", "#d8d556", "M", "Patron of History"),
    ("gebura", "#b8202f", "G", "Patron of Language"),
]

BANNERS = [
    ("lobotomy-corporation", "#b8202f", "L", "Monster Management"),
    ("library-of-ruina", "#8a6a2f", "R", "Reception & Ruin"),
    ("limbus-company", "#a3243b", "C", "A Bus to the Bottom"),
]

CARDS = [
    ("characters", "#a3243b", "C"),
    ("mechanics", "#8b6f3a", "M"),
    ("lore", "#7d6b9e", "L"),
    ("abnormalities", "#9e2b3d", "A"),
    ("organizations", "#4f6f7a", "O"),
]

SQUARES = [
    ("abn-scorched-girl", "#d4552f", "S"),
    ("abn-mountain", "#7f2233", "M"),
    ("abn-little-red", "#b8202f", "L"),
    ("abn-queen-hatred", "#a3243b", "Q"),
    ("abn-snow-white", "#8fb8d8", "W"),
    ("abn-blue-star", "#41618f", "B"),
]

# Wide banner used at the top of a character article (the portrait stays in the
# infobox), so the 3:4 portrait is never cropped into a letterbox.
WIDE = [
    ("dante", "#b01c37", "D", "SINNER X · MANAGER"),
    ("vergilius", "#c0392b", "V", "THE RED GAZE"),
    ("angela", "#8fb8d8", "A", "DIRECTOR OF THE LIBRARY"),
    ("roland", "#43434f", "R", "THE BLACK SILENCE"),
    ("carmen", "#a3243b", "C", "SEED OF LIGHT"),
    ("yi-sang", "#d4dfe8", "Y", "SINNER I · THE WING"),
    ("faust", "#ffbfb4", "F", "SINNER II · WALPURGISNACHT"),
    ("gebura", "#b8202f", "G", "PATRON OF LANGUAGE"),
]


def write(path, content):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def main():
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(ICONS, exist_ok=True)

    i = 0
    for slug, accent, glyph, sub in PORTRAITS:
        i += 1
        write(os.path.join(IMG, f"char-{slug}.svg"),
              portrait(slug.replace("-", " ").title(), accent, glyph, sub, f"p{i}"))
    for slug, accent, glyph, sub in WIDE:
        i += 1
        write(os.path.join(IMG, f"wide-{slug}.svg"),
              banner(slug.replace("-", " ").title(), accent, glyph, sub, f"w{i}"))
    for slug, accent, glyph, sub in BANNERS:
        i += 1
        write(os.path.join(IMG, f"game-{slug}.svg"),
              tile(slug.replace("-", " ").title(), accent, glyph, f"b{i}"))
    for slug, accent, glyph in CARDS:
        i += 1
        write(os.path.join(IMG, f"card-{slug}.svg"),
              tile(slug.title(), accent, glyph, f"c{i}", w=1200, h=760))
    for slug, accent, glyph in SQUARES:
        i += 1
        write(os.path.join(IMG, f"{slug}.svg"),
              square(slug.replace("abn-", "").replace("-", " ").title(), accent, glyph, f"s{i}"))

    write(os.path.join(ICONS, "logo.svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="Project Moon Archive sigil">
  <defs>
    <linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#c9a55c"/>
      <stop offset="0.6" stop-color="#a3243b"/>
      <stop offset="1" stop-color="#4a1520"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="12" fill="#0d0d10"/>
  <circle cx="32" cy="32" r="25" fill="none" stroke="url(#lg)" stroke-width="1.6"/>
  <circle cx="32" cy="32" r="19" fill="none" stroke="#c9a55c" stroke-opacity="0.35" stroke-width="1"/>
  <path d="M32 13 L43 40 L32 34 L21 40 Z" fill="url(#lg)"/>
  <circle cx="32" cy="45.5" r="2" fill="#c9a55c"/>
</svg>
""")
    write(os.path.join(ICONS, "favicon.svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32">
  <rect width="32" height="32" rx="7" fill="#0b0b0e"/>
  <circle cx="16" cy="16" r="12" fill="none" stroke="#a3243b" stroke-width="1.6"/>
  <path d="M16 6 L22 21 L16 18 L10 21 Z" fill="#c9a55c"/>
</svg>
""")
    write(os.path.join(ICONS, "book.svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  <path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v18.5H6.5A2.5 2.5 0 0 0 4 23z"/>
  <path d="M4 4.5v15"/>
  <path d="M8 7h8M8 11h6"/>
</svg>
""")
    write(os.path.join(ICONS, "external-link.svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  <path d="M14 4h6v6"/><path d="M20 4 11 13"/>
  <path d="M18 14v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h5"/>
</svg>
""")
    print("art written")


if __name__ == "__main__":
    main()
