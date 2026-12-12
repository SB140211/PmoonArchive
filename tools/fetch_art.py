"""Downloads official character art from the wiki.gg mirrors into assets/images/official/.

Private-use build: the source wikis (limbuscompany.wiki.gg, lobotomycorporation.wiki.gg,
libraryofruina.wiki.gg) license article text under CC BY-SA 4.0; the image files
themselves are tagged {{License|Game}} on the source wikis.

Each entry is (local_name, wiki, source_file, max_width).
Run:  python tools/fetch_art.py
"""
import os
import time
import urllib.parse
import urllib.request

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "images", "official")
CACHE = os.path.join(ROOT, "tools", "_download_cache")

UA = "ProjectMoonArchive/1.0 (private local build)"

# Windows console is cp1251 here; never let a filename crash the run.
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
except Exception:
    pass


ASSETS = [
    # --- Limbus Company -----------------------------------------------------
    ("dante",        "limbuscompany.wiki.gg",      "DanteArt.png",               1200),
    ("dante-alt",    "limbuscompany.wiki.gg",      "DanteStar.png",              1200),
    ("vergilius",    "limbuscompany.wiki.gg",      "Vergilius_Idle_Sprite.png",  1000),
    ("vergilius-art","limbuscompany.wiki.gg",      "VergiliusArt1.jpg",          1200),
    ("yi-sang",      "limbuscompany.wiki.gg",      "YiSangArt.png",              1200),
    ("faust",        "limbuscompany.wiki.gg",      "Faustfull.jpg",              1200),
    ("don-quixote",  "limbuscompany.wiki.gg",      "DonQuixoteArt.png",          1200),
    ("ryoshu",       "limbuscompany.wiki.gg",      "Ryoshufull.jpg",             1200),
    ("meursault",    "limbuscompany.wiki.gg",      "Meursaultfull.jpg",          1200),
    ("hong-lu",      "limbuscompany.wiki.gg",      "Honglufull.jpg",             1200),
    ("heathcliff",   "limbuscompany.wiki.gg",      "Heathclifffull.jpg",         1200),
    ("ishmael",      "limbuscompany.wiki.gg",      "Ishmaelfull.jpg",            1200),
    ("rodion",       "limbuscompany.wiki.gg",      "Rodyafull.jpg",              1200),
    ("sinclair",     "limbuscompany.wiki.gg",      "Sinclairfull.jpg",           1200),
    ("outis",        "limbuscompany.wiki.gg",      "Outisfull.jpg",              1200),
    ("gregor",       "limbuscompany.wiki.gg",      "Gregorfull.jpg",             1200),
    ("carmen",       "limbuscompany.wiki.gg",      "Carmen_StandingSprite.png",  1000),
    ("charon",       "limbuscompany.wiki.gg",      "Charon_StandingSprite.png",  1000),

    # --- Library of Ruina ---------------------------------------------------
    ("angela",       "libraryofruina.wiki.gg",     "AngelaFullBody.png",         900),
    ("angela-alt",   "libraryofruina.wiki.gg",     "AngelaAltFullBody.png",      900),
    ("roland",       "libraryofruina.wiki.gg",     "RolandFullBody.png",         900),
    ("roland-black", "libraryofruina.wiki.gg",     "BlackSilenceFullBody.png",   900),
    ("gebura",       "libraryofruina.wiki.gg",     "GeburaFullBody.png",         900),
    ("malkuth",      "libraryofruina.wiki.gg",     "MalkuthFullBody.png",        900),
    ("yesod",        "libraryofruina.wiki.gg",     "YesodFullBody.png",          900),
    ("hod",          "libraryofruina.wiki.gg",     "HodFullBody.png",            900),
    ("netzach",      "libraryofruina.wiki.gg",     "NetzachFullBody.png",        900),
    ("tiphereth",    "libraryofruina.wiki.gg",     "TipherethFullBody.png",      900),
    ("chesed",       "libraryofruina.wiki.gg",     "ChesedFullBody.png",         900),
    ("binah",        "libraryofruina.wiki.gg",     "BinahFullBody.png",          900),
    ("hokma",        "libraryofruina.wiki.gg",     "HokmaFullBody.png",          900),

    # --- Lobotomy Corporation ----------------------------------------------
    ("lcorp-angela",  "lobotomycorporation.wiki.gg", "Angela PortraitV01.png",    900),
    ("lcorp-malkuth", "lobotomycorporation.wiki.gg", "Malkuth PortraitV01.png",   900),
]

