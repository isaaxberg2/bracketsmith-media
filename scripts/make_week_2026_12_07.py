"""Bracketsmith images for the week of Dec 7-13, 2026.

- nye-midnight-pin-01.png   (Pinterest 1000x1500, Midnight Gold)
- nye-black-ig-01.png       (Instagram 1080x1350, Black and Gold)
- fantasy-awards-ig-01.png  (Instagram 1080x1350, Fantasy Football Season Awards Kit)
- nye-pink-pin-01.png       (Pinterest 1000x1500, Pink Champagne)

Usage: python3 scripts/make_week_2026_12_07.py pins
"""
import random
import sys
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/opentype/inter/"
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
NAVY, NAVY2, GOLD, WHITE, GREEN = "#0E1B2E", "#16273F", "#F2B33D", "#FFFFFF", "#1F7A4D"


def font(path, size):
    return ImageFont.truetype(path, int(size))


def centered(d, y, text, f, fill, W):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)
    return w


def fit(d, text, path, size, maxw):
    """Shrink font until text fits maxw."""
    while True:
        f = font(path, size)
        if d.textlength(text, font=f) <= maxw:
            return f
        size -= 2


def confetti(d, W, H, colors, rng, n=70, avoid=None):
    for _ in range(n):
        x, y = rng.randrange(W), rng.randrange(H)
        if avoid and avoid[0] < x < avoid[2] and avoid[1] < y < avoid[3]:
            continue
        c = rng.choice(colors)
        r = rng.choice([3, 4, 5])
        if rng.random() < 0.5:
            d.ellipse([x - r, y - r, x + r, y + r], fill=c)
        else:
            d.rectangle([x, y, x + 3 * r, y + r], fill=c)


def mockup(path, W, top=220, bottom=1430):
    """Crop the empty top and the baked-in caption bar off a 2000x1600 hero mockup."""
    im = Image.open(path).convert("RGB").crop((0, top, 2000, bottom))
    h = int(im.height * W / im.width)
    return im.resize((W, h), Image.LANCZOS)


