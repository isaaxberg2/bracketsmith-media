"""Bracketsmith pin + IG image for the Football Squares Pool Manager."""
import random
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/opentype/inter/"
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
NAVY, NAVY2, GOLD, WHITE, GREEN, MUTED = "#0E1B2E", "#16273F", "#F2B33D", "#FFFFFF", "#1F7A4D", "#9FB0C8"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(d, y, text, f, fill, W):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)


def grid(d, x0, y0, size, rng):
    cell = size / 11
    nums_top = rng.sample(range(10), 10)
    nums_side = rng.sample(range(10), 10)
    fnum = font(F + "Inter-Bold.otf", int(cell * 0.45))
    fname = font(F + "Inter-SemiBold.otf", int(cell * 0.24))
    names = ["MIKE", "JEN", "TONY", "SAM", "DAD", "KAT", "LEO", "AVA", "JO", "RAY", "ELI", "MO"]
    winners = {(rng.randrange(10), rng.randrange(10)) for _ in range(4)}
    for i in range(11):
        for j in range(11):
            x, y = x0 + j * cell, y0 + i * cell
            box = [x + 2, y + 2, x + cell - 2, y + cell - 2]
            if i == 0 and j == 0:
                d.rounded_rectangle(box, 6, fill=NAVY)
            elif i == 0 or j == 0:
                d.rounded_rectangle(box, 6, fill=GOLD)
                n = str(nums_top[j - 1] if i == 0 else nums_side[i - 1])
                w = d.textlength(n, font=fnum)
                d.text((x + (cell - w) / 2, y + cell * 0.22), n, font=fnum, fill=NAVY)
            else:
                win = (i - 1, j - 1) in winners
                d.rounded_rectangle(box, 6, fill=GOLD if win else WHITE)
                if rng.random() < 0.78 or win:
                    nm = rng.choice(names)
                    w = d.textlength(nm, font=fname)
                    d.text((x + (cell - w) / 2, y + cell * 0.36), nm, font=fname, fill=NAVY if win else "#3A4A60")


def make(W, H, path, gsize, feats_on, seed=7):
    rng = random.Random(seed)
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    for y in range(0, H, 60):
        d.rectangle([0, y, W, y + 30], fill=NAVY2)
    s = W / 1000
    centered(d, 50 * s, "BRACKETSMITH", font(F + "Inter-Black.otf", int(28 * s)), GOLD, W)
    centered(d, 95 * s, "BIG GAME", font(ANTON, int(100 * s)), WHITE, W)
    centered(d, 215 * s, "SQUARES POOL", font(ANTON, int(100 * s)), GOLD, W)
    centered(d, 365 * s, "Run the whole pool from one Google Sheet", font(F + "Inter-SemiBold.otf", int(32 * s)), MUTED, W)
    gy = 440 * s
    gx = (W - gsize) / 2
    d.rounded_rectangle([gx - 16 * s, gy - 16 * s, gx + gsize + 16 * s, gy + gsize + 16 * s], 24, fill=GREEN)
    grid(d, gx, gy, gsize, rng)
    y = gy + gsize + 50 * s
    fb = font(F + "Inter-Bold.otf", int(32 * s))
    if feats_on:
        for t in ["Numbers drawn for you", "Winners & payouts auto-calculated", "Tracks who paid", "Google Sheets + Excel"]:
            centered(d, y, "\u2022  " + t, fb, WHITE, W)
            y += 50 * s
        y += 20 * s
    bw, bh = 520 * s, 84 * s
    bx = (W - bw) / 2
    d.rounded_rectangle([bx, y, bx + bw, y + bh], int(42 * s), fill=GOLD)
    centered(d, y + 21 * s, "INSTANT DOWNLOAD  \u2022  $7.99", font(F + "Inter-Black.otf", int(32 * s)), NAVY, W)
    assert y + bh < H - 20, (path, y + bh, H)
    im.save(path, optimize=True)


if __name__ == "__main__":
    import sys
    out = sys.argv[1]
    make(1000, 1500, f"{out}/squares-pool-pin-01.png", 680, True)
    make(1080, 1350, f"{out}/squares-pool-ig-01.png", 640, False)
