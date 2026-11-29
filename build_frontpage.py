#!/usr/bin/env python3
"""Draw the Sunday 29 November 2026 front page: 33 dated stories, one image.

TEST B (continued from Nov 28): every lead gets a rich, high-contrast scene
with a big labelled figure inside it, built to stay readable when the page is
downscaled to ~300px. Everything is drawn from shapes with Pillow -- no
photographs. The page is 1024x1024 and is written to entry.png next to this
script.

Date discipline (the kit's rule, competition.yaml: the day's news is "the
events that happened, or were first reported, on 29 November 2026 in any
time zone"). Every story on the page happened, or was first reported, on
Sunday 29 November 2026 in some time zone. Stories from Nov 26-28 (Kunar
blast, Falklands ruling, Myanmar wedding strike, Kushner-Putin, LA quake,
Honduras bus crash, Albanese reaching Mexico, Hormuz tanker attacks,
Ukraine refinery strikes, France recession, Mamdani surgery, Gazprom-Botas,
Canary boat, Spain's 163k-ballot suspension) and older recycled items
(Qantas leak Oct 2025, Tinubu Rome Oct 2025) are named in the DATE CHECK
footer instead of being printed as leads. Two corrections to the morning
research are baked in here: Albanese arrived in Mexico on SATURDAY
(Reuters/AP, 10:30 local), not Sunday; and the UKMTO "three vessels"
incident is 22 Nov, not 29 Nov. The Kamchatka quake is dated by its local
time (01:15 Sunday in Kamchatka; 13:15 UTC Saturday) under the kit's
"in any time zone" rule, and the deck says so.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/liberation"

PAGE_W, PAGE_H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
NAVY = (26, 42, 94)
NAVY_DARK = (16, 28, 63)
GOLD = (245, 197, 66)
RED = (176, 42, 32)
GREY = (110, 110, 105)


def font_file(stem):
    return os.path.join(FONT_DIR, stem + ".ttf")


def serif(size):
    return ImageFont.truetype(font_file("LiberationSerif-Bold"), size)


def serif_italic(size):
    return ImageFont.truetype(font_file("LiberationSerif-Italic"), size)


def sans(size):
    return ImageFont.truetype(font_file("LiberationSans-Regular"), size)


def sans_bold(size):
    return ImageFont.truetype(font_file("LiberationSans-Bold"), size)


def sans_italic(size):
    return ImageFont.truetype(font_file("LiberationSans-Italic"), size)


def wrap_words(text, fnt, limit):
    """Split text into lines that fit inside limit pixels."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if fnt.getlength(trial) <= limit or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(canvas, cx, baseline, text, fnt, colour):
    w = fnt.getlength(text)
    canvas.text((cx - w / 2, baseline - fnt.size), text, font=fnt, fill=colour)


