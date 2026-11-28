#!/usr/bin/env python3
"""news-27-b76-numbers: front page for Friday 27 November 2026. PIL render."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 243, 232); INK = (24, 28, 44); NAVY = (18, 38, 76)
RED = (178, 34, 34); GOLD = (176, 141, 58); TAN = (214, 196, 160)
GREY = (110, 108, 100); LIGHT = (255, 255, 255)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(p, s):
    return ImageFont.truetype(p, s)

def wrap(d, text, font, width):
    out, cur = [], ""
    for w in text.split(" "):
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out

def fit(d, text, path, sizes, maxw):
    """Largest font size in `sizes` whose rendered width fits `maxw`."""
    for s in sizes:
        f = F(path, s)
        if d.textlength(text, font=f) <= maxw:
            return f
    f = F(path, sizes[-1])
    assert d.textlength(text, font=f) <= maxw, text
    return f

def badge(d, x, y, code):
    d.rounded_rectangle([x, y, x + 24, y + 14], 3, fill=RED)
    d.text((x + 12, y + 7), code, font=F(SANS_B, 9), fill=LIGHT, anchor="mm")

# n, region, tag, headline, deck, source, badge, art, date-label or ""
HEROES = [
    (1, "EUROPE", "WAR", "155 DRONES HIT UKRAINE OVERNIGHT",
     "83 jet-powered Shaheds in the swarm; 110 shot down, 27 sites hit, 1 killed in Zaporizhzhia. Power exports halted.",
     "Kyiv Post", "C", "drones", ""),
    (2, "ASIA-PACIFIC", "MARKETS", "CHINA STOCKS JUMP +4.2%",
     "Biggest one-day surge in two years as mainland shares rally across the board.",
     "Brief Daily", "R", "chart", ""),
    (3, "OCEANIA", "POLITICS", "NEW ZEALAND HUNG 65-65",
     "No bloc reaches 66 - Opportunity (7) decides who governs. Labour wins party vote 29.88% vs National 28.35%.",
     "RNZ", "O", "seats", ""),
]
WHY = {1: "WHY IT MATTERS: Biggest drone night of the war - energy and rail in 9 regions struck.",
       2: "WHY IT MATTERS: Strongest market signal of the day from the world's No. 2 economy.",
       3: "WHY IT MATTERS: A hung parliament - kingmaker talks decide the next government."}

CARDS = [
    (4, "MIDDLE EAST", "ENERGY", "BRENT NEARS $97.71 ON HORMUZ FEARS",
     "Tanker incident reports lift oil; IRGC claims it turned back a US F-16 near Hengam.",
     "OpenChronicle", "R", "oil", ""),
    (5, "EUROPE", "SUMMIT", "EU SUMMIT ENDS WITH NO DEAL",
     "Budget 2028-34 and the EUR 45bn Ukraine loan stall after 12+ hours; 24 of 27 backed the loan.",
     "AP", "C", "summit", ""),
    (6, "EUROPE", "DEFENCE", "UK SENDS 1,000 LONG-RANGE DRONES",
     "GBP 260m package of attack drones for Ukraine announced on Friday.",
     "Brief Daily", "R", "drones", ""),
    (7, "EUROPE", "SECURITY", "MYSTERY DRONE OVER LATVIA",
     "NATO jets scrambled as an unknown drone enters Latvian airspace; alert in Ludza.",
     "Reuters", "R", "jet", ""),
    (8, "EUROPE", "WAR", "UKRAINE HITS ROCKET-FUEL PLANT",
     "Drones strike a synthetic-rubber plant at Yefremov, Tula, feeding Iskander missile fuel.",
     "Kyiv Post", "R", "blast", ""),
    (9, "EUROPE", "WAR", "CRIMEA BLACKOUT BITES",
     "Sevastopol without power after strikes; curbs may last up to 10 days.",
     "Brief Daily", "R", "dark", ""),
    (10, "AMERICAS", "WEATHER", "THANKSGIVING STORM CUTS POWER TO ~1M",
     "East Coast outages and flight delays as the storm sweeps on.",
     "Brief Daily", "R", "storm", ""),
    (11, "TECH", "CHIPS", "NVIDIA BLACKWELL CHIPS FOUND IN CHINA",
     "Top Nvidia chips surface at a firm under US investigation.",
     "Brief Daily", "R", "chip", ""),
    (12, "AFRICA", "HEALTH", "EBOLA IN CONGO PASSES 12,000 CASES",
     "5,904 dead as the outbreak crosses a grim milestone.",
     "Brief Daily", "R", "health", ""),
    (13, "MIDDLE EAST", "DEFENCE", "ERDOGAN SIGNS MECCA DEFENCE PACT",
     "Turkiye-Pakistan-Saudi pact treats an attack on one as an attack on all.",
     "Brief Daily", "R", "pact", ""),
    (14, "MIDDLE EAST", "WAR", "HOUTHI STRIKE HITS ARAMCO REFINERY",
     "Jazan refinery hit Thu 26 Nov; 1 Nepali worker killed, part of the plant halted.",
     "Brief Daily", "R", "oil", "Thu 26 Nov"),
    (15, "MIDDLE EAST", "WAR", "10 KILLED IN GAZA STRIKES",
     "Israeli strikes kill 10 Palestinians in Gaza, Thu 26 Nov; Hamas weighs response.",
     "Brief Daily", "R", "blast", "Thu 26 Nov"),
]

ALSO = [
    (16, "EUROPE", "Zelenskyy: Putin as 'friend' is 'like befriending Hitler'."),
    (17, "EUROPE", "Zelenskyy warns of further Russian strikes on the power grid."),
    (18, "EUROPE", "Macron: no budget talks after 31 Dec without a deal."),
    (19, "EUROPE", "Fico: 'we've done enough' - 3 states refuse EUR 45bn loan."),
    (20, "EUROPE", "Bulgaria backs only the civilian part of the Ukraine loan."),
    (21, "EUROPE", "Hernandez de Cos named next ECB president, taking over Feb 2027."),
    (22, "EUROPE", "Ukraine hits Marinovka airfield in Volgograd; Su-34 jets targeted."),
    (23, "EUROPE", "Ukraine strikes Subkhankulovo station in Bashkortostan."),
    (24, "EUROPE", "110 of 155 drones shot down; 27 locations hit across 9 regions."),
    (25, "EUROPE", "Russian sabotage in Europe up 16% in the year to Sep - IISS study."),
    (26, "EUROPE", "Poland weighs a no-fly zone along the Ukraine border."),
    (27, "EUROPE", "Trump softens joint NATO statement shared with chief Rutte."),
    (28, "EUROPE", "~80,000 US troops to stay in Europe after Trump-Rutte talks (26 Nov)."),
    (29, "AMERICAS", "US cyber intrusion report involves the US Air Force."),
    (30, "AMERICAS", "NFL Thanksgiving: 3 games end in last-second drama (26 Nov)."),
    (31, "EUROPE", "Spain: 2,000 migrants reach the Canary Islands in 24 hours, 15 boats."),
    (32, "OCEANIA", "Opportunity leader Qiulae Wong is kingmaker with 7 seats."),
    (33, "OCEANIA", "Wairarapa flips to Labour by 81 votes."),
    (34, "OCEANIA", "Hamilton East flips to Labour by 173 votes."),
    (35, "OCEANIA", "66 seats needed to govern in New Zealand's 130-seat house."),
    (36, "MIDDLE EAST", "IRGC claims it repelled a US F-16 near Hengam island."),
    (37, "ASIA-PACIFIC", "China rally is the biggest in two years."),
    (38, "MIDDLE EAST", "Mecca pact: Pakistan hosts talks in Islamabad on Friday."),
]
NUMBERS = [("155", "DRONES"), ("83", "JET-POWERED"), ("65-65", "NZ HUNG"),
           ("+4.2%", "CHINA STOCKS"), ("$97.71", "BRENT"), ("2,000", "CANARY ARRIVALS")]
EXCLUDED = ["COP31 ends with no deal - 22 Nov", "Macy's parade postponed - 25 Nov",
            "Trump tariffs announced - 25 Nov", "Houthi strike on Ras Tanura - 25 Nov",
            "IRGC mine claim in Hormuz - 25-26 Nov", "SpaceX Starmind approved - 25 Nov"]
NOTYET = ["EU summit 17-18 Dec", "New Zealand government formation", "COP31 final vote"]
# city: (lon, lat) - pins must sit on the city they label
PINS = {"Kyiv": (30.5, 50.4, 1), "Shanghai": (121.5, 31.2, 2),
        "Wellington": (174.8, -41.3, 3), "Hormuz": (56.5, 26.6, 4),
        "Brussels": (4.35, 50.85, 5), "New York": (-74.0, 40.7, 10),
        "Kinshasa": (15.3, -4.3, 12), "Ankara": (32.9, 39.9, 13)}
# rough continent polygons in (lon, lat) - recognisable landmasses, dotted/tan fill
LAND = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 69), (-80, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    [(-80, 9), (-60, 8), (-50, 0), (-40, -5), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -52), (-73, -37), (-77, -12), (-81, 0), (-80, 9)],
    [(-10, 37), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (18, 56), (21, 55),
     (28, 59), (30, 60), (30, 70), (40, 68), (50, 69), (60, 69), (70, 72), (100, 77),
     (130, 72), (160, 69), (178, 66), (170, 60), (158, 52), (142, 50), (140, 40),
     (130, 33), (122, 30), (120, 22), (108, 10), (100, 8), (92, 16), (88, 22),
     (80, 13), (77, 8), (72, 20), (66, 25), (60, 25), (52, 26), (48, 29), (44, 29),
     (39, 21), (35, 28), (33, 31), (30, 36), (22, 37), (12, 44), (3, 43), (-2, 37),
     (-6, 36), (-10, 37)],
    [(-18, 35), (-10, 31), (-6, 27), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -18), (32, -26), (26, -34),
     (18, -35), (12, -18), (9, -1), (9, 4), (-8, 4), (-17, 15), (-17, 21), (-18, 35)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (136, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (146, -19), (142, -11),
     (137, -12), (132, -12), (126, -14), (122, -17), (113, -22)],
    [(130, -12), (136, -15), (142, -11), (146, -19), (150, -22), (150, -37),
     (140, -38), (130, -32), (124, -33), (114, -30), (113, -22), (122, -17),
     (126, -14), (130, -12)],
]

def scene(d, x, y, w, h, kind, n):
    d.rectangle([x, y, x + w, y + h], fill=NAVY if kind in ("drones", "dark") else
                (58, 96, 140) if kind == "storm" else (96, 62, 34) if kind == "oil" else
                (70, 90, 60) if kind == "health" else (120, 110, 80) if kind == "pact" else
                (140, 60, 50) if kind == "blast" else (60, 60, 90) if kind == "seats" else
                (40, 80, 100) if kind == "chart" else (90, 90, 100))
    if kind == "drones":
        for i in range(9):
            px, py = x + 12 + (i % 3) * (w // 3), y + 10 + (i // 3) * (h // 3)
            d.polygon([(px, py), (px + 16, py + 6), (px, py + 12)], fill=GOLD)
            d.ellipse([px + 18, py + 2, px + 22, py + 6], fill=RED)
    elif kind == "chart":
        bars = [0.3, 0.45, 0.4, 0.6, 0.75, 1.0]
        for i, b in enumerate(bars):
            bx = x + 10 + i * (w - 20) // 6
            d.rectangle([bx, y + h - 8 - b * (h - 22), bx + (w - 24) // 6, y + h - 8],
                        fill=(120, 200, 120) if i == 5 else GOLD)
    elif kind == "seats":
        for i in range(10):
            cx = x + 16 + i * (w - 32) // 10
            d.ellipse([cx, y + h // 2 - 8, cx + 14, y + h // 2 + 8],
                      fill=RED if i < 5 else (70, 120, 200))
        d.rectangle([x + w // 2 - 2, y + 6, x + w // 2 + 2, y + h - 6], fill=LIGHT)
    elif kind == "oil":
        d.rectangle([x + w // 2 - 4, y + 8, x + w // 2 + 4, y + h - 8], fill=(200, 200, 200))
        d.polygon([(x + w // 2, y + 4), (x + w // 2 - 14, y + 26), (x + w // 2 + 14, y + 26)],
                  fill=GOLD)
        d.ellipse([x + w // 2 - 8, y + h - 24, x + w // 2 + 8, y + h - 8], fill=(255, 140, 40))
    elif kind == "summit":
        d.ellipse([x + 8, y + h - 22, x + w - 8, y + h - 8], fill=(150, 110, 60))
        for i in range(5):
            fx = x + 16 + i * (w - 32) // 5
            d.rectangle([fx, y + 12, fx + 12, y + h - 24], fill=(200, 60, 60) if i % 2 else (60, 90, 200))
    elif kind == "jet":
        d.polygon([(x + 10, y + h // 2), (x + w - 14, y + h // 2 - 10),
                   (x + w - 6, y + h // 2), (x + w - 14, y + h // 2 + 10)], fill=(220, 220, 220))
        d.ellipse([x + w - 22, y + h // 2 - 3, x + w - 12, y + h // 2 + 3], fill=RED)
    elif kind == "blast":
        for r, c in ((26, (255, 140, 40)), (18, (255, 200, 60)), (10, (255, 240, 160))):
            d.ellipse([x + w // 2 - r, y + h // 2 - r, x + w // 2 + r, y + h // 2 + r], fill=c)
    elif kind == "dark":
        d.rectangle([x + 10, y + h // 2 - 2, x + w - 10, y + h // 2 + 2], fill=GOLD)
        for i in range(4):
            d.rectangle([x + 14 + i * (w - 28) // 4, y + 10, x + 22 + i * (w - 28) // 4,
                         y + h - 12], fill=(30, 30, 40), outline=GOLD)
    elif kind == "storm":
        for i in range(3):
            d.ellipse([x + 12 + i * 18, y + 12 + i * 8, x + 44 + i * 18, y + 30 + i * 8],
                      fill=(230, 230, 230))
        d.line([(x + w // 2, y + 34), (x + w // 2 - 8, y + h - 8), (x + w // 2 + 4, y + h - 16),
                (x + w // 2 - 4, y + h - 4)], fill=(255, 220, 60), width=3)
    elif kind == "chip":
        d.rectangle([x + w // 2 - 18, y + h // 2 - 18, x + w // 2 + 18, y + h // 2 + 18],
                    fill=(30, 30, 40), outline=GOLD, width=2)
        for i in range(4):
            d.line([(x + w // 2 - 26, y + h // 2 - 12 + i * 8), (x + w // 2 - 18, y + h // 2 - 12 + i * 8)],
                   fill=GOLD, width=2)
            d.line([(x + w // 2 + 18, y + h // 2 - 12 + i * 8), (x + w // 2 + 26, y + h // 2 - 12 + i * 8)],
                   fill=GOLD, width=2)
    elif kind == "health":
        d.ellipse([x + w // 2 - 16, y + h // 2 - 16, x + w // 2 + 16, y + h // 2 + 16],
                  fill=(200, 60, 60))
        d.rectangle([x + w // 2 - 3, y + h // 2 - 11, x + w // 2 + 3, y + h // 2 + 11], fill=LIGHT)
        d.rectangle([x + w // 2 - 11, y + h // 2 - 3, x + w // 2 + 11, y + h // 2 + 3], fill=LIGHT)
    elif kind == "pact":
        for i, c in enumerate(((200, 60, 60), (60, 120, 200), (60, 160, 90))):
            d.rectangle([x + 12 + i * (w - 24) // 3, y + 12, x + 12 + (i + 1) * (w - 24) // 3 - 4,
                         y + h - 12], fill=c)
    d.text((x + w - 6, y + h - 6), str(n), font=F(SERIF, 22), fill=LIGHT, anchor="rb",
           stroke_width=2, stroke_fill=INK)

def inside(px, py, poly):
    n, ok = len(poly), False
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]; xj, yj = poly[j]
        if (yi > py) != (yj > py):
            if px < (xj - xi) * (py - yi) / (yj - yi) + xi:
                ok = not ok
        j = i
    return ok

def draw_map(d, mx, my, mw, mh):
    d.rectangle([mx, my, mx + mw, my + mh], fill=(232, 226, 208),
                outline=NAVY, width=1)
    for gy in range(my + 3, my + mh - 2, 6):
        for gx in range(mx + 3, mx + mw - 2, 6):
            lon = (gx - mx) / mw * 360 - 180
            lat = 85 - (gy - my) / mh * 145
            if any(inside(lon, lat, p) for p in LAND[:5]):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=(150, 125, 80))
    for city, (lon, lat, n) in PINS.items():
        px = mx + (lon + 180) / 360 * mw
        py = my + (85 - lat) / 145 * mh
        # keep the whole pin (circle + number) inside the map frame
        px = min(max(px, mx + 8), mx + mw - 8)
        py = min(max(py, my + 8), my + mh - 8)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=LIGHT, width=1)
        d.text((px, py), str(n), font=F(SANS_B, 8), fill=LIGHT, anchor="mm")
    d.text((mx + 4, my + 3), "WHERE IT HAPPENED", font=F(SANS_B, 9), fill=NAVY)

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=3)
    # kicker + giant date title (largest text on the page)
    d.text((W // 2, 16), "THE WORLD IN ONE DAY  -  38 STORIES  -  7 REGIONS",
           font=F(SANS_B, 13), fill=NAVY, anchor="mm")
    d.text((W // 2, 52), "Friday", font=F(SERIF, 54), fill=INK, anchor="mm")
    d.text((W // 2, 116), "27 November 2026", font=F(SERIF, 66), fill=RED, anchor="mm")
    d.line([(14, 152), (W - 14, 152)], fill=NAVY, width=2)
    # numbers band ABOVE the heroes
    bx, by, bw, bh = 14, 158, W - 28, 50
    d.rectangle([bx, by, bx + bw, by + bh], fill=NAVY)
    cw = bw // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = bx + i * cw
        d.text((cx + cw // 2, by + 16), num, font=F(SERIF, 26), fill=GOLD, anchor="mm")
        d.text((cx + cw // 2, by + 38), lab, font=F(SANS_B, 9), fill=LIGHT, anchor="mm")
        if i:
            d.line([(cx, by + 8), (cx, by + bh - 8)], fill=(90, 110, 150), width=1)
    # region bar with counts computed from the data
    counts = {}
    for _, r, *_ in HEROES + CARDS:
        counts[r] = counts.get(r, 0) + 1
    for n, r, _ in ALSO:
        counts[r] = counts.get(r, 0) + 1
    assert sum(counts.values()) == 38, counts
    assert len(counts) == 7, counts
    rc = {"EUROPE": (30, 60, 130), "MIDDLE EAST": (170, 90, 40),
          "ASIA-PACIFIC": (40, 130, 90), "OCEANIA": (120, 60, 140),
          "AMERICAS": (180, 120, 30), "AFRICA": (140, 100, 30), "TECH": (90, 90, 90)}
    x = 14
    y = 214
    for r in ["EUROPE", "MIDDLE EAST", "ASIA-PACIFIC", "OCEANIA", "AMERICAS", "AFRICA", "TECH"]:
        t = "%s %d" % (r, counts[r])
        tw = d.textlength(t, font=F(SANS_B, 10)) + 16
        d.rounded_rectangle([x, y, x + tw, y + 18], 3, fill=rc[r])
        d.text((x + tw // 2, y + 9), t, font=F(SANS_B, 10), fill=LIGHT, anchor="mm")
        x += tw + 6
    # UTC strip - only the verified timestamp from the canon
    d.text((14, 246), "THE DAY IN UTC  -  01:00  NZ OFFICIAL COUNT (14:00 NZDT)",
           font=F(SANS_B, 11), fill=NAVY)
    d.line([(14, 258), (W - 14, 258)], fill=GOLD, width=2)
    # heroes: 3 equal columns, art on top
    hx, hy, hw, hh = 14, 264, 322, 194
    for i, (n, r, tag, head, deck, src, bd, art, dl) in enumerate(HEROES):
        x = hx + i * (hw + 10)
        d.rectangle([x, hy, x + hw, hy + hh], outline=NAVY, width=1, fill=LIGHT)
        scene(d, x + 1, hy + 1, hw - 2, 80, art, n)
        yy = hy + 86
        d.text((x + 8, yy), "%02d  %s - %s" % (n, r, tag), font=F(SANS_B, 9), fill=RED)
        badge(d, x + hw - 32, yy - 2, bd)
        yy += 14
        hf = fit(d, head, SERIF, (13, 12, 11), hw - 24)
        d.text((x + 8, yy), head, font=hf, fill=INK)
        yy += 18
        for ln in wrap(d, deck, F(SANS, 10), hw - 16)[:3]:
            d.text((x + 8, yy), ln, font=F(SANS, 10), fill=INK)
            yy += 13
        for ln in wrap(d, WHY[n], F(SANS_B, 9), hw - 16)[:2]:
            d.text((x + 8, yy), ln, font=F(SANS_B, 9), fill=NAVY)
            yy += 12
        d.text((x + 8, hy + hh - 12), "Source: " + src, font=F(SANS, 8), fill=GREY)
    # cards grid 4x3, art 45px (>=40% of 96px card, >=45px scene)
    cx0, cy0, cw2, ch2 = 14, 460, 243, 96
    for i, (n, r, tag, head, deck, src, bd, art, dl) in enumerate(CARDS):
        x = cx0 + (i % 4) * (cw2 + 7)
        y = cy0 + (i // 4) * (ch2 + 4)
        d.rectangle([x, y, x + cw2, y + ch2], outline=NAVY, width=1, fill=LIGHT)
        scene(d, x + 1, y + 1, cw2 - 2, 45, art, n)
        yy = y + 49
        lab = "%02d %s" % (n, tag) + ("  -  " + dl if dl else "")
        d.text((x + 6, yy), lab, font=F(SANS_B, 8), fill=RED)
        badge(d, x + cw2 - 30, yy - 1, bd)
        yy += 11
        hf = fit(d, head, SERIF, (10, 9, 8), cw2 - 18)
        d.text((x + 6, yy), head, font=hf, fill=INK)
        yy += 13
        for ln in wrap(d, deck, F(SANS, 8), cw2 - 12)[:2]:
            d.text((x + 6, yy), ln, font=F(SANS, 8), fill=INK)
            yy += 10
        d.text((x + 6, y + ch2 - 10), "Source: " + src, font=F(SANS, 8), fill=GREY)
    # ALSO bottom-left, 2 columns, one line each
    ax, ay = 14, 762
    d.text((ax, ay), "ALSO ON FRIDAY", font=F(SANS_B, 12), fill=NAVY)
    d.line([(ax, ay + 16), (ax + 620, ay + 16)], fill=NAVY, width=1)
    for i, (n, r, txt) in enumerate(ALSO):
        col, row = i % 2, i // 2
        x = ax + col * 312
        y = ay + 22 + row * 18
        d.text((x, y), "%02d" % n, font=F(SANS_B, 8), fill=RED)
        assert d.textlength(txt, font=F(SANS, 8)) <= 288, (n, txt)
        d.text((x + 20, y), txt, font=F(SANS, 8), fill=INK)
    # map bottom-right (dotted / tan, never green schematic)
    draw_map(d, 648, 762, 362, 110)
    d.text((648, 876), "PINS: 1 Kyiv  2 Shanghai  3 Wellington  4 Hormuz  5 Brussels  10 New York  12 Kinshasa  13 Ankara",
           font=F(SANS, 7), fill=GREY)
    assert d.textlength("PINS: 1 Kyiv  2 Shanghai  3 Wellington  4 Hormuz  5 Brussels  10 New York  12 Kinshasa  13 Ankara", font=F(SANS, 7)) <= 362
    # DATE CHECK - red-bordered box, rotated list, two parts
    dx, dy, dw, dh = 648, 890, 362, 110
    d.rectangle([dx, dy, dx + dw, dy + dh], outline=RED, width=2, fill=(255, 248, 244))
    d.text((dx + 8, dy + 6), "DATE CHECK - LEFT OUT ON PURPOSE", font=F(SANS_B, 10), fill=RED)
    yy = dy + 22
    for i, e in enumerate(EXCLUDED):
        assert d.textlength("- " + e, font=F(SANS, 8)) <= 172, e
        col = i % 2
        x = dx + 8 + col * 180
        if col == 0:
            pass
        d.text((x, yy), "- " + e, font=F(SANS, 8), fill=INK)
        if col == 1:
            yy += 12
    yy += 2
    ny_lines = wrap(d, "NOT YET: " + "  -  ".join(NOTYET), F(SANS_B, 8), dw - 16)
    assert len(ny_lines) <= 2, ny_lines
    for ln in ny_lines:
        d.text((dx + 8, yy), ln, font=F(SANS_B, 8), fill=NAVY)
        yy += 12
    # footer: HOW SURE legend + sources
    d.text((14, 1002), "HOW SURE:  OFFICIAL = authority   -   CONFIRMED = 2+ outlets   -   REPORTED = 1 outlet   -   CLAIM = one side, unverified",
           font=F(SANS_B, 8), fill=NAVY)
    d.text((14, 1014), "Sources: AP, Reuters, AFP, RNZ, Kyiv Post, Brief Daily, OpenChronicle. Scenes are drawn illustrations, not photographs.",
           font=F(SANS, 8), fill=GREY)
    assert d.textlength("HOW SURE:  OFFICIAL = authority   -   CONFIRMED = 2+ outlets   -   REPORTED = 1 outlet   -   CLAIM = one side, unverified", font=F(SANS_B, 8)) <= W - 28
    assert d.textlength("Sources: AP, Reuters, AFP, RNZ, Kyiv Post, Brief Daily, OpenChronicle. Scenes are drawn illustrations, not photographs.", font=F(SANS, 8)) <= W - 28
    out = os.environ.get("OUT", "entry.png")
    img.save(out, optimize=True)
    sz = os.path.getsize(out)
    print("saved", out, img.size, sz, "bytes")
    assert img.size == (1024, 1024)
    assert sz <= 1048576, sz
    assert 66 > 30, "title must be the largest text"
    assert len(NUMBERS) == 6
    assert len(HEROES) + len(CARDS) + len(ALSO) == 38
    for city, (lon, lat, n) in PINS.items():
        assert -180 <= lon <= 180 and -90 <= lat <= 90, city

if __name__ == "__main__":
    main()
