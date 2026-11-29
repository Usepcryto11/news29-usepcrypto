#!/usr/bin/env python3
"""Render the world-news broadsheet for Sunday 29 November 2026.

Produces a single 1024 by 1024 PNG using only PIL and hand-written text:
eight headline stories in a two-column grid plus an "also today" strip.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
SIDE = 36          # outer margin, left and right
GUTTER = 28        # gap between the two story columns

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SANS_BOLD = FONT_DIR + "/DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "/DejaVuSans.ttf"

COLOUR_PAPER = (248, 246, 240)
COLOUR_NAVY = (20, 38, 74)
COLOUR_RED = (176, 42, 42)
COLOUR_GOLD = (201, 162, 39)
COLOUR_INK = (24, 24, 24)
COLOUR_PALE = (235, 235, 235)

TITLE_FONT = ImageFont.truetype(SANS_BOLD, 46)
DATE_FONT = ImageFont.truetype(SANS_BOLD, 23)
NUMBER_FONT = ImageFont.truetype(SANS_BOLD, 15)
HEADLINE_FONT = ImageFont.truetype(SANS_BOLD, 21)
BODY_FONT = ImageFont.truetype(SANS, 17)
STRIP_TITLE_FONT = ImageFont.truetype(SANS_BOLD, 15)
STRIP_FONT = ImageFont.truetype(SANS, 15)


def text_wrap(canvas, sentence, font, width):
    """Split a sentence into lines no wider than `width` pixels."""
    words = sentence.split()
    lines = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if canvas.textlength(candidate, font=font) <= width:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


STORIES = [
    {"n": "01", "title": "TAIWAN VOTES: KMT HOLDS LEAD",
     "text": "Opposition KMT wins 11 of 22 mayor and county posts in Taiwan's 28 November "
             "local elections; the ruling DPP takes 10. The nuclear referendum passes: "
             "7.43 million yes to 4.56 million no (62%)."},
    {"n": "02", "title": "SPAIN VOTES TODAY",
     "text": "Spaniards vote today in a snap general election: 38.7 million eligible, "
             "all 350 Congress seats at stake. Final polls put the PP first at ~31.5%, "
             "the PSOE at ~29% and Vox at ~18%."},
    {"n": "03", "title": "MAGNITUDE 5.0 QUAKE RATTLES LA",
     "text": "The biggest quake near Los Angeles since 2014 strikes at 9:30am on "
             "Saturday, 3.7 miles off Manhattan Beach, with 40+ aftershocks. Felt by "
             "about 15.8 million people; no major damage reported."},
    {"n": "04", "title": "BLAST AT AFGHAN SCHOOL KILLS 10",
     "text": "An explosion at a primary and middle school outside Asadabad, Kunar "
             "province, kills 10 and wounds 110, most of them children. Officials blame "
             "negligence at a mining-company explosives depot."},
    {"n": "05", "title": "NETANYAHU OFFERS RIVAL FIRST TURN",
     "text": "In a dramatic concession, PM Benjamin Netanyahu offers rival Gadi Eisenkot "
             "the first turn as prime minister in a rotating unity government. "
             "Eisenkot's mandate to form a government expires 6 December."},
    {"n": "06", "title": "HOUTHIS FIRE MISSILES AT RIYADH",
     "text": "Saudi air defences intercept several Houthi projectiles, including a cruise "
             "missile aimed at Riyadh overnight. The Houthis claim attacks on the airport, "
             "Aramco's Jazan refinery and power stations; the coalition retaliates."},
    {"n": "07", "title": "IRAN CLAIMS TWO TANKERS HIT MINES",
     "text": "Iran's IRGC Navy says two oil tankers exploded after hitting naval mines "
             "near the Strait of Hormuz, one a supertanker carrying over 2 million barrels. "
             "No vessel names given and no independent confirmation."},
    {"n": "08", "title": "DAVIS CUP FINAL TODAY",
     "text": "Spain beat Great Britain 2-0 in Bologna on Saturday — Alcaraz winning 6-2, "
             "6-1 — and face holders Italy in today's final, a rematch of 2025."},
]

ALSO = [
    "New Zealand election ends in a 65-65 deadlock; newcomer Opportunity Party is kingmaker.",
    "US Air Force's Cloud One platform hacked, Reuters reports; scope still unknown.",
    "UK net migration falls to 77,000, lowest since 1997 outside the pandemic.",
    "Chess: Gukesh-Sindarov level 2-2 in Geneva; Game 5 is today.",
    "Peru military helicopter crash kills 8.",
    "8 migrants dead off Spain's Canary Islands after a boat rescue.",
]


def draw_masthead(canvas):
    canvas.rectangle([0, 0, PAGE_W, 118], fill=COLOUR_NAVY)
    canvas.text((PAGE_W // 2, 20), "THE WORLD IN ONE DAY", font=TITLE_FONT,
                fill=(255, 255, 255), anchor="ma")
    canvas.text((PAGE_W // 2, 74), "SUNDAY, 29 NOVEMBER 2026", font=DATE_FONT,
                fill=COLOUR_GOLD, anchor="ma")
    canvas.rectangle([0, 118, PAGE_W, 122], fill=COLOUR_GOLD)


def draw_story(canvas, story, left, top, width):
    """One numbered story cell: red tick, number, headline, wrapped body."""
    canvas.rectangle([left, top, left + 46, top + 3], fill=COLOUR_RED)
    canvas.text((left + 56, top - 2), story["n"], font=NUMBER_FONT, fill=COLOUR_RED)
    cursor = top + 22
    for line in text_wrap(canvas, story["title"], HEADLINE_FONT, width):
        canvas.text((left, cursor), line, font=HEADLINE_FONT, fill=COLOUR_NAVY)
        cursor += 26
    cursor += 6
    for line in text_wrap(canvas, story["text"], BODY_FONT, width):
        canvas.text((left, cursor), line, font=BODY_FONT, fill=COLOUR_INK)
        cursor += 22


def draw_strip(canvas):
    canvas.rectangle([0, 872, PAGE_W, PAGE_H], fill=COLOUR_NAVY)
    canvas.text((SIDE, 884), "ALSO TODAY", font=STRIP_TITLE_FONT, fill=COLOUR_GOLD)
    cursor = 908
    for item in ALSO:
        canvas.rectangle([SIDE, cursor + 5, SIDE + 6, cursor + 11], fill=COLOUR_GOLD)
        canvas.text((SIDE + 16, cursor), item, font=STRIP_FONT, fill=COLOUR_PALE)
        cursor += 19


def main():
    sheet = Image.new("RGB", (PAGE_W, PAGE_H), COLOUR_PAPER)
    canvas = ImageDraw.Draw(sheet)
    draw_masthead(canvas)

    grid_top, grid_bottom = 138, 858
    column_width = (PAGE_W - 2 * SIDE - GUTTER) // 2
    row_height = (grid_bottom - grid_top) // 4
    for position, story in enumerate(STORIES):
        column = position % 2
        row = position // 2
        left = SIDE + column * (column_width + GUTTER)
        top = grid_top + row * row_height
        draw_story(canvas, story, left, top, column_width)

    draw_strip(canvas)
    sheet.save("entry.png", optimize=True)
    print("saved entry.png", sheet.size)


if __name__ == "__main__":
    main()