# In-game standing sprites (transparent PNGs) used for infoboxes and cards.
SPRITES = [
    ("dante",        "limbuscompany.wiki.gg", "Dante_StandingSprite.png",        900),
    ("yi-sang",      "limbuscompany.wiki.gg", "Yi_Sang_StandingSprite.png",      900),
    ("faust",        "limbuscompany.wiki.gg", "Faust_StandingSprite.png",        900),
    ("don-quixote",  "limbuscompany.wiki.gg", "Don_Quixote_StandingSprite.png",  900),
    ("ryoshu",       "limbuscompany.wiki.gg", "Ryoshu_StandingSprite.png",     900),
    ("meursault",    "limbuscompany.wiki.gg", "Meursault_StandingSprite.png",    900),
    ("hong-lu",      "limbuscompany.wiki.gg", "Hong_Lu_StandingSprite.png",      900),
    ("heathcliff",   "limbuscompany.wiki.gg", "Heathcliff_StandingSprite.png",   900),
    ("ishmael",      "limbuscompany.wiki.gg", "Ishmael_StandingSprite.png",      900),
    ("rodion",       "limbuscompany.wiki.gg", "Rodion_StandingSprite.png",       900),
    ("sinclair",     "limbuscompany.wiki.gg", "Sinclair_StandingSprite.png",     900),
    ("outis",        "limbuscompany.wiki.gg", "Outis_StandingSprite.png",        900),
    ("gregor",       "limbuscompany.wiki.gg", "Gregor_StandingSprite.png",       900),
    ("vergilius",    "limbuscompany.wiki.gg", "Vergilius_StandingSprite.png",    900),
    ("carmen",       "limbuscompany.wiki.gg", "Carmen_StandingSprite.png",       900),
    ("charon",       "limbuscompany.wiki.gg", "Charon_StandingSprite.png",       900),
]

# Abnormalities, game logos and wide page banners.
EXTRA = [
    # --- Abnormalities (Lobotomy Corporation) ------------------------------
    ("abn-scorched-girl", "lobotomycorporation.wiki.gg", "ScorchedGirlPortrait.png",  900),
    ("abn-scorched-art", "lobotomycorporation.wiki.gg", "ScorchedGirlCloseUp.png",  900),
    ("abn-mountain", "lobotomycorporation.wiki.gg", "Mountain_of_Smiling_Bodies_Idle_Sprite.png", 900),
    ("abn-mountain-0", "lobotomycorporation.wiki.gg", "TheMountainofSmilingBodiesCloseUp.png", 900),
    ("abn-little-red", "lobotomycorporation.wiki.gg", "Little_Red_Riding_Hooded_Mercenary_Breaching_Idle_Sprite.png", 900),
    ("abn-little-red-2", "lobotomycorporation.wiki.gg", "LittleRedCloseUp.png", 900),
    ("abn-queen", "lobotomycorporation.wiki.gg", "The_Queen_of_Hatred_Breaching_Idle_Sprite.png", 900),
    ("abn-queen-2", "lobotomycorporation.wiki.gg", "TheQueenOfHatredCloseUp.png", 900),
    ("abn-snow-white", "lobotomycorporation.wiki.gg", "Snow_White's_Apple_Idle_Sprite.png", 900),
    ("abn-snow-white-2", "lobotomycorporation.wiki.gg", "SnowWhite'sAppleCloseUp.png", 900),
    ("abn-blue-star", "lobotomycorporation.wiki.gg", "Blue_Star_Idle_Sprite.png", 900),
    ("abn-blue-star-2", "lobotomycorporation.wiki.gg", "BlueStarCloseUp.png", 900),

    # --- Game logos --------------------------------------------------------
    ("logo-limbus", "limbuscompany.wiki.gg", "Limbus_Company_Logo.png", 900),
    ("logo-ruina", "libraryofruina.wiki.gg", "LibraryOfRuinaSteamLogo.png", 900),

    # --- Wide key art for page banners -------------------------------------
    ("banner-limbus", "limbuscompany.wiki.gg", "Limbus_Company_Logo.png", 1400),
    ("logo-lobotomy", "lobotomycorporation.wiki.gg", "Lobotomy-corporation-logo.png", 900),
    ("steam-lobotomy-hero", "STEAM:568220:library_hero.jpg", "", 1400),
    ("steam-ruina-hero", "STEAM:1256670:library_hero.jpg", "", 1400),
    ("steam-limbus-hero", "STEAM:1973530:library_hero.jpg", "", 1400),
    ("steam-lobotomy-capsule", "STEAM:568220:capsule_616x353.jpg", "", 900),
    ("steam-ruina-capsule", "STEAM:1256670:capsule_616x353.jpg", "", 900),
    ("steam-limbus-capsule", "STEAM:1973530:capsule_616x353.jpg", "", 900),
    ("key-ruina", "libraryofruina.wiki.gg", "Library_Of_Ruina_PS4-Switch_box_art.png", 1400),
    ("key-ruina-2", "libraryofruina.wiki.gg", "LibraryofRuinaArtwork2.png", 1400),
    ("key-limbus", "limbuscompany.wiki.gg", "DanteStar.png", 1400),
]


