#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Written from scratch for the make.fun news-image-20261128 bounty.
Every shape and line of text is drawn here with PIL primitives; no photo,
no downloaded artwork, no network. Run: python3 draw.py  ->  entry.png
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
RED = (180, 35, 24)
TEAL = (14, 107, 107)
OCHRE = (176, 118, 20)
SLATE = (61, 90, 128)
LIGHT = (233, 226, 210)
GREY = (90, 90, 90)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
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


def para(draw, x, y, text, fnt, color, max_w, leading):
    """Draw wrapped paragraph; returns y after the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def chip(draw, x, y, label, bg, fg=(255, 255, 255)):
    """Small coloured tag; returns width used."""
    fnt = font(SANS_B, 17)
    w = int(draw.textlength(label, font=fnt)) + 20
    draw.rounded_rectangle([x, y, x + w, y + 26], radius=4, fill=bg)
    draw.text((x + 10, y + 4), label, font=fnt, fill=fg)
    return w


def hline(draw, x0, x1, y, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def burst(draw, cx, cy, r_out, r_in, points, color):
    """Starburst polygon (explosion) centred at cx, cy."""
    pts = []
    for i in range(points * 2):
        ang = math.pi * i / points - math.pi / 2
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=color)


def school_scene(draw, x, y, w, h):
    """Flat illustration: mountains, a schoolhouse, an explosion burst.

    Everything stays inside the (x, y, w, h) box: roof apex and burst
    never cross the top edge, so nothing collides with the headline above.
    """
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 235))
    # sun, top right corner
    draw.ellipse([x + w - 66, y + 14, x + w - 18, y + 62], fill=(240, 190, 60))
    # mountains
    draw.polygon([(x, y + h), (x + 110, y + 60), (x + 230, y + h)], fill=(120, 140, 130))
    draw.polygon([(x + 170, y + h), (x + 300, y + 40), (x + 430, y + h)], fill=(96, 118, 110))
    # ground
    draw.rectangle([x, y + h - 46, x + w, y + h], fill=(168, 148, 110))
    # school building: roof apex sits just inside the scene top
    bx, by, bw, bh = x + 60, y + h - 146, 220, 146
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(196, 120, 70))
    draw.polygon([(bx - 12, by), (bx + bw / 2, by - 42), (bx + bw + 12, by)],
                 fill=(140, 60, 40))
    for i in range(3):
        wx = bx + 24 + i * 68
        draw.rectangle([wx, by + 26, wx + 40, by + 62], fill=(250, 244, 220))
        draw.line([(wx + 20, by + 26), (wx + 20, by + 62)], fill=INK, width=2)
    draw.rectangle([bx + bw / 2 - 20, by + 86, bx + bw / 2 + 20, by + bh],
                   fill=(90, 50, 30))
    # explosion burst to the right of the roof, fully inside the scene
    ex, ey = x + 300, y + 95
    burst(draw, ex, ey, 58, 26, 12, (240, 120, 20))
    burst(draw, ex, ey, 38, 18, 10, (250, 200, 40))
    burst(draw, ex, ey, 19, 10, 8, (255, 240, 160))
    # smoke puffs around the burst, inside the scene
    for sx, sy, sr in [(ex - 62, ey - 44, 18), (ex + 58, ey - 48, 20),
                       (ex + 80, ey - 4, 14), (ex - 76, ey + 8, 12)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 120, 120))
    # caption bar
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=INK)
    draw.text((x + 10, y + h - 28), "ASADABAD, KUNAR PROVINCE",
              font=font(SANS_B, 15), fill=(255, 255, 255))


def ballot_box(draw, x, y, s, box_color, lid_color):
    """Ballot box with a paper slip going in."""
    bw, bh = int(s * 1.5), s
    draw.rectangle([x, y + int(s * 0.25), x + bw, y + bh], fill=box_color)
    draw.polygon([(x - 8, y + int(s * 0.25)), (x + bw / 2, y - 6),
                  (x + bw + 8, y + int(s * 0.25))], fill=lid_color)
    draw.rectangle([x + bw / 2 - 14, y + 2, x + bw / 2 + 14, y + 8], fill=INK)
    draw.rectangle([x + bw - 26, y - 34, x + bw + 6, y + 6], fill=(255, 255, 255))
    draw.line([(x + bw - 26, y - 34), (x + bw + 6, y + 6)], fill=INK, width=2)
    draw.line([(x + bw - 26, y + 6), (x + bw + 6, y - 34)], fill=INK, width=2)
    # check mark on the box
    cx, cy = x + bw / 2, y + int(s * 0.62)
    draw.line([(cx - 18, cy), (cx - 4, cy + 14), (cx + 20, cy - 16)],
              fill=(255, 255, 255), width=6)


def drone(draw, x, y, s):
    """Quadcopter drone silhouette."""
    arm = int(s * 0.42)
    cx, cy = x + s // 2, y + s // 2
    draw.line([(cx - arm, cy - arm), (cx + arm, cy + arm)], fill=INK, width=5)
    draw.line([(cx - arm, cy + arm), (cx + arm, cy - arm)], fill=INK, width=5)
    draw.ellipse([cx - 14, cy - 12, cx + 14, cy + 12], fill=INK)
    for px, py in [(cx - arm, cy - arm), (cx + arm, cy - arm),
                   (cx - arm, cy + arm), (cx + arm, cy + arm)]:
        draw.ellipse([px - 13, py - 5, px + 13, py + 5], fill=(90, 90, 90))


def columns(draw, x, y, w, h, color):
    """Little parliament / temple front."""
    draw.polygon([(x, y + 26), (x + w / 2, y), (x + w, y + 26)], fill=color)
    draw.rectangle([x, y + 26, x + w, y + 34], fill=color)
    for i in range(4):
        cx = x + 16 + i * ((w - 32) / 3)
        draw.rectangle([cx - 6, y + 34, cx + 6, y + h - 12], fill=color)
    draw.rectangle([x, y + h - 12, x + w, y + h], fill=color)


def clinic_cross(draw, x, y, s, color):
    draw.rectangle([x + s // 3, y, x + 2 * s // 3, y + s], fill=color)
    draw.rectangle([x, y + s // 3, x + s, y + 2 * s // 3], fill=color)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- outer frame ----
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)

    # ---- masthead ----
    d.rectangle([16, 16, W - 17, 148], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 62)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=(255, 255, 255))
    d.rectangle([120, 108, W - 121, 111], fill=RED)
    sub = "SATURDAY  •  28 NOVEMBER 2026  •  SIX STORIES THAT SHAPED THE DAY"
    sf = font(SANS_B, 21)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 118), sub, font=sf, fill=(255, 214, 90))

    # ---- lead story: Afghanistan ----
    ly = 156
    chip(d, 32, ly, "AFGHANISTAN  •  DISASTER", RED)
    d.text((32, ly + 34), "Blast beside school kills 10",
           font=font(SERIF_B, 40), fill=INK)
    school_scene(d, 32, ly + 92, 470, 190)
    lead_body = ("An explosives depot beside a middle school in Asadabad, "
                 "Kunar, blew up on Saturday. Ten people were killed and "
                 "about 110 wounded — most of them children.")
    end_y = para(d, 526, ly + 92, lead_body, font(SANS, 22), INK, 440, 30)
    d.text((526, end_y + 6),
           "Officials blame carelessness at the depot.",
           font=font(SANS_B, 20), fill=RED)
    hline(d, 32, W - 32, ly + 276, INK, 2)

    # ---- row 2: three stories ----
    ry = 444
    cols = [
        ("TAIWAN  •  VOTE", SLATE, "Taiwan votes as",
         "China sends warplanes",
         "Local elections in 22 cities and counties. The opposition holds "
         "Taipei and New Taipei; the ruling party gains seats.", "ballot"),
        ("UKRAINE  •  WAR", TEAL, "Russia says it downed",
         "1,246 drones overnight",
         "A record overnight claim as winter sets in; nine killed across "
         "Ukraine. Kyiv offers a Black Sea ceasefire for food exports.", "drone"),
        ("SPAIN  •  VOTE", OCHRE, "Spain votes Sunday in",
         "a snap election",
         "Polls put the People's Party ahead of PM Sánchez's Socialists, "
         "with Vox third. Eight years of Sánchez rule are on the line.", "ballot"),
    ]
    col_w = 312
    for i, (tag, color, h1, h2, body, art) in enumerate(cols):
        x = 32 + i * (col_w + 16)
        chip(d, x, ry, tag, color)
        ax, ay = x + 8, ry + 38
        if art == "ballot":
            ballot_box(d, ax, ay + 26, 56, color, INK)
        else:
            drone(d, ax, ay + 8, 84)
        d.text((x, ry + 132), h1, font=font(SANS_B, 24), fill=INK)
        d.text((x, ry + 162), h2, font=font(SANS_B, 24), fill=INK)
        para(d, x, ry + 198, body, font(SANS, 17), INK, col_w - 8, 23)
        if i < 2:
            d.line([(x + col_w + 8, ry), (x + col_w + 8, ry + 330)],
                   fill=(180, 175, 160), width=1)
    hline(d, 32, W - 32, ry + 298, INK, 2)

    # ---- row 3: two stories ----
    ry3 = 754
    # Australia (left column)
    chip(d, 32, ry3, "AUSTRALIA  •  POLITICS", NAVY)
    columns(d, 32 + 8, ry3 + 40, 92, 62, NAVY)
    d.text((140, ry3 + 40), "Labor loses Victoria", font=font(SANS_B, 26), fill=INK)
    d.text((140, ry3 + 72), "after 12 years", font=font(SANS_B, 26), fill=INK)
    para(d, 32, ry3 + 108,
         "Jess Wilson will become the state's first woman to win the "
         "premiership at an election. Premier Ben Carroll conceded — "
         "and lost his own seat.",
         font(SANS, 18), INK, 460, 24)
    d.line([(512, ry3), (512, ry3 + 168)], fill=(180, 175, 160), width=1)
    # Gaza (right column)
    chip(d, 536, ry3, "GAZA  •  AID UNDER FIRE", TEAL)
    clinic_cross(d, 544, ry3 + 44, 54, TEAL)
    d.text((616, ry3 + 40), "Israeli strike kills", font=font(SANS_B, 26), fill=INK)
    d.text((616, ry3 + 72), "two MSF guards", font=font(SANS_B, 26), fill=INK)
    para(d, 536, ry3 + 108,
         "Two staff of Médecins Sans Frontières were killed outside its "
         "Gaza City clinic. The Israeli military confirmed the strike.",
         font(SANS, 18), INK, 456, 24)
    hline(d, 32, W - 32, ry3 + 184, INK, 2)

    # ---- footer: also today (one line) ----
    fy = ry3 + 196
    d.text((32, fy), "ALSO TODAY:", font=font(SANS_B, 16), fill=RED)
    footer = ("Myanmar wedding strike ~20 dead  •  US ship disabled off Oman  •  "
              "Houthi missile downed over Riyadh")
    ff = font(SANS, 15)
    assert d.textlength(footer, font=ff) <= 820, "footer too long"
    d.text((156, fy), footer, font=ff, fill=GREY)

    return img


if __name__ == "__main__":
    build().save("entry.png")
    print("saved entry.png")
