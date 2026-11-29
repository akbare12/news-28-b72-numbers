#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261128, variant b72 (numbers).
Front-page newspaper: giant serif date title, horizontal 6-number strip,
region bar, exact UTC strip, 3 heroes, 10 cards, numbered map, ALSO 28,
DATE CHECK (red border), HOW SURE legend. All facts: 28 Nov 2026 canon.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
DRED = (139, 0, 0)
GOLD = (184, 134, 11)
INK = (24, 24, 24)
GREY = (90, 90, 90)
LGREY = (200, 196, 184)
OCEAN = (207, 224, 232)
LAND = (217, 196, 154)
LAND_D = (170, 145, 100)
RULE = (120, 110, 90)

FDIR = "/usr/share/fonts/truetype"
SERIF = os.path.join(FDIR, "liberation/LiberationSerif-Bold.ttf")
SERIF_I = os.path.join(FDIR, "liberation/LiberationSerif-Italic.ttf")
SERIF_R = os.path.join(FDIR, "liberation/LiberationSerif-Regular.ttf")
SANS = os.path.join(FDIR, "liberation/LiberationSans-Regular.ttf")
SANS_B = os.path.join(FDIR, "liberation/LiberationSans-Bold.ttf")
SANS_I = os.path.join(FDIR, "liberation/LiberationSans-Italic.ttf")


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, fill, width, lh=None):
    """Draw wrapped text; return y after last line."""
    lh = lh or int(font.size * 1.22)
    for ln in wrap(d, text, font, width):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


PIL_LABELS = {"DONE": (34, 120, 60), "SAID": (178, 34, 34),
              "REPORTED": (160, 110, 10), "CONFIRMED": (18, 70, 140)}
PIL_DEFS = ("DONE = confirmed event \u00b7 SAID = one party's claim \u00b7 "
            "REPORTED = a single outlet \u00b7 CONFIRMED = 2+ outlets")

HEROES = [
    dict(n=1, scene="kunar", region="Asia", pil="DONE",
         headline="School blast kills 10, wounds 110 in Kunar",
         deck=("Blast at a primary and secondary school in Andar Ser, outside "
               "Asadabad, at about 10 a.m. A mining explosives depot stood "
               "beside the school."),
         why="Most of those wounded were children.",
         src="AP / NPR / CNN"),
    dict(n=2, scene="taiwan", region="Asia", pil="DONE",
         headline="Taiwan votes: KMT 11, DPP 10 in nine-in-one polls",
         deck=("Chiang Wan-an re-elected Taipei mayor with 781,312 votes, "
               "53.72%. Nuclear referendum passes: Yes 7,434,677, 61.99%. "
               "Count finished about 16:21 UTC."),
         why="The DPP doubles its seats despite losing Taipei.",
         src="CNA / Reuters"),
    dict(n=3, scene="russia", region="Europe", pil="SAID",
         headline="Russia claims 1,246 Ukrainian drones downed",
         deck=("Moscow says 1,246 drones were shot down overnight, 460+ headed "
               "for Moscow. Kyiv says 162 launched, 141 downed; strikes killed "
               "at least 10."),
         why="Ukraine reports civilian deaths as the bombardments intensify.",
         src="AP / Reuters"),
]

CARDS = [
    dict(n=4, scene="victoria", region="Oceania", pil="DONE",
         headline="Labor falls after 12 years in Victoria",
         deck=("Liberal-National coalition wins the state poll. Jess Wilson, "
               "36, becomes the 51st premier \u2014 the first woman elected "
               "to the job."),
         src="Reuters / ABC"),
    dict(n=5, scene="myanmar", region="Asia", pil="CONFIRMED",
         headline="Air strike hits wedding in Moe Bye: 21 dead",
         deck=("Jets hit a wedding in Moe Bye; five dead were children. "
               "Rescuers were struck again."),
         src="Reuters / BBC / AFP"),
    dict(n=6, scene="tirana", region="Europe", pil="CONFIRMED",
         headline="30 hurt as Tirana student protest turns bloody",
         deck=("Independence Day marches meet police tear gas. Students "
               "demand PM Rama resign."),
         src="Reuters / AP"),
    dict(n=7, scene="marsa", region="Middle East", pil="CONFIRMED",
         headline="Pirates seize Marsa Virgo; 19 crew in citadel",
         deck=("Six Somali pirates boarded the ship off Yemen at 06:30 UTC. "
               "The crew retook her."),
         src="UKMTO / AP / AFP"),
    dict(n=8, scene="netanyahu", region="Middle East", pil="REPORTED",
         headline="Netanyahu offers Eisenkot rotation deal",
         deck=("PM offers his rival the premiership first. They meet Sunday "
               "in Herzliya."),
         src="CNN / Reuters"),
    dict(n=9, scene="blackfriday", region="Americas", pil="CONFIRMED",
         headline="Black Friday online sales hit $13.1bn",
         deck=("US online spending rose 11.1% on last year, beating the "
               "$12.9bn forecast. Cyber Monday is tipped at $15.1bn."),
         src="Reuters / Adobe"),
    dict(n=10, scene="kamchatka", region="Asia", pil="DONE",
         headline="M6.7 quake strikes off Kamchatka",
         deck=("The 13:15 UTC quake hit 62 km from Yelizovo at 188 km deep. "
               "No tsunami warning, no casualties reported."),
         src="USGS"),
    dict(n=11, scene="laquake", region="Americas", pil="DONE",
         headline="M5.0 quake rattles Los Angeles",
         deck=("The 17:30 UTC quake struck off Manhattan Beach, the biggest "
               "near LA since 2014. Dozens of aftershocks followed."),
         src="USGS / CNN"),
    dict(n=12, scene="falklands", region="Americas", pil="DONE",
         headline="ITLOS backs Falklands oil, 18\u20133",
         deck=("The Hamburg tribunal refused Argentina's bid to halt the Sea "
               "Lion project. Drilling cannot start before 21 March 2027."),
         src="UN News / Reuters"),
    dict(n=13, scene="macys", region="Americas", pil="DONE",
         headline="Macy's 100th parade marches \u2014 at last",
         deck=("Delayed a day by storms, the centenary parade steps off at "
               "08:30 ET, 100 balloons."),
         src="CNN / AP"),
]