def api_url(wiki, params):
    return "https://%s/api.php?%s" % (wiki, urllib.parse.urlencode(params))


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as resp:
        import json
        return json.loads(resp.read().decode("utf-8"))


def resolve(wiki, filename):
    """Return (url, width, height) for a File: title, or None."""
    if wiki.startswith("STEAM:"):
        _, appid, kind = wiki.split(":", 2)
        return ("https://cdn.cloudflare.steamstatic.com/steam/apps/%s/%s" % (appid, kind), None, None)
    data = fetch_json(api_url(wiki, {
        "action": "query",
        "titles": "File:" + filename,
        "prop": "imageinfo",
        "iiprop": "url|size",
        "format": "json",
    }))
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        if "missing" in page:
            return None
        info = page.get("imageinfo")
        if not info:
            return None
        ii = info[0]
        return ii["url"], ii.get("width"), ii.get("height")
    return None


def download(url, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as resp, open(dest, "wb") as fh:
        fh.write(resp.read())


def shrink(src, dest, max_w):
    with Image.open(src) as im:
        im = im.convert("RGBA")
        if im.width > max_w:
            ratio = max_w / float(im.width)
            im = im.resize((max_w, max(1, int(im.height * ratio))), Image.LANCZOS)
        dest_png = os.path.splitext(dest)[0] + ".png"
        im.save(dest_png, "PNG", optimize=True)
        return dest_png


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(os.path.join(OUT, "sprites"), exist_ok=True)
    os.makedirs(CACHE, exist_ok=True)
    manifest = []
    missing = []

    # (name, wiki, file, max_width, output_subfolder)
    jobs = ([(a[0], a[1], a[2], a[3], "") for a in ASSETS]
            + [(s[0], s[1], s[2], s[3], "sprites") for s in SPRITES]
            + [(e[0], e[1], e[2], e[3], "") for e in EXTRA])

    for name, wiki, filename, max_w, sub in jobs:
        dest = os.path.join(OUT, sub, name + ".png") if sub else os.path.join(OUT, name + ".png")
        if os.path.exists(dest):
            print("skip (exists)", os.path.relpath(dest, ROOT))
            manifest.append((name, filename, "cached"))
            continue

        hit = resolve(wiki, filename)
        if not hit:
            print("MISSING", wiki, filename)
            missing.append((name, wiki, filename))
            continue

        url, w, h = hit
        raw = os.path.join(CACHE, name + os.path.splitext(filename)[1])
        try:
            if not os.path.exists(raw):
                download(url, raw)
            out = shrink(raw, dest, max_w)
            print("ok %-14s %-34s %sx%s -> %s" % (name, filename, w, h, os.path.relpath(out, ROOT)))
            manifest.append((name, filename, "%sx%s" % (w, h)))
        except Exception as exc:  # noqa: BLE001
            print("FAIL", name, filename, exc)
            missing.append((name, wiki, filename))
        time.sleep(0.35)

    print("\n%d downloaded, %d missing" % (len(manifest), len(missing)))
    if missing:
        print("\nMissing:")
        for m in missing:
            print("  ", m)


if __name__ == "__main__":
    main()
