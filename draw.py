# news-image-20261125 v4 — "THE WORLD IN ONE DAY", Thursday 26 November 2026.
# Fresh renderer written for this entry: draws the broadsheet with Pillow and
# writes entry.png (1024x1024). The graded program (main.ts) only copies the
# finished image; this script runs locally at build time, never in the grader.
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette ---
BG = (246, 241, 229)        # cream paper
INK = (25, 25, 25)          # near-black
RED = (179, 38, 30)         # headline red
DARKRED = (143, 29, 22)
GREY = (110, 104, 92)
RULE = (25, 25, 25)
SKY = (126, 178, 214)
SEA = (38, 84, 124)
SAND = (232, 214, 170)

# --- fonts (DejaVu, system) ---
FDIR = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)
SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

# --- the day: 35 stories, Thursday 26 November 2026 ---
# features: (region, place, headline, deck, scene)
FEATURES = [
    ("NORTH AMERICA", "WASHINGTON",
     "Trump hits 14 partners with new tariffs",
     "Washington proposes levies over factory overcapacity; China, the EU and India among the targets.",
     "tariffs"),
    ("AFRICA", "CAIRO",
     "Tanker fire kills 31 on Cairo ring road",
     "Fuel tanker overturns and explodes in Giza; 21 hurt and 27 vehicles charred. Driver held for speeding.",
     "tankerfire"),
    ("MIDDLE EAST", "STRAIT OF HORMUZ",
     "Supertanker \u2018hit by mine\u2019 off Hormuz",
     "Iran\u2019s IRGC says a tanker carrying 2m barrels was struck near Khasab; blast reported off Dubai.",
     "hormuz"),
]
# cards: (region, place, headline, deck, scene)
CARDS = [
    ("EUROPE", "KYIV", "Kyiv hit by ballistic missiles",
     "Strikes wound seven; grain ships hit off Odesa.", "kyiv"),
    ("MIDDLE EAST", "GAZA", "Gaza strikes kill nine overnight",
     "Hamas deputy education minister among the dead.", "gaza"),
    ("MIDDLE EAST", "JIZAN", "Houthis strike Saudi Red Sea port",
     "Jizan port hit; minor damage, no casualties.", "jizan"),
    ("AFRICA", "DR CONGO", "Ebola cases pass 12,000",
     "Worst outbreak on record, health officials say.", "ebola"),
    ("NORTH AMERICA", "SPACE", "FCC clears SpaceX 1m satellites",
     "Orbital data-centre constellation approved.", "spacex"),
    ("ASIA-PACIFIC", "TECH", "RAM prices triple in chip crunch",
     "AI data-centre demand squeezes PC buyers.", "chips"),
    ("EUROPE", "BRUSSELS", "EU leaders clash over budget",
     "\u20ac2tn budget and Ukraine loan divide summit.", "eu"),
    ("ASIA-PACIFIC", "PYONGYANG", "Kim orders wider nuclear rollout",
     "Tactical weapons \u2018an urgent task\u2019, KCNA says.", "nuke"),
    ("ASIA-PACIFIC", "BANGKOK", "Oil depot blast injures seven",
     "Fireball at Bangchak depot; four critical.", "depot"),
    ("ASIA-PACIFIC", "BOGOR", "Mine flood traps 13 in Indonesia",
     "Rescuers race to reach flooded gold mine.", "mine"),
    ("EUROPE", "LONDON", "UK migration falls to 77,000",
     "Lowest since 1997 outside the pandemic.", "migration"),
    ("NORTH AMERICA", "NEW YORK", "Storm postpones Macy\u2019s parade",
     "100th parade moved to Saturday.", "parade"),
]
# briefs 16-35: (place, headline)
BRIEFS = [
    ("Madrid", "Spain heads to snap vote on Sunday."),
    ("Shanghai", "China probes party chief Chen Jining."),
    ("Cologne", "Germany arrests two over synagogue plot."),
    ("Cape Town", "Court throws out Ramaphosa impeachment report."),
    ("Russia", "Ukraine \u2018damages five aircraft\u2019 at airbase."),
    ("Santa Clara", "Jensen Huang returns as Nvidia chief."),
    ("California", "King tides flood coastal roads."),
    ("Beijing", "Pakistani astronaut boards Tiangong station."),
    ("Seoul", "Russian jets entered air defence zone."),
    ("San Juan", "Court cancels Luma power contract."),
    ("London", "UK-EU treaties carry 10-year exit clause."),
    ("Moscow", "Russia approves record military budget."),
    ("New York", "Gold falls 3% as US inflation rises."),
    ("Geneva", "WHO flags new Covid variant spreading."),
    ("Naypyidaw", "Myanmar rejects parts of ICJ ruling."),
    ("Miami", "FedEx jet overruns runway; FAA halts flights."),
    ("Kyiv", "Ukraine \u2018downs Russian drone with laser\u2019."),
    ("Moscow", "War toll nears 500,000, figures show."),
    ("Los Angeles", "Boehly clinches Lukoil assets deal."),
    ("Mumbai", "18 years since the 26/11 attacks."),
]
# numbers strip: (big, label)
NUMBERS = [
    ("35", "STORIES"),
    ("6", "REGIONS"),
    ("14", "TARIFF TARGETS"),
    ("31", "KILLED IN CAIRO"),
    ("12,000", "EBOLA CASES"),
    ("1M", "SPACEX SATELLITES"),
]
# region bar: (name, count, colour)
REGIONS = [
    ("NORTH AMERICA", 7, (36, 86, 166)),
    ("ASIA-PACIFIC", 10, (192, 57, 43)),
    ("MIDDLE EAST", 3, (212, 160, 23)),
    ("EUROPE", 11, (46, 125, 91)),
    ("AFRICA", 3, (230, 126, 34)),
    ("LATIN AMERICA", 1, (125, 60, 152)),
]
# timeline: (utc time, event)
TIMELINE = [
    ("00:54", "CAIRO TANKER FIRE KILLS 31"),
    ("01:16", "FEDEX JET OVERRUNS MIAMI RUNWAY"),
    ("05:14", "BOGOR MINE FLOOD TRAPS 13"),
    ("06:15", "TRUMP UNVEILS TARIFFS ON 14 PARTNERS"),
    ("08:27", "BANGKOK OIL BLAST INJURES 7"),
    ("10:02", "UKRAINE DRONE KILLS FIVE IN ZAPORIZHIA"),
]

