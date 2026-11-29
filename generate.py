#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news page.

Pure Pillow, fixed data, no clock and no randomness: two runs write identical
bytes.  Layout: masthead, six-number strip, region chips, three illustrated
leads, twelve illustrated cards, world map, UTC strip, twenty-five "also on
Sunday" lines and a date check.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

import coast

W = H = 1024
S = 2                       # draw at 2048, downsample once: spaces and hairlines survive
M = 12
PAPER = (250, 247, 239)
INK = (20, 22, 27)
SUB = (72, 77, 88)
RULE = (196, 190, 176)
RED = (183, 38, 38)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def F(name, size):
    """A font at page points; the canvas is S times larger, so the file too."""
    return ImageFont.truetype(os.path.join(FD, name), max(5, int(round(size * S))))


class Pen:
    """ImageDraw in page coordinates over an S-times larger canvas."""

    def __init__(self, im):
        self.d = ImageDraw.Draw(im)

    def text(self, xy, text, font=None, fill=None, anchor=None):
        self.d.text((xy[0] * S, xy[1] * S), text, font=font, fill=fill, anchor=anchor)

    def textlength(self, text, font=None):
        return self.d.textlength(text, font=font) / S

    def fontsize(self, font):
        return font.size / S

    def rectangle(self, box, fill=None, outline=None, width=1):
        self.d.rectangle([box[0] * S, box[1] * S, box[2] * S, box[3] * S], fill=fill,
                         outline=outline, width=max(1, int(round(width * S))))

    def polygon(self, pts, fill=None, outline=None):
        self.d.polygon([(p[0] * S, p[1] * S) for p in pts], fill=fill, outline=outline)

    def ellipse(self, box, fill=None, outline=None, width=1):
        self.d.ellipse([box[0] * S, box[1] * S, box[2] * S, box[3] * S], fill=fill,
                       outline=outline, width=max(1, int(round(width * S))))

    def line(self, pts, fill=None, width=1):
        self.d.line([(p[0] * S, p[1] * S) for p in pts], fill=fill,
                    width=max(1, int(round(width * S))))


SERIF_B = "NotoSerif-Bold.ttf"
SERIF_I = "NotoSerif-Italic.ttf"
COND_B = "RobotoCondensed-Bold.ttf"
COND_R = "RobotoCondensed-Regular.ttf"
ROB = "Roboto-Regular.ttf"
ROB_L = "Roboto-Light.ttf"
ROB_B = "Roboto-Bold.ttf"
ROB_I = "Roboto-Italic.ttf"
ROB_M = "Roboto-Medium.ttf"

REGION_ORDER = ["EUROPE", "MIDDLE EAST", "EAST ASIA", "S. ASIA", "SE ASIA",
                "N. AMERICA", "LATIN AM.", "AFRICA", "OCEANIA"]
RCOL = {
    "EUROPE": (36, 87, 179), "MIDDLE EAST": (194, 98, 26),
    "EAST ASIA": (116, 66, 176), "S. ASIA": (27, 122, 110),
    "SE ASIA": (35, 130, 74), "N. AMERICA": (194, 52, 52),
    "LATIN AM.": (176, 58, 110), "AFRICA": (154, 106, 18),
    "OCEANIA": (22, 128, 143),
}

LEADS = [
    dict(region="EUROPE", field="SPAIN · SNAP ELECTION", scene="election",
         head="Spain votes in a snap election as the far right eyes power",
         body="Some 38 million voters choose 350 Congress seats; 176 are needed for a majority. Sánchez called the vote after MPs rejected his housing law; polls put PP first and Vox third.",
         why="A first far-right entry into government since Franco would shake the EU's fourth economy.",
         src="El País · Reuters · BBC", stamp="TODAY"),
    dict(region="MIDDLE EAST", field="STRAIT OF HORMUZ", scene="hormuz",
         head="Iran says a tanker struck a mine and caught fire off Hormuz",
         body="Iran said the vessel hit a mine near the strait and burned; the claim is unverified. About a fifth of the world's oil moves through Hormuz, a route already disrupted by the war.",
         why="Every tanker claim moves oil markets while the Gulf route stays a war zone.",
         src="Tasnim · Reuters", stamp="CLAIM"),
    dict(region="EAST ASIA", field="TAIWAN · LOCAL ELECTIONS", scene="taiwan",
         head="Taiwan's final count confirms the DPP's best result in a decade",
         body="The ruling DPP took 10 of 22 city and county posts and flipped Taichung plus five others; the KMT held Taipei. Beijing, which calls the DPP separatist, watched the vote closely.",
         why="A stronger DPP narrows Beijing's room before the next cross-strait test.",
         src="CEC · Focus Taiwan · AP", stamp="CONFIRMED"),
]