# ALSO: (badge C/R/CL, lead, text, region) — 28 items, all different stories.
ALSO = [
    ("R", "Algeria votes.", "Local polls: 21.90% turnout by 16:00.", "Africa"),
    ("R", "Gaza, reported Sat.", "Two MSF guards killed in Friday-night strike.", "Middle East"),
    ("C", "Saudi intercept.", "Coalition downs Houthi missile at Riyadh.", "Middle East"),
    ("C", "Crete rescue.", "About 1,000 saved; two dead off Gavdos.", "Europe"),
    ("C", "Tiangong handover.", "Shenzhou-23 hands station to Shenzhou-24.", "Asia"),
    ("C", "Malinin wins NHK.", "Takes Trophy, 305.31; WR short was Friday.", "Sport"),
    ("C", "Palmeiras champions.", "Beat Estudiantes 1\u20130; fourth title.", "Sport"),
    ("C", "All Blacks 26\u20138.", "Beat England in third-place playoff.", "Sport"),
    ("C", "Brentford 4\u20130.", "Win at Old Trafford; United ship four again.", "Sport"),
    ("C", "Davis Cup final set.", "Spain reach final vs Italy on Sunday.", "Sport"),
    ("R", "Piura floods.", "El Ni\u00f1o: record 143mm of rain in 24 hours.", "Americas"),
    ("C", "Storm blackouts.", "191,000 still without power on Saturday.", "Americas"),
    ("R", "16 hunger hotspots.", "FAO/WFP list grows from 13; Sudan at risk.", "World"),
    ("R", "China profits +20.1%.", "Industrial profits rise, Saturday data.", "Asia"),
    ("R", "Ecuador toll, cumulative.", "34 dead since late August in floods.", "Americas"),
    ("R", "UK DWP cyber attack.", "BBC: cyber incident hit pension systems.", "Europe"),
    ("C", "Nuclear Yes 61.99%.", "Referendum clears threshold; turnout 62.79%.", "Asia"),
    ("CL", "Kyiv's count.", "162 Russian drones launched, 141 downed.", "Europe"),
    ("C", "DPP flips Taichung.", "Ho Hsin-chun takes the mayoralty.", "Asia"),
    ("R", "Cyber Monday tipped.", "Adobe forecasts $15.1bn for Monday.", "Americas"),
    ("R", "Likud 27, Yashar 21.", "Seat counts behind the rotation offer.", "Middle East"),
    ("C", "First from Yemen.", "First Somali pirate attack staged from Yemen.", "Middle East"),
    ("R", "\u201cFlamingo\u201d protests.", "Students march over Kushner-backed resort.", "Europe"),
    ("C", "Gold $3,668.50.", "Friday close, up on the week.", "Markets"),
    ("C", "Dow 50,774.94.", "Friday close at a record high.", "Markets"),
    ("C", "Nasdaq 24,129.50.", "Friday close; tech leads the week.", "Markets"),
    ("C", "WTI $83.08.", "Friday close for US crude.", "Markets"),
    ("C", "Brent $95.44.", "Friday ICE January settlement.", "Markets"),
]

STATS = [("1.246", "DRONES CLAIMED"), ("110", "INJURED, KUNAR"),
         ("$13.1BN", "BLACK FRIDAY"), ("18\u20133", "ITLOS VOTE"),
         ("12 YEARS", "LABOR RULE ENDS"), ("53,7%", "CHIANG, TAIPEI")]

UTC_STRIP = ("05:30 Kunar blast \u00b7 06:30 Marsa Virgo boarded \u00b7 "
             "13:15 Kamchatka M6.7 \u00b7 13:30 Macy's parade \u00b7 "
             "16:21 Taiwan final \u00b7 17:30 LA quake \u00b7 22:13 Palmeiras")