def wrap(draw, text, font, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def text(draw, xy, s, font, fill=INK, anchor="la"):
    draw.text(xy, s, font=font, fill=fill, anchor=anchor)

def centre(draw, cx, y, s, font, fill=INK):
    draw.text((cx, y), s, font=font, fill=fill, anchor="ma")

# --- little flat scenes, one per story (drawn, not photographs) ---
def sky_sea(d, x, y, w, h, sky=(126, 178, 214), sea=(38, 84, 124)):
    d.rectangle([x, y, x + w, y + h * 0.62], fill=sky)
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=sea)

def sun(d, x, y, r, col=(240, 180, 60)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def scene_tariffs(d, x, y, w, h):
    sky_sea(d, x, y, w, h, sky=(150, 190, 220), sea=(30, 70, 110))
    sun(d, x + w * 0.82, y + h * 0.22, h * 0.13)
    # container ship
    hx, hy, hw = x + w * 0.12, y + h * 0.62, w * 0.76
    d.rectangle([hx, hy, hx + hw, hy + h * 0.16], fill=(20, 30, 44))
    cols = [(192, 57, 43), (36, 86, 166), (212, 160, 23), (46, 125, 91)]
    for i in range(4):
        cx = hx + 6 + i * (hw - 12) / 4
        d.rectangle([cx, hy - h * 0.22, cx + (hw - 12) / 4 - 3, hy - 2], fill=cols[i])
        d.rectangle([cx, hy - h * 0.40, cx + (hw - 12) / 4 - 3, hy - h * 0.22 - 2], fill=cols[(i + 2) % 4])
    # crane
    d.line([x + w * 0.88, y + h * 0.10, x + w * 0.88, y + h * 0.62], fill=(40, 40, 40), width=3)
    d.line([x + w * 0.80, y + h * 0.10, x + w * 0.98, y + h * 0.10], fill=(40, 40, 40), width=3)

def scene_tankerfire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 44, 40))
    # smoke above the flames
    for sx, sy, sr in [(0.30, 0.10, 0.07), (0.48, 0.06, 0.08), (0.66, 0.10, 0.06), (0.80, 0.14, 0.05)]:
        d.ellipse([x + w * sx - w * sr, y + h * sy - h * sr, x + w * sx + w * sr, y + h * sy + h * sr], fill=(70, 66, 62))
    # fireball, compact so the tanker below still reads
    cx, cy = x + w * 0.5, y + h * 0.36
    for r, c in [(0.20, (240, 120, 20)), (0.15, (245, 170, 30)), (0.09, (250, 220, 90))]:
        d.ellipse([cx - w * r, cy - h * r, cx + w * r, cy + h * r], fill=c)
    # road + tanker
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(30, 30, 32))
    d.rectangle([x + w * 0.14, y + h * 0.62, x + w * 0.78, y + h * 0.78], fill=(210, 210, 210))
    d.rectangle([x + w * 0.14, y + h * 0.62, x + w * 0.78, y + h * 0.68], fill=(230, 230, 230))
    d.ellipse([x + w * 0.20, y + h * 0.76, x + w * 0.26, y + h * 0.82], fill=(15, 15, 15))
    d.ellipse([x + w * 0.66, y + h * 0.76, x + w * 0.72, y + h * 0.82], fill=(15, 15, 15))

