"""Re-encodes the downloaded art to keep the site light.

Story sprites keep their alpha channel; wide key art becomes progressive JPEG.
Run after tools/fetch_art.py and tools/make_banners.py.
"""
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OFFICIAL = os.path.join(ROOT, "assets", "images", "official")

# Anything wider than this is downscaled; the site never renders art wider.
MAX_W = 1400
# Photographic art (no transparency) is better as JPEG.
PHOTOS = (
    "steam-", "key-", "vergilius-art", "dante-alt", "banner-",
)


def is_photo(name):
    return any(name.startswith(p) for p in PHOTOS) and not name.startswith("banner-")


def shrink(path, name):
    with Image.open(path) as im:
        im.load()
        fmt = im.format

        if name.startswith("banner-"):
            return  # already optimised JPEGs

        has_alpha = im.mode in ("RGBA", "LA") or (
            im.mode == "P" and "transparency" in im.info
        )

        if has_alpha:
            im = im.convert("RGBA")
            # A fully opaque alpha channel means the transparency is vestigial
            # (the downloader rewrote a JPEG as RGBA), so JPEG is much smaller.
            alpha_min = im.getchannel("A").getextrema()[0]
            if alpha_min >= 250:
                has_alpha = False
            else:
                if im.width > MAX_W:
                    r = MAX_W / float(im.width)
                    im = im.resize((MAX_W, max(1, int(im.height * r))), Image.LANCZOS)
                # quantise the colour channel but keep full alpha resolution
                alpha = im.getchannel("A")
                rgb = im.convert("RGB").quantize(colors=256, method=Image.FASTOCTREE)
                out = rgb.convert("RGBA")
                out.putalpha(alpha)
                before = os.path.getsize(path)
                out.save(path, "PNG", optimize=True)
                after = os.path.getsize(path)
                if after >= before:
                    im.save(path, "PNG", optimize=True)
                    after = os.path.getsize(path)
                return before, after

        im = im.convert("RGB")
        if im.width > MAX_W:
            r = MAX_W / float(im.width)
            im = im.resize((MAX_W, max(1, int(im.height * r))), Image.LANCZOS)
        dest = os.path.splitext(path)[0] + ".jpg"
        im.save(dest, "JPEG", quality=84, optimize=True, progressive=True)
        if dest != path and os.path.exists(path):
            os.remove(path)
        return None, os.path.getsize(dest)


def main():
    before_total = after_total = 0
    for name in sorted(os.listdir(OFFICIAL)):
        path = os.path.join(OFFICIAL, name)
        if not os.path.isfile(path) or not name.lower().endswith((".png", ".jpg")):
            continue
        before = os.path.getsize(path)
        try:
            res = shrink(path, name)
        except Exception as exc:  # noqa: BLE001
            print("skip", name, exc)
            continue
        if not res:
            continue
        if res[0] is None:
            print("%-30s -> jpg %6.0f KB" % (name, res[1] / 1024))
            before_total += before
            after_total += res[1]
        else:
            print("%-30s %6.0f -> %6.0f KB" % (name, res[0] / 1024, res[1] / 1024))
            before_total += res[0]
            after_total += res[1]

    # sprites folder too
    spr = os.path.join(OFFICIAL, "sprites")
    for name in sorted(os.listdir(spr)):
        path = os.path.join(spr, name)
        if not os.path.isfile(path) or not name.endswith(".png"):
            continue
        before = os.path.getsize(path)
        try:
            res = shrink(path, name)
        except Exception as exc:  # noqa: BLE001
            print("skip sprite", name, exc)
            continue
        if res and res[1]:
            print("sprite %-24s %6.0f -> %6.0f KB" % (name, before / 1024, res[1] / 1024))
            before_total += before
            after_total += res[1]

    if before_total:
        print("\n%.1f MB -> %.1f MB" % (before_total / 1e6, after_total / 1e6))


if __name__ == "__main__":
    main()
