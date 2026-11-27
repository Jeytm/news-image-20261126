#!/usr/bin/env python3
"""Draw the news poster for Thursday, 26 November 2026.

'The World in One Day' — a one-day world-news front page, drawn entirely
with Pillow primitives (no photos, no downloaded assets). Every story on it
happened, or was first reported, on 26 November 2026, corroborated across
two or more news sources (Reuters, Al Jazeera, USTR, AP and others).

Output: entry.png beside this file, 1024x1024, target 300-450 KB.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1024, 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    n = max(1, y1 - y0)
    for i in range(n):
        t = i / n
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def flame(draw, cx, cy, s, cols):
    """A stylised flame: layered teardrops."""
    for k, col in enumerate(cols):
        sc = s * (1 - 0.22 * k)
        pts = []
        for a in range(0, 361, 12):
            r = sc * (1 + 0.35 * math.sin(math.radians(a * 2)))
            px = cx + r * math.sin(math.radians(a)) * 0.62
            py = cy + r * math.cos(math.radians(a)) * 0.9 - sc * 0.35
            pts.append((px, py))
        draw.polygon(pts, fill=col)


def smoke(draw, cx, cy, s, col):
    for dx, dy, r in [(-0.5, 0, 0.42), (0, -0.55, 0.55), (0.5, -1.0, 0.48),
                      (-0.1, -1.5, 0.5), (0.35, -1.9, 0.42)]:
        draw.ellipse([cx + dx * s - r * s, cy + dy * s - r * s,
                      cx + dx * s + r * s, cy + dy * s + r * s], fill=col)


def cloud(draw, x, y, s, col):
    for dx, dy, r in [(0, 0, 0.55), (0.55, 0.08, 0.45), (-0.55, 0.1, 0.42),
                      (0.2, -0.28, 0.4), (-0.25, -0.22, 0.36)]:
        draw.ellipse([x + dx * s - r * s, y + dy * s - r * s,
                      x + dx * s + r * s, y + dy * s + r * s], fill=col)


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), (247, 241, 227))
d = ImageDraw.Draw(img, "RGBA")

# paper: warm vertical gradient + faint horizontal fibre lines
vgrad(d, (0, 0, W, H), (250, 244, 230), (238, 228, 205))
rnd = random.Random(26112026)
for _ in range(2600):
    x, y = rnd.randint(0, W - 1), rnd.randint(0, H - 1)
    a = rnd.randint(6, 26)
    d.point((x, y), fill=(120, 100, 60, a))

# ---------------------------------------------------------------- masthead
NAVY = (18, 35, 61)
GOLD = (201, 162, 39)
CREAM = (247, 241, 227)
d.rectangle([0, 0, W, 150], fill=NAVY)
d.rectangle([0, 150, W, 154], fill=GOLD)
d.rectangle([0, 146, W, 148], fill=(120, 90, 20))
# faint stars / dots across the masthead
for _ in range(90):
    x, y = rnd.randint(8, W - 8), rnd.randint(8, 142)
    d.ellipse([x, y, x + 2, y + 2], fill=(255, 255, 255, rnd.randint(18, 60)))
# small globe emblem, left
gx, gy, gr = 78, 75, 44
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(46, 111, 160))
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=3)
for k in range(1, 4):
    d.arc([gx - gr, gy - gr + k * 14, gx + gr, gy + gr - k * 14],
          0, 360, fill=(180, 215, 235, 160), width=2)
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=(20, 60, 100), width=2)
d.polygon([(gx - 18, gy - 6), (gx - 2, gy - 22), (gx + 8, gy - 2),
           (gx + 20, gy - 12), (gx + 14, gy + 14), (gx - 6, gy + 20),
           (gx - 22, gy + 8)], fill=(96, 168, 92))
d.polygon([(gx + 24, gy + 18), (gx + 34, gy + 8), (gx + 36, gy + 22),
           (gx + 26, gy + 30)], fill=(96, 168, 92))

f_title = font(SERIF, 56)
f_date = font(SANSB, 30)
d.text((140, 26), "THE WORLD IN ONE DAY", font=f_title, fill=CREAM)
d.text((142, 96), "THURSDAY,  26  NOVEMBER  2026", font=f_date, fill=GOLD)
d.text((W - 252, 101), "ONE DAY  •  ONE WORLD", font=font(SANSB, 14),
       fill=(170, 190, 215))

# ---------------------------------------------------------------- ticker
d.rectangle([0, 154, W, 182], fill=(179, 38, 30))
d.text((18, 158), "TODAY  IN  BRIEF", font=font(SANSB, 19), fill=(255, 255, 255))
d.text((212, 160),
       "US tariffs on 14 economies  •  Tankers mined in Hormuz  •  Kyiv struck  •  Cairo fire kills 31",
       font=font(SANS, 17), fill=(255, 236, 220))

# ---------------------------------------------------------------- lead story
LX, LY, LW, LH = 16, 194, W - 32, 236
d.rounded_rectangle([LX + 4, LY + 5, LX + LW, LY + LH + 4], radius=10,
                    fill=(0, 0, 0, 60))
d.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=10, fill=(255, 253, 246),
                    outline=(200, 180, 140), width=2)
d.rectangle([LX, LY, LX + LW, LY + 34], fill=(18, 35, 61))
d.text((LX + 16, LY + 6), "LEAD STORY  —  TRADE WAR", font=font(SANSB, 18),
       fill=GOLD)
d.text((LX + LW - 300, LY + 6), "WASHINGTON  •  26 NOV", font=font(SANSB, 16),
       fill=(170, 190, 215))

# lead illustration: globe + tariff bars, left half
ix, iy, iw, ih = LX + 14, LY + 46, 330, 176
vgrad(d, (ix, iy, ix + iw, iy + ih), (28, 68, 110), (14, 40, 74))
d.rectangle([ix, iy, ix + iw, iy + ih], outline=(201, 162, 39), width=2)
# globe
cx, cy, r = ix + 82, iy + 92, 62
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(52, 128, 178))
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(220, 235, 245), width=2)
for k in range(1, 4):
    d.arc([cx - r, cy - r + k * 20, cx + r, cy + r - k * 20], 0, 360,
          fill=(190, 222, 240, 170), width=2)
d.line([cx - r, cy, cx + r, cy], fill=(190, 222, 240, 170), width=2)
d.polygon([(cx - 30, cy - 14), (cx - 6, cy - 34), (cx + 12, cy - 10),
           (cx + 30, cy - 20), (cx + 22, cy + 12), (cx - 10, cy + 26),
           (cx - 34, cy + 10)], fill=(104, 176, 100))
d.polygon([(cx + 34, cy + 26), (cx + 48, cy + 14), (cx + 50, cy + 32),
           (cx + 38, cy + 42)], fill=(104, 176, 100))
# tariff bars
bars = [("VIETNAM", 35, (179, 38, 30)), ("INDIA", 25, (201, 120, 30)),
        ("CHINA", 20, (201, 162, 39)), ("EU • JAPAN", 15, (90, 140, 180))]
bx = ix + 160
for name, val, col in bars:
    by = iy + 22 + bars.index((name, val, col)) * 40
    bw = int(val / 35 * 110)
    d.rectangle([bx, by, bx + bw, by + 20], fill=col)
    d.text((bx, by - 1), "", font=font(SANSB, 10), fill=(255, 255, 255))
    d.text((bx + bw + 6, by + 2), f"{val}%", font=font(SANSB, 15),
           fill=(255, 255, 255))
    d.text((bx, by + 21), name, font=font(SANS, 10), fill=(200, 215, 235))
d.text((bx, iy + 4), "PROPOSED RATE, %", font=font(SANSB, 11),
       fill=(200, 215, 235))

# lead text, right half
tx = LX + 372
f_lead = font(SERIF, 40)
for i, line in enumerate(["U.S. PROPOSES", "SWEEPING NEW TARIFFS"]):
    d.text((tx, LY + 48 + i * 46), line, font=f_lead, fill=(18, 35, 61))
d.rectangle([tx, LY + 146, tx + 120, LY + 150], fill=(179, 38, 30))
deck = ("14 economies targeted over excess factory capacity. China up to 20%, "
        "Vietnam 35%, India 25% — proposed, not yet in force. Public hearing 25 January.")
f_deck = font(SANS, 20)
y = LY + 160
for line in wrap(deck, f_deck, LW - 372 - 24, d):
    d.text((tx, y), line, font=f_deck, fill=(40, 40, 40))
    y += 26

# ---------------------------------------------------------------- story grid
stories = [
    ("STRAIT OF HORMUZ", "TWO TANKERS HIT BY MINES",
     "Blasts and fire near Khasab; a supertanker ablaze.",
     "hormuz", (14, 40, 74)),
    ("KYIV, UKRAINE", "MISSILES HIT KYIV MALL",
     "7 wounded in a shopping-centre strike; 113 drones overnight; 3 killed in Kharkiv.",
     "kyiv", (74, 32, 52)),
    ("CAIRO, EGYPT", "TANKER FIRE KILLS 31",
     "Fuel tanker overturns on the Ring Road, Giza; 27 vehicles charred.",
     "cairo", (120, 44, 20)),
    ("GAZA", "STRIKES KILL 8 IN GAZA",
     "Deir al-Balah hit for a third straight night despite a year-old ceasefire.",
     "gaza", (90, 70, 30)),
    ("NEW YORK, USA", "MACY'S PARADE POSTPONED",
     "First delay in 100 years; ~900,000 lose power, 2,000+ flights delayed.",
     "macys", (30, 60, 90)),
    ("BOGOR, INDONESIA", "FLOODED GOLD MINE KILLS 13",
     "Illegal mine floods after heavy rain; more missing 100 m underground.",
     "bogor", (24, 80, 44)),
]
GX, GY = 16, 442
CW, CH, GAP = 318, 196, 9
f_kick = font(SANSB, 14)
f_head = font(SANSB, 21)
f_body = font(SANS, 16)


def draw_scene(kind, x, y, w, h):
    """Small drawn scene for a story panel."""
    if kind == "hormuz":
        vgrad(d, (x, y, x + w, y + h), (58, 96, 140), (16, 42, 78))
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(10, 30, 60))
        for wx in range(x, x + w, 26):
            d.arc([wx, y + h - 34, wx + 26, y + h - 14], 200, 340,
                  fill=(140, 180, 220), width=2)
        # tanker
        d.rectangle([x + 60, y + h - 62, x + 240, y + h - 30], fill=(40, 44, 52))
        d.rectangle([x + 205, y + h - 88, x + 235, y + h - 60], fill=(60, 64, 74))
        d.rectangle([x + 70, y + h - 70, x + 200, y + h - 62], fill=(120, 60, 40))
        flame(d, x + 110, y + h - 34, 24, [(255, 120, 20), (255, 180, 40),
                                            (255, 230, 120)])
        smoke(d, x + 110, y + 44, 13, (60, 60, 66, 200))
        # mine
        d.ellipse([x + 258, y + h - 44, x + 282, y + h - 20], fill=(30, 30, 34))
        for ang in range(0, 360, 45):
            px = x + 270 + int(15 * math.cos(math.radians(ang)))
            py = y + h - 32 + int(15 * math.sin(math.radians(ang)))
            d.line([x + 270, y + h - 32, px, py], fill=(30, 30, 34), width=3)
    elif kind == "kyiv":
        vgrad(d, (x, y, x + w, y + h), (150, 90, 90), (60, 40, 60))
        for bx, bh, bw in [(0, 52, 46), (52, 78, 40), (98, 60, 52),
                           (156, 88, 44), (206, 58, 46), (258, 72, 60)]:
            d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(38, 28, 40))
            for wy in range(y + h - bh + 8, y + h - 6, 14):
                d.rectangle([x + bx + 8, wy, x + bx + 16, wy + 7],
                            fill=(255, 210, 110, 220))
        flame(d, x + 120, y + h - 40, 20, [(255, 120, 20), (255, 180, 40),
                                            (255, 230, 120)])
        smoke(d, x + 120, y + 46, 12, (50, 44, 50, 210))
        smoke(d, x + 230, y + 48, 11, (50, 44, 50, 180))
    elif kind == "cairo":
        vgrad(d, (x, y, x + w, y + h), (220, 150, 80), (140, 70, 30))
        d.rectangle([x, y + h - 30, x + w, y + h], fill=(60, 52, 48))
        d.line([x, y + h - 18, x + w, y + h - 18], fill=(240, 220, 160), width=3)
        # overturned tanker, resting on the road
        d.rounded_rectangle([x + 90, y + h - 62, x + 250, y + h - 30], radius=14,
                            fill=(150, 150, 155))
        d.rounded_rectangle([x + 96, y + h - 57, x + 244, y + h - 35], radius=10,
                            fill=(180, 182, 188))
        d.rectangle([x + 56, y + h - 52, x + 92, y + h - 30], fill=(179, 38, 30))
        d.ellipse([x + 108, y + h - 30, x + 126, y + h - 14], fill=(30, 30, 30))
        d.ellipse([x + 216, y + h - 30, x + 234, y + h - 14], fill=(30, 30, 30))
        flame(d, x + 150, y + h - 32, 26, [(255, 120, 20), (255, 180, 40),
                                            (255, 230, 120)])
        smoke(d, x + 150, y + 48, 13, (52, 48, 48, 210))
        d.ellipse([x + 260, y + h - 26, x + 300, y + h - 6], fill=(30, 30, 30))
    elif kind == "gaza":
        vgrad(d, (x, y, x + w, y + h), (190, 160, 110), (120, 88, 60))
        for bx, bh, bw in [(0, 60, 54), (60, 84, 48), (114, 66, 56),
                           (176, 92, 50), (232, 58, 56), (292, 74, 26)]:
            d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(96, 78, 58))
            for wy in range(y + h - bh + 8, y + h - 6, 14):
                d.rectangle([x + bx + 8, wy, x + bx + 16, wy + 7],
                            fill=(255, 210, 110, 200))
        flame(d, x + 200, y + h - 44, 16, [(255, 120, 20), (255, 180, 40),
                                            (255, 230, 120)])
        smoke(d, x + 200, y + 44, 12, (70, 60, 50, 210))
        smoke(d, x + 90, y + 46, 11, (70, 60, 50, 180))
        d.ellipse([x + 260, y + 12, x + 292, y + 44], fill=(255, 220, 150))
    elif kind == "macys":
        vgrad(d, (x, y, x + w, y + h), (70, 90, 120), (36, 50, 76))
        cloud(d, x + 62, y + 14, 22, (52, 62, 82))
        cloud(d, x + 250, y + 12, 24, (44, 54, 74))
        for rx in range(x + 10, x + w, 18):
            d.line([rx, y + 44, rx - 5, y + 62], fill=(160, 180, 210), width=2)
        # balloon, kept inside the strip
        d.ellipse([x + 132, y + 14, x + 190, y + 50], fill=(201, 60, 60))
        d.ellipse([x + 132, y + 14, x + 190, y + 50], outline=(140, 30, 30),
                  width=2)
        d.line([x + 161, y + 50, x + 161, y + 66], fill=(220, 220, 220), width=2)
        d.rectangle([x + 140, y + 62, x + 182, y + 72], fill=(201, 162, 39))
    elif kind == "bogor":
        vgrad(d, (x, y, x + w, y + h), (90, 140, 90), (40, 80, 50))
        d.polygon([(x, y + h), (x + 110, y + 30), (x + 220, y + h)],
                  fill=(52, 110, 62))
        d.polygon([(x + 130, y + h), (x + 250, y + 44), (x + w, y + h)],
                  fill=(40, 96, 54))
        # mine entrance
        d.pieslice([x + 128, y + h - 74, x + 196, y + h - 6], 180, 360,
                   fill=(20, 16, 14))
        d.arc([x + 128, y + h - 74, x + 196, y + h - 6], 180, 360,
              fill=(201, 162, 39), width=3)
        for rx in range(x + 8, x + w, 20):
            d.line([rx, y + 8, rx - 5, y + 30], fill=(180, 200, 220), width=2)
        d.ellipse([x + 226, y + h - 46, x + 244, y + h - 28], fill=(255, 230, 120))
        d.ellipse([x + 226, y + h - 46, x + 244, y + h - 28],
                  outline=(201, 162, 39), width=2)


for idx, (kick, head, body, kind, accent) in enumerate(stories):
    col, row = idx % 3, idx // 3
    px = GX + col * (CW + GAP)
    py = GY + row * (CH + GAP)
    d.rounded_rectangle([px + 3, py + 4, px + CW, py + CH + 3], radius=8,
                        fill=(0, 0, 0, 55))
    d.rounded_rectangle([px, py, px + CW, py + CH], radius=8,
                        fill=(255, 253, 246), outline=(200, 180, 140), width=2)
    # scene strip
    draw_scene(kind, px + 2, py + 2, CW - 4, 74)
    d.rectangle([px + 2, py + 76, px + CW - 2, py + 78], fill=accent)
    d.text((px + 12, py + 84), kick, font=f_kick, fill=accent)
    y = py + 104
    for line in wrap(head, f_head, CW - 24, d):
        d.text((px + 12, y), line, font=f_head, fill=(18, 35, 61))
        y += 25
    for line in wrap(body, f_body, CW - 24, d):
        d.text((px + 12, y), line, font=f_body, fill=(52, 52, 52))
        y += 20

# ---------------------------------------------------------------- also today
AX, AY = 16, 858
d.rectangle([AX, AY, W - 16, AY + 30], fill=(18, 35, 61))
d.text((AX + 14, AY + 5), "ALSO TODAY", font=font(SANSB, 18), fill=GOLD)
d.text((AX + 170, AY + 7), "—  the rest of the world's day  —",
       font=font(SANS, 15), fill=(170, 190, 215))
also = [
    ("ECB", "Hernández de Cos picked as next chief; Spain calls snap vote."),
    ("SPACEX", "FCC clears 1 million satellites for orbital data centres."),
    ("NVIDIA", "Partners told to pause shipments to Southeast Asia."),
    ("UNITED KINGDOM", "Net migration falls to 77,000 — lowest since 1997."),
    ("GUINEA-BISSAU", "Military delays elections to 2028; transition extended."),
    ("KUWAIT", "Iranian drone attack kills two Italian technicians."),
]
f_ahead = font(SANSB, 15)
f_abody = font(SANS, 14)
for i, (h, b) in enumerate(also):
    col, row = i % 3, i // 3
    ax = AX + col * (CW + GAP)
    ay = AY + 38 + row * 44
    d.rounded_rectangle([ax, ay, ax + CW, ay + 40], radius=6,
                        fill=(255, 253, 246), outline=(200, 180, 140), width=1)
    d.rectangle([ax, ay, ax + 5, ay + 40], fill=GOLD)
    d.text((ax + 12, ay + 4), h + " — ", font=f_ahead, fill=(179, 38, 30))
    tw = d.textlength(h + " — ", font=f_ahead)
    lines = wrap(b, f_abody, CW - 24 - tw, d)
    d.text((ax + 12 + tw, ay + 5), lines[0] if lines else "", font=f_abody,
           fill=(40, 40, 40))
    if len(lines) > 1:
        d.text((ax + 12, ay + 22), lines[1], font=f_abody, fill=(40, 40, 40))

# ---------------------------------------------------------------- footer
FY = 988
d.rectangle([16, FY - 2, W - 16, FY], fill=(201, 162, 39))
d.text((16, FY + 6),
       "Also: Mumbai marks 18 years since 26/11  •  Bank of Korea lifts rates to 3.25%  •  Bangkok blast injures 9  •  Andy Taylor dies at 65",
       font=font(SANS, 13), fill=(80, 70, 55))
d.text((16, FY + 24), "Sources: Reuters, Al Jazeera, USTR, AP — every story happened or was first reported on 26 November 2026.",
       font=font(SANS, 12), fill=(110, 100, 85))

# outer double border
d.rectangle([4, 4, W - 5, H - 5], outline=(18, 35, 61), width=3)
d.rectangle([10, 10, W - 11, H - 11], outline=(201, 162, 39), width=1)

# grain: white speckles only where the noise is above its mean, so the
# picture stays vivid and the file gains rich, non-flat texture
noise = Image.effect_noise((W, H), 14).convert("L")
img = Image.composite(Image.new("RGB", (W, H), (255, 255, 255)),
                      img, noise.point(lambda v: max(0, int((v - 128) * 0.12))))
img.save(OUT, "PNG", optimize=True)
print("saved", OUT)