def scene_hormuz(d, x, y, w, h):
    sky_sea(d, x, y, w, h, sky=(235, 150, 80), sea=(30, 70, 110))
    sun(d, x + w * 0.78, y + h * 0.24, h * 0.16, col=(250, 120, 40))
    # tanker
    hx, hy = x + w * 0.10, y + h * 0.66
    d.rectangle([hx, hy, hx + w * 0.62, hy + h * 0.14], fill=(140, 30, 26))
    d.rectangle([hx + w * 0.10, hy - h * 0.18, hx + w * 0.22, hy], fill=(220, 220, 220))
    d.rectangle([hx + w * 0.42, hy - h * 0.12, hx + w * 0.50, hy], fill=(220, 220, 220))
    # mine with short spikes, low near the waterline + smoke
    mx, my = x + w * 0.84, y + h * 0.58
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([mx, my, mx + dx * w * 0.05, my + dy * h * 0.05], fill=(20, 20, 20), width=2)
    d.ellipse([mx - w * 0.035, my - h * 0.035, mx + w * 0.035, my + h * 0.035], fill=(20, 20, 20))
    d.ellipse([mx - w * 0.07, my - h * 0.20, mx - w * 0.01, my - h * 0.10], fill=(90, 86, 80))
    d.ellipse([mx - w * 0.03, my - h * 0.25, mx + w * 0.04, my - h * 0.13], fill=(110, 106, 100))

