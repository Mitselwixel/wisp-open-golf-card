#!/usr/bin/env python3
"""Draw the Wisp Open golf card for golfer 'lur'.

One strong idea: a glowing wisp arcs like a tee shot over a midnight
fairway and lands at the flag, above a cream paper scorecard whose
strokes are program bytes.  Par figures are the course pars published
on the Wisp Open scorecard (plain reference programs, in bytes).
"""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = H = 1024
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

INK = (18, 38, 32)
CREAM = (250, 246, 231)
GOLD = (244, 197, 66)
WISP = (140, 255, 214)
MUTED = (96, 116, 104)

HOLES = [
    (1, "Add what you can", 170),
    (2, "Fizz by the rules", 234),
    (3, "Letter count", 227),
    (4, "Look and say", 250),
    (5, "Roman sum", 406),
    (6, "Number spiral", 238),
    (7, "Game of life", 511),
    (8, "Prime factors", 315),
    (9, "The way out", 596),
    (10, "The calculator", 593),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, cx, y, text, fnt, fill, tracking=0):
    if tracking:
        widths = [draw.textlength(c, font=fnt) + tracking for c in text]
        x = cx - (sum(widths) - tracking) / 2
        for c, w in zip(text, widths):
            draw.text((x, y), c, font=fnt, fill=fill)
            x += w
    else:
        w = draw.textlength(text, font=fnt)
        draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def background():
    img = Image.new("RGB", (W, H))
    px = img.load()
    top, bottom = (7, 34, 38), (13, 74, 52)
    for y in range(H):
        t = y / H
        row = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        for x in range(W):
            px[x, y] = row
    d = ImageDraw.Draw(img, "RGBA")
    # mown fairway stripes sweeping across the lower sky of the header
    for i in range(9):
        x0 = -260 + i * 170
        d.polygon([(x0, 330), (x0 + 85, 330), (x0 + 330, 0), (x0 + 245, 0)],
                  fill=(255, 255, 255, 7 if i % 2 else 0))
    # faint stars / fireflies
    for i in range(70):
        x = (i * 173 + 41) % W
        y = (i * 97 + 23) % 300
        r = 1.6 if i % 5 else 2.6
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 235, 90))
    return img


def wisp_arc(img):
    """Glowing dotted ball-flight from a tee (left) to the flag (right)."""
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    x0, y0, x1, y1, peak = 96, 258, 918, 202, 72
    pts = []
    for i in range(81):
        t = i / 80
        x = x0 + (x1 - x0) * t
        y = (1 - t) * y0 + t * y1 - peak * 4 * t * (1 - t) * 0.62
        pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        if i % 2:
            continue
        r = 2.2 + 5.2 * (i / len(pts)) ** 1.6
        g.ellipse([x - r, y - r, x + r, y + r], fill=WISP + (150,))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(img, "RGBA")
    for i, (x, y) in enumerate(pts):
        if i % 2:
            continue
        r = 1.6 + 3.4 * (i / len(pts)) ** 1.6
        d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 255, 246, 255))
    # the wisp itself: bright core + halo at the landing point
    for r, a in [(24, 55), (15, 105), (9, 185)]:
        d.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=WISP + (a,))
    d.ellipse([x1 - 7, y1 - 7, x1 + 7, y1 + 7], fill=(255, 255, 250, 255))
    # flagstick and pennant under the wisp
    d.line([(x1, y1 + 8), (x1, y1 + 74)], fill=(250, 246, 231, 255), width=5)
    d.polygon([(x1, y1 + 10), (x1 + 52, y1 + 24), (x1, y1 + 38)],
              fill=GOLD + (255,))
    d.ellipse([x1 - 26, y1 + 70, x1 + 26, y1 + 82], fill=(0, 0, 0, 90))
    # tee peg at the start of the flight
    d.polygon([(x0 - 9, y0 + 22), (x0 + 9, y0 + 22), (x0, y0 + 2)],
              fill=GOLD + (255,))


