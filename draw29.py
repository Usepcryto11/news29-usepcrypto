#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news infographic (1024x1024, real text only)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (248, 246, 240)
NAVY = (20, 38, 74)
RED = (176, 42, 42)
GOLD = (201, 162, 39)
INK = (24, 24, 24)

f_title = ImageFont.truetype(BOLD, 46)
f_date = ImageFont.truetype(BOLD, 23)
f_kicker = ImageFont.truetype(BOLD, 15)
f_head = ImageFont.truetype(BOLD, 21)
f_body = ImageFont.truetype(REG, 17)
f_foot_head = ImageFont.truetype(BOLD, 15)
f_foot = ImageFont.truetype(REG, 15)


def wrap(draw, text, font, max_w):
    """Greedy word wrap returning a list of lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("01", "TAIWAN VOTES: KMT HOLDS LEAD",
     "Opposition KMT wins 11 of 22 mayor and county posts in Taiwan's 28 November "
     "local elections; the ruling DPP takes 10. The nuclear referendum passes: "
     "7.43 million yes to 4.56 million no (62%)."),
    ("02", "SPAIN VOTES TODAY",
     "Spaniards vote today in a snap general election: 38.7 million eligible, "
     "all 350 Congress seats at stake. Final polls put the PP first at ~31.5%, "
     "the PSOE at ~29% and Vox at ~18%."),
    ("03", "MAGNITUDE 5.0 QUAKE RATTLES LA",
     "The biggest quake near Los Angeles since 2014 strikes at 9:30am on "
     "Saturday, 3.7 miles off Manhattan Beach, with 40+ aftershocks. Felt by "
     "about 15.8 million people; no major damage reported."),
    ("04", "BLAST AT AFGHAN SCHOOL KILLS 10",
     "An explosion at a primary and middle school outside Asadabad, Kunar "
     "province, kills 10 and wounds 110, most of them children. Officials blame "
     "negligence at a mining-company explosives depot."),
    ("05", "NETANYAHU OFFERS RIVAL FIRST TURN",
     "In a dramatic concession, PM Benjamin Netanyahu offers rival Gadi Eisenkot "
     "the first turn as prime minister in a rotating unity government. "
     "Eisenkot's mandate to form a government expires 6 December."),
    ("06", "HOUTHIS FIRE MISSILES AT RIYADH",
     "Saudi air defences intercept several Houthi projectiles, including a cruise "
     "missile aimed at Riyadh overnight. The Houthis claim attacks on the airport, "
     "Aramco's Jazan refinery and power stations; the coalition retaliates."),
    ("07", "IRAN CLAIMS TWO TANKERS HIT MINES",
     "Iran's IRGC Navy says two oil tankers exploded after hitting naval mines "
     "near the Strait of Hormuz, one a supertanker carrying over 2 million barrels. "
     "No vessel names given and no independent confirmation."),
    ("08", "DAVIS CUP FINAL TODAY",
     "Spain beat Great Britain 2-0 in Bologna on Saturday — Alcaraz winning 6-2, "
     "6-1 — and face holders Italy in today's final, a rematch of 2025."),
]

FOOTER = [
    "New Zealand election ends in a 65-65 deadlock; newcomer Opportunity Party is kingmaker.",
    "US Air Force's Cloud One platform hacked, Reuters reports; scope still unknown.",
    "UK net migration falls to 77,000, lowest since 1997 outside the pandemic.",
    "Chess: Gukesh-Sindarov level 2-2 in Geneva; Game 5 is today.",
    "Peru military helicopter crash kills 8.",
    "8 migrants dead off Spain's Canary Islands after a boat rescue.",
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((W // 2, 20), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255),
       anchor="ma")
d.text((W // 2, 74), "SUNDAY, 29 NOVEMBER 2026", font=f_date, fill=GOLD, anchor="ma")
d.rectangle([0, 118, W, 122], fill=GOLD)

# ---- Stories: 2 columns x 4 rows ----
top, bottom = 138, 858
col_w = (W - 2 * MARGIN - 28) // 2
row_h = (bottom - top) // 4
for i, (num, head, body) in enumerate(STORIES):
    col = i % 2
    row = i // 2
    x0 = MARGIN + col * (col_w + 28)
    y0 = top + row * row_h
    # red rule + number kicker
    d.rectangle([x0, y0, x0 + 46, y0 + 3], fill=RED)
    d.text((x0 + 56, y0 - 2), num, font=f_kicker, fill=RED)
    # headline
    head_lines = wrap(d, head, f_head, col_w)
    hy = y0 + 22
    for line in head_lines:
        d.text((x0, hy), line, font=f_head, fill=NAVY)
        hy += 26
    # summary
    by = hy + 6
    for line in wrap(d, body, f_body, col_w):
        d.text((x0, by), line, font=f_body, fill=INK)
        by += 22

# ---- Footer strip ----
d.rectangle([0, 872, W, H], fill=NAVY)
d.text((MARGIN, 884), "ALSO TODAY", font=f_foot_head, fill=GOLD)
fy = 908
for item in FOOTER:
    d.rectangle([MARGIN, fy + 5, MARGIN + 6, fy + 11], fill=GOLD)
    d.text((MARGIN + 16, fy), item, font=f_foot, fill=(235, 235, 235))
    fy += 19

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