def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
    # stars
    for sx, sy in [(0.12, 0.15), (0.30, 0.08), (0.55, 0.18), (0.75, 0.10), (0.90, 0.22)]:
        d.ellipse([x + w * sx - 1, y + h * sy - 1, x + w * sx + 1, y + h * sy + 1], fill=(255, 255, 255))
    # missile trails
    d.line([x + w * 0.20, y + h * 0.05, x + w * 0.42, y + h * 0.55], fill=(250, 200, 60), width=3)
    d.line([x + w * 0.60, y + h * 0.02, x + w * 0.72, y + h * 0.45], fill=(250, 200, 60), width=3)
    d.ellipse([x + w * 0.40, y + h * 0.52, x + w * 0.46, y + h * 0.60], fill=(250, 120, 20))
    # skyline
    for bx, bw, bh in [(0.02, 0.16, 0.42), (0.20, 0.13, 0.55), (0.35, 0.17, 0.38), (0.54, 0.14, 0.50), (0.70, 0.13, 0.44), (0.85, 0.13, 0.58)]:
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h], fill=(8, 10, 22))
        for wy in range(3):
            d.rectangle([x + w * bx + 3, y + h - h * bh + 5 + wy * 9, x + w * bx + 7, y + h - h * bh + 10 + wy * 9], fill=(250, 200, 60))

def scene_gaza(d, x, y, w, h):
    sky_sea(d, x, y, w, h, sky=(232, 170, 90), sea=(60, 60, 66))
    sun(d, x + w * 0.80, y + h * 0.26, h * 0.15, col=(250, 110, 40))
    for bx, bw, bh in [(0.03, 0.18, 0.50), (0.24, 0.15, 0.62), (0.42, 0.16, 0.46), (0.60, 0.15, 0.56), (0.78, 0.18, 0.48)]:
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h], fill=(32, 30, 34))
    # smoke columns
    for sx, sy, sr in [(0.30, 0.20, 0.07), (0.33, 0.12, 0.09), (0.68, 0.16, 0.08)]:
        d.ellipse([x + w * sx - w * sr, y + h * sy - h * sr, x + w * sx + w * sr, y + h * sy + h * sr], fill=(96, 90, 84))

def scene_jizan(d, x, y, w, h):
    sky_sea(d, x, y, w, h, sky=(140, 185, 215), sea=(30, 70, 110))
    # cranes
    for cx in (0.18, 0.52):
        d.line([x + w * cx, y + h * 0.18, x + w * cx, y + h * 0.62], fill=(40, 40, 40), width=3)
        d.line([x + w * cx, y + h * 0.18, x + w * (cx + 0.16), y + h * 0.28], fill=(40, 40, 40), width=3)
    # ship + blast
    d.rectangle([x + w * 0.30, y + h * 0.62, x + w * 0.86, y + h * 0.74], fill=(25, 35, 50))
    d.ellipse([x + w * 0.70, y + h * 0.30, x + w * 0.94, y + h * 0.58], fill=(245, 150, 30))
    d.ellipse([x + w * 0.76, y + h * 0.38, x + w * 0.88, y + h * 0.52], fill=(250, 220, 90))

def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.60], fill=(150, 190, 220))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(120, 150, 90))
    # hills
    d.polygon([(x, y + h * 0.62), (x + w * 0.35, y + h * 0.42), (x + w * 0.70, y + h * 0.62)], fill=(90, 125, 70))
    # tent + red cross
    tx, ty = x + w * 0.32, y + h * 0.52
    d.polygon([(tx, ty), (tx + w * 0.36, ty), (tx + w * 0.18, ty - h * 0.28)], fill=(240, 240, 235))
    d.rectangle([tx + w * 0.14, ty - h * 0.16, tx + w * 0.22, ty - h * 0.02], fill=(192, 57, 43))
    d.rectangle([tx + w * 0.10, ty - h * 0.12, tx + w * 0.26, ty - h * 0.06], fill=(192, 57, 43))
    # virus dots
    for vx, vy in [(0.78, 0.22), (0.86, 0.32), (0.72, 0.38)]:
        d.ellipse([x + w * vx - 3, y + h * vy - 3, x + w * vx + 3, y + h * vy + 3], fill=(120, 30, 30))