CARDS = [
    dict(region="SE ASIA", field="WAR", scene="myanmar",
         head="Myanmar air strikes kill 30+ at a wedding and a market",
         body="Four military raids over three days hit Mobye in Shan State, a Rakhine village and Magway; a wedding party and a market were among the targets, witnesses said.",
         src="Guardian · AFP", stamp="REPORTED"),
    dict(region="AFRICA", field="DISASTER", scene="cairo",
         head="Cairo fuel-tanker fire kills 31 on a city highway",
         body="A tanker crashed and exploded, burning cars and nearby shops; Egypt detained the driver as families demanded accountability for the deaths.",
         src="Reuters · Al Jazeera", stamp="CONFIRMED"),
    dict(region="MIDDLE EAST", field="WAR", scene="saudi",
         head="Saudi air defences intercept Houthi missiles over Riyadh",
         body="Missiles aimed at Riyadh and the Eastern Province were downed; the Houthis claimed strikes on the capital as Pakistan said it would send troops to Saudi Arabia.",
         src="Defense Post · Al Jazeera", stamp="REPORTED"),
    dict(region="EUROPE", field="WAR", scene="ukraine",
         head="Russia says it downed 1,200+ drones; Kyiv hits refineries",
         body="Moscow reported intercepting more than 1,200 Ukrainian drones overnight as Russian strikes killed three in Ukraine and deep strikes hit energy sites.",
         src="Moscow Times · Reuters", stamp="CLAIM"),
    dict(region="MIDDLE EAST", field="POLITICS", scene="israel",
         head="Netanyahu and Eisenkot meet on a unity government",
         body="The caretaker PM and his former army chief discussed a rotating premiership after Netanyahu proposed sharing the term, a deal that could delay elections.",
         src="NPR · Al Jazeera", stamp="REPORTED"),
    dict(region="S. ASIA", field="POLITICS", scene="bangladesh",
         head="Two killed as Hasina supporters clash near Padma Bridge",
         body="Awami League and BNP activists fought with crude bombs at Jazira; police fired tear gas and 120 BGB platoons deployed before Hasina's planned return.",
         src="Anadolu · Daily Star", stamp="CONFIRMED"),
    dict(region="EUROPE", field="REFERENDUM", scene="swiss",
         head="Swiss vote on pensions, fireworks and arms exports",
         body="Four ballots in one day: a VAT rise for pensions, curbs on fireworks, a tax change for married couples and easier arms exports. Polls close at noon.",
         src="SWI · AFP", stamp="TODAY"),
    dict(region="N. AMERICA", field="EARTHQUAKE", scene="quake",
         head="Two earthquakes and aftershocks shake Los Angeles",
         body="A magnitude 5.0 quake struck offshore near Manhattan Beach in the morning, followed by dozens of aftershocks; no injuries or major damage were reported.",
         src="USGS · NYT · ABC", stamp="CONFIRMED"),
    dict(region="LATIN AM.", field="FLOODS", scene="flood",
         head="El Niño floods force rescues across Peru and Ecuador",
         body="Rivers burst their banks after days of rain, flooding towns and cutting roads; rescue teams evacuated families as a strong El Niño drenches the region.",
         src="Guardian · Al Jazeera", stamp="REPORTED"),
    dict(region="OCEANIA", field="ELECTION", scene="nz",
         head="Final count leaves New Zealand's coalition short of a majority",
         body="The count after special votes left the ruling coalition one seat short; it needs a centrist party's support to govern.",
         src="Reuters · Guardian", stamp="CONFIRMED"),
    dict(region="EAST ASIA", field="TRADE", scene="china",
         head="Beijing warns of 'necessary measures' on Trump's tariff plan",
         body="China said it reserves the right to respond after the US president proposed new tariffs, raising the prospect of a fresh round in the trade war.",
         src="Guardian · Reuters", stamp="OFFICIAL"),
    dict(region="MIDDLE EAST", field="MOTORSPORT", scene="qatar",
         head="Russell takes Qatar pole ahead of Antonelli and Norris",
         body="George Russell seized pole for the Qatar Grand Prix at Lusail, with Kimi Antonelli alongside and Lando Norris third; the race is later today.",
         src="Formula 1 · Guardian", stamp="OFFICIAL"),
]

ALSO = [
    ("Jess Wilson wins Victoria; Labor's fourth term ends", "OCEANIA", "ABC"),
    ("UK net migration falls to lowest since 1997", "EUROPE", "ONS"),
    ("Fourteen found dead on a migrant boat off the Canaries", "EUROPE", "Reuters"),
    ("Google halts a Belgian AI data centre after a permit order", "EUROPE", "Guardian"),
    ("Canada's top court upholds Quebec's secularism law", "N. AMERICA", "DW"),
    ("Norse Atlantic files for bankruptcy as fuel costs bite", "EUROPE", "DW"),
    ("Dutch customs seize 26 endangered turtles from luggage", "EUROPE", "DW"),
    ("Swiss tourist killed, British and Americans hurt by elephants", "AFRICA", "Guardian"),
    ("Costa Rica bars the UN rapporteur on Palestinian territories", "LATIN AM.", "Guardian"),
    ("EU budget summit deepens divisions among member states", "EUROPE", "DW"),
    ("Gukesh and Sindarov draw game 4; match level 2-2", "S. ASIA", "Guardian"),
    ("Brentford thrash Manchester United 4-0 at Old Trafford", "EUROPE", "BBC Sport"),
    ("Strobe Talbott, diplomat and journalist, dies", "N. AMERICA", "NPR"),
    ("Pakistan building-collapse toll rises to 16 on day five", "S. ASIA", "AP"),
    ("Sri Lankan asylum seeker dies after UK sent him to Eswatini", "S. ASIA", "Guardian"),
    ("Bondi Beach attack hero gets Australia's top bravery award", "OCEANIA", "BBC"),
    ("Iranian tennis player withdraws before facing an Israeli", "MIDDLE EAST", "Al Jazeera"),
    ("Myanmar nationalists protest the ICJ's Rohingya genocide ruling", "SE ASIA", "Al Jazeera"),
]

