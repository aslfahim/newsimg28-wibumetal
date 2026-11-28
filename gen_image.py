#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261128 (@wibumetal).

Design: MAGAZINE COVER + INDEX. A bold magazine-cover lead (huge masthead,
hero cover line for the day's lead story, an "ALSO INSIDE" cover-line strip)
over a numbered index grid of all 40 CORE stories from 28 November 2026,
grouped visually by region colour. Deterministic: fixed fonts, fixed text,
no timestamps, no randomness — two runs produce byte-identical PNG output.

Renderer only — the grader never runs this file. main.py (stdlib only)
copies the pre-rendered entry.png to the output directory.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (246, 241, 231)
INK = (20, 20, 20)
RED = (176, 30, 36)
GREY = (110, 105, 95)
RULE = (20, 20, 20)
LIGHT_RULE = (190, 183, 170)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# Region colours (dot + tag colour).
REGIONS = {
    "ASIA": (168, 44, 34),
    "MIDDLE EAST": (196, 110, 20),
    "EUROPE": (38, 84, 150),
    "AFRICA": (46, 125, 70),
    "N. AMERICA": (112, 62, 150),
    "S. AMERICA": (18, 130, 128),
    "OCEANIA": (24, 96, 120),
    "GLOBAL": (105, 105, 105),
}

# (number, headline, region) — all 40 CORE stories, 28 November 2026.
STORIES = [
    (1, "Blast beside Afghan school kills 7 students, injures ~100", "ASIA"),
    (2, "Russia claims record 1,246 drones shot down", "EUROPE"),
    (3, "Houthi cruise missile aimed at Riyadh intercepted", "MIDDLE EAST"),
    (4, "Israeli strike kills two MSF staff outside Gaza clinic", "MIDDLE EAST"),
    (5, "Labor loses Victoria after 12 years in landslide", "OCEANIA"),
    (6, "Taiwan votes in local polls and nuclear referendum", "ASIA"),
    (7, "Spain votes Sunday in snap election, right ahead", "EUROPE"),
    (8, "Germany passes record \u20ac556bn budget for 2027", "EUROPE"),
    (9, "Kenyan cult leader convicted over 123 more deaths", "AFRICA"),
    (10, "Peru Air Force helicopter crash kills eight", "S. AMERICA"),
    (11, "Myanmar airstrike on village school kills at least 30", "ASIA"),
    (12, "US disables ship breaching Iran blockade in Gulf", "MIDDLE EAST"),
    (13, "EU budget talks collapse; \u20ac45bn Ukraine loan hangs", "EUROPE"),
    (14, "Senegal reclaim AFCON title as CAS overturns ruling", "AFRICA"),
    (15, "DR Congo Ebola outbreak passes 12,000 cases", "AFRICA"),
    (16, "Argentina bans central bank printing money for govt", "S. AMERICA"),
    (17, "Tribunal rejects Argentina bid to halt Falklands oil", "S. AMERICA"),
    (18, "Lula picks banker Trabuco as finance minister", "S. AMERICA"),
    (19, "El Ni\u00f1o rains flood cities in Peru and Ecuador", "S. AMERICA"),
    (20, "Canada court largely upholds Quebec symbols ban", "N. AMERICA"),
    (21, "Trump calls pre-election GDP figures \u201cfake\u201d", "N. AMERICA"),
    (22, "Black Friday online sales to top $13bn in US", "N. AMERICA"),
    (23, "US trade deficit widens as AI buildout lifts imports", "N. AMERICA"),
    (24, "Macy\u2019s 100th parade marches \u2014 a day late", "N. AMERICA"),
    (25, "Stocks post best week in over a year; Nvidia surges", "GLOBAL"),
    (26, "BepiColombo reaches Mercury orbit despite glitch", "GLOBAL"),
    (27, "WHO: measles deaths at historic low \u2014 but returning", "GLOBAL"),
    (28, "UN warns hunger will deepen in 16 countries", "GLOBAL"),
    (29, "North Korean hackers launder $6.3bn crypto haul", "ASIA"),
    (30, "Hackers breach US Air Force Cloud One platform", "N. AMERICA"),
    (31, "Iranian-made drone killed two Italians in Kuwait", "MIDDLE EAST"),
    (32, "Saudi-led strikes hit Sanaa; 11 killed in Taiz", "MIDDLE EAST"),
    (33, "South Sudan voter registration closes", "AFRICA"),
    (34, "First generic HIV prevention injections reach Zambia", "AFRICA"),
    (35, "Guinea-Bissau junta delays elections to 2028", "AFRICA"),
    (36, "IS attack kills at least 13 guards in Niger", "AFRICA"),
    (37, "Cairo ring-road tanker fire kills 31", "AFRICA"),
    (38, "NZ final count leaves coalition one seat short", "OCEANIA"),
    (39, "Australia drops Nathan Lyon; NZ name pace attack", "OCEANIA"),
    (40, "Italy reach fourth straight Davis Cup final", "EUROPE"),
]

# Cover-line teasers for the "ALSO INSIDE" strip (story no., short line).
COVER_LINES = [
    (2, "1,246 drones down"),
    (3, "Missile at Riyadh"),
    (5, "Victoria flips"),
    (6, "Taiwan votes"),
    (25, "Best week for stocks"),
]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by measured pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin
    right = W - mx

    # ---- MASTHEAD -------------------------------------------------------
    f_mast = font(SERIF_B, 104)
    d.text((mx - 4, 6), "WORLD", font=f_mast, fill=INK)
    # Right-hand date block, aligned to the masthead.
    f_date_b = font(SANS_B, 27)
    f_date = font(SANS, 21)
    f_sub = font(SANS_B, 14)
    d.text((668, 22), "SATURDAY", font=f_date_b, fill=INK)
    d.text((668, 54), "28 NOVEMBER 2026", font=f_date_b, fill=RED)
    d.text((668, 90), "40 STORIES  \u00b7  8 REGIONS", font=f_sub, fill=GREY)
    d.text((668, 112), "ALL DATED 28 NOV 2026", font=f_sub, fill=GREY)
    d.rectangle([mx, 146, right, 150], fill=RED)
    d.rectangle([mx, 153, right, 154], fill=RULE)

    # ---- HERO: the day's lead story ------------------------------------
    f_kick = font(SANS_B, 15)
    d.text((mx, 170), "THE DAY\u2019S LEAD  \u00b7  AFGHANISTAN", font=f_kick, fill=RED)
    f_hero = font(SERIF_B, 45)
    hero_lines = wrap(d, "Blast beside Afghan school kills seven students, injures ~100",
                      f_hero, right - mx)
    y = 194
    for line in hero_lines:
        d.text((mx, y), line, font=f_hero, fill=INK)
        y += 52
    f_deck = font(SANS, 17)
    deck = ("Explosion at a mining-explosives depot in Asadabad, Kunar \u2014 "
            "the day\u2019s deadliest single incident.")
    deck_lines = wrap(d, deck, f_deck, right - mx)
    y += 2
    for line in deck_lines:
        d.text((mx, y), line, font=f_deck, fill=(60, 58, 52))
        y += 23

    # ---- ALSO INSIDE strip ----------------------------------------------
    strip_y = 336
    d.rectangle([mx, strip_y, right, strip_y + 30], fill=INK)
    f_also = font(SANS_B, 13)
    d.text((mx + 10, strip_y + 8), "ALSO INSIDE", font=f_also, fill=(246, 241, 231))
    f_tease = font(SANS, 13)
    x = mx + 128
    for num, line in COVER_LINES:
        label = "%02d  %s" % (num, line)
        w = int(d.textlength(label, font=f_tease))
        if x + w > right - 8:
            break
        d.text((x, strip_y + 8), label, font=f_tease, fill=(246, 241, 231))
        x += w + 26
        if num != COVER_LINES[-1][0]:
            d.text((x - 18, strip_y + 8), "|", font=f_tease, fill=(150, 145, 135))

    # ---- INDEX header ----------------------------------------------------
    f_idx = font(SANS_B, 15)
    d.text((mx, 382), "THE INDEX \u2014 ALL 40 STORIES", font=f_idx, fill=INK)
    f_idx_r = font(SANS, 13)
    tail = "EVERY STORY DATED 28 NOVEMBER 2026"
    d.text((right - d.textlength(tail, font=f_idx_r), 384), tail,
           font=f_idx_r, fill=GREY)
    d.rectangle([mx, 404, right, 405], fill=RULE)

    # ---- INDEX grid: 4 columns x 10 rows --------------------------------
    cols, rows = 4, 10
    grid_x0, grid_y0 = mx, 418
    grid_w = right - mx
    cell_w = grid_w // cols
    cell_h = 55
    f_head = font(SANS, 12)
    f_head_b = font(SANS_B, 12)
    f_tag = font(SANS_B, 9)
    f_num = font(SANS_B, 12)

    for i, (num, headline, region) in enumerate(STORIES):
        col, row = i % cols, i // cols
        cx = grid_x0 + col * cell_w
        cy = grid_y0 + row * cell_h
        # Number badge: red square, white number.
        d.rectangle([cx, cy + 1, cx + 21, cy + 22], fill=RED)
        num_s = str(num)
        d.text((cx + 11 - d.textlength(num_s, font=f_num) / 2, cy + 5),
               num_s, font=f_num, fill=(255, 255, 255))
        # Headline, wrapped to at most 2 lines. Measure with the bold font:
        # line 0 renders bold, and bold is wider than regular, so measuring
        # with regular would let line 0 overflow its cell.
        tx = cx + 27
        tw = cell_w - 27 - 8
        lines = wrap(d, headline, f_head_b, tw)[:2]
        ly = cy + 1
        for li, line in enumerate(lines):
            d.text((tx, ly), line,
                   font=f_head_b if li == 0 else f_head, fill=INK)
            ly += 15
        # Region tag under the headline.
        d.text((tx, cy + 33), region, font=f_tag, fill=REGIONS[region])
        # Row separator (light) between rows, column separator.
        if row < rows - 1:
            d.line([cx, cy + cell_h - 6, cx + cell_w - 10, cy + cell_h - 6],
                   fill=LIGHT_RULE)
        if col < cols - 1:
            d.line([cx + cell_w - 5, cy + 2, cx + cell_w - 5, cy + cell_h - 10],
                   fill=LIGHT_RULE)

    # ---- FOOTER: region legend + sources --------------------------------
    foot_y = 982
    d.rectangle([mx, foot_y, right, foot_y + 1], fill=RULE)
    f_leg = font(SANS_B, 10)
    x = mx
    for region, colour in REGIONS.items():
        d.ellipse([x, foot_y + 12, x + 9, foot_y + 21], fill=colour)
        d.text((x + 13, foot_y + 10), region, font=f_leg, fill=INK)
        x += 13 + int(d.textlength(region, font=f_leg)) + 12
    f_src = font(SANS, 11)
    src = "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 WHO \u00b7 ESA \u00b7 Adobe"
    d.text((right - d.textlength(src, font=f_src), foot_y + 10), src,
           font=f_src, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png %dx%d" % img.size)


if __name__ == "__main__":
    main()