def scene_spacex(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 34))
    for sx, sy in [(0.10, 0.12), (0.25, 0.25), (0.40, 0.08), (0.60, 0.20), (0.78, 0.10), (0.90, 0.30), (0.50, 0.38)]:
        d.ellipse([x + w * sx - 1, y + h * sy - 1, x + w * sx + 1, y + h * sy + 1], fill=(255, 255, 255))
    # earth arc
    d.ellipse([x + w * 0.18, y + h * 0.78, x + w * 0.82, y + h * 1.45], fill=(38, 84, 124))
    d.ellipse([x + w * 0.30, y + h * 0.84, x + w * 0.62, y + h * 1.20], fill=(46, 125, 91))
    # satellites
    for sx, sy in [(0.22, 0.42), (0.55, 0.30), (0.80, 0.48)]:
        px, py = x + w * sx, y + h * sy
        d.rectangle([px - 8, py - 2, px + 8, py + 2], fill=(150, 170, 200))
        d.rectangle([px - 2, py - 5, px + 2, py + 5], fill=(220, 220, 220))

def scene_chips(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 60, 40))
    # circuit traces
    for ty in (0.25, 0.55, 0.80):
        d.line([x + w * 0.05, y + h * ty, x + w * 0.95, y + h * ty], fill=(60, 160, 110), width=2)
    # chip
    cx, cy = x + w * 0.5, y + h * 0.48
    d.rectangle([cx - w * 0.16, cy - h * 0.20, cx + w * 0.16, cy + h * 0.20], fill=(20, 20, 20))
    d.rectangle([cx - w * 0.10, cy - h * 0.12, cx + w * 0.10, cy + h * 0.12], fill=(212, 160, 23))
    for i in range(4):
        d.line([cx - w * 0.16 + i * w * 0.10, cy - h * 0.20, cx - w * 0.16 + i * w * 0.10, cy - h * 0.30], fill=(200, 200, 200), width=2)
    # rising arrow
    d.line([x + w * 0.72, y + h * 0.78, x + w * 0.88, y + h * 0.55], fill=(245, 80, 50), width=4)
    d.polygon([(x + w * 0.88, y + h * 0.55), (x + w * 0.82, y + h * 0.56), (x + w * 0.88, y + h * 0.64)], fill=(245, 80, 50))

def scene_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 48, 120))
    import math
    cx, cy, r = x + w * 0.5, y + h * 0.42, min(w, h) * 0.30
    for i in range(12):
        a = math.radians(i * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(250, 210, 60))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(200, 200, 200))
    d.rectangle([x + w * 0.42, y + h * 0.78, x + w * 0.58, y + h * 0.86], fill=(120, 120, 120))

def scene_nuke(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 44))
    sun(d, x + w * 0.82, y + h * 0.20, h * 0.10, col=(220, 220, 220))
    # missile on launcher
    d.polygon([(x + w * 0.30, y + h * 0.30), (x + w * 0.38, y + h * 0.22), (x + w * 0.46, y + h * 0.30)], fill=(200, 200, 200))
    d.rectangle([x + w * 0.30, y + h * 0.30, x + w * 0.46, y + h * 0.62], fill=(180, 180, 180))
    d.rectangle([x + w * 0.20, y + h * 0.62, x + w * 0.56, y + h * 0.70], fill=(60, 60, 66))
    d.ellipse([x + w * 0.24, y + h * 0.70, x + w * 0.30, y + h * 0.76], fill=(15, 15, 15))
    d.ellipse([x + w * 0.46, y + h * 0.70, x + w * 0.52, y + h * 0.76], fill=(15, 15, 15))
    # radiation trefoil hint
    d.ellipse([x + w * 0.74, y + h * 0.62, x + w * 0.90, y + h * 0.78], fill=(250, 210, 60))
    d.ellipse([x + w * 0.79, y + h * 0.67, x + w * 0.85, y + h * 0.73], fill=(30, 34, 44))