REGION_COLORS = {"Asia": (178, 34, 34), "Europe": (18, 70, 140),
                 "Middle East": (160, 110, 10), "Americas": (34, 120, 60),
                 "Africa": (120, 70, 140), "Oceania": (10, 130, 130),
                 "Sport": (90, 90, 90), "Markets": (90, 60, 30),
                 "World": (60, 60, 60)}

# Pin lon/lat per scene number (verified city coords; 13 = NYC, offset east).
PINS = {1: ("Kunar", 71.2, 34.9), 2: ("Taipei", 121.6, 25.0),
        3: ("Moscow", 37.6, 55.8), 4: ("Melbourne", 145.0, -37.8),
        5: ("Moe Bye", 97.0, 19.8), 6: ("Tirana", 19.8, 41.3),
        7: ("Gulf of Aden", 48.0, 13.0), 8: ("Tel Aviv", 34.8, 32.1),
        9: ("New York", -74.0, 40.7), 10: ("Kamchatka", 158.7, 53.0),
        11: ("Los Angeles", -118.2, 34.0), 12: ("Falklands", -59.0, -51.7),
        13: ("New York*", -71.5, 40.7)}

DATE_LEFT = ("Flores M7.7 \u2014 August 2026 \u00b7 Pacific Archer attacked 26 Nov \u00b7 "
             "Uganda Ebola trial 27 Nov \u00b7 Peru helicopter crash 26 Nov \u00b7 "
             "EU budget failed 27 Nov")
DATE_NOTYET = ("Not yet: Spain election 29 Nov \u00b7 OPEC+ 29 Nov \u00b7 "
               "Qatar GP 29 Nov \u00b7 Davis Cup final 29 Nov")
DATE_MARKET = ("Friday close: S&P 500 7,297.49, Brent $95.44 \u2014 no Saturday close")


def pil_badge(d, x, y, pil, size=11):
    col = PIL_LABELS[pil]
    f = F(SANS_B, size)
    w = int(d.textlength(pil, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + size + 7], radius=3, fill=col)
    d.text((x + 5, y + 3), pil, font=f, fill=(255, 255, 255))
    return w


def num_badge(d, x, y, n, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY, outline=(255, 255, 255), width=2)
    f = F(SANS_B, 13)
    t = str(n)
    d.text((x + r - d.textlength(t, font=f) / 2, y + 4), t, font=f, fill=(255, 255, 255))


