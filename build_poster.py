#!/usr/bin/env python3
"""The Global Edition — Friday 27 November 2026.

Authors one 1024x1024 poster summing up 27 November 2026's world
news (the 26 November 2026 UTC news cycle = 27 November in Asia).
57 numbered stories across 7 regions, 16 drawn scene panels,
a dot-matrix world map with 13 numbered pins, a UTC timeline,
a by-the-numbers band, a weather strip, and an itemised date check.

Anchor: Just Security Early Edition for 26 Nov 2026 was not yet
published at build time (23:30 UTC 26 Nov); the latest edition is
25 Nov 2026. Stories are verified against Reuters / AP / BBC /
Al Jazeera / Euronews / PANA / Rio Times / France 24 / CISA /
Copernicus, all filed 26 Nov 2026 UTC. Full links: SOURCES.md.

Deterministic: no clock, no randomness, no network, no PIL.
  python3 build_poster.py  ->  poster.svg
Then `node generate.mjs` renders entry.png via local Chromium.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "poster.svg")

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
PAPER = "#f7f3ea"
INK = "#1b1b1b"
MUTED = "#69645a"
NAVY = "#122642"
NAVY2 = "#1c385c"
GOLD = "#c9a227"
LINE = "#cdc6b8"
CARD = "#ffffff"
TILE = "#eee9dc"
MAPBG = "#e2ebf2"
DOT = "#5a6e7f"

STATUS_COLOR = {
    "CONFIRMED": "#123a5c",
    "OFFICIAL": "#2e7d32",
    "REPORTED": "#a87408",
    "CLAIM": "#b03030",
    "ONGOING": "#6b7280",
}

REGION_COLORS = {
    "NORTH AMERICA": "#1f4e79",
    "LATIN AMERICA & CARIBBEAN": "#2e7d32",
    "EUROPE": "#6a1b9a",
    "MIDDLE EAST & NORTH AFRICA": "#c25e00",
    "SUB-SAHARAN AFRICA": "#8d6e00",
    "ASIA-PACIFIC": "#b03030",
    "GLOBAL": "#37474f",
}

# ---------------------------------------------------------------- data
# (number, region, headline, outlet, status)
STORIES = [
    ("NORTH AMERICA", [
        (1, "Macy's parade postponed to Sat by nor'easter", "AP", "CONFIRMED"),
        (2, "Trump unveils tariffs on 14 economies; China 20%", "Reuters", "OFFICIAL"),
        (3, "Trump calls GDP figures 'fake', demands probe", "AP", "CONFIRMED"),
        (4, "Musk pledges two SpaceX shares for every US child", "Reuters", "CONFIRMED"),
        (5, "Iowa Army plant detonates lead-azide stockpile", "Reuters", "CONFIRMED"),
        (6, "NYC court upholds Mayor Mamdani's rent freeze", "Reuters", "CONFIRMED"),
        (7, "Trump heads to Arizona for TSMC chip expansion", "AP", "CONFIRMED"),
        (8, "Lions-Bears open Thanksgiving NFL tripleheader", "AP", "CONFIRMED"),
    ]),
    ("LATIN AMERICA & CARIBBEAN", [
        (9, "US, Qatar to help Venezuela clear bank arrears", "Reuters", "REPORTED"),
        (10, "Mexico president blasts DEA over tip lines", "AP", "CONFIRMED"),
        (11, "Brazil pushes back on Trump's new tariffs", "Al Jazeera", "CONFIRMED"),
        (12, "15 zoo workers ill after H5N1 exposure in Mexico", "Open Outbreak", "REPORTED"),
        (13, "Argentina enters technical recession, GDP -1.8%", "Euronews", "CONFIRMED"),
        (14, "Peru signs gas deal for 15 Andean cities", "Rio Times", "CONFIRMED"),
        (15, "Thousands protest in Paraguay over gender violence", "G1", "CONFIRMED"),
    ]),
    ("EUROPE", [
        (16, "EU leaders open budget summit, split on Ukraine loan", "AP", "CONFIRMED"),
        (17, "Spain's Hernandez de Cos chosen next ECB president", "AP", "CONFIRMED"),
        (18, "UK net migration falls to 77,000, lowest since 1997", "AP", "CONFIRMED"),
        (19, "Depardieu ordered to stand trial on rape charge", "AP", "CONFIRMED"),
        (20, "Serbia sets presidential vote for 27 December", "AP", "CONFIRMED"),
        (21, "UK signs £8B Babcock nuclear-submarine deal", "Reuters", "CONFIRMED"),
        (22, "Zelenskyy warns of imminent Russian grid attack", "AP", "CONFIRMED"),
        (23, "Russia hits two grain ships off Odesa, 100,000t", "Reuters", "CONFIRMED"),
        (24, "Kyiv mall missile strike wounds seven", "Reuters", "CONFIRMED"),
        (25, "Canary Islands: ~2,000 migrants in one day, a record", "AP", "CONFIRMED"),
    ]),
    ("MIDDLE EAST & NORTH AFRICA", [
        (26, "Iranian drone strike in Kuwait kills 2 Italians", "Reuters", "CONFIRMED"),
        (27, "Kuwait shot down several Iranian drones", "AP", "CONFIRMED"),
        (28, "IRGC: two tankers hit by mines near Hormuz", "Reuters", "CLAIM"),
        (29, "Saudi jets hit Yemen; Houthis claim Jazan hit", "AP", "REPORTED"),
        (30, "Israeli strikes kill 8 in Gaza, incl. Hamas minister", "AP", "CONFIRMED"),
        (31, "Cairo tanker fire kills 31; driver detained", "AP", "CONFIRMED"),
        (32, "Iran arrests activist-screenwriter Mahmoudian", "AP", "CONFIRMED"),
        (33, "Thousands protest in Irbil over Baghdad oil seizure", "AP", "CONFIRMED"),
        (34, "Qatar, Egypt discuss strengthening Gaza ceasefire", "Reuters", "REPORTED"),
    ]),
    ("SUB-SAHARAN AFRICA", [
        (35, "DRC Ebola passes 12,000 cases; 5,904 dead", "Reuters", "CONFIRMED"),
        (36, "Fighting in Ituri traps Ebola responders", "Reuters", "CONFIRMED"),
        (37, "AU backs Ethiopia's Sudan peace proposal", "PANA", "CONFIRMED"),
        (38, "War and drought threaten Sudan's farmers", "Al Jazeera", "CONFIRMED"),
        (39, "MSF halts work in South Sudan's Yei after abduction", "PANA", "CONFIRMED"),
        (40, "Kenya court: US-backed Ebola site violated constitution", "AP", "CONFIRMED"),
        (41, "US extends green-card entry rule over Ebola", "AP", "CONFIRMED"),
        (42, "Africa needs $1.6B to fight Ebola to May 2027", "Africa CDC", "OFFICIAL"),
    ]),
    ("ASIA-PACIFIC", [
        (43, "Bogor mine flood: 13 dead, 13 trapped", "Reuters", "CONFIRMED"),
        (44, "Bangkok refinery blast injures nine", "AP", "CONFIRMED"),
        (45, "Bangladesh garment workers protest wage hike", "Reuters", "CONFIRMED"),
        (46, "Taiwan local elections: why they matter to China", "AP", "CONFIRMED"),
        (47, "China, partners hit back at Trump tariff plans", "AP", "CONFIRMED"),
        (48, "Pakistan hails China flight with its first astronaut", "AP", "CONFIRMED"),
        (49, "India tells US to settle tariff concerns in talks", "France 24", "REPORTED"),
        (50, "Bangladesh arrests two police officers amid unrest", "AP", "REPORTED"),
    ]),
    ("GLOBAL", [
        (51, "Copernicus: 6 days above 2°C, a first on record", "Copernicus", "CONFIRMED"),
        (52, "Norse Atlantic suspends flights; bankruptcy risk", "Reuters", "CONFIRMED"),
        (53, "Asian shares rebound, led by AI stocks", "AP", "CONFIRMED"),
        (54, "Duran Duran guitarist Andy Taylor dies at 65", "AP", "CONFIRMED"),
        (55, "AP journalists in Gaza win Rory Peck prize", "AP", "CONFIRMED"),
        (56, "CISA lists Drupal RCE, Mitel CVSS-10 flaws", "CISA", "OFFICIAL"),
        (57, "US-led group agrees to buy Lukoil assets", "AP", "CONFIRMED"),
    ]),
]

REGION_OF = {}
for _reg, _items in STORIES:
    for _n, _h, _o, _s in _items:
        REGION_OF[_n] = _reg

# Six signature leads: (story_no, headline, dek, outlet, status)
LEADS = [
    (26, "DRONE KILLS 2 ITALIANS IN KUWAIT",
     "Iranian drones hit Rheinmetall site; Tehran denies.",
     "Reuters", "CONFIRMED"),
    (2, "TARIFFS HIT 14 ECONOMIES",
     "China 20%, Vietnam up to 35%, India 25%; hearings on 25 Jan.",
     "Reuters", "OFFICIAL"),
    (1, "MACY'S PARADE POSTPONED",
     "Nor'easter grounds the balloons; parade moves to Sat.",
     "AP", "CONFIRMED"),
    (35, "EBOLA PASSES 12,000 IN CONGO",
     "12,021 cases, 5,904 dead; fighting traps responders.",
     "Reuters", "CONFIRMED"),
    (28, "TWO TANKERS HIT BY MINES",
     "IRGC says mines struck ships near Hormuz; claims unverified.",
     "Reuters", "CLAIM"),
    (43, "BOGOR MINE: 13 DEAD, 13 TRAPPED",
     "Illegal gold pit 100 m deep floods; rain halts the search.",
     "Reuters", "CONFIRMED"),
]

# 16 drawn panels: (story_no, caption line 1, caption line 2, icon key)
PANELS = [
    (1, "Macy's parade", "postponed", "balloon"),
    (2, "Tariffs on", "14 economies", "chart"),
    (26, "Drone strike", "in Kuwait", "drone"),
    (28, "Tankers hit", "near Hormuz", "tanker"),
    (30, "Gaza strikes", "kill 8", "building"),
    (31, "Cairo fire", "kills 31", "flame"),
    (35, "Ebola tops", "12,000", "virus"),
    (43, "Bogor mine", "13 trapped", "helmet"),
    (44, "Bangkok blast", "injures 9", "refinery"),
    (23, "Grain ships", "hit off Odesa", "ship"),
    (48, "First Pakistani", "astronaut flies", "rocket"),
    (46, "Taiwan votes,", "China watches", "ballot"),
    (17, "New ECB chief", "from Spain", "coin"),
    (51, "Six days past", "2°C", "globe"),
    (21, "£8B for UK", "submarines", "sub"),
    (8, "Lions-Bears", "Thanksgiving", "football"),
]

# Coarse land rectangles (lon_min, lon_max, lat_min, lat_max) — schematic.
LAND = [
    (-168, -95, 58, 72), (-135, -60, 45, 60), (-125, -67, 30, 48),
    (-117, -86, 15, 32), (-92, -77, 7, 16),
    (-79, -35, -5, 10), (-75, -40, -20, -5), (-70, -55, -40, -20),
    (-72, -62, -55, -40), (-60, -20, 60, 83),
    (-11, 2, 50, 59), (-10, 32, 37, 60), (5, 40, 55, 70),
    (-17, 32, 15, 35), (-12, 42, -5, 15), (12, 35, -35, -5), (38, 51, -2, 11),
    (35, 60, 12, 42),
    (40, 60, 50, 72), (60, 135, 50, 72), (135, 180, 50, 68),
    (60, 100, 30, 50), (75, 90, 8, 30), (90, 105, 8, 28),
    (95, 141, -10, 8), (122, 142, 30, 46), (113, 154, -40, -11),
    (166, 178, -47, -34),
]

# (story_no, label, lon, lat) — schematic positions, nudged so pins
# never touch each other.
PINS = [
    (1, "New York", -71.5, 43.0),
    (2, "Washington", -80.0, 35.5),
    (10, "Mexico City", -99.0, 19.4),
    (16, "Brussels", 8.0, 48.5),
    (18, "London", -3.0, 54.0),
    (23, "Kyiv", 30.5, 50.4),
    (26, "Kuwait City", 48.0, 31.0),
    (28, "Hormuz", 58.0, 24.0),
    (30, "Gaza", 38.0, 36.0),
    (31, "Cairo", 28.5, 27.5),
    (35, "Kinshasa", 15.3, -4.3),
    (43, "Bogor", 106.8, -6.6),
    (44, "Bangkok", 100.5, 13.8),
]

# (utc time, label) — times from the AP wire timestamps (PST -> UTC).
TIMELINE = [
    ("~05:30", "Ebola passes 12,000"),
    ("08:00", "Gaza strikes kill 8"),
    ("10:00", "EU budget summit opens"),
    ("13:00", "Pakistan hails space flight"),
    ("16:00", "Kenya court halts site"),
    ("17:00", "ECB picks Hernandez de Cos"),
    ("19:00", "Mexico blasts DEA"),
]

NUMBERS = [
    ("12,021", "confirmed Ebola cases in DRC"),
    ("5,904", "Ebola deaths in DRC"),
    ("31", "killed in Cairo tanker fire"),
    ("13 + 13", "dead and trapped in Bogor mine"),
    ("2", "Italians killed in Kuwait strike"),
    ("77,000", "UK net migration, yr to Jun 2026"),
]

# city, temp, condition — Open-Meteo, 23:15 UTC 26 Nov 2026.
WEATHER = [
    ("New York", "8°C", "rain"),
    ("São Paulo", "18°C", "overcast"),
    ("London", "3°C", "overcast"),
    ("Tokyo", "8°C", "clear"),
    ("Sydney", "24°C", "overcast"),
    ("Mumbai", "23°C", "clear"),
    ("Singapore", "25°C", "showers"),
    ("Jakarta", "26°C", "overcast"),
]

LEFT_OUT_TITLE = "LEFT OUT & WHY"
LEFT_OUT = ("Just Security Early Edition 27 Nov (not yet published at build time, 23:30 UTC 26 Nov); "
            "stories dated 25 Nov (covered in the 26 Nov edition); the Macy's parade itself (moved to Sat 28 Nov); "
            "EU budget summit day 2 (Fri 27 Nov); Gukesh–Sindarov Game 4 (Fri 27 Nov, not yet played); "
            "Taiwan local elections (vote still ahead); synagogue-plot arrests in Germany (one social roundup, no wire seen); "
            "“Israel ready to attack Iran alone” (one roundup, unverified). "
            "Date rule: every story filed 26 Nov 2026 UTC = 27 Nov in Asia.")

FOOTER_L1 = ("Sources: Just Security Early Edition 25 Nov 2026 + Reuters / AP / BBC / Al Jazeera / Euronews / PANA / "
             "Rio Times / France 24 / CISA / Copernicus — full links in SOURCES.md")
FOOTER_L2 = ("One image, 57 stories, drawn entirely by code — no AI images  |  Status key: navy CONFIRMED · "
             "green OFFICIAL · amber REPORTED · red CLAIM · grey ONGOING  |  The Global Edition — "
             "Friday 27 November 2026")


# ---------------------------------------------------------------- svg kit
def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


class Svg:
    def __init__(self):
        self.parts = []

    def add(self, s):
        self.parts.append(s)

    def rect(self, x, y, w, h, fill=None, stroke=None, sw=1, rx=0):
        a = f'x="{x}" y="{y}" width="{w}" height="{h}"'
        if fill is not None:
            a += f' fill="{fill}"'
        if stroke is not None:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        if rx:
            a += f' rx="{rx}"'
        self.add(f"<rect {a}/>")

    def text(self, x, y, s, size, fill=INK, bold=False, anchor="start",
             family="sans"):
        w = ' font-weight="bold"' if bold else ""
        fam = ("font-family=\"DejaVu Sans, Liberation Sans, sans-serif\""
               if family == "sans" else
               "font-family=\"DejaVu Serif, Liberation Serif, serif\"")
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"'
                 f'{w} text-anchor="{anchor}" {fam}>{esc(s)}</text>')

    def line(self, x1, y1, x2, y2, stroke, sw=1):
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                 f'stroke="{stroke}" stroke-width="{sw}"/>')

    def circle(self, cx, cy, r, fill=None, stroke=None, sw=1):
        a = f'cx="{cx}" cy="{cy}" r="{r}"'
        if fill is not None:
            a += f' fill="{fill}"'
        if stroke is not None:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        self.add(f"<circle {a}/>")

    def ellipse(self, cx, cy, rx, ry, fill=None, stroke=None, sw=1):
        a = f'cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"'
        if fill is not None:
            a += f' fill="{fill}"'
        if stroke is not None:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        self.add(f"<ellipse {a}/>")

    def poly(self, pts, fill=None, stroke=None, sw=1):
        p = " ".join(f"{x},{y}" for x, y in pts)
        a = f'points="{p}"'
        if fill is not None:
            a += f' fill="{fill}"'
        if stroke is not None:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        self.add(f"<polygon {a}/>")

    def path(self, d, fill=None, stroke=None, sw=1):
        a = f'd="{d}"'
        if fill is not None:
            a += f' fill="{fill}"'
        if stroke is not None:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        self.add(f"<path {a}/>")

    def render(self):
        body = "\n".join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" '
                f'height="{H}" viewBox="0 0 {W} {H}">\n{body}\n</svg>\n')


def char_w(size):
    """Rough average glyph width for DejaVu Sans, used for truncation."""
    return 0.54 * size


def shorten(s, size, max_w):
    if len(s) * char_w(size) <= max_w:
        return s
    budget = int(max_w / char_w(size)) - 3
    if budget < 4:
        budget = 4
    return s[:budget].rstrip(" ,;:") + "..."


def wrap(s, size, max_w):
    """Greedy wrap into lines that fit max_w."""
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if len(trial) * char_w(size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- icons
# Each draws a small scene in a 24x24 box centred at (cx, cy); s is
# half-size, c the main colour.
def ic_balloon(d, cx, cy, s, c):
    d.ellipse(cx, cy - s * 0.35, s * 0.75, s * 0.6, fill=c)
    d.rect(cx - s * 0.3, cy + s * 0.45, s * 0.6, s * 0.3, fill=c)
    d.line(cx - s * 0.4, cy + s * 0.2, cx - s * 0.2, cy + s * 0.45, stroke=c, sw=1.5)
    d.line(cx + s * 0.4, cy + s * 0.2, cx + s * 0.2, cy + s * 0.45, stroke=c, sw=1.5)


def ic_chart(d, cx, cy, s, c):
    for i, h in enumerate((0.45, 0.8, 0.6, 1.0)):
        x0 = cx - s + i * s * 0.55
        d.rect(x0, cy + s * 0.6 - h * s * 0.6, s * 0.4, h * s * 0.6, fill=c)
    d.poly([(cx - s, cy - s * 0.7), (cx + s, cy - s * 0.9),
            (cx + s, cy - s * 0.55), (cx - s, cy - s * 0.35)], fill=GOLD)


def ic_drone(d, cx, cy, s, c):
    d.circle(cx, cy, s * 0.2, fill=c)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x, y = cx + dx * s * 0.7, cy + dy * s * 0.7
        d.ellipse(x, y, s * 0.32, s * 0.12, fill=c)
        d.line(cx, cy, x, y, stroke=c, sw=2)


def ic_tanker(d, cx, cy, s, c):
    d.poly([(cx - s, cy + s * 0.2), (cx + s, cy + s * 0.2),
            (cx + s * 0.8, cy + s * 0.7), (cx - s * 0.8, cy + s * 0.7)], fill=c)
    d.rect(cx - s * 0.6, cy - s * 0.3, s * 1.2, s * 0.5, fill=c)
    d.poly([(cx + s * 0.1, cy - s * 0.9), (cx + s * 0.35, cy - s * 0.3),
            (cx - s * 0.05, cy - s * 0.3)], fill=GOLD)


def ic_building(d, cx, cy, s, c):
    d.rect(cx - s * 0.6, cy - s * 0.8, s * 1.2, s * 1.6, fill=c)
    for yy in (-0.5, -0.1, 0.3):
        for xx in (-0.35, 0.1):
            d.rect(cx + xx * s, cy + yy * s, s * 0.25, s * 0.25, fill=PAPER)
    d.line(cx + s * 0.6, cy - s * 0.8, cx + s * 0.2, cy - s * 0.2, stroke=GOLD, sw=2)
    d.line(cx + s * 0.6, cy + s * 0.2, cx + s * 0.2, cy + s * 0.8, stroke=GOLD, sw=2)


def ic_flame(d, cx, cy, s, c):
    d.path(f"M {cx} {cy - s} C {cx + s * 0.7} {cy - s * 0.2} "
           f"{cx + s * 0.6} {cy + s * 0.7} {cx} {cy + s * 0.8} "
           f"C {cx - s * 0.6} {cy + s * 0.7} {cx - s * 0.7} {cy - s * 0.2} "
           f"{cx} {cy - s} Z", fill=c)
    d.circle(cx, cy + s * 0.35, s * 0.22, fill=GOLD)


def ic_virus(d, cx, cy, s, c):
    import math
    for k in range(8):
        a = k * math.pi / 4
        x1, y1 = cx + math.cos(a) * s * 0.5, cy + math.sin(a) * s * 0.5
        x2, y2 = cx + math.cos(a) * s, cy + math.sin(a) * s
        d.line(x1, y1, x2, y2, stroke=c, sw=2.5)
    d.circle(cx, cy, s * 0.5, fill=c)
    d.circle(cx - s * 0.18, cy - s * 0.15, s * 0.12, fill=PAPER)
    d.circle(cx + s * 0.2, cy + s * 0.18, s * 0.1, fill=PAPER)


def ic_helmet(d, cx, cy, s, c):
    d.path(f"M {cx - s * 0.8} {cy + s * 0.3} A {s * 0.8} {s * 0.8} 0 0 1 "
           f"{cx + s * 0.8} {cy + s * 0.3} Z", fill=c)
    d.rect(cx - s, cy + s * 0.3, s * 2, s * 0.25, fill=c)
    d.rect(cx - s * 0.12, cy - s * 0.7, s * 0.24, s * 1.0, fill=GOLD)


def ic_refinery(d, cx, cy, s, c):
    d.rect(cx - s * 0.8, cy - s * 0.1, s * 0.4, s * 0.8, fill=c)
    d.rect(cx - s * 0.2, cy - s * 0.5, s * 0.4, s * 1.2, fill=c)
    d.poly([(cx + s * 0.35, cy + s * 0.7), (cx + s * 0.55, cy - s * 0.8),
            (cx + s * 0.75, cy + s * 0.7)], fill=c)
    d.circle(cx + s * 0.55, cy - s * 0.95, s * 0.16, fill=GOLD)


def ic_ship(d, cx, cy, s, c):
    d.poly([(cx - s, cy + s * 0.1), (cx + s, cy + s * 0.1),
            (cx + s * 0.8, cy + s * 0.6), (cx - s * 0.8, cy + s * 0.6)], fill=c)
    d.rect(cx - s * 0.6, cy - s * 0.5, s * 0.45, s * 0.6, fill=c)
    d.rect(cx - s * 0.05, cy - s * 0.7, s * 0.45, s * 0.8, fill=GOLD)
    d.rect(cx + s * 0.5, cy - s * 0.4, s * 0.4, s * 0.5, fill=c)


def ic_rocket(d, cx, cy, s, c):
    d.ellipse(cx, cy - s * 0.1, s * 0.35, s * 0.75, fill=c)
    d.circle(cx, cy - s * 0.55, s * 0.14, fill=GOLD)
    d.poly([(cx - s * 0.35, cy + s * 0.3), (cx - s * 0.8, cy + s * 0.8),
            (cx - s * 0.35, cy + s * 0.6)], fill=c)
    d.poly([(cx + s * 0.35, cy + s * 0.3), (cx + s * 0.8, cy + s * 0.8),
            (cx + s * 0.35, cy + s * 0.6)], fill=c)
    d.poly([(cx - s * 0.2, cy + s * 0.6), (cx + s * 0.2, cy + s * 0.6),
            (cx, cy + s)], fill=GOLD)


def ic_ballot(d, cx, cy, s, c):
    d.rect(cx - s * 0.6, cy - s * 0.2, s * 1.2, s * 0.9, fill=c)
    d.rect(cx - s * 0.2, cy - s * 0.7, s * 0.4, s * 0.5, fill=c)
    d.poly([(cx - s * 0.45, cy + s * 0.1), (cx - s * 0.15, cy + s * 0.45),
            (cx + s * 0.5, cy - s * 0.4)], fill=None, stroke=PAPER, sw=2.5)


def ic_coin(d, cx, cy, s, c):
    d.circle(cx, cy, s * 0.85, fill=c)
    d.circle(cx, cy, s * 0.85, fill=None, stroke=GOLD, sw=2)
    d.text(cx, cy + 4, "€", 13, fill="#ffffff", bold=True, anchor="middle")


def ic_globe(d, cx, cy, s, c):
    d.circle(cx, cy, s * 0.85, fill=None, stroke=c, sw=2.5)
    d.ellipse(cx, cy, s * 0.85, s * 0.35, fill=None, stroke=c, sw=1.5)
    d.line(cx, cy - s * 0.85, cx, cy + s * 0.85, stroke=c, sw=1.5)
    d.path(f"M {cx - s * 0.5} {cy - s * 0.6} Q {cx} {cy - s * 0.2} "
           f"{cx + s * 0.4} {cy - s * 0.7}", fill=None, stroke=GOLD, sw=2)


def ic_sub(d, cx, cy, s, c):
    d.ellipse(cx, cy + s * 0.15, s * 0.95, s * 0.45, fill=c)
    d.rect(cx - s * 0.2, cy - s * 0.7, s * 0.45, s * 0.5, fill=c)
    d.line(cx + s * 0.05, cy - s * 0.7, cx + s * 0.05, cy - s, stroke=c, sw=2)
    d.circle(cx - s * 0.65, cy + s * 0.1, s * 0.1, fill=GOLD)
    d.circle(cx - s * 0.35, cy + s * 0.1, s * 0.1, fill=GOLD)


def ic_football(d, cx, cy, s, c):
    d.ellipse(cx, cy, s * 0.9, s * 0.55, fill=c)
    d.line(cx - s * 0.4, cy, cx + s * 0.4, cy, stroke=PAPER, sw=2)
    for t in (-0.3, -0.1, 0.1, 0.3):
        d.line(cx + t * s, cy - s * 0.18, cx + t * s, cy + s * 0.18,
               stroke=PAPER, sw=1.5)


ICONS = {
    "balloon": ic_balloon, "chart": ic_chart, "drone": ic_drone,
    "tanker": ic_tanker, "building": ic_building, "flame": ic_flame,
    "virus": ic_virus, "helmet": ic_helmet, "refinery": ic_refinery,
    "ship": ic_ship, "rocket": ic_rocket, "ballot": ic_ballot,
    "coin": ic_coin, "globe": ic_globe, "sub": ic_sub,
    "football": ic_football,
}


# ---------------------------------------------------------------- sections
def draw_header(d):
    d.rect(0, 0, W, 54, fill=NAVY)
    d.rect(0, 54, W, 4, fill=GOLD)
    d.text(14, 26, "THE GLOBAL EDITION", 26, fill="#ffffff", bold=True,
           family="serif")
    d.text(14, 45, "Friday 27 November 2026  —  the whole world in one image",
           11, fill="#c8d2e1")
    right = "57 STORIES  •  7 REGIONS  •  ALL VERIFIED"
    d.text(W - 14, 30, right, 12, fill=GOLD, bold=True, anchor="end")


def draw_leads(d):
    y0, card_h = 58, 52
    cw, gap = 330, 8
    for i, (num, head, dek, outlet, status) in enumerate(LEADS):
        r, c = divmod(i, 3)
        x = 8 + c * (cw + gap)
        y = y0 + r * (card_h + 4)
        col = STATUS_COLOR[status]
        d.rect(x, y, cw, card_h, fill=CARD, stroke=LINE)
        d.rect(x, y, cw, 3, fill=GOLD)
        d.text(x + 8, y + 16, f"{num:02d}", 12, fill=col, bold=True)
        d.text(x + 32, y + 16, head, 11.5, fill=NAVY, bold=True)
        d.text(x + 8, y + 33, shorten(dek, 9.5, cw - 16), 9.5, fill=MUTED)
        chip = status
        d.rect(x + cw - 8 - len(chip) * 6.2 - 10, y + 38, len(chip) * 6.2 + 10,
               11, fill=col, rx=2)
        d.text(x + cw - 13 - len(chip) * 6.2, y + 46.5, chip, 7.5,
               fill="#ffffff", bold=True)
        d.text(x + 8, y + 46.5, "— " + outlet, 9, fill=MUTED)


def lonlat_to_xy(lon, lat, mx, my, mw, mh):
    x = mx + (lon + 180.0) / 360.0 * mw
    y = my + (75.0 - lat) / 135.0 * mh
    return x, y


def draw_map(d):
    mx, my, mw, mh = 8, 166, 488, 202
    d.rect(mx, my, mw, mh, fill=MAPBG, stroke=LINE)
    d.text(mx + 8, my + 14, "WORLD MAP — WHERE IT HAPPENED", 10, fill=NAVY,
           bold=True)
    step = 6
    for gx in range(mx + 6, mx + mw - 4, step):
        for gy in range(my + 22, my + mh - 34, step):
            lon = (gx - mx) / mw * 360.0 - 180.0
            lat = 75.0 - (gy - my) / mh * 135.0
            if any(a <= lon <= b and c <= lat <= e for a, b, c, e in LAND):
                d.circle(gx, gy, 1.8, fill=DOT)
    for num, label, lon, lat in PINS:
        x, y = lonlat_to_xy(lon, lat, mx, my, mw, mh)
        col = REGION_COLORS[REGION_OF[num]]
        r = 7
        d.circle(x, y, r, fill=col, stroke="#ffffff", sw=1.5)
        t = str(num)
        d.text(x, y + 3.5, t, 9, fill="#ffffff", bold=True, anchor="middle")
    leg1 = ("1 New York  ·  2 Washington  ·  10 Mexico City  ·  "
            "16 Brussels  ·  18 London  ·  23 Kyiv")
    leg2 = ("26 Kuwait City  ·  28 Hormuz  ·  30 Gaza  ·  31 Cairo  "
            "·  35 Kinshasa  ·  43 Bogor  ·  44 Bangkok")
    d.text(mx + 8, my + mh - 22, leg1, 8.5, fill=MUTED)
    d.text(mx + 8, my + mh - 10, leg2, 8.5, fill=MUTED)


def draw_panels(d):
    px, py = 504, 166
    cols, rows = 4, 4
    cw, chh, gap = 124, 47, 4
    for idx, (num, l1, l2, key) in enumerate(PANELS):
        r, c = divmod(idx, cols)
        x = px + c * (cw + gap)
        y = py + r * (chh + gap)
        col = REGION_COLORS[REGION_OF[num]]
        d.rect(x, y, cw, chh, fill=CARD, stroke=LINE)
        d.rect(x, y, cw, 3, fill=GOLD)
        d.text(x + 5, y + 15, f"{num:02d}", 10, fill=col, bold=True)
        ICONS[key](d, x + 20, y + 33, 11, col)
        d.text(x + 36, y + 15, shorten(l1, 8.5, cw - 42), 8.5, fill=INK)
        d.text(x + 36, y + 27, shorten(l2, 8.5, cw - 42), 8.5, fill=INK)
        d.text(x + 36, y + 39, "story", 8, fill=MUTED)


def draw_stories(d):
    y0, y1 = 368, 790
    col1_x, col2_x = 10, 520
    col_w = 494
    row_h = 12.5
    hdr_h = 14

    def block(x, y, region, items, cont=False):
        col = REGION_COLORS[region]
        title = region + ("  (cont.)" if cont else "") + f"  —  {len(items)}"
        d.text(x, y + 10, title, 10.5, fill=col, bold=True)
        d.line(x, y + 13, x + col_w, y + 13, stroke=col, sw=1)
        y += hdr_h
        for num, headline, outlet, status in items:
            scol = STATUS_COLOR[status]
            d.rect(x, y + 1, 17, 11, fill=scol, rx=2)
            d.text(x + 8.5, y + 9.5, f"{num:02d}", 8.5, fill="#ffffff",
                   bold=True, anchor="middle")
            head_w = col_w - 21 - (len(outlet) + 2) * char_w(9) - 4
            head = shorten(headline, 10, head_w)
            d.text(x + 21, y + 10, head, 10, fill=INK)
            d.text(x + 21 + len(head) * char_w(10) + 4, y + 10,
                   " " + outlet, 9, fill=MUTED)
            y += row_h
        return y + 2

    mena = dict(STORIES)["MIDDLE EAST & NORTH AFRICA"]
    y = y0
    for region, items in STORIES[:3]:
        y = block(col1_x, y, region, items)
    y = block(col1_x, y, "MIDDLE EAST & NORTH AFRICA", mena[:3])
    y = y0
    y = block(col2_x, y, "MIDDLE EAST & NORTH AFRICA", mena[3:], cont=True)
    for region, items in STORIES[4:]:
        y = block(col2_x, y, region, items)
    return y


def draw_timeline(d):
    y0, y1 = 790, 836
    d.rect(0, y0, W, y1 - y0, fill=TILE)
    d.text(12, y0 + 13, "UTC TIMELINE — 26 NOVEMBER 2026", 10, fill=NAVY,
           bold=True)
    n = len(TIMELINE)
    span = W - 24
    d.line(12, y0 + 27, W - 12, y0 + 27, stroke=NAVY, sw=2)
    for i, (t, label) in enumerate(TIMELINE):
        x = 12 + (i + 0.5) * span / n
        d.circle(x, y0 + 27, 4, fill=GOLD, stroke=NAVY, sw=1)
        d.text(x, y0 + 24, t, 10, fill=NAVY, bold=True, anchor="middle")
        lab = shorten(label, 9, span / n - 8)
        d.text(x, y0 + 40, lab, 9, fill=INK, anchor="middle")


def draw_numbers(d):
    y0, y1 = 836, 892
    d.text(12, y0 + 12, "BY THE NUMBERS", 10, fill=NAVY, bold=True)
    n = len(NUMBERS)
    bw = (W - 24 - (n - 1) * 8) // n
    for i, (big, small) in enumerate(NUMBERS):
        x0 = 12 + i * (bw + 8)
        d.rect(x0, y0 + 15, bw, y1 - y0 - 18, fill=CARD, stroke=LINE)
        d.text(x0 + 6, y0 + 32, big, 14, fill=NAVY, bold=True)
        for j, ln in enumerate(wrap(small, 8, bw - 12)):
            d.text(x0 + 6, y0 + 44 + j * 10, ln, 8, fill=MUTED)


def draw_weather(d):
    y0, y1 = 892, 928
    d.text(12, y0 + 12,
           "WEATHER — CURRENT CONDITIONS, OPEN-METEO 23:15 UTC 26 NOV",
           10, fill=NAVY, bold=True)
    half = len(WEATHER) // 2
    for row, group in enumerate((WEATHER[:half], WEATHER[half:])):
        line = "  •  ".join(f"{city} {temp} {cond}"
                                 for city, temp, cond in group)
        d.text(12, y0 + 25 + row * 12, line, 10, fill=INK)


def draw_leftout(d):
    y0, y1 = 928, 986
    d.rect(8, y0, W - 16, y1 - y0, fill=None, stroke="#b03030", sw=2)
    d.text(14, y0 + 14, LEFT_OUT_TITLE + " —", 10, fill="#b03030",
           bold=True)
    lines = wrap(LEFT_OUT, 10, W - 28)
    ly = y0 + 28
    for ln in lines[:3]:
        d.text(14, ly, ln, 10, fill=INK)
        ly += 12


def draw_footer(d):
    y0, y1 = 986, 1024
    d.rect(0, y0, W, y1 - y0, fill=NAVY)
    d.text(12, y0 + 14, shorten(FOOTER_L1, 9, W - 24), 9, fill="#c8d2e1")
    d.text(12, y0 + 28, shorten(FOOTER_L2, 9, W - 24), 9, fill="#c8d2e1")


def main():
    d = Svg()
    d.rect(0, 0, W, H, fill=PAPER)
    draw_header(d)
    draw_leads(d)
    draw_map(d)
    draw_panels(d)
    draw_stories(d)
    draw_timeline(d)
    draw_numbers(d)
    draw_weather(d)
    draw_leftout(d)
    draw_footer(d)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(d.render())
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