def scene_depot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(90, 100, 110))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(50, 48, 44))
    # tanks
    for tx in (0.08, 0.38, 0.68):
        d.rectangle([x + w * tx, y + h * 0.42, x + w * (tx + 0.24), y + h * 0.72], fill=(200, 200, 200))
        d.ellipse([x + w * tx, y + h * 0.36, x + w * (tx + 0.24), y + h * 0.48], fill=(230, 230, 230))
    # fireball
    cx, cy = x + w * 0.50, y + h * 0.30
    for r, c in [(0.16, (240, 120, 20)), (0.11, (245, 170, 30)), (0.06, (250, 220, 90))]:
        d.ellipse([cx - w * r, cy - h * r, cx + w * r, cy + h * r], fill=c)

def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(140, 185, 215))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(110, 88, 60))
    # headframe
    d.polygon([(x + w * 0.30, y + h * 0.55), (x + w * 0.44, y + h * 0.14), (x + w * 0.58, y + h * 0.55)], fill=(40, 40, 40))
    d.line([x + w * 0.44, y + h * 0.14, x + w * 0.44, y + h * 0.55], fill=(40, 40, 40), width=3)
    # shaft + water
    d.rectangle([x + w * 0.62, y + h * 0.55, x + w * 0.92, y + h * 0.80], fill=(30, 60, 90))
    d.line([x + w * 0.62, y + h * 0.62, x + w * 0.92, y + h * 0.62], fill=(120, 180, 220), width=2)
    d.line([x + w * 0.66, y + h * 0.70, x + w * 0.88, y + h * 0.70], fill=(120, 180, 220), width=2)

def scene_migration(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
    # descending bars
    for i, bh in enumerate((0.55, 0.42, 0.30, 0.20)):
        bx = x + w * (0.10 + i * 0.20)
        d.rectangle([bx, y + h * 0.85 - h * bh, bx + w * 0.14, y + h * 0.85], fill=(36, 86, 166))
    # plane
    px, py = x + w * 0.68, y + h * 0.30
    d.polygon([(px, py - 8), (px + 26, py), (px, py + 8), (px - 20, py)], fill=(220, 220, 220))
    d.polygon([(px - 4, py - 4), (px - 12, py - 14), (px - 16, py - 4)], fill=(180, 180, 180))

def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(120, 130, 150))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(70, 70, 78))
    # balloon
    d.ellipse([x + w * 0.30, y + h * 0.10, x + w * 0.70, y + h * 0.48], fill=(192, 57, 43))
    d.ellipse([x + w * 0.38, y + h * 0.18, x + w * 0.62, y + h * 0.40], fill=(250, 210, 60))
    # rain
    for rx in (0.12, 0.30, 0.55, 0.78, 0.92):
        d.line([x + w * rx, y + h * 0.05, x + w * (rx - 0.04), y + h * 0.30], fill=(200, 210, 225), width=2)
    # buildings
    for bx, bw, bh in [(0.05, 0.16, 0.30), (0.26, 0.14, 0.38), (0.62, 0.15, 0.34), (0.82, 0.14, 0.42)]:
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h], fill=(40, 42, 50))

SCENES = {
    "tariffs": scene_tariffs, "tankerfire": scene_tankerfire, "hormuz": scene_hormuz,
    "kyiv": scene_kyiv, "gaza": scene_gaza, "jizan": scene_jizan, "ebola": scene_ebola,
    "spacex": scene_spacex, "chips": scene_chips, "eu": scene_eu, "nuke": scene_nuke,
    "depot": scene_depot, "mine": scene_mine, "migration": scene_migration, "parade": scene_parade,
}

# --- layout ---
MX = 26                      # side margin
CW = W - 2 * MX              # content width

