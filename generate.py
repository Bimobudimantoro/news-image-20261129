#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news page.

Pure Pillow, fixed data, no clock and no randomness: two runs write identical
bytes.  Layout: masthead, six-number strip, region chips, three illustrated
leads, twelve illustrated cards, world map, UTC strip, twenty-five "also on
Sunday" lines and a date check.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 12
PAPER = (250, 247, 239)
INK = (20, 22, 27)
SUB = (72, 77, 88)
RULE = (196, 190, 176)
RED = (183, 38, 38)
FD = "/system/fonts"


def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), max(5, int(size)))


SERIF_B = "NotoSerif-Bold.ttf"
SERIF_I = "NotoSerif-Italic.ttf"
COND_B = "RobotoCondensed-Bold.ttf"
COND_R = "RobotoCondensed-Regular.ttf"
ROB = "Roboto-Regular.ttf"
ROB_L = "Roboto-Light.ttf"
ROB_B = "Roboto-Bold.ttf"
ROB_I = "Roboto-Italic.ttf"
ROB_M = "Roboto-Medium.ttf"

REGIONS = [
    ("EUROPE", 13, (36, 87, 179)),
    ("MIDDLE EAST", 6, (194, 98, 26)),
    ("EAST ASIA", 2, (116, 66, 176)),
    ("S. ASIA", 4, (27, 122, 110)),
    ("SE ASIA", 3, (35, 130, 74)),
    ("N. AMERICA", 4, (194, 52, 52)),
    ("LATIN AM.", 3, (176, 58, 110)),
    ("AFRICA", 2, (154, 106, 18)),
    ("OCEANIA", 3, (22, 128, 143)),
]
RCOL = {r[0]: r[2] for r in REGIONS}

