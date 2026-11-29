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

W = H = 1024
M = 12
PAPER = (250, 247, 239)
INK = (20, 22, 27)
SUB = (72, 77, 88)
RULE = (196, 190, 176)
RED = (183, 38, 38)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), max(5, int(round(size))))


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
    """Word gap in pixels. Under ~3 px the rasteriser eats it and words touch."""
    return max(2.4, f.getlength(" ") * 1.35)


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
    """One line drawn word by word, so no two words can ever touch."""
    wd, ws, gap = measure(d, text, f, maxw)
    if anchor[0] == "m":
        x -= wd / 2.0
    elif anchor[0] == "r":
        x -= wd
    for w in ws:
        d.text((round(x), y), w, font=f, fill=fill)
        x += d.textlength(w, font=f) + gap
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
        cx = x
        for w in ln:
            d.text((round(cx), y + i * lh), w, font=f, fill=fill)
            cx += d.textlength(w, font=f) + gap
    return y + len(lines) * lh


def chip(d, label, x, y, f, bg, fg=(255, 255, 255), padx=4, pady=2):
    w = measure(d, label, f)[0] + 2 * padx
    h = f.size + 2 * pady
    d.rectangle([x, y, x + w, y + h], fill=bg)
    put(d, label, x + w / 2, y + pady + 1, f, fg, "ma")
    return w, h


def tally(d, num, x, y, f, col):
    """Small numbered tag: 1-15 on the pictured stories, 16+ in the list."""
    s = str(num)
    w = d.textlength(s, font=f) + 6
    h = f.size + 4
    d.rectangle([x, y, x + w, y + h], fill=col)
    d.text((round(x + w / 2), round(y + h / 2) + 1), s, font=f, fill=(255, 255, 255), anchor="mm")
    return w, h


def rule(d, box, col=INK, wd=1):
    d.rectangle(box, outline=col, width=wd)


def tint(col, k):
    return tuple(max(0, min(255, int(c * k))) for c in col)