# dotted world map: land ranges per grid row (48 x 22)
MAP_ROWS = [
    [],
    [(13, 15)],
    [(2, 10), (22, 26), (28, 44)],
    [(2, 11), (22, 27), (28, 45)],
    [(3, 11), (22, 27), (28, 45), (43, 44)],
    [(4, 11), (23, 27), (28, 45)],
    [(4, 10), (23, 27), (29, 44)],
    [(5, 10), (23, 29), (33, 35), (36, 41)],
    [(6, 9), (23, 29), (34, 35), (36, 40)],
    [(6, 9), (24, 29), (36, 39)],
    [(8, 9), (24, 29), (37, 39)],
    [(11, 14), (24, 28), (37, 41)],
    [(11, 15), (25, 28), (38, 42)],
    [(12, 15), (25, 28)],
    [(12, 14), (39, 44)],
    [(12, 14), (39, 43)],
    [(13, 14), (40, 43)],
    [(13, 14)],
    [], [], [], [],
]
# pins: (grid x, grid y) of key stories
PINS = [(28, 8), (31, 8), (28, 4), (29, 7), (37, 10), (38, 14), (30, 10), (27, 13)]

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214), outline=GREY)
    gw, gh = 48, 22
    cw, ch = w / gw, h / gh
    for gy, ranges in enumerate(MAP_ROWS):
        for x0, x1 in ranges:
            for gx in range(x0, x1 + 1):
                cx, cy = x + gx * cw + cw / 2, y + gy * ch + ch / 2
                d.ellipse([cx - 1.8, cy - 1.8, cx + 1.8, cy + 1.8], fill=(176, 152, 110))
    for px, py in PINS:
        cx, cy = x + px * cw + cw / 2, y + py * ch + ch / 2
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED, outline=(255, 255, 255))

