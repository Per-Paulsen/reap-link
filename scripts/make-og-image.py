"""Generate the 1200x630 Open-Graph image for the Reap redirect site.

Mirrors the Reap (reap.zapier.app) brand: white background, deep-navy
title, warm coral accent (Zapier-style peachy/coral). Tagline pulled
from the live site.

Run once after editing — output is committed at public/og-image.png.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


W, H = 1200, 630
BG = (255, 255, 255)
FG = (26, 26, 46)  # deep navy  #1a1a2e
ACCENT = (231, 111, 81)  # warm coral  #e76f51
MUTED = (100, 100, 110)
DIM = (170, 170, 180)


def font(size: int, weight: str = "regular") -> ImageFont.FreeTypeFont:
    by_weight = {
        "light": ["C:/Windows/Fonts/segoeuil.ttf", "C:/Windows/Fonts/segoeui.ttf"],
        "regular": ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"],
        "semibold": ["C:/Windows/Fonts/seguisb.ttf", "C:/Windows/Fonts/segoeui.ttf"],
        "bold": ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"],
    }
    for path in by_weight[weight]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def mono_font(size: int) -> ImageFont.FreeTypeFont:
    for path in ["C:/Windows/Fonts/consola.ttf", "C:/Windows/Fonts/cour.ttf"]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    pad = 80

    eyebrow = "PM BOOTCAMP PROJECT"
    title = "Reap"
    subline = "Dein Geld sofort auf deinem Konto"
    desc = "Sofortauszahlung für Verkäufer auf Vinted und Co. — ohne Wartezeit."
    by = "by Per Paulsen"
    site = "reap.zapier.app"

    f_eyebrow = font(26, "semibold")
    f_title = font(192, "bold")
    f_sub = font(48, "regular")
    f_desc = font(30, "regular")
    f_footer = font(22, "regular")
    f_mono = mono_font(22)

    y = pad
    spaced = "   ".join(list(eyebrow))
    draw.text((pad, y), spaced, font=f_eyebrow, fill=ACCENT)
    y += 70

    draw.text((pad, y), title, font=f_title, fill=FG)
    y += 220

    draw.text((pad, y), subline, font=f_sub, fill=ACCENT)
    y += 80

    draw.text((pad, y), desc, font=f_desc, fill=MUTED)

    # footer
    fy = H - pad - 22
    draw.text((pad, fy), by, font=f_footer, fill=DIM)
    site_w = draw.textlength(site, font=f_mono)
    draw.text((W - pad - site_w, fy), site, font=f_mono, fill=DIM)

    out = Path(__file__).resolve().parent.parent / "og-image.png"
    img.save(out, "PNG", optimize=True)
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