def scene(kind, w, h):
    im = Image.new("RGB", (w, h), (236, 232, 220))
    q = ImageDraw.Draw(im)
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

    elif kind == "myanmar":
        rect(0, 0, 100, 62, (226, 160, 92))
        rect(0, 62, 100, 100, (120, 96, 64))
        poly([(10, 78), (22, 78), (22, 52), (16, 36), (10, 52)], (206, 168, 76), (120, 90, 40))
        rect(13, 48, 19, 78, (188, 148, 64))
        ell(14, 28, 18, 36, (222, 188, 100))
        poly([(40, 80), (58, 80), (58, 50), (49, 38), (40, 50)], (198, 160, 72), (118, 88, 38))
        ell(46, 30, 52, 38, (220, 186, 98))
        rect(70, 40, 96, 82, (144, 120, 88), (90, 74, 54))
        rect(76, 48, 90, 60, (60, 50, 40))
        ell(42, 10, 56, 30, (86, 82, 78))
        ell(48, 2, 70, 24, (110, 104, 98))
        ell(34, 6, 46, 20, (96, 92, 88))
        poly([(64, 8), (78, 12), (88, 12), (88, 15), (76, 16), (64, 12)], (40, 42, 48))
        line([(84, 22), (96, 40)], (240, 190, 100), 1)

    elif kind == "cairo":
        rect(0, 0, 100, 58, (64, 54, 62))
        rect(0, 58, 100, 100, (74, 72, 70))
        rect(0, 74, 100, 78, (230, 228, 220))
        rect(0, 78, 100, 100, (58, 56, 56))
        rect(8, 62, 46, 78, (232, 230, 222), INK)
        rect(8, 62, 46, 66, (160, 156, 148))
        rect(30, 52, 38, 64, (120, 118, 112))
        poly([(40, 74), (46, 56), (50, 57), (47, 76)], (250, 170, 40))
        poly([(44, 74), (48, 52), (52, 53), (50, 75)], (255, 220, 90))
        for cx, cy, r in ((40, 40, 14), (50, 34, 10), (32, 44, 9)):
            ell(cx - r, cy - r, cx + r, cy + r, (72, 68, 66))
        rect(56, 64, 78, 78, (242, 240, 232), INK)
        rect(56, 68, 78, 71, (200, 40, 40))
        ell(60, 74, 65, 78, (40, 40, 44))
        ell(70, 74, 75, 78, (40, 40, 44))
        rect(84, 46, 86, 78, (90, 90, 96))
        rect(82, 46, 88, 50, (220, 220, 214))

    elif kind == "saudi":
        rect(0, 0, 100, 58, (24, 28, 44))
        rect(0, 58, 100, 100, (46, 48, 58))
        for bx, bw, bh in ((4, 10, 26), (16, 8, 36), (26, 12, 20), (40, 7, 30), (49, 11, 24), (62, 8, 34), (72, 12, 22), (86, 10, 30)):
            rect(bx, 58 - bh, bx + bw, 58, (34, 38, 52))
            for wy in range(58 - bh + 3, 56, 5):
                rect(bx + 2, wy, bx + bw - 2, wy + 1, (210, 188, 110))
        line([(18, 92), (58, 8)], (238, 206, 120), 2)
        line([(18, 92), (58, 8)], (255, 240, 190), 1)
        ell(54, 4, 64, 14, (255, 226, 130))
        ell(54, 4, 64, 14, (255, 246, 210))
        poly([(76, 88), (86, 88), (84, 80), (78, 80)], (70, 82, 60))
        line([(78, 80), (74, 70)], (86, 96, 74), 2)
        line([(84, 80), (88, 70)], (86, 96, 74), 2)

    elif kind == "ukraine":
        rect(0, 0, 100, 60, (32, 34, 50))
        rect(0, 60, 100, 100, (52, 50, 54))
        rect(4, 44, 9, 92, (96, 94, 92))
        rect(12, 36, 18, 92, (110, 106, 102))
        rect(22, 50, 27, 92, (88, 86, 84))
        rect(30, 40, 36, 92, (104, 100, 96))
        rect(38, 56, 48, 92, (120, 116, 110))
        ell(40, 26, 56, 46, (226, 120, 34))
        poly([(46, 52), (50, 20), (54, 22), (51, 54)], (250, 170, 50))
        ell(50, 4, 70, 26, (78, 74, 72))
        ell(58, 0, 82, 20, (98, 92, 88))
        ell(38, 6, 52, 22, (86, 82, 80))
        poly([(60, 12), (74, 16), (84, 16), (84, 19), (72, 20), (60, 16)], (28, 30, 36))
        rect(84, 20, 98, 24, (60, 62, 70))
        rect(88, 16, 94, 20, (60, 62, 70))

    elif kind == "israel":
        rect(0, 0, 100, 100, (228, 232, 238))
        rect(0, 74, 100, 100, (176, 178, 184))
        for cx in (19, 81):
            rect(cx - 11, 30, cx + 11, 66, (56, 60, 70))
            ell(cx - 7, 9, cx + 7, 25, (56, 60, 70))
            rect(cx - 9, 25, cx + 9, 46, (56, 60, 70))
        rect(5, 55, 95, 65, (152, 114, 76), INK)
        rect(9, 65, 91, 73, (118, 86, 56), INK)
        rect(33, 47, 67, 56, (250, 246, 234), (120, 110, 92))
        line([(39, 51), (61, 51)], (150, 152, 158), 1)

    elif kind == "bangladesh":
        rect(0, 0, 100, 64, (218, 214, 198))
        rect(0, 64, 100, 100, (86, 120, 128))
        for i in range(4):
            x = 4 + i * 24
            poly([(x, 46), (x + 22, 46), (x + 22, 52), (x + 18, 52), (x + 18, 66), (x + 4, 66), (x + 4, 52), (x, 52)],
                 (170, 172, 168), (90, 92, 90))
            line([(x, 46), (x + 22, 52)], (120, 122, 120), 1)
            line([(x, 52), (x + 22, 46)], (120, 122, 120), 1)
        rect(0, 64, 100, 68, (140, 140, 136))
        for cx in (10, 18, 26, 40, 52, 62, 74):
            ell(cx, 74, cx + 5, 90, (46, 50, 60))
        poly([(58, 66), (64, 62), (72, 64), (78, 60), (82, 64), (76, 68), (66, 70)], (210, 210, 206))
        ell(66, 62, 76, 72, (120, 120, 118))
        rect(84, 76, 98, 90, (36, 60, 120), INK)
        ell(88, 84, 93, 89, (250, 250, 250))

    elif kind == "swiss":
        rect(0, 0, 100, 46, (176, 208, 232))
        poly([(0, 52), (20, 18), (34, 40), (48, 12), (66, 44), (80, 24), (100, 50), (100, 62), (0, 62)], (248, 248, 246))
        poly([(0, 56), (18, 26), (30, 46), (44, 20), (60, 48), (78, 30), (100, 54), (100, 64), (0, 64)], (206, 210, 214))
        rect(0, 62, 100, 100, (98, 142, 78))
        for i in range(4):
            bx = 38 + (i % 2) * 18
            by = 62 + (i // 2) * 18
            rect(bx, by, bx + 15, by + 17, (250, 250, 248), (70, 70, 76))
            line([(bx + 3, by + 4), (bx + 12, by + 4)], (110, 110, 116), 1)
            line([(bx + 3, by + 13), (bx + 9, by + 13)], (110, 110, 116), 1)
            line([(bx + 5, by + 8), (bx + 9, by + 12)], (190, 40, 40), 1)
            line([(bx + 9, by + 8), (bx + 5, by + 12)], (190, 40, 40), 1)
        rect(12, 66, 30, 86, (34, 88, 170), INK)
        rect(14, 68, 28, 72, (246, 243, 235))
        ell(78, 12, 84, 18, (250, 210, 90))
        for a, b in (((80, 8), (88, 2)), ((84, 14), (92, 12)), ((74, 16), (70, 8))):
            line([a, b], (250, 220, 120), 1)

    elif kind == "quake":
        rect(0, 0, 100, 60, (226, 206, 180))
        rect(0, 60, 100, 100, (120, 112, 102))
        for bx, bw, bh in ((4, 12, 40), (18, 9, 28), (30, 14, 50), (46, 8, 34), (56, 16, 44), (74, 10, 26), (86, 11, 38)):
            rect(bx, 60 - bh, bx + bw, 60, (72, 72, 80))
            for wy in range(60 - bh + 4, 58, 6):
                rect(bx + 2, wy, bx + bw - 2, wy + 1, (220, 200, 130))
        poly([(0, 84), (12, 80), (24, 86), (38, 78), (50, 88), (64, 80), (78, 87), (90, 79), (100, 86), (100, 100), (0, 100)], (60, 56, 52))
        line([(0, 84), (12, 80), (24, 86), (38, 78), (50, 88), (64, 80), (78, 87), (90, 79), (100, 86)], (30, 28, 28), 1)
        rect(4, 66, 34, 80, (250, 248, 240), (40, 40, 40))
        line([(6, 76), (10, 70), (14, 78), (18, 66), (22, 78), (26, 72), (30, 76)], (200, 40, 40), 1)

    elif kind == "boat":
        rect(0, 0, 100, 50, (188, 210, 226))
        rect(0, 50, 100, 100, (36, 78, 96))
        for yy in (62, 74, 88):
            line([(0, yy), (18, yy - 2), (36, yy), (54, yy - 2), (72, yy), (90, yy - 2), (100, yy)], (58, 104, 122), 1)
        poly([(30, 70), (74, 70), (68, 84), (36, 84)], (54, 64, 78), INK)
        rect(38, 64, 64, 70, (230, 226, 214))
        for cx in (40, 47, 54, 61):
            ell(cx, 58, cx + 4, 66, (52, 56, 66))
        ell(84, 26, 92, 34, (60, 66, 78))
        rect(80, 18, 96, 22, (70, 76, 88))
        line([(86, 34), (86, 56)], (40, 40, 44), 1)
        ell(84, 54, 88, 58, (220, 60, 50))
        ell(80, 44, 98, 52, (202, 222, 236))

    elif kind == "flood":
        rect(0, 0, 100, 54, (150, 168, 176))
        poly([(0, 44), (18, 16), (34, 38), (50, 10), (68, 40), (84, 20), (100, 44), (100, 54), (0, 54)], (110, 116, 126))
        rect(0, 54, 100, 100, (110, 92, 62))
        for yy in (66, 80, 94):
            line([(0, yy), (20, yy - 2), (40, yy), (60, yy - 2), (80, yy), (100, yy)], (78, 66, 48), 1)
        rect(10, 46, 30, 66, (216, 208, 190), (90, 80, 66))
        poly([(8, 46), (20, 34), (32, 46)], (150, 70, 46))
        rect(40, 50, 56, 66, (206, 198, 180), (90, 80, 66))
        poly([(38, 50), (48, 40), (58, 50)], (150, 70, 46))
        poly([(62, 70), (88, 70), (84, 80), (66, 80)], (230, 110, 40), INK)
        for cx in (68, 74, 80):
            ell(cx, 60, cx + 4, 68, (52, 56, 66))
        for xx in range(0, 100, 9):
            line([(xx, 0), (xx - 4, 12)], (200, 214, 220), 1)

    elif kind == "nz":
        rect(0, 0, 100, 58, (198, 220, 236))
        rect(0, 58, 100, 100, (128, 150, 110))
        poly([(12, 60), (30, 26), (48, 60)], (226, 224, 214), (120, 120, 120))
        rect(22, 40, 38, 60, (236, 232, 220), INK)
        rect(24, 44, 36, 48, (110, 86, 60))
        for cx in (26, 30, 34):
            rect(cx, 50, cx + 3, 58, (250, 246, 236), (170, 164, 150))
        for i in range(9):
            cx = 18 + i * 8
            if i == 8:
                rect(cx, 68, cx + 6, 88, None, (40, 42, 50), 2)
            else:
                rect(cx, 78, cx + 6, 88, (180, 50, 50))
                rect(cx, 70, cx + 6, 77, (36, 70, 150))
        rect(12, 90, 88, 94, (80, 80, 86))

    elif kind == "china":
        rect(0, 0, 100, 58, (196, 214, 226))
        rect(0, 58, 100, 100, (60, 78, 92))
        rect(4, 50, 96, 62, (52, 58, 66), INK)
        for i, c in enumerate([(180, 52, 48), (36, 80, 160), (200, 130, 40), (60, 120, 90), (180, 52, 48)]):
            rect(6 + i * 18, 36, 20 + i * 18, 51, c, INK)
        rect(62, 20, 63, 52, (90, 90, 96))
        rect(63, 21, 78, 33, (200, 32, 44), INK)
        ell(65, 23, 70, 28, (250, 210, 76))
        poly([(84, 66), (90, 56), (96, 66)], (200, 50, 50))
        poly([(82, 90), (88, 76), (94, 90)], (230, 190, 60))

    elif kind == "qatar":
        rect(0, 0, 100, 50, (64, 52, 78))
        rect(0, 50, 100, 100, (58, 54, 52))
        rect(0, 50, 100, 56, (96, 88, 80))
        for xx in (8, 34, 66, 92):
            rect(xx, 10, xx + 2, 48, (130, 130, 136))
            rect(xx - 3, 8, xx + 5, 11, (250, 240, 200))
        poly([(10, 68), (34, 62), (52, 64), (56, 70), (34, 74), (12, 74)], (196, 40, 44), INK)
        ell(26, 58, 38, 68, (30, 32, 38))
        rect(48, 64, 58, 70, (196, 40, 44))
        ell(14, 72, 22, 80, (28, 30, 34))
        ell(44, 72, 52, 80, (28, 30, 34))
        rect(58, 58, 72, 62, (230, 226, 214))
        rect(74, 56, 76, 62, (200, 40, 40))
        rect(78, 54, 86, 58, (240, 238, 230))
        rect(80, 66, 96, 68, (240, 240, 236))

    return im


MAST = "Sunday 29 November 2026"
DEK = "Spain votes · Iran's Hormuz tanker claim · Taiwan's final count · 31 dead in Cairo · 30+ killed in Myanmar"
DATE_TEXT = ("All 33 items were reported on Sunday 29 November 2026; the Taiwan and Victoria elections were "
             "held on the 28th and only the 29th's count is shown. Labels: OFFICIAL (a body's own figure) · "
             "CONFIRMED (two or more outlets) · REPORTED (one outlet) · CLAIM (one side's word) · TODAY. "
             "Drawings are illustrations, not photographs; every line names its source.")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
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
    mf = F(SERIF_B, 56)
    while measure(d, MAST, mf)[0] > W - 2 * M - 12:
        mf = F(SERIF_B, mf.size - 1)
    put(d, MAST, W / 2, 16, mf, INK, "ma")
    df = F(SERIF_I, 12.8)
    while measure(d, DEK, df)[0] > W - 2 * M - 8 and df.size > 10:
        df = F(SERIF_I, df.size - 0.5)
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
    cf = F(COND_B, 9.8)
    chips = [(r + " %d" % counts[r], RCOL[r]) for r in REGION_ORDER]
    while sum(measure(d, l, cf)[0] + 9 for l, _ in chips) + 5 * (len(chips) - 1) > W - 2 * M and cf.size > 8:
        cf = F(COND_B, cf.size - 0.5)
    x = M
    for lab, col in chips:
        w, _ = chip(d, lab, x, y, cf, col, padx=4.5, pady=2)
        x += w + 5

    # ---- leads ---------------------------------------------------------
    top, lh, gut = 178, 194, 8
    lw = (W - 2 * M - 2 * gut) / 3
    for i, s in enumerate(LEADS):
        x = M + i * (lw + gut)
        col = RCOL[s["region"]]
        art = scene(s["scene"], int(lw), 60)
        img.paste(art, (int(x), top))
        rule(d, [int(x), top, int(x + lw - 1), top + 59])
        tally(d, i + 1, x + 3, top + 3, F(COND_B, 9), col)
        sw = measure(d, s["stamp"], F(COND_B, 9))[0] + 9
        chip(d, s["stamp"], x + lw - 3 - sw, top + 3, F(COND_B, 9), (255, 255, 255), col)
        put(d, s["region"] + " · " + s["field"], x + 4, 243, F(COND_B, 9.4), col, maxw=lw - 8)
        yy = block(d, s["head"], x + 4, 256, F(COND_B, 16.4), INK, lw - 8, 2, 17.5, trash)
        yy = block(d, s["body"], x + 4, yy + 1, F(ROB, 10.4), (40, 43, 50), lw - 8, 3, 11.8, trash)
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
        art = scene(s["scene"], int(cw4) - 2, 30)
        img.paste(art, (int(x) + 1, int(y) + 1))
        tally(d, idx + 4, x + 3, y + 4, F(COND_B, 8.6), col)
        sw = measure(d, s["stamp"], F(COND_B, 8.6))[0] + 9
        chip(d, s["stamp"], x + cw4 - 4 - sw, y + 4, F(COND_B, 8.6), (255, 255, 255), col)
        srf = F(ROB, 8.2)
        srw = measure(d, s["src"], srf)[0]
        put(d, s["src"], x + cw4 - 4, y + 32, srf, (104, 108, 116), "ra")
        put(d, s["region"] + " · " + s["field"], x + 4, y + 32, F(COND_R, 8.8), col,
            maxw=cw4 - 12 - srw)
        yy = block(d, s["head"], x + 4, y + 42, F(COND_B, 15), INK, cw4 - 8, 2, 15.7, trash)
        block(d, s["body"], x + 4, yy + 1, F(ROB, 11), (54, 58, 66), cw4 - 8, 4, 12.0, trash)

    # ---- bottom: map, UTC strip, also list ------------------------------
    by, bh = 772, 174
    mw = 300
    d.rectangle([M, by, W - M, by + bh], fill=(250, 248, 242), outline=INK)
    d.rectangle([M + mw, by, M + mw + 1, by + bh], fill=INK)
    put(d, "WHERE IT HAPPENED · NUMBERS 1–15", M + 5, by + 3, F(COND_B, 9), INK)
    mp = draw_map(mw - 12, 88, PINS)
    img.paste(mp, (M + 6, by + 14))
    put(d, "THE DAY IN UTC", M + 5, by + 104, F(COND_B, 9), INK)
    ty = by + 116
    for t, ev in TIMELINE:
        put(d, t, M + 5, ty, F(COND_B, 9.2), RED)
        block(d, ev, M + 44, ty, F(ROB, 9.2), (54, 58, 66), mw - 50, 1, 9.6, trash)
        ty += 9.6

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
    dy = 950
    d.rectangle([M, dy, W - M, 992], fill=(248, 244, 234), outline=INK)
    lw_, _ = chip(d, "DATE CHECK", M + 1, dy + 1, F(COND_B, 10), RED, padx=7, pady=4)
    block(d, DATE_TEXT, M + lw_ + 8, dy + 3, F(ROB, 9.6), (44, 48, 56),
          W - 2 * M - lw_ - 14, 2, 10.8, trash)

    # ---- footer --------------------------------------------------------
    put(d, "THE WORLD IN ONE DAY · SUNDAY 29 NOVEMBER 2026 · %d STORIES, %d REGIONS · DRAWN AND SET AS ONE PAGE"
        % (total, len(REGION_ORDER)), M, 998, F(ROB, 8), (120, 122, 130))
    put(d, "WORLD NEWS / ONE DAY / ONE PAGE", W - M, 998, F(COND_B, 8), RED, "ra")

    out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True, compress_level=9)
    print("wrote", out, img.size, total, "stories")
    if trash:
        print("TRUNCATED:", "; ".join(trash))
    if DROPPED:
        print("DROPPED:", "; ".join(DROPPED))