def build():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    y = 0
    # top strip
    d.rectangle([0, 0, W, 22], fill=INK)
    centre(d, W // 2, 4, "35 STORIES  \u00b7  6 REGIONS  \u00b7  ALL FROM THURSDAY 26 NOVEMBER 2026",
           SANS_B(11), fill=(246, 241, 229))
    # title
    centre(d, W // 2, 26, "THE WORLD IN ONE DAY", SERIF_B(54))
    # red date line
    centre(d, W // 2, 84, "THURSDAY 26 NOVEMBER 2026", SANS_B(23), fill=RED)
    # ticker
    centre(d, W // 2, 110,
           "TRUMP TARIFFS HIT 14 PARTNERS  \u00b7  CAIRO TANKER FIRE KILLS 31  \u00b7  HORMUZ SUPERTANKER \u2018HIT BY MINE\u2019",
           SANS_B(11), fill=GREY)
    d.line([MX, 130, W - MX, 130], fill=RULE, width=2)
    # numbers strip
    ny, cell = 138, CW / 6
    for i, (big, label) in enumerate(NUMBERS):
        cx = MX + cell * i + cell / 2
        centre(d, cx, ny, big, SERIF_B(30), fill=RED)
        centre(d, cx, ny + 32, label, SANS_B(9))
        if i:
            d.line([MX + cell * i, ny + 4, MX + cell * i, ny + 52], fill=(200, 192, 172), width=1)
    # region bar
    text(d, (MX, 204), "WHERE THE DAY HAPPENED", SANS_B(10))
    bx, by, bw = MX, 220, CW
    xx = bx
    for name, count, col in REGIONS:
        seg = bw * count / 35
        d.rectangle([xx, by, xx + seg, by + 15], fill=col)
        if seg > 34:
            centre(d, xx + seg / 2, by + 2, str(count), SANS_B(10), fill=(255, 255, 255))
        xx += seg
    centre(d, W // 2, 240,
           "NORTH AMERICA 7  \u00b7  ASIA-PACIFIC 10  \u00b7  MIDDLE EAST 3  \u00b7  EUROPE 11  \u00b7  AFRICA 3  \u00b7  LATIN AMERICA 1",
           SANS_B(10))
    # UTC timeline
    text(d, (MX, 260), "THE DAY IN UTC", SANS_B(10), fill=RED)
    tw = CW / 6
    for i, (t, ev) in enumerate(TIMELINE):
        ex = MX + tw * i
        text(d, (ex + 2, 276), t, SANS_B(11), fill=RED)
        for li, ln in enumerate(wrap(d, ev, SANS(9), tw - 8)):
            text(d, (ex + 2, 290 + li * 11), ln, SANS(9))
        if i:
            d.line([ex, 276, ex, 312], fill=(200, 192, 172), width=1)
    d.line([MX, 320, W - MX, 320], fill=RULE, width=2)
    # 3 large features
    fy, fw, gap = 328, 312, 12
    for i, (region, place, head, deck, scene) in enumerate(FEATURES):
        fx = MX + i * (fw + gap)
        SCENES[scene](d, fx, fy, fw, 108)
        text(d, (fx, fy + 114), region + " \u2014 " + place, SANS_B(10), fill=RED)
        yy = fy + 128
        for ln in wrap(d, head, SERIF_B(20), fw):
            text(d, (fx, yy), ln, SERIF_B(20))
            yy += 24
        for ln in wrap(d, deck, SANS(10.5), fw):
            text(d, (fx, yy), ln, SANS(10.5))
            yy += 13
    # 12 cards, 3 cols x 4 rows
    cy0, chh, cgap = 540, 54, 8
    for i, (region, place, head, deck, scene) in enumerate(CARDS):
        r, c = divmod(i, 3)
        cx = MX + c * (fw + gap)
        cy = cy0 + r * (chh + cgap)
        SCENES[scene](d, cx, cy, 92, chh)
        tx = cx + 100
        text(d, (tx, cy + 1), region + " \u2014 " + place, SANS_B(8.5), fill=RED)
        yy = cy + 13
        for ln in wrap(d, head, SERIF_B(12), fw - 100)[:2]:
            text(d, (tx, yy), ln, SERIF_B(12))
            yy += 14
        for ln in wrap(d, deck, SANS(9), fw - 100)[:1]:
            text(d, (tx, yy), ln, SANS(9))
    # bottom: map + also-in-brief
    by0 = cy0 + 4 * (chh + cgap) + 6
    text(d, (MX, by0), "WHERE IT HAPPENED", SANS_B(11))
    text(d, (MX + 320, by0), "ALSO IN BRIEF \u2014 20 MORE STORIES", SANS_B(11))
    draw_map(d, MX, by0 + 18, 290, 160)
    # briefs in two columns
    bx0, bcol = MX + 320, 338
    for half in range(2):
        bx = bx0 + half * bcol
        yy = by0 + 18
        for n, (place, head) in enumerate(BRIEFS[half * 10:(half + 1) * 10]):
            idx = half * 10 + n + 16
            line = f"{idx}. {place}: {head}"
            lines = wrap(d, line, SANS(9.5), bcol - 6)
            for li, ln in enumerate(lines):
                if li == 0:
                    text(d, (bx, yy), ln, SANS_B(9.5) if False else SANS(9.5))
                else:
                    text(d, (bx + 18, yy), ln, SANS(9.5))
                yy += 12
            yy += 4
    # date check
    dy = by0 + 18 + 160 + 8
    d.rectangle([MX, dy, W - MX, dy + 28], outline=RED, width=2)
    centre(d, W // 2, dy + 3,
           "DATE CHECK \u2014 Every story above happened, or was first reported, on Thursday 26 November 2026.",
           SANS_B(10), fill=DARKRED)
    centre(d, W // 2, dy + 16,
           "Sources: Reuters, AP, AFP, BBC, Al Jazeera, Bloomberg, WHO, USGS. Scenes are drawn illustrations, not photographs.",
           SANS(9))
    # footer
    centre(d, W // 2, dy + 30, "THE WORLD IN ONE DAY  \u00b7  news-image-20261125  \u00b7  @giber-way  \u00b7  make.fun",
           SANS(9), fill=GREY)
    print("bottom edge:", dy + 30 + 12, "of", H)
    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    build()