PINS = [
    (-3.7, 40.4, 1), (56.3, 26.6, 2), (121.0, 23.7, 3), (96.2, 21.9, 4),
    (31.2, 30.0, 5), (45.0, 24.7, 6), (31.0, 49.0, 7), (35.0, 31.5, 8),
    (90.4, 23.7, 9), (8.2, 46.8, 10), (-118.2, 33.9, 11), (-75.0, -9.5, 12),
    (174.0, -41.0, 13), (116.4, 39.9, 14), (51.2, 25.3, 15),
]

STATS = [
    ("38M", "voters called to Spain's polls"),
    ("350", "Congress seats; 176 to govern"),
    ("31", "killed by the Cairo tanker fire"),
    ("30+", "killed in Myanmar air strikes"),
    ("1,200+", "drones Russia says it downed"),
    ("14", "dead on a boat off the Canaries"),
]

TIMELINE = [
    ("08:00", "Spain's polls open (09:00 CET)"),
    ("11:00", "Swiss voting closes (noon CET)"),
    ("16:00", "Qatar Grand Prix starts"),
    ("19:00", "Spain's polls close (20:00 CET)"),
    ("ALL DAY", "Taiwan, NZ finish their counts"),
]


def gap_of(f):
    """Word gap in page pixels, measured the way the line will be drawn."""
    return max(2.4, f.getlength(" ") / S * 1.15)


def wlen(d, ws, f, gap):
    return sum(d.textlength(w, font=f) for w in ws) + gap * (len(ws) - 1)


DROPPED = []


def measure(d, text, f, maxw=None):
    gap = gap_of(f)
    ws = text.split()
    if maxw:
        while len(ws) > 1 and wlen(d, ws, f, gap) > maxw:
            ws.pop()
        if len(ws) < len(text.split()):
            DROPPED.append(text)
    return wlen(d, ws, f, gap), ws, gap


def put(d, text, x, y, f, fill, anchor="la", maxw=None):
    """One line, drawn as one string, so the rasteriser keeps its own spaces."""
    wd, ws, gap = measure(d, text, f, maxw)
    if anchor[0] == "m":
        x -= wd / 2.0
    elif anchor[0] == "r":
        x -= wd
    d.text((round(x), y), " ".join(ws), font=f, fill=fill)
    return wd


def block(d, text, x, y, f, fill, maxw, maxlines, lh, report=None):
    gap = gap_of(f)
    lines, line = [], []
    for w in text.split():
        trial = line + [w]
        if line and wlen(d, trial, f, gap) > maxw:
            lines.append(line)
            line = [w]
        else:
            line = trial
    if line:
        lines.append(line)
    if len(lines) > maxlines:
        if report is not None:
            report.append(" ".join(text.split()[:3]))
        lines = lines[:maxlines]
        last = lines[-1][:]
        while len(last) > 1 and wlen(d, last + ["…"], f, gap) > maxw:
            last.pop()
        last[-1] = last[-1].rstrip(" ,;:.") + "…"
        lines[-1] = last
    for i, ln in enumerate(lines):
        d.text((round(x), round(y + i * lh)), " ".join(ln), font=f, fill=fill)
    return y + len(lines) * lh


def chip(d, label, x, y, f, bg, fg=(255, 255, 255), padx=4, pady=2):
    w = measure(d, label, f)[0] + 2 * padx
    h = d.fontsize(f) + 2 * pady
    d.rectangle([x, y, x + w, y + h], fill=bg)
    put(d, label, x + w / 2, y + pady + 1, f, fg, "ma")
    return w, h


def tally(d, num, x, y, f, col):
    """Small numbered tag: 1-15 on the pictured stories, 16+ in the list."""
    s = str(num)
    w = d.textlength(s, font=f) + 6
    h = d.fontsize(f) + 4
    d.rectangle([x, y, x + w, y + h], fill=col)
    d.text((round(x + w / 2), round(y + h / 2) + 1), s, font=f, fill=(255, 255, 255), anchor="mm")
    return w, h


def rule(d, box, col=INK, wd=1):
    d.rectangle(box, outline=col, width=wd)


def tint(col, k):
    return tuple(max(0, min(255, int(c * k))) for c in col)