def draw_map(w, h, pins):
    im = Image.new("RGB", (w, h), (246, 243, 234))
    q = ImageDraw.Draw(im)
    land = [
        [(-168, 65), (-140, 70), (-100, 72), (-80, 68), (-60, 50), (-75, 25), (-95, 18), (-115, 30), (-125, 48), (-140, 60)],
        [(-80, 10), (-60, 10), (-35, -5), (-40, -25), (-55, -35), (-70, -55), (-75, -40), (-80, -20)],
        [(-10, 36), (0, 45), (10, 55), (25, 70), (40, 65), (40, 45), (30, 40), (15, 37)],
        [(-17, 15), (0, 35), (30, 32), (40, 15), (50, 12), (42, -10), (35, -30), (20, -35), (10, -5), (-10, 5)],
        [(30, 45), (60, 70), (100, 75), (140, 65), (160, 60), (150, 45), (140, 35), (120, 22), (105, 10), (95, 20), (80, 25), (60, 25), (45, 35)],
        [(113, -22), (130, -12), (145, -15), (153, -28), (145, -38), (125, -34), (115, -30)],
        [(95, 5), (120, 2), (130, -6), (115, -9), (100, -4)],
        [(166, -35), (178, -38), (174, -47), (166, -45)],
        [(-52, 60), (-20, 60), (-18, 76), (-40, 82), (-58, 76)],
        [(-11, 50), (2, 51), (0, 58), (-6, 58)],
        [(130, 31), (141, 35), (145, 42), (140, 45), (132, 34)],
        [(43, -13), (50, -15), (49, -25), (44, -25)],
        [(172, -34), (178, -38), (174, -42), (170, -38)],
    ]

    pad = 10.0

    def proj(lon, lat):
        return (pad + (lon + 180.0) * (w - 2 * pad) / 360.0,
                pad + (90.0 - lat) * (h - 2 * pad) / 180.0)

    for pts in land:
        q.polygon([proj(a, b) for a, b in pts], fill=(208, 203, 191), outline=(156, 151, 139))

    nf = F(COND_B, 7.4)
    r = 5.0
    need = 2 * r + 1.0
    placed = []
    angles = 16
    for lon, lat, num in pins:
        px, py = proj(lon, lat)
        spot = None
        for rad in (0.0, 6.0, 12.0, 19.0, 27.0, 36.0, 46.0, 58.0):
            for k in range(angles if rad else 1):
                a = -math.pi / 2 + k * 2 * math.pi / angles
                cx, cy = px + rad * math.cos(a), py + rad * math.sin(a)
                if not (r + 1 <= cx <= w - r - 1 and r + 1 <= cy <= h - r - 1):
                    continue
                if all(math.hypot(cx - ox, cy - oy) >= need for ox, oy in placed):
                    spot = (cx, cy)
                    break
            if spot:
                break
        if spot is None:
            spot = (min(max(px, r + 1), w - r - 1), min(max(py, r + 1), h - r - 1))
        cx, cy = spot
        placed.append(spot)
        q.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6], fill=(90, 24, 24))
        if math.hypot(cx - px, cy - py) > 1.5:
            q.line([(px, py), (cx, cy)], fill=(120, 30, 30))
        q.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255))
        q.text((cx, cy + 0.5), str(num), font=nf, fill=(255, 255, 255), anchor="mm")
    return im


if __name__ == "__main__":
    main()
