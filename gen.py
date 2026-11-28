#!/usr/bin/env python3
"""The Friday World — one-page newspaper image of Friday 27 November 2026.

Draws 40 verified stories (superskie formula: verification badges, numbers
strip, UTC timeline, world map with region legend, DATE CHECK box) at
1024x1024 with PIL. Deterministic: no randomness, no timestamps.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (17, 17, 17)
NAVY = (20, 50, 79)
RED = (163, 22, 33)
GOLD = (146, 96, 0)
GREY = (90, 90, 90)
LINE = (201, 194, 176)
SEA = (214, 228, 238)
LAND = (232, 222, 196)

FDIR = "/usr/share/fonts/truetype"
SERIF_B = os.path.join(FDIR, "dejavu/DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FDIR, "dejavu/DejaVuSerif.ttf")
SANS = os.path.join(FDIR, "dejavu/DejaVuSans.ttf")
SANS_B = os.path.join(FDIR, "dejavu/DejaVuSans-Bold.ttf")
LSERIF_B = os.path.join(FDIR, "liberation/LiberationSerif-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


REGION_COLORS = {
    "EUROPE": (31, 78, 121),
    "MIDDLE EAST": (139, 26, 26),
    "ASIA": (26, 107, 79),
    "AFRICA": (178, 106, 0),
    "N. AMERICA": (59, 59, 143),
    "S. AMERICA": (122, 59, 143),
    "OCEANIA": (14, 122, 122),
    "SPORT": (68, 68, 68),
    "SPACE": (11, 61, 102),
}

# (region, headline, source)
STORIES = [
    ("EUROPE", "EU summit fails on \u20ac45bn Ukraine loan", "AP"),
    ("EUROPE", "Russia fires 155 drones; 110 downed, 1 killed", "KYIV POST"),
    ("EUROPE", "Estonia warns of air threat; NATO jets scramble", "KYIV POST"),
    ("EUROPE", "Ukraine downs jet drone with laser \u2014 a first", "AJP"),
    ("EUROPE", "Ukraine hits Tula plant; 20 tanks hit at refinery", "KYIV IND."),
    ("EUROPE", "N. Korea halts KN-23 missile deliveries to Russia", "REUTERS"),
    ("EUROPE", "Zaporizhzhia plant suffers 28th blackout", "IAEA"),
    ("EUROPE", "ECB backs de Cos to succeed Lagarde", "BBG"),
    ("EUROPE", "Germany adds 9,000 jobless; 3.025m out of work", "NRB"),
    ("EUROPE", "Spain ends campaign; S\u00e1nchez v Feij\u00f3o, vote Sun", "OPEN CHRON."),
    ("EUROPE", "Russian sabotage in Europe up 16%, IISS finds", "REUTERS"),
    ("MIDDLE EAST", "Tanker hits mine off Oman; Hormuz tensions spike", "REUTERS"),
    ("MIDDLE EAST", "US disables ship Pacific Archer; 158 turned back", "CENTCOM"),
    ("MIDDLE EAST", "IRGC vows action \u2018from air and sea\u2019 on blockade", "AL ARABIYA"),
    ("MIDDLE EAST", "Houthis hit Aramco Jazan refinery; 1 killed", "ANI"),
    ("MIDDLE EAST", "Gaza strikes kill 10, incl. Hamas official", "REUTERS"),
    ("MIDDLE EAST", "Hamas chief\u2019s son survives dawn airstrike", "REUTERS"),
    ("MIDDLE EAST", "Erdogan approves Mecca defence pact", "WIRE"),
    ("MIDDLE EAST", "Kuwait summons Iran envoy over drone attack", "WIRE"),
    ("ASIA", "China backs market; Star 50 soars 13.8%", "BBG"),
    ("ASIA", "Nvidia halts AI server shipments to SE Asia", "FT"),
    ("ASIA", "Tokyo core inflation hits year\u2019s fastest pace", "BBG"),
    ("ASIA", "China probes Shanghai chief Chen Jining for graft", "NRB"),
    ("ASIA", "China unveils 5-year defence-education plan", "AJP"),
    ("ASIA", "Pakistan cuts petrol to Rs313, diesel to Rs346", "OGRA"),
    ("ASIA", "Taiwan votes in local polls in test for Lai", "AJP"),
    ("AFRICA", "Congo Ebola passes 12,000 cases; 5,904 dead", "AP"),
    ("AFRICA", "Cairo tanker fire kills 31, injures 21", "AP"),
    ("AFRICA", "Sudan: RSF attacks kill civilians in Darfur", "WIRE"),
    ("AFRICA", "Guinea-Bissau junta delays civilian rule to 2028", "WIRE"),
    ("N. AMERICA", "Wall Street rallies: S&P +1.6%, Nasdaq +2.3%", "WIRE"),
    ("N. AMERICA", "Thanksgiving storms cut power to ~1m homes", "AP"),
    ("N. AMERICA", "US Army fields first Dark Eagle hypersonic battery", "AJP"),
    ("N. AMERICA", "Trump welcomes Putin at Florida G20", "AJP"),
    ("S. AMERICA", "Brazil names Trabuco finance chief; real +4.7%", "REUTERS"),
    ("S. AMERICA", "Venezuela weighs lifting bans on opposition", "OPEN CHRON."),
    ("OCEANIA", "NZ final count: coalition 65 of 130, one short", "REUTERS"),
    ("SPORT", "Davis Cup: Musetti fires Italy into 4th final", "ATP"),
    ("SPORT", "NFL: Bills 13\u201310 Chiefs; Eagles 39\u201338 Cowboys", "WIRE"),
    ("SPACE", "China readies Pakistan\u2019s first Tiangong flight", "NRB"),
]

NUMBERS = [
    ("40", "STORIES"),
    ("9", "REGIONS"),
    ("\u20ac45BN", "LOAN STALLED"),
    ("155", "DRONES AT UKRAINE"),
    ("12,021", "EBOLA CASES"),
    ("$95.44", "BRENT CRUDE"),
]

TIMELINE = [
    ("01:20", "Bills beat Chiefs 13\u201310 in Thanksgiving nightcap"),
    ("02:00", "NZ count: coalition one seat short of majority"),
    ("03:00", "Russia fires 155 drones at Ukraine overnight"),
    ("07:00", "Houthi strike hits Aramco\u2019s Jazan refinery"),
    ("10:00", "EU summit ends after 12+ hours \u2014 no deal"),
    ("12:00", "ECB backs de Cos to succeed Lagarde"),
    ("14:30", "Wall Street opens; AI stocks rally on Black Friday"),
    ("17:00", "Brazil names Trabuco; real jumps 4.7%"),
]

REGION_COUNTS = [
    ("EUROPE", 11), ("MIDDLE EAST", 8), ("ASIA", 7), ("AFRICA", 4),
    ("N. AMERICA", 4), ("S. AMERICA", 2), ("OCEANIA", 1),
    ("SPORT", 2), ("SPACE", 1),
]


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


def draw_summit_scene(d, x, y, w, h):
    """Drawn lead scene: EU summit table, flags, NO DEAL stamp."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 226, 205), outline=INK, width=2)
    # wall + floor
    d.rectangle([x + 2, y + 2, x + w - 2, y + int(h * 0.52)], fill=(196, 205, 214))
    d.rectangle([x + 2, y + int(h * 0.52), x + w - 2, y + h - 2], fill=(148, 116, 78))
    # EU flag banner on the wall
    fx, fy, fw, fh = x + w // 2 - 70, y + 12, 140, 44
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=(0, 51, 153), outline=INK, width=1)
    for k in range(12):
        import math
        ang = 2 * math.pi * k / 12
        cx = fx + fw // 2 + int(24 * math.cos(ang))
        cy = fy + fh // 2 + int(13 * math.sin(ang))
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 204, 0))
    # long table
    ty = y + int(h * 0.62)
    d.rectangle([x + 30, ty, x + w - 30, ty + 16], fill=(96, 62, 32), outline=INK, width=1)
    d.rectangle([x + 44, ty + 16, x + 54, y + h - 14], fill=(70, 44, 22))
    d.rectangle([x + w - 54, ty + 16, x + w - 44, y + h - 14], fill=(70, 44, 22))
    # small flags along the table
    for i in range(6):
        fx2 = x + 70 + i * 52
        d.line([fx2, ty - 26, fx2, ty], fill=INK, width=2)
        col = [(0, 51, 153), (200, 16, 46), (0, 122, 61), (255, 204, 0),
               (0, 51, 153), (200, 16, 46)][i]
        d.rectangle([fx2, ty - 26, fx2 + 34, ty - 10], fill=col, outline=INK, width=1)
    # paper on the table with a red NO DEAL stamp
    px, py = x + w // 2 - 62, ty - 4
    d.rectangle([px, py, px + 124, py + 34], fill=(255, 255, 255),
                outline=INK, width=1)
    d.line([px + 10, py + 10, px + 114, py + 10], fill=GREY, width=1)
    d.line([px + 10, py + 18, px + 100, py + 18], fill=GREY, width=1)
    d.line([px + 10, py + 26, px + 90, py + 26], fill=GREY, width=1)
    stamp = font(SANS_B, 15)
    d.rectangle([px + 18, py + 4, px + 106, py + 30], outline=RED, width=2)
    d.text((px + 62, py + 17), "NO DEAL", font=stamp, fill=RED, anchor="mm")
    # caption
    d.text((x + w // 2, y + h - 8),
           "EU LEADERS LEAVE BRUSSELS WITHOUT A DEAL \u2014 AP",
           font=font(SANS_B, 11), fill=INK, anchor="mb")


def draw_map(d, x, y, w, h):
    """Schematic world map with region dots."""
    d.rectangle([x, y, x + w, y + h], fill=SEA, outline=INK, width=2)
    # rough continent blobs (x, y within the box), shifted below the title
    def blob(points, fill=LAND):
        d.polygon([(x + px, y + py + 14) for px, py in points], fill=fill,
                  outline=NAVY, width=1)
    blob([(18, 22), (52, 12), (86, 18), (104, 34), (96, 52), (70, 66),
          (48, 58), (24, 46)])                       # N America
    blob([(96, 76), (122, 70), (140, 86), (128, 112), (108, 104)])  # S America
    blob([(196, 22), (222, 14), (240, 24), (232, 40), (206, 38)])   # Europe
    blob([(196, 48), (228, 44), (248, 58), (240, 92), (216, 100),
          (198, 74)])                                 # Africa
    blob([(244, 16), (300, 10), (352, 18), (372, 38), (340, 58),
          (296, 52), (258, 44)])                       # Asia
    blob([(330, 92), (356, 88), (368, 100), (344, 110)])             # Oceania
    dots = {"N. AMERICA": (62, 52), "S. AMERICA": (118, 104),
            "EUROPE": (216, 42), "AFRICA": (222, 84), "ASIA": (306, 48),
            "OCEANIA": (348, 112), "MIDDLE EAST": (252, 60),
            "SPORT": (150, 44), "SPACE": (330, 38)}
    counts = dict(REGION_COUNTS)
    for region, (dx, dy) in dots.items():
        r = 3 + counts[region] // 2
        d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r],
                  fill=RED, outline=(255, 255, 255), width=1)
    d.text((x + 8, y + 8), "WORLD MAP \u2014 STORIES BY REGION",
           font=font(SANS_B, 11), fill=NAVY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2, 46), "THE FRIDAY WORLD", font=font(LSERIF_B, 62),
           fill=INK, anchor="mm")
    d.line([16, 82, W - 16, 82], fill=INK, width=2)
    d.text((W // 2, 96),
           "FRIDAY 27 NOVEMBER 2026  \u00b7  40 STORIES FROM 9 REGIONS  \u00b7  ONE DAY, ONE PAGE",
           font=font(SANS_B, 13), fill=NAVY, anchor="mm")
    d.line([16, 106, W - 16, 106], fill=INK, width=1)

    # ---- numbers strip ----
    strip_y, strip_h = 114, 46
    d.rectangle([16, strip_y, W - 16, strip_y + strip_h], fill=NAVY)
    cw = (W - 32) / len(NUMBERS)
    for i, (num, label) in enumerate(NUMBERS):
        cx = 16 + cw * i + cw / 2
        d.text((cx, strip_y + 14), num, font=font(SANS_B, 17),
               fill=(255, 255, 255), anchor="mm")
        d.text((cx, strip_y + 33), label, font=font(SANS_B, 10),
               fill=(200, 210, 225), anchor="mm")
        if i:
            d.line([16 + cw * i, strip_y + 6, 16 + cw * i,
                    strip_y + strip_h - 6], fill=(120, 140, 165), width=1)

    # ---- lead block ----
    lead_y, lead_h = 168, 158
    lx, lw = 16, 540
    d.text((lx, lead_y + 4), "BRUSSELS \u00b7 THE TOP STORY",
           font=font(SANS_B, 13), fill=RED)
    head = font(SERIF_B, 37)
    lines = wrap("EU SUMMIT FAILS ON \u20ac45BN UKRAINE LOAN", head, lw, d)
    yy = lead_y + 26
    for ln in lines:
        d.text((lx, yy), ln, font=head, fill=INK)
        yy += 40
    summ = font(SANS, 14)
    body = ("After 12+ hours of talks, EU leaders leave Brussels with no deal "
            "on the 2028\u201334 budget or the \u20ac45bn loan. "
            "24 of 27 backed it; three held out. Next try: Dec 17\u201318.")
    yy += 4
    for ln in wrap(body, summ, lw, d):
        d.text((lx, yy), ln, font=summ, fill=(40, 40, 40))
        yy += 18
    draw_summit_scene(d, 572, lead_y, W - 16 - 572, lead_h)
    d.line([16, lead_y + lead_h + 8, W - 16, lead_y + lead_h + 8],
           fill=INK, width=1)

    # ---- story grid: 5 cols x 8 rows ----
    gx, gy = 16, 344
    cols, rows = 5, 8
    cell_w = (W - 32 - (cols - 1) * 8) // cols
    cell_h = 56
    tag_f = font(SANS_B, 9)
    head_f = font(SERIF_B, 12)
    idx = 0
    for r in range(rows):
        for c in range(cols):
            if idx >= len(STORIES):
                break
            region, headline, src = STORIES[idx]
            cx = gx + c * (cell_w + 8)
            cy = gy + r * cell_h
            col = REGION_COLORS[region]
            d.text((cx, cy), region, font=tag_f, fill=col)
            tw = d.textlength(region, font=tag_f)
            d.text((cx + tw + 4, cy), "\u2713 " + src,
                   font=font(SANS_B, 9), fill=(0, 110, 40))
            hlines = wrap(headline, head_f, cell_w, d)[:2]
            yy = cy + 13
            for ln in hlines:
                d.text((cx, yy), ln, font=head_f, fill=INK)
                yy += 14
            idx += 1
    grid_bottom = gy + rows * cell_h

    # ---- map + timeline ----
    my = grid_bottom + 10
    mh = 132
    d.line([16, my - 4, W - 16, my - 4], fill=INK, width=1)
    draw_map(d, 16, my, 400, mh)
    # legend under the map is inside the box; counts as dots sized by count
    tx = 432
    d.text((tx, my + 2), "THE DAY IN UTC", font=font(SANS_B, 13), fill=NAVY)
    tf = font(SANS, 12)
    tbf = font(SANS_B, 12)
    yy = my + 22
    for t, ev in TIMELINE:
        d.text((tx, yy), t, font=tbf, fill=RED)
        d.text((tx + 52, yy), ev, font=tf, fill=INK)
        yy += 14
    # region legend line under map
    ly = my + mh + 6
    lx2 = 16
    leg = font(SANS_B, 10)
    for region, n in REGION_COUNTS:
        s = f"{region} {n}"
        d.text((lx2, ly), s, font=leg, fill=REGION_COLORS[region])
        lx2 += d.textlength(s, font=leg) + 14

    # ---- date check + footer ----
    dy = ly + 18
    d.rectangle([16, dy, W - 16, dy + 44], outline=RED, width=2)
    d.text((W // 2, dy + 11), "\u2713 DATE CHECK",
           font=font(SANS_B, 12), fill=RED, anchor="mm")
    d.text((W // 2, dy + 30),
           "Every story above happened or was first reported on Friday 27 November 2026.",
           font=font(SANS, 11), fill=INK, anchor="mm")
    d.text((W // 2, H - 12),
           "THE FRIDAY WORLD \u00b7 27 NOV 2026 \u00b7 make.fun / news-image-20261127 \u00b7 VERIFIED: AP \u00b7 REUTERS \u00b7 AFP \u00b7 BLOOMBERG \u00b7 FT \u00b7 UEFA \u00b7 ATP \u00b7 CENTCOM \u00b7 ECB \u00b7 OGRA \u00b7 IAEA",
           font=font(SANS_B, 9), fill=GREY, anchor="mb")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
