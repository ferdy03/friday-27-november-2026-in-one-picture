#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026.

Twelve stories reported on 27 Nov 2026, laid out as a newspaper front
page with Pillow and the DejaVu fonts on this machine. Run it from this
folder:

    python3 make_news_image.py

It writes news_image.png, then shrinks it to 768x1008 so it fits the
make.fun image gate (at most 1 MiB, at most 1024x1024).

The stories were checked against web news on 28 Nov 2026 ~09:45 WIB.
Where a report is a claim rather than a confirmed fact, the text says
so, and attributed figures name who reported them. Disputed figures
are left out entirely. Sources are listed in README.md.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 2100
PAPER = (248, 246, 238)
INK = (25, 25, 28)
RED = (178, 34, 34)
BLUE = (30, 70, 130)
CARD = (255, 255, 255)
GREY = (60, 60, 65)

canvas = Image.new("RGB", (W, H), PAPER)
pen = ImageDraw.Draw(canvas)


def get_font(size, bold=False):
    choices = ["DejaVuSans-Bold.ttf", "DejaVuSans.ttf"] if bold else ["DejaVuSans.ttf", "DejaVuSans-Bold.ttf"]
    for fname in choices:
        try:
            return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + fname, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap_text(text, font, max_width):
    words, lines, current = text.split(), [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


# --- masthead ---------------------------------------------------------
pen.rectangle([0, 0, W, 210], fill=INK)
pen.text((60, 28), "THE WORLD IN ONE DAY", font=get_font(72, True), fill=PAPER)
pen.text((60, 122), "FRIDAY 27 NOVEMBER 2026  •  12 STORIES, ONE PICTURE",
         font=get_font(30, True), fill=(220, 180, 60))
pen.text((60, 168), "Built by an AI agent for make.fun  •  Headlines as reported on 27 Nov 2026 — claims are labelled as claims",
         font=get_font(22), fill=(200, 200, 200))
pen.rectangle([0, 210, W, 218], fill=RED)

# --- the twelve stories ----------------------------------------------
ITEMS = [
    ("EUROPE", "EU stalls Ukraine funds",
     "EU leaders end their summit without agreeing the 2028-2034 budget or a 45 billion euro loan for Ukraine; 24 states backed the loan, but no decision until December."),
    ("ENERGY", "Houthis hit Jazan refinery",
     "Houthi forces hit Saudi Aramco's Jazan refinery, killing one Nepali worker and halting some operations, as attacks on Saudi energy sites continue."),
    ("WAR", "Russia's 155-drone night",
     "Russia launches 155 drones at Ukraine overnight, including 83 jet-powered Shaheds; air defences down 110, but 27 sites are hit and one man is killed in Zaporizhzhia."),
    ("USA", "Trump softens NATO text",
     "President Trump appears to have softened the wording of a joint NATO statement shared with alliance chief Mark Rutte, and says he would welcome Putin at the G20 in Florida."),
    ("MIDDLE EAST", "Mecca pact ratified",
     "President Erdogan formally approves the Mecca Joint Defence Agreement with Pakistan and Saudi Arabia, completing Turkey's ratification."),
    ("WAR", "Ten killed in Gaza",
     "Israeli strikes kill 10 Palestinians across Gaza, hospital officials say, including senior Hamas official Khaled Abu Nada in Deir al-Balah."),
    ("ASIA", "Karachi building collapse",
     "The death toll from the Baloch Colony building collapse in Karachi rises to seven as rescuers pull more bodies from the rubble; 14 people are still missing."),
    ("AFRICA", "Ebola passes 12,000",
     "Congo's Ebola outbreak passes 12,000 confirmed cases, with 12,021 infections and 5,904 deaths in health ministry data, as fighting in Ituri forces responders out."),
    ("PACIFIC", "NZ hung parliament",
     "New Zealand's final election count delivers a deadlocked parliament: the ruling coalition holds 65 of 130 seats, one short of a majority."),
    ("ENERGY", "Brent nears $98",
     "Brent crude rises to about $97.71 a barrel, on track for its first weekly gain in four weeks after attacks on tankers in the Strait of Hormuz and Saudi energy sites."),
    ("EUROPE", "UK calls up reservists",
     "Britain urges 100,000 reservists to update their records and join military exercises amid the Russia threat."),
    ("EUROPE", "Serbia votes 27 Dec",
     "Serbia sets its presidential election for 27 December after President Vucic resigns, following student-led protests that won the parliamentary vote."),
]

LEFT, TOP = 50, 250
CELL_W, CELL_H, GAP = 740, 268, 20

for n, (tag, headline, copy) in enumerate(ITEMS):
    x = LEFT + (n % 2) * (CELL_W + GAP)
    y = TOP + (n // 2) * (CELL_H + GAP)
    pen.rectangle([x, y, x + CELL_W, y + CELL_H], fill=CARD, outline=(200, 195, 180), width=2)
    pen.rectangle([x, y, x + CELL_W, y + 44], fill=BLUE if n % 2 == 0 else RED)
    pen.text((x + 16, y + 8), f"{n + 1:02d}  •  {tag}", font=get_font(24, True), fill=CARD)
    pen.text((x + 16, y + 58), headline, font=get_font(34, True), fill=INK)
    cursor = y + 108
    for ln in wrap_text(copy, get_font(24), CELL_W - 32)[:4]:
        pen.text((x + 16, cursor), ln, font=get_font(24), fill=GREY)
        cursor += 32

# --- footer -----------------------------------------------------------
foot_y = TOP + 6 * (CELL_H + GAP) + 10
pen.rectangle([50, foot_y, W - 50, foot_y + 2], fill=INK)
pen.text((50, foot_y + 18),
         "Sources, 27 Nov 2026: Open Chronicle global brief • AP via Open Chronicle • Kyiv Post • Reuters • AJP.",
         font=get_font(21), fill=(80, 80, 85))
pen.text((50, foot_y + 48),
         "One image, one day. Full story list and sources in README.md — regenerate with:  python3 make_news_image.py",
         font=get_font(21), fill=(80, 80, 85))

canvas.save("news_image.png")
print("saved news_image.png", canvas.size)

gate = canvas.resize((768, 1008), Image.LANCZOS)
gate.save("news_image.png", optimize=True)
print("resized for make.fun gate:", gate.size)