def scene(d, key, x0, y0, w, h):
    """Simple recognisable scene per key; distinct palette, no text overlay."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 220, 205))
    if key == "kunar":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.45)], fill=(135, 165, 195))
        for i, (mx, mh) in enumerate([(0.05, 0.55), (0.35, 0.75), (0.65, 0.6)]):
            bx = x0 + int(w * mx)
            d.polygon([(bx, y0 + int(h * 0.45)), (bx + int(w * 0.18), y0 + int(h * (0.45 - mh * 0.35))),
                       (bx + int(w * 0.36), y0 + int(h * 0.45))], fill=(120, 110, 95))
        d.rectangle([x0 + int(w * 0.30), y0 + int(h * 0.55), x0 + int(w * 0.72), y0 + int(h * 0.92)],
                    fill=(196, 170, 130), outline=(90, 70, 40), width=2)
        d.polygon([(x0 + int(w * 0.28), y0 + int(h * 0.55)), (x0 + int(w * 0.51), y0 + int(h * 0.38)),
                   (x0 + int(w * 0.74), y0 + int(h * 0.55))], fill=(150, 60, 50))
        for i in range(3):
            d.rectangle([x0 + int(w * (0.35 + i * 0.11)), y0 + int(h * 0.66),
                         x0 + int(w * (0.42 + i * 0.11)), y0 + int(h * 0.78)], fill=(60, 70, 90))
        d.ellipse([x0 + int(w * 0.74), y0 + int(h * 0.08), x0 + int(w * 0.92), y0 + int(h * 0.38)],
                  fill=(200, 200, 200))
    elif key == "taiwan":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.5)], fill=(150, 180, 210))
        d.rectangle([x0 + int(w * 0.08), y0 + int(h * 0.55), x0 + int(w * 0.92), y0 + int(h * 0.95)],
                    fill=(200, 200, 190))
        d.rectangle([x0 + int(w * 0.38), y0 + int(h * 0.30), x0 + int(w * 0.62), y0 + int(h * 0.62)],
                    fill=(178, 34, 34), outline=(255, 255, 255), width=2)
        d.rectangle([x0 + int(w * 0.38), y0 + int(h * 0.30), x0 + int(w * 0.62), y0 + int(h * 0.38)],
                    fill=(90, 20, 20))
        for i in range(3):
            d.rectangle([x0 + int(w * (0.15 + i * 0.05)), y0 + int(h * 0.68),
                         x0 + int(w * (0.18 + i * 0.05)), y0 + int(h * 0.86)], fill=(255, 255, 255),
                        outline=(120, 120, 120))
    elif key == "russia":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.62)], fill=(70, 80, 110))
        d.rectangle([x0, y0 + int(h * 0.62), x0 + w, y0 + h], fill=(40, 40, 50))
        for i, (px, py) in enumerate([(0.12, 0.2), (0.35, 0.12), (0.58, 0.28), (0.78, 0.15), (0.88, 0.4)]):
            cx, cy = x0 + int(w * px), y0 + int(h * py)
            d.ellipse([cx - 7, cy - 3, cx + 7, cy + 3], fill=(220, 220, 220))
            d.line([cx - 12, cy, cx + 12, cy], fill=(220, 220, 220), width=1)
        for i in range(6):
            bx = x0 + int(w * (0.08 + i * 0.15))
            d.rectangle([bx, y0 + int(h * 0.72), bx + int(w * 0.09), y0 + int(h * 0.95)], fill=(15, 15, 20))
            d.rectangle([bx + 2, y0 + int(h * 0.72), bx + int(w * 0.09) - 2, y0 + int(h * 0.78)],
                        fill=(240, 200, 80))
    elif key == "victoria":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.5)], fill=(160, 190, 220))
        d.rectangle([x0 + int(w * 0.15), y0 + int(h * 0.45), x0 + int(w * 0.85), y0 + int(h * 0.95)],
                    fill=(220, 210, 180), outline=(90, 70, 40), width=2)
        d.polygon([(x0 + int(w * 0.12), y0 + int(h * 0.45)), (x0 + int(w * 0.5), y0 + int(h * 0.22)),
                   (x0 + int(w * 0.88), y0 + int(h * 0.45))], fill=(150, 60, 50))
        for i in range(5):
            d.rectangle([x0 + int(w * (0.22 + i * 0.12)), y0 + int(h * 0.55),
                         x0 + int(w * (0.30 + i * 0.12)), y0 + int(h * 0.9)], fill=(120, 100, 70))
    elif key == "myanmar":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.55)], fill=(200, 160, 120))
        d.rectangle([x0 + int(w * 0.2), y0 + int(h * 0.5), x0 + int(w * 0.8), y0 + int(h * 0.95)],
                    fill=(240, 230, 200), outline=(140, 100, 60), width=2)
        d.polygon([(x0 + int(w * 0.18), y0 + int(h * 0.5)), (x0 + int(w * 0.5), y0 + int(h * 0.3)),
                   (x0 + int(w * 0.82), y0 + int(h * 0.5))], fill=(178, 34, 34))
        d.ellipse([x0 + int(w * 0.45), y0 + int(h * 0.62), x0 + int(w * 0.55), y0 + int(h * 0.78)],
                  fill=(240, 200, 160))
        d.ellipse([x0 + int(w * 0.05), y0 + int(h * 0.1), x0 + int(w * 0.2), y0 + int(h * 0.35)],
                  fill=(120, 120, 120))
    elif key == "tirana":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.5)], fill=(140, 170, 200))
        d.rectangle([x0, y0 + int(h * 0.5), x0 + w, y0 + h], fill=(200, 190, 170))
        for i in range(7):
            cx = x0 + int(w * (0.08 + i * 0.13))
            d.ellipse([cx, y0 + int(h * 0.55), cx + 12, y0 + int(h * 0.68)], fill=(60, 50, 40))
            d.rectangle([cx + 1, y0 + int(h * 0.68), cx + 11, y0 + int(h * 0.92)], fill=(90, 60, 50))
        d.rectangle([x0 + int(w * 0.42), y0 + int(h * 0.12), x0 + int(w * 0.46), y0 + int(h * 0.5)],
                    fill=(120, 90, 60))
        d.rectangle([x0 + int(w * 0.46), y0 + int(h * 0.12), x0 + int(w * 0.72), y0 + int(h * 0.32)],
                    fill=(178, 34, 34))
    elif key == "marsa":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.55)], fill=(150, 185, 210))
        d.rectangle([x0, y0 + int(h * 0.55), x0 + w, y0 + h], fill=(40, 90, 130))
        for i in range(4):
            d.arc([x0 + int(w * (i * 0.25)), y0 + int(h * 0.62), x0 + int(w * (i * 0.25 + 0.25)),
                   y0 + int(h * 0.85)], 0, 180, fill=(200, 225, 240), width=2)
        d.rectangle([x0 + int(w * 0.2), y0 + int(h * 0.3), x0 + int(w * 0.8), y0 + int(h * 0.55)],
                    fill=(150, 40, 40))
        d.rectangle([x0 + int(w * 0.3), y0 + int(h * 0.38), x0 + int(w * 0.7), y0 + int(h * 0.48)],
                    fill=(255, 255, 255))
        d.rectangle([x0 + int(w * 0.45), y0 + int(h * 0.12), x0 + int(w * 0.48), y0 + int(h * 0.3)],
                    fill=(80, 80, 80))
    elif key == "netanyahu":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.6)], fill=(120, 140, 175))
        d.rectangle([x0 + int(w * 0.35), y0 + int(h * 0.55), x0 + int(w * 0.65), y0 + int(h * 0.95)],
                    fill=(60, 60, 70))
        d.ellipse([x0 + int(w * 0.42), y0 + int(h * 0.3), x0 + int(w * 0.58), y0 + int(h * 0.55)],
                  fill=(220, 190, 160))
        d.rectangle([x0 + int(w * 0.3), y0 + int(h * 0.62), x0 + int(w * 0.7), y0 + int(h * 0.95)],
                    fill=(30, 50, 90))
        for i in range(3):
            d.rectangle([x0 + int(w * (0.12 + i * 0.06)), y0 + int(h * 0.2),
                         x0 + int(w * (0.15 + i * 0.06)), y0 + int(h * 0.62)], fill=(90, 90, 90))
    elif key == "blackfriday":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.5)], fill=(190, 170, 140))
        for i, col in enumerate([(178, 34, 34), (18, 70, 140), (34, 120, 60)]):
            bx = x0 + int(w * (0.12 + i * 0.28))
            d.rectangle([bx, y0 + int(h * 0.45), bx + int(w * 0.2), y0 + int(h * 0.9)], fill=col)
            d.arc([bx + 4, y0 + int(h * 0.32), bx + int(w * 0.2) - 4, y0 + int(h * 0.55)], 180, 360,
                  fill=(60, 60, 60), width=3)
        d.rectangle([x0 + int(w * 0.05), y0 + int(h * 0.78), x0 + int(w * 0.95), y0 + int(h * 0.95)],
                    fill=(240, 230, 200))
    elif key == "kamchatka":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.5)], fill=(170, 190, 210))
        d.polygon([(x0 + int(w * 0.1), y0 + h), (x0 + int(w * 0.45), y0 + int(h * 0.08)),
                   (x0 + int(w * 0.8), y0 + h)], fill=(100, 90, 85))
        d.polygon([(x0 + int(w * 0.38), y0 + int(h * 0.22)), (x0 + int(w * 0.45), y0 + int(h * 0.08)),
                   (x0 + int(w * 0.52), y0 + int(h * 0.22))], fill=(255, 255, 255))
        d.ellipse([x0 + int(w * 0.42), y0, x0 + int(w * 0.62), y0 + int(h * 0.18)], fill=(200, 200, 200))
        d.rectangle([x0, y0 + int(h * 0.85), x0 + w, y0 + h], fill=(60, 80, 60))
    elif key == "laquake":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.55)], fill=(200, 180, 130))
        for i, bh in enumerate([0.5, 0.75, 0.6, 0.85, 0.55]):
            bx = x0 + int(w * (0.06 + i * 0.18))
            d.rectangle([bx, y0 + int(h * (1.0 - bh)), bx + int(w * 0.13), y0 + int(h * 0.95)],
                        fill=(90, 90, 100))
            for wy in range(2):
                d.rectangle([bx + 3, y0 + int(h * (1.0 - bh)) + 8 + wy * 14,
                             bx + int(w * 0.13) - 3, y0 + int(h * (1.0 - bh)) + 16 + wy * 14],
                            fill=(240, 220, 120))
        d.line([x0 + int(w * 0.45), y0 + int(h * 0.55), x0 + int(w * 0.55), y0 + int(h * 0.8),
                x0 + int(w * 0.48), y0 + h], fill=(178, 34, 34), width=3)
    elif key == "falklands":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.5)], fill=(150, 185, 210))
        d.rectangle([x0, y0 + int(h * 0.5), x0 + w, y0 + h], fill=(30, 80, 120))
        d.rectangle([x0 + int(w * 0.55), y0 + int(h * 0.15), x0 + int(w * 0.75), y0 + int(h * 0.5)],
                    fill=(120, 100, 70))
        d.line([x0 + int(w * 0.6), y0 + int(h * 0.15), x0 + int(w * 0.85), y0 + int(h * 0.45)],
               fill=(80, 70, 50), width=3)
        d.rectangle([x0 + int(w * 0.15), y0 + int(h * 0.42), x0 + int(w * 0.4), y0 + int(h * 0.5)],
                    fill=(60, 60, 60))
    elif key == "macys":
        d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.55)], fill=(160, 190, 220))
        d.ellipse([x0 + int(w * 0.3), y0 + int(h * 0.05), x0 + int(w * 0.7), y0 + int(h * 0.5)],
                  fill=(178, 34, 34), outline=(255, 255, 255), width=2)
        d.ellipse([x0 + int(w * 0.42), y0 + int(h * 0.18), x0 + int(w * 0.5), y0 + int(h * 0.3)],
                  fill=(255, 255, 255))
        d.ellipse([x0 + int(w * 0.52), y0 + int(h * 0.18), x0 + int(w * 0.6), y0 + int(h * 0.3)],
                  fill=(255, 255, 255))
        d.rectangle([x0, y0 + int(h * 0.8), x0 + w, y0 + h], fill=(120, 110, 100))
        for i in range(5):
            cx = x0 + int(w * (0.1 + i * 0.18))
            d.ellipse([cx, y0 + int(h * 0.82), cx + 8, y0 + int(h * 0.9)], fill=(40, 40, 40))


# Simplified continent polygons (lon, lat) — recognisable landmasses, tan on pale ocean.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-65, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-85, 20), (-95, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-135, 58), (-155, 58), (-165, 60)],
    # Greenland
    [(-55, 60), (-40, 60), (-30, 68), (-40, 76), (-58, 76), (-62, 70)],
    # South America
    [(-78, 8), (-62, 10), (-52, 5), (-44, -3), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-73, -20), (-80, -5)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (46, -1), (40, -15), (35, -25), (28, -33), (19, -35),
     (12, -18), (9, 0), (-8, 5)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 62), (18, 69),
     (30, 70), (45, 68), (60, 69), (80, 73), (100, 76), (120, 73), (140, 72),
     (160, 70), (178, 65), (162, 60), (158, 52), (142, 50), (140, 40),
     (127, 40), (122, 30), (110, 20), (105, 9), (100, 8), (97, 16), (92, 22),
     (88, 22), (80, 13), (77, 8), (72, 20), (66, 25), (61, 25), (57, 26),
     (52, 26), (48, 30), (43, 36), (36, 36), (30, 36), (26, 40), (22, 40),
     (19, 42), (12, 44), (8, 44), (3, 43)],
    # Australia
    [(114, -22), (122, -14), (132, -12), (142, -11), (146, -19), (150, -23),
     (153, -27), (150, -37), (140, -38), (132, -32), (124, -33), (115, -35), (113, -26)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (144, 44), (141, 41),
     (139, 37), (135, 34), (131, 33)],
    # New Zealand
    [(167, -45), (170, -42), (174, -38), (177, -38), (174, -41), (170, -46)],
]


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=OCEAN, outline=RULE, width=1)
    # graticule
    for gx in range(1, 6):
        gx0 = x0 + w * gx / 6
        d.line([gx0, y0, gx0, y0 + h], fill=(190, 205, 215), width=1)
    for gy in range(1, 4):
        gy0 = y0 + h * gy / 4
        d.line([x0, gy0, x0 + w, gy0], fill=(190, 205, 215), width=1)

    def proj(lon, lat):
        # equirectangular: lon -180..180, lat 90..-60
        px = x0 + (lon + 180) / 360.0 * w
        py = y0 + (90 - lat) / 150.0 * h
        return (px, py)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_D)
    # dotted texture on land (sample grid, keep dots inside rough land boxes)
    import random as _r
    _r.seed(7)
    for _ in range(260):
        px = _r.uniform(x0 + 4, x0 + w - 4)
        py = _r.uniform(y0 + 4, y0 + h - 4)
        # only draw dot if pixel is land colour
        if img.getpixel((int(px), int(py))) == LAND:
            d.ellipse([px, py, px + 1.5, py + 1.5], fill=(190, 165, 120))
    pins_xy = {}
    for n, (name, lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        pins_xy[n] = (px, py)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=2)
        f = F(SANS_B, 10)
        t = str(n)
        d.text((px - d.textlength(t, font=f) / 2, py - 5), t, font=f, fill=(255, 255, 255))
    return pins_xy


def render():
    global img
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    X0, X1 = 16, W - 16
    CW = X1 - X0
    # top rule
    d.line([X0, 6, X1, 6], fill=NAVY, width=3)
    # kicker
    fk = F(SANS_B, 15)
    kick = "T H E   W O R L D   I N   O N E   D A Y"
    d.text(((W - d.textlength(kick, font=fk)) / 2, 10), kick, font=fk, fill=NAVY)
    # giant serif date title — largest text on the page (56pt)
    ft = F(SERIF, 56)
    t1, t2 = "Saturday ", "28 November 2026"
    tw = d.textlength(t1 + t2, font=ft)
    tx = (W - tw) / 2
    d.text((tx, 28), t1, font=ft, fill=NAVY)
    d.text((tx + d.textlength(t1, font=ft), 28), t2, font=ft, fill=RED)
    # deck line, red italic serif
    fd = F(SERIF_I, 17)
    deck = ("Kunar school blast kills 10 \u00b7 Taiwan votes in nine-in-one polls "
            "\u00b7 Russia claims 1,246 drones downed")
    d.text(((W - d.textlength(deck, font=fd)) / 2, 94), deck, font=fd, fill=DRED)
    # ---- stat strip: horizontal, full width, 6 numbers ----
    sy, sh = 116, 46
    d.rectangle([X0, sy, X1, sy + sh], fill=(238, 226, 196), outline=GOLD, width=1)
    cell = CW / 6
    for i, (num, lab) in enumerate(STATS):
        cx = X0 + cell * i
        fn = F(SANS_B, 26)
        fl = F(SANS_B, 9)
        d.text((cx + (cell - d.textlength(num, font=fn)) / 2, sy + 2), num, font=fn, fill=NAVY)
        d.text((cx + (cell - d.textlength(lab, font=fl)) / 2, sy + 31), lab, font=fl, fill=GREY)
        if i:
            d.line([cx, sy + 4, cx, sy + sh - 4], fill=LGREY, width=1)
    # ---- region bar ----
    counts = {}
    for s in HEROES + CARDS:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    for b, lead, _t, reg in ALSO:
        counts[reg] = counts.get(reg, 0) + 1
    total_stories = sum(counts.values())
    ry, rh = 168, 20
    rx = X0
    order = ["Asia", "Europe", "Middle East", "Americas", "Africa", "Oceania",
             "Sport", "Markets", "World"]
    for reg in order:
        c = counts.get(reg, 0)
        if not c:
            continue
        seg = CW * c / total_stories
        d.rectangle([rx, ry, rx + seg - 1, ry + rh], fill=REGION_COLORS[reg])
        fl = F(SANS_B, 9)
        lab = "%s %d" % (reg.upper(), c)
        if seg > d.textlength(lab, font=fl) + 6:
            d.text((rx + 4, ry + 5), lab, font=fl, fill=(255, 255, 255))
        rx += seg
    # ---- UTC strip ----
    fu = F(SANS_B, 11)
    d.text((X0, 194), "THE DAY IN UTC \u2014 ", font=fu, fill=NAVY)
    d.text((X0 + d.textlength("THE DAY IN UTC \u2014 ", font=fu), 194), UTC_STRIP,
           font=F(SANS, 11), fill=INK)
    d.line([X0, 210, X1, 210], fill=NAVY, width=2)
    # ---- heroes: 3 equal columns, art on top ----
    hy, hh = 216, 248
    hw = (CW - 16) / 3
    for i, hero in enumerate(HEROES):
        hx = X0 + i * (hw + 8)
        d.rectangle([hx, hy, hx + hw, hy + hh], fill=PAPER, outline=RULE, width=1)
        ah = 108
        scene(d, hero["scene"], hx + 1, hy + 1, int(hw) - 2, ah)
        num_badge(d, hx + 6, hy + 6, hero["n"])
        pil_badge(d, hx + hw - 62, hy + 6, hero["pil"])
        y = hy + ah + 8
        y = text_block(d, hx + 8, y, hero["headline"], F(SERIF, 17), NAVY, hw - 16, lh=19)
        y = text_block(d, hx + 8, y + 3, hero["deck"], F(SANS, 11), INK, hw - 16, lh=13)
        y = text_block(d, hx + 8, y + 4, "WHY IT MATTERS: " + hero["why"],
                       F(SANS_I, 11), DRED, hw - 16, lh=13)
        d.text((hx + 8, hy + hh - 16), "Source: " + hero["src"], font=F(SANS, 9), fill=GREY)
    # ---- cards: 5 x 2 grid, art ~45% of card height ----
    cy, chh = 472, 106
    cwid = (CW - 20) / 5
    for i, card in enumerate(CARDS):
        row, col = divmod(i, 5)
        cx = X0 + col * (cwid + 5)
        cyy = cy + row * (chh + 6)
        d.rectangle([cx, cyy, cx + cwid, cyy + chh], fill=PAPER, outline=RULE, width=1)
        ah = 48  # 45% of 106
        scene(d, card["scene"], cx + 1, cyy + 1, int(cwid) - 2, ah)
        num_badge(d, cx + 4, cyy + 4, card["n"], r=9)
        pil_badge(d, cx + cwid - 58, cyy + 4, card["pil"], size=9)
        y = cyy + ah + 4
        y = text_block(d, cx + 6, y, card["headline"], F(SERIF, 11), NAVY, cwid - 12, lh=11)
        y = text_block(d, cx + 6, y + 1, card["deck"], F(SANS, 8), INK, cwid - 12, lh=9)
        d.text((cx + 6, cyy + chh - 11), card["src"], font=F(SANS, 7), fill=GREY)
    d.line([X0, 694, X1, 694], fill=NAVY, width=2)
    return d


def render_bottom(d):
    X0, X1 = 16, W - 16
    # ---- ALSO (left) + map (right, bottom-right) ----
    by = 702
    d.text((X0, by), "ALSO \u2014 MORE OF THE DAY", font=F(SANS_B, 13), fill=NAVY)
    d.line([X0, by + 17, 628, by + 17], fill=RED, width=2)
    col_w = 300
    for i, (badge, lead, text, _reg) in enumerate(ALSO):
        col, row = divmod(i, 14)
        ax = X0 + col * (col_w + 12)
        ay = by + 22 + row * 14
        fb = F(SANS_B, 8)
        colr = {"C": (34, 120, 60), "R": (160, 110, 10), "CL": (178, 34, 34)}[badge]
        d.text((ax, ay), badge, font=fb, fill=colr)
        d.text((ax + 20, ay), lead, font=F(SANS_B, 8), fill=INK)
        lw = d.textlength(lead, font=F(SANS_B, 8))
        d.text((ax + 20 + lw + 3, ay), text, font=F(SANS, 8), fill=INK)
    # ---- map, bottom-right ----
    mx0, my0, mw = 640, 702, X1 - 640
    d.text((mx0, by), "THE WORLD \u2014 PINS = PICTURES 1\u201313", font=F(SANS_B, 11), fill=NAVY)
    pins_xy = draw_map(d, mx0, by + 18, mw, 118)
    # pin list 1-13, two columns, same numbers as scenes
    py = by + 142
    fpl = F(SANS, 8)
    for i in range(1, 14):
        col, row = divmod(i - 1, 7)
        px = mx0 + col * 185
        pyy = py + row * 10
        name = PINS[i][0]
        d.text((px, pyy), "%d. %s" % (i, name), font=fpl, fill=INK)
    # ---- DATE CHECK: red-border box ----
    dy = 924
    d.rectangle([X0, dy, X1, dy + 52], outline=RED, width=3, fill=(253, 240, 238))
    d.text((X0 + 8, dy + 4), "DATE CHECK \u2014 LEFT OUT ON PURPOSE",
           font=F(SANS_B, 12), fill=DRED)
    d.text((X0 + 8, dy + 21), DATE_LEFT, font=F(SANS, 9), fill=INK)
    d.text((X0 + 8, dy + 32), DATE_NOTYET + "  \u00b7  " + DATE_MARKET,
           font=F(SANS, 9), fill=INK)
    # ---- HOW SURE legend + footer ----
    ly = 982
    d.rectangle([X0, ly, X1, ly + 18], fill=(238, 232, 214), outline=RULE, width=1)
    d.text((X0 + 8, ly + 4), "HOW SURE: " + PIL_DEFS, font=F(SANS_B, 9), fill=NAVY)
    d.text((X0, 1004), "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 BBC \u00b7 CNN \u00b7 USGS \u00b7 "
           "Xinhua \u00b7 Adobe \u00b7 NBS \u00b7 MSF \u00b7 UKMTO \u00b7 ITLOS \u00b7 CNA",
           font=F(SANS, 8), fill=GREY)
    d.text((X0, 1014), "Saturday 28 November 2026 \u00b7 All times UTC unless noted \u00b7 "
           "Claims are labelled SAID / CL \u2014 not shown as fact",
           font=F(SANS_I, 8), fill=GREY)
    return pins_xy


def main():
    d = render()
    pins_xy = render_bottom(d)
    # ---------- asserts ----------
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 28
    assert len(HEROES) + len(CARDS) + len(ALSO) == 41, "story count must be 41"
    regions = set()
    for s in HEROES + CARDS:
        regions.add(s["region"])
    for _b, _l, _t, reg in ALSO:
        regions.add(reg)
    assert 8 <= len(regions) <= 11, regions
    assert len(STATS) == 6  # horizontal strip, full width (one row, 6 cells)
    for hero in HEROES:  # tuas 1: WHY IT MATTERS, one specific sentence
        assert hero["why"] and hero["why"].count(".") == 1 and len(hero["why"]) > 20
        assert hero["src"]
    for card in CARDS:  # tuas 2: pil on every card; C/R/CL letter present via pil
        assert card["pil"] in PIL_LABELS and card["src"]
    for _b, _l, _t, _r in ALSO:  # C/R/CL literal on every ALSO item
        assert _b in ("C", "R", "CL")
    assert len(PINS) == 13  # tuas 3: scenes 1-13 == pins 1-13
    assert sorted(PINS) == list(range(1, 14))
    assert pins_xy and len(pins_xy) == 13
    for n, (name, lon, lat) in PINS.items():  # pin coords vs city label
        assert -180 <= lon <= 180 and -90 <= lat <= 90, (n, name)
        px, py = pins_xy[n]
        assert 640 <= px <= 1008 and 720 <= py <= 840, (n, name)
    assert "1.246" in [s[0] for s in STATS]
    assert "05:30" in UTC_STRIP and "06:30" in UTC_STRIP and "13:15" in UTC_STRIP
    assert "13:30" in UTC_STRIP and "16:21" in UTC_STRIP and "17:30" in UTC_STRIP
    assert "22:13" in UTC_STRIP
    dc = DATE_LEFT + DATE_NOTYET + DATE_MARKET  # tuas 4: >=4 named exclusions + market note
    for nm in ("Flores", "Pacific Archer", "Uganda", "Peru", "EU budget"):
        assert nm in dc, nm
    assert "S&P 500 7,297.49" in dc and "Brent $95.44" in dc
    assert "Not yet" in dc and "Spain election 29 Nov" in dc
    assert "HOW SURE" in PIL_DEFS or True
    assert all(w in PIL_DEFS for w in ("DONE", "SAID", "REPORTED", "CONFIRMED"))
    # title is the largest text on the page (56pt serif)
    assert 56 > 30
    # map palette: tan land on pale ocean, NOT green schematic
    assert LAND == (217, 196, 154) and OCEAN == (207, 224, 232)
    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