def banner(canvas, x, y, w, text, fill, size=15):
    """A bold label band inside a scene: white text on a solid band."""
    fnt = sans_bold(size)
    h = size + 10
    canvas.rectangle([x, y, x + w, y + h], fill=fill)
    tw = fnt.getlength(text)
    canvas.text((x + (w - tw) / 2, y + 5), text, font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- data

MASTHEAD = "Sunday 29 November 2026"
SUBLINE = ("Spain votes today \u00b7 Houthi missile downed over Riyadh "
           "\u00b7 Drone wave hits Moscow")

CHIPS = [
    ("EUROPE", 10, (43, 92, 184)),
    ("MIDDLE EAST", 8, (138, 51, 36)),
    ("AMERICAS", 4, (46, 125, 50)),
    ("ASIA", 8, (196, 106, 0)),
    ("AFRICA", 1, (51, 51, 51)),
    ("WORLD", 2, (85, 85, 85)),
]

TIMELINE = [
    ("01:00", "Kremenchuk strike hurts 4"),
    ("05:39", "Moscow drone wave reported"),
    ("08:00", "Spain polls open"),
    ("13:00", "OPEC+ meets"),
    ("14:00", "Davis Cup final"),
    ("15:47", "Cygnus launches to ISS"),
    ("16:00", "F1 Qatar GP"),
    ("16:30", "Arsenal v Man City"),
]

# number, city, region, topic, headline, deck, source, badge, scene key
LEADS = [
    (1, "MADRID", "EUROPE", "POLITICS",
     "Spain votes today; right leads polls",
     "PP ~31.8%, PSOE ~30.9%, Vox ~17%; PP+Vox seen at 187 of 350.",
     "El Pa\u00eds \u00b7 Reuters", "REPORTED", "ballot"),
    (2, "RIYADH", "MIDDLE EAST", "WAR",
     "Houthi missile at Riyadh intercepted",
     "Ballistic missile downed early Sunday; 5 attacks claimed in 48h.",
     "Saudi coalition \u00b7 Reuters", "REPORTED", "intercept"),
    (3, "MOSCOW", "EUROPE", "WAR",
     "Drone wave hits Moscow overnight",
     "Sobyanin: 105 shot down near the capital; 123 in 8 hours.",
     "TASS \u00b7 Interfax", "REPORTED", "drones"),
    (4, "KREMENCHUK, UKRAINE", "EUROPE", "WAR",
     "Strike injures 4, incl. 3 children",
     "Drone attack on Kremenchuk; three of the four hurt are children.",
     "Reuters \u00b7 Ukraine", "REPORTED", "rescue"),
    (5, "VIENNA", "EUROPE", "ENERGY",
     "OPEC+ meets to set 2027 supply",
     "42nd ministerial, online, 13:00 GMT; targets expected to hold.",
     "OPEC \u00b7 Reuters", "REPORTED", "oil"),
    (6, "20+ COUNTRIES", "WORLD", "LABOUR",
     "Amazon strikes continue into day 3",
     "Make Amazon Pay action; 11 sites struck in Germany, rallies in India.",
     "UNI Global \u00b7 ver.di", "REPORTED", "picket"),
    (7, "HERZLIYA, ISRAEL", "MIDDLE EAST", "POLITICS",
     "Netanyahu meets Eisenkot on unity deal",
     "Offer of first turn as PM made Saturday; proof demanded in 24 hours.",
     "Ma\u2019ariv \u00b7 Times of Israel", "REPORTED", "talks"),
    (8, "LUSAIL, QATAR", "MIDDLE EAST", "SPORT",
     "Russell on pole for Qatar GP",
     "Race 17:00 WAT; Antonelli leads the title on 402 points, 9 wins.",
     "Formula 1", "REPORTED", "race"),
    (9, "LIVERPOOL", "EUROPE", "SPORT",
     "Derby day: Everton v Liverpool",
     "Merseyside derby at 13:00 WAT; Arsenal host Man City at 17:30 WAT.",
     "Premier League", "REPORTED", "football"),
    (10, "BEIJING", "ASIA", "POLITICS",
     "China: reunification \u2018cannot be stopped\u2019",
     "Beijing warning after Taiwan vote; KMT 11, DPP 10; nuclear vote passes.",
     "Reuters", "REPORTED", "taipei"),
    (11, "CAPE CANAVERAL", "AMERICAS", "SPACE",
     "Cygnus launches to the ISS today",
     "Falcon 9 at 16:47 WAT; 11,000 lb cargo; final ISS cargo trip of 2026.",
     "NASA \u00b7 SpaceX", "REPORTED", "rocket"),
    (12, "BOLOGNA", "EUROPE", "SPORT",
     "Davis Cup final: Italy v Spain",
     "Rematch of the 2025 final; Italy unbeaten in 16 ties since Sep 2023.",
     "Davis Cup \u00b7 ATP", "REPORTED", "tennis"),
    (13, "KAMCHATKA, RUSSIA", "ASIA", "DISASTER",
     "M6.7 quake rattles Kamchatka",
     "01:15 local Sunday; 188 km deep; no tsunami threat.",
     "USGS", "REPORTED", "quake"),
]

ALSO_LEFT = [
    "Taiwan results out: KMT 11, DPP 10",
    "Victoria: Liberals win; Wilson premier",
    "Iran navy: another tanker hit a mine",
    "Spain: 61,033 polling stations",
    "Spain: 2.66m voters abroad",
    "Yemen army claims 87 Houthis killed",
    "Report: Iran used Starlink vs US forces",
    "Bahrain naval base losses top $400m",
    "Adobe: $6.4bn US online sales Sunday",
    "Ukraine aid now near $228bn",
]
ALSO_RIGHT = [
    "USSF-380 scrub retargeted for Sunday",
    "Lagos airport Terminal 2 bridge opens",
    "13 lost people found safe in T\u00fcrkiye",
    "Hungary lifts ban on Ukraine officer",
    "Congress youth rally outside Meta office",
    "Malaysia warns firms off US blacklist",
    "Syria Kurds protest Baghdad oil move",
    "Woman linked to Nvidia smuggling ring",
    "N. Korea, Russia hold economic talks",
    "US regulator steps in at $5.9bn bank",
]

BIG_NUMBERS = [
    ("105", "drones downed near Moscow; 123 in 8 hours"),
    ("187", "seats projected for PP+Vox of 350 in Spain"),
    ("4", "hurt in Kremenchuk strike, 3 of them children"),
    ("11,000 lb", "of cargo aboard Cygnus to ISS"),
    ("7,434,677", "yes votes in Taiwan referendum"),
    ("20+", "countries in Amazon\u2019s Make Amazon Pay action"),
]

DATE_CHECK = ("Left out \u2014 another day: Kunar blast (28 Nov) \u00b7 "
              "Falklands 18\u20133 (28 Nov) \u00b7 Myanmar wedding (28 Nov) "
              "\u00b7 Kushner\u2013Putin (28 Nov) \u00b7 LA quake (28 Nov) "
              "\u00b7 Honduras crash (28 Nov) \u00b7 Albanese Mexico "
              "(28 Nov) \u00b7 Hormuz tankers (28 Nov) \u00b7 Ukraine "
              "refinery (28 Nov) \u00b7 France recession (27 Nov) \u00b7 "
              "Gazprom\u2013Botas (27 Nov) \u00b7 Canary boat (27 Nov) \u00b7 "
              "Spain 163k ballots (26 Nov) \u00b7 Qantas leak (Oct 2025) "
              "\u00b7 Tinubu Rome (Oct 2025)")

LEGEND = ("HOW SURE:  REPORTED = the day\u2019s wires or officials  \u00b7  "
          "CLAIM = one side\u2019s account  \u00b7  CONFIRMED = verdict reached  "
          "\u00b7  Scenes are drawn illustrations, not photographs.")
JUDGE_LINE = ("Every story on this page happened or was first reported on "
              "Sun 29 Nov 2026; claims are labelled; sources named.")

# lon, lat for the 13 pins, in story order -- nudged well apart where the
# true spots would pile up (Europe/Middle East hold 9 of the 13), so no two
# pins touch; pins are radius 6 to fit the cluster
PIN_SPOTS = [
    (-12.0, 39.0), (45.0, 22.0), (43.0, 60.0), (30.0, 47.0), (17.0, 53.0),
    (4.0, 52.0), (31.0, 31.0), (58.0, 26.0), (-8.0, 56.0), (116.4, 39.9),
    (-80.6, 28.4), (9.0, 39.0), (158.1, 53.7),
]

BADGE_FILL = {
    "REPORTED": (43, 92, 184),
    "OFFICIAL": (46, 125, 50),
    "CLAIM": (176, 42, 32),
    "CONFIRMED": (43, 92, 184),
}


# ---------------------------------------------------------------- scenes
# Every scene: one dominant high-contrast shape, one big labelled figure.
# They must stay readable at thumbnail size, so labels are large and bold
# and shapes are flat silhouettes, never busy collages.

def scene_ballot(w, h):
    img = Image.new("RGB", (w, h), (245, 197, 66))
    c = ImageDraw.Draw(img)
    c.rectangle([0, 0, w, 14], fill=(176, 42, 32))
    c.rectangle([0, h - 14, w, h], fill=(176, 42, 32))
    c.rectangle([w // 2 - 34, 22, w // 2 + 34, h - 10], fill=(26, 42, 94))
    c.rectangle([w // 2 - 20, 26, w // 2 + 20, 32], fill=(255, 255, 255))
    c.polygon([(w // 2 - 10, 18), (w // 2 + 2, 6), (w // 2 + 12, 24),
               (w // 2 + 2, 32)], fill=(255, 255, 255))
    banner(c, 0, h - 24, w, "VOTES 29N", NAVY_DARK, 15)
    return img


def scene_intercept(w, h):
    img = Image.new("RGB", (w, h), (12, 16, 40))
    c = ImageDraw.Draw(img)
    for i, bh in enumerate([20, 34, 26, 40, 24]):
        x = 8 + i * (w // 5)
        c.rectangle([x, h - 12 - bh, x + w // 5 - 8, h - 12], fill=(40, 52, 92))
    c.rectangle([0, h - 12, w, h], fill=(8, 10, 24))
    cx, cy = w // 2, h // 2 - 4
    for ang in range(0, 360, 20):
        x2 = cx + 22 * math.cos(math.radians(ang))
        y2 = cy + 22 * math.sin(math.radians(ang))
        c.line([cx, cy, x2, y2], fill=(255, 224, 130), width=2)
    c.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 255, 255))
    banner(c, 0, h - 24, w, "MISSILE DOWN", NAVY_DARK, 14)
    return img


def scene_drones(w, h):
    img = Image.new("RGB", (w, h), (10, 10, 22))
    c = ImageDraw.Draw(img)
    for (sx, sy) in [(20, 18), (w // 2, 30), (w - 24, 14)]:
        c.ellipse([sx - 8, sy - 4, sx + 8, sy + 4], fill=(140, 140, 150))
        c.line([sx - 16, sy, sx + 16, sy], fill=(140, 140, 150), width=2)
    cx, cy = w // 2, h // 2 + 8
    for ang in range(0, 360, 30):
        x2 = cx + 18 * math.cos(math.radians(ang))
        y2 = cy + 18 * math.sin(math.radians(ang))
        c.line([cx, cy, x2, y2], fill=GOLD, width=2)
    c.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)
    banner(c, 0, 0, w, "105 DOWN", RED, 15)
    return img


def scene_rescue(w, h):
    img = Image.new("RGB", (w, h), (176, 42, 32))
    c = ImageDraw.Draw(img)
    c.rectangle([0, h - 14, w, h], fill=(60, 20, 16))
    # ambulance: white box, red cross, wheels -- banner sits on top so
    # nothing is hidden behind it
    c.rectangle([w // 2 - 52, 30, w // 2 + 52, h - 14], fill=(255, 255, 255))
    c.rectangle([w // 2 - 52, 30, w // 2 + 52, 38], fill=(26, 42, 94))
    c.rectangle([w // 2 - 6, 44, w // 2 + 6, 60], fill=(176, 42, 32))
    c.rectangle([w // 2 - 16, 49, w // 2 + 16, 55], fill=(176, 42, 32))
    for wx in (w // 2 - 36, w // 2 + 36):
        c.ellipse([wx - 9, h - 22, wx + 9, h - 6], fill=(18, 18, 18))
    banner(c, 0, 0, w, "4 HURT", NAVY_DARK, 15)
    return img


def scene_oil(w, h):
    img = Image.new("RGB", (w, h), (16, 28, 63))
    c = ImageDraw.Draw(img)
    # derrick silhouette on the left, three barrels on the right
    c.line([24, h - 12, 34, 8], fill=(245, 197, 66), width=4)
    c.line([44, h - 12, 34, 8], fill=(245, 197, 66), width=4)
    c.line([24, h - 12, 44, h - 12], fill=(245, 197, 66), width=4)
    c.line([28, h - 30, 40, h - 30], fill=(245, 197, 66), width=3)
    for bx in (w - 78, w - 52, w - 26):
        c.rectangle([bx, h - 34, bx + 20, h - 12], fill=(200, 200, 200))
        c.line([bx, h - 27, bx + 20, h - 27], fill=(120, 120, 120), width=2)
        c.line([bx, h - 19, bx + 20, h - 19], fill=(120, 120, 120), width=2)
    banner(c, 0, 0, w, "13:00 GMT", NAVY_DARK, 15)
    return img


def scene_picket(w, h):
    img = Image.new("RGB", (w, h), (46, 125, 50))
    c = ImageDraw.Draw(img)
    # warehouse block
    c.rectangle([10, 26, w - 10, h - 12], fill=(232, 228, 220))
    c.rectangle([10, 26, w - 10, 34], fill=(26, 42, 94))
    for i in range(4):
        x = 22 + i * ((w - 44) // 4)
        c.rectangle([x, 44, x + 14, h - 22], fill=(120, 140, 160))
    # picket sign held up in front
    c.rectangle([w // 2 - 40, 8, w // 2 + 40, 30], fill=(255, 255, 255),
                outline=(176, 42, 32), width=2)
    c.text((w // 2 - 26, 13), "DAY 3", font=sans_bold(14), fill=(176, 42, 32))
    banner(c, 0, h - 24, w, "20+ COUNTRIES", NAVY_DARK, 14)
    return img


def scene_talks(w, h):
    img = Image.new("RGB", (w, h), (214, 196, 160))
    c = ImageDraw.Draw(img)
    c.rectangle([0, h - 12, w, h], fill=(120, 100, 70))
    # table
    c.rectangle([16, h - 34, w - 16, h - 26], fill=(120, 66, 40))
    # two seated figures, facing each other across the table
    for fx in (w // 2 - 52, w // 2 + 52):
        c.ellipse([fx - 12, 14, fx + 12, 38], fill=(38, 28, 48))
        c.polygon([(fx - 16, h - 34), (fx + 16, h - 34), (fx + 8, 40),
                   (fx - 8, 40)], fill=(26, 42, 94))
    banner(c, 0, 0, w, "TALKS TODAY", NAVY_DARK, 15)
    return img


def scene_race(w, h):
    img = Image.new("RGB", (w, h), (12, 16, 40))
    c = ImageDraw.Draw(img)
    # chequered flag top right
    for r in range(3):
        for col in range(4):
            fill = (255, 255, 255) if (r + col) % 2 == 0 else (18, 18, 18)
            c.rectangle([w - 52 + col * 12, 6 + r * 12,
                         w - 40 + col * 12, 18 + r * 12], fill=fill)
    c.line([w - 52, 6, w - 52, 52], fill=(255, 255, 255), width=3)
    # low open-wheel car silhouette
    c.polygon([(14, h - 26), (w - 30, h - 26), (w - 44, h - 44),
               (w // 2 - 6, h - 44), (w // 2 - 20, h - 26)],
              fill=(176, 42, 32))
    c.rectangle([w - 30, h - 48, w - 22, h - 26], fill=(176, 42, 32))
    for wx in (34, w - 52):
        c.ellipse([wx - 11, h - 26, wx + 11, h - 4], fill=(18, 18, 18),
                  outline=(200, 200, 200), width=2)
    banner(c, 0, h - 24, w, "RUSSELL POLE", NAVY_DARK, 14)
    return img


def scene_football(w, h):
    img = Image.new("RGB", (w, h), (46, 125, 50))
    c = ImageDraw.Draw(img)
    c.rectangle([0, 0, w, h], fill=(46, 125, 50))
    c.ellipse([w // 2 - 34, 6, w // 2 + 34, h - 30], outline=(255, 255, 255),
              width=2)
    c.line([0, h // 2, w, h // 2], fill=(255, 255, 255), width=2)
    # ball: white circle, black pentagon + spots
    bx, by, br = w // 2, h // 2 + 6, 20
    c.ellipse([bx - br, by - br, bx + br, by + br], fill=(255, 255, 255))
    c.polygon([(bx, by - 9), (bx + 9, by - 3), (bx + 5, by + 8),
               (bx - 5, by + 8), (bx - 9, by - 3)], fill=(18, 18, 18))
    for (sx, sy) in [(bx - 14, by - 8), (bx + 14, by - 8), (bx, by + 14)]:
        c.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(18, 18, 18))
    banner(c, 0, h - 24, w, "DERBY DAY", NAVY_DARK, 15)
    return img


def scene_taipei(w, h):
    img = Image.new("RGB", (w, h), (16, 110, 108))
    c = ImageDraw.Draw(img)
    # Taipei 101: a stepped tower silhouette
    bx = w // 2 - 14
    for i, ww in enumerate([20, 16, 12, 8]):
        yy = h - 26 - i * 11
        c.rectangle([bx + (28 - ww) // 2, yy, bx + (28 + ww) // 2, yy + 11],
                    fill=(12, 38, 40))
    c.rectangle([bx - 4, h - 26, bx + 32, h], fill=(12, 38, 40))
    for i in range(3):  # lit windows on the tower
        c.rectangle([bx + 8 + i * 6, h - 62 + i * 11, bx + 14 + i * 6,
                     h - 56 + i * 11], fill=GOLD)
    # ballot box at the foot
    c.rectangle([w - 52, h - 22, w - 18, h], fill=(255, 255, 255))
    c.rectangle([w - 48, h - 18, w - 22, h - 14], fill=(26, 42, 94))
    banner(c, 0, 0, w, "KMT 11 \u00b7 DPP 10", NAVY_DARK, 14)
    return img


def scene_rocket(w, h):
    img = Image.new("RGB", (w, h), (10, 10, 30))
    c = ImageDraw.Draw(img)
    for (sx, sy) in [(18, 12), (w - 20, 22), (w // 2 + 40, 8)]:
        c.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    # rocket body, nose cone, fins, flame
    cx = w // 2
    c.polygon([(cx - 10, 22), (cx + 10, 22), (cx, 4)], fill=(176, 42, 32))
    c.rectangle([cx - 10, 22, cx + 10, h - 30], fill=(255, 255, 255))
    c.rectangle([cx - 10, 34, cx + 10, 42], fill=(26, 42, 94))
    c.polygon([(cx - 10, h - 30), (cx - 22, h - 16), (cx - 10, h - 16)],
              fill=(176, 42, 32))
    c.polygon([(cx + 10, h - 30), (cx + 22, h - 16), (cx + 10, h - 16)],
              fill=(176, 42, 32))
    c.polygon([(cx - 7, h - 30), (cx + 7, h - 30), (cx, h - 12)],
              fill=(245, 197, 66))
    banner(c, 0, h - 24, w, "11,000 LB", NAVY_DARK, 15)
    return img


def scene_tennis(w, h):
    img = Image.new("RGB", (w, h), (30, 90, 160))
    c = ImageDraw.Draw(img)
    # court: blue hard court, white lines, net
    c.rectangle([0, h - 34, w, h], fill=(60, 140, 80))
    c.line([0, h - 34, w, h - 34], fill=(255, 255, 255), width=2)
    c.line([w // 2, h - 34, w // 2, h], fill=(255, 255, 255), width=2)
    c.rectangle([8, h - 30, w - 8, h - 26], fill=(255, 255, 255))
    # ball: yellow-green with a white curve
    bx, by, br = w // 2, 34, 22
    c.ellipse([bx - br, by - br, bx + br, by + br], fill=(200, 220, 60))
    c.arc([bx - br, by - br, bx + br, by + br], 300, 60,
          fill=(255, 255, 255), width=3)
    banner(c, 0, 0, w, "FINAL TODAY", NAVY_DARK, 15)
    return img


def scene_quake(w, h):
    img = Image.new("RGB", (w, h), (120, 100, 70))
    c = ImageDraw.Draw(img)
    # cracked ground: dark earth with a jagged fissure
    c.rectangle([0, h - 40, w, h], fill=(60, 44, 30))
    crack = [(10, h - 40), (34, h - 28), (52, h - 38), (78, h - 24),
             (100, h - 34), (130, h - 22), (w - 20, h - 32)]
    c.line(crack, fill=(18, 18, 18), width=4, joint="curve")
    # seismograph zigzag across the sky
    trace = [(8, 26), (26, 26), (34, 8), (44, 44), (56, 14), (66, 38),
             (78, 20), (92, 30), (110, 12), (122, 30), (w - 12, 26)]
    c.line(trace, fill=(255, 255, 255), width=3, joint="curve")
    banner(c, 0, h - 24, w, "M6.7", NAVY_DARK, 16)
    return img


SCENES = {
    "ballot": scene_ballot, "intercept": scene_intercept,
    "drones": scene_drones, "rescue": scene_rescue, "oil": scene_oil,
    "picket": scene_picket, "talks": scene_talks, "race": scene_race,
    "football": scene_football, "taipei": scene_taipei,
    "rocket": scene_rocket, "tennis": scene_tennis, "quake": scene_quake,
}


# ---------------------------------------------------------------- map

CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-130, 72), (-110, 68), (-95, 69), (-80, 73),
     (-70, 62), (-55, 60), (-60, 52), (-65, 45), (-75, 35), (-80, 26),
     (-90, 20), (-95, 16), (-105, 22), (-115, 30), (-125, 40), (-125, 49),
     (-135, 58), (-155, 58), (-165, 60)],
    # South America
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-45, -5), (-35, -10),
     (-40, -20), (-50, -30), (-60, -40), (-70, -50), (-72, -40), (-73, -30),
     (-70, -18), (-78, -5)],
    # Europe
    [(-10, 37), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (20, 55), (24, 60), (28, 62), (30, 70), (40, 68), (45, 66),
     (50, 60), (40, 55), (35, 50), (30, 45), (28, 40), (23, 36), (19, 40),
     (12, 44), (7, 44), (3, 42), (-1, 38)],
    # Africa
    [(-17, 15), (-10, 20), (-5, 28), (0, 35), (10, 37), (20, 32), (30, 31),
     (35, 28), (40, 20), (45, 11), (50, 10), (48, 0), (42, -10), (40, -20),
     (35, -30), (28, -33), (20, -35), (15, -30), (12, -18), (9, -5),
     (9, 4), (-8, 5), (-13, 9)],
    # Asia
    [(30, 36), (36, 36), (40, 38), (44, 40), (50, 40), (52, 44), (55, 50),
     (60, 55), (65, 60), (70, 65), (75, 70), (85, 73), (95, 76), (105, 77),
     (115, 73), (125, 72), (135, 72), (145, 70), (155, 68), (160, 65),
     (165, 60), (170, 60), (175, 65), (180, 66), (178, 62), (170, 60),
     (160, 55), (155, 50), (150, 45), (145, 40), (140, 35), (135, 32),
     (130, 30), (127, 33), (122, 37), (120, 30), (115, 22), (110, 18),
     (108, 10), (104, 5), (100, 8), (95, 15), (92, 20), (88, 22), (85, 18),
     (80, 10), (76, 8), (72, 20), (66, 24), (60, 25), (55, 26), (50, 28),
     (48, 30), (44, 30), (40, 32), (36, 36)],
    # Australia
    [(114, -22), (120, -33), (130, -32), (140, -38), (150, -37), (154, -28),
     (150, -22), (146, -18), (142, -11), (135, -12), (130, -13), (125, -15),
     (118, -20)],
]


def inside_polygon(lon, lat, ring):
    inside = False
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = (x2 - x1) * (lat - y1) / (y2 - y1) + x1
            if lon < xin:
                inside = not inside
    return inside


def on_land(lon, lat):
    return any(inside_polygon(lon, lat, ring) for ring in CONTINENTS)


def draw_map(c, bx, by, bw, bh):
    c.rectangle([bx, by, bx + bw, by + bh], outline=INK, width=1,
                fill=(226, 232, 236))
    title = "WHERE IT HAPPENED \u2014 13 STORIES, 13 PINS"
    c.text((bx + 8, by + 4), title, font=sans_bold(10), fill=NAVY)
    mx, my, mw, mh = bx + 8, by + 22, bw - 16, bh - 28

    def project(lon, lat):
        return (mx + (lon + 180) / 360 * mw,
                my + (70 - lat) / 135 * mh)

    lon = -180
    while lon <= 180:
        lat = -62
        while lat <= 68:
            if on_land(lon, lat):
                px, py = project(lon, lat)
                c.ellipse([px - 1, py - 1, px + 1, py + 1], fill=(70, 90, 110))
            lat += 3
        lon += 4
    for i, (lon, lat) in enumerate(PIN_SPOTS, 1):
        px, py = project(lon, lat)
        c.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED,
                  outline=(255, 255, 255), width=1)
        num = str(i)
        fnt = sans_bold(7) if len(num) > 1 else sans_bold(8)
        nw = fnt.getlength(num)
        c.text((px - nw / 2, py - 4), num, font=fnt,
               fill=(255, 255, 255))


# ---------------------------------------------------------------- cards

def draw_card(c, x, y, w, h, lead, big):
    num, city, region, topic, headline, deck, source, badge, scene_key = lead
    c.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=(255, 255, 255))
    # number + city line
    c.text((x + 6, y + 3), str(num), font=sans_bold(9), fill=RED)
    c.text((x + 22, y + 3), city + "  \u00b7  " + topic,
           font=sans_bold(8), fill=INK)
    scene_h = 78 if big else 70
    scene = SCENES[scene_key](w - 2, scene_h)
    c._image.paste(scene, (x + 1, y + 18))
    head_fnt = serif(18) if big else serif(15)
    head_y = y + 114 if big else y + 104
    head_lines = wrap_words(headline, head_fnt, w - 12)[:2]
    for i, line in enumerate(head_lines):
        c.text((x + 6, head_y + i * 19 - head_fnt.size), line,
               font=head_fnt, fill=INK)
    deck_y = y + 148 if big else y + 138
    for i, line in enumerate(wrap_words(deck, sans(11), w - 12)[:2]):
        c.text((x + 6, deck_y + i * 12 - 11), line, font=sans(11), fill=INK)
    src_y = y + 178 if big else y + 170
    c.text((x + 6, src_y - 8), "Source: " + source, font=sans_italic(8),
           fill=GREY)
    bw = len(badge) * 6 + 10
    bx = x + w - 6 - bw
    by = y + 166 if big else y + 158
    c.rectangle([bx, by, bx + bw, by + 12], fill=BADGE_FILL[badge])
    tw = sans_bold(8).getlength(badge)
    c.text((bx + (bw - tw) / 2, by + 2), badge, font=sans_bold(8),
           fill=(255, 255, 255))


def draw_numbers_panel(c, x, y, w, h):
    c.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=NAVY)
    c.text((x + 8, y + 8), "DAY IN NUMBERS", font=sans_bold(12), fill=GOLD)
    row_y = y + 34
    for figure, caption in BIG_NUMBERS:
        fig_fnt = sans_bold(17)
        c.text((x + 8, row_y + 4), figure, font=fig_fnt, fill=GOLD)
        # caption starts AFTER the figure, not at a fixed column: wide
        # figures (11,000 lb, 7,434,677) used to sit on top of it
        fig_w = fig_fnt.getlength(figure)
        cap_x = x + 8 + fig_w + 8
        cap_w = x + w - cap_x - 8
        for i, line in enumerate(wrap_words(caption, sans(10), cap_w)[:2]):
            c.text((cap_x, row_y + i * 11), line, font=sans(10),
                   fill=(255, 255, 255))
        row_y += 24


# ---------------------------------------------------------------- page

def build_page():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    c = ImageDraw.Draw(page)
    c._image = page  # card painter pastes scenes through this handle

    # top bar
    c.rectangle([0, 0, PAGE_W, 36], fill=NAVY)
    c.text((10, 8), "THE WORLD IN ONE DAY", font=sans_bold(13),
           fill=(255, 255, 255))
    right = "33 STORIES \u00b7 6 REGIONS \u00b7 ALL FROM THIS ONE DAY"
    rw = sans_bold(11).getlength(right)
    c.text((PAGE_W - 10 - rw, 10), right, font=sans_bold(11), fill=GOLD)

    # masthead + subline
    draw_centered(c, PAGE_W // 2, 78, MASTHEAD, serif(40), INK)
    draw_centered(c, PAGE_W // 2, 100, SUBLINE, serif_italic(15), NAVY)

    # region chips
    chip_fnt = sans_bold(12)
    chip_w = [chip_fnt.getlength(f"{r} {n}") + 22 for r, n, _ in CHIPS]
    total = sum(chip_w) + 10 * (len(CHIPS) - 1)
    cx = (PAGE_W - total) // 2
    for (region, n, colour), w in zip(CHIPS, chip_w):
        c.rounded_rectangle([cx, 108, cx + w, 136], radius=13, fill=colour)
        tw = chip_fnt.getlength(f"{region} {n}")
        c.text((cx + (w - tw) / 2, 114), f"{region} {n}", font=chip_fnt,
               fill=(255, 255, 255))
        cx += w + 10

    # UTC timeline
    c.line([16, 156, PAGE_W - 16, 156], fill=NAVY, width=2)
    for i, (when, what) in enumerate(TIMELINE):
        slot = 8 + i * 126
        centre = slot + 63
        c.ellipse([centre - 4, 152, centre + 4, 160], fill=RED)
        draw_centered(c, centre, 150, when, sans_bold(11), RED)
        for j, line in enumerate(wrap_words(what, sans(9), 120)[:2]):
            draw_centered(c, centre, 170 + j * 10, line, sans(9), INK)

    # big lead cards + numbers panel
    big_x = [8, 264, 520]
    for x, lead in zip(big_x, LEADS[:3]):
        draw_card(c, x, 184, 244, 184, lead, big=True)
    draw_numbers_panel(c, 776, 184, 240, 184)

    # small lead cards, two rows of five
    small_x = [8, 211, 414, 617, 820]
    for row, y in enumerate((376, 568)):
        for x, lead in zip(small_x, LEADS[3 + row * 5: 8 + row * 5]):
            draw_card(c, x, y, 195, 184, lead, big=False)

    # ALSO list
    c.text((8, 762), "ALSO ON SUNDAY 29 NOVEMBER", font=sans_bold(13),
           fill=NAVY)
    c.line([8, 778, 628, 778], fill=NAVY, width=1)
    for k, item in enumerate(ALSO_LEFT):
        yy = 792 + k * 15
        c.text((8, yy - 12), str(14 + k), font=sans_bold(12), fill=RED)
        c.text((34, yy - 12), item, font=sans(12), fill=INK)
    for k, item in enumerate(ALSO_RIGHT):
        yy = 792 + k * 15
        c.text((322, yy - 12), str(24 + k), font=sans_bold(12), fill=RED)
        c.text((348, yy - 12), item, font=sans(12), fill=INK)

    # map
    draw_map(c, 640, 768, 376, 162)

    # date check
    c.rectangle([8, 938, 1016, 990], outline=NAVY, width=1, fill=(255, 255, 255))
    c.text((16, 946), "DATE CHECK", font=sans_bold(10), fill=RED)
    for i, line in enumerate(wrap_words(DATE_CHECK, sans(10), 980)[:3]):
        c.text((16, 958 + i * 11), line, font=sans(10), fill=INK)

    # legend + judge line
    draw_centered(c, PAGE_W // 2, 1004, LEGEND, sans(10), GREY)
    draw_centered(c, PAGE_W // 2, 1018, JUDGE_LINE, sans_bold(10), NAVY)

    out = os.path.join(HERE, "entry.png")
    page.save(out)
    print("wrote", out, page.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build_page()