def header(d):
    centered(d, W // 2, 34, "THE WISP OPEN", font(SERIF, 86), CREAM, tracking=2)
    centered(d, W // 2, 132, "CODE GOLF  ·  BYTES ARE STROKES",
              font(SANS, 27), GOLD, tracking=5)


def golfer_strip(d):
    y = 282
    d.rounded_rectangle([56, y, 968, y + 62], 16, fill=(6, 30, 30, 205),
                        outline=(140, 255, 214, 110), width=2)
    d.text((88, y + 11), "GOLFER", font=font(SANS, 20), fill=WISP)
    d.text((88 + d.textlength("GOLFER  ", font=font(SANS, 20)), y + 2),
           "lur", font=font(SERIF, 42), fill=CREAM)
    centered(d, 560, y + 13, "10 HOLES", font(SANS, 30), CREAM, tracking=3)
    d.text((968 - 32 - d.textlength("PAR 3,540", font=font(SANS, 34)),
            y + 10), "PAR 3,540", font=font(SANS, 34), fill=GOLD)


def scorecard(d):
    x0, x1, y0 = 56, 968, 362
    head_h, row_h, total_h = 46, 47, 58
    y1 = y0 + head_h + row_h * len(HOLES) + total_h
    d.rounded_rectangle([x0 + 6, y0 + 10, x1 + 6, y1 + 10], 22,
                        fill=(0, 0, 0, 110))
    d.rounded_rectangle([x0, y0, x1, y1], 22, fill=CREAM)
    col_hole, col_par = x0 + 118, x1 - 150
    # header band
    d.rounded_rectangle([x0, y0, x1, y0 + head_h + 22], 22, fill=INK)
    d.rectangle([x0, y0 + head_h, x1, y0 + head_h + 22], fill=CREAM)
    hf = font(SANS, 23)
    centered(d, (x0 + col_hole) / 2, y0 + 10, "HOLE", hf, GOLD, tracking=3)
    d.text((col_hole + 34, y0 + 10), "HOLE NAME", font=hf, fill=GOLD)
    centered(d, col_par, y0 + 10, "PAR · BYTES", hf, GOLD, tracking=2)
    d.line([(col_hole, y0 + head_h), (col_hole, y1 - total_h)],
           fill=(205, 198, 172), width=2)
    d.line([(col_par - 108, y0 + head_h), (col_par - 108, y1 - total_h)],
           fill=(205, 198, 172), width=2)
    for i, (num, name, par) in enumerate(HOLES):
        ry = y0 + head_h + i * row_h
        if i % 2:
            d.rectangle([x0 + 3, ry, x1 - 3, ry + row_h],
                        fill=(238, 240, 219))
        if i:
            d.line([(x0 + 18, ry), (x1 - 18, ry)],
                   fill=(216, 210, 186), width=1)
        centered(d, (x0 + col_hole) / 2, ry + 5, str(num),
                 font(MONO, 34), INK)
        d.text((col_hole + 34, ry + 8), name, font=font(SANS, 29), fill=INK)
        centered(d, col_par, ry + 4, str(par), font(MONO, 36), (13, 96, 66))
    ty = y1 - total_h
    d.rounded_rectangle([x0, ty, x1, y1], 22, fill=INK)
    d.rectangle([x0, ty, x1, ty + 22], fill=INK)
    d.text((col_hole + 34, ty + 11), "TOTAL PAR", font=font(SANS, 30),
           fill=CREAM)
    centered(d, col_par, ty + 5, "3,540", font(MONO, 44), GOLD)
    return y1


def footer(d, y):
    centered(d, W // 2, y + 14, "Shortest program wins the hole — every byte is a stroke.",
             font(SANS, 24), (220, 240, 226))


def main():
    img = background().convert("RGBA")
    wisp_arc(img)
    d = ImageDraw.Draw(img, "RGBA")
    header(d)
    golfer_strip(d)
    bottom = scorecard(d)
    footer(d, bottom)
    img.convert("RGB").save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
