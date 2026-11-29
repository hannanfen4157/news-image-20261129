#!/usr/bin/env python3
"""Draw the front page for Sunday 29 November 2026.

One 1024x1024 image summing up the day's world news: a masthead naming
the day, a lead story (Los Angeles earthquake) and four more stories,
each with a short headline, a one-line summary and a simple drawn panel
(shapes and text only, no external images).
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 24, 30)
NAVY = (18, 38, 66)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
GREY = (90, 88, 80)
LIGHT = (232, 226, 212)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 150], fill=NAVY)
d.text((512, 18), "THE WORLD IN ONE DAY", font=font(SERIF, 52),
       fill=(255, 255, 255), anchor="ma")
d.text((512, 88), "SUNDAY 29 NOVEMBER 2026", font=font(SANSB, 40),
       fill=GOLD, anchor="ma")

# ---------------------------------------------------------------- lead story
# Lead: Los Angeles earthquake, magnitude 5.0.
d.text((24, 168), "LEAD STORY  •  UNITED STATES", font=font(SANSB, 19),
       fill=RED)
d.text((24, 196), "Los Angeles shaken by",
       font=font(SERIF, 40), fill=INK)
d.text((24, 240), "magnitude 5.0 quake",
       font=font(SERIF, 40), fill=INK)
y = text_block(d, 24, 296,
               "A 5.0 earthquake struck off Manhattan Beach at 9:30 a.m. "
               "on Saturday, rattling LAX and shaking homes across the city.",
               font(SANS, 20), INK, 520, 27)
y = text_block(d, 24, y + 8,
               "More than 40 aftershocks followed, the largest 4.5. "
               "No major damage or injuries were reported.",
               font(SANS, 20), GREY, 520, 27)
d.text((24, 440), "Sources: CNN, U.S. Geological Survey",
       font=font(SANS, 15), fill=GREY)

# Lead picture panel: skyline, cracked ground, seismograph trace, big "M 5.0".
px0, py0, px1, py1 = 576, 168, 1000, 448
d.rectangle([px0, py0, px1, py1], fill=(214, 228, 240))
d.rectangle([px0, py0, px1, py1], outline=INK, width=3)
# sky
d.rectangle([px0, py0, px1, 300], fill=(158, 196, 224))
# sun
d.ellipse([920, 190, 972, 242], fill=(255, 214, 90))
# skyline
for bx, bw, bh in [(590, 46, 90), (644, 34, 130), (686, 52, 70),
                   (746, 38, 110), (792, 44, 80), (844, 36, 120),
                   (888, 40, 88), (936, 44, 100)]:
    d.rectangle([bx, 300 - bh, bx + bw, 300], fill=(70, 90, 118))
# ground with a crack
d.rectangle([px0, 300, px1, py1], fill=(96, 84, 66))
crack = [(700, 300), (712, 330), (694, 360), (716, 390), (700, 420),
         (712, 448)]
d.line(crack, fill=(30, 22, 14), width=5)
# seismograph trace across the sky
trace = [(576, 250), (620, 250), (640, 210), (660, 290), (680, 225),
         (700, 275), (720, 250), (760, 250), (780, 200), (800, 300),
         (820, 230), (840, 270), (860, 250), (1000, 250)]
d.line(trace, fill=RED, width=4)
# magnitude badge
d.ellipse([590, 350, 694, 446], fill=RED)
d.text((642, 382), "M 5.0", font=font(SANSB, 28), fill=(255, 255, 255),
       anchor="mm")
d.text((700, 388), "9:30 AM", font=font(SANSB, 26), fill=(255, 255, 255))
d.text((700, 416), "MANHATTAN BEACH", font=font(SANS, 18),
       fill=(255, 255, 255))

rule(d, 24, 462, 1000, INK, 2)

# ---------------------------------------------------------------- four panels
PANELS = [
    # (tag, headline, summary, source, kind)
    ("MIDDLE EAST", "Tanker burns after mine strike",
     "Iran's navy says a tanker hit a mine east of the Strait of Hormuz "
     "and caught fire; two others turned back. Unverified.",
     "Press TV / Al Jazeera", "tanker"),
    ("ISRAEL", "Netanyahu offers to let rival lead first",
     "Facing ouster, Netanyahu offers a unity deal with Eisenkot going "
     "first as PM. The two meet in Herzliya on Sunday.",
     "Reuters / CNN", "talks"),
    ("AUSTRALIA", "Labor's 12-year rule ends in Victoria",
     "Sunday's count confirms a Coalition landslide. Premier Carroll "
     "lost his own seat; the Greens may be the opposition.",
     "ABC News", "ballot"),
    ("SPORT", "Spain v Italy in today's Davis Cup final",
     "Alcaraz fired Spain past Britain 2-0 on Saturday. Italy, the "
     "holders, await in Bologna on Sunday.",
     "Reuters / ATP", "tennis"),
]

GRID = [(24, 478), (524, 478), (24, 716), (524, 716)]
PW, PH = 476, 222

for (tag, head, summ, src, kind), (x0, y0) in zip(PANELS, GRID):
    x1, y1 = x0 + PW, y0 + PH
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    # picture strip at the top of the panel
    ix0, iy0, ix1, iy1 = x0 + 8, y0 + 8, x1 - 8, y0 + 96
    if kind == "tanker":
        d.rectangle([ix0, iy0, ix1, iy1], fill=(30, 70, 110))
        d.rectangle([ix0, iy0, ix1, iy0 + 34], fill=(240, 170, 60))
        # hull and flames
        d.polygon([(ix0 + 120, iy0 + 52), (ix0 + 330, iy0 + 52),
                   (ix0 + 300, iy0 + 80), (ix0 + 150, iy0 + 80)],
                  fill=(40, 40, 44))
        for fx, fh in [(190, 34), (230, 46), (272, 30)]:
            d.polygon([(ix0 + fx, iy0 + 52), (ix0 + fx + 14, iy0 + 52 - fh),
                       (ix0 + fx + 28, iy0 + 52)], fill=(230, 90, 20))
        d.text((ix0 + 14, iy0 + 58), "HORMUZ", font=font(SANSB, 22),
               fill=(255, 255, 255))
    elif kind == "talks":
        d.rectangle([ix0, iy0, ix1, iy1], fill=(18, 38, 66))
        # two podiums, two figures
        for cx in (ix0 + 130, ix0 + 330):
            d.ellipse([cx - 26, iy0 + 14, cx + 26, iy0 + 66], fill=(232, 226, 212))
            d.rectangle([cx - 34, iy0 + 62, cx + 34, iy1 - 6], fill=(120, 40, 40))
        d.text((ix0 + 218, iy0 + 34), "SUNDAY", font=font(SANSB, 22),
               fill=GOLD, anchor="mm")
        d.text((ix0 + 218, iy0 + 62), "TALKS", font=font(SANSB, 22),
               fill=(255, 255, 255), anchor="mm")
    elif kind == "ballot":
        d.rectangle([ix0, iy0, ix1, iy1], fill=(232, 226, 212))
        # ballot box
        d.rectangle([ix0 + 30, iy0 + 40, ix0 + 130, iy1 - 8], fill=(120, 40, 40))
        d.rectangle([ix0 + 22, iy0 + 30, ix0 + 138, iy0 + 42], fill=(90, 28, 28))
        d.line([(ix0 + 60, iy0 + 8), (ix0 + 100, iy0 + 34)], fill=(255, 255, 255),
               width=6)
        # bar chart: Coalition 50, Greens 6, Labor 3
        bars = [("COALITION 50", 150, (18, 38, 66)),
                ("GREENS 6", 40, (20, 140, 60)),
                ("LABOR 3", 24, (178, 34, 34))]
        bx = ix0 + 170
        by = iy0 + 18
        for label, bw, col in bars:
            d.rectangle([bx, by, bx + bw, by + 14], fill=col)
            d.text((bx + bw + 8, by - 2), label, font=font(SANSB, 14), fill=INK)
            by += 24
    else:  # tennis
        d.rectangle([ix0, iy0, ix1, iy1], fill=(34, 120, 60))
        d.rectangle([ix0, iy0, ix1, iy1], outline=(255, 255, 255), width=2)
        d.line([(ix0 + 230, iy0), (ix0 + 230, iy1)], fill=(255, 255, 255),
               width=3)
        d.ellipse([ix0 + 205, iy0 + 30, ix0 + 255, iy0 + 80], fill=(210, 230, 60))
        d.arc([ix0 + 205, iy0 + 30, ix0 + 255, iy0 + 80], 300, 60,
              fill=(255, 255, 255), width=3)
        d.text((ix0 + 20, iy0 + 30), "SPAIN", font=font(SANSB, 26),
               fill=(255, 255, 255))
        d.text((ix0 + 330, iy0 + 30), "ITALY", font=font(SANSB, 26),
               fill=(255, 255, 255))
        d.text((ix0 + 20, iy0 + 60), "v", font=font(SANSB, 22),
               fill=GOLD)
    # text under the picture strip
    tx = x0 + 12
    ty = y0 + 104
    d.text((tx, ty), tag, font=font(SANSB, 15), fill=RED)
    ty = text_block(d, tx, ty + 20, head, font(SERIF, 21), INK, PW - 24, 25)
    ty = text_block(d, tx, ty + 2, summ, font(SANS, 15), GREY, PW - 24, 19)
    d.text((tx, y1 - 20), "Source: " + src, font=font(SANS, 13), fill=GREY)

# ---------------------------------------------------------------- footer
rule(d, 24, 958, 1000, INK, 2)
d.text((512, 970), "All five stories happened or were first reported on "
       "Sunday 29 November 2026.",
       font=font(SANS, 16), fill=GREY, anchor="ma")
d.text((512, 992), "THE WORLD IN ONE DAY  •  SUNDAY 29 NOVEMBER 2026",
       font=font(SANSB, 15), fill=INK, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