def pill(d, W, y, text, f, bg, fg, padx=48, h=84):
    tw = d.textlength(text, font=f)
    bw = tw + 2 * padx
    bx = (W - bw) / 2
    d.rounded_rectangle([bx, y, bx + bw, y + h], h // 2, fill=bg)
    asc, desc = f.getmetrics()
    d.text((bx + padx, y + (h - asc - desc) / 2 + 2), text, font=f, fill=fg)
    return y + h


def nye_pin(src, out, bg, head, accent, sub, kicker, line2, seed):
    W, H = 1000, 1500
    bg = Image.open(src).convert("RGB").getpixel((20, 20))
    rng = random.Random(seed)
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    confetti(d, W, 460, [accent, head], rng, 90, avoid=(40, 40, 960, 450))
    centered(d, 64, "BRACKETSMITH", font(F + "Inter-Black.otf", 26), accent, W)
    centered(d, 112, kicker, fit(d, kicker, ANTON, 104, 880), head, W)
    centered(d, 234, line2, fit(d, line2, ANTON, 104, 880), accent, W)
    centered(d, 378, sub, fit(d, sub, F + "Inter-SemiBold.otf", 32, 880), head, W)
    m = mockup(src, W)
    im.paste(m, (0, 470))
    y = 470 + m.height + 56
    fb = font(F + "Inter-Bold.otf", 34)
    centered(d, y, "Bingo  •  Trivia  •  Find the Guest  •  more", fb, head, W)
    y += 90
    y = pill(d, W, y, "PRINT AT HOME  •  $5.99", font(F + "Inter-Black.otf", 34), accent, bg)
    y += 56
    centered(d, y, "Instant download on Etsy  •  BracketsmithCo", font(F + "Inter-SemiBold.otf", 26), head, W)
    y += 40
    assert y < H - 30, (out, y)
    im.save(out, optimize=True)


def nye_ig(src, out):
    W, H = 1080, 1350
    bg, gold = Image.open(src).convert("RGB").getpixel((20, 20)), "#D4A93C"
    rng = random.Random(11)
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    confetti(d, W, 350, [gold, WHITE], rng, 80, avoid=(40, 40, 1040, 340))
    centered(d, 64, "BRACKETSMITH", font(F + "Inter-Black.otf", 28), gold, W)
    centered(d, 108, "BEAT THE 11 PM LULL", fit(d, "BEAT THE 11 PM LULL", ANTON, 112, 960), WHITE, W)
    centered(d, 250, "8 printable New Year's Eve games, ready to print", font(F + "Inter-SemiBold.otf", 34), gold, W)
    m = mockup(src, W)
    im.paste(m, (0, 350))
    y = 350 + m.height + 50
    centered(d, y, "Bingo  \u2022  Trivia  \u2022  Find the Guest  \u2022  more", font(F + "Inter-Bold.otf", 36), WHITE, W)
    y += 90
    y = pill(d, W, y, "INSTANT DOWNLOAD  •  $5.99", font(F + "Inter-Black.otf", 36), gold, bg, h=90)
    assert y < H - 30, (out, y)
    im.save(out, optimize=True)


def trophy(d, cx, top, s, gold, dark):
    """Simple flat trophy drawn from shapes."""
    cw = 220 * s
    d.pieslice([cx - cw / 2, top - 110 * s, cx + cw / 2, top + 220 * s], 0, 180, fill=gold)
    d.rectangle([cx - cw / 2, top - 4 * s, cx + cw / 2, top + 56 * s], fill=gold)
    for side in (-1, 1):
        hx = cx + side * (cw / 2 + 18 * s)
        d.arc([hx - 46 * s, top + 4 * s, hx + 46 * s, top + 112 * s], 0, 360, fill=gold, width=int(16 * s))
    d.rectangle([cx - 22 * s, top + 160 * s, cx + 22 * s, top + 220 * s], fill=gold)
    d.rounded_rectangle([cx - 90 * s, top + 216 * s, cx + 90 * s, top + 262 * s], int(8 * s), fill=gold)
    d.rounded_rectangle([cx - 120 * s, top + 258 * s, cx + 120 * s, top + 300 * s], int(8 * s), fill=dark)
    star = font(F + "Inter-Black.otf", 80 * s)
    w = d.textlength("★", font=star)
    d.text((cx - w / 2, top + 30 * s), "★", font=star, fill=dark)


def fantasy_ig(out):
    W, H = 1080, 1350
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    for y in range(0, H, 60):
        d.rectangle([0, y, W, y + 30], fill=NAVY2)
    centered(d, 48, "BRACKETSMITH", font(F + "Inter-Black.otf", 28), GOLD, W)
    centered(d, 92, "CROWN YOUR", font(ANTON, 116), WHITE, W)
    centered(d, 232, "LEAGUE CHAMP", font(ANTON, 116), GOLD, W)
    centered(d, 392, "Fantasy Football Season Awards Kit", font(F + "Inter-Bold.otf", 38), WHITE, W)
    # certificate card
    cx0, cy0, cx1, cy1 = 150, 470, 930, 1110
    d.rounded_rectangle([cx0 - 14, cy0 - 14, cx1 + 14, cy1 + 14], 26, fill=GREEN)
    d.rectangle([cx0, cy0, cx1, cy1], fill=WHITE)
    d.rectangle([cx0 + 18, cy0 + 18, cx1 - 18, cy1 - 18], outline=GOLD, width=5)
    d.rectangle([cx0 + 30, cy0 + 30, cx1 - 30, cy1 - 30], outline=GOLD, width=2)
    trophy(d, W / 2, cy0 + 110, 0.62, GOLD, NAVY)
    centered(d, cy0 + 320, "LEAGUE CHAMPION", font(ANTON, 72), NAVY, W)
    centered(d, cy0 + 420, "Presented to", font(F + "Inter-Medium.otf", 30), "#5A6A80", W)
    d.line([cx0 + 150, cy0 + 520, cx1 - 150, cy0 + 520], fill=NAVY, width=3)
    centered(d, cy0 + 545, "for an unforgettable 2026 season", font(F + "Inter-Medium.otf", 28), "#5A6A80", W)
    y = pill(d, W, cy1 + 60, "FILLABLE PDF  •  $7.99", font(F + "Inter-Black.otf", 36), GOLD, NAVY, h=90)
    assert y < H - 30, (out, y)
    im.save(out, optimize=True)


if __name__ == "__main__":
    out = sys.argv[1]
    nye_pin(f"{out}/nye/nye-midnight-hero.jpg", f"{out}/nye-midnight-pin-01.png",
            "#0F1A30", WHITE, "#E0B13E", "8 printable games for family, friends & coworkers",
            "NEW YEAR'S EVE", "PARTY GAMES 2027", seed=3)
    nye_pin(f"{out}/nye/nye-pink-hero.jpg", f"{out}/nye-pink-pin-01.png",
            "#F7DBE4", "#7A2346", "#B8862B", "Pink & gold printable games for your NYE party",
            "PINK CHAMPAGNE", "NYE PARTY GAMES", seed=5)
    nye_ig(f"{out}/nye/nye-black-hero.jpg", f"{out}/nye-black-ig-01.png")
    fantasy_ig(f"{out}/fantasy-awards-ig-01.png")