def scene(kind, w, h):
    im = Image.new("RGB", (w * S, h * S), (236, 232, 220))
    q = Pen(im)
    u, v = w / 100.0, h / 100.0

    def rect(a, b, c, e, fill, outline=None, width=1):
        q.rectangle([a * u, b * v, c * u, e * v], fill=fill, outline=outline, width=width)

    def poly(pts, fill, outline=None):
        q.polygon([(p[0] * u, p[1] * v) for p in pts], fill=fill, outline=outline)

    def ell(a, b, c, e, fill, outline=None):
        q.ellipse([a * u, b * v, c * u, e * v], fill=fill, outline=outline)

    def line(pts, fill, width=2):
        q.line([(p[0] * u, p[1] * v) for p in pts], fill=fill, width=max(1, int(width * (h / 54.0))))

    if kind == "election":
        # 350 Congress seats, 50 x 7, with the 176-seat line drawn in
        rect(0, 0, 100, 100, (250, 247, 240))
        cols, rows = 50, 7
        gx = (w - 16.0) / cols
        gy = (h - 20.0) / rows
        for i in range(350):
            cx = 8 + (i % cols) * gx
            cy = 17 + (i // cols) * gy
            shade = (200, 194, 181) if i < 176 else (224, 219, 208)
            q.rectangle([cx, cy, cx + gx * 0.66, cy + gy * 0.62], fill=shade)
        mx = 8 + (176 / 350.0) * (w - 16.0)
        q.line([(mx, 13), (mx, h - 3)], fill=RED, width=2)
        q.text((21, 3), "350 CONGRESS SEATS", font=F(COND_B, 9), fill=INK)
        q.text((mx + 4, 3), "176 TO GOVERN", font=F(COND_B, 9), fill=RED)

    elif kind == "hormuz":
        rect(0, 0, 100, 46, (38, 46, 66))
        rect(0, 46, 100, 56, (86, 78, 84))
        rect(0, 56, 100, 100, (26, 62, 74))
        for yy in (64, 74, 86):
            line([(0, yy), (12, yy - 2), (26, yy), (40, yy - 2), (55, yy), (70, yy - 2), (85, yy), (100, yy - 2)],
                 (52, 92, 104), 1)
        rect(18, 48, 74, 58, (58, 44, 44), INK)
        rect(18, 48, 74, 50, (120, 96, 78))
        rect(58, 38, 70, 49, (226, 224, 214), INK)
        rect(60, 40, 68, 44, (60, 90, 110))
        rect(24, 40, 34, 49, (200, 198, 188))
        rect(34, 42, 40, 49, (160, 40, 36))
        poly([(40, 50), (44, 30), (48, 31), (46, 51)], (240, 140, 40))
        poly([(43, 49), (46, 28), (49, 29), (48, 50)], (250, 210, 90))
        ell(38, 20, 52, 36, (90, 86, 84))
        ell(44, 12, 62, 30, (116, 110, 106))
        ell(30, 24, 44, 38, (76, 72, 70))
        ell(76, 68, 86, 78, (18, 20, 24), (200, 60, 50))
        for a in ((81, 66), (81, 80), (73, 73), (89, 73)):
            line([(81, 73), a], (200, 60, 50), 1)

    elif kind == "taiwan":
        rect(0, 0, 100, 100, (250, 247, 240))
        rect(0, 92, 100, 100, (206, 201, 190))
        q.text((21, 2), "22 CITY AND COUNTY POSTS", font=F(COND_B, 9), fill=INK)
        bw = (w - 16.0) / 22.0
        for i in range(22):
            col = (26, 122, 74) if i < 10 else (58, 76, 104)
            q.rectangle([8 + i * bw, 16, 8 + i * bw + bw * 0.7, 42], fill=col)
        q.text((21, 46), "DPP 10", font=F(COND_B, 9), fill=(26, 122, 74))
        q.text((8 + 10 * bw, 46), "OTHERS 12", font=F(COND_B, 9), fill=(58, 76, 104))


    return im


FIGURES = {
    "myanmar": "30+",
    "cairo": "31",
    "saudi": "DOWNED",
    "ukraine": "1,200+",
    "israel": "UNITY",
    "bangladesh": "2",
    "swiss": "4",
    "quake": "M5.0",
    "flood": "2",
    "nz": "1",
    "china": "TARIFFS",
    "qatar": "P1",
}


UNITS = {
    "myanmar": "killed",
    "cairo": "dead",
    "ukraine": "downed",
    "bangladesh": "dead",
    "swiss": "ballots",
    "quake": "tremor",
    "flood": "countries",
    "nz": "seat short",
    "qatar": "grid",
}


def card_art(kind, w, h):
    """One pictogram and one key figure per card, legible at 300 px wide."""
    im = Image.new("RGB", (w * S, h * S), (252, 250, 244))
    q = Pen(im)
    ink, pale = (58, 62, 74), (232, 228, 218)
    # icon box: clear of the tally and the stamp, leaving the top band to them
    ix, iy = w * 0.07, h * 0.28
    iw, ih = w * 0.28, h * 0.70

    def X(a):
        return ix + a * iw / 100.0

    def Y(b):
        return iy + b * ih / 36.0

    def rect(a, b, c, e, fill, outline=None, width=1):
        q.rectangle([X(a), Y(b), X(c), Y(e)], fill=fill, outline=outline, width=width)

    def poly(pts, fill, outline=None):
        q.polygon([(X(p[0]), Y(p[1])) for p in pts], fill=fill, outline=outline)

    def ell(a, b, c, e, fill, outline=None):
        q.ellipse([X(a), Y(b), X(c), Y(e)], fill=fill, outline=outline)

    def line(pts, fill, width=1):
        q.line([(X(p[0]), Y(p[1])) for p in pts], fill=fill, width=width)

    def burst(cx, cy, r, col):
        pts = []
        for k in range(16):
            rr = r if k % 2 == 0 else r * 0.42
            a = k * math.pi / 8
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        poly(pts, col)

    def drone(cx, cy, rx=13, ry=8, col=ink):
        rect(cx - 5, cy - 3, cx + 5, cy + 3, col)
        for dx, dy in ((-rx, -ry), (rx, -ry), (-rx, ry), (rx, ry)):
            line([(cx, cy), (cx + dx, cy + dy)], col, 1)
            ell(cx + dx - 4, cy + dy - 2.4, cx + dx + 4, cy + dy + 2.4, pale, col)

    if kind == "myanmar":
        poly([(4, 20), (54, 8), (60, 11), (10, 26)], ink)
        poly([(18, 17), (30, 0), (36, 2), (30, 19)], ink)
        poly([(4, 20), (0, 8), (4, 6), (8, 19)], ink)
        for bx in (26, 36, 46):
            ell(bx, 29, bx + 3, 35, RED)
        burst(62, 26, 8, (214, 138, 42))
        burst(62, 26, 4.5, (246, 206, 96))

    elif kind == "cairo":
        rect(6, 24, 52, 33, (74, 78, 86), INK)
        rect(52, 26, 64, 33, (92, 96, 104), INK)
        ell(10, 32, 18, 39, (34, 36, 42))
        ell(46, 32, 54, 39, (34, 36, 42))
        poly([(24, 24), (30, 6), (35, 8), (32, 24)], (238, 132, 38))
        poly([(28, 24), (32, 12), (34, 13), (32, 24)], (252, 214, 112))
        ell(12, 2, 28, 14, (128, 124, 120))
        ell(30, 0, 48, 10, (146, 142, 138))

    elif kind == "saudi":
        poly([(26, 2), (34, 2), (34, 26), (30, 32), (26, 26)], (152, 156, 168), INK)
        poly([(26, 2), (34, 2), (30, 0)], RED)
        line([(30, 32), (40, 37)], (176, 160, 148), 1)
        line([(14, 8), (46, 26)], RED, 1.8)
        line([(46, 8), (14, 26)], RED, 1.8)
        burst(58, 20, 7, (230, 180, 60))

    elif kind == "ukraine":
        drone(40, 17)
        line([(74, 17), (90, 17)], RED, 1.6)
        poly([(92, 17), (84, 12), (84, 22)], RED)

    elif kind == "israel":
        poly([(4, 2), (48, 2), (48, 22), (24, 22), (14, 32), (16, 22), (4, 22)], (74, 78, 88))
        poly([(36, 12), (76, 12), (76, 30), (68, 30), (70, 38), (58, 30), (36, 30)],
             (238, 234, 222), (74, 78, 88))
        line([(42, 18), (68, 18)], (120, 124, 134), 1)
        line([(42, 24), (62, 24)], (120, 124, 134), 1)

    elif kind == "bangladesh":
        rect(0, 18, 36, 23, (116, 120, 128))
        rect(64, 18, 100, 23, (116, 120, 128))
        rect(8, 23, 13, 36, (116, 120, 128))
        rect(87, 23, 92, 36, (116, 120, 128))
        line([(0, 18), (36, 18)], (86, 90, 98), 1)
        line([(64, 18), (100, 18)], (86, 90, 98), 1)
        burst(46, 12, 9, (214, 138, 42))
        burst(58, 26, 6, (246, 206, 96))

    elif kind == "swiss":
        rect(24, 16, 62, 36, (40, 68, 124), INK)
        rect(27, 20, 59, 22, (250, 250, 246))
        poly([(34, 0), (52, 0), (49, 18), (37, 18)], (250, 250, 246), (120, 122, 130))
        line([(39, 8), (47, 8)], (120, 122, 130), 1)
        line([(39, 13), (45, 13)], (120, 122, 130), 1)

    elif kind == "quake":
        rect(4, 0, 76, 36, (250, 248, 240), (170, 166, 156))
        line([(8, 18), (16, 18), (20, 4), (26, 32), (32, 0), (38, 34), (44, 10), (50, 22), (58, 14), (72, 18)],
             RED, 1.4)
        line([(8, 18), (72, 18)], (200, 196, 186), 1)

    elif kind == "flood":
        poly([(14, 16), (36, 0), (58, 16)], (150, 70, 46))
        rect(20, 16, 52, 30, (214, 206, 190), INK)
        rect(30, 20, 44, 28, (72, 100, 128))
        rect(2, 27, 74, 36, (44, 96, 128))
        for yy in (30, 34):
            line([(2, yy), (24, yy - 2), (46, yy), (74, yy - 2)], (86, 140, 170), 1)

    elif kind == "nz":
        for i in range(7):
            x = 10 + i * 8.5
            if i == 6:
                rect(x, 4, x + 5.4, 32, None, (170, 60, 60), 1)
            else:
                rect(x, 4, x + 5.4, 32, (58, 88, 140))
        line([(6, 34), (74, 34)], ink, 1)

    elif kind == "china":
        for i, y in enumerate((6, 16, 26)):
            rect(6 + i * 3, y, 62 - i * 3, y + 8, (188, 74, 62) if i != 1 else (62, 108, 168), INK)
            for sx in range(12 + i * 3, 60 - i * 3, 7):
                line([(sx, y + 1), (sx, y + 7)], (60, 60, 60), 0.6)
        q.text((X(80), Y(18)), "%", font=F(COND_B, 13), fill=RED, anchor="mm")

    elif kind == "qatar":
        poly([(6, 24), (14, 14), (30, 11), (48, 11), (62, 20), (64, 28), (30, 28), (8, 28)], (188, 44, 44))
        rect(10, 2, 22, 12, (40, 42, 50))
        ell(14, 23, 26, 36, (34, 36, 42))
        ell(46, 23, 58, 36, (34, 36, 42))
        for yy in (13, 20, 27):
            line([(0, yy), (8, yy)], (150, 150, 156), 1)

    unit = UNITS.get(kind)
    big, bs = FIGURES[kind], min(13.0, h * 0.38)
    bf = F(COND_B, bs)
    while q.textlength(big, font=bf) > w * 0.55 and bs > 8:
        bs -= 0.5
        bf = F(COND_B, bs)
    # right of the band, under the stamp; a unit sits on the band floor
    base = h * 0.688 if unit else h * 0.99
    q.text((w * 0.98, base), big, font=bf, fill=INK, anchor="rs")
    if unit:
        q.text((w * 0.98, h * 0.99), unit, font=F(COND_B, 9), fill=(88, 92, 100), anchor="rs")
    return im


MAST = "Sunday 29 November 2026"
DEK = "Spain votes · Iran's Hormuz tanker claim · Taiwan's final count · 31 dead in Cairo · 30+ killed in Myanmar"
DATE_TEXT = ("All 33 items were reported on Sunday 29 November 2026; the Taiwan and Victoria elections were "
             "held on the 28th and only the 29th's count is shown. Labels: OFFICIAL (a body's own figure) · "
             "CONFIRMED (two or more outlets) · REPORTED (one outlet) · CLAIM (one side's word) · TODAY. "
             "Drawings are illustrations, not photographs; every line names its source.")


def main():
    img = Image.new("RGB", (W * S, H * S), PAPER)
    d = Pen(img)
    trash = []

    counts = {r: 0 for r in REGION_ORDER}
    for s in LEADS + CARDS:
        counts[s["region"]] += 1
    for _, reg, _ in ALSO:
        counts[reg] += 1
    total = len(LEADS) + len(CARDS) + len(ALSO)
    last_num = len(CARDS) + 3 + len(ALSO)

    # ---- top bar -------------------------------------------------------
    put(d, "THE WORLD IN ONE DAY", M, 2, F(COND_B, 11), RED)
    put(d, "SUNDAY 29 NOVEMBER 2026 · %d STORIES · %d REGIONS" % (total, len(REGION_ORDER)),
        W - M, 4, F(COND_B, 9.4), INK, "ra")

    # ---- masthead ------------------------------------------------------
    ms = 56.0
    mf = F(SERIF_B, ms)
    while measure(d, MAST, mf)[0] > W - 2 * M - 12:
        ms -= 0.5
        mf = F(SERIF_B, ms)
    put(d, MAST, W / 2, 16, mf, INK, "ma")
    ds = 12.8
    df = F(SERIF_I, ds)
    while measure(d, DEK, df)[0] > W - 2 * M - 8 and ds > 10:
        ds -= 0.5
        df = F(SERIF_I, ds)
    put(d, DEK, W / 2, 74, df, SUB, "ma")
    d.rectangle([M, 91, W - M, 93], fill=INK)
    d.rectangle([M, 95, W - M, 96], fill=INK)

    # ---- number strip --------------------------------------------------
    y0, y1 = 100, 152
    d.rectangle([M, y0, W - M, y1], fill=(244, 240, 230), outline=INK)
    n = len(STATS)
    cw = (W - 2 * M) / n
    for i, (big, lab) in enumerate(STATS):
        x = M + i * cw
        if i:
            d.rectangle([round(x), y0, round(x) + 1, y1], fill=INK)
        put(d, big, x + 8, y0 + 3, F(COND_B, 21), RED)
        block(d, lab, x + 8, y0 + 28, F(ROB, 10), INK, cw - 12, 2, 11.4, trash)

    # ---- region chips --------------------------------------------------
    y = 158
    cs = 9.8
    cf = F(COND_B, cs)
    chips = [(r + " %d" % counts[r], RCOL[r]) for r in REGION_ORDER]
    while (sum(measure(d, l, cf)[0] + 9 for l, _ in chips) + 5 * (len(chips) - 1)
           > W - 2 * M and cs > 8):
        cs -= 0.5
        cf = F(COND_B, cs)
    x = M
    for lab, col in chips:
        w, _ = chip(d, lab, x, y, cf, col, padx=4.5, pady=2)
        x += w + 5

    # ---- leads ---------------------------------------------------------
    top, gut = 178, 8
    lw = (W - 2 * M - 2 * gut) / 3
    for i, s in enumerate(LEADS):
        x = M + i * (lw + gut)
        col = RCOL[s["region"]]
        art = scene(s["scene"], int(lw), 60)
        img.paste(art, (int(round(x * S)), top * S))
        rule(d, [int(x), top, int(x + lw - 1), top + 59])
        tally(d, i + 1, x + 3, top + 3, F(COND_B, 9), col)
        sw = measure(d, s["stamp"], F(COND_B, 9))[0] + 9
        chip(d, s["stamp"], x + lw - 3 - sw, top + 3, F(COND_B, 9), (255, 255, 255), col)
        put(d, s["region"] + " · " + s["field"], x + 4, 243, F(COND_B, 9.4), col, maxw=lw - 8)
        yy = block(d, s["head"], x + 4, 256, F(COND_B, 16.4), INK, lw - 8, 2, 17.5, trash)
        yy = block(d, s["body"], x + 4, yy + 1, F(ROB, 11), (40, 43, 50), lw - 8, 3, 11.8, trash)
        put(d, "WHY IT MATTERS", x + 4, yy + 3, F(COND_B, 8.8), RED)
        block(d, s["why"], x + 4, yy + 13, F(ROB_I, 9.6), (62, 66, 76), lw - 8, 2, 10.8, trash)
        put(d, s["src"], x + 4, 364, F(ROB, 8.4), (120, 122, 130), maxw=lw - 8)

    # ---- cards ---------------------------------------------------------
    cy, ch, gap = 376, 128, 4
    cw4 = (W - 2 * M - 3 * gap) / 4
    for idx, s in enumerate(CARDS):
        r, c = divmod(idx, 4)
        x = M + c * (cw4 + gap)
        y = cy + r * (ch + gap)
        col = RCOL[s["region"]]
        d.rectangle([x, y, x + cw4 - 1, y + ch - 1], fill=(252, 250, 244), outline=(150, 146, 136))
        art = card_art(s["scene"], int(cw4) - 2, 34)
        img.paste(art, (int(round((x + 1) * S)), int(round((y + 1) * S))))
        tally(d, idx + 4, x + 3, y + 4, F(COND_B, 8.6), col)
        sw = measure(d, s["stamp"], F(COND_B, 8.6))[0] + 9
        chip(d, s["stamp"], x + cw4 - 4 - sw, y + 2, F(COND_B, 8.6), (255, 255, 255), col, pady=1.5)
        srf = F(ROB, 8.2)
        srw = measure(d, s["src"], srf)[0]
        put(d, s["src"], x + cw4 - 4, y + 37, srf, (104, 108, 116), "ra")
        put(d, s["region"] + " · " + s["field"], x + 4, y + 37, F(COND_R, 8.8), col,
            maxw=cw4 - 12 - srw)
        yy = block(d, s["head"], x + 4, y + 46, F(COND_B, 15), INK, cw4 - 8, 2, 15.7, trash)
        block(d, s["body"], x + 4, yy, F(ROB, 11), (54, 58, 66), cw4 - 8, 4, 11.0, trash)

    # ---- bottom: zoom map, world inset, UTC strip, also list -----------
    by, bh = 772, 194
    mw = 300
    d.rectangle([M, by, W - M, by + bh], fill=(250, 248, 242), outline=INK)
    d.rectangle([M + mw, by, M + mw + 1, by + bh], fill=INK)
    put(d, "WHERE IT HAPPENED · NUMBERS 1–15", M + 5, by + 2, F(COND_B, 9), INK)
    put(d, "WORLD INSET · 11–13", M + mw - 6, by + 3, F(COND_R, 6.6), (120, 122, 130), "ra")
    far = (11, 12, 13)
    mp = draw_map(288, 118, ZOOM, [p for p in PINS if p[2] not in far])
    img.paste(mp, ((M + 6) * S, (by + 13) * S))
    put(d, "EUROPE · AFRICA · ASIA", M + 12, by + 112, F(COND_R, 6.4), (126, 120, 108))
    loc = draw_map(120, 58, WORLD, [p for p in PINS if p[2] in far], numsize=6.4, frame=ZOOM)
    img.paste(loc, ((M + 174) * S, (by + 133) * S))
    put(d, "THE DAY IN UTC", M + 5, by + 133, F(COND_B, 9), INK)
    ty = by + 143
    for t, ev in TIMELINE:
        put(d, t, M + 5, ty, F(COND_B, 9), RED)
        block(d, ev, M + 42, ty, F(ROB, 8.8), (54, 58, 66), 130, 1, 9.0, trash)
        ty += 9.0

    ax = M + mw + 8
    aw = W - M - ax - 4
    cols = 3
    cwid = (aw - (cols - 1) * 8) / cols
    per = 6
    pitch = (bh - 22) / per
    put(d, "ALSO ON SUNDAY 29 NOVEMBER — %d MORE DATED STORIES" % len(ALSO),
        ax, by + 4, F(COND_B, 9), INK)
    put(d, "numbers 16–%d · every line names its source" % last_num,
        ax + aw, by + 5, F(ROB, 8.4), (120, 122, 130), "ra")
    for k, (text, reg, src) in enumerate(ALSO):
        ci, row = divmod(k, per)
        x = ax + ci * (cwid + 8)
        if ci:
            d.rectangle([x - 4, by + 14, x - 3, by + bh - 6], fill=INK)
        yy = by + 16 + row * pitch
        put(d, str(k + 16), x, yy, F(COND_B, 9.4), RCOL[reg])
        block(d, text + " (" + src + ")", x + 16, yy, F(ROB, 10), (48, 52, 60),
              cwid - 16, 2, 11.4, trash)

    # ---- date check ----------------------------------------------------
    dy = 968
    d.rectangle([M, dy, W - M, 992], fill=(248, 244, 234), outline=INK)
    lw_, _ = chip(d, "DATE CHECK", M + 1, dy + 1, F(COND_B, 9.4), RED, padx=6, pady=3)
    block(d, DATE_TEXT, M + lw_ + 8, dy + 2, F(ROB, 9.4), (44, 48, 56),
          W - 2 * M - lw_ - 14, 2, 10.4, trash)

    # ---- footer --------------------------------------------------------
    put(d, "THE WORLD IN ONE DAY · SUNDAY 29 NOVEMBER 2026 · %d STORIES, %d REGIONS · DRAWN AND SET AS ONE PAGE"
        % (total, len(REGION_ORDER)), M, 998, F(ROB, 8), (120, 122, 130))
    put(d, "WORLD NEWS / ONE DAY / ONE PAGE", W - M, 998, F(COND_B, 8), RED, "ra")

    img = img.resize((W, H), Image.LANCZOS)
    out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True, compress_level=9)
    print("wrote", out, img.size, total, "stories")
    if trash:
        print("TRUNCATED:", "; ".join(trash))
    if DROPPED:
        print("DROPPED:", "; ".join(DROPPED))


