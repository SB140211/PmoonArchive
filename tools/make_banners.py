"""Builds wide article banners from the Limbus Company character posters.

The official posters are 1200x1697 with the character's name set in huge type
across the top and bottom. A centre-band crop keeps the figure and drops the
lettering, which is what the article banner needs.

Run after tools/fetch_art.py:  python tools/make_banners.py
"""
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets", "images", "official")
OUT = os.path.join(SRC, "banners")

# local slug -> (top fraction, bottom fraction) of the source poster
BANDS = {
    "dante":      (0.30, 0.63),
    "yi-sang":    (0.28, 0.61),
    "faust":      (0.28, 0.61),
    "don-quixote":(0.26, 0.59),
    "ryoshu":     (0.28, 0.61),
    "meursault":  (0.27, 0.60),
    "hong-lu":    (0.27, 0.60),
    "heathcliff": (0.28, 0.61),
    "ishmael":    (0.28, 0.61),
    "rodion":     (0.27, 0.60),
    "sinclair":   (0.28, 0.61),
    "outis":      (0.27, 0.60),
    "gregor":     (0.28, 0.61),
    "vergilius":  (0.10, 0.44),
}

TARGET_RATIO = 16 / 7.5

# Library of Ruina art is transparent full-body art, so the banner is composed
# on a dark stage rather than cropped.
COMPOSED = {
    "angela": ("angela", 1.10, "logo-ruina"),
    "roland": ("roland-black", 1.10, "logo-ruina"),
    "gebura": ("gebura", 1.10, "logo-ruina"),
    "carmen": ("carmen", 1.10, "logo-limbus"),
}

W, H = 1600, 750
RIM = (163, 36, 59)      # burgundy
GOLD = (201, 165, 92)


def compose_banner(slug, source, scale, logo=None):
    src = os.path.join(SRC, source + ".png")
    if not os.path.exists(src):
        print("missing source", source)
        return

    canvas = Image.new("RGB", (W, H), (10, 10, 14))
    px = canvas.load()

    # vertical gradient + two soft glows, matching the site's palette
    for y in range(H):
        t = y / float(H - 1)
        base = (int(16 - 6 * t), int(16 - 6 * t), int(22 - 8 * t))
        for x in range(W):
            px[x, y] = base

    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gpx = glow.load()
    for y in range(H):
        for x in range(W):
            dx = (x - W * 0.5) / (W * 0.34)
            dy = (y - H * 0.30) / (H * 0.55)
            d1 = max(0.0, 1.0 - (dx * dx + dy * dy))
            dx2 = (x - W * 0.5) / (W * 0.30)
            dy2 = (y - H * 1.02) / (H * 0.40)
            d2 = max(0.0, 1.0 - (dx2 * dx2 + dy2 * dy2))
            r = int(RIM[0] * d2 ** 1.6 + GOLD[0] * d1 ** 2.0 * 0.55)
            g = int(RIM[1] * d2 ** 1.6 + GOLD[1] * d1 ** 2.0 * 0.55)
            b = int(RIM[2] * d2 ** 1.6 + GOLD[2] * d1 ** 2.0 * 0.55)
            gpx[x, y] = (min(255, r), min(255, g), min(255, b))
    canvas = Image.blend(canvas, glow, 0.35)

    with Image.open(src) as fig:
        fig = fig.convert("RGBA")
        # trim fully transparent margins so the figure fills the band
        bbox = fig.getbbox()
        if bbox:
            fig = fig.crop(bbox)
        target_h = int(H * scale)
        ratio = target_h / float(fig.height)
        fig = fig.resize((max(1, int(fig.width * ratio)), target_h), Image.LANCZOS)
        # place the figure right of centre, like the Limbus posters
        x = int(W * 0.70 - fig.width / 2)
        y = H - fig.height + int(H * 0.02)
        canvas = canvas.convert("RGBA")
        canvas.alpha_composite(fig, (max(0, min(W - fig.width, x)), max(0, y)))

        if logo:
            lp = os.path.join(SRC, logo + ".png")
            if os.path.exists(lp):
                with Image.open(lp) as lg:
                    lg = lg.convert("RGBA")
                    lw = int(W * 0.17)
                    lr = lw / float(lg.width)
                    lg = lg.resize((lw, max(1, int(lg.height * lr))), Image.LANCZOS)
                    # soften the logo and let it sit in the negative space
                    alpha = lg.getchannel("A").point(lambda v: int(v * 0.62))
                    lg.putalpha(alpha)
                    canvas.alpha_composite(lg, (int(W * 0.09), int(H * 0.30)))

        canvas = canvas.convert("RGB")

    dest = os.path.join(OUT, "banner-%s.jpg" % slug)
    canvas.save(dest, "JPEG", quality=86, optimize=True, progressive=True)
    print("banner-%s.jpg  %dx%d  %.0f KB" % (slug, canvas.width, canvas.height,
                                             os.path.getsize(dest) / 1024))


def main():
    os.makedirs(OUT, exist_ok=True)

    for slug, (top, bottom) in BANDS.items():
        src = os.path.join(SRC, slug + ".png")
        if not os.path.exists(src):
            print("missing source", slug)
            continue

        with Image.open(src) as im:
            im = im.convert("RGB")
            w, h = im.size
            y0 = int(h * top)
            y1 = int(h * bottom)
            band_h = y1 - y0

            # widen the band to the exact banner ratio, clamped to the image
            want_h = int(w / TARGET_RATIO)
            if want_h < band_h:
                centre = (y0 + y1) // 2
                y0 = max(0, centre - want_h // 2)
                y1 = min(h, y0 + want_h)
                if y1 - y0 < want_h:
                    y0 = max(0, y1 - want_h)
            elif want_h > band_h:
                centre = (y0 + y1) // 2
                y0 = max(0, min(h - want_h, centre - want_h // 2))
                y1 = y0 + want_h

            crop = im.crop((0, y0, w, y1))
            if crop.width > 1400:
                ratio = 1400 / float(crop.width)
                crop = crop.resize((1400, max(1, int(crop.height * ratio))), Image.LANCZOS)

            dest = os.path.join(OUT, "banner-%s.jpg" % slug)
            crop.save(dest, "JPEG", quality=86, optimize=True, progressive=True)
            print("banner-%s.jpg  %dx%d  %.0f KB" % (slug, crop.width, crop.height,
                                                     os.path.getsize(dest) / 1024))

    for slug, (source, scale, logo) in COMPOSED.items():
        compose_banner(slug, source, scale, logo)


if __name__ == "__main__":
    main()
