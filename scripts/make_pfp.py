"""Bracketsmith profile picture options (1080x1080, safe inside a circle crop)."""
import sys
from PIL import Image, ImageDraw, ImageFont

ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
INTER_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
NAVY, GOLD, WHITE, GREEN = "#0E1B2E", "#F2B33D", "#FFFFFF", "#1F7A4D"
S = 1080


def center_text(d, text, f, fill, cy, cx=S / 2):
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    d.text((cx - (r - l) / 2 - l, cy - (b - t) / 2 - t), text, font=f, fill=fill)


def option_a(path):
    """Gold B monogram with a gold ring."""
    im = Image.new("RGB", (S, S), NAVY)
    d = ImageDraw.Draw(im)
    d.ellipse([90, 90, S - 90, S - 90], outline=GOLD, width=26)
    center_text(d, "B", ImageFont.truetype(ANTON, 560), GOLD, S / 2)
    im.save(path)


def option_b(path):
    """Tournament bracket lines feeding into a B."""
    im = Image.new("RGB", (S, S), NAVY)
    d = ImageDraw.Draw(im)
    w = 30
    x0, x1, x2 = 170, 330, 470
    ys = [300, 440, 640, 780]
    for y in ys:  # first round lines
        d.line([(x0, y), (x1, y)], fill=WHITE, width=w)
    for a, b in [(ys[0], ys[1]), (ys[2], ys[3])]:  # join pairs
        d.line([(x1, a - w / 2), (x1, b + w / 2)], fill=WHITE, width=w)
        m = (a + b) / 2
        d.line([(x1, m), (x2, m)], fill=WHITE, width=w)
    m1, m2 = (ys[0] + ys[1]) / 2, (ys[2] + ys[3]) / 2
    d.line([(x2, m1 - w / 2), (x2, m2 + w / 2)], fill=WHITE, width=w)
    d.line([(x2, S / 2), (560, S / 2)], fill=WHITE, width=w)
    center_text(d, "B", ImageFont.truetype(ANTON, 520), GOLD, S / 2, cx=720)
    im.save(path)


def option_c(path):
    """Gold circle badge with navy B, works well tiny."""
    im = Image.new("RGB", (S, S), NAVY)
    d = ImageDraw.Draw(im)
    d.ellipse([150, 150, S - 150, S - 150], fill=GOLD)
    center_text(d, "B", ImageFont.truetype(ANTON, 470), NAVY, S / 2)
    f = ImageFont.truetype(INTER_BLACK, 56)
    # small stitched football laces across the top of the badge
    for i, x in enumerate(range(440, 660, 44)):
        d.line([(x, 205), (x, 245)], fill=NAVY, width=14)
    d.line([(420, 225), (660, 225)], fill=NAVY, width=12)
    im.save(path)


def preview(paths, out):
    """Show each option as a small circle, the way Instagram displays it."""
    sheet = Image.new("RGB", (3 * 360 + 40, 420), "#FAFAFA")
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(INTER_BLACK, 28)
    for i, p in enumerate(paths):
        im = Image.open(p).resize((300, 300), Image.LANCZOS)
        mask = Image.new("L", (300, 300), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, 299, 299], fill=255)
        x = 40 + i * 360
        sheet.paste(im, (x, 30), mask)
        small = Image.open(p).resize((80, 80), Image.LANCZOS)
        m2 = Image.new("L", (80, 80), 0)
        ImageDraw.Draw(m2).ellipse([0, 0, 79, 79], fill=255)
        sheet.paste(small, (x + 210, 330), m2)
        d.text((x + 10, 350), "ABC"[i], font=f, fill=NAVY)
    sheet.save(out)


if __name__ == "__main__":
    out = sys.argv[1]
    paths = [f"{out}/pfp-option-{k}.png" for k in "abc"]
    option_a(paths[0]); option_b(paths[1]); option_c(paths[2])
    preview(paths, f"{out}/pfp-preview.png")