ZOOM = (-22.0, 148.0, -10.0, 62.0)
WORLD = (-190.0, 190.0, -62.0, 88.0)


def draw_map(w, h, box, pins, numsize=7.4, frame=None):
    """Project the committed coastlines into box; number each pin with a leader."""
    im = Image.new("RGB", (w * S, h * S), (246, 243, 234))
    q = Pen(im)
    lon0, lon1, lat0, lat1 = box
    sx, sy = w / (lon1 - lon0), h / (lat1 - lat0)

    def proj(lon, lat):
        return ((lon - lon0) * sx, (lat1 - lat) * sy)

    for ring in coast.rings():
        pts = [proj(a, b) for a, b in ring]
        if max(p[0] for p in pts) < -2 or min(p[0] for p in pts) > w + 2:
            continue
        if max(p[1] for p in pts) < -2 or min(p[1] for p in pts) > h + 2:
            continue
        q.polygon(pts, fill=(205, 199, 185))

    q.rectangle([0.5, 0.5, w - 1.5, h - 1.5], outline=(158, 152, 138), width=0.7)
    if frame:
        a, b = proj(frame[0], frame[3]), proj(frame[1], frame[2])
        q.rectangle([a[0], a[1], b[0], b[1]], outline=RED, width=0.9)

    bf = F(COND_B, numsize)
    bh = numsize + 4.6
    dots = [proj(lon, lat) for lon, lat, _ in pins]
    placed = []
    spots = []
    for (lon, lat, num), (px, py) in zip(pins, dots):
        q.ellipse([px - 1.0, py - 1.0, px + 1.0, py + 1.0], fill=(120, 30, 30))
        s = str(num)
        bw = q.textlength(s, font=bf) + 4.6
        spot = None
        for rad in (8, 11, 15, 19, 24, 29, 35, 42, 50, 58):
            for k in range(24):
                a = -math.pi / 2 + k * 2 * math.pi / 24
                cx, cy = px + rad * math.cos(a), py + rad * math.sin(a)
                x0, y0 = cx - bw / 2, cy - bh / 2
                if x0 < 1 or y0 < 1 or x0 + bw > w - 1 or y0 + bh > h - 1:
                    continue
                if any(x0 < o[2] + 1.2 and o[0] < x0 + bw + 1.2 and
                       y0 < o[3] + 1.2 and o[1] < y0 + bh + 1.2 for o in placed):
                    continue
                if any(x0 - 1 <= dx <= x0 + bw + 1 and y0 - 1 <= dy <= y0 + bh + 1
                       for dx, dy in dots):
                    continue
                spot = (x0, y0)
                break
            if spot:
                break
        if spot is None:
            spot = (min(max(px - bw / 2, 1), w - 1 - bw), min(max(py - bh / 2, 1), h - 1 - bh))
        placed.append((spot[0], spot[1], spot[0] + bw, spot[1] + bh))
        spots.append((px, py, s, bw, spot))
    for px, py, s, bw, (x0, y0) in spots:
        cx, cy = x0 + bw / 2, y0 + bh / 2
        if math.hypot(cx - px, cy - py) > 3.0:
            q.line([(px, py), (cx, cy)], fill=(150, 120, 110), width=0.7)
        q.rectangle([x0, y0, x0 + bw, y0 + bh], fill=RED)
        q.text((cx, cy + 0.3), s, font=bf, fill=(255, 255, 255), anchor="mm")
    return im


if __name__ == "__main__":
    main()