LEADS = [
    dict(region="EUROPE", field="SPAIN · SNAP ELECTION", scene="election",
         head="Spain votes in a snap election as the far right eyes power",
         body="Some 38 million voters choose 350 Congress seats; 176 are needed for a majority. PM Pedro Sánchez called the vote after MPs rejected his housing-law changes. Polls put Feijóo's PP first and Vox third, with a PP–Vox pact possible.",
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
    ("UK net migration falls to lowest since 1997, excluding the pandemic", "EUROPE", "ONS · Reuters"),
    ("Fourteen found dead on a migrant boat off the Canary Islands", "EUROPE", "Reuters"),
    ("Google halts a Belgian AI data centre after a permit order", "EUROPE", "Guardian"),
    ("Depardieu ordered to stand trial for rape and assault", "EUROPE", "AFP"),
    ("Canada's top court largely upholds Quebec's secularism law", "N. AMERICA", "DW"),
    ("Campaign to oust Trump's ambassador reaches Canada's Parliament", "N. AMERICA", "Guardian"),
    ("Norse Atlantic files for bankruptcy as fuel costs bite", "EUROPE", "DW"),
    ("Serbia arrests the owner of Informer TV", "EUROPE", "DW"),
    ("Dutch customs seize 26 endangered turtles from luggage", "EUROPE", "DW"),
    ("Swiss tourist killed, British and Americans hurt by elephants", "AFRICA", "Guardian"),
    ("Costa Rica bars the UN rapporteur on Palestinian territories", "LATIN AM.", "Guardian"),
    ("EU budget summit deepens divisions among member states", "EUROPE", "DW"),
    ("Gukesh and Sindarov draw game 4; title match level 2-2", "S. ASIA", "Guardian"),
    ("Spain and Italy meet in the Davis Cup final", "EUROPE", "Sky · Olympics"),
    ("Brentford thrash Manchester United 4-0 at Old Trafford", "EUROPE", "BBC Sport"),
    ("Strobe Talbott, diplomat and journalist, dies", "N. AMERICA", "NPR"),
    ("Fireworks from a Myanmar balloon fall into a festival crowd", "SE ASIA", "Al Jazeera"),
    ("Pakistan building-collapse toll rises to 16 on the fifth day", "S. ASIA", "AP"),
    ("Saudi-led coalition strikes Houthi targets across Yemen", "MIDDLE EAST", "Al Jazeera"),
    ("Sri Lankan asylum seeker dies after UK sent him to Eswatini", "S. ASIA", "Guardian"),
    ("Iranian tennis player withdraws before facing an Israeli", "MIDDLE EAST", "Al Jazeera"),
    ("Tribunal rejects Argentina's bid to halt Falklands oil drilling", "LATIN AM.", "AP"),
    ("Bondi Beach attack hero gets Australia's top bravery award", "OCEANIA", "BBC"),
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
    ("20:00", "First results due in Madrid"),
    ("ALL DAY", "Taiwan, NZ finish counts"),
]


def wrap(d, text, f, maxw):
    words, lines, line = text.split(), [], ""
    for wd in words:
        t = (line + " " + wd).strip()
        if d.textlength(t, font=f) <= maxw or not line:
            line = t
        else:
            lines.append(line)
            line = wd
    if line:
        lines.append(line)
    return lines


def block(d, text, x, y, f, fill, maxw, maxlines, lh):
    lines = wrap(d, text, f, maxw)
    if len(lines) > maxlines:
        lines = lines[:maxlines]
        last = lines[-1]
        while d.textlength(last + "…", font=f) > maxw and len(last) > 4:
            last = last[:-1]
        lines[-1] = last.rstrip(" ,;:") + "…"
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=f, fill=fill)
    return y + len(lines) * lh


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
        for i, c in enumerate([(203, 224, 238), (216, 231, 241), (229, 238, 244)]):
            rect(0, i * 33, 100, i * 33 + 34, c)
        rect(0, 74, 100, 100, (126, 138, 120))
        rect(8, 14, 9.4, 80, (92, 92, 98))
        rect(9.4, 15, 24, 28, (198, 32, 44), INK)
        rect(9.4, 21, 24, 24, (244, 196, 48))
        rect(28, 42, 76, 80, (238, 231, 212), INK)
        rect(28, 42, 76, 47, (206, 194, 170), INK)
        for cx in (33, 42, 51, 60, 69):
            rect(cx, 52, cx + 5, 74, (250, 246, 236), (166, 156, 138))
        rect(28, 78, 76, 82, (210, 200, 180), INK)
        rect(40, 35, 56, 42, (198, 32, 44))
        q.text((48 * u, 38.5 * v), "VOTE", font=F(COND_B, 7), fill=(255, 255, 255), anchor="mm")
        rect(80, 62, 96, 80, (32, 72, 150), INK)
        rect(82, 64, 94, 68, (245, 242, 234))
        rect(84, 56, 92, 64, (245, 242, 234), (120, 120, 120))
        for cx in (32, 44, 56, 68):
            ell(cx, 82, cx + 5, 94, (48, 52, 62))
        ell(84, 10, 90, 16, (250, 214, 120))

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
        rect(0, 0, 100, 100, (214, 230, 240))
        rect(0, 72, 100, 100, (150, 158, 146))
        rect(6, 6, 7.4, 52, (90, 90, 96))
        rect(7.4, 7, 28, 22, (198, 32, 44), INK)
        rect(7.4, 7, 17, 15, (28, 52, 130))
        ell(9.2, 9, 14.2, 14, (245, 245, 240))
        rect(24, 28, 86, 74, (232, 224, 206), INK)
        rect(24, 28, 86, 34, (146, 52, 48), INK)
        for cx in (30, 42, 54, 66, 78):
            rect(cx, 38, cx + 6, 72, (248, 244, 232), (176, 166, 148))
        rect(50, 50, 62, 74, (96, 44, 40))
        rect(0, 74, 100, 78, (182, 176, 158))
        rect(74, 78, 90, 94, (34, 74, 152), INK)
        rect(76, 80, 88, 84, (246, 243, 235))
        rect(78, 70, 86, 78, (246, 243, 235), (120, 120, 120))
        for cx in (28, 38, 48, 60):
            ell(cx, 82, cx + 5, 94, (48, 52, 62))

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
        rect(0, 0, 100, 100, (206, 222, 236))
        rect(0, 76, 100, 100, (166, 160, 146))
        rect(14, 46, 86, 76, (238, 234, 220), INK)
        poly([(10, 46), (50, 30), (90, 46)], (210, 204, 188), INK)
        rect(20, 52, 80, 56, (226, 220, 204))
        for cx in (26, 38, 50, 62, 74):
            rect(cx, 58, cx + 5, 74, (250, 246, 236), (176, 166, 148))
        rect(30, 78, 44, 88, (120, 96, 70), INK)
        rect(58, 78, 72, 88, (120, 96, 70), INK)
        line([(36, 78), (38, 70)], (60, 60, 60), 1)
        line([(64, 78), (66, 70)], (60, 60, 60), 1)
        rect(20, 20, 22, 52, (90, 90, 96))
        rect(21, 21, 33, 30, (245, 245, 240), (60, 60, 66))
        rect(21, 25, 33, 27, (40, 80, 160))
        rect(76, 20, 78, 52, (90, 90, 96))
        rect(76, 21, 88, 30, (245, 245, 240), (60, 60, 66))
        rect(76, 25, 88, 27, (40, 80, 160))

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
        rect(60, 10, 61, 48, (90, 90, 96))
        rect(61, 11, 76, 25, (200, 32, 44), INK)
        rect(66, 14, 71, 22, (250, 250, 246))
        rect(64, 17, 73, 19, (250, 250, 246))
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
        rect(46, 20, 47, 60, (90, 90, 96))
        rect(47, 21, 62, 34, (28, 48, 120), INK)
        for sx, sy in ((52, 25), (57, 29), (53, 31)):
            ell(sx, sy, sx + 2, sy + 2, (210, 50, 50))
        for i in range(9):
            cx = 18 + i * 8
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


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top bar -------------------------------------------------------
    d.text((M, 4), "THE WORLD IN ONE DAY", font=F(COND_B, 10), fill=RED)
    d.text((W - M, 4), "40 STORIES · 9 REGIONS · 30 FIELDS · ALL FROM SUNDAY 29 NOVEMBER 2026",
           font=F(COND_B, 8.6), fill=INK, anchor="ra")

    # ---- masthead ------------------------------------------------------
    mf = F(SERIF_B, 52)
    short = "Sunday 29 November 2026"
    while d.textlength(short, font=mf) > W - 2 * M - 6:
        mf = F(SERIF_B, mf.size - 1)
    d.text((W // 2, 12), short, font=mf, fill=INK, anchor="ma")
    dek = "Spain votes · Iran's Hormuz tanker claim · Taiwan's final count · 31 dead in Cairo · 30+ killed in Myanmar"
    df = F(SERIF_I, 11.0)
    d.text((W // 2, 78), dek, font=df, fill=SUB, anchor="ma")
    d.rectangle([M, 96, W - M, 98], fill=INK)
    d.rectangle([M, 100, W - M, 101], fill=INK)

    # ---- number strip --------------------------------------------------
    y0, y1 = 106, 148
    d.rectangle([M, y0, W - M, y1], fill=(244, 240, 230), outline=INK)
    n = len(STATS)
    cw = (W - 2 * M) / n
    for i, (big, lab) in enumerate(STATS):
        x = M + i * cw
        if i:
            d.rectangle([x, y0, x + 1, y1], fill=INK)
        d.text((x + 9, y0 + 3), big, font=F(COND_B, 22), fill=RED)
        block(d, lab, x + 9, y0 + 27, F(ROB, 7.1), INK, cw - 14, 2, 8.0)

    # ---- region chips --------------------------------------------------
    y = 153
    x = M
    for name, cnt, col in REGIONS:
        lab = "%s %d" % (name, cnt)
        f = F(COND_B, 7.4)
        wd = int(d.textlength(lab, font=f)) + 12
        d.rectangle([x, y, x + wd, y + 14], fill=col)
        d.text((x + wd / 2, y + 7), lab, font=f, fill=(255, 255, 255), anchor="mm")
        x += wd + 5
    d.text((W - M - 2, y + 7), "ALL 40 ITEMS REPORTED 29 NOV 2026", font=F(COND_B, 7.2), fill=RED, anchor="rm")

    # ---- leads ---------------------------------------------------------
    top = 172
    lh = 212
    gut = 8
    lw = (W - 2 * M - 2 * gut) / 3
    for i, s in enumerate(LEADS):
        x = M + i * (lw + gut)
        if i:
            d.rectangle([x - gut / 2 - 1, top, x - gut / 2 + 0.5, top + lh], fill=INK)
        art = scene(s["scene"], int(lw), 66)
        img.paste(art, (int(x), top))
        rule(d, [int(x), top, int(x + lw - 1), top + 65])
        col = RCOL[s["region"]]
        d.text((x + 6, top + 69), s["region"] + "  ·  " + s["field"], font=F(COND_B, 8.2), fill=col)
        # stamp
        f = F(COND_B, 6.4)
        sw = int(d.textlength(s["stamp"], font=f)) + 8
        d.rectangle([x + lw - sw - 3, top + 3, x + lw - 3, top + 13], fill=(255, 255, 255))
        d.text((x + lw - sw / 2 - 3, top + 8), s["stamp"], font=f, fill=col, anchor="mm")
        yy = block(d, s["head"], x + 6, top + 81, F(COND_B, 16.6), INK, lw - 12, 2, 17.6)
        yy = block(d, s["body"], x + 6, yy + 3, F(ROB, 9.0), (40, 43, 50), lw - 12, 4, 10.8)
        d.text((x + 6, yy + 6), "WHY IT MATTERS", font=F(COND_B, 7.2), fill=RED)
        yy = block(d, s["why"], x + 6, yy + 15, F(ROB_I, 8.4), (62, 66, 76), lw - 12, 2, 9.6)
        d.text((x + 6, top + lh - 10), s["src"], font=F(ROB, 6.6), fill=(120, 122, 130))

    # ---- cards ---------------------------------------------------------
    cy = 386
    ch = 118
    gap = 4
    cw4 = (W - 2 * M - 3 * gap) / 4
    for idx, s in enumerate(CARDS):
        r, c = divmod(idx, 4)
        x = M + c * (cw4 + gap)
        y = cy + r * (ch + gap)
        d.rectangle([x, y, x + cw4 - 1, y + ch - 1], fill=(252, 250, 244), outline=(150, 146, 136))
        art = scene(s["scene"], int(cw4), 40)
        img.paste(art, (int(x + 1), int(y + 1)))
        col = RCOL[s["region"]]
        d.text((x + 5, y + 43), s["region"], font=F(COND_B, 7.0), fill=col)
        d.text((x + cw4 - 5, y + 43), s["field"], font=F(COND_R, 6.4), fill=(104, 106, 114), anchor="ra")
        f = F(COND_B, 6.1)
        sw = int(d.textlength(s["stamp"], font=f)) + 6
        d.rectangle([x + cw4 - sw - 3, y + 3, x + cw4 - 3, y + 11], fill=(255, 255, 255))
        d.text((x + cw4 - sw / 2 - 3, y + 7), s["stamp"], font=f, fill=col, anchor="mm")
        yy = block(d, s["head"], x + 5, y + 52, F(COND_B, 10.0), INK, cw4 - 10, 2, 10.4)
        yy = block(d, s["body"], x + 5, yy + 2, F(ROB, 7.5), (54, 58, 66), cw4 - 10, 4, 8.0)
        d.text((x + 5, y + 110), s["src"], font=F(ROB, 6.2), fill=(126, 128, 136))

    # ---- bottom: map + timeline + also ---------------------------------
    by = 752
    bh = 186
    d.rectangle([M, by, W - M, by + bh], fill=(250, 248, 242), outline=INK)
    mapw = 244
    d.rectangle([M + mapw, by, M + mapw + 1, by + bh], fill=INK)

    # map
    mp = draw_map(mapw - 10, 86)
    img.paste(mp, (M + 5, by + 14))
    d.text((M + 6, by + 2), "WHERE IT HAPPENED", font=F(COND_B, 8), fill=INK)
    d.text((M + mapw - 5, by + 2), "RED DOTS = 15 PICTURED STORIES", font=F(ROB, 5.8), fill=(120, 122, 130), anchor="ra")
    d.text((M + 6, by + 102), "THE DAY IN UTC", font=F(COND_B, 8), fill=INK)
    ty = by + 114
    for t, ev in TIMELINE:
        d.text((M + 6, ty), t, font=F(COND_B, 6.7), fill=RED)
        block(d, ev, M + 40, ty, F(ROB, 6.4), (54, 58, 66), mapw - 46, 1, 7.2)
        ty += 11

    # also list
    ax = M + mapw + 8
    aw = W - M - ax - 4
    d.text((ax, by + 2), "ALSO ON SUNDAY 29 NOVEMBER — 25 MORE DATED STORIES",
           font=F(COND_B, 8), fill=INK)
    d.text((ax + aw, by + 2), "numbers 16–40 · every item names its source",
           font=F(ROB, 5.8), fill=(120, 122, 130), anchor="ra")
    cols = 3
    cwid = (aw - (cols - 1) * 7) / cols
    per = [9, 8, 8]
    k = 0
    for ci in range(cols):
        x = ax + ci * (cwid + 7)
        if ci:
            d.rectangle([x - 3.5, by + 14, x - 2.5, by + bh - 4], fill=INK)
        y = by + 16
        for _ in range(per[ci]):
            if k >= len(ALSO):
                break
            text, reg, src = ALSO[k]
            d.text((x, y + 1), str(k + 16), font=F(COND_B, 6.7), fill=RED)
            d.text((x, y + 9), reg, font=F(COND_B, 5.4), fill=RCOL[reg])
            body = text + " (" + src + ")"
            block(d, body, x + 48, y, F(ROB, 7.2), (48, 52, 60), cwid - 49, 2, 7.9)
            y += 18.2
            k += 1

    # ---- date check ----------------------------------------------------
    dy = 942
    d.rectangle([M, dy, W - M, 1004], fill=(248, 244, 234), outline=INK)
    d.rectangle([M, dy, M + 88, dy + 22], fill=RED)
    d.text((M + 44, dy + 11), "DATE CHECK", font=F(COND_B, 9), fill=(255, 255, 255), anchor="mm")
    d.text((M + 96, dy + 3), "Only Sunday 29 November 2026 is on this page.", font=F(ROB_B, 8.4), fill=INK)
    txt = ("Every item was reported on 29 November 2026 in some time zone; each is an event of that day or that day's development in an earlier one. Taiwan's and Victoria's elections were held on 28 November: what is reported here is the 29th's final count, the new premier and the fallout. Nothing from an earlier day is presented as today's news.  VERIFIED: OFFICIAL a body's own count · CONFIRMED two or more outlets · REPORTED one outlet · CLAIM one side's word · TODAY scheduled for today. Drawings are illustrations, not photographs. Sources are named on every line.")
    block(d, txt, M + 96, dy + 13, F(ROB, 8.2), (44, 48, 56), W - 2 * M - 102, 5, 9.6)

    # ---- footer --------------------------------------------------------
    d.text((M, 1008), "THE WORLD IN ONE DAY · Sunday 29 November 2026 · 40 stories, 9 regions · drawn and set as one page",
           font=F(ROB, 6.2), fill=(120, 122, 130))
    d.text((W - M, 1008), "WORLD NEWS / ONE DAY / ONE PAGE", font=F(COND_B, 6.2), fill=RED, anchor="ra")

    out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True, compress_level=9)
    print("wrote", out, img.size)


def draw_map(w, h):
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

    def proj(lon, lat):
        return ((lon + 180.0) * w / 360.0, (90.0 - lat) * h / 180.0)

    for pts in land:
        q.polygon([proj(a, b) for a, b in pts], fill=(208, 203, 191), outline=(156, 151, 139))

    for lon, lat in ((-60, 45), (-30, 60), (20, 50), (100, 40), (135, -25), (-70, -30)):
        x, y = proj(lon, lat)
        q.point((x, y), fill=(176, 171, 158))

    for lon, lat, num in PINS:
        x, y = proj(lon, lat)
        q.ellipse([x - 3.4, y - 3.4, x + 3.4, y + 3.4], fill=RED, outline=(255, 255, 255))
    return im


if __name__ == "__main__":
    main()
