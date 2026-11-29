# render.py — draws entry.png for news-image-20261129.
#
# A one-page newspaper front page, "THE WORLD TODAY — Sunday, 29 November 2026",
# with five real stories, each verified against news reported on 29 November 2026:
#   1. Los Angeles magnitude 5.0 earthquake (USGS / CNN / The Hindu)
#   2. Saudi Arabia intercepts Houthi missiles aimed at Riyadh (Reuters)
#   3. Taiwan local elections: DPP doubles its posts; Beijing replies on Sunday (Reuters)
#   4. Honduras bus crash kills at least 9, injures 28 (Reuters)
#   5. Report: Iran used Starlink in attacks on US forces (Washington Post via Reuters)
#
# Run:  python3 render.py   (writes entry.png beside this file, 1024x1024, under 1 MiB)
# Everything is drawn with Pillow shapes and DejaVu fonts; no downloaded images.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (163, 18, 18)
GREY = (90, 86, 76)
RULE = (60, 58, 50)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hrule(d, x0, x1, y, w=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- outer double border -------------------------------------------------
d.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=2)
d.rectangle([20, 20, W - 21, H - 21], outline=RULE, width=1)

# ---- masthead ------------------------------------------------------------
d.text((W // 2, 34), "THE WORLD TODAY", font=font(SERIF_B, 84),
       fill=INK, anchor="ma")
hrule(d, 36, W - 36, 138)
d.text((W // 2, 146), "SUNDAY,  29  NOVEMBER  2026",
       font=font(SANS_B, 25), fill=RED, anchor="ma")
d.text((W // 2, 180), "Five stories from around the world  —  reported 29 November 2026",
       font=font(SERIF_I, 20), fill=GREY, anchor="ma")
hrule(d, 36, W - 36, 214, w=3)

# ---- lead story: Los Angeles earthquake ----------------------------------
LX, LW = 36, 560
y = 230
d.text((LX, y), "UNITED STATES  —  EARTHQUAKE", font=font(SANS_B, 19), fill=RED)
y += 30
y = para(d, LX, y, "Magnitude 5.0 earthquake rattles Los Angeles",
         font(SERIF_B, 44), LW, 50)
y += 8
y = para(d, LX, y,
         "The strongest tremor in the region since 2014 shakes homes and "
         "shatters glass at LAX. Over 40 aftershocks follow; no major "
         "damage is reported.",
         font(SANS, 21), LW, 29)

# lead illustration: skyline, seismograph trace, ground crack
PX, PY, PW, PH = 624, 232, 364, 236
d.rectangle([PX, PY, PX + PW, PY + PH], fill=(30, 42, 66), outline=RULE, width=2)
# buildings
for bx, bw, bh in [(0, 52, 120), (58, 44, 170), (108, 60, 100),
                   (174, 46, 150), (226, 54, 90), (286, 44, 130), (336, 28, 80)]:
    d.rectangle([PX + bx, PY + PH - bh, PX + bx + bw, PY + PH], fill=(16, 24, 40))
    for wy in range(PY + PH - bh + 12, PY + PH - 8, 22):
        for wx in range(PX + bx + 8, PX + bx + bw - 6, 16):
            d.rectangle([wx, wy, wx + 6, wy + 8], fill=(250, 210, 110))
# red seismograph zigzag across the sky
trace = [(PX + 6, PY + 62), (PX + 40, PY + 62), (PX + 55, PY + 30),
         (PX + 72, PY + 96), (PX + 88, PY + 44), (PX + 104, PY + 80),
         (PX + 122, PY + 62), (PX + 170, PY + 62), (PX + 185, PY + 26),
         (PX + 202, PY + 98), (PX + 218, PY + 48), (PX + 236, PY + 62),
         (PX + 290, PY + 62), (PX + 305, PY + 36), (PX + 322, PY + 88),
         (PX + 340, PY + 62), (PX + PW - 6, PY + 62)]
d.line(trace, fill=(230, 60, 50), width=4, joint="curve")
# cracked ground
d.line([(PX, PY + PH - 14), (PX + 120, PY + PH - 26), (PX + 210, PY + PH - 10),
        (PX + 300, PY + PH - 24), (PX + PW, PY + PH - 12)],
       fill=(230, 60, 50), width=3)
d.text((PX, PY + PH + 8),
       "The tremor struck off Manhattan Beach at 9:30 a.m.",
       font=font(SERIF_I, 16), fill=GREY)

hrule(d, 36, W - 36, 516, w=3)

# ---- four stories in a 2 x 2 grid ----------------------------------------
CELL_W = (W - 72 - 24) // 2
CELL_H = 196
GRID_Y = [532, 740]


def story(cx, cy, kicker, headline, body, draw_icon):
    d.text((cx, cy), kicker, font=font(SANS_B, 17), fill=RED)
    # icon panel
    ix, iy, iw, ih = cx, cy + 28, 148, 148
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=RULE, width=2)
    draw_icon(ix, iy, iw, ih)
    tx = ix + iw + 14
    tw = cx + CELL_W - tx
    ty = para(d, tx, iy + 2, headline, font(SERIF_B, 23), tw, 28)
    para(d, tx, ty + 4, body, font(SANS, 15), tw, 20, fill=(52, 50, 44))


def icon_missiles(ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(24, 32, 54))
    for sx, sy in [(20, 26), (60, 14), (110, 34), (132, 18), (90, 52)]:
        d.ellipse([ix + sx, iy + sy, ix + sx + 3, iy + sy + 3], fill=(255, 255, 255))
    # interceptor arcs rising to meet incoming missiles
    d.arc([ix + 4, iy + 60, ix + 110, iy + 170], 200, 330, fill=(250, 210, 110), width=4)
    d.arc([ix + 40, iy + 70, ix + 146, iy + 180], 210, 320, fill=(250, 210, 110), width=4)
    d.ellipse([ix + 96, iy + 52, ix + 112, iy + 68], fill=(230, 60, 50))  # burst
    for a in range(8):
        import math
        ang = a * 3.14159 / 4
        d.line([(ix + 104, iy + 60),
                (ix + 104 + int(22 * math.cos(ang)), iy + 60 + int(22 * math.sin(ang)))],
               fill=(255, 190, 90), width=3)
    d.polygon([(ix + 18, iy + ih - 8), (ix + 60, iy + ih - 8),
               (ix + 52, iy + ih - 40), (ix + 26, iy + ih - 40)], fill=(16, 22, 38))
    d.polygon([(ix + 88, iy + ih - 8), (ix + 130, iy + ih - 8),
               (ix + 122, iy + ih - 34), (ix + 96, iy + ih - 34)], fill=(16, 22, 38))


def icon_ballot(ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(238, 232, 214))
    # ballot box
    d.rectangle([ix + 34, iy + 66, ix + 114, iy + 128], fill=(38, 74, 120),
                outline=RULE, width=2)
    d.rectangle([ix + 56, iy + 76, ix + 92, iy + 82], fill=PAPER)
    d.text((ix + 74, iy + 92), "VOTE", font=font(SANS_B, 20), fill=(255, 255, 255),
           anchor="ma")
    # ballot paper going in, tilted
    d.polygon([(ix + 62, iy + 22), (ix + 100, iy + 14), (ix + 106, iy + 62),
               (ix + 68, iy + 70)], fill=(255, 255, 255), outline=RULE)
    d.line([(ix + 72, iy + 40), (ix + 84, iy + 52), (ix + 98, iy + 28)],
           fill=RED, width=4)
    d.ellipse([ix + 16, iy + 118, ix + 26, iy + 128], fill=RED)
    d.ellipse([ix + 122, iy + 118, ix + 132, iy + 128], fill=(38, 74, 120))


def icon_bus(ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(214, 232, 200))
    d.polygon([(ix, iy + ih), (ix, iy + 78), (ix + 60, iy + 52),
               (ix + iw, iy + 40), (ix + iw, iy + ih)], fill=(96, 140, 82))
    d.polygon([(ix, iy + ih), (ix + 44, iy + 96), (ix + 104, iy + 108),
               (ix + iw, iy + 118), (ix + iw, iy + ih)], fill=(70, 110, 60))
    # winding road
    d.line([(ix + 8, iy + ih - 6), (ix + 52, iy + 108), (ix + 96, iy + 122),
            (ix + iw - 8, iy + 128)], fill=(250, 250, 240), width=10)
    # bus
    bx, by = ix + 34, iy + 62
    d.rounded_rectangle([bx, by, bx + 82, by + 34], radius=8, fill=(230, 170, 40),
                        outline=RULE, width=2)
    for wx in range(bx + 8, bx + 76, 18):
        d.rectangle([wx, by + 6, wx + 12, by + 18], fill=(190, 225, 240))
    d.ellipse([bx + 12, by + 34, bx + 26, by + 44], fill=INK)
    d.ellipse([bx + 58, by + 34, bx + 72, by + 44], fill=INK)


def icon_satellite(ix, iy, iw, ih):
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(18, 26, 48))
    for sx, sy in [(16, 20), (44, 40), (120, 22), (96, 110), (30, 118), (130, 70)]:
        d.ellipse([ix + sx, iy + sy, ix + sx + 3, iy + sy + 3], fill=(255, 255, 255))
    # satellite body + panels
    d.rectangle([ix + 58, iy + 56, ix + 92, iy + 86], fill=(200, 205, 215),
                outline=RULE, width=2)
    d.rectangle([ix + 18, iy + 64, ix + 56, iy + 80], fill=(60, 110, 200),
                outline=RULE, width=1)
    d.rectangle([ix + 94, iy + 64, ix + 132, iy + 80], fill=(60, 110, 200),
                outline=RULE, width=1)
    # signal arcs
    for r in (18, 32, 46):
        d.arc([ix + 104 - r, iy + 104 - r, ix + 104 + r, iy + 104 + r],
              300, 60, fill=(250, 210, 110), width=3)
    d.ellipse([ix + 100, iy + 100, ix + 108, iy + 108], fill=(250, 210, 110))


story(36, GRID_Y[0], "MIDDLE EAST  —  CONFLICT",
      "Saudi defences intercept Houthi missiles aimed at Riyadh",
      "The Houthis claim strikes on King Khalid airport and energy "
      "sites; the coalition says the projectiles were destroyed.",
      icon_missiles)
story(36 + CELL_W + 24, GRID_Y[0], "TAIWAN  —  POLITICS",
      "Taiwan vote splits map; Beijing: reunification "
      "\u201ccannot be stopped\u201d",
      "The ruling DPP doubles its local posts to 10 of 22; the KMT "
      "keeps Taipei. Beijing answers on Sunday.",
      icon_ballot)
story(36, GRID_Y[1], "HONDURAS  —  TRAGEDY",
      "Bus plunges into ravine in Honduras; at least 9 dead",
      "28 more are injured after the bus hits a pickup truck on a "
      "mountain road in Comayagua.",
      icon_bus)
story(36 + CELL_W + 24, GRID_Y[1], "IRAN  —  WAR REPORT",
      "Report: Iran used Starlink to attack US forces",
      "The Washington Post says Tehran ran drones and command links "
      "on the satellite network. Musk was furious.",
      icon_satellite)

# ---- footer ----------------------------------------------------------------
hrule(d, 36, W - 36, 952, w=2)
d.text((W // 2, 962),
       "Sources: Reuters  •  CNN  •  USGS  •  The Washington Post  •  Al Jazeera",
       font=font(SANS, 17), fill=GREY, anchor="ma")
d.text((W // 2, 984),
       "All five stories reported 29 November 2026  —  THE WORLD TODAY",
       font=font(SANS_B, 15), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png")
